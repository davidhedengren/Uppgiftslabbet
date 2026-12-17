r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `spill_svinnostnad` (Spill och svinn, 45 uppgifter).
Sjätte området i kapitel 7.

Brister:
- Mallrubriken ”Spillpåslag: beställning = behov · (1 + spill)” stod i fjorton facit, ”Svinn: kvar = mängd ·
  (1 − svinn)” i sex och ”Svinn i procent”, ”Utbyte …” och ”Antal gånger pris per styck” i flera. Delkorten i 7.18
  och 7.25 hade mallfacit om kostnader (”Metod: Dela först upp kostnaden i sina delar …”), som inte hör till spill.
  7.06, 7.222, 7.223, 7.227, 7.228, 7.229, 7.527, 7.528, 7.539, 7.754, 7.756 och 7.760 saknade rubriker.
- 7.454–7.465 delade ledtråden ”Spill läggs till nettobehovet …”, också i svinnuppgifterna 7.457, 7.459, 7.461, 7.463
  och 7.464 där något försvinner. 7.466–7.469 delade en ledtråd, och delkorten i 7.18, 7.25 och 7.30 hade
  kostnadsledtråden.
- 7.18 b avslöjade svaret på a (”med den exakta mängden 58,24 m²”) och hade ”avrunda till hela kronor” i uppgiften.
  7.225 och 7.226 hade trasig HTML (ett stycke inuti ett stycke).
- Avrundningskrav i kgInstruktion (7.06, 7.18, 7.25, 7.222, 7.458, 7.539, 7.540, 7.761) är borttagna. Svaren lagras
  exakt, och KG godtar korrekt avrundade svar.
- Samma svar eller nästan samma uppgift har fått nya tal eller sammanhang:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.30 a | trädäck 25 m², 12 % (var samma som 7.454) | 28 m² |
  | 7.223 | staketnät, 7 412 kr (var samma svar som 7.229) | 9 % |
  | 7.227 | rör, 81 m med 8 % spill (svaret 50 fanns i tre uppgifter) | 75 m |
  | 7.464 | gipsskivor, 61,6 m² kvar | 70 m² |
  | 7.540 | räkor, utbyte 40 % (var nästan samma som 7.757) | 7,5 kg |
  | 7.456 | panel till en bastu (var kabel med 5 % som 7.762) | 84 m |
  | 7.457 | morötter (fyra potatisuppgifter) | 4 kg |
  | 7.461 | benfritt lammkött | 5 kg |

- Låsta värden behålls: 7.06 (felrapporter-2026-10-12-0958) och 7.752–7.763 (ma1-omgang-d-2026-10-24, där inget
  annat kort i området får ha samma svar som de tolv).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-spill-svinnostnad-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'spill_svinnostnad'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def flera(varden, enheter, **o):
    n = len(varden)
    return dict(rättSvar=varden, tolerans=[1e-9] * n, svarFormat=['numeriskt'] * n, svarEnhet=enheter, **o)


def ner(*rader):
    return [mt(r) for r in rader]


# --- Spill läggs till -----------------------------------------------------------------------------------------------

def u_7_06(g):
    har(g, 'Ett arbete kräver 36 m² material. För att täcka spill beställer man 8 % mer än den mängden.')
    steg = [li('8 % mer betyder 108 % av behovet', mt(r'1+0{,}08=1{,}08')),
            li('Beställning = behov · 1,08', mt(r'36\cdot1{,}08=38{,}88\text{ m}^2'))]
    return enkel(steg, '38,88 m²', kgInstruktion=None,
                 t='Till ett golv behövs 36 m² klinker. För att täcka spill beställer man 8 % mer än den mängden. '
                   'Hur mycket klinker beställs?', **tal(38.88, 'm²'))


