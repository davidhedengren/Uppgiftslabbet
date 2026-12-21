r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `enhetsbyten` (2026-12-21).

Ändringar:
- 51 enkla omvandlingar hade mallrubrikerna ”Använd sambandet mellan enheterna” och ”Omvandla talvärdet”. Nu står
  sambandet i den första rubriken (”1 m = 100 cm”), och den andra säger åt vilket håll uppgiftens tal ändras
  (”Centimeter är mindre, så talet 3,4 blir större”).
- Mallrubriken ”Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, 1 h = 60 min …” (åtta uppgifter) är ersatt. 0.513 hade
  en enda rad med \qquad.
- Ett trettiotal facit saknade rubriker: 0.310, 0.500, 0.504, 0.511, 0.522, 0.530, 0.540, 0.544, 0.551, 0.554, 0.556,
  0.558, 0.564, 0.566, 0.573, 0.577, 0.579, 0.585, 0.588 och provvarianterna 0.1094–0.1096, 0.1118–0.1120,
  0.1124–0.1126, 0.1136–0.1138 och 0.1145–0.1147. I 0.1118–0.1120 avslöjar a-facit inte längre den kortaste längden
  som b frågar efter.
- 0.748 var samma uppgift som 0.220 (2,4 h i minuter) och 0.746 samma som 0.1353 a (3,5 km i meter). De använder nu
  3,2 h och 2,6 km.
- ”Eleven”/”elevens” i facit heter nu Moa (0.411), Ida (0.576), Emil (0.568), Filip (0.585) och Sara (0.558). 0.568
  skrev ”hans svar” och 0.582 och 0.1124 ”cyklar hon”.
- Delade ledtrådar och mallledtrådarna ”Hur många … motsvarar en enhet av den givna sorten?” är ersatta med egna.
- Provvarianterna behåller sina parallella frågor. Låsta värden behålls: alternativen i 0.540, 0.560 och 0.562 med
  kgInstruktion, verktygen i 0.1126 och rubrikerna med siffror i 0.1353–0.1362.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-enhetsbyten-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub, lt_delar, delf  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'enhetsbyten'
GAMLA = {'Använd sambandet mellan enheterna', 'Omvandla talvärdet', 'Omvandla till millimeter', 'Omvandla till meter'}
ENH = 'Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, 1 h = 60 min, 1 l = 1 000 ml, 1 m³ = 1 000 l'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def tva(g, fras, samband, riktning, ledtrad=None):
    """Byt de två mallrubrikerna i en enkel omvandling: först sambandet, sedan åt vilket håll talet ändras."""
    har(g, fras)
    gamla = re.findall(r'<p class="facit-rubrik">(.*?)</p>', g['s'])
    assert len(gamla) == 2 and set(gamla) <= GAMLA, (g['id'], gamla)
    d = ers(g, _=[rub(gamla[0], samband), rub(gamla[1], riktning)])
    if ledtrad:
        d['ledtrad'] = p(ledtrad)
    return d


# --- Enkla omvandlingar (mallrubrikerna byts) -------------------------------------------------------------------

def u_0_212(g): return tva(g, 'Omvandla 3,4 m till cm.', '1 m = 100 cm', 'Centimeter är mindre, så talet 3,4 blir större')
def u_0_213(g): return tva(g, 'Omvandla 850 cm till meter.', '100 cm = 1 m', 'Meter är större, så talet 850 blir mindre')
def u_0_214(g): return tva(g, 'Hur många meter är 2,75 km?', '1 km = 1 000 m', 'Meter är mindre, så talet 2,75 blir större')
def u_0_215(g): return tva(g, 'Omvandla 6400 m till km.', '1 000 m = 1 km', 'Kilometer är större, så talet 6 400 blir mindre')
def u_0_216(g): return tva(g, 'Hur många gram är 4,2 kg?', '1 kg = 1 000 g', 'Gram är mindre, så talet 4,2 blir större')
def u_0_217(g): return tva(g, 'Omvandla 750 g till kg.', '1 000 g = 1 kg', 'Kilogram är större, så talet 750 blir mindre')
def u_0_218(g): return tva(g, 'Hur många milliliter är 3,5 l?', '1 l = 1 000 ml', 'Milliliter är mindre, så talet 3,5 blir större')
def u_0_219(g): return tva(g, 'Omvandla 1250 ml till liter.', '1 000 ml = 1 l', 'Liter är större, så talet 1 250 blir mindre')
def u_0_220(g): return tva(g, 'Hur många minuter är 2,4 h?', '1 h = 60 min', '2,4 timmar är 2,4 gånger 60 minuter')


def u_0_221(g):
    return tva(g, 'Omvandla 150 min till timmar.', '60 min = 1 h', 'Varje timme är 60 minuter, så dela 150 med 60',
               'Hur många hela timmar ryms i 150 minuter, och hur mycket blir över?')


def u_0_222(g): return tva(g, 'Omvandla 0,65 m till mm.', '1 m = 1 000 mm', 'Millimeter är mindre, så talet 0,65 blir större')
def u_0_223(g): return tva(g, 'Hur många meter är 480 mm?', '1 000 mm = 1 m', 'Meter är större, så talet 480 blir mindre')


def u_0_224(g):
    return tva(g, 'Omvandla 0,032 kg till gram.', '1 kg = 1 000 g', 'Gram är mindre, så talet 0,032 blir större',
               'Hur många gram är ett kilogram? Blir talet 0,032 större eller mindre?')


def u_0_225(g): return tva(g, 'Hur många gram är 5600 mg?', '1 000 mg = 1 g', 'Gram är större, så talet 5 600 blir mindre')
def u_0_230(g): return tva(g, 'Hur många timmar är 1,25 dygn?', '1 dygn = 24 h', '1,25 dygn är 1,25 gånger 24 timmar')
def u_0_231(g): return tva(g, 'Omvandla 3600 s till minuter.', '60 s = 1 min', 'Varje minut är 60 sekunder, så dela 3 600 med 60')


def u_0_502(g):
    return tva(g, 'Hur många millimeter är 0,48 m?', '1 m = 1 000 mm', 'Millimeter är mindre, så talet 0,48 blir större',
               'Hur många millimeter är en meter?')


def u_0_503(g):
    return tva(g, 'Omvandla 920 mm till meter.', '1 000 mm = 1 m', 'Meter är större, så talet 920 blir mindre',
               'Hur många millimeter går det på en meter? Ska talet 920 bli större eller mindre?')


