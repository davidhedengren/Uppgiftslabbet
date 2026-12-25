r"""Kvalitetslyftet omgång 277: stavfel och småord i de sex bankerna.

Alla ord i bankerna är jämförda med vanligare ord som skiljer en bokstav, och alla ordpar med sin sammanskrivning.
Kvar fanns fyra stavfel, fyra talspråksformer (nerför, nertill), tre kort där en formel var delad mellan text och formelskrift och två kommentarer i Ma1 som sa fel sak (0.60 "nämnaren ska inte adderas", 7.91 "bara indata behöver
kontrolleras" fast ett annat alternativ säger att svaret också ska rimlighetsbedömas).

    python -X utf8 tools/stavfel-och-smaord-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYT = {
    'fy1': {
        '3.237': [('hela tidskillnaden', 'hela tidsskillnaden')],
        '2.46': [('massaaxeln', 'massaxeln')],
        '9.584': [('Massskillnaden', 'Masskillnaden'), ('massskillnad', 'masskillnad')],
        '4.909': [('massskillnad', 'masskillnad')],
        '4.487': [('rullar nerför', 'rullar nedför')],
        '5.793': [('åker nerför', 'åker nedför')],
        '9.291': [('m(²H) = 2,014102 u, m(³He) = 3,016029 u',
                   r'\(m({}^{2}\mathrm{H})=2{,}014102\) u, \(m({}^{3}\mathrm{He})=3{,}016029\) u')],
    },
    'fy2': {'3.12': [(r'elektriskt fält E = \(3{,}0', r'elektriskt fält \(E=3{,}0')]},
    'mato2': {'1.730': [(r'På enhetscirkeln är P = \((', r'På enhetscirkeln är \(P=(')]},
    'ma1': {
        '7.451': [('rulla nerför', 'rulla nedför')],
        '6.90': [('nertill', 'nedtill')],
        '7.91': [('Samma formel används varje gång, så bara indata behöver kontrolleras.',
                  'Formeln skrivs en gång och används varje gång, så risken att räkna fel blir mindre.')],
        '0.60': [('Det är nämnarna som ska göras lika, och nämnaren ska inte adderas.',
                  'Det är nämnarna som ska göras lika, och sedan är det täljarna som adderas.')],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q = k.kopia(uid)
            ersatt(q, par)
            k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