def u_7_18(g):
    har(g, 'Ett golv på 52 m² ska läggas. Materialåtgången ökas med 12 % för spill.')
    a = [li('12 % spill ger förändringsfaktorn 1,12', mt(r'52\cdot1{,}12=58{,}24\text{ m}^2'))]
    b = [li('Mängd med 12 % spill', mt(r'52\cdot1{,}12=58{,}24\text{ m}^2')),
         li('Kostnad = mängd · pris per m²', mt(r'58{,}24\cdot289=16\,831{,}36\text{ kr}'))]
    c = [li('Kostnaden med 12 % spill', mt(r'52\cdot1{,}12\cdot289=16\,831{,}36\text{ kr}')),
         li('Kostnaden med 5 % spill', mt(r'52\cdot1{,}05\cdot289=15\,779{,}40\text{ kr}')),
         li('Besparingen är skillnaden', mt(r'16\,831{,}36-15\,779{,}40'), mt(r'=1\,051{,}96\text{ kr}'))]
    intro = 'Ett golv på 52 m² ska läggas med klinker. Man räknar med 12 % spill. Klinkern kostar 289 kr per m².'
    return flerdel([('Hur många m² klinker behövs?', a, '58,24 m²',
                     'Spillet läggs till: behovet ska ökas med 12 %.', '', {'kgInstruktion': None}),
                    ('Vad kostar klinkern?', b, 'Ungefär 16 831 kr.',
                     'Räkna först ut mängden med spill och multiplicera med priset per m².', ''),
                    ('Om spillet kan hållas nere till 5 % i stället för 12 %, hur mycket sparar man då?', c,
                     'Ungefär 1 052 kr.', 'Jämför kostnaden med förändringsfaktorn 1,05 och med 1,12.', '',
                     {'kgInstruktion': None})],
                   intro=intro, kgInstruktion=None, **flera([58.24, 16831.36, 1051.96], ['m²', 'kr', 'kr']))


def u_7_25(g):
    har(g, 'Ett arbete kräver netto 6,5 m² plattor. Man räknar med 8 % spill.')
    a = [li('8 % spill: multiplicera behovet med 1,08', mt(r'6{,}5\cdot1{,}08=7{,}02\text{ m}^2'))]
    b = [li('Antal paket med 1,2 m² i varje', mt(r'\frac{7{,}02}{1{,}2}=5{,}85')),
         li('Man kan bara köpa hela paket', p('5 paket räcker inte, så det behövs 6 paket.'))]
    c = [li('6 paket innehåller', mt(r'6\cdot1{,}2=7{,}2\text{ m}^2')),
         li('Det som blir över', mt(r'7{,}2-7{,}02=0{,}18\text{ m}^2'))]
    intro = 'Till ett litet badrumsgolv behövs 6,5 m² plattor. Man räknar med 8 % spill.'
    return flerdel([('Hur många m² bör beställas?', a, '7,02 m²', 'Behovet ska ökas med 8 %.', '',
                     {'kgInstruktion': None}),
                    ('Plattorna säljs i hela paket med 1,2 m². Hur många paket behövs?', b, '6 paket',
                     'Dela beställningen med 1,2 m² och avrunda uppåt.', ''),
                    ('Plattorna säljs i hela paket med 1,2 m². Hur många m² blir över när paketen har köpts?', c,
                     '0,18 m²', 'Hur många m² innehåller de paket som köps?', '')],
                   intro=intro, kgInstruktion=None, **flera([7.02, 6, 0.18], ['m²', 'paket', 'm²']))


def u_7_30(g):
    har(g, 'Hur mycket ska beställas när spillet räknas med?')
    a = [li('12 % spill: multiplicera med 1,12', mt(r'25\cdot1{,}12=28\text{ m}^2'))]
    b = [li('5 % spill: multiplicera med 1,05', mt(r'35\cdot1{,}05=36{,}75\text{ m}'))]
    c = [li('15 % spill: multiplicera med 1,15', mt(r'60\cdot1{,}15=69\text{ stenar}'))]
    return flerdel([('Till ett trädäck behövs 25 m² brädor, och man räknar med 12 % spill.', a, '28 m²',
                     'Brädorna ska räcka till 25 m² plus 12 % av det.', ''),
                    ('Till ett elarbete behövs 35 m kabel, och man räknar med 5 % spill.', b, '36,75 m',
                     'Vilken förändringsfaktor hör till 5 % mer?', ''),
                    ('Till en trädgårdsmur behövs 60 stenar, och man räknar med att 15 % går sönder.', c,
                     '69 stenar', 'Hur många stenar är 15 % av 60?', '')],
                   intro='Hur mycket ska beställas när spillet räknas med?',
                   **flera([28, 36.75, 69], ['m²', 'm', 'stenar']))


