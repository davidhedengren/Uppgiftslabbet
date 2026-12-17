r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `kostnadsberakningar` (Kostnadsberäkningar, 51 uppgifter).
Sjunde området i kapitel 7.

Brister:
- Mallrubrikerna ”Antal gånger pris per styck” (nio facit), ”Totalkostnad: summera alla delkostnader” (sju),
  ”Moms: pris inkl. moms = pris exkl. moms · (1 + momssats)” (åtta), ”Rabatt/Påslag/Tillägg: multiplicera med
  förändringsfaktorn” och ”Procent av ett tal …” är ersatta med rubriker som säger vad som räknas ut.
- 7.470–7.485 delade ledtråden ”Dela upp kostnaden i delar: material, arbete och eventuella fasta avgifter …”, också
  där det inte finns några delar (moms, rabatt, bruttovinst). Delkorten i 7.31, 7.84, 7.169 och 7.170 hade huvudkortets
  ledtråd. Alla har nu egna ledtrådar.
- Delkortet 7.166 a började mitt i ett tal (”000 kr/år i drift …”), eftersom inledningen var avklippt. Uppgiften
  hade dessutom erbjudandena A och B och svarsalternativen A–D. Nu heter erbjudandena panna och bergvärme.
- Trasiga enheter ”k r” (7.162, 7.165, 7.168, 7.171, 7.484) och ”60 W=0,06 kW” utan textenhet. 7.171 hade b och c
  inuti a:s steg.
- ”Svara i kr.” i uppgiftstexten (7.07, 7.163, 7.165, 7.167, 7.168, 7.789) och avrundningskrav i kgInstruktion (7.07,
  7.162, 7.532, 7.747) är borttagna. Svar som var text (”2320”, ”456” …) är nu tal med enheten kr, och 7.162, 7.19
  och 7.532 lagras exakt.
- 7.168 hade hela uträkningen i ledtråden (”24·180·0,88·1,25”).
- Nya tal eller sammanhang där kort liknade varandra för mycket:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.165 | 5,5 timmar (hade samma svar som 7.31 a) | 4 710 kr |
  | 7.478 | pellets 3,78 kr/kg (var bensin som 7.747) | 793,80 kr |
  | 7.483 | glasskiosk (var kaffe som 7.792) | 60 glassar |
  | 7.167 | 14 stolar och frakt (var samma text som 7.163) | 3 820 kr |

- Låsta värden behålls: 7.07 (felrapporter-2026-10-12-0958), 7.740–7.751 (ma1-omgang-d-2026-10-24) och 7.789–7.792
  (fellogg-2026-11-04-0757, ma1-niva3-omgang-b-2026-10-25).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-kostnadsberakningar-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'kostnadsberakningar'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def flera(varden, enheter, **o):
    n = len(varden)
    return dict(rättSvar=varden, tolerans=[1e-9] * n, svarFormat=['numeriskt'] * n, svarEnhet=enheter, **o)


def bt(g, *par):
    t = g['t']
    for gammal, ny in par:
        mon = re.escape(gammal).replace(r'\ ', '[ \u00a0]')
        assert len(re.findall(mon, t)) == 1, (g['id'], gammal)
        t = re.sub(mon, lambda _m: ny, t)
    return t


# --- Pris gånger antal ---------------------------------------------------------------------------------------------

def u_7_20(g):
    har(g, 'Material kostar 160 kr/m². Vad kostar 14,5 m²?')
    steg = [li('Kostnad = area · pris per m²', mt(r'14{,}5\cdot160=2\,320\text{ kr}'))]
    return enkel(steg, '2 320 kr', 'Varje kvadratmeter kostar 160 kr. Hur många kvadratmeter köps?',
                 t='Klinker kostar 160 kr/m². Vad kostar 14,5 m² klinker?', **tal(2320, 'kr'))


def u_7_70(g):
    har(g, '12 delar kostar 38 kr styck.')
    steg = [li('Kostnad = antal · pris per boll', mt(r'12\cdot38=456\text{ kr}'))]
    return enkel(steg, '456 kr', t='En fotbollsklubb köper 12 tennisbollar för 38 kr styck. Vad kostar bollarna?',
                 **tal(456, 'kr'))


def u_7_470(g):
    har(g, 'Material kostar 185 kr/m². Hur mycket kostar 12 m²?')
    steg = [li('Kostnad = area · pris per m²', mt(r'12\cdot185=2\,220\text{ kr}'))]
    return enkel(steg, '2 220 kr', 'Varje kvadratmeter matta kostar 185 kr.',
                 t='En heltäckningsmatta kostar 185 kr/m². Vad kostar 12 m² matta?')


