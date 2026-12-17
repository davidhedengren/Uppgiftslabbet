# Fy1 blandat_energi, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_blandat_energi_2026-12-17.py [--skriv]
#
# Genomläsning av alla 122 kort. Ändrat:
# - 5.851 hade samma text och tal som 5.873 i effekt (elbil, 11 kW i 4,0 timmar). Nu laddas bilen hemma med 7,4 kW i 5,0 timmar (37 kWh).
# - 5.105: ”En hockeypuck som har massan 0,25 kg och har farten 3,2 m/s” blir ”En hockeypuck med massan 0,25 kg och farten 3,2 m/s”.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i, ers_overallt


def main():
    k = Kortbyte('fy1')
    byt_i(k, '5.105', [('En hockeypuck som har massan 0,25 kg och har farten 3,2 m/s', 'En hockeypuck med massan 0,25 kg och farten 3,2 m/s')])
    q = k.kopia('5.851')
    if q['rättSvar'] == 44:
        for a, c in [('En elbil laddas med effekten 11\xa0kW i 4,0 timmar.', 'En elbil laddas hemma med effekten 7,4\xa0kW i 5,0 timmar.'),
                     (r'\(P=11\) kW, \(t=4{,}0\) h.', r'\(P=7{,}4\) kW, \(t=5{,}0\) h.'),
                     (r'E=11\ \text{kW}\cdot4{,}0\ \text{h}=44\ \text{kWh}', r'E=7{,}4\ \text{kW}\cdot5{,}0\ \text{h}=37\ \text{kWh}'),
                     ('Batteriet tar emot 44 kWh.', 'Batteriet tar emot 37 kWh.')]:
            tr = [0]
            q = ers_overallt(q, a, c, tr)
            assert tr[0], a
        q['rättSvar'] = 37
        q['tolerans'] = 0.37
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
