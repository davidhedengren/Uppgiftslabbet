r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `matning_enheter` (Mätning och enheter, 40 uppgifter).
Tredje området i kapitel 7.

Brister:
- Mallfacit: delkorten i 7.14, 7.44, 7.62, 7.68 och 7.127 hade bara ”Metod: Gör enhetsomvandlingarna först …” och
  ”Genomför sedan beräkningen och skriv enheten i slutsvaret.” utan uträkning. Tolv facit hade rubriken ”Enhetsbyte:
  1 km = 1 000 m, 1 kg = 1 000 g, 1 h = 60 min, 1 l = 1 000 ml, 1 m³ = 1 000 l …”, också där det gällde minuter eller
  cl. 7.418–7.429 delade ledtråden ”Hur många av den mindre enheten går det på en av den större?”. Nu har varje steg en
  rubrik med just det samband som används.
- Trasiga formler: ”84 c m” (7.13), ”\frac{1{,}35 g}{c} m^{3}” (7.27), ”1{,}45 m^{3}” (7.69), ”7{,}5 h” (7.125).
- Nästan samma omvandling i flera kort, nu med andra enheter:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 7.126 | 7.03 (m till cm, mm till m) och 7.429 (km till m) | m till dm, mm till dm, km till mil |
  | 7.129 | 7.14 a, 7.131 a (liter till ml) | 3,6 dl mjölk till ml |
  | 7.131 | 7.14 (liter och ml) | dl till ml, ml till cl, m³ till liter |
  | 7.130 a | 7.14 c (kg till g) | 2,5 hg till gram |
  | 7.127 a | 7.62 a, 7.421 (m³ till liter) | 0,85 liter till cm³ |
  | 7.62 c | 7.127 b (cm³ till liter) | 2 500 cm³ till dl |
  | 7.128 | 7.124 a (m² till cm²) | m² till dm² |

- Sammanhang: 7.122 (list), 7.123 (pump i ett vattenverk i stället för ”ett system”), 7.125 (pappersmaskin i stället
  för ”material”), 7.534 (vattentank på en gård).
- Svarsform i uppgiftstexten (”Svara i procent.”, ”Svara i minuter.”, ”Avrunda till …”) är borttagen i 7.69, 7.123,
  7.427, 7.523, 7.524, 7.543 och 7.781–7.784. Svaren lagras exakt, så korrekt avrundade svar godtas (beslut
  2026-10-19). svarEnhet på alla numeriska svar.
- Låsta värden behålls: 7.03 (felrapporter-2026-10-12-0958: svar och decimalform), svarEnhet i 7.123
  (fellogg-2026-11-04-0757) och 7.781–7.784 (ma1-niva3-omgang-b-2026-10-25: nivå 3, svar och inga samma svar som andra
  kort i området). 7.38 hade redan ett bra facit och är orörd.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-matning-enheter-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'matning_enheter'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def flera(varden, enheter, **o):
    n = len(varden)
    return dict(rättSvar=varden, tolerans=[1e-9] * n, svarFormat=['numeriskt'] * n, svarEnhet=enheter, **o)


def bt(g, *par):
    """Byt fraser i den gamla uppgiftstexten. Mellanslag matchar även hårt mellanslag."""
    t = g['t']
    for gammal, ny in par:
        mon = re.escape(gammal).replace(r'\ ', '[ \u00a0]')
        assert len(re.findall(mon, t)) == 1, (g['id'], gammal)
        t = re.sub(mon, lambda _m: ny, t)
    return t


def omv(rubrik, rakning):
    """Ett omvandlingssteg: sambandet i rubriken och uträkningen under."""
    return [li(rubrik, mt(rakning))]


# --- Rena omvandlingar ---------------------------------------------------------------------------------------------

def u_7_03(g):
    har(g, 'Omvandla 2,45 m till cm.')
    return flerdel([('', omv('1 m = 100 cm, så multiplicera med 100', r'2{,}45\cdot100=245\text{ cm}'), '245 cm.',
                     'Hur många centimeter är en meter?', ''),
                    ('', omv('1 m = 1 000 mm, så dela med 1 000', r'\frac{1\,250}{1\,000}=1{,}25\text{ m}'),
                     '1,25 m.', 'Hur många millimeter är en meter?', ''),
                    ('', omv('1 cm = 10 mm, så dela med 10', r'\frac{32}{10}=3{,}2\text{ cm}'), '3,2 cm.',
                     'Hur många millimeter är en centimeter?', '')], g=g)


