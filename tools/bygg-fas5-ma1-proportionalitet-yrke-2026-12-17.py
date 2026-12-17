r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `proportionalitet_yrke` (Proportionalitet i yrkeslivet, 54
uppgifter). Första området i kapitel 7.

Brister:
- Delkorten i 7.57, 7.81 och 7.144 hade ett mallfacit (”Bestäm sedan den okända storheten genom proportionalitet eller
  genom att lösa den aktuella formeln.”) och samma mallledtråd. 7.402–7.410 delade en ledtråd, och många facit hade
  mallrubrikerna ”Räkna först ut värdet för en enhet” och ”Antal gånger pris per styck” (även där det inte var något
  pris). 7.408 hade en hel lista med enhetsbyten i rubriken. Nu har varje steg en rubrik för just uppgiften.
- 7.79 sa bara ”Lösningen blir k = 100” utan uträkning. Nu fördelas 456 kg i förhållandet 23 : 15 steg för steg.
- Kloner och nästan-kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 7.149 | 7.142 (900 g potatis till 6 portioner) | 2,4 liter buljong till 8 portioner, 25 portioner (7,5 liter) |
  | 7.144, 7.403 | 7.67 (8 m² per liter färg) | golvlack 12 m² per liter; takfärg 7 m² per liter |
  | 7.81 | 7.57 (natriumklorid 0,9 % m/V, gram i en volym) | baklänges: volym ur massa och koncentration ur massa |
  | 7.154 | 7.152 (volymprocent och resten) | sylt med 45 % socker |
  | 7.158 | 7.153 (1 del koncentrat per N delar färdig lösning) | dosering 40 ml medel per 5 liter vatten |
  | 7.146 | 7.405 (maskin, enheter per timme) | bageri, bullar per timme |
  | 7.151 | 7.10 (vätska per kg material) | växtnäring per liter vatten |

- 7.153 sa ”förhållandet 1:20” om 1 del koncentrat på 20 delar färdig lösning, medan 7.408, 7.410 och 7.725 använder
  1:40 och 1:9 som delar koncentrat mot delar vatten. Formuleringen med förhållandetecken är borttagen i 7.153.
- Sammanhang i stället för ”råvara”, ”material” och ”en process”: 7.01 (fisk i ett storkök), 7.09 (saft), 7.10
  (fogbruk), 7.42 (saftkoncentrat), 7.66 (förpackningsmaskin), 7.145 (bassäng), 7.150 (kakelplattor), 7.152
  (fönsterputs), 7.156 (fönsterputs), 7.160 (spolarvätska).
- ”Svara i kg/gram/liter.” står inte längre i uppgiftstexten (7.01, 7.10, 7.142) utan i kgInstruktion.
- Svar lagras exakt med svarEnhet: 7.09, 7.43 (avrundningskravet borttaget), 7.147, 7.157 c (avrundningskravet
  borttaget), 7.159. 7.161 har inte längre ”Svara i procent.” eftersom svarEnhet är %.
- Låsta värden behålls: 7.01 och 7.10 (felrapporter-2026-10-12-0958) och 7.720–7.732 (ma1-omgang-c-2026-10-24, som
  också förbjuder samma svar som andra kort i området). 7.722, 7.724, 7.726 och 7.732 hade redan bra facit och är orörda.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-proportionalitet-yrke-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'proportionalitet_yrke'

ANDEL = r'Andel: \(\dfrac{\text{delen}}{\text{det hela}}\)'
DEL = 'Del = andel · det hela'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


# --- Recept och portioner -----------------------------------------------------------------------------------------

def u_7_01(g):
    har(g, 'Ett recept för 12 portioner kräver 1,8 kg råvara.')
    a = [li('Mängd per portion = total mängd / antal portioner', mt(r'\frac{1{,}8}{12}=0{,}15\text{ kg}'))]
    b = [li('Mängd per portion', mt(r'\frac{1{,}8}{12}=0{,}15\text{ kg}')),
         li('Multiplicera med antalet portioner', mt(r'30\cdot0{,}15=4{,}5\text{ kg}'))]
    kg = {'kgInstruktion': 'Svara i kg.'}
    return flerdel([('Hur mycket fisk går det åt till en portion?', a, '0,15 kg per portion.',
                     'Dela 1,8 kg på 12 lika stora portioner.', '', kg),
                    ('Hur mycket fisk behövs till 30 portioner?', b, '4,5 kg.',
                     'Räkna ut mängden till en portion och multiplicera med 30.', '', kg)],
                   intro='I ett storkök går det åt 1,8 kg fisk till 12 portioner.',
                   ledtrad='Bestäm först mängden till en portion. Använd sedan samma mängd per portion för 30 portioner.',
                   kgInstruktion='Svara i kg.')


def u_7_142(g):
    har(g, 'Ett recept i ett storkök kräver 900 g potatis till 6 portioner.')
    a = [li('Mängd per portion = total mängd / antal portioner', mt(r'\frac{900}{6}=150\text{ g}'))]
    b = [li('Gram per portion', mt(r'\frac{900}{6}=150\text{ g}')),
         li('Multiplicera med 15 portioner', mt(r'15\cdot150=2\,250\text{ g}'))]
    c = [li('Gram per portion gånger 10 portioner', mt(r'10\cdot150=1\,500\text{ g}')),
         li('Kontrollera med proportionen', mt(r'\frac{10}{6}\cdot900=1\,500'))]
    gram = {'kgInstruktion': 'Svara i gram.'}
    return flerdel([('', a, '150 g.', 'Dela 900 g på 6 portioner.', '', gram),
                    ('', b, '2 250 g.', 'Räkna ut mängden till en portion och multiplicera med 15.', '', gram),
                    ('', c, '1 500 g.', 'Använd mängden per portion, eller jämför 10 portioner med 6 portioner.', '',
                     gram)],
                   g=g, byt=[(' Svara i gram.', '')], kgInstruktion='Svara i gram.')


