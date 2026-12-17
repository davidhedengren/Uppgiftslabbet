# Fy1 effekt, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_effekt_2026-12-17.py [--skriv]
#
# Genomläsning av alla 145 kort. Ändrat:
# - 5.600 a: bensin angavs ge 32 MJ per kg. Det verkliga värdet är ungefär 44 MJ/kg (32 MJ är ungefär värdet per liter).
#   Nu 44 MJ per kg; verkningsgraden blir 27,3 % i stället för 37,5 %, vilket stämmer bättre med en bensinmotor.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import ers_overallt


def main():
    k = Kortbyte('fy1')
    q = k.kopia('5.600')
    if abs(q['rättSvar'][0] - 37.5) < 1e-6:
        for a, c in [('Bensinen ger 32 MJ per kg.', 'Bensinen ger 44 MJ per kg.'),
                     (r'E=m\cdot32\ \mathrm{MJ/kg}', r'E=m\cdot44\ \mathrm{MJ/kg}'),
                     (r'0{,}300\cdot32=9{,}6\ ', r'0{,}300\cdot44=13{,}2\ '),
                     (r'\frac{3{,}6}{9{,}6}=0{,}375=37{,}5\ ', r'\frac{3{,}6}{13{,}2}\approx0{,}273=27{,}3\ '),
                     ('<strong>Svar:</strong> 37,5 %.', '<strong>Svar:</strong> 27,3 %.')]:
            tr = [0]
            q = ers_overallt(q, a, c, tr)
            assert tr[0], a
        q['rättSvar'] = [3.6 / (0.3 * 44) * 100] + q['rättSvar'][1:]
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
