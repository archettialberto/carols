"""Make whatever a song still lacks before publishing, so adding a song is adding one JSON file.

    python tools/fill_missing.py --needs    # pdf=true/false and titles=true/false, for the Pages workflow
    python tools/fill_missing.py            # make it

- voices rendered elsewhere and uploaded as recordings/<song-id>/<voice>.flac (or wav, mp3, ogg);
- piano parts for every voice without a recording (the default sound: no singing synthesizer needed);
- the printable PDF editions.
Songs that already have everything are left alone. Needs ffmpeg, numpy and, for PDFs, Playwright.
"""
import subprocess
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from music import ROOT, load_songs, song_voices
from tools import recordings

UPLOADS = ('.flac', '.wav', '.mp3', '.ogg')


def missing_pdfs(songs):
    return [s['id'] for s in songs if not (ROOT/'exports'/f"{s['id']}-digital.pdf").exists()]


def main():
    songs = [s for s in load_songs() if not s.get('hidden')]
    if '--needs' in sys.argv:
        titles = any(not (ROOT/'recordings'/s['id']/'title.m4a').exists() for s in songs)
        print(f'pdf={str(bool(missing_pdfs(songs))).lower()}\ntitles={str(titles).lower()}')
        return
    for song in songs:
        known = lambda: {e['voice'] for e in recordings.load_index()['songs'].get(song['id'], [])}
        for voice in song_voices(song):
            upload = next((p for p in sorted((ROOT/'recordings'/song['id']).glob(f'{voice}.*')) if p.suffix.lower() in UPLOADS), None)
            if upload and voice not in known():
                print(recordings.convert(upload, song['id'], voice, 'uploaded').relative_to(ROOT))
        left = [v for v in song_voices(song) if v not in known()]
        if left:
            recordings.piano(song['id'], left)
    if missing_pdfs(songs):
        (ROOT/'exports').mkdir(exist_ok=True)
        subprocess.run([sys.executable, str(ROOT/'tools'/'digital_score.py'), '--pdf'], check=True)


if __name__ == '__main__':
    main()