def u_0_506(g): return tva(g, 'Omvandla 38 cm till mm.', '1 cm = 10 mm', 'Millimeter är mindre, så talet 38 blir större')
def u_0_507(g): return tva(g, 'Hur många centimeter är 465 mm?', '10 mm = 1 cm', 'Centimeter är större, så talet 465 blir mindre')
def u_0_508(g): return tva(g, 'Omvandla 1,7 dm till cm.', '1 dm = 10 cm', 'Centimeter är mindre, så talet 1,7 blir större')
def u_0_509(g): return tva(g, 'Hur många decimeter är 82 cm?', '10 cm = 1 dm', 'Decimeter är större, så talet 82 blir mindre')


def u_0_510(g):
    return tva(g, 'Omvandla 0,006 km till meter.', '1 km = 1 000 m', 'Meter är mindre, så talet 0,006 blir större',
               '0,006 km är en mycket kort sträcka. Hur många meter är en kilometer?')


def u_0_514(g): return tva(g, 'Hur många milligram är 6,2 g?', '1 g = 1 000 mg', 'Milligram är mindre, så talet 6,2 blir större')


def u_0_515(g):
    return tva(g, 'Omvandla 9350 mg till gram.', '1 000 mg = 1 g', 'Gram är större, så talet 9 350 blir mindre',
               'Hur många milligram går det på ett gram?')


def u_0_517(g):
    return tva(g, 'Hur många kilogram är 125 g?', '1 000 g = 1 kg', 'Kilogram är större, så talet 125 blir mindre',
               'Hur många gram går det på ett kilogram?')


def u_0_520(g):
    return tva(g, 'Hur många sekunder är 7 min?', '1 min = 60 s', '7 minuter är 7 gånger 60 sekunder',
               'Varje minut är 60 sekunder. Ska talet bli större eller mindre?')


def u_0_521(g):
    return tva(g, 'Omvandla 540 s till minuter.', '60 s = 1 min', 'Varje minut är 60 sekunder, så dela 540 med 60',
               'Hur många gånger ryms 60 i 540?')


def u_0_523(g):
    return tva(g, 'Hur många dygn är 84 h?', '24 h = 1 dygn', 'Varje dygn är 24 timmar, så dela 84 med 24',
               'Hur många hela dygn ryms i 84 timmar, och hur mycket blir över?')


def u_0_524(g): return tva(g, 'Omvandla 2,8 l till dl.', '1 l = 10 dl', 'Deciliter är mindre, så talet 2,8 blir större')
def u_0_525(g): return tva(g, 'Hur många liter är 46 dl?', '10 dl = 1 l', 'Liter är större, så talet 46 blir mindre')
def u_0_528(g): return tva(g, 'Omvandla 3,6 dl till ml.', '1 dl = 100 ml', 'Milliliter är mindre, så talet 3,6 blir större')
def u_0_529(g): return tva(g, 'Hur många deciliter är 425 ml?', '100 ml = 1 dl', 'Deciliter är större, så talet 425 blir mindre')


def u_0_532(g):
    return tva(g, 'Omvandla 0,63 dm² till cm².', '1 dm = 10 cm, så 1 dm² = 10 · 10 cm²',
               'Kvadratcentimeter är mindre, så talet 0,63 blir större',
               'En kvadrat med sidan 1 dm har sidan 10 cm. Hur många cm² är den?')


def u_0_533(g):
    return tva(g, 'Hur många dm² är 840 cm²?', '100 cm² ryms i 1 dm²', 'Kvadratdecimeter är större, så talet 840 blir mindre',
               'Hur många cm² ryms i 1 dm²? Ska talet 840 bli större eller mindre?')


def u_0_534(g):
    return tva(g, 'Omvandla 5,7 m² till dm².', '1 m = 10 dm, så 1 m² = 10 · 10 dm²',
               'Kvadratdecimeter är mindre, så talet 5,7 blir större',
               'En kvadrat med sidan 1 m har sidan 10 dm. Hur många dm² är den?')


def u_0_535(g):
    return tva(g, 'Hur många m² är 925 dm²?', '100 dm² ryms i 1 m²', 'Kvadratmeter är större, så talet 925 blir mindre',
               'Hur många dm² ryms i 1 m²?')


def u_0_537(g):
    return tva(g, 'Omvandla 1 250 000 m² till km².', '1 km = 1 000 m, så 1 km² = 1 000 · 1 000 m²',
               'Kvadratkilometer är större, så talet 1 250 000 blir mindre',
               'Hur många m² ryms i 1 km²? Ska talet bli större eller mindre?')


def u_0_538(g):
    return tva(g, 'Hur många mm² är 18 cm²?', '1 cm = 10 mm, så 1 cm² = 10 · 10 mm²',
               'Kvadratmillimeter är mindre, så talet 18 blir större',
               'En kvadrat med sidan 1 cm har sidan 10 mm. Hur många mm² är den?')


def u_0_539(g):
    return tva(g, 'Omvandla 4600 mm² till cm².', '100 mm² ryms i 1 cm²', 'Kvadratcentimeter är större, så talet 4 600 blir mindre',
               'Hur många mm² ryms i 1 cm²?')


def u_0_542(g):
    return tva(g, 'Hur många mm² är 2,08 dm²?', '1 dm = 100 mm, så 1 dm² = 100 · 100 mm²',
               'Kvadratmillimeter är mindre, så talet 2,08 blir större',
               'Hur många millimeter är en decimeter? Tänk sedan på en kvadrat med sidan 1 dm.')


def u_0_545(g):
    return tva(g, 'Omvandla 3,2 dm³ till cm³.', '1 dm = 10 cm, så 1 dm³ = 10 · 10 · 10 cm³',
               'Kubikcentimeter är mindre, så talet 3,2 blir större',
               'En kub med sidan 1 dm har sidan 10 cm. Hur många cm³ rymmer den?')


def u_0_546(g):
    return tva(g, 'Hur många dm³ är 8750 cm³?', '1 000 cm³ ryms i 1 dm³', 'Kubikdecimeter är större, så talet 8 750 blir mindre',
               'Hur många cm³ ryms i 1 dm³? Ska talet 8 750 bli större eller mindre?')