def u_7_471(g):
    har(g, 'En hantverkare tar 550 kr/timme och arbetar 6 timmar.')
    steg = [li('Arbetskostnad = antal timmar · timpris', mt(r'6\cdot550=3\,300\text{ kr}'))]
    return enkel(steg, '3 300 kr', 'Varje timme kostar 550 kr.')


def u_7_478(g):
    har(g, 'Bensin kostar 18,90 kr/liter.')
    steg = [li('Kostnad = vikt · pris per kg', mt(r'210\cdot3{,}78=793{,}80\text{ kr}'))]
    return enkel(steg, '793,80 kr', 'Multiplicera antalet kilogram med priset per kilogram.',
                 t='Pellets till en villapanna kostar 3,78 kr/kg. Vad kostar 210 kg pellets?')


def u_7_747(g):
    har(g, 'Displayen på en bensinpump visar mängd och literpris.')
    steg = [li('Kostnad = antal liter · literpris', p('Läs av mängd och literpris på displayen.'),
               mt(r'45{,}30\cdot19{,}40=878{,}82\text{ kr}'))]
    return enkel(steg, '878,82 kr', kgInstruktion=None, **tal(878.82, 'kr'))


def u_7_170(g):
    har(g, 'En förpackning förbrukningsmaterial kostar 189 kr.')
    a = [li('Pris för 5 paket', mt(r'5\cdot189=945\text{ kr}'))]
    b = [li('Pris för 12 paket', mt(r'12\cdot189=2\,268\text{ kr}'))]
    c = [li('Priset för 12 paket utan rabatt', mt(r'12\cdot189=2\,268\text{ kr}')),
         li('10 % rabatt: man betalar 90 %', mt(r'2\,268\cdot0{,}90=2\,041{,}20\text{ kr}'))]
    return flerdel([('Vad kostar 5 paket?', a, '945 kr', 'Multiplicera priset för ett paket med antalet.', ''),
                    ('Vad kostar 12 paket?', b, '2 268 kr', 'Multiplicera priset för ett paket med antalet.', ''),
                    ('Den som köper 12 paket får 10 % rabatt. Vad blir priset då?', c, '2 041,20 kr',
                     '10 % rabatt betyder att man betalar 90 % av priset.', '')],
                   intro='Ett paket med skyddshandskar kostar 189 kr.',
                   ledtrad='10 % rabatt betyder att man betalar 90 % av ordinarie pris.',
                   **flera([945, 2268, 2041.2], ['kr', 'kr', 'kr']))


# --- Flera delkostnader --------------------------------------------------------------------------------------------

def u_7_07(g):
    har(g, 'Material kostar 780 kr och arbetet 1 250 kr.')
    a = [li('Material och arbete tillsammans', mt(r'780+1\,250=2\,030\text{ kr}'))]
    b = [li('Avgiften räknas på summan av material och arbete', mt(r'780+1\,250=2\,030\text{ kr}')),
         li('6 % av 2 030 kr', mt(r'0{,}06\cdot2\,030=121{,}80\text{ kr}'))]
    c = [li('Summan av material och arbete', mt(r'780+1\,250=2\,030\text{ kr}')),
         li('Lägg till avgiften på 6 %', mt(r'0{,}06\cdot2\,030=121{,}80\text{ kr}'),
            mt(r'2\,030+121{,}80=2\,151{,}80\text{ kr}'))]
    return flerdel([('Vad kostar material och arbete tillsammans?', a, '2 030 kr',
                     'Addera kostnaden för material och arbete.', ''),
                    ('Hur stor är administrationsavgiften?', b, '121,80 kr',
                     'Räkna ut 6 % av materialets och arbetets sammanlagda kostnad.', '', {'kgInstruktion': None}),
                    ('Vad blir totalkostnaden?', c, '2 151,80 kr',
                     'Räkna ut avgiften och lägg den till materialets och arbetets kostnad.', '',
                     {'kgInstruktion': None})],
                   intro='På en faktura från en låssmed kostar materialet 780 kr och arbetet 1 250 kr. Dessutom '
                         'tillkommer en administrationsavgift på 6 % av summan av material och arbete.',
                   kgInstruktion=None, **flera([2030, 121.8, 2151.8], ['kr', 'kr', 'kr']))


def u_7_162(g):
    har(g, 'Ett golv har arean 46 m². Golvmaterialet kostar 285 kr per m².')
    steg = [li('Golvmaterial med 7 % spill', mt(r'46\cdot1{,}07=49{,}22\text{ m}^2')),
            li('Materialets pris', mt(r'49{,}22\cdot285=14\,027{,}70\text{ kr}')),
            li('Lägg till frakten', mt(r'14\,027{,}70+650=14\,677{,}70\text{ kr}'))]
    return enkel(steg, '14 677,70 kr', kgInstruktion=None, **tal(14677.7, 'kr'))


