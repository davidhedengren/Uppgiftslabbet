r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `strackor_vinklar` (Sträckor och vinklar med trigonometri, 45 uppgifter).

Brister:
- 4.443–4.454 hade samma mallfacit (”Rita en rätvinklig triangel och markera vad som är känt och vad som söks. …
  Resultatet blir cirka …”) och samma mallledtråd (”Rita en skiss. Vilken sida är hypotenusa …?”). 4.453 handlar om
  vinkelsumman men hade samma mall. Övriga facit var löpande text eller hade mallrubriker som ”Tangens: tan v = …”.
  Nu har alla facit steglistor, och rubriken säger varför sinus, cosinus eller tangens passar och visar ekvationen
  med uppgiftens tal.
- 4.33 kallade vägen för ”ledningen”. 4.62 hade ett rörigt facit med kommatecken i stället för steg.
- Dubbletter:
  - 4.68 var samma tornuppgift som 4.167 (28° och 41°) och handlar nu om ett berg (9° och 14° på 2,0 km).
  - 4.04 hade samma lina som 4.234 (18 m, 52°) och har nu 24 m och 40°.
  - 4.66, 4.182 och 4.443 var tre stegar som söker höjden. Nu är 4.66 en rutschkana och 4.182 en brandbilsstege.
  - 4.445 var ännu en flaggstångsskugga, som 4.169, och är nu en gran.
- 4.167 hade det felavrundade mellanresultatet 47,2 m (47,25). Nu står 47,3 m i facit och i delkort b.
- Svar som text (”14.2”) och avrundade facitvärden med toleranser är nu exakta värden med `tolerans` 1e-9, enhet och
  talformat. Vinklar har formatet `numeriskt` med enheten °, eftersom `grader` underkände korrekt avrundade svar.
  ”Avrunda till närmaste meter” är borttaget av samma skäl.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-strackor-vinklar-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'strackor_vinklar'


def r(v):
    return math.radians(v)


def sin(v):
    return math.sin(r(v))


def cos(v):
    return math.cos(r(v))


def tan(v):
    return math.tan(r(v))


def asin(x):
    return math.degrees(math.asin(x))


def acos(x):
    return math.degrees(math.acos(x))


def atan(x):
    return math.degrees(math.atan(x))


def M(v, **o):
    """Längd i meter."""
    return dict(rättSvar=v, tolerans=1e-9, svarFormat='numeriskt', svarEnhet='m', **o)


def CM(v, **o):
    return dict(rättSvar=v, tolerans=1e-9, svarFormat='numeriskt', svarEnhet='cm', **o)


def GR(v, **o):
    return dict(rättSvar=v, tolerans=1e-9, svarFormat='numeriskt', svarEnhet='°', **o)


def LOSUT(uttr):
    return li('Lös ut den sökta sidan', mt(uttr))


# ================================================================== sinus: motstående katet och hypotenusa
def u_4_04(g):
    har(g, 'En lina är 18 m lång och bildar vinkeln 52° med marken.')
    h = 24 * sin(40)
    nara(h, 15.427, 1e-3)
    return enkel([li(r'Linan är hypotenusan och höjdskillnaden ligger mitt emot 40°: \(\sin40^\circ=\frac{h}{24}\)'),
                  LOSUT(r'h=24\sin40^\circ\approx15{,}4')], 'Cirka 15,4 m',
                 'Linan är den längsta sidan. Ligger höjdskillnaden mitt emot vinkeln eller intill den?',
                 'En spänd lina från en klippkant ner till marken är 24 m lång och bildar vinkeln 40° med marken. Hur '
                 'stor är höjdskillnaden mellan linans ändar?', **M(h))


def u_4_61(g):
    har(g, 'En staglina bildar vinkeln 52° med marken och fästs 6,0 m upp på en mast.')
    return enkel([li(r'Höjden 6,0 m ligger mitt emot 52°, och linan är hypotenusan: \(\sin52^\circ=\frac{6{,}0}{L}\)'),
                  LOSUT(r'L=\frac{6{,}0}{\sin52^\circ}\approx7{,}6')], 'Cirka 7,6 m', **M(6 / sin(52)))


