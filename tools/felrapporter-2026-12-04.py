"""Felrapporter 2026-12-04 08:23 (Ma2 1.940, Fy1 8.158 b). Logg: agent/FELRAPPORTER_2026-12-04_0823.md

Ma2 1.940: frågan sade inte vad x och y står för. Alternativet "2x + y = 15 och x = y" kunde då
läsas som att talen är 2x och y (10 och 5), som eleven påpekade. Nu definieras x och y i frågan.

Fy1 8.158 b: delkortet saknade den gemensamma inledningen med diagrammet. Alla delkort börjar nu
med samma inledning (spelIntro), och b-delens fråga ger avläsningen från a.
"""
import json, re

def andra(fil, ersattningar):
    s = open(fil, encoding='utf8', newline='').read()
    for gammal, ny, antal in ersattningar:
        assert s.count(gammal) == antal, (fil, s.count(gammal), gammal[:80])
        s = s.replace(gammal, ny)
    json.loads(s[s.index('['):s.rindex(']') + 1])
    open(fil, 'w', encoding='utf8', newline='').write(s)

andra('uppgifterma2.js', [
    ('"t": "<p>Två tal har summan 15. Det ena talet är dubbelt så stort som det andra. Vilket ekvationssystem beskriver detta?</p>"',
     '"t": "<p>Två tal har summan 15. Det ena talet är dubbelt så stort som det andra. Låt \\\\(x\\\\) vara det större talet och \\\\(y\\\\) det mindre. Vilket ekvationssystem beskriver detta?</p>"', 1),
    ('"kommentar": "Då är talen lika stora."',
     '"kommentar": "Ekvationen x = y betyder att talen är lika stora. Det större talet x ska vara dubbelt så stort som y."', 1),
])

s = open('uppgifter.js', encoding='utf8', newline='').read()
L = json.loads(s[s.index('['):s.rindex(']') + 1])
u = next(x for x in L if x['id'] == '8.158')
intro = u['spelIntro']
assert '<svg' in intro and u['spelDelar'][0]['t'].startswith(intro)
gammal_fraga = 'Över en resistor ligger spänningen 3,0 V när strömmen är 30 mA. Bestäm resistansen.'
ny_fraga = 'Vid strömmen 30 mA ligger spänningen 3,0 V över resistorn. Bestäm resistansen.'
dump = lambda v: json.dumps(v, ensure_ascii=False)
andra('uppgifter.js', [
    (f'"fraga": {dump(gammal_fraga)}', f'"fraga": {dump(ny_fraga)}', 1),
    (f'"t": {dump("<p>" + gammal_fraga + "</p>")}', f'"t": {dump(intro + "<p>" + ny_fraga + "</p>")}', 1),
])