def u_0_547(g):
    return tva(g, 'Omvandla 0,006 m³ till dm³.', '1 m = 10 dm, så 1 m³ = 10 · 10 · 10 dm³',
               'Kubikdecimeter är mindre, så talet 0,006 blir större',
               'En kub med sidan 1 m har sidan 10 dm. Hur många dm³ rymmer den?')


def u_0_548(g):
    return tva(g, 'Hur många m³ är 425 dm³?', '1 000 dm³ ryms i 1 m³', 'Kubikmeter är större, så talet 425 blir mindre',
               'Hur många dm³ ryms i 1 m³?')


def u_0_549(g):
    return tva(g, 'Omvandla 0,014 m³ till cm³.', '1 m = 100 cm, så 1 m³ = 100 · 100 · 100 cm³',
               'Kubikcentimeter är mindre, så talet 0,014 blir större',
               'En kub med sidan 1 m har sidan 100 cm. Hur många cm³ rymmer den?')


def u_0_550(g):
    return tva(g, 'Hur många m³ är 235 000 cm³?', '1 000 000 cm³ ryms i 1 m³',
               'Kubikmeter är större, så talet 235 000 blir mindre',
               'Hur många cm³ ryms i 1 m³? Ska talet bli större eller mindre?')


def u_0_552(g):
    return tva(g, 'Omvandla 96 cm³ till dm³.', '1 dm³ = 1 000 cm³', 'Kubikdecimeter är större, så talet 96 blir mindre',
               'Hur många cm³ är 1 dm³? Är 96 cm³ mer eller mindre än 1 dm³?')


def u_0_560(g):
    return tva(g, 'Omvandla 2500 ml till m³.', '1 m³ = 1 000 l = 1 000 000 ml',
               'Kubikmeter är större, så talet 2 500 blir mindre',
               'Gå via liter: hur många milliliter är en liter, och hur många liter är en kubikmeter?')


def u_0_561(g):
    return tva(g, 'Hur många milliliter är 0,018 m³?', '1 m³ = 1 000 000 ml',
               'Milliliter är mindre, så talet 0,018 blir större', 'Skriv först 0,018 m³ i liter och sedan i milliliter.')


def u_0_562(g):
    return tva(g, 'Omvandla 75 ml till m³.', '1 000 000 ml ryms i 1 m³', 'Kubikmeter är större, så talet 75 blir mindre',
               'Hur många milliliter ryms i en kubikmeter?')


# --- Ledtrådar i omvandlingar med egna rubriker ----------------------------------------------------------------

def lt(g, fras, text):
    har(g, fras)
    return dict(ledtrad=p(text))


def u_0_226(g): return lt(g, 'Hur många liter är 1,8 m³?', 'Hur många liter ryms i en kubikmeter?')


def u_0_227(g):
    return lt(g, 'Omvandla 750 l till m³.', 'Hur många liter går det på en kubikmeter? Ska talet 750 bli större eller mindre?')


def u_0_229(g): return lt(g, 'Omvandla 36000 cm² till m².', 'Hur många kvadratcentimeter ryms i en kvadratmeter?')


def u_0_312(g):
    har(g, 'Hur många m² är 0,08 km²?')
    return enkel([
        li(r'En kvadratkilometer är \(1000\cdot1000\) kvadratmeter',
           p('En kvadrat med sidan 1 km har sidan 1 000 m åt båda hållen.'),
           mt(r'1\,\mathrm{km}^2=1000\cdot1000\,\mathrm{m}^2'),
           mt(r'1\,\mathrm{km}^2=1000000\,\mathrm{m}^2')),
        li('Kvadratmeter är mindre, så talet 0,08 blir större',
           mt(r'0{,}08\cdot1000000=80000\,\mathrm{m}^2')),
    ], r'\(80000\,\mathrm{m}^2\).',
        'En kvadrat med sidan 1 km har sidan 1 000 m. Hur många m² är den?')


def u_0_569(g):
    return lt(g, 'Hur många milliliter är 0,000008 m³?', 'En kubikmeter är en miljon milliliter. Ska talet bli större eller mindre?')


def u_0_572(g):
    har(g, 'Omvandla 7850 kg/m³ till g/cm³.')
    return enkel([
        li(r'Skriv 1 g/cm³ i kg/m³: 1 g = 0,001 kg och 1 cm³ = 0,000001 m³',
           mt(r'1\,\mathrm{g/cm}^3=\frac{0{,}001\,\mathrm{kg}}{0{,}000001\,\mathrm{m}^3}'),
           mt(r'1\,\mathrm{g/cm}^3=1000\,\mathrm{kg/m}^3')),
        li('En g/cm³ är 1 000 gånger större, så dividera 7850 med 1000',
           mt(r'\frac{7850}{1000}\,\mathrm{g/cm}^3=7{,}85\,\mathrm{g/cm}^3')),
    ], r'\(7{,}85\,\mathrm{g/cm}^3\).', 'Hur många kg/m³ är 1 g/cm³?')


def u_0_581(g):
    return lt(g, 'Hur många m/s är 72 km/h?', 'Vid 1 m/s hinner man 3,6 km på en timme. Ska talet 72 bli större eller mindre?')


def u_0_749(g):
    d = lt(g, 'Skriv 250 cm³ i dm³.', 'En kub med sidan 1 dm rymmer 1 000 kuber med sidan 1 cm. Ska talet 250 bli '
                                      'större eller mindre?')
    return dict(d, **ers(g, _=[rub('Bestäm faktorn för volymen', '1 dm³ = 1 000 cm³, eftersom kuben har tre längdriktningar'),
                               rub('Omvandla talvärdet', 'Kubikdecimeter är större, så dividera 250 med 1000')]))


def u_0_750(g):
    d = lt(g, 'Skriv 3,2 m² i dm².', 'Hur många dm² ryms i 1 m²? Ska talet 3,2 bli större eller mindre?')
    return dict(d, **ers(g, _=[rub('Bestäm faktorn för area', '1 m² = 100 dm², eftersom ytan har två längdriktningar'),
                               rub('Omvandla talvärdet', 'Kvadratdecimeter är mindre, så multiplicera 3,2 med 100')]))


def u_0_751(g): return lt(g, 'Skriv 45 cl i dl.', 'Hur många centiliter är en deciliter?')


# --- Mallrubriken ”Enhetsbyte: 1 km = 1 000 m …” ------------------------------------------------------------------