def u_7_14(g):
    har(g, 'a) 1,5 liter till milliliter')
    return flerdel([('', omv('1 liter = 1 000 ml, så multiplicera med 1 000', r'1{,}5\cdot1\,000=1\,500\text{ ml}'),
                     '1 500 ml.', '1 liter = 1 000 ml.', ''),
                    ('', omv('1 000 ml = 1 liter, så dela med 1 000', r'\frac{250}{1\,000}=0{,}25\text{ liter}'),
                     '0,25 liter.', '1 000 ml = 1 liter, så dela med 1 000.', ''),
                    ('', omv('1 kg = 1 000 g, så multiplicera med 1 000', r'0{,}8\cdot1\,000=800\text{ g}'),
                     '800 g.', '1 kg = 1 000 g.', '')],
                   g=g, **flera([1500, 0.25, 800], ['ml', 'liter', 'g']))


def u_7_36(g):
    har(g, 'De förekommer ofta på läkemedelsförpackningar.')
    return flerdel([('', omv('1 g = 1 000 mg, så multiplicera med 1 000', r'0{,}5\cdot1\,000=500\text{ mg}'),
                     '500 mg.', 'Milli betyder tusendel. Hur många milligram är ett gram?', ''),
                    ('', omv('1 000 mg = 1 g, så dela med 1 000', r'\frac{250}{1\,000}=0{,}25\text{ g}'), '0,25 g.',
                     'Blir talet större eller mindre när du går till den större enheten gram?', ''),
                    ('', omv('1 mg = 1 000 µg, så multiplicera med 1 000', r'1{,}5\cdot1\,000=1\,500\ \mu\text{g}'),
                     '1 500 µg.', 'Mikro betyder miljondel. Ett milligram är 1 000 mikrogram.', '')],
                   g=g, **flera([500, 0.25, 1500], ['mg', 'g', 'µg']))


def u_7_62(g):
    har(g, 'a) 3,5 m³ till liter')
    return flerdel([('', omv('1 m³ = 1 000 liter, så multiplicera med 1 000', r'3{,}5\cdot1\,000=3\,500\text{ liter}'),
                     '3 500 liter.', '1 m³ = 1 000 liter.', ''),
                    ('', omv('1 000 liter = 1 m³, så dela med 1 000', r'\frac{750}{1\,000}=0{,}75\text{ m}^3'),
                     '0,75 m³.', 'Hur många liter går det på en kubikmeter? Blir talet större eller mindre?', ''),
                    ('', omv('1 dl = 100 cm³, så dela med 100', r'\frac{2\,500}{100}=25\text{ dl}'), '25 dl.',
                     '1 liter = 1 000 cm³ och 1 liter = 10 dl. Hur många cm³ är då 1 dl?', '')],
                   g=g, byt=[('2 500 cm³ till liter', '2 500 cm³ till dl')],
                   ledtrad='1 m³ = 1 000 liter, 1 liter = 10 dl och 1 liter = 1 000 cm³.',
                   **flera([3500, 0.75, 25], ['liter', 'm³', 'dl']))


def u_7_68(g):
    har(g, 'En dunk innehåller 18 liter.')
    return flerdel([('', omv('1 liter = 1 000 ml', r'18\cdot1\,000=18\,000\text{ ml}'), '18 000 ml.',
                     '1 liter = 1 000 ml.', ''),
                    ('', omv('1 m³ = 1 000 liter, så dela med 1 000', r'\frac{18}{1\,000}=0{,}018\text{ m}^3'),
                     '0,018 m³.', 'En kubikmeter rymmer 1 000 liter. Är 18 liter mer eller mindre än 1 m³?', '')],
                   g=g, **flera([18000, 0.018], ['ml', 'm³']))


def u_7_124(g):
    har(g, 'a) 1,8 m² till cm²')
    a = [li('1 m = 100 cm, så 1 m² = 100 · 100 cm²', mt(r'1\text{ m}^2=10\,000\text{ cm}^2')),
         li('Multiplicera med 10 000', mt(r'1{,}8\cdot10\,000=18\,000\text{ cm}^2'))]
    b = omv('Från cm² till m²: dela med 10 000', r'\frac{35\,000}{10\,000}=3{,}5\text{ m}^2')
    return flerdel([('', a, '18 000 cm².', '1 m = 100 cm, så 1 m² = 100 · 100 cm².', ''),
                    ('', b, '3,5 m².', '1 m² = 10 000 cm². Blir talet större eller mindre?', '')],
                   g=g, **flera([18000, 3.5], ['cm²', 'm²']))


