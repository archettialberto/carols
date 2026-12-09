"""Build data/venite-fedeli.json (Italian) and data/adeste-fideles.json (Latin, same notes): Venite fedeli (Adeste fideles), SATB, G major, 4/4.
Source: the user's three phone photos of Edizioni Carrara n. 3794 (songs/Venite fedeli - 1..3.jpg):
"Venite fedeli (Adeste fideles)", Italian words by F. Filisetti, "Melodia irlandese del 1746",
Moderato (quarter = 76), four choir staves (tenor in treble-8 clef) and an organ part ad libitum
(not transcribed: sung a cappella). Stanza 1 is printed under the notes, stanzas 2-4 below the
music. Pitches were read from the photos with staff-line rectification and column probes (scratch
tools) and checked bar by bar against the harmony; doubtful readings are listed in review_notes.

Data measure 1 is the quarter-note pickup, so printed bar n is data measure n + 1."""
from song_kit import crop_photo_systems, save_song, slot_lyrics, syllabify

P = [f'songs/Venite fedeli - {i}.jpg' for i in (1, 2, 3)]
parts = {
    'soprano': [
        'G4:1', 'G4:2 D4:1 G4:1', 'A4:1 F#4:1 D4:2', 'B4:1 A4:1 B4:1 C5:1', 'B4:2 A4:1 G4:1',
        'G4:2 F#4:1 E4:1', 'F#4:1 G4:1 A4:1 B4:0.5 G4:0.5', 'F#4:2 E4:1~ E4:0.5 D4:0.5', 'D4:4',
        'D5:2 C5:1 B4:1', 'C5:2 B4:2', 'A4:1 B4:1 G4:1 A4:1', 'F#4:1 E4:1 D4:1 G4:1',
        'G4:1 F#4:1 G4:1 A4:1', 'G4:2 D4:1 B4:1', 'B4:1 A4:1 B4:1 C5:1', 'B4:2 A4:1 B4:1',
        'C5:1 B4:1 A4:1 G4:1', 'F#4:2 G4:1 C5:1', 'B4:2 A4:1~ A4:0.5 G4:0.5', 'G4:2~ G4:1 R:1'],
    'alto': [
        'R:1', 'R:4', 'R:4', 'D4:1 D4:1 D4:1 G4:1', 'G4:2 F#4:1 D4:1',
        'B3:1 C#4:1 D4:1 C#4:1', 'D4:2 D4:1 D4:1', 'D4:2 C#4:2', 'D4:4',
        'G4:2 G4:1 G4:1', 'G4:1 F#4:1 G4:2', 'F#4:1 F#4:1 E4:1 E4:1', 'D4:1 C#4:1 D4:1 R:1',
        'R:4', 'R:2 R:1 G4:1', 'G4:1 F#4:1 G4:1 E4:1', 'G4:2 F#4:1 G#4:1',
        'A4:1 G#4:1 E4:1 E4:1', 'D4:2 D4:1 E4:1', 'D4:2 C4:1~ C4:0.5 B3:0.5', 'B3:2~ B3:1 R:1'],
    'tenor': [  # sounding pitch (treble clef with 8 below)
        'G3:1', 'G3:1 A3:1 B3:1 G3:1', 'F#3:1 A3:1 F#3:2', 'R:4', 'R:2 R:1 G3:1',
        'G3:2 A3:1 A3:1', 'A3:2 A3:1 D4:0.5 B3:0.5', 'A3:2 G3:2', 'F#3:4',
        'D4:2 D4:1 D4:1', 'D4:2 D4:2', 'D4:1 D4:1 B3:1 A3:1', 'A3:1 G3:1 F#3:1 D4:1',
        'D4:1 D4:1 D4:1 E4:1', 'D4:1 C4:1 B3:1 D4:1', 'D4:1 D4:1 D4:1 D4:1', 'D4:1 C#4:1 D4:1 D4:1',
        'E4:1 D4:1 C4:1 B3:1', 'A3:2 G3:1 G3:1', 'G3:2 F#3:2', 'G3:2~ G3:1 R:1'],
    'bass': [
        'G3:1', 'G3:2 G3:1 G3:1', 'D3:2 D3:2', 'G3:1 F#3:1 G3:1 E3:1', 'D3:2 D3:1 B2:1',
        'E3:2 D3:1 A2:1', 'D3:1 E3:1 F#3:1 G3:1', 'A3:2 A2:2', 'D3:4',
        'B3:2 A3:1 G3:1', 'A3:2 G3:2', 'D3:1 B2:1 E3:1 C#3:1', 'D3:2 D3:1 B3:1',
        'B3:1 A3:1 B3:1 C4:1', 'B3:1 A3:1 G3:1 R:1', 'R:4', 'R:2 R:1 B2:1',
        'A2:1 B2:1 C3:1 C#3:1', 'D3:1 C3:1 B2:1 A2:1', 'D3:2 D3:2', 'G2:2~ G2:1 R:1'],
}
COUNT = len(parts['soprano'])

