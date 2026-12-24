r"""Kvalitetslyftet omgång 229: ”Med hur stor kraft påverkar spiken magneten?” i stället för ”Hur stor kraft påverkar spiken magneten med?”.

Med ordet ”med” först ser eleven direkt vem som påverkar vem. Några korta frågor utan verb är också utskrivna.

    python -X utf8 tools/med-hur-stor-kraft-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

MED = [
    (re.compile(r'Hur stor (medelkraft|kraft) ([^?<>]{2,120}?) med\?'), r'Med hur stor \1 \2?'),
    (re.compile(r'Vilken fart (lämnar bollen foten|lyfts lasten) med\?'), r'Med vilken fart \1?'),
    (re.compile(r'Vilken frekvens (spelar högtalarna|svänger kretsen) med\?'), r'Med vilken frekvens \1?'),
    (re.compile(r'Vilket läge ska vredet stå i\?'), r'I vilket läge ska vredet stå?'),
]
TEXT = {
    'fy1': {'9.54': [('Vilket atomnummer?', 'Vilket atomnummer har slutprodukten?')]},
    'ma1': {
        '7.68': [('Hur många milliliter?', 'Hur många milliliter är det?'), ('Hur många kubikmeter?', 'Hur många kubikmeter är det?')],
        '5.526': [('Vilket problem finns?', 'Vilket problem finns med undersökningen?')],
        '5.535': [('Vilken felkälla finns?', 'Vilken felkälla finns i undersökningen?')],
    },
    'mato2': {'1.492': [('Vilket dagnummer inträffar modellens minimum?', 'Vid vilket dagnummer är dagen kortast enligt modellen?')]},
}


def ga(x, f):
    if isinstance(x, dict):
        for n, v in x.items():
            if isinstance(v, str):
                x[n] = f(v)
            else:
                ga(v, f)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, str):
                x[i] = f(v)
            else:
                ga(v, f)


def traffar(x):
    if isinstance(x, dict):
        return any(traffar(v) for v in x.values())
    if isinstance(x, list):
        return any(traffar(v) for v in x)
    return isinstance(x, str) and (' med?' in x or 'stå i?' in x) and any(m.search(x) for m, _ in MED)


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'mato2'):
        k = Kortbyte(kurs)
        par = TEXT.get(kurs, {})
        for id_ in list(k.Q):
            fysik = kurs.startswith('fy')
            if id_ not in par and not (fysik and traffar(k.Q[id_])):
                continue
            q = k.kopia(id_)

            def byt(t, id_=id_):
                if fysik:
                    for m, b in MED:
                        t = m.sub(b, t)
                for a, b in par.get(id_, []):
                    t = t.replace(a, b)
                return t
            ga(q, byt)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
