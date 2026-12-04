"""Fy1 kapitel 8: nya varierade kort i ström och laddning (2026-12-04, omgång 12).

Användaren 2026-12-04: ”fortsätt”. strom hade 22 kort på nivå 1 och 24 på nivå 2, laddning 25 och 26. Konstanter
(elementarladdningen, elektronens massa, Avogadros tal) står inte i frågorna (beslut 2026-10-25); svaren har två
värdesiffror så att 1,60·10⁻¹⁹ och 1,602·10⁻¹⁹ C ger samma svar. Hjälpfunktionerna kommer från
bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_STROM_LADDNING_2026-12-04.md.
python tools/bygg-fy1-strom-laddning-2026-12-04.py [--skriv]"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
facit, A = NV.facit, NV.A
E = 1.602e-19
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']
SL = ('Ström och laddning i kretsar', 'strom__strom_och_laddning_i_kretsar')
LE = ('Laddning och elementarladdning', 'laddning__laddning_och_antal_elektroner')
LI = ('Ledare, influens och laddningsutjämning', 'laddning__elektrisk_laddning_och_influens')
STR = 'Ström: \\(I=\\dfrac{Q}{t}\\)'
ELM = 'Laddning och antal elementarladdningar: \\(Q=ne\\)'
UTJ = 'Lika metallkulor delar lika: \\(Q=\\dfrac{Q_1+Q_2}{2}\\)'


def kort(*a, **k):
    NV.kort(*a, **k)
    NV.NY[-1]['kap'] = 8


# ======================== Ström ========================
kort('8.820', 'strom', *SL, 'mobilladdarens laddning', 1,
     '<p>En mobilladdare ger strömmen 1,5 A under 2,0 timmar. Hur stor laddning har passerat genom sladden?</p>',
     facit([(STR + ', lös ut \\(Q\\)', '$$Q=1{,}5\\cdot7\\,200=10\\,800\\ \\mathrm C')], '10 800 C.'),
     '<p>Tiden ska vara i sekunder.</p>', P, svar=(10800, 'C', 2))
kort('8.821', 'strom', *SL, 'ström genom en lampa', 1,
     '<p>Genom en lampa passerar laddningen 36 C på 2,0 minuter. Hur stor är strömmen?</p>',
     facit([(STR, '$$I=\\frac{36}{120}=0{,}30\\ \\mathrm A')], '0,30 A.'),
     '<p>2,0 minuter är 120 s.</p>', P, svar=(0.30, 'A', 2))
kort('8.822', 'strom', *SL, 'tid för en laddning genom en motor', 1,
     '<p>En leksaksmotor drar strömmen 0,60 A. Hur lång tid tar det för laddningen 90 C att passera genom motorn?</p>',
     facit([(STR + ', lös ut \\(t\\)', '$$t=\\frac{90}{0{,}60}=150\\ \\mathrm s')], '150 s.'),
     '<p>Lös ut tiden.</p>', P, svar=(150, 's', 2))
kort('8.823', 'strom', *SL, 'laddning ur en strömmätare', 1,
     '<p>En amperemeter i en krets visar 250 mA. Hur stor laddning passerar genom mätaren på en minut?</p>',
     facit([(STR + ', lös ut \\(Q\\)', '$$Q=0{,}250\\cdot60=15\\ \\mathrm C')], '15 C.'),
     '<p>Gör om mA till A och minuter till sekunder.</p>', P, svar=(15, 'C', 2))
kort('8.824', 'strom', *SL, 'vad en amperemeter mäter', 1,
     '<p>Vad mäter en amperemeter?</p>',
     facit([(STR, 'En amperemeter mäter strömmen, alltså hur stor laddning som passerar per sekund.')], 'Hur stor laddning som passerar per sekund.'),
     '<p>Vad är enheten ampere?</p>', B,
     alt=[A('Hur mycket energi laddningen får per coulomb', False, 'Det är spänning, som mäts med en voltmeter.'),
          A('Hur stor laddning som passerar per sekund', True, 'Rätt. 1 A = 1 C/s.'),
          A('Hur mycket laddning som finns i batteriet', False, 'Det är batteriets kapacitet, till exempel i mAh.'),
          A('Hur svårt det är för strömmen att gå genom en komponent', False, 'Det är resistans, som mäts med en ohmmeter.')])
kort('8.825', 'strom', *SL, 'elektroner per sekund vid 1 A', 1,
     '<p>Hur många elektroner passerar varje sekund genom en tråd där strömmen är 1,0 A?</p>',
     facit([('Laddningen på en sekund: \\(Q=It\\)', '$$Q=1{,}0\\cdot1{,}0=1{,}0\\ \\mathrm C'), (ELM + ', lös ut \\(n\\)', '$$n=\\frac{1{,}0}{1{,}602\\cdot10^{-19}}\\approx6{,}2\\cdot10^{18}')],
           '\\(6{,}2\\cdot10^{18}\\) elektroner.'),
     '<p>Slå upp elementarladdningen.</p>', P, svar=(1 / E, 'elektroner', 2))
kort('8.826', 'strom', *SL, 'ström i en förgrening', 1,
     '<p>In i en förgrening går strömmen 2,4 A. Den delar sig i två grenar. I den ena grenen är strömmen 0,90 A. Hur stor är strömmen i den andra?</p>',
     facit([('Laddningen bevaras i en förgrening: \\(I=I_1+I_2\\)', '$$I_2=2{,}4-0{,}90=1{,}5\\ \\mathrm A')], '1,5 A.'),
     '<p>Lika mycket ström måste gå ut ur förgreningen som in.</p>', P, svar=(1.5, 'A', 2))
kort('8.827', 'strom', *SL, 'batteriets kapacitet i coulomb', 1,
     '<p>Ett batteri är märkt 2 400 mAh. Hur stor laddning kan batteriet ge, i coulomb?</p>',
     facit([('Kapaciteten är ström gånger tid: \\(Q=It\\)', '$$Q=2{,}4\\ \\mathrm A\\cdot3\\,600\\ \\mathrm s=8\\,640\\ \\mathrm C')], '8 640 C.'),
     '<p>2 400 mAh är 2,4 A under en timme.</p>', P, svar=(8640, 'C', 2))
kort('8.828', 'strom', *SL, 'hur länge ett batteri räcker', 2,
     '<p>Ett batteri med kapaciteten 3 000 mAh driver en lampa som drar strömmen 0,25 A. Hur många timmar räcker batteriet?</p>',
     facit([(STR + ', lös ut \\(t\\)', '$$t=\\frac{3{,}0\\ \\mathrm{Ah}}{0{,}25\\ \\mathrm A}=12\\ \\mathrm h')], '12 h.'),
     '<p>Räkna med kapaciteten i Ah.</p>', P, svar=(12, 'h', 2))
kort('8.829', 'strom', *SL, 'elektroner genom en glödlampa', 2,
     '<p>Strömmen genom en glödlampa är 0,40 A. Hur många elektroner passerar genom lampan på 5,0 s?</p>',
     facit([(STR + ', lös ut \\(Q\\)', '$$Q=0{,}40\\cdot5{,}0=2{,}0\\ \\mathrm C'), (ELM + ', lös ut \\(n\\)', '$$n=\\frac{2{,}0}{1{,}602\\cdot10^{-19}}\\approx1{,}2\\cdot10^{19}')],
           '\\(1{,}2\\cdot10^{19}\\) elektroner.'),
     '<p>Räkna först ut laddningen.</p>', P, svar=(2 / E, 'elektroner', 2))
kort('8.830', 'strom', *SL, 'strömmen i en blixt', 2,
     '<p>Ett blixtnedslag för över laddningen 15 C på 0,50 ms. Hur stor är strömmen i medel?</p>',
     facit([(STR, '$$I=\\frac{15}{0{,}00050}=30\\,000\\ \\mathrm A')], '30 000 A.'),
     '<p>0,50 ms är 0,00050 s.</p>', P, svar=(30000, 'A', 2))
kort('8.831', 'strom', *SL, 'laddning av en elbil', 2,
     '<p>En elbil laddas med strömmen 32 A i 6,0 timmar. Hur stor laddning har passerat genom laddkabeln, i kC?</p>',
     facit([(STR + ', lös ut \\(Q\\)', '$$Q=32\\cdot6{,}0\\cdot3\\,600=691\\,200\\ \\mathrm C\\approx691\\ \\mathrm{kC}')], '691 kC.'),
     '<p>Gör om timmar till sekunder.</p>', P, svar=(691.2, 'kC', 2))
kort('8.832', 'strom', *SL, 'tid för att ladda ett batteri', 2,
     '<p>Ett batteri med kapaciteten 4 500 mAh laddas med strömmen 1,5 A. Hur lång tid tar det att ladda det helt, om det är tomt från början?</p>',
     facit([(STR + ', lös ut \\(t\\)', '$$t=\\frac{4{,}5\\ \\mathrm{Ah}}{1{,}5\\ \\mathrm A}=3{,}0\\ \\mathrm h')], '3,0 h.'),
     '<p>4 500 mAh är 4,5 Ah.</p>', P, svar=(3.0, 'h', 2))
kort('8.833', 'strom', *SL, 'ström som ökar jämnt', 3,
     '<p>Strömmen genom en ledning ökar jämnt från 0 till 2,0 A på 4,0 s. Hur stor laddning passerar under de 4,0 sekunderna?</p>',
     facit([('Laddningen är arean under \\(I\\)–\\(t\\)-grafen', 'Grafen är en triangel med basen 4,0 s och höjden 2,0 A.'),
            ('Triangelns area: \\(Q=\\dfrac{It}{2}\\)', '$$Q=\\frac{2{,}0\\cdot4{,}0}{2}=4{,}0\\ \\mathrm C')], '4,0 C.'),
     '<p>Rita strömmen som funktion av tiden.</p>', PL, svar=(4.0, 'C', 2))
kort('8.834', 'strom', *SL, 'pacemakerns batteri', 3,
     '<p>En pacemaker drar i medel strömmen 8,0 µA. Batteriet har kapaciteten 1,0 Ah. Hur många år räcker batteriet?</p>',
     facit([(STR + ', lös ut \\(t\\)', '$$t=\\frac{1{,}0}{8{,}0\\cdot10^{-6}}=125\\,000\\ \\mathrm h'), ('Gör om till år', '$$\\frac{125\\,000}{24\\cdot365}\\approx14\\ \\text{år}')], 'Ungefär 14 år.'),
     '<p>Räkna först ut tiden i timmar.</p>', PL, svar=(125000 / (24 * 365), 'år', 2))
kort('8.835', 'strom', *SL, 'ström ur antal elektroner', 3,
     '<p>Genom en tråd passerar \\(5{,}0\\cdot10^{18}\\) elektroner på 2,0 s. Hur stor är strömmen?</p>',
     facit([(ELM, '$$Q=5{,}0\\cdot10^{18}\\cdot1{,}602\\cdot10^{-19}\\approx0{,}80\\ \\mathrm C'), (STR, '$$I=\\frac{0{,}80}{2{,}0}=0{,}40\\ \\mathrm A')], '0,40 A.'),
     '<p>Räkna först ut den totala laddningen.</p>', PL, svar=(5e18 * E / 2, 'A', 2))

# ======================== Laddning ========================
kort('8.840', 'laddning', *LE, 'ballong som gnids mot håret', 1,
     '<p>En ballong gnids mot håret och får laddningen −24 nC. Hur många extra elektroner har ballongen fått?</p>',
     facit([(ELM + ', lös ut \\(n\\)', '$$n=\\frac{24\\cdot10^{-9}}{1{,}602\\cdot10^{-19}}\\approx1{,}5\\cdot10^{11}')], '\\(1{,}5\\cdot10^{11}\\) elektroner.'),
     '<p>Slå upp elementarladdningen.</p>', P, svar=(24e-9 / E, 'elektroner', 2))
kort('8.841', 'laddning', *LE, 'glasstav som förlorar elektroner', 1,
     '<p>En glasstav har efter gnidning laddningen +3,2 nC. Hur många elektroner har staven förlorat?</p>',
     facit([('Positiv laddning betyder att elektroner har lämnat staven', 'Antalet beräknas ur laddningens storlek.'),
            (ELM + ', lös ut \\(n\\)', '$$n=\\frac{3{,}2\\cdot10^{-9}}{1{,}602\\cdot10^{-19}}\\approx2{,}0\\cdot10^{10}')], '\\(2{,}0\\cdot10^{10}\\) elektroner.'),
     '<p>Vad betyder det att staven är positivt laddad?</p>', P, svar=(3.2e-9 / E, 'elektroner', 2))
kort('8.842', 'laddning', *LE, 'laddningar med samma tecken', 1,
     '<p>Två små kulor har laddningar med samma tecken. Hur påverkar de varandra?</p>',
     facit([('Laddningar med samma tecken stöter bort varandra', 'Det gäller både två positiva och två negativa laddningar.')], 'De stöter bort varandra.'),
     '<p>Lika laddningar …</p>', B,
     alt=[A('De dras mot varandra', False, 'Det gäller laddningar med olika tecken.'),
          A('De stöter bort varandra', True, 'Rätt.'),
          A('De påverkar inte varandra', False, 'Laddade föremål påverkar alltid varandra med elektriska krafter.'),
          A('Det beror på om laddningarna är positiva eller negativa', False, 'Både två positiva och två negativa stöter bort varandra.')])
kort('8.843', 'laddning', *LE, 'ballong som gnids mot en tröja', 1,
     '<p>När en ballong gnids mot en ylletröja blir ballongen negativt laddad. Vad har hänt?</p>',
     facit([('Elektroner flyttas vid gnidning', 'Elektroner har gått från tröjan till ballongen. Ballongen får ett överskott och tröjan ett underskott av elektroner.')],
           'Elektroner har flyttats från tröjan till ballongen.'),
     '<p>Vilka laddningar kan flytta sig mellan materialen?</p>', B,
     alt=[A('Protoner har flyttats från ballongen till tröjan', False, 'Protonerna sitter fast i atomkärnorna.'),
          A('Elektroner har flyttats från tröjan till ballongen', True, 'Rätt.'),
          A('Ny negativ laddning har bildats i ballongen', False, 'Laddning bildas inte. Den flyttas.'),
          A('Elektroner har flyttats från ballongen till tröjan', False, 'Då skulle ballongen bli positiv.')])
kort('8.844', 'laddning', *LE, 'laddningen hos många elektroner', 1,
     '<p>Hur stor laddning har \\(5{,}0\\cdot10^{12}\\) elektroner? Svara i µC.</p>'.replace(' Svara i µC.', ''),
     facit([(ELM, '$$Q=-5{,}0\\cdot10^{12}\\cdot1{,}602\\cdot10^{-19}\\approx-8{,}0\\cdot10^{-7}\\ \\mathrm C=-0{,}80\\ \\mathrm{\\mu C}')], '−0,80 µC.'),
     '<p>Elektroner är negativa.</p>', P, svar=(-5e12 * E * 1e6, 'µC', 2), kg='Svara i µC.')
kort('8.845', 'laddning', *LI, 'influens i en metallburk', 1,
     '<p>En positivt laddad stav hålls nära en oladdad metallburk utan att röra den. Vilken sida av burken blir negativt laddad?</p>',
     facit([('Influens: fria elektroner i metallen dras mot den positiva staven', 'Sidan närmast staven får ett överskott av elektroner och blir negativ. Den bortre sidan blir positiv.')],
           'Sidan närmast staven.'),
     '<p>Vart flyttar sig elektronerna i metallen?</p>', B,
     alt=[A('Sidan närmast staven', True, 'Rätt.'),
          A('Sidan längst från staven', False, 'Elektronerna dras mot den positiva staven, inte bort från den.'),
          A('Ingen sida, burken är oladdad', False, 'Burken är oladdad totalt, men laddningarna fördelas om.'),
          A('Hela burken blir negativ', False, 'Inga elektroner tillförs, så burken som helhet är fortfarande oladdad.')])
kort('8.846', 'laddning', *LI, 'två kulor som nuddar varandra', 1,
     '<p>Två likadana metallkulor har laddningarna +6,0 nC och −2,0 nC. De får nudda varandra och förs sedan isär. Vilken laddning har varje kula efteråt?</p>',
     facit([(UTJ, '$$Q=\\frac{6{,}0+(-2{,}0)}{2}=2{,}0\\ \\mathrm{nC}')], '+2,0 nC.'),
     '<p>Den totala laddningen delas lika.</p>', P, svar=(2.0, 'nC', 2))
kort('8.847', 'laddning', *LI, 'laddad ballong på en vägg', 1,
     '<p>En negativt laddad ballong fastnar på en oladdad vägg. Varför?</p>',
     facit([('Influens i väggen', 'Ballongen stöter bort elektronerna i väggens ytskikt en liten bit. Ytan närmast ballongen blir svagt positiv, och den dras till ballongen mer än den negativa delen längre bort.')],
           'Ballongen gör väggens yta närmast sig positivt laddad.'),
     '<p>Vad gör ballongens laddning med laddningarna i väggen?</p>', B,
     alt=[A('Väggen är alltid positivt laddad', False, 'Väggen är oladdad totalt.'),
          A('Ballongen gör väggens yta närmast sig positivt laddad', True, 'Rätt. Det kallas influens.'),
          A('Ballongen är klibbig efter gnidningen', False, 'Det är elektriska krafter som håller fast ballongen.'),
          A('Jordens dragningskraft trycker ballongen mot väggen', False, 'Tyngdkraften är riktad nedåt, inte mot väggen.')])
kort('8.848', 'laddning', *LI, 'tre kulor som nuddar efter varandra', 2,
     '<p>Tre likadana metallkulor har laddningarna A: +9,0 nC, B: 0 och C: −3,0 nC. Först nuddar A och B varandra. Sedan nuddar B och C varandra. Vilken laddning har B till slut?</p>',
     facit([('A och B delar lika', '$$Q_B=\\frac{9{,}0+0}{2}=4{,}5\\ \\mathrm{nC}'), ('B och C delar lika', '$$Q_B=\\frac{4{,}5+(-3{,}0)}{2}=0{,}75\\ \\mathrm{nC}')], '+0,75 nC.'),
     '<p>Ta en kontakt i taget.</p>', P, svar=(0.75, 'nC', 2))
kort('8.849', 'laddning', *LE, 'elektroner som tas bort', 2,
     '<p>Hur många elektroner måste tas bort från en metallkula för att den ska få laddningen +1,0 µC?</p>',
     facit([(ELM + ', lös ut \\(n\\)', '$$n=\\frac{1{,}0\\cdot10^{-6}}{1{,}602\\cdot10^{-19}}\\approx6{,}2\\cdot10^{12}')], '\\(6{,}2\\cdot10^{12}\\) elektroner.'),
     '<p>1 µC är \\(10^{-6}\\) C.</p>', P, svar=(1e-6 / E, 'elektroner', 2))
kort('8.850', 'laddning', *LE, 'ny laddning när elektroner tillförs', 2,
     '<p>En kula har laddningen −5,0 nC. Den tar emot ytterligare \\(1{,}0\\cdot10^{10}\\) elektroner. Vilken laddning har kulan sedan?</p>',
     facit([(ELM + ' för de nya elektronerna', '$$\\Delta Q=-1{,}0\\cdot10^{10}\\cdot1{,}602\\cdot10^{-19}\\approx-1{,}6\\ \\mathrm{nC}'), ('Ny laddning', '$$Q=-5{,}0-1{,}6=-6{,}6\\ \\mathrm{nC}')],
           '−6,6 nC.'),
     '<p>Elektronerna gör kulan mer negativ.</p>', P, svar=(-5.0 - 1e10 * E * 1e9, 'nC', 2))
kort('8.851', 'laddning', *LI, 'kula som jordas', 2,
     '<p>En negativt laddad metallkula förbinds med jorden genom en ledning. Vad händer?</p>',
     facit([('Jorden kan ta emot och ge elektroner', 'Överskottet av elektroner leds bort till jorden, och kulan blir oladdad.')], 'Elektroner leds till jorden och kulan blir oladdad.'),
     '<p>Kulan har för många elektroner. Vart kan de ta vägen?</p>', B,
     alt=[A('Protoner leds från jorden till kulan', False, 'Protoner rör sig inte genom ledningar.'),
          A('Elektroner leds till jorden och kulan blir oladdad', True, 'Rätt.'),
          A('Kulan blir positivt laddad', False, 'Bara överskottet leds bort, så kulan blir neutral.'),
          A('Ingenting, eftersom jorden är oladdad', False, 'Jorden kan ta emot elektroner även om den är oladdad.')])
kort('8.852', 'laddning', *LI, 'okänd laddning före kontakt', 2,
     '<p>Två likadana metallkulor nuddar varandra. Före kontakten har kula A laddningen +12 nC. Efteråt har båda kulorna laddningen +2,0 nC. Vilken laddning hade kula B från början?</p>',
     facit([('Den totala laddningen bevaras', '$$12+Q_B=2\\cdot2{,}0'), ('Lös ut \\(Q_B\\)', '$$Q_B=4{,}0-12=-8{,}0\\ \\mathrm{nC}')], '−8,0 nC.'),
     '<p>Den totala laddningen är densamma före och efter.</p>', PL, svar=(-8.0, 'nC', 2))
kort('8.853', 'laddning', *LE, 'laddningen hos en mol elektroner', 3,
     '<p>Hur stort är beloppet av laddningen hos en mol elektroner?</p>',
     facit([('Antalet elektroner i en mol', 'En mol innehåller \\(6{,}022\\cdot10^{23}\\) elektroner.'),
            (ELM, '$$Q=6{,}022\\cdot10^{23}\\cdot1{,}602\\cdot10^{-19}\\approx9{,}6\\cdot10^{4}\\ \\mathrm C')], '\\(9{,}6\\cdot10^{4}\\) C.'),
     '<p>Slå upp Avogadros tal och elementarladdningen.</p>', PL, svar=(6.022e23 * E, 'C', 2))
kort('8.854', 'laddning', *LE, 'massan hos elektronerna i en coulomb', 3,
     '<p>En kula får laddningen −1,0 C genom att ta emot elektroner. Hur stor massa har elektronerna som har tillförts?</p>',
     facit([(ELM + ', lös ut \\(n\\)', '$$n=\\frac{1{,}0}{1{,}602\\cdot10^{-19}}\\approx6{,}24\\cdot10^{18}'),
            ('Massan', '$$m=6{,}24\\cdot10^{18}\\cdot9{,}109\\cdot10^{-31}\\approx5{,}7\\cdot10^{-12}\\ \\mathrm{kg}')], '\\(5{,}7\\cdot10^{-12}\\) kg.'),
     '<p>Räkna först ut antalet elektroner. Slå upp elektronens massa.</p>', PL, svar=(1 / E * 9.109e-31, 'kg', 2))
kort('8.855', 'laddning', *LE, 'dammpartikelns laddning', 3,
     '<p>En dammpartikel har laddningen \\(4{,}8\\cdot10^{-19}\\) C. Hur många elementarladdningar motsvarar det?</p>',
     facit([(ELM + ', lös ut \\(n\\)', '$$n=\\frac{4{,}8\\cdot10^{-19}}{1{,}602\\cdot10^{-19}}\\approx3')], '3 elementarladdningar.'),
     '<p>Laddning finns bara i hela multipler av elementarladdningen.</p>', PL, svar=(3, None, None))

NY = NV.NY


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    arr = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    sist = {}
    for u in arr:
        sist[u['omr']] = u['id']
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    dec = json.JSONDecoder()
    for omr in ('strom', 'laddning'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('strom', 'laddning')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_STROM_LADDNING_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
