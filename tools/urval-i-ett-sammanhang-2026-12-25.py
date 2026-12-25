# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 332: urvalskorten talar inte längre om för eleven att ordningen saknar betydelse.

Sex Matf1-kort löd "På hur många sätt kan man välja N … bland M om ordningen inte spelar någon roll?". Nu avgör sammanhanget
det. Matf1 1.592 och 1.593 hade samma ord som 1.516 och 1.517. Tre Fy2-kort om pulser hade samma mening. Fy1 8.914 syftade
på ett annat kort ("Den här gången"). Ma4 4.151–4.155 skrev intervallet för arg z fast frågan gäller ett annat tal.
Alla tal och svar är oförändrade.

    python -X utf8 tools/urval-i-ett-sammanhang-2026-12-25.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

ROLL = ' om ordningen inte spelar någon roll?'
BYTEN = {
    'matf1': {
        '1.525': [('På hur många sätt kan man välja 7 provfrågor bland 10' + ROLL,
                   'Ett prov har tio frågor. Varje elev väljer själv vilka sju av dem som ska besvaras. Hur många olika val finns?'),
                  ('Att välja 7 av 10 frågor är samma sak som att välja vilka 3 som inte ska vara med.',
                   'Att välja 7 av 10 frågor är samma sak som att välja vilka 3 som ska hoppas över.'),
                  ('120 sätt</p>', '120 olika val.</p>')],
        '1.526': [('På hur många sätt kan man välja 5 golfklubbor bland 8' + ROLL,
                   'Åtta vänner ska på konsert, men bilen har bara fem platser. Resten tar bussen. På hur många sätt kan man välja vilka som åker bil?'),
                  ('Att välja 5 av 8 klubbor är samma sak som att välja vilka 3 som inte ska vara med.',
                   'Att välja vilka 5 av 8 som åker bil är samma sak som att välja vilka 3 som tar bussen.'),
                  ('Finns det lika många sätt att välja bort 3 klubbor?', 'Finns det lika många sätt att välja vilka som tar bussen?')],
        '1.527': [('På hur många sätt kan man välja 4 elever bland 10' + ROLL,
                   'I en enkät finns tio förslag på aktiviteter, och varje elev ska kryssa för exakt fyra. På hur många sätt kan enkäten fyllas i?'),
                  ('Ordningen spelar ingen roll. Förkorta med', 'Det spelar ingen roll i vilken ordning kryssen sätts. Förkorta med'),
                  ('Hur många av dem ger samma grupp?', 'Hur många av dem ger samma kryss?')],
        '1.528': [('På hur många sätt kan man välja 2 representanter bland 9' + ROLL,
                   'I en serie finns nio lag. Alla lag möter varandra en gång. Hur många matcher spelas?'),
                  ('Ordningen spelar ingen roll. Förkorta med', 'Varje match är ett par av lag, och ordningen i paret spelar ingen roll. Förkorta med'),
                  ('36 sätt</p>', '36 matcher</p>')],
        '1.531': [('På hur många sätt kan man välja 2 personer bland 7' + ROLL,
                   'Sju personer träffas på ett möte, och alla skakar hand med varandra en gång. Hur många handskakningar blir det?'),
                  ('Ordningen spelar ingen roll. Förkorta med', 'Varje handskakning är ett par av personer, och ordningen i paret spelar ingen roll. Förkorta med'),
                  ('21 sätt</p>', '21 handskakningar</p>')],
        '1.532': [('På hur många sätt kan man välja 5 medlemmar bland 11' + ROLL,
                   'En bagare har elva sorters småkakor. En presentask ska innehålla en kaka av fem olika sorter. Hur många olika askar kan bagaren packa?'),
                  ('Ordningen spelar ingen roll. Förkorta med', 'Kakornas ordning i asken spelar ingen roll. Förkorta med'),
                  ('462 sätt</p>', '462 askar</p>')],
        '1.121': [('i ordet <em>SOLAR</em>?', 'i ordet SOLAR?')],
        '1.515': [('Hur många olika bokstavsordningar kan bildas av bokstäverna i GÅSEN? Alla bokstäver ska användas en gång. Resultatet behöver inte vara ett riktigt ord.',
                   'Bokstäverna i ordet GÅSEN skrivs på fem lappar, en bokstav på varje. Lapparna läggs i rad. Hur många olika bokstavsordningar kan de bilda?')],
        '1.592': [('av ordet MINNE?', 'av bokstäverna i ordet KAFFE om alla ska användas?'), ('och N förekommer två gånger', 'och F förekommer två gånger')],
        '1.593': [('av ordet PROPP?', 'av bokstäverna i ordet TITTA om alla ska användas?'), ('och P förekommer tre gånger', 'och T förekommer tre gånger')],
    },
    'fy1': {'8.914': [('Den här gången är batteriets pluspol jordad.', 'Batteriets pluspol är jordad.')]},
    'fy2': {
        '2.187': [('<p>Två pulser möts i ett rep. I en viss punkt skulle de var för sig ge utslagen −2,5 cm och −4,0 cm.</p>'
                   '<p>Vilket blir det momentana utslaget när pulserna överlappar?</p>',
                   '<p>En boj ligger på en sjö där två vågor möts. Vid en viss tidpunkt skulle vågorna var för sig ge bojen utslagen −2,5 cm och −4,0 cm.</p>'
                   '<p>Vilket utslag har bojen då?</p>'),
                  ('Vad händer med utslagen när två pulser överlappar?', 'Vad händer med utslagen när två vågor överlappar?'),
                  ('Utslaget är −6,5 cm.', 'Bojens utslag är −6,5 cm.')],
        '2.188': [('<p>Två pulser möts i ett rep. I en viss punkt skulle de var för sig ge utslagen 5 cm och 2,5 cm.</p>'
                   '<p>Vilket blir det momentana utslaget när pulserna överlappar?</p>',
                   '<p>Två vågtoppar möts vid en brygga. Den ena når 5,0 cm och den andra 2,5 cm över det lugna vattnets yta.</p>'
                   '<p>Hur högt når vattnet när topparna ligger på samma plats?</p>'),
                  ('y=5+2{,}5', 'y=5{,}0+2{,}5'),
                  ('Vad händer med utslagen när två pulser överlappar?', 'Vad händer med utslagen när två vågor överlappar?'),
                  ('Utslaget är 7,5 cm.', 'Vattnet når 7,5 cm över den lugna ytan.')],
    },
    'mato2': {},
}
for nr in range(1, 6):
    BYTEN['mato2'][f'4.15{nr}'] = [(r'i intervallet \(-\pi&lt;\arg z\le\pi\)', r'som en vinkel \(v\) med \(-\pi\lt v\le\pi\)')]

if __name__ == '__main__':
    for kurs, kort in BYTEN.items():
        k = Kortbyte(kurs)
        for i, par in kort.items():
            q = k.kopia(i)
            r = ersatt(q, par)
            if r is True:
                k.byt(q)
            elif r:
                print(kurs, i, r)
        print(kurs, *k.spara('--skriv' in sys.argv), sep=' ')
