"""Svarets enhet i facit och i KG:s ruta ska vara den som frågan ber om (kvalitetslyftet omgång 25).

Ma3c 3.1036 frågar efter antal minuter, men svarEnhet var liter (KG visade ”Svara i liter”).
Fy1 8.115 c och d svarar i V/m i KG och i nästa delfråga, men facit skrev N/C.
Kör: python -X utf8 tools/svarsenhet-som-fragan-2026-12-22.py [--skriv]   (kan köras om)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
SKRIV = '--skriv' in sys.argv

k = Kortbyte('mato1')
q = k.kopia('3.1036')
q['svarEnhet'] = 'min'
k.byt(q)
k.spara(SKRIV)

k = Kortbyte('fy1')
q = k.kopia('8.115')
q['s'] = q['s'].replace('N/C', 'V/m')
for d in q['spelDelar']:
    d['s'] = d['s'].replace('N/C', 'V/m')
k.byt(q)
k.spara(SKRIV)