def u_4_66(g):
    har(g, 'Foten på en 3,6 m lång stege står på plan mark.')
    h = 3.6 * sin(34)
    return enkel([li(r'Rutschkanan är hypotenusan och höjden ligger mitt emot 34°: \(\sin34^\circ=\frac{h}{3{,}6}\)'),
                  LOSUT(r'h=3{,}6\sin34^\circ\approx2{,}0')], 'Cirka 2,0 m',
                 'Rutschkanan är hypotenusan. Vilken sida ligger mitt emot vinkeln mot marken?',
                 'En rak rutschkana är 3,6 m lång och lutar 34° mot marken. Hur högt över marken ligger rutschkanans '
                 'översta del?', **M(h))


def u_4_182(g):
    har(g, 'En 6,0 m lång stege lutar mot en vägg och bildar vinkeln')
    h = 22 * sin(68)
    nara(h, 20.398, 1e-3)
    return enkel([li(r'Stegen är hypotenusan och höjden ligger mitt emot 68°: \(\sin68^\circ=\frac{h}{22}\)'),
                  LOSUT(r'h=22\sin68^\circ\approx20{,}4')], 'Cirka 20,4 m',
                 'Stegen är hypotenusan, och höjden står lodrätt mitt emot vinkeln.',
                 'Stegen på en brandbil är utdragen 22 m och lutar 68° mot marken. Hur högt når stegen över stegens fot?',
                 kgInstruktion='Avrunda till en decimal.', **M(h))


def u_4_231(g):
    har(g, 'En vajer bildar vinkeln 35° med marken och når 12 m upp på en mast.')
    return enkel([li(r'Höjden 12 m ligger mitt emot 35°, och vajern är hypotenusan: \(\sin35^\circ=\frac{12}{L}\)'),
                  LOSUT(r'L=\frac{12}{\sin35^\circ}\approx20{,}9')], 'Cirka 20,9 m', **M(12 / sin(35)))


def u_4_232(g):
    har(g, 'En stig stiger 18 m i höjd och lutar 12° mot horisontalplanet.')
    return enkel([li(r'Höjden 18 m ligger mitt emot 12°, och stigen är hypotenusan: \(\sin12^\circ=\frac{18}{L}\)'),
                  LOSUT(r'L=\frac{18}{\sin12^\circ}\approx86{,}6\approx87')], 'Cirka 87 m', **M(18 / sin(12), kgInstruktion=None))


def u_4_443(g):
    har(g, 'En 5,0 m lång stege lutar mot en vägg och bildar vinkeln 70° med marken.')
    return enkel([li(r'Stegen är hypotenusan och höjden ligger mitt emot 70°: \(\sin70^\circ=\frac{h}{5{,}0}\)'),
                  LOSUT(r'h=5{,}0\sin70^\circ\approx4{,}7')], 'Cirka 4,7 m',
                 'Stegen är den längsta sidan. Vilken sida ligger mitt emot vinkeln 70°?', **M(5 * sin(70)))


def u_4_446(g):
    har(g, 'En rullstolsramp ska höja sig 0,50 m')
    return enkel([li(r'Höjden 0,50 m ligger mitt emot 4,8°, och rampen är hypotenusan: \(\sin4{,}8^\circ=\frac{0{,}50}{L}\)'),
                  LOSUT(r'L=\frac{0{,}50}{\sin4{,}8^\circ}\approx6{,}0'),
                  li('Tolka kravet', p('En brantare ramp blir kortare. Den kortaste tillåtna rampen har lutningen exakt 4,8°.'))],
                 'Cirka 6,0 m', 'Vilken sida är rampen, och vilken sida ligger mitt emot lutningsvinkeln?', **M(0.5 / sin(4.8)))


def u_4_447(g):
    har(g, 'En drake flyger i en 30 m lång, spänd lina')
    return enkel([li(r'Linan är hypotenusan och höjden ligger mitt emot 55°: \(\sin55^\circ=\frac{h}{30}\)'),
                  LOSUT(r'h=30\sin55^\circ\approx24{,}6')], 'Cirka 24,6 m',
                 'Draken flyger rakt ovanför en punkt på marken. Vilken sida ligger mitt emot 55°?', **M(30 * sin(55)))