def u_7_74(g):
    har(g, 'Ett golv är 42 m². Man räknar med 7 % spill.')
    steg = [li('7 % spill: multiplicera golvets area med 1,07', mt(r'42\cdot1{,}07=44{,}94\text{ m}^2'))]
    return enkel(steg, '44,94 m²', **tal(44.94, 'm²'))


def u_7_222(g):
    har(g, 'Det behövs 40 m material. För att täcka spill lägger man till 5 %.')
    steg = [li('Mängd med 5 % spill', mt(r'40\cdot1{,}05=42\text{ m}')),
            li('Kostnad = mängd · pris per meter', mt(r'42\cdot120=5\,040\text{ kr}'))]
    return enkel(steg, '5 040 kr', kgInstruktion=None,
                 t='Till en altan behövs 40 m trall. För att täcka spill lägger man till 5 %. Trallen kostar 120 kr '
                   'per meter. Vad kostar trallen?', **tal(5040, 'kr'))


def u_7_224(g):
    har(g, 'Ett arbete behöver 25 m nettomaterial.')
    steg = [li('Leverantör A: 12 % spill och 90 kr/m', mt(r'25\cdot1{,}12\cdot90=2\,520\text{ kr}')),
            li('Leverantör B: 8 % spill och 95 kr/m', mt(r'25\cdot1{,}08\cdot95=2\,565\text{ kr}')),
            li('Skillnaden', mt(r'2\,565-2\,520=45\text{ kr}'))]
    return enkel(steg, 'A, som är 45 kr billigare.',
                 t='Till ett staket behövs 25 m nät. Leverantör A tar 90 kr/m, och då räknar du med 12 % spill. '
                   'Leverantör B tar 95 kr/m, men nätet är lättare att kapa, så spillet blir bara 8 %. Vilken '
                   'leverantör ger lägst kostnad, och hur stor är skillnaden?', tolerans=[None, 1e-9])


def u_7_225(g):
    har(g, 'Ett arbete behöver 80 m nettomaterial. Med 4 % spill blir behovet 83,2 m.')
    a = [li('Kabel med 4 % spill', mt(r'80\cdot1{,}04=83{,}2\text{ m}')),
         li('Antal rullar med 5 m', mt(r'\frac{83{,}2}{5}=16{,}64'), p('16 rullar räcker inte, så det behövs 17.'))]
    b = [li('17 rullar innehåller', mt(r'17\cdot5=85\text{ m}')),
         li('Kostnad = längd · pris per meter', mt(r'85\cdot55=4\,675\text{ kr}'))]
    return flerdel([('Hur många rullar måste köpas?', a, '17 rullar',
                     'Lägg till spillet och dela med 5 m. Kan man köpa en del av en rulle?', ''),
                    ('Vad kostar kabeln?', b, '4 675 kr', 'Man betalar för hela rullar, inte bara för det som används.',
                     '<p><em>Det behövs 17 rullar.</em></p>')],
                   intro='En elektriker behöver 80 m kabel och räknar med 4 % spill. Kabeln säljs bara i hela rullar '
                         'med 5 m och kostar 55 kr/m.')


def u_7_226(g):
    har(g, 'Ett arbete behöver 50 m nettomaterial.')
    a = [li('10 % spill: multiplicera med 1,10', mt(r'50\cdot1{,}10=55\text{ m}'))]
    b = [li('Spillet i meter', mt(r'50\cdot0{,}10=5\text{ m}')),
         li('Spillets kostnad', mt(r'5\cdot64=320\text{ kr}'))]
    return flerdel([('Hur många meter kantsten köps?', a, '55 m', 'Kantstenen ska räcka till 50 m plus 10 %.', ''),
                    ('Hur mycket av kostnaden beror på spillet?', b, '320 kr',
                     'Räkna bara på den extra mängden, inte på allt som köps.', '')],
                   intro='Till en rabatt behövs 50 m kantsten. Man lägger till 10 % för spill, och kantstenen kostar '
                         '64 kr/m.')


