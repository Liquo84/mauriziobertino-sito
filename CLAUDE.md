# Sito Maurizio Bertino

## Cos'è
Sito statico di `artemauriziobertino.com` (fino al 15/09/2026 `mauriziobertino.com`), ricostruito da zero per uscire da WordPress.
Solo HTML, CSS e un po' di JavaScript: niente database, niente abbonamento, niente aggiornamenti di sicurezza.
Vetrina delle opere di Maurizio: pittura (la sezione più ampia), scultura e riproduzioni di manufatti dei nativi d'America.

La guida completa in linguaggio non tecnico è in `LEGGIMI.md`: è scritta per Maurizio, non ripeterla qui.

## Obiettivo
Sostituire il sito WordPress. **Fatto**: il sito è online su GitHub Pages, si aggiorna da solo a ogni modifica caricata e non costa nulla.

**Il dominio nuovo è `artemauriziobertino.com`**, comprato da Davide su **Register.it** il 15/09/2026 in promozione (0,50 € il primo anno), scadenza 15/09/2027, **online dal 17/09/2026**. I DNS stanno su Register.it: 4 record A verso GitHub (185.199.108-111.153), `www` CNAME verso `liquo84.github.io`, MX di Register.it da non toccare. **Nel pannello DNS di Register.it il nome del dominio principale si scrive per intero (`artemauriziobertino.com`)**: con `@` crea un sottodominio che si chiama davvero `@`; un record che esiste già (il `www` del parcheggio) si modifica, perché aggiungerne un altro dà «duplicato». **Prima della scadenza (15/09/2027) il dominio si trasferisce su un registrar economico** (Cloudflare, trasferimento possibile dopo 60 giorni dall'acquisto): costi e motivo stanno nella questione aperta del journal.

Il sito pubblica con un workflow di Actions (`.github/workflows/pubblica.yml`), in automatico a ogni push su `main`: **il file `CNAME` non serve ed è ignorato**. Il dominio si imposta in Settings → Pages (o `gh api -X PUT repos/Liquo84/mauriziobertino-sito/pages -f cname=...`), e `DOMINIO` in `_backup-wp/genera.py` deve coincidere.

## Vincoli e regole
- **Si pubblica solo la cartella `sito/`.** Il resto della cartella non va online.
- **Niente framework, niente CMS, niente database.** Il valore di questa ricostruzione è che resta un insieme di file.
- **Le foto originali stanno in un repository privato separato**, non in questo.
- **Tutte le opere sono in vendita** (Davide, 03/11: «Tutto è in vendita») **e sono tutte pezzi unici** (Davide, 16/11: «a, sono tutti pezzi unici»): nei testi si può scrivere «pezzo unico» di qualunque opera.
- **I testi pubblici sono concordati con Maurizio.** Non riscriverli di iniziativa: si propongono le modifiche e si aspetta l'ok. **Fanno eccezione gli articoli del Diario**: l'autore è Maurizio («può essere Maurizio senza problemi») e li approva Davide: «Gli articoli li approvo io» (Davide, 16/11). Il design del blog è in `design-blog-diario-2026-11-16.md`.
- **I titoli delle opere sono di Maurizio.** Non si ribattezzano, non si traducono, non si "puliscono". Se un titolo manca si usa **"Senza titolo"**, convenzione già in uso nel catalogo, mai un titolo inventato. Vale anche per i termini scomodi ("mazza da guerra"): decisione presa il 30/08, non riaprirla.

## Dove stanno le cose
- `sito/` — il sito vero e proprio (home, opere, tecnica, nativi, diario, contatti, 404, articoli, assets, img).
- `immagini/` — immagini di lavorazione, fuori dal sito pubblicato.
- `_backup-wp/` — **l'esportazione WordPress è archivio storico: si consulta, non si modifica e non si
  pubblica**; gli script e il catalogo invece si modificano. `genera.py` costruisce il sito da `_catalogo.json`
  e va lanciato dopo ogni modifica. **Prima di scrivere una modifica che per andare online chiede di rigenerare il sito**, si sa che `cc-plugin-privacy` ha rifiutato il lancio di `genera.py` da una sessione di Claude (25/11, 14/12, 28/12) e che l'eccezione della regola 9 generale copre Read ed Edit, non la generazione: lo si scrive a Davide (in una figlia, alla principale) prima di cominciare. Dopo un rifiuto ci si ferma e si riporta il messaggio, e `genera.py` non si fa partire da un altro script; `aggiungi-articolo.py` e `aggiungi-opera.py` lo lanciano da sé e si usano solo per un articolo o un'opera veri. `aggiungi-opera.py` inserisce una nuova opera
  (anche con più viste, `--viste`); `estrai.py` e `catalogo.py` servirono solo all'importazione
  iniziale e **non vanno rilanciati** (catalogo.py si rifiuta da solo, per non perdere le opere
  aggiunte dopo). `controlla-link.py` è il controllo dei link del check del lunedì: percorre il sito
  online e dà pagine, risorse, link esterni e quelli non a posto (`/opt/homebrew/bin/python3 _backup-wp/controlla-link.py`).
- `social/` — piano editoriale e `genera-social.py`, che costruisce le immagini nei tre formati
  dalle foto del sito. Le immagini prodotte sono in `.gitignore`: si rigenerano con un comando.
  Lo script non si tocca (formato confermato il 01/09): le uscite nuove si aggiungono a `social/uscite.json`.
- `social/reel/` — reel «tipo Superquark» (voce da documentario sui particolari di un dipinto).
  **Prima di fare o rifare un reel si legge `social/reel/REGOLE.md`**: generatore, voce, suoni, musica, finale.
- `immagini/chat-maurizio/` — screenshot della chat in cui Maurizio dà titoli e dati delle opere
  (stanno negli originali, repository privato).
- `LEGGIMI.md` — guida per Maurizio. `design-blog-diario-2026-11-16.md` — design corto del blog «Diario» (16/11), approvato da Davide il 16/11 (commit 1625306).
- `ANTEPRIMA.md` — i passi per vedere il sito in anteprima prima di caricare una modifica.
- `JOURNAL.md` — diario di lavoro; le voci fino all'11/11/2026 (tutte) stanno in `JOURNAL-archivio-2026.md`.
- **File nuovi:** Le foto nuove di un'opera vanno in `immagini/` con un nome che dice l'opera (`cavallo-rampante-fronte.jpg`). Se non è ancora chiaro a quale opera appartengono, passano da `immagini/da-catalogare/`. Quelle mandate su WhatsApp si rinominano quando entrano. I nomi `img_…` di WordPress restano come sono. I documenti del sito vanno in `documenti/` come `AAAA-MM-GG <tipo> <fornitore> <numero>.pdf`.

## Come lavoriamo qui
- Il diario è in `JOURNAL.md`: leggilo in apertura, scrivi le decisioni quando le prendi. Una regola o una procedura da riusare si scrive qui nello stesso turno in cui nasce (in una sessione figlia della Direzione, una riga che nasce da un messaggio della principale non la scrivi tu: le mandi il Prima/Dopo esatto, diario-progetto, Modalità 2); se il messaggio di Davide contiene una domanda, prima la risposta in chat, poi i file (regola 30 generale).
- **Soglia di questo CLAUDE.md: 98 righe**, quelle rimaste dopo la manutenzione del 29/10 (Davide: «la soglia è ok»). Oltre, la manutenzione la fa Claude in chiusura, senza chiederla (Davide, 13/11: «la manutenzione falla sempre tu»).
- Le nuove opere si aggiungono con `aggiungi-opera.py`, non a mano nell'HTML; gli articoli del Diario con `_backup-wp/aggiungi-articolo.py` (testo approvato in un file, `--opera` col titolo esatto dell'opera nel catalogo: collega l'articolo al visore di Opere; istruzioni in testa allo script).
- **Prima di aggiungere un'opera si cerca il titolo in `_catalogo.json`.** Vale anche quando
  Maurizio la manda come se fosse nuova: spesso sono foto migliori di un'opera già pubblicata,
  e in quel caso si sostituisce l'immagine nella scheda esistente invece di crearne una seconda.
  `aggiungi-opera.py` intercetta i doppioni sul nome del file, mai sul titolo. Regola del 10/09.
- **Quando Maurizio indica un'opera a parole** («il viale autunnale», «il vecchio in terracotta»),
  prima di applicare il dato si cercano tutte le schede che la descrizione può indicare, non solo
  quelle incomplete del PDF, e si guarda a quale foto risponde ogni messaggio. Nel dubbio si chiede
  a Davide con le foto affiancate. Un abbinamento già applicato resta una lettura nostra, non una
  frase di Maurizio: se un messaggio o una foto nuova non torna, si rimette in discussione prima
  l'abbinamento e poi il dato nuovo (29/09).
- **Le foto delle opere si ritagliano sulla tela**: niente cornice, niente muro, prospettiva raddrizzata sui quattro angoli. È la convenzione di tutto il catalogo.
- **Le modifiche al sito si caricano su GitHub senza chiedere**, purché siano state verificate
  prima: pagine rigenerate con `genera.py` e controllo che nulla sbordi né a 1280 né a 375px.
  **Prima di caricare una modifica al sito si legge `ANTEPRIMA.md`**: il pannello del browser non legge
  la Scrivania, e lì ci sono i passi per servire il sito da una copia.
  Poi si dice a Davide com'è andata, workflow compreso. Regola del 01/09: chiedere ogni volta
  allungava il giro senza aggiungere sicurezza, visto che `main` è ciò che va online.
- **Ogni elemento toccabile (icone, pulsanti) ha un'area di almeno 44×44px**, anche se
  l'icona disegnata è più piccola: si allarga il riquadro e lo si riassorbe con margini negativi (30/08).
- **Quando un canale esiste già, il tono si rileva, non si progetta.** Prima di scrivere
  qualsiasi testo social si legge `social/TONO-DI-VOCE.md` (prima persona, storia, chiusura con
  un numero, blocco `📐` e `📩 Per info e acquisto`). Mai didascalie da museo in terza persona.
  Regola del 01/09.
- **Nella regia al copywriter (post, reel) un oggetto della foto si nomina solo se si riconosce di sicuro**;
  nel dubbio si descrive per forma e colore (casi del 28/10 nel file di esempi). **Prima di mandare a Davide per l'ok un post o un articolo già scritto** (il piano di un blocco preparato in un'altra sessione, anche quando la richiesta è solo «rileggili»), le frasi che dicono cosa si vede si rileggono sui ritagli ingranditi della foto (`magick <foto> -crop 2x2@`, più un ritaglio per ogni scritta), come al passo 7 della skill copywriter: per prime quelle con «non», «solo», «da solo», «tutti», e ogni posizione («sul bordo», «a destra»). Il catalogo controlla misure e anni, non la foto.
