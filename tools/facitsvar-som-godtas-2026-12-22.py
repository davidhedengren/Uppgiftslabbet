"""Facits eget svar ska godtas av Kunskapsgymmet (kvalitetslyftet omgång 26).

Varje svarsrad med ett talsvar skrevs in i KG:s riktiga rättning. 43 fysikkort underkände sitt eget facit, nästan
alltid för att svarsraden hade fler värdesiffror än rättningen tillåter (543,25 N med svarVardesiffror 2).
Svarsraden avrundas nu till tre värdesiffror, och svarVardesiffror blir 3 så att även räknarens tal godtas.
6.308 och 6.704 behåller det exakta värdet. 9.411 c:s rättSvar hörde till ett äldre mellanvärde.

  python -X utf8 tools/facitsvar-som-godtas-2026-12-22.py [--skriv]   (kan köras om)
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
SKRIV = '--skriv' in sys.argv
FY1 = {
    '3.158b': ('130,91', '131'), '4.82b': ('107,14', '107'), '4.85c': ('666,67', '667'), '4.97a': ('543,25', '543'),
    '4.97b': ('357,17', '357'), '4.98a': ('117,84', '118'), '4.98b': ('157,84', '158'), '4.206b': ('319,15', '319'),
    '4.271a': ('122,75', '123'), '4.271b': ('3068,75', '3070'), '4.575b': ('176,76', '177'), '4.575c': ('220,95', '221'),
    '4.655b': ('556,51', '557'), '5.24a': ('2356,8', '2360'), '5.32d': ('843,75', '844'), '5.52b': ('264,66', '265'),
    '5.59a': ('2160,4', '2160'), '5.100a': ('2812,5', '2810'), '5.114a': ('1914,9', '1910'), '5.114b': ('2735,57', '2740'),
    '5.115b': ('1600,66', '1600'), '5.123a': ('254,83', '255'), '5.124a': ('1194,44', '1190'), '5.124b': ('14 930,56', '14 900'),
    '5.126a': ('183,75', '184'), '5.132c': ('709,91', '710'), '5.133c': ('11 979,17', '12 000'), '5.158b': ('24 444,4', '24 400'),
    '6.308': None, '6.704': None, '3.213': ('136,54', '137'), '3.215': ('167,27', '167'), '5.187': ('250,41', '250'),
    '5.191': ('2403,7', '2400'), '3.377c': ('1004,7', '1005'), '3.386c': ('193,85', '194'), '3.389a': ('167,64', '168'),
    '5.228d': ('78,125', '78,1'), '5.243': ('376,63', '377'), '9.525': ('1,0', '0,97'),
}
RAD = r'<p class="facit-svar">.*?</p>'


def byt_rad(s, nr, par):
    """Byter talet i svarsrad nummer nr."""
    rader = list(re.finditer(RAD, s, re.S))
    m = rader[nr]
    g = r'(?:\s|&nbsp;|\\,)'.join(re.escape(x).replace(',', r'(?:,|\{,\})') for x in par[0].split(' '))
    ny, n = re.subn(r'(?<![\d,])' + g + r'(?!\d|,\d)', lambda x: par[1].replace(',', '{,}') if '{,}' in x[0] else par[1], m[0])
    return s[:m.start()] + ny + s[m.end():], n


k = Kortbyte('fy1')
for kid, par in FY1.items():
    uid = re.sub('[a-h]$', '', kid)
    q = k.kopia(uid)
    delar = q.get('spelDelar') or []
    i = next((i for i, d in enumerate(delar) if uid + d['etikett'] == kid), None)
    if par:
        q['s'], n = byt_rad(q['s'], i or 0, par)
        if i is not None:
            delar[i]['s'], n2 = byt_rad(delar[i]['s'], 0, par)
            assert n == n2, kid
        if not n and SKRIV:
            print('svarsraden redan bytt', kid)
    v = q['svarVardesiffror']
    if i is None:
        q['svarVardesiffror'] = 3 if kid != '9.525' else v
    else:
        v = list(v) if isinstance(v, list) else [v] * len(delar)
        v[i] = 3
        q['svarVardesiffror'] = v
    k.byt(q)
q = k.kopia('9.411')
d = q['spelDelar'][2]
varde = 2.53e21 / 1.5e13 / 3.156e7
if 'rättSvar' in d:
    d['rättSvar'], d['tolerans'] = varde, varde * 0.025
if isinstance(q.get('rättSvar'), list):
    q['rättSvar'][2] = varde
    q['tolerans'][2] = varde * 0.025
k.byt(q)
k.spara(SKRIV)

k = Kortbyte('fy2')
q = k.kopia('4.343')
q['s'] = q['s'].replace('sänder ut 1,0·10¹⁶', 'sänder ut 1,02·10¹⁶')
k.byt(q)
k.spara(SKRIV)

# Enheten i rutan ska vara den som frågan och svarsraden använder.
k = Kortbyte('mato1')
q = k.kopia('3.1118')
q['svarEnhet'] = 'liter/min'
k.byt(q)
k.spara(SKRIV)

k = Kortbyte('mato2')
q = k.kopia('2.527')
q['svarEnhet'] = 'kr/produkt'
k.byt(q)
k.spara(SKRIV)
