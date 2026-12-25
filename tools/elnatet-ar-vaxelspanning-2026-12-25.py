r"""Kvalitetslyftet omgång 273: figurer som visade fel sak.

Fem kort i Fy1 (8.710, 8.720, 8.772, 8.797, 8.800) ritade elnätets 230 V som ett batteri med plus och minus. De har nu
symbolen för växelspänning, som i 8.948. I 4.1354 kör ekipaget åt höger, men husvagnen stod framför bilen.

    python -X utf8 tools/elnatet-ar-vaxelspanning-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TAL = r'(-?[\d.]+)'
TECKEN = r'<text [^>]*>\+</text><text [^>]*>−</text>'
LODRAT = re.compile(rf'<path d="M{TAL} {TAL} L{TAL} {TAL} M{TAL} {TAL} L{TAL} {TAL}" stroke="#243447" stroke-width="2"/>{TECKEN}')
VAGRAT = re.compile(rf'<path d="M{TAL} {TAL} L{TAL} {TAL}" stroke="#243447" stroke-width="2"/>'
                    rf'<path d="M{TAL} {TAL} L{TAL} {TAL}" stroke="#243447" stroke-width="5"/>{TECKEN}')


def kalla(x, y):
    return (f'<circle cx="{x:g}" cy="{y:g}" r="16" fill="#fff" stroke="#243447" stroke-width="2"/>'
            f'<path d="M{x - 9:g} {y:g} q 4.5 -8 9 0 q 4.5 8 9 0" fill="none" stroke="#243447" stroke-width="2"/>')


def elnat(s):
    s = LODRAT.sub(lambda m: kalla((float(m[1]) + float(m[3])) / 2, (float(m[2]) + float(m[6])) / 2), s)
    return VAGRAT.sub(lambda m: kalla((float(m[1]) + float(m[5])) / 2, (float(m[2]) + float(m[4])) / 2), s)


EKIPAGE = re.compile(r'(<path d="M 20 100 L 20 66 .*?<circle cx="350\.0" cy="100\.0"[^>]*/>)<line x1="30\.0" y1="22\.0".*?</text></svg>', re.S)


def husvagn(s):
    return EKIPAGE.sub(lambda m: '<g transform="translate(460 0) scale(-1 1)">' + m[1] + '</g>'
                       '<line x1="318" y1="20" x2="390" y2="20" stroke="#526777" stroke-width="2.5"/><polygon points="402,20 390,14.5 390,25.5" fill="#526777"/>'
                       '<text x="416" y="25" fill="#526777" font-family="Arial,sans-serif" font-size="14" text-anchor="middle">a</text></svg>', s)


BYT = {'8.710': elnat, '8.720': elnat, '8.772': elnat, '8.797': elnat, '8.800': elnat, '4.1354': husvagn}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('fy1')
    for id_, f in BYT.items():
        q = k.kopia(id_)
        for obj in [q, *(q.get('spelDelar') or [])]:
            for falt in ('t', 's', 'fraga'):
                if obj.get(falt):
                    obj[falt] = f(obj[falt])
        k.byt(q)
    k.spara(skriv)
