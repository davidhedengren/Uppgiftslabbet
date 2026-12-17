r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `koordinatgeometri` (Avstånd och mittpunkt i koordinatsystem,
46 uppgifter).

Brister:
- De flesta facit var en enda rad eller löpande text (4.83, 4.85, 4.87, 4.90, 4.465–4.470, 4.572, 4.580). 4.20 hade
  en ”Nyckelidé”, 4.87 hade ”Steg 1” och lösa rader. Nu har alla facit steglistor med rubriker som säger vad som
  händer, och formeln står i rubriken (avståndsformeln, mittpunktsformeln, Pythagoras sats, omvändningen av
  Pythagoras sats, triangelns area).
- Dubbletter och kloner:
  - 4.456 var samma uppgift som 4.39 ((−2, 1) och (4, 9)). 4.455, 4.459 och 4.88 var tre 3-4-5-trianglar till, och
    4.458 gav samma 6-8-10 som 4.39. Nu har 4.455 talen 12-16-20, 4.456 10-24-26, 4.458 18-24-30 och 4.459 7-24-25
    (ett datorspel med koordinater i meter). 4.88 är en robotgräsklippare och 4.457 frågar hur långt från origo.
  - 4.455–4.459 hade samma ledtråd. Nu har varje uppgift en egen.
  - 4.05 och 4.81 var nästan samma vektor PQ. 4.81 frågar nu efter vektorn QP (−6, 4), så att riktningen tränas.
  - 4.84 och 4.188 var samma triangelarea. 4.188 är nu en rabatt i m².
  - 4.82 och 4.810 var samma vågräta avstånd. 4.810 är nu en väg på en karta i km.
  - Mittpunkterna 4.463–4.467 och ändpunkterna 4.468–4.470 var mallserier. 4.466 handlar nu om en bänk mellan två
    träd, 4.467 frågar också var mittpunkten ligger, 4.469 löses med mittpunktsformeln baklänges och 4.470 handlar
    om en diameter i en cirkel.
  - 4.461 och 4.462 har sammanhang (fotbollsplan i meter, orienteringskarta i km).
- Svar som text (”5”, ”52.1”) och avrundade facitvärden (3,61, 6,4) är nu exakta värden. Rotsvaren har
  `tolerans` 1e-9, och vinkeln i 4.87 har formatet `numeriskt` med enheten °.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-koordinatgeometri-2026-12-17.py [--skriv]
