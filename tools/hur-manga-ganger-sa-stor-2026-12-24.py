r"""Kvalitetslyftet omgång 221: ”Hur många gånger så stor är A som B?” och svar som säger vad som jämförs.

”3,4 gånger större” kan läsas på två sätt när faktorn inte är ett heltal. Frågorna i listan frågar därför efter hur många
gånger så stor något är, och svaret är en hel upplysning i stället för bara ”3,43 gånger”.

    python -X utf8 tools/hur-manga-ganger-sa-stor-2026-12-24.py [--skriv]
"""
import glob
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402


def las():
    ut, kurs = {}, None
    with open(__file__.replace('.py', '.txt'), encoding='utf-8') as f:
        for rad in f.read().splitlines():
            if rad.startswith('# '):
                kurs = rad[2:]
            elif rad:
                uid, gammal, ny = rad.split(' | ')
                ut.setdefault(kurs, {}).setdefault(uid, []).append((gammal, ny))
    return ut


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in las().items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q = k.kopia(uid)
            ny = ersatt(q, par)
            q = ny if isinstance(ny, dict) else q
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
        for fil in glob.glob(os.path.join(HAR, f'*ledtradar-{kurs}-*2026-12-2?.txt')):
            text = open(fil, encoding='utf-8', newline='').read()
            nytt = text
            for uid, par in kort.items():
                def block(m):
                    b = m[0]
                    for gammal, ny in par:
                        b = b.replace(gammal, ny)
                    return b
                nytt = re.sub(rf'^## {re.escape(uid)}\r?\n(?:(?!## ).*\r?\n?)*', block, nytt, flags=re.M)
            if nytt != text:
                print('  ', os.path.basename(fil))
                if skriv:
                    open(fil, 'w', encoding='utf-8', newline='').write(nytt)