def u_7_126(g):
    har(g, 'a) 3,45 m till cm')
    return flerdel([('', omv('1 m = 10 dm, så multiplicera med 10', r'3{,}45\cdot10=34{,}5\text{ dm}'), '34,5 dm.',
                     '1 m = 10 dm.', ''),
                    ('', omv('1 dm = 100 mm, så dela med 100', r'\frac{620}{100}=6{,}2\text{ dm}'), '6,2 dm.',
                     '1 dm = 10 cm och 1 cm = 10 mm. Hur många millimeter är en decimeter?', ''),
                    ('', omv('1 mil = 10 km, så dela med 10', r'\frac{2{,}8}{10}=0{,}28\text{ mil}'), '0,28 mil.',
                     'En svensk mil är 10 km.', '')],
                   g=g, byt=[('3,45 m till cm', '3,45 m till dm'), ('620 mm till m', '620 mm till dm'),
                             ('2,8 km till m', '2,8 km till mil')],
                   ledtrad='1 m = 10 dm = 100 cm = 1 000 mm och 1 mil = 10 km.',
                   **flera([34.5, 6.2, 0.28], ['dm', 'dm', 'mil']))


def u_7_127(g):
    har(g, 'a) \\(0{,}85\\) m³ till liter')
    return flerdel([('', omv('1 liter = 1 000 cm³, så multiplicera med 1 000', r'0{,}85\cdot1\,000=850\text{ cm}^3'),
                     '850 cm³.', '1 liter = 1 dm³ = 1 000 cm³.', ''),
                    ('', omv('1 000 cm³ = 1 liter, så dela med 1 000', r'\frac{2\,400}{1\,000}=2{,}4\text{ liter}'),
                     '2,4 liter.', 'Hur många kubikcentimeter rymmer en liter?', ''),
                    ('', omv('1 h = 60 min, så dela med 60', r'\frac{45}{60}=0{,}75\text{ h}'), '0,75 timmar.',
                     'En timme är 60 minuter. Hur stor del av en timme är 45 minuter?', '')],
                   g=g, byt=[('\\(0{,}85\\) m³ till liter', '\\(0{,}85\\) liter till cm³')],
                   ledtrad='1 liter = 1 000 cm³ och 1 timme = 60 minuter.',
                   **flera([850, 2.4, 0.75], ['cm³', 'liter', 'h']))


def u_7_130(g):
    har(g, 'a) 2,5 kg till g')
    return flerdel([('', omv('1 hg = 100 g, så multiplicera med 100', r'2{,}5\cdot100=250\text{ g}'), '250 g.',
                     'Ett hekto (hg) är 100 gram.', ''),
                    ('', omv('1 000 g = 1 kg, så dela med 1 000', r'\frac{840}{1\,000}=0{,}84\text{ kg}'), '0,84 kg.',
                     '1 000 g = 1 kg, så dela med 1 000.', ''),
                    ('', omv('1 ton = 1 000 kg, så multiplicera med 1 000', r'0{,}006\cdot1\,000=6\text{ kg}'),
                     '6 kg.', '1 ton = 1 000 kg.', '')],
                   g=g, byt=[('2,5 kg till g', '2,5 hg till g')],
                   ledtrad='1 hg = 100 g, 1 kg = 1 000 g och 1 ton = 1 000 kg.',
                   **flera([250, 0.84, 6], ['g', 'kg', 'kg']))


def u_7_131(g):
    har(g, 'a) 4,2 L till ml')
    return flerdel([('', omv('1 dl = 100 ml, så multiplicera med 100', r'4{,}2\cdot100=420\text{ ml}'), '420 ml.',
                     'En liter är 10 dl och 1 000 ml. Hur många ml är då 1 dl?', ''),
                    ('', omv('1 cl = 10 ml, så dela med 10', r'\frac{330}{10}=33\text{ cl}'), '33 cl.',
                     'Centi betyder hundradel. 1 cl = 10 ml.', ''),
                    ('', omv('1 m³ = 1 000 liter, så multiplicera med 1 000', r'0{,}035\cdot1\,000=35\text{ liter}'),
                     '35 liter.', '1 m³ = 1 000 liter.', '')],
                   g=g, byt=[('4,2 L till ml', '4,2 dl till ml'), ('750 ml till L', '330 ml till cl')],
                   ledtrad='1 liter = 10 dl = 100 cl = 1 000 ml och 1 m³ = 1 000 liter.',
                   **flera([420, 33, 35], ['ml', 'cl', 'liter']))


