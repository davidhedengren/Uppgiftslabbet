# Fy1 kapitel 9, kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_kap9_2026-12-17.py [--skriv]
#
# Alla 809 kort i kapitel 9 är genomlästa. Ändringar:
# - 9.150: den totala aktiviteten 227,44 Bq var vald så att svaret blev 500 Bq. Nu 230 Bq, svaret blir cirka 508 Bq.
# - 9.171: mätvärdet 8,16 µSv/h var valt så att svaret blev 3,50 m. Nu 8,2 µSv/h, svaret blir 3,49 m.
# - 9.25, 9.416, 9.905, 9.908: ”väger” om massa i u eller i en massminskning → ”har massan” eller ”har mindre massa”.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i


def main():
    k = Kortbyte('fy1')
    q = k.kopia('9.150')
    if '227,44' in q['t']:
        q['t'] = q['t'].replace('aktivitet 227,44 Bq.', 'aktivitet 230 Bq.')
        for a, b in [(r'A_2=227{,}44-62{,}5=164{,}94\ \mathrm{Bq}', r'A_2=230-62{,}5=167{,}5\ \mathrm{Bq}'),
                     (r'A_{2,0}=164{,}94/2^{-16/10}', r'A_{2,0}=167{,}5/2^{-16/10}'),
                     (r'A_{2,0}\approx500\ \mathrm{Bq}', r'A_{2,0}\approx508\ \mathrm{Bq}')]:
            assert q['s'].count(a) == 1, a
            q['s'] = q['s'].replace(a, b)
        for f in ('t', 's'):
            assert '227' not in q[f] and '164' not in q[f], f
        q['rättSvar'] = (230 - 1000 * 2 ** (-16 / 4)) / 2 ** (-16 / 10)
        q['tolerans'] = 12.5
        k.byt(q)
    q = k.kopia('9.171')
    if '8,16' in q['t']:
        q['t'] = q['t'].replace('visar mätaren 8,16 µSv/h', 'visar mätaren 8,2 µSv/h')
        a = r'\sqrt{\frac{100}{8{,}16}}'
        assert q['s'].count(a) == 1
        q['s'] = q['s'].replace(a, r'\sqrt{\frac{100}{8{,}2}}')
        assert '8,16' not in q['t'] and '8{,}16' not in q['s']
        q['rättSvar'] = (100 / 8.2) ** 0.5
        k.byt(q)
    byt_i(k, '9.25', [('En kärna väger mindre än dess protoner och neutroner skulle väga var för sig.',
                       'En kärna har mindre massa än dess protoner och neutroner har tillsammans när de är fria.')])
    byt_i(k, '9.416', [('En uran-235-atom väger 235,04 u', 'En uran-235-atom har massan 235,04 u')])
    byt_i(k, '9.905', [('Vid både fission och fusion väger produkterna tillsammans mindre än det man började med.',
                        'Vid både fission och fusion har produkterna tillsammans mindre massa än det man började med.')])
    byt_i(k, '9.908', [('Efteråt väger produkterna tillsammans 0,12 mg mindre än provbiten före klyvningen.',
                        'Efteråt har produkterna tillsammans 0,12 mg mindre massa än provbiten hade före klyvningen.')])
    k.spara('--skriv' in sys.argv)


main()
