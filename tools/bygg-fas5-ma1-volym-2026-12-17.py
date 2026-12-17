r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `volym` (Volym och begränsningsarea, 39 uppgifter).

Brister:
- Mallrubriker med bara formeln och i 4.539 en lista över orelaterade enhetsbyten (”1 km = 1 000 m, 1 kg = 1 000 g …”).
  Facit utan steglista i ungefär 20 uppgifter. Nu följer alla FACITMALL med formeln i en rubrik som säger vad den
  används till.
- Trasig formel i 4.538 (”1 d m^3”) och orimlig precision i svarsraderna i 4.541 (”71,995 cm³”), 4.542
  (”5,5753 liter”) och 4.547 (”376,99 cm²”).
- Avrundade facitvärden (4.540, 4.541, 4.542, 4.547, 4.569, 4.595, 4.596) och för stora toleranser för exakta π-värden
  (4.583, 4.587, 4.703, 4.706, 4.707, 4.713, 4.715) är nu exakta värden med `tolerans` 1e-9 och talformat.
- 4.594 gav samma volym som 4.593 (1,44 m³). Gruset ligger nu 6 cm djupt.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-volym-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'volym'
EX = dict(tolerans=1e-9)
NUM = dict(svarFormat='numeriskt', tolerans=1e-9)
PI = math.pi
RATBLOCK = r'\(V=l\cdot b\cdot h\)'


# ================================================================== rätblock och prismor
def u_4_538(g):
    har(g, 'Ett akvarium är invändigt 60 cm långt, 30 cm brett och 35 cm högt.')
    return enkel([li(r'Akvariet är ett rätblock: ' + RATBLOCK, mt(r'V=60\cdot30\cdot35=63\,000\text{ cm}^3')),
                  li(r'En liter är en kubikdecimeter: \(1\text{ dm}^3=1\,000\text{ cm}^3\)',
                     mt(r'\frac{63\,000}{1\,000}=63\text{ dm}^3=63\text{ liter}'))], '63 liter')


def u_4_539(g):
    har(g, 'En sandlåda är 2,0 m lång och 1,5 m bred.')
    return enkel([li('Djupet i meter', mt(r'30\text{ cm}=0{,}30\text{ m}')),
                  li(r'Sanden fyller ett rätblock: ' + RATBLOCK, mt(r'V=2{,}0\cdot1{,}5\cdot0{,}30=0{,}9'))], '0,9 m³')


def u_4_543(g):
    har(g, 'En kubformad förvaringslåda har volymen 216 dm³.')
    return enkel([li(r'Kubens volym: \(V=s^3\)', mt(r's^3=216')),
                  li('Tredje roten', mt(r's=\sqrt[3]{216}=6'), p('Kontroll: 6 · 6 · 6 = 216.'))], '6 dm')


def u_4_544(g):
    har(g, 'Ett tält har formen av ett prisma.')
    return enkel([li(r'Gaveln är en triangel: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{2{,}4\cdot1{,}5}{2}=1{,}8')),
                  li(r'Prismats volym: \(V=\text{gavelns area}\cdot\text{längd}\)', mt(r'V=1{,}8\cdot3{,}0=5{,}4'))], '5,4 m³')


def u_4_700(g):
    har(g, 'Hur stor är rätblockets volym?')
    return enkel([li(r'Rätblockets volym: ' + RATBLOCK, mt(r'V=5\cdot3\cdot2=30'))], '30 cm³')


def u_4_701(g):
    har(g, 'Figuren är byggd av små kuber med volymen 1 cm³.')
    return enkel([li('Kuber i ett lager', mt(r'4\cdot3=12'), p('Räkna även kuberna som inte syns.')),
                  li('Två lager', mt(r'12\cdot2=24'))], '24 cm³')


def u_4_702(g):
    har(g, 'En kubformad blomlåda är 4 dm lång invändigt.')
    return enkel([li(r'Kubens volym: \(V=s^3\)', mt(r'V=4^3=64\text{ dm}^3')),
                  li(r'En liter är en kubikdecimeter', mt(r'64\text{ dm}^3=64\text{ liter}'))], '64 liter')


