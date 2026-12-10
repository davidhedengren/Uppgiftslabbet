r"""Påfyllnad Ma3c gransvarde, andra omgången (10 december 2026), omgång 45 i den löpande påfyllnaden.

Lektionsordning efter NP (Planering Ma2c-3c 2627): gränsvärde är lektionen 15/12 (s. 58–61). Området hade 94 kort.
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): insättning, graf med
hål, tabeller nära en punkt och för stora x, faktorisering och förkortning, konjugatregeln med rötter, gränsvärden
när x växer (rationella uttryck, rötter, exponentialmodeller, medelkostnad, upprepade doser), parametrar som gör
gränsvärdet ändligt eller kontinuerligt i en skarv, och två uppgifter på nivå 5. Inga svar upprepar ett annat kort i
området. Logg: agent/MA3_GRANSVARDE_2_2026-12-10.md.

  python tools/bygg-ma3-gransvarde-2-2026-12-10.py [--skriv]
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

G = Omgang('gransvarde', 1, ['1b', '1c'], 'ma3 gransvarde 2 2026-12-10', fil='uppgiftermato1.js')
K = G.K
FB, FO, FP = 'Beräkna gränsvärden', 'Gränsvärden när x växer obegränsat och i modeller', 'Gränsvärden med parameter'
INS = r'Ett polynom är kontinuerligt: \(\lim\limits_{x\to a}f(x)=f(a)\)'
FAK = r'Faktorisera och förkorta: \(\dfrac{(x-a)\,g(x)}{x-a}=g(x)\) för \(x\ne a\)'
OO = r'Dividera med högsta potensen av \(x\): \(\dfrac{c}{x}\to0\) när \(x\to\infty\)'
EXP = r'\(e^{-kt}\to0\) när \(t\to\infty\), om \(k>0\)'
KONJ = r'Konjugatregeln: \((a-b)(a+b)=a^2-b^2\)'
TILLX = r'Ett tal delat med ett allt större tal går mot noll: \(\dfrac{c}{x}\to0\) när \(x\to\infty\)'


def tab(rubrik, xs, ys):
    c = 'text-align:center'
    huvud = ''.join(f'<th scope="col" style="{c}">{x}</th>' for x in xs)
    rad = ''.join(f'<td style="{c};white-space:nowrap">{y}</td>' for y in ys)
    return (f'<table class="data" style="width:100%;max-width:460px"><thead><tr><th scope="col" style="{c}">\\(x\\)</th>{huvud}</tr>'
            f'</thead><tbody><tr><td style="{c};white-space:nowrap">{rubrik}</td>{rad}</tr></tbody></table>')


def lim(f, a, h=1e-6):
    return (f(a - h) + f(a + h)) / 2


def nara(a, b, e=1e-6):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 1
    nara(lim(lambda x: 3 * x * x - x, -2), 14)
    K(FB, 1, p(r'Bestäm \(\displaystyle\lim_{x\to-2}\,(3x^2-x)\).'),
      [li(INS, mt(r'\lim_{x\to-2}(3x^2-x)=3\cdot(-2)^2-(-2)=12+2=14'))],
      r'\(\displaystyle\lim_{x\to-2}(3x^2-x)=14\)', 'Det är ett polynom. Vad händer om du sätter in x = −2? Tänk på tecknen.', 14)

    nara(lim(lambda x: (3 * x - 1) / (x + 2), 2), 1.25)
    K(FB, 1, p(r'Bestäm \(\displaystyle\lim_{x\to2}\frac{3x-1}{x+2}\).'),
      [li(r'Nämnaren är inte noll när \(x=2\), så sätt in direkt: \(\lim\limits_{x\to a}\dfrac{p(x)}{q(x)}=\dfrac{p(a)}{q(a)}\)',
          mt(r'\frac{3\cdot2-1}{2+2}=\frac54=1{,}25'))],
      r'\(\displaystyle\lim_{x\to2}\frac{3x-1}{x+2}=1{,}25\)', 'Blir nämnaren noll om du sätter in x = 2? Om inte, kan du sätta in direkt.', 1.25)

    svg = gr([(lambda x: 0.5 * x + 1, BLA, -1.9, 4)], -3, 4, -1, 4, range(-3, 5), range(-1, 5),
             'En rät linje genom (0, 1) och (2, 2). I x = 1 finns ett hål i (1; 1,5), och den fyllda punkten (1, 3) hör till grafen',
             punkter=[(1, 3, '', 0, 0, 'start')], texter=[(-2.6, 3.4, 'y = f(x)', BLA)], W=340, H=260)
    P = H.Plot(-3, 4, -1, 4, W=340, H=260, ml=46)
    ring = f'<circle cx="{P.X(1):.1f}" cy="{P.Y(1.5):.1f}" r="5" fill="#ffffff" stroke="{BLA}" stroke-width="2.2"/>'
    i = svg.rindex('</svg>')
    svg = svg[:i] + ring + svg[i:]
    K(FB, 1, p(r'Figuren visar grafen till funktionen \(f\). Den ofyllda ringen hör inte till grafen, men den fyllda punkten gör det.')
      + svg
      + p(r'Bestäm \(\displaystyle\lim_{x\to1}f(x)\).'),
      [li(r'\(\lim\limits_{x\to1}f(x)\) är det \(y\)-värde grafen närmar sig när \(x\to1\)',
          p(r'Från båda hållen är linjen på väg mot ringen. Linjen går genom \((0,\,1)\) och \((2,\,2)\), så ringen ligger mitt emellan, i \(y=1{,}5\).')),
       li('Den fyllda punkten påverkar inte gränsvärdet', p(r'Den visar bara att \(f(1)=3\).'))],
      r'\(\displaystyle\lim_{x\to1}f(x)=1{,}5\)', 'Följ linjen mot x = 1 från båda hållen. Var hamnar du, i ringen eller i den fyllda punkten?',
      1.5, formaga=('begrepp',))

    g = lambda x: (x - 3) / (x * x - 4 * x + 3)  # noqa: E731
    nara(lim(g, 3), 0.5)
    assert [round(g(x), 4) for x in (2.9, 2.99, 2.999, 3.001, 3.01, 3.1)] == [0.5263, 0.5025, 0.5003, 0.4998, 0.4975, 0.4762]
    K(FB, 1, p(r'Tabellen visar värden på funktionen \(f\) för några \(x\) nära 3.')
      + tab(r'\(f(x)\)', ['2,9', '2,99', '2,999', '3,001', '3,01', '3,1'], ['0,5263', '0,5025', '0,5003', '0,4998', '0,4975', '0,4762'])
      + p(r'Bestäm med hjälp av tabellen \(\displaystyle\lim_{x\to3}f(x)\).'),
      [li(r'Gränsvärdet \(\lim\limits_{x\to3}f(x)\) är det värde \(f(x)\) närmar sig när \(x\) kommer allt närmare 3',
          p('Från vänster: 0,5263 → 0,5025 → 0,5003. Från höger: 0,4762 → 0,4975 → 0,4998.')),
       li('Båda hållen närmar sig samma tal', mt(r'\lim_{x\to3}f(x)=0{,}5'))],
      r'\(\displaystyle\lim_{x\to3}f(x)=0{,}5\)', 'Titta på värdena närmast 3 från båda hållen. Vilket tal ligger de på var sin sida om?',
      0.5, formaga=('begrepp',))

    K(FO, 1, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\left(\frac{4}{x^2}-12\right)\).'),
      [li(TILLX, mt(r'\frac{4}{x^2}\to0')),
       li('Bara konstanten blir kvar', mt(r'\lim_{x\to\infty}\left(\frac{4}{x^2}-12\right)=0-12=-12'))],
      r'\(\displaystyle\lim_{x\to\infty}\left(\frac{4}{x^2}-12\right)=-12\)', 'Vad händer med 4/x² när x blir mycket stort?', -12)

    K(FO, 1, p(r'En frys slås på. Temperaturen inne i frysen är \(T(t)=-18+38e^{-0{,}2t}\) °C, där \(t\) är tiden i timmar.')
      + p(r'Beräkna \(\displaystyle\lim_{t\to\infty}T(t)\) och förklara vad det betyder.'),
      [li(EXP, mt(r'38e^{-0{,}2t}\to0')),
       li('Gränsvärdet', mt(r'\lim_{t\to\infty}T(t)=-18+0=-18')),
       li('Tolkning', p('Efter lång tid närmar sig temperaturen i frysen −18 °C.'))],
      r'\(\displaystyle\lim_{t\to\infty}T(t)=-18\) °C', 'Vad händer med e upphöjt till ett stort negativt tal?', -18, enhet='°C',
      formaga=('procedur', 'modellering'))

    K(FB, 1, p(r'Vad betyder det att \(\displaystyle\lim_{x\to3}f(x)=7\)?'),
      [li(r'Gränsvärdet \(\lim\limits_{x\to a}f(x)=L\) beskriver vad \(f(x)\) närmar sig',
          p(r'När \(x\) kommer allt närmare 3 kommer \(f(x)\) allt närmare 7.')),
       li('Funktionsvärdet i punkten behöver inte vara 7', p(r'\(f(3)\) kan vara något annat eller saknas helt.'))],
      r'\(f(x)\) närmar sig 7 när \(x\) närmar sig 3.', 'Läs uttrycket: x går mot … och f(x) går mot …',
      r'\(f(x)\) närmar sig 7 när \(x\) närmar sig 3',
      alt=[(r'\(f(3)\) är alltid lika med 7', 'Gränsvärdet säger vad f(x) närmar sig. f(3) kan vara något annat eller saknas.'),
           (r'\(f(x)\) närmar sig 7 när \(x\) närmar sig 3', None),
           (r'\(f(7)=3\)', 'Talen har bytt plats. Det är x som går mot 3 och f(x) som går mot 7.'),
           (r'\(x\) närmar sig 7 när \(f(x)\) närmar sig 3', 'Det är x som går mot 3, och funktionsvärdena som går mot 7.')],
      formaga=('begrepp',))

    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to0}\frac{x^2+13x}{x}\).'),
      [li(r'Bryt ut \(x\) och förkorta: \(\dfrac{x(x+13)}{x}=x+13\) för \(x\ne0\)', mt(r'\frac{x^2+13x}{x}=x+13')),
       li(INS, mt(r'\lim_{x\to0}(x+13)=13'))],
      r'\(\displaystyle\lim_{x\to0}\frac{x^2+13x}{x}=13\)', 'Båda termerna i täljaren innehåller x. Bryt ut x.', 13)

    K(FB, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\) för \(x\lt3\) och \(f(x)=x+21\) för \(x\ge3\).')
      + p(r'Bestäm högergränsvärdet \(\displaystyle\lim_{x\to3^+}f(x)\).'),
      [li(r'Högergränsvärdet \(\lim\limits_{x\to3^+}\) använder uttrycket för \(x>3\)', p(r'Till höger om 3 gäller \(f(x)=x+21\).')),
       li(INS, mt(r'\lim_{x\to3^+}(x+21)=3+21=24'))],
      r'\(\displaystyle\lim_{x\to3^+}f(x)=24\)', 'Från höger betyder x-värden som är lite större än 3. Vilket uttryck gäller där?', 24)

    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to3}\,(x^3-3x)\).'),
      [li(INS, mt(r'\lim_{x\to3}(x^3-3x)=27-9=18'))],
      r'\(\displaystyle\lim_{x\to3}(x^3-3x)=18\)', 'Sätt in x = 3. Vad är 3³?', 18)

    K(FO, 1, p(r'Ett tryckeri har fasta kostnader och en kostnad per bok. Medelkostnaden per bok är \(K(x)=48+\dfrac{600}{x}\) kronor, där \(x\) är antalet tryckta böcker.')
      + p(r'Bestäm \(\displaystyle\lim_{x\to\infty}K(x)\).'),
      [li(TILLX, mt(r'\frac{600}{x}\to0')),
       li('Gränsvärdet', mt(r'\lim_{x\to\infty}K(x)=48+0=48')),
       li('Tolkning', p('När tryckeriet trycker väldigt många böcker närmar sig medelkostnaden 48 kr per bok.'))],
      r'\(\displaystyle\lim_{x\to\infty}K(x)=48\) kr', 'De fasta kostnaderna delas på fler och fler böcker. Vad händer med 600/x?',
      48, enhet='kr', formaga=('procedur', 'modellering'))

    f = lambda x: (30 * x - 1) / (x + 2)  # noqa: E731
    assert [round(f(x), 3) for x in (10, 100, 1000, 10000)] == [24.917, 29.402, 29.939, 29.994]
    K(FO, 1, p(r'Tabellen visar värden på \(f(x)=\dfrac{30x-1}{x+2}\) för några stora \(x\).')
      + tab(r'\(f(x)\)', ['10', '100', '1 000', '10 000'], ['24,917', '29,402', '29,939', '29,994'])
      + p(r'Vilket värde närmar sig \(f(x)\) när \(x\) växer obegränsat?'),
      [li(r'Tabellen: värdena närmar sig 30 underifrån', p('24,917 → 29,402 → 29,939 → 29,994')),
       li(OO, mt(r'\frac{30x-1}{x+2}=\frac{30-\frac1x}{1+\frac2x}\to\frac{30-0}{1+0}=30'))],
      r'\(\displaystyle\lim_{x\to\infty}f(x)=30\)', 'Vilket heltal kommer värdena allt närmare? Kontrollera med uttrycket.', 30)

    # ================================================================== nivå 2
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to-5}\frac{x^2-25}{x+5}\).'),
      [li(KONJ + r' i täljaren', mt(r'x^2-25=(x-5)(x+5)')),
       li(FAK, mt(r'\frac{(x-5)(x+5)}{x+5}=x-5')),
       li(INS, mt(r'\lim_{x\to-5}(x-5)=-5-5=-10'))],
      r'\(\displaystyle\lim_{x\to-5}\frac{x^2-25}{x+5}=-10\)', 'Insättning ger 0/0. Skriv täljaren som en produkt med konjugatregeln.', -10)

    nara(lim(lambda x: (x * x + 2 * x - 48) / (x + 8), -8), -14)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to-8}\frac{x^2+2x-48}{x+8}\).'),
      [li(r'Täljaren är noll när \(x=-8\), så \((x+8)\) är en faktor: \(x^2+2x-48=(x+8)(x-6)\)',
          p(r'Kontroll: \((x+8)(x-6)=x^2-6x+8x-48=x^2+2x-48\)')),
       li(FAK, mt(r'\frac{(x+8)(x-6)}{x+8}=x-6')),
       li(INS, mt(r'\lim_{x\to-8}(x-6)=-14'))],
      r'\(\displaystyle\lim_{x\to-8}\frac{x^2+2x-48}{x+8}=-14\)',
      'Täljaren blir noll när x = −8. Vilka två tal har produkten −48 och summan 2?', -14)

    nara(lim(lambda x: ((x - 10) ** 2 - 100) / x, 0), -20)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to0}\frac{(x-10)^2-100}{x}\).'),
      [li(r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'(x-10)^2-100=x^2-20x+100-100=x^2-20x')),
       li(r'Bryt ut \(x\) och förkorta', mt(r'\frac{x^2-20x}{x}=x-20')),
       li(INS, mt(r'\lim_{x\to0}(x-20)=-20'))],
      r'\(\displaystyle\lim_{x\to0}\frac{(x-10)^2-100}{x}=-20\)', 'Utveckla kvadraten först. Vad blir kvar i täljaren?', -20)

    nara(lim(lambda x: (x - 121) / (math.sqrt(x) - 11), 121), 22)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to121}\frac{x-121}{\sqrt{x}-11}\).'),
      [li(KONJ + r' med \(a=\sqrt x\) och \(b=11\)', mt(r'x-121=(\sqrt x-11)(\sqrt x+11)')),
       li(FAK, mt(r'\frac{(\sqrt x-11)(\sqrt x+11)}{\sqrt x-11}=\sqrt x+11')),
       li('Sätt in', mt(r'\lim_{x\to121}(\sqrt x+11)=11+11=22'))],
      r'\(\displaystyle\lim_{x\to121}\frac{x-121}{\sqrt{x}-11}=22\)', 'Skriv x − 121 som (√x)² − 11² och använd konjugatregeln.', 22)

    nara((3 * 1e7 - 2e14) / (5e14 + 1), -0.4, 1e-6)
    K(FO, 2, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\frac{3x-2x^2}{5x^2+1}\).'),
      [li(OO + r', här \(x^2\)', mt(r'\frac{3x-2x^2}{5x^2+1}=\frac{\frac3x-2}{5+\frac1{x^2}}')),
       li('Låt x växa', mt(r'\frac{0-2}{5+0}=-\frac25=-0{,}4'))],
      r'\(\displaystyle\lim_{x\to\infty}\frac{3x-2x^2}{5x^2+1}=-0{,}4\)',
      'Dividera täljare och nämnare med x². Vilka termer går mot noll?', -0.4)

    K(FO, 2, p(r'En region börjar vaccinera mot en ny sjukdom. Andelen vaccinerade efter \(t\) veckor beskrivs med \(P(t)=\dfrac{95t}{t+8}\) procent.')
      + p('Vilken andel närmar sig modellen efter lång tid?'),
      [li(OO, mt(r'\frac{95t}{t+8}=\frac{95}{1+\frac8t}')),
       li('Låt t växa', mt(r'\lim_{t\to\infty}\frac{95}{1+\frac8t}=\frac{95}{1+0}=95')),
       li('Tolkning', p('Enligt modellen blir aldrig fler än 95 % vaccinerade, men andelen kommer allt närmare 95 %.'))],
      'Andelen närmar sig 95 %.', 'Dividera täljare och nämnare med t. Vad händer med 8/t?', 95, enhet='%',
      formaga=('procedur', 'modellering'))

    K(FP, 2, p(r'Bestäm \(k\) så att gränsvärdet \(\displaystyle\lim_{x\to2}\frac{x^2+kx-3}{x-2}\) blir ändligt.'),
      [li(r'Nämnaren går mot 0, så täljaren måste vara 0 för \(x=2\): \((x-2)\) är då en faktor',
          al(r'2^2+2k-3=0', r'1+2k=0', r'k=-0{,}5')),
       li('Kontroll', mt(r'\frac{x^2-0{,}5x-3}{x-2}=\frac{(x-2)(x+1{,}5)}{x-2}=x+1{,}5\to3{,}5'))],
      r'\(k=-0{,}5\)', 'Vad måste täljaren vara när x = 2 för att uttrycket ska gå att förkorta?', -0.5)

    nara(4 * 5.5 + 2, 3 * 4 + 12)
    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax+2\) för \(x\lt4\) och \(f(x)=3x+12\) för \(x\ge4\).')
      + p(r'Bestäm \(a\) så att \(\displaystyle\lim_{x\to4}f(x)\) finns.'),
      [li(r'Gränsvärdet finns när \(\lim\limits_{x\to4^-}f(x)=\lim\limits_{x\to4^+}f(x)\)',
          al(r'\lim_{x\to4^-}f(x)=4a+2', r'\lim_{x\to4^+}f(x)=3\cdot4+12=24')),
       li('Sätt dem lika', al(r'4a+2=24', r'a=5{,}5'))],
      r'\(a=5{,}5\)', 'Vänster- och högergränsvärdet måste vara lika. Vad blir de när x går mot 4?', 5.5)

    v = [(3 ** h - 1) / h for h in (-0.01, -0.001, 0.001, 0.01)]
    assert [round(x, 4) for x in v] == [1.0926, 1.098, 1.0992, 1.1047], v
    K(FB, 2, p(r'Funktionen \(f(x)=\dfrac{3^x-1}{x}\) är inte definierad för \(x=0\). Tabellen visar några värden nära 0.')
      + tab(r'\(f(x)\)', ['−0,01', '−0,001', '0,001', '0,01'], ['1,0926', '1,0980', '1,0992', '1,1047'])
      + p(r'Bestäm \(\displaystyle\lim_{x\to0}f(x)\).'),
      [li(r'Gränsvärdet \(\lim\limits_{x\to0}f(x)\) ligger mellan värdena från vänster och från höger',
          p('Från vänster: 1,0926 → 1,0980. Från höger: 1,1047 → 1,0992.')),
       li('Gränsvärdet ligger mellan 1,0980 och 1,0992', mt(r'\lim_{x\to0}f(x)\approx1{,}099\approx1{,}10'))],
      r'\(\displaystyle\lim_{x\to0}f(x)\approx1{,}10\)', 'Värdena närmast 0 från vänster och från höger ringar in gränsvärdet. Vilket tal ligger mitt emellan dem?',
      1.10, tol=0.01, mr=True, formaga=('begrepp',))

    K(FO, 2, p(r'En patient tar en tablett varje dag. Mängden läkemedel i kroppen strax efter dos nummer \(n\) är \(L(n)=60\left(1-0{,}75^n\right)\) mg.')
      + p('Vilken mängd närmar sig läkemedlet i kroppen efter många doser?'),
      [li(r'\(0{,}75^n\to0\) när \(n\to\infty\), eftersom \(0\lt0{,}75\lt1\)', p('Talet blir mindre för varje gång det multipliceras med 0,75.')),
       li('Gränsvärdet', mt(r'\lim_{n\to\infty}60\left(1-0{,}75^n\right)=60(1-0)=60'))],
      'Mängden närmar sig 60 mg.', 'Vad händer med 0,75ⁿ när n blir stort? Pröva n = 10 och n = 50.', 60, enhet='mg',
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    nara(lim(lambda x: (x ** 3 - 27) / (x * x - 9), 3), 4.5)
    K(FB, 3, p(r'Beräkna \(\displaystyle\lim_{x\to3}\frac{x^3-27}{x^2-9}\).'),
      [li(r'Båda är noll för \(x=3\), så \((x-3)\) är en faktor i båda',
          al(r'x^3-27=(x-3)(x^2+3x+9)', r'x^2-9=(x-3)(x+3)')),
       li(FAK, mt(r'\frac{(x-3)(x^2+3x+9)}{(x-3)(x+3)}=\frac{x^2+3x+9}{x+3}')),
       li('Sätt in', mt(r'\frac{9+9+9}{3+3}=\frac{27}{6}=4{,}5'))],
      r'\(\displaystyle\lim_{x\to3}\frac{x^3-27}{x^2-9}=4{,}5\)',
      'Både täljare och nämnare är noll när x = 3. Kontrollera att (x − 3)(x² + 3x + 9) blir x³ − 27.', 4.5)

    nara(lim(lambda x: (1 / (x + 2) - 0.5) / x, 0), -0.25)
    K(FB, 3, p(r'Beräkna \(\displaystyle\lim_{x\to0}\frac{\frac{1}{x+2}-\frac12}{x}\).'),
      [li(r'Gör liknämnigt i täljaren: \(\dfrac ab-\dfrac cd=\dfrac{ad-bc}{bd}\)',
          mt(r'\frac{1}{x+2}-\frac12=\frac{2-(x+2)}{2(x+2)}=\frac{-x}{2(x+2)}')),
       li(r'Dividera med \(x\) och förkorta', mt(r'\frac{-x}{2(x+2)}\cdot\frac1x=\frac{-1}{2(x+2)}')),
       li('Sätt in', mt(r'\lim_{x\to0}\frac{-1}{2(x+2)}=\frac{-1}{4}=-0{,}25'))],
      r'\(\displaystyle\lim_{x\to0}\frac{\frac{1}{x+2}-\frac12}{x}=-0{,}25\)', 'Skriv de två bråken i täljaren på gemensamt bråkstreck först.', -0.25)

    nara(40000 / (1 + 39), 1000)
    K(FO, 3, p(r'Antalet användare av en app beskrivs med \(N(t)=\dfrac{40\,000}{1+b\,e^{-0{,}3t}}\), där \(t\) är tiden i månader och \(b\) är en konstant.')
      + p(r'Från början har appen 1 000 användare. Bestäm \(b\) och förklara vad talet 40 000 betyder.'),
      [li(r'Startvärdet: sätt in \(t=0\), där \(e^0=1\)', al(r'N(0)=\frac{40\,000}{1+b}=1\,000', r'1+b=40', r'b=39')),
       li(EXP + ': den övre gränsen', mt(r'\lim_{t\to\infty}N(t)=\frac{40\,000}{1+0}=40\,000')),
       li('Tolkning', p('Antalet användare växer mot 40 000 men kommer aldrig över det enligt modellen.'))],
      r'\(b=39\). Antalet användare närmar sig 40 000.', 'Vad blir e⁰? Sätt in t = 0 och lös ut b.', 39,
      formaga=('procedur', 'modellering'))

    nara(math.sqrt(16e12 + 1) / (5e6 - 2), 0.8, 1e-6)
    K(FO, 3, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\frac{\sqrt{16x^2+1}}{5x-2}\).'),
      [li(r'Bryt ut \(x^2\) under roten: \(\sqrt{x^2\cdot c}=x\sqrt c\) för \(x>0\)', mt(r'\sqrt{16x^2+1}=x\sqrt{16+\frac1{x^2}}')),
       li(OO, mt(r'\frac{x\sqrt{16+\frac1{x^2}}}{x\left(5-\frac2x\right)}=\frac{\sqrt{16+\frac1{x^2}}}{5-\frac2x}\to\frac{\sqrt{16}}{5}=\frac45=0{,}8'))],
      r'\(\displaystyle\lim_{x\to\infty}\frac{\sqrt{16x^2+1}}{5x-2}=0{,}8\)', 'Roten ur 16x² är 4x. Vilka termer betyder mest när x är stort?', 0.8)

    nara((math.sqrt(25 + 1e-7) - 5) / 1e-7, 0.1, 1e-6)
    K(FB, 3, p(r'Beräkna \(\displaystyle\lim_{h\to0}\frac{\sqrt{25+h}-5}{h}\).'),
      [li(KONJ + r': förläng med \(\sqrt{25+h}+5\)', mt(r'\frac{(\sqrt{25+h}-5)(\sqrt{25+h}+5)}{h(\sqrt{25+h}+5)}=\frac{25+h-25}{h(\sqrt{25+h}+5)}')),
       li(r'Förkorta med \(h\)', mt(r'\frac{h}{h(\sqrt{25+h}+5)}=\frac{1}{\sqrt{25+h}+5}')),
       li('Låt h gå mot 0', mt(r'\frac{1}{5+5}=\frac1{10}=0{,}1'))],
      r'\(\displaystyle\lim_{h\to0}\frac{\sqrt{25+h}-5}{h}=0{,}1\)', 'Förläng med √(25 + h) + 5 så att roten försvinner i täljaren.', 0.1)

    # ================================================================== nivå 4
    f = lambda x: 2 * x * x - 3 * x - 5  # noqa: E731
    nara(f(-1), 0)
    nara(lim(lambda x: f(x) / (x + 1), -1), -7)
    ordnad(K(FP, 4, p(r'För konstanterna \(a\) och \(b\) gäller att \(\displaystyle\lim_{x\to-1}\frac{2x^2+ax+b}{x+1}=-7\).')
             + p(r'Bestäm \(a\) och \(b\).'),
             [li(r'Nämnaren går mot 0, så täljaren måste ha faktorn \((x+1)\): \(2x^2+ax+b=(x+1)(2x+c)\)',
                 mt(r'(x+1)(2x+c)=2x^2+(c+2)x+c')),
              li(FAK, mt(r'\frac{(x+1)(2x+c)}{x+1}=2x+c\to-2+c')),
              li(r'Gränsvärdet är −7', al(r'-2+c=-7', r'c=-5')),
              li(r'Jämför koefficienterna', al(r'a=c+2=-3', r'b=c=-5')),
              li('Kontroll', mt(r'\frac{2x^2-3x-5}{x+1}=\frac{(x+1)(2x-5)}{x+1}=2x-5\to-7'))],
             r'\(a=-3\) och \(b=-5\)', 'Täljaren måste kunna skrivas (x + 1)(2x + c). Vad blir gränsvärdet då, uttryckt i c?', [-3, -5],
             formaga=('procedur', 'problemlösning')), [-3, -5], ['a', 'b'])

    nara(math.sqrt(1e12 + 13e6) - 1e6, 6.5, 1e-4)
    K(FO, 4, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\left(\sqrt{x^2+13x}-x\right)\).'),
      [li(KONJ + r': förläng med \(\sqrt{x^2+13x}+x\)',
          mt(r'\frac{(\sqrt{x^2+13x}-x)(\sqrt{x^2+13x}+x)}{\sqrt{x^2+13x}+x}=\frac{x^2+13x-x^2}{\sqrt{x^2+13x}+x}=\frac{13x}{\sqrt{x^2+13x}+x}')),
       li(OO, mt(r'\frac{13x}{x\sqrt{1+\frac{13}x}+x}=\frac{13}{\sqrt{1+\frac{13}x}+1}')),
       li('Låt x växa', mt(r'\frac{13}{\sqrt{1+0}+1}=\frac{13}{2}=6{,}5'))],
      r'\(\displaystyle\lim_{x\to\infty}\left(\sqrt{x^2+13x}-x\right)=6{,}5\)',
      'Både roten och x växer obegränsat. Förläng med √(x² + 13x) + x så att x² tar ut varandra.', 6.5,
      formaga=('procedur', 'problemlösning'))

    nara(2400 / 80 + 40, 70)
    ordnad(K(FO, 4, p(r'En bageriägare räknar med medelkostnaden \(K(x)=\dfrac{a+40x}{x}\) kronor per tårta, där \(x\) är antalet tårtor och \(a\) de fasta kostnaderna.')
      + p(r'När bageriet bakar 80 tårtor är medelkostnaden 70 kr. Bestäm \(a\) och det värde som medelkostnaden närmar sig när bageriet bakar mycket många tårtor.'),
      [li('Medelkostnaden när 80 tårtor bakas', al(r'\frac{a+40\cdot80}{80}=70', r'a+3\,200=5\,600', r'a=2\,400')),
       li(TILLX, mt(r'K(x)=\frac{2\,400}{x}+40\to40')),
       li('Tolkning', p('De fasta kostnaderna är 2 400 kr. Med många tårtor närmar sig medelkostnaden 40 kr, kostnaden per tårta.'))],
      r'\(a=2\,400\) kr och \(\displaystyle\lim_{x\to\infty}K(x)=40\) kr', 'Sätt in x = 80 och K = 70 och lös ut a. Dela sedan upp bråket i två termer.',
      [2400, 40], formaga=('procedur', 'modellering')), [2400, 40], ['a', 'medelkostnaden närmar sig'], enhet='kr')

    # ================================================================== nivå 5
    ordnad(K(FP, 5, p(r'Bestäm konstanterna \(a\) och \(b\) så att \(\displaystyle\lim_{x\to\infty}\frac{ax^2+bx+1}{2x+3}=3\).'),
             [li(OO + r', här \(x\)', mt(r'\frac{ax^2+bx+1}{2x+3}=\frac{ax+b+\frac1x}{2+\frac3x}')),
              li(r'Om \(a\ne0\) växer \(ax\) obegränsat', p(r'Då blir gränsvärdet oändligt och inte 3. Det måste därför gälla att \(a=0\).')),
              li(r'Med \(a=0\)', al(r'\frac{b+\frac1x}{2+\frac3x}\to\frac b2', r'\frac b2=3', r'b=6'))],
             r'\(a=0\) och \(b=6\)', 'Vad händer med kvoten om täljaren har x² men nämnaren bara x? Vilket värde måste a då ha?', [0, 6],
             formaga=('problemlösning', 'resonemang')), [0, 6], ['a', 'b'])

    nara(lim(lambda x: (x * x - 16) / (math.sqrt(x) - 2), 4), 32, 1e-4)
    K(FB, 5, p(r'Beräkna \(\displaystyle\lim_{x\to4}\frac{x^2-16}{\sqrt{x}-2}\).'),
      [li(KONJ + ' två gånger', al(r'x^2-16=(x-4)(x+4)', r'x-4=(\sqrt x-2)(\sqrt x+2)')),
       li(FAK, mt(r'\frac{(\sqrt x-2)(\sqrt x+2)(x+4)}{\sqrt x-2}=(\sqrt x+2)(x+4)')),
       li('Sätt in', mt(r'\lim_{x\to4}(\sqrt x+2)(x+4)=(2+2)(4+4)=32'))],
      r'\(\displaystyle\lim_{x\to4}\frac{x^2-16}{\sqrt{x}-2}=32\)',
      'Faktorisera x² − 16 med konjugatregeln. Skriv sedan x − 4 som en produkt med √x − 2.', 32,
      formaga=('procedur', 'problemlösning'))


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
