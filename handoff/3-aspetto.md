# 3. Colori e stile

La prima scelta la fai nel modulo **Nuovo coro** ([passo D](1-pubblicare.md)). Qui cambi il resto, quando vuoi.

## Decidi il carattere dell'app

Rispondi a queste domande e passale alla chat con il "Prompt 3" di [prompt.md](prompt.md):

1. **Tre parole** per il coro: raccolto, festoso, giovane, solenne, familiare…
2. **Un colore** che già vi appartiene: una vetrata, lo stemma, le magliette.
3. **Antico o moderno?** Da libro di canti, o da app di oggi?
4. **Un simbolo** (emoji).

| Idea | Colori | Caratteri | Emoji |
|---|---|---|---|
| Parrocchia, tutto l'anno | azzurro | classico | ⛪ |
| Rinnovamento, lode | arancio | moderno | 🔥 |
| Avvento e Quaresima | viola | classico | 🌿 |
| Coro di giovani | verde | moderno | 🎶 |
| Feste e tradizione | rosso | classico | 🔔 |

## Che cosa si può cambiare e dove

| Cosa | File | Cerca |
|---|---|---|
| Colore principale (chiaro / scuro) | `web/style.css` | `--rubric:` (due volte) |
| Sfondo (chiaro / scuro) | `web/style.css`, `web/appearance.js`, `web/index.html`, `web/manifest.webmanifest` | `--paper:` e lo stesso codice colore negli altri file |
| Caratteri | `web/style.css` | `--display:` e `--text:` |
| Nome, lettera, colore ed emoji di ogni voce | `web/voices.js` | `name`, `key`, `ink`, `season` |
| Copertina "Tutti i canti" | `web/ui.js` | `choir:` e `>Tutti<` |
| Nome del coro | `web/index.html`, `web/manifest.webmanifest`, `web/player.js`, `web/playlist.js`, `app.py`, `tools/digital_score.py` | il nome attuale |
| Icona | `web/icons/icon.svg`, poi `tools/make_icons.py` per le immagini PNG | l'emoji |
| Neve sullo sfondo | `web/index.html` | la riga `snow.js`: presente = neve |

## Modificare un file su GitHub

1. Apri il file e premi la **matita** ✏️.
2. Cambia solo il pezzo indicato dalla chat.
3. Premi **Commit changes**, poi aspetta il ✓ verde in **Actions**.

## Regole per non peggiorare

- Un solo colore forte. Il resto sfondo e testo.
- Testo e sfondo ben distinti: chiedi alla chat un **contrasto di almeno 4,5** in chiaro e in scuro.
- Prova sul telefono, di giorno e di sera.
- Evita emoji che cambiano aspetto da un telefono all'altro (❤️ ✝️ 🕊️).

**Non ti piace?** Apri il file su GitHub, premi **History**, guarda la versione di prima e chiedi alla chat di ripristinarla.
