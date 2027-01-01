# Un'app come questa per il tuo coro

Questa cartella serve a creare un'app di studio per **un altro coro**: parrocchia, gruppo di preghiera,
scuola. Stessa logica, canti, voci e colori tuoi. Non serve saper programmare.

- **App di esempio:** https://archettialberto.github.io/carols/
- **Codice:** https://github.com/archettialberto/carols (licenza MIT: puoi copiarlo e modificarlo, lasciando il file `LICENSE`)

## Che cosa fa l'app

Si apre dal telefono con un link. Per ogni canto mostra lo spartito che scorre, fa sentire tutte le voci o
una sola, rallenta, cambia tonalità, offre playlist da ascoltare e un PDF da stampare.

**Il suono è il pianoforte.** L'app lo crea da sola, gratis. Le voci cantate sono un extra facoltativo.

**Le voci le scegli tu**, da 1 a 8: `Soprani, Contralti, Tenori, Bassi`, oppure `Donne, Uomini`, oppure
`Tutti`. Ogni canto può usarne solo alcune.

## I passi

| | Passo | Dove | Tempo tuo |
|---|---|---|---|
| 1 | [Crea e pubblica la tua app](1-pubblicare.md) | GitHub, dal browser | circa 20 minuti, una volta |
| 2 | [Aggiungi i canti](2-canti.md) | chat + GitHub | dipende dal canto: il controllo delle note è la parte lunga |
| 3 | [Cambia colori e stile](3-aspetto.md) | chat + GitHub | facoltativo |
| 4 | [Aggiungi le voci cantate](4-voci-cantate.md) | MuseScore + Cantai | facoltativo, a pagamento |

Prima di iniziare guarda [quanto costa](costi.md): il percorso base è a **0 €**.

**Comincia così:** scarica [progetto.md](progetto.md) e [AGENTE.md](AGENTE.md) (pulsante **Download raw file**), allegali a Claude, ChatGPT
o Gemini e scrivi: *"Leggi progetto.md e dimmi da dove partiamo."* In alternativa copia il "Prompt 1" di [prompt.md](prompt.md).

## Basta una chat o serve altro?

**Basta una chat web.** Le chat leggono i file pubblici di GitHub e scrivono i file dei canti, ma di solito
non possono salvarli su GitHub: quello lo fai tu, con copia e incolla. Poi GitHub controlla il
canto, crea pianoforte e PDF e pubblica.

| | Chat web (Claude, ChatGPT, Gemini) | Agente collegato a GitHub (Claude Code sul web, Codex, Jules) |
|---|---|---|
| Legge le guide e il codice | sì | sì |
| Scrive il file di un canto | sì | sì |
| Lo salva su GitHub | no, lo fai tu | sì, tu approvi |
| Prova il codice prima di pubblicare | solo se la chat sa eseguire Python | sì |
| Adatto a | pochi canti, piccoli cambi di colore | molti canti, modifiche all'app |
| Costo | anche gratis | [vedi costi](costi.md) |

Anche gli agenti della seconda colonna si usano dal browser: niente da installare.

**Se la chat dice che non riesce ad aprire i link:** apri tu il file su GitHub, premi **Download raw file**
(la freccia in giù) e allegalo alla chat. I file indispensabili sono [progetto.md](progetto.md) e [AGENTE.md](AGENTE.md).

## Tre cose da sapere prima

1. **Tutto quello che carichi è pubblico.** Chiunque può vederlo. Niente numeri di telefono, elenchi di
   coristi, scansioni di libri.
2. **Diritti d'autore.** Molti canti liturgici e del Rinnovamento sono recenti e protetti: testo, musica e
   arrangiamento. Averne il libro non basta per pubblicarli. Chiedi il permesso all'editore o
   all'autore, oppure usa canti di pubblico dominio (anche l'armonizzazione deve esserlo).
3. **L'intelligenza artificiale sbaglia le note**, soprattutto leggendole da una foto. Ogni canto va
   ascoltato con lo spartito in mano prima di darlo al coro.

## Che cosa l'app non fa

Accordi per chitarra, terzine, note più brevi del sedicesimo e più di 8 voci non sono previsti.
Se ti servono, chiedi a un agente collegato a GitHub: è una modifica al programma.
