"""The kit for other choirs (handoff/) must keep working as the app changes."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from music import ROOT, VOICES, load_songs, performance
from tools.export import musicxml
from tools.import_musicxml import convert
from tools.new_choir import PALETTES, choir_voices


def contrast(a, b):
    def light(colour):
        rgb = [int(colour[i:i + 2], 16)/255 for i in (1, 3, 5)]
        return sum(w*(c/12.92 if c <= .04045 else ((c + .055)/1.055)**2.4) for w, c in zip((.2126, .7152, .0722), rgb))
    high, low = sorted((light(a), light(b)), reverse=True)
    return (high + .05)/(low + .05)


class NewChoirTest(unittest.TestCase):
    def test_a_copy_becomes_an_empty_app(self):
        for letters, snow, voices, ids in (('classico', 'no', 'Donne, Uomini', ['donne', 'uomini']), ('moderno', 'si', 'Tutti', ['tutti']),
                                           ('classico', 'no', 'Soprani, Contralti, Tenori, Bassi', ['soprano', 'alto', 'tenor', 'bass'])):
            with tempfile.TemporaryDirectory() as tmp:
                copy = Path(tmp)/'coro'
                shutil.copytree(ROOT, copy, ignore=lambda folder, names: [n for n in names if (n.startswith('.') and n != '.github')
                                or n in ('songs', 'exports', 'recordings', 'volantino', 'concerto', 'site', 'scratch', 'scores', '__pycache__')])
                run = lambda *args: subprocess.run([sys.executable, *args], cwd=copy, capture_output=True, text=True,
                                                   env={'PATH': '/usr/bin:/bin', 'PYTHONUTF8': '1'})
                command = ['tools/new_choir.py', '--nome', "Coro dell'Angelo", '--emoji', '⛪', '--voci', voices, '--carattere', letters, '--neve', snow]
                self.assertNotEqual(run(*command).returncode, 0)  # needs --conferma
                self.assertTrue((copy/'data'/'the-first-nowell.json').exists())
                done = run(*command, '--conferma')
                self.assertEqual(done.returncode, 0, done.stderr)
                self.assertEqual([p.name for p in (copy/'data').iterdir()], ['canto-di-prova.json'])
                self.assertEqual(list(json.loads((copy/'data'/'canto-di-prova.json').read_text())['parts']), ids)
                for path in (copy/'web').glob('*.*'):
                    if path.suffix != '.svg':
                        self.assertIsNone(re.search('Carol Choir|>Christmas|🎄', path.read_text()), path.name)
                self.assertIn('Coro dell’Angelo', (copy/'web'/'index.html').read_text())
                checks = run('-m', 'unittest', 'discover', '-s', 'tests')
                self.assertEqual(checks.returncode, 0, checks.stderr)
                self.assertEqual(run('tools/fill_missing.py', '--needs').stdout, 'pdf=true\ntitles=true\n')
                self.assertNotEqual(run(*command, '--conferma').returncode, 0)  # never twice

    def test_voice_buttons_tell_the_voices_apart(self):
        keys = lambda text: [v['key'] for v in choir_voices(text)]
        self.assertEqual(keys('Soprani, Contralti, Tenori, Bassi'), ['S', 'C', 'T', 'B'])
        self.assertEqual(keys('Voce 1, Voce 2, Voce 3'), ['1', '2', '3'])
        self.assertEqual(keys('Mezzi, Maschi'), ['Me', 'Ma'])
        for wrong in ('', 'A, a', 'Title', ','.join('abcdefghi')):
            with self.assertRaises(SystemExit): choir_voices(wrong)

    def test_palettes_are_readable(self):
        for name, (light, dark, tile, paper, night) in PALETTES.items():
            self.assertGreaterEqual(contrast(light, paper), 4.5, name)
            self.assertGreaterEqual(contrast(dark, night), 4.5, name)
            self.assertGreaterEqual(contrast(tile, '#fbf3df'), 4.5, name)

    def test_nothing_is_missing_here(self):
        out = subprocess.run([sys.executable, str(ROOT/'tools'/'fill_missing.py'), '--needs'], capture_output=True, text=True).stdout
        self.assertEqual(out, 'pdf=false\ntitles=false\n')


class ImportTest(unittest.TestCase):
    def test_exported_scores_come_back_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'song.musicxml'
            for song in load_songs():
                song.pop('descant', None)
                song.pop('backing_track', None)
                number = song['verses'][0]['number']
                path.write_bytes(musicxml(song, number))
                before, after = performance(song, number), performance(convert(path, song['id'], song['title']))
                for voice in VOICES:
                    notes = lambda p: [(e['start'], e['duration'], e['midi']) for e in p['events'][voice]]
                    self.assertEqual(notes(before), notes(after), song['id'])

    def test_one_melody_repeats_and_stanzas(self):
        """A unison song from a lead sheet: a pickup, two endings, then two stanzas with a shared refrain."""
        note = lambda step, length, words='': (f'<note><pitch><step>{step}</step><octave>4</octave></pitch><duration>{length}</duration>'
                                              + ''.join(f'<lyric number="{n}"><syllabic>single</syllabic><text>{w}</text></lyric>' for n, w in enumerate(words.split(), 1)) + '</note>')
        head = '<attributes><divisions>1</divisions><key><fifths>0</fifths></key><time><beats>4</beats><beat-type>4</beat-type></time></attributes>'
        wrap = lambda bars: ('<score-partwise><part-list><score-part id="P1"><part-name>Voce</part-name></score-part></part-list><part id="P1">'
                             + ''.join(f'<measure number="{i}">{b}</measure>' for i, b in enumerate(bars)) + '</part></score-partwise>')
        end = lambda n, back='': f'<barline location="left"><ending number="{n}" type="start"/></barline>' + note('E', 4, 'e') + back
        back = '<barline location="right"><repeat direction="backward"/></barline>'
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'song.musicxml'
            path.write_text(wrap([head + note('G', 1, 'O'), '<barline location="left"><repeat direction="forward"/></barline>' + note('C', 4, 'la'), end(1, back), end(2)]))
            song = convert(path, 'x', 'X', voices='soprano=1,bass=1:-12')
            self.assertEqual(list(song['parts']), ['soprano', 'bass'])
            self.assertEqual([p['measure'] for p in song['playback']], [1, 2, 3, 2, 4])
            self.assertEqual(song['measure_beats'], [1, 4, 4, 4])
            self.assertEqual(song['parts']['bass'][0], 'G3:1')
            path.write_text(wrap([head + note('C', 4, '1.uno 2.due'), note('D', 4, 'coro')]))
            song = convert(path, 'x', 'X')
            self.assertEqual([v['lyrics']['soprano'] for v in song['verses']], [['0:uno', '0:coro'], ['0:due', '0:coro']])


if __name__ == '__main__':
    unittest.main()