# Stanza 1 printed under the notes; 2-4 below the music; the refrain is printed once ("R) Venite,
# adoriamo il Re del ciel!") and sung after every stanza. ‿ joins two vowels sung on one note.
REFRAIN = 'Ve-ni-te, a-do-ria-mo, ve-ni-te, a-do-ria-mo, ve-ni-te, a-do-ria-mo il Re del ciel!'
STANZAS = [
    'Ve-ni-te, fe-de-li, lie-ti‿ed e-sul-tan-ti; ve-ni-te, ve-ni-te in Be-tle-em. '
    'Na-to ve-dre-te Cri-sto Re-den-to-re.',
    'La-scia-ro-no‿il greg-ge gli‿u-mi-li pa-sto-ri; con sem-pli-ce fe-de ac-cor-se-ro. '
    'Lie-ti‿e fe-stan-ti‿an-che noi a-do-ria-mo.',
    'Il vi-vo splen-do-re del-l’e-ter-no Pa-dre si ve-la di car-ne in Be-tle-em. '
    'Di-o Bam-bi-no nel-le fa-sce‿av-vol-to.',
    'Va-gi-sce tre-man-te so-pra po-co fie-no il Re del-la glo-ria in Be-tle-em. '
    'Lui che ci a-ma, an-che noi a-mia-mo.',
]
# The Latin text (Adeste fideles), as printed: stanza 1 as a second line under the notes, 2-4 below
# the music, the refrain "R) Venite adoremus Dominum!".
LATIN_REFRAIN = 'Ve-ni-te a-do-re-mus, ve-ni-te a-do-re-mus, ve-ni-te a-do-re-mus Do-mi-num!'
LATIN = [
    'A-de-ste fi-de-les, lae-ti tri-um-phan-tes; ve-ni-te, ve-ni-te in Beth-le-em. '
    'Na-tum vi-de-te Re-gem an-ge-lo-rum.',
    'En, gre-ge re-lic-to, hu-mi-les ad cu-nas vo-ca-ti pa-sto-res ad-pro-pe-rant; '
    'et nos o-van-ti gra-du fe-sti-ne-mus.',
    'Ae-ter-ni Pa-ren-tis splen-do-rem ae-ter-num ve-la-tum sub car-ne vi-de-bi-mus; '
    'De-um in-fan-tem, pan-nis in-vo-lu-tum.',
    'Er-go qui na-tus di-e ho-di-er-na, Je-su, ti-bi sit glo-ri-a, '
    'Pa-tris Ae-ter-ni Ver-bum ca-ro fac-tum.',
]
# Melody slots (indices below) a Latin stanza leaves to the previous syllable. The printed underlay
# puts "Do-" on the C of "il", but the choir holds "mus" over that C and sings "Do-mi-num" on the
# falling notes (user choice, 2026-12-09): "Do-" on "Re" (bar 19 beat 1), "mi-" on its beat 3 in every
# part (LATIN_MOVE), "num" on the last bar.
# Stanza 4 has no underlay and fewer syllables: "na" also takes the A of "ti", "glo-" the eighths of
# "in", "ri-" the D eighth of "tle" ("Je-su, ti-bi sit glo-ri-a").
LATIN_SKIP = {1: {54}, 2: {54}, 3: {54}, 4: {11, 18, 20, 54}}
LATIN_MOVE = {56: 2}  # melody slot → beat