def u_7_44(g):
    har(g, 'Gör om mellan de flödesenheter som används i branschen.')
    a = omv('1 minut = 60 sekunder, så multiplicera med 60', r'2{,}5\cdot60=150\text{ liter/min}')
    b = [li('1 timme = 3 600 sekunder', mt(r'2{,}5\cdot3\,600=9\,000\text{ liter/h}')),
         li('1 000 liter = 1 m³', mt(r'\frac{9\,000}{1\,000}=9\text{ m}^3/\text{h}'))]
    c = [li('1 m³ = 1 000 liter', mt(r'0{,}45\cdot1\,000=450\text{ liter/h}')),
         li('1 timme = 60 minuter, så dela med 60', mt(r'\frac{450}{60}=7{,}5\text{ liter/min}'))]
    return flerdel([('', a, '150 liter per minut.', 'Hur många sekunder är en minut?', ''),
                    ('', b, '9 m³ per timme.', 'Räkna först liter per timme. Gör sedan om liter till m³.', ''),
                    ('', c, '7,5 liter per minut.', 'Gör först m³ till liter. På en minut rinner en sextiondel av '
                     'det som rinner på en timme.', '')],
                   g=g, **flera([150, 9, 7.5], ['l/min', 'm³/h', 'l/min']))


def u_7_122(g):
    har(g, 'Omvandla 2,35 m till millimeter.')
    return enkel(omv('1 m = 1 000 mm, så multiplicera med 1 000', r'2{,}35\cdot1\,000=2\,350\text{ mm}'),
                 'Listen är 2 350 mm.',
                 t='En snickare mäter i millimeter. En list är 2,35 m lång. Hur många millimeter är det?',
                 **tal(2350, 'mm'))


def u_7_128(g):
    har(g, 'En yta är 2,4 m². Hur många cm² är det?')
    steg = [li('1 m = 10 dm, så 1 m² = 10 · 10 dm²', mt(r'1\text{ m}^2=100\text{ dm}^2')),
            li('Multiplicera med 100', mt(r'2{,}4\cdot100=240\text{ dm}^2'))]
    return enkel(steg, 'Bordsskivan är 240 dm².', 'En kvadratmeter är en kvadrat med sidan 10 dm.',
                 t='En bordsskiva har arean 2,4 m². Hur många kvadratdecimeter är det?', **tal(240, 'dm²'))


def u_7_129(g):
    har(g, 'Omvandla 3,6 liter till milliliter.')
    return enkel(omv('1 dl = 100 ml, så multiplicera med 100', r'3{,}6\cdot100=360\text{ ml}'), '360 ml mjölk.',
                 'En liter är 10 dl och 1 000 ml. Hur många ml är då 1 dl?',
                 t='Ett recept kräver 3,6 dl mjölk. Du har bara ett mått i milliliter. Hur många milliliter mjölk '
                   'behövs?', **tal(360, 'ml'))


def u_7_418(g):
    har(g, 'En planka är 2 400 mm lång.')
    return enkel(omv('1 000 mm = 1 m, så dela med 1 000', r'\frac{2\,400}{1\,000}=2{,}4\text{ m}'),
                 'Plankan är 2,4 m.', 'Är en meter fler eller färre millimeter än 2 400 mm?')


def u_7_419(g):
    har(g, 'En sjuksköterska ger 0,25 g av ett läkemedel.')
    return enkel(omv('1 g = 1 000 mg, så multiplicera med 1 000', r'0{,}25\cdot1\,000=250\text{ mg}'), '250 mg.',
                 'Ett milligram är en tusendels gram. Ska talet bli större eller mindre?')


def u_7_420(g):
    har(g, 'Ett arbete tar 2 h 45 min.')
    steg = [li('1 h = 60 min', mt(r'2\text{ h}=2\cdot60=120\text{ min}')),
            li('Lägg till de 45 minuterna', mt(r'120+45=165\text{ min}'))]
    return enkel(steg, 'Arbetet tar 165 min.', 'Gör om de två hela timmarna till minuter först.')


