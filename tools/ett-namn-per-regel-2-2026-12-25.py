r"""Kvalitetslyftet omgång 309: samma regel heter och skrivs likadant i alla facit i Ma3c och Ma4.

- "Kubregeln" heter Kuben av en summa.
- "Huvudsatsen" heter Integralkalkylens huvudsats, även i två ledtrådar.
- Areasatsen skrivs T = ab sin C / 2, som i de flesta korten.
- Derivatan av sinus och cosinus skrivs D(sin x) och D(cos x).

    python -X utf8 tools/ett-namn-per-regel-2-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def ma3(s):
    s = s.replace(r'Kubregeln: \((a\pm1)^3', r'Kuben av en summa eller en differens: \((a\pm1)^3').replace('Kubregeln', 'Kuben av en summa')
    s = s.replace('Huvudsatsen', 'Integralkalkylens huvudsats').replace('enligt huvudsatsen', 'enligt integralkalkylens huvudsats').replace('säger huvudsatsen', 'säger integralkalkylens huvudsats')
    s = s.replace(r'\dfrac12ab\sin C', r'\dfrac{ab\sin C}{2}').replace(r'\dfrac12ab\sin v', r'\dfrac{ab\sin v}{2}')
    s = s.replace(r'\[A=\frac{42\cdot', r'\[T=\frac{42\cdot').replace(r'\[A=\frac12\cdot14\cdot9\cdot\sin110^\circ', r'\[T=\frac{14\cdot9\cdot\sin110^\circ}{2}').replace(r'\[A\approx1105\ ', r'\[T\approx1105\ ')
    s = s.replace(r'Beräkna \(\dfrac{ab\sin v}{2}\) för varje triangel. Vad gäller', 'Hur får du arean ur två sidor och vinkeln mellan dem? Vad gäller')
    return re.sub(r'\\frac12\\cdot(\d)\\cdot(\d)\\cdot(\\sin\d+\^\\circ)(?=[=\\])', r'\\frac{\1\\cdot\2\\cdot\3}{2}', s)


def ma4(s):
    return re.sub(r'D\\,\\(sin|cos)\s*(kx|x)', r'D(\\\1 \2)', s)


FALT = ('s', 'ledtrad')
if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, f in (('mato1', ma3), ('mato2', ma4)):
        k = Kortbyte(kurs)
        for q0 in list(k.Q.values() if isinstance(k.Q, dict) else k.Q):
            objekt = [q0, *(q0.get('spelDelar') or [])]
            if all(f(o[n]) == o[n] for o in objekt for n in FALT if o.get(n)):
                continue
            q = k.kopia(q0['id'])
            for o in [q, *(q.get('spelDelar') or [])]:
                for n in FALT:
                    if o.get(n):
                        o[n] = f(o[n])
            k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