def u_7_163(g):
    har(g, 'Du beställer 18 varor som kostar 42 kr styck. Frakten kostar 295 kr.')
    steg = [li('Flaskornas pris', mt(r'18\cdot42=756\text{ kr}')),
            li('Lägg till frakten', mt(r'756+295=1\,051\text{ kr}'))]
    return enkel(steg, '1 051 kr',
                 t='En idrottsförening beställer 18 vattenflaskor med tryck för 42 kr styck. Frakten kostar 295 kr. '
                   'Vad kostar beställningen?', **tal(1051, 'kr'))


def u_7_165(g):
    har(g, 'Ett jobb kräver 6,5 arbetstimmar à 520 kr och material för 1 850 kr.')
    steg = [li('Arbetskostnad = timmar · timpris', mt(r'5{,}5\cdot520=2\,860\text{ kr}')),
            li('Lägg till materialet', mt(r'2\,860+1\,850=4\,710\text{ kr}'))]
    return enkel(steg, '4 710 kr', 'Räkna ut vad arbetstimmarna kostar och lägg sedan till materialet.',
                 t='En golvslipare arbetar 5,5 timmar för 520 kr i timmen och använder material för 1 850 kr. Vad '
                   'blir totalkostnaden?', **tal(4710, 'kr'))


def u_7_167(g):
    har(g, 'Material kostar 245 kr per enhet och det behövs 14 enheter.')
    steg = [li('Stolarnas pris', mt(r'14\cdot245=3\,430\text{ kr}')),
            li('Lägg till frakten', mt(r'3\,430+390=3\,820\text{ kr}'))]
    return enkel(steg, '3 820 kr', 'Räkna ut vad stolarna kostar och lägg till frakten.',
                 t='En skola beställer 14 stolar för 245 kr styck. Frakten kostar 390 kr. Vad blir totalkostnaden?',
                 **tal(3820, 'kr'))


def u_7_474(g):
    har(g, 'Ett jobb kostar 4 200 kr i arbete och 1 850 kr i material.')
    steg = [li('Arbete + material + framkörning', mt(r'4\,200+1\,850+395=6\,445\text{ kr}'))]
    return enkel(steg, '6 445 kr', 'Alla tre kostnaderna ska betalas. Lägg ihop dem.')


def u_7_479(g):
    har(g, 'En elektriker arbetar 3,5 timmar à 620 kr/timme')
    steg = [li('Arbetskostnad = timmar · timpris', mt(r'3{,}5\cdot620=2\,170\text{ kr}')),
            li('Lägg till materialet', mt(r'2\,170+1\,280=3\,450\text{ kr}'))]
    return enkel(steg, '3 450 kr', 'Vad kostar 3,5 timmar? Lägg sedan till materialet.')


def u_7_482(g):
    har(g, 'Hyra av en släpvagn kostar 250 kr per dygn plus 3 kr per km.')
    steg = [li('Hyra för 2 dygn', mt(r'2\cdot250=500\text{ kr}')),
            li('Kostnad för 140 km', mt(r'140\cdot3=420\text{ kr}')),
            li('Total hyra', mt(r'500+420=920\text{ kr}'))]
    return enkel(steg, '920 kr', 'Räkna ut dygnshyran och kilometerkostnaden var för sig.')


def u_7_484(g):
    har(g, 'En lampa drar 60 W och lyser 5 timmar om dagen i 30 dagar.')
    steg = [li('Effekten i kilowatt', mt(r'60\text{ W}=0{,}06\text{ kW}')),
            li('Energi = effekt · tid', mt(r'0{,}06\cdot5\cdot30=9\text{ kWh}')),
            li('Kostnad = energi · pris per kWh', mt(r'9\cdot1{,}50=13{,}50\text{ kr}'))]
    return enkel(steg, '13,50 kr', 'Gör om 60 W till kW. Hur många timmar lyser lampan sammanlagt?')


def u_7_746(g):
    har(g, 'En varmvattenberedare har effekten 3 kW')
    steg = [li('Energi = effekt · tid', mt(r'3\cdot2\cdot30=180\text{ kWh}')),
            li('Kostnad = energi · pris per kWh', mt(r'180\cdot1{,}80=324\text{ kr}'))]
    return enkel(steg, '324 kr')


def u_7_740(g):
    har(g, 'En elektriker lämnar en offert.')
    steg = [li('Arbetskostnad: 4 timmar à 560 kr', p('Läs av timmar, timpris och material i offerten.'),
               mt(r'4\cdot560=2\,240\text{ kr}')),
            li('Lägg till materialet', mt(r'2\,240+1\,950=4\,190\text{ kr}'))]
    return enkel(steg, '4 190 kr')


