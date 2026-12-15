r"""Påfyllnad Ma3c gransvarde, tredje omgången (15 december 2026), omgång 53 i den löpande påfyllnaden.

Användaren 2026-12-15: ”ska vi kanske lägga till lite fler uppgifter i ma3 på gränsvärde, sekanter och tangenter”.
Området hade 126 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
ensidiga gränsvärden i en graf med språng, gränsvärden ur två grafer, insättning, tabeller nära en punkt,
faktorisering och förkortning (även tredjegradsuttryck), rötter, liknämnighet, gränsvärden när x växer (rationella
uttryck, ugn, begagnat pris, koldioxid i ett klassrum, ränta som läggs till allt oftare, fotosyntes), begreppsfrågor
med flerval, parametrar som gör gränsvärdet ändligt, och två uppgifter på nivå 5 (rot minus linje med två okända och
upprepade doser utan given formel). Inga svar upprepar ett annat kort i området. Logg:
agent/MA3_GRANSVARDE_3_2026-12-15.md.

  python tools/bygg-ma3-gransvarde-3-2026-12-15.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, ordnad  # noqa: E402
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('gransvarde', 1, ['1b', '1c'], 'ma3 gransvarde 3 2026-12-15', fil='uppgiftermato1.js')
K = G.K
FB, FO, FP = 'Beräkna gränsvärden', 'Gränsvärden när x växer obegränsat och i modeller', 'Gränsvärden med parameter'
INS = r'Ett polynom är kontinuerligt: \(\lim\limits_{x\to a}f(x)=f(a)\)'
KVOT = r'Nämnaren är inte noll, så sätt in direkt: \(\lim\limits_{x\to a}\dfrac{p(x)}{q(x)}=\dfrac{p(a)}{q(a)}\)'
FAK = r'Faktorisera och förkorta: \(\dfrac{(x-a)\,g(x)}{x-a}=g(x)\) för \(x\ne a\)'
OO = r'Dividera med högsta potensen av \(x\): \(\dfrac{c}{x}\to0\) när \(x\to\infty\)'
EXP = r'\(e^{-kt}\to0\) när \(t\to\infty\), om \(k>0\)'
KONJ = r'Konjugatregeln: \((a-b)(a+b)=a^2-b^2\)'
TILLX = r'Ett tal delat med ett allt större tal går mot noll: \(\dfrac{c}{x}\to0\) när \(x\to\infty\)'
ENS = r'Gränsvärdet finns när \(\lim\limits_{x\to a^-}f(x)=\lim\limits_{x\to a^+}f(x)\)'


def tab(rubrik, xs, ys, xnamn=r'\(x\)'):
    c = 'text-align:center'
    huvud = ''.join(f'<th scope="col" style="{c}">{x}</th>' for x in xs)
    rad = ''.join(f'<td style="{c};white-space:nowrap">{y}</td>' for y in ys)
    return (f'<table class="data" style="width:100%;max-width:460px"><thead><tr><th scope="col" style="{c}">{xnamn}</th>{huvud}</tr>'
            f'</thead><tbody><tr><td style="{c};white-space:nowrap">{rubrik}</td>{rad}</tr></tbody></table>')


def kom(v, d):
    s = f'{v:,.{d}f}'.replace(',', ' ').replace('.', ',').replace('-', '−')
    return s


def lim(f, a, h=1e-6):
    return (f(a - h) + f(a + h)) / 2


def nara(a, b, e=1e-6):
    assert abs(a - b) < e, (a, b)


def ring(svg, P, x, y, color=BLA):
    r = f'<circle cx="{P.X(x):.1f}" cy="{P.Y(y):.1f}" r="5" fill="#ffffff" stroke="{color}" stroke-width="2.2"/>'
    i = svg.rindex('</svg>')
    return svg[:i] + r + svg[i:]


def bygg():
    # ================================================================== nivå 1
    v = lambda x: x + 1  # noqa: E731
    h = lambda x: 0.5 * x - 3.5  # noqa: E731
    nara(h(2), -2.5)
    svg = gr([(v, BLA, -2, 1.95), (h, BLA, 2.05, 6.5)], -2, 6.5, -4, 5, range(-2, 7), range(-4, 6),
             'Grafen till f består av två räta linjer. Till vänster om x = 2 går linjen mot en ofylld ring i (2, 3). '
             'Till höger om x = 2 går linjen genom (3, −2) och (5, −1) mot en ofylld ring i (2; −2,5). Den fyllda punkten (2, 1) hör till grafen.',
             punkter=[(2, 1, '', 0, 0, 'start')], texter=[(-1.15, 4.5, 'y = f(x)', BLA)], W=380, H=320)
    P = H.Plot(-2, 6.5, -4, 5, W=380, H=320, ml=46)
    svg = ring(ring(svg, P, 2, 3), P, 2, -2.5)
    K(FB, 1, p(r'Figuren visar grafen till funktionen \(f\). De ofyllda ringarna hör inte till grafen, men den fyllda punkten gör det.')
      + svg + p(r'Bestäm högergränsvärdet \(\displaystyle\lim_{x\to2^+}f(x)\).'),
      [li(r'Högergränsvärdet \(\lim\limits_{x\to2^+}f(x)\) är det \(y\)-värde grafen närmar sig när \(x\) kommer till 2 från höger',
          p(r'Till höger om 2 följer man den nedre linjen. Den går genom \((3,\,-2)\) och \((5,\,-1)\) och stiger 0,5 per steg i \(x\).')),
       li('Följ linjen ett steg åt vänster från (3, −2)', p(r'När \(x\) minskar med 1 minskar \(y\) med 0,5. Linjen når ringen i \((2;\,-2{,}5)\).')),
       li('Den fyllda punkten och den vänstra linjen påverkar inte högergränsvärdet', p(r'De visar att \(f(2)=1\) och att vänstergränsvärdet är 3.'))],
      r'\(\displaystyle\lim_{x\to2^+}f(x)=-2{,}5\)', 'Från höger betyder att du följer grafen från x-värden större än 2. Var hamnar du?',
      -2.5, formaga=('begrepp',))

    nara(lim(lambda x: x ** 3 + 2 * x, 3), 33)
    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to3}\,(x^3+2x)\).'),
      [li(INS, mt(r'\lim_{x\to3}(x^3+2x)=3^3+2\cdot3=27+6=33'))],
      r'\(\displaystyle\lim_{x\to3}(x^3+2x)=33\)', 'Uttrycket är ett polynom, så du kan sätta in x = 3. Vad är 3³?', 33)

    g = lambda x: (x ** 3 - 8) / (5 * (x - 2))  # noqa: E731
    xs = (1.9, 1.99, 1.999, 2.001, 2.01, 2.1)
    vs = [round(g(x), 4) for x in xs]
    assert vs == [2.282, 2.388, 2.3988, 2.4012, 2.412, 2.522], vs
    nara(lim(g, 2), 2.4)
    K(FB, 1, p(r'Funktionen \(f\) är inte definierad för \(x=2\). Tabellen visar några värden nära 2.')
      + tab(r'\(f(x)\)', ['1,9', '1,99', '1,999', '2,001', '2,01', '2,1'], ['2,2820', '2,3880', '2,3988', '2,4012', '2,4120', '2,5220'])
      + p(r'Vilket värde har \(\displaystyle\lim_{x\to2}f(x)\) enligt tabellen?'),
      [li(r'\(\lim\limits_{x\to2}f(x)\) är det tal som \(f(x)\) närmar sig från båda hållen',
          p('Från vänster: 2,2820 → 2,3880 → 2,3988. Från höger: 2,5220 → 2,4120 → 2,4012.')),
       li('Värdena ringar in samma tal', mt(r'\lim_{x\to2}f(x)=2{,}4'))],
      r'\(\displaystyle\lim_{x\to2}f(x)=2{,}4\)', 'Jämför värdena närmast 2 från vänster och från höger. Vilket tal ligger mitt emellan?',
      2.4, formaga=('begrepp',))

    nara((6e7 + 1) / 5e7, 1.2, 1e-6)
    K(FO, 1, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\frac{6x+1}{5x}\).'),
      [li(r'Dela upp bråket: \(\dfrac{a+b}{c}=\dfrac ac+\dfrac bc\)', mt(r'\frac{6x+1}{5x}=\frac{6x}{5x}+\frac{1}{5x}=1{,}2+\frac{1}{5x}')),
       li(TILLX, mt(r'\lim_{x\to\infty}\left(1{,}2+\frac{1}{5x}\right)=1{,}2+0=1{,}2'))],
      r'\(\displaystyle\lim_{x\to\infty}\frac{6x+1}{5x}=1{,}2\)', 'Dela upp bråket i två bråk. Vad händer med 1/(5x) när x är mycket stort?', 1.2)

    K(FO, 1, p(r'En ugn sätts på. Temperaturen i ugnen är \(T(t)=220-200e^{-0{,}1t}\) °C, där \(t\) är tiden i minuter.')
      + p('Vilken temperatur närmar sig ugnen?'),
      [li(EXP, mt(r'200e^{-0{,}1t}\to0')),
       li('Gränsvärdet', mt(r'\lim_{t\to\infty}T(t)=220-0=220')),
       li('Tolkning', p('Ugnen värms upp mot 220 °C, den temperatur som den är inställd på.'))],
      'Temperaturen närmar sig 220 °C.', 'Vad händer med e upphöjt till ett allt mer negativt tal?', 220, enhet='°C',
      formaga=('procedur', 'modellering'))

    K(FB, 1, p(r'För en funktion \(f\) gäller att \(\displaystyle\lim_{x\to1^-}f(x)=3\) och \(\displaystyle\lim_{x\to1^+}f(x)=5\).')
      + p(r'Vad gäller för \(\displaystyle\lim_{x\to1}f(x)\)?'),
      [li(ENS, p('Här närmar sig f(x) talet 3 från vänster men talet 5 från höger.')),
       li('De ensidiga gränsvärdena är olika', p(r'Då finns det inget tal som \(f(x)\) närmar sig från båda hållen, och \(\lim\limits_{x\to1}f(x)\) finns inte.'))],
      'Gränsvärdet finns inte.', 'Kommer f(x) nära samma tal från båda hållen?', 'Gränsvärdet finns inte',
      alt=[('Gränsvärdet är 4', 'Man tar inte medelvärdet. Gränsvärdet finns bara om vänster- och högergränsvärdet är lika.'),
           ('Gränsvärdet finns inte', None),
           ('Gränsvärdet är 5', 'Från vänster närmar sig f(x) talet 3, så högergränsvärdet räcker inte.'),
           (r'Gränsvärdet är lika med \(f(1)\)', 'Värdet f(1) säger inget om vad f(x) närmar sig, och de ensidiga gränsvärdena är olika.')],
      formaga=('begrepp',))

    nara(lim(lambda x: (2 * x * x + 17 * x) / x, 0), 17)
    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to0}\frac{2x^2+17x}{x}\).'),
      [li(r'Bryt ut \(x\) och förkorta: \(\dfrac{x(2x+17)}{x}=2x+17\) för \(x\ne0\)', mt(r'\frac{2x^2+17x}{x}=2x+17')),
       li(INS, mt(r'\lim_{x\to0}(2x+17)=0+17=17'))],
      r'\(\displaystyle\lim_{x\to0}\frac{2x^2+17x}{x}=17\)', 'Insättning ger 0/0. Båda termerna i täljaren innehåller x.', 17)

    K(FO, 1, p(r'En ny elsparkcykel kostar 8 000 kr. Priset på en begagnad sparkcykel som är \(t\) år gammal är \(P(t)=1\,500+6\,500\cdot0{,}8^t\) kronor.')
      + p('Vilket pris närmar sig modellen när sparkcykeln blir mycket gammal?'),
      [li(r'\(0{,}8^t\to0\) när \(t\to\infty\), eftersom \(0\lt0{,}8\lt1\)', p('Talet blir 20 % mindre för varje år.')),
       li('Gränsvärdet', mt(r'\lim_{t\to\infty}P(t)=1\,500+6\,500\cdot0=1\,500')),
       li('Tolkning', p('Enligt modellen sjunker priset mot 1 500 kr men blir aldrig lägre.'))],
      'Priset närmar sig 1 500 kr.', 'Vad händer med 0,8ᵗ när t blir stort? Pröva t = 10 och t = 30.', 1500, enhet='kr',
      formaga=('procedur', 'modellering'))

    nara(lim(lambda x: 5 ** x - 3 * x, 2), 19)
    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to2}\,(5^x-3x)\).'),
      [li(r'Exponentialfunktioner och polynom är kontinuerliga: \(\lim\limits_{x\to a}f(x)=f(a)\)', mt(r'\lim_{x\to2}(5^x-3x)=5^2-3\cdot2=25-6=19'))],
      r'\(\displaystyle\lim_{x\to2}(5^x-3x)=19\)', 'Inget i uttrycket blir odefinierat när x = 2. Sätt in.', 19)

    K(FB, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+1\) för \(x\lt-3\) och \(f(x)=x\) för \(x\ge-3\).')
      + p(r'Beräkna vänstergränsvärdet \(\displaystyle\lim_{x\to-3^-}f(x)\).'),
      [li(r'Vänstergränsvärdet \(\lim\limits_{x\to-3^-}\) använder uttrycket för \(x\lt-3\)', p(r'Till vänster om \(-3\) gäller \(f(x)=x^3+1\).')),
       li(INS, mt(r'\lim_{x\to-3^-}(x^3+1)=(-3)^3+1=-27+1=-26'))],
      r'\(\displaystyle\lim_{x\to-3^-}f(x)=-26\)', 'Från vänster betyder x-värden som är lite mindre än −3. Vilket uttryck gäller där?', -26)

    K(FO, 1, p(r'Vilket påstående om \(\displaystyle\lim_{x\to\infty}\left(2+\frac3x\right)\) stämmer?'),
      [li(TILLX, p(r'\(\dfrac3x\) blir allt mindre men är alltid positivt när \(x>0\).')),
       li('Gränsvärdet', mt(r'\lim_{x\to\infty}\left(2+\frac3x\right)=2'),
          p('Uttrycket kommer allt närmare 2, men det blir aldrig exakt 2.'))],
      'Uttrycket kommer allt närmare 2 när x växer.', 'Vad händer med 3/x när x är 1 000 eller 1 000 000? Blir det någonsin exakt noll?',
      'Uttrycket kommer allt närmare 2 när x växer',
      alt=[('Gränsvärdet är 5', 'När x växer går 3/x mot noll, inte mot 3.'),
           ('Uttrycket blir exakt 2 när x är tillräckligt stort', 'Termen 3/x blir aldrig exakt noll, men den kommer hur nära noll som helst.'),
           ('Uttrycket kommer allt närmare 2 när x växer', None),
           ('Gränsvärdet finns inte eftersom x aldrig blir oändligt', 'Gränsvärdet beskriver vad uttrycket närmar sig. Det går att ange fast x aldrig når något slut.')],
      formaga=('begrepp',))

    nara(lim(lambda x: (x * x + 1) / (x * x - 1), 2), 5 / 3)
    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to2}\frac{x^2+1}{x^2-1}\).'),
      [li(KVOT, mt(r'\frac{2^2+1}{2^2-1}=\frac{5}{3}\approx1{,}67'))],
      r'\(\displaystyle\lim_{x\to2}\frac{x^2+1}{x^2-1}=\frac53\approx1{,}67\)', 'Blir nämnaren noll när x = 2? Om inte kan du sätta in direkt.',
      5 / 3, tol=0.01)

    # ================================================================== nivå 2
    nara(lim(lambda x: (x * x - x - 42) / (x + 6), -6), -13)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to-6}\frac{x^2-x-42}{x+6}\).'),
      [li(r'Täljaren är noll när \(x=-6\), så \((x+6)\) är en faktor: \(x^2-x-42=(x+6)(x-7)\)',
          p(r'Kontroll: \((x+6)(x-7)=x^2-7x+6x-42=x^2-x-42\)')),
       li(FAK, mt(r'\frac{(x+6)(x-7)}{x+6}=x-7')),
       li(INS, mt(r'\lim_{x\to-6}(x-7)=-6-7=-13'))],
      r'\(\displaystyle\lim_{x\to-6}\frac{x^2-x-42}{x+6}=-13\)', 'Insättning ger 0/0. Vilka två tal har produkten −42 och summan −1?', -13)

    nara(lim(lambda x: (x * x - 1) / (x * x + 3 * x - 4), 1), 0.4)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to1}\frac{x^2-1}{x^2+3x-4}\).'),
      [li('Både täljare och nämnare är noll när x = 1, så båda har faktorn (x − 1)',
          al(r'x^2-1=(x-1)(x+1)', r'x^2+3x-4=(x-1)(x+4)')),
       li(FAK, mt(r'\frac{(x-1)(x+1)}{(x-1)(x+4)}=\frac{x+1}{x+4}')),
       li('Sätt in x = 1', mt(r'\frac{1+1}{1+4}=\frac25=0{,}4'))],
      r'\(\displaystyle\lim_{x\to1}\frac{x^2-1}{x^2+3x-4}=0{,}4\)', 'Faktorisera både täljaren och nämnaren. Vilken faktor finns i båda?', 0.4)

    nara((3e7 - 7e14) / (2e14 + 5), -3.5, 1e-6)
    K(FO, 2, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\frac{3x-7x^2}{2x^2+5}\).'),
      [li(OO + r', här \(x^2\)', mt(r'\frac{3x-7x^2}{2x^2+5}=\frac{\frac3x-7}{2+\frac5{x^2}}')),
       li('Låt x växa', mt(r'\frac{0-7}{2+0}=-\frac72=-3{,}5'))],
      r'\(\displaystyle\lim_{x\to\infty}\frac{3x-7x^2}{2x^2+5}=-3{,}5\)', 'Vilka termer betyder mest när x är mycket stort? Dividera med x².', -3.5)

    ns = (1, 12, 365, 8760, 525600)
    kv = [1000 * (1 + 1 / n) ** n for n in ns]
    assert [round(x, 2) for x in kv] == [2000.0, 2613.04, 2714.57, 2718.13, 2718.28], kv
    K(FO, 2, p(r'Kim sätter in 1 000 kr på ett konto med 100 % ränta per år, men räntan delas upp och läggs till \(n\) gånger per år. Efter ett år finns \(K(n)=1\,000\left(1+\dfrac1n\right)^n\) kronor på kontot.')
      + tab(r'\(K(n)\) (kr)', ['1', '12', '365', '8 760', '525 600'], ['2 000,00', '2 613,04', '2 714,57', '2 718,13', '2 718,28'], r'\(n\)')
      + p(r'Vilket belopp närmar sig \(K(n)\) när räntan läggs till allt oftare?'),
      [li(r'\(\lim\limits_{n\to\infty}K(n)\) är det belopp tabellens värden närmar sig', p('2 613,04 → 2 714,57 → 2 718,13 → 2 718,28. Ökningen blir allt mindre.')),
       li('Gränsvärdet', mt(r'\lim_{n\to\infty}K(n)\approx2\,718{,}28')),
       li('Tolkning', p(r'Hur ofta räntan än läggs till blir det aldrig mer än cirka 2 718 kr. Beloppet närmar sig \(1\,000\cdot2{,}71828\ldots\) kr. Talet \(2{,}71828\ldots\) kallas \(e\), och det kommer tillbaka när du deriverar exponentialfunktioner.'))],
      'Beloppet närmar sig cirka 2 718 kr.', 'Titta på de sista värdena i tabellen. Hur mycket ändras de?', 2718.28, tol=1, enhet='kr',
      mr=True, formaga=('begrepp', 'modellering'))

    k = -4.75
    nara(16 + 4 * k + 3, 0)
    K(FP, 2, p(r'Bestäm \(k\) så att gränsvärdet \(\displaystyle\lim_{x\to4}\frac{x^2+kx+3}{x-4}\) blir ändligt.'),
      [li(r'Nämnaren går mot 0, så täljaren måste vara 0 för \(x=4\). Då är \((x-4)\) en faktor',
          al(r'4^2+4k+3=0', r'4k=-19', r'k=-4{,}75')),
       li('Kontroll', mt(r'x^2-4{,}75x+3=(x-4)(x-0{,}75)\quad\Rightarrow\quad\frac{(x-4)(x-0{,}75)}{x-4}=x-0{,}75\to3{,}25'))],
      r'\(k=-4{,}75\)', 'Om täljaren inte är noll när x = 4 blir bråket hur stort som helst. Vilket villkor ger det?', -4.75, mr=True)

    f = lambda x: 3 + 0.5 * (x - 1) ** 2  # noqa: E731
    g = lambda x: -0.5 * x - 1  # noqa: E731
    nara(lim(lambda x: f(x) * g(x), 1), -4.5)
    svg = gr([(f, BLA, -2, 0.97), (f, BLA, 1.03, 4), (g, ORA, -2, 4)], -2, 4, -4, 8, range(-2, 5), range(-4, 9),
             'Grafen till f är en kurva med en ofylld ring i (1, 3). Grafen till g är en rät linje genom (−2, 0), (0, −1) och (2, −2).',
             texter=[(-1.2, 7.2, 'y = f(x)', BLA), (3.0, -3.3, 'y = g(x)', ORA)], W=360, H=340)
    P = H.Plot(-2, 4, -4, 8, W=360, H=340, ml=46)
    svg = ring(svg, P, 1, 3)
    K(FB, 2, p(r'Figuren visar graferna till funktionerna \(f\) och \(g\). Funktionen \(f\) är inte definierad för \(x=1\).') + svg
      + p(r'Beräkna \(\displaystyle\lim_{x\to1}\bigl(f(x)\cdot g(x)\bigr)\).'),
      [li('Läs av gränsvärdena var för sig', p(r'\(f(x)\) går mot ringen, så \(\lim\limits_{x\to1}f(x)=3\). Linjen \(g\) går genom \((0,\,-1)\) och \((2,\,-2)\), så \(g(1)=-1{,}5\).')),
       li(r'Gränsvärdet av en produkt: \(\lim\bigl(f(x)\cdot g(x)\bigr)=\lim f(x)\cdot\lim g(x)\)', mt(r'3\cdot(-1{,}5)=-4{,}5'))],
      r'\(\displaystyle\lim_{x\to1}\bigl(f(x)\cdot g(x)\bigr)=-4{,}5\)',
      'Läs av vad f(x) och g(x) närmar sig när x går mot 1, var för sig. Linjen g ligger mitt emellan två rutkryss.', -4.5)

    a = 2.25
    nara(a * 4, 2 + 7)
    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2\) för \(x\lt2\) och \(f(x)=x+7\) för \(x\ge2\).')
      + p(r'Bestäm \(a\) så att \(\displaystyle\lim_{x\to2}f(x)\) finns.'),
      [li(ENS, al(r'\lim_{x\to2^-}ax^2=4a', r'\lim_{x\to2^+}(x+7)=9')),
       li('Sätt dem lika', al(r'4a=9', r'a=2{,}25'))],
      r'\(a=2{,}25\)', 'Räkna ut vänster- och högergränsvärdet. Det ena innehåller a.', 2.25)

    C = lambda t: 400 + 1100 * math.exp(-0.2 * t)  # noqa: E731
    nara(C(0), 1500)
    ordnad(K(FO, 2, p(r'Efter en lektion öppnas fönstren i ett klassrum. Halten koldioxid i luften är \(C(t)=400+1\,100e^{-0{,}2t}\) ppm, där \(t\) är tiden i minuter efter att fönstren öppnades.')
             + p('Hur hög är halten när fönstren öppnas, och vilken halt närmar den sig?'),
             [li(r'När fönstren öppnas är \(t=0\) och \(e^0=1\)', mt(r'C(0)=400+1\,100\cdot1=1\,500')),
              li(EXP, mt(r'\lim_{t\to\infty}C(t)=400+0=400')),
              li('Tolkning', p('Halten sjunker från 1 500 ppm mot 400 ppm, som är en vanlig halt i luften utomhus.'))],
             'Halten är 1 500 ppm från början och närmar sig 400 ppm.', 'Sätt in t = 0. Vad händer sedan med e^(−0,2t) när t växer?',
             [1500, 400], formaga=('procedur', 'modellering')),
           [1500, 400], ['halten när t = 0', 'halten närmar sig'], enhet='ppm')

    nara(lim(lambda x: (x ** 3 + x * x - 12 * x) / (x + 4), -4), 28)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to-4}\frac{x^3+x^2-12x}{x+4}\).'),
      [li(r'Bryt ut \(x\) och faktorisera: \(x^2+x-12=(x+4)(x-3)\)', mt(r'x^3+x^2-12x=x(x^2+x-12)=x(x+4)(x-3)')),
       li(FAK, mt(r'\frac{x(x+4)(x-3)}{x+4}=x(x-3)')),
       li(INS, mt(r'\lim_{x\to-4}x(x-3)=(-4)\cdot(-7)=28'))],
      r'\(\displaystyle\lim_{x\to-4}\frac{x^3+x^2-12x}{x+4}=28\)', 'Bryt först ut x ur täljaren. Kan det som blir kvar faktoriseras med (x + 4)?', 28)

    K(FB, 2, p(r'För funktionerna \(f\) och \(g\) gäller att \(\displaystyle\lim_{x\to2}f(x)=4\) och \(\displaystyle\lim_{x\to2}g(x)=-3\).')
      + p(r'Beräkna \(\displaystyle\lim_{x\to2}\frac{g(x)}{f(x)}\).'),
      [li(r'Gränsvärdet av en kvot: \(\lim\dfrac{g(x)}{f(x)}=\dfrac{\lim g(x)}{\lim f(x)}\) när \(\lim f(x)\ne0\)', mt(r'\frac{-3}{4}=-0{,}75'))],
      r'\(\displaystyle\lim_{x\to2}\frac{g(x)}{f(x)}=-0{,}75\)', 'Ersätt f(x) och g(x) med det de närmar sig. Vilket tal står i nämnaren?', -0.75)

    # ================================================================== nivå 3
    nara(lim(lambda x: (math.sqrt(3 * x + 4) - 4) / (x - 4), 4), 0.375, 1e-5)
    K(FB, 3, p(r'Beräkna \(\displaystyle\lim_{x\to4}\frac{\sqrt{3x+4}-4}{x-4}\).'),
      [li(KONJ + r': förläng med \(\sqrt{3x+4}+4\)', mt(r'\frac{(\sqrt{3x+4}-4)(\sqrt{3x+4}+4)}{(x-4)(\sqrt{3x+4}+4)}=\frac{3x+4-16}{(x-4)(\sqrt{3x+4}+4)}')),
       li(r'Bryt ut 3 i täljaren och förkorta med \((x-4)\)', mt(r'\frac{3(x-4)}{(x-4)(\sqrt{3x+4}+4)}=\frac{3}{\sqrt{3x+4}+4}')),
       li('Sätt in x = 4', mt(r'\frac{3}{\sqrt{16}+4}=\frac38=0{,}375'))],
      r'\(\displaystyle\lim_{x\to4}\frac{\sqrt{3x+4}-4}{x-4}=0{,}375\)', 'Förläng med √(3x + 4) + 4 så att roten försvinner i täljaren.', 0.375)

    nara(lim(lambda x: (x ** 4 - 1) / (x * x + x - 2), 1), 4 / 3)
    K(FB, 3, p(r'Beräkna \(\displaystyle\lim_{x\to1}\frac{x^4-1}{x^2+x-2}\).'),
      [li(KONJ + ' två gånger i täljaren', al(r'x^4-1=(x^2-1)(x^2+1)=(x-1)(x+1)(x^2+1)')),
       li(r'Nämnaren är också noll när \(x=1\)', mt(r'x^2+x-2=(x-1)(x+2)')),
       li(FAK, mt(r'\frac{(x-1)(x+1)(x^2+1)}{(x-1)(x+2)}=\frac{(x+1)(x^2+1)}{x+2}')),
       li('Sätt in x = 1', mt(r'\frac{2\cdot2}{3}=\frac43\approx1{,}33'))],
      r'\(\displaystyle\lim_{x\to1}\frac{x^4-1}{x^2+x-2}=\frac43\approx1{,}33\)', 'Skriv x⁴ − 1 som (x²)² − 1² och använd konjugatregeln.',
      4 / 3, tol=0.01)

    v = lambda L: 18 * L / (L + 250)  # noqa: E731
    nara(v(250), 9)
    ordnad(K(FO, 3, p(r'Hur snabbt ett blad tar upp koldioxid beror på ljusstyrkan \(L\). En modell är \(v(L)=\dfrac{18L}{L+250}\), där \(v\) mäts i mikromol per kvadratmeter och sekund.')
             + p(r'Vilket värde närmar sig \(v\) när ljuset blir allt starkare? Vid vilken ljusstyrka är \(v\) hälften av det värdet?'),
             [li(OO.replace('x', 'L'), mt(r'\frac{18L}{L+250}=\frac{18}{1+\frac{250}{L}}\to\frac{18}{1+0}=18')),
              li('Hälften av 18 är 9', al(r'\frac{18L}{L+250}=9', r'18L=9L+2\,250', r'L=250')),
              li('Tolkning', p('Bladet kan som mest ta upp cirka 18 mikromol per kvadratmeter och sekund. Vid ljusstyrkan 250 når det halva den nivån.'))],
             r'\(v\) närmar sig 18, och \(v=9\) när \(L=250\).', 'Dividera täljare och nämnare med L. Lös sedan ekvationen v(L) = 9.',
             [18, 250], formaga=('procedur', 'modellering')),
           [18, 250], ['v närmar sig', 'ljusstyrkan L'])

    a, b = 3, 8
    nara((a * 1e7 + b) / (1e7 - 2), 3, 1e-5)
    nara(b / (0 - 2), -4)
    ordnad(K(FP, 3, p(r'För konstanterna \(a\) och \(b\) gäller att \(\displaystyle\lim_{x\to\infty}\frac{ax+b}{x-2}=3\) och \(\displaystyle\lim_{x\to0}\frac{ax+b}{x-2}=-4\).')
             + p(r'Bestäm \(a\) och \(b\).'),
             [li(OO, mt(r'\frac{ax+b}{x-2}=\frac{a+\frac bx}{1-\frac2x}\to a')), li('Gränsvärdet när x växer är 3', mt(r'a=3')),
              li(KVOT, mt(r'\lim_{x\to0}\frac{ax+b}{x-2}=\frac{b}{-2}')),
              li('Gränsvärdet när x går mot 0 är −4', al(r'\frac{b}{-2}=-4', r'b=8'))],
             r'\(a=3\) och \(b=8\)', 'När x växer betyder bara termerna med x något. När x går mot 0 kan du sätta in.', [3, 8]),
           [3, 8], ['a', 'b'])

    vf = lambda x: (x * x - 4) / (x - 2)  # noqa: E731
    hf = lambda x: (x * x - 5 * x + 6) / (x - 2)  # noqa: E731
    nara(vf(2 - 1e-7), 4, 1e-5)
    nara(hf(2 + 1e-7), -1, 1e-5)
    ordnad(K(FB, 3, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{x^2-4}{x-2}\) för \(x\lt2\) och \(f(x)=\dfrac{x^2-5x+6}{x-2}\) för \(x\gt2\).')
             + p(r'Beräkna vänster- och högergränsvärdet när \(x\to2\). Finns \(\displaystyle\lim_{x\to2}f(x)\)?'),
             [li(r'Vänster om 2, med konjugatregeln \((a-b)(a+b)=a^2-b^2\)', mt(r'\frac{x^2-4}{x-2}=\frac{(x-2)(x+2)}{x-2}=x+2\to4')),
              li(r'Höger om 2: \(x^2-5x+6=(x-2)(x-3)\)', mt(r'\frac{(x-2)(x-3)}{x-2}=x-3\to-1')),
              li(ENS, p(r'Här är \(4\ne-1\), så \(\lim\limits_{x\to2}f(x)\) finns inte.'))],
             r'Vänstergränsvärdet är 4 och högergränsvärdet är −1. Gränsvärdet finns inte.',
             'Faktorisera och förkorta varje uttryck för sig. Blir de ensidiga gränsvärdena lika?', [4, -1],
             formaga=('procedur', 'resonemang')),
           [4, -1], ['vänstergränsvärdet', 'högergränsvärdet'])

    # ================================================================== nivå 4
    nara(lim(lambda x: (x * x + 3 * x - 18) / (x * x - 9), 3), 1.5)
    ordnad(K(FP, 4, p(r'För konstanterna \(a\) och \(b\) gäller att \(\displaystyle\lim_{x\to3}\frac{x^2+ax+b}{x^2-9}=1{,}5\).')
             + p(r'Bestäm \(a\) och \(b\).'),
             [li(r'Nämnaren \(x^2-9=(x-3)(x+3)\) går mot 0, så täljaren måste ha faktorn \((x-3)\)', mt(r'x^2+ax+b=(x-3)(x+c)')),
              li(FAK, mt(r'\frac{(x-3)(x+c)}{(x-3)(x+3)}=\frac{x+c}{x+3}\to\frac{3+c}{6}')),
              li('Gränsvärdet är 1,5', al(r'\frac{3+c}{6}=1{,}5', r'3+c=9', r'c=6')),
              li('Multiplicera ut och jämför koefficienterna', mt(r'(x-3)(x+6)=x^2+3x-18'), p(r'Då är \(a=3\) och \(b=-18\).')),
              li('Kontroll', mt(r'\frac{x^2+3x-18}{x^2-9}=\frac{(x-3)(x+6)}{(x-3)(x+3)}=\frac{x+6}{x+3}\to\frac96=1{,}5'))],
             r'\(a=3\) och \(b=-18\)', 'Täljaren måste kunna skrivas (x − 3)(x + c). Vad blir gränsvärdet, uttryckt i c?', [3, -18],
             formaga=('procedur', 'problemlösning')),
           [3, -18], ['a', 'b'])

    T = lambda t: 21 + 64 * 0.8 ** t  # noqa: E731
    nara(T(0), 85)
    nara(T(3), 53.768)
    K(FO, 4, p(r'En kopp te svalnar. Temperaturen efter \(t\) minuter kan beskrivas med \(T(t)=a+b\cdot0{,}8^t\) °C. Från början är teet 85 °C, och efter lång tid närmar sig temperaturen 21 °C.')
      + p('Hur varmt är teet efter 3 minuter enligt modellen?'),
      [li(r'\(0{,}8^t\to0\) när \(t\to\infty\), så gränsvärdet är \(a\)', mt(r'\lim_{t\to\infty}T(t)=a+b\cdot0=a=21')),
       li(r'Starttemperaturen: \(0{,}8^0=1\)', al(r'T(0)=a+b=85', r'b=85-21=64')),
       li('Temperaturen efter 3 minuter', mt(r'T(3)=21+64\cdot0{,}8^3=21+64\cdot0{,}512=21+32{,}768\approx53{,}8'))],
      'Teet är cirka 53,8 °C efter 3 minuter.', 'Vad händer med b · 0,8ᵗ efter lång tid? Det ger a. Sätt sedan in t = 0.',
      53.768, tol=0.1, enhet='°C', mr=True, formaga=('procedur', 'modellering'))

    nara(lim(lambda x: (1 / (x * x) - 1 / 9) / (x - 3), 3), -2 / 27, 1e-6)
    K(FB, 4, p(r'Beräkna \(\displaystyle\lim_{x\to3}\frac{\frac{1}{x^2}-\frac19}{x-3}\).'),
      [li(r'Gör liknämnigt i täljaren: \(\dfrac ab-\dfrac cd=\dfrac{ad-bc}{bd}\)', mt(r'\frac1{x^2}-\frac19=\frac{9-x^2}{9x^2}')),
       li(KONJ, mt(r'9-x^2=(3-x)(3+x)=-(x-3)(x+3)')),
       li(r'Dividera med \((x-3)\) och förkorta', mt(r'\frac{-(x-3)(x+3)}{9x^2}\cdot\frac{1}{x-3}=\frac{-(x+3)}{9x^2}')),
       li('Sätt in x = 3', mt(r'\frac{-6}{9\cdot9}=-\frac{6}{81}=-\frac{2}{27}\approx-0{,}074'))],
      r'\(\displaystyle\lim_{x\to3}\frac{\frac{1}{x^2}-\frac19}{x-3}=-\frac{2}{27}\approx-0{,}074\)',
      'Skriv täljaren som ett enda bråk. Faktorn (x − 3) gömmer sig i 9 − x².', -2 / 27, tol=0.001,
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 5
    x = 1e7
    nara(math.sqrt(x * x + 5 * x + 3) - x, 2.5, 1e-5)
    ordnad(K(FP, 5, p(r'Bestäm konstanterna \(a\) och \(b\) så att \(\displaystyle\lim_{x\to\infty}\left(\sqrt{x^2+ax+3}-bx\right)=2{,}5\).'),
             [li(r'För stora \(x\) är \(\sqrt{x^2+ax+3}\) nästan \(x\)', p(r'Om \(b\ne1\) växer \((1-b)x\) obegränsat åt något håll, och gränsvärdet blir inte 2,5. Därför måste \(b=1\).')),
              li(KONJ + r': förläng med \(\sqrt{x^2+ax+3}+x\)', mt(r'\sqrt{x^2+ax+3}-x=\frac{x^2+ax+3-x^2}{\sqrt{x^2+ax+3}+x}=\frac{ax+3}{\sqrt{x^2+ax+3}+x}')),
              li(OO, mt(r'\frac{a+\frac3x}{\sqrt{1+\frac ax+\frac3{x^2}}+1}\to\frac{a}{1+1}=\frac a2')),
              li('Gränsvärdet är 2,5', al(r'\frac a2=2{,}5', r'a=5'))],
             r'\(a=5\) och \(b=1\)', 'Vad händer om b inte är 1? Förläng sedan med √(x² + ax + 3) + x.', [5, 1],
             formaga=('problemlösning', 'resonemang')),
           [5, 1], ['a', 'b'])

    L = 0
    for _ in range(200):
        L = 0.75 * L + 30
    nara(L, 120)
    K(FO, 5, p('En patient tar 30 mg av ett läkemedel en gång per dygn. Under ett dygn bryts 25 % av läkemedlet i kroppen ned.')
      + p('Vilken mängd närmar sig läkemedlet i kroppen strax efter en dos när patienten har tagit medicinen i många dygn? Visa hur du kommer fram till det.'),
      [li('Strax efter dos nummer n + 1 finns 75 % av förra mängden plus en ny dos', mt(r'L_{n+1}=0{,}75\,L_n+30'),
          p(r'\(L_1=30\), \(L_2=52{,}5\), \(L_3=69{,}4\), \(L_4=82{,}0\) … Ökningen blir mindre för varje dygn.')),
       li(r'Om mängderna närmar sig ett tal \(L\) gäller \(L=\lim\limits_{n\to\infty}L_n=\lim\limits_{n\to\infty}L_{n+1}\)',
          al(r'L=0{,}75L+30', r'0{,}25L=30', r'L=120')),
       li('Tolkning', p('Efter många dygn finns cirka 120 mg strax efter varje dos. Då bryts lika mycket ned under ett dygn (25 % av 120 mg är 30 mg) som en ny dos tillför.'))],
      'Mängden närmar sig 120 mg.', 'Hur stor mängd måste det vara i kroppen för att det som bryts ned under ett dygn ska vara lika mycket som en dos?',
      120, enhet='mg', mr=True, formaga=('problemlösning', 'modellering'))


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
