# -*- coding: utf-8 -*-
r"""Omgång 212: kalkylbladen säger att beloppen är i kronor

Tre kalkylbladskort visade timlön, pris och intäkt utan att säga i vilken valuta, men svarsrutan har enheten kr.

Kör:  python -X utf8 tools/kalkylblad-i-kronor-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

BYT = {
    '6.45': [('Kalkylbladet används för att beräkna lön.', 'Kalkylbladet används för att beräkna lön. Alla belopp är i kronor.')],
    '6.43': [('Kalkylbladet visar pris och antal.', 'Kalkylbladet visar pris i kronor och antal.')],
    '6.47': [('I kolumn C är rabatten inskriven som procent.', 'Priserna är i kronor. I kolumn C är rabatten inskriven som procent.')],
}

if __name__ == '__main__':
    k = Kortbyte('ma1')
    for uid, byten in BYT.items():
        q = k.kopia(uid)
        if ersatt(q, byten):
            k.byt(q)
    k.spara('--skriv' in sys.argv)
