# 2. Aggiungi i canti

Un canto è **un solo file** nella cartella `data/`, per esempio `data/ave-maria.json`. Lo scrive la chat, tu lo carichi.
GitHub fa il resto: controllo, pianoforte, playlist, PDF, pubblicazione.

## A. Procurati le note

Dal modo migliore al peggiore:

| Hai | Fai | Affidabilità |
|---|---|---|
| Un file **MusicXML** (`.musicxml`, `.mxl`) | Vai al punto B | alta |
| Un file **MuseScore** (`.mscz`) | Aprilo con MuseScore Studio (gratis): **File → Esporta → MusicXML**. Poi B | alta |
| Un **PDF pulito** o una buona scansione | Aprilo con Audiveris (gratis), esporta in MusicXML, **correggi gli errori in MuseScore**, riesporta. Poi B | media |
| Solo una **foto** | Allegala alla chat: può scrivere una bozza, ma sbaglierà delle note. Meglio copiare lo spartito a mano in MuseScore | bassa |

Dove cercare spartiti già digitali: [CPDL](https://www.cpdl.org) (musica corale; controlla la licenza di ogni
brano). Usane uno solo se è **lo stesso arrangiamento** che canta il coro.

**Programmi:** [MuseScore Studio](https://musescore.org/it/download) ·
[Audiveris](https://github.com/Audiveris/audiveris/releases) (file `.msi` per Windows, `.dmg` per Mac).

**In MuseScore controlla:** un rigo o una voce per ogni parte, sillabe sotto le note, strofe 1, 2, 3 come righe di testo, velocità
all'inizio. Niente terzine né abbellimenti.

## B. Fai scrivere il file alla chat

1. Su GitHub, nella tua copia, premi **Code → Download ZIP**.
2. Apri una chat e allega lo ZIP e il file MusicXML.
3. Incolla il "Prompt 2" di [prompt.md](prompt.md).
4. La chat ti dà un file con un nome tipo `ave-maria.json`. Scaricalo.

La chat deve saper eseguire Python (se non può, te lo dirà): in quel caso cambia chat oppure usa un agente
collegato a GitHub.

## C. Caricalo

1. Nella tua copia su GitHub apri la cartella **data**.
2. Premi **Add file → Upload files**, trascina il file, premi **Commit changes**.
3. Apri **Actions** e aspetta il ✓ verde. Più canti hai, più tempo serve: calcola circa mezzo minuto per canto.
4. Se c'è una ✗ rossa, il canto ha un errore e l'app resta com'era prima. Apri la riga, copia il messaggio e
   incollalo nella chat con il "Prompt 4".

## D. Controlla

Apri il canto nell'app con lo spartito in mano:

- [ ] ogni voce da sola, tutte le note
- [ ] le sillabe cadono sulle note giuste, in **ogni** strofa
- [ ] ritornelli e finale nell'ordine giusto
- [ ] velocità e tonalità
- [ ] il PDF

Un errore? Di' alla chat: *"Contralti, battuta 12, seconda nota: è un La, non un Si. Ridammi il file intero"*, poi ricaricalo:
sostituisce il precedente.

## Cose utili

- **Togliere un canto** (per esempio quello di prova): apri il file in `data/`, menu **⋯ → Delete file**. Almeno un canto deve restare.
- **Ordine dei canti:** alfabetico. Per sceglierlo chiedi alla chat di compilare `SONG_ORDER` nel file `music.py`.
- **Canto all'unisono** in un coro a più voci: basta una parte sola. Comparirà nelle playlist di tutte le voci.
- **Cambiare le voci del coro** dopo l'inizio: chiedi alla chat di modificare `web/voices.js`. I canti già inseriti usano
  quei nomi: vanno aggiornati insieme.

**Prossimo passo:** [cambia lo stile](3-aspetto.md), oppure manda il link al coro.
