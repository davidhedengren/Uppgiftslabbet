r"""Kvalitetslyftet omgång 286: steget "Givet och sökt" anger storheterna med beteckning och enhet i stället för att återberätta frågan.

Facitmallen vill att steget ger de värden som sedan används. I 71 fysikkort stod bara frågans mening en gång till ("Elsa drar med
60 N i ett rep …"). Texterna finns i givet-med-beteckningar-2026-12-25.txt.

    python -X utf8 tools/givet-med-beteckningar-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

STEG = re.compile(r'(<p class="facit-rubrik">Givet och sökt</p>)<p>((?:(?!</p>)[\s\S])*)</p>')


def matte(f):
    f = re.sub(r'(?<=\d),(?=\d)', '{,}', f)
    f = re.sub(r'~([^=]+?)(?==|$)', lambda m: r'\ \mathrm{' + m[1].strip() + '}' if m[1] != r'\Omega' else r'\ \Omega', f)
    return re.sub(r'_\{([a-zåäöA-Z]{2,})\}', r'_{\\text{\1}}', f)


def html(rad):
    return re.sub(r'\$([^$]+)\$', lambda m: r'\(' + matte(m[1]) + r'\)', rad)


def lista():
    ut, kurs = {}, None
    for rad in open(os.path.join(HAR, 'givet-med-beteckningar-2026-12-25.txt'), encoding='utf-8'):
        rad = rad.strip()
        if rad.startswith('## '):
            kurs = ut.setdefault(rad[3:], {})
        elif rad and not rad.startswith('#'):
            id_, text = rad.split(' | ', 1)
            kurs[id_] = html(text)
    return ut


def byt(o, ny):
    if isinstance(o, str):
        return STEG.sub(lambda m: f'{m[1]}<p>{ny}</p>', o)
    if isinstance(o, list):
        return [byt(x, ny) for x in o]
    return {k: byt(v, ny) if k in ('s', 'spelDelar') else v for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, rader in lista().items():
        k = Kortbyte(kurs)
        for id_, ny in rader.items():
            q = k.kopia(id_)
            assert STEG.search(q['s']), f'{kurs} {id_}: steget saknas'
            n = byt(q, ny)
            if n != q:
                k.byt(n)
        print(kurs, end=' ')
        k.spara(skriv)
