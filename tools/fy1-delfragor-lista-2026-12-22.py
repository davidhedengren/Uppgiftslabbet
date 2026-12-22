r"""a), b) och c) i löpande text blir en riktig lista i 21 Fy1-kort (kvalitetslyftet fas 5, 2026-12-22). Idempotent.

  python -X utf8 tools/fy1-delfragor-lista-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

KORT = ('3.172 7.45 8.21 8.58 8.59 8.72 8.82 8.106 8.158 9.34 9.63 7.190 7.191 7.218 7.221 3.363 3.742 8.650 8.667 8.675 8.698').split()


def lista(t):
    if '<ol type="a">' in t:
        return t
    t = re.sub(r'<br>([b-e]\) )', r'</p><p>\1', t)
    t = re.sub(r'<p><strong>([a-e]\))</strong> ', r'<p>\1 ', t)
    i = re.search(r'<p>(<strong>)?a\)', t).start()
    ingress, delar = t[:i], t[i:]
    if '<strong>a)</strong>' in delar:
        bitar = re.split(r'<p><strong>[a-e]\)</strong></p>', delar)[1:]
        bitar = [' '.join(re.findall(r'<p>(.*?)</p>', b, re.S)) for b in bitar]
    else:
        bitar = [re.sub(r'^[a-e]\) ', '', b) for b in re.findall(r'<p>(.*?)</p>', delar, re.S)]
        assert re.sub(r'<p>.*?</p>', '', delar, flags=re.S).strip() == '', delar
    return ingress + '<ol type="a">' + ''.join(f'<li>{b.strip()}</li>' for b in bitar) + '</ol>'


def main():
    k = Kortbyte('fy1')
    for uid in KORT:
        q = k.kopia(uid)
        q['t'] = lista(q['t'])
        n = q['t'].count('<li>')
        assert not q.get('spelDelar') or n >= len(q['spelDelar']), (uid, n, len(q['spelDelar']))
        k.byt(q)
    k.spara('--skriv' in sys.argv)
    return k


if __name__ == '__main__':
    main()