def onset_beats(bar):
    """Beats where a new (not tied-over) note starts, plus the tie state carried out of the bar."""
    out, at, tied = [], 0, False
    for token in bar.split():
        pitch, rest = token.split(':')
        if pitch != 'R' and not tied:
            out.append(at)
        tied = rest.endswith('~')
        at += float(rest.rstrip('~'))
    return out


# Melody notes that continue the previous syllable: "de-" (bar 2), "ni-" and "in" (bar 6),
# "Be-" (bar 7), "-to-" (bar 12) and "Re" (bar 19), in printed bar numbers.
MELISMA = {(3, 1), (7, 1), (7, 3.5), (8, 2), (13, 1), (20, 2)}
melody = []
for m, bar in enumerate(parts['soprano'], 1):
    for beat in onset_beats(bar):
        if (m, beat) not in MELISMA:
            melody.append((m, beat, len(melody)))
assert len(melody) == 58, len(melody)

# Where the lower parts sing a melody syllable earlier: "Be-tle-em" ("tle" on beat 3 of printed bar
# 7, where the soprano's eighth D comes later) and "del ciel" in printed bar 19 (tenor and bass).
MOVED = {'alto': {(8, 3.5): 2}, 'tenor': {(8, 3.5): 2, (20, 3.5): 2}, 'bass': {(8, 3.5): 2, (20, 3.5): 2}}


def voice_slots(voice):
    """The melody's syllables on the beats where this voice starts a note (it skips those that fall
    in its rests: the staggered entries of the printed arrangement)."""
    if voice == 'soprano':
        return melody
    starts = {m: set(onset_beats(bar)) for m, bar in enumerate(parts[voice], 1)}
    out = []
    for m, beat, i in melody:
        beat = MOVED.get(voice, {}).get((m, beat), beat)
        if beat in starts[m]:
            out.append((m, beat, i))
    return out


slots = {v: voice_slots(v) for v in parts}


def stanza_lyrics(text, skip=(), move={}):
    """Per-voice cue rows: the syllables in order on the melody slots, except those in `skip`."""
    syllables = syllabify(text)
    sung = [i for i in range(len(melody)) if i not in skip]
    assert len(syllables) == len(sung), (len(syllables), len(sung), text[:30])
    index = dict(zip(sung, range(len(sung))))
    return {v: slot_lyrics([(m, move.get(i, b), index[i]) for m, b, i in slots[v] if i in index], syllables, COUNT)
            for v in parts}


def build(latin):
    texts = [t + ' ' + (LATIN_REFRAIN if latin else REFRAIN) for t in (LATIN if latin else STANZAS)]
    verses = [{'number': n, 'title': f'Strofa {n}',
               'lyrics': stanza_lyrics(texts[n - 1], *((LATIN_SKIP[n], LATIN_MOVE) if latin else ()))} for n in (1, 2, 3, 4)]
    slug = 'adeste-fideles' if latin else 'venite-fedeli'
    song = dict(SONG, id=slug, verses=verses, systems=crop_photo_systems(slug, SYSTEMS))
    if latin:
        song.update(title='Adeste fideles', emoji='🌠',
                    review_notes=SONG['review_notes'][:-2] + LATIN_NOTES + SONG['review_notes'][-1:])
        song['compact'] = dict(SONG['compact'], instructions='Strofe 1–4 sulle righe numerate; il ritornello “Venite adoremus” è comune.')
    else:
        song['review_notes'] = SONG['review_notes'][:-2] + ITALIAN_NOTES + SONG['review_notes'][-1:]
    return song


SYSTEMS = [
    (P[0], 4, (240, 165, 945, 580)), (P[0], 5, (40, 800, 1020, 1200)),
    (P[1], 4, (40, 120, 1030, 590)), (P[1], 4, (40, 940, 1030, 1360)),
    (P[2], 4, (40, 80, 1010, 510))]
