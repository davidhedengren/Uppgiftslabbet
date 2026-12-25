r"""Kvalitetslyftet omgång 288: frågor som "För \(f(x)=…\), bestäm …" ställs direkt: "Bestäm … då \(f(x)=…\)" eller i två meningar.

Formuleringen "Bestäm f′(2) då f(x) = …" är godkänd i felrapporten 2026-12-07. Raderna finns i fragan-forst-2026-12-25.txt.

    python -X utf8 tools/fragan-forst-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

if __name__ == '__main__':
    skriv, kurser = '--skriv' in sys.argv, {}
    for rad in open(os.path.join(HAR, 'fragan-forst-2026-12-25.txt'), encoding='utf-8'):
        if rad.strip() and not rad.startswith('#'):
            nyckel, gammal, ny = rad.rstrip('\r\n').split(' | ')
            kurs, id_ = nyckel.split()
            kurser.setdefault(kurs, []).append((id_, gammal, ny))
    for kurs, rader in kurser.items():
        k = Kortbyte(kurs)
        par = {}
        for id_, gammal, ny in rader:
            par.setdefault(id_, []).append((gammal, ny))
        for id_, byten in par.items():
            q = k.kopia(id_)
            if ersatt(q, byten):
                k.byt(q)
        if kurs == 'mato2':
            # 4.28 blev samma uppgift som 4.73 när båda började "Låt z=-3+4i". 4.28 har fått ett annat tal.
            q = k.kopia('4.28')
            if q['rättSvar'][1] == 5:
                ersatt(q, [('-3+4i', '-8+6i'), ('-3-4i', '-8-6i'), ('(-3)^2+4^2', '(-8)^2+6^2'), (r'\sqrt{25}=5', r'\sqrt{100}=10'),
                           (r'|z|=5\)', r'|z|=10\)'), (r'^2=25\]', r'^2=100\]'), (r'\bar z=25', r'\bar z=100')])
                q['rättSvar'] = ['-8-6*i', 10, 100]
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
