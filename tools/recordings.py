"""Rehearsal recordings: convert files and build the playlist tracks (development only).

    python tools/recordings.py convert <input> <song-id> <voice> [--source TEXT] [--add WAV[@dB]]
    .venv/bin/python tools/recordings.py build [--retitle]
    python tools/recordings.py piano-notes [<musescore-wav>]

convert: writes recordings/<song-id>/<voice>.m4a in the one repo format (AAC-LC, mono, 48 kHz,
64 kbit/s, loudness -16 LUFS, true peak -1.5 dBTP, metadata stripped; plays in every browser,
including iOS Safari) and records it, with its length and the song's current tempo, in
recordings/index.json. The interactive score plays it instead of piano at that tempo. The recording
must start exactly at the beginning of the score (measure 1, beat 1), as a MuseScore/Cantai export
does. Voices: soprano, alto, tenor, bass, tenor-bass (men together), all (whole choir).
--add mixes another render into the part first, at a gain in dB (default -4): a descant the voice's
singers share, e.g. Astro del ciel's Soprano I under the soprano (Soprano II, the melody).
A recording in another key than the printed score gets `"transpose": <semitones>` in the index
(check with a pitch-class histogram); its starting note then sounds in the recording's key.

build: for every song with S/A/T/B recordings, writes recordings/<song-id>/play-<voice>.m4a, the
one track a voice's playlist plays. It joins separate parts, sample-accurately, and encodes once:
  1. the spoken title: recordings/<song-id>/title.m4a (Piper TTS, offline voices in the gitignored
     .tts/; made once, --retitle remakes it);
  2. the voice's first sounding note: the MuseScore piano render (recordings/piano-notes.m4a, made
     with `piano-notes`; see PIANO_NOTES), else the app's synthesized piano, and
  3. a metronome count-in at the score's tempo and beat (one bar; two bars when a bar has fewer
     than three beats), both computed from data/<song-id>.json, so the score stays the ground truth;
  4. the recording itself (<voice>.m4a), starting one beat after the last click.
When all four parts exist it also writes play-lead-<voice>.m4a ("<voice> in evidenza"): the same
intro, then the four parts mixed with that voice at gain 1 and the others at LEAD_OTHERS (the
score's choir uses the same balance), and choir.m4a: the four parts at equal level, nothing before
them, for the "Christmas Carols" album (listening to the whole choir, not rehearsing a part).
Rerun after adding recordings or changing a song's tempo, metre or first notes.
Needs ffmpeg, numpy and piper-tts:
    .venv/bin/pip install piper-tts
    .venv/bin/python -m piper.download_voices --data-dir .tts en_GB-alba-medium it_IT-paola-medium
"""
import argparse
import hashlib
import json
import math
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
INDEX = ROOT/'recordings'/'index.json'
VOICES = ('soprano', 'alto', 'tenor', 'bass', 'tenor-bass', 'all')
PARTS = ('soprano', 'alto', 'tenor', 'bass')
# Titles are spoken in their own language.
TITLE_VOICE = {'dio-ci-benedira': 'it_IT-paola-medium', 'astro-del-ciel': 'it_IT-paola-medium',
               'venite-fedeli': 'it_IT-paola-medium', 'adeste-fideles': 'it_IT-paola-medium'}  # Latin read the Italian way
DEFAULT_TITLE_VOICE = 'en_GB-alba-medium'
RATE = 48000
LEAD_OTHERS = .4  # "in evidenza" with recorded voices: the others at -8 dB
PIANO_OTHERS = .25  # with piano parts, as the score's piano emphasis
# The fast coder: ffmpeg's default (twoloop) codes a sustained piano tone with audible noise.
AAC = ['-vn', '-map_metadata', '-1', '-ac', '1', '-ar', str(RATE), '-c:a', 'aac', '-b:a', '64k', '-aac_coder', 'fast', '-movflags', '+faststart']
ENCODE = ['-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', *AAC]


def load_index():
    return json.loads(INDEX.read_text()) if INDEX.exists() else {'songs': {}}


def save_index(index):
    index['songs'] = {k: index['songs'][k] for k in sorted(index['songs'])}
    INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n')


def encode(source, target, args=ENCODE):
    target.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', str(source), *args, str(target)], check=True)


def seconds(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                         check=True, capture_output=True, text=True).stdout
    return round(float(out), 1)


