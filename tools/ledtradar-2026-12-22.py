r"""Ledtrådar som bara var en formel är ersatta med en fråga (kvalitetslyftet fas 5, 2026-12-22).

Texten står i tools/ledtradar-<kurs>-2026-12-22.txt:

  ## 3.369     kortet
  ? / ?a       ny ledtråd för hela kortet / för delkort a

Bara ledtrådar utan ord får bytas, så att ingen handskriven ledtråd försvinner av misstag.

  python -X utf8 tools/ledtradar-2026-12-22.py [--skriv]
"""
import glob
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402


def bara_formel(h):
    """Ledtråden har inget ord utanför formlerna."""
    h = re.sub(r'\\\(.*?\\\)', '', re.sub(r'<[^>]+>', ' ', h), flags=re.S)
    return not re.search('[a-zåäö]{3,}', h, re.I)


def tex(t):
    """0,45 blir 0{,}45 i formler."""
    return re.sub(r'\\\(.*?\\\)', lambda m: re.sub(r'(?<=\d),(?=\d)', '{,}', m[0]), t)


def las(fil):
    kort, uid = {}, None
    for rad in open(fil, encoding='utf-8').read().split('\n'):
        rad = rad.strip()
        if rad.startswith('## '):
            uid = rad[3:]
            assert uid not in kort, uid
            kort[uid] = {}
        elif rad:
            m = re.fullmatch(r'\?([a-h]?) (.+)', rad)
            assert m, (uid, rad)
            assert m[1] not in kort[uid], (uid, rad)
            kort[uid][m[1]] = '<p>' + tex(m[2]) + '</p>'
    return kort


def main():
    for fil in sorted(glob.glob(os.path.join(HÄR, 'ledtradar-*-2026-12-22.txt'))):
        k, n = Strangbyte(re.search(r'ledtradar-(\w+)-', fil)[1]), 0
        for uid, led in las(fil).items():
            q = k.kopia(uid)
            for m, ny in led.items():
                d = next(d for d in q['spelDelar'] if d['etikett'] == m) if m else q
                assert d['ledtrad'] == ny or bara_formel(d['ledtrad']), (uid, m, d['ledtrad'])
                n += d['ledtrad'] != ny
                d['ledtrad'] = ny
            k.byt(q)
        print(os.path.basename(fil), 'nya ledtrådar:', n)
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