def u_7_421(g):
    har(g, 'En tank rymmer 1,5 m³.')
    return enkel(omv('1 m³ = 1 000 liter, så multiplicera med 1 000', r'1{,}5\cdot1\,000=1\,500\text{ liter}'),
                 'Tanken rymmer 1 500 liter.', 'En kubikmeter är en kub med sidan 1 m. Den rymmer 1 000 liter.')


def u_7_422(g):
    har(g, 'Ett golv är 350 cm × 420 cm.')
    steg = [li('Gör sidorna till meter: 100 cm = 1 m', mt(r'350\text{ cm}=3{,}5\text{ m}'),
               mt(r'420\text{ cm}=4{,}2\text{ m}')),
            li('Rektangelns area: längd · bredd', mt(r'3{,}5\cdot4{,}2=14{,}7\text{ m}^2'))]
    return enkel(steg, 'Golvet är 14,7 m².', 'Gör om sidorna till meter innan du multiplicerar.')


def u_7_423(g):
    har(g, 'En flaska innehåller 75 cl.')
    return enkel(omv('1 dl = 10 cl, så dela med 10', r'\frac{75}{10}=7{,}5\text{ dl}'), 'Flaskan innehåller 7,5 dl.',
                 'En liter är 10 dl och 100 cl. Hur många centiliter är då 1 dl?')


def u_7_424(g):
    har(g, 'Ett arbetspass är 7,75 timmar.')
    steg = [li('7 hela timmar och 0,75 timme', mt(r'7{,}75\text{ h}=7\text{ h}+0{,}75\text{ h}')),
            li('1 h = 60 min, så multiplicera decimaldelen med 60', mt(r'0{,}75\cdot60=45\text{ min}'))]
    return enkel(steg, '7 h 45 min.', 'Decimaldelen 0,75 är en del av en timme, inte 75 minuter.')


def u_7_425(g):
    har(g, 'En patient ska få 15 mg per kg kroppsvikt.')
    steg = [li('Dos = dos per kg · kroppsvikt', mt(r'15\cdot62=930\text{ mg}'))]
    return enkel(steg, 'Patienten ska få 930 mg.', 'Varje kilogram kroppsvikt ger 15 mg.',
                 t='En patient ska få 15 mg av ett läkemedel per kg kroppsvikt. Patienten väger 62 kg. Hur stor dos ska '
                   'patienten få?')


def u_7_426(g):
    har(g, 'En mikstur innehåller 40 mg läkemedel per ml.')
    steg = [li('Volym = dos / mängd per ml', mt(r'\frac{300}{40}=7{,}5\text{ ml}')),
            li('Kontroll', mt(r'7{,}5\cdot40=300\text{ mg}'))]
    return enkel(steg, '7,5 ml.', 'Hur många gånger 40 mg är 300 mg?')


def u_7_427(g):
    har(g, 'En vattenkran ger 12 liter per minut.')
    steg = [li('Tid = volym / flöde', mt(r'\frac{180}{12}=15\text{ min}'))]
    return dict(enkel(steg, 'Det tar 15 minuter.', 'Varje minut kommer det 12 liter. Hur många minuter behövs för '
                      '180 liter?', kgInstruktion='Svara i minuter.'),
                t=bt(g, (' Svara i minuter.', '')))


def u_7_428(g):
    har(g, 'En betongplatta är 5 m lång, 4 m bred och 10 cm tjock.')
    steg = [li('Gör tjockleken till meter: 100 cm = 1 m', mt(r'10\text{ cm}=0{,}1\text{ m}')),
            li('Volym = längd · bredd · tjocklek', mt(r'5\cdot4\cdot0{,}1=2\text{ m}^3'))]
    return enkel(steg, 'Det behövs 2 m³ betong.', 'Alla mått måste vara i meter för att volymen ska bli i m³.')


def u_7_429(g):
    har(g, 'En kabelrulle innehåller 0,15 km kabel.')
    return enkel(omv('1 km = 1 000 m, så multiplicera med 1 000', r'0{,}15\cdot1\,000=150\text{ m}'),
                 'Det är 150 m kabel.', 'Hur många meter är en kilometer?')


# --- Tillämpningar -------------------------------------------------------------------------------------------------

