# -*- coding: utf-8 -*-
"""Kvalitetslyftet fas 4 (2026-12-16): pedagogisk återkoppling i Ma1 (`uppgifterma1.js`).

De nio flervalskort som Kunskapsgymmet visar och där inget alternativ hade någon kommentar
(granskning/2026-12-16/aterkoppling.md, 26 felaktiga alternativ). Varje felaktigt alternativ får en kommentar
som utgår från tankefelet bakom just det svaret. Det rätta alternativet får en kort förklaring, eftersom
Kunskapsgymmet alltid visar den efter svaret. Rättning, text och id:n är oförändrade.

Samma kontroller som Fy1-omgångarna (första skriptets `main`). Logg: agent/KVALITETSLYFT_FAS4_MA1_2026-12-16.md.

    python tools/bygg-ma1-aterkoppling-2026-12-16.py          # kontrollera
    python tools/bygg-ma1-aterkoppling-2026-12-16.py --skriv  # skriv uppgifterma1.js
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('forsta_omgangen', HERE / 'bygg-fy1-aterkoppling-2026-12-16.py')
forsta = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(forsta)

FIL = HERE.parent / 'uppgifterma1.js'

KOMMENTARER = {
    # Vandringsleden: 8,4 km efter 20 min och 6,0 km efter 50 min, t räknas från den andra avläsningen.
    '2.653': [
        ('s = 6,0 − 0,08t', None,
         'Sträckan minskar med 2,4 km på 30 minuter, alltså 0,08 km per minut. När t = 0 är vandraren vid den andra '
         'avläsningen och har 6,0 km kvar.'),
        ('s = 8,4 − 0,08t', None,
         'Lutningen stämmer, men 8,4 km är sträckan vid den första avläsningen. Här räknas t från den andra '
         'avläsningen, så när t = 0 är det 6,0 km kvar.'),
        ('s = 6,0 + 0,08t', None,
         'Sträckan som är kvar blir kortare ju längre vandraren går. Då ska lutningen vara negativ, inte positiv.'),
        ('s = 6,0 − 0,8t', None,
         'Här har decimalen hamnat fel. 2,4 km på 30 minuter blir 2,4/30 = 0,08 km per minut. Med 0,8 km per minut '
         'skulle hela sträckan vara gången på under 8 minuter.'),
    ],
    # Vågen avrundar till tiondels kg, mittvärdet avrundas uppåt. Visningen 2,4 kg.
    '2.656': [
        ('2,35 ≤ m < 2,45', None,
         'Exakt 2,35 kg avrundas uppåt till 2,4 och ska vara med. Exakt 2,45 kg avrundas uppåt till 2,5 och ska inte '
         'vara med.'),
        ('2,35 < m ≤ 2,45', None,
         'Gränserna har bytt plats. Pröva ändpunkterna: 2,35 kg avrundas uppåt till 2,4 och hör hit, medan 2,45 kg '
         'avrundas uppåt till 2,5 och hör till nästa visning.'),
        ('2,35 ≤ m ≤ 2,45', None,
         'En massa kan bara visas på ett sätt. Exakt 2,45 kg avrundas uppåt och visas som 2,5 kg, så den gränsen ska '
         'inte vara med.'),
        ('2,30 ≤ m < 2,50', None,
         'Det här är avståndet mellan grannvisningarna, inte de massor som visas som 2,4. Till exempel visas 2,32 kg '
         'som 2,3 kg. Gränserna ligger mitt emellan visningarna.'),
    ],
    # Sidan är ett helt antal mm från 10 till 120 mm. Vilken area kan förekomma?
    '2.657': [
        ('12,25 cm²', None,
         '12,25 cm² är 1 225 mm², och det är 35², så sidan är 35 mm. Det är ett helt antal millimeter mellan 10 och '
         '120 mm.'),
        ('0,81 cm²', None,
         '0,81 cm² är 81 mm², vilket kräver sidan 9 mm. Det är ett heltal, men maskinen kan inte ställas in på mindre '
         'än 10 mm.'),
        ('146,41 cm²', None,
         '146,41 cm² är 14 641 mm², som ger sidan 121 mm. Remsan är bara 12 cm = 120 mm bred, så kvadraten får inte '
         'plats.'),
        ('10,00 cm²', None,
         'Ett runt tal är inte samma sak som en tillåten area. 10,00 cm² är 1 000 mm², och sidan blir då √1 000 mm, '
         'ungefär 31,6 mm. Det är inget helt antal millimeter.'),
    ],
    # Odlingslandet: omkretsen 18 m, den andra sidan 9 − x ≥ 2 och x ≥ 9 − x.
    '2.659': [
        ('4,5 ≤ x ≤ 7', None,
         'Den andra sidan är 9 − x. Villkoret 9 − x ≥ 2 ger x ≤ 7, och x ≥ 9 − x ger x ≥ 4,5. Båda gränserna är '
         'tillåtna eftersom det står ”minst”.'),
        ('4,5 ≤ x ≤ 9', None,
         'Med x = 9 blir den andra sidan 9 − 9 = 0 m. Den andra sidan ska vara minst 2 m, och det ger den övre '
         'gränsen 9 − x ≥ 2.'),
        ('2 ≤ x ≤ 7', None,
         'Kravet på minst 2 m gäller den andra sidan, inte x. Dessutom ska x vara minst lika lång som den andra '
         'sidan, och det ger en högre undre gräns än 2.'),
        ('4,5 < x < 7', None,
         'Gränserna är rätt, men ”minst 2 m” och ”minst lika lång” betyder att likhet är tillåten. Både x = 4,5 och '
         'x = 7 ska därför vara med.'),
    ],
    # Frakt: Al 40/90 kr, Bok 34/85 kr, Ek 30/80 kr för 2 kg och 5 kg.
    '0.1391': [
        ('Bok', None,
         'Proportionellt betyder samma pris per kilogram. Bok tar 34/2 = 17 kr/kg och 85/5 = 17 kr/kg, alltså samma '
         'kilopris för båda vikterna.'),
        ('Ek', None,
         'Priset ökar med 50 kr från 2 kg till 5 kg, men det räcker inte. Kilopriset är 30/2 = 15 kr/kg och '
         '80/5 = 16 kr/kg, och vid proportionalitet ska kvoten vara densamma.'),
        ('Al', None,
         'Al ökar också priset med 50 kr, men proportionalitet handlar om kvoten, inte skillnaden. 40/2 = 20 kr/kg '
         'och 90/5 = 18 kr/kg är olika kilopriser.'),
    ],
    # Provbitarna: A 4 g/2 cm³, B 8/4, C 12/8, D 16/8.
    '0.1398': [
        ('Provbit C', None,
         'A, B och D har alla volymen 0,5 cm³ per gram. C har 8/12 cm³ per gram, ungefär 0,67, och följer inte '
         'samma samband.'),
        ('Provbit B', None,
         'B har dubbla massan och dubbla volymen jämfört med A, så B följer sambandet. Räkna kvoten volym/massa för '
         'varje rad: 4/8 = 0,5, samma som för A.'),
        ('Provbit D', None,
         'D har samma volym som C, och det kan se ut som att D avviker. Men kvoten 8/16 = 0,5 cm³ per gram är '
         'densamma som för A och B. Det är C som inte passar.'),
        ('Provbit A', None,
         'A har volymen 2/4 = 0,5 cm³ per gram, samma kvot som B och D. Den provbit som avviker har en annan kvot.'),
    ],
    # Lediga platser: 160, 80, 40 vid t = 0, 2, 4 h.
    '2.647': [
        (r'\(L=160\cdot(1/2)^{t/2}\)', None,
         'Antalet lediga platser halveras på varje tvåtimmarsperiod. Efter t timmar har det gått t/2 perioder, och '
         'vid t = 0 är det 160 platser.'),
        (r'\(L=80\cdot(1/2)^{t/2}\)', None,
         'Halveringen var annan timme stämmer, men startvärdet är fel. Sätt in t = 0: modellen ger 80, medan tabellen '
         'visar 160 lediga platser när bokningen öppnar.'),
        (r'\(L=160-40t\)', None,
         'En linjär modell minskar lika mycket varje timme. Den passar de två första avläsningarna, men vid t = 4 ger '
         'den 0 platser i stället för 40. Här är det kvoten som är konstant, inte skillnaden.'),
        (r'\(L=160\cdot(1/2)^t\)', None,
         'Här halveras antalet varje timme. Då skulle det vara 40 platser kvar redan vid t = 2, men tabellen visar 80. '
         'Halveringen sker på två timmar.'),
    ],
    # Ritningen: 18 mm på beslaget, 54 mm på ritningen.
    '7.798': [
        ('3:1', None,
         'Skalan är längden på ritningen mot den verkliga längden: 54:18. Dela båda talen med 18, så blir skalan 3:1, '
         'en förstoring.'),
        ('2:1', None,
         'Skillnaden 54 − 18 = 36 mm är dubbelt så lång som 18 mm, men skalan bygger på kvoten mellan längderna, inte '
         'skillnaden. Hur många gånger större är 54 mm än 18 mm?'),
        ('1:2', None,
         'Skalan 1:2 betyder att ritningen är hälften så stor som verkligheten. Här är beslaget förstorat, så det '
         'första talet i skalan ska vara störst.'),
        ('1:3', None,
         'Talen har bytt plats. 1:3 betyder att ritningen är förminskad tre gånger, men 54 mm på ritningen är längre '
         'än 18 mm på beslaget. Skriv längden på ritningen först.'),
    ],
    # Scenen 12 m = 1 200 cm, högst 16 cm på bladet.
    '7.799': [
        ('1:80', None,
         'I skala 1:80 blir scenen 1 200/80 = 15 cm bred, och det får plats på 16 cm. Det är den största ritningen '
         'bland de skalor som får plats.'),
        ('1:200', None,
         'I skala 1:200 blir scenen 1 200/200 = 6 cm bred. Den får plats, men ritningen blir onödigt liten. En annan '
         'skala ger en större ritning som ändå får plats.'),
        ('1:50', None,
         'Skala 1:50 ger den största ritningen, men scenen blir då 1 200/50 = 24 cm bred. Det är mer än de 16 cm som '
         'finns på bladet.'),
        ('1:100', None,
         'I skala 1:100 blir scenen 12 cm bred och får plats. Men en skala med mindre tal efter kolonet ger en större '
         'ritning, och den får också plats på 16 cm.'),
    ],
}

if __name__ == '__main__':
    forsta.main(KOMMENTARER, FIL)