def u_7_149(g):
    har(g, 'Ett recept för 6 portioner kräver 900 g potatis.')
    steg = [li('Buljong per portion', mt(r'\frac{2{,}4}{8}=0{,}3\text{ liter}')),
            li('Multiplicera med 25 portioner', mt(r'25\cdot0{,}3=7{,}5\text{ liter}'))]
    return enkel(steg, 'Det behövs 7,5 liter buljong.', 'Hur mycket buljong går det åt till en portion?',
                 t='Till 8 portioner soppa går det åt 2,4 liter buljong. Hur mycket buljong behövs till 25 portioner?',
                 **tal(7.5, 'liter'))


def u_7_402(g):
    har(g, 'Ett recept för 4 portioner kräver 300 g pasta.')
    steg = [li('Pasta per portion', mt(r'\frac{300}{4}=75\text{ g}')),
            li('Multiplicera med 10 portioner', mt(r'10\cdot75=750\text{ g}'))]
    return enkel(steg, '750 g pasta.', 'Hur mycket pasta går det åt till en portion?')


def u_7_406(g):
    har(g, 'Ett recept för 6 personer kräver 1,2 dl grädde.')
    steg = [li('Grädde per person', mt(r'\frac{1{,}2}{6}=0{,}2\text{ dl}')),
            li('Multiplicera med 15 personer', mt(r'15\cdot0{,}2=3\text{ dl}'))]
    return enkel(steg, '3 dl grädde.', 'Hur mycket grädde går det åt till en person?')


def u_7_720(g):
    har(g, 'Receptkortet visar ingredienser till pannkakor.')
    steg = [li('Mjöl per portion', mt(r'\frac{2{,}5}{4}=0{,}625\text{ dl}')),
            li('Multiplicera med 10 portioner', mt(r'10\cdot0{,}625=6{,}25\text{ dl}'))]
    return enkel(steg, '6,25 dl vetemjöl.')


# --- Färg, material och priser ------------------------------------------------------------------------------------

def u_7_67(g):
    har(g, '4 liter färg räcker till 32 m².')
    steg = [li('Yta per liter', mt(r'\frac{32}{4}=8\text{ m}^2')),
            li('Multiplicera med 7 liter', mt(r'7\cdot8=56\text{ m}^2'))]
    return enkel(steg, '7 liter räcker till 56 m².', 'Bestäm hur många kvadratmeter en liter räcker till.',
                 t='4 liter väggfärg räcker till 32 m². Hur stor yta räcker 7 liter till?', **tal(56, 'm²'))


def u_7_144(g):
    har(g, 'Tre liter färg räcker till 24 m².')
    a = [li('Yta per liter = yta / antal liter', mt(r'\frac{30}{2{,}5}=12\text{ m}^2'))]
    b = [li('Yta per liter', mt(r'\frac{30}{2{,}5}=12\text{ m}^2')),
         li('Multiplicera med 5 liter', mt(r'5\cdot12=60\text{ m}^2'))]
    c = [li('Dela ytan med det som en liter räcker till', mt(r'\frac{90}{12}=7{,}5\text{ liter}'))]
    d = flerdel([('Hur stor yta räcker en liter till?', a, '12 m².', 'Dela ytan med antalet liter.', ''),
                 ('Hur stor yta räcker 5 liter till?', b, '60 m².', 'Hur stor yta räcker en liter till? Hur långt '
                  'räcker då 5 liter?', ''),
                 ('Hur mycket lack behövs till 90 m²?', c, '7,5 liter.', 'Hur många gånger 12 m² är 90 m²?', '')],
                intro='2,5 liter golvlack räcker till 30 m².', ledtrad='Ta först reda på hur stor yta en liter räcker till.')
    d.update(rättSvar=[12, 60, 7.5], svarEnhet=['m²', 'm²', 'liter'], svarFormat=['numeriskt'] * 3)
    return d


def u_7_403(g):
    har(g, 'En målare använder 2 liter färg till 16 m² vägg.')
    steg = [li('Yta per liter', mt(r'\frac{21}{3}=7\text{ m}^2')),
            li('Dela ytan med det som en liter räcker till', mt(r'\frac{35}{7}=5\text{ liter}'))]
    return enkel(steg, '5 liter takfärg.', 'Hur stor yta räcker en liter till?',
                 t='En målare använder 3 liter takfärg till 21 m² tak. Hur mycket färg behövs till 35 m²?')


def u_7_148(g):
    har(g, '12 meter kopparrör kostar 540 kr.')
    a = [li('Pris per meter = pris / längd', mt(r'\frac{540}{12}=45\text{ kr}'))]
    b = [li('Multiplicera meterpriset med 20', mt(r'20\cdot45=900\text{ kr}'))]
    c = [li('Dela pengarna med meterpriset', mt(r'\frac{1\,500}{45}\approx33{,}3')),
         li('Bara hela meter', p('33 meter kostar 1 485 kr, men 34 meter kostar 1 530 kr, vilket är för mycket.'))]
    d = flerdel([('', a, '45 kr.', 'Dela priset för 12 meter med 12.', ''),
                 ('', b, '900 kr.', 'Använd meterpriset 45 kr och multiplicera med 20.', ''),
                 ('', c, '33 meter.', 'Dela budgeten med priset per meter och tänk på att svaret måste vara ett helt '
                  'antal meter.', '')], g=g)
    d.update(rättSvar=[45, 900, 33], svarEnhet=['kr', 'kr', 'm'])
    return d