def u_7_13(g):
    har(g, 'En rektangulär plåt är 1,25 m lång och 84 cm bred.')
    steg = [li('Gör bredden till meter', mt(r'84\text{ cm}=0{,}84\text{ m}')),
            li('Arean av en plåt: längd · bredd', mt(r'1{,}25\cdot0{,}84=1{,}05\text{ m}^2')),
            li('18 plåtar', mt(r'18\cdot1{,}05=18{,}9\text{ m}^2')),
            li('6 % extra: multiplicera med 1,06', mt(r'18{,}9\cdot1{,}06=20{,}034\text{ m}^2'))]
    return enkel(steg, 'Beställningen motsvarar ungefär 20 m².', **tal(20.034, 'm²'))


def u_7_27(g):
    har(g, 'En yta på 180 m² ska beläggas med ett 25 µm tjockt skikt.')
    a = [li('Tjockleken i meter: 1 µm = 10⁻⁶ m', mt(r'25\ \mu\text{m}=25\cdot10^{-6}\text{ m}')),
         li('Skiktets volym = area · tjocklek', mt(r'180\cdot25\cdot10^{-6}=0{,}0045\text{ m}^3')),
         li('Densiteten i kg/m³: 1 g/cm³ = 1 000 kg/m³', mt(r'1{,}35\text{ g/cm}^3=1\,350\text{ kg/m}^3')),
         li('Massa = volym · densitet', mt(r'0{,}0045\cdot1\,350=6{,}075\text{ kg}'))]
    b = [li('7 % spill: multiplicera med 1,07', mt(r'6{,}075\cdot1{,}07\approx6{,}50\text{ kg}'))]
    return flerdel([('', a, 'Skiktet innehåller ungefär 6,1 kg.',
                     'Gör tjockleken till meter och densiteten till kg/m³ innan du räknar ut volym och massa.', ''),
                    ('', b, 'Det bör beställas ungefär 6,5 kg.', 'Nettomassan ska ökas med 7 %.', '')],
                   g=g, **flera([6.075, 6.075 * 1.07], ['kg', 'kg']))


def u_7_69(g):
    har(g, 'En tank rymmer 1,8 m³ och innehåller redan 0,35 m³.')
    steg = [li('Volymen som återstår', mt(r'1{,}8-0{,}35=1{,}45\text{ m}^3')),
            li('1 m³ = 1 000 liter', mt(r'1{,}45\text{ m}^3=1\,450\text{ liter}')),
            li('Tid = volym / flöde', mt(r'\frac{1\,450}{18}\approx80{,}6\text{ min}')),
            li('Timmar och minuter: 60 min = 1\u00a0h', mt(r'80{,}6\text{ min}=60\text{ min}+20{,}6\text{ min}'),
               p('Det är ungefär 1 h 21 min.'))]
    return dict(enkel(steg, 'Ungefär 80,6 minuter, alltså cirka 1 h 21 min.',
                      rättSvar=[1450 / 18, 1, 1450 / 18 - 60], tolerans=[1e-9, 0, 1e-9],
                      svarFormat=['numeriskt', 'heltal', 'numeriskt'], svarEnhet=['min', 'h', 'min']),
                t=bt(g, ('Svara i minuter och ungefär i timmar och minuter.',
                         'Ange tiden i minuter och i timmar och minuter.')))


def u_7_123(g):
    har(g, 'Ett system körs i 3 h 40 min.')
    a = [li('Tid och volym i samma enheter som flödet',
            mt(r'3\text{ h }40\text{ min}=220\text{ min}=13\,200\text{ s}'), mt(r'7{,}50\text{ m}^3=7\,500\text{ L}')),
         li('Aktiv tid = volym / flöde', mt(r'\frac{7\,500}{0{,}85}\approx8\,824\text{ s}')),
         li('Andel = aktiv tid / hela tiden', mt(r'\frac{8\,824}{13\,200}\approx0{,}668=66{,}8\ \%'))]
    b = [li('72 % av hela tiden', mt(r'0{,}72\cdot13\,200=9\,504\text{ s}')),
         li('Flöde = volym / aktiv tid', mt(r'\frac{7\,500}{9\,504}\approx0{,}789\text{ L/s}'))]
    intro = ('En pump i ett vattenverk är igång i 3 h 40 min men pumpar inte hela tiden. När den pumpar visar '
             'flödesmätaren 0,85 L/s. Totalt har 7,50 m³ vatten passerat.')
    d = flerdel([('Hur stor andel av tiden har pumpen pumpat, om mätaren visar rätt?', a,
                  'Pumpen har pumpat ungefär 66,8 % av tiden.',
                  'Gör tiden till sekunder och volymen till liter. Volym = flöde · tid.', ''),
                 ('Enligt driftloggen pumpade den 72 % av tiden. Vilket flöde skulle pumpen då ha haft, för att '
                  'totalvolymen ska stämma?', b, 'Flödet skulle vara ungefär 0,79 L/s.',
                  'Hur många sekunder är 72 % av hela tiden? Dela volymen med den tiden.', '')],
                intro=intro, ledtrad='Gör tiden till sekunder och volymen till liter. Volym = flöde · aktiv tid.')
    d.update(flera([7500 / 0.85 / 13200 * 100, 7500 / (0.72 * 13200)], ['%', 'L/s']))
    return d