def u_0_313(g):
    har(g, 'Vilken tid är lika lång som 2,5 h?')
    return ers(g, _=[rub(ENH, '0,5 h är en halv timme, alltså 30 min')])


def u_0_314(g):
    har(g, 'En film är 1 h 45 min lång.')
    return ers(g, _=[rub(ENH, 'Den hela timmen är 60 min, och 45 min kommer till')])


def u_0_513(g):
    har(g, 'Vilken rad är ordnad från minst till störst massa?')
    steg = [li('0,6 kg är 600 g', mt(r'0{,}6\ \text{kg}=600\ \text{g}')),
            li('Jämför i gram: 55 g, 600 g och 650 g', mt(r'55\lt600\lt650'))]
    return enkel(steg, '55 g; 0,6 kg; 650 g')


def u_0_519(g):
    har(g, 'Ahmed skriver att 2 h 30 min är 2,30 h.')
    return ers(g, _=[rub(ENH, '0,30 h är bara 18 minuter')])


def u_0_563(g):
    har(g, 'Ett recept kräver 0,0042 m³ vätska.')
    return ers(g, _=[rub(ENH, 'Behovet i liter: 1 m³ = 1 000 l'), rub('Flaskorna rymmer', 'Tre flaskor med 1,5 l'),
                     rub('Det som blir kvar', 'Kvar: 4,5 l − 4,2 l, skrivet i milliliter')])


def u_0_746(g):
    har(g, 'Skriv 3,5 km i m.')
    steg = [li('1 km = 1 000 m, så talet 2,6 blir större', mt(r'2{,}6\cdot1\,000=2\,600'))]
    return enkel(steg, '2 600 m', 'Hur många meter är en kilometer?', t='Skriv 2,6 km i m.', **{'rättSvar': 2600})


def u_0_747(g):
    har(g, 'Skriv 840 g i kg.')
    steg = [li('1 000 g = 1 kg, så talet 840 blir mindre', mt(r'\frac{840}{1\,000}=0{,}84'))]
    return enkel(steg, '0,84 kg', 'Hur många gram är ett kilogram? Ska talet 840 bli större eller mindre?')


def u_0_748(g):
    har(g, 'Skriv 2,4 h i min.')
    steg = [li('1 h = 60 min, så 3,2 timmar är 3,2 gånger 60 minuter', mt(r'3{,}2\cdot60=192'))]
    return enkel(steg, '192 min', 'Räkna 3 h och 0,2 h var för sig, eller multiplicera 3,2 med 60.',
                 t='Skriv 3,2 h i min.', **{'rättSvar': 192})


# --- Facit utan rubriker -------------------------------------------------------------------------------------------

def u_0_310(g):
    har(g, 'En kvadrat har sidan 1 m.')
    steg = [li('Det ryms 100 rutor i varje rad', p('Kvadraten är 100 cm bred.')),
            li('Det finns 100 sådana rader', mt(r'100\cdot100=10\,000'), p('Därför är 1 m² = 10 000 cm².'))]
    return enkel(steg, '100 · 100 = 10 000')


def u_0_500(g):
    har(g, 'Vilket mått är rimligast för längden på en vanlig penna?')
    steg = [li('En penna är ungefär en handlängd', p('En handlängd är ungefär 15–20 cm.')),
            li('De andra måtten har fel storleksordning',
               p('15 mm är bara 1,5 cm, medan 15 m och 15 km är alldeles för långt.'))]
    return enkel(steg, '15 cm')


def u_0_504(g):
    har(g, 'Jonas skriver om en längd från kilometer till meter.')
    steg = [li('Sträckan är densamma', p('Ett enhetsbyte ändrar bara hur längden skrivs.')),
            li('1 km = 1 000 m, så talvärdet blir 1 000 gånger större', p('Det behövs 1 000 meter för varje kilometer.'))]
    return enkel(steg, 'Längden är oförändrad; talvärdet blir 1 000 gånger större.')


def u_0_511(g):
    har(g, 'En kabel är 2,45 m lång.')
    steg = [li('Kabeln är 245 cm', mt(r'2{,}45\ \text{m}=245\ \text{cm}')),
            li('Varje bit förbrukar 41 cm', mt(r'40+1=41\ \text{cm}')),
            li('Fem bitar ryms men inte sex', mt(r'5\cdot41=205\ \text{cm}'), mt(r'6\cdot41=246\ \text{cm}\gt245\ \text{cm}'))]
    return enkel(steg, '5 bitar')


def u_0_522(g):
    har(g, 'En maskin ska gå totalt 2,5 dygn.')
    steg = [li('2,5 dygn är 60 timmar körtid', mt(r'2{,}5\cdot24=60\ \text{h}')),
            li('8 timmar per arbetsdag', mt(r'\frac{60}{8}=7{,}5'),
               p('Det blir sju hela arbetsdagar och fyra timmar under den åttonde.'))]
    return enkel(steg, '7,5 arbetsdagar')


def u_0_530(g):
    har(g, 'Ett rektangulärt golv är 2,4 m långt och 150 cm brett.')
    steg = [li('Bredden är 1,5 m', mt(r'150\ \text{cm}=1{,}5\ \text{m}')),
            li(r'Golvets area: \(2{,}4\cdot1{,}5\)', mt(r'2{,}4\cdot1{,}5=3{,}6\ \text{m}^2')),
            li('Två strykningar', mt(r'2\cdot3{,}6=7{,}2\ \text{m}^2')),
            li('Tre burkar räcker till 6 m², fyra till 8 m²', p('6 m² räcker inte, så det behövs fyra burkar.'))]
    return enkel(steg, '4 burkar')


def u_0_540(g):
    har(g, 'Sidan i en kvadrat skrivs om från meter till centimeter')
    steg = [li('Kvadraten ändras inte', p('Själva ytan är densamma, bara enheten byts.')),
            li('1 m² = 100 · 100 cm²', mt(r'1\ \text{m}^2=10\,000\ \text{cm}^2'),
               p('Areans talvärde blir därför 10 000 gånger större.'))]
    return enkel(steg, 'Arean är oförändrad och talvärdet ökar 10 000 gånger.')


