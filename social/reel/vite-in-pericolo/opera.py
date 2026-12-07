# -*- coding: utf-8 -*-
"""Reel breve «Vite in pericolo (covid)» (07/12/2026): senza voce, frasi a schermo e musica.

Perché corto e senza voce: del primo reel (69 s) il 78 % ha saltato nei primi 3 s e la visione media è
stata di 5,7 s (API di Instagram, 07/12). Si parte sugli artigli, non dal quadro intero.
Testi del copywriter, rivisti a freddo il 07/12; in attesa dell'ok di Davide.
Inquadrature: (centro x, centro y, larghezza) in pixel della foto 1600×1411; mai sotto 600 di larghezza.
"""
import os
QUI = os.path.dirname(os.path.abspath(__file__))
PROG = os.path.abspath(os.path.join(QUI, "..", "..", ".."))
FOTO = os.path.join(PROG, "immagini", "whatsapp-image-2021-07-22-at-12.19.20-2-1.jpeg")
USCITA = os.path.join(QUI, "2026-12-07 Reel prova senza voce - Vite in pericolo.mp4")

MUTO = True
APERTURA = 0
CODA = 0.4
FINALE = 2.2
CORPO = 62
CHIUSURA = ("Vite in pericolo (covid)", "Maurizio Bertino, 2020")
CHIUSURA_DA = 7                        # il cartello arriva dopo l'ultima frase, sul quadro intero

INTERO = (800, 705, 1580)
SCENE = [
    {"voce": "Gli artigli sono già affondati nella lepre.", "sec": 2.6, "da": (560, 1030, 680), "a": (545, 1020, 600)},
    {"voce": "Lei ha la bocca aperta, e non tocca più terra.", "sec": 3.0, "da": (450, 880, 600), "a": (640, 1060, 760)},
    {"voce": "Sopra di lei il falco ha ancora le ali aperte.", "sec": 3.0, "da": (790, 640, 600), "a": (1010, 560, 1150)},
    {"voce": "In fondo, oltre il grano, un paese con la torre.", "sec": 2.8, "da": (1270, 1000, 660), "a": (1220, 1030, 600)},
    {"voce": "Il quadro è datato 17 aprile 2020. L'Italia era chiusa in casa.", "sec": 3.8, "da": (1270, 1110, 640), "a": (1290, 1140, 600)},
    {"voce": "Maurizio Bertino l'ha chiamato Vite in pericolo. Fra parentesi: covid.", "sec": 4.0, "da": (760, 780, 1150), "a": INTERO},
    {"voce": "", "sec": 2.2, "da": INTERO, "a": INTERO},
]

# Musica già pagata (Eleven Music v2.5, 29/10, piano Creator attivo): nessuna spesa nuova
MUSICA = os.path.join(QUI, "..", "tempi-remoti", "2026-10-29 Musica documentario - ElevenLabs.mp3")
VOL_MUSICA = 0.8