def u_7_125(g):
    har(g, 'En maskin producerar 320 mm material per sekund.')
    steg = [li('Tiden i sekunder: 1 h = 3 600 s', mt(r'7{,}5\cdot3\,600=27\,000\text{ s}')),
            li('Längd = fart · tid', mt(r'320\cdot27\,000=8\,640\,000\text{ mm}')),
            li('1 000 mm = 1 m', mt(r'\frac{8\,640\,000}{1\,000}=8\,640\text{ m}'))]
    return enkel(steg, 'Maskinen matar fram 8 640 m papper.',
                 t='En pappersmaskin matar fram papper med 320 mm per sekund. Hur många meter papper matar den fram på '
                   '7,5 timmar, om den går hela tiden?', **tal(8640, 'm'))


def u_7_523(g):
    har(g, 'Ett kar har innermåtten 2,4 m × 1,5 m × 0,8 m.')
    steg = [li('Volymen i liter: 1 m³ = 1 000 liter', mt(r'2{,}4\cdot1{,}5\cdot0{,}8=2{,}88\text{ m}^3'),
               mt(r'2{,}88\text{ m}^3=2\,880\text{ liter}')),
            li('Nettoflöde = inflöde − läckage', mt(r'18-1{,}5=16{,}5\text{ liter/min}')),
            li('Tid = volym / nettoflöde', mt(r'\frac{2\,880}{16{,}5}\approx174{,}5\text{ min}'))]
    return dict(enkel(steg, 'Det tar ungefär 175 minuter, nästan 3 timmar.', **tal(2880 / 16.5, 'min')),
                t=bt(g, (' Svara i hela minuter.', '')))


def u_7_524(g):
    har(g, 'En patient ska få 1 000 ml dropp under 8 timmar.')
    steg = [li('Totalt antal droppar', mt(r'1\,000\cdot20=20\,000')),
            li('Tiden i minuter', mt(r'8\cdot60=480\text{ min}')),
            li('Droppar per minut', mt(r'\frac{20\,000}{480}\approx41{,}7'),
               p('Droppaggregatet ställs på hela droppar, alltså 42.'))]
    # Ett antal droppar att ställa in: 42 lagras med toleransen 0,5, så att 41,7 godtas men inte 40.
    return dict(enkel(steg, 'Ungefär 42 droppar per minut.', rättSvar=42, tolerans=0.5, svarFormat='numeriskt'),
                t=bt(g, (' Avrunda till heltal.', '')))


def u_7_534(g):
    har(g, 'En behållare rymmer 2,5 m³ vatten.')
    steg = [li('1 m³ = 1 000 liter', mt(r'2{,}5\text{ m}^3=2\,500\text{ liter}')),
            li('Antal hinkar = volym / hinkens volym', mt(r'\frac{2\,500}{12}\approx208{,}3')),
            li('Bara hela hinkar räknas', p('208 hinkar blir fulla. Den 209:e blir inte full.'))]
    return enkel(steg, '208 hela hinkar.', t='En vattentank på en gård rymmer 2,5 m³. Hur många hela hinkar på 12 '
                 'liter kan fyllas från tanken?', **tal(208, 'hinkar'))