def u_0_544(g):
    har(g, 'Elsa och Hugo ska omvandla samma area från m² till cm².')
    steg = [li('Elsas och Hugos talvärden',
               p(r'Kalla areans talvärde i m² för \(x\). Elsa får \(100x\) och Hugo \(10\,000x\).')),
            li(r'Lika bara när \(x=0\)', mt(r'100x=10\,000x'), mt(r'9\,900x=0\iff x=0')),
            li('Hugos svar är alltid 100 gånger Elsas', mt(r'\frac{10\,000x}{100x}=100'),
               p('Hugo har rätt, eftersom 1 m² = 10 000 cm². Elsas talvärde är en hundradel av det rätta. Bara arean 0 '
                 'döljer felet.'))]
    return enkel(steg, 'De får samma talvärde bara för arean 0. För alla positiva areor är Hugos svar 100 gånger Elsas, '
                       'och Hugos svar är det rätta.')


def u_0_551(g):
    har(g, 'Ett akvarium är 40 cm långt, 25 cm brett och 30 cm högt invändigt.')
    steg = [li('Bara vattnets höjd, 20 cm, räknas', p('Akvariets hela höjd 30 cm används inte.')),
            li('Vattnets volym', mt(r'40\cdot25\cdot20=20\,000\ \text{cm}^3')),
            li('1 000 cm³ = 1 l', mt(r'\frac{20\,000}{1\,000}=20\ \text{l}'))]
    return enkel(steg, '20 l')


def u_0_554(g):
    har(g, 'Leo säger: ”1 m³ är 100 l, eftersom 1 m är 100 cm.”')
    steg = [li('En liter är en kub med sidan 1 dm', p('1 l = 1 dm³.')),
            li('En kub med sidan 1 m har 10 literkuber längs varje kant', mt(r'10\cdot10\cdot10=1\,000'),
               p('1 m³ rymmer alltså 1 000 l, inte 100 l.'))]
    return enkel(steg, 'En meter är 10 dm, så kuben rymmer 10 · 10 · 10 liter.')


def u_0_556(g):
    har(g, 'En tank innehåller 725 liter vatten.')
    steg = [li('Ett kärl rymmer 80 l', mt(r'0{,}08\ \text{m}^3=80\ \text{l}')),
            li('Nio kärl ryms, tio gör det inte', mt(r'9\cdot80=720\ \text{l}'), mt(r'10\cdot80=800\ \text{l}\gt725\ \text{l}')),
            li('Det som blir över', mt(r'725-720=5\ \text{l}'))]
    return enkel(steg, '9 kärl fylls och 5 l blir över.')


KONTROLL_558 = ('Har du två härledningar, rätt procentuellt fel och en förklaring till vilken längdenhet som ger liter '
                'direkt?')


def u_0_558(g):
    har(g, 'Sara påstår att volymen i liter är xyz/100.')
    steg = [li('Första sättet: omvandla volymen', p(r'Volymen är \(xyz\) cm³ och 1 l = 1 000 cm³.'),
               mt(r'V=\frac{xyz}{1\,000}\ \text{l}')),
            li('Andra sättet: omvandla kantmåtten till dm',
               p(r'Kantmåtten i dm är \(x/10\), \(y/10\) och \(z/10\), och 1 dm³ = 1 l.'),
               mt(r'V=\frac{x}{10}\cdot\frac{y}{10}\cdot\frac{z}{10}'), mt(r'=\frac{xyz}{1\,000}\ \text{l}')),
            li('Saras värde är tio gånger för stort', mt(r'\frac{xyz/100}{xyz/1\,000}=10'),
               p('Det är en överskattning med 900 procent.')),
            li(r'Ny längdenhet \(k\) cm: \(k^3=1\,000\)',
               p(r'Talvärdena blir \(x/k\), \(y/k\) och \(z/k\). Produkten \(xyz/k^3\) ska vara \(xyz/1\,000\), och '
                 r'eftersom \(xyz\gt0\) krävs'), mt(r'k^3=1\,000')),
            li(r'Den enda lösningen är \(k=10\)',
               p(r'För positiva \(k\) växer \(k^3\) när \(k\) växer, så det finns bara en lösning. Enheten är decimeter.'))]
    svar = (r'Volymen är \(xyz/1\,000\) liter. Saras värde är tio gånger för stort (900 % för stort). Bara \(k=10\), '
            'alltså decimeter, ger liter direkt.')
    return dict(s=facit(steg, svar) + p('<strong>Kontrollera ditt resonemang:</strong> ' + KONTROLL_558))


def u_0_564(g):
    har(g, 'Vilken volym är exakt lika stor som 1 cm³?')
    steg = [li('1 l = 1 dm³ = 1 000 cm³', p('En kub med sidan 1 dm rymmer 1 000 kuber med sidan 1 cm.')),
            li('1 cm³ är en tusendels liter', mt(r'\frac{1}{1\,000}\ \text{l}=1\ \text{ml}'))]
    return enkel(steg, '1 ml')


def u_0_566(g):
    har(g, 'En rektangulär behållares invändiga bottenmått anges till 20 cm och 30 cm')
    steg = [li('Möjliga bottenmått', mt(r'19{,}5\le x\lt20{,}5'), mt(r'29{,}5\le y\lt30{,}5')),
            li('Volymen i liter med höjden 10 cm', mt(r'V=\frac{xy\cdot10}{1\,000}=\frac{xy}{100}')),
            li('Minsta och största volym', mt(r'\frac{19{,}5\cdot29{,}5}{100}=5{,}7525'),
               mt(r'\frac{20{,}5\cdot30{,}5}{100}=6{,}2525'),
               p('Den övre gränsen ingår inte. Alla värden däremellan är möjliga.'), mt(r'5{,}7525\le V\lt6{,}2525')),
            li('6 l ryms inte säkert',
               p('Sex liter ryms i vissa möjliga behållare men inte i alla. Uppgifterna garanterar alltså inte att det '
                 'går.'))]
    svar = r'\(5{,}7525\le V\lt6{,}2525\) liter. Det är inte säkert att 6 l ryms.'
    return dict(s=facit(steg, svar) + p('<strong>Kontrollera ditt resonemang:</strong> Har du rätt volymgränser och tar '
                                        'du hänsyn till vilka gränser som kan uppnås när du bedömer om 6 liter ryms?'))


def u_0_573(g):
    har(g, 'Densiteten är 1 000 kg/m³.')
    steg = [li('1 000 kg = 1 000 000 g', p('Massans talvärde multipliceras med 1 000.')),
            li('1 m³ = 1 000 000 cm³', p('Volymens talvärde multipliceras med 1 000 000.')),
            li('Kvoten blir 1 g/cm³', mt(r'\frac{1\,000\,000\ \text{g}}{1\,000\,000\ \text{cm}^3}=1\ \text{g/cm}^3'))]
    return enkel(steg, 'Massans talvärde multipliceras med 1 000 och volymens med 1 000 000.')


