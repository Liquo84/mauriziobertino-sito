# Regole dei reel

Spostate qui dal `CLAUDE.md` nella manutenzione del 03/11/2026, parola per parola.

- `social/reel/` — reel «tipo Superquark» (voce da documentario sui particolari di un dipinto):
  `gen_reel.py` più una cartella per opera con `opera.py` (testo, inquadrature, voce, suoni). Voce, musica
  ed effetti sonori da ElevenLabs (`eleven.py`, con la cache delle frasi già pagate). **La voce racconta
  anche le emozioni, e sotto ci sono i suoni della scena** (Davide, 29/10: «oltre che descrivere mi
  piacerebbe molto raccontare anche le emozioni, anche mettere qualche effetto audio per aiutare
  l'immersione (crepitio del fuoco, bambino che ride ecc...)»): le emozioni vengono dal commento di
  Maurizio sull'opera o da gesti che si vedono nel quadro, i suoni solo da cose che ci sono nel quadro.
  La musica si genera lunga quanto il reel, perché in loop riparte da capo. Video e audio sono fuori da git:
  il repository è pubblico. **Il reel finisce con una dissolvenza sul logo di Maurizio**, su fondo
  chiaro (Davide, 28/10: «alla fine: transizione e farei vedere il logo»). Musica di ElevenLabs anche
  sulla pagina di Maurizio: «Ovviamente, il piano va bene anche per Maurizio» (Davide, 28/10).
- **Prima di generare una voce nuova con ElevenLabs** si controlla che ci sia un piano a pagamento attivo: il Creator è annullato
  dal 26/11/2026 e senza piano a pagamento manca la licenza commerciale (journal di SE2 e di The Odds Lab). Le frasi, la musica e i
  suoni generati fino al 26/11 si possono usare: `SOLO_CACHE = True` in `opera.py` ferma il generatore se una frase andasse pagata.
  Senza voce: `MUTO = True` (esempio in `vite-in-pericolo/`).
- **Prima di programmare o pubblicare un reel con voce, musica o effetti di ElevenLabs** si accende l'etichetta IA: sul post si vede
  «Contenuti IA». Vale anche per un reel senza voce, con la sola musica di ElevenLabs. Meta chiede di dichiarare un audio realistico creato o
  modificato con l'IA, e fra gli esempi della guida di Instagram c'è «Una canzone generata dall'IA». Un contenuto senza l'etichetta richiesta
  non viene consigliato a chi non segue il profilo. Nell'app: mentre si crea il reel, «Aggiungi etichetta IA». Fonti lette il 07/12:
  https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/ (aggiornata il 02/12/2026) e
  https://help.instagram.com/761121959519495 (versione per iPhone).