- **Restano da confermare volta per volta**, e non si fanno mai di iniziativa: cancellare contenuti, toccare il dominio, scrivere a Maurizio, pubblicare sui social a suo nome.
- **Sui social Claude non pubblica né programma senza l'ok di Davide su quel testo** (Davide, 22/12:
  «617. b»). Il 21/12 l'ok riferito dalla principale («609. a», «Sì, tutti e tre: li programmiamo noi»)
  non è bastato: il controllo automatico ha fermato il clic «Programma», e quel clic non si rifà. In quel
  caso Claude prepara i pezzi (immagini col nome datato nella cartella delle note, testo per Facebook e
  per Instagram, data e ora) e Davide li programma con Muse, come per il blocco 5 (22/12: «612. b»).
  **Le didascalie social non passano da Maurizio, le approva Davide** (01/09): la
  regola dei testi concordati con Maurizio vale per i testi del sito. Con Maurizio si verificano solo
  le frasi segnate «da confermare» nel piano, e le verifica Davide (30/08).
- **Il consuntivo di ogni blocco social si mette in calendario prima del blocco successivo**, il lunedì prima: si leggono i numeri e si prepara il blocco nuovo (01/09).
- **I dati social si leggono così:** per Instagram si lancia `python3 -u ~/Desktop/Direzione/piattaforma/social/leggi_pagina.py maurizio`
  (sola lettura) e si apre il `.md` che scrive in `~/Desktop/Direzione/dati/social/maurizio/`: profilo, e post e reel degli ultimi 90 giorni.
  Storie e pagina Facebook si leggono in Meta Business Suite (Insight → Contenuti), nel Chrome collegato, in sola lettura
  (esempio: `social/2026-12-07 Meta Business Suite contenuti 09-11 06-12.md`). Dal 31/10 Facebook non dà più la copertura: le persone sono «Account che hanno visualizzato».
  **Prima di aprire Business Suite per programmare un post con foto** si legge per intero `~/.claude/projects/-Users-davideliquori/memory/meta-business-suite-foto-dal-chrome.md` (memoria di ~: da questa cartella non si carica). Business Suite non accetta `file_upload`, il riquadro della Pagina su facebook.com sì (21/12: post bloccati su Business Suite finché la principale non ha indicato il file).
- **Il WhatsApp del sito (331 438 5178, `genera.py`) è il numero di Davide, ed è voluto**: «Maurizio
  è molto poco tecnologico, quindi l'abbiamo messo appositamente» (Davide, 28/10). **Dal 03/11 anche la
  mail dei Contatti è di Davide** (`davide.liquori12@gmail.com`; Davide, «a» a «sostituisco la mail di
  Maurizio con la tua»). Sul WhatsApp del Mac il numero è la chat «Liquoo 🏹» (`leggi_chat` su `393314385178`), che è quasi tutta lavoro SE2: foto e
  dati di Maurizio ci arrivano solo se Davide li inoltra. Prima di scrivere «da Maurizio niente di
  nuovo» si chiede a Davide se ha ricevuto qualcosa.

**Esempi delle regole generali:** i casi di questo progetto che hanno fatto nascere le regole del CLAUDE.md generale stanno in `esempi-regole-generali.md`, in questa cartella: all'apertura si leggono dopo questo file.