def u_4_704(g):
    har(g, 'En simbassäng är 25 m lång, 10 m bred och 1,5 m djup överallt.')
    return enkel([li(r'Vattnet fyller ett rätblock: ' + RATBLOCK, mt(r'V=25\cdot10\cdot1{,}5=375'))], '375 m³')


def u_4_705(g):
    har(g, 'En mjölkförpackning är 7 cm lång, 7 cm bred och 20 cm hög.')
    return enkel([li('Volymen är tre längder gånger varandra', mt(r'\text{cm}\cdot\text{cm}\cdot\text{cm}=\text{cm}^3')),
                  li('Kontroll', p(r'\(7\cdot7\cdot20=980\) cm³, nästan en liter.'))], 'cm³')


def u_4_710(g):
    har(g, 'En chokladkartong har formen av ett prisma med triangulära gavlar.')
    return enkel([li(r'Gaveln är en triangel: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{4\cdot3{,}5}{2}=7')),
                  li(r'Prismats volym: \(V=\text{gavelns area}\cdot\text{längd}\)', mt(r'V=7\cdot20=140'))], '140 cm³')


def u_4_711(g):
    har(g, 'Ett förråd är 6 m långt och 4 m brett.')
    return enkel([li('Dela upp förrådet i ett rätblock och ett prisma', p('Rätblocket når till takfoten, prismat är taket.')),
                  li(r'Rätblocket: ' + RATBLOCK, mt(r'6\cdot4\cdot3=72')),
                  li(r'Taket: \(V=\text{gavelns area}\cdot\text{längd}\)', mt(r'\frac{4\cdot1{,}5}{2}\cdot6=3\cdot6=18')),
                  li('Lägg ihop', mt(r'72+18=90'))], '90 m³')


def u_4_712(g):
    har(g, 'Varje kant i en kub blir dubbelt så lång.')
    return enkel([li(r'Kubens volym: \(V=s^3\)', mt(r'(2s)^3=2s\cdot2s\cdot2s=8s^3')),
                  li('Figuren', p('Den stora kuben består av 2 · 2 · 2 = 8 småkuber.'))], '8 gånger')


def u_4_714(g):
    har(g, 'Ett tomt akvarium med raka väggar har en botten som är 50 cm lång och 30 cm bred.')
    return enkel([li(r'Vattenvolymen i cm³: \(1\text{ liter}=1\,000\text{ cm}^3\)', mt(r'30\text{ liter}=30\,000\text{ cm}^3')),
                  li(r'Rätblockets volym: \(V=\text{bottenarea}\cdot h\)', al(r'30\,000=50\cdot30\cdot h=1\,500h', r'h=20'))],
                 '20 cm')


# ================================================================== cylinder, kon och klot
def u_4_540(g):
    har(g, 'En cylindrisk vattentank har radien 0,6 m och höjden 1,5 m.')
    return enkel([li(r'Cylinderns volym: \(V=\pi r^2h\)', mt(r'V=\pi\cdot0{,}6^2\cdot1{,}5=0{,}54\pi\approx1{,}70'))],
                 'Cirka 1,70 m³', rättSvar=0.54 * PI, **NUM)


def u_4_541(g):
    har(g, 'En glasstrut har formen av en kon med radien 2,5 cm och höjden 11 cm.')
    v = PI * 2.5 ** 2 * 11 / 3
    nara(v, 71.995, 1e-3)
    return enkel([li(r'Konens volym: \(V=\frac{\pi r^2h}{3}\)', p('En kon rymmer en tredjedel av cylindern med samma botten och höjd.'),
                     mt(r'V=\frac{\pi\cdot2{,}5^2\cdot11}{3}\approx72'))], 'Cirka 72 cm³', rättSvar=v, **NUM)


def u_4_542(g):
    har(g, 'En fotboll har en innerdiameter på 22 cm.')
    v = 4 * PI * 11 ** 3 / 3 / 1000
    return enkel([li('Radien är halva diametern', mt(r'r=11\text{ cm}')),
                  li(r'Klotets volym: \(V=\frac{4\pi r^3}{3}\)', mt(r'V=\frac{4\pi\cdot11^3}{3}\approx5\,575\text{ cm}^3')),
                  li('Gör om till liter', mt(r'5\,575\text{ cm}^3\approx5{,}6\text{ dm}^3=5{,}6\text{ liter}'))],
                 'Cirka 5,6 liter', rättSvar=v, **NUM)


