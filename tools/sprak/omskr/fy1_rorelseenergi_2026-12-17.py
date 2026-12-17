# Fy1 rorelseenergi, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_rorelseenergi_2026-12-17.py [--skriv]
#
# Genomläsning av alla 143 kort (efter språkpasset fy1_vager_massa). Ändrat:
# - 5.496: friktionstalet 0,80 mellan skidor och snö är orimligt (vaxade skidor ligger kring 0,05–0,1).
#   Nu 0,080; svaret blir 9,45 m/s i stället för 6,23 m/s.
# - 5.538 hade samma rep, kraft, vinkel, sträcka och farter som 5.217 (bara massan skilde). Nu 40,0 N och 37,0°;
#   svaret blir 26,4 N.
# - 5.491 hette ”hopp ner i barnpool” men handlar om en pålhammare.
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i, ers_overallt

G = 9.82
r = math.radians


def byt_tal(k, uid, par, faelt):
    q = k.kopia(uid)
    for a, c in par:
        tr = [0]
        q = ers_overallt(q, a, c, tr)
        assert tr[0], (uid, a)
    q.update(faelt)
    k.byt(q)


def main():
    k = Kortbyte('fy1')
    byt_i(k, '5.491', [('hopp ner i barnpool', 'pålhammare som driver ner en påle')])
    if abs(k.Q['5.496']['rättSvar'] - 6.2292) < 1e-3:
        v = math.sqrt(12.0 ** 2 - 2 * G * 2.5 - 2 * 0.080 * G * math.cos(r(35)) * 2.5 / math.sin(r(35)))
        assert abs(v - 9.45) < 0.005, v
        byt_tal(k, '5.496', [('Friktionstalet är 0,80.', 'Friktionstalet är 0,080.'),
                             (r'f=0{,}80\cdot60', r'f=0{,}080\cdot60'),
                             (r'386{,}1', r'38{,}61'), (r'\approx1164\ ', r'\approx2679\ '),
                             (r'2\cdot1164', r'2\cdot2679'), (r'\approx6{,}23\ ', r'\approx9{,}45\ '),
                             ('<strong>Svar:</strong> 6,23 m/s.', '<strong>Svar:</strong> 9,45 m/s.')],
                {'rättSvar': v})
    if abs(k.Q['5.538']['rättSvar'] - 24.5908) < 1e-3:
        f = 40 * math.cos(r(37)) - 5 * (12 ** 2 - 10 ** 2) / (2 * 20)
        assert abs(f - 26.4) < 0.05, f
        byt_tal(k, '5.538', [('Repet drar med kraften 50,0 N och bildar vinkeln 53,0° med golvet.',
                              'Repet drar med kraften 40,0 N och bildar vinkeln 37,0° med golvet.'),
                             (r'50{,}0\cdot20{,}0\cos53{,}0^\circ\approx601{,}8', r'40{,}0\cdot20{,}0\cos37{,}0^\circ\approx638{,}9'),
                             (r'\frac{601{,}8-110}{20{,}0}\approx24{,}6', r'\frac{638{,}9-110}{20{,}0}\approx26{,}4'),
                             ('<strong>Svar:</strong> 24,6 N.', '<strong>Svar:</strong> 26,4 N.')],
                {'rättSvar': f})
    k.spara('--skriv' in sys.argv)


main()
