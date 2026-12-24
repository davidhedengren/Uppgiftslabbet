r"""Kvalitetslyftet omgång 227: ”=” när uträkningen går jämnt ut, ”≈” när värdet är avrundat.

Listan har `id | led ≈ värde` för uträkningar där alla tal är givna och resultatet är exakt. KORT rättar sista siffran i
mellanresultat som inte följde av de tal som stod i uträkningen.

    python -X utf8 tools/jamnt-ut-ger-likhetstecken-2026-12-24.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LISTA = os.path.join(HAR, 'jamnt-ut-ger-likhetstecken-2026-12-24.txt')
KORT = {
    'fy1': {
        '4.722': [(r'9{,}909\ ', r'9{,}9096\ '), (r'\frac{9{,}909}', r'\frac{9{,}9096}')],
        '3.62': [(r'\approx88{,}89\ ', r'=88{,}88\ '), (r'\approx77{,}78\ ', r'=77{,}76\ '), (r'88{,}89-77{,}78', r'88{,}88-77{,}76')],
        '5.639': [('15{,}556', '15{,}555'), ('15,556', '15,555'), ('8,444', '8,445'), ('8{,}444', '8{,}445'), (r'188\,987', r'189\,000')],
        '5.168': [(r'(9{,}82+0{,}667)=9438', r'(9{,}82+0{,}667)\approx9438')],
        '3.340': [(r'\sqrt{2{,}75^2+2{,}165^2}=3{,}5', r'\sqrt{2{,}75^2+2{,}165^2}\approx3{,}5')],
    },
    'fy2': {
        '4.60': [(r'9{,}932\cdot', r'9{,}9324\cdot'), (r'1{,}986\cdot', r'1{,}9865\cdot')],
        '4.360': [('2{,}2706', '2{,}2707'), (r'\approx1{,}8946', r'=1{,}8947')],
        '2.503': [('1{,}0012762', '1{,}0012763')],
        '6.373': [(r'{0{,}99499}=3618', r'{0{,}99499}\approx3618')],
    },
    'ma1': {'3.612': [('1{,}0298', '1{,}0297')]},
    'mato1': {'2.1855': [('4{,}006777', '4{,}006779'), ('3{,}993232', '3{,}993234')]},
}


def main(skriv):
    rader = {}
    for rad in open(LISTA, encoding='utf-8').read().split('\n'):
        if rad.startswith('# '):
            kurs = rad[2:].strip()
        elif rad.strip():
            id_, led = rad.split(' | ')
            v, h = led.rsplit(r'\approx', 1)
            rader.setdefault(kurs, {}).setdefault(id_, []).append((led, v + '=' + h))
    for kurs in sorted({*rader, *KORT}):
        k = Kortbyte(kurs)
        alla = dict(rader.get(kurs, {}))
        for id_, par in KORT.get(kurs, {}).items():
            alla[id_] = alla.get(id_, []) + par
        for id_, par in alla.items():
            q = k.kopia(id_)
            for a, b in par:
                if b in q['s'] and (a not in q['s'] or a in b):
                    continue
                assert a in q['s'], (kurs, id_, a)
                q['s'] = q['s'].replace(a, b)
                for d in q.get('spelDelar') or []:
                    if d.get('s'):
                        d['s'] = d['s'].replace(a, b)
            k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
