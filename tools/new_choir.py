"""Turn a copy of this repository into an empty app for another choir (see handoff/README.md).

    python tools/new_choir.py --nome "Coro San Marco" --voci "Donne, Uomini" --emoji ⛪ --colori azzurro --conferma

Removes the carols (songs, recordings, editions, one-off scripts), leaves one short example song and
sets name, voices, emoji, colours and lettering. Normally started from GitHub: Actions → "Nuovo coro".
It deletes files: run it only on a copy. Standard library only.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = 'archettialberto/carols'
# accent on light paper, accent on dark paper, tile and icon background, light paper, dark paper
PALETTES = {
    'rosso': ('#ad2a1f', '#ee7c66', '#7f2232', '#faf6ee', '#15120f'),
    'azzurro': ('#1f5a96', '#86b8ee', '#1d3f6e', '#f5f8fb', '#10141a'),
    'verde': ('#2b6641', '#86c79c', '#24563b', '#f6f8f1', '#111510'),
    'viola': ('#6b3a82', '#c9a0e2', '#4b2a60', '#f9f6fa', '#151118'),
    'arancio': ('#9c470c', '#f0a35a', '#8a4210', '#fdf7ec', '#17120c'),
}

# The usual names keep the carols' ids, which name the recordings and the songs' parts.
KNOWN = {'soprani': ('soprano', 'Soprano', 'treble'), 'contralti': ('alto', 'Contralto', 'treble'),
         'tenori': ('tenor', 'Tenore', 'treble-8'), 'bassi': ('bass', 'Basso', 'bass'),
         'uomini': ('uomini', 'Uomini', 'bass'), 'baritoni': ('baritoni', 'Baritono', 'bass')}
LOOKS = [('#7f2232', '🌸'), ('#8a5d17', '🌻'), ('#2c5440', '🍂'), ('#283a5e', '🌙'), ('#5a2f6b', '🍇'), ('#8a4210', '🍁'), ('#1f5a5e', '🌊'), ('#4a4a4a', '⭐')]


def swap(name, *pairs):
    """Replace text that must be there, so a change in the app cannot silently break this script."""
    path = ROOT/name
    text = path.read_text(encoding='utf-8')
    for old, new in pairs:
        if old not in text:
            raise SystemExit(f'{name}: non trovo {old!r}')
        text = text.replace(old, new)
    path.write_text(text, encoding='utf-8')


def checked_name(name, limit):
    name = ' '.join(name.replace("'", '’').split())
    if not name or len(name) > limit or re.search(r'[<>{}\\`$"&|]', name):
        raise SystemExit(f'Nome non valido: da 1 a {limit} caratteri, senza < > {{ }} \\ ` $ " & |')
    return name


def checked_emoji(emoji):
    emoji = emoji.strip()
    # Emojis that are text by default (❤️ ✝️ 🕊️) draw off-centre or black and white on some phones.
    if not emoji or len(emoji) > 8 or '\ufe0f' in emoji or unicodedata.east_asian_width(emoji[0]) != 'W':
        raise SystemExit('Questa emoji non si vede bene su tutti i telefoni. Prova: ⛪ 🎵 🎶 🙏 🔥 🌿 ⭐ 🌈 🐑 🌻')
    return emoji


def choir_voices(text):
    """The list of web/voices.js from "Donne, Uomini": ids, button letters, clefs and colours."""
    names = [checked_name(n, 20) for n in text.split(',') if n.strip()]
    if not 1 <= len(names) <= 8 or len({n.lower() for n in names}) != len(names):
        raise SystemExit('Le voci devono essere da 1 a 8, con nomi diversi, separate da virgole')
    voices = []
    for group, (ink, season) in zip(names, LOOKS):
        plain = unicodedata.normalize('NFD', group.lower()).encode('ascii', 'ignore').decode()
        slug = re.sub('[^a-z0-9]+', '-', plain).strip('-')
        known, name, clef = KNOWN.get(slug, (slug, group, 'treble'))
        if not known or known in ('all', 'choir', 'tenor-bass', 'title') or known.startswith('lead-') or known in [v['id'] for v in voices]:
            raise SystemExit(f'Nome di voce non utilizzabile: {group}')
        voices.append(dict(id=known, name=name, group=group, key='', clef=clef, ink=ink, season=season))
    for voice in voices:  # one letter if it tells the voices apart, else the number ("Voce 1") or two or more letters
        others = [v['group'].lower() for v in voices if v is not voice]
        number = re.search(r'\d+$', voice['group'])
        size = next((n for n in range(1, 21) if not any(o[:n] == voice['group'].lower()[:n] for o in others)), 20)
        voice['key'] = number[0] if number and size > 1 else voice['group'][:size].capitalize()
    return voices


def example_song(voices):
    """The four-part example set for these voices: bass clefs take its low lines, the others its high ones."""
    song = json.loads((ROOT/'handoff'/'kit'/'canto-di-prova.json').read_text(encoding='utf-8'))
    high, low = ['soprano', 'alto', 'tenor'], ['bass', 'tenor']
    parts, used = {}, set()
    for voice in voices:
        line = next((l for l in (low if voice['clef'] == 'bass' else high) if l not in used), None)
        if line:
            used.add(line)
            parts[voice['id']] = song['parts'][line]
    song['parts'] = parts
    return song


def clean(voices):
    for folder in ('songs', 'exports', 'recordings', 'volantino', 'concerto', 'data', 'tests', 'scratch', 'site', 'web/scores'):
        for path in (ROOT/folder).glob('*'):
            if path.name == 'piano-notes.m4a':
                continue
            shutil.rmtree(path) if path.is_dir() else path.unlink()
    for path in [*(ROOT/'sources'/'scripts').glob('make_*.py'), ROOT/'tools'/'render_scans.py', ROOT/'notes.md', ROOT/'PROCESSING.md',
                 ROOT/'sources'/'README.md']:
        path.unlink(missing_ok=True)
    for folder in ('data', 'tests', 'recordings'):
        (ROOT/folder).mkdir(exist_ok=True)
    kit = ROOT/'handoff'/'kit'
    (ROOT/'data'/'canto-di-prova.json').write_text(json.dumps(example_song(voices), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    listed = re.sub(r'(?<=CHOIR_VOICES = \[\n).*(?=\n\];)', lambda _: ',\n'.join('  ' + json.dumps(v, ensure_ascii=False) for v in voices),
                    (ROOT/'web'/'voices.js').read_text(encoding='utf-8'), flags=re.S)
    (ROOT/'web'/'voices.js').write_text(listed, encoding='utf-8')
    shutil.copy(kit/'test_songs.py', ROOT/'tests')
    (ROOT/'recordings'/'index.json').write_text('{"songs": {}}\n')
    shutil.copy(ROOT/'handoff'/'AGENTE.md', ROOT/'AGENTS.md')


def dress(name, short, emoji, colours, lettering, snow):
    light, dark, tile, paper, night = PALETTES[colours]
    shown = html.escape(name)
    swap('web/index.html', ('Christmas Carol Choir', shown), ('"Carol Choir"', f'"{html.escape(short)}"'), ('🎄', emoji),
         ('prova le voci SATB dei canti di Natale', 'prova le voci dei canti del coro'), ('#faf6ee', paper))
    if not snow:
        swap('web/index.html', ('  <script src="snow.js" defer></script>\n', ''))
    swap('web/manifest.webmanifest', ('Christmas Carol Choir', name), ('"Carol Choir"', f'"{short}"'),
         ('Prova le voci SATB dei canti di Natale.', 'Prova le voci dei canti del coro.'), ('#faf6ee', paper))
    swap('web/player.js', ('Christmas Carol Choir', name))
    swap('web/playlist.js', ('Christmas Carol Choir', name))
    swap('web/i18n.js', ("albumChoir:'Christmas Carols'", "albumChoir:'Tutti i canti'"))
    swap('web/sw.js', ('carol-choir', 'coro-' + (re.sub('[^a-z0-9]+', '-', name.lower()).strip('-') or 'app')))
    swap('web/ui.js', ("choir:'🎄'", f"choir:'{emoji}'"), ('>Christmas<', '>Tutti<'), ('>Carols<', '>i canti<'), ("choir:'#1e1a16'", f"choir:'{tile}'"))
    swap('web/appearance.js', ('#faf6ee', paper), ('#15120f', night))
    swap('web/style.css', ('--rubric:#ad2a1f', f'--rubric:{light}'), ('--rubric:#ee7c66', f'--rubric:{dark}'), ('#24563b', tile),
         ('--paper:#faf6ee', f'--paper:{paper}'), ('--paper:#15120f', f'--paper:{night}'), ('Christmas Carol Choir', name.replace('*/', '')))
    if lettering == 'moderno':
        swap('web/style.css', ("--display:'IM Fell English', Georgia, serif; --text:'EB Garamond', Georgia, serif;",
                               '--display:var(--ui); --text:var(--ui);'))
        swap('web/ui.js', ("font-family:'IM Fell English',Georgia,serif", 'font-family:system-ui,sans-serif'))
    swap('web/icons/icon.svg', ('#24563b', tile), ('🎄', emoji))
    swap('app.py', ('Christmas Carol Choir', name))
    swap('tools/digital_score.py', ('Christmas Carol Choir', shown))
    swap('tools/recordings.py', ("DEFAULT_TITLE_VOICE = 'en_GB-alba-medium'", "DEFAULT_TITLE_VOICE = 'it_IT-paola-medium'"))
    music = ROOT/'music.py'
    text, count = re.subn(r'SONG_ORDER = \[.*?\]', 'SONG_ORDER = []', music.read_text(encoding='utf-8'), flags=re.S)
    assert count == 1
    music.write_text(text, encoding='utf-8')
    readme = (ROOT/'handoff'/'kit'/'README.md').read_text(encoding='utf-8')
    (ROOT/'README.md').write_text(readme.replace('NOME DEL CORO', name), encoding='utf-8')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--nome', required=True)
    p.add_argument('--nome-breve', default='', help="nome sotto l'icona del telefono (massimo 14 caratteri)")
    p.add_argument('--voci', default='Soprani, Contralti, Tenori, Bassi', help='da 1 a 8 voci, dalla più acuta, separate da virgole')
    p.add_argument('--emoji', default='🎵')
    p.add_argument('--colori', choices=PALETTES, default='azzurro')
    p.add_argument('--carattere', choices=('classico', 'moderno'), default='classico')
    p.add_argument('--neve', choices=('no', 'si'), default='no')
    p.add_argument('--conferma', action='store_true', help='necessario: cancella i canti di questa copia')
    a = p.parse_args()
    name = checked_name(a.nome, 40)
    short = checked_name(a.nome_breve or name[:14], 14)
    emoji = checked_emoji(a.emoji)
    voices = choir_voices(a.voci)
    if not a.conferma:
        raise SystemExit('Questo comando cancella i canti presenti: aggiungi --conferma, e usalo solo su una copia.')
    origin = subprocess.run(['git', '-C', str(ROOT), 'remote', 'get-url', 'origin'], capture_output=True, text=True).stdout
    if ORIGINAL in origin or os.environ.get('GITHUB_REPOSITORY') == ORIGINAL:
        raise SystemExit('Questa è la repository originale dei carols: lavora su una copia.')
    if not (ROOT/'data'/'the-first-nowell.json').exists():
        raise SystemExit('Questa copia è già stata preparata: per cambiare aspetto segui handoff/3-aspetto.md.')
    clean(voices)
    dress(name, short, emoji, a.colori, a.carattere, a.neve == 'si')
    print(f'{emoji} {name}: pronta, con un canto di prova. Voci: ' + ', '.join(f"{v['group']} ({v['id']})" for v in voices))


if __name__ == '__main__':
    main()