def u_7_543(g):
    har(g, 'En kran droppar en droppe per sekund.')
    steg = [li('Sekunder på ett år', mt(r'365\cdot24\cdot3\,600=31\,536\,000\text{ s}')),
            li('Droppar till ml: 20 droppar = 1 ml', mt(r'\frac{31\,536\,000}{20}=1\,576\,800\text{ ml}')),
            li('1 000 ml = 1 liter', mt(r'1\,576\,800\text{ ml}\approx1\,577\text{ liter}')),
            li('Kostnad: 1 m³ = 1 000 liter kostar 45 kr', mt(r'1{,}577\cdot45\approx71\text{ kr}')),
            li('Rimligt?', p('Ungefär 1,6 m³ vatten för drygt 70 kr. Varmvatten kostar mer, eftersom det också ska '
                             'värmas.'))]
    return dict(enkel(steg, 'Ungefär 1 577 liter, som kostar ungefär 71 kr.',
                      **flera([1576.8, 1.5768 * 45], ['liter', 'kr'])),
                t=bt(g, (' Avrunda till hela liter och hela kronor.', '')))


def u_7_781(g):
    har(g, 'En pool är 8,0 m lång och 4,0 m bred.')
    steg = [li('Poolens volym i liter: 1 m³ = 1 000 liter', mt(r'8{,}0\cdot4{,}0\cdot1{,}40=44{,}8\text{ m}^3'),
               mt(r'44{,}8\text{ m}^3=44\,800\text{ liter}')),
            li('Tid = volym / flöde', mt(r'\frac{44\,800}{25}=1\,792\text{ min}')),
            li('60 min = 1 h', mt(r'\frac{1\,792}{60}\approx29{,}9\text{ h}'))]
    return dict(enkel(steg, 'Det tar ungefär 29,9 timmar.', **tal(1792 / 60, 'h')),
                t=bt(g, (' Avrunda till en decimal.', '')))


def u_7_782(g):
    har(g, 'En stålbalk är 6,0 m lång och har tvärsnittsarean 24 cm².')
    steg = [li('Längden i cm, så att volymen blir i cm³', mt(r'6{,}0\text{ m}=600\text{ cm}')),
            li('Volym = tvärsnittsarea · längd', mt(r'24\cdot600=14\,400\text{ cm}^3')),
            li('Massa = volym · densitet', mt(r'14\,400\cdot7{,}85=113\,040\text{ g}\approx113\text{ kg}'))]
    return dict(enkel(steg, 'Balken väger ungefär 113 kg.', **tal(113.04, 'kg')),
                t=bt(g, (' Avrunda till hela kilogram.', '')))


def u_7_783(g):
    har(g, 'En patient ska få 500 ml vätska jämnt fördelat under 4 timmar.')
    steg = [li('a) Flöde = volym / tid', mt(r'\frac{500\text{ ml}}{4\text{ h}}=125\text{ ml/h}')),
            li('b) 15 min = 0,25 h', mt(r'2\text{ h }15\text{ min}=2{,}25\text{ h}')),
            li('b) Det som har runnit in', mt(r'125\cdot2{,}25=281{,}25\text{ ml}')),
            li('b) Det som återstår', mt(r'500-281{,}25=218{,}75\approx219\text{ ml}'))]
    return dict(enkel(steg, 'a) 125 ml/h  b) ungefär 219 ml', **flera([125, 218.75], ['ml/h', 'ml'])),
                t=bt(g, ('a) Vilket flöde ska pumpen ställas på, i ml/h?',
                         'a) Hur många milliliter per timme ska pumpen ställas på?'),
                     (' Avrunda till hela milliliter.', '')))


def u_7_784(g):
    har(g, 'En löpare springer 10 km på 48 min 30 s.')
    steg = [li('Tiden i sekunder', mt(r'48\cdot60+30=2\,910\text{ s}')),
            li('Medelfart i m/s: meter / sekunder', mt(r'\frac{10\,000}{2\,910}\approx3{,}4\text{ m/s}')),
            li('Medelfart i km/h: kilometer / timmar', mt(r'2\,910\text{ s}=\frac{2\,910}{3\,600}\text{ h}'),
               mt(r'\frac{10}{2\,910/3\,600}\approx12{,}4\text{ km/h}')),
            li('Kontroll: 1 m/s = 3,6 km/h', mt(r'3{,}44\cdot3{,}6\approx12{,}4'))]
    return dict(enkel(steg, '3,4 m/s och 12,4 km/h.',
                      **flera([10000 / 2910, 10 / (2910 / 3600)], ['m/s', 'km/h'])),
                t=bt(g, (' Avrunda till en decimal.', '')))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