def u_7_169(g):
    har(g, 'Ett VVS-arbete tar 3 timmar. Timpriset är 620 kr och materialet kostar 940 kr.')
    a = [li('Arbetskostnad = timmar · timpris', mt(r'3\cdot620=1\,860\text{ kr}'))]
    b = [li('Arbetstiden kostar', mt(r'3\cdot620=1\,860\text{ kr}')),
         li('Lägg till materialet', mt(r'1\,860+940=2\,800\text{ kr}'))]
    c = [li('Pris utan moms', mt(r'3\cdot620+940=2\,800\text{ kr}')),
         li('25 % moms: multiplicera med 1,25', mt(r'2\,800\cdot1{,}25=3\,500\text{ kr}'))]
    return flerdel([('Vad kostar arbetstiden?', a, '1 860 kr', 'Varje timme kostar 620 kr.', ''),
                    ('Vad blir totalkostnaden utan moms?', b, '2 800 kr',
                     'Lägg ihop arbetstiden och materialet.', ''),
                    ('Vad blir priset med 25 % moms?', c, '3 500 kr',
                     'Momsen läggs på hela summan av arbete och material.', '')],
                   intro='En rörmokare byter en blandare. Arbetet tar 3 timmar, timpriset är 620 kr och materialet '
                         'kostar 940 kr. Priserna är utan moms.',
                   **flera([1860, 2800, 3500], ['kr', 'kr', 'kr']))


def u_7_171(g):
    har(g, 'Ett jobb tar 7 timmar och timpriset är 480 kr. Materialet kostar 2 350 kr.')
    a = [li('Arbetskostnad = timmar · timpris', mt(r'7\cdot480=3\,360\text{ kr}'))]
    b = [li('Arbetet kostar', mt(r'7\cdot480=3\,360\text{ kr}')),
         li('Lägg till materialet', mt(r'3\,360+2\,350=5\,710\text{ kr}'))]
    c = [li('Rabatten gäller bara materialet', mt(r'2\,350\cdot0{,}90=2\,115\text{ kr}')),
         li('Arbete + rabatterat material', mt(r'7\cdot480+2\,115=5\,475\text{ kr}'))]
    return flerdel([('Vad kostar arbetet?', a, '3 360 kr', 'Varje timme kostar 480 kr.', ''),
                    ('Vad blir den totala kostnaden?', b, '5 710 kr', 'Lägg ihop arbete och material.', ''),
                    ('Plattsättaren ger 10 % rabatt på materialet. Vad blir då den totala kostnaden?', c, '5 475 kr',
                     'Rabatten gäller bara materialet, inte arbetet.', '')],
                   intro='En plattsättare arbetar 7 timmar för 480 kr i timmen. Materialet kostar 2 350 kr.',
                   **flera([3360, 5710, 5475], ['kr', 'kr', 'kr']))


def u_7_31(g):
    har(g, 'Ett arbete tar 4,5 timmar. Timpriset är 640 kr och materialet kostar 2 350 kr.')
    a = [li('Arbetskostnad = timmar · timpris', mt(r'4{,}5\cdot640=2\,880\text{ kr}')),
         li('Lägg till materialet', mt(r'2\,880+2\,350=5\,230\text{ kr}'))]
    b = [li('Pris utan moms', mt(r'4{,}5\cdot640+2\,350=5\,230\text{ kr}')),
         li('25 % moms: multiplicera med 1,25', mt(r'5\,230\cdot1{,}25=6\,537{,}50\text{ kr}'))]
    c = [li('Priset med moms', mt(r'(4{,}5\cdot640+2\,350)\cdot1{,}25'), mt(r'=6\,537{,}50\text{ kr}')),
         li('Jämför med offerten', p('6 537,50 kr är 537,50 kr mer än 6 000 kr.'))]
    return flerdel([('Vad kostar arbetet utan moms?', a, '5 230 kr',
                     'Räkna ut vad timmarna kostar och lägg till materialet.', ''),
                    ('Momsen är 25 %. Vad blir priset med moms?', b, '6 537,50 kr',
                     'Momsen läggs på hela summan av arbete och material.', ''),
                    ('Kunden har räknat med att det ska kosta högst 6 000 kr med moms. Räcker det?', c,
                     'Nej, det fattas 537,50 kr.', 'Räkna ut priset med moms och jämför med 6 000 kr.', '')],
                   intro='En målare arbetar 4,5 timmar. Timpriset är 640 kr och materialet kostar 2 350 kr. Priserna '
                         'är utan moms.')


