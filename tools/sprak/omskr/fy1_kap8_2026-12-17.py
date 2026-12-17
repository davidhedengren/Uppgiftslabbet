# Fy1 kapitel 8 (utom kopplingar), kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_kap8_2026-12-17.py [--skriv]
#
# Genomläsning av laddning, coulomb, falt, potential, strom, kretsar, seriekoppling, parallellkoppling och multimeter
# (727 kort). Språket var redan bra. Två kort hade orimliga spänningar för en skolkrets:
# - 8.580: 2,5 A genom 120 Ω gav 300 V. Nu 0,25 A genom 48 Ω, alltså 12 V.
# - 8.593: 640 mA genom 2,3 kΩ och 1,8 kΩ gav 1472 V och 1152 V. Nu 6,40 mA, alltså 14,72 V och 11,52 V.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte


def main():
    k = Kortbyte('fy1')
    q = k.kopia('8.580')
    if 'visar 2,5 A' in q['t']:
        q['t'] = q['t'].replace('Amperemetern visar 2,5 A, och resistorn har resistansen 120 Ω.', 'Amperemetern visar 0,25 A, och resistorn har resistansen 48 Ω.')
        assert '0,25 A' in q['t']
        q['s'] = ('<div class="facit-v2"><p>Voltmetern mäter spänningen över resistorn. Strömmen genom resistorn är 0,25 A.</p>'
                  r'\[U=RI=48\cdot0{,}25=12\,\mathrm V\]<p class="facit-svar"><strong>Svar:</strong> \(12\) V.</p></div>')
        q['rättSvar'] = 12
        k.byt(q)
    q = k.kopia('8.593')
    if 'är 640 mA' in q['t']:
        q['t'] = q['t'].replace('Strömmen i kretsen är 640 mA.', 'Strömmen i kretsen är 6,40 mA.')
        assert '6,40 mA' in q['t']
        q['s'] = ('<div class="facit-v2"><p>Samma ström, 6,40 mA = 0,00640 A, går genom båda resistorerna.</p>'
                  r'\[U_1=2300\cdot0{,}00640=14{,}72\,\mathrm V\]\[U_2=1800\cdot0{,}00640=11{,}52\,\mathrm V\]</div>')
        q['rättSvar'] = [14.72, 11.52]
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
