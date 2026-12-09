"""Build data/astro-del-ciel.json: Astro del ciel (Stille Nacht), SSATB a cappella, B♭ major, 3/4.
Source: the user's two phone photos of a typeset "Stille Nacht – Versione 2004" (songs/Astro del
ciel - 1.jpg, - 2.jpg), five staves (Soprano I, Soprano II, Contralto, Tenor in treble-8 clef,
Bass), 24 bars, no printed words: both stanzas are handwritten under the staves. Pitches were read
from the photos with staff-line rectification and column probes (scratch tools), then checked bar
by bar against the harmony; doubtful readings are listed in review_notes.

Voice mapping (user choice, 2026-12-09): Soprano II (the melody) is the app's soprano; Soprano I,
a descant that enters a bar later and echoes the tune an octave higher, is kept as an extra part
(`descant`) that only the MusicXML exports carry, for a separate Cantai render. It sings the
melody's words fitted to its own notes (user choice)."""
from song_kit import crop_photo_systems, save_song, slot_lyrics, syllabify

P1, P2 = 'songs/Astro del ciel - 1.jpg', 'songs/Astro del ciel - 2.jpg'
parts = {
    'soprano': [  # Soprano II: the melody
        'F4:1.5 G4:0.5 F4:1', 'D4:3', 'F4:1.5 G4:0.5 F4:1', 'D4:3', 'C5:2 C5:1', 'A4:2 A4:1',
        'Bb4:2 Bb4:1', 'F4:3', 'G4:2 G4:1', 'Bb4:1.5 A4:0.5 G4:1', 'F4:1.5 G4:0.5 F4:1', 'D4:3',
        'G4:2 G4:1', 'Bb4:1.5 A4:0.5 G4:1', 'F4:1.5 G4:0.5 F4:1', 'D4:3', 'C5:2 C5:1',
        'Eb5:1.5 C5:0.5 A4:1', 'Bb4:3', 'D5:3', 'Bb4:1.5 F4:0.5 D4:1', 'F4:1.5 Eb4:0.5 C4:1', 'Bb3:3'],
    'alto': [
        'D4:1.5 Eb4:0.5 D4:1', 'Bb3:3', 'D4:1.5 Eb4:0.5 D4:1', 'Bb3:3', 'G4:2 F4:1', 'Eb4:2 Eb4:1',
        'F4:2 Eb4:1', 'D4:3', 'Eb4:2 Eb4:1', 'G4:1.5 F4:0.5 Eb4:1', 'D4:1.5 Eb4:0.5 D4:1', 'Bb3:3',
        'Eb4:2 Eb4:1', 'G4:1.5 F4:0.5 Eb4:1', 'D4:1.5 Eb4:0.5 D4:1', 'Bb3:3', 'Eb4:2 Eb4:1',
        'C4:1.5 F4:0.5 Eb4:1', 'D4:3', 'C4:2 Bb3:1', 'D4:1.5 D4:0.5 Bb3:1', 'C4:1.5 C4:0.5 A3:1', 'F3:3'],
    'tenor': [  # sounding pitch (treble clef with 8 below)
        'Bb3:1.5 Bb3:0.5 Bb3:1', 'F3:3', 'Bb3:1.5 Bb3:0.5 Bb3:1', 'F3:3', 'Eb4:2 Eb4:1', 'Eb4:1 D4:1 C4:1',
        'D4:2 C4:1', 'C4:2 Bb3:1', 'Eb3:2 Eb3:1', 'Eb3:1.5 Eb3:0.5 Bb3:1', 'Bb3:1.5 Bb3:0.5 Bb3:1', 'F3:3',
        'Eb3:2 Eb3:1', 'Eb3:1.5 Eb3:0.5 Bb3:1', 'Bb3:1.5 Bb3:0.5 Bb3:1', 'F3:3', 'G3:2 G3:1',
        'Bb3:1.5 A3:0.5 F3:1', 'F3:3~', 'F3:2 F3:1', 'F3:1.5 F3:0.5 F3:1', 'A3:1.5 A3:0.5 A3:1', 'D3:3'],
    'bass': [
        'R:3', 'R:1 Bb2:1 Bb2:1', 'Bb2:3', 'Bb2:1 Bb2:1 Bb2:1', 'C3:2 C3:1', 'F3:3',
        'F3:2 F3:1', 'Bb2:3', 'Eb3:2 Eb3:1', 'Eb3:1.5 Eb3:0.5 Eb3:1', 'Bb2:1.5 Bb2:0.5 Bb2:1', 'Bb2:3',
        'Bb2:2 Eb3:1', 'Eb3:1.5 Eb3:0.5 Eb3:1', 'Bb2:1.5 Bb2:0.5 Bb2:1', 'Bb2:3', 'Eb3:2 D3:1',
        'C3:1.5 C3:0.5 C3:1', 'D3:2 C3:1', 'Bb2:3', 'F3:1.5 F3:0.5 F3:1', 'F2:1.5 F2:0.5 F2:1', 'Bb2:3'],
}
descant = [  # Soprano I, as sung: bar 18's printed half note E♭5 is split so each syllable has a note
    'R:3', 'F5:1.5 G5:0.5 F5:1', 'D5:3', 'F5:1.5 G5:0.5 F5:1', 'D5:3', 'C5:1 D5:1 Eb5:1',
    'D5:3', 'F5:1 Eb5:1 D5:1', 'Bb4:2 Eb5:1', 'G5:1.5 F5:0.5 Eb5:1', 'D5:3', 'F5:1 Eb5:1 D5:1',
    'Bb4:2 Eb5:1', 'G5:1.5 F5:0.5 Eb5:1', 'D5:3', 'F4:1 Bb4:1 D5:1', 'C5:2 C5:1',
    'Eb5:1 Eb5:1 C5:1', 'D5:3', 'F5:3', 'R:3', 'F5:1.5 G5:0.5 Eb5:1', 'D5:3']
