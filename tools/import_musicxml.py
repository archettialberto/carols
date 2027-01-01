"""Turn a MusicXML file (MuseScore, Audiveris, CPDL...) into data/<song-id>.json. Standard library only.

    python tools/import_musicxml.py FILE.musicxml --elenco          # list the lines found in the file
    python tools/import_musicxml.py FILE.mxl --id ave-maria --titolo "Ave Maria" --emoji 🌹
    python tools/import_musicxml.py FILE.mxl --id ... --titolo ... --voci donne=1,uomini=1:-12

A "line" is one melody: each voice of each part, split into top and bottom note where it has chords
(soprano and alto often share a stem). --voci gives a line, by number, to each voice of the choir that
sings (ids in web/voices.js), with an optional shift in semitones; voices left out do not sing. Without
it, as many lines as voices are taken in order, and a single line goes to "tutti" or the first voice.

The result is a draft: compare it with the printed score. Everything doubtful is printed as ATTENZIONE.
"""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from music import ROOT, VOICES, bar_count, midi_pitch, validate

LENGTHS = [Fraction(x) for x in ('4', '3', '2', '1.5', '1', '0.75', '0.5', '0.25')]
SHARPS = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
FLATS = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
ELISION = '‿'  # two words sung on one note


def warn(text):
    print('ATTENZIONE:', text, file=sys.stderr)


def read_root(path):
    if not zipfile.is_zipfile(path):
        return ET.parse(path).getroot()
    with zipfile.ZipFile(path) as z:
        box = ET.fromstring(z.read('META-INF/container.xml'))
        name = next(e.get('full-path') for e in box.iter() if e.tag.endswith('rootfile'))
        return ET.fromstring(z.read(name))


def spell(midi, fifths):
    return f'{(FLATS if fifths < 0 else SHARPS)[midi % 12]}{midi//12 - 1}'


def pitch_name(note, octaves, fifths):
    step, octave = note.findtext('pitch/step'), int(note.findtext('pitch/octave')) + octaves
    alter = round(float(note.findtext('pitch/alter') or 0))
    if abs(alter) > 1:  # double accidentals are respelled
        return spell(midi_pitch(f'{step}{octave}') + alter, fifths)
    return step + {0: '', 1: '#', -1: 'b'}[alter] + str(octave)


def syllable(lyric):
    words = [re.sub(r'\s+', ELISION, (e.text or '').strip()) for e in lyric.findall('text')]
    text = re.sub(r'^\d+\.[\s‿]*', '', ELISION.join(w for w in words if w)).strip('-_')  # "1. Glo-"
    return text + '-' if text and lyric.findtext('syllabic') in ('begin', 'middle') else text