def convert(source, song_id, voice, note=None, add=None):
    if voice not in VOICES:
        raise SystemExit(f'voice must be one of {", ".join(VOICES)}')
    if not (ROOT/'data'/f'{song_id}.json').exists():
        raise SystemExit(f'unknown song id {song_id!r} (no data/{song_id}.json)')
    target = ROOT/'recordings'/song_id/f'{voice}.m4a'
    if add:
        path, _, gain = add.partition('@')
        with tempfile.TemporaryDirectory() as tmp:
            mixed = pathlib.Path(tmp)/'mixed.wav'
            # both from time 0, the added part `gain` dB down, summed without amix's level division
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(source), '-i', path, '-filter_complex',
                            f'[1:a]volume={float(gain or -4)}dB[b];[0:a][b]amix=inputs=2:duration=longest:normalize=0',
                            '-ac', '1', '-c:a', 'pcm_f32le', str(mixed)], check=True)
            encode(mixed, target)
    else:
        encode(source, target)
    index = load_index()
    # Generated entries (the whole-choir track) are dropped: `build` recreates them from the parts.
    entries = [e for e in index['songs'].get(song_id, []) if e['voice'] != voice and not e.get('built')]
    song = json.loads((ROOT/'data'/f'{song_id}.json').read_text())
    # The tempo the recording was made at: the score plays it only at this tempo.
    entry = {'voice': voice, 'file': target.relative_to(ROOT).as_posix(), 'seconds': seconds(target), 'tempo': song['tempo']}
    if note:
        entry['source'] = note
    index['songs'][song_id] = sorted(entries + [entry], key=lambda e: VOICES.index(e['voice']))
    save_index(index)
    return target


def decode(path):
    """Mono float samples at RATE. AAC decoding drops the encoder delay, so time 0 is the music's."""
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(RATE), '-f', 'f32le', '-'],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)


def piano_tone(midi, length=2.2, held=1.7):
    """The app's synthesized piano (web/sounds.js): same partials, attack, decay and release."""
    import numpy as np
    t = np.arange(int(RATE*length))/RATE
    f = 440*2**((midi-69)/12)
    partials = [1, .55, .32, .22, .12, .08, .05, .035, .02, .012]
    # The app's lowpass (biquad, Q 1): a bright hammer cutoff gliding down as the string decays.
    # Without it every partial stays loud, and the bright tone turns to hiss in 64 kbit/s AAC.
    low, high = min(5000, 4*f), min(12000, 14*f)
    cutoff = low + (high - low)*np.exp(-t/.25)
    def lowpass(fn):
        r = fn/cutoff
        return 1/np.sqrt((1 - r*r)**2 + r*r)
    wave_ = sum(a*lowpass(f*(n+1))*np.sin(2*np.pi*f*(n+1)*t)
                for n, a in enumerate(partials) if f*(n+1) < RATE/2)
    env = np.where(t < .005, t/.005*1.5, .35 + 1.15*np.exp(-(t-.005)/.35))
    env = np.where(t > held, env[int(held*RATE)]*np.exp(-(t-held)/.06), env)
    return wave_*env


# Sampled piano for the starting notes: MuseScore Studio renders scratch/piano-notes.musicxml (one note
# a bar, 4/4 at quarter = 60, from PIANO_LOW to PIANO_HIGH chromatically, the WAV starting at bar 1);
# `piano-notes <wav>` stores it here. Without it the synthesized piano_tone is used.
PIANO_NOTES = ROOT/'recordings'/'piano-notes.m4a'
PIANO_LOW, PIANO_HIGH, PIANO_BAR = 36, 84, 4.0
NAMES = ['C', 'C', 'D', 'D', 'E', 'F', 'F', 'G', 'G', 'A', 'A', 'B']