def u_7_150(g):
    har(g, 'Åtta likadana delar väger tillsammans 3,2 kg.')
    a = [li('Vikt per platta = total vikt / antal plattor', mt(r'\frac{3{,}2}{8}=0{,}4\text{ kg}'))]
    b = [li('Multiplicera med 25 plattor', mt(r'25\cdot0{,}4=10\text{ kg}'))]
    d = flerdel([('Vad väger en platta?', a, '0,4 kg.', 'Dela totalvikten med antalet plattor.', ''),
                 ('Vad väger 25 plattor?', b, '10 kg.', 'Använd vikten för en platta och multiplicera med 25.', '')],
                intro='Åtta likadana kakelplattor väger tillsammans 3,2 kg.',
                ledtrad='Bestäm vikten av en platta först. Använd sedan den vikten för 25 plattor.')
    d.update(rättSvar=[0.4, 10], svarEnhet=['kg', 'kg'])
    return d


def u_7_727(g):
    har(g, 'Ett tyg kostar 216 kr för 2,4 m.')
    steg = [li('Pris per meter', mt(r'\frac{216}{2{,}4}=90\text{ kr}')),
            li('Multiplicera med 3,5 m', mt(r'3{,}5\cdot90=315\text{ kr}'))]
    return enkel(steg, '3,5 m kostar 315 kr.')


def u_7_721(g):
    har(g, 'Grafen visar priset för kaffebönor i en butik.')
    steg = [li('Läs av en punkt på grafen', p('Grafen går genom (2, 180), alltså kostar 2 kg 180 kr.')),
            li('Pris per kilogram', mt(r'\frac{180}{2}=90\text{ kr}')),
            li('Multiplicera med 5 kg', mt(r'5\cdot90=450\text{ kr}'))]
    return enkel(steg, '5 kg kostar 450 kr.')


def u_7_730(g):
    har(g, 'En säck fix räcker till 5 m².')
    steg = [li('Golvets area = längd · bredd', mt(r'4{,}5\cdot4{,}0=18\text{ m}^2')),
            li('Antal säckar = area / yta per säck', mt(r'\frac{18}{5}=3{,}6')),
            li('Avrunda uppåt till hela säckar', p('3 säckar räcker till 15 m², vilket är för lite. Det behövs 4 '
                                                   'säckar.'))]
    return enkel(steg, '4 säckar.')


# --- Lön, takt och arbete -----------------------------------------------------------------------------------------

def u_7_404(g):
    har(g, 'En lärling tjänar 1 140 kr på 6 timmar.')
    steg = [li('Timlön = lön / antal timmar', mt(r'\frac{1\,140}{6}=190\text{ kr}')),
            li('Multiplicera med 8 timmar', mt(r'8\cdot190=1\,520\text{ kr}'))]
    return enkel(steg, '1 520 kr.', 'Räkna ut lärlingens timlön.')


def u_7_723(g):
    har(g, 'Tabellen visar lönen för en lärling.')
    steg = [li('Timlön från en känd kolumn', mt(r'\frac{360}{2}=180\text{ kr}')),
            li('Multiplicera med 8 timmar', mt(r'8\cdot180=1\,440\text{ kr}')),
            li('Kontrollera med 5 timmar', mt(r'5\cdot180=900'))]
    return enkel(steg, '1 440 kr.')


def u_7_728(g):
    har(g, 'Grafen visar hur mycket två personer, A och B, tjänar')
    steg = [li('Timlön = lön / timmar, avläst vid 8 timmar', al(r'\text{A: }\frac{1\,200}{8}=150\text{ kr}',
                                                                r'\text{B: }\frac{1\,000}{8}=125\text{ kr}')),
            li('Skillnaden per timme gånger 35 timmar', mt(r'35\cdot(150-125)=35\cdot25=875\text{ kr}'))]
    return enkel(steg, 'A tjänar 875 kr mer än B.')


def u_7_405(g):
    har(g, 'En maskin tillverkar 450 detaljer på 3 timmar.')
    steg = [li('Detaljer per timme', mt(r'\frac{450}{3}=150')),
            li('Multiplicera med 7,5 timmar', mt(r'7{,}5\cdot150=1\,125'))]
    return enkel(steg, '1 125 detaljer.', 'Hur många detaljer tillverkar maskinen på en timme?', svarEnhet='detaljer')


def u_7_146(g):
    har(g, 'En maskin producerar 420 enheter på 6 timmar')
    steg = [li('Bullar per timme', mt(r'\frac{420}{6}=70')),
            li('Multiplicera med 9 timmar', mt(r'9\cdot70=630'))]
    return enkel(steg, 'Bageriet bakar 630 bullar.', 'Hur många bullar bakar bageriet på en timme?',
                 t='Ett bageri bakar 420 bullar på 6 timmar i jämn takt. Hur många bullar bakar det på 9 timmar?',
                 **tal(630, 'bullar'))


def u_7_731(g):
    har(g, 'En maskin fyller 45 burkar per minut.')
    steg = [li('En timme är 60 minuter', mt(r'60\cdot45=2\,700'))]
    return enkel(steg, '2 700 burkar.')


