r"""Omgång 189: ett kort skriver "liter" rakt igenom, inte "l" på vissa rader.

Gäller frågor, facit, ledtrådar och flervalskommentarer i Ma1, Ma3c och två Fy1-kort. Mikroliter (µl), ml, cl och dl är oförändrade.

Kör:  python -X utf8 tools/liter-genomgaende-2026-12-24.py [--skriv]
"""
import re, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROT / 'tools' / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

KORT = {
    'ma1': '0.218 0.219 0.226 0.227 0.524 0.525 0.526 0.527 0.551 0.553 0.554 0.555 0.556 0.557 0.558 0.559 0.560 0.563 '
           '0.564 0.565 0.566 0.567 0.569 0.571 0.574 0.577 1.991 0.1145 0.1146 0.1147 0.1357 0.1360 0.1362 7.44',
    'mato1': '2.1140 2.1142 2.1181 5.03 5.12 3.456',
    'fy1': '2.216 2.70',
}
FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion')
FORMEL = re.compile(r'\\(?:mathrm|text)\s*(?:\{ ?l\}|l(?![a-z]))')
TEXT = re.compile(r'(?<=[ \u00a0])l(?=[ .,?<=;:)/”\u00a0]|$)')


def liter(s):
    bitar = re.split(r'(<svg[\s\S]*?</svg>)', s)
    for i in range(0, len(bitar), 2):
        b = re.sub(r'\\mu' + FORMEL.pattern, lambda m: m[0].replace('l}', '\x00'), bitar[i])
        b = FORMEL.sub(lambda m: r'\text{liter}', b)
        bitar[i] = TEXT.sub('liter', re.sub(r'(?<![a-zåäö])l/100(?=[ \u00a0~\\]*km)', 'liter per 100', b)).replace('\x00', 'l}')
    return ''.join(bitar)


def main(skriv):
    for kurs, ids in KORT.items():
        k = Kortbyte(kurs)
        for uid in ids.split():
            q = k.kopia(uid)
            fore = repr(q)
            for o in [q, *q.get('alternativ', []), *q.get('spelDelar', []), *(a for d in q.get('spelDelar', []) for a in d.get('alternativ', []))]:
                for f in FALT:
                    if isinstance(o.get(f), str):
                        o[f] = liter(o[f])
            if repr(q) != fore:
                k.byt(q)
        print(kurs, *k.spara(skriv), sep='\n')


if __name__ == '__main__':
    main('--skriv' in sys.argv)
