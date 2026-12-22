"""Flervalsalternativ som inte avslöjas av längden (kvalitetslyftet omgång 31, 2026-12-22).

Motiveringen stod ofta bara i det rätta alternativet. Den flyttas till kommentaren, eller så blir de felaktiga
alternativen lika utförliga. Kör: python -X utf8 tools/alternativ-langd-2026-12-22.py [--skriv]

Radformat i alternativ-langd-*.txt: @kurs, kort-id (med deluppgiftens bokstav), sedan
n>nytt alternativ   n#ny kommentar   n+mening först i kommentaren
"""
import glob, os, re, sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

kurser, kurs, kort = {}, None, None
for fil in sorted(glob.glob(os.path.join(HÄR, 'alternativ-langd-*-2026-12-22.txt'))):
    for rad in open(fil, encoding='utf-8').read().splitlines():
        if not rad.strip():
            continue
        if rad[0] == '@':
            kurs = kurser.setdefault(rad[1:], {})
        elif (m := re.match(r'(\d)([>#+])(.+)', rad)):
            kort.append((int(m[1]), m[2], m[3].strip()))
        else:
            kort = kurs.setdefault(rad.strip(), [])

for kod, lista in kurser.items():
    k = Kortbyte(kod)
    for nyckel, rader in lista.items():
        m = re.match(r'(\d+\.\d+)([a-z]?)$', nyckel)
        q = k.kopia(m[1])
        d = next(x for x in q['spelDelar'] if x['etikett'].strip(' )') == m[2]) if m[2] else q
        for n, vad, text in rader:
            a = d['alternativ'][n]
            if vad == '>':
                for o in ([d, q] if a.get('ratt') else []):
                    if o.get('rättSvar') == a['txt']:
                        o['rättSvar'] = text
                    elif isinstance(o.get('rättSvar'), list):
                        o['rättSvar'] = [text if v == a['txt'] else v for v in o['rättSvar']]
                a['txt'] = text
            elif vad == '#':
                a['kommentar'] = text
            elif not str(a.get('kommentar') or '').startswith(text):
                a['kommentar'] = (text + ' ' + (a.get('kommentar') or '')).strip()
        if q != k.Q[m[1]]:
            k.byt(q)
    print(kod, len(lista), 'kort,', len(k.nya), 'ändras')
    k.spara('--skriv' in sys.argv)