def u_4_452(g):
    har(g, 'Ett flygplan stiger med vinkeln 8° mot marken.')
    return enkel([li(r'Banan är hypotenusan och höjdökningen ligger mitt emot 8°: \(\sin8^\circ=\frac{h}{5\,000}\)'),
                  LOSUT(r'h=5\,000\sin8^\circ\approx696')], 'Cirka 696 m',
                 'De 5 000 m mäts längs banan. Är det en katet eller hypotenusan?', **M(5000 * sin(8), kgInstruktion=None))


# ================================================================== cosinus: närliggande katet och hypotenusa
def u_4_17(g):
    har(g, 'I halvcirkeln är den horisontella sträckan 6,2 cm och vinkeln 24°.')
    return enkel([li(r'Radien är hypotenusan och 6,2 cm ligger intill 24°: \(\cos24^\circ=\frac{6{,}2}{r}\)'),
                  LOSUT(r'r=\frac{6{,}2}{\cos24^\circ}\approx6{,}79')], 'Cirka 6,79 cm', **CM(6.2 / cos(24)))


def u_4_180(g):
    har(g, 'Cirkeln har medelpunkten \\(O\\).')
    return enkel([li(r'Radien är hypotenusan och 5,4 cm ligger intill 21°: \(\cos21^\circ=\frac{5{,}4}{r}\)'),
                  LOSUT(r'r=\frac{5{,}4}{\cos21^\circ}\approx5{,}8')], 'Cirka 5,8 cm', **CM(5.4 / cos(21)))


def u_4_33(g):
    har(g, 'En väg lutar 12°.')
    return enkel([li(r'De 40 m ligger intill 12°, och vägen är hypotenusan: \(\cos12^\circ=\frac{40}{L}\)'),
                  LOSUT(r'L=\frac{40}{\cos12^\circ}\approx40{,}9'),
                  li('Rimlighet', p('Vägen är bara lite längre än 40 m, eftersom lutningen är liten.'))], 'Cirka 40,9 m',
                 **M(40 / cos(12)))


def u_4_230(g):
    har(g, 'En ramp lutar 8° mot marken.')
    return enkel([li(r'De 6,0 m längs marken ligger intill 8°, och rampen är hypotenusan: \(\cos8^\circ=\frac{6{,}0}{L}\)'),
                  LOSUT(r'L=\frac{6{,}0}{\cos8^\circ}\approx6{,}1')], 'Cirka 6,1 m', **M(6 / cos(8)))


def u_4_234(g):
    har(g, 'En lina är 18,0 m lång och går från marken till toppen av en stolpe.')
    return enkel([li(r'Linan är hypotenusan och avståndet längs marken ligger intill 52°: \(\cos52^\circ=\frac{x}{18{,}0}\)'),
                  LOSUT(r'x=18{,}0\cos52^\circ\approx11{,}1')], 'Cirka 11,1 m', **M(18 * cos(52)))


def u_4_444(g):
    har(g, 'En 4,0 m lång stege lutar mot en vägg och bildar vinkeln 75° med marken.')
    return enkel([li(r'Stegen är hypotenusan och avståndet till väggen ligger intill 75°: \(\cos75^\circ=\frac{x}{4{,}0}\)'),
                  LOSUT(r'x=4{,}0\cos75^\circ\approx1{,}0')], 'Cirka 1,0 m',
                 'Stegens fot och väggen: ligger avståndet intill vinkeln mot marken eller mitt emot den?', **M(4 * cos(75)))


# ================================================================== tangens: två kateter
def u_4_18(g):
    har(g, 'Från marknivå, 14 m från en flaggstångs fot, är vinkeln upp till toppen 27°.')
    return enkel([li(r'Höjden ligger mitt emot 27° och de 14 m intill: \(\tan27^\circ=\frac{h}{14}\)'),
                  LOSUT(r'h=14\tan27^\circ\approx7{,}1')], 'Cirka 7,1 m', **M(14 * tan(27)))


def u_4_35(g):
    har(g, 'En 8,0 m hög stolpe kastar en skugga.')
    return enkel([li(r'Stolpen ligger mitt emot 38° och skuggan intill: \(\tan38^\circ=\frac{8{,}0}{x}\)'),
                  LOSUT(r'x=\frac{8{,}0}{\tan38^\circ}\approx10{,}2')], 'Cirka 10,2 m', **M(8 / tan(38)))