def u_7_531(g):
    har(g, 'En hantverkare renoverar ett badrum.')
    steg = [li('Material med 15 % påslag och 25 % moms', mt(r'8\,000\cdot1{,}15\cdot1{,}25=11\,500\text{ kr}')),
            li('Arbete med 25 % moms', mt(r'12\cdot450\cdot1{,}25=6\,750\text{ kr}')),
            li('ROT-avdraget gäller bara arbetet', mt(r'0{,}30\cdot6\,750=2\,025\text{ kr}')),
            li('Det kunden betalar', mt(r'11\,500+6\,750-2\,025=16\,225\text{ kr}'))]
    return enkel(steg, '16 225 kr', **tal(16225, 'kr'))


def u_7_532(g):
    har(g, 'Ett golv på 24 m² ska läggas med laminat som kostar 189 kr/m².')
    steg = [li('Laminat med 8 % spill', mt(r'24\cdot1{,}08=25{,}92\text{ m}^2')),
            li('Laminatets pris', mt(r'25{,}92\cdot189=4\,898{,}88\text{ kr}')),
            li('Golvlistens pris', mt(r'20\cdot45=900\text{ kr}')),
            li('Allt material', mt(r'4\,898{,}88+900=5\,798{,}88\text{ kr}'))]
    return enkel(steg, 'Ungefär 5 799 kr.', kgInstruktion=None, **tal(5798.88, 'kr'))


def u_7_790(g):
    har(g, 'En snickare räknar med 3 arbetsdagar à 7,5 timmar.')
    steg = [li('Arbetskostnad: 3 dagar à 7,5 timmar', mt(r'3\cdot7{,}5\cdot520=11\,700\text{ kr}')),
            li('Lägg till materialet', mt(r'11\,700+4\,800=16\,500\text{ kr}')),
            li('Lägg på 25 % moms: multiplicera med 1,25', mt(r'16\,500\cdot1{,}25=20\,625\text{ kr}'))]
    return enkel(steg, '20 625 kr')


def u_7_748(g):
    har(g, 'En snickare tar 600 kr per timme exklusive moms och arbetar 7 timmar.')
    steg = [li('Arbete och material utan moms', mt(r'7\cdot600+2\,400=6\,600\text{ kr}')),
            li('25 % moms på hela beloppet', mt(r'6\,600\cdot1{,}25=8\,250\text{ kr}'))]
    return enkel(steg, '8 250 kr')


# --- Moms, rabatt och påslag ---------------------------------------------------------------------------------------

def u_7_472(g):
    har(g, 'En vara kostar 240 kr exklusive moms.')
    steg = [li('25 % moms: priset blir 125 %', mt(r'240\cdot1{,}25=300\text{ kr}'))]
    return enkel(steg, '300 kr', 'Med moms betalar man 100 % + 25 % av priset.',
                 t='Ett par hörlurar kostar 240 kr utan moms. Momsen är 25 %. Vad kostar hörlurarna med moms?')


def u_7_473(g):
    har(g, 'En vara kostar 500 kr inklusive 25 % moms.')
    steg = [li('500 kr är 125 % av priset utan moms', mt(r'x\cdot1{,}25=500')),
            li('Dela med 1,25', mt(r'x=\frac{500}{1{,}25}=400\text{ kr}'))]
    return enkel(steg, '400 kr', 'Priset med moms är 125 % av priset utan moms. Gå baklänges.',
                 t='En brödrost kostar 500 kr med 25 % moms. Vad kostar den utan moms?')


def u_7_481(g):
    har(g, 'En målare offererar 12 000 kr exklusive moms för ett jobb.')
    steg = [li('25 % moms: multiplicera med 1,25', mt(r'12\,000\cdot1{,}25=15\,000\text{ kr}'))]
    return enkel(steg, '15 000 kr', 'Vilken förändringsfaktor hör till 25 % mer?')


def u_7_751(g):
    har(g, 'Livsmedel har 12 % moms.')
    steg = [li('12 % moms: multiplicera med 1,12', mt(r'240\cdot1{,}12=268{,}80\text{ kr}'))]
    return enkel(steg, '268,80 kr')


def u_7_741(g):
    har(g, 'På ett kvitto står att totalpriset är 1 250 kr inklusive 25 % moms.')
    steg = [li('Priset utan moms: 1 250 kr är 125 %', mt(r'\frac{1\,250}{1{,}25}=1\,000\text{ kr}')),
            li('Momsen är skillnaden', mt(r'1\,250-1\,000=250\text{ kr}'))]
    return enkel(steg, '250 kr')


def u_7_789(g):
    har(g, 'En cykel kostar 2 250 kr inklusive 25 % moms.')
    t = bt(g, (' Svara i kronor.', ''))
    return dict(t=t)


