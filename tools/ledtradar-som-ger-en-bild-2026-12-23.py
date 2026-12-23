# -*- coding: utf-8 -*-
r"""Omgång 122: ledtrådar som ger en bild i stället för att peka på formeln.

"Vilken storhet ska stå i nämnaren?" och "Vilket samband kopplar ihop …?" hjälper bara den som redan kan
formeln. Nu frågar ledtråden efter något eleven kan tänka sig: "Hur många joule uträttar motorn varje sekund?"
Texterna finns i ledtradar-som-ger-en-bild-2026-12-23.txt, "id[del] ledtråd". De äldre ledtrådsfilerna följer med.
I Ma1 3.128 står "var" i stället för "utgjorde".

Kör:  python -X utf8 tools/ledtradar-som-ger-en-bild-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
HAR = Path(__file__).parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv


def las():
    ut, kurs = {}, None
    for rad in (HAR / 'ledtradar-som-ger-en-bild-2026-12-23.txt').read_text(encoding='utf-8').splitlines():
        if rad.startswith('# '):
            kurs = ut.setdefault(rad[2:].strip(), {})
        elif rad.strip():
            m = re.match(r'(\d+\.\d+)([a-z]?) (.+)$', rad)
            kurs[m[1], m[2]] = m[3]
    return ut


if __name__ == '__main__':
    for kurs, nya in las().items():
        k, byten = Kortbyte(kurs), {}
        for (uid, dl), ny in nya.items():
            q = k.kopia(uid)
            mal = q if not dl else next(d for d in q['spelDelar'] if d['etikett'].rstrip(')') == dl)
            gammal = mal['ledtrad']
            if gammal != f'<p>{ny}</p>':
                mal['ledtrad'] = f'<p>{ny}</p>'
                byten.setdefault(uid, []).append((re.sub(r'</?p>', '', gammal), ny))
                k.byt(q)
        if kurs == 'ma1':
            q = k.kopia('3.128')
            for o in [q] + q['spelDelar']:
                for f in ('t', 'fraga'):
                    if o.get(f):
                        o[f] = o[f].replace('procent utgjorde papper', 'procent var papper')
            if q != k.Q['3.128']:
                k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV))
        for fil in sorted(HAR.glob(f'ledtradar-{kurs}-*2026-12-22.txt')):
            text = fil.read_bytes().decode('utf-8')
            delar = re.split(r'(?m)^(?=## )', text)
            for i, d in enumerate(delar):
                for a, b in byten.get(d[3:].split()[0] if d.startswith('## ') else '', []):
                    delar[i] = d = re.sub(r'(?m)^(\?\S* )' + re.escape(a) + r'(?=\r?$)', lambda m: m[1] + b, d)
            ny = ''.join(delar)
            if ny != text:
                print('  ', fil.name)
                if SKRIV:
                    fil.write_bytes(ny.encode('utf-8'))
