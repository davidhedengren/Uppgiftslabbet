r"""Småfel i skrivsättet (fas 5, omgång 11, 2026-12-22): ”papperet” heter ”pappret” överallt, meningar i Ma4 som var
delade på två rader mitt i (”Lös ekvationen …” / ”för 0 ≤ x < 360°.”) står på en rad, och två meningar hade mellanslag före punkten.
Nio uppgifter hade långa tal utan mellanrum, till exempel 14000 km/s.

  python -X utf8 tools/skiljetecken-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402


def alla(o, f, nyckel=None):
    """f på alla textfält som eleven ser. typ, familj och id är orörda."""
    if isinstance(o, dict):
        return {k: alla(v, f, k) for k, v in o.items()}
    if isinstance(o, list):
        return [alla(v, f, nyckel) for v in o]
    return f(o) if isinstance(o, str) and nyckel in ('t', 's', 'fraga', 'spelIntro', 'ledtrad', 'kgInstruktion', 'txt') else o


# Tal med fem siffror eller fler skrivs i grupper om tre, som i resten av banken.
LANGA = {'fy1': ('3.217',), 'fy2': ('4.8', '5.59', '5.35'), 'ma1': ('0.229', '0.1110'), 'matf1': ('2.389', '2.443', '2.513')}


def grupper(s, minst=5):
    def f(m):
        return m[0] if m[0][0] in '<\\' else re.sub(r'(?<=\d)(?=(?:\d{3})+$)', '\u00a0', m[0])
    return re.sub(r'<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\]|(?<![\d,.])(?<!\d[ \u00a0])\d{%d,}(?![\d.]|,\d)' % minst, f, s, flags=re.S)


def main():
    for kod in ('fy1', 'fy2', 'ma1', 'matf1'):
        k = Strangbyte(kod)
        for uid, q in k.Q.items():
            ny = alla(q, lambda s: s.replace('apperet', 'appret'))
            if kod == 'ma1' and uid in ('2.536', '2.537'):
                ny = alla(ny, lambda s: re.sub(r'(\\\)(?:</?(?:i|em|span|sub)[^>]*>)*) \.', r'\1.', s))
            if uid in LANGA.get(kod, ()):
                # Fyrsiffriga tal bredvid femsiffriga skrivs likadant.
                ny = alla(ny, lambda s, n=4 if uid in ('4.8', '5.35') else 5: grupper(s, n))
                print(uid, sorted(set(re.findall(r'\d+(?:\u00a0\d{3})+', ny['t']))))
            if ny != q:
                k.byt(ny)
        print(kod, end=': ')
        k.spara('--skriv' in sys.argv)
    k = Strangbyte('mato2')
    for uid, q in k.Q.items():
        ny = alla(q, lambda s: re.sub(r'\\\)<br>(?=för \\\()', r'\\) ', s))
        if uid == '1.150':
            ny = alla(ny, lambda s: s.replace(r'där \(R&gt;0\) för \(0&lt;v', r'där \(R&gt;0\) och \(0&lt;v'))
        if ny != q:
            k.byt(ny)
    print('mato2', end=': ')
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