def u_4_569(g):
    har(g, 'Ett cylindriskt glas är invändigt 7,0 cm i diameter och 12 cm högt.')
    return enkel([li(r'Cylinderns volym: \(V=\pi r^2h\)', p('Radien är 3,5 cm.'), mt(r'V=\pi\cdot3{,}5^2\cdot12\approx461{,}8\text{ cm}^3')),
                  li(r'Gör om till deciliter: \(1\text{ dl}=100\text{ cm}^3\)', mt(r'\frac{461{,}8}{100}\approx4{,}6'))],
                 'Cirka 4,6 dl', rättSvar=PI * 3.5 ** 2 * 12 / 100, **NUM)


def u_4_570(g):
    har(g, 'En cylinderformad burk med innerradien 5 cm innehåller vatten.')
    return enkel([li(r'Kulans volym: \(V=\frac{4\pi r^3}{3}\)', mt(r'V=\frac{4\pi\cdot3^3}{3}=36\pi')),
                  li(r'Vattnet stiger som en cylinder: \(V=\pi R^2\cdot\Delta h\)', mt(r'\pi\cdot5^2\cdot\Delta h=25\pi\cdot\Delta h')),
                  li('Samma volym', al(r'25\pi\cdot\Delta h=36\pi', r'\Delta h=\frac{36}{25}=1{,}44'))], 'Cirka 1,4 cm', **EX)


def u_4_587(g):
    har(g, 'En glasstrut har formen av en kon med radien 2,5 cm och höjden 10 cm.')
    return enkel([li(r'Glassen i struten: \(V=\frac{\pi r^2h}{3}\)', mt(r'\frac{\pi\cdot2{,}5^2\cdot10}{3}\approx65{,}45')),
                  li(r'Halvklotet: \(V=\frac12\cdot\frac{4\pi r^3}{3}\)', mt(r'\frac{2\pi\cdot2{,}5^3}{3}\approx32{,}72')),
                  li('Lägg ihop', mt(r'65{,}45+32{,}72\approx98{,}2'), p('Det är ungefär 1 dl glass.'))],
                 'Cirka 98,2 cm³', **EX)


def u_4_703(g):
    har(g, 'Ett blockljus av stearin har formen av en cylinder.')
    return enkel([li(r'Cylinderns volym: \(V=\pi r^2h\)', p('I figuren är radien 4 cm och höjden 12 cm.'),
                     mt(r'V=\pi\cdot4^2\cdot12=192\pi\approx603'))], 'Cirka 603 cm³', **EX)


def u_4_706(g):
    har(g, 'Grushögen i figuren har formen av en kon.')
    return enkel([li(r'Konens volym: \(V=\frac{\pi r^2h}{3}\)', mt(r'V=\frac{\pi\cdot3^2\cdot2}{3}=6\pi\approx18{,}8'))],
                 'Cirka 19 m³', **EX)


def u_4_707(g):
    har(g, 'Ett vattentorn har en klotformad tank med diametern 12 m.')
    return enkel([li('Radien är halva diametern', mt(r'r=6\text{ m}')),
                  li(r'Klotets volym: \(V=\frac{4\pi r^3}{3}\)', mt(r'V=\frac{4\pi\cdot6^3}{3}=288\pi\approx905'))],
                 'Cirka 905 m³', **EX)


def u_4_713(g):
    har(g, 'En cylindrisk vattenflaska har de invändiga måtten 7 cm i diameter och 20 cm i höjd.')
    return enkel([li(r'Cylinderns volym: \(V=\pi r^2h\)', mt(r'V=\pi\cdot3{,}5^2\cdot20\approx770\text{ cm}^3')),
                  li(r'Gör om till liter: \(1\text{ liter}=1\,000\text{ cm}^3\)', mt(r'770\text{ cm}^3\approx0{,}77\text{ liter}'))],
                 'Cirka 0,77 liter', **EX)


