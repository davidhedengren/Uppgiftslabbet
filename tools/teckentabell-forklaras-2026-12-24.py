# -*- coding: utf-8 -*-
r"""Omgång 192: teckentabellerna i Ma3c förklaras med funktionens egna teckenbyten

49 facit hade samma allmänna regel ("Byte från + till − ger maximipunkt, byte från − till + ger minimipunkt och
samma tecken på båda sidor ger terrasspunkt."). Nu säger texten vad som händer vid varje nollställe i just den
tabell som följer. Meningarna byggs av tabellen, så de kan inte motsäga den.

Kör:  python -X utf8 tools/teckentabell-forklaras-2026-12-24.py [--skriv]
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

GAMMAL = ('<p>Byte från + till − ger maximipunkt, byte från − till + ger minimipunkt och samma tecken på båda sidor '
          'ger terrasspunkt.</p>')


def celler(rad):
    return [re.sub(r'<[^>]+>', '', c).strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', rad, re.S)][1:]


def mening(x, fore, efter, forsta):
    vem = 'derivatan' if forsta else 'den'
    if fore == '+' and efter == '−':
        return f'Vid {x} byter {vem} från + till −, så där ligger en maximipunkt.'
    if fore == '−' and efter == '+':
        return f'Vid {x} byter {vem} från − till +, så där ligger en minimipunkt.'
    assert fore == efter and fore in '+−', (x, fore, efter)
    return f'Vid {x} är {vem} noll men har samma tecken på båda sidor, så där ligger en terrasspunkt.'


def ny_text(s):
    while GAMMAL in s:
        i = s.index(GAMMAL)
        tab = s[i + len(GAMMAL):s.index('</table>', i)]
        assert tab.startswith('<table')
        xr, dr, fr = [celler(r) for r in re.findall(r'<tr>(.*?)</tr>', tab, re.S)][:3]
        ut = []
        for j, x in enumerate(xr):
            if not x:
                continue
            assert dr[j] == '0', (x, dr)
            m = mening(re.sub(r'^\\\((.*)\\\)$', r'\\(x=\1\\)', x), dr[j - 1], dr[j + 1], not ut)
            assert {'max': 'maximi', 'min': 'minimi', 'terrass': 'terrass'}[fr[j]] in m, (x, fr, m)
            ut.append(m)
        s = s[:i] + '<p>' + ' '.join(ut) + '</p>' + s[i + len(GAMMAL):]
    return s


def alla(v):
    if isinstance(v, str):
        return ny_text(v)
    if isinstance(v, list):
        return [alla(x) for x in v]
    if isinstance(v, dict):
        return {a: alla(b) for a, b in v.items()}
    return v


k = Kortbyte('mato1')
for uid, q in k.Q.items():
    if 'Byte från + till −' in repr(q):
        k.byt(alla(k.kopia(uid)))
k.spara('--skriv' in sys.argv)
