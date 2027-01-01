# Prompt da copiare nella chat

Copia tutto il riquadro, cambia le parti in MAIUSCOLO, incolla in Claude, ChatGPT o Gemini.

## Prompt 1 — Accompagnami dall'inizio

```text
Voglio creare un'app di studio per il mio coro partendo da un progetto pubblico su GitHub.
Non sono un tecnico: parla in italiano semplice, un passo alla volta, e aspetta la mia conferma prima del successivo.

Leggi prima questi file:
https://raw.githubusercontent.com/archettialberto/carols/main/handoff/README.md
https://raw.githubusercontent.com/archettialberto/carols/main/handoff/1-pubblicare.md
https://raw.githubusercontent.com/archettialberto/carols/main/handoff/AGENTE.md

Se non riesci ad aprirli dimmelo subito, senza inventare: te li allego io.

Il mio coro: NOME, CITTÀ
Le voci: PER ESEMPIO DONNE E UOMINI, OPPURE SOPRANI CONTRALTI TENORI BASSI, OPPURE TUTTI INSIEME
Che cosa cantiamo: GENERE
Ho già: SPARTITI SU CARTA / PDF / FILE MUSESCORE

Aiutami a scegliere nome, voci, emoji e colori, poi guidami nella pubblicazione.
```

## Prompt 2 — Aggiungi un canto

Allega lo ZIP della tua copia (Code → Download ZIP) e il file MusicXML.

```text
Ti allego lo ZIP della mia app per il coro e lo spartito di un canto in MusicXML.
Estrai lo ZIP, leggi AGENTS.md e segui le sue istruzioni per "Aggiungere un canto".

Titolo: TITOLO
Emoji: EMOJI
Chi canta che cosa: PER ESEMPIO RIGO 1 DONNE, RIGO 2 UOMINI
Ordine: PER ESEMPIO RITORNELLO, STROFA 1, RITORNELLO, STROFA 2, RITORNELLO

Usa tools/import_musicxml.py, esegui i controlli e dammi il file .json da scaricare.
Elenca in parole semplici i punti dubbi, con voce e numero di battuta. Non inventare note o parole che mancano.
Se non puoi eseguire Python dimmelo subito.
```

## Prompt 3 — Cambia lo stile

```text
Voglio cambiare l'aspetto della mia app per il coro. Leggi:
https://raw.githubusercontent.com/archettialberto/carols/main/handoff/3-aspetto.md
La mia copia è qui: https://github.com/NOMEUTENTE/NOME-REPOSITORY

Il coro in tre parole: PAROLE
Colore che ci appartiene: COLORE
Antico o moderno: SCELTA

Proponi due varianti, descrivendole. Quando scelgo, dammi per ogni file il testo esatto da cercare e quello da mettere al suo posto,
con contrasto di almeno 4,5 sia nel tema chiaro sia in quello scuro.
```

## Prompt 4 — C'è un errore

```text
La pubblicazione della mia app per il coro su GitHub Actions è fallita.
La mia copia: https://github.com/NOMEUTENTE/NOME-REPOSITORY
L'ultima cosa che ho cambiato: COSA
Il messaggio:
INCOLLA QUI LE ULTIME RIGHE

Spiegami in una frase che cosa è successo e dammi il file corretto intero, oppure i pulsanti da premere.
```

## Prompt 5 — Prepara un canto per Cantai

Allega lo ZIP della tua copia.

```text
Ti allego lo ZIP della mia app per il coro. Estrailo e leggi AGENTS.md e handoff/4-voci-cantate.md.
Per il canto NOME-DEL-FILE-SENZA-JSON esegui:
python tools/export.py
python tools/cantai_scores.py --italiano NOME-DEL-FILE-SENZA-JSON
Se mancano delle sillabe aggiungile alla tabella ITALIAN con le regole della guida e riprova.
Dammi da scaricare i due file della cartella scratch e, se l'hai cambiato, tools/cantai_scores.py.
Mostrami l'elenco delle sillabe che hai aggiunto, con la pronuncia che ti aspetti.
```

## Prompt 6 — Per un agente collegato a GitHub

Per Claude Code sul web, Codex o Jules, dopo aver scelto la tua repository.

```text
Leggi AGENTS.md. Aggiungi i canti che trovi nella cartella da-importare/ (file MusicXML), uno per uno.
Per ogni canto esegui i controlli, annota i dubbi in review_notes e fammi un riepilogo in italiano semplice.
Cancella da-importare/ alla fine e apri una pull request: la approvo io.
```

Per questo crea prima la cartella: **Add file → Upload files**, trascinando dal computer una cartella chiamata `da-importare` con i file dentro.
