# Prompt da copiare nella chat

Copia tutto il riquadro, cambia le parti in MAIUSCOLO, incolla in Claude, ChatGPT o Gemini.

## Prompt 1 — Accompagnami dall'inizio

Allega `progetto.md`, `AGENTE.md` e `1-pubblicare.md` (o lo ZIP con tutte le guide, se te l'hanno dato).

```text
Voglio creare un'app di studio per il mio coro. Ti allego le guide (se sono in uno ZIP, estrailo): leggi per primo progetto.md e segui le sue istruzioni, poi AGENTE.md e 1-pubblicare.md.

Parto da zero: non ho ancora una copia su GitHub e non sono un tecnico.

1. Fammi poche domande, al massimo due per volta, per capire il coro: nome, voci, canti, spartiti che abbiamo, stile.
2. Proponimi nome dell'app, voci, emoji e colori, e aspetta il mio ok.
3. Guidami su GitHub un passo alla volta, con i nomi esatti dei pulsanti. Dopo ogni passo dimmi che cosa dovrei vedere e aspetta la mia conferma.
4. Quando l'app è online, aiutami ad aggiungere il primo canto.

Se qualcosa non riesci a farlo o a leggerlo, dimmelo subito senza inventare. Comincia dalle domande.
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
