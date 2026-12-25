r"""Kvalitetslyftet omgång 289: uppräknade tal i en formel skrivs med tydligt mellanrum, \(4,\;12,\;36\), inte \(4,12,36\).

På svenska är kommatecknet också decimaltecken, så \(n=0,3,8\) kan läsas som 0,3. Punkter och andra parenteser berörs inte.

    python -X utf8 tools/uppraknade-tal-med-luft-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = {'t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar', 'kgInstruktion'}
FORMEL = re.compile(r'<svg[\s\S]*?</svg>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]')
LISTA = re.compile(r'(?<![\d\\])-?\d+,(?=-?\d)')
SARSKILDA = {
    ('ma1', '2.16'): [(r'\(n=0,3,8\)', r'\(n=0\), \(n=3\) och \(n=8\)')],
    ('matf1', '1.172'): [(r'\ldots,\;1000\)', r'\ldots,\;1\,000\)'), ('>1–1000</text>', '>1–1 000</text>')],
    ('matf1', '2.05'): [(r'\;19683', r'\;19\,683')],
    ('mato2', '2.112'): [(r'</strong> \(-12\)</p>', r"</strong> \(h'(1)=-12\)</p>")],
}


def luft(formel):
    if formel.startswith('<svg'):
        return formel
    niva, djup = [], 0
    for i, c in enumerate(formel):
        if c in '([{' and formel[i - 1:i] != '\\':
            djup += 1
        niva.append(djup)
        if c in ')]}' and formel[i - 1:i] != '\\':
            djup -= 1
    yta = ''.join(c if n == 0 else '·' for c, n in zip(formel, niva))
    if not LISTA.search(yta):
        return formel
    return ''.join(c + r'\;' if c == ',' and n == 0 and not re.match(r'\\[;, !]|\\q?quad|\s', formel[i + 1:]) and formel[i - 1:i] != '\\' else c
                   for i, (c, n) in enumerate(zip(formel, niva)))


def byt(o, falt, extra):
    if isinstance(o, str):
        if falt not in FALT:
            return o
        o = FORMEL.sub(lambda m: luft(m[0]), o)
        for a, b in extra:
            o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [byt(x, falt, extra) for x in o]
    return {k: byt(v, k, extra) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for q in list(k.Q.values()):
            if q.get('historisk') or (kurs, q['id']) not in SARSKILDA and not re.search(r'\d,-?\d', str(q.get('t')) + str(q.get('s')) + str(q.get('alternativ')) + str(q.get('ledtrad')) + str(q.get('spelDelar'))):
                continue
            n = byt(q, '', SARSKILDA.get((kurs, q['id']), []))
            if n != q:
                k.byt(n)
        print(kurs, end=' ')
        k.spara(skriv)
