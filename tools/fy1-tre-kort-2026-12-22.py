r"""Tre Fy1-kort med oklara delfrågor (kvalitetslyftet fas 5, 2026-12-22). Idempotent.

9.335 a nämnde inte att det gäller uran-238, 9.85 hade två olika halveringstider och 9.4 a visade tabellen två gånger.

  python -X utf8 tools/fy1-tre-kort-2026-12-22.py [--skriv]
"""
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402


def del_(q, e):
    return next(d for d in q['spelDelar'] if d['etikett'] == e)


k = Strangbyte('fy1')

q = k.kopia('9.335')
a = del_(q, 'a')
a['fraga'] = 'Ett år är 3,156·10⁷ s. Bestäm sönderfallskonstanten för uran-238 i s⁻¹.'
a['t'] = f"<p>{a['fraga']}</p>"
k.byt(q)

q = k.kopia('9.85')
q['spelIntro'] = '<p>En nuklid har halveringstiden 6,0 timmar. Ett preparat har aktiviteten 4000 Bq.</p>'
del_(q, 'a')['fraga'] = 'Bestäm sönderfallskonstanten i s⁻¹.'
for d in q['spelDelar']:
    d['t'] = f"{q['spelIntro']}<p>{d['fraga']}</p>"
k.byt(q)

q = k.kopia('9.4')
a = del_(q, 'a')
a['fraga'] = 'Bestäm halveringstiden i minuter ur tabellen.'
a['t'] = f"{q['spelIntro']}<p>{a['fraga']}</p>"
k.byt(q)

k.spara('--skriv' in sys.argv)