def u_7_228(g):
    har(g, 'Ett material kostar 120 kr/m. Budgeten är 6600 kr')
    steg = [li('Så många meter räcker budgeten till', mt(r'\frac{6\,600}{120}=55\text{ m}')),
            li('55 m är behovet plus 10 %', mt(r'x\cdot1{,}10=55'), mt(r'x=\frac{55}{1{,}10}=50\text{ m}'))]
    return enkel(steg, '50 m',
                 t='Panel kostar 120 kr/m. Budgeten är 6 600 kr, och man behöver lägga till 10 % för spill. Hur många '
                   'meter panel kan arbetet högst kräva?')


def u_7_229(g):
    har(g, 'Ett arbete kräver 72 m användbart material.')
    steg = [li('Mängd med 5 % spill', mt(r'72\cdot1{,}05=75{,}6\text{ m}')),
            li('Antal rullar med 10 m', mt(r'\frac{75{,}6}{10}=7{,}56'), p('7 rullar räcker inte, så det behövs 8.'))]
    return enkel(steg, '8 rullar', 'Lägg till spillet och tänk på att man bara kan köpa hela rullar.',
                 t='Till ett golv behövs 72 m golvlist. Man räknar med 5 % spill, och listen säljs i hela rullar med '
                   '10 m. Hur många rullar måste köpas?', svarEnhet='rullar')


def u_7_454(g):
    har(g, 'Ett golv kräver 20 m² parkett.')
    steg = [li('10 % spill: multiplicera med 1,10', mt(r'20\cdot1{,}10=22\text{ m}^2'))]
    return enkel(steg, '22 m²', 'Parketten ska räcka till 20 m² och dessutom 10 % till.')


def u_7_455(g):
    har(g, 'En vägg kräver 30 m² kakel.')
    steg = [li('15 % av 30 m² läggs till', mt(r'0{,}15\cdot30=4{,}5\text{ m}^2'), mt(r'30+4{,}5=34{,}5\text{ m}^2'))]
    return enkel(steg, '34,5 m²', 'Räkna ut 15 % av 30 m² och lägg till det.')


def u_7_456(g):
    har(g, 'Ett arbete kräver 80 m kabel.')
    steg = [li('5 % spill: multiplicera med 1,05', mt(r'80\cdot1{,}05=84\text{ m}'))]
    return enkel(steg, '84 m', 'Vilken förändringsfaktor hör till 5 % mer?',
                 t='Till en bastu behövs 80 m panel. Man lägger till 5 % för spill. Hur många meter panel ska '
                   'köpas?')


def u_7_458(g):
    har(g, 'Ett rum behöver 12 m² matta.')
    steg = [li('8 % spill: multiplicera med 1,08', mt(r'12\cdot1{,}08=12{,}96\text{ m}^2'))]
    return enkel(steg, '12,96 m², alltså ungefär 13 m².', 'Mattan ska räcka till 12 m² plus 8 %.',
                 kgInstruktion=None, **tal(12.96, 'm²'))


def u_7_460(g):
    har(g, 'En snickare behöver 45 m list')
    steg = [li('Lister med 10 % spill', mt(r'45\cdot1{,}10=49{,}5\text{ m}')),
            li('Antal längder med 2,4 m', mt(r'\frac{49{,}5}{2{,}4}\approx20{,}6'),
               p('20 längder räcker inte, så det behövs 21.'))]
    return enkel(steg, '21 längder', 'Räkna först ut hur många meter list som behövs med spill. Hur många hela '
                                     'längder räcker till det?', svarEnhet='längder')


