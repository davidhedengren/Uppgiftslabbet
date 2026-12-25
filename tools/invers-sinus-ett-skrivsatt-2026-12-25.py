# -*- coding: utf-8 -*-
"""Omgång 341 (2026-12-25): inversa funktioner skrivs sin⁻¹, cos⁻¹ och tan⁻¹ i alla banker.

Ma1 och Ma3c skrev redan så, och miniräknaren i Kunskapsgymmet har samma knappar. Ma4, Fy1 och Fy2
blandade med arcsin, arccos och arctan. Argumentet står i parentes.
Byter i facit (kort och delkort) och i rubriklistorna för Ma4.
Körs: python -X utf8 tools/invers-sinus-ett-skrivsatt-2026-12-25.py [--skriv]
"""
import glob, os, re, sys
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte

BRAK = r'\\[dt]?frac(?:\{(?:[^{}]|\{[^{}]*\})*\}|\d)(?:\{(?:[^{}]|\{[^{}]*\})*\}|\d)'

def byt(s, tal=r'\d+(?:\{,\}\d+)?'):
    s = re.sub(r'\\arc(sin|cos|tan)(' + BRAK + ')', lambda m: r'\%s^{-1}\left(%s\right)' % m.groups(), s)
    s = re.sub(r'\\arc(sin|cos|tan)(' + tal + ')', lambda m: r'\%s^{-1}(%s)' % m.groups(), s)
    s = re.sub(r'\\arc(sin|cos|tan)(?=\\left\(|\()', lambda m: r'\%s^{-1}' % m.group(1), s)
    s = re.sub(r'(\\(?:sin|cos|tan)\^\{-1\})(' + BRAK + ')', r'\1\\left(\2\\right)', s)
    return re.sub(r'(\\(?:sin|cos|tan)\^\{-1\})(' + tal + ')', r'\1(\2)', s)

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'mato1', 'mato2'):
        k, n = Kortbyte(kurs), 0
        for i in [i for i, q in k.Q.items() if re.search(r'arc|\^\{-1\}', str(q.get('s')) + str(q.get('spelDelar')))]:
            q = k.kopia(i); fore = repr(q)
            if q.get('s'): q['s'] = byt(q['s'])
            for d in q.get('spelDelar') or []:
                if d.get('s'): d['s'] = byt(d['s'])
                if r'Svara med \(\arccos\) eller' in (d.get('kgInstruktion') or ''): d['kgInstruktion'] = 'Svara exakt eller med tre decimaler.'
            if repr(q) != fore: k.byt(q); n += 1
        print(kurs, '%d kort ändrade' % n if n else 'inga ändringar'); k.spara(skriv)
    for p in glob.glob(os.path.join(HAR, 'ma4-rubriker-*.txt')):
        a = open(p, encoding='utf-8', newline='').read(); b = byt(a, r'\d+(?:,\d+)?')
        if a != b:
            print(os.path.basename(p), 'ändrad')
            if skriv: open(p, 'w', encoding='utf-8', newline='').write(b)
