r"""Påfyllnad Ma2 multiplicera parenteser (9 december 2026), omgång 19 i den löpande Ma2-påfyllnaden.

Området hade 46 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): utveckla
produkter av två och tre parenteser, areamodell (figur), vilken utveckling som är rätt (flerval), koefficienter, förenkla
skillnader av produkter, ekvationer där \(x^2\) tar ut varandra, gräsmatta som ändras, kvadrat mot rektangel, bestämma
konstanter, öppen låda av ett papper (figur) och heltal i följd. Inga svar upprepar ett annat kort i området. Alla svar räknas
om här. Logg: agent/MA2_MULTIPLICERA_PARENTESER_2026-12-09.md.

  python tools/bygg-ma2-multiplicera-parenteser-2026-12-09.py [--skriv]
"""
import sys
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, INK, BLA  # noqa: E402

G = Omgang('multiplicera_parenteser', 1, K2ABC, 'ma2 multiplicera parenteser 2026-12-09')
K = G.K
U, F = 'Utveckla produkter av parenteser', 'Förenkla och bestämma konstanter'
MULT = r'Varje term gånger varje term: \((a+b)(c+d)=ac+ad+bc+bd\)'
JFR = r'Identiska polynom har samma koefficienter: \(x^2\)-, \(x\)- och konstanttermer jämförs var för sig'


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='förenklat_polynom')
    return q


def t(x, y, s, size=15, anchor='middle', italic=False):
    st = ' font-style="italic"' if italic else ''
    return f'<text x="{x}" y="{y}" fill="{INK}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}"{st}>{s}</text>'


def fig_areamodell():
    x0, y0, a, b, c, d = 50, 30, 180, 45, 90, 150
    b_ = [f'<rect x="{x0}" y="{y0}" width="{a + b}" height="{c + d}" fill="#dbe9f4" stroke="{BLA}" stroke-width="2"/>',
          f'<line x1="{x0 + a}" y1="{y0}" x2="{x0 + a}" y2="{y0 + c + d}" stroke="{BLA}" stroke-width="1.5"/>',
          f'<line x1="{x0}" y1="{y0 + c}" x2="{x0 + a + b}" y2="{y0 + c}" stroke="{BLA}" stroke-width="1.5"/>',
          t(x0 + a / 2, y0 - 9, '2x', italic=True), t(x0 + a + b / 2, y0 - 9, '1'),
          t(x0 - 9, y0 + c / 2 + 5, 'x', anchor='end', italic=True), t(x0 - 9, y0 + c + d / 2 + 5, '5', anchor='end')]
    return svg(300, 285, ''.join(b_), 'En rektangel uppdelad i fyra delar. Överkanten är 2x och 1, vänsterkanten är x och 5.')


def fig_lada():
    x0, y0, w, h, s = 60, 30, 300, 200, 40
    b_ = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#dbe9f4" stroke="{BLA}" stroke-width="2"/>']
    for cx, cy in [(x0, y0), (x0 + w - s, y0), (x0, y0 + h - s), (x0 + w - s, y0 + h - s)]:
        b_.append(f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#ffffff" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 3"/>')
    for x1, y1, x2, y2 in [(x0 + s, y0 + s, x0 + w - s, y0 + s), (x0 + s, y0 + h - s, x0 + w - s, y0 + h - s),
                           (x0 + s, y0 + s, x0 + s, y0 + h - s), (x0 + w - s, y0 + s, x0 + w - s, y0 + h - s)]:
        b_.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLA}" stroke-width="1" stroke-dasharray="3 3"/>')
    b_ += [t(x0 + w / 2, y0 + h + 22, '30 cm'), t(x0 - 9, y0 + h / 2 + 5, '20 cm', anchor='end'),
           t(x0 + s / 2, y0 - 7, 'x', italic=True), t(x0 - 7, y0 + s / 2 + 5, 'x', anchor='end', italic=True)]
    return svg(390, 265, ''.join(b_), 'Ett papper som är 30 cm långt och 20 cm brett. I varje hörn är en kvadrat med sidan x streckad.')


