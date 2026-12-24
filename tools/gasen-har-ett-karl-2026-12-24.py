# -*- coding: utf-8 -*-
r"""Omgång 205: gasen i gaslagskorten finns någonstans

Trettio kort i Fy1 började "En instängd gas har volymen …". Tretton av dem handlar nu om luft i en ballong,
en luftfjäder, en spruta, en cykelpump eller en kompressor. Tal, svar och lösningar är oförändrade.

Kör:  python -X utf8 tools/gasen-har-ett-karl-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402
from ersatt import ersatt   # noqa: E402

BYT = {
    '6.332': [('En instängd gas har volymen 2,40 liter och det absoluta trycket 150 kPa. Volymen minskar till 1,80 liter vid samma temperatur.',
               'En luftfjäder i en buss innehåller 2,40 liter luft med det absoluta trycket 150 kPa. När passagerarna kliver på minskar volymen till 1,80 liter vid samma temperatur.')],
    '6.333': [('En instängd gas har volymen 5,00 liter vid det absoluta trycket 80,0 kPa. Trycket ökar till 100 kPa vid samma temperatur. Vilken volym får gasen?',
               'På ett berg har en ballong volymen 5,00 liter och det absoluta trycket 80,0 kPa. Nere vid havet är trycket i ballongen 100 kPa. Temperaturen är densamma. Vilken volym får ballongen?')],
    '6.334': [('En instängd gas har volymen 1,50 liter vid 300 K. Den värms till 360 K vid konstant tryck. Vilken volym får gasen?',
               'I en cylinder med rörlig kolv finns 1,50 liter luft vid 300 K. Luften värms till 360 K vid konstant tryck. Vilken volym får luften?')],
    '6.336': [('En instängd gas har volymen 2,00 liter, det absoluta trycket 100 kPa och temperaturen 300 K.',
               'Heliumet i en cylinder med kolv har volymen 2,00 liter, det absoluta trycket 100 kPa och temperaturen 300 K.')],
    '6.344': [('En instängd gas pressas ihop utan att temperaturen ändras.', 'En kolv pressar ihop luften i en cylinder utan att temperaturen ändras.')],
    '6.345': [('En instängd gas pressas ihop utan att temperaturen ändras. Volymen minskar med 20,0 %.',
               'Du håller för hålet på en cykelpump och trycker in handtaget långsamt, så att luftens temperatur inte ändras. Luftens volym minskar med 20,0 %.')],
    '6.363': [('En instängd gas har volymen 2,0 liter vid det absoluta trycket 100 kPa. Trycket fördubblas till 200 kPa utan att temperaturen ändras. Vilken volym får gasen?',
               'En ballong har volymen 2,0 liter vid havsytan, där det absoluta trycket är 100 kPa. En dykare tar med ballongen ned till 10 m djup, där trycket är 200 kPa. Temperaturen ändras inte. Vilken volym får ballongen?')],
    '6.364': [('En instängd gas har volymen 1,5 liter vid 300 K. Temperaturen fördubblas till 600 K vid konstant tryck. Vilken volym får gasen?',
               'Kvävgasen i en cylinder med rörlig kolv har volymen 1,5 liter vid 300 K. Temperaturen fördubblas till 600 K vid konstant tryck. Vilken volym får kvävgasen?')],
    '6.216': [('En instängd gas har volymen 47,0 cm³ vid 100 °C. Gasen kyls till 22,0 °C medan trycket är oförändrat. Bestäm den nya volymen.',
               'En tillsluten glasspruta med lättrörlig kolv ligger i kokande vatten. Luften i sprutan har volymen 47,0 cm³ och temperaturen 100 °C. Sprutan får sedan svalna till 22,0 °C, medan trycket är oförändrat. Bestäm luftens nya volym.')],
    '6.174': [('En instängd gas har volymen 150 cm³ vid 0,0 °C', 'I en cylinder med kolv finns en gas med volymen 150 cm³ vid 0,0 °C')],
    '6.175': [('En instängd ideal gas har volymen 1,20 m³ vid det absoluta trycket 100 kPa och temperaturen 27,0 °C. Gasen komprimeras till 0,600 m³ och värms samtidigt till 227 °C. Hur stort blir gasens tryck?',
               'En kompressor suger in 1,20 m³ luft med det absoluta trycket 100 kPa och temperaturen 27,0 °C. Luften pressas ihop till 0,600 m³ och värms samtidigt till 227 °C. Räkna luften som en ideal gas. Hur stort blir gasens tryck?')],
    '6.178': [('En instängd gas har volymen 61,5 liter, temperaturen 18,0 °C och det absoluta trycket 2,45 atm. Gasen komprimeras till 38,1 liter och värms till 56,0 °C.',
               'Kvävgas i en stor cylinder har volymen 61,5 liter, temperaturen 18,0 °C och det absoluta trycket 2,45 atm. En kolv pressar ihop gasen till 38,1 liter, och temperaturen stiger till 56,0 °C.')],
    '6.179': [('En instängd gas har volymen 3,50 m³ vid 0,0 °C och 1,00 atm. Trycket höjs till 3,20 atm och temperaturen till 38,0 °C.',
               'En viss mängd biogas har volymen 3,50 m³ vid 0,0 °C och 1,00 atm. En pump höjer gasens tryck till 3,20 atm, och temperaturen stiger till 38,0 °C.')],
}

if __name__ == '__main__':
    k = Kortbyte('fy1')
    for uid, par in BYT.items():
        q = k.kopia(uid)
        ersatt(q, par)
        k.byt(q)
    k.spara('--skriv' in sys.argv)