def u_7_84(g):
    har(g, 'En vara kostar 4 200 kr. Du får 8 % rabatt.')
    a = [li('8 % av 4 200 kr', mt(r'0{,}08\cdot4\,200=336\text{ kr}'))]
    b = [li('Rabatten i kronor', mt(r'0{,}08\cdot4\,200=336\text{ kr}')),
         li('Dra bort rabatten från priset', mt(r'4\,200-336=3\,864\text{ kr}'))]
    return flerdel([('Hur många kronor är rabatten?', a, '336 kr', 'Räkna ut 8 % av 4 200 kr.', ''),
                    ('Vad kostar tvättmaskinen efter rabatten?', b, '3 864 kr',
                     'Dra bort rabatten från det ordinarie priset.', '')],
                   intro='En tvättmaskin kostar 4 200 kr. Du får 8 % rabatt.',
                   **flera([336, 3864], ['kr', 'kr']))


def u_7_480(g):
    har(g, 'Ett företag har rabatt 15 % på material.')
    steg = [li('15 % rabatt: man betalar 85 %', mt(r'6\,400\cdot0{,}85=5\,440\text{ kr}'))]
    return enkel(steg, '5 440 kr', 'Hur många procent av listpriset betalar företaget?')


def u_7_745(g):
    har(g, 'Du har en rabattkupong.')
    steg = [li('20 % rabatt: man betalar 80 %', p('Kupongen ger 20 % rabatt på hjälmen.'),
               mt(r'1\,499\cdot0{,}80=1\,199{,}20\text{ kr}'))]
    return enkel(steg, '1 199,20 kr')


def u_7_168(g):
    har(g, 'Du köper 24 varor som kostar 180 kr styck utan moms.')
    steg = [li('Pris utan rabatt och moms', mt(r'24\cdot180=4\,320\text{ kr}')),
            li('12 % rabatt: man betalar 88 %', mt(r'4\,320\cdot0{,}88=3\,801{,}60\text{ kr}')),
            li('25 % moms på det rabatterade priset', mt(r'3\,801{,}60\cdot1{,}25=4\,752\text{ kr}'))]
    return enkel(steg, '4 752 kr', 'Gör rabatten först och lägg sedan på momsen på det rabatterade priset.',
                 t='En restaurang köper 24 tallrikar för 180 kr styck utan moms. Restaurangen får 12 % rabatt. Därefter '
                   'läggs 25 % moms på det rabatterade priset. Vad blir priset med moms?', **tal(4752, 'kr'))


def u_7_477(g):
    har(g, 'En vara köps in för 80 kr. Butiken lägger på 60 %.')
    steg = [li('60 % påslag: priset blir 160 %', mt(r'80\cdot1{,}60=128\text{ kr}'))]
    return enkel(steg, '128 kr', 'Påslaget läggs till inköpspriset: 100 % + 60 %.',
                 t='En butik köper in en mössa för 80 kr och lägger på 60 %. Vad blir försäljningspriset?')


def u_7_744(g):
    har(g, 'En butik köper in en lampa för 200 kr.')
    steg = [li('40 % påslag: multiplicera med 1,40', mt(r'200\cdot1{,}40=280\text{ kr}')),
            li('25 % moms: multiplicera med 1,25', mt(r'280\cdot1{,}25=350\text{ kr}'))]
    return enkel(steg, '350 kr')


def u_7_485(g):
    har(g, 'En timlön är 165 kr. OB-tillägget är 40 % på kvällar.')
    steg = [li('40 % tillägg: lönen blir 140 %', mt(r'165\cdot1{,}40=231\text{ kr}'))]
    return enkel(steg, '231 kr', 'På kvällen får man 100 % + 40 % av den vanliga timlönen.',
                 t='Ett butiksbiträde har timlönen 165 kr. På kvällar är OB-tillägget 40 %. Vilken timlön gäller på '
                   'kvällen?')


def u_7_791(g):
    har(g, 'En butik säljer en jacka för 1 495 kr inklusive 25 % moms.')
    steg = [li('Ta bort momsen: dela med 1,25', mt(r'\frac{1\,495}{1{,}25}=1\,196\text{ kr}')),
            li('Ta bort påslaget: 130 % påslag ger 230 %', mt(r'\frac{1\,196}{2{,}30}=520\text{ kr}'))]
    return enkel(steg, '520 kr')


# --- Vinst, täckning och jämförelser -------------------------------------------------------------------------------

def u_7_475(g):
    har(g, 'En frisör tar 450 kr för en klippning.')
    steg = [li('Det som blir kvar per kund', mt(r'450-35=415\text{ kr}')),
            li('För 8 kunder', mt(r'8\cdot415=3\,320\text{ kr}'))]
    return enkel(steg, '3 320 kr', 'Hur mycket blir kvar för en kund när materialet är betalt?')


