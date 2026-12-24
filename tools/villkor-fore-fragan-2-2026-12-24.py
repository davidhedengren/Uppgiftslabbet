# -*- coding: utf-8 -*-
r"""Omgång 193: villkoret står före frågan i enkla kort ("… Hur djup blir gropen? Räkna med att sanden bromsar …")

.txt-filen: "id | villkor | frågans början [| villkorets nya ordalydelse]". Villkoret flyttas till platsen precis före
frågan. Ett ensamt "Bortse från luftmotståndet." efter frågan får stå kvar (beslut i omgång 81).

Kör:  python -X utf8 tools/villkor-fore-fragan-2-2026-12-24.py [--skriv]
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402


def rx(s):
    return re.escape(s).replace('\\ ', '[ \u00a0]')


def flytta(t, villkor, fraga, ny, uid):
    ny = ny or villkor
    f = [m.start() for m in re.finditer(r'(?<=[> \u00a0])' + rx(fraga), t)]
    assert len(f) == 1, (uid, 'frågan', len(f), t[-300:])
    m = re.search(r'(<p>)?[ \u00a0]?' + rx(villkor) + r'(</p>)?', t)
    if not m or m.start() < f[0]:
        n = re.search(rx(ny), t)
        assert n and n.start() < f[0], (uid, 'villkoret saknas')
        return t
    bit = m.group(0)
    if m.group(1) and m.group(2):
        rest = ''
    else:
        rest = (m.group(1) or '') + (m.group(2) or '')
        if m.group(1) and t[m.end():m.end() + 1] == ' ':
            t = t[:m.end()] + t[m.end() + 1:]
    t = t[:m.start()] + rest + t[m.start() + len(bit):]
    return t[:f[0]] + ny + ' ' + t[f[0]:]


kurs, rader = None, {}
for rad in Path(__file__).with_suffix('.txt').read_text(encoding='utf-8').splitlines():
    if rad.startswith('# '):
        kurs = rad[2:].strip(); rader[kurs] = []
    elif rad.strip():
        rader[kurs].append((rad.split(' | ') + [None])[:4])

fel = False
for kurs, lista in rader.items():
    k = Kortbyte(kurs)
    for uid, villkor, fraga, ny in lista:
        q = k.kopia(uid)
        try:
            t = flytta(q['t'], villkor, fraga, ny, uid)
        except AssertionError as e:
            print('FEL', kurs, uid, e); fel = True; continue
        if t != q['t']:
            q['t'] = t
            k.byt(q)
        if '-v' in sys.argv:
            print(uid, re.sub(r'<svg.*?</svg>', '[F]', t, flags=re.S)[-420:])
    k.spara('--skriv' in sys.argv and not fel)