def u_4_63(g):
    har(g, 'En takkant ligger 5,5 m över plan mark.')
    return enkel([li(r'Höjden 5,5 m ligger mitt emot 34° och avståndet intill: \(\tan34^\circ=\frac{5{,}5}{x}\)'),
                  LOSUT(r'x=\frac{5{,}5}{\tan34^\circ}\approx8{,}2')], 'Cirka 8,2 m', **M(5.5 / tan(34)))


def u_4_169(g):
    har(g, 'Solens höjdvinkel är 11,5°.')
    return enkel([li(r'Stången ligger mitt emot 11,5° och skuggan intill: \(\tan11{,}5^\circ=\frac{h}{24}\)'),
                  LOSUT(r'h=24\tan11{,}5^\circ\approx4{,}9'),
                  li('Rimlighet', p('Solen står lågt, så skuggan är mycket längre än stången.'))], 'Cirka 4,9 m', **M(24 * tan(11.5)))


def u_4_233(g):
    har(g, 'Du mäter från marknivå 25 m från foten av ett torn.')
    return enkel([li(r'Tornet ligger mitt emot 41° och de 25 m intill: \(\tan41^\circ=\frac{h}{25}\)'),
                  LOSUT(r'h=25\tan41^\circ\approx21{,}7')], 'Cirka 21,7 m', **M(25 * tan(41)))


def u_4_445(g):
    har(g, 'En flaggstång kastar en 9,0 m lång skugga')
    h = 9 * tan(40)
    return enkel([li(r'Granen ligger mitt emot 40° och skuggan intill: \(\tan40^\circ=\frac{h}{9{,}0}\)'),
                  LOSUT(r'h=9{,}0\tan40^\circ\approx7{,}6')], 'Cirka 7,6 m',
                 'Granen och skuggan är kateter. Vilken trigonometrisk kvot jämför två kateter?',
                 'En gran kastar en 9,0 m lång skugga när solstrålarna bildar vinkeln 40° med marken. Hur hög är granen?',
                 **M(h))


def u_4_448(g):
    har(g, 'Ett tak har lutningen 27°.')
    return enkel([li(r'Höjdskillnaden ligger mitt emot 27° och de 4,5 m intill: \(\tan27^\circ=\frac{h}{4{,}5}\)'),
                  LOSUT(r'h=4{,}5\tan27^\circ\approx2{,}3')], 'Cirka 2,3 m',
                 'Båda sidorna är kateter: den vågräta sträckan och höjdskillnaden.', **M(4.5 * tan(27)))


def u_4_450(g):
    har(g, 'Du ser en båt från en utsiktsplats 25 m över vattnet.')
    return enkel([li('Vinkeln vid båten är också 12°', p('Siktlinjen lutar lika mycket mot vattenytan som mot det vågräta '
                                                         'planet vid utsiktsplatsen.')),
                  li(r'Höjden 25 m ligger mitt emot 12° och avståndet intill: \(\tan12^\circ=\frac{25}{x}\)'),
                  LOSUT(r'x=\frac{25}{\tan12^\circ}\approx118')], 'Cirka 118 m',
                 'Rita triangeln med båten i ett hörn. Höjden och det vågräta avståndet är kateter.', **M(25 / tan(12), kgInstruktion=None))


def u_4_8_12(g):
    pass


# ================================================================== vinklar
def u_4_34(g):
    har(g, 'En 5,0 m lång stege står mot en vägg. Foten står 1,4 m från väggen.')
    return enkel([li(r'De 1,4 m ligger intill vinkeln och stegen är hypotenusan: \(\cos v=\frac{1{,}4}{5{,}0}=0{,}28\)'),
                  li('Vinkeln med inversen till cosinus', mt(r'v=\cos^{-1}0{,}28\approx73{,}7^\circ'))], 'Cirka 73,7°',
                 **GR(acos(0.28)))


