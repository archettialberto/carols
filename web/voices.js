/* The choir's voices, high to low: the one list read by the app, the Python tools and the PDFs.
   Plain JSON between the brackets. id: the key used in data/*.json and recordings/; name: beside the
   staff; group: on covers and keys; key: on the voice buttons; clef: treble, treble-8 (sounds an
   octave lower) or bass; ink and season: the cover's colour and emoji. A song may use only some. */
const CHOIR_VOICES = [
  {"id": "soprano", "name": "Soprano", "group": "Soprani", "key": "S", "clef": "treble", "ink": "#7f2232", "season": "🌸"},
  {"id": "alto", "name": "Contralto", "group": "Contralti", "key": "C", "clef": "treble", "ink": "#8a5d17", "season": "\u2600\uFE0F"},
  {"id": "tenor", "name": "Tenore", "group": "Tenori", "key": "T", "clef": "treble-8", "ink": "#2c5440", "season": "🍂"},
  {"id": "bass", "name": "Basso", "group": "Bassi", "key": "B", "clef": "bass", "ink": "#283a5e", "season": "\u2744\uFE0F"}
];