def u_0_577(g):
    har(g, 'En tank rymmer högst 0,25 m³ och får belastas med högst 500 kg innehåll.')
    steg = [li('Volymgränsen: 250 l', mt(r'0{,}25\ \text{m}^3=250\ \text{l}')),
            li('Massgränsen med densiteten 2,4 kg/l', mt(r'2\,400\ \text{kg/m}^3=2{,}4\ \text{kg/l}'),
               mt(r'\frac{500}{2{,}4}\approx208{,}33\ \text{l}')),
            li('Massan är den strängare gränsen', mt(r'208\cdot2{,}4=499{,}2\ \text{kg}'),
               mt(r'209\cdot2{,}4=501{,}6\ \text{kg}'))]
    return enkel(steg, '208 l')


def u_0_579(g):
    har(g, 'Ett föremål är gjort av ett material med densiteten 8 g/cm³.')
    steg = [li('Ett massivt föremål skulle väga 800 g', mt(r'8\cdot100=800\ \text{g}'),
               p('Föremålet väger 640 g, så det kan inte vara massivt.')),
            li('Materialets egen volym', mt(r'\frac{640}{8}=80\ \text{cm}^3')),
            li('Hålrummets volym', mt(r'100-80=20\ \text{cm}^3')),
            li('Antagandet: allt material har densiteten 8 g/cm³',
               p('Dessutom måste det som finns i hålrummet ha försumbar massa. Annars kan till exempel ett annat material '
                 'förklara massan.'))]
    return enkel(steg, 'Föremålet kan inte vara massivt. Hålrummet är 20 cm³, om allt material har densiteten 8 g/cm³ och '
                       'hålrummet inte väger något.')


def u_0_585(g):
    har(g, 'Filip multiplicerar med 3,6 både när han omvandlar')
    steg = [li(r'Filips två steg ger faktorn \(3{,}6^2\)', mt(r'3{,}6^2=12{,}96')),
            li('Startvärdet', mt(r'\frac{129{,}6}{12{,}96}=10\ \text{m/s}')),
            li('Rätt omvandling till km/h', mt(r'10\cdot3{,}6=36\ \text{km/h}'),
               p('För att gå tillbaka från km/h till m/s ska man dividera med 3,6.'))]
    return enkel(steg, '10 m/s, alltså 36 km/h.', 'Vilken sammanlagd faktor har Filip använt?')


def u_0_588(g):
    har(g, 'En modell för sträckan i meter är s = 0,02v².')
    steg = [li(r'Sätt in \(v=3{,}6w\)', mt(r's=0{,}02(3{,}6w)^2=0{,}2592w^2')),
            li(r'Koefficienten multipliceras med \(3{,}6^2\)',
               p('Hastighetens talvärde kvadreras, så även omvandlingsfaktorn kvadreras. Behåller man 0,02 får man en '
                 'annan modell.')),
            li('Kontroll vid 36 km/h, alltså 10 m/s', mt(r'0{,}02\cdot36^2=25{,}92\ \text{m}'),
               mt(r'0{,}2592\cdot10^2=25{,}92\ \text{m}'),
               p(r'Med koefficienten 0,02 skulle man få \(0{,}02\cdot10^2=2\) m.'))]
    svar = r'\(s=0{,}2592w^2\). Båda modellerna ger 25,92 m vid 36 km/h.'
    return dict(s=facit(steg, svar) + p('<strong>Kontrollera ditt resonemang:</strong> Kvadrerar du även '
                                        'omvandlingsfaktorn och kontrollerar du resultatet med samma verkliga hastighet '
                                        'i båda enheterna?'))


# --- ”Eleven” i facit och pronomen i text ------------------------------------------------------------------------

def u_0_411(g):
    har(g, 'Moa skriver: ”45 000 cm² = 450 m², eftersom 100 cm = 1 m.”')
    return ers(g, _=[('Eleven har dividerat', 'Moa har dividerat')])


def u_0_576(g):
    har(g, 'Ida säger: ”Om man byter från g/cm³ till kg/m³ blir talvärdet mindre')
    return ers(g, _=[rub('Förklara varför elevens slutsats är fel', 'Varför Idas slutsats är fel'),
                     ('Eleven har bara tagit hänsyn', 'Ida har bara tagit hänsyn')])


def u_0_568(g):
    har(g, 'Hur förhåller sig hans svar till det rätta?')
    d = ers(g, _=[('elevens formel', 'Emils formel'), ('Elevens värde', 'Emils värde'),
                  ('Elevens formel ger', 'Emils formel ger')])
    d['t'] = g['t'].replace('Hur förhåller sig hans svar', 'Hur förhåller sig Emils svar')
    return d


def u_0_582(g):
    har(g, 'Hur många kilometer cyklar hon?')
    return dict(t=g['t'].replace('Hur många kilometer cyklar hon?', 'Hur många kilometer hinner cyklisten?'))


# --- Provvarianter (parallella frågor behålls) ----------------------------------------------------------------------

def u_0_1094(g):
    har(g, r'a) \(3{,}5\,\text{m}\) = ______ cm')
    return delf(g, ([li('1 m = 100 cm', p('Centimeter är mindre, så talet blir större.')),
                     li('3,5 gånger 100', mt(r'3{,}5\cdot100=350'))], '350 cm', 'Hur många centimeter är en meter?'),
                ([li('1 dl = 100 ml', p('Deciliter är större, så talet blir mindre.')),
                  li('750 delat med 100', mt(r'750\div100=7{,}5'))], '7,5 dl', 'Hur många milliliter är en deciliter?'))


def u_0_1095(g):
    har(g, r'a) \(2{,}8\,\text{m}\) = ______ cm')
    return delf(g, ([li('Varje meter är 100 cm', p('Talet 2,8 ska alltså bli större.')),
                     li('2,8 gånger 100', mt(r'2{,}8\cdot100=280'))], '280 cm', 'Hur många centimeter ryms i en meter?'),
                ([li('Varje deciliter är 100 ml', p('Talet 650 ska alltså bli mindre.')),
                  li('650 delat med 100', mt(r'650\div100=6{,}5'))], '6,5 dl',
                 'Ska talet 650 bli större eller mindre när du byter till deciliter?'))


