r"""Kvalitetslyftet omgång 215: några av bilarna i Fy1 blir andra fordon.

28 av 156 kort om konstant acceleration, 13 av 83 om acceleration och 19 av 145 om effekt började med "En bil". Nio av dem får ett
fordon som passar talen (3.388 har accelerationen 0,46 m/s2 som en buss, 5.577 har 23 kW och högsta farten 23 m/s som en
veteranbil). Tal och svar är oförändrade. 5.774: "som väger 1 300 kg" är "med massan 1 300 kg".

    python -X utf8 tools/fler-foremal-4-2026-12-24.py [--skriv]
"""
import copy
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

KORT = {'3.48': 'motorcykel', '3.252': 'skåpbil', '3.383': 'motorcykel', '3.388': 'buss', '3.191': 'lastbil', '3.205': 'husbil',
        '3.279': 'elbil', '5.577': 'veteranbil', '5.587': 'skåpbil'}
LISTOR = ('ledtradar-fy1-2026-12-22.txt', 'ledtradar-fy1-fragor-formel-2026-12-22.txt')


def byt(text, ny):
    bestamd = ny + ('n' if ny.endswith('l') and not ny.endswith('bil') else 'en')

    def ord_(m):
        ut = {'': ny, 'en': bestamd, 'ens': bestamd + 's'}[m[2]]
        return ut.capitalize() if m[1] == 'B' else ut
    return re.sub(r'(?<![\wåäö-])([Bb])il(|en|ens)(?![\wåäö-])', ord_, text)


def ga(x, ny):
    if isinstance(x, str):
        # Figurernas och bildernas kod rörs inte.
        return ''.join(d if i % 2 else byt(d, ny) for i, d in enumerate(re.split(r'(<svg[\s\S]*?</svg>|<[^>]*>)', x)))
    if isinstance(x, list):
        return [ga(v, ny) for v in x]
    if isinstance(x, dict):
        return {n: v if n in ('id', 'omr', 'typ', 'kalla', 'svarFormat') or n.startswith('familj') else ga(v, ny) for n, v in x.items()}
    return x


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('fy1')
    for uid, ny in KORT.items():
        q = ga(copy.deepcopy(k.kopia(uid)), ny)
        if q != k.Q[uid]:
            k.byt(q)
    q = k.kopia('5.774')
    if 'som väger' in q['t']:
        q['t'] = q['t'].replace('som väger', 'med massan')
        k.byt(q)
    k.spara(skriv)
    for namn in LISTOR:
        fil = HAR / namn
        gammal = fil.read_bytes().decode('utf-8')
        delar = re.split(r'(?m)^(?=## )', gammal)
        ny_text = ''.join(byt(d, KORT[d[3:].split()[0]]) if d.startswith('## ') and d[3:].split()[0] in KORT else d for d in delar)
        if ny_text != gammal and skriv:
            fil.write_bytes(ny_text.encode('utf-8'))
        print(namn, 'ändrad' if ny_text != gammal else 'oförändrad')