def u_4_166(g):
    har(g, 'Varje steg i en rak trappa är 29 cm djupt och 17 cm högt.')
    return enkel([li('Ett trappsteg är en liten rätvinklig triangel', p('Höjden 17 cm och djupet 29 cm är kateter.')),
                  li(r'Två kateter: \(\tan v=\frac{17}{29}\)', mt(r'v=\tan^{-1}\frac{17}{29}\approx30{,}4^\circ'))],
                 'Cirka 30,4°', **GR(atan(17 / 29)))


def u_4_449(g):
    har(g, 'En väg stiger 60 m på en horisontell sträcka av 800 m.')
    return enkel([li(r'Höjden och den vågräta sträckan är kateter: \(\tan v=\frac{60}{800}=0{,}075\)'),
                  li('Vinkeln med inversen till tangens', mt(r'v=\tan^{-1}0{,}075\approx4{,}3^\circ'))], 'Cirka 4,3°',
                 'Vilka två sidor känner du? Är någon av dem hypotenusan?', **GR(atan(0.075)))


def u_4_451(g):
    har(g, 'En 6,0 m lång planka lutar mot en mur och når 2,4 m upp.')
    return enkel([li(r'Höjden ligger mitt emot vinkeln och plankan är hypotenusan: \(\sin v=\frac{2{,}4}{6{,}0}=0{,}4\)'),
                  li('Vinkeln med inversen till sinus', mt(r'v=\sin^{-1}0{,}4\approx23{,}6^\circ'))], 'Cirka 23,6°',
                 'Plankan är hypotenusan. Ligger höjden mitt emot vinkeln mot marken?', **GR(asin(0.4)))


def u_4_453(g):
    har(g, 'En av de spetsiga vinklarna i en rätvinklig triangel är 38°.')
    return enkel([li('Vinkelsumman i en triangel är 180°', mt(r'38^\circ+90^\circ+v=180^\circ')),
                  li('Lös ut den andra spetsiga vinkeln', mt(r'v=180^\circ-90^\circ-38^\circ=52^\circ'))], '52°',
                 'Vinklarna i en triangel har summan 180°, och en av dem är rät.', **GR(52, kgInstruktion=None))


def u_4_454(g):
    har(g, 'En linbana stiger 350 m i höjd.')
    return enkel([li(r'Höjden ligger mitt emot vinkeln och linan är hypotenusan: \(\sin v=\frac{350}{1\,200}\)'),
                  li('Vinkeln med inversen till sinus', mt(r'v=\sin^{-1}\frac{350}{1\,200}\approx17{,}0^\circ'))],
                 'Cirka 17,0°', 'Linan är den längsta sidan. Vilken kvot använder höjden och hypotenusan?',
                 **GR(asin(350 / 1200)))


def u_4_185(g):
    har(g, 'En cylindrisk tunnel har diametern 20 m.')
    nara(asin(0.4), math.degrees(math.atan(4 / math.sqrt(84))), 1e-9)
    return enkel([li('Vägen ligger 4 m under medelpunkten', mt(r'10-6=4')),
                  li(r'Radien 10 m är hypotenusan och 4 m ligger mitt emot v: \(\sin v=\frac{4}{10}\)',
                     mt(r'v=\sin^{-1}0{,}4\approx23{,}6^\circ'))], 'Cirka 23,6°', **GR(asin(0.4)))


# ================================================================== flera steg
def u_4_70(g):
    har(g, 'En flaggstång står på plan mark.')
    h = 24 * tan(31) + 1.6
    return enkel([li(r'Höjden över instrumentet: \(\tan31^\circ=\frac{h_1}{24}\)', mt(r'h_1=24\tan31^\circ\approx14{,}42')),
                  li('Lägg till instrumentets höjd', mt(r'14{,}42+1{,}6\approx16{,}0'))], 'Cirka 16,0 m', **M(h))


