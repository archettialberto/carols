# 1. Crea e pubblica la tua app

Serve un computer con il browser. Non installi niente. I nomi dei pulsanti sono in inglese, come su GitHub.

## A. Apri un account GitHub (gratis)

1. Vai su https://github.com/signup e registrati. Scegli bene il nome utente: comparirà nel link dell'app.
2. Conferma l'indirizzo email.

## B. Fai la tua copia

1. Apri https://github.com/archettialberto/carols.
2. Premi **Use this template** → **Create a new repository**.
3. In **Repository name** scrivi un nome breve, minuscolo, senza spazi: per esempio `coro-san-marco`.
4. Lascia **Public** (con l'account gratuito la pubblicazione funziona solo così).
5. Premi **Create repository from template** e aspetta che compaia la tua copia.

*Non vedi "Use this template"?* Premi **Fork** → **Create fork**. Poi apri **Actions** e premi il pulsante
verde che abilita i workflow. Il resto è uguale.

## C. Accendi la pubblicazione

1. Nella **tua** copia apri **Settings** (in alto).
2. Nel menu a sinistra premi **Pages**.
3. Sotto **Build and deployment**, in **Source**, scegli **GitHub Actions**. Si salva da solo.

## D. Dai nome, voci e colori

1. Apri **Actions** (in alto).
2. A sinistra premi **Nuovo coro**, poi a destra **Run workflow**.
3. Compila:
   - **Nome del coro**: per esempio `Coro San Marco`
   - **Nome sotto l'icona**: massimo 14 caratteri, per esempio `San Marco`
   - **Voci**: dalla più acuta alla più grave, separate da virgole. Esempi: `Soprani, Contralti, Tenori, Bassi` ·
     `Donne, Uomini` · `Voce 1, Voce 2, Voce 3` · `Tutti`
   - **Emoji**: ⛪ 🎵 🎶 🙏 🔥 🌿 ⭐ 🌈 🐑 🌻 (alcune, come la colomba e la croce, non sono accettate perché si vedono male su certi telefoni)
   - **Colori**: azzurro, rosso, verde, viola, arancio
   - **Caratteri**: classico (da libro antico) o moderno
   - **Neve**: no, di solito
4. Premi il pulsante verde **Run workflow**.

Questo passo toglie i canti di Natale dalla tua copia e mette un breve canto di prova. Si fa **una volta sola**.

## E. Apri l'app

1. Resta in **Actions** e aspetta il segno verde ✓ su **Nuovo coro** e poi su **Pages** (qualche minuto; ricarica la pagina).
2. Il link è `https://NOMEUTENTE.github.io/NOME-REPOSITORY/`. Lo trovi anche in **Settings → Pages**.
3. Provala: premi Play sul canto di prova.

**Sul telefono:** apri il link. iPhone: Safari → Condividi → *Aggiungi alla schermata Home*.
Android: Chrome → menu ⋮ → *Aggiungi a schermata Home*.

## Se qualcosa va storto

| Vedi | Fai |
|---|---|
| ✗ rossa su **Pages** prima del passo D | Normale: la pubblicazione non era ancora pronta. Vai avanti. |
| ✗ rossa su **Nuovo coro** | Premi la riga, poi il passo con la ✗: il messaggio è in italiano (nome troppo lungo, emoji non adatta…). Correggi e ripeti D. |
| ✗ rossa su **Pages** dopo il passo D | Controlla il passo C, poi apri quella riga e premi **Re-run all jobs**. |
| Pagina "404" | Aspetta qualche minuto. Poi controlla il link: maiuscole e trattini contano. |
| Si vedono ancora i canti di Natale | Il passo D non è finito, o il telefono mostra la versione vecchia: ricarica. |
| Altro | Copia il testo dell'errore nella chat con il "Prompt 4" di [prompt.md](prompt.md). |

**Prossimo passo:** [aggiungi il primo canto](2-canti.md).