def u_7_462(g):
    har(g, 'Kakel kostar 320 kr/m². Ett badrum kräver 15 m²')
    steg = [li('Kakel med 10 % spill', mt(r'15\cdot1{,}10=16{,}5\text{ m}^2')),
            li('Kostnad = area · pris per m²', mt(r'16{,}5\cdot320=5\,280\text{ kr}'))]
    return enkel(steg, '5 280 kr', 'Lägg till spillet först. Multiplicera sedan med priset per m².')


def u_7_465(g):
    har(g, 'Ett tak på 64 m² ska täckas med takpapp.')
    steg = [li('15 % för överlapp och spill: multiplicera med 1,15', mt(r'64\cdot1{,}15=73{,}6\text{ m}^2'))]
    return enkel(steg, '73,6 m²', 'Överlappet gör att det behövs mer papp än takets area. Hur mycket mer?')


def u_7_528(g):
    har(g, 'En vägg som är 3,0 m bred och 2,4 m hög ska kaklas.')
    steg = [li('Väggens area minus fönstret', mt(r'3{,}0\cdot2{,}4-1{,}0\cdot0{,}8'), mt(r'=7{,}2-0{,}8=6{,}4\text{ m}^2')),
            li('Kakel med 10 % spill', mt(r'6{,}4\cdot1{,}10=7{,}04\text{ m}^2')),
            li('Antal paket med 1,08 m²', mt(r'\frac{7{,}04}{1{,}08}\approx6{,}5'),
               p('Man kan bara köpa hela paket, så det behövs 7 paket.'))]
    return enkel(steg, '7 paket', svarEnhet='paket')


def u_7_752(g):
    har(g, 'Ett golv ska läggas med parkett. Man räknar med 10 % spill.')
    steg = [li('Golvets area, med måtten från figuren', mt(r'5{,}0\cdot4{,}5=22{,}5\text{ m}^2')),
            li('10 % spill: multiplicera med 1,10', mt(r'22{,}5\cdot1{,}10=24{,}75\text{ m}^2'))]
    return enkel(steg, '24,75 m²')


def u_7_756(g):
    har(g, 'En vägg som är 4,2 m bred och 2,5 m hög ska tapetseras.')
    steg = [li('Väggens area', mt(r'4{,}2\cdot2{,}5=10{,}5\text{ m}^2')),
            li('Tapet med 10 % spill', mt(r'10{,}5\cdot1{,}10=11{,}55\text{ m}^2')),
            li('Antal rullar med 5 m²', mt(r'\frac{11{,}55}{5}=2{,}31'),
               p('2 rullar räcker inte, så man måste köpa 3 rullar.'))]
    return enkel(steg, '3 rullar')


def u_7_758(g):
    har(g, 'Laminatgolv kostar 249 kr/m².')
    steg = [li('Laminat med 10 % spill', mt(r'18\cdot1{,}10=19{,}8\text{ m}^2')),
            li('Kostnad = area · pris per m²', mt(r'19{,}8\cdot249=4\,930{,}20\text{ kr}'))]
    return enkel(steg, '4 930,20 kr')


def u_7_760(g):
    har(g, 'Parkett säljs i paket som räcker till 2,2 m².')
    steg = [li('Parkett med 8 % spill', mt(r'24\cdot1{,}08=25{,}92\text{ m}^2')),
            li('Antal paket med 2,2 m²', mt(r'\frac{25{,}92}{2{,}2}\approx11{,}8'),
               p('11 paket räcker inte, så man måste köpa 12 paket.'))]
    return enkel(steg, '12 paket')


def u_7_762(g):
    har(g, 'En elektriker behöver 120 m kabel och lägger till 5 % för spill.')
    steg = [li('5 % av 120 m läggs till', mt(r'0{,}05\cdot120=6\text{ m}'), mt(r'120+6=126\text{ m}'))]
    return enkel(steg, '126 m')


# --- Baklänges och procent spill -----------------------------------------------------------------------------------

