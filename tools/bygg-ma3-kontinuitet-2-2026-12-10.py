r"""Påfyllnad Ma3c kontinuitet, andra omgången (10 december 2026), omgång 46 i den löpande påfyllnaden.

Lektionsordning efter NP (Planering Ma2c-3c 2627): kontinuerliga funktioner är lektionen 18/12 (s. 62–64). Området
hade 88 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): grafer med
hål och hopp (fem figurer), hopp i avgifter, styckvisa funktioner och kvoter som görs kontinuerliga, definitionen,
vilka funktioner som är kontinuerliga, satsen om mellanliggande värden i ord (utan namnet) och parametrar i två villkor.
Inga svar upprepar ett annat kort i området. Logg: agent/MA3_KONTINUITET_2_2026-12-10.md.

  python tools/bygg-ma3-kontinuitet-2-2026-12-10.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, ordnad  # noqa: E402
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('kontinuitet', 1, ['1b', '1c'], 'ma3 kontinuitet 2 2026-12-10', fil='uppgiftermato1.js')
K = G.K
FG, FP = 'Kontinuitet och hål i grafer', 'Bestämma parametrar för kontinuitet'
KONT = r'Kontinuerlig i \(x=a\): \(\lim\limits_{x\to a}f(x)=f(a)\)'
VH = r'Gränsvärdet finns när \(\lim\limits_{x\to a^-}f(x)=\lim\limits_{x\to a^+}f(x)\)'
FAK = r'Faktorisera och förkorta: \(\dfrac{(x-a)\,g(x)}{x-a}=g(x)\) för \(x\ne a\)'
RING = 'Den ofyllda ringen hör inte till grafen, men den fyllda punkten gör det.'


def fig(kurvor, x0, x1, y0, y1, label, ringar=(), fyllda=(), W=360, H_=280):
    """Graf med ofyllda ringar (hål) och fyllda punkter. kurvor: (f, a, b)."""
    s = gr([(f, BLA, a, b) for f, a, b in kurvor], x0, x1, y0, y1, range(math.ceil(x0), math.floor(x1) + 1),
           range(math.ceil(y0), math.floor(y1) + 1), label, punkter=[(x, y, '', 0, 0, 'start') for x, y in fyllda], W=W, H=H_)
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_, ml=46)
    r = ''.join(f'<circle cx="{P.X(x):.1f}" cy="{P.Y(y):.1f}" r="5" fill="#ffffff" stroke="{BLA}" stroke-width="2.2"/>'
                for x, y in ringar)
    i = s.rindex('</svg>')
    return s[:i] + r + s[i:]


def lim(f, a, h=1e-6):
    return (f(a - h) + f(a + h)) / 2


def nara(a, b, e=1e-6):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 1
    s = fig([(lambda x: x - 4, -2, 0.98), (lambda x: x - 1, 1, 4)], -2, 4, -6, 3,
            'Grafen består av två linjer. Den vänstra slutar i en ring i (1, −3). Den högra börjar i den fyllda punkten (1, 0).',
            ringar=[(1, -3)], fyllda=[(1, 0)])
    K(FG, 1, p(r'Figuren visar grafen till funktionen \(f\). ' + RING) + s
      + p(r'Bestäm vänstergränsvärdet \(\displaystyle\lim_{x\to1^-}f(x)\).'),
      [li(r'Vänstergränsvärdet \(\lim\limits_{x\to1^-}f(x)\): följ grafen från vänster mot \(x=1\)',
          p(r'Den vänstra linjen är på väg mot ringen i \((1,\,-3)\).')),
       li('Det som händer i x = 1 påverkar inte gränsvärdet', p(r'Den fyllda punkten visar bara att \(f(1)=0\).'))],
      r'\(\displaystyle\lim_{x\to1^-}f(x)=-3\)', 'Följ den vänstra delen av grafen mot x = 1. Vilken höjd är den på väg mot?', -3,
      formaga=('begrepp',))

    s = fig([(lambda x: 3 - 0.5 * (x - 2) ** 2, -0.5, 4.5)], -1, 5, -1, 4,
            'En parabel med högsta punkt i (2, 3). I (2, 3) finns en ring, och den fyllda punkten (2, 1) hör till grafen.',
            ringar=[(2, 3)], fyllda=[(2, 1)])
    K(FG, 1, p(r'Figuren visar grafen till funktionen \(f\). ' + RING) + s + p(r'Är \(f\) kontinuerlig vid \(x=2\)?'),
      [li(KONT, p(r'Grafen närmar sig ringen i \((2,\,3)\), så \(\lim\limits_{x\to2}f(x)=3\).')),
       li('Jämför med funktionsvärdet', p(r'Den fyllda punkten ger \(f(2)=1\). Eftersom \(3\ne1\) är \(f\) inte kontinuerlig vid \(x=2\).'))],
      r'Nej, gränsvärdet är 3 men \(f(2)=1\).', 'Vilket värde närmar sig grafen, och vilket värde har f(2)? Är de lika?',
      r'Nej, gränsvärdet är 3 men \(f(2)=1\)',
      alt=[(r'Ja, eftersom \(f(2)\) finns', 'Det räcker inte att f(2) finns. Gränsvärdet måste också vara lika med f(2).'),
           (r'Nej, gränsvärdet är 3 men \(f(2)=1\)', None),
           ('Ja, eftersom gränsvärdet finns', 'Gränsvärdet 3 finns, men det är inte lika med funktionsvärdet f(2) = 1.'),
           ('Nej, gränsvärdet finns inte', 'Grafen närmar sig samma höjd, 3, från båda hållen, så gränsvärdet finns.')],
      formaga=('begrepp',))

    K(FG, 1, p('Ett parkeringshus tar 20 kr för varje påbörjad timme. Avgiften är en funktion av parkeringstiden.')
      + p('Hur mycket ökar avgiften när parkeringstiden passerar 1 timme?'),
      [li(r'Avgiften gör ett hopp, så den är inte kontinuerlig där: \(\lim\limits_{t\to1^-}A(t)\ne\lim\limits_{t\to1^+}A(t)\)',
          p('Upp till och med 1 timme kostar det 20 kr. Strax efter 1 timme har en ny timme påbörjats, så det kostar 40 kr.')),
       li('Hoppets storlek', mt(r'40-20=20'))],
      'Avgiften ökar med 20 kr.', 'Vad kostar det att stå 59 minuter? Vad kostar det att stå 61 minuter?', 20, enhet='kr',
      formaga=('begrepp', 'modellering'))

    K(FP, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x+9\) för \(x\lt2\) och \(f(x)=b\) för \(x\ge2\).')
      + p(r'Bestäm \(b\) så att funktionen blir kontinuerlig vid \(x=2\).'),
      [li(VH, p(r'Från vänster: \(\lim\limits_{x\to2^-}(x+9)=11\). Från höger är \(f(x)=b\).')),
       li('Sätt dem lika', mt(r'b=11'))],
      r'\(b=11\)', 'Vilket värde närmar sig x + 9 när x går mot 2?', 11)

    nara(lim(lambda x: (x * x - 64) / (x - 8), 8), 16)
    K(FP, 1, p(r'Funktionen \(f(x)=\dfrac{x^2-64}{x-8}\) är inte definierad för \(x=8\).')
      + p(r'Vilket värde ska \(f(8)\) få för att funktionen ska bli kontinuerlig?'),
      [li(r'Konjugatregeln: \(x^2-64=(x-8)(x+8)\)', mt(r'\frac{(x-8)(x+8)}{x-8}=x+8')),
       li(KONT, mt(r'\lim_{x\to8}(x+8)=16'))],
      r'\(f(8)=16\)', 'Faktorisera täljaren. Vilket värde närmar sig uttrycket när x går mot 8?', 16)

    K(FG, 1, p(r'Grafen till funktionen \(f\) har varken hål eller hopp. När \(x\) närmar sig \(-1\) närmar sig \(f(x)\) värdet \(-7\).')
      + p(r'Bestäm \(f(-1)\).'),
      [li(KONT, p('Grafen har varken hål eller hopp, så funktionen är kontinuerlig.')),
       li('Funktionsvärdet är lika med gränsvärdet', mt(r'f(-1)=\lim_{x\to-1}f(x)=-7'))],
      r'\(f(-1)=-7\)', 'Vad betyder det att grafen inte har några hål eller hopp?', -7, formaga=('begrepp',))

    g = lambda x: x / (x + 4)  # noqa: E731
    yv = [round(g(x), 4) for x in (3.9, 3.99, 4.01, 4.1)]
    assert yv == [0.4937, 0.4994, 0.5006, 0.5062], yv
    tab = ('<table class="data" style="width:100%;max-width:420px"><thead><tr><th scope="col">\\(x\\)</th>'
           + ''.join(f'<th scope="col" style="text-align:center">{x}</th>' for x in ['3,9', '3,99', '4,01', '4,1'])
           + '</tr></thead><tbody><tr><td>\\(f(x)\\)</td>'
           + ''.join(f'<td style="text-align:center">{str(y).replace(".", ",")}</td>' for y in yv)
           + '</tr></tbody></table>')
    K(FG, 1, p(r'Funktionen \(f\) är inte definierad för \(x=4\). Tabellen visar några funktionsvärden nära 4.') + tab
      + p(r'Vilket värde ska \(f(4)\) få för att \(f\) ska bli kontinuerlig vid \(x=4\)?'),
      [li(r'Gränsvärdet \(\lim\limits_{x\to4}f(x)\) ur tabellen', p('Från vänster: 0,4937 → 0,4994. Från höger: 0,5062 → 0,5006. Båda närmar sig 0,5.')),
       li(KONT, mt(r'f(4)=\lim_{x\to4}f(x)=0{,}5'))],
      r'\(f(4)=0{,}5\)', 'Vilket tal närmar sig värdena från båda hållen?', 0.5, formaga=('begrepp',))

    K(FG, 1, p(r'Vilka villkor måste vara uppfyllda för att funktionen \(f\) ska vara kontinuerlig i \(x=a\)?'),
      [li(KONT, p(r'Tre saker måste gälla: \(f(a)\) finns, gränsvärdet \(\lim\limits_{x\to a}f(x)\) finns och de två är lika.'))],
      r'\(f(a)\) finns, \(\lim\limits_{x\to a}f(x)\) finns och de är lika.', 'Både funktionsvärdet och gränsvärdet spelar roll. Hur ska de förhålla sig till varandra?',
      r'\(f(a)\) finns, \(\lim\limits_{x\to a}f(x)\) finns och de är lika',
      alt=[(r'\(f(a)\) finns', 'Det räcker inte. Grafen kan ha en fylld punkt som ligger utanför resten av grafen.'),
           (r'\(f(a)\) finns, \(\lim\limits_{x\to a}f(x)\) finns och de är lika', None),
           (r'\(\lim\limits_{x\to a}f(x)\) finns', 'Gränsvärdet kan finnas även om grafen har ett hål eller en punkt som ligger fel.'),
           (r'\(f(a)=0\)', 'Funktionsvärdet kan vara vilket tal som helst. Det viktiga är att det är lika med gränsvärdet.')],
      formaga=('begrepp',))

    K(FG, 1, p(r'Funktionen \(f(x)=4x-x^2\) är ett polynom och därför kontinuerlig för alla \(x\).')
      + p(r'Bestäm \(\displaystyle\lim_{x\to5}f(x)\).'),
      [li(KONT, mt(r'\lim_{x\to5}f(x)=f(5)')),
       li('Sätt in', mt(r'f(5)=4\cdot5-5^2=20-25=-5'))],
      r'\(\displaystyle\lim_{x\to5}f(x)=-5\)', 'För en kontinuerlig funktion är gränsvärdet lika med funktionsvärdet.', -5)

    K(FG, 1, p('Ett gym tar 300 kr i månaden för högst 10 besök. Den som tränar fler än 10 gånger betalar 450 kr för månaden.')
      + p('Hur stort hopp gör månadskostnaden när antalet besök går från 10 till 11?'),
      [li(r'Kostnaden är inte kontinuerlig: \(\lim\limits_{x\to a^-}K\ne\lim\limits_{x\to a^+}K\) vid gränsen',
          p('Med 10 besök kostar det 300 kr, med 11 besök 450 kr.')),
       li('Hoppets storlek', mt(r'450-300=150'))],
      'Kostnaden hoppar 150 kr.', 'Vad kostar 10 besök och vad kostar 11 besök?', 150, enhet='kr', formaga=('begrepp', 'modellering'))

    s = fig([(lambda x: x * x / 2 + 2, -3, 2)], -3, 2, -1, 7,
            'En parabel med lägsta punkt i (0, 2). I x = −1 finns en ring i (−1; 2,5), och den fyllda punkten (−1, 5) hör till grafen.',
            ringar=[(-1, 2.5)], fyllda=[(-1, 5)], W=320, H_=300)
    K(FG, 1, p(r'Figuren visar grafen till funktionen \(f\). ' + RING) + s
      + p(r'Man vill flytta den fyllda punkten så att \(f\) blir kontinuerlig vid \(x=-1\). Vilket värde ska \(f(-1)\) få?'),
      [li(r'Gränsvärdet \(\lim\limits_{x\to-1}f(x)\) är ringens höjd', p(r'Ringen ligger mitt emellan 2 och 3, i \(y=2{,}5\).')),
       li(KONT, mt(r'f(-1)=2{,}5'))],
      r'\(f(-1)=2{,}5\)', 'Var skulle punkten behöva ligga för att fylla hålet i grafen?', 2.5, formaga=('begrepp',))

    K(FP, 1, p(r'För funktionen \(f\) gäller att \(f(x)=k\) för \(x\lt1\) och \(f(x)=2x+6\) för \(x\ge1\).')
      + p(r'Bestäm \(k\) så att funktionen blir kontinuerlig vid \(x=1\).'),
      [li(VH, p(r'Från höger: \(\lim\limits_{x\to1^+}(2x+6)=8\). Från vänster är \(f(x)=k\).')),
       li('Sätt dem lika', mt(r'k=8'))],
      r'\(k=8\)', 'Vilket värde har 2x + 6 när x = 1?', 8)

    # ================================================================== nivå 2
    nara(lim(lambda x: (x * x + 4 * x - 21) / (x - 3), 3), 10)
    K(FP, 2, p(r'För \(x\ne3\) är \(f(x)=\dfrac{x^2+4x-21}{x-3}\). Vilket värde ska \(f(3)\) få för att funktionen ska bli kontinuerlig?'),
      [li(r'Täljaren är noll för \(x=3\), så \((x-3)\) är en faktor', mt(r'x^2+4x-21=(x-3)(x+7)')),
       li(FAK, mt(r'\frac{(x-3)(x+7)}{x-3}=x+7')),
       li(KONT, mt(r'f(3)=\lim_{x\to3}(x+7)=10'))],
      r'\(f(3)=10\)', 'Sätt in x = 3 i täljaren. Vad säger det om en faktor?', 10)

    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax-2\) för \(x\lt-1\) och \(f(x)=x^2+6\) för \(x\ge-1\).')
      + p(r'Bestäm \(a\) så att funktionen blir kontinuerlig vid \(x=-1\).'),
      [li(VH, al(r'\lim_{x\to-1^-}(ax-2)=-a-2', r'\lim_{x\to-1^+}(x^2+6)=1+6=7')),
       li('Sätt dem lika', al(r'-a-2=7', r'a=-9'))],
      r'\(a=-9\)', 'Sätt in x = −1 i båda uttrycken. Tänk på tecknet framför a.', -9)

    K(FP, 2, p(r'En kommun tar betalt för vatten. Kostnaden är \(8x\) kronor för \(x\le100\) m³ och \(6x+c\) kronor för \(x\gt100\) m³.')
      + p(r'Bestäm \(c\) så att kostnaden inte gör något hopp vid 100 m³.'),
      [li(VH, al(r'8\cdot100=800', r'6\cdot100+c=600+c')),
       li('Sätt dem lika', al(r'600+c=800', r'c=200')),
       li('Tolkning', p('Över 100 m³ kostar varje extra kubikmeter 6 kr i stället för 8 kr.'))],
      r'\(c=200\)', 'Båda uttrycken ska ge samma kostnad för exakt 100 m³.', 200, formaga=('procedur', 'modellering'))

    s = fig([(lambda x: 0.5 * x + 2, -3.6, -2.04), (lambda x: 0.5 * x + 2, -1.96, 2.96), (lambda x: x - 3, 3, 5)], -4, 5, -2, 4,
            'Grafen har ett hål i (−2, 1) utan någon fylld punkt. Vid x = 3 slutar en linje i en ring i (3; 3,5) och nästa del börjar i den fyllda punkten (3, 0).',
            ringar=[(-2, 1), (3, 3.5)], fyllda=[(3, 0)], W=380, H_=260)
    K(FG, 2, p(r'Figuren visar grafen till funktionen \(f\). Ofyllda ringar hör inte till grafen, men fyllda punkter gör det.') + s
      + p(r'För vilka \(x\) är \(f\) inte kontinuerlig?'),
      [li(KONT, p('Undersök varje ställe där grafen har en ring.')),
       li(r'\(x=-2\)', p(r'Där finns ett hål och ingen fylld punkt, så \(f(-2)\) finns inte.')),
       li(r'\(x=3\)', p(r'Grafen hoppar från höjden 3,5 till 0, så \(\lim\limits_{x\to3}f(x)\) finns inte.'))],
      r'\(f\) är inte kontinuerlig för \(x=-2\) och \(x=3\).', 'Leta efter hål och hopp i grafen.', [-2, 3], mangd='x',
      formaga=('begrepp',))

    nara(lim(lambda x: (x * x - x - 6) / (x * x - 9), 3), 5 / 6)
    K(FP, 2, p(r'Funktionen \(f(x)=\dfrac{x^2-x-6}{x^2-9}\) är inte definierad för \(x=3\).')
      + p(r'Vilket värde ska \(f(3)\) få för att \(f\) ska bli kontinuerlig vid \(x=3\)?'),
      [li(r'Faktorisera: båda är noll för \(x=3\)', al(r'x^2-x-6=(x-3)(x+2)', r'x^2-9=(x-3)(x+3)')),
       li(FAK, mt(r'\frac{(x-3)(x+2)}{(x-3)(x+3)}=\frac{x+2}{x+3}')),
       li(KONT, mt(r'f(3)=\frac{3+2}{3+3}=\frac56\approx0{,}83'))],
      r'\(f(3)=\frac56\approx0{,}83\)', 'Både täljare och nämnare har faktorn (x − 3). Faktorisera båda.', 5 / 6, tol=0.005)

    nara(20 + 3 * 5, 45 - 2 * 5)
    K(FP, 2, p(r'Temperaturen i en ugn ökar först och sjunker sedan. Efter \(t\) minuter är temperaturen \(T(t)=20+3t\) °C för \(0\le t\le5\) och \(T(t)=a-2t\) °C för \(t\gt5\).')
      + p(r'Temperaturen ändras utan hopp. Bestäm \(a\).'),
      [li(r'Inget hopp: \(\lim\limits_{t\to5^-}T(t)=\lim\limits_{t\to5^+}T(t)\)', al(r'20+3\cdot5=35', r'a-2\cdot5=a-10')),
       li('Sätt dem lika', al(r'a-10=35', r'a=45'))],
      r'\(a=45\)', 'Båda uttrycken ska ge samma temperatur när t = 5.', 45, formaga=('procedur', 'modellering'))

    K(FG, 2, p(r'Vilken av funktionerna är inte kontinuerlig vid \(x=0\)?'),
      [li(KONT, p(r'Polynom, exponentialfunktioner och \(\sqrt{x+1}\) är definierade och utan hopp kring \(x=0\).')),
       li(r'\(\dfrac1x\) är inte definierad för \(x=0\)', p(r'\(f(0)\) finns inte, och grafen går mot \(\pm\infty\) på var sin sida.'))],
      r'\(f(x)=\dfrac1x\) är inte kontinuerlig vid \(x=0\).', 'Finns funktionsvärdet för x = 0 i varje fall?', r'\(f(x)=\dfrac1x\)',
      alt=[(r'\(f(x)=x^2\)', 'Ett polynom är kontinuerligt för alla x.'), (r'\(f(x)=\dfrac1x\)', None),
           (r'\(f(x)=\sqrt{x+1}\)', 'Roten är definierad när x + 1 ≥ 0, och x = 0 ligger mitt i det området.'),
           (r'\(f(x)=2^x\)', 'En exponentialfunktion är kontinuerlig för alla x.')], formaga=('begrepp',))

    s = fig([(lambda x: 3.5 - 0.25 * x, -2, 1.96), (lambda x: 0.5 * x - 2.5, 2, 4.6)], -2, 5, -3, 5,
            'Grafen består av två linjer. Den vänstra slutar i en ring i (2, 3). Den högra börjar i den fyllda punkten (2; −1,5).',
            ringar=[(2, 3)], fyllda=[(2, -1.5)])
    K(FG, 2, p(r'Figuren visar grafen till funktionen \(f\). ' + RING) + s
      + p(r'Bestäm högergränsvärdet \(\displaystyle\lim_{x\to2^+}f(x)\).'),
      [li(r'Högergränsvärdet \(\lim\limits_{x\to2^+}f(x)\): följ grafen från höger mot \(x=2\)',
          p(r'Den högra linjen börjar i den fyllda punkten, mitt emellan −1 och −2, i \(y=-1{,}5\).')),
       li('Från vänster är grafen på väg mot ringen i (2, 3)', p(r'Gränsvärdena från vänster och höger är olika, så \(f\) gör ett hopp vid \(x=2\).'))],
      r'\(\displaystyle\lim_{x\to2^+}f(x)=-1{,}5\)', 'Följ den högra delen av grafen mot x = 2. Var börjar den?', -1.5,
      formaga=('begrepp',))

    nara(9 * 0.375, 3 + 0.375)
    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=kx^2\) för \(x\lt3\) och \(f(x)=x+k\) för \(x\ge3\).')
      + p(r'Bestäm \(k\) så att funktionen blir kontinuerlig vid \(x=3\).'),
      [li(VH, al(r'\lim_{x\to3^-}kx^2=9k', r'\lim_{x\to3^+}(x+k)=3+k')),
       li('Sätt dem lika', al(r'9k=3+k', r'8k=3', r'k=\frac38=0{,}375'))],
      r'\(k=\frac38=0{,}375\)', 'Båda uttrycken innehåller k. Sätt in x = 3 i båda och lös ekvationen.', 0.375)

    nara((2 * 2 + 14) - (2 * 2 + 1), 13)
    K(FG, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+1\) för \(x\lt2\) och \(f(x)=2x+14\) för \(x\ge2\).')
      + p(r'Grafen gör ett hopp vid \(x=2\). Hur stort är hoppet?'),
      [li(r'Jämför \(\lim\limits_{x\to2^-}f(x)\) och \(\lim\limits_{x\to2^+}f(x)\)', al(r'\lim_{x\to2^-}(x^2+1)=5', r'\lim_{x\to2^+}(2x+14)=18')),
       li('Hoppets storlek', mt(r'18-5=13'))],
      'Hoppet är 13.', 'Räkna ut vilken höjd grafen har strax till vänster och strax till höger om x = 2.', 13)

    # ================================================================== nivå 3
    nara(lim(lambda x: (x * x + 3 * x - 10) / (x - 2), 2), 7)
    ordnad(K(FP, 3, p(r'För \(x\ne2\) är \(f(x)=\dfrac{x^2+ax-10}{x-2}\), där \(a\) är en konstant.')
             + p(r'Bestäm \(a\) så att man kan välja \(f(2)\) och få en kontinuerlig funktion. Vilket värde ska \(f(2)\) då ha?'),
             [li(r'Nämnaren är noll för \(x=2\), så täljaren måste också vara det', al(r'4+2a-10=0', r'a=3')),
              li(FAK, mt(r'\frac{x^2+3x-10}{x-2}=\frac{(x-2)(x+5)}{x-2}=x+5')),
              li(KONT, mt(r'f(2)=2+5=7'))],
             r'\(a=3\) och \(f(2)=7\)', 'För att (x − 2) ska kunna förkortas bort måste täljaren vara noll när x = 2.', [3, 7],
             formaga=('procedur', 'problemlösning')), [3, 7], ['a', 'f(2)'])

    ordnad(K(FP, 3, p(r'För funktionen \(f\) gäller att \[f(x)=\begin{cases}2x+5,&x\lt-1\\ax+b,&-1\le x\le2\\x^2+2,&x\gt2.\end{cases}\]')
             + p(r'Bestäm \(a\) och \(b\) så att \(f\) är kontinuerlig både vid \(x=-1\) och vid \(x=2\).'),
             [li(VH + r' vid \(x=-1\)', al(r'2\cdot(-1)+5=3', r'-a+b=3')),
              li(VH + r' vid \(x=2\)', al(r'2^2+2=6', r'2a+b=6')),
              li('Lös ekvationssystemet', al(r'(2a+b)-(-a+b)=6-3', r'3a=3,\quad a=1', r'b=3+a=4'))],
             r'\(a=1\) och \(b=4\)', 'Skriv ett villkor för varje skarv. Då får du två ekvationer med a och b.', [1, 4],
             formaga=('procedur', 'problemlösning')), [1, 4], ['a', 'b'])

    nara(2 * 9, 12 * 3 - 18)
    K(FP, 3, p(r'En bil kör iväg från ett rödljus. Sträckan efter \(t\) sekunder är \(s(t)=2t^2\) meter för \(0\le t\le3\) och \(s(t)=12t+b\) meter för \(t\gt3\).')
      + p(r'Bilen kan inte hoppa, så \(s\) är kontinuerlig. Bestäm \(b\).'),
      [li(r'Kontinuerlig vid \(t=3\): \(\lim\limits_{t\to3^-}s(t)=\lim\limits_{t\to3^+}s(t)\)', al(r'2\cdot3^2=18', r'12\cdot3+b=36+b')),
       li('Sätt dem lika', al(r'36+b=18', r'b=-18'))],
      r'\(b=-18\)', 'Hur långt har bilen kört efter 3 sekunder enligt det första uttrycket?', -18, formaga=('procedur', 'modellering'))

    f = lambda x: x ** 3 + x - 3  # noqa: E731
    lo, hi = 1.0, 2.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    nara(lo, 1.2134, 1e-4)
    K(FG, 3, p(r'Funktionen \(f(x)=x^3+x-3\) är kontinuerlig. Det gäller att \(f(1)=-1\) och \(f(2)=7\).')
      + p(r'Förklara varför ekvationen \(f(x)=0\) har en lösning mellan 1 och 2, och bestäm lösningen med räknare eller grafritande verktyg.'),
      [li(r'En kontinuerlig funktion kan inte byta tecken utan att passera noll: \(f(1)\lt0\lt f(2)\)',
          p('Grafen går utan hopp från −1 till 7, så den måste skära x-axeln någonstans mellan x = 1 och x = 2.')),
       li('Ringa in nollstället', p('f(1,2) ≈ −0,07 och f(1,3) ≈ 0,50, så lösningen ligger mellan 1,2 och 1,3. Med räknarens nollställesfunktion:'),
          mt(r'x\approx1{,}213'))],
      r'\(x\approx1{,}21\)', 'Byter f tecken mellan x = 1 och x = 2? Pröva sedan x = 1,2 och x = 1,3.', round(lo, 3), tol=0.01, mr=True,
      formaga=('resonemang', 'procedur'))

    K(FG, 3, p(r'Funktionen \(f\) är kontinuerlig för \(0\le x\le4\). Det gäller att \(f(0)=3\), \(f(2)=-1\) och \(f(4)=3\).')
      + p('Vilket påstående stämmer säkert?'),
      [li(r'En kontinuerlig funktion passerar alla värden mellan \(f(a)\) och \(f(b)\)',
          p('Mellan x = 0 och x = 2 går funktionen från 3 till −1, så den passerar 0. Mellan x = 2 och x = 4 går den från −1 till 3 och passerar 0 igen.')),
       li('Minst två nollställen', p(r'Ekvationen \(f(x)=0\) har därför minst två lösningar i intervallet. Mer än så går inte att säga säkert.'))],
      r'Ekvationen \(f(x)=0\) har minst två lösningar i intervallet.', 'Rita en kurva utan hopp genom punkterna (0, 3), (2, −1) och (4, 3).',
      r'Ekvationen \(f(x)=0\) har minst två lösningar i intervallet',
      alt=[(r'Ekvationen \(f(x)=0\) har exakt två lösningar', 'Kurvan kan vända flera gånger. Det går bara att säga att det finns minst två.'),
           (r'Ekvationen \(f(x)=0\) har minst två lösningar i intervallet', None),
           (r'Det minsta värdet av \(f\) är \(-1\)', 'Funktionen kan gå längre ned än −1 mellan mätpunkterna.'),
           (r'\(f(1)=1\)', 'Värdet i x = 1 är inte känt. Det kan vara vad som helst mellan punkterna.')],
      formaga=('resonemang',))

    # ================================================================== nivå 4
    nara(lim(lambda x: (x * x + 3 * x - 4) / (x - 1), 1), 5)
    ordnad(K(FP, 4, p(r'För \(x\ne1\) är \(f(x)=\dfrac{x^2+ax+b}{x-1}\), där \(a\) och \(b\) är konstanter. Funktionen blir kontinuerlig om man sätter \(f(1)=5\).')
             + p(r'Bestäm \(a\) och \(b\).'),
             [li(r'Täljaren måste vara noll för \(x=1\): \(x^2+ax+b=(x-1)(x+c)\)', mt(r'(x-1)(x+c)=x^2+(c-1)x-c')),
              li(FAK, mt(r'\frac{(x-1)(x+c)}{x-1}=x+c\to1+c')),
              li(KONT, al(r'1+c=5', r'c=4')),
              li('Jämför koefficienterna', al(r'a=c-1=3', r'b=-c=-4')),
              li('Kontroll', mt(r'\frac{x^2+3x-4}{x-1}=\frac{(x-1)(x+4)}{x-1}=x+4\to5'))],
             r'\(a=3\) och \(b=-4\)', 'Täljaren måste ha faktorn (x − 1). Skriv den som (x − 1)(x + c).', [3, -4],
             formaga=('procedur', 'problemlösning')), [3, -4], ['a', 'b'])

    ordnad(K(FP, 4, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2+1\) för \(x\lt1\) och \(f(x)=bx+3\) för \(x\ge1\). Funktionen är kontinuerlig och \(f(-1)=5\).')
             + p(r'Bestäm \(a\) och \(b\).'),
             [li(r'\(x=-1\) ligger i den vänstra delen', al(r'a\cdot(-1)^2+1=5', r'a=4')),
              li(VH + r' vid \(x=1\)', al(r'4\cdot1^2+1=5', r'b\cdot1+3=b+3')),
              li('Sätt dem lika', al(r'b+3=5', r'b=2'))],
             r'\(a=4\) och \(b=2\)', 'Vilket av uttrycken gäller när x = −1? Använd sedan skarven vid x = 1.', [4, 2],
             formaga=('procedur', 'problemlösning')), [4, 2], ['a', 'b'])

    K(FP, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\) för \(x\lt c\) och \(f(x)=5x-6\) för \(x\ge c\), där \(c\) är en konstant.')
      + p(r'Bestäm alla värden på \(c\) som gör funktionen kontinuerlig.'),
      [li(VH + r' vid \(x=c\)', al(r'\lim_{x\to c^-}x^2=c^2', r'\lim_{x\to c^+}(5x-6)=5c-6')),
       li('Sätt dem lika och lös med pq-formeln', al(r'c^2-5c+6=0', r'c=\frac52\pm\sqrt{\frac{25}{4}-6}=\frac52\pm\frac12')),
       li('Båda värdena fungerar', p(r'\(c=2\) eller \(c=3\). Det är där parabeln och linjen skär varandra.'))],
      r'\(c=2\) eller \(c=3\)', 'Skarven ligger vid x = c. Sätt in x = c i båda uttrycken.', [2, 3], mangd='c',
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 5
    nara(lim(lambda x: (math.sqrt(x + 3) - 2) / (x - 1), 1), 0.25)
    ordnad(K(FP, 5, p(r'För \(x\ne1\) är \(f(x)=\dfrac{\sqrt{x+a}-2}{x-1}\), där \(a\) är en konstant.')
             + p(r'Bestäm \(a\) så att man kan välja \(f(1)\) och få en kontinuerlig funktion. Vilket värde ska \(f(1)\) då ha?'),
             [li(r'Nämnaren går mot 0, så täljaren måste också göra det', al(r'\sqrt{1+a}-2=0', r'1+a=4', r'a=3')),
              li(r'Konjugatregeln: \((a-b)(a+b)=a^2-b^2\)',
                 mt(r'\frac{\sqrt{x+3}-2}{x-1}\cdot\frac{\sqrt{x+3}+2}{\sqrt{x+3}+2}=\frac{x+3-4}{(x-1)(\sqrt{x+3}+2)}')),
              li('Förkorta och låt x gå mot 1', mt(r'\frac{1}{\sqrt{x+3}+2}\to\frac1{2+2}=0{,}25')),
              li(KONT, mt(r'f(1)=0{,}25'))],
             r'\(a=3\) och \(f(1)=0{,}25\)', 'Vad måste täljaren vara när x = 1? Förläng sedan med konjugatet till täljaren.', [3, 0.25],
             formaga=('problemlösning', 'resonemang')), [3, 0.25], ['a', 'f(1)'])

    a = 1.5
    nara(3 * a * a, 6.75)
    K(FP, 5, p(r'För \(x\ne a\) är \(f(x)=\dfrac{x^3-a^3}{x-a}\), där \(a\gt0\) är en konstant, och \(f(a)=6{,}75\).')
      + p(r'Bestäm \(a\) så att funktionen blir kontinuerlig.'),
      [li(r'Faktorisera: \(x^3-a^3=(x-a)(x^2+ax+a^2)\)', p('Kontroll: multiplicera ihop, så tar alla termer utom x³ och −a³ ut varandra.')),
       li(FAK, mt(r'\frac{(x-a)(x^2+ax+a^2)}{x-a}=x^2+ax+a^2\to a^2+a^2+a^2=3a^2')),
       li(KONT, al(r'3a^2=6{,}75', r'a^2=2{,}25', r'a=1{,}5\quad(a\gt0)'))],
      r'\(a=1{,}5\)', 'Täljaren är noll när x = a, så den har faktorn (x − a). Vilken andragradsfaktor ger x³ − a³ när den multipliceras med (x − a)?', 1.5,
      formaga=('problemlösning', 'resonemang'))


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