def u_4_31(g):
    har(g, 'En mast står precis vid stranden på andra sidan en kanal.')
    w = 18 * tan(33) / (tan(52) - tan(33))
    h = w * tan(52)
    return enkel([li(r'Höjden med båda vinklarna: \(\tan v=\frac{h}{\text{avståndet}}\)', al(r'h=w\tan52^\circ', r'h=(w+18)\tan33^\circ')),
                  li('Samma höjd: sätt uttrycken lika', al(r'w\tan52^\circ=(w+18)\tan33^\circ', r'w(\tan52^\circ-\tan33^\circ)=18\tan33^\circ')),
                  li('Kanalens bredd', mt(r'w=\frac{18\tan33^\circ}{\tan52^\circ-\tan33^\circ}\approx18{,}5')),
                  li('Mastens höjd', mt(r'h=w\tan52^\circ\approx23{,}7'))], 'Bredden cirka 18,5 m och höjden cirka 23,7 m',
                 rättSvar=[w, h], tolerans=[1e-9, 1e-9])


def u_4_40(g):
    har(g, 'Två punkter på plan mark ligger på samma räta linje fram till ett torn.')
    x = 25 * tan(31) / (tan(47) - tan(31))
    h = x * tan(47)
    nara(h, 34.164, 1e-3)
    return enkel([li(r'Höjden från båda punkterna: \(\tan v=\frac{h}{\text{avståndet}}\)', al(r'h=x\tan47^\circ', r'h=(x+25)\tan31^\circ')),
                  li('Samma höjd: sätt uttrycken lika', mt(r'x=\frac{25\tan31^\circ}{\tan47^\circ-\tan31^\circ}\approx31{,}9')),
                  li('Tornets höjd', mt(r'h=31{,}9\tan47^\circ\approx34{,}2'))], 'Cirka 34,2 m', **M(h))


def u_4_68(g):
    har(g, 'Från punkt A på plan mark är vinkeln upp till ett torns topp 28°.')
    x = 2000 * tan(9) / (tan(14) - tan(9))
    h = x * tan(14)
    nara(h, 868.4, 0.1)
    return enkel([li(r'Höjden från båda punkterna: \(\tan v=\frac{h}{\text{avståndet}}\)', al(r'h=x\tan14^\circ', r'h=(x+2\,000)\tan9^\circ')),
                  li('Samma höjd: sätt uttrycken lika', mt(r'x=\frac{2\,000\tan9^\circ}{\tan14^\circ-\tan9^\circ}\approx3\,483')),
                  li('Bergets höjd', mt(r'h=3\,483\tan14^\circ\approx868'))], 'Cirka 870 m',
                 r'Låt avståndet från den andra punkten till berget vara \(x\). Skriv höjden på två sätt med tangens.',
                 'Från en punkt på en slätt syns toppen av ett berg under höjdvinkeln 9°. Efter 2,0 km rakt mot berget är '
                 'höjdvinkeln 14°. Hur högt är berget över slätten?',
                 **M(h))


def u_4_573(g):
    har(g, 'Från en båt i punkten \\(A\\) syns toppen av en fyr under höjdvinkeln')
    d = 200 * tan(12) / (tan(20) - tan(12))
    h = d * tan(20)
    return enkel([li(r'Höjden från båda punkterna: \(\tan v=\frac{h}{\text{avståndet}}\)', al(r'h=d\tan20^\circ', r'h=(d+200)\tan12^\circ')),
                  li('Samma höjd: sätt uttrycken lika', mt(r'd=\frac{200\tan12^\circ}{\tan20^\circ-\tan12^\circ}\approx280{,}8')),
                  li('Fyrens höjd', mt(r'h=280{,}8\tan20^\circ\approx102'))], 'Cirka 102 m', **M(h, kgInstruktion=None))


def u_4_584(g):
    har(g, 'Från toppen av en 40 m hög klippa ser man två båtar')
    a, b = 40 / tan(30), 40 / tan(20)
    return enkel([li('Sänkningsvinkeln är lika stor som höjdvinkeln vid båten', p('Det vågräta planet vid toppen och vattenytan är parallella.')),
                  li(r'Klippan ligger mitt emot vinkeln vid båten: \(\tan v=\frac{40}{x}\)',
                     al(r'x_1=\frac{40}{\tan30^\circ}\approx69{,}28', r'x_2=\frac{40}{\tan20^\circ}\approx109{,}90')),
                  li('Avståndet mellan båtarna', mt(r'109{,}90-69{,}28\approx40{,}6'))], 'Cirka 40,6 m', **M(b - a))


