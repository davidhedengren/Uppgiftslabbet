"""Facit med en enda siffra får sitt exakta värde (kvalitetslyftet omgång 27).

Kunskapsgymmets fysikrättning läste 0.2 som "en värdesiffra" och godtog därför allt mellan 0,15 och 0,25.
Rättningen räknar nu alltid med minst två siffror. Elva Fy1-delar hade ett ensiffrigt rättSvar, nästan alltid avrundat; de får det oavrundade värdet och två värdesiffror på svarsraden.
Dessutom Ma4 4.134 b: svarsraden sade −7i men uträkningen och rättningen ger −3i.

  python -X utf8 tools/ensiffriga-facit-2026-12-22.py [--skriv]   (kan köras om)
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
SKRIV = '--skriv' in sys.argv
g = 9.82
N398 = 35 * g + 130 * math.sin(math.radians(30))
sx, sy = 3 - 4 * math.cos(math.pi / 4), 2 - 4 * math.sin(math.pi / 4)
A572 = 2 * .75 / 4
# kort: (delindex, rättSvar, [(gammalt, nytt)…])
FY1 = {
    '4.398': (1, (130 * math.cos(math.radians(30)) - .28 * N398) / 35, [(r'\approx-0{,}05\ ', r'\approx-0{,}053\ '), ('−0,05 m/s²', '−0,053 m/s²')]),
    '4.517': (0, 210 / (43 * g), [('</strong> 0,5.</p>', '</strong> 0,50.</p>')]),
    '4.517 ': (1, 30 / 43, [('</strong> 0,7 m/s²', '</strong> 0,70 m/s²')]),
    '4.521': (None, 450 / (65 * g), [(r'}\approx0{,}70', r'}\approx0{,}705'), ('</strong> 0,7.</p>', '</strong> 0,70.</p>')]),
    '4.569': (1, (30 * g - .4 * 70 * g) / 100, [(r'\approx0{,}2\ \mathrm{m/s^2}', r'\approx0{,}20\ \mathrm{m/s^2}'), ('</strong> 0,2 m/s²', '</strong> 0,20 m/s²')]),
    '4.572': (2, (g - A572 - 4 * A572) / (4 * g), [(r'\approx0{,}2\]', r'\approx0{,}20\]'), ('</strong> 0,2.</p>', '</strong> 0,20.</p>')]),
    '4.674': (None, g / 50, [(r'\approx0{,}20\ ', r'\approx0{,}196\ ')]),
    '3.397': (2, 6 * 1.3 - g * 1.69 / 2, [(r'\approx-0{,}5\ ', r'\approx-0{,}50\ '), ('−0,5 m.', '−0,50 m.')]),
    '3.730': (None, math.hypot(sx, sy), [(r'\approx0{,}8\ ', r'\approx0{,}85\ '), ('Cirka 0,8 km', 'Cirka 0,85 km')]),
    '4.753': (0, 6.67e-11 * 300 * 50, []),
    '4.214': (2, .6, [('</strong> 0,6 kg', '</strong> 0,60 kg')]),
}


def lika(q, i, varde, siffror):
    delar = q.get('spelDelar') or []
    if i is None:
        q['rättSvar'], q['svarVardesiffror'] = varde, siffror
        q['tolerans'] = max(abs(varde) * .005, 1e-12)
        return
    q['rättSvar'][i] = varde
    if isinstance(q.get('svarVardesiffror'), list):
        q['svarVardesiffror'][i] = siffror
    if 'rättSvar' in delar[i]:
        delar[i]['rättSvar'] = varde


k = Kortbyte('fy1')
for nyckel, (i, varde, par) in FY1.items():
    kid = nyckel.strip()
    q = k.kopia(kid)
    for mal in [q] + ([q['spelDelar'][i]] if i is not None else []):
        for a, b in par:
            if b in mal['s'] and a not in mal['s'].replace(b, ''):
                continue
            assert mal['s'].count(a) == 1, (kid, a, mal['s'].count(a))
            mal['s'] = mal['s'].replace(a, b)
    lika(q, i, varde, 3 if kid == '4.753' else 2)
    k.byt(q)
k.spara(SKRIV)

k = Kortbyte('mato2')
q = k.kopia('4.134')
q['s'] = q['s'].replace(r'\(-7i\)', r'\(-3i\)')
q['spelDelar'][1]['s'] = q['spelDelar'][1]['s'].replace(r'\(-7i\)', r'\(-3i\)')
k.byt(q)
k.spara(SKRIV)
