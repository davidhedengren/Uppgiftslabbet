# -*- coding: utf-8 -*-
"""Kvalitetslyftet fas 4 (2026-12-16): pedagogisk återkoppling i Ma3c (`uppgiftermato1.js`).

De sju flervalskort som Kunskapsgymmet visar och där inget alternativ hade någon kommentar
(granskning/2026-12-16/aterkoppling.md, 15 felaktiga alternativ). Alla gäller Ma3c, sex av dem även Ma3b.
Kommentarerna följer överlämningen agent/KVALITETSLYFT_ATERKOPPLING_UTAN_AI.md: utgå från det rimliga i
alternativet, säg var det brister och tillskriv inte eleven en viss tankegång. Det rätta alternativet får den
avgörande principen kort, eftersom Kunskapsgymmet visar den tillsammans med det valda felet.

Samma kontroller som Fy1-omgångarna (första skriptets `main`). Logg: agent/KVALITETSLYFT_FAS4_MA3C_2026-12-16.md.

    python tools/bygg-ma3c-aterkoppling-2026-12-16.py          # kontrollera
    python tools/bygg-ma3c-aterkoppling-2026-12-16.py --skriv  # skriv uppgiftermato1.js
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('forsta_omgangen', HERE / 'bygg-fy1-aterkoppling-2026-12-16.py')
forsta = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(forsta)

FIL = HERE.parent / 'uppgiftermato1.js'

KOMMENTARER = {
    # Skärmen visar |x − 20| = 0,3.
    '1.164': [
        ('Den kan vara 19,7 mm eller 20,3 mm.', None,
         r'Absolutbeloppet \(|x-20|\) är avståndet mellan \(x\) och 20 på tallinjen. Både 19,7 och 20,3 ligger '
         '0,3 från 20.'),
        ('Den måste vara 20,3 mm.', None,
         '20,3 mm ger visserligen 0,3, men absolutbeloppet tar bort tecknet. Även 19,7 mm ligger 0,3 mm från 20 mm '
         'och ger samma visning.'),
        ('Den kan vara vilket värde som helst mellan 19,7 mm och 20,3 mm.', None,
         'Det skulle gälla om skärmen visade högst 0,3. Den visar exakt 0,3, och då ligger diametern exakt 0,3 mm '
         'från 20 mm, åt ena eller andra hållet.'),
    ],
    # 80, 160, 320, 640 biljetter efter 1–4 timmar, 500 platser.
    '2.415b': [
        ('Efter fyra timmar, eftersom 640 biljetter är fler än antalet platser.', None,
         'Modellen ger 80, 160, 320 och 640 biljetter efter en, två, tre och fyra timmar. 640 är det första värdet '
         'som är större än 500, och fler biljetter än platser kan inte säljas.'),
        ('Efter två timmar, eftersom antalet då har fördubblats.', None,
         'Att antalet fördubblas är precis vad modellen säger, och 160 biljetter ryms gott i salongen. Ett antal blir '
         'omöjligt först när det är större än antalet platser.'),
        ('Efter tre timmar, eftersom 320 biljetter är fler än hälften av platserna.', None,
         'Att mer än hälften av platserna är sålda är fullt möjligt. Modellen ger ett omöjligt antal först när den '
         'ger fler biljetter än de 500 platserna.'),
    ],
    # T(t) = 80 · 0,95^t, rummet 20 °C.
    '2.770': [
        ('Modellen ger till slut en temperatur under rumstemperaturen.', None,
         r'När \(t\) blir stort närmar sig \(0{,}95^t\) noll, så modellen ger temperaturer nära 0 °C. Teet kan inte '
         'bli kallare än rummet, 20 °C.'),
        ('Modellen ger samma temperatur varje minut.', None,
         r'Faktorn 0,95 gör att temperaturen i modellen minskar med 5 % varje minut, så \(T(t)\) ändras hela tiden. '
         'Problemet gäller vad modellen ger efter lång tid.'),
        ('Teet når 0 °C redan efter 20 minuter enligt modellen.', None,
         r'Efter 20 minuter ger modellen \(80\cdot0{,}95^{20}\approx29\) °C. En exponentiellt avtagande modell blir '
         'aldrig exakt noll, men den närmar sig noll.'),
    ],
    # P(t) = 420 − 15(t − 5)², t timmar efter klockan 07.00, 1 ≤ t ≤ 9.
    '3.912': [
        ('Klockan 12.00.', None,
         r'Termen \(15(t-5)^2\) är noll när \(t=5\), och då är effekten störst, 420 W. Fem timmar efter 07.00 är '
         'klockan 12.00.'),
        ('Klockan 05.00.', None,
         r'Effekten är störst när \(t=5\), men \(t\) räknas i timmar efter klockan 07.00. \(t=5\) betyder fem '
         'timmar efter 07.00, inte klockan 5.'),
        ('Klockan 07.00.', None,
         r'Klockan 07.00 motsvarar \(t=0\), som inte ens ingår i intervallet \(1\le t\le9\). Effekten är störst '
         r'när det som dras bort, \(15(t-5)^2\), är noll.'),
        ('Klockan 16.00.', None,
         r'Klockan 16.00 är \(t=9\), intervallets slut. Där är \((t-5)^2=16\) och effekten \(420-240=180\) W, '
         'långt under det största värdet.'),
    ],
    # ∫₀² P(t) dt med P i kW och t i timmar.
    '3.1027': [
        ('Den energi som laddstolpen levererar under de två första timmarna.', None,
         'Integralen av effekten över tiden blir effekt gånger tid, med enheten kWh. Den mäter energin som '
         r'levereras från \(t=0\) till \(t=2\).'),
        ('Effekten precis efter två timmar.', None,
         r'Effekten vid \(t=2\) är \(P(2)\), ett enda funktionsvärde. Integralen summerar effekten över hela '
         'tiden från 0 till 2 timmar.'),
        ('Laddstolpens medeleffekt under de två första timmarna.', None,
         'Medeleffekten får man först när integralen delas med tiden, 2 h. Integralen själv har enheten kWh och '
         'är alltså en energi.'),
    ],
    # 18 liter, 3 liter per minut från klockan 10.
    '3.1115': [
        ('Klockan 10.06.', None,
         r'Mängden är \(18-3t\) liter och blir noll efter \(18/3=6\) minuter. Efter klockan 10.06 finns inget vatten '
         'kvar som kan rinna ut.'),
        ('Klockan 10.08.', None,
         'Klockan 10.08 ger modellen −6 liter, och en negativ vattenmängd är omöjlig. Modellen slutar alltså gälla '
         'tidigare, när dunken är tom.'),
        ('Klockan 10.18.', None,
         '18 är antalet liter, inte antalet minuter. När 3 liter rinner ut varje minut räcker 18 liter bara en '
         'tredjedel så länge.'),
    ],
    # 180 °C, ökar 2 °C per minut när mätningen slutar. Vera: 200 °C tio minuter senare.
    '3.1026': [
        ('Att temperaturen fortsätter att öka med 2 °C per minut.', None,
         r'Vera räknar \(180+2\cdot10=200\) °C. Det förutsätter att ökningstakten 2 °C per minut gäller även de tio '
         'minuterna efter mätningen, och det vet man inte.'),
        ('Att temperaturen har varit konstant under mätningen.', None,
         'Temperaturen steg med 2 °C per minut när mätningen avslutades, så den var inte konstant. Veras prognos '
         'gäller dessutom tiden efter mätningen.'),
        ('Att temperaturen ökar med 2 % varje minut.', None,
         r'En ökning med 2 % per minut vore exponentiell och skulle ge \(180\cdot1{,}02^{10}\approx219\) °C. Vera '
         'lägger i stället till samma antal grader varje minut.'),
    ],
}

if __name__ == '__main__':
    forsta.main(KOMMENTARER, FIL)