def u_7_476(g):
    har(g, 'En restaurang köper in en rätt för 42 kr och säljer den för 145 kr.')
    steg = [li('Bruttovinst = försäljningspris − inköpspris', mt(r'145-42=103\text{ kr}'))]
    return enkel(steg, '103 kr', 'Bruttovinsten är skillnaden mellan vad restaurangen får och vad den betalar.')


def u_7_483(g):
    har(g, 'En kaffe kostar 32 kr i försäljningspris och 7 kr att tillverka.')
    steg = [li('Det som varje glass ger', mt(r'32-7=25\text{ kr}')),
            li('Så många glassar betalar den fasta kostnaden', mt(r'\frac{1\,500}{25}=60'))]
    return enkel(steg, '60 glassar', 'Hur mycket blir kvar av varje glass när tillverkningen är betald?',
                 t='En glasskiosk säljer en glass för 32 kr, och den kostar 7 kr att tillverka. Kiosken har en fast '
                   'kostnad på 1 500 kr per dag. Hur många glassar måste säljas för att täcka den fasta kostnaden?',
                 svarEnhet='glassar')


def u_7_749(g):
    har(g, 'En matbil har fasta kostnader på 1 500 kr per dag.')
    steg = [li('Antal portioner = fasta kostnader / täckning per portion', mt(r'\frac{1\,500}{45}\approx33{,}3')),
            li('Avrunda uppåt', p('33 portioner räcker inte, så det behövs 34.'))]
    return enkel(steg, '34 portioner')


def u_7_792(g):
    har(g, 'Ett kafé köper en kaffemaskin för 18 000 kr.')
    steg = [li('Det som varje kopp ger', mt(r'25-3{,}50=21{,}50\text{ kr}')),
            li('Dela maskinens pris med det och avrunda uppåt', mt(r'\frac{18\,000}{21{,}50}\approx837{,}2'),
               p('Efter 837 koppar saknas fortfarande några kronor, så det behövs 838 koppar.'))]
    return enkel(steg, '838 koppar')


def u_7_71(g):
    har(g, 'En sats har fast startkostnad 1800 kr och rörlig kostnad 72 kr per producerad enhet.')
    steg = [li('Kostnad och antal tårtor som kan säljas', p('Om \\(n\\) tårtor bakas blir kostnaden '
                                                             '\\(1\\,800+72n\\) kr, men bara \\(0{,}94n\\) kan säljas.')),
            li('Kostnaden per såld tårta får vara högst 90 kr', mt(r'\frac{1\,800+72n}{0{,}94n}\le90')),
            li('Multiplicera båda leden med 0,94n', mt(r'1\,800+72n\le84{,}6n'), mt(r'1\,800\le12{,}6n'),
               mt(r'n\ge\frac{1\,800}{12{,}6}\approx142{,}9')),
            li('Avrunda uppåt till ett helt antal', p('142 tårtor räcker inte, så det behövs minst 143.'))]
    return enkel(steg, 'Minst 143 tårtor.',
                 t='<p>Ett bageri bakar tårtor. Varje omgång har en fast kostnad på 1 800 kr, och varje tårta kostar '
                   '72 kr i råvaror. I genomsnitt blir 6 % av tårtorna fel och kan inte säljas. Kostnaden per tårta '
                   'som säljs får vara högst 90 kr.</p><p>Hur många tårtor måste bakas, minst?</p>',
                 **tal(143, 'tårtor'))


def u_7_19(g):
    har(g, 'Företag A tar 950 kr i startavgift och 410 kr per timme.')
    steg = [li('Kostnad för varje firma efter t timmar', mt(r'A=950+410t'), mt(r'B=520t')),
            li('Sätt kostnaderna lika', mt(r'950+410t=520t'), mt(r'950=110t')),
            li('Dela med 110', mt(r't=\frac{950}{110}\approx8{,}64'))]
    return enkel(steg, 'Efter ungefär 8,6 timmar.',
                 t='Firma A tar 950 kr i framkörningsavgift och 410 kr per timme. Firma B tar 520 kr per timme och '
                   'ingen framkörningsavgift. Efter hur många timmar kostar de lika mycket?',
                 **tal(95 / 11, 'h'))


def u_7_743(g):
    har(g, 'Grafen visar priset för två taxibolag')
    steg = [li('Ställ upp kostnaderna', p('Läs av startavgift och pris per km i grafen.'), mt(r'A=50+15x'),
               mt(r'B=90+10x')),
            li('Sätt dem lika', mt(r'50+15x=90+10x'), mt(r'5x=40'), mt(r'x=8'))]
    return enkel(steg, '8 km')


def u_7_742(g):
    har(g, 'En verktygsuthyrning har prislistan nedan.')
    steg = [li('Fredag eftermiddag till måndag morgon är tre dygn', mt(r'3\cdot320=960\text{ kr}')),
            li('Jämför med helgpriset', p('Helgpriset 550 kr är billigare än 960 kr, och veckopriset 1 400 kr är '
                                          'dyrast.'))]
    return enkel(steg, 'Helgpriset, 550 kr')


