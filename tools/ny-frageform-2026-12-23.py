#!/usr/bin/env python3
r"""Omgång 143: tre mängdkort som bara skilde sig åt i siffrorna får en ny frågeform.

Matf1 1.552 frågade efter 3 av 5 kronor, direkt efter 1.550 med 2 av 5 och samma svar. Nu frågar kortet efter minst 4 kronor.
Ma3c 4.297 och 4.224 gav \(a\), \(k\) och \(n\) färdiga. Nu läser eleven av dem ur början av följden och ur en procentuell ökning.

Körs: python -X utf8 tools/ny-frageform-2026-12-23.py [--skriv]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv


def steg(rubrik, formel='', text=''):
    return (f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '')
            + (f'<div class="facit-matte">\\[{formel}\\]</div>' if formel else '') + '</li>')


def facit(steglista, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steglista)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


KORT = {
    'matf1': {'1.552': {
        't': '<p>Ett rättvist mynt kastas 5 gånger. Bestäm sannolikheten för minst 4 kronor.</p>',
        'ledtrad': '<p>Vilka antal kronor räknas som minst 4? På hur många sätt kan vart och ett av dem inträffa?</p>',
        'rättSvar': '3/16',
        's': facit([
            steg('Räkna alla kastföljder', '2^5=32', 'Varje kast har två lika sannolika resultat.'),
            steg('Minst 4 kronor betyder 4 eller 5 kronor', r'\binom54+\binom55=5+1=6'),
            steg('Sannolikhet: gynnsamma utfall delat med möjliga', r'P=\frac{6}{32}=\frac{3}{16}'),
        ], r'\(\frac{3}{16}\)'),
    }},
    'mato1': {'4.297': {
        't': '<p>En geometrisk talföljd börjar \\(4,\\ 8,\\ 16,\\ \\ldots\\) Beräkna summan av de sex första termerna.</p>',
        'ledtrad': '<p>Vilken kvot har talföljden? Vad är \\(2^6\\)?</p>',
        's': facit([
            steg('Kvoten är en term delad med termen före', r'k=\frac84=2'),
            steg(r'Summaformeln: \(S_n=a\cdot\dfrac{k^n-1}{k-1}\) med \(a=4\), \(k=2\), \(n=6\)',
                 r'S_6=4\cdot\frac{2^6-1}{2-1}=4\cdot63=252'),
        ], r'\(252\)'),
    }, '4.224': {
        't': '<p>En geometrisk summa har fyra termer. Den första termen är 500 och varje term är 8 % större än den föregående. '
             'Bestäm summan.</p>',
        'ledtrad': '<p>Vilken förändringsfaktor hör till en ökning med 8 %? Vad är den i summan?</p>',
        's': facit([
            steg('Ökningen 8 % ger kvoten', r'k=1+0{,}08=1{,}08'),
            steg(r'Summaformeln: \(S_n=a\cdot\dfrac{k^n-1}{k-1}\) med \(a=500\), \(k=1{,}08\), \(n=4\)',
                 r'S_4=500\cdot\frac{1{,}08^4-1}{1{,}08-1}\approx2253{,}06'),
        ], r'\(2253{,}06\)'),
    }},
}

for kurs, kort in KORT.items():
    k = Kortbyte(kurs)
    andrade = []
    for uid, falt in kort.items():
        q = k.kopia(uid)
        assert not q.get('spelDelar'), uid
        if any(q.get(f) != v for f, v in falt.items()):
            q.update(falt)
            k.byt(q)
            andrade.append(uid)
    k.spara(SKRIV)
    print(kurs, len(andrade), ' '.join(andrade))
