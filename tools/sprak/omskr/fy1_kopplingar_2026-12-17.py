# Fy1 kopplingar, kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_kopplingar_2026-12-17.py [--skriv]
#
# Alla 256 kort är genomlästa. Två kort hade orimliga storheter för en skolkrets:
# - 8.589: 860 mA genom 370 Ω gav 274 W (318 V över resistorn). Nu 86,0 mA, alltså 2,74 W.
# - 8.592: en lampa på 24 V i serie med 550 Ω krävde en källa på 93 V. Nu 56 Ω, alltså 7,0 V över resistorn.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte


def main():
    k = Kortbyte('fy1')
    q = k.kopia('8.589')
    if 'visar 860 mA' in q['t']:
        q['t'] = q['t'].replace('Amperemetern visar 860 mA.', 'Amperemetern visar 86,0 mA.')
        for a, b in [('<p>860 mA = 0,860 A.</p>', '<p>86,0 mA = 0,0860 A.</p>'),
                     (r'P=0{,}860^2\cdot370=273{,}652\ \mathrm W', r'P=0{,}0860^2\cdot370=2{,}73652\ \mathrm W'),
                     (r'Cirka \(273{,}7\ \mathrm W\)', r'Cirka \(2{,}74\ \mathrm W\)')]:
            assert q['s'].count(a) == 1, a
            q['s'] = q['s'].replace(a, b)
        assert '86,0 mA' in q['t']
        q['rättSvar'] = 0.0860 ** 2 * 370
        q['tolerans'] = 0.005
        q['svarVardesiffror'] = 3
        k.byt(q)
    q = k.kopia('8.592')
    if 'resistansen 550 Ω' in q['t']:
        q['t'] = q['t'].replace('Resistorn har resistansen 550 Ω.', 'Resistorn har resistansen 56 Ω.')
        for a, b in [(r'U_R=550\cdot0{,}125=68{,}75\ \mathrm V', r'U_R=56\cdot0{,}125=7{,}0\ \mathrm V'),
                     (r'Cirka \(68{,}8\ \mathrm V\)', r'\(7{,}0\ \mathrm V\)')]:
            assert q['s'].count(a) == 1, a
            q['s'] = q['s'].replace(a, b)
        assert '56 Ω' in q['t']
        q['rättSvar'] = 7
        q['svarVardesiffror'] = 2
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
