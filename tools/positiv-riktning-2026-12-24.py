# -*- coding: utf-8 -*-
r"""Omgång 202: rubriker som slutar mitt i meningen

- Fy1: rubrikerna slutade omväxlande med "höger positiv" och "höger positivt". Nu står det "positiv riktning åt höger".
- Ma3c: "Stigande graf: f'(x)>0, sjunkande graf" var avklippt, och resten låg som en egen formel under rubriken.
- Ma3c: "positiv för A och negativ för B, och noll i C" är nu en uppräkning.

Kör:  python -X utf8 tools/positiv-riktning-2026-12-24.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

RIKTNING = re.compile(r'(?:,| med) (åt höger|åt vänster|höger|vänster|uppåt|nedåt|framåt|bakåt|österut|västerut|norrut|söderut|inåt|utåt|uppför|nedför|mot \w+|bort från bryggan)'
                      r' (?:är )?positivt?</p>')
RUBRIK = re.compile(r'<p class="facit-rubrik">(?:(?!</p>).)*</p>')
KLIPPT = re.compile(r"<p class=\"facit-rubrik\">Stigande graf: \\\((f\^\{\\prime\}\(x\))\\gt 0\\\), sjunkande graf</p>"
                    r'<div class="facit-matte">\\\[f\^\{\\prime\}\(x\)\\lt 0\\\]</div>')
NOLL = re.compile(r'(är positiv för (?:(?!</p>).)*?) och negativ för ((?:(?!</p>).)*?), och noll i ')
NOLL2 = re.compile(r'(är negativ för (?:(?!</p>).)*?) och positiv för ((?:(?!</p>).)*?), och noll i ')


def riktning(m):
    def ers(r):
        o = r.group(1)
        return ', positiv riktning ' + ('åt ' + o if o in ('höger', 'vänster') else o) + '</p>'
    return RIKTNING.sub(ers, m.group(0))


def rakna_upp(m):
    # "x < −2 och x > 3" är två intervall; delningen ska ligga vid det "och" som står före ordet negativ/positiv
    ord2 = 'negativ' if 'är positiv' in m.group(1) else 'positiv'
    slut = ', och noll i ' if ' och ' in m.group(2) else ' och noll i '
    return f'{m.group(1)}, {ord2} för {m.group(2)}{slut}'


def byt(v):
    v = RUBRIK.sub(riktning, v)
    v = KLIPPT.sub(lambda m: rf'<p class="facit-rubrik">Stigande graf betyder \({m.group(1)}\gt 0\), sjunkande betyder \({m.group(1)}\lt 0\)</p>', v)
    return NOLL2.sub(rakna_upp, NOLL.sub(rakna_upp, v))


def kor(kurs, skriv):
    k = Kortbyte(kurs)
    for uid in list(k.Q):
        if byt(k.Q[uid].get('s') or '') == (k.Q[uid].get('s') or ''):
            continue
        q = k.kopia(uid)
        andrad = False
        for o in [q] + (q.get('spelDelar') or []):
            if isinstance(o.get('s'), str) and byt(o['s']) != o['s']:
                o['s'] = byt(o['s'])
                andrad = True
        if andrad:
            k.byt(q)
    k.spara(skriv)


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'mato1'):
        kor(kurs, '--skriv' in sys.argv)