def u_4_715(g):
    har(g, 'En ishockeypuck är en cylinder med diametern 7,6 cm och höjden 2,5 cm.')
    return enkel([li('Radien är halva diametern', mt(r'r=3{,}8\text{ cm}')),
                  li(r'Cylinderns volym: \(V=\pi r^2h\)', mt(r'V=\pi\cdot3{,}8^2\cdot2{,}5\approx113'))], 'Cirka 113 cm³', **EX)


# ================================================================== begränsningsarea
def u_4_545(g):
    har(g, 'En present i form av ett rätblock är 30 cm × 20 cm × 10 cm.')
    return enkel([li('Tre par lika stora sidor', al(r'30\cdot20=600', r'30\cdot10=300', r'20\cdot10=200')),
                  li('Begränsningsarean är alla sex sidorna', al(r'2\cdot(600+300+200)', r'=2\cdot1\,100=2\,200'))], '2 200 cm²')


def u_4_546(g):
    har(g, 'En träkub med kantlängden 4 cm målas på alla sidor.')
    return enkel([li('En sida är en kvadrat', mt(r'4\cdot4=16')),
                  li('En kub har sex sidor', mt(r'6\cdot16=96'))], '96 cm²')


def u_4_547(g):
    har(g, 'En konservburk är en cylinder med radien 4,0 cm och höjden 11 cm.')
    return enkel([li(r'Lock och botten: två cirklar, \(2\pi r^2\)', mt(r'2\pi\cdot4^2=32\pi\approx100{,}5')),
                  li(r'Sidan är en rektangel: omkretsen gånger höjden, \(2\pi rh\)', mt(r'2\pi\cdot4\cdot11=88\pi\approx276{,}5')),
                  li('Lägg ihop', mt(r'32\pi+88\pi=120\pi\approx377'))], 'Cirka 377 cm²', rättSvar=120 * PI, **NUM)


def u_4_548(g):
    har(g, 'Ett rum är 5,0 m långt, 4,0 m brett och 2,5 m högt.')
    return enkel([li('Två långa väggar', mt(r'2\cdot5{,}0\cdot2{,}5=25')),
                  li('Två korta väggar', mt(r'2\cdot4{,}0\cdot2{,}5=20')),
                  li('Lägg ihop', mt(r'25+20=45'))], '45 m²')


def u_4_549(g):
    har(g, 'Väggarna i ett rum har en total area på 45 m² och ska målas två gånger.')
    return enkel([li('Två strykningar', mt(r'2\cdot45=90\text{ m}^2')),
                  li('Antal burkar', mt(r'\frac{90}{12}=7{,}5'),
                     p('Det går inte att köpa en halv burk, så det behövs 8 burkar.'))], '8 burkar')


def u_4_550(g):
    har(g, 'Vilken av storheterna kan mätas i kvadratcentimeter?')
    return enkel([li('cm² är en areaenhet', p('Två längder har multiplicerats.')),
                  li('Begränsningsarean är en area', p('Volym mäts i cm³, massa i gram och längd i cm.'))],
                 'En lådas begränsningsarea')


def u_4_583(g):
    har(g, 'En sluten cylinderformad burk har radien 3 cm och höjden 10 cm.')
    return enkel([li(r'Botten och lock: \(2\pi r^2\)', mt(r'2\pi\cdot3^2=18\pi')),
                  li(r'Mantelytan: omkretsen gånger höjden, \(2\pi rh\)', mt(r'2\pi\cdot3\cdot10=60\pi')),
                  li('Lägg ihop', mt(r'18\pi+60\pi=78\pi\approx245{,}0'))], 'Cirka 245,0 cm²', **EX)


def u_4_708(g):
    har(g, 'Figuren visar en kub som har vikts ut.')
    return enkel([li('Den utvikta kuben har sex kvadrater', mt(r'3\cdot3=9')),
                  li('Sex sidor', mt(r'6\cdot9=54'))], '54 cm²')


def u_4_709(g):
    har(g, 'En låda utan lock har formen av ett rätblock.')
    return enkel([li('Botten', mt(r'30\cdot20=600')),
                  li('Fyra väggar, två och två lika', al(r'2\cdot30\cdot12+2\cdot20\cdot12', r'=720+480=1\,200')),
                  li('Lägg ihop (locket saknas)', mt(r'600+1\,200=1\,800'))], '1 800 cm²')


