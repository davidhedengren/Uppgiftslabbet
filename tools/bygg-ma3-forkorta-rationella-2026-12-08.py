"""Påfyllnad Ma3c/Ma3b forkorta_rationella (8 december 2026), omgång 14 i den löpande Ma3c-påfyllnaden.

Området hade 4 kort på nivå 1 och 4 på nivå 4. Nivå 2 bestod mest av samma mall (”Förenkla uttrycket … Ange för vilka
x uttrycket inte är definierat.”) och nivå 3 av mängdträningskort. Här läggs 32 handskrivna kort till (nivå 1: 12,
nivå 2: 11, nivå 3: 5, nivå 4: 4): bryta ut och förkorta, konjugat- och kvadreringsregeln, pq-faktorisering,
teckenbyte (6 − 2x)/(x − 3), term eller faktor (hitta felet), villkor efter förkortning, hål i förkortade uttryck,
okända koefficienter och polynomdivision.

  Förkorta rationella uttryck 22    Förenkla och ange definitionsvillkor 10

Kurs 1b och 1c, utan räknare. Alla svar räknas om här. Logg: agent/MA3_FORKORTA_RATIONELLA_2026-12-08.md.

  python tools/bygg-ma3-forkorta-rationella-2026-12-08.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))


def _mod(namn, fil):
    s = importlib.util.spec_from_file_location(namn, HERE / fil)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


O = _mod('omg1', 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
PF = _mod('pf', 'bygg-ma3-polynomfunktioner-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 forkorta_rationella 2026-12-08'
OMR = 'forkorta_rationella'
KURS = ['1b', '1c']
FK, FV = 'Förkorta rationella uttryck', 'Förenkla och ange definitionsvillkor'
KONJ = r'Konjugatregeln: \(a^2-b^2=(a+b)(a-b)\)'
BRYT = r'Bryt ut den gemensamma faktorn: \(ab+ac=a(b+c)\)'
FORK = r'Förkorta med en gemensam faktor: \(\frac{ac}{bc}=\frac ab\), där \(c\ne0\)'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
NOLL = r'Nämnaren får inte vara noll: \(\text{nämnare}\ne0\)'
INTE = r'Ange för vilka \(x\) uttrycket inte är definierat.'
MANGD = 'Skriv ett värde i varje svarsfält. Ordningen spelar ingen roll.'


def fork(q, svar, kg=None):
    """Svaret är ett rationellt uttryck som Kunskapsgymmet rättar som förkortat (format förkortat_uttryck)."""
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='förkortat_uttryck')
    if kg:
        q['kgInstruktion'] = kg
    return q


def med_villkor(q, svar, varden):
    """Förkortat uttryck och de x där det ursprungliga uttrycket inte är definierat (som 1.08)."""
    n = len(varden)
    q.update(svarstyp='flera_delar', rättSvar=[svar, list(varden)], svarFormat=['förkortat_uttryck', ['numeriskt'] * n],
             tolerans=[None, [1e-9] * n], svarEtiketter=['förenklat uttryck', 'uttrycket är inte definierat för x ='],
             svarsstruktur='ordnad', kgInstruktion='Skriv alla x-värden i det andra svarsfältet. Ordningen spelar ingen roll.')
    return q


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 1, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    fork(K(FK, 1, p(r'Förkorta \(\dfrac{12x^2}{8x}\). Här är \(x\ne0\).'),
           [li(r'Den största gemensamma faktorn är \(4x\)', al(r'12x^2=4x\cdot3x', r'8x=4x\cdot2')),
            li(FORK, mt(r'\frac{4x\cdot3x}{4x\cdot2}=\frac{3x}{2}'))],
           r'\(\dfrac{3x}{2}\)', 'Vilket tal och vilken potens av x går jämnt upp i både täljaren och nämnaren?', '3x/2'), '3x/2')

    fork(K(FK, 1, p(r'Förkorta \(\dfrac{5x+10}{5}\).'),
           [li(BRYT, mt(r'5x+10=5(x+2)')),
            li(r'Stryk faktorn 5', mt(r'\frac{5(x+2)}{5}=x+2'))],
           r'\(x+2\)', 'Vilket tal finns som faktor i båda termerna i täljaren?', 'x+2'), 'x+2')

    fork(K(FK, 1, p(r'Förkorta \(\dfrac{x(x-7)}{4(x-7)}\). Här är \(x\ne7\).'),
           [li(r'Faktorn \((x-7)\) finns i både täljaren och nämnaren', p(r'Den är inte noll eftersom \(x\ne7\).')),
            li(FORK, mt(r'\frac{x(x-7)}{4(x-7)}=\frac{x}{4}'))],
           r'\(\dfrac{x}{4}\)', 'Vilken parentes finns både över och under bråkstrecket?', 'x/4'), 'x/4')

    r4 = r'\(\dfrac{3x+6}{x+2}\)'
    K(FK, 1, p('Vilket av uttrycken kan förkortas?'),
      [li(r'Bryt ut 3 i täljaren: \(3x+6=3(x+2)\)', mt(r'\frac{3x+6}{x+2}=\frac{3(x+2)}{x+2}=3')),
       li('I de andra bråken finns ingen gemensam faktor', p(r'Till exempel är \(x\) i \(\frac{x+4}{x}\) en term i täljaren, inte en faktor.'))],
      r4, 'Faktorisera täljarna. Finns samma faktor i nämnaren?', r4, formaga=('begrepp',),
      alt=[(r'\(\dfrac{x+2}{x+5}\)', 'Täljaren och nämnaren har ingen gemensam faktor. Man får inte stryka x.'),
           (r'\(\dfrac{x+4}{x}\)', 'x är en term i täljaren, inte en faktor. Den kan inte strykas.'), (r4, None),
           (r'\(\dfrac{2x}{2x+1}\)', '2x är bara en term i nämnaren, så det finns ingen gemensam faktor.')])

    fork(K(FK, 1, p(r'Förkorta \(\dfrac{x^2+3x}{x}\). Här är \(x\ne0\).'),
           [li(BRYT, mt(r'x^2+3x=x(x+3)')),
            li(r'Stryk faktorn \(x\)', mt(r'\frac{x(x+3)}{x}=x+3'))],
           r'\(x+3\)', 'Båda termerna i täljaren innehåller x. Bryt ut det.', 'x+3'), 'x+3')

    K(FV, 1, p(r'Uttrycket \(\dfrac{(x+3)(x-1)}{x+3}\) kan förenklas till \(x-1\).') + p(INTE),
      [li(NOLL, mt(r'x+3=0\quad\Rightarrow\quad x=-3')),
       li(r'Villkoret gäller fast faktorn har strukits', p(r'Det ursprungliga uttrycket har nämnaren \(x+3\), så \(x=-3\) är inte tillåtet.'))],
      r'Uttrycket är inte definierat för \(x=-3\).', 'Titta på nämnaren i det ursprungliga uttrycket.', -3, tol=0)

    r7 = r'\(x\ne0\)'
    K(FV, 1, p(r'Uttrycket \(\dfrac{x(x-2)}{x}\) förenklas till \(x-2\).') + p('Vilket villkor måste gälla för att förenklingen ska stämma?'),
      [li(NOLL, mt(r'x\ne0')),
       li(r'Faktorn \(x\) kan bara strykas när den inte är noll', p(r'För \(x=0\) är det ursprungliga uttrycket \(\frac{0}{0}\), som inte är definierat.'))],
      r7, 'Vilken faktor stryks? När är den noll?', r7, formaga=('begrepp',),
      alt=[(r'\(x\ne2\)', 'För x = 2 är uttrycket 0/2 = 0, vilket går bra.'),
           ('Inget villkor behövs.', 'För x = 0 är nämnaren noll.'), (r7, None),
           (r'\(x\ne-2\)', 'För x = −2 är nämnaren −2, inte noll.')])

    K(FK, 1, p(r'Beräkna värdet av \(\dfrac{x^2-49}{x-7}\) när \(x=13\).'),
      [li(KONJ, mt(r'\frac{x^2-49}{x-7}=\frac{(x+7)(x-7)}{x-7}=x+7')),
       li(r'Sätt in \(x=13\)', mt(r'13+7=20'))],
      'Värdet är 20.', 'Förkorta först. Då blir det enkelt att sätta in x = 13.', 20, tol=0)

    fork(K(FK, 1, p(r'Förkorta \(\dfrac{4x-8}{6x-12}\) så långt som möjligt.'),
           [li(BRYT, al(r'4x-8=4(x-2)', r'6x-12=6(x-2)')),
            li(r'Stryk \((x-2)\) och förkorta \(\frac46\)', mt(r'\frac{4(x-2)}{6(x-2)}=\frac{4}{6}=\frac{2}{3}'))],
           r'\(\dfrac{2}{3}\)', 'Bryt ut ett tal ur både täljaren och nämnaren. Vilken parentes blir gemensam?', '2/3'), '2/3')

    K(FV, 1, p(r'Uttrycket \(\dfrac{x+5}{(x+5)(x-2)}\) kan förkortas till \(\dfrac{1}{x-2}\).') + p(INTE),
      [li(NOLL, mt(r'(x+5)(x-2)=0')),
       li('En produkt är noll när någon faktor är noll', mt(r'x=-5\quad\text{eller}\quad x=2'))],
      r'Uttrycket är inte definierat för \(x=-5\) och \(x=2\).', 'Använd nämnaren före förkortningen.', [-5, 2], tol=0, kg=MANGD, mangd='x')

    fork(K(FK, 1, p(r'Förkorta \(\dfrac{2(x+1)^2}{6(x+1)}\).'),
           [li(r'\((x+1)^2=(x+1)(x+1)\)', mt(r'\frac{2(x+1)(x+1)}{6(x+1)}')),
            li(r'Stryk en faktor \((x+1)\) och förkorta \(\frac26=\frac13\)', mt(r'\frac{x+1}{3}'))],
           r'\(\dfrac{x+1}{3}\)', 'Skriv kvadraten som en produkt av två parenteser.', '(x+1)/3'), '(x+1)/3')

    r12 = 'x är en term i täljaren, inte en faktor. Uttrycket kan inte förkortas.'
    K(FK, 1, p(r'Moa förkortar \(\dfrac{x+6}{x}\) och får svaret 6. Hon har strukit \(x\) i täljaren och nämnaren.') + p('Vad är fel?'),
      [li(r'Man får bara stryka faktorer: \(\frac{ac}{bc}=\frac ab\)', p(r'I täljaren \(x+6\) är \(x\) en term. Täljaren kan inte skrivas som \(x\) gånger något enkelt.')),
       li(r'Pröva med \(x=2\)', p(r'\(\frac{2+6}{2}=4\), inte 6. Moas förenkling stämmer inte.'))],
      r12, 'Är x en faktor eller en term i täljaren?', r12, formaga=('begrepp', 'resonemang'),
      alt=[('Inget, svaret är rätt.', 'Pröva med x = 2: (2 + 6)/2 = 4, inte 6.'),
           ('Hon skulle ha strukit 6 i stället.', 'Inte heller 6 är en faktor i både täljaren och nämnaren.'), (r12, None),
           ('Svaret ska vara 7.', 'Man kan inte stryka x och få ett tal. Uttrycket kan inte förkortas alls.')])

    # ================================================================== nivå 2
    fork(K(FK, 2, p(r'Förkorta \(\dfrac{x^2-100}{2x-20}\).'),
           [li(KONJ, mt(r'x^2-100=(x+10)(x-10)')),
            li(BRYT, mt(r'2x-20=2(x-10)')),
            li(r'Stryk \((x-10)\)', mt(r'\frac{(x+10)(x-10)}{2(x-10)}=\frac{x+10}{2}'))],
           r'\(\dfrac{x+10}{2}\)', 'Faktorisera både täljaren och nämnaren.', '(x+10)/2'), '(x+10)/2')

    fork(K(FK, 2, p(r'Förkorta \(\dfrac{x^2-x-12}{x-4}\).'),
           [li(PQ, mt(r'x^2-x-12=0\quad\Rightarrow\quad x=\frac12\pm\sqrt{\frac14+12}=\frac12\pm\frac72')),
            li(r'Nollställena \(4\) och \(-3\) ger \(x^2-x-12=(x-4)(x+3)\)', mt(r'\frac{(x-4)(x+3)}{x-4}=x+3'))],
           r'\(x+3\)', 'Faktorisera täljaren. Ett av nollställena borde vara 4.', 'x+3'), 'x+3')

    fork(K(FK, 2, p(r'Förkorta \(\dfrac{x^2-8x+16}{x^2-16}\).'),
           [li(r'Kvadreringsregeln: \(a^2-2ab+b^2=(a-b)^2\)', mt(r'x^2-8x+16=(x-4)^2')),
            li(KONJ, mt(r'x^2-16=(x+4)(x-4)')),
            li(r'Stryk en faktor \((x-4)\)', mt(r'\frac{(x-4)(x-4)}{(x+4)(x-4)}=\frac{x-4}{x+4}'))],
           r'\(\dfrac{x-4}{x+4}\)', 'Täljaren är en jämn kvadrat och nämnaren en skillnad mellan två kvadrater.', '(x-4)/(x+4)'), '(x-4)/(x+4)')

    K(FK, 2, p(r'Förkorta \(\dfrac{6-2x}{x-3}\). Här är \(x\ne3\).'),
      [li(r'Bryt ut \(-2\): \(6-2x=-2(x-3)\)', p(r'Kontrollera: \(-2\cdot x+(-2)\cdot(-3)=-2x+6\).')),
       li(FORK, mt(r'\frac{-2(x-3)}{x-3}=-2'))],
      r'\(-2\)', 'Bryt ut −2 ur täljaren. Vad står då kvar i parentesen?', -2, tol=0)

    fork(K(FK, 2, p(r'Förkorta \(\dfrac{x^3+2x^2}{x^2+2x}\).'),
           [li(BRYT, al(r'x^3+2x^2=x^2(x+2)', r'x^2+2x=x(x+2)')),
            li(r'Stryk \(x\) och \((x+2)\)', mt(r'\frac{x\cdot x(x+2)}{x(x+2)}=x'))],
           r'\(x\)', 'Bryt ut den största möjliga faktorn ur både täljaren och nämnaren.', 'x'), 'x')

    med_villkor(K(FV, 2, p(r'Uttrycket är \[\frac{x^2-25}{x^2+5x}\]') + p(r'Förenkla uttrycket och ange för vilka \(x\) det inte är definierat.'),
                  [li(KONJ, mt(r'x^2-25=(x+5)(x-5)')),
                   li(BRYT, mt(r'x^2+5x=x(x+5)')),
                   li(r'Stryk \((x+5)\). Villkoren kommer från nämnaren \(x(x+5)\)', mt(r'\frac{x-5}{x}\qquad x\ne0,\ x\ne-5'))],
                  r'\(\dfrac{x-5}{x}\). Uttrycket är inte definierat för \(x=0\) och \(x=-5\).',
                  'Faktorisera täljaren och nämnaren. Villkoren läser du av före förkortningen.', '(x-5)/x', formaga=('procedur', 'begrepp')),
                '(x-5)/x', [-5, 0])

    K(FV, 2, p(r'Uttrycket \(\dfrac{x^2-2x}{x^2-4}\) kan förkortas till \(\dfrac{x}{x+2}\).')
      + p(r'För vilket \(x\) har det förkortade uttrycket ett värde men inte det ursprungliga?'),
      [li(NOLL + r' i det ursprungliga uttrycket', mt(r'x^2-4=(x+2)(x-2)=0\quad\Rightarrow\quad x=\pm2')),
       li(r'Det förkortade uttrycket saknar bara värde för \(x=-2\)', p(r'För \(x=2\) ger \(\frac{x}{x+2}\) värdet \(\frac{2}{4}=\frac12\), men det ursprungliga uttrycket är inte definierat.'))],
      r'\(x=2\)', 'Vilken faktor stryks vid förkortningen? För vilket x är den noll?', 2, tol=0, formaga=('begrepp', 'resonemang'))

    fork(K(FK, 2, p(r'En rektangel har arean \(x^2+5x+6\) cm² och bredden \(x+3\) cm, där \(x\gt0\).') + p('Skriv ett uttryck för höjden.'),
           [li(r'Höjden är arean delad med bredden: \(h=\frac{A}{b}\)', mt(r'h=\frac{x^2+5x+6}{x+3}')),
            li(r'Täljaren faktoriseras: \(x^2+5x+6=(x+2)(x+3)\)', p(r'Talen 2 och 3 har summan 5 och produkten 6.')),
            li(r'Stryk \((x+3)\)', mt(r'h=\frac{(x+2)(x+3)}{x+3}=x+2'))],
           r'Höjden är \(x+2\) cm.', 'Dela arean med bredden och faktorisera täljaren.', 'x+2', formaga=('modellering', 'procedur')), 'x+2')

    fork(K(FK, 2, p(r'Förkorta \(\dfrac{x^2-9}{3-x}\). Här är \(x\ne3\).'),
           [li(KONJ, mt(r'x^2-9=(x+3)(x-3)')),
            li(r'Byt tecken i nämnaren: \(3-x=-(x-3)\)', mt(r'\frac{(x+3)(x-3)}{-(x-3)}=-(x+3)=-x-3'))],
           r'\(-x-3\)', 'Jämför 3 − x med faktorn x − 3 i täljaren.', '-x-3'), '-x-3')

    K(FV, 2, p(r'Uttrycket \(\dfrac{x-a}{x^2-25}\), där \(a\gt0\), kan förkortas.') + p(r'Bestäm \(a\).'),
      [li(KONJ, mt(r'x^2-25=(x+5)(x-5)')),
       li(r'Täljaren \(x-a\) måste vara en av faktorerna. Med \(a\gt0\) gäller \(x-a=x-5\)', mt(r'a=5'))],
      r'\(a=5\)', 'Faktorisera nämnaren. Vilken av faktorerna kan täljaren vara?', 5, tol=0, formaga=('problemlösning', 'begrepp'))

    r23 = r'\(\dfrac{x}{x+1}\)'
    K(FK, 2, p(r'Vilket uttryck är lika med \(\dfrac{x^2-x}{x^2-1}\) för \(x\ne\pm1\)?'),
      [li(BRYT + r' och konjugatregeln', al(r'x^2-x=x(x-1)', r'x^2-1=(x+1)(x-1)')),
       li(r'Stryk \((x-1)\)', mt(r'\frac{x(x-1)}{(x+1)(x-1)}=\frac{x}{x+1}'))],
      r23, 'Faktorisera täljaren och nämnaren. Vilken faktor är gemensam?', r23, formaga=('procedur',),
      alt=[(r'\(-x\)', 'Man får inte stryka x² mot x² och sedan −x mot −1. Det är termer, inte faktorer.'),
           (r'\(\dfrac{x}{x-1}\)', 'Det är faktorn x − 1 som är gemensam och ska strykas, inte x + 1.'), (r23, None),
           (r'\(\dfrac{1}{x+1}\)', 'Täljaren är x(x − 1). Faktorn x blir kvar när x − 1 stryks.')])

    # ================================================================== nivå 3
    med_villkor(K(FV, 3, p(r'Uttrycket är \[\frac{2x^2-8}{x^2+x-6}\]') + p(r'Förenkla uttrycket och ange för vilka \(x\) det inte är definierat.'),
                  [li(BRYT + ' och konjugatregeln', mt(r'2x^2-8=2(x^2-4)=2(x+2)(x-2)')),
                   li(PQ, mt(r'x^2+x-6=0\ \Rightarrow\ x=-\frac12\pm\frac52,\ \text{så}\ x^2+x-6=(x-2)(x+3)')),
                   li(r'Stryk \((x-2)\). Villkoren kommer från nämnaren \((x-2)(x+3)\)', mt(r'\frac{2(x+2)}{x+3}\qquad x\ne2,\ x\ne-3'))],
                  r'\(\dfrac{2(x+2)}{x+3}\). Uttrycket är inte definierat för \(x=2\) och \(x=-3\).',
                  'Bryt ut 2 i täljaren och faktorisera nämnaren med pq-formeln.', '2(x+2)/(x+3)', formaga=('procedur', 'begrepp')),
                '2(x+2)/(x+3)', [-3, 2])

    fork(K(FK, 3, p(r'Förkorta \(\dfrac{x^3-9x}{x^2-6x+9}\) så långt som möjligt.'),
           [li(BRYT + ' och konjugatregeln', mt(r'x^3-9x=x(x^2-9)=x(x+3)(x-3)')),
            li(r'Kvadreringsregeln: \(a^2-2ab+b^2=(a-b)^2\)', mt(r'x^2-6x+9=(x-3)^2')),
            li(r'Stryk en faktor \((x-3)\)', mt(r'\frac{x(x+3)(x-3)}{(x-3)(x-3)}=\frac{x(x+3)}{x-3}'))],
           r'\(\dfrac{x(x+3)}{x-3}\)', 'Bryt ut x i täljaren först. Nämnaren är en jämn kvadrat.', 'x(x+3)/(x-3)'), 'x(x+3)/(x-3)')

    fork(K(FK, 3, p(r'Förkorta \(\dfrac{(x-2)^2-1}{x-3}\). Här är \(x\ne3\).'),
           [li(r'Täljaren är en skillnad mellan två kvadrater: \(a^2-b^2=(a+b)(a-b)\) med \(a=x-2\), \(b=1\)',
               mt(r'(x-2)^2-1=(x-2+1)(x-2-1)=(x-1)(x-3)')),
            li(r'Stryk \((x-3)\)', mt(r'\frac{(x-1)(x-3)}{x-3}=x-1'))],
           r'\(x-1\)', 'Se (x − 2)² − 1 som a² − b². Vad är a och b?', 'x-1', formaga=('procedur', 'problemlösning')), 'x-1')

    fork(K(FK, 3, p(r'Förkorta \(\dfrac{x^4-1}{x^2+1}\).'),
           [li(r'Konjugatregeln med \(a=x^2\) och \(b=1\): \(a^2-b^2=(a+b)(a-b)\)', mt(r'x^4-1=(x^2+1)(x^2-1)')),
            li(r'Stryk \((x^2+1)\), som aldrig är noll', mt(r'\frac{(x^2+1)(x^2-1)}{x^2+1}=x^2-1'))],
           r'\(x^2-1\)', 'Skriv x⁴ som (x²)². Vilken regel passar då täljaren?', 'x^2-1'), 'x^2-1')

    q28 = K(FV, 3, p(r'Uttrycket \(\dfrac{x^2+bx+c}{x^2-9}\) kan förkortas till \(\dfrac{x-2}{x-3}\).') + p(r'Bestäm \(b\) och \(c\).'),
            [li(KONJ, mt(r'x^2-9=(x+3)(x-3)')),
             li(r'Förkortningen har strukit faktorn \((x+3)\), så täljaren är \((x-2)(x+3)\)', mt(r'\frac{(x-2)(x+3)}{(x-3)(x+3)}=\frac{x-2}{x-3}')),
             li(r'Multiplicera ihop täljaren: \((x-2)(x+3)=x^2+x-6\)', mt(r'b=1,\quad c=-6'))],
            r'\(b=1\) och \(c=-6\)', 'Vilken faktor i nämnaren har strukits? Den måste ha funnits i täljaren.', [1, -6], tol=0,
            formaga=('problemlösning', 'begrepp'))
    PF.ordnad(q28, [1, -6], ['b', 'c'])

    # ================================================================== nivå 4
    fork(K(FK, 4, p(r'Förkorta \(\dfrac{x^3-8}{x^2-4}\) så långt som möjligt.'),
           [li(r'\(x=2\) är ett nollställe till \(x^3-8\), så \((x-2)\) är en faktor', mt(r'\frac{x^3-8}{x-2}=x^2+2x+4\quad\text{(polynomdivision)}')),
            li(KONJ, mt(r'x^2-4=(x+2)(x-2)')),
            li(r'Stryk \((x-2)\). Faktorn \(x^2+2x+4\) har inga reella nollställen', mt(r'\frac{(x-2)(x^2+2x+4)}{(x+2)(x-2)}=\frac{x^2+2x+4}{x+2}'))],
           r'\(\dfrac{x^2+2x+4}{x+2}\)', 'Vad är x³ − 8 för x = 2? Dividera täljaren med x − 2.', '(x^2+2x+4)/(x+2)',
           formaga=('procedur', 'problemlösning')), '(x^2+2x+4)/(x+2)')

    K(FV, 4, p(r'Bestäm talet \(a\) så att \(\dfrac{x^2+ax-10}{x^2-4}\) kan förkortas. Det finns två möjliga värden.'),
      [li(KONJ, mt(r'x^2-4=(x+2)(x-2)')),
       li(r'Täljaren måste ha faktorn \((x-2)\) eller \((x+2)\) och därför vara noll för \(x=2\) eller \(x=-2\)',
          al(r'x=2:\ 4+2a-10=0\ \Rightarrow\ a=3', r'x=-2:\ 4-2a-10=0\ \Rightarrow\ a=-3')),
       li(r'Pröva: \(x^2+3x-10=(x+5)(x-2)\) och \(x^2-3x-10=(x-5)(x+2)\)', p('Båda täljarna har en faktor gemensam med nämnaren.'))],
      r'\(a=3\) eller \(a=-3\)', 'Täljaren och nämnaren ska ha en gemensam faktor. Vilka faktorer har nämnaren?', [-3, 3], tol=0,
      kg=MANGD, mangd='a', formaga=('problemlösning', 'begrepp'))

    fork(K(FK, 4, p(r'Förkorta \(\dfrac{(x+1)^2-4}{x^2+4x+3}\) så långt som möjligt.'),
           [li(r'Täljaren: \(a^2-b^2=(a+b)(a-b)\) med \(a=x+1\), \(b=2\)', mt(r'(x+1)^2-4=(x+3)(x-1)')),
            li(PQ, mt(r'x^2+4x+3=0\ \Rightarrow\ x=-2\pm1,\ \text{så}\ x^2+4x+3=(x+1)(x+3)')),
            li(r'Stryk \((x+3)\)', mt(r'\frac{(x+3)(x-1)}{(x+1)(x+3)}=\frac{x-1}{x+1}'))],
           r'\(\dfrac{x-1}{x+1}\)', 'Multiplicera inte ut täljaren. Se den som a² − b².', '(x-1)/(x+1)',
           formaga=('procedur', 'problemlösning')), '(x-1)/(x+1)')

    q32 = K(FV, 4, p(r'För funktionen \(R\) gäller att \(R(x)=\dfrac{x^2-x-6}{x^2-9}\).')
            + p(r'För ett värde på \(x\) saknar \(R(x)\) värde, fast det förkortade uttrycket har ett värde där. Bestäm detta \(x\) och värdet som det förkortade uttrycket har.'),
            [li(PQ, mt(r'x^2-x-6=0\ \Rightarrow\ x=\frac12\pm\frac52,\ \text{så}\ x^2-x-6=(x-3)(x+2)')),
             li(KONJ + r'. Stryk \((x-3)\)', mt(r'R(x)=\frac{(x-3)(x+2)}{(x-3)(x+3)}=\frac{x+2}{x+3},\quad x\ne\pm3')),
             li(r'För \(x=3\) saknar \(R\) värde, men \(\frac{x+2}{x+3}\) har värdet \(\frac56\)', p(r'För \(x=-3\) saknar båda uttrycken värde.'))],
            r'\(x=3\). Det förkortade uttrycket har värdet \(\dfrac56\) där.', 'Förkorta R(x). Vilken faktor försvinner?', [3, 5 / 6],
            formaga=('begrepp', 'problemlösning'))
    PF.ordnad(q32, [3, 5 / 6], ['x', 'värde'])
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
