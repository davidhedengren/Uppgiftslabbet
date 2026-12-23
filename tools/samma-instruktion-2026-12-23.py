#!/usr/bin/env python3
r"""Omgång 145: samma uppgift i svarsinstruktionen skrivs på samma sätt.

”Ljudhastigheten i luft är 340 m/s.”, ”Ljudets fart är 340 m/s.” och ”Ljudets fart i luft är 340 m/s.” blir en formulering.
Detsamma gäller densitet, brytningsindex, resistivitet, tyngdacceleration, enklaste form och svarsfält.
Bara kgInstruktion ändras. Värdena är desamma.

Körs: python -X utf8 tools/samma-instruktion-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv
GENITIV = {'Koppar': 'Kopparns', 'Guld': 'Guldets', 'Aluminium': 'Aluminiumets', 'Vatten': 'Vattnets', 'Järn': 'Järnets', 'Luft': 'Luftens',
           'Stål': 'Stålets', 'Havsvatten': 'Havsvattnets', 'Mässing': 'Mässingens', 'Zink': 'Zinkens', 'Bly': 'Blyets', 'Tenn': 'Tennets'}
ORD = '|'.join(GENITIV)
REGLER = [
    (r'Ljudhastigheten i luft är', r'Ljudets fart i luft är'),
    (r'Ljudets fart är', r'Ljudets fart i luft är'),
    (r'Tyngdaccelerationen är ([\d,]+)([ \u00a0])m/s² på (månen|Mars|Venus)\.', r'Tyngdaccelerationen på \3 är \1\2m/s².'),
    (rf'(?<!\w)({ORD}) har densiteten ([^.]*?m³)\.', None),
    (r'Vatten har brytningsindex', r'Vattnets brytningsindex är'),
    (r'Koppars resistivitet', r'Kopparns resistivitet'),
    (r'Ange svaret i enklaste form\.', r'Svara i enklaste form.'),
    (r'i varje fält', r'i varje svarsfält'),
]


def genitiv(m):
    if ' och ' in m.group(2):
        return m.group(0)   # två ämnen: ”Guld har densiteten … och silver …”
    return f'{GENITIV[m.group(1)]} densitet är {m.group(2)}.'


def ny(text):
    for a, b in REGLER:
        text = re.sub(a, b or genitiv, text)
    return text


def main():
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        n = []
        for uid in list(k.Q):
            q0 = k.Q[uid]
            if not any(o.get('kgInstruktion') and ny(o['kgInstruktion']) != o['kgInstruktion'] for o in [q0, *(q0.get('spelDelar') or [])]):
                continue
            q = k.kopia(uid)
            for o in [q, *(q.get('spelDelar') or [])]:
                if o.get('kgInstruktion'):
                    o['kgInstruktion'] = ny(o['kgInstruktion'])
            k.byt(q)
            n.append(uid)
        k.spara(SKRIV)
        print(kurs, len(n))


if __name__ == '__main__':
    main()
