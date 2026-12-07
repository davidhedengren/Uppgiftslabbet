# Fy1 Arkimedes princip och gravitationslagen: genomläsning 2026-12-07 av de 41 kort som tillkommit efter 2026-11-18.
# 32 kort lät redan som lärarens egna. Nio skrivs om:
# - 6.566 och 6.567 hade vattnets densitet i frågan (den står nu i kgInstruktion, användarbeslut 2026-11-27) och
#   bokspråk som ”lodräta sidor”, ”flyter åter i vila” och ”provrör med ballast”.
# - 6.568 hade en lång och snårig mening om tråden och ”Inget vatten har spillts.”
# - 6.723, 6.727 och 6.728 skrev att föremålet ”väger 15 N i luft”. Nu står det vad kraftmätaren visar.
# - 6.736 hade ”innan vattnets motstånd har börjat verka”.
# - 4.1230 började med ”Använd Mars massa och radie för att bestämma …” och 4.1223 med ”Använd gravitationslagen för att räkna ut …”.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '6.566': {'t': p('En flytbrygga har raka sidor vid vattenytan, och vattenlinjen omsluter arean 3,0 m². När en last ställs på '
                     'bryggan sjunker den 4,0 cm djupare ned i vattnet. Vilken massa har lasten?') + '<span class="fig smal">[F1]</span>',
              'kg': 'Vattnets densitet är 1 000 kg/m³.'},
    '6.567': {'t': p('Ett slutet provrör med vikter i botten flyter upprätt i två olika vätskor. I vatten tränger röret undan 24 cm³. '
                     'I den andra vätskan tränger det undan 30 cm³. Vilken densitet har den andra vätskan?'),
              'kg': 'Vattnets densitet är 1,00 g/cm³.'},
    '6.568': {'t': p('En träkloss med massan 80 g flyter i en skål med vatten. Skålen står på en våg. Sedan lyfts klossen en bit med '
                     'en tråd som hänger från ett stativ bredvid vågen. Klossen hålls stilla, delvis under vattnet, och tråden bär '
                     'hälften av klossens tyngd. Hur många gram mindre visar vågen nu än när klossen flöt fritt?')},
    '6.723': {'t': p('En kraftmätare visar 15 N när en sten hänger i den i luft. När stenen hänger helt under vatten visar kraftmätaren '
                     '9,6 N. Hur stor är lyftkraften?')},
    '6.727': {'t': p('Ett föremål med volymen 2,0 dm³ hänger i en kraftmätare som visar 30 N i luft. Vad visar kraftmätaren när '
                     'föremålet hänger helt under vatten?')},
    '6.728': {'t': p('En nyckel hänger i en kraftmätare. Kraftmätaren visar 0,85 N i luft och 0,74 N när nyckeln är helt under vatten. '
                     'Vilken densitet har nyckeln?')},
    '6.736': {'t': p('En stålkula släpps i vatten. Hur stor är kulans acceleration i första ögonblicket, när den ännu inte har fått '
                     'någon fart?')},
    '4.1230': {'t': p('Bestäm tyngdaccelerationen vid Mars yta med hjälp av planetens massa och radie.')},
    '4.1223': {'t': p('En person med massan 75 kg står på jordytan. Räkna med gravitationslagen ut hur stor kraft jorden drar '
                      'personen med.')},
}
