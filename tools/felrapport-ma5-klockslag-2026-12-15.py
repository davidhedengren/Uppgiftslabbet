"""Felrapport Ma5 2.679 del b (2026-12-15): klockslaget 9:00 gick inte att skriva. Samma ändring i 2.679 a, 2.26 och 2.723.

Del b rättas som klockslag (kort_text, facit "09.00"), så att Kunskapsgymmets klockslagsrättning godtar
9, 9.00, 9:00, 09.00, kl. 9 och klockan 09.00 (samma lösning som Ma5 2.389)."""
import json
import sys

sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import bankobjekt as BO  # noqa: E402

FIL = __import__('pathlib').Path(__file__).resolve().parent.parent / 'uppgiftermatf1.js'
src, bank = BO.las(FIL)
crlf = '\r\n' in src
src = src.replace('\r\n', '\n')
u = json.loads(json.dumps(next(x for x in bank if x['id'] == '2.679'), ensure_ascii=False))
assert u['rättSvar'] in ([7, 9, 'måndag'], ['7.00', '09.00', 'måndag']), u['rättSvar']
assert (12 + 45) % 24 == 9 and (11 + 80) % 12 == 7 and 1000 % 7 == 6
u['rättSvar'] = ['7.00', '09.00', 'måndag']
u['tolerans'] = [None, None, None]
u['svarFormat'] = ['kort_text', 'kort_text', 'kort_text']
def byt(html, gammal, ny):
    if ny in html:
        return html
    assert html.count(gammal) == 1, gammal
    return html.replace(gammal, ny)


for j, (gammal, ny) in enumerate([('<strong>Svar:</strong> 7</p>', '<strong>Svar:</strong> 7 (klockan 7.00)</p>'),
                                  ('<strong>Svar:</strong> 9 (klockan 09.00)', '<strong>Svar:</strong> 09.00')]):
    u['s'] = byt(u['s'], gammal, ny)
    u['spelDelar'][j]['s'] = byt(u['spelDelar'][j]['s'], gammal, ny)

# 2.26: timvisaren pekar på 11 (9 + 110 = 119 = 9*12 + 11).
v = json.loads(json.dumps(next(x for x in bank if x['id'] == '2.26'), ensure_ascii=False))
assert (9 + 110) % 12 == 11 and v['rättSvar'] in (11, '11.00')
v.update(rättSvar='11.00', svarFormat='kort_text', tolerans=None)

# 2.723: 17 + 7^123 ≡ 17 + 7 = 24 ≡ 0 (mod 24), klockan 00.00.
w = json.loads(json.dumps(next(x for x in bank if x['id'] == '2.723'), ensure_ascii=False))
assert (17 + pow(7, 123, 24)) % 24 == 0 and w['rättSvar'] in (0, '00.00')
w.update(rättSvar='00.00', svarFormat='kort_text', tolerans=None)
w['t'] = w['t'].replace(' Ange timtalet från 0 till 23.</p>', '</p>', 1)
assert 'Ange timtalet' not in w['t']
w['kgInstruktion'] = 'Svara med ett klockslag mellan 00.00 och 23.59.'
w['s'] = byt(w['s'], '<strong>Svar: 0 (klockan 00.00).</strong>', '<strong>Svar:</strong> 00.00')
src = BO.ersatt(src, {'2.679': u, '2.26': v, '2.723': w})
json.loads(src[src.index('['):src.rindex(']') + 1])
BO.skriv(FIL, src.replace('\n', '\r\n') if crlf else src)
print('ok')
