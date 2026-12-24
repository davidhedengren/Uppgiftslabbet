# -*- coding: utf-8 -*-
r"""Omgång 194: en delfråga som visas ensam jämför inte med ett fall eleven inte ser

Kunskapsgymmet visar en del i taget. "Cyklisten kommer i stället mot dig" går inte att förstå när del a) inte syns, och
"Hur mycket energi är då lagrad i senan?" (Fy2 2.449 c) kunde läsas som en annan fråga. Bara delens text ändras: i hela
kortet står delarna under varandra och "i stället" är rätt. Rader: "id+del | gammal text | ny text".

Kör:  python -X utf8 tools/delfraga-utan-forsta-fallet-2026-12-24.py [--skriv]
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

rader, kurs = {}, None
for rad in Path(__file__).with_suffix('.txt').read_text(encoding='utf-8').splitlines():
    if rad.startswith('# '):
        kurs = rad[2:].strip(); rader[kurs] = []
    elif rad.strip():
        uid, a, b = rad.split(' | ')
        rader[kurs].append((uid[:-1], uid[-1], a, b))

for kurs, lista in rader.items():
    k = Kortbyte(kurs)
    for uid, del_, a, b in lista:
        q = k.kopia(uid)
        d = next(x for x in q['spelDelar'] if x['etikett'] == del_)
        fore = repr(d)
        gammal = re.compile('[ \u00a0]'.join(re.escape(x) for x in a.split(' ')))
        platt = lambda s: s.replace('\u00a0', ' ')
        for f in ('t', 'fraga'):
            if d.get(f) and b not in platt(d[f]):
                d[f], n = gammal.subn(lambda _: b, d[f])
                if n != 1:
                    raise SystemExit(f'{kurs} {uid}{del_} {f}: {n} träffar')
        if repr(d) != fore:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
