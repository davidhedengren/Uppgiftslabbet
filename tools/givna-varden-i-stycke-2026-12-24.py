# -*- coding: utf-8 -*-
r"""Omgång 204: det givna värdet i en delfråga står i ett eget stycke

I drygt hundra fysikdelar låg värdet från en tidigare del löst mellan två stycken
("</p>Perioden är 0,567 s.<p>"). Raden hamnade tätt mot texten runt omkring. Nu är den ett stycke som de andra.

Kör:  python -X utf8 tools/givna-varden-i-stycke-2026-12-24.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

LOS = re.compile(r'</p>\s*((?!\\\[)[^<\s][^<]*(?:<(em|i|b|strong|sub|sup)\b[^>]*>[^<]*</\2>[^<]*)*)(?=<p\b)')


def byt(t):
    return LOS.sub(lambda m: f'</p><p>{m.group(1).strip()}</p>', t)


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            if not any(byt(d.get('t') or '') != (d.get('t') or '') for d in k.Q[uid].get('spelDelar') or []):
                continue
            q = k.kopia(uid)
            for d in q['spelDelar']:
                if d.get('t'):
                    d['t'] = byt(d['t'])
            k.byt(q)
        k.spara('--skriv' in sys.argv)