def u_0_1096(g):
    har(g, r'a) \(0{,}45\,\text{km}\) = ______ m')
    return delf(g, ([li('1 km = 1 000 m', p('Meter är mindre, så talet blir större.')),
                     li('0,45 gånger 1 000', mt(r'0{,}45\cdot1\,000=450'))], '450 m',
                    'Meter är mindre än kilometer. Ska talet 0,45 bli större eller mindre?'),
                ([li('1 liter = 1 000 ml', p('Milliliter är mindre, så talet blir större.')),
                  li('0,75 gånger 1 000', mt(r'0{,}75\cdot1\,000=750'))], '750 ml', 'Hur många milliliter är en liter?'))


def u_0_1118(g):
    har(g, r'Jämför längderna \(0{,}4\,\text{m}\), \(8\,\text{cm}\), \(70\,\text{mm}\)')
    return delf(g, ([li('Bara 0,4 m och 5 dm är längre än 2 dm', p('8 cm, 70 mm och 1,2 dm är alla kortare än 2 dm.')),
                     li('5 dm = 0,5 m är längst', mt(r'0{,}5\gt0{,}4'))], '0,5 m',
                    'Vilka längder är längre än 2 dm? Jämför dem i meter.'),
                ([li('Skriv 8 cm, 70 mm och 1,2 dm i meter',
                     p('8 cm = 0,08 m, 70 mm = 0,07 m och 1,2 dm = 0,12 m. 0,4 m och 5 dm är mycket längre.')),
                  li('70 mm = 0,07 m är kortast', mt(r'0{,}07\lt0{,}08\lt0{,}12'))], '0,07 m',
                 'Skriv 8 cm, 70 mm och 1,2 dm i meter och jämför.'))


def u_0_1119(g):
    har(g, r'Jämför längderna \(0{,}3\,\text{m}\), \(14\,\text{cm}\), \(95\,\text{mm}\)')
    return delf(g, ([li('Bara 0,3 m och 4 dm är längre än 2 dm', p('14 cm, 95 mm och 1,1 dm är alla kortare än 2 dm.')),
                     li('4 dm = 0,4 m är längst', mt(r'0{,}4\gt0{,}3'))], '0,4 m',
                    'Jämför 0,3 m och 4 dm. Vilken är längst?'),
                ([li('Skriv 14 cm, 95 mm och 1,1 dm i meter',
                     p('14 cm = 0,14 m, 95 mm = 0,095 m och 1,1 dm = 0,11 m. 0,3 m och 4 dm är mycket längre.')),
                  li('95 mm = 0,095 m är kortast', mt(r'0{,}095\lt0{,}11\lt0{,}14'))], '0,095 m',
                 'Skriv 14 cm, 95 mm och 1,1 dm i meter.'))


def u_0_1120(g):
    har(g, r'Jämför längderna \(0{,}65\,\text{m}\), \(42\,\text{cm}\), \(180\,\text{mm}\)')
    return delf(g, ([li('Bara 0,65 m och 7 dm är längre än en halv meter',
                        p('42 cm, 180 mm och 2,5 dm är alla kortare än 5 dm.')),
                     li('7 dm = 0,7 m är längst', mt(r'0{,}7\gt0{,}65'))], '0,7 m',
                    'Vilka längder är längre än en halv meter?'),
                ([li('Skriv 42 cm, 180 mm och 2,5 dm i meter',
                     p('42 cm = 0,42 m, 180 mm = 0,18 m och 2,5 dm = 0,25 m. 0,65 m och 7 dm är längre.')),
                  li('180 mm = 0,18 m är kortast', mt(r'0{,}18\lt0{,}25\lt0{,}42'))], '0,18 m',
                 'Skriv 42 cm, 180 mm och 2,5 dm i meter.'))


def u_0_1124(g):
    har(g, 'En cyklist håller farten 36 km/h i 20 minuter.')
    steg = [li('20 minuter är en tredjedels timme', mt(r'\frac{20}{60}=\frac{1}{3}\ \text{h}')),
            li('Sträckan: 36 km/h i en tredjedels timme', mt(r'36\cdot\frac{1}{3}=12\ \text{km}'))]
    return enkel(steg, '12 km', 'Hur stor del av en timme är 20 minuter?',
                 t='En cyklist håller farten 36 km/h i 20 minuter. Hur många kilometer hinner cyklisten?')


def u_0_1125(g):
    har(g, 'Pelle cyklar med farten 18 km/h i 40 minuter.')
    steg = [li('40 minuter är två tredjedels timme', mt(r'\frac{40}{60}=\frac{2}{3}\ \text{h}')),
            li('Pelles sträcka: 18 km/h i två tredjedels timme', mt(r'18\cdot\frac{2}{3}=12\ \text{km}'))]
    return enkel(steg, '12 km', 'Hur stor del av en timme är 40 minuter?')


def u_0_1126(g):
    har(g, 'En bil kör med farten 72 km/h i 25 minuter.')
    steg = [li('25 minuter är fem tolftedels timme', mt(r'\frac{25}{60}=\frac{5}{12}\ \text{h}')),
            li('Bilens sträcka: 72 km/h i fem tolftedels timme', mt(r'72\cdot\frac{5}{12}=30\ \text{km}'))]
    return enkel(steg, '30 km', 'Skriv 25 minuter som ett bråk av en timme.')


def u_0_1136(g):
    har(g, 'Det finns 3 rör som är 2,4 m långa.')
    steg = [li('Rörens totala längd', mt(r'3\cdot2{,}4=7{,}2\ \text{m}')),
            li('85 cm = 0,85 m, och fem bitar kapas', mt(r'5\cdot0{,}85=4{,}25\ \text{m}')),
            li('Kvar av rören', mt(r'7{,}2-4{,}25=2{,}95\ \text{m}'))]
    return enkel(steg, '2,95 m', 'Skriv 85 cm i meter innan du räknar.')


def u_0_1137(g):
    har(g, 'Alva har 4 brädor som är 1,8 m långa.')
    steg = [li('Brädornas totala längd', mt(r'4\cdot1{,}8=7{,}2\ \text{m}')),
            li('75 cm = 0,75 m, och sex bitar kapas', mt(r'6\cdot0{,}75=4{,}5\ \text{m}')),
            li('Kvar av brädorna', mt(r'7{,}2-4{,}5=2{,}7\ \text{m}'))]
    return enkel(steg, '2,7 m', 'Hur lång är en bit på 75 cm i meter?')