def u_4_62(g):
    har(g, 'En fiskare håller två spön med spetsarna 1,0 m över vattenytan.')
    x = 12 * sin(24) / (sin(38) - sin(24))
    H = x * sin(38)
    nara(H - 1, 13.383, 1e-3)
    return enkel([li(r'Linans lodräta sträcka: \(L\sin v\)', p('Betena ligger lika djupt, så båda linorna når lika långt ner.'),
                     mt(r'x\sin38^\circ=(x+12)\sin24^\circ')),
                  li('Lös ut den kortare linan', mt(r'x=\frac{12\sin24^\circ}{\sin38^\circ-\sin24^\circ}\approx23{,}4')),
                  li('Lodrätt avstånd från spetsen', mt(r'H=23{,}4\sin38^\circ\approx14{,}4')),
                  li('Spetsarna är 1,0 m över vattnet', mt(r'd=14{,}4-1{,}0\approx13{,}4'))], 'Cirka 13,4 m', **M(H - 1))


def u_4_170(g):
    har(g, 'Två spöspetsar hålls på samma höjd och betena ligger lika djupt.')
    return enkel([li(r'Linans lodräta sträcka: \(\sin v=\frac{\text{lodrät sträcka}}{L}\)', p(r'En lina med längden \(L\) och vinkeln \(v\) '
                                                                                         r'når \(L\sin v\) nedåt.')),
                  li('Betena ligger lika djupt', mt(r'x\sin42^\circ=(x+8)\sin26^\circ'),
                     p('Tangens och cosinus beskriver inte den lodräta sträckan med linans längd.'))],
                 r'\(x\sin42^\circ=(x+8)\sin26^\circ\)')


def u_4_64(g):
    har(g, 'Figuren visar två rätvinkliga trianglar med en gemensam vertikal sida.')
    diff = 65 + 65 * math.sqrt(3) - 65 * math.sqrt(2)
    a = [li(r'Den stora triangeln: \(x\) ligger mitt emot 30°, \(\sin30^\circ=\frac{x}{130}\)', mt(r'x=130\sin30^\circ=65')),
         li('Den lilla triangeln har vinkeln 45°', p(r'Då är den andra spetsiga vinkeln också 45°, och kateterna är lika långa.'),
            mt(r'y=x=65'))]
    b = [li(r'Stora triangelns bas: \(\cos30^\circ=\frac{b}{130}\)', mt(r'b=130\cos30^\circ=65\sqrt3\approx112{,}6')),
         li(r'Lilla triangelns hypotenusa: \(c^2=65^2+65^2\)', mt(r'c=65\sqrt2\approx91{,}9')),
         li('Omkretsarna var för sig', al(r'O_\text{stor}\approx130+65+112{,}6=307{,}6', r'O_\text{liten}\approx65+65+91{,}9=221{,}9')),
         li('Skillnaden mellan omkretsarna', mt(r'307{,}6-221{,}9\approx85{,}7'))]
    return flerdel([('', a, r'\(x=65\) cm och \(y=65\) cm', r'Börja med den stora triangeln. Vilken kvot ger den lodräta sidan?', ''),
                    ('', b, 'Cirka 85,7 cm', 'Bestäm den saknade sidan i varje triangel och lägg ihop sidorna.', '')],
                   rättSvar=[[65, 65], diff], tolerans=[[1e-9, 1e-9], 1e-9])


def u_4_65(g):
    har(g, 'Ett skåp är 232 cm högt och 60 cm djupt. Rumshöjden är 239 cm.')
    v = 90 - asin(3.2 / 232)
    a = [li('Under uppresningen når skåpets diagonal högst', p('Höjden och djupet är kateter.')),
         li(r'Pythagoras sats: \(d^2=232^2+60^2\)', mt(r'd=\sqrt{57\,424}\approx239{,}6')),
         li('Jämför med rumshöjden', p('239,6 cm är mer än 239 cm, så skåpet tar i taket.'))]
    b = [li(r'Väggen lutar från skåpets lodräta bakkant: \(\sin u=\frac{3{,}2}{232}\)', mt(r'u=\sin^{-1}\frac{3{,}2}{232}\approx0{,}79^\circ')),
         li('Vinkeln mellan väggen och golvet', mt(r'90^\circ-0{,}79^\circ\approx89{,}21^\circ'))]
    return flerdel([('', a, 'Nej, diagonalen är cirka 239,6 cm, längre än rumshöjden.', 'Vilken sträcka avgör hur högt skåpet når när det reses?', ''),
                    ('', b, 'Cirka 89,21°', 'Skåpet står lodrätt. Hur mycket lutar väggen från lodlinjen över 232 cm?', '')],
                   rättSvar=['nej', v], tolerans=[None, 1e-9])