def u_7_145(g):
    har(g, 'Fyra likadana pumpar fyller 1800 L på 15 min.')
    steg = [li('Flöde för en pump', p('Fyra pumpar ger tillsammans'), mt(r'\frac{1\,800}{15}=120\text{ L/min}'),
               p('En pump ger då'), mt(r'\frac{120}{4}=30\text{ L/min}')),
            li('Flöde för sex pumpar', mt(r'6\cdot30=180\text{ L/min}')),
            li('Tid = volym / flöde', mt(r'\frac{2\,700}{180}=15\text{ min}'))]
    return enkel(steg, 'Det tar 15 minuter.',
                 'Här ändras både antalet pumpar och volymen. Bestäm först hur många liter en pump ger per minut.',
                 t='Fyra likadana pumpar fyller en bassäng med 1 800 liter på 15 minuter. Hur lång tid tar det för '
                   'sex pumpar att fylla 2 700 liter?', **tal(15, 'min'))


def u_7_147(g):
    har(g, 'Fem maskiner producerar 2400 delar på 8 timmar')
    steg = [li('Delar per maskin och aktiv timme', mt(r'\frac{2\,400}{5\cdot8}=60')),
            li('De första 5 schemalagda timmarna', mt(r'7\cdot0{,}85\cdot60\cdot5=1\,785\text{ delar}')),
            li('Delar som återstår', mt(r'3\,150-1\,785=1\,365')),
            li('Sex maskiner per schemalagd timme', mt(r'6\cdot0{,}85\cdot60=306')),
            li('Tid för resten = antal delar / takt', mt(r'\frac{1\,365}{306}\approx4{,}46\text{ h}')),
            li('Total schemalagd tid', mt(r'5+4{,}46\approx9{,}46\text{ h}'))]
    return enkel(steg, 'Ungefär 9,46 timmar.', tolerans=1e-9)


def u_7_732_dummy():  # 7.732 har redan bra facit och ändras inte.
    return None


def u_7_143(g):
    har(g, 'Ett äldreboende har 24 boende.')
    a = [li('Antal personal = antal boende / boende per personal', mt(r'\frac{24}{6}=4'))]
    b = [li('Samma beräkning för kväll och natt', al(r'\text{Kväll: }\frac{24}{8}=3', r'\text{Natt: }\frac{24}{12}=2'))]
    c = [li('Personal under dygnets tre pass', mt(r'4+3+2=9')),
         li('Personaltimmar = antal personal · passets längd', mt(r'9\cdot8=72'))]
    return flerdel([('', a, '4 personal.', 'Hur många grupper om 6 boende finns det bland 24 boende?', ''),
                    ('', b, '3 personal på kvällen och 2 på natten.', 'Dela 24 boende med 8 respektive 12.', ''),
                    ('', c, '72 personaltimmar per dygn.', 'Lägg ihop personalen i de tre passen och multiplicera med '
                     '8 timmar.', '')], g=g)


# --- Blandningar och koncentration --------------------------------------------------------------------------------

def u_7_10(g):
    har(g, 'En blandning kräver 2,5 liter vätska till 10 kg material.')
    steg = [li('Vatten per kg fogbruk', mt(r'\frac{2{,}5}{10}=0{,}25\text{ liter}')),
            li('Multiplicera med 18 kg', mt(r'18\cdot0{,}25=4{,}5\text{ liter}'))]
    return enkel(steg, '4,5 liter vatten.', 'Hur mycket vatten går det åt till 1 kg fogbruk?',
                 t='Till 10 kg fogbruk behövs 2,5 liter vatten. Hur mycket vatten behövs till 18 kg fogbruk?',
                 kgInstruktion='Svara i liter.')


def u_7_151(g):
    har(g, 'Till 2,5 kg material behövs 0,75 liter tillsats.')
    steg = [li('Växtnäring per liter vatten', mt(r'\frac{0{,}75}{2{,}5}=0{,}3\text{ dl}')),
            li('Multiplicera med 8 liter', mt(r'8\cdot0{,}3=2{,}4\text{ dl}'))]
    return enkel(steg, '2,4 dl växtnäring.', 'Hur mycket växtnäring går det åt till en liter vatten?',
                 t='En trädgårdsmästare blandar 0,75 dl växtnäring i 2,5 liter vatten. Hur mycket växtnäring behövs '
                   'till en vattenkanna med 8 liter vatten?', **tal(2.4, 'dl'))


def u_7_42(g):
    har(g, '200 ml koncentrat späds till totalt 1 000 ml.')
    steg = [li(ANDEL, mt(r'\frac{200}{1\,000}=0{,}20=20\,\%'))]
    return enkel(steg, '20 % av saften är koncentrat.',
                 t='200 ml saftkoncentrat späds med vatten till totalt 1 000 ml saft. Hur många procent av saften är '
                   'koncentrat?', **tal(20, '%'))


def u_7_156(g):
    har(g, '50 ml koncentrat ska utgöra 5 % av färdig lösning.')
    steg = [li(r'Det hela: \(\dfrac{\text{delen}}{\text{andelen}}\)', mt(r'\frac{50}{0{,}05}=1\,000\text{ ml}')),
            li('Kontrollera', mt(r'0{,}05\cdot1\,000=50'))]
    return enkel(steg, 'Den färdiga lösningen blir 1 000 ml.',
                 t='Till fönsterputs blandas 50 ml koncentrat med vatten, så att koncentratet blir 5 % av den färdiga '
                   'lösningen. Hur stor blir den färdiga lösningen?', **tal(1000, 'ml'))


