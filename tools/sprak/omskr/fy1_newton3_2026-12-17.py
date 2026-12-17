# Fy1 newton3, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_newton3_2026-12-17.py [--skriv]
#
# Genomläsning av alla 91 kort. De många korta flervalsfrågorna om kraft och motkraft (äpplet, boken, hästen, dragkampen)
# prövar samma idé från olika håll och är medvetet många på nivå 1–2. Två par räknade däremot samma sak med samma tal:
# - 4.463 (skridskor, 50 kg och 75 kg, 150 N) var deluppgift c i 4.92 (rullbrädor, samma tal). 4.463 får 48 kg,
#   72 kg och 120 N, så svaret blir 2,5 m/s². Figurens etiketter ändras med.
# - 4.1039 (två vagnar på 20 ton, 0,30 m/s²) hade samma tåg som 4.892. 4.1039 får 25 ton och 0,40 m/s², svar 20 kN.
# Språk: ”väger” om massa (4.92, 4.496, 4.757, 4.892), massor i parentes (4.891, 4.894, 4.896), ”(med dräkt)” i 4.1041,
# ”med total massa 60 kg inklusive rullbrädan” i 4.493 och ”(Newtons 3:e lag)” i 4.99.
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i, ers_overallt

ERS = {
    '4.1350': [('Grafen visar hur stor kraft', 'Figuren visar hur stor kraft')],
    '4.92': [('Med rullbrädan väger den ena 50 kg och den andra 75 kg.',
              'Tillsammans med sin rullbräda har den ena massan 50 kg och den andra 75 kg.')],
    '4.496': [('Låda 1 väger 4,0 kg och låda 2 väger 6,0 kg.', 'Låda 1 har massan 4,0 kg och låda 2 massan 6,0 kg.')],
    '4.757': [('A väger 2 kg och B 4 kg.', 'A har massan 2 kg och B 4 kg.')],
    '4.892': [('två vagnar som väger 20 ton vardera', 'två vagnar som har massan 20 ton vardera')],
    '4.891': [('Anna (60 kg) och Bo (80 kg) står stilla på isen och knuffar ifrån varandra.',
               'Anna har massan 60 kg och Bo 80 kg. De står stilla på isen och knuffar ifrån varandra.')],
    '4.894': [('En lastbil (12 ton) och en personbil (1,2 ton) krockar.',
               'En lastbil med massan 12 ton och en personbil med massan 1,2 ton krockar.')],
    '4.896': [('Elsa drar en pulka (20 kg) med den horisontella kraften 90 N. En annan pulka (10 kg) är fäst',
               'Elsa drar en pulka med massan 20 kg med den horisontella kraften 90 N. En annan pulka med massan 10 kg är fäst')],
    '4.1041': [('En astronaut med massan 80 kg (med dräkt) svävar', 'En astronaut med massan 80 kg, inklusive dräkt, svävar')],
    '4.493': [('En skateboardåkare med total massa 60 kg inklusive rullbrädan står stilla och kastar iväg en medicinboll '
               'med massan 4,0 kg.',
               'En skateboardåkare står stilla och kastar iväg en medicinboll med massan 4,0 kg. Skateboardåkaren och '
               'rullbrädan har tillsammans massan 60 kg.')],
    '4.99': [('Vilken kraft är motkraften till normalkraften på boken (Newtons 3:e lag)?',
              'Vilken kraft är motkraften till normalkraften på boken enligt Newtons tredje lag?')],
}


def byt_tal(k, uid, par, svar, tol=None):
    q = k.kopia(uid)
    for a, c in par:
        tr = [0]
        q = ers_overallt(q, a, c, tr)
        assert tr[0], (uid, a)
    q['rättSvar'] = svar
    if tol is not None:
        q['tolerans'] = tol
    k.byt(q)


def main():
    k = Kortbyte('fy1')
    for uid, par in ERS.items():
        byt_i(k, uid, par)
    if k.Q['4.463']['rättSvar'] == 3:
        byt_tal(k, '4.463', [('50 kg', '48 kg'), ('75 kg', '72 kg'), ('150 N', '120 N'),
                             (r'\frac{150}{50}=3\ ', r'\frac{120}{48}=2{,}5\ '),
                             ('<strong>Svar:</strong> 3 m/s²', '<strong>Svar:</strong> 2,5 m/s²')], 2.5)
    if k.Q['4.1039']['rättSvar'] == 12000:
        s = k.Q['4.1039']['s']
        tolv = re.search(r'12(\W)000 N, alltså 12 kN', s)
        mell = tolv.group(1)
        byt_tal(k, '4.1039', [('massan 20 ton vardera', 'massan 25 ton vardera'), ('0,30 m/s²', '0,40 m/s²'),
                              (r'40\,000\cdot0{,}30=12\,000', r'50\,000\cdot0{,}40=20\,000'),
                              ('med 12 kN', 'med 20 kN'),
                              (f'12{mell}000 N, alltså 12 kN', f'20{mell}000 N, alltså 20 kN')], 20000, 200.0)
    if '--visa' in sys.argv:
        for uid in list(ERS) + ['4.463', '4.1039']:
            q = k.kopia(uid)
            print(uid, re.sub(r'<svg.*?</svg>', '', q['t'], flags=re.S)[:260], q['rättSvar'])
            if uid in ('4.463', '4.1039'):
                print('   ', re.sub(r'<[^>]+>', ' ', q['s']), re.findall(r'<text[^>]*>([^<]*)</text>', q['t']))
    k.spara('--skriv' in sys.argv)


main()
