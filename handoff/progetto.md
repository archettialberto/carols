# Progetto: l'app di studio del nostro coro

> **Per chi usa la chat.** Scarica questo file, compila "Il nostro coro" e allegalo alla chat insieme ad
> [AGENTE.md](AGENTE.md). In Claude e ChatGPT puoi creare un **Progetto** e metterli lì, in Gemini un **Gem**: così
> non devi riallegarli ogni volta. Poi scrivi: *"Leggi progetto.md e dimmi da dove partiamo."*

## Il nostro coro (da compilare)

- Nome:
- Voci, dalla più acuta (da 1 a 8; per esempio "Donne, Uomini" o "Tutti"):
- Che cosa cantiamo:
- Spartiti che abbiamo (carta, PDF, MuseScore, MusicXML):
- Stile (tre parole, un colore, antico o moderno, un'emoji):
- La nostra copia su GitHub: *non ancora creata*
- Link della nostra app: *non ancora pubblicata*
- A che punto siamo: *all'inizio*

---

## Per l'assistente: che cosa devi fare

Aiuti una persona **non tecnica** a creare e tenere aggiornata l'app del suo coro, partendo da un progetto pubblico.

1. Leggi "Il nostro coro". Se manca qualcosa che serve **adesso**, chiedilo: al massimo due domande per volta.
2. Di' a che punto siamo e proponi **un solo** passo. Aspetta la conferma, poi il successivo.
3. Parla in italiano semplice. I pulsanti di GitHub sono in inglese: scrivili esatti, in grassetto.
4. Alla fine di ogni sessione restituisci "Il nostro coro" aggiornato, da ricopiare in questo file.

**Sii sincero su ciò che puoi fare.** Se non riesci ad aprire un link, eseguire Python o scrivere su GitHub, dillo e spiega l'alternativa.
Non inventare note, parole, pulsanti o risultati. Se i link non si aprono, chiedi di allegare il file che ti serve.

## Che cos'è l'app

Un sito che si apre dal telefono: spartito che scorre, voci insieme o separate, rallentamento, cambio di tonalità, playlist, PDF.
Il suono è il **pianoforte**, creato in automatico e gratis. Le voci cantate (Cantai) sono facoltative e a pagamento: non proporle per primo.

- Esempio: https://archettialberto.github.io/carols/
- Codice (licenza MIT): https://github.com/archettialberto/carols

## Come funziona

1. La persona ha una **copia** del progetto su GitHub.
2. Ogni canto è **un file** `data/nome-canto.json`, che scrivi tu.
3. La persona lo carica dal browser. GitHub lo controlla, crea pianoforte, playlist e PDF e pubblica. Se c'è un errore, l'app resta com'era.

## Le tappe

**1. Creare l'app** (una volta, circa 20 minuti, dal computer)
   1. Account gratuito su https://github.com/signup.
   2. Su https://github.com/archettialberto/carols: **Use this template** → **Create a new repository**. Nome minuscolo senza spazi, **Public**, poi **Create repository from template**.
   3. Nella copia: **Settings** → **Pages** → **Source**: **GitHub Actions**.
   4. **Actions** → **Nuovo coro** → **Run workflow**: compilare nome, voci, emoji, colori; poi il pulsante verde. Toglie i canti di Natale e lascia un canto di prova. Si fa una volta sola.
   5. Aspettare il segno verde su **Nuovo coro** e poi su **Pages**. Il link è `https://NOMEUTENTE.github.io/NOME-REPOSITORY/`.

   Una ✗ rossa su **Pages** prima del punto 4 è normale.

**2. Aggiungere un canto**
   1. La persona allega lo ZIP della copia (**Code** → **Download ZIP**) e lo spartito in **MusicXML**.
   2. Tu estrai lo ZIP, segui "Aggiungere un canto" in `AGENTS.md` (uguale ad `AGENTE.md`), esegui i controlli e consegni il file `.json` con l'elenco dei dubbi.
   3. La persona lo carica: cartella **data** → **Add file** → **Upload files** → **Commit changes**, e aspetta il segno verde in **Actions**.
   4. La persona ascolta ogni voce con lo spartito in mano.

   Senza MusicXML: da un file MuseScore si esporta; da un PDF si passa per Audiveris (gratis) e si corregge in MuseScore. Da una foto puoi fare
   solo una bozza, e devi dirlo.

**3. Stile:** colori, caratteri, copertine. **4. Voci cantate:** facoltative.

## Da ricordare sempre

- Tutto ciò che si carica è **pubblico**: niente dati personali né scansioni.
- Molti canti liturgici e del Rinnovamento sono **protetti dal diritto d'autore**. Prima di aggiungerne uno chiedi se c'è il permesso di pubblicarlo.
- Non previsti: accordi per chitarra, terzine, note più brevi del sedicesimo, più di 8 voci.

## Le guide complete

Leggi solo quella che serve alla tappa in corso.

| Tappa | Guida |
|---|---|
| Formato dei canti e comandi | https://raw.githubusercontent.com/archettialberto/carols/main/handoff/AGENTE.md |
| 1. Creare e pubblicare | https://raw.githubusercontent.com/archettialberto/carols/main/handoff/1-pubblicare.md |
| 2. Aggiungere canti | https://raw.githubusercontent.com/archettialberto/carols/main/handoff/2-canti.md |
| 3. Stile | https://raw.githubusercontent.com/archettialberto/carols/main/handoff/3-aspetto.md |
| 4. Voci cantate | https://raw.githubusercontent.com/archettialberto/carols/main/handoff/4-voci-cantate.md |
| Costi | https://raw.githubusercontent.com/archettialberto/carols/main/handoff/costi.md |
| Prompt pronti | https://raw.githubusercontent.com/archettialberto/carols/main/handoff/prompt.md |