def u_7_160(g):
    har(g, 'En blandning ska vara 25 % koncentrat och ha volymen 4,0 L.')
    steg = [li(DEL, p('25 % är en fjärdedel.'), mt(r'0{,}25\cdot4{,}0=1{,}0\text{ liter}'))]
    return enkel(steg, '1,0 liter koncentrat.',
                 t='En kanna med 4,0 liter spolarvätska ska innehålla 25 % koncentrat. Hur mycket koncentrat behövs?',
                 **tal(1, 'liter'))


def u_7_152(g):
    har(g, 'En lösning är 12 volymprocent av ett ämne och har totalvolymen 750 ml.')
    a = [li(DEL, mt(r'0{,}12\cdot750=90\text{ ml}'))]
    b = [li('Resten = hela volymen − alkoholen', mt(r'750-90=660\text{ ml}')),
         li('Kontrollera: resten är 88 %', mt(r'0{,}88\cdot750=660'))]
    d = flerdel([('Hur många milliliter alkohol finns i flaskan?', a, '90 ml.', 'Beräkna 12 % av 750 ml.', ''),
                 ('Hur många milliliter är resten?', b, '660 ml.', 'Subtrahera alkoholen från hela volymen.', '')],
                intro='En flaska fönsterputs på 750 ml innehåller 12 volymprocent alkohol.',
                ledtrad='12 volymprocent betyder 12 ml alkohol i varje 100 ml.')
    d.update(rättSvar=[90, 660], svarEnhet=['ml', 'ml'])
    return d


def u_7_154(g):
    har(g, 'En lösning är 8 volymprocent av ett ämne och har totalvolymen 500 ml.')
    a = [li(DEL, mt(r'0{,}45\cdot400=180\text{ g}'))]
    b = [li('Resten = hela vikten − sockret', mt(r'400-180=220\text{ g}'))]
    d = flerdel([('Hur många gram socker finns i burken?', a, '180 g.', 'Beräkna 45 % av 400 g.', ''),
                 ('Hur många gram väger resten av sylten?', b, '220 g.', 'Subtrahera sockret från hela vikten.', '')],
                intro='En burk sylt väger 400 g, och 45 % av sylten är socker.',
                ledtrad='45 % betyder 45 g socker i varje 100 g sylt.')
    d.update(rättSvar=[180, 220], svarEnhet=['g', 'g'])
    return d


def u_7_153(g):
    har(g, 'En spädningsanvisning anger 1 del koncentrat per 20 delar färdig lösning.')
    a = [li('Koncentratet är en tjugondel av den färdiga lösningen', mt(r'20\cdot150=3\,000\text{ ml}=3\text{ liter}'))]
    b = [li('Färdig lösning med 150 ml koncentrat', mt(r'20\cdot150=3\,000\text{ ml}')),
         li('Vatten = färdig lösning − koncentrat', mt(r'3\,000-150=2\,850\text{ ml}'))]
    c = [li('Omvandla till milliliter', mt(r'5\text{ liter}=5\,000\text{ ml}')),
         li('En tjugondel är koncentrat', mt(r'\frac{5\,000}{20}=250\text{ ml}'))]
    d = flerdel([('Du häller upp 150 ml koncentrat. Hur många liter färdig lösning blir det?', a, '3 liter.',
                  'Om 150 ml är en tjugondel, hur stor är hela volymen?', ''),
                 ('Hur mycket vatten ska du tillsätta till 150 ml koncentrat?', b, '2 850 ml.',
                  'Vattnet är den färdiga lösningen minus koncentratet.', ''),
                 ('Du behöver 5 liter färdig lösning. Hur mycket koncentrat behövs?', c, '250 ml.',
                  'Ta en tjugondel av 5 000 ml.', '')],
                intro='En desinfektionslösning blandas så att koncentratet blir en tjugondel av den färdiga lösningen, '
                      'alltså 1 del koncentrat per 20 delar färdig lösning.',
                ledtrad='Koncentratet är 1/20 av den färdiga lösningen. Använd det sambandet åt båda hållen.')
    d.update(rättSvar=[3, 2850, 250], svarEnhet=['liter', 'ml', 'ml'])
    return d


def u_7_158(g):
    har(g, 'En spädningsanvisning anger 1 del koncentrat per 10 delar färdig lösning.')
    per = li('Medel per liter vatten', mt(r'\frac{40}{5}=8\text{ ml}'))
    a = [per, li('Multiplicera med 8 liter', mt(r'8\cdot8=64\text{ ml}'))]
    b = [per, li('Multiplicera med 12 liter', mt(r'12\cdot8=96\text{ ml}'))]
    c = [li('Varje liter vatten behöver 8 ml medel', mt(r'\frac{40}{5}=8')),
         li('Dela medlet med 8 ml', mt(r'\frac{100}{8}=12{,}5\text{ liter}'))]
    d = flerdel([('Hur mycket medel behövs till 8 liter vatten?', a, '64 ml.',
                  'Hur många milliliter medel går det åt till 1 liter vatten?', ''),
                 ('En hink rymmer 12 liter vatten. Hur mycket medel ska du hälla i?', b, '96 ml.',
                  'Använd mängden medel per liter vatten och multiplicera med 12.', ''),
                 ('Det finns 100 ml medel kvar i flaskan. Hur många liter vatten räcker det till?', c, '12,5 liter.',
                  'Hur många gånger 8 ml är 100 ml?', '')],
                intro='På en flaska golvrengöring står det: ”Dosering: 40 ml medel per 5 liter vatten.”',
                ledtrad='Räkna först ut hur mycket medel som går åt till en liter vatten.')
    d.update(rättSvar=[64, 96, 12.5], svarEnhet=['ml', 'ml', 'liter'])
    return d


