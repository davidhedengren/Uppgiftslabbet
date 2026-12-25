r"""Kvalitetslyftet omgång 287: riktiga minustecken i löptext och svarsrader som visar det programmet eller kalkylbladet visar.

    python -X utf8 tools/minustecken-och-utskrifter-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402


def svar(a, b):
    return [(f'<strong>Svar:</strong> {a}</p>', f'<strong>Svar:</strong> {b}</p>')]


RADER = {
    'fy1': {
        '8.144': [('potentialen -2,5 V', 'potentialen −2,5 V')],
        '2.20': [('-40 °C till K', '−40 °C till K')],
    },
    'fy2': {
        '2.186': [('3,2 cm och -1,7 cm', '3,2 cm och −1,7 cm')],
        '2.187': [('-2,5 cm och -4 cm', '−2,5 cm och −4,0 cm'), (r'-2{,}5+(-4)=', r'-2{,}5+(-4{,}0)=')],
        # partikeln kan inte vara både en elektron och en neutron
        '4.503': [('En partikel har de Broglie-våglängden 0,30 nm.', 'En elektron och en neutron har samma de Broglie-våglängd, 0,30 nm.'),
                  ('Beräkna rörelseenergin hos en elektron.', 'Beräkna elektronens rörelseenergi.'),
                  ('Beräkna rörelseenergin hos en neutron.', 'Beräkna neutronens rörelseenergi.')],
    },
    'ma1': {
        '2.314': [('punkterna (-2,5), (0,1), (3,7).', r'punkterna \((-2,\,5)\), \((0,\,1)\) och \((3,\,7)\).')],
        '6.406': svar('9', 'Funktionen returnerar 9.'),
        '6.434': svar('Is', 'Programmet skriver ut <code>is</code>.'),
        '6.439': svar('10,5', 'Programmet skriver ut <code>10.5</code>, alltså 10,5.'),
        '6.441': svar('Programmet skriver ut 1 655.06.', 'Programmet skriver ut <code>1655.06</code>, alltså 1 655,06 kr.'),
        '6.450': svar('=SUMMA(B2:B5)', 'Formeln i B6 är <code>=SUMMA(B2:B5)</code>.'),
        '6.49': svar('=B2*C2', 'Formeln i D2 är <code>=B2*C2</code>.'),
        '6.451': svar('420', 'I C2 visas 420.'),
        '6.452': svar('=B2-C2', 'Formeln i D2 är <code>=B2-C2</code>.'),
        '6.453': svar('67', 'I C5 visas 67.'),
        '6.454': svar('21', 'Formeln ger värdet 21.'),
        '6.455': svar('11', 'Formeln ger värdet 11.'),
        '6.456': svar('=A3*B3', 'Formeln i C3 är <code>=A3*B3</code>.'),
        '6.457': svar('=B3*(1+&#36;E&#36;1)', 'Formeln i C3 är <code>=B3*(1+&#36;E&#36;1)</code>.'),
        '6.458': svar('1 215,51', 'I B6 visas 1 215,51.'),
        '6.459': svar('Ej godkänd', 'I C2 visas <code>Ej godkänd</code>.'),
    },
    'mato1': {i: [(f'Dela båda leden med -{n}', f'Dela båda leden med −{n}')] for i, n in (('1.1058', 1), ('1.1060', 1), ('1.1062', 2))},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