def u_7_223(g):
    har(g, 'Ett arbete behöver 60 m nettomaterial. Materialet kostar 75 kr/m.')
    steg = [li('Så många meter nät köptes', mt(r'\frac{7\,412}{85}=87{,}2\text{ m}')),
            li('Spillet i meter', mt(r'87{,}2-80=7{,}2\text{ m}')),
            li('Spillet i procent av behovet', mt(r'\frac{7{,}2}{80}=0{,}09=9\,\%'))]
    return enkel(steg, '9 %', 'Hur många meter nät fick man för pengarna? Jämför med de 80 m som behövdes.',
                 t='Till ett staket behövs 80 m nät. Nätet kostar 85 kr/m, och allt nät som köptes kostade 7 412 kr. '
                   'Hur många procent spill räknade man med?', **tal(9, '%'))


def u_7_227(g):
    har(g, 'Efter att 8 % spill har lagts till blir materialbeställningen 54 m.')
    steg = [li('Beställningen är behovet gånger 1,08', mt(r'x\cdot1{,}08=81')),
            li('Dela med 1,08 för att få behovet', mt(r'x=\frac{81}{1{,}08}=75\text{ m}'))]
    return enkel(steg, '75 m', 'Beställningen är 108 % av behovet. Hur går man baklänges från 108 %?',
                 t='En rörmokare lägger till 8 % för spill och beställer 81 m rör. Hur många meter rör behövs utan '
                   'spill?', **tal(75, 'm'))


def u_7_539(g):
    har(g, 'En snickare behöver 14 bitar som är 1,3 m långa.')
    steg = [li('a) Så många bitar ryms i en bräda', mt(r'\frac{4{,}2}{1{,}3}\approx3{,}2'),
               p('Det blir 3 hela bitar, och 0,3 m blir över.')),
            li('a) Antal brädor för 14 bitar', mt(r'\frac{14}{3}\approx4{,}7'),
               p('4 brädor ger bara 12 bitar, så det behövs 5 brädor.')),
            li('b) Köpt och använt virke', mt(r'5\cdot4{,}2=21{,}0\text{ m}'), mt(r'14\cdot1{,}3=18{,}2\text{ m}')),
            li('b) Spillet i procent av det köpta', mt(r'21{,}0-18{,}2=2{,}8\text{ m}'),
               mt(r'\frac{2{,}8}{21{,}0}\approx0{,}133=13{,}3\,\%')),
            li('Varför man inte kan dela 18,2 med 4,2', p('Det ger ungefär 4,3 brädor, men bitarna kan inte skarvas. '
                                                          'Resten av varje bräda blir spill.'))]
    return enkel(steg, 'a) 5 brädor  b) ungefär 13,3 %', kgInstruktion=None,
                 **flera([5, 2.8 / 21 * 100], ['brädor', '%']))


def u_7_757(g):
    har(g, 'Ett storkök behöver 9 kg fiskfilé.')
    steg = [li('45 % av den hela fisken ska bli 9 kg', mt(r'0{,}45x=9')),
            li('Dela med 0,45', mt(r'x=\frac{9}{0{,}45}=20\text{ kg}'))]
    return enkel(steg, '20 kg')


def u_7_540(g):
    har(g, 'När man filéar en fisk blir utbytet 45 %')
    steg = [li('40 % av de oskalade räkorna ska bli 3,0 kg', mt(r'0{,}40x=3{,}0')),
            li('Dela med 0,40', mt(r'x=\frac{3{,}0}{0{,}40}=7{,}5\text{ kg}')),
            li('Kontroll', mt(r'0{,}40\cdot7{,}5=3{,}0\text{ kg}'))]
    return enkel(steg, '7,5 kg', '40 % av den okända vikten ska bli 3,0 kg.', kgInstruktion=None,
                 t='När man skalar räkor blir ungefär 40 % av vikten räkkött. Hur många kilogram oskalade räkor behövs '
                   'för att få 3,0 kg räkkött?', **tal(7.5, 'kg'))


def u_7_754(g):
    har(g, 'En snickare behöver 48 bitar som är 0,7 m långa.')
    steg = [li('Så många bitar ryms i en bräda', mt(r'\frac{3{,}6}{0{,}7}\approx5{,}1'),
               p('Det blir 5 hela bitar per bräda.')),
            li('Antal brädor för 48 bitar', mt(r'\frac{48}{5}=9{,}6'),
               p('9 brädor ger bara 45 bitar, så det behövs 10 brädor.'))]
    return enkel(steg, '10 brädor')