"""
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'koordinatgeometri'

AVST = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'
MPF = r'Mittpunktsformeln: \(M=\left(\frac{x_1+x_2}{2},\,\frac{y_1+y_2}{2}\right)\)'


def TAL(v, **o):
    return dict(rättSvar=v, tolerans=0, svarFormat='numeriskt', **o)


def ROT(v, **o):
    return dict(rättSvar=v, tolerans=1e-9, svarFormat='numeriskt', **o)


def byt_p(g, gammal, ny):
    """Byter ett stycke i en text som har en figur, så att figuren står kvar."""
    assert g['t'].count(gammal) == 1, gammal
    return g['t'].replace(gammal, ny)


def figur(html):
    m = re.findall(r'<span class="fig">.*?</span>', html, flags=re.S)
    lika(len(m), 1)
    return m[0]


# ================================================================== vektorer mellan punkter
def u_4_05(g):
    har(g, 'Bestäm vektorn \\(\\overrightarrow{PQ}\\).')
    return enkel([li(r'Vektorn går från P till Q: \(\overrightarrow{PQ}=(x_Q-x_P,\ y_Q-y_P)\)',
                     mt(r'\overrightarrow{PQ}=(5-(-2),\ 1-4)=(7,\ -3)')),
                  li('Kontroll: gå från P', p(r'7 steg åt höger och 3 steg nedåt från \((-2,\ 4)\) ger \((5,\ 1)\), alltså Q.'))],
                 r'\(\overrightarrow{PQ}=(7,\,-3)\)')


def u_4_81(g):
    har(g, 'Bestäm koordinaterna för vektorn \\(\\overrightarrow{PQ}\\).')
    return enkel([li(r'Vektorn börjar i Q och slutar i P: \(\overrightarrow{QP}=(x_P-x_Q,\ y_P-y_Q)\)',
                     mt(r'\overrightarrow{QP}=(-2-4,\ 5-1)=(-6,\ 4)')),
                  li('Jämför med vektorn åt andra hållet',
                     p(r'\(\overrightarrow{PQ}=(6,\ -4)\). Vektorerna är lika långa men pekar åt motsatt håll, så båda tecknen byts.'))],
                 r'\(\overrightarrow{QP}=(-6,\,4)\)',
                 'Vektorn börjar i Q. Vilken punkt är då slutpunkt?',
                 r'Punkterna är \(P=(-2,\ 5)\) och \(Q=(4,\ 1)\). Bestäm vektorn \(\overrightarrow{QP}\), alltså vektorn som går '
                 r'från \(Q\) till \(P\).',
                 rättSvar=[-6, 4])


def u_4_87(g):
    har(g, 'Bestäm vinkeln mellan vektorerna.')
    v = math.degrees(math.atan(5) - math.atan(0.5))
    nara(v, 52.125, 0.001)
    return enkel([li(r'Riktningen för \(\vec u\) mot x-axeln: \(\tan\alpha=\frac{2}{4}\)', mt(r'\alpha=\tan^{-1}0{,}5\approx26{,}57^\circ')),
                  li(r'Riktningen för \(\vec v\) mot x-axeln: \(\tan\beta=\frac{5}{1}\)', mt(r'\beta=\tan^{-1}5\approx78{,}69^\circ')),
                  li('Vinkeln mellan vektorerna är skillnaden mellan riktningarna',
                     mt(r'\beta-\alpha\approx78{,}69^\circ-26{,}57^\circ\approx52{,}1^\circ'))],
                 'Cirka 52,1°', **ROT(v, svarEnhet='°'))


# ================================================================== avstånd längs rutnätet
def u_4_82(g):
    har(g, 'Bestäm avståndet mellan \\(A=(-2,1)\\) och \\(B=(4,1)\\).')
    d = enkel([li('Samma y-koordinat: sträckan är vågrät',
                  p('Avståndet är skillnaden mellan x-koordinaterna, den största minus den minsta.'), mt(r'4-(-2)=4+2=6'))],
                 'Avståndet är 6 längdenheter.', **TAL(6))
    d['t'] = byt_p(g, r'<p>Bestäm avståndet mellan \(A=(-2,1)\) och \(B=(4,1)\).</p>',
                   p(r'Punkterna \(A=(-2,1)\) och \(B=(4,1)\) ligger på samma vågräta linje. Hur långt är det mellan dem?'))
    return d


def u_4_86(g):
    har(g, 'Bestäm avståndet mellan \\(A=(3,-2)\\) och \\(B=(3,5)\\).')
    return enkel([li('Samma x-koordinat: sträckan är lodrät',
                     p('Avståndet är skillnaden mellan y-koordinaterna. Räkna stegen från −2 upp till 5.'), mt(r'5-(-2)=7'))],
                 'Avståndet är 7 längdenheter.', **TAL(7))


def u_4_810(g):
    har(g, 'Bestäm avståndet mellan \\(A=(-3,\\ 2)\\) och \\(B=(6,\\ 2)\\).')
    return enkel([li('Orterna har samma y-koordinat, så vägen är vågrät',
                     p('Vägens längd är skillnaden mellan x-koordinaterna.'), mt(r'6-(-3)=6+3=9'))],
                 'Vägen är 9 km lång.',
                 'Båda orterna har y-koordinaten 2. Vad betyder det för vägen?',
                 r'På en karta med enheten kilometer ligger Åby i \((-3,\ 2)\) och Berga i \((6,\ 2)\). En rak väg går mellan '
                 r'orterna. Hur lång är vägen?',
                 **TAL(9, svarEnhet='km'))


def u_4_157(g):
    har(g, 'ligger 6 längdenheter till höger om')
    return enkel([li('B ligger på samma vågräta linje som A',
                     p('Att gå 6 längdenheter åt höger ökar x-koordinaten med 6. y-koordinaten är 1 hela tiden.'),
                     mt(r'x=2+6=8'))],
                 r'\(x=8\)', miniräknare=False, **TAL(8))


def u_4_84(g):
    har(g, 'bildar en rätvinklig triangel. Bestäm arean.')
    return enkel([li('AB är vågrät och BC lodrät, så de är kateter', al(r'AB=5-1=4', r'BC=7-2=5')),
                  li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\) med kateterna som bas och höjd', mt(r'A=\frac{4\cdot5}{2}=10'))],
                 '10 areaenheter', **TAL(10))


def u_4_188(g):
    gammal = (r'<p>Punkterna \(A=(-1,2)\), \(B=(5,2)\) och \(C=(5,6)\) bildar en rätvinklig triangel. Bestäm arean.</p>')
    t = byt_p(g, gammal, p(r'En rabatt har formen av en rätvinklig triangel. På en ritning med enheten meter har hörnen '
                           r'koordinaterna \(A=(-1,2)\), \(B=(5,2)\) och \(C=(5,6)\). Hur stor area har rabatten?'))
    d = enkel([li('AB är vågrät och BC lodrät, så de är kateter', al(r'AB=5-(-1)=6', r'BC=6-2=4')),
               li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{6\cdot4}{2}=12'))],
              'Rabatten är 12 m².', 'Vilka två sidor går längs rutnätet? Hur långa är de i meter?',
              **TAL(12, svarEnhet='m²'))
    d['t'] = t
    return d


def u_4_813(g):
    har(g, 'Bestäm rektangelns area.')
    return enkel([li('Sidorna går längs rutnätet', al(r'\text{bredd}=4-(-3)=7', r'\text{höjd}=3-(-1)=4')),
                  li(r'Rektangelns area: \(A=b\cdot h\)', mt(r'A=7\cdot4=28'))],
                 '28 areaenheter', 'Läs av bredden i x-led och höjden i y-led. Tänk på de negativa koordinaterna.', **TAL(28))


# ================================================================== avståndsformeln och Pythagoras sats
def u_4_20(g):
    har(g, 'Hur långt är det från origo till \\(P\\)?')
    return enkel([li('Avståndet till origo är hypotenusan i en rätvinklig triangel',
                     p('Från origo går man 4 steg åt vänster och 3 steg nedåt. Kateterna är 4 och 3, eftersom en längd '
                       'aldrig är negativ.'), figur(g['s'])),
                  li(r'Pythagoras sats: \(d^2=4^2+3^2\)', mt(r'd=\sqrt{16+9}=\sqrt{25}=5'))],
                 'Punkten ligger 5 längdenheter från origo.',
                 'Rita en rätvinklig triangel från origo till P. Hur långa är kateterna?', **TAL(5))


def u_4_88(g):
    har(g, 'Bestäm avståndet mellan \\((0,0)\\) och \\((3,4)\\).')
    return enkel([li(r'Sträckan är hypotenusan med kateterna 3 m och 4 m: \(d=\sqrt{x^2+y^2}\)',
                     al(r'd=\sqrt{3^2+4^2}', r'=\sqrt{9+16}=\sqrt{25}=5'))],
                 'Den kör 5 m.',
                 'Gräsklipparen kommer fram 3 m åt höger och 4 m uppåt. Vilken sträcka är hypotenusan?',
                 r'En robotgräsklippare kör rakt från laddstationen i origo till punkten \((3,\ 4)\). Enheten i '
                 r'koordinatsystemet är meter. Hur långt kör den?',
                 miniräknare=False, **TAL(5, svarEnhet='m'))


def u_4_89(g):
    har(g, 'Bestäm avståndet mellan \\(A=(1,1)\\) och \\(B=(5,4)\\).')
    return enkel([li('Rita en rätvinklig triangel med AB som hypotenusa', al(r'\Delta x=5-1=4', r'\Delta y=4-1=3')),
                  li(r'Pythagoras sats: \(d^2=(\Delta x)^2+(\Delta y)^2\)', mt(r'd=\sqrt{16+9}=\sqrt{25}=5'))],
                 '5 längdenheter', 'Räkna rutorna: hur långt till höger om A och hur högt över A ligger B?', **TAL(5))


def u_4_39(g):
    har(g, 'Bestäm avståndet mellan \\((-2,1)\\) och \\((4,9)\\).')
    return enkel([li(AVST, mt(r'd=\sqrt{(4-(-2))^2+(9-1)^2}')),
                  li('Skillnaderna 6 och 8 är kateter', mt(r'd=\sqrt{36+64}=\sqrt{100}=10'))],
                 '10 längdenheter', **TAL(10))


def u_4_193(g):
    har(g, 'Bestäm omkretsen av triangeln')
    return enkel([li('Två sidor går längs rutnätet', al(r'AB=6-0=6', r'BC=8-0=8')),
                  li(r'Den tredje sidan med Pythagoras sats: \(AC^2=AB^2+BC^2\)', mt(r'AC=\sqrt{6^2+8^2}=\sqrt{100}=10')),
                  li('Omkretsen är summan av sidorna', mt(r'6+8+10=24'))],
                 '24 längdenheter', **TAL(24))


def u_4_455(g):
    har(g, 'Bestäm avståndet mellan punkterna (1, 2) och (4, 6).')
    nara(math.hypot(12, 16), 20, 1e-12)
    return enkel([li('Koordinaternas förändring ger kateterna', al(r'\Delta x=14-2=12', r'\Delta y=15-(-1)=16')),
                  li(r'Avståndet är hypotenusan: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)',
                     al(r'd=\sqrt{12^2+16^2}', r'=\sqrt{144+256}=\sqrt{400}=20'))],
                 '20 längdenheter',
                 'Hur mycket ändras x och hur mycket ändras y mellan punkterna? Ändringarna är kateter.',
                 r'Bestäm avståndet mellan punkterna \((2,\ -1)\) och \((14,\ 15)\).', **TAL(20))


def u_4_456(g):
    har(g, 'Bestäm avståndet mellan punkterna (−2, 1) och (4, 9).')
    nara(math.hypot(10, 24), 26, 1e-12)
    return enkel([li('Skillnaderna i x-led och y-led', al(r'\Delta x=6-(-4)=10', r'\Delta y=21-(-3)=24')),
                  li(r'Avståndsformeln: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)',
                     al(r'd=\sqrt{10^2+24^2}', r'=\sqrt{100+576}=\sqrt{676}=26'))],
                 '26 längdenheter',
                 'Räkna först ut skillnaden i x-led och i y-led. Minus ett negativt tal blir plus.',
                 r'Beräkna avståndet från punkten \((-4,\ -3)\) till punkten \((6,\ 21)\).', miniräknare=True, **TAL(26))


def u_4_457(g):
    har(g, 'Bestäm avståndet mellan punkterna (0, 0) och (5, −12).')
    return enkel([li('Från origo är koordinaterna själva kateterna',
                     p('Punkten ligger 5 steg åt höger och 12 steg nedåt. Kateterna är 5 och 12, eftersom en längd inte är negativ.')),
                  li(r'Pythagoras sats: \(d=\sqrt{x^2+y^2}\)', al(r'd=\sqrt{5^2+(-12)^2}', r'=\sqrt{25+144}=\sqrt{169}=13'))],
                 'Punkten ligger 13 längdenheter från origo.',
                 r'Rita en triangel från origo. Vad blir \((-12)^2\)?',
                 r'Hur långt från origo ligger punkten \((5,\ -12)\)?', **TAL(13))


def u_4_458(g):
    har(g, 'Bestäm avståndet mellan punkterna (3, −1) och (−3, 7).')
    nara(math.hypot(18, 24), 30, 1e-12)
    return enkel([li('Skillnaderna i x-led och y-led', al(r'\Delta x=-15-3=-18', r'\Delta y=23-(-1)=24')),
                  li(r'Avståndsformeln: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)',
                     p(r'Kvadraten tar bort minustecknet: \((-18)^2=324\).'), al(r'd=\sqrt{324+576}', r'=\sqrt{900}=30'))],
                 '30 längdenheter',
                 'Det gör inget om en skillnad blir negativ. Vad händer med tecknet när du kvadrerar?',
                 r'En sträcka går från \((3,\ -1)\) till \((-15,\ 23)\). Hur lång är sträckan?', miniräknare=True, **TAL(30))


def u_4_459(g):
    har(g, 'Bestäm avståndet mellan punkterna (−1, −4) och (2, 0).')
    nara(math.hypot(7, 24), 25, 1e-12)
    return enkel([li('Förflyttningen i x-led och y-led', al(r'\Delta x=4-(-3)=7', r'\Delta y=20-(-4)=24')),
                  li(r'Fågelvägen är hypotenusan: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)',
                     al(r'd=\sqrt{7^2+24^2}', r'=\sqrt{49+576}=\sqrt{625}=25'))],
                 'Det är 25 m fågelvägen.',
                 'Fågelvägen är den raka sträckan. Hur långt är det i x-led och i y-led?',
                 r'I ett datorspel med koordinater i meter står en spelare i \((-3,\ -4)\) och en skattkista i \((4,\ 20)\). '
                 r'Hur långt är det fågelvägen från spelaren till kistan?', **TAL(25, svarEnhet='m'))


def u_4_460(g):
    har(g, 'Hur långt är det mellan punkterna (1, 1) och (3, 4)?')
    return enkel([li(AVST, al(r'd=\sqrt{(3-1)^2+(4-1)^2}', r'=\sqrt{4+9}=\sqrt{13}')),
                  li(r'\(\sqrt{13}\) är inget heltal, så svaret blir ett närmevärde', mt(r'\sqrt{13}\approx3{,}61'))],
                 'Cirka 3,61 längdenheter',
                 'Räkna ut skillnaderna i x och y. Svaret blir en kvadratrot som inte går jämnt ut.',
                 r'Hur långt är det mellan punkterna \((1,\ 1)\) och \((3,\ 4)\)?', **ROT(math.sqrt(13)))


def u_4_461(g):
    har(g, 'Beräkna avståndet mellan punkterna (−2, 5) och (4, 2).')
    return enkel([li('Skillnaderna i x-led och y-led', al(r'\Delta x=4-(-2)=6', r'\Delta y=2-5=-3')),
                  li(r'Avståndsformeln: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)',
                     al(r'd=\sqrt{6^2+(-3)^2}', r'=\sqrt{45}\approx6{,}71'))],
                 'Cirka 6,71 m',
                 'Avståndet mellan spelarna är hypotenusan i en rätvinklig triangel. Hur långa är kateterna?',
                 r'På en fotbollsplan står två spelare i punkterna \((-2,\ 5)\) och \((4,\ 2)\). Enheten i koordinatsystemet är '
                 r'meter. Hur långt är det mellan spelarna?', **ROT(math.sqrt(45), svarEnhet='m'))


def u_4_462(g):
    har(g, 'Hur långt är det från (0, −3) till (6, 1)?')
    return enkel([li('Skillnaderna i x-led och y-led', al(r'\Delta x=6-0=6', r'\Delta y=1-(-3)=4')),
                  li(r'Fågelvägen med avståndsformeln: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)',
                     al(r'd=\sqrt{36+16}', r'=\sqrt{52}\approx7{,}21'))],
                 'Cirka 7,21 km',
                 'Rita en rätvinklig triangel mellan kontrollerna. Kateterna går i x-led och y-led.',
                 r'På en orienteringskarta ligger en kontroll i \((0,\ -3)\) och nästa kontroll i \((6,\ 1)\). Enheten i '
                 r'koordinatsystemet är kilometer. Hur långt är det fågelvägen mellan kontrollerna?',
                 **ROT(math.sqrt(52), svarEnhet='km'))


def u_4_816(g):
    har(g, 'Bestäm avståndet mellan \\((-2,\\ -3)\\) och \\((3,\\ 1)\\).')
    return enkel([li('Skillnaderna i x-led och y-led', al(r'\Delta x=3-(-2)=5', r'\Delta y=1-(-3)=4')),
                  li(r'Avståndsformeln: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)', al(r'd=\sqrt{25+16}', r'=\sqrt{41}\approx6{,}40'))],
                 'Cirka 6,40 längdenheter',
                 'Räkna ut skillnaderna i x och y. Avståndet är roten ur summan av deras kvadrater.',
                 **ROT(math.sqrt(41)))


def u_4_811(g):
    har(g, 'Hur långt är det fågelvägen från skolan till simhallen?')
    return enkel([li('Förflyttningen i x-led och y-led', al(r'\Delta x=9-1=8', r'\Delta y=17-2=15')),
                  li(r'Fågelvägen är hypotenusan: \(d=\sqrt{(\Delta x)^2+(\Delta y)^2}\)',
                     al(r'd=\sqrt{8^2+15^2}', r'=\sqrt{64+225}=\sqrt{289}=17'))],
                 'Det är 17 km fågelvägen.',
                 'Fågelvägen är den raka sträckan. Hur långt är det i x-led och i y-led?', **TAL(17, svarEnhet='km'))


def u_4_817(g):
    har(g, 'Bestäm cirkelns radie.')
    return enkel([li('Radien är avståndet från medelpunkten till en punkt på cirkeln',
                     p(r'Medelpunkten är origo, så koordinaterna \(-9\) och \(-12\) ger kateterna 9 och 12.')),
                  li(r'Pythagoras sats: \(r=\sqrt{x^2+y^2}\)', al(r'r=\sqrt{(-9)^2+(-12)^2}', r'=\sqrt{81+144}=\sqrt{225}=15'))],
                 'Radien är 15 längdenheter.', **TAL(15))


# ================================================================== okända koordinater och trianglars form
def u_4_19(g):
    har(g, 'ska ligga lika långt från \\(A=(-2,5)\\) som från \\(B=(6,1)\\)')
    nara((0.5 + 2) ** 2 + 25, (0.5 - 6) ** 2 + 1, 1e-12)
    return enkel([li(r'Avståndsformeln i kvadrat: \(d^2=(x_2-x_1)^2+(y_2-y_1)^2\)',
                     p(r'P ska ligga lika långt från A och B, så \(PA^2=PB^2\). Med kvadraterna slipper du rötterna.'),
                     mt(r'(x+2)^2+5^2=(x-6)^2+1^2')),
                  li(r'Kvadrera parenteserna: \(x^2\) finns i båda leden och tar ut varandra',
                     al(r'x^2+4x+29=x^2-12x+37', r'4x+29=-12x+37')),
                  li('Samla x-termerna i vänsterledet', al(r'16x=8', r'x=0{,}5')),
                  li('Kontroll: lika långt till A och B', al(r'PA^2=2{,}5^2+5^2=31{,}25', r'PB^2=5{,}5^2+1^2=31{,}25'))],
                 r'\(x=0{,}5\)')


def u_4_21(g):
    har(g, 'ska ligga 5 längdenheter från både A och B')
    return enkel([li('C ligger på linjen x = 4, mitt emellan A och B',
                     p(r'Varje punkt på linjen \(x=4\) ligger lika långt från A och B. Det räcker därför att kräva \(CA=5\).')),
                  li(r'Avståndsformeln: \(CA^2=(4-0)^2+(y-0)^2=5^2\)', al(r'16+y^2=25', r'y^2=9')),
                  li('Två tal har kvadraten 9', mt(r'y=3\quad\text{eller}\quad y=-3'))],
                 r'\(y=3\) eller \(y=-3\)')


def u_4_814(g):
    har(g, 'En punkt på den positiva y-axeln ligger på avståndet 5 från punkten')
    return enkel([li(r'Punkten på y-axeln har x-koordinaten 0: \((0,\ y)\)', p(r'Avståndet till \((3,\ 0)\) ska vara 5.')),
                  li(r'Avståndsformeln i kvadrat: \(d^2=(x_2-x_1)^2+(y_2-y_1)^2\)',
                     al(r'(0-3)^2+(y-0)^2=5^2', r'9+y^2=25', r'y^2=16')),
                  li('Positiva y-axeln: välj den positiva lösningen', mt(r'y=4'))],
                 r'\(y=4\)', **TAL(4))


def u_4_85(g):
    har(g, 'Vilket påstående om triangeln stämmer?')
    lika(g.get('visaAlternativ'), True)
    return enkel([li(r'Sidorna i kvadrat: \(d^2=(x_2-x_1)^2+(y_2-y_1)^2\)',
                     al(r'AB^2=4^2+4^2=32', r'BC^2=4^2+(-4)^2=32', r'AC^2=8^2+0^2=64')),
                  li(r'Omvändningen av Pythagoras sats: \(AB^2+BC^2=AC^2\)',
                     p(r'\(32+32=64\). Då är vinkeln mitt emot den längsta sidan AC rät, alltså vinkeln vid B.'))],
                 r'Triangeln är rätvinklig vid B eftersom \(AB^2+BC^2=AC^2\).')


def u_4_815(g):
    har(g, 'Vilket påstående om triangeln stämmer?')
    lika(g.get('visaAlternativ'), True)
    return enkel([li(AVST, al(r'AB=6-0=6', r'AC=\sqrt{3^2+4^2}=5', r'BC=\sqrt{(-3)^2+4^2}=5')),
                  li('Jämför sidorna',
                     p(r'\(AC=BC=5\) men \(AB=6\). Två sidor är lika långa, så triangeln är likbent. Den är inte '
                       r'rätvinklig, eftersom \(5^2+5^2=50\ne6^2\).'))],
                 'Triangeln är likbent.', 'Räkna ut alla tre sidornas längder och jämför dem.')


def u_4_572(g):
    har(g, 'Visa att triangeln är både likbent och rätvinklig, och beräkna dess area.')
    return enkel([li(r'Sidorna i kvadrat: \(d^2=(x_2-x_1)^2+(y_2-y_1)^2\)',
                     al(r'AB^2=(5-1)^2+(3-1)^2=20', r'BC^2=(3-5)^2+(7-3)^2=20', r'AC^2=(3-1)^2+(7-1)^2=40')),
                  li(r'\(AB^2=BC^2\): två sidor är lika långa', p('Triangeln är likbent med AB = BC.')),
                  li(r'Omvändningen av Pythagoras sats: \(AB^2+BC^2=AC^2\)', mt(r'20+20=40'),
                     p('Vinkeln vid B, mitt emot den längsta sidan, är rät.')),
                  li(r'Kateterna är bas och höjd: \(A=\frac{AB\cdot BC}{2}\)',
                     mt(r'A=\frac{\sqrt{20}\cdot\sqrt{20}}{2}=\frac{20}{2}=10'))],
                 'Triangeln är likbent och rätvinklig vid B. Arean är 10 areaenheter.')


# ================================================================== parallellogram
def u_4_83(g):
    har(g, 'Vilka koordinater har hörnet \\(C=(x,y)\\)?')
    return enkel([li(r'Motstående sidor är lika långa och parallella: \(\overrightarrow{BC}=\overrightarrow{AD}\)',
                     p('Steget från B till C är samma som steget från A till D.')),
                  li(r'Steget från A till D: \(\overrightarrow{AD}=(x_D-x_A,\ y_D-y_A)\)',
                     al(r'\overrightarrow{AD}=(-1-1,\ 4-(-2))', r'=(-2,\ 6)')),
                  li('Ta samma steg från B', mt(r'C=(7-2,\ 1+6)=(5,\ 7)')),
                  li('Kontroll: diagonalerna har samma mittpunkt',
                     al(r'M_{AC}=\left(\frac{1+5}{2},\,\frac{-2+7}{2}\right)', r'=(3;\ 2{,}5)',
                        r'M_{BD}=\left(\frac{7-1}{2},\,\frac{1+4}{2}\right)', r'=(3;\ 2{,}5)'))],
                 r'\(C=(5,\,7)\)')


def u_4_580(g):
    har(g, 'Använd diagonalernas mittpunkt för att bestämma koordinaterna för \\(D\\).')
    return enkel([li('Diagonalerna i en parallellogram halverar varandra', p('Diagonalerna AC och BD har alltså samma mittpunkt.')),
                  li(r'Mittpunkten på AC: \(M=\left(\frac{x_A+x_C}{2},\,\frac{y_A+y_C}{2}\right)\)',
                     mt(r'M=\left(\frac{1+7}{2},\,\frac{1+5}{2}\right)=(4,\,3)')),
                  li(r'Samma mittpunkt för BD, med \(D=(x,\ y)\)',
                     al(r'\frac{6+x}{2}=4\ \Rightarrow\ x=2', r'\frac{0+y}{2}=3\ \Rightarrow\ y=6')),
                  li(r'Kontroll: \(\overrightarrow{AB}=\overrightarrow{DC}\)',
                     al(r'\overrightarrow{AB}=(6-1,\ 0-1)=(5,\ -1)', r'\overrightarrow{DC}=(7-2,\ 5-6)=(5,\ -1)'))],
                 r'\(D=(2,\,6)\)')


# ================================================================== mittpunkter
def u_4_90(g):
    har(g, 'Vilka koordinater har mittpunkten på sträckan mellan')
    return enkel([li(MPF, mt(r'M=\left(\frac{1+5}{2},\,\frac{2+8}{2}\right)=(3,\,5)')),
                  li('Kontroll: lika stora steg', p(r'Från A till M är steget \((2,\ 3)\), och från M till B är det också \((2,\ 3)\).'))],
                 r'\((3,\,5)\)')


def u_4_463(g):
    har(g, 'Bestäm mittpunkten på sträckan mellan (2, 4) och (8, 10).')
    return enkel([li(MPF, mt(r'M=\left(\frac{2+8}{2},\,\frac{4+10}{2}\right)=(5,\,7)'))],
                 r'\((5,\,7)\)', 'Mittpunkten ligger halvvägs i x-led och halvvägs i y-led.',
                 r'Vilken punkt ligger mitt emellan \((2,\ 4)\) och \((8,\ 10)\)?')


def u_4_464(g):
    har(g, 'Bestäm mittpunkten på sträckan mellan (−3, 1) och (5, 7).')
    return enkel([li('x-koordinaten: medelvärdet av −3 och 5', mt(r'\frac{-3+5}{2}=\frac{2}{2}=1')),
                  li('y-koordinaten: medelvärdet av 1 och 7', mt(r'\frac{1+7}{2}=\frac{8}{2}=4'))],
                 r'\(M=(1,\,4)\)', 'Ta medelvärdet av x-koordinaterna. Gör sedan samma sak med y-koordinaterna.',
                 r'Sträckan \(AB\) har ändpunkterna \(A=(-3,\ 1)\) och \(B=(5,\ 7)\). Bestäm mittpunkten \(M\).')


def u_4_465(g):
    har(g, 'Bestäm mittpunkten på sträckan mellan (−6, −2) och (0, 4).')
    return enkel([li(MPF, al(r'M=\left(\frac{-6+0}{2},\,\frac{-2+4}{2}\right)', r'=(-3,\,1)')),
                  li('Kontroll: lika långa steg',
                     p(r'Från \((-6,\ -2)\) till M är steget \((3,\ 3)\), och från M till \((0,\ 4)\) är det också \((3,\ 3)\).'))],
                 r'\((-3,\,1)\)', 'Var noga med tecknen när du lägger ihop koordinaterna.',
                 r'Sträckan \(PQ\) går från \(P=(-6,\ -2)\) till \(Q=(0,\ 4)\). Vilka koordinater har sträckans mittpunkt?')


def u_4_466(g):
    har(g, 'Bestäm mittpunkten på sträckan mellan (3, 4) och (9, −2).')
    return enkel([li('Bänken står i mittpunkten på sträckan mellan träden',
                     p('Mitt emellan betyder halvvägs i x-led och halvvägs i y-led.')),
                  li(MPF, mt(r'M=\left(\frac{3+9}{2},\,\frac{4+(-2)}{2}\right)=(6,\,1)'))],
                 r'Bänken står i \((6,\,1)\).', 'Bänken ska stå i mittpunkten på sträckan mellan träden.',
                 r'På en ritning med enheten meter står två träd i punkterna \((3,\ 4)\) och \((9,\ -2)\). En bänk ska stå mitt '
                 r'emellan träden. Vilka koordinater får bänken?')


def u_4_467(g):
    har(g, 'Bestäm mittpunkten på sträckan mellan (−7, 8) och (−1, −8).')
    return enkel([li(MPF, al(r'M=\left(\frac{-7+(-1)}{2},\,\frac{8+(-8)}{2}\right)', r'=(-4,\,0)')),
                  li('y-koordinaten är 0, så mittpunkten ligger på x-axeln',
                     p('Ändpunkterna ligger lika långt ovanför och nedanför x-axeln, 8 steg var.'))],
                 r'\((-4,\,0)\), en punkt på x-axeln',
                 'Lägg ihop x-koordinaterna och dela med 2. Gör sedan samma sak med y-koordinaterna.',
                 r'Bestäm mittpunkten på sträckan mellan \((-7,\ 8)\) och \((-1,\ -8)\). Var i koordinatsystemet ligger '
                 r'mittpunkten?')


def u_4_812(g):
    har(g, 'vill mötas mitt emellan')
    return enkel([li('De möts i mittpunkten', p('Mitt emellan betyder halvvägs i båda riktningarna.')),
                  li(MPF, mt(r'M=\left(\frac{-4+8}{2},\,\frac{6+2}{2}\right)=(2,\,4)'))],
                 r'De ska mötas i \((2,\,4)\).')


def u_4_818(g):
    har(g, 'Bestäm mittpunkten på sträckan mellan \\((0,\\ 6)\\) och \\((10,\\ 0)\\).')
    return enkel([li('Ändpunkterna ligger på axlarna', p(r'\((0,\ 6)\) ligger på y-axeln och \((10,\ 0)\) på x-axeln.')),
                  li(MPF, mt(r'M=\left(\frac{0+10}{2},\,\frac{6+0}{2}\right)=(5,\,3)'))],
                 r'\((5,\,3)\)', 'Mittpunktens x-koordinat ligger halvvägs mellan 0 och 10. Hur är det med y?')


# ================================================================== ändpunkt när mittpunkten är känd
def u_4_468(g):
    har(g, 'Punkten (2, 3) är mittpunkt på sträckan AB. Punkten A är (5, 8).')
    return enkel([li('Steget från A till mittpunkten', mt(r'(2-5,\ 3-8)=(-3,\ -5)')),
                  li('B ligger lika långt bort på andra sidan: ta samma steg igen', mt(r'B=(2-3,\ 3-5)=(-1,\ -2)')),
                  li('Kontroll med mittpunktsformeln', mt(r'\left(\frac{5+(-1)}{2},\,\frac{8+(-2)}{2}\right)=(2,\,3)'))],
                 r'\(B=(-1,\,-2)\)', t=r'Punkten \((2,\ 3)\) är mittpunkt på sträckan \(AB\), och \(A=(5,\ 8)\). Bestäm koordinaterna för \(B\).')


def u_4_469(g):
    har(g, 'Punkten (−4, 0) är mittpunkt på sträckan AB. Punkten A är (0, 6).')
    return enkel([li(r'Mittpunktsformeln baklänges, med \(B=(x,\ y)\): \(\frac{x_A+x}{2}=x_M\)',
                     al(r'\frac{0+x}{2}=-4\ \Rightarrow\ x=-8', r'\frac{6+y}{2}=0\ \Rightarrow\ y=-6'))],
                 r'\(B=(-8,\,-6)\)', r'Kalla B för \((x,\ y)\) och ställ upp mittpunktsformeln för varje koordinat.',
                 r'Punkten \(M=(-4,\ 0)\) är mittpunkt på sträckan \(AB\), och \(A=(0,\ 6)\). Bestäm koordinaterna för \(B\).')


def u_4_470(g):
    har(g, 'Punkten (1, −1) är mittpunkt på sträckan AB. Punkten A är (7, −9).')
    nara(math.hypot(6, 8), 10, 1e-12)
    return enkel([li('Medelpunkten är mittpunkten på diameterns sträcka',
                     p('Diameterns andra ände ligger lika långt från medelpunkten, men åt motsatt håll.')),
                  li('Steget från diameterns början till medelpunkten', mt(r'(1-7,\ -1-(-9))=(-6,\ 8)')),
                  li('Ta samma steg från medelpunkten', mt(r'(1-6,\ -1+8)=(-5,\ 7)')),
                  li('Kontroll: radien', p(r'Steget \((-6,\ 8)\) har längden \(\sqrt{36+64}=10\). Radien är 10 åt båda hållen.'))],
                 r'Diametern slutar i \((-5,\,7)\).', 'Var på en diameter ligger cirkelns medelpunkt?',
                 r'En cirkel har medelpunkten \((1,\ -1)\). En diameter börjar i punkten \((7,\ -9)\). I vilken punkt slutar '
                 r'diametern?')


def u_4_819(g):
    har(g, 'Mittpunkten på sträckan \\(AB\\) är \\(M=(3,\\ -2)\\)')
    return enkel([li('Steget från A till M', mt(r'(3-(-1),\ -2-5)=(4,\ -7)')),
                  li('M ligger mitt emellan, så samma steg tas från M till B', mt(r'B=(3+4,\ -2-7)=(7,\ -9)'))],
                 r'\(B=(7,\,-9)\)')


ANDRINGAR = andringar(globals())
lika(len(ANDRINGAR), 46)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
