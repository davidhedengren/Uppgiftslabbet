"""Fy1: delkort som visade samma data två gånger (2026-12-17).

I Kunskapsgymmet visas ett delkorts egen text (spelDelar[i].t) i stället för huvuduppgiften. I många Fy1-kort började
den texten med hela inledningen (spelIntro), följd av en självständig fråga som upprepade inledningens data. Eleven
läste då till exempel ”En bil med massan 1500 kg drar ett släp med massan 800 kg med farten 25 m/s … 22 kW …
60 m.” och direkt efteråt ”En bil som har massan 1500 kg och ett släp med massan 800 kg kör tillsammans i 25 m/s.
Hur stor är deras totala rörelsemängd?”. Kunskapsgymmets test tools/delkort.test.js (5.133 a och 5.575 a) föll av det.

Urval: delkort vars fråga innehåller alla tal i inledningen (63 st). Alla är lästa för hand. Inledningen tas bort när
resten av texten är en självständig uppgift (46 st). Undantagna (17 st): inledningens figur behövs eller hör till
uppgiften (3.301–3.308, 4.201, 4.237, 7.30, 8.127, 8.164, 9.36 b och c, 9.49 a), och 6.72 a där frågan börjar
”Mätaren visar …” och syftar på inledningen.

För hand:
- 5.133 a och c: inledningen bort, frågorna är självständiga.
- 5.133 b: frågan saknade motorns effekt. Nu: ”En bil med släp kör med den konstanta farten 25 m/s på en plan väg.
  Motorns nyttiga effekt är 22 kW. Hur stor är motståndskraften?”
- 5.575 a: inledningen (massan 60 kg) bort. Den behövs inte för motståndskraften, men b och c behåller den.
- 7.36 c: delkortet saknade egen text och fick därför inledningen om bastun. Nu bara den självständiga frågan.

Huvuduppgiften (t), facit, svar och rättning är oförändrade.

  python -X utf8 tools/fy1-delkort-utan-upprepad-inledning-2026-12-17.py [--skriv]
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TA_BORT = {
    '3.82': 'b', '4.53': 'b', '4.545': 'cd', '4.678': 'a', '4.714': 'b', '4.715': 'd', '5.4': 'bc', '5.112': 'b',
    '6.46': 'b', '6.51': 'b', '7.6': 'a', '7.25': 'a', '7.26': 'a', '7.40': 'b', '8.63': 'b', '8.76': 'a', '8.80': 'b',
    '8.90': 'ac', '8.96': 'ab', '8.163': 'a', '9.4': 'a', '9.15': 'a', '9.28': 'a', '9.32': 'c', '9.44': 'a',
    '9.56': 'a', '9.60': 'b', '9.80': 'b', '9.84': 'abc', '9.86': 'b', '5.400': 'c', '7.198': 'ab', '7.209': 'b',
    '6.220': 'a', '5.475': 'a', '9.393': 'a', '8.470': 'a', '9.415': 'a', '5.532': 'c',
    '5.133': 'ac', '5.575': 'a',
}
B5133 = ('En bil med släp kör med den konstanta farten 25 m/s på en plan väg. Motorns nyttiga effekt är 22 kW. '
         'Hur stor är motståndskraften?')
B5133_T = ('<p>En bil med släp kör med den konstanta farten 25 m/s på en plan väg. Motorns nyttiga effekt är 22 kW.</p>'
           '<p>Hur stor är motståndskraften?</p>')


def main():
    k = Kortbyte('fy1')
    n = 0
    for uid, etiketter in TA_BORT.items():
        q = k.kopia(uid)
        intro = q.get('spelIntro') or ''
        for d in q['spelDelar']:
            if d.get('etikett') not in etiketter:
                continue
            if not d['t'].startswith(intro):
                continue  # redan gjort
            assert intro.strip(), uid
            rest = d['t'][len(intro):].strip()
            assert rest.startswith('<'), (uid, d['etikett'], rest[:40])
            d['t'] = rest
            n += 1
        k.byt(q)
    q = k.kopia('5.133')
    b = q['spelDelar'][1]
    assert b['etikett'] == 'b'
    b['fraga'] = B5133
    b['t'] = B5133_T
    k.byt(q)
    # 7.36 c saknade egen text, så Kunskapsgymmet visade inledningen (12 m³, 1005 J/(kg·K)) före en fråga som redan
    # anger energin och effekten.
    q = k.kopia('7.36')
    c = q['spelDelar'][2]
    assert c['etikett'] == 'c' and 'cirka 868' not in c.get('t', '')
    c['t'] = '<p>' + c['fraga'] + '</p>'
    k.byt(q)
    print(n, 'delkort utan upprepad inledning')
    k.spara('--skriv' in sys.argv)


main()