ITALIAN_NOTES = ['Italian text (F. Filisetti). The same arrangement with the printed Latin text is the separate song “Adeste fideles” (adeste-fideles), at the user’s request (2026-12-09).']
LATIN_NOTES = [
    'Latin text as printed in the same edition (stanza 1 under the notes, 2–4 and the refrain “Venite adoremus Dominum!” below the music); the Italian version is the song “Venite fedeli”. Spelling as printed (“Beth-le-em”, “adproperant”, “Jesu”).',
    'Underlay as printed for stanza 1 and the refrain, except “Do-mi-num”: the print puts “Do-” on the C of bar 18 and “mi-” on the last eighth of bar 19; the choir holds “mus” over that C and sings “Do-” on beat 1 of bar 19, “mi-” on its beat 3 and “num” on the last bar, on the falling notes (user choice, 2026-12-09). Stanzas 2–3 fit the same notes syllable for syllable.',
    'Stanza 4 (“Ergo qui natus”) has one syllable fewer in line 1 and two fewer in line 2 than the notes: “na” (ho-di-er-na) also takes the A of bar 4, “glo-” the eighths of bar 6 and “ri-” the eighth D of bar 7 (our fit; no underlay is printed).',
]

SONG = {
    'id': 'venite-fedeli', 'title': 'Venite fedeli', 'emoji': '⛪',
    'composer': 'Melodia irlandese del 1746 (Adeste fideles)', 'arranger': 'Edizioni Carrara n. 3794; testo italiano di F. Filisetti',
    'meter': [4, 4], 'key_fifths': 1, 'tempo': 88,
    'measure_beats': [1] + [4] * (COUNT - 1),
    'source_pdf': P[0],
    'sources': [{'description': 'User’s phone photos (three pages) of Edizioni Carrara n. 3794, “Venite fedeli (Adeste fideles)”, SATB with organ ad libitum, Italian words by F. Filisetti.'}],
    'review_notes': [
        'Transcribed from three blurred phone photos: staff lines were straightened and each notehead’s position measured against the local lines, then every bar was checked against the harmony. Not an authoritative edition: please check doubtful bars with the paper copy.',
        'Data measure 1 is the quarter-note pickup; printed bar n is data measure n + 1.',
        'The organ part (“ad libitum”) is not transcribed: the choir sings a cappella like every other song in the app.',
        'The parts enter in turn as printed: the altos rest in bars 1–2 and 13, the tenors in bars 3–4, the basses in bars 14–16; they sing the words of the syllables that fall on their notes, and skip those that fall in their rests.',
        'Printed repeat signs: a start repeat at bar 9 (all four staves) and an end repeat at the final bar, i.e. line 3 and the refrain twice. Only one text is printed for them, so the repeat is not unfolded: each stanza sings the hymn once, pickup to refrain (to be confirmed with the choir).',
        'Tenor bar 18 (“-mo il”): the two quarters sit between the A and G spaces in the photo; read G3 G3 (the G of the G/B chord on beat 2, then held into bar 19), not A3.',
        'Last bar: the bass divides (D3 and G2) on the final chord; the low G2 is kept.',
        'Stanza 1 is printed under the notes (Italian, then Latin); stanzas 2–4 and the refrain (“Venite, adoriamo il Re del ciel!” / “Venite adoremus Dominum!”) are printed below the music and fitted to the same notes.',
        'Tempo: quarter = 88 at the user’s request (2026-12-09); the print says Moderato, quarter = 76 (the “rit.” before the refrain and “a tempo” are not encoded).',
    ],
    'parts': parts, 'playback': [{'measure': m} for m in range(1, COUNT + 1)],
    'staff_bands': {'soprano': [0, .25], 'alto': [.25, .5], 'tenor': [.5, .75], 'bass': [.75, 1]},
    'sections': [{'at': [1, 0], 'name': 'verse'}, {'at': [13, 3], 'name': 'chorus'}],
    'compact': {
        'refrain_measures': [14, 21], 'merge_refrain_systems': False, 'refrain_pickup_measures': [13],
        'annotations': [{'measure': 13, 'voice': 'soprano', 'beat': 3, 'text': 'Ritornello'}],
        'instructions': 'Strofe 1–4 sulle righe numerate; il ritornello “Venite, adoriamo” è comune.'},
}

if __name__ == '__main__':
    for latin in (False, True):
        song = build(latin)
        save_song(song)
        for v in parts:
            print(v, ' | '.join(song['verses'][3 if latin else 0]['lyrics'][v]))