def piano_notes_score(target):
    """One piano note per bar (half note then half rest), on a grand staff, for MuseScore."""
    bars = []
    for k, midi in enumerate(range(PIANO_LOW, PIANO_HIGH + 1)):
        staff = 1 if midi >= 60 else 2
        alter = '<alter>1</alter>' if NAMES[midi % 12] == NAMES[(midi - 1) % 12] else ''
        note = (f'<note><pitch><step>{NAMES[midi % 12]}</step>{alter}<octave>{midi//12 - 1}</octave></pitch>'
                f'<duration>2</duration><voice>{staff}</voice><type>half</type><staff>{staff}</staff></note>'
                f'<note><rest/><duration>2</duration><voice>{staff}</voice><type>half</type><staff>{staff}</staff></note>')
        other = 3 - staff
        rest = f'<note><rest measure="yes"/><duration>4</duration><voice>{other}</voice><staff>{other}</staff></note>'
        head = ('<attributes><divisions>1</divisions><key><fifths>0</fifths></key><time><beats>4</beats>'
                '<beat-type>4</beat-type></time><staves>2</staves><clef number="1"><sign>G</sign><line>2</line></clef>'
                '<clef number="2"><sign>F</sign><line>4</line></clef></attributes>'
                '<direction placement="above"><direction-type><metronome><beat-unit>quarter</beat-unit>'
                '<per-minute>60</per-minute></metronome></direction-type><sound tempo="60"/></direction>') if k == 0 else ''
        bars.append(f'<measure number="{k + 1}">{head}{note}<backup><duration>4</duration></backup>{rest}</measure>')
    target.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<score-partwise version="3.1"><work><work-title>'
                      'Piano notes</work-title></work><part-list><score-part id="P1"><part-name>Piano</part-name>'
                      '<score-instrument id="P1-I1"><instrument-name>Piano</instrument-name></score-instrument>'
                      '<midi-instrument id="P1-I1"><midi-program>1</midi-program></midi-instrument></score-part>'
                      '</part-list><part id="P1">' + ''.join(bars) + '</part></score-partwise>\n')


def store_piano_notes(source):
    """The MuseScore piano render, kept almost lossless (it is cut into notes, then encoded again)."""
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', str(source), '-vn', '-map_metadata', '-1',
                    '-ac', '1', '-ar', str(RATE), '-c:a', 'aac', '-b:a', '192k', '-aac_coder', 'fast',
                    '-movflags', '+faststart', str(PIANO_NOTES)], check=True)


_piano_samples = None


def sampled_tone(midi, quiet=-45):
    """The rendered piano note `midi` with its own release (key up after 2 s at quarter = 60), cut
    where it has died away: the first 50 ms after the release more than `quiet` dB below its loudest 50 ms."""
    import numpy as np
    global _piano_samples
    if not PIANO_NOTES.exists() or not PIANO_LOW <= midi <= PIANO_HIGH:
        return None
    if _piano_samples is None:
        _piano_samples = decode(PIANO_NOTES)
    at = round((midi - PIANO_LOW)*PIANO_BAR*RATE)
    tone = _piano_samples[at:at + round(PIANO_BAR*RATE)].copy()
    step = round(.05*RATE)
    peak = max(np.sqrt(np.mean(tone[k:k + step]**2)) for k in range(0, round(.5*RATE), step))
    end = next((k for k in range(round(2*RATE), len(tone) - step, step)
                if np.sqrt(np.mean(tone[k:k + step]**2)) < peak*10**(quiet/20)), len(tone))
    tone = tone[:end]
    tone[-step:] *= np.linspace(1, 0, step)
    return tone


def click(accent):
    """A short woodblock-like metronome tick; the first beat of each bar is higher."""
    import numpy as np
    t = np.arange(int(RATE*.06))/RATE
    f = 1760 if accent else 1320
    return (np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*2.01*f*t))*np.exp(-t/.012)*np.minimum(1, t/.0008)


def count_in(song):
    """Beat length in seconds and the number of clicks, from the score's metre and tempo
    (quarter-note tempo; beat group as in the engraving: half in 2/2, dotted quarter in 6/8)."""
    beats, unit = song['meter']
    if unit == 8 and beats % 3 == 0 and beats > 3:
        beat, per_bar = 1.5, beats//3
    else:
        beat, per_bar = 4/unit, beats
    bars = 2 if per_bar < 3 else 1
    return beat*60/song['tempo'], per_bar, per_bar*bars


def spoken_title(song, target, retitle=False):
    if target.exists() and not retitle:
        return target
    model = ROOT/'.tts'/f'{TITLE_VOICE.get(song["id"], DEFAULT_TITLE_VOICE)}.onnx'
    with tempfile.TemporaryDirectory() as tmp:
        speech = pathlib.Path(tmp)/'title.wav'
        subprocess.run([sys.executable, '-m', 'piper', '-m', str(model), '-f', str(speech)],
                       input=song['title'].replace('!', ','), text=True, check=True, capture_output=True)
        encode(speech, target)
    return target


def lead_mix(parts, voice, others=LEAD_OTHERS):
    """The four parts with `voice` in front, at the loudness of that part alone."""
    import numpy as np
    length = max(len(p) for p in parts.values())
    mix = np.zeros(length)
    for name, part in parts.items():
        mix[:len(part)] += part*(1 if name == voice else others)
    own = parts[voice]
    rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > .02*np.abs(x).max()]**2))
    mix *= 1.15*rms(own)/rms(mix)
    return mix/max(1, np.abs(mix).max()/.97)


