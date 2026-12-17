# Fy1 varme och fasandring (språk), kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_varme_2026-12-17.py [--skriv]
#
# Genomläsning av alla 146 kort i varme. Ändrat:
# - ”som har massan X och har temperaturen Y” blir ”med massan X och temperaturen Y” (7.176, 7.182, 7.183).
#   I 7.223 (fasandring) blir ”isbitar som har massan 65 g och har temperaturen −8,0 °C” till ”65 g isbitar med temperaturen −8,0 °C”.
# - 7.152 hade samma dusch som 7.13 (12 liter per minut i 8 minuter, 10 → 40 °C). Nu är det en snålspolande dusch
#   med 9,0 liter per minut i 6 minuter, 8 → 38 °C och elpriset 1,50 kr/kWh. Svaret blir 2,82 kr.
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import ers_overallt

RX = re.compile(r'som har massan ([0-9][^ <]* k?g) och har temperaturen')


def regex_overallt(v, rx, ny, tr):
    if isinstance(v, str):
        n = len(rx.findall(v))
        tr[0] += n
        return rx.sub(ny, v) if n else v
    if isinstance(v, list):
        return [regex_overallt(x, rx, ny, tr) for x in v]
    if isinstance(v, dict):
        return {k: (x if k == 'id' else regex_overallt(x, rx, ny, tr)) for k, x in v.items()}
    return v


def main():
    k = Kortbyte('fy1')
    q = k.kopia('7.223')
    tr = [0]
    q = ers_overallt(q, 'Man lägger isbitar som har massan 65 g och har temperaturen −8,0 °C i en termos.',
                     'Man lägger 65 g isbitar med temperaturen −8,0 °C i en termos.', tr)
    if tr[0]:
        k.byt(q)
    for uid in ('7.176', '7.182', '7.183'):
        q = k.kopia(uid)
        tr = [0]
        q = regex_overallt(q, RX, r'med massan \1 och temperaturen', tr)
        if tr[0]:
            k.byt(q)
    q = k.kopia('7.152')
    if '12 liter vatten per minut i 8 minuter' in q['t']:
        q['t'] = q['t'].replace('En dusch ger 12 liter vatten per minut i 8 minuter. Vattnet värms från 10 °C till 40 °C. Elpriset är 0,86 kr/kWh.',
                                'En snålspolande dusch ger 9,0 liter vatten per minut i 6 minuter. Vattnet värms från 8 °C till 38 °C. Elpriset är 1,50 kr/kWh.')
        assert '9,0 liter' in q['t']
        q['s'] = ('<div class="facit-v2 facit-stegvis"><p>Massan är 9,0 · 6 = 54 kg och temperaturökningen 30 K.</p>'
                  r'\[Q=54\cdot4180\cdot30=6\,771\,600\,\mathrm J\]\[E=\frac{6\,771\,600}{3\,600\,000}\approx1{,}881\,\mathrm{kWh}\]'
                  r'\[\text{kostnad}=1{,}881\cdot1{,}50\approx2{,}82\,\mathrm{kr}\]'
                  '<p class="facit-svar"><strong>Svar:</strong> \\(2{,}82\\,\\mathrm{kr}\\).</p></div>')
        q['rättSvar'] = 54 * 4180 * 30 / 3600000 * 1.50
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
