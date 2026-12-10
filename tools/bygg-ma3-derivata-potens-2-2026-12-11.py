r"""Påfyllnad Ma3c derivata av potensfunktioner, andra omgången (11 december 2026), omgång 51 i den löpande påfyllnaden.

Lektionsordning efter NP (Planering Ma2c-3c 2627): efter derivata av polynom kommer potensfunktioner med negativa
och bråkiga exponenter. Området hade 110 kort, men bara 14 på nivå 1. Här läggs 32 handskrivna kort till (nivå 1: 14,
nivå 2: 8, nivå 3: 5, nivå 4: 3, nivå 5: 2): derivatan i en punkt för \(c/x^n\) och \(c\sqrt x\), skrivsätt som
potens, tangentfigur, tryck, ljus, tillväxt och fart, tangenter, minsta värden, en hage längs en vägg, triangeln under
tangenten till \(c/x\) och en konservburk. Inga svar upprepar ett annat kort i området.
Logg: agent/MA3_DERIVATA_POTENS_2_2026-12-11.md.

  python tools/bygg-ma3-derivata-potens-2-2026-12-11.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('derivata_potens', 2, ['1b', '1c'], 'ma3 derivata potens 2 2026-12-11', fil='uppgiftermato1.js')
K = G.K
FN, FR, FS = 'Negativa exponenter', 'Rötter och bråkexponenter', 'Potensderivata – samband och parametrar'
POT = r'Potensregeln: \(D\,x^n=nx^{n-1}\), även för negativa och bråkiga \(n\)'
NEG = r'Negativ exponent: \(\dfrac{1}{x^n}=x^{-n}\)'
ROT = r'Roten som potens: \(\sqrt x=x^{1/2}\)'
TL = r'Tangentens lutning: \(k=f^{\prime}(a)\)'
HOR = r'Horisontell tangent där \(f^{\prime}(x)=0\)'


def d(f, a, h=1e-6):
    return (f(a + h) - f(a - h)) / (2 * h)


def nara(a, b, e=1e-6):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 1
    nara(d(lambda x: 6 / x, 3), -2 / 3)
    K(FN, 1, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac6x\). Bestäm \(f^{\prime}(3)\).'),
      [li(NEG, mt(r'f(x)=6x^{-1}')),
       li(POT, mt(r'f^{\prime}(x)=-6x^{-2}=-\frac{6}{x^2}')),
       li(r'Sätt in \(x=3\)', mt(r'f^{\prime}(3)=-\frac69=-\frac23'))],
      r'\(f^{\prime}(3)=-\dfrac23\)', 'Skriv 6/x som 6x⁻¹ innan du deriverar.', -2 / 3, tol=0.005)

    nara(d(lambda x: 10 * math.sqrt(x), 4), 2.5)
    K(FR, 1, p(r'För funktionen \(f\) gäller att \(f(x)=10\sqrt x\). Bestäm \(f^{\prime}(4)\).'),
      [li(ROT, mt(r'f(x)=10x^{1/2}')),
       li(POT, mt(r'f^{\prime}(x)=10\cdot\frac12x^{-1/2}=\frac{5}{\sqrt x}')),
       li(r'Sätt in \(x=4\)', mt(r'f^{\prime}(4)=\frac52=2{,}5'))],
      r'\(f^{\prime}(4)=2{,}5\)', 'Skriv roten som en potens med exponenten 1/2.', 2.5)

    K(FN, 1, p(r'Vilken är derivatan av \(f(x)=x^{-5}\)?'),
      [li(POT, mt(r'f^{\prime}(x)=-5x^{-5-1}=-5x^{-6}')),
       li('Exponenten minskar med 1', p(r'Från \(-5\) blir det \(-6\), inte \(-4\).'))],
      r'\(f^{\prime}(x)=-5x^{-6}\)', 'Exponenten flyttas ned som faktor och minskar sedan med 1.', r'\(-5x^{-6}\)',
      alt=[(r'\(-5x^{-4}\)', 'Exponenten ska minska med 1: −5 − 1 = −6.'), (r'\(-5x^{-6}\)', None),
           (r'\(5x^{-6}\)', 'Faktorn framför är exponenten −5, inte 5.'), (r'\(x^{-6}\)', 'Exponenten −5 ska stå som faktor framför.')],
      formaga=('procedur',))

    K(FR, 1, p(r'Vilken är derivatan av \(f(x)=\sqrt x\)?'),
      [li(ROT, mt(r'f(x)=x^{1/2}')),
       li(POT, mt(r'f^{\prime}(x)=\frac12x^{-1/2}=\frac{1}{2\sqrt x}'))],
      r'\(f^{\prime}(x)=\dfrac{1}{2\sqrt x}\)', 'Skriv √x som x^(1/2). Vad blir exponenten minus 1?', r'\(\dfrac{1}{2\sqrt x}\)',
      alt=[(r'\(2\sqrt x\)', 'Derivatan av en rot är ingen ny rot gånger 2. Skriv om som potens.'), (r'\(\dfrac{1}{2\sqrt x}\)', None),
           (r'\(\dfrac{1}{\sqrt x}\)', 'Faktorn 1/2 från exponenten saknas.'),
           (r'\(\dfrac12\sqrt x\)', 'Exponenten ska minska med 1, från 1/2 till −1/2.')],
      formaga=('procedur',))

    K(FR, 1, p(r'En planta växer så att höjden är \(h(t)=9\sqrt t\) cm efter \(t\) veckor. Hur snabbt växer plantan när \(t=4\)?'),
      [li(ROT, al(r'h(t)=9t^{1/2}', r"h^{\prime}(t)=\frac92t^{-1/2}=\frac{9}{2\sqrt t}")),
       li(r'Sätt in \(t=4\)', mt(r"h^{\prime}(4)=\frac{9}{2\cdot2}=2{,}25"))],
      'Plantan växer med 2,25 cm per vecka.', 'Tillväxthastigheten är derivatan h′(4).', 2.25, enhet='cm/vecka',
      formaga=('procedur', 'modellering'))

    K(FN, 1, p(r'Bestäm lutningen för tangenten till \(y=\dfrac1x\) i punkten där \(x=3\).'),
      [li(NEG, al(r'y=x^{-1}', r"y^{\prime}=-x^{-2}=-\frac{1}{x^2}")),
       li(TL, mt(r"y^{\prime}(3)=-\frac19"))],
      r'Lutningen är \(-\dfrac19\).', 'Derivera x⁻¹. Glöm inte minustecknet.', -1 / 9, tol=0.002)

    K(FN, 1, p(r'Hugo har deriverat en potens \(x^n\) och fått \(-4x^{-5}\). Bestäm \(n\).'),
      [li(POT, p(r'Faktorn framför blir \(n\) och exponenten blir \(n-1\).')),
       li('Jämför med Hugos svar', al(r'n=-4', r'n-1=-5\ \text{stämmer}'))],
      r'\(n=-4\)', 'Faktorn framför är samma tal som exponenten i den ursprungliga potensen.', -4)

    nara(d(lambda x: x ** -2, 0.5), -16)
    K(FN, 1, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{1}{x^2}\). Bestäm \(f^{\prime}(0{,}5)\).'),
      [li(NEG, al(r'f(x)=x^{-2}', r'f^{\prime}(x)=-2x^{-3}=-\frac{2}{x^3}')),
       li(r'Sätt in \(x=0{,}5\)', mt(r'f^{\prime}(0{,}5)=-\frac{2}{0{,}125}=-16'))],
      r'\(f^{\prime}(0{,}5)=-16\)', 'Skriv om till x⁻². Räkna 0,5³ separat.', -16)

    K(FR, 1, p(r'Vilken potens är lika med \(\dfrac{1}{\sqrt x}\)?'),
      [li(ROT + ' och ' + NEG, mt(r'\frac{1}{\sqrt x}=\frac{1}{x^{1/2}}=x^{-1/2}'))],
      r'\(\dfrac{1}{\sqrt x}=x^{-1/2}\)', 'Skriv först roten som potens. Vad händer med exponenten när potensen står i nämnaren?',
      r'\(x^{-1/2}\)',
      alt=[(r'\(x^{1/2}\)', 'Det är √x. Här står roten i nämnaren.'), (r'\(x^{-1/2}\)', None),
           (r'\(x^{-2}\)', 'Det är 1/x². Här står roten ur x i nämnaren.'), (r'\(-\dfrac12x\)', 'Exponenten ska vara −1/2, inte en faktor framför.')],
      formaga=('begrepp',))

    s = gr([(lambda x: 6 / x, BLA, 0.9, 7), (lambda x: 6 - 1.5 * x, ORA, 0, 4)], 0, 7, -1, 7, range(0, 8), range(-1, 8),
           'Grafen till f(x) = 6/x och tangenten i P = (2, 3). Tangenten går genom (0, 6) och (4, 0).',
           punkter=[(2, 3, 'P', 8, -6, 'start')], W=330, H=320)
    K(FS, 1, p(r'Figuren visar grafen till \(f(x)=\dfrac6x\) och tangenten i punkten \(P\).') + s + p(r'Bestäm \(f^{\prime}(2)\) på två sätt: ur figuren och med deriveringsregeln.'),
      [li(TL, p(r'Tangenten går genom \((0,\,6)\) och \((4,\,0)\).'), mt(r'k=\frac{0-6}{4-0}=-1{,}5')),
       li(POT, al(r'f(x)=6x^{-1}', r'f^{\prime}(x)=-\frac{6}{x^2}', r'f^{\prime}(2)=-\frac64=-1{,}5'))],
      r'\(f^{\prime}(2)=-1{,}5\)', 'Läs av två rutkryss på tangenten. Derivera sedan 6x⁻¹ och jämför.', -1.5, formaga=('procedur', 'begrepp'))

    K(FN, 1, p(r'Trycket i en gas är \(p(V)=\dfrac{600}{V}\) kPa när volymen är \(V\) liter. Bestäm \(p^{\prime}(10)\) och tolka svaret.'),
      [li(NEG, al(r'p(V)=600V^{-1}', r"p^{\prime}(V)=-600V^{-2}=-\frac{600}{V^2}")),
       li(r'Sätt in \(V=10\)', mt(r"p^{\prime}(10)=-\frac{600}{100}=-6")),
       li('Tolkning', p('När volymen är 10 liter minskar trycket med cirka 6 kPa för varje liter som volymen ökar.'))],
      r'\(p^{\prime}(10)=-6\) kPa per liter', 'Skriv 600/V som 600V⁻¹. Vad betyder minustecknet?', -6, formaga=('procedur', 'modellering'))

    K(FR, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^{1{,}5}\). Bestäm \(f^{\prime}(9)\).'),
      [li(POT, mt(r'f^{\prime}(x)=1{,}5x^{0{,}5}=1{,}5\sqrt x')),
       li(r'Sätt in \(x=9\)', mt(r'f^{\prime}(9)=1{,}5\cdot3=4{,}5'))],
      r'\(f^{\prime}(9)=4{,}5\)', 'Potensregeln gäller även när exponenten är ett decimaltal. Exponenten 0,5 betyder kvadratrot.', 4.5)

    K(FN, 1, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac1x\), där \(x\gt0\). Är \(f\) växande eller avtagande?'),
      [li(NEG, mt(r'f^{\prime}(x)=-\frac{1}{x^2}')),
       li(r'Derivatans tecken: \(f^{\prime}(x)\lt0\) där \(f\) avtar', p(r'\(x^2\) är alltid positivt, så \(f^{\prime}(x)\lt0\) för alla \(x\gt0\).'))],
      'Avtagande', 'Derivera och undersök tecknet. Kan −1/x² bli positivt?', 'Avtagande',
      alt=[('Växande', 'Derivatan −1/x² är negativ för alla x > 0.'), ('Avtagande', None),
           ('Växande för x > 1', 'Värdena blir mindre när x ökar, även för x > 1.')],
      formaga=('begrepp',))

    K(FN, 1, p(r'Bestäm lutningen för tangenten till \(y=x^2+\dfrac3x\) i punkten där \(x=-1\).'),
      [li(POT, al(r'y=x^2+3x^{-1}', r"y^{\prime}=2x-3x^{-2}=2x-\frac{3}{x^2}")),
       li(TL, mt(r"y^{\prime}(-1)=-2-\frac31=-5"))],
      'Lutningen är −5.', 'Derivera term för term. Tänk på att (−1)² = 1.', -5)

    # ================================================================== nivå 2
    K(FN, 2, p(r'Tangenten till \(y=\dfrac{10}{x}\) dras i punkten där \(x=2\). Var skär tangenten \(y\)-axeln?'),
      [li(TL, al(r"y^{\prime}=-\frac{10}{x^2}", r"k=y^{\prime}(2)=-\frac{10}{4}=-2{,}5")),
       li(r'Tangenten går genom \((2,\,5)\)', al(r'5=-2{,}5\cdot2+m', r'm=10')),
       li('Svar', p(r'Tangenten är \(y=-2{,}5x+10\).'))],
      r'Tangenten skär \(y\)-axeln där \(y=10\).', 'Bestäm lutningen och punkten. Sätt sedan in i y = kx + m.', 10, formaga=('procedur',))

    K(FR, 2, p(r'I vilken punkt på kurvan \(y=\sqrt x\) har tangenten lutningen \(0{,}05\)? Ange \(x\)-koordinaten.'),
      [li(TL, mt(r"y^{\prime}=\frac{1}{2\sqrt x}=0{,}05")),
       li('Lös ekvationen', al(r'2\sqrt x=20', r'\sqrt x=10', r'x=100'))],
      r'\(x=100\)', 'Sätt derivatan lika med 0,05 och lös ut √x först.', 100)

    K(FR, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x\sqrt x-7{,}5x\), där \(x\gt0\). Var har grafen en horisontell tangent?'),
      [li(ROT, mt(r'x\sqrt x=x^{1}\cdot x^{1/2}=x^{3/2}')),
       li(HOR, mt(r'f^{\prime}(x)=\frac32x^{1/2}-7{,}5=1{,}5\sqrt x-7{,}5')),
       li('Lös ekvationen', al(r'1{,}5\sqrt x=7{,}5', r'\sqrt x=5', r'x=25'))],
      r'Där \(x=25\).', 'Skriv x√x som en enda potens av x.', 25)

    K(FN, 2, p(r'Ljuset från en lampa ger belysningen \(E(r)=\dfrac{400}{r^2}\) lux på avståndet \(r\) meter. Bestäm \(E^{\prime}(5)\) och tolka svaret.'),
      [li(NEG, al(r'E(r)=400r^{-2}', r"E^{\prime}(r)=-800r^{-3}=-\frac{800}{r^3}")),
       li(r'Sätt in \(r=5\)', mt(r"E^{\prime}(5)=-\frac{800}{125}=-6{,}4")),
       li('Tolkning', p('På 5 meters avstånd minskar belysningen med cirka 6,4 lux för varje meter längre bort.'))],
      r'\(E^{\prime}(5)=-6{,}4\) lux per meter', 'Skriv om som 400r⁻². Vad betyder minustecknet här?', -6.4, formaga=('procedur', 'modellering'))

    K(FN, 2, p(r'Ebba deriverar \(f(x)=\dfrac{4}{x^3}\) och får \(f^{\prime}(x)=12x^{-4}\). Vad har hon gjort för fel?'),
      [li(NEG, mt(r'f(x)=4x^{-3}')),
       li(POT, mt(r'f^{\prime}(x)=4\cdot(-3)x^{-4}=-12x^{-4}')),
       li('Felet', p('Exponenten −3 är negativ, så faktorn framför blir negativ. Ebba har tappat minustecknet.'))],
      'Minustecknet saknas.', 'Skriv om till 4x⁻³ och derivera själv. Jämför med Ebbas svar.', 'Minustecknet saknas',
      alt=[('Exponenten ska vara −2', 'Exponenten minskar med 1: −3 − 1 = −4. Den delen är rätt.'), ('Minustecknet saknas', None),
           ('Faktorn ska vara 4', 'Exponenten −3 ska multipliceras med 4.'), ('Det är inget fel', 'Räkna 4 · (−3). Vilket tecken får du?')],
      formaga=('resonemang', 'procedur'))

    K(FN, 2, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{x^3+2}{x}\). Skriv om \(f(x)\) och bestäm \(f^{\prime}(1)\).'),
      [li('Dela varje term med x', mt(r'f(x)=\frac{x^3}{x}+\frac2x=x^2+2x^{-1}')),
       li(POT, mt(r'f^{\prime}(x)=2x-2x^{-2}=2x-\frac{2}{x^2}')),
       li(r'Sätt in \(x=1\)', mt(r'f^{\prime}(1)=2-2=0'))],
      r'\(f^{\prime}(1)=0\)', 'Dela upp bråket i två termer innan du deriverar.', 0)

    K(FN, 2, p(r'I vilka punkter har kurvan \(y=\dfrac4x\) lutningen \(-1\)? Ange \(x\)-värdena.'),
      [li(TL, mt(r"y^{\prime}=-\frac{4}{x^2}=-1")),
       li('Lös ekvationen', al(r'x^2=4', r'x=\pm2'))],
      r'\(x=-2\) eller \(x=2\)', 'Sätt derivatan lika med −1. Hur många lösningar har x² = 4?', [-2, 2], mangd='x')

    K(FN, 2, p(r'En leksaksbåt glider bort från en brygga. Avståndet till bryggan är \(s(t)=40-\dfrac{90}{t}\) meter efter \(t\) sekunder, där \(t\ge3\). Bestäm båtens fart när \(t=5\).'),
      [li(r'Farten är derivatan: \(v(t)=s^{\prime}(t)\)', al(r's(t)=40-90t^{-1}', r"s^{\prime}(t)=90t^{-2}=\frac{90}{t^2}")),
       li(r'Sätt in \(t=5\)', mt(r"s^{\prime}(5)=\frac{90}{25}=3{,}6"))],
      'Farten är 3,6 m/s.', 'Derivatan av −90t⁻¹ blir positiv. Varför?', 3.6, enhet='m/s', formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    nara(1 / (2 / 3) + 1 / (2 / 3), 3)
    K(FS, 3, p(r'En tangent till \(y=\dfrac1x\) dras i punkten där \(x=a\), \(a\gt0\). Tangenten skär \(y\)-axeln där \(y=3\). Bestäm \(a\).'),
      [li(TL, al(r"y^{\prime}=-\frac1{x^2}", r'k=-\frac{1}{a^2}')),
       li(r'Tangenten genom \(\left(a,\,\frac1a\right)\)', mt(r'y=\frac1a-\frac{1}{a^2}(x-a)')),
       li(r'Sätt \(x=0\)', al(r'y=\frac1a+\frac1a=\frac2a', r'\frac2a=3', r'a=\frac23'))],
      r'\(a=\dfrac23\)', 'Skriv tangentens ekvation med a kvar. Sätt sedan x = 0.', 2 / 3, tol=0.005, formaga=('problemlösning', 'procedur'))

    K(FN, 3, p(r'Bestäm det minsta värdet av \(f(x)=5x+\dfrac{20}{x}\) för \(x\gt0\).'),
      [li(HOR, al(r'f^{\prime}(x)=5-\frac{20}{x^2}=0', r'x^2=4', r'x=2\quad(x\gt0)')),
       li('Minimum', p(r'För \(x\lt2\) är \(f^{\prime}(x)\lt0\) och för \(x\gt2\) är \(f^{\prime}(x)\gt0\), så \(x=2\) ger minsta värdet.')),
       li('Minsta värdet', mt(r'f(2)=10+10=20'))],
      'Det minsta värdet är 20.', 'Var är derivatan 0? Glöm inte att räkna ut f(x) där.', 20, formaga=('procedur', 'problemlösning'))

    K(FS, 3, p(r'För funktionen \(f\) gäller att \(f(x)=a\sqrt x+2x\), där \(x\gt0\). Grafen har en horisontell tangent där \(x=4\). Bestäm \(a\).'),
      [li(ROT, mt(r'f^{\prime}(x)=\frac{a}{2\sqrt x}+2')),
       li(HOR, al(r'\frac{a}{2\cdot2}+2=0', r'\frac a4=-2', r'a=-8'))],
      r'\(a=-8\)', 'Derivera a√x med a kvar som konstant. Sätt in x = 4.', -8, formaga=('procedur', 'problemlösning'))

    K(FN, 3, p(r'En rektangulär hage med arean 200 m² ska byggas längs en lång vägg. Staket behövs bara på tre sidor. Hur långt staket behövs minst?'),
      [li('Staketets längd', p(r'Kalla sidorna vinkelräta mot väggen \(x\) m. Sidan längs väggen är \(\dfrac{200}{x}\) m och behöver inget staket. Staket behövs för de två sidorna \(x\) och den sida som är parallell med väggen.'),
          mt(r'L(x)=2x+\frac{200}{x}')),
       li(r'Kortast staket där \(L^{\prime}(x)=0\)', al(r'L^{\prime}(x)=2-\frac{200}{x^2}=0', r'x^2=100,\quad x=10')),
       li('Minsta längden', mt(r'L(10)=20+20=40'))],
      'Det behövs minst 40 m staket.', 'Kalla sidorna mot väggen x. Hur lång blir den tredje sidan?', 40, enhet='m',
      formaga=('modellering', 'problemlösning'))

    ordnad(K(FN, 3, p(r'I vilken punkt på kurvan \(y=\dfrac{1}{x^2}\) har tangenten lutningen 16?'),
             [li(NEG, mt(r"y^{\prime}=-2x^{-3}=-\frac{2}{x^3}")),
              li(TL, al(r'-\frac{2}{x^3}=16', r'x^3=-\frac18', r'x=-0{,}5')),
              li('y-koordinaten', mt(r'y=\frac{1}{0{,}25}=4'))],
             r'I punkten \((-0{,}5;\ 4)\).', 'Positiv lutning kräver att x³ är negativt. Vilket x ger x³ = −1/8?', [-0.5, 4],
             formaga=('procedur', 'problemlösning')), [-0.5, 4], ['x', 'y'])

    # ================================================================== nivå 4
    K(FS, 4, p(r'För funktionen \(f(x)=x^n\), där \(x\gt0\), gäller att \(f^{\prime}(4)=1{,}75\cdot f(4)\). Bestäm \(n\).'),
      [li(POT, mt(r'f^{\prime}(x)=nx^{n-1}=\frac nx\cdot x^n')),
       li(r'Sätt in \(x=4\)', al(r'\frac n4\cdot4^n=1{,}75\cdot4^n', r'\frac n4=1{,}75', r'n=7'))],
      r'\(n=7\)', 'Skriv nx^(n−1) som (n/x) · xⁿ. Då kan du dela bort 4ⁿ.', 7, formaga=('problemlösning', 'procedur'))

    nara(0.5 * 2 * 3 * 14 / 3, 14)
    K(FS, 4, p(r'Tangenten till \(y=\dfrac7x\) i en punkt med \(x=a\), \(a\gt0\), bildar tillsammans med koordinataxlarna en triangel. Visa att arean inte beror på \(a\) och bestäm arean.'),
      [li(TL, al(r"y^{\prime}=-\frac{7}{x^2}", r'y=\frac7a-\frac{7}{a^2}(x-a)')),
       li(r'Skärning med \(x\)-axeln, \(y=0\)', al(r'\frac{7}{a^2}(x-a)=\frac7a', r'x-a=a,\quad x=2a')),
       li(r'Skärning med \(y\)-axeln, \(x=0\)', mt(r'y=\frac7a+\frac7a=\frac{14}{a}')),
       li(r'Triangelns area: \(A=\dfrac{bh}{2}\)', mt(r'A=\frac12\cdot2a\cdot\frac{14}{a}=14')),
       li('Slutsats', p(r'\(a\) tar ut sig, så arean är 14 areaenheter var tangenten än dras.'))],
      'Arean är 14 areaenheter för alla a.', 'Skriv tangentens ekvation med a kvar och bestäm var den skär axlarna.', 14,
      formaga=('resonemang', 'problemlösning'))

    ordnad(K(FS, 4, p(r'Funktionen \(f(x)=ax^2+\dfrac bx\), där \(x\gt0\), har en horisontell tangent i punkten \((2,\,12)\). Bestäm \(a\) och \(b\).'),
             [li(HOR, al(r'f^{\prime}(x)=2ax-\frac{b}{x^2}', r'f^{\prime}(2)=4a-\frac b4=0\quad\Rightarrow\quad b=16a')),
              li('Punkten ligger på grafen', al(r'f(2)=4a+\frac b2=12', r'4a+8a=12', r'a=1')),
              li(r'Bestäm \(b\)', mt(r'b=16'))],
             r'\(a=1\) och \(b=16\)', 'Ställ upp en ekvation från f′(2) = 0 och en från f(2) = 12.', [1, 16],
             formaga=('problemlösning', 'procedur')), [1, 16], ['a', 'b'])

    # ================================================================== nivå 5
    r = (500 / math.pi) ** (1 / 3)
    nara(d(lambda x: 2 * math.pi * x * x + 2000 / x, r), 0, 1e-4)
    K(FN, 5, p(r'En sluten konservburk har formen av en cylinder med volymen 1000 cm³. Vilken radie ger den minsta plåtarean?'),
      [li(r'Cylinderns volym: \(V=\pi r^2h\)', mt(r'\pi r^2h=1000\quad\Rightarrow\quad h=\frac{1000}{\pi r^2}')),
       li(r'Plåtarean: botten, lock och mantel', al(r'A=2\pi r^2+2\pi rh', r'A(r)=2\pi r^2+\frac{2000}{r}')),
       li(r'Minsta arean där \(A^{\prime}(r)=0\)', al(r'A^{\prime}(r)=4\pi r-\frac{2000}{r^2}=0', r'r^3=\frac{500}{\pi}', r'r=\sqrt[3]{\frac{500}{\pi}}\approx5{,}42')),
       li('Minimum', p(r'\(A^{\prime}(r)\) är negativ för mindre \(r\) och positiv för större \(r\), så arean är minst här.'))],
      r'Radien \(r\approx5{,}42\) cm', 'Uttryck h med r. Då blir arean en funktion av r med en term 2000/r.', r, tol=0.01, enhet='cm', mr=True,
      formaga=('modellering', 'problemlösning'))

    K(FS, 5, p(r'För \(f(x)=x^n\), där \(n\gt0\), dras tangenten i punkten \((1,\,1)\). Visa att tangenten skär \(x\)-axeln där \(x=1-\dfrac1n\). Bestäm \(n\) om skärningen ligger där \(x=0{,}875\).'),
      [li(TL, al(r'f^{\prime}(x)=nx^{n-1}', r'k=f^{\prime}(1)=n')),
       li(r'Tangenten genom \((1,\,1)\)', mt(r'y=1+n(x-1)')),
       li(r'Sätt \(y=0\)', al(r'n(x-1)=-1', r'x=1-\frac1n')),
       li(r'Bestäm \(n\)', al(r'1-\frac1n=0{,}875', r'\frac1n=0{,}125', r'n=8'))],
      r'\(n=8\)', 'Lutningen i x = 1 är n. Skriv tangentens ekvation och sätt y = 0.', 8, formaga=('resonemang', 'problemlösning'))


bygg()
if __name__ == '__main__':
    G.main({1: 14, 2: 8, 3: 5, 4: 3, 5: 2})
