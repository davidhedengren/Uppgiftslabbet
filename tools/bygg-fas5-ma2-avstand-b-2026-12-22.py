r"""Kvalitetslyft fas 5, Ma2c: avstandsformeln_mittpunktsformeln, andra delen 3.492–3.2040 (16 uppgifter, 2026-12-22).

Facit:
- Formeln står utskriven i en rubrik, varje sida eller koordinat räknas i ett eget steg, och varje räkning står på
  en egen rad.
- Rader med ⇔, \quad och aligned (3.492, 3.493, 3.2036) är uppdelade.
- 3.493 har pq-formeln i egna steg.
- 3.518 svarar i längdenheter i stället för ”l.e.”.

Fel som rättats:
- 3.2036 hade alternativkommentarer kopierade från 3.508. Det rätta alternativet ”Rätvinklig” hade kommentaren
  ”Ingen kombination uppfyller Pythagoras sats”, och de andra talade om sidorna √40 och √32.
- Alternativet ”Alla sidor är olika långa” var också sant. Det har ersatts med ”Trubbvinklig”, så att bara ett
  alternativ är rätt.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-avstand-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'avstandsformeln_mittpunktsformeln'
AV = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'
MP = r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)'


def forfl(fran, till, dx, dy):
    return li(rf'Förflyttningen från \({fran}\) till \({till}\)', mt(rf'\Delta x={dx}'), mt(rf'\Delta y={dy}'))


def u_3_492(g):
    return enkel([li(r'Kalla punkten \(P=(0,p)\)'),
                  li('Avståndsformeln i kvadrat för de tre sidorna', mt(r'PA^2=(0+2)^2+p^2=4+p^2'),
                     mt(r'PB^2=(0-4)^2+p^2=16+p^2'), mt(r'AB^2=6^2=36')),
                  li(r'Rät vinkel vid \(P\): \(PA^2+PB^2=AB^2\)',
                     p(r'Hypotenusan \(AB\) ligger mitt emot den räta vinkeln.'), mt(r'(4+p^2)+(16+p^2)=36'),
                     mt(r'2p^2+20=36'), mt(r'2p^2=16'), mt(r'p^2=8')),
                  li(r'Två lösningar: \(p=\pm\sqrt8=\pm2\sqrt2\)')],
                 r'\(y=2\sqrt2\) eller \(y=-2\sqrt2\)')


def u_3_493(g):
    return enkel([li(r'Avståndsformeln i kvadrat: \(PQ^2=(t-3)^2+(2t-1)^2\)', mt(r'(t-3)^2+(2t-1)^2=5^2')),
                  li('Utveckla kvadraterna och samla termerna', mt(r't^2-6t+9+4t^2-4t+1=25'), mt(r'5t^2-10t-15=0')),
                  li(r'Dela med \(5\) för att få normalform', mt(r't^2-2t-3=0')),
                  li(r'Pq-formeln: \(t=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
                     p(r'Ekvationen har formen \(t^2+pt+q=0\). Här är \(p=-2\) och \(q=-3\).')),
                  li(r'Sätt in p och q: \(-\frac p2=1\)', mt(r't=1\pm\sqrt{1+3}'), mt(r't=1\pm2'), mt(r't_1=3'),
                     mt(r't_2=-1')),
                  li(r'Kontroll: båda punkterna ligger \(5\) från \(Q\)', p(r'\(t=3\) ger \(P=(3,6)\):'),
                     mt(r'PQ=\sqrt{0^2+5^2}=5'), p(r'\(t=-1\) ger \(P=(-1,-2)\):'),
                     mt(r'PQ=\sqrt{(-4)^2+(-3)^2}=5'))],
                 r'\(t=-1\) eller \(t=3\).')


def u_3_502(g):
    return enkel([li(r'Vinkeln vid \(P=(1,1)\) är rät',
                     p(r'Kalla punkterna \(P=(1,1)\), \(Q=(7,1)\) och \(R=(1,9)\). \(PQ\) är vågrät och \(PR\) är '
                       r'lodrät.')),
                  li(r'En rät randvinkel står på en diameter: \(QR\) är en diameter'),
                  li(r'Medelpunkten är mittpunkten på \(QR\)', mt(r'M=\left(\frac{7+1}{2},\frac{1+9}{2}\right)'),
                     mt(r'M=(4,5)')),
                  li(r'Radien \(r=MP\) med avståndsformeln', mt(r'r=\sqrt{(4-1)^2+(5-1)^2}'),
                     mt(r'r=\sqrt{9+16}=5')),
                  li(r'Kontroll: \(MQ=\sqrt{3^2+4^2}=5\) och \(MR=\sqrt{3^2+4^2}=5\)')],
                 r'Medelpunkten \((4,5)\) och radien 5.')


def u_3_508(g):
    return enkel([li(AV, p('Använd formeln på varje sida.')),
                  li(r'Sidan \(AB\)', mt(r'AB=\sqrt{(7-1)^2+(3-1)^2}'), mt(r'AB=\sqrt{36+4}=\sqrt{40}')),
                  li(r'Sidan \(AC\)', mt(r'AC=\sqrt{(3-1)^2+(7-1)^2}'), mt(r'AC=\sqrt{4+36}=\sqrt{40}')),
                  li(r'Sidan \(BC\)', mt(r'BC=\sqrt{(3-7)^2+(7-3)^2}'), mt(r'BC=\sqrt{16+16}=\sqrt{32}')),
                  li(r'\(AB=AC\): triangeln är likbent', mt(r'\sqrt{40}=\sqrt{4\cdot10}=2\sqrt{10}'))],
                 r'\(AB=AC=\sqrt{40}=2\sqrt{10}\).')


def u_3_518(g):
    return enkel([li(r'Mittpunkten \(M\) på \(AB\) med mittpunktsformeln', mt(r'x_M=\frac{-5+(-1)}{2}=-3'),
                     mt(r'y_M=\frac{7+(-5)}{2}=1')),
                  forfl('C=(13,3)', 'M=(-3,1)', '-3-13=-16', '1-3=-2'),
                  li(r'Avståndsformeln: \(CM=\sqrt{\Delta x^2+\Delta y^2}\)', mt(r'CM=\sqrt{(-16)^2+(-2)^2}'),
                     mt(r'CM=\sqrt{256+4}=\sqrt{260}'), mt(r'CM=\sqrt{4\cdot65}=2\sqrt{65}'))],
                 r'\(2\sqrt{65}\) längdenheter.')


def u_3_681(g):
    return enkel([li(r'Kateterna: \(x_2-x_1\) och \(y_2-y_1\)',
                     p(r'Sträckan mellan punkterna är hypotenusan i en rätvinklig triangel. Kateterna är förflyttningen '
                       r'i \(x\)-led och i \(y\)-led.')),
                  li(r'Pythagoras sats: \(d^2=(x_2-x_1)^2+(y_2-y_1)^2\)', p('Ta roten ur. Ett avstånd är positivt.'),
                     mt(r'd=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}'))],
                 r'\(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)')


def u_3_682(g):
    return enkel([li(r'Mittpunktens \(x\)-koordinat är medelvärdet av \(x_1\) och \(x_2\)', mt(r'x_M=\frac{x_1+x_2}{2}')),
                  li(r'På samma sätt i \(y\)-led', mt(r'y_M=\frac{y_1+y_2}{2}'))],
                 r'\(\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)',
                 ledtrad=r'Mittpunkten ligger halvvägs i både \(x\)-led och \(y\)-led.')


def u_3_684(g):
    return enkel([li(r'Radien är avståndet \(MQ\)'),
                  forfl('M=(2,3)', 'Q=(5,7)', '5-2=3', '7-3=4'),
                  li(AV, mt(r'r=\sqrt{3^2+4^2}'), mt(r'r=\sqrt{25}=5'))],
                 '5 längdenheter.')


def u_3_685(g):
    return enkel([li(MP, mt(r'x_M=\frac{-4+4}{2}=0'), mt(r'y_M=\frac{7+(-1)}{2}=3'))],
                 r'\((0,3)\). Mittpunkten ligger på \(y\)-axeln.',
                 ledtrad=r'Addera \(x\)-koordinaterna och dela med 2. Gör likadant med \(y\)-koordinaterna.')


def u_6_15(g):
    return enkel([forfl('A=(1,-3)', 'M=(4,2)', '4-1=3', '2-(-3)=5'),
                  li(r'Samma förflyttning från \(M\) ger \(B\)', mt(r'x_B=4+3=7'), mt(r'y_B=2+5=7')),
                  li(r'Kontroll med mittpunktsformeln: \(\left(\dfrac{1+7}{2},\dfrac{-3+7}{2}\right)=(4,2)\)')],
                 r'\(B=(7,7)\).')


def u_3_2035(g):
    return enkel([li(r'\(P\) ligger på \(x\)-axeln: \(P=(x,0)\)'),
                  li(r'Avståndsformeln utan rottecken: \(PA^2\) och \(PB^2\)', mt(r'PA^2=(x-1)^2+4^2'),
                     mt(r'PA^2=x^2-2x+17'), mt(r'PB^2=(x-7)^2+2^2'), mt(r'PB^2=x^2-14x+53')),
                  li(r'Lika avstånd ger \(PA^2=PB^2\)', mt(r'x^2-2x+17=x^2-14x+53')),
                  li(r'\(x^2\) finns i båda leden och tar ut varandra', mt(r'12x=36'), mt(r'x=3'))],
                 r'\(x=3\)')


def u_3_2036(g):
    kommentar = {
        'Liksidig': r'Sidorna är olika långa: \(AB^2=20\), \(BC^2=45\) och \(AC^2=65\).',
        'Rätvinklig': '',
        'Likbent men inte liksidig': 'Inga två sidor är lika långa.',
        'Alla sidor är olika långa': r'Den största vinkeln är rät, inte trubbig, eftersom \(AB^2+BC^2=AC^2\).',
    }
    alternativ = []
    for a in g['alternativ']:
        ny = dict(a, kommentar=kommentar[a['txt']])
        if a['txt'] == 'Alla sidor är olika långa':
            ny['txt'] = 'Trubbvinklig'
        alternativ.append(ny)
    return enkel([li('Sidornas längder i kvadrat med avståndsformeln', mt(r'AB^2=4^2+2^2=20'),
                     mt(r'BC^2=3^2+6^2=45'), mt(r'AC^2=1^2+8^2=65')),
                  li(r'Pythagoras sats: \(AB^2+BC^2=AC^2\)', mt(r'20+45=65')),
                  li(r'Triangeln är rätvinklig vid \(B\)', p(r'Den räta vinkeln ligger mitt emot den längsta sidan '
                                                             r'\(AC\).'))],
                 'Rätvinklig', alternativ=alternativ)


def u_3_2037(g):
    return enkel([li(r'Medelpunkten är diameterns mittpunkt: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)',
                     mt(r'M=\left(\frac{-2+6}{2},\frac{3+(-3)}{2}\right)'), mt(r'M=(2,0)')),
                  li('Diameterns längd med avståndsformeln', mt(r'AB=\sqrt{8^2+(-6)^2}'), mt(r'AB=\sqrt{100}=10')),
                  li(r'Radien är halva diametern: \(r=\dfrac{AB}{2}\)', mt(r'r=5'))],
                 r'Medelpunkten \((2,0)\) och radien 5.')


def u_3_2038(g):
    return enkel([forfl('A=(-1,3)', 'M=(4,1)', '4-(-1)=5', '1-3=-2'),
                  li(r'Samma förflyttning från \(M\) ger \(B\)', mt(r'x_B=4+5=9'), mt(r'y_B=1+(-2)=-1')),
                  li(r'Kontroll med mittpunktsformeln: \(\left(\dfrac{-1+9}{2},\dfrac{3+(-1)}{2}\right)=(4,1)\)')],
                 r'\(B=(9,-1)\)',
                 ledtrad=r'Hur mycket ändras \(x\) och \(y\) från \(A\) till \(M\)? Gör samma steg från \(M\) till '
                         r'\(B\).')


def u_3_2039(g):
    return enkel([forfl('(1,1)', '(25,8)', '25-1=24', '8-1=7'),
                  li(AV, mt(r'd=\sqrt{24^2+7^2}'), mt(r'd=\sqrt{576+49}'), mt(r'd=\sqrt{625}=25'))],
                 '25 km', ledtrad=r'Räkna ut förflyttningen i \(x\)-led och i \(y\)-led.')


def u_3_2040(g):
    return enkel([li(r'Avståndsformeln i kvadrat: \((5-1)^2+(2-a)^2=5^2\)', mt(r'16+(2-a)^2=25'), mt(r'(2-a)^2=9')),
                  li(r'Två lösningar: \(2-a=3\) eller \(2-a=-3\)', mt(r'a=-1'), mt(r'a=5'))],
                 r'\(a=-1\) eller \(a=5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