COUNT = len(parts['soprano'])

# Both stanzas as handwritten on the photos (47 syllables each, one per melody note); ‿ joins
# two vowels sung on one note.
STANZAS = [
    'A-stro del ciel, Par-gol di-vin, mi-te‿A-gnel-lo Re-den-tor! Tu che‿i Va-ti da lun-gi so-gnar, '
    'tu che‿an-ge-li-che vo-ci‿an-nun-ziar, lu-ce do-na‿al-le men-ti, pa-ce in-fon-di nel cuor!',
    'San-to Na-tal, fe-sta d’a-mor, di pu-rez-za‿e di bon-tà. All’-an-nun-cio che‿è na-to‿il Si-gnor '
    'so-no‿ac-cor-si‿al-la grot-ta‿i pa-stor. Al-le-lu-ja‿al-le-lu-ja, vi-va‿il Bam-bi-no Ge-sù!',
]
SYLLABLES = [syllabify(s) for s in STANZAS]
assert all(len(s) == 47 for s in SYLLABLES), [len(s) for s in SYLLABLES]


def onset_slots(bars):
    """(measure, beat, syllable index): one syllable per note onset, in order."""
    from song_kit import onsets
    slots, previous_tie = [], False
    for m, bar in enumerate(bars, 1):
        at = 0
        for token in bar.split():
            pitch, rest = token.split(':')
            if pitch != 'R' and not previous_tie:
                slots.append((m, at, len(slots)))
            previous_tie = rest.endswith('~')
            at += float(rest.rstrip('~'))
    return slots


melody = onset_slots(parts['soprano'])
assert len(melody) == 47
by_index = {i: (m, b) for m, b, i in melody}


def follow(overrides):
    """The melody's slots, with {syllable index: (measure, beat)} moved."""
    return [(*overrides.get(i, by_index[i]), i) for i in range(47)]


slots = {
    'soprano': melody,
    # "men-ti": the altos hold "men" into bar 20 (C4) and sing "ti" on the quarter B♭3.
    'alto': follow({39: (20, 2)}),
    # "Men-ti": the tenors' F3 is tied into bar 20; "ti" on its third beat.
    'tenor': follow({39: (20, 2)}),
    # The basses enter on "del ciel" a bar after the tune and stay a bar behind it to "Re-den-tor";
    # "del", "Mi-" and "den-" are each held over two notes. From bar 9 they sing with the melody.
    'bass': [(2, 1, 2), (3, 0, 3), (4, 0, 8), (4, 2, 9), (5, 0, 10), (5, 2, 11), (6, 0, 12), (7, 0, 13),
             (8, 0, 14)] + [s for s in melody if s[2] >= 15],
}
# Soprano I: the same words fitted to its notes (it skips "pa-ce in-" while resting in bar 21).
descant_slots = [
    (2, 0, 0), (2, 1.5, 1), (2, 2, 2), (3, 0, 3), (4, 0, 4), (4, 1.5, 5), (4, 2, 6), (5, 0, 7),
    (6, 0, 8), (6, 1, 9), (6, 2, 10), (7, 0, 11), (8, 0, 12), (8, 1, 13), (8, 2, 14), (9, 0, 15),
    (9, 2, 16), (10, 0, 17), (10, 1.5, 18), (10, 2, 19), (11, 0, 20), (12, 0, 21), (12, 1, 22),
    (12, 2, 23), (13, 0, 24), (13, 2, 25), (14, 0, 26), (14, 1.5, 27), (14, 2, 28), (15, 0, 29),
    (16, 0, 30), (16, 1, 31), (16, 2, 32), (17, 0, 33), (17, 2, 34), (18, 0, 35), (18, 1, 36),
    (18, 2, 37), (19, 0, 38), (20, 0, 39), (22, 0, 43), (22, 1.5, 44), (22, 2, 45), (23, 0, 46)]

