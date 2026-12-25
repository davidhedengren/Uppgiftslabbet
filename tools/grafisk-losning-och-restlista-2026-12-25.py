r"""Kvalitetslyftet omgång 279: grafisk lösning med vanliga ord och några kvarglömda småsaker.

Åtta delfacit i Fy1 sa "Rita vänsterledets tidsfunktion ... Använd bara det tillåtna intervallet för farten". De säger nu
vad som ska ritas, vad x är och vilka farter som är möjliga. 2.299 b räknar med samma sträcka som a). 3.64 har en ledtråd
som passar facits metod i a). I Fy2 2.18 och 2.28 gick grafen genom tal på tidsaxeln. Fem figurer med spole, slinga och
magnet får en beskrivning för skärmläsare.

    python -X utf8 tools/grafisk-losning-och-restlista-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

RITA = re.compile(r'Rita vänsterledets tidsfunktion och den vågräta linjen (\\\(.*?\\\))\. Skärningens \\\(x\\\)-värde ger '
                  r'farten i km/h\. Använd bara det tillåtna intervallet för farten\.')
# (text, gammalt x, nytt x); y är oförändrat.
AXELTAL = {'2.18': [('1,2', '156.4', '163.5'), ('2,4', '266.8', '274')], '2.28': [('0,2', '106', '99.5'), ('0,6', '226', '233')]}
NAMN = {
    '3.221': 'En spole sedd rakt framifrån. Den synliga änden är märkt N, och punkten P är i spolens mitt.',
    '3.222': 'En spole sedd rakt framifrån. Den synliga änden är märkt S, och punkten P är i spolens mitt.',
    '3.223': 'En strömslinga sedd rakt framifrån. Den synliga sidan är märkt N, och punkten P är i slingans mitt.',
    '3.224': 'En strömslinga sedd rakt framifrån. Den synliga sidan är märkt S, och punkten P är i slingans mitt.',
    '3.229': 'En stångmagnet med N till vänster och S till höger. Punkten P ligger till vänster om magneten.',
}


def rita(s):
    def ny(m):
        grans = re.findall(r'v\\gt(\d+)', s[:m.start()])
        krav = f'Bara farter över {grans[-1]} km/h är möjliga.' if grans and grans[-1] != '0' else 'Farten är positiv.'
        return (f'Rita grafen till vänsterledet och den vågräta linjen {m[1]} i samma koordinatsystem. '
                rf'Där de skär varandra är \(x\) den sökta farten i km/h. {krav}')
    return RITA.sub(ny, s)


def figur(q, f):
    q['t'] = re.sub(r'<svg[\s\S]*?</svg>', lambda m: f(m[0]), q['t'], count=1)
    for d in q.get('spelDelar') or []:
        if d.get('t'):
            d['t'] = re.sub(r'<svg[\s\S]*?</svg>', lambda m: f(m[0]), d['t'], count=1)
    if q.get('spelIntro'):
        q['spelIntro'] = re.sub(r'<svg[\s\S]*?</svg>', lambda m: f(m[0]), q['spelIntro'], count=1)


def flytta(uid):
    def f(svg):
        for text, x, nytt in AXELTAL[uid]:
            svg, n = re.subn(r'(<text[^>]*? x=")' + re.escape(x) + r'("[^>]*>' + re.escape(text) + '</text>)',
                             lambda m: m[1] + nytt + m[2], svg)
            assert n or f' x="{nytt}"' in svg, (uid, text)
        return svg
    return f


def namnge(uid):
    def f(svg):
        svg = re.sub(r' aria-label="[^"]*"', '', svg, count=1)
        svg = svg.replace(' role="img"', f' role="img" aria-label="{NAMN[uid]}"', 1)
        return re.sub(r'<title>[^<]*</title>', f'<title>{NAMN[uid]}</title>', svg, count=1)
    return f


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('fy1')
    for uid in ('2.301', '2.303', '2.315'):
        q = k.kopia(uid)
        for d in q['spelDelar']:
            ny = rita(d['s'])
            if ny != d['s']:
                q['s'] = q['s'].replace(RITA.search(d['s'])[0], re.search(r'Rita grafen till vänsterledet.*?(?=</p>)', ny)[0], 1)
                d['s'] = ny
        assert 'tidsfunktion' not in q['s'], uid
        k.byt(q)
    q = k.kopia('2.299')
    q['s'] = q['s'].replace(r'\frac{11\,930}{2100}', r'\frac{11\,934}{2100}')
    d = q['spelDelar'][1]
    d['s'] = d['s'].replace(r'\frac{11\,930}{2100}', r'\frac{11\,934}{2100}')
    for falt in ('t', 'fraga'):
        d[falt] = d[falt].replace('11,93 km', '11 934 m')
    k.byt(q)
    q = k.kopia('3.64')
    q['ledtrad'] = '<p>Vilken är slutfarten? Vilket samband innehåller farter, acceleration och sträcka?</p>'
    k.byt(q)
    print('fy1', end=' ')
    k.spara(skriv)
    k = Kortbyte('fy2')
    for uid in AXELTAL:
        q = k.kopia(uid)
        figur(q, flytta(uid))
        k.byt(q)
    for uid in NAMN:
        q = k.kopia(uid)
        figur(q, namnge(uid))
        k.byt(q)
    print('fy2', end=' ')
    k.spara(skriv)
