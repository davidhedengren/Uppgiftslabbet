"""Flytta 17 Ma3c-kort från andraderivatan till derivatan_och_grafen (lärarbeslut 2026-12-17, ”kör dina förslag”
i granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 3).

Korten handlar om växande, avtagande och extrempunkter utifrån grafen till f eller f′, inte om andraderivatan.
Bara område och familj ändras; tidigare område och familj sparas i omrTidigare och familjTidigare som vid
tidigare omgrupperingar. Text, facit och svar är oförändrade.

Användning: python -X utf8 tools/sprak/omskr/mato1_flytt_andraderivatan.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kortbyte import Kortbyte

FLYTTA = ['2.85', '2.90', '2.95', '2.100', '2.105', '2.110', '2.115', '2.120', '2.266', '2.273', '2.374', '2.380',
          '2.418', '3.221', '3.245', '3.611', '3.612']
FRAN, TILL = 'andraderivatan', 'derivatan_och_grafen'
FAMILJ_FRAN, FAMILJ_TILL = 'Andraderivatan och funktionens graf', 'Funktionens graf och derivatans graf'

k = Kortbyte('mato1')
for uid in FLYTTA:
    q = k.kopia(uid)
    if q['omr'] == TILL:
        continue
    assert q['omr'] == FRAN and q.get('familj') == FAMILJ_FRAN, uid
    q['omr'] = TILL
    q['familj'] = FAMILJ_TILL
    q['omrTidigare'] = list(dict.fromkeys((q.get('omrTidigare') or []) + [FRAN]))
    q['familjTidigare'] = list(dict.fromkeys((q.get('familjTidigare') or []) + [FAMILJ_FRAN]))
    k.byt(q)
k.spara('--skriv' in sys.argv)