def bygg():
    # ================================================================== nivå 1
    UT(U, 1, p(r'Utveckla och förenkla \((x+6)(x+1)\).'),
       [li(MULT, mt(r'(x+6)(x+1)=x\cdot x+x\cdot1+6\cdot x+6\cdot1')),
        li(r'Lägg ihop \(x\)-termerna \(x+6x=7x\)', mt(r'x^2+7x+6'))],
       r'\(x^2+7x+6\)', 'Multiplicera båda termerna i den första parentesen med båda termerna i den andra.', svar='x^2+7x+6')

    UT(U, 1, p(r'Utveckla och förenkla \((y-5)(y+8)\).'),
       [li(MULT, mt(r'(y-5)(y+8)=y^2+8y-5y-40')),
        li(r'Lägg ihop \(8y-5y=3y\)', mt(r'y^2+3y-40'))],
       r'\(y^2+3y-40\)', r'Tänk på tecknen: vad blir \(-5\) gånger \(8\)?', svar='y^2+3y-40')

    UT(U, 1, p(r'Ta bort parenteserna i \((3x+2)(x+4)\) och förenkla.'),
       [li(MULT, mt(r'(3x+2)(x+4)=3x^2+12x+2x+8')),
        li(r'Lägg ihop \(12x+2x=14x\)', mt(r'3x^2+14x+8'))],
       r'\(3x^2+14x+8\)', r'Börja med \(3x\cdot x\). Fyra produkter ska bli av, sedan slår du ihop \(x\)-termerna.', svar='3x^2+14x+8')

    UT(U, 1, p(r'Skriv \((a+1)(a-9)\) som ett polynom utan parenteser.'),
       [li(MULT, mt(r'(a+1)(a-9)=a^2-9a+a-9')),
        li(r'Lägg ihop \(-9a+a=-8a\)', mt(r'a^2-8a-9'))],
       r'\(a^2-8a-9\)', r'Multiplicera varje term med varje term. Hur många \(a\) blir det totalt?',
       svar='a^2-8a-9')

    UT(U, 1, p('Figuren visar en rektangel som är uppdelad i fyra mindre rektanglar. Teckna arean av varje del och skriv sedan '
               'hela arean som ett förenklat polynom.') + fig_areamodell(),
       [li(r'Delarnas areor, bredd gånger höjd', mt(r'2x\cdot x=2x^2,\quad 1\cdot x=x,\quad 2x\cdot5=10x,\quad 1\cdot5=5')),
        li(r'Hela arean är \((2x+1)(x+5)\), summan av delarna', mt(r'2x^2+x+10x+5=2x^2+11x+5'))],
       r'\(2x^2+11x+5\)', 'Varje del är en rektangel. Multiplicera kanten ovanför delen med kanten till vänster om den.',
       svar='2x^2+11x+5', formaga=('begrepp', 'procedur'))

    r = r'\(2x^2+5x-3\)'
    K(U, 1, p(r'Vilken av utvecklingarna är rätt för \((2x-1)(x+3)\)?'),
      [li(MULT, mt(r'(2x-1)(x+3)=2x^2+6x-x-3')),
       li(r'Lägg ihop \(6x-x=5x\)', mt(r'2x^2+5x-3'))],
      r'\((2x-1)(x+3)=2x^2+5x-3\)', 'Räkna ut alla fyra produkterna och jämför sedan med alternativen.', r, fmt='text',
      alt=[(r'\(2x^2-3\)', r'Här saknas \(x\)-termerna \(6x\) och \(-x\). Varje term ska multipliceras med varje term.'),
           (r, None),
           (r'\(2x^2+6x-3\)', r'Produkten \(-1\cdot x=-x\) har fallit bort. Den ska läggas ihop med \(6x\).'),
           (r'\(2x^2+5x+3\)', r'Konstanttermen är \(-1\cdot3=-3\), inte \(+3\).')])

    UT(F, 1, p(r'Förenkla \((x+5)(x+2)-x^2\).'),
       [li(MULT, mt(r'(x+5)(x+2)=x^2+2x+5x+10=x^2+7x+10')),
        li(r'\(x^2\) och \(-x^2\) tar ut varandra', mt(r'x^2+7x+10-x^2=7x+10'))],
       r'\(7x+10\)', r'Utveckla produkten först. Vad händer sedan med \(x^2\)-termerna?', svar='7x+10')

    UT(U, 1, p(r'Utveckla och förenkla \((2-x)(4+x)\).'),
       [li(MULT, mt(r'(2-x)(4+x)=8+2x-4x-x^2')),
        li(r'Lägg ihop \(2x-4x=-2x\) och ordna termerna', mt(r'-x^2-2x+8'))],
       r'\(-x^2-2x+8\)', r'Vad blir \(-x\) gånger \(x\)? Ordna svaret med \(x^2\)-termen först.', svar='-x^2-2x+8')

    K(F, 1, p(r'Vilket tal står framför \(x^2\) när du utvecklar \((4x-1)(3x+2)\)?'),
      [li(r'Bara produkten av \(x\)-termerna ger en \(x^2\)-term: \(4x\cdot3x=12x^2\)', p(r'De andra tre produkterna ger \(x\)-termer eller en konstant.')),
       li(r'Hela utvecklingen: \((4x-1)(3x+2)=12x^2+8x-3x-2\)', mt(r'12x^2+5x-2'))],
      r'Talet framför \(x^2\) är 12.', r'Vilka två termer måste multipliceras för att det ska bli en \(x^2\)-term?', 12, formaga=('begrepp',))

    UT(U, 1, p(r'Multiplicera \((5a+2)\) med \((a-1)\) och förenkla.'),
       [li(MULT, mt(r'(5a+2)(a-1)=5a^2-5a+2a-2')),
        li(r'Lägg ihop \(-5a+2a=-3a\)', mt(r'5a^2-3a-2'))],
       r'\(5a^2-3a-2\)', r'Fyra produkter: \(5a\cdot a\), \(5a\cdot(-1)\), \(2\cdot a\) och \(2\cdot(-1)\).', svar='5a^2-3a-2')

    UT(F, 1, p(r'Förenkla \(2(x+3)+(x+1)(x+2)\).'),
       [li(r'Distributiva lagen och ' + MULT[0].lower() + MULT[1:], al(r'2(x+3)=2x+6', r'(x+1)(x+2)=x^2+2x+x+2=x^2+3x+2')),
        li(r'Lägg ihop termer av samma slag', mt(r'2x+6+x^2+3x+2=x^2+5x+8'))],
       r'\(x^2+5x+8\)', r'Gör en del i taget. Lägg sedan ihop \(x\)-termerna och konstanterna var för sig.', svar='x^2+5x+8')

    UT(U, 1, p(r'En rektangulär trädgård är \(x+7\) meter lång och \(x-2\) meter bred. Skriv trädgårdens area som ett förenklat polynom.'),
       [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', mt(r'A=(x+7)(x-2)')),
        li(MULT, mt(r'x^2-2x+7x-14=x^2+5x-14'))],
       r'Arean är \(x^2+5x-14\) m².', 'Arean är längden gånger bredden. Multiplicera parenteserna.', svar='x^2+5x-14',
       formaga=('procedur', 'modellering'))

    # ================================================================== nivå 2
    UT(U, 2, p(r'Utveckla och förenkla \((2x+3)(3x-4)\).'),
       [li(MULT, mt(r'(2x+3)(3x-4)=6x^2-8x+9x-12')),
        li(r'Lägg ihop \(-8x+9x=x\)', mt(r'6x^2+x-12'))],
       r'\(6x^2+x-12\)', r'Var noga med tecknen när du multiplicerar med \(-4\).', svar='6x^2+x-12')

    UT(U, 2, p(r'Utveckla och förenkla \(-2(x-4)(x+1)\).'),
       [li(MULT, mt(r'(x-4)(x+1)=x^2+x-4x-4=x^2-3x-4')),
        li(r'Multiplicera varje term med \(-2\)', mt(r'-2\left(x^2-3x-4\right)=-2x^2+6x+8'))],
       r'\(-2x^2+6x+8\)', r'Multiplicera ihop parenteserna först. Multiplicera sedan varje term med \(-2\).', svar='-2x^2+6x+8')

    UT(F, 2, p(r'Förenkla så långt som möjligt: \[(x+2)(x+6)-(x+3)(x+4).\]'),
       [li(MULT, al(r'(x+2)(x+6)=x^2+8x+12', r'(x+3)(x+4)=x^2+7x+12')),
        li('Minustecknet byter tecken på varje term i den andra produkten', mt(r'x^2+8x+12-x^2-7x-12=x'))],
       r'\(x\)', 'Sätt den andra produkten inom en parentes innan du tar bort minustecknet.', svar='x')

    UT(U, 2, p(r'Utveckla och förenkla \(x(x+2)(x-5)\).'),
       [li(MULT, mt(r'(x+2)(x-5)=x^2-5x+2x-10=x^2-3x-10')),
        li(r'Multiplicera varje term med \(x\)', mt(r'x\left(x^2-3x-10\right)=x^3-3x^2-10x'))],
       r'\(x^3-3x^2-10x\)', 'Multiplicera ihop två av faktorerna först och sedan med den tredje.', svar='x^3-3x^2-10x')

    UT(U, 2, p(r'Utveckla och förenkla \(\left(x^2+1\right)(x-3)\).'),
       [li(MULT, mt(r'\left(x^2+1\right)(x-3)=x^2\cdot x-3x^2+x-3')),
        li(r'Termerna har olika grad, så inget kan läggas ihop', mt(r'x^3-3x^2+x-3'))],
       r'\(x^3-3x^2+x-3\)', r'Vad blir \(x^2\cdot x\)? Kontrollera sedan om några termer är av samma slag.', svar='x^3-3x^2+x-3')

    K(F, 2, p(r'Lös ekvationen \((x+5)(x-1)=x^2+11\).'),
      [li(MULT, mt(r'(x+5)(x-1)=x^2-x+5x-5=x^2+4x-5')),
       li(r'\(x^2\) finns i båda leden och tar ut varandra', al(r'x^2+4x-5=x^2+11', r'4x=16')),
       li(r'Dela med 4', mt(r'x=4'))],
      r'\(x=4\)', r'Utveckla vänsterledet. Vad händer med \(x^2\) när du jämför leden?', 4)
    assert (4 + 5) * (4 - 1) == 4 ** 2 + 11

    K(F, 2, p(r'Bestäm konstanten \(b\) så att \[(x-3)(x+b)=x^2+2x-15\] gäller för alla \(x\).'),
      [li(MULT, mt(r'(x-3)(x+b)=x^2+bx-3x-3b=x^2+(b-3)x-3b')),
       li(JFR, al(r'b-3=2\quad\Rightarrow\quad b=5', r'\text{Kontroll: }-3b=-15'))],
      r'\(b=5\)', r'Utveckla vänsterledet och jämför \(x\)-termen eller konstanttermen med högerledet.', 5,
      formaga=('procedur', 'begrepp'))

    UT(U, 2, p(r'En kvadratisk gräsmatta har sidan \(x\) meter. Den görs om så att den blir 3 m längre och 2 m smalare. '
               r'Skriv den nya gräsmattans area som ett förenklat polynom.'),
       [li(r'Nya sidor: \(x+3\) och \(x-2\). Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', mt(r'A=(x+3)(x-2)')),
        li(MULT, mt(r'x^2-2x+3x-6=x^2+x-6'))],
       r'Arean är \(x^2+x-6\) m².', r'Skriv först de nya sidlängderna med \(x\). Multiplicera dem sedan.', svar='x^2+x-6',
       formaga=('procedur', 'modellering'))

    UT(U, 2, p(r'Utveckla och förenkla \((a+2b)(3a-b)\).'),
       [li(MULT, mt(r'(a+2b)(3a-b)=3a^2-ab+6ab-2b^2')),
        li(r'Lägg ihop \(-ab+6ab=5ab\)', mt(r'3a^2+5ab-2b^2'))],
       r'\(3a^2+5ab-2b^2\)', r'\(ab\) och \(ba\) är termer av samma slag. Lägg ihop dem.', svar='3a^2+5ab-2b^2')

    UT(F, 2, p(r'Förenkla \((3x-1)(x+2)-3\left(x^2+1\right)\).'),
       [li(MULT, mt(r'(3x-1)(x+2)=3x^2+6x-x-2=3x^2+5x-2')),
        li(r'Multiplicera in \(-3\) och lägg ihop', mt(r'3x^2+5x-2-3x^2-3=5x-5'))],
       r'\(5x-5\)', r'Utveckla den första produkten. Glöm inte att \(-3\) ska multipliceras med båda termerna i den sista parentesen.',
       svar='5x-5')

    # ================================================================== nivå 3
    a23 = Fraction(4, 3)
    K(F, 3, p(r'Bestäm konstanten \(a\) så att \((x+a)(x+4)\) får lika stor \(x\)-koefficient som konstantterm när den utvecklas.'),
      [li(MULT, mt(r'(x+a)(x+4)=x^2+4x+ax+4a=x^2+(a+4)x+4a')),
       li(r'\(x\)-koefficienten \(a+4\) ska vara lika med konstanttermen \(4a\)', al(r'a+4=4a', r'4=3a\quad\Rightarrow\quad a=\frac43'))],
      r'\(a=\frac43\)', r'Utveckla och samla \(x\)-termerna. Vilket uttryck står framför \(x\), och vilket är konstanttermen?', float(a23),
      formaga=('problemlösning', 'begrepp'))
    assert a23 + 4 == 4 * a23

    K(F, 3, p(r'Lös ekvationen \((2x+1)(x-3)=(2x-1)(x+2)\).'),
      [li(MULT + ' i båda leden', al(r'(2x+1)(x-3)=2x^2-6x+x-3=2x^2-5x-3', r'(2x-1)(x+2)=2x^2+4x-x-2=2x^2+3x-2')),
       li(r'\(2x^2\) tar ut varandra', al(r'-5x-3=3x-2', r'-8x=1')),
       li(r'Dela med \(-8\)', mt(r'x=-\frac18'))],
      r'\(x=-\frac18\)', r'Utveckla båda leden. Vad händer med \(2x^2\)?', -0.125)
    assert (2 * -0.125 + 1) * (-0.125 - 3) == (2 * -0.125 - 1) * (-0.125 + 2)

    K(F, 3, p(r'En kvadrat har sidan \(x+4\) cm och en rektangel har sidorna \(x+3\) cm och \(x+5\) cm. '
              'Hur mycket större är kvadratens area än rektangelns?'),
      [li(r'Kvadratens area: \((x+4)(x+4)\)', mt(r'x^2+4x+4x+16=x^2+8x+16')),
       li(r'Rektangelns area: ' + r'\((x+3)(x+5)\)', mt(r'x^2+5x+3x+15=x^2+8x+15')),
       li('Skillnaden', mt(r'x^2+8x+16-\left(x^2+8x+15\right)=1'))],
      r'Kvadratens area är 1 cm² större, oavsett \(x\).', 'Teckna båda areorna och utveckla. Subtrahera sedan.', 1, enhet='cm²',
      formaga=('problemlösning', 'resonemang'))

    q = K(F, 3, p(r'Bestäm konstanterna \(a\) och \(b\) så att \[(ax-2)(x+b)=4x^2+10x-6\] gäller för alla \(x\).'),
          [li(MULT, mt(r'(ax-2)(x+b)=ax^2+abx-2x-2b=ax^2+(ab-2)x-2b')),
           li(JFR, al(r'x^2:\quad a=4', r'\text{konstant}:\quad -2b=-6\quad\Rightarrow\quad b=3')),
           li(r'Kontroll av \(x\)-termen', mt(r'ab-2=4\cdot3-2=10'))],
          r'\(a=4\) och \(b=3\)', r'Utveckla och jämför först \(x^2\)-termen och konstanttermen. Kontrollera sedan \(x\)-termen.', [4, 3],
          formaga=('procedur', 'begrepp'))
    ordnad(q, [4, 3], ['a', 'b'])

    UT(U, 3, p(r'Multiplicera ihop de tre parenteserna i \((x+1)(x+2)(x-3)\) och förenkla.'),
       [li(MULT, mt(r'(x+1)(x+2)=x^2+2x+x+2=x^2+3x+2')),
        li(r'Multiplicera varje term i \(x^2+3x+2\) med \(x\) och med \(-3\)', mt(r'x^3-3x^2+3x^2-9x+2x-6')),
        li(r'\(-3x^2+3x^2=0\) och \(-9x+2x=-7x\)', mt(r'x^3-7x-6'))],
       r'\(x^3-7x-6\)', r'Multiplicera ihop två parenteser först. Varje term i resultatet ska sedan gånger både \(x\) och \(-3\).',
       svar='x^3-7x-6')

    # ================================================================== nivå 4
    q = K(F, 4, p(r'Bestäm konstanterna \(a\) och \(b\) så att \[(x+a)\left(x^2-2x+b\right)=x^3+3x^2-7x+15\] gäller för alla \(x\).'),
          [li(MULT, mt(r'x^3-2x^2+bx+ax^2-2ax+ab=x^3+(a-2)x^2+(b-2a)x+ab')),
           li(JFR, al(r'x^2:\quad a-2=3\quad\Rightarrow\quad a=5', r'x:\quad b-2a=-7\quad\Rightarrow\quad b=-7+10=3')),
           li('Kontroll av konstanttermen', mt(r'ab=5\cdot3=15'))],
          r'\(a=5\) och \(b=3\)', r'Utveckla och samla termerna efter grad. Börja med \(x^2\)-termen, som bara innehåller \(a\).', [5, 3],
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [5, 3], ['a', 'b'])

    UT(U, 4, p(r'Ett rektangulärt papper är 30 cm långt och 20 cm brett. I varje hörn klipps en kvadrat med sidan \(x\) cm bort. '
               'Kanterna viks sedan upp till en öppen låda. Skriv lådans volym som ett förenklat polynom.') + fig_lada(),
       [li(r'Lådans mått: botten \((30-2x)\) gånger \((20-2x)\) och höjden \(x\). Volym: \(V=\text{längd}\cdot\text{bredd}\cdot\text{höjd}\)',
           mt(r'V=x(30-2x)(20-2x)')),
        li(MULT, mt(r'(30-2x)(20-2x)=600-60x-40x+4x^2=4x^2-100x+600')),
        li(r'Multiplicera varje term med \(x\)', mt(r'V=4x^3-100x^2+600x'))],
       r'Volymen är \(4x^3-100x^2+600x\) cm³.', 'Hur mycket kortare blir varje sida när en kvadrat klipps bort i båda ändarna? '
       'Vad blir lådans höjd?', svar='4x^3-100x^2+600x', formaga=('modellering', 'problemlösning'))

    K(F, 4, p(r'Lös ekvationen \((x+2)(x+3)-(x-1)(x+4)=3x\).'),
      [li(MULT, al(r'(x+2)(x+3)=x^2+5x+6', r'(x-1)(x+4)=x^2+3x-4')),
       li('Minustecknet byter tecken på varje term i den andra produkten', mt(r'x^2+5x+6-x^2-3x+4=2x+10')),
       li(r'Lös \(2x+10=3x\)', mt(r'x=10'))],
      r'\(x=10\)', 'Förenkla vänsterledet först. Sätt den andra produkten inom parentes innan du tar bort minustecknet.', 10)
    assert (10 + 2) * (10 + 3) - (10 - 1) * (10 + 4) == 30

    # ================================================================== nivå 5
    K(F, 5, p(r'Fyra på varandra följande heltal är \(n\), \(n+1\), \(n+2\) och \(n+3\). Produkten av de två största är 98 större än '
              r'produkten av de två minsta. Bestäm \(n\).'),
      [li(r'Teckna skillnaden mellan produkterna', mt(r'(n+2)(n+3)-n(n+1)=98')),
       li(MULT, al(r'(n+2)(n+3)=n^2+5n+6', r'n(n+1)=n^2+n')),
       li(r'\(n^2\) tar ut varandra', al(r'n^2+5n+6-n^2-n=4n+6', r'4n+6=98\quad\Rightarrow\quad n=23'))],
      r'\(n=23\). Talen är 23, 24, 25 och 26.', r'Teckna de två produkterna med \(n\) och ställ upp en ekvation för skillnaden.', 23,
      formaga=('problemlösning', 'modellering'))
    assert 25 * 26 - 23 * 24 == 98

    q = K(F, 5, p(r'Bestäm konstanterna \(a\), \(b\) och \(c\) så att \[\left(x^2+ax+2\right)(x+b)=x^3+5x^2+cx+6\] gäller för alla \(x\).'),
          [li(MULT, mt(r'x^3+bx^2+ax^2+abx+2x+2b=x^3+(a+b)x^2+(ab+2)x+2b')),
           li(JFR + r'. Börja med konstanttermen', al(r'2b=6\quad\Rightarrow\quad b=3', r'a+b=5\quad\Rightarrow\quad a=2')),
           li(r'\(x\)-termen ger \(c\)', mt(r'c=ab+2=2\cdot3+2=8'))],
          r'\(a=2\), \(b=3\) och \(c=8\)', 'Utveckla och samla termerna efter grad. Vilken koefficient innehåller bara en okänd?', [2, 3, 8],
          formaga=('problemlösning', 'procedur'))
    ordnad(q, [2, 3, 8], ['a', 'b', 'c'])
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
