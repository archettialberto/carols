# 4. Voci cantate con MuseScore e Cantai (facoltativo)

**Puoi saltare questa pagina.** L'app funziona già con il pianoforte. Con Cantai, un programma a pagamento, un cantante
virtuale canta ogni parte con le parole.

**Serve:**
- un computer **Windows 10/11 o Mac** recente, almeno 8 GB di memoria (16 consigliati). Per Linux e Windows su ARM non risulta il supporto;
- [MuseScore Studio](https://musescore.org/it/download) 4.6.5 o successivo (gratis);
- [MuseHub](https://www.musehub.com) (gratis), da cui si acquista Cantai: 9,99 $ al mese o 299,99 $ una volta sola.

Consiglio: fai **un mese solo**, prepara prima tutti i canti e registrali insieme. I file audio li tieni sul tuo computer.

I nomi dei menu possono cambiare con le versioni: se non trovi una voce, chiedi alla chat.

## A. Installa

1. Installa MuseScore Studio e MuseHub.
2. In MuseHub cerca **Cantai**, acquistalo e installalo. Lascia MuseHub aperto.
3. Riavvia MuseScore Studio.

## B. Prepara lo spartito da cantare

Non usare lo spartito normale: Cantai canta una sola riga di testo, quindi le strofe vanno messe una dopo l'altra.

1. Scarica lo ZIP della tua copia (**Code → Download ZIP**) e allegalo alla chat.
2. Incolla il "Prompt 5" di [prompt.md](prompt.md).
3. Ricevi due file:
   - `nome-canto.musicxml`: parole italiane normali;
   - `nome-canto-italian.musicxml`: parole scritte "in inglese sbagliato" (vedi sotto).

## C. Scegli come far cantare l'italiano

**Prima prova: italiano vero.** Le FAQ di Cantai indicano l'italiano tra le lingue, come **sperimentale**. Apri il primo file,
imposta la lingua italiana e ascolta poche battute. Non l'abbiamo ancora provato con quest'app.

**Seconda prova: voce inglese con grafia adattata.** È il metodo usato per i canti italiani dell'app di esempio. Apri il secondo file e
lascia la lingua **inglese**: leggendo `beh neh dee rah` la voce pronuncia "benedirà".

La guida di MuseHub spiega come impostare la lingua: seleziona la prima nota, premi **Ctrl+T** (Mac: **Cmd+T**) e scrivi la lingua.

## D. Fai cantare ed esporta

1. In MuseScore apri il file (**File → Apri**).
2. Apri il **Mixer** (F10). Per ogni parte, nella casella del suono, scegli una voce Cantai adatta: soprano, contralto, tenore, baritono.
3. Premi Play e aspetta che le voci siano pronte. Ascolta tutto.
4. Nel Mixer premi **S** (solo) sulla prima parte.
5. **File → Esporta**, formato **FLAC**, spartito intero. Non tagliare il silenzio iniziale: serve a tenere insieme le voci.
6. Ripeti 4 e 5 per ogni parte.

**Non cambiare la velocità**: il file deve avere quella del canto nell'app. Se un giorno cambi `tempo` nel canto, devi rifare le registrazioni.

## E. Carica le voci

1. Sul computer crea una cartella con il nome del canto, uguale al file in `data/` senza `.json`: per esempio `ave-maria`.
2. Mettici i file con il **codice** della voce, scritto accanto a `"id"` in `web/voices.js`. Per le voci classiche:
   `soprano.flac`, `alto.flac`, `tenor.flac`, `bass.flac`. Per "Uomini": `uomini.flac`.
3. Su GitHub apri **recordings → Add file → Upload files**, trascina **la cartella**, premi **Commit changes**.
   Ogni file può pesare al massimo 25 MB: se è più grande esporta in MP3 o OGG.
4. Aspetta il ✓ verde. Nel canto compare la scelta **Coro / Pianoforte**.

Mancano alcune voci? Nessun problema: quelle restano al pianoforte.

## L'italiano scritto "in inglese sbagliato"

La voce inglese legge ogni sillaba come fosse una parola inglese. Si scrive quindi il **suono**, non l'ortografia.

| Italiano | Si scrive | Esempio |
|---|---|---|
| a | `ah` | ma → `mah` |
| e | `eh` | de → `deh` |
| i | `ee` | di → `dee` |
| o | `oh` | no → `noh` |
| u | `oo` | tu → `too` |
| ce, ci | `tcheh`, `tchee` | cielo → `tcheh loh` |
| ca, co, che, chi | `kah`, `koh`, `keh`, `kee` | che → `keh` |
| ge, gi, già | `jeh`, `jee`, `jah` | angelo → `ahn jeh loh` |
| ghe, ghi | `gheh`, `ghee` | preghe- → `preh gheh` |
| sce, sci, scia | `sheh`, `shee`, `shah` | lascia → `lah shah` |
| gn | `n` semplice | ogni → `oh nee` |
| gli | `lee` | figli → `fee lee` |
| z | `ts` | grazia → `grah tsyah` |
| qu, gu + vocale | `kw`, `gw` | guida → `gwee dah` |
| h muta | si toglie | ho → `oh` |
| r finale di sillaba | vocale + `r` | per → `pair`, cor → `kohr` |
| due vocali su una nota | unite da `y` o `w` | Dio → `deeyoh`, no‿in → `noween` |

**Regole nate dalle prove:**

- **Ogni sillaba è una parola a sé**, senza trattini. Se le unisci, Cantai le ridivide all'inglese e canta fuori tempo.
- **Mai una `h` in mezzo** a due vocali: si sentirebbe. Usa `y` o `w`.
- **Mai `ch`** per la c dolce: può diventare k. Usa `tch`.
- `gn` e `gli` scritti `ny` e `ly` vengono storpiati: meglio `n` e `l`.
- Se esiste una parola inglese con quel suono, usala: `pair`, `tie`, `too`.
- Una sillaba con `ria` su nota lunga suona "ri-a": sposta la r prima. Adoriamo → `ah dohr yah moh`.
- Cambia **una sillaba per volta** e riascolta.

Esempio: *Dio ci benedirà* → `deeyoh tchee beh neh dee rah`.

Le sillabe già provate sono nella tabella `ITALIAN` di `tools/cantai_scores.py`. Se ne manca una, il programma la elenca e la chat la aggiunge con queste regole.

## Problemi comuni

| Problema | Rimedio |
|---|---|
| Canta "aah" dalla seconda strofa | Hai aperto lo spartito normale: usa il file del punto B |
| Una sillaba è muta o in anticipo | Controlla che ogni sillaba sia una parola separata |
| Nell'app suona ancora il piano | Nome del file o della cartella sbagliato, oppure hai cambiato tonalità: le voci esistono solo in quella originale |
| Le voci sono sfasate | Un file è stato tagliato all'inizio o esportato a velocità diversa |
