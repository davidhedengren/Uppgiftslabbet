r"""Kvalitetslyftet omgång 295: formler och variabler i svarsinstruktionerna skrivs som i frågan, \(y=kx+m\) och inte y = kx + m.

Det eleven ska skriva på tangentbordet (sqrt(3), x^2+3x-1) och bokstäver för alternativ (A eller B) står kvar som vanlig text.
Dessutom får tre texter svenska citattecken eller ord i stället.

    python -X utf8 tools/formler-i-instruktioner-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

INSTR = [
    ('Skriv talfaktorn a och exponenten n i var', r'Skriv talfaktorn \(a\) och exponenten \(n\) i var'),
    ('Skriv k först', r'Skriv \(k\) först'),
    ('Skriv a och b i var', r'Skriv \(a\) och \(b\) i var'),
    ('som k·bⁿ och ange k och n i', r'som \(k\cdot b^n\) och ange \(k\) och \(n\) i'),
    ('som k·aⁿ och ange k och n i', r'som \(k\cdot a^n\) och ange \(k\) och \(n\) i'),
    ('som k·xⁿ och ange k och n i', r'som \(k\cdot x^n\) och ange \(k\) och \(n\) i'),
    ('Svara med n', r'Svara med \(n\)'),
    ('formen a:b', r'formen \(a:b\)'),
    ('konstanterna C och D', r'konstanterna \(C\) och \(D\)'),
    ('y = kx + m', r'\(y=kx+m\)'),
    ('Ange k i c)', r'Ange \(k\) i c)'),
    ('Svara med f, a och h', r'Svara med \(f\), \(a\) och \(h\)'),
    ('Fyll i a och b för skarven vid x = 1', r'Fyll i \(a\) och \(b\) för skarven vid \(x=1\)'),
    ('Skriv först A och sedan B.', r'Skriv först \(A\) och sedan \(B\).'),
    ('Fyll i c.', r'Fyll i \(c\).'),
    ('Fyll i d.', r'Fyll i \(d\).'),
    ('Ange a i första fältet och uttrycket g(x) i', r'Ange \(a\) i första fältet och uttrycket \(g(x)\) i'),
    ('formen r(cos v + i sin v) eller re^(iv)', r'formen \(r(\cos v+i\sin v)\) eller \(re^{iv}\)'),
    ('skrivas som bi.', r'skrivas som \(bi\).'),
    ('Svara med k med två', r'Ange \(k\) med två'),
    ('som y = … och x = …', r'som \(y=\dots\) och \(x=\dots\)'),
    ('som x = …', r'som \(x=\dots\)'),
    ('som y = …', r'som \(y=\dots\)'),
    ('formen a + bi', r'formen \(a+bi\)'),
    ('Ange b med', r'Ange \(b\) med'),
    ('Ange a och b med', r'Ange \(a\) och \(b\) med'),
    ('Ange v i', r'Ange \(v\) i'),
]
CITAT = {
    'ma1': {'2.53': [('“+8 liter”', '”+8 liter”'), ('“+8 %”', '”+8 %”')]},
    'mato1': {'1.40': [(r'Med "\(\le\)" ingår gränspunkterna.', r'Tecknet \(\le\) betyder att gränspunkterna ingår.')]},
    'mato2': {'4.534': [('"högst 3"', '”högst 3”'), ('"minst 2"', '”minst 2”')]},
}


def instruktion(s):
    for gammalt, nytt in INSTR:
        s = s.replace(gammalt, nytt)
    return s


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for id_, org in list(k.Q.items()):
            rader = CITAT.get(kurs, {}).get(id_)
            objekt = [org] + list(org.get('spelDelar') or [])
            if org.get('historisk') or not (rader or any(o.get('kgInstruktion') and instruktion(o['kgInstruktion']) != o['kgInstruktion'] for o in objekt)):
                continue
            q = k.kopia(id_)
            andrat = False
            for o in [q] + list(q.get('spelDelar') or []):
                if o.get('kgInstruktion') and instruktion(o['kgInstruktion']) != o['kgInstruktion']:
                    o['kgInstruktion'] = instruktion(o['kgInstruktion'])
                    andrat = True
            if rader and ersatt(q, rader):
                andrat = True
            if andrat:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