def u_4_67(g):
    har(g, 'Ett tak har lutningen 1:2,5.')
    a = [li(r'Höjden och den vågräta sträckan är kateter: \(\tan v=\frac{1}{2{,}5}=0{,}4\)', mt(r'v=\tan^{-1}0{,}4\approx21{,}8^\circ'))]
    b = [li(r'Den nya lutningen: \(\tan v=\frac{1}{1{,}25}=0{,}8\)', mt(r'v=\tan^{-1}0{,}8\approx38{,}7^\circ')),
         li('Jämför', p(r'\(2\cdot21{,}8^\circ=43{,}6^\circ\), men vinkeln blir bara 38,7°. Vinkeln växer inte i takt med kvoten.'))]
    return flerdel([('', a, 'Cirka 21,8°', 'Lutningen 1:2,5 är kvoten mellan två kateter.', ''),
                    ('', b, 'Nej, vinkeln blir cirka 38,7°, inte 43,6°.', 'Beräkna den nya vinkeln och jämför med dubbla den gamla.', '')],
                   rättSvar=[atan(0.4), 'nej'], tolerans=[1e-9, None],
                   svarFormat=['numeriskt', 'kort_text'], svarEnhet=['°', None])


def u_4_167(g):
    har(g, 'Från en punkt på plan mark är vinkeln upp till toppen av ett torn 28°.')
    x = 30 * tan(28) / (tan(41) - tan(28))
    h = x * tan(41)
    a = [li(r'Höjden från båda punkterna: \(\tan v=\frac{h}{\text{avståndet}}\)', al(r'h=x\tan41^\circ', r'h=(x+30)\tan28^\circ')),
         li('Samma höjd: sätt uttrycken lika', mt(r'x=\frac{30\tan28^\circ}{\tan41^\circ-\tan28^\circ}\approx47{,}3'))]
    b = [li(r'Tornet ligger mitt emot 41°: \(\tan41^\circ=\frac{h}{x}\)', mt(r'h=x\tan41^\circ\approx41{,}1'))]
    d = flerdel([('', a, 'Cirka 47,3 m', r'Låt avståndet vara \(x\). Skriv tornets höjd på två sätt med tangens.', ''),
                 ('', b, 'Cirka 41,1 m', 'Använd avståndet från den närmare punkten och vinkeln där.', '')],
                rättSvar=[x, h], tolerans=[1e-9, 1e-9])
    # Det gamla mellanresultatet 47,2 m var felavrundat (47,25).
    tb = g['spelDelar'][1]['t']
    assert tb.count('cirka 47,2 m') == 1
    d['delar'][1]['t'] = tb.replace('cirka 47,2 m', 'cirka 47,3 m')
    return d


def u_4_168(g):
    har(g, 'Ett borrhål ska nå en punkt 140 m under markytan.')
    a = [li(r'Djupet 140 m ligger intill 12° (vinkeln mäts från lodlinjen): \(\cos12^\circ=\frac{140}{L}\)'),
         LOSUT(r'L=\frac{140}{\cos12^\circ}\approx143{,}1')]
    b = [li(r'Förskjutningen ligger mitt emot 12° och djupet intill: \(\tan12^\circ=\frac{x}{140}\)'),
         LOSUT(r'x=140\tan12^\circ\approx29{,}8')]
    return flerdel([('', a, 'Cirka 143,1 m', 'Vinkeln mäts från lodlinjen. Ligger djupet intill vinkeln eller mitt emot den?', ''),
                    ('', b, 'Cirka 29,8 m', 'Förskjutningen och djupet är kateter.', '')],
                   rättSvar=[140 / cos(12), 140 * tan(12)], tolerans=[1e-9, 1e-9])


del u_4_8_12

ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    lika(len(ANDRINGAR), 44)
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