# ================================================================== material och förbrukning
def u_4_593(g):
    har(g, 'En betongplatta ska gjutas.')
    return enkel([li('Tjockleken i meter', mt(r'12\text{ cm}=0{,}12\text{ m}')),
                  li(r'Plattan är ett rätblock: ' + RATBLOCK, mt(r'V=4{,}0\cdot3{,}0\cdot0{,}12=1{,}44'))], '1,44 m³')


def u_4_594(g):
    har(g, 'En gångväg som är 15 m lång och 1,2 m bred ska täckas med grus till djupet 8 cm.')
    lika(round(15 * 1.2 * 0.06 * 1000), 1080)
    t = g['t']
    for a, b, n in [('till djupet 8 cm', 'till djupet 6 cm', 1), ('Gruset läggs 8 cm djupt.', 'Gruset läggs 6 cm djupt.', 2)]:
        assert t.count(a) == n, a
        t = t.replace(a, b)
    assert '8 cm' not in t
    return dict(enkel([li(r'Grusets volym: ' + RATBLOCK, p('Djupet är 6 cm = 0,06 m.'), mt(r'V=15\cdot1{,}2\cdot0{,}06=1{,}08\text{ m}^3')),
                       li(r'Gör om till liter: \(1\text{ m}^3=1\,000\text{ liter}\)', mt(r'1{,}08\text{ m}^3=1\,080\text{ liter}')),
                       li('Antal säckar', mt(r'\frac{1\,080}{25}=43{,}2'),
                          p('43 säckar räcker inte, så det behövs 44.'))], '44 säckar', rättSvar=44), t=t)


def u_4_595(g):
    har(g, 'En cylindrisk tank har diametern 1,2 m och höjden 1,8 m.')
    v = 0.75 * PI * 0.6 ** 2 * 1.8 * 1000
    nara(v, 1526.8, 0.1)
    return enkel([li(r'Hela tanken: \(V=\pi r^2h\)', mt(r'V=\pi\cdot0{,}6^2\cdot1{,}8\approx2{,}036\text{ m}^3')),
                  li('75 % av volymen', mt(r'0{,}75\cdot2{,}036\approx1{,}527\text{ m}^3')),
                  li(r'Gör om till liter: \(1\text{ m}^3=1\,000\text{ liter}\)', mt(r'1{,}527\text{ m}^3\approx1\,530\text{ liter}'))],
                 'Cirka 1 530 liter')


def u_4_596(g):
    har(g, 'De fyra ytterväggarna på en bod ska målas två gånger.')
    return enkel([li('Väggarna', al(r'2\cdot3{,}0\cdot2{,}2+2\cdot2{,}0\cdot2{,}2', r'=13{,}2+8{,}8=22{,}0')),
                  li('Dra bort dörren', al(r'22{,}0-0{,}9\cdot2{,}0', r'=22{,}0-1{,}8=20{,}2')),
                  li('Två strykningar', mt(r'2\cdot20{,}2=40{,}4\text{ m}^2')),
                  li('Färgåtgång', mt(r'\frac{40{,}4}{10}\approx4{,}0'))], 'Cirka 4,0 liter', rättSvar=4.04, **EX)


def u_4_597(g):
    har(g, 'En container rymmer 2,5 m³.')
    return enkel([li(r'En kubikmeter: \(1\text{ m}^3=1\,000\text{ dm}^3=1\,000\text{ liter}\)',
                     mt(r'2{,}5\cdot1\,000=2\,500'))], '2 500 liter')


def u_4_716(g):
    har(g, 'En pallkrage är 1,2 m lång och 0,8 m bred.')
    return enkel([li(r'Jordens volym: ' + RATBLOCK, al(r'V=1{,}2\cdot0{,}8\cdot0{,}3=0{,}288\text{ m}^3', r'=288\text{ liter}')),
                  li('Antal säckar', mt(r'\frac{288}{30}=9{,}6'), p('Man köper hela säckar, alltså 10.'))], '10 säckar')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    lika(len(ANDRINGAR), 39)
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