# --- Svinn ---------------------------------------------------------------------------------------------------------

def u_7_457(g):
    har(g, 'En kock köper 5 kg potatis. Vid skalning försvinner 20 %.')
    steg = [li('20 % försvinner, så 80 % blir kvar', mt(r'5\cdot0{,}80=4\text{ kg}'))]
    return enkel(steg, '4 kg', 'Hur många procent av morötterna finns kvar?',
                 t='En grönsakshandlare köper 5 kg morötter med blast. När blasten skärs bort försvinner 20 % av '
                   'vikten. Hur många kg morötter blir kvar?')


def u_7_459(g):
    har(g, 'Av 6 kg kyckling blir 4,5 kg användbart kött.')
    steg = [li('Svinnet i kilogram', mt(r'6-4{,}5=1{,}5\text{ kg}')),
            li('Svinnet i procent av hela kycklingen', mt(r'\frac{1{,}5}{6}=0{,}25=25\,\%'))]
    return enkel(steg, '25 %', 'Hur många kilogram försvinner? Jämför med de 6 kg man började med.',
                 **tal(25, '%'))


def u_7_461(g):
    har(g, 'En kokerska behöver 3 kg rensad fisk. Vid rensning försvinner 40 %.')
    steg = [li('40 % är ben och fett, så 60 % blir kvar', mt(r'0{,}60x=3')),
            li('Dela med 0,60', mt(r'x=\frac{3}{0{,}60}=5\text{ kg}'))]
    return enkel(steg, '5 kg', 'Köttet som blir kvar är 60 % av det man köper. 60 % av vad är 3 kg?',
                 t='En restaurang behöver 3 kg benfritt lammkött. Ben och fett är 40 % av vikten. Hur många kg kött '
                   'med ben ska köpas?')


def u_7_463(g):
    har(g, 'En butik köper in 200 bananer.')
    steg = [li('6 % blir osäljbara, så 94 % kan säljas', mt(r'200\cdot0{,}94=188'))]
    return enkel(steg, '188 bananer', 'Hur många procent av bananerna går att sälja?', svarEnhet='bananer')


def u_7_464(g):
    har(g, 'Efter 12 % spill blev det 44 m² användbar skiva.')
    steg = [li('12 % blev spill, så 88 % kan användas', mt(r'0{,}88x=61{,}6')),
            li('Dela med 0,88', mt(r'x=\frac{61{,}6}{0{,}88}=70\text{ m}^2'))]
    return enkel(steg, '70 m²', 'Det som kan användas är 88 % av det som köptes.',
                 t='En snickare köper gipsskivor. Efter kapningen har 12 % blivit spill, och 61,6 m² kan användas. Hur '
                   'många m² gipsskiva köptes?', **tal(70, 'm²'))


def u_7_527(g):
    har(g, 'Ett storkök behöver 12 kg skalad potatis.')
    steg = [li('20 % försvinner, så 80 % blir kvar', mt(r'0{,}80x=12')),
            li('Dela med 0,80', mt(r'x=\frac{12}{0{,}80}=15\text{ kg}')),
            li('Kontroll: 20 % av 15 kg försvinner', mt(r'0{,}20\cdot15=3\text{ kg}'), mt(r'15-3=12\text{ kg}')),
            li('Varför 12 · 1,20 blir fel', mt(r'12\cdot1{,}20=14{,}4\text{ kg}'),
               p('Svinnet räknas på den oskalade potatisen. 20 % av 14,4 kg är 2,88 kg, och då blir bara 11,52 kg '
                 'kvar.'))]
    return enkel(steg, '15 kg', **tal(15, 'kg'))


def u_7_753(g):
    har(g, 'En kock skalar 8 kg potatis. Vid skalningen försvinner 25 %.')
    steg = [li('25 % försvinner, så 75 % blir kvar', mt(r'8\cdot0{,}75=6\text{ kg}'))]
    return enkel(steg, '6 kg')


