# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 326: rubriken namnger deriveringsregeln, och talet e nämns inte vid gränsvärden.

"Derivera" sa inte vilken regel som används. "Ta ln" och "Logaritmera" heter nu "Logaritmera båda leden" som i
övriga facit. Ma3c 1.1676 (gränsvärde) berättade om talet e, som eleverna inte har mött där (beslut av läraren).

    python -X utf8 tools/deriveringsregeln-namnges-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from ersatt import ersatt  # noqa: E402

RUB = '<p class="facit-rubrik">%s</p>'
POTENS = r'Potensregeln: \(D(x^n)=nx^{n-1}\)'
EXP = r'Derivatan av en exponentialfunktion: \(D\,e^{kx}=ke^{kx}\)'
RUBRIKER = {
    'matf1': {'3.207': ('Derivera funktionen', r'Derivatan av en potens: \(D\,x^n=nx^{n-1}\)'),
              '4.320': ('Derivera funktionen', EXP), '4.569': ('Derivera funktionen', EXP)},
    'mato1': {i: ('Derivera', POTENS) for i in (
        '2.153 2.180 2.191 2.195 2.196 2.235 2.262 2.271 2.274 2.316 2.349 2.369 2.521 2.527 '
        '3.07 3.117 3.243 3.279 3.359 3.757').split()},
    'mato2': {'2.39': ('Derivera', POTENS), '2.440': ('Derivera', r'Derivatan av \(x+1\) är 1')},
}
LOG = 'Logaritmera båda leden'
TEXTER = {'mato1': {'1.1676': [(
    r'blir det aldrig mer än cirka 2 718 kr. Beloppet närmar sig \(1\,000\cdot2{,}71828\ldots\) kr. '
    r'Talet \(2{,}71828\ldots\) kallas \(e\), och det kommer tillbaka när du deriverar exponentialfunktioner.',
    'blir det aldrig mer än cirka 2 718 kr.')],
    # Samma namn i svaret som i rubriken.
    '3.269': [('Integralkalkylens fundamentalsats används.', 'Integralkalkylens huvudsats används.')]}}


def falt(q):
    return [q.get('s') or ''] + [d.get('s') or '' for d in q.get('spelDelar') or []]


if __name__ == '__main__':
    for kurs, rubriker in RUBRIKER.items():
        k = Kortbyte(kurs)
        par = {i: [(RUB % a, RUB % b)] for i, (a, b) in rubriker.items()}
        for i, p in TEXTER.get(kurs, {}).items():
            par.setdefault(i, []).extend(p)
        for i, q in k.Q.items():
            if q.get('historisk'):
                continue
            for g in ('Logaritmera', 'Ta ln'):
                if any(RUB % g in s for s in falt(q)):
                    par.setdefault(i, []).append((RUB % g, RUB % LOG))
        for i, p in par.items():
            q = k.kopia(i)
            if ersatt(q, p):
                k.byt(q)
        print(kurs, *k.spara('--skriv' in sys.argv), sep='\n')
