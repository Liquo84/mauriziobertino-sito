# -*- coding: utf-8 -*-
"""Taglio corto di «Tempi remoti» per Natale (07/12/2026), a costo zero.

Stesso quadro, stessa voce e stessi suoni del reel del 29/10 (uscito l'01/11): cambiano durata e inizio.
Il primo durava 69 s, il 78 % ha saltato nei primi 3 s e la visione media è stata di 5,7 s (API di
Instagram, 07/12). Qui si parte dal gattino nel sacco, non dal quadro intero.
Le tre frasi sono già in cache: SOLO_CACHE ferma il generatore se una frase andasse pagata
(il piano ElevenLabs con la licenza commerciale è annullato dal 26/11).
Inquadrature: (centro x, centro y, larghezza) in pixel della foto 1600×1293; mai sotto 600 di larghezza.
"""
import os
QUI = os.path.dirname(os.path.abspath(__file__))
PROG = os.path.abspath(os.path.join(QUI, "..", "..", ".."))
FOTO = os.path.join(PROG, "immagini", "tempi-remoti.JPG")
USCITA = os.path.join(QUI, "2026-12-07 Reel corto - Tempi remoti.mp4")

VOCE = "HuK8QKF35exsCh2e7fLT"          # Carmelo La Rosa, come nel reel del 29/10
IMPOSTAZIONI = {"stability": 0.6, "similarity_boost": 0.75, "speed": 0.92}
SOLO_CACHE = True
APERTURA = 0
CODA = 0.8
FINALE = 2.4
CORPO = 62
CHIUSURA = ("Tempi remoti", "Maurizio Bertino, 1997")
CHIUSURA_DA = 3

INTERO = (800, 646, 1600)
SCENE = [
    {"voce": "Il figlio, in ginocchio, è felice: il suo regalo è un gattino, dentro un sacco.",
     "da": (420, 970, 700), "a": (400, 1010, 600)},
    {"voce": "È Natale, dentro un casolare. Una famiglia fa festa con quel poco che ha.",
     "da": (1080, 560, 720), "a": (960, 640, 1100)},
    {"voce": "Il quadro si chiama Tempi remoti. È del millenovecentonovantasette.",
     "sott": "Il quadro si chiama Tempi remoti. È del 1997.", "da": (900, 646, 1350), "a": INTERO},
]

T = os.path.join(QUI, "..", "tempi-remoti")
MUSICA = os.path.join(T, "2026-10-29 Musica documentario - ElevenLabs.mp3")
VOL_MUSICA = 0.18
E = os.path.join(T, "effetti")
AMBIENTE = [(os.path.join(E, "2026-10-29 Fuoco del camino - ElevenLabs.mp3"), 4.0)]
EFFETTI = [
    (os.path.join(E, "2026-10-29 Fruscio del sacco - ElevenLabs.mp3"), 4.0, (1, 0.0)),
    (os.path.join(E, "2026-10-29 Miagolio di gattino - ElevenLabs.mp3"), 1.6, (1, 2.6)),
    (os.path.join(E, "2026-10-29 Risata di bambino - ElevenLabs.mp3"), 0.5, (2, -0.7)),
]