def u_7_750(g):
    har(g, 'Två förpackningar av samma kaffe säljs i butiken.')
    steg = [li('Kilopris för 450 g-paketet', mt(r'\frac{54{,}90}{0{,}45}=122\text{ kr/kg}')),
            li('Kilopris för 1 kg-paketet', mt(r'\frac{109}{1}=109\text{ kr/kg}'))]
    return enkel(steg, '1 kg-paketet.')


def u_7_164(g):
    har(g, 'Två offerter gäller samma arbete.')
    steg = [li('Kostnad för varje offert', mt(r'A=1\,200+395t+M'), mt(r'B=480t+1{,}12M')),
            li('a) A är billigare när A &lt; B', mt(r'1\,200+395t+M\lt480t+1{,}12M'), mt(r'1\,200\lt85t+0{,}12M')),
            li('b) Det svåraste fallet är det minsta M', p('Högerledet blir minst när M = 5 000. Klarar olikheten '
                                                           'det fallet, klarar den alla M i intervallet.'),
               mt(r'1\,200\lt85t+600'), mt(r't\gt\frac{600}{85}\approx7{,}06'))]
    t = (r'<p>En kund får två offerter på samma badrumsrenovering. Materialet kostar firman \(M\) kr, där \(M\) '
         r'ligger mellan 5 000 och 8 000 kr. Arbetet tar \(t\) timmar.</p>'
         r'<p>A: 1 200 kr i startavgift + 395 kr/h + \(M\)<br>B: 480 kr/h + \(M\) med 12 % påslag</p>'
         r'<p>a) Ställ upp en olikhet som visar när A är billigare.<br>b) Hur lång måste arbetstiden vara för att A '
         r'säkert ska vara billigare, oavsett vad \(M\) är?</p>')
    return enkel(steg, r'a) A är billigare när \(1\,200\lt85t+0{,}12M\).  b) Arbetet måste ta mer än ungefär 7,1 '
                       'timmar.', t=t)


def u_7_166(g):
    har(g, 'En fastighetsägare jämför två uppvärmningsalternativ.')
    intro = (r'En fastighetsägare jämför två sätt att värma upp ett hus under \(x\) år.</p><p><strong>Panna:</strong> '
             r'ingen installation, 18 000 kr/år i drift.<br><strong>Bergvärme:</strong> installation 120 000 kr, '
             r'6 000 kr/år i drift.')
    alt = (r'<p>A. \(P(x)=18\,000x\) och \(B(x)=120\,000+6\,000x\)<br>'
           r'B. \(P(x)=18\,000+x\) och \(B(x)=120\,000\cdot6\,000x\)<br>'
           r'C. \(P(x)=120\,000+18\,000x\) och \(B(x)=6\,000x\)<br>'
           r'D. \(P(x)=18\,000x\) och \(B(x)=120\,000x+6\,000\)</p>')
    fa = r'Vilka modeller beskriver den totala kostnaden \(P(x)\) för pannan och \(B(x)\) för bergvärmen?'
    fb = 'Efter hur många år är de totala kostnaderna lika?'
    fc = 'Hur mycket billigare är bergvärmen efter 15 år? Räkna med oförändrade priser.'
    a = [li('Installationen är startvärdet, driftkostnaden per år är lutningen', mt(r'P(x)=18\,000x'),
            mt(r'B(x)=120\,000+6\,000x'))]
    b = [li('Sätt kostnaderna lika', mt(r'18\,000x=120\,000+6\,000x'), mt(r'12\,000x=120\,000'), mt(r'x=10'))]
    c = [li('Kostnaderna efter 15 år', mt(r'P(15)=18\,000\cdot15=270\,000'), mt(r'B(15)=120\,000+6\,000\cdot15'),
            mt(r'=210\,000')),
         li('Skillnaden', mt(r'270\,000-210\,000=60\,000\text{ kr}'),
            p('Modellen förutsätter att driftkostnaderna inte ändras.'))]
    d = flerdel([(fa, a, 'A', 'Vilken kostnad finns redan år 0, och vilken växer för varje år?', alt),
                 (fb, b, '10 år', 'Sätt \\(P(x)=B(x)\\) och lös ut \\(x\\).', ''),
                 (fc, c, '60 000 kr', 'Räkna ut båda kostnaderna för \\(x=15\\).', '')],
                intro=intro, tolerans=[None, 1e-9, 1e-9], svarEnhet=[None, 'år', 'kr'])
    d['t'] = p(intro) + p(f'a) {fa}') + alt + p(f'b) {fb}<br>c) {fc}')
    return d


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
