# -*- coding: utf-8 -*-
r"""Omgång 125: frågor ställs direkt.

"Bestäm hur snabbt volymen ökar" blir "Hur snabbt ökar volymen?". Listan i fragor-raka-2026-12-23.txt är skriven för
hand, en rad per ändring: id | gammal text | ny text. Med finns också några omskrivna sammanhang i fysik och
mellanresultat som stod med onödigt många siffror.

Kör:  python -X utf8 tools/fragor-raka-2026-12-23.py [--skriv]
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'}


def las():
    ut, kurs = {}, None
    for rad in (Path(__file__).with_suffix('.txt')).read_text(encoding='utf-8').splitlines():
        if rad.startswith('# '):
            kurs = ut.setdefault(rad[2:].strip(), {})
        elif rad.strip():
            uid, gammal, ny = rad.split(' | ')
            kurs.setdefault(uid, []).append((gammal, ny))
    return ut


def byt(x, par, traff):
    if isinstance(x, str):
        for i, (a, b) in enumerate(par):
            m = re.compile(re.escape(a).replace('\\ ', '[ \u00a0]'))
            if m.search(x) and not (a in b and b in x):
                x = m.sub(lambda _: b, x)
                traff.add(i)
        return x
    if isinstance(x, list):
        return [byt(v, par, traff) for v in x]
    if isinstance(x, dict):
        return {n: byt(v, par, traff) if n in FALT else v for n, v in x.items()}
    return x


if __name__ == '__main__':
    for kurs, kort in las().items():
        k, saknas = Kortbyte(kurs), []
        for uid, par in kort.items():
            traff, q = set(), k.kopia(uid)
            q = byt(q, par, traff)
            hel = str(q)
            for i, (a, b) in enumerate(par):
                if i not in traff and b.replace('\\', '\\\\') not in hel:
                    saknas.append((uid, a[:70]))
            k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV and not saknas))
        if saknas:
            print('SAKNAS', *saknas, sep='\n  ')