def u_7_408(g):
    har(g, 'Ett rengöringsmedel ska blandas 1:40')
    steg = [li('Omvandla till milliliter: 1 liter = 1 000 ml', mt(r'8\text{ liter}=8\,000\text{ ml}')),
            li('1 del medel på 40 delar vatten', mt(r'\frac{8\,000}{40}=200\text{ ml}'))]
    return enkel(steg, '200 ml medel.', 'Medlet ska vara en fyrtiondel av vattnets mängd. Räkna i milliliter.')


def u_7_410(g):
    har(g, 'Ett koncentrat ska spädas 1:9')
    steg = [li('1 : 9 betyder 1 + 9 = 10 lika stora delar', mt(r'1+9=10')),
            li('En del av tio är koncentrat', mt(r'\frac{5}{10}=0{,}5\text{ liter}'))]
    return enkel(steg, '0,5 liter koncentrat.',
                 'Hur många delar består den färdiga blandningen av, och hur många av dem är koncentrat?')


def u_7_725(g):
    har(g, 'Ett rengöringsmedel ska spädas 1:4')
    steg = [li('1 : 4 betyder 1 + 4 = 5 lika stora delar', mt(r'1+4=5')),
            li('En del av fem är medel', mt(r'\frac{3}{5}=0{,}6\text{ liter}'))]
    return enkel(steg, '0,6 liter medel.')


def u_7_729(g):
    har(g, 'Betong blandas av cement, sand och grus i förhållandet 1 : 2 : 3')
    steg = [li('Förhållandet 1 : 2 : 3 ger 6 delar', mt(r'1+2+3=6')),
            li('En del', mt(r'\frac{90}{6}=15\text{ kg}')),
            li('Sand är 2 delar', mt(r'2\cdot15=30\text{ kg}'))]
    return enkel(steg, '30 kg sand.')


def u_7_407(g):
    har(g, 'En bil drar 0,65 liter per mil.')
    steg = [li('Bränsle = förbrukning per mil · antal mil', mt(r'38\cdot0{,}65=24{,}7\text{ liter}'))]
    return enkel(steg, '24,7 liter.', 'Hur mycket bränsle går det åt på en mil, och hur många mil ska bilen köra?')


def u_7_409(g):
    har(g, 'En lösning innehåller 5 g salt per liter.')
    steg = [li('Salt = salt per liter · antal liter', mt(r'3{,}5\cdot5=17{,}5\text{ g}'))]
    return enkel(steg, '17,5 g salt.', 'Hur många gram salt finns i en liter, och hur många liter är det?')


def u_7_66(g):
    har(g, 'En maskin använder 14 kWh för 350 enheter.')
    steg = [li('Energi per kartong', mt(r'\frac{14}{350}=0{,}04\text{ kWh}')),
            li('Energi för 1 200 kartonger', mt(r'1\,200\cdot0{,}04=48\text{ kWh}')),
            li('Kostnad = energi · elpris', mt(r'48\cdot1{,}35=64{,}80\text{ kr}'))]
    return enkel(steg, 'Energikostnaden blir 64,80 kr.',
                 'Bestäm först hur många kWh en kartong kräver. Skala sedan upp till 1 200 kartonger och multiplicera '
                 'med elpriset.',
                 t='En förpackningsmaskin använder 14 kWh för att tillverka 350 kartonger. Nu ska den tillverka 1 200 '
                   'kartonger med samma energiåtgång per kartong. Elpriset är 1,35 kr/kWh. Hur stor blir '
                   'energikostnaden?', **tal(64.8, 'kr'))


def u_7_57(g):
    har(g, 'En procentlösning anger hur många gram som finns i 100 ml.')
    a = [li('500 ml är fem gånger 100 ml', mt(r'\frac{500}{100}=5')),
         li('Fem gånger så mycket natriumklorid', mt(r'5\cdot0{,}9=4{,}5\text{ g}'))]
    b = [li('1 000 ml är tio gånger 100 ml', mt(r'10\cdot0{,}9=9\text{ g}'))]
    c = [li('5 % betyder 5 g per 100 ml', p('Glukoslösningen har 5 g glukos i varje 100 ml.')),
         li('250 ml är 2,5 gånger 100 ml', mt(r'2{,}5\cdot5=12{,}5\text{ g}'))]
    d = flerdel([('Hur många gram natriumklorid finns i 500 ml av en 0,9-procentig lösning?', a, '4,5 g.',
                  'Hur många gånger 100 ml är 500 ml?', ''),
                 ('Hur många gram natriumklorid finns i 1 000 ml av samma lösning?', b, '9 g.',
                  'Hur många gånger 100 ml är 1 000 ml?', ''),
                 ('Hur många gram glukos finns i 250 ml av en 5-procentig glukoslösning?', c, '12,5 g.',
                  'Hur många gram glukos finns i 100 ml? Hur många gånger 100 ml är 250 ml?', '')],
                intro='En procentlösning i sjukvården anger hur många gram som finns i 100 ml. Natriumklorid 0,9 % '
                      'innehåller alltså 0,9 g per 100 ml.',
                ledtrad='0,9 % betyder 0,9 g per 100 ml. Jämför varje volym med 100 ml.')
    d.update(rättSvar=[4.5, 9, 12.5], svarEnhet=['g', 'g', 'g'])
    return d


