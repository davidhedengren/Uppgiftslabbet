# Fy1 fasandring, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_fasandring_2026-12-17.py [--skriv]
#
# Genomläsning av alla 132 kort i fasandring. Ändrat:
# - 7.133: isbitar på 100 g vardera är orimligt stora. Nu väger varje isbit 20 g och energin är 15 kJ; svaret är fortfarande 2 hela isbitar.
# - ”har massan X och har Y” blir ”har massan X och Y” (7.285 och, i hela banken, 2.86, 2.334 och 2.377).
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import ers_overallt

SPRAK = {
    '7.285': ('Varje isbit har massan 10 g och har temperaturen 0 °C.', 'Varje isbit har massan 10 g och temperaturen 0 °C.'),
    '2.86': ('Ett majskorn har massan 0,15 g och har volymen 0,12 cm³.', 'Ett majskorn har massan 0,15 g och volymen 0,12 cm³.'),
    '2.334': ('En sten har massan 48 g och har densiteten 3,0 g/cm³.', 'En sten har massan 48 g och densiteten 3,0 g/cm³.'),
    '2.377': ('har massan 216,0 g och har yttervolymen', 'har massan 216,0 g och yttervolymen'),
}


def main():
    k = Kortbyte('fy1')
    for uid, (a, c) in SPRAK.items():
        q = k.kopia(uid)
        tr = [0]
        q = ers_overallt(q, a, c, tr)
        if tr[0]:
            k.byt(q)
        else:
            assert c in str(q), uid
    q = k.kopia('7.133')
    if 'massan 100 g vardera' in q['t']:
        q['t'] = '<p>Varje isbit har massan 20 g och temperaturen 0 °C.</p><p>Hur många hela isbitar kan smältas med 15 kJ?</p>'
        q['s'] = ('<div class="facit-v2 facit-stegvis"><p>20 g = 0,020 kg. För att smälta en isbit behövs:</p>'
                  r'\[Q_{\rm en\ isbit}=0{,}020\cdot334\approx6{,}68\,\mathrm{kJ}\]'
                  '<p>Dividera den tillgängliga energin med energin för en isbit:</p>'
                  r'\[\text{antal}=\frac{15}{6{,}68}\approx2{,}2\]'
                  '<p>Energin räcker till två hela isbitar. Den tredje hinner bara delvis smälta.</p>'
                  '<p class="facit-svar"><strong>Svar:</strong> \\(2\\) isbitar.</p></div>')
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
