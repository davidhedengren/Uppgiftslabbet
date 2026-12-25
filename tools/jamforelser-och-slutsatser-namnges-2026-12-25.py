# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 325: "Jämför" och "Slutsats" säger vad som jämförs och vad slutsatsen bygger på.

    python -X utf8 tools/jamforelser-och-slutsatser-namnges-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from ersatt import ersatt  # noqa: E402

J, S, L = 'Jämför', 'Slutsats', 'Läs av'
RUBRIKER = {
    'fy1': {
        '2.383': (J, 'Jämför medelfarterna'),
        '2.387': (J, 'Jämför farterna i samma enhet'),
        '3.5': (S, 'Bussen bromsar men inte passageraren'),
        '3.45': (J, 'Jämför med halva falltiden'),
        '3.70': (J, 'Sekundsträckorna ökar lika mycket varje gång'),
        '3.162': (S, 'Linjalen faller allt snabbare'),
        '3.187': (J, 'Reaktionstiden avgör kvoten'),
        '3.428': (J, 'Kvoten mellan hastigheterna'),
        '3.430': (J, 'Kvoten mellan hastigheterna'),
        '3.438': (J, 'Kvoten mellan hastigheterna'),
        '3.891': (J, 'Störst ökning per sekund ger störst acceleration'),
        '3.905': (J, r'Grafens lutning i början ger accelerationen: \(a=\dfrac{\Delta v}{\Delta t}\)'),
        '4.900': (J, 'Jämför tyngderna'),
        '4.1164': (J, 'Kvoten mellan förlängningarna'),
        '4.1205': (J, 'Jämför den största möjliga friktionen med komposanten'),
        '4.1381': (J, 'Avståndet i kvadrat väger tyngst'),
        '4.1412': (J, 'Kvoten mellan fjäderkonstanterna'),
        '5.33': (J, 'Jämför rörelseenergin före och efter'),
        '5.40': (J, 'Dubbelt så stor hastighetsändring ger dubbelt så stor kraft'),
        '5.624': (J, 'Arbete per sekund är effekt'),
        '5.733': (J, 'Jämför rörelseenergin före och efter'),
        '5.845': (S, 'Jämför rörelseenergin före och efter'),
        '5.850': (J, 'Jämför de fyra rörelsemängderna'),
        '5.861': (J, 'Jämför de fyra rörelseenergierna'),
        '6.781': (S, 'Skillnaden mellan sötvatten och saltvatten'),
        '6.782': (S, 'Störst massa ger inte alltid störst densitet'),
        '6.788': (J, 'Jämför temperaturerna i kelvin'),
        '7.282': (J, 'Jämför energin från vattnet och från ångan'),
        '8.912': (J, 'Störst spänning ligger över störst resistans'),
        '8.931': (J, 'Jämför resistansen vid låg och hög spänning'),
        '8.944': (S, 'Massan finns inte med i Coulombs lag'),
        '8.980': (S, 'Ett mätvärde avviker'),
        '9.754': (J, 'Kvoten mellan energierna per nukleon'),
        '9.788': ('Jämförelse', 'Jämför massorna'),
        '9.829': (J, 'Jämför med ett kärnkraftverk'),
        '9.874': (J, 'Kvoten mellan energierna per centimeter'),
        '9.886': (S, 'Kraften är stor trots den lilla källan'),
        '9.927': (J, 'Kvoten mellan krafterna'),
    },
    'fy2': {
        '3.78': (J, 'Hög spänning ger liten ström och små förluster'),
        '6.364': (J, 'Kvoten mellan energierna'),
    },
    'ma1': {
        '1.163': (S, 'Delbart med 3 och 4 ger delbart med 12'),
        '2.340': (J, 'Jämför höjderna efter 4 veckor'),
        '2.538': (J, 'Jämför planerna efter 3 år'),
        '2.539': (J, 'Jämför folkmängderna efter 5 år'),
        '2.540': (J, 'Jämför kontona efter 10 månader'),
        '2.541': (J, 'Jämför ökningen i de två modellerna'),
        '2.542': (J, 'Jämför minskningen i de två modellerna'),
        '2.543': (J, 'Jämför värdena efter 4 steg'),
        '3.111': (J, 'Skillnaden mellan alternativen'),
        '3.125': (J, 'Skillnaden mellan lånen'),
        '3.177': (J, 'Skriv kvoten som en potens'),
        '3.256': (J, 'Väg den högre räntan mot avgiften'),
        '4.67': (J, 'Jämför med dubbla vinkeln'),
        '4.401': (J, 'Jämför längderna'),
        '4.729': (J, 'Jämför areorna'),
        '5.238': (J, 'Jämför andelarna'),
        '6.104': (J, 'Skillnaden mellan utsläppen det första året'),
        '6.124': (J, 'Jämför de förväntade kostnaderna'),
        '7.185': (J, 'Jämför de relativa felmarginalerna'),
        '7.453': (J, 'Jämför centimeter och decimeter'),
    },
    'matf1': {
        '4.652': (J, r'Jämför koefficienterna för \(\sin x\)'),
        '4.694': (S, 'Funktionen uppfyller ekvationen'),
        '4.695': (S, 'Rätt lutning i punkten avgör'),
    },
    'mato1': {
        '1.1155': (S, 'Funktionsvärdet är noll'),
        '1.1180': (L, r'Skärningarna med \(x\)-axeln'),
        '1.1436': (J, 'Värdena i skarven'),
        '1.1442': (S, 'Grafen gör ett hopp'),
        '1.1447': (S, 'Jämför värdena från vänster och från höger'),
        '1.1449': (S, r'Grafen skär \(x\)-axeln någonstans i intervallet'),
        '2.796': (S, 'Jämför de två kraven'),
        '2.821': ('Jämförelse', 'Jämför tangentens och sekantens lutning'),
        '2.1336': (J, 'Kvoten mellan förändringshastigheterna'),
        '2.1463': ('Jämförelse', 'Jämför de två perioderna'),
        '2.1557': (S, 'Positiv men minskande derivata'),
        '2.1772': (S, 'Positiv ändringskvot ger ett större slutvärde'),
        '2.1797': (S, 'Tangenten har lutningen noll'),
        '2.1811': (J, 'Jämför derivatornas tecken'),
        '2.1812': (S, 'Från stigande till sjunkande temperatur'),
        '2.1813': (S, 'Från toppen till botten'),
        '2.1820': (S, 'Jämför medelhastigheten med hastigheten i slutet'),
        '2.1854': (J, 'Jämför funktionsvärdena'),
        '2.1860': (S, 'Tecknet visar om funktionen växer'),
        '2.1918': (S, r'Arean beror inte på \(a\)'),
        '3.513': (S, 'Derivatan får vara noll i enstaka punkter'),
        '3.817': (S, 'Gränsvärdet och funktionsvärdet är olika'),
        '3.1498': (L, r'Läs av \(x\)-koordinaten'),
        '3.1507': (L, r'Läs av \(y\)-koordinaten'),
        '3.1524': (J, 'Jämför maximipunkten med ändpunkterna'),
        '4.867': (S, 'Punkterna har samma höjd'),
    },
    'mato2': {
        '1.753': (S, 'Ett motexempel räcker'),
        '2.792': (S, 'En konstant term försvinner när man deriverar'),
        '2.804': (S, 'Störst vinst där ökningen går över i minskning'),
        '2.811': (S, 'Jämför med funktionens graf'),
        '2.819': (S, 'Tecknet visar om funktionen växer'),
        '4.714': (S, 'Resten är inte noll'),
        '4.728': (S, 'Samma absolutbelopp ger samma cirkel'),
    },
}
RUB = '<p class="facit-rubrik">%s</p>'

if __name__ == '__main__':
    for kurs, rubriker in RUBRIKER.items():
        k = Kortbyte(kurs)
        for id_, (gammal, ny) in rubriker.items():
            q = k.kopia(id_)
            if ersatt(q, [(RUB % gammal, RUB % ny)]):
                k.byt(q)
        print(kurs, *k.spara('--skriv' in sys.argv), sep='\n')
