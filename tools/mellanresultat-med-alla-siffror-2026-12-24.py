r"""Kvalitetslyftet omgång 226: ett mellanresultat visas med de siffror som nästa steg räknar med.

Facit visade ”v ≈ 15,5 m/s” och räknade sedan med 15,47 eller 1,194 utan att eleven såg var siffrorna kom ifrån. Nu visar
uträkningen alla siffror som används, och bara svarsraden är avrundad. Raderna i listan är `id | visat | använt`.

    python -X utf8 tools/mellanresultat-med-alla-siffror-2026-12-24.py [--skriv] [--visa]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LISTA = os.path.join(HAR, 'mellanresultat-med-alla-siffror-2026-12-24.txt')

# Kort där talen i uträkningen måste ändras på flera ställen för att sista siffran ska stämma.
SARSKILDA = {
    'fy1': {
        '4.108': [(r'9{,}82\approx2{,}95\ ', r'9{,}82=2{,}946\ ')],
        '4.596': [(r'2{,}269', r'2{,}27')],
        '4.722': [(r'\approx9{,}91\ ', r'\approx9{,}9096\ '), (r'\frac{9{,}91}{0{,}40}\approx24{,}8\ ', r'\frac{9{,}9096}{0{,}40}\approx24{,}77\ ')],
        '4.733': [(r'\approx1{,}249\ ', r'\approx1{,}2487\ '), (r'1{,}249\approx0{,}443\ ', r'1{,}2487\approx0{,}4433\ ')],
        '4.910': [(r'\approx805{,}2\ ', r'=805{,}24\ '), (r'805{,}2-', r'805{,}24-'), (r'\approx1{,}68\ ', r'\approx1{,}6834\ '),
                  (r'1{,}683\cdot2{,}5\approx4{,}21\ ', r'1{,}6834\cdot2{,}5\approx4{,}209\ '), (r'1{,}683\cdot', r'1{,}6834\cdot')],
        '5.122': [(r'\approx70{,}7\ ', r'=70{,}704\ '), (r'\frac{70{,}7}{0{,}55}\approx129\ ', r'\frac{70{,}704}{0{,}55}\approx128{,}6\ ')],
        '5.3': [(r'\frac{67{,}93}{0{,}38}\approx179\ ', r'\frac{67{,}93}{0{,}38}\approx178{,}8\ ')],
        '5.54': [(r'\frac{180}{0{,}22}\approx818\ ', r'\frac{180}{0{,}22}\approx818{,}2\ '), (r'\approx818-180=638\ ', r'=818{,}2-180\approx638\ ')],
        '8.424': [(r'\approx0{,}1116\ ', r'\approx0{,}11161\ '), ('0,1116 cm³', '0,11161 cm³'), (r'1{,}116\cdot', r'1{,}1161\cdot'),
                  (r'\approx2{,}56\ \mathrm{m}\]', r'\approx2{,}5623\ \mathrm{m}\]')],
    },
    'fy2': {
        '1.69': [(r'5{,}66', r'5{,}657'), (r'\approx7{,}0\ ', r'\approx6{,}984\ '), (r'6{,}98\approx40\ ', r'6{,}984\approx39{,}5\ ')],
    },
    'mato1': {
        '4.609': [(r'A_1=\sin^{-1}(0{,}8)\approx53{,}1^\circ', r'A_1=\sin^{-1}(0{,}8)\approx53{,}13^\circ'),
                  (r'A_2=180^\circ-53{,}1^\circ=126{,}9^\circ', r'A_2\approx180^\circ-53{,}13^\circ=126{,}87^\circ')],
    },
}


def monster(tal):
    hel, _, dec = tal.partition(',')
    grupp = hel if len(hel) < 4 else hel[:-3] + r'(?:\\,)?' + hel[-3:]
    return re.compile(r'((?:\\approx|=)\s*-?)' + grupp + (r'\{,\}' + dec if dec else '') + r'(?!\d|\{,\}|\\,\d)')


def latex(tal, forut):
    hel, _, dec = tal.partition(',')
    if len(hel) >= 5 or (len(hel) == 4 and r'\,' in forut):
        hel = hel[:-3] + r'\,' + hel[-3:]
    return hel + ('{,}' + dec if dec else '')


def byt(s, visat, anvant):
    m = monster(visat)
    exakt = anvant.startswith('= ')
    anvant = anvant.removeprefix('= ')

    def rad(t):
        if exakt or t[1][0] != '=':
            return (t[1].replace('\\approx', '=') if exakt else t[1]) + latex(anvant, t[0])
        return t[0]

    def display(d):
        return m.sub(rad, d[0])
    return re.sub(r'\\\[[\s\S]*?\\\]', display, s)


def main(skriv, visa):
    rader = {}
    for rad in open(LISTA, encoding='utf-8').read().split('\n'):
        if rad.startswith('# '):
            lista = rader.setdefault(rad[2:].strip(), [])
        elif rad.strip():
            lista.append([x.strip() for x in rad.split('|')])
    for kurs, par in rader.items():
        k = Kortbyte(kurs)
        kort = {}
        for id_, visat, anvant in par:
            q = kort.setdefault(id_, k.kopia(id_))
            fore = q['s']
            q['s'] = byt(q['s'], visat, anvant)
            for d in q.get('spelDelar') or []:
                if d.get('s'):
                    d['s'] = byt(d['s'], visat, anvant)
            assert monster(anvant.removeprefix('= ')).search(q['s']), (kurs, id_, visat, anvant)
            if visa and q['s'] != fore:
                for a, b in zip(re.findall(r'\\\[[\s\S]*?\\\]', fore), re.findall(r'\\\[[\s\S]*?\\\]', q['s'])):
                    if a != b:
                        print(id_, b)
        for id_, byten in SARSKILDA.get(kurs, {}).items():
            q = kort.setdefault(id_, k.kopia(id_))
            for a, b in byten:
                assert a in q['s'] or b in q['s'], (kurs, id_, a)
                q['s'] = q['s'].replace(a, b)
                for d in q.get('spelDelar') or []:
                    d['s'] = d['s'].replace(a, b)
            if (kurs, id_) == ('fy1', '8.424'):
                # Delkort b ger volymen 1,116·10⁻⁷ m³ i frågan, så facit räknar med det.
                d = q['spelDelar'][1]
                d['s'] = d['s'].replace(r'1{,}1161\cdot', r'1{,}116\cdot')
        for q in kort.values():
            k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
