# Fy1 rorelsemangd, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_rorelsemangd_2026-12-17.py [--skriv]
#
# Genomläsning av alla 111 kort (efter språkpasset fy1_vager_massa). Ändrat:
# - 5.385 och 5.393: ett tennisracket är i kontakt med bollen några millisekunder (jämför 5.366 med 5 ms), inte
#   30 ms eller 50 ms. 5.385 får kontakttiden 5,0 ms (medelkraft 1 080 N) och 5.393 medelkraften 840 N
#   (kontakttid 5,00 ms).
# - 5.44 ”En cyklist väger tillsammans med cykeln 80 kg” (fångades inte av språkpasset).
# - 5.374 hette ”motorcykel som frikopplas” men handlar om en släde.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i, ers_overallt

ERS = {
    '5.44': [('En cyklist väger tillsammans med cykeln 80 kg och cyklar med farten 7,0 m/s.',
              'En cyklist cyklar med farten 7,0 m/s. Cyklisten och cykeln har tillsammans massan 80 kg.')],
    '5.374': [('motorcykel som frikopplas', 'släde som bromsas av friktion')],
}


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
    for uid, par in ERS.items():
        byt_i(k, uid, par)
    if k.Q['5.385']['rättSvar'] == 180:
        byt_tal(k, '5.385', [('i kontakt med bollen i 30 ms', 'i kontakt med bollen i 5,0 ms'),
                             ('30 ms = 0,030 s', '5,0 ms = 0,0050 s'),
                             (r'\frac{5{,}40}{0{,}030}=180\,', r'\frac{5{,}40}{0{,}0050}=1\,080\,'),
                             ('<strong>Svar:</strong> 180 N', '<strong>Svar:</strong> 1080 N')],
                {'rättSvar': 1080, 'tolerans': 5})
    if '<strong>Svar:</strong> 1 080 N' in k.Q['5.385']['s']:  # första körningen skrev talet med mellanslag
        byt_i(k, '5.385', [('<strong>Svar:</strong> 1 080 N', '<strong>Svar:</strong> 1080 N')])
    if k.Q['5.393']['rättSvar'] == 0.05:
        byt_tal(k, '5.393', [('på bollen är 84 N.', 'på bollen är 840 N.'),
                             (r'\frac{4{,}20}{84}=0{,}0500\,', r'\frac{4{,}20}{840}=0{,}00500\,'),
                             ('<strong>Svar:</strong> 0,0500 s.', '<strong>Svar:</strong> 0,00500 s, alltså 5,00 ms.')],
                {'rättSvar': 0.005, 'tolerans': 5e-06})
    k.spara('--skriv' in sys.argv)


main()