def u_7_755(g):
    har(g, 'Av 12 kg hel fisk blir det 7,2 kg filé.')
    steg = [li('Det som försvinner', mt(r'12-7{,}2=4{,}8\text{ kg}')),
            li('Svinnet i procent av den hela fisken', mt(r'\frac{4{,}8}{12}=0{,}40=40\,\%'))]
    return enkel(steg, '40 %')


def u_7_761(g):
    har(g, 'En skolrestaurang köpte in 96 kg mat under en vecka.')
    steg = [li('Summera svinnet från staplarna', mt(r'2{,}4+3{,}1+1{,}8+2{,}2+2{,}5'), mt(r'=12\text{ kg}')),
            li('Svinnet i procent av den inköpta maten', mt(r'\frac{12}{96}=0{,}125=12{,}5\,\%'))]
    return enkel(steg, '12,5 %', kgInstruktion=None, **tal(12.5, '%'))


def u_7_763(g):
    har(g, 'Efter 15 % spill finns 51 m² användbart material kvar.')
    steg = [li('15 % blev spill, så 85 % finns kvar', mt(r'0{,}85x=51')),
            li('Dela med 0,85', mt(r'x=\frac{51}{0{,}85}=60\text{ m}^2'))]
    return enkel(steg, '60 m²', t='En golvläggare har köpt parkett. Efter 15 % spill finns 51 m² parkett kvar att '
                                  'lägga. Hur många m² köptes?')


# --- Begrepp -------------------------------------------------------------------------------------------------------

def u_7_466(g):
    har(g, 'Varför räknar man med spill när man köper material?')
    steg = [li('Material går förlorat när det kapas', p('Bitar som sågas bort vid väggar och hörn, skarvar och '
                                                        'felsågningar gör att det går åt mer än golvets eller väggens '
                                                        'area.'))]
    return enkel(steg, 'En del av materialet går förlorat vid kapning och passning.',
                 'Tänk på vad som händer med bitarna som sågas bort vid en vägg.')


def u_7_467(g):
    har(g, 'Moa beräknar materialbehov med 10 % spill')
    steg = [li('Spill betyder att man behöver mer, inte mindre', mt(r'50\cdot1{,}10=55\text{ m}^2'),
               p('Moa drog bort 10 % och fick 45 m², som inte ens räcker till golvet.'))]
    return enkel(steg, 'Spillet ska läggas till, inte dras bort.',
                 'Räcker 45 m² till ett golv på 50 m²?')


def u_7_468(g):
    har(g, 'Ett kött väger 2 kg före tillagning och 1,5 kg efter.')
    steg = [li('Det som försvinner vid hantering och tillagning', p('Den del av en råvara som försvinner när den '
                                                                    'rensas, skalas eller tillagas kallas svinn. Här '
                                                                    'är svinnet 0,5 kg.'))]
    return enkel(steg, 'Svinn.', 'Ordet används om mat som försvinner eller slängs i ett kök.')


def u_7_469(g):
    har(g, 'Vilket spillpåslag är rimligast när man lägger kakel i ett rum med många hörn och rör?')
    steg = [li('Hörn och rör kräver många kapade plattor', p('Varje kapad platta ger en bit som inte går att använda, '
                                                             'så spillet blir större än i ett tomt rektangulärt '
                                                             'rum.'))]
    a = [dict(x) for x in g['alternativ']]
    for x in a:
        x['txt'] = x['txt'].replace('t.ex.', 'till exempel')
    return enkel(steg, 'Ett högre spill, till exempel 15 %', 'Var måste plattorna kapas i ett sådant rum?',
                 alternativ=a)


def u_7_759(g):
    har(g, 'Figuren visar två rum som ska kaklas.')
    steg = [li('Pelaren och avloppet kräver kapning', p('Plattorna runt pelaren och avloppet måste sågas till, och '
                                                        'bitarna som blir över är spill. I rum 1 behöver bara '
                                                        'plattorna längs väggarna kapas.'))]
    return enkel(steg, 'Rum 2')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