verses = [{'number': n, 'title': f'Strofa {n}',
           'lyrics': {v: slot_lyrics(slots[v], SYLLABLES[n - 1], COUNT) for v in parts}}
          for n in (1, 2)]

systems = crop_photo_systems('astro-del-ciel', [
    (P1, 6, (130, 215, 1040, 850)), (P1, 6, (130, 930, 1040, 1610)),
    (P2, 6, (130, 380, 1060, 1000)), (P2, 5, (130, 1095, 1075, 1780))])

song = {
    'id': 'astro-del-ciel', 'title': 'Astro del ciel', 'emoji': '⭐',
    'composer': 'Franz Xaver Gruber (Stille Nacht)', 'arranger': '“Versione 2004” (unknown arranger)',
    'meter': [3, 4], 'key_fifths': -2, 'tempo': 88,
    'source_pdf': P1,
    'sources': [{'description': 'User’s phone photos (two pages) of a typeset SSATB “Stille Nacht – Versione 2004”, with handwritten Italian words.'}],
    'review_notes': [
        'Transcribed from two blurred phone photos: staff lines were straightened and each notehead’s position measured against the local lines, then every bar was checked against the harmony. Not an authoritative edition: please check the doubtful readings below with the paper copy.',
        'Five printed parts. Soprano II (the melody) is the app’s soprano; Soprano I (descant) is kept as `descant` and only appears in the MusicXML export, for a separate Cantai render (user choice, 2026-12-09).',
        'The printed score has no words; both stanzas are handwritten under Soprano II, Alto, Tenor and Bass and are used as written (“voci annunziar”, “nel cuor”). Stanza 2 ends “vi-va‿il Bam-bi-no Ge-sù” on the seven notes of “pace infondi nel cuor”, as handwritten (“va il” on one note).',
        'Soprano I has no words: it sings the melody’s words fitted to its notes (user choice), skipping “pace in-” in its rest bar 21; its bar-18 half note E♭5 is split into two quarters so “do-na al-le” has a note per syllable.',
        'Soprano I bar 6 lies next to a glare on page 1; the three noteheads, rechecked enlarged, read C5 D5 E♭5.',
        'Printed rhythm errors corrected: bar 6 Soprano II and Alto print a dotted half plus a quarter (read as half + quarter, like the other parts); bar 21 Tenor and Bass print a half and two quarters (read as dotted quarter, eighth, quarter, the rhythm of “Pa-ce in-” in the other parts); bar 23 Soprano I prints a dotted half D5 followed by a stray rest (read as a dotted half).',
        'The bass enters in bar 2 on “del ciel” and sings “Mi-te A-gnel-lo Re-den-tor” a bar behind the tune (bars 4–8), as handwritten; “del”, “Mi-” and “den-” are each held over two notes.',
        'The printed last bar 24 (rests in every part) is left out: data has 23 bars. Handwritten fingering-like numbers (2, 3) over the bass are rehearsal marks and are ignored.',
        'No tempo is printed: quarter = 88 at the user’s request (2026-12-09).',
    ],
    'parts': parts, 'playback': [{'measure': m} for m in range(1, COUNT + 1)],
    'systems': systems, 'verses': verses,
    'staff_bands': {'soprano': [.2, .4], 'alto': [.4, .6], 'tenor': [.6, .8], 'bass': [.8, 1]},
    'descant': {'name': 'Soprano I', 'parts': descant,
                'lyrics': {str(n): slot_lyrics(descant_slots, SYLLABLES[n - 1], COUNT) for n in (1, 2)}},
    'compact': {},
}

save_song(song)