def u_0_1138(g):
    har(g, 'Det finns 3 kablar som är 2,5 m långa.')
    steg = [li('Kablarnas totala längd', mt(r'3\cdot2{,}5=7{,}5\ \text{m}')),
            li('80 cm = 0,8 m, och sju bitar klipps', mt(r'7\cdot0{,}8=5{,}6\ \text{m}')),
            li('Kvar av kablarna', mt(r'7{,}5-5{,}6=1{,}9\ \text{m}'))]
    return enkel(steg, '1,9 m', 'Räkna ut hur mycket kabel de sju bitarna tar, i meter.')


def u_0_1145(g):
    har(g, 'En kran droppar en gång varannan sekund.')
    steg = [li('Ett år i sekunder', mt(r'365\cdot24\cdot60\cdot60=31\,536\,000\ \text{s}')),
            li('En droppe varannan sekund', mt(r'\frac{31\,536\,000}{2}=15\,768\,000')),
            li('0,25 ml per droppe, omvandlat till liter', mt(r'15\,768\,000\cdot0{,}25=3\,942\,000\ \text{ml}'),
               mt(r'3\,942\,000\ \text{ml}=3\,942\ \text{l}'))]
    return enkel(steg, '3 942 liter', 'Hur många sekunder har ett år? Hur många droppar faller då?')


def u_0_1146(g):
    har(g, 'En kran läcker en droppe var tredje sekund.')
    steg = [li('30 dygn i sekunder', mt(r'30\cdot24\cdot60\cdot60=2\,592\,000\ \text{s}')),
            li('En droppe var tredje sekund', mt(r'\frac{2\,592\,000}{3}=864\,000')),
            li('0,4 ml per droppe, omvandlat till liter', mt(r'864\,000\cdot0{,}4=345\,600\ \text{ml}'),
               mt(r'345\,600\ \text{ml}=345{,}6\ \text{l}'))]
    return enkel(steg, '345,6 liter, alltså ungefär 346 liter', 'Hur många sekunder är 30 dygn?')


def u_0_1147(g):
    har(g, 'En kran läcker en droppe var femte sekund.')
    steg = [li('En vecka i sekunder', mt(r'7\cdot24\cdot60\cdot60=604\,800\ \text{s}')),
            li('En droppe var femte sekund', mt(r'\frac{604\,800}{5}=120\,960')),
            li('0,2 ml per droppe, omvandlat till liter', mt(r'120\,960\cdot0{,}2=24\,192\ \text{ml}'),
               mt(r'24\,192\ \text{ml}\approx24\ \text{l}'))]
    return enkel(steg, 'Ungefär 24 liter', 'Hur många sekunder är en vecka? Hur många droppar faller då?')


# --- Mängdträningen 0.1353–0.1362 (rubrikerna med siffror är låsta) --------------------------------------------------

def u_0_1354(g):
    har(g, r'a) Skriv \(1500\ \text{g}\) i kg.')
    return lt_delar(g, a='Hur många gram är ett kilogram? Ska talet 1 500 bli större eller mindre?')


def u_0_1355(g):
    har(g, r'a) Skriv \(3\ \text{h}\) i min.')
    return lt_delar(g, a='Hur många minuter är en timme? Hur många är då tre timmar?',
                    b='Hur många gånger ryms 60 i 150?', c='Hur många minuter är tre fjärdedels timme?')


def u_0_1358(g):
    har(g, r'b) Skriv \(0{,}04\ \text{km}\) i m.')
    return lt_delar(g, b='Hur många meter är en kilometer? Hur mycket är då 0,04 km?')


def u_0_1361(g):
    har(g, r'Skriv \(25\ 000\ \text{cm²}\) i m².')
    return dict(ledtrad=p('Hur många cm² ryms i 1 m²? Ska talet 25 000 bli större eller mindre?'))


def u_0_1362(g):
    har(g, r'b) Skriv \(800\ \text{cm³}\) i dm³.')
    return lt_delar(g, b='Hur många cm³ ryms i 1 dm³? Ska talet 800 bli större eller mindre?')



# --- Breda rader med \qquad delas, och 0.586 nämner Nora i stället för ”hon” ---------------------------------------

RAD = r'\]</div><div class="facit-matte">\['


def u_0_559(g):
    har(g, 'Omar multiplicerar 0,4 · 25 · 2')
    return ers(g, _=[(r'\mathrm{dm},\qquad25', r'\mathrm{dm},' + RAD + '25')])


def u_0_570(g):
    har(g, 'Omvandla 2,7 g/cm³ till kg/m³.')
    return ers(g, _=[(r'\mathrm{kg},\qquad1', r'\mathrm{kg},' + RAD + '1'),
                     rub('Omvandla både täljare och nämnare', 'Skriv gram i kilogram och kubikcentimeter i kubikmeter'),
                     rub('Använd omvandlingsfaktorn', 'En g/cm³ är 1 000 kg/m³, så multiplicera 2,7 med 1000'),
                     (r'{,}000001\,\mathrm{m}^3}=1000', r'{,}000001\,\mathrm{m}^3}' + RAD + r'1\,\mathrm{g/cm}^3=1000'),
                     (r'\mathrm{kg/m}^3=2700', r'\mathrm{kg/m}^3' + RAD + r'2{,}7\,\mathrm{g/cm}^3=2700')])


def u_0_586(g):
    har(g, 'I första steget multiplicerar hon talvärdet med a')
    return dict(t=p('Nora omvandlar en hastighet från m/s till km/h och sedan tillbaka. Först multipliceras talvärdet '
                    'med a och sedan med b, där a, b &gt; 0. Resultatet blir alltid det tal Nora började med. Bevisar '
                    'det att båda omvandlingarna är rätt? Ge ett motexempel, ange när startvärdet alltid kommer tillbaka '
                    'och förklara vilken kontroll som också behövs.'))


def u_0_587(g):
    har(g, 'Undersök vilka medelhastigheter i m/s som är möjliga')
    return ers(g, _=[(r'1250,\qquad210', r'1250,' + RAD + '210'),
                     (r'\approx4{,}259,\qquad\frac', r'\approx4{,}259,' + RAD + r'\frac')])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