def u_7_81(g):
    har(g, r'I den här uppgiften betyder \(p\,\%\) (m/V)')
    a = [li('5 % (m/V) betyder 5 g per 100 ml', p('Volymen är precis 100 ml, så det finns 5 g glukos.'))]
    b = [li('Det finns 0,9 g natriumklorid i varje 100 ml'),
         li('Hur många gånger 0,9 g är 2,25 g?', mt(r'\frac{2{,}25}{0{,}9}=2{,}5')),
         li('Lika många gånger 100 ml', mt(r'2{,}5\cdot100=250\text{ ml}'))]
    c = [li('Gram per 100 ml', p('500 ml är fem gånger 100 ml.'), mt(r'\frac{50}{5}=10\text{ g}')),
         li('Gram per 100 ml är koncentrationen i % (m/V)', p('10 g per 100 ml betyder 10 % (m/V).'))]
    d = flerdel([('Hur många gram glukos finns i 100 ml glukoslösning med koncentrationen 5 % (m/V)?', a, '5 g.',
                  'Läs definitionen: hur många gram finns i 100 ml?', ''),
                 ('En patient ska få 2,25 g natriumklorid ur en lösning med koncentrationen 0,9 % (m/V). Hur många '
                  'milliliter lösning är det?', b, '250 ml.',
                  'Hur många gånger 0,9 g är 2,25 g? Så många gånger 100 ml behövs.', ''),
                 ('500 ml lösning innehåller 50 g glukos. Vilken koncentration har lösningen i % (m/V)?', c,
                  '10 % (m/V).', 'Hur många gram glukos finns i 100 ml av lösningen?', '')],
                intro=r'I sjukvården betyder \(p\,\%\) (m/V) att det finns \(p\) gram löst ämne per 100 ml lösning.',
                ledtrad='Procenttalet betyder gram per 100 ml. Jämför därför varje volym med 100 ml.')
    d.update(rättSvar=[5, 250, 10], svarEnhet=['g', 'ml', '%'])
    return d


def u_7_43(g):
    har(g, 'En lösning på 8,0 L innehåller 10 volymprocent löst ämne.')
    steg = [li('Mängden löst ämne ändras inte', mt(r'0{,}10\cdot8{,}0=0{,}8\text{ L}')),
            li('Ny volym', mt(r'8{,}0-2{,}0=6{,}0\text{ L}')),
            li(ANDEL, mt(r'\frac{0{,}8}{6{,}0}\approx0{,}133=13{,}3\,\%'))]
    return enkel(steg, 'Koncentrationen blir cirka 13,3 %.', kgInstruktion=None, **tal(0.8 / 6 * 100, '%'))


def u_7_58(g):
    har(g, '2,0 L av en 30-procentig lösning späds med vatten till 12 %.')
    steg = [li('Mängden löst ämne ändras inte vid spädning', mt(r'0{,}30\cdot2{,}0=0{,}60\text{ L}')),
            li(r'Efter spädningen är 0,60 L 12 % av slutvolymen \(V\)', al(r'0{,}12V=0{,}60',
                                                                          r'V=\frac{0{,}60}{0{,}12}=5{,}0'))]
    return enkel(steg, 'Slutvolymen blir 5,0 L.', **tal(5, 'L'))


def u_7_161(g):
    har(g, '3,0 L 20-procentig lösning blandas med 2,0 L 5-procentig.')
    steg = [li('Löst ämne i varje lösning', al(r'3{,}0\cdot0{,}20=0{,}60\text{ L}', r'2{,}0\cdot0{,}05=0{,}10\text{ L}')),
            li('Totalt löst ämne och total volym', al(r'0{,}60+0{,}10=0{,}70\text{ L}', r'3{,}0+2{,}0=5{,}0\text{ L}')),
            li(ANDEL, mt(r'\frac{0{,}70}{5{,}0}=0{,}14=14\,\%'))]
    # rättSvar är strängen '14' (låst i tools/fellogg-2026-11-04-0757.test.js).
    return enkel(steg, 'Blandningens koncentration är 14 %.', kgInstruktion=None, **tal('14', '%'))


def u_7_157(g):
    har(g, 'Ett värmesystem rymmer 240 liter vätska.')
    a = [li(DEL, mt(r'0{,}30\cdot240=72\text{ liter}'))]
    b = [li('Resten är vatten', mt(r'240-72=168\text{ liter}'))]
    c = [li(ANDEL, mt(r'\frac{50}{240}\approx0{,}208=20{,}8\,\%'), p('Det är mindre än 30 %, så frostskyddet blir '
                                                                     'sämre.'))]
    d = flerdel([('', a, '72 liter glykol.', 'Beräkna 30 % av 240 liter.', ''),
                 ('', b, '168 liter vatten.', 'Ta hela volymen minus glykolen.', ''),
                 ('', c, 'Glykolhalten blir cirka 20,8 %.', 'Dela de 50 litrarna glykol med systemets 240 liter.', '',
                  {'kgInstruktion': None})], g=g)
    d.update(rättSvar=[72, 168, 50 / 240 * 100], tolerans=[None, None, 1e-9], svarEnhet=['liter', 'liter', '%'],
             kgInstruktion=None)
    return d