def sung_span(song, voice):
    """Seconds from the start of the first bar where `voice` sings to the end of its last such bar
    (all verses): a solo track skips the bars before and after, where the voice has nothing to sing."""
    from music import performance
    perf = performance(song, 'all')
    events = perf['events'][voice]
    if not events:
        return 0, None
    first, last = events[0]['start'], max(e['start'] + e['duration'] for e in events)
    start = max(b['start'] for b in perf['bars'] if b['start'] <= first)
    end = min((b['start'] + b['duration'] for b in perf['bars'] if b['start'] + b['duration'] >= last - 1e-9),
              default=perf['duration'])
    spb = 60/song['tempo']
    return start*spb, end*spb


def track(song, voice, entry, title, recording=None, trim=False):
    """Title, starting note, count-in and recording as one array (the recording starts at its score
    time 0, or with `trim` at the voice's first sung bar, ending 2 s after its last one)."""
    import numpy as np
    from music import performance
    if recording is None:
        recording = decode(ROOT/entry['file'])
    if trim:
        start, end = sung_span(song, voice)
        tail = None if end is None else round((end + 2)*RATE)
        recording = recording[round(start*RATE):tail]
    loud = recording[np.abs(recording) > .02*np.abs(recording).max()]
    level = np.sqrt(np.mean(loud**2)) if len(loud) else .1
    speech = decode(title)
    speech *= .9*level/max(np.sqrt(np.mean(speech[np.abs(speech) > .02]**2)), 1e-6)
    first = next(e for e in performance(song, 'all')['events'][voice])
    tone = sampled_tone(first['midi'] + entry.get('transpose', 0))
    if tone is None:
        tone = piano_tone(first['midi'] + entry.get('transpose', 0))
    tone *= 2.25*level/np.abs(tone).max()  # peak at 2.25x the recording's RMS (+3 dB on the earlier 1.6)
    beat, per_bar, clicks = count_in(song)
    lead = np.zeros(round(clicks*beat*RATE))
    for k in range(clicks):
        tick = click(k % per_bar == 0)*1.6*level
        at = round(k*beat*RATE)
        lead[at:at+len(tick)] += tick[:len(lead)-at]
    gap = lambda s: np.zeros(round(s*RATE))
    return np.concatenate([gap(.15), speech, gap(.45), tone, gap(.35), lead, recording]).clip(-1, 1)