def read_score(root):
    """Measures (length, key, repeats), the lines with the notes of each measure, and the tempo."""
    if root.tag != 'score-partwise':
        raise SystemExit('Serve un MusicXML "partwise": riesportalo da MuseScore Studio.')
    names = {p.get('id'): (p.findtext('part-name') or p.get('id')).strip() for p in root.iter('score-part')}
    info, streams, tempo = [], {}, None
    for part in root.findall('part'):
        divisions, fifths, octaves = 1, 0, 0
        for index, measure in enumerate(part.findall('measure')):
            at = end = onset = Fraction(0)
            if index == len(info):
                info.append(dict(length=Fraction(0), repeat=set(), ending=None))
            bar = info[index]
            for e in measure:
                if e.tag == 'attributes':
                    divisions = int(e.findtext('divisions') or divisions)
                    fifths = int(e.findtext('key/fifths') or fifths)
                    if e.find('time/beats') is not None:
                        bar['meter'] = [int(e.findtext('time/beats')), int(e.findtext('time/beat-type'))]
                    if e.find('transpose') is not None:
                        octaves = int(e.findtext('transpose/octave-change') or 0)
                        if int(e.findtext('transpose/chromatic') or 0) % 12:
                            warn(f'{names[part.get("id")]}: strumento traspositore, controlla l’altezza delle note')
                elif e.tag == 'backup':
                    at -= Fraction(int(e.findtext('duration')), divisions)
                elif e.tag == 'forward':
                    at += Fraction(int(e.findtext('duration')), divisions)
                elif e.tag == 'barline':
                    if e.find('repeat') is not None:
                        bar['repeat'].add(e.find('repeat').get('direction'))
                    if e.find('ending') is not None and e.find('ending').get('type') == 'start':
                        bar['ending'] = [int(n) for n in re.findall(r'\d+', e.find('ending').get('number'))]
                elif e.tag in ('direction', 'sound'):
                    for s in ([e] if e.tag == 'sound' else e.findall('sound')):
                        tempo = tempo or (float(s.get('tempo')) if s.get('tempo') else None)
                        if {'dacapo', 'dalsegno', 'fine', 'tocoda', 'coda'} & set(s.attrib):
                            warn(f'battuta {index + 1}: D.C./D.S./Fine/Coda da scrivere a mano in "playback"')
                elif e.tag == 'note':
                    if e.find('grace') is not None or e.find('cue') is not None:
                        warn(f'battuta {index + 1}: abbellimento o notina tralasciata')
                        continue
                    length = Fraction(int(e.findtext('duration')), divisions)
                    if e.find('chord') is None:
                        onset, at = at, at + length
                    end = max(end, at)
                    if e.find('pitch') is None:
                        continue  # rests are the gaps between notes
                    notes = streams.setdefault((part.get('id'), e.findtext('voice') or '1'), {}).setdefault(index, [])
                    if e.find('chord') is None or not notes or notes[-1]['at'] != onset:
                        notes.append(dict(at=onset, length=length, heads=[], lyrics={}))
                    notes[-1]['heads'].append((pitch_name(e, octaves, fifths), e.find("tie[@type='start']") is not None))
                    for number, lyric in enumerate(e.findall('lyric'), 1):
                        found = re.search(r'\d+', lyric.get('number') or '')
                        if syllable(lyric):
                            notes[-1]['lyrics'][int(found[0]) if found else number] = syllable(lyric)
            bar['length'] = max(bar['length'], end)
            bar.setdefault('key', fifths)
    lines = []
    for (part, voice), bars in streams.items():
        chords = any(len(n['heads']) > 1 for notes in bars.values() for n in notes)
        for top in ([True, False] if chords else [True]):
            which = (' (nota più alta)' if top else ' (nota più bassa)') if chords else ''
            lines.append(dict(label=f'{names[part]}, voce {voice}{which}', bars=bars, top=top))
    return info, lines, tempo