def u_7_09(g):
    har(g, 'Efter en process ska en färdig blandning vara 31,5 liter')
    steg = [li('Förhållandet 2 : 7 ger 9 delar', al(r'\text{en del}=\frac{31{,}5}{9}=3{,}5\text{ L}',
                                                    r'\text{koncentrat: }2\cdot3{,}5=7{,}0\text{ L}',
                                                    r'\text{vatten: }7\cdot3{,}5=24{,}5\text{ L}')),
            li('Räkna baklänges: 95 % av koncentratet finns kvar', mt(r'\frac{7{,}0}{0{,}95}\approx7{,}37\text{ L}')),
            li('90 % av vattnet finns kvar', mt(r'\frac{24{,}5}{0{,}90}\approx27{,}22\text{ L}')),
            li('Kontrollera', al(r'7{,}368\cdot0{,}95\approx7{,}0', r'27{,}22\cdot0{,}90\approx24{,}5'))]
    return enkel(steg, 'Ungefär 7,37 L koncentrat och 27,22 L vatten.',
                 t='Ett företag tillverkar saft. Den färdiga saften ska vara 31,5 liter och ha förhållandet koncentrat '
                   ': vatten = 2 : 7.</p><p>Under tillverkningen försvinner 5 % av koncentratet och 10 % av '
                   'vattnet.</p><p>Hur många liter koncentrat och vatten måste mätas upp från början?',
                 rättSvar=[7 / 0.95, 24.5 / 0.9], tolerans=[1e-9, 1e-9])


def u_7_79(g):
    har(g, 'Från början blandas råvara A och B i massförhållandet 3:2.')
    steg = [li('Skriv startmängderna med förhållandet 3 : 2', p(r'A väger \(3k\) kg och B \(2k\) kg från början.')),
            li('Fördela 456 kg i förhållandet 23 : 15', al(r'23+15=38\text{ delar}',
                                                           r'\text{A kvar: }\frac{23}{38}\cdot456=276',
                                                           r'\text{B kvar: }\frac{15}{38}\cdot456=180')),
            li('92 % av A finns kvar', al(r'0{,}92\cdot3k=276', r'k=100'),
               p('Alltså vägdes 300 kg A och 200 kg B upp.')),
            li('Andel av B som finns kvar', mt(r'\frac{180}{200}=0{,}90'), p('10 % av B har försvunnit.'))]
    return enkel(steg, r'\(p=10\), och 300 kg A och 200 kg B vägdes upp.')


def u_7_82(g):
    har(g, 'En behållare innehåller 10 L 20-procentig lösning.')
    steg = [li(r'Varje omgång finns andelen \(1-\frac{x}{10}\) av ämnet kvar',
               p(r'Av 10 liter tappas \(x\) liter ut, och med dem samma andel av det lösta ämnet.')),
            li('Två omgångar', mt(r'0{,}20\cdot\left(1-\frac{x}{10}\right)^2=0{,}128')),
            li('Lös ut parentesen', al(r'\left(1-\frac{x}{10}\right)^2=0{,}64', r'1-\frac{x}{10}=0{,}8'),
               p(r'Den negativa roten är orimlig eftersom \(0\le x\le10\).')),
            li(r'Lös ut \(x\)', al(r'\frac{x}{10}=0{,}2', r'x=2'))]
    return enkel(steg, r'\(x=2\), alltså 2 liter.', svarEnhet='liter')


def u_7_155(g):
    har(g, 'Ett värmesystem rymmer 300 liter och innehåller 25 % glykol.')
    steg = [li('Glykol från början', mt(r'0{,}25\cdot300=75\text{ L}')),
            li(r'När \(x\) liter byts ut', p(r'Ut går \(0{,}25x\) liter glykol, och in kommer \(x\) liter ren glykol.'),
               mt(r'75-0{,}25x+x=75+0{,}75x')),
            li('Målet: 40 % av 300 liter', mt(r'0{,}40\cdot300=120\text{ L}')),
            li('Lös ekvationen', al(r'75+0{,}75x=120', r'0{,}75x=45', r'x=60'))]
    return enkel(steg, 'Montören ska tappa ur 60 liter.', **tal(60, 'liter'))


def u_7_159(g):
    har(g, 'Du har 30-procentig och 5-procentig lösning.')
    steg = [li(r'Låt \(x\) liter vara 30 %-lösningen', p(r'Då är \(10-x\) liter 5 %-lösningen.')),
            li('Mängden löst ämne', al(r'0{,}30x+0{,}05(10-x)', r'=0{,}25x+0{,}5')),
            li('Efter avdunstningen: 18 % av 8,0 liter', mt(r'0{,}18\cdot8{,}0=1{,}44\text{ L}')),
            li('Avdunstningen tar bara vatten, så mängderna löst ämne är lika', al(r'0{,}25x+0{,}5=1{,}44',
                                                                                    r'0{,}25x=0{,}94', r'x=3{,}76')),
            li('Den andra lösningen', mt(r'10-3{,}76=6{,}24\text{ L}'))]
    return enkel(steg, '3,76 L av 30 %-lösningen och 6,24 L av 5 %-lösningen.', tolerans=[1e-9, 1e-9])


del u_7_732_dummy


def _procent(v):
    """Hårt mellanslag före % och kring kolon i förhållanden (”23 : 15”), så att de inte bryts på mobilen. Formler och taggar rörs inte."""
    if isinstance(v, str):
        return ''.join(d if d.startswith(('\\(', '\\[', '<svg')) else re.sub(r'(?<=\d) : (?=\d)', '\u00a0:\u00a0', re.sub(r'(?<=\d) %', '\u00a0%', d))
                       for d in re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|<svg[\s\S]*?</svg>)', v))
    if isinstance(v, list):
        return [_procent(x) for x in v]
    if isinstance(v, dict):
        return {k: _procent(x) if k in ('t', 's', 'ledtrad', 'txt', 'kommentar', 'delar', 'alternativ') else x
                for k, x in v.items()}
    return v


def _med_procent(fn):
    return lambda g: _procent(fn(g))


ANDRINGAR = {k: _med_procent(v) for k, v in andringar(globals()).items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
