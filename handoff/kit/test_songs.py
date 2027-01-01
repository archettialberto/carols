"""Checks run before every publication: a song with a mistake stops here, with the reason."""
import json
import re
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from music import ROOT, performance, public, validate
from tools.compact_score import compact_score


class SongsTest(unittest.TestCase):
    def test_every_song(self):
        files = sorted((ROOT/'data').glob('*.json'))
        self.assertTrue(files, 'La cartella data/ è vuota: serve almeno un canto')
        for path in files:
            with self.subTest(canto=path.name):
                song = json.loads(path.read_text(encoding='utf-8'))
                self.assertEqual(song['id'], path.stem, '"id" deve essere uguale al nome del file')
                self.assertRegex(song['id'], re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$'), 'id: solo minuscole, cifre e trattini')
                validate(song)
                events = performance(song, 'all')['events']
                for voice in song['parts']:
                    self.assertTrue(events[voice], f'{voice}: nessuna nota. Se la voce non canta, toglila da "parts"')
                compact_score(song)
                public(song)


if __name__ == '__main__':
    unittest.main()