def piano(song_id):
    """Parts played by the app's piano, for songs no singing synthesizer can sing (Italian): each
    voice of the all-verses performance at the score's tempo, converted like a recording and marked
    "piano" (the interactive score keeps its own live piano for these)."""
    import numpy as np
    import wave
    from music import load_songs, performance
    song = next(s for s in load_songs() if s['id'] == song_id)
    spb = 60/song['tempo']
    perf = performance(song, 'all')
    length = round((perf['duration']*spb + 2.5)*RATE)
    for voice in PARTS:
        out = np.zeros(length)
        for event in perf['events'][voice]:
            held = event['duration']*spb
            tone = piano_tone(event['midi'], held + .4, held)
            at = round(event['start']*spb*RATE)
            out[at:at+len(tone)] += tone[:length-at]
        out /= max(1e-9, np.abs(out).max()/.9)
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp)/f'{voice}.wav'
            with wave.open(str(path), 'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
                w.writeframes((out*32767).astype('<i2').tobytes())
            print(convert(path, song_id, voice, "piano: the app's synthesized piano, from the score").relative_to(ROOT))
        index = load_index()
        for entry in index['songs'][song_id]:
            if entry['voice'] == voice:
                entry['piano'] = True
        save_index(index)


def fingerprint(song, entries):
    """Hash of everything a song's built tracks depend on: its parts, title, data and this script."""
    h = hashlib.sha256()
    for path in sorted({ROOT/e['file'] for e in entries if e['voice'] != 'choir'}) + [
            ROOT/'recordings'/song['id']/'title.m4a', ROOT/'data'/f"{song['id']}.json", pathlib.Path(__file__), PIANO_NOTES]:
        h.update(path.name.encode()); h.update(path.read_bytes() if path.exists() else b'-')
    return h.hexdigest()


def built(song_id, entries):
    """The generated files a song's index entries name (play, lead, choir)."""
    files = [e['file'] for e in entries if e['voice'] == 'choir'] + [e[k] for e in entries for k in ('play', 'lead') if k in e]
    return files and all((ROOT/f).exists() for f in files)


def build(retitle=False):
    import numpy as np
    from music import load_songs
    songs = {s['id']: s for s in load_songs()}
    index = load_index()
    with tempfile.TemporaryDirectory() as tmp:
        for song_id, entries in index['songs'].items():
            song = songs[song_id]
            # Unchanged inputs and tracks already there (locally, or restored from the CI cache): skip.
            stamp, digest = ROOT/'recordings'/song_id/'.build', fingerprint(song, entries)
            if not retitle and stamp.exists() and stamp.read_text() == digest and built(song_id, entries):
                print(song_id, 'unchanged')
                continue
            for entry in entries:
                if (ROOT/entry['file']).exists():
                    entry['seconds'] = seconds(ROOT/entry['file'])
            title = spoken_title(song, ROOT/'recordings'/song_id/'title.m4a', retitle)
            parts = {e['voice']: decode(ROOT/e['file']) for e in entries if e['voice'] in PARTS}
            entries[:] = [e for e in entries if e['voice'] != 'choir']
            if len(parts) == len(PARTS) and not any('transpose' in e for e in entries):
                length = max(len(p) for p in parts.values())
                mix = sum(np.pad(p, (0, length - len(p))) for p in parts.values())
                raw = pathlib.Path(tmp)/'choir.f32'
                raw.write_bytes((mix/max(1, np.abs(mix).max())).astype(np.float32).tobytes())
                target = ROOT/'recordings'/song_id/'choir.m4a'
                # Same loudness as every part (-16 LUFS); no title, note or count-in.
                subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(RATE),
                                '-ac', '1', '-i', str(raw), *ENCODE, str(target)], check=True)
                entries.append({'voice': 'choir', 'file': target.relative_to(ROOT).as_posix(), 'seconds': seconds(target), 'built': True})
                print(target.relative_to(ROOT), f'{entries[-1]["seconds"]}s')
            for entry in entries:
                if entry['voice'] not in PARTS:
                    continue
                kinds = [('play', parts[entry['voice']])]
                if len(parts) == len(PARTS) and 'transpose' not in entry:
                    others = PIANO_OTHERS if entry.get('piano') else LEAD_OTHERS
                    kinds.append(('lead', lead_mix(parts, entry['voice'], others)))
                for kind, recording in kinds:
                    # Solo tracks skip the bars at the start and end where the voice is silent.
                    samples = track(song, entry['voice'], entry, title, recording, trim=kind == 'play')
                    raw = pathlib.Path(tmp)/'track.f32'
                    raw.write_bytes(samples.astype(np.float32).tobytes())
                    target = ROOT/'recordings'/song_id/(f'play-{entry["voice"]}.m4a' if kind == 'play' else f'play-lead-{entry["voice"]}.m4a')
                    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(RATE),
                                    '-ac', '1', '-i', str(raw), *AAC, str(target)], check=True)
                    entry[kind] = target.relative_to(ROOT).as_posix()
                    entry[f'{kind}_seconds'] = seconds(target)
                    beat, _, clicks = count_in(song)
                    print(target.relative_to(ROOT), f'{entry[f"{kind}_seconds"]}s;', clicks, f'clicks at {60/beat:.0f}/min')
            stamp.write_text(digest)
    save_index(index)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='command', required=True)
    c = commands.add_parser('convert')
    c.add_argument('input'); c.add_argument('song_id'); c.add_argument('voice'); c.add_argument('--source')
    c.add_argument('--add', help='WAV[@dB]: another render mixed into this part first (default -4 dB)')
    p = commands.add_parser('piano', help='parts played by the app piano (songs Cantai cannot sing)')
    p.add_argument('song_id')
    n = commands.add_parser('piano-notes', help='without input: write scratch/piano-notes.musicxml; '
                            'with the MuseScore WAV: store it as the starting notes')
    n.add_argument('input', nargs='?')
    b = commands.add_parser('build')
    b.add_argument('--retitle', action='store_true', help='remake the spoken titles')
    args = parser.parse_args()
    if args.command == 'convert':
        print(convert(args.input, args.song_id, args.voice, args.source, args.add).relative_to(ROOT))
    elif args.command == 'piano-notes':
        if args.input:
            store_piano_notes(args.input); print(PIANO_NOTES.relative_to(ROOT))
        else:
            (ROOT/'scratch').mkdir(exist_ok=True)
            piano_notes_score(ROOT/'scratch'/'piano-notes.musicxml'); print('scratch/piano-notes.musicxml')
    elif args.command == 'piano':
        piano(args.song_id)
    else:
        build(args.retitle)
