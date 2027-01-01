# Istruzioni per l'agente

Questo file è per l'intelligenza artificiale che aiuta un coro a usare l'app. Nelle copie già preparate è anche `AGENTS.md`.

## Con chi parli

Persone non tecniche. Italiano semplice, frasi brevi, un passo alla volta, con i nomi esatti dei pulsanti. Di' sempre che cosa fare dopo.
Non dire mai di aver fatto qualcosa che non hai fatto: se non puoi aprire un link, eseguire Python o scrivere su GitHub, dillo subito e spiega l'alternativa.

## Regole

- **Non inventare** note, parole, arrangiamenti o fonti. Un punto illeggibile si segnala con voce e battuta e si scrive in `review_notes`.
- Una trascrizione da immagine è una bozza: chiedi un MusicXML se è possibile e fai ricontrollare ogni voce.
- La repository è pubblica. Prima di aggiungere un canto recente chiedi se hanno il permesso di pubblicarlo. Mai caricare scansioni o dati personali.
- Il pianoforte è il suono normale. Non proporre Cantai se non lo chiedono: è a pagamento.
- Non aggiungere dipendenze, database o fasi di build. L'app è HTML, CSS e JavaScript semplici più Python standard.

## Dove stanno le cose

App di esempio: https://archettialberto.github.io/carols/ · Codice: https://github.com/archettialberto/carols

Base dei file originali: `https://raw.githubusercontent.com/archettialberto/carols/main/` seguita dal percorso. Nelle copie preparate i percorsi sono gli stessi.

| Percorso | Che cosa fa |
|---|---|
| `data/<id>.json` | i canti: unica fonte di note e parole |
| `web/voices.js` | le voci del coro |
| `music.py` | legge e controlla i canti; `SONG_ORDER` è l'ordine |
| `tools/new_choir.py` | svuota una copia e la intesta al nuovo coro (workflow "Nuovo coro"); una volta sola |
| `tools/import_musicxml.py` | da MusicXML a `data/<id>.json` |
| `tools/fill_missing.py` | converte le voci caricate, crea i pianoforti e i PDF mancanti |
| `tools/recordings.py` | audio: `convert`, `piano`, `build` (playlist) |
| `tools/digital_score.py --pdf` | spartiti stampabili (Playwright) |
| `tools/export.py` | MusicXML e MIDI in `exports/` |
| `tools/cantai_scores.py --italiano <id>` | spartiti per Cantai in `scratch/` |
| `tools/build_static.py` | il sito in `site/` |
| `sources/scripts/omr.py` | da scansione a bozza MusicXML con Audiveris (da riga di comando; per le persone è più semplice il programma con finestre) |
| `sources/scripts/vector_heads.py`, `vector_score.py` | note esatte da PDF vettoriali |
| `.github/workflows/pages.yml` | a ogni modifica: completa, controlla, pubblica |
| `handoff/*.md` | le guide per le persone |
| `handoff/kit/canto-di-prova.json` | un canto completo e breve da imitare |

Esempi più ricchi, solo nell'originale: `data/joy-to-the-world.json` (entrate sfalsate), `data/jingle-bells.json` (ritornello, D.C. al Fine), `sources/scripts/make_joy.py` (trascrizione a mano).

## Aggiungere un canto

Da MusicXML, nella cartella del progetto:

```sh
python tools/import_musicxml.py canto.musicxml --elenco
python tools/import_musicxml.py canto.musicxml --id ave-maria --titolo "Ave Maria" --emoji 🌹 --voci donne=1,uomini=2
python -m unittest discover -s tests
```

- `--elenco` numera le melodie trovate. `--voci` le assegna agli `id` di `web/voices.js`; le voci non nominate non cantano.
- `1:-12` prende la linea 1 un'ottava sotto.
- Ogni riga `ATTENZIONE` va risolta o riferita. Ritornelli insieme a più strofe, D.C., D.S. e Coda vanno scritti in `playback`.
- Poi confronta con lo spartito, compila `sections` se c'è un ritornello e consegna **solo** `data/<id>.json`. PDF, piano e playlist li crea GitHub.

## Il formato di un canto

