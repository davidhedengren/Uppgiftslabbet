# -*- coding: utf-8 -*-
r"""Omgång 127: konkreta föremål i stället för "en maskin", "en vara" och "en population".

I ett åttiotal mattekort byts det abstrakta ordet mot något eleven kan se framför sig: en regntunna, en vinterjacka,
harar på en ö. Talen är oförändrade. Listan i konkreta-foremal-2026-12-23.txt är skriven för hand, en rad per
ändring: id | gammal text | ny text. Ledtrådsfilerna ändras på samma sätt för de kort som berörs.

Kör:  python -X utf8 tools/konkreta-foremal-2026-12-23.py [--skriv]
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'}


ENHET = {'ma1': {'7.405': 'skruvar'}, 'mato1': {'4.173': 'ton', '5.12': 'liter'}}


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


def ledtradsfiler(kurs, kort):
    """Samma ordbyten i raderna under "## id" i kursens ledtrådsfiler."""
    for fil in Path(__file__).parent.glob(f'ledtradar-{kurs}-*2026-12-22.txt'):
        text, uid, ut = fil.read_bytes().decode('utf-8'), None, []
        for rad in text.split('\n'):
            if rad.startswith('## '):
                uid = rad[3:].strip()
            elif rad.startswith('?') and uid in kort:
                rad = byt(rad, kort[uid], set())
            ut.append(rad)
        if '\n'.join(ut) != text:
            print(' ', fil.name, 'ändras')
            if SKRIV:
                fil.write_bytes('\n'.join(ut).encode('utf-8'))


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
            if uid in ENHET.get(kurs, {}):
                q['svarEnhet'] = ENHET[kurs][uid]
            k.byt(q)
        ledtradsfiler(kurs, kort)
        print(kurs, end=': ')
        print(*k.spara(SKRIV and not saknas))
        if saknas:
            print('SAKNAS', *saknas, sep='\n  ')