def tokens(line, index, length, shift, fifths):
    """One measure of a line in the data format."""
    out, at = [], Fraction(0)

    def add(pitch, left, tie=False):
        while left > 0:
            step = next((x for x in LENGTHS if x <= left), None)
            if step is None:
                raise SystemExit(f'Battuta {index + 1}: durata non gestita (terzina o nota più breve di un '
                                 'sedicesimo). Semplifica il ritmo in MuseScore e riprova.')
            left -= step
            out.append(f"{pitch}:{float(step):g}{'~' if pitch != 'R' and (left or tie) else ''}")

    for note in sorted(line['bars'].get(index, []), key=lambda n: n['at']):
        if note['at'] < at:
            raise SystemExit(f'Battuta {index + 1}, {line["label"]}: note sovrapposte nella stessa voce.')
        add('R', note['at'] - at)
        pitch, tie = (max if line['top'] else min)(note['heads'], key=lambda h: midi_pitch(h[0]))
        add(spell(midi_pitch(pitch) + shift, fifths) if shift % 12 else pitch[:-1] + str(int(pitch[-1]) + shift//12),
            note['length'], tie)
        at = note['at'] + note['length']
    add('R', length - at)
    return ' '.join(out)


def free_onsets(bars):
    """Per measure, the beats where a note starts that is not tied over from the one before."""
    result, tied = [], False
    for bar in bars:
        at, starts = 0.0, set()
        for token in bar.split():
            pitch, length = token.rstrip('~').split(':')
            if pitch != 'R' and not tied:
                starts.add(at)
            tied = token.endswith('~')
            at += float(length)
        result.append(starts)
    return result


def lyric_rows(line, number, bars):
    """One stanza's `beat:syllable` rows for a voice. A stanza with no words of its own in a measure
    takes the first one's (a refrain is printed once); a syllable with no note joins the one before."""
    def words(index, n):
        return {float(x['at']): x['lyrics'][n] for x in line['bars'].get(index, []) if n in x['lyrics']}
    rows, last = [], None
    for index, starts in enumerate(free_onsets(bars)):
        own, first = words(index, number), words(index, 1)
        if not own:
            own = first
        elif index + 1 < len(bars) and not words(index + 1, number):  # the refrain's pickup
            own = {**{b: w for b, w in first.items() if b > max(own)}, **own}
        row = []
        for beat, text in sorted(own.items()):
            if beat in starts:
                row.append([beat, text])
                last = row[-1]
            elif last:
                last[1] = (last[1][:-1] if last[1].endswith('-') else last[1] + ELISION) + text
        rows.append(row)
    return [' '.join(f'{b:g}:{w}' for b, w in row) for row in rows]


def play_order(info, stanzas):
    """Printed order with simple repeats and endings unfolded; with several stanzas the repeat sign
    usually means "next stanza", so each stanza goes through the measures once."""
    numbers = list(range(1, len(info) + 1))
    if not any(bar['repeat'] or bar['ending'] for bar in info):
        return numbers
    if stanzas > 1:
        warn('ritornelli insieme a più strofe: ogni strofa passa una volta sola per tutte le battute; controlla "playback"')
        return numbers
    order, start, index, turn, ending, done = [], 0, 0, 1, None, set()
    while index < len(info):
        bar = info[index]
        if 'forward' in bar['repeat'] and index != start:
            start, turn = index, 1
        if bar['ending']:
            ending = bar['ending']
        if not ending or turn in ending:
            order.append(index + 1)
            if 'backward' in bar['repeat'] and index not in done:
                done.add(index)
                turn, ending, index = turn + 1, None, start
                continue
        if 'backward' in bar['repeat']:
            ending = None
            if not (index + 1 < len(info) and info[index + 1]['ending']):
                start, turn = index + 1, 1
        index += 1
    warn(f'ritornelli sviluppati così, controlla: {order}')
    return order


def convert(path, song_id, title, emoji='🎵', voices=None, tempo=None):
    info, lines, written = read_score(read_root(path))
    if voices is None:
        if len(lines) == 1:
            voices = f"{'tutti' if 'tutti' in VOICES else VOICES[0]}=1"
        elif len(lines) == len(VOICES):
            voices = ','.join(f'{v}={n}' for n, v in enumerate(VOICES, 1))
        else:
            raise SystemExit(f'Trovate {len(lines)} linee per le voci {", ".join(VOICES)}: guarda --elenco e scegli, '
                             f'per esempio --voci {VOICES[0]}=1,{VOICES[-1]}=2')
    chosen = {}
    for item in voices.split(','):
        voice, _, value = item.partition('=')
        number, _, shift = value.partition(':')
        if voice not in VOICES or not number.isdigit() or not 1 <= int(number) <= len(lines):
            raise SystemExit(f'--voci non valido: {item}')
        chosen[voice] = (lines[int(number) - 1], int(shift or 0))
    chosen = {v: chosen[v] for v in VOICES if v in chosen}  # high to low
    meters = [bar['meter'] for bar in info if 'meter' in bar] or [[4, 4]]
    meter = max(meters, key=lambda m: Fraction(4*m[0], m[1]))
    if len({tuple(m) for m in meters}) > 1:
        warn(f'il tempo cambia ({meters}): il metronomo segue {meter[0]}/{meter[1]}')
    beats = Fraction(4*meter[0], meter[1])
    lengths = [bar['length'] for bar in info]
    if max(lengths) > beats:
        raise SystemExit(f'Battuta {lengths.index(max(lengths)) + 1}: più lunga del tempo {meter[0]}/{meter[1]}.')
    parts = {v: [tokens(line, i, n, shift, info[i]['key']) for i, n in enumerate(lengths)]
             for v, (line, shift) in chosen.items()}
    with_words = [l for l in lines if any(n['lyrics'] for notes in l['bars'].values() for n in notes)]
    if not with_words:
        warn('nessun testo nel file: aggiungi le sillabe in "lyrics"')
    # A line without words of its own sings those of the first line that has them.
    sung = {v: line if line in with_words or not with_words else with_words[0] for v, (line, _) in chosen.items()}
    stanzas = sorted({n for l in with_words for notes in l['bars'].values() for x in notes for n in x['lyrics']}) or [1]
    verses = [dict(number=k, title=f'Strofa {k}', lyrics={v: lyric_rows(sung[v], n, parts[v]) for v in parts})
              for k, n in enumerate(stanzas, 1)]
    if written is None and tempo is None:
        warn('velocità non indicata: uso 80 semiminime al minuto ("tempo")')
    song = dict(id=song_id, title=title, emoji=emoji, meter=meter, key_fifths=info[0]['key'],
                tempo=round(tempo or written or 80),
                review_notes=[f'Importato da {Path(path).name}: da confrontare con lo spartito.'],
                parts=parts, playback=[{'measure': m} for m in play_order(info, len(stanzas))],
                systems=[dict(first_measure=i + 1, barlines=[round(k/n, 5) for k in range(n + 1)])
                         for i in range(0, len(info), 4) for n in [min(4, len(info) - i)]],
                verses=verses)
    if any(n != beats for n in lengths):
        song['measure_beats'] = [int(n) if n.denominator == 1 else float(n) for n in lengths]
    changes = {str(i + 1): b['key'] for i, b in enumerate(info) if i and b['key'] != info[i - 1]['key']}
    if changes:
        song['measure_keys'] = changes
    # One set of words under the soprano is enough when every voice sings the same ones.
    if len({id(l) for l in sung.values()}) == 1 or all(len({tuple(x['lyrics'][v]) for v in parts}) == 1 for x in verses):
        song['shared_lyrics'] = True
    validate(song)
    return song


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('file')
    p.add_argument('--elenco', action='store_true', help='mostra solo le linee trovate')
    p.add_argument('--id', help='nome del file: minuscole e trattini, es. ave-maria')
    p.add_argument('--titolo')
    p.add_argument('--emoji', default='🎵')
    p.add_argument('--voci', help='voce=linea, es. soprano=1,alto=2 (anche 1:-12)')
    p.add_argument('--tempo', type=float, help='semiminime al minuto')
    p.add_argument('--out', help='file da scrivere (normalmente data/<id>.json)')
    a = p.parse_args()
    if a.elenco:
        for number, line in enumerate(read_score(read_root(a.file))[1], 1):
            pitches = [h[0] for notes in line['bars'].values() for n in notes for h in n['heads']]
            print(f"{number}. {line['label']}: da {min(pitches, key=midi_pitch)} a {max(pitches, key=midi_pitch)}")
        return
    if not a.id or not a.titolo or not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', a.id):
        raise SystemExit('Servono --titolo e --id (solo minuscole, cifre e trattini)')
    song = convert(a.file, a.id, a.titolo, a.emoji, a.voci, a.tempo)
    out = Path(a.out) if a.out else ROOT/'data'/f'{a.id}.json'
    out.write_text(json.dumps(song, indent=2, ensure_ascii=False) + '\n')
    print(f"{out}: {bar_count(song)} battute, {len(song['verses'])} strofe. Bozza da confrontare con lo spartito.")


if __name__ == '__main__':
    main()