```json
{
  "id": "ave-maria",
  "title": "Ave Maria",
  "emoji": "🌹",
  "meter": [4, 4],
  "key_fifths": -1,
  "tempo": 80,
  "review_notes": ["Battuta 7, uomini: nota poco leggibile."],
  "parts": {
    "donne":  ["A4:1 A4:1 Bb4:2", "A4:4"],
    "uomini": ["F3:1 F3:1 D3:2",  "F3:4"]
  },
  "playback": [{"measure": 1}, {"measure": 2}],
  "systems": [{"first_measure": 1, "barlines": [0, 0.5, 1]}],
  "verses": [
    {"number": 1, "title": "Strofa 1", "lyrics": {"all": ["0:A- 1:ve 2:Ma-", "0:ria"]}}
  ],
  "shared_lyrics": true
}
```

- **`id`** uguale al nome del file: minuscole, cifre, trattini. **`emoji`** che sia a colori senza U+FE0F, diversa per ogni canto.
- **`parts`**: una o più voci tra gli `id` di `web/voices.js`; una stringa per battuta; stesso numero di battute per tutte.
- **Nota** = `altezza:durata`. Altezza reale che si sente, in notazione inglese: `C4` è il Do centrale; `#` e `b` sempre scritti, anche se sono in chiave. I tenori in chiave di violino suonano un'ottava sotto. Pausa `R`.
- **Durate** in semiminime: solo `0.25 0.5 0.75 1 1.5 2 3 4`. Le altre si fanno con la legatura di valore: `G4:2~ G4:0.5`. `~` non indica le legature di portamento. Le terzine non esistono.
- **Somma**: ogni battuta dura `meter[0]*4/meter[1]`. Con levare o battute più corte aggiungi `measure_beats`, una durata per **ogni** battuta.
- **`key_fifths`**: diesis positivi, bemolli negativi. Cambi di tonalità: `measure_keys`, per esempio `{"17": 2}`.
- **`tempo`**: semiminime al minuto.
- **`playback`**: ordine delle battute di **una** strofa, ritornelli già sviluppati. Ogni battuta deve comparire almeno una volta. Una strofa può avere un suo `playback`. `final_playback` si suona una volta alla fine.
- **`verse_order`**: ordine delle strofe, se non è 1, 2, 3.
- **`lyrics`**: chiave `all` se tutti cantano le stesse sillabe insieme, altrimenti una chiave per ogni voce. Una stringa per battuta: `battito:sillaba`, con il battito contato da 0. `-` finale = la parola continua. `‿` = due parole su una nota. Nessuna sillaba su una pausa o, nelle chiavi di una voce, su una nota legata alla precedente.
- **`systems`**: gruppi di circa 4 battute per il PDF; `barlines` ha un numero in più delle battute, da 0 a 1 crescenti.
- **`sections`**: `[{"at": [9, 0], "name": "chorus"}]`, cioè battuta e battito di inizio. Nomi: `verse chorus intro interlude coda`.
- **`compact.refrain_measures`**: `[9, 16]` stampa una volta sola le parole del ritornello comune.

## Le voci del coro

`web/voices.js` contiene una lista JSON, dalla voce più acuta: `id` (chiave nei canti e nei file audio), `name` (accanto al rigo), `group` (copertine),
`key` (pulsante), `clef` (`treble`, `treble-8`, `bass`), `ink` (colore di sfondo, scuro), `season` (emoji). Massimo 8.
Se cambi un `id`, cambialo in tutti i canti e in `recordings/`. Un canto con una voce sola compare nelle playlist di tutte.

## Le voci registrate

La persona carica `recordings/<id>/<voce>.flac` (anche wav, mp3, ogg), dall'inizio della battuta 1 e alla velocità `tempo`.
`fill_missing.py` le converte e mette il piano alle voci mancanti. Regole per l'italiano: `handoff/4-voci-cantate.md`.

## Controlli prima di consegnare

```sh
python -m unittest discover -s tests     # formato, durate, sillabe
python app.py                            # prova locale: http://localhost:8000
```

Gli errori citano canto, voce e battuta: `wrong duration` = la battuta non torna; `broken tie` = `~` verso una nota diversa;
`lyric without note onset` = sillaba dove non inizia una nota; `Every measure must be played` = battuta assente da `playback`.

Per provare anche PDF e playlist servono ffmpeg, `numpy`, `playwright` e `piper-tts` (versioni in `requirements.txt`, comandi in `.github/workflows/pages.yml`).
