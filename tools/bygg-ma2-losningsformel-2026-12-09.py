r"""Påfyllnad Ma2 lösningsformeln för andragradsekvationer (9 december 2026), omgång 21 i den löpande Ma2-påfyllnaden.

Området hade 47 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2). Nivå 1 har
ingen koefficient framför \(x^2\) och heltalsrötter (memory: nivåer andragradsekvationer). Innehåll: pq-formeln på normalform,
skriva om till normalform, insättning i formeln och antal lösningar (flerval), dubbelrot, produkt av två tal, dela med
koefficienten, bråk- och decimalrötter, exakta rötter, gräsmatta som utökas, \(x^2+kx+9=0\) med en lösning, p och q ur
lösningarna, boll som kastas, staket längs en vägg (figur), lösning uttryckt i \(a\), heltal \(p\) med heltalsrötter och
substitutionen \(u=x^2+x\). Alla ekvationer löses med pq-formeln, aldrig abc-formeln, och utan grafisk huvudlösning
(FACITMALL avsnitt 4, Ma2). Alla svar räknas om här. Logg: agent/MA2_LOSNINGSFORMEL_2026-12-09.md.

  python tools/bygg-ma2-losningsformel-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, INK, BLA  # noqa: E402

G = Omgang('losningsformel_andragrad', 2, K2ABC, 'ma2 losningsformel 2026-12-09')
K = G.K
P, E = 'Lösa med pq-formeln', 'Ekvationer där x²-termen har en koefficient'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
NORM = r'Normalform \(x^2+px+q=0\)'


def pq(pp, qq):
    d = (pp / 2) ** 2 - qq
    return (-pp / 2 + math.sqrt(d), -pp / 2 - math.sqrt(d))


def rot(pp, qq, *xs):
    for x in xs:
        assert abs(x * x + pp * x + qq) < 1e-9, (pp, qq, x)


def t(x, y, s, size=15, anchor='middle', italic=False):
    st = ' font-style="italic"' if italic else ''
    return f'<text x="{x}" y="{y}" fill="{INK}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}"{st}>{s}</text>'


def fig_staket():
    b = [f'<rect x="30" y="22" width="300" height="10" fill="#c9c9c9" stroke="{INK}" stroke-width="1"/>',
         t(180, 17, 'Vägg', size=14),
         f'<rect x="80" y="32" width="200" height="110" fill="#e3f0d8" stroke="none"/>',
         f'<polyline points="80,32 80,142 280,142 280,32" fill="none" stroke="{BLA}" stroke-width="3"/>',
         t(70, 92, 'x', anchor='end', italic=True), t(290, 92, 'x', anchor='start', italic=True),
         t(180, 164, '26 − 2x')]
    return svg(360, 180, ''.join(b), 'En rektangulär hage mot en vägg. Stängslet går längs tre sidor: x, 26 − 2x och x.')


def bygg():
    # ================================================================== nivå 1
    K(P, 1, p(r'Lös ekvationen \(x^2+3x-10=0\).'),
      [li(NORM + r' med \(p=3\) och \(q=-10\). ' + PQ, mt(r'x=-1{,}5\pm\sqrt{2{,}25+10}=-1{,}5\pm\sqrt{12{,}25}')),
       li(r'\(\sqrt{12{,}25}=3{,}5\)', mt(r'x=-1{,}5\pm3{,}5\quad\Rightarrow\quad x=2\ \text{ eller }\ x=-5'))],
      r'\(x=2\) eller \(x=-5\)', r'Ekvationen står redan på normalform. Vilka värden har \(p\) och \(q\)?', [2, -5], mangd='x', mr=False)
    rot(3, -10, 2, -5)

    K(P, 1, p(r'Lös \(x^2-9x+14=0\) med pq-formeln.'),
      [li(NORM + r' med \(p=-9\) och \(q=14\). ' + PQ, mt(r'x=4{,}5\pm\sqrt{20{,}25-14}=4{,}5\pm\sqrt{6{,}25}')),
       li(r'\(\sqrt{6{,}25}=2{,}5\)', mt(r'x=4{,}5\pm2{,}5\quad\Rightarrow\quad x=7\ \text{ eller }\ x=2'))],
      r'\(x=7\) eller \(x=2\)', r'Var noga med tecknet: \(p=-9\) ger \(-\frac p2=4{,}5\).', [7, 2], mangd='x', mr=False)
    rot(-9, 14, 7, 2)

    K(P, 1, p(r'Bestäm alla lösningar till \(x^2+10x+21=0\).'),
      [li(NORM + r' med \(p=10\) och \(q=21\). ' + PQ, mt(r'x=-5\pm\sqrt{25-21}=-5\pm\sqrt{4}')),
       li(r'\(\sqrt4=2\)', mt(r'x=-5\pm2\quad\Rightarrow\quad x=-3\ \text{ eller }\ x=-7'))],
      r'\(x=-3\) eller \(x=-7\)', r'Halvera \(p\) och byt tecken. Vad står under rottecknet?', [-3, -7], mangd='x', mr=False)
    rot(10, 21, -3, -7)

    K(P, 1, p(r'Lös ekvationen \(x^2-2x-24=0\).'),
      [li(NORM + r' med \(p=-2\) och \(q=-24\). ' + PQ, mt(r'x=1\pm\sqrt{1+24}=1\pm5')),
       li('Två lösningar', mt(r'x=6\quad\text{eller}\quad x=-4'))],
      r'\(x=6\) eller \(x=-4\)', r'Eftersom \(q\) är negativ blir det plus under rottecknet.', [6, -4], mangd='x', mr=False)
    rot(-2, -24, 6, -4)

    q = K(P, 1, p(r'Ekvationen \(x^2=5x+6\) ska skrivas på normalformen \(x^2+px+q=0\). Bestäm \(p\) och \(q\).'),
          [li(r'Flytta över alla termer till vänsterledet. ' + NORM, mt(r'x^2-5x-6=0')),
           li('Läs av koefficienterna, med tecken', mt(r'p=-5,\qquad q=-6'))],
          r'\(p=-5\) och \(q=-6\)', 'Samla alla termer i vänsterledet så att högerledet blir 0. Glöm inte att tecknen byts.', [-5, -6],
          mr=False, formaga=('begrepp', 'procedur'))
    ordnad(q, [-5, -6], ['p', 'q'])

    r = r'\(x=4\pm\sqrt{16-12}\)'
    K(P, 1, p(r'Vilket uttryck får du när du sätter in i pq-formeln för ekvationen \(x^2-8x+12=0\)?'),
      [li(NORM + r' med \(p=-8\) och \(q=12\). ' + PQ, mt(r'x=-\frac{-8}{2}\pm\sqrt{\left(\frac{-8}{2}\right)^2-12}=4\pm\sqrt{16-12}')),
       li('Räkna klart', mt(r'x=4\pm2\quad\Rightarrow\quad x=6\ \text{ eller }\ x=2'))],
      r'Rätt insättning är \(x=4\pm\sqrt{16-12}\).', r'Vad blir \(-\frac p2\) när \(p=-8\)? Vad blir \(\left(\frac p2\right)^2\)?', r,
      fmt='text', mr=False, formaga=('begrepp',),
      alt=[(r'\(x=-4\pm\sqrt{16-12}\)', r'\(-\frac p2=-\frac{-8}{2}=4\). Tecknet ska bytas.'),
           (r, None),
           (r'\(x=4\pm\sqrt{16+12}\)', r'I formeln står \(-q\), och \(q=12\). Det blir \(16-12\).'),
           (r'\(x=8\pm\sqrt{64-12}\)', r'\(p\) ska halveras: \(\frac p2=-4\), inte \(-8\).')])

    K(P, 1, p(r'Lös ekvationen \(x^2+x-30=0\).'),
      [li(NORM + r' med \(p=1\) och \(q=-30\). ' + PQ, mt(r'x=-0{,}5\pm\sqrt{0{,}25+30}=-0{,}5\pm\sqrt{30{,}25}')),
       li(r'\(\sqrt{30{,}25}=5{,}5\)', mt(r'x=-0{,}5\pm5{,}5\quad\Rightarrow\quad x=5\ \text{ eller }\ x=-6'))],
      r'\(x=5\) eller \(x=-6\)', r'Termen \(x\) betyder \(1\cdot x\). Vilket värde har \(p\) då?', [5, -6], mangd='x', mr=False)
    rot(1, -30, 5, -6)

    K(P, 1, p(r'Lös \(x^2-12x+35=0\).'),
      [li(NORM + r' med \(p=-12\) och \(q=35\). ' + PQ, mt(r'x=6\pm\sqrt{36-35}=6\pm1')),
       li('Två lösningar', mt(r'x=7\quad\text{eller}\quad x=5'))],
      r'\(x=7\) eller \(x=5\)', 'Räkna ut det som står under rottecknet först.', [7, 5], mangd='x', mr=False)
    rot(-12, 35, 7, 5)

    K(P, 1, p(r'Lös ekvationen \(x^2+14x+49=0\).'),
      [li(NORM + r' med \(p=14\) och \(q=49\). ' + PQ, mt(r'x=-7\pm\sqrt{49-49}=-7\pm0')),
       li('Roten är 0, så det finns bara en lösning (en dubbelrot)', mt(r'x=-7'))],
      r'\(x=-7\)', 'Vad blir det under rottecknet? Vad betyder det för antalet lösningar?', -7, mr=False, formaga=('procedur', 'begrepp'))
    rot(14, 49, -7)

    K(P, 1, p('Produkten av ett tal och talet som är 4 större är 45. Vilka värden kan det första talet ha?'),
      [li(r'Kalla talet \(x\). Det andra talet är \(x+4\)', al(r'x(x+4)=45', r'x^2+4x-45=0')),
       li(PQ, mt(r'x=-2\pm\sqrt{4+45}=-2\pm7')),
       li('Två möjliga tal', mt(r'x=5\quad\text{eller}\quad x=-9'))],
      r'Talet är 5 eller \(-9\).', r'Kalla talet \(x\). Teckna produkten och skriv ekvationen på normalform.', [5, -9], mangd='x', mr=False,
      formaga=('procedur', 'modellering'))
    rot(4, -45, 5, -9)

    K(P, 1, p(r'Lös ekvationen \(x^2+4x=32\).'),
      [li(r'Subtrahera 32 från båda leden. ' + NORM, mt(r'x^2+4x-32=0')),
       li(PQ, mt(r'x=-2\pm\sqrt{4+32}=-2\pm6')),
       li('Två lösningar', mt(r'x=4\quad\text{eller}\quad x=-8'))],
      r'\(x=4\) eller \(x=-8\)', 'Högerledet måste vara 0 innan du använder pq-formeln.', [4, -8], mangd='x', mr=False)
    rot(4, -32, 4, -8)

    r = 'Ingen'
    K(P, 1, p(r'Hur många reella lösningar har ekvationen \(x^2-6x+10=0\)?'),
      [li(NORM + r' med \(p=-6\) och \(q=10\). ' + PQ, mt(r'x=3\pm\sqrt{9-10}=3\pm\sqrt{-1}')),
       li(r'Talet under rottecknet är negativt: \(\sqrt{-1}\) är inte ett reellt tal', p('Ekvationen har inga reella lösningar.'))],
      'Ekvationen har ingen reell lösning.', 'Räkna bara ut talet under rottecknet. Är det positivt, noll eller negativt?', r, fmt='text', mr=False,
      formaga=('begrepp',),
      alt=[('Två', r'Två lösningar kräver ett positivt tal under rottecknet. Här blir det \(9-10=-1\).'),
           ('En', 'En lösning får man när talet under rottecknet är 0. Här är det negativt.'),
           (r, None),
           ('Det går inte att avgöra utan räknare', r'Det räcker att räkna ut \(\left(\frac p2\right)^2-q=9-10\).')])

    # ================================================================== nivå 2
    K(E, 2, p(r'Lös ekvationen \(2x^2+2x-24=0\).'),
      [li(r'Dela alla termer med 2 för att få ' + NORM.lower(), mt(r'x^2+x-12=0')),
       li(PQ, mt(r'x=-0{,}5\pm\sqrt{0{,}25+12}=-0{,}5\pm3{,}5')),
       li('Två lösningar', mt(r'x=3\quad\text{eller}\quad x=-4'))],
      r'\(x=3\) eller \(x=-4\)', r'pq-formeln kräver att \(x^2\) står ensamt. Vad ska du dela med?', [3, -4], mangd='x', mr=False)
    rot(1, -12, 3, -4)

    K(E, 2, p(r'Lös \(3x^2-6x-45=0\) med pq-formeln.'),
      [li(r'Dela med 3. ' + NORM, mt(r'x^2-2x-15=0')),
       li(PQ, mt(r'x=1\pm\sqrt{1+15}=1\pm4')),
       li('Två lösningar', mt(r'x=5\quad\text{eller}\quad x=-3'))],
      r'\(x=5\) eller \(x=-3\)', 'Dela alla termer med koefficienten framför x² först.', [5, -3], mangd='x', mr=False)
    rot(-2, -15, 5, -3)

    K(E, 2, p(r'Lös ekvationen \(2x^2-x-3=0\).'),
      [li(r'Dela med 2. ' + NORM, mt(r'x^2-0{,}5x-1{,}5=0')),
       li(PQ, mt(r'x=0{,}25\pm\sqrt{0{,}0625+1{,}5}=0{,}25\pm\sqrt{1{,}5625}')),
       li(r'\(\sqrt{1{,}5625}=1{,}25\)', mt(r'x=0{,}25\pm1{,}25\quad\Rightarrow\quad x=1{,}5\ \text{ eller }\ x=-1'))],
      r'\(x=1{,}5\) eller \(x=-1\)', 'Dela med 2. Det blir decimaltal i formeln, men rötterna går jämnt upp.', [1.5, -1], mangd='x', mr=False)
    rot(-0.5, -1.5, 1.5, -1)

    K(E, 2, p(r'Lös ekvationen \(4x^2-8x+3=0\).'),
      [li(r'Dela med 4. ' + NORM, mt(r'x^2-2x+0{,}75=0')),
       li(PQ, mt(r'x=1\pm\sqrt{1-0{,}75}=1\pm\sqrt{0{,}25}')),
       li(r'\(\sqrt{0{,}25}=0{,}5\)', mt(r'x=1{,}5\quad\text{eller}\quad x=0{,}5'))],
      r'\(x=1{,}5\) eller \(x=0{,}5\)', r'Dela med 4 så att \(x^2\) står ensamt. Vad blir \(3/4\) som decimaltal?', [1.5, 0.5], mangd='x',
      mr=False)
    rot(-2, 0.75, 1.5, 0.5)

    K(P, 2, p(r'Lös ekvationen \(x^2-6x+7=0\).'),
      [li(NORM + r' med \(p=-6\) och \(q=7\). ' + PQ, mt(r'x=3\pm\sqrt{9-7}=3\pm\sqrt{2}')),
       li(r'\(\sqrt2\) går inte att förenkla', mt(r'x=3+\sqrt2\quad\text{eller}\quad x=3-\sqrt2'))],
      r'\(x=3+\sqrt2\) eller \(x=3-\sqrt2\)', 'Talet under rottecknet är inte en kvadrat. Låt roten stå kvar i svaret.',
      ['3+sqrt(2)', '3-sqrt(2)'], mangd='x', fmt='uttryck', tol=None, kg='Svara exakt.', mr=False)
    rot(-6, 7, 3 + math.sqrt(2), 3 - math.sqrt(2))

    K(P, 2, p(r'Bestäm lösningarna till \(x^2+2x-4=0\).'),
      [li(NORM + r' med \(p=2\) och \(q=-4\). ' + PQ, mt(r'x=-1\pm\sqrt{1+4}=-1\pm\sqrt{5}')),
       li(r'Två lösningar med \(\sqrt5\)', mt(r'x=-1+\sqrt5\quad\text{eller}\quad x=-1-\sqrt5'))],
      r'\(x=-1+\sqrt5\) eller \(x=-1-\sqrt5\)', r'Använd pq-formeln. Går talet under rottecknet att dra roten ur jämnt?',
      ['-1+sqrt(5)', '-1-sqrt(5)'], mangd='x', fmt='uttryck', tol=None, kg='Svara exakt.', mr=False)
    rot(2, -4, -1 + math.sqrt(5), -1 - math.sqrt(5))

    K(P, 2, p(r'Lös ekvationen \(x(x-3)=28\).'),
      [li(r'Multiplicera in \(x\) och subtrahera 28. ' + NORM, mt(r'x^2-3x-28=0')),
       li(PQ, mt(r'x=1{,}5\pm\sqrt{2{,}25+28}=1{,}5\pm\sqrt{30{,}25}=1{,}5\pm5{,}5')),
       li('Två lösningar', mt(r'x=7\quad\text{eller}\quad x=-4'))],
      r'\(x=7\) eller \(x=-4\)', 'Multiplicera in x och se till att högerledet blir 0.', [7, -4], mangd='x', mr=False)
    rot(-3, -28, 7, -4)

    K(P, 2, p(r'Lös ekvationen \(x^2+9=10x\).'),
      [li(r'Subtrahera \(10x\) från båda leden. ' + NORM, mt(r'x^2-10x+9=0')),
       li(PQ, mt(r'x=5\pm\sqrt{25-9}=5\pm4')),
       li('Två lösningar', mt(r'x=9\quad\text{eller}\quad x=1'))],
      r'\(x=9\) eller \(x=1\)', r'Samla alla termer i vänsterledet i ordningen \(x^2\), \(x\), konstant.', [9, 1], mangd='x', mr=False)
    rot(-10, 9, 9, 1)

    a21, b21 = pq(5, 2)
    K(P, 2, p(r'Lös ekvationen \(x^2+5x+2=0\).'),
      [li(NORM + r' med \(p=5\) och \(q=2\). ' + PQ, mt(r'x=-2{,}5\pm\sqrt{6{,}25-2}=-2{,}5\pm\sqrt{4{,}25}')),
       li(r'Beräkna med räknare: \(\sqrt{4{,}25}\approx2{,}062\)', mt(r'x\approx-0{,}44\quad\text{eller}\quad x\approx-4{,}56'))],
      r'\(x\approx-0{,}44\) eller \(x\approx-4{,}56\)', 'Sätt in i pq-formeln. Roten går inte jämnt upp, så räkna ut den med räknare.',
      [a21, b21], mangd='x', mr=True)
    rot(5, 2, a21, b21)

    K(P, 2, p('En kvadratisk gräsmatta görs större. Den förlängs 2 m åt ena hållet och 3 m åt det andra. Den nya gräsmattan är '
              'rektangulär med arean 56 m². Hur lång var sidan i den kvadratiska gräsmattan?'),
      [li(r'Kalla den gamla sidan \(x\). Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', al(r'(x+2)(x+3)=56', r'x^2+5x-50=0')),
       li(PQ, mt(r'x=-2{,}5\pm\sqrt{6{,}25+50}=-2{,}5\pm7{,}5')),
       li(r'\(x=5\) eller \(x=-10\). En sida kan inte vara negativ', p('Den gamla sidan var 5 m.'))],
      'Sidan var 5 m.', 'Kalla den gamla sidan x. Vilka är den nya rektangelns sidor?', 5, enhet='m', mr=False,
      formaga=('procedur', 'modellering'))
    rot(5, -50, 5)

    # ================================================================== nivå 3
    K(P, 3, p(r'Lös ekvationen \((x+2)^2=2x+11\).'),
      [li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', al(r'x^2+4x+4=2x+11', r'x^2+2x-7=0')),
       li(PQ, mt(r'x=-1\pm\sqrt{1+7}=-1\pm\sqrt8')),
       li(r'Förenkla roten: \(\sqrt8=\sqrt{4\cdot2}=2\sqrt2\)', mt(r'x=-1+2\sqrt2\quad\text{eller}\quad x=-1-2\sqrt2'))],
      r'\(x=-1+2\sqrt2\) eller \(x=-1-2\sqrt2\)', 'Utveckla vänsterledet och samla allt i ett led. Kan roten förenklas?',
      ['-1+2*sqrt(2)', '-1-2*sqrt(2)'], mangd='x', fmt='uttryck', tol=None, kg='Svara exakt.', mr=False)
    rot(2, -7, -1 + 2 * math.sqrt(2), -1 - 2 * math.sqrt(2))

    K(P, 3, p(r'För vilka värden på \(k\) har ekvationen \(x^2+kx+9=0\) exakt en lösning?'),
      [li(r'En lösning när talet under rottecknet i ' + PQ[0].lower() + PQ[1:] + r' är 0', mt(r'\left(\frac k2\right)^2-9=0')),
       li(r'Lös ut \(k\)', al(r'\frac{k^2}{4}=9', r'k^2=36\quad\Rightarrow\quad k=-6\ \text{ eller }\ k=6'))],
      r'\(k=-6\) eller \(k=6\)', 'När har pq-formeln bara en lösning? Vad måste då stå under rottecknet?', [-6, 6], mangd='k', mr=False,
      formaga=('begrepp', 'problemlösning'))
    rot(6, 9, -3)
    rot(-6, 9, 3)

    q = K(P, 3, p(r'Ekvationen \(x^2+px+q=0\) har lösningarna \(x=4\) och \(x=-6\). Bestäm \(p\) och \(q\).'),
          [li(r'I ' + PQ[0].lower() + PQ[1:] + r' ligger \(-\frac p2\) mitt emellan lösningarna',
              al(r'-\frac p2=\frac{4+(-6)}{2}=-1', r'p=2')),
           li(r'Sätt in \(x=4\) och \(p=2\) i ekvationen', al(r'16+8+q=0', r'q=-24')),
           li(r'Kontroll med \(x=-6\): \(36-12-24=0\)', p('Det stämmer.'))],
          r'\(p=2\) och \(q=-24\)', r'Var ligger \(-\frac p2\) i förhållande till de två lösningarna?', [2, -24], mr=False,
          formaga=('problemlösning', 'begrepp'))
    ordnad(q, [2, -24], ['p', 'q'])
    rot(2, -24, 4, -6)

    K(E, 3, p(r'En boll kastas uppåt. Höjden över marken är \(h(t)=20t-5t^2\) meter efter \(t\) sekunder. '
              'När är bollen 18,75 m över marken?'),
      [li(r'Sätt \(h(t)=18{,}75\) och dela med \(-5\). ' + NORM, al(r'20t-5t^2=18{,}75', r't^2-4t+3{,}75=0')),
       li(PQ, mt(r't=2\pm\sqrt{4-3{,}75}=2\pm0{,}5')),
       li('Båda tiderna är positiva', p('På väg upp efter 1,5 s och på väg ned efter 2,5 s.'))],
      'Efter 1,5 s och efter 2,5 s.', r'Sätt formeln lika med 18,75. Hur får du \(t^2\)-termen ensam med koefficienten 1?', [1.5, 2.5],
      mangd='t', enhet=None, mr=False, formaga=('procedur', 'modellering'))
    rot(-4, 3.75, 1.5, 2.5)

    K(P, 3, p(r'Lös ekvationen \((x+1)(x-5)=x-9\).'),
      [li(r'Multiplicera ihop parenteserna', al(r'x^2-5x+x-5=x-9', r'x^2-4x-5=x-9')),
       li(r'Samla allt i vänsterledet. ' + NORM, mt(r'x^2-5x+4=0')),
       li(PQ, mt(r'x=2{,}5\pm\sqrt{6{,}25-4}=2{,}5\pm1{,}5')),
       li('Två lösningar', mt(r'x=4\quad\text{eller}\quad x=1'))],
      r'\(x=4\) eller \(x=1\)', 'Utveckla vänsterledet först. Samla sedan alla termer i ett led.', [4, 1], mangd='x', mr=False)
    rot(-5, 4, 4, 1)

    # ================================================================== nivå 4
    K(P, 4, p('Summan av ett tal och talets kvadrat är 3. Bestäm talet exakt.'),
      [li(r'Kalla talet \(x\). ' + NORM, al(r'x+x^2=3', r'x^2+x-3=0')),
       li(PQ, mt(r'x=-\frac12\pm\sqrt{\frac14+3}=-\frac12\pm\sqrt{\frac{13}{4}}')),
       li(r'\(\sqrt{\frac{13}{4}}=\frac{\sqrt{13}}{2}\)', mt(r'x=\frac{-1+\sqrt{13}}{2}\quad\text{eller}\quad x=\frac{-1-\sqrt{13}}{2}'))],
      r'Talet är \(\frac{-1+\sqrt{13}}{2}\) eller \(\frac{-1-\sqrt{13}}{2}\).', 'Teckna en ekvation. Räkna med bråk i pq-formeln för att få ett exakt svar.',
      ['(-1+sqrt(13))/2', '(-1-sqrt(13))/2'], mangd='x', fmt='uttryck', tol=None, kg='Svara exakt.', mr=False,
      formaga=('modellering', 'procedur'))
    rot(1, -3, (-1 + math.sqrt(13)) / 2, (-1 - math.sqrt(13)) / 2)

    K(E, 4, p('En rektangulär hage byggs mot en vägg. Stängslet är 26 m långt och går längs de tre andra sidorna. Hagen ska ha '
              'arean 60 m². Hur långa kan sidorna vinkelrätt mot väggen vara?') + fig_staket(),
      [li(r'Sidorna mot väggen är \(x\), och sidan längs väggen är \(26-2x\). Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)',
          al(r'x(26-2x)=60', r'26x-2x^2=60')),
       li(r'Dela med \(-2\) och ordna. ' + NORM, mt(r'x^2-13x+30=0')),
       li(PQ, mt(r'x=6{,}5\pm\sqrt{42{,}25-30}=6{,}5\pm3{,}5')),
       li(r'\(x=10\) ger sidan \(26-20=6\) m, och \(x=3\) ger sidan \(26-6=20\) m', p('Båda hagarna har arean 60 m².'))],
      'Sidorna vinkelrätt mot väggen kan vara 10 m eller 3 m.', 'Uttryck sidan längs väggen med x. Teckna sedan arean.', [10, 3],
      mangd='x', mr=False, formaga=('modellering', 'problemlösning'))
    rot(-13, 30, 10, 3)

    K(P, 4, p(r'Lös ekvationen \(x^2-2ax+a^2-9=0\), där \(a\) är en konstant.'),
      [li(NORM + r' med \(p=-2a\) och \(q=a^2-9\). ' + PQ, mt(r'x=a\pm\sqrt{a^2-\left(a^2-9\right)}')),
       li(r'\(a^2\) tar ut varandra under rottecknet', mt(r'x=a\pm\sqrt9=a\pm3'))],
      r'\(x=a+3\) eller \(x=a-3\)', r'Behandla \(a\) som ett tal. Vad är \(p\) och \(q\)?', ['a+3', 'a-3'], mangd='x', fmt='uttryck',
      tol=None, mr=False, formaga=('procedur', 'begrepp'))
    for a in (0, 2.5, -4):
        rot(-2 * a, a * a - 9, a + 3, a - 3)

    # ================================================================== nivå 5
    K(P, 5, p(r'För vilka heltal \(p\) har ekvationen \(x^2+px+6=0\) två lösningar som båda är heltal?'),
      [li(r'Om lösningarna är heltalen \(a\) och \(b\) gäller \(x^2+px+6=(x-a)(x-b)=x^2-(a+b)x+ab\)',
          p(r'Då är \(ab=6\) och \(p=-(a+b)\).')),
       li(r'Heltalspar med produkten 6 och \(p=-(a+b)\)',
          al(r'1\cdot6:\ p=-7,\qquad 2\cdot3:\ p=-5', r'(-1)(-6):\ p=7,\qquad (-2)(-3):\ p=5')),
       li(r'Kontroll med ' + PQ[0].lower() + PQ[1:] + r', till exempel \(p=-5\)', mt(r'x=2{,}5\pm\sqrt{6{,}25-6}=2{,}5\pm0{,}5\quad\Rightarrow\quad x=3\ \text{ eller }\ x=2')),
       li(r'Andra heltal \(p\), till exempel \(p=-6\), ger \(x=3\pm\sqrt3\)', p('Då blir lösningarna inte heltal.'))],
      r'\(p=-7\), \(p=-5\), \(p=5\) eller \(p=7\)', r'Om lösningarna är heltal kan vänsterledet skrivas som \((x-a)(x-b)\). Vad måste \(a\cdot b\) vara?',
      [-7, -5, 5, 7], mangd='p', mr=False, formaga=('problemlösning', 'resonemang'))
    for pp, r1, r2 in [(-7, 1, 6), (-5, 2, 3), (7, -1, -6), (5, -2, -3)]:
        rot(pp, 6, r1, r2)
        assert sorted(pq(pp, 6)) == sorted([r1, r2])

    K(P, 5, p(r'Lös ekvationen \(\left(x^2+x\right)^2-8\left(x^2+x\right)+12=0\).'),
      [li(r'Sätt \(u=x^2+x\). ' + PQ, al(r'u^2-8u+12=0', r'u=4\pm\sqrt{16-12}=4\pm2')),
       li(r'Första fallet \(u=6\): \(x^2+x-6=0\)', mt(r'x=-0{,}5\pm\sqrt{0{,}25+6}=-0{,}5\pm2{,}5\quad\Rightarrow\quad x=2\ \text{ eller }\ x=-3')),
       li(r'Andra fallet \(u=2\): \(x^2+x-2=0\)', mt(r'x=-0{,}5\pm\sqrt{0{,}25+2}=-0{,}5\pm1{,}5\quad\Rightarrow\quad x=1\ \text{ eller }\ x=-2'))],
      r'\(x=-3\), \(x=-2\), \(x=1\) eller \(x=2\)', r'Uttrycket \(x^2+x\) förekommer två gånger. Vad händer om du kallar det \(u\)?',
      [-3, -2, 1, 2], mangd='x', mr=False, formaga=('problemlösning', 'procedur'))
    for x in (-3, -2, 1, 2):
        assert (x * x + x) ** 2 - 8 * (x * x + x) + 12 == 0
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
