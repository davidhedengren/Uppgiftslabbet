"""Påfyllnad Ma3c/Ma3b faktorisera_polynom (8 december 2026), omgång 12 i den löpande Ma3c-påfyllnaden.

Området hade inga kort på nivå 4, bara 6 kort i familjen Faktorform och nollställen och många kort på nivå 3 med
fyra likadana deluppgifter. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4):
bryta ut, konjugat- och kvadreringsreglerna baklänges, pq-formeln, nollställen ur faktorform och graf, hitta felet,
gruppering, polynomdivision, rätblockets kanter, perfekta kvadrater, x⁴ − 81, polynom med parameter och
tredjegradspolynom ur nollställen.

  Faktorisera polynom 17    Faktorform och nollställen 15

Kurs 1b och 1c, utan räknare. Alla svar räknas om här. Logg: agent/MA3_FAKTORISERA_POLYNOM_2026-12-08.md.

  python tools/bygg-ma3-faktorisera-polynom-2026-12-08.py [--skriv]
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

O.TILLAGD = TILLAGD = 'ma3 faktorisera_polynom 2026-12-08'
OMR = 'faktorisera_polynom'
KURS = ['1b', '1c']
FP, FN = 'Faktorisera polynom', 'Faktorform och nollställen'
BRYT = r'Bryt ut den gemensamma faktorn: \(ab+ac=a(b+c)\)'
KONJ = r'Konjugatregeln baklänges: \(a^2-b^2=(a+b)(a-b)\)'
KVP = r'Kvadreringsregeln baklänges: \(a^2+2ab+b^2=(a+b)^2\)'
KVM = r'Kvadreringsregeln baklänges: \(a^2-2ab+b^2=(a-b)^2\)'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
NOLL = r'Nollproduktmetoden: \(ab=0\) om \(a=0\) eller \(b=0\)'
FS = r'Faktorsatsen: om \(p(a)=0\) är \((x-a)\) en faktor i \(p(x)\)'
PROD = 'Svara som en produkt.'
MANGD = 'Skriv ett nollställe i varje svarsfält. Ordningen spelar ingen roll.'


def fakt(q, svar):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='faktoriserat', kgInstruktion=PROD)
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
    fakt(K(FP, 1, p(r'Faktorisera \(5x^2-15x\).'),
           [li(r'Båda termerna innehåller faktorn \(5x\)', al(r'5x^2=5x\cdot x', r'15x=5x\cdot3')),
            li(BRYT, mt(r'5x^2-15x=5x(x-3)'))],
           r'\(5x(x-3)\)', 'Vilken är den största faktorn som finns i båda termerna?', '5x(x-3)'), '5x(x-3)')

    fakt(K(FP, 1, p(r'Faktorisera \(x^2-49\).'),
           [li(r'Båda termerna är kvadrater: \(x^2\) och \(49=7^2\)', mt(r'x^2-49=x^2-7^2')),
            li(KONJ, mt(r'x^2-7^2=(x+7)(x-7)'))],
           r'\((x+7)(x-7)\)', 'Skriv 49 som en kvadrat. Vilken regel passar en skillnad mellan två kvadrater?', '(x+7)(x-7)'), '(x+7)(x-7)')

    fakt(K(FP, 1, p(r'Faktorisera \(x^2+10x+25\).'),
           [li(r'Första och sista termen är kvadrater: \(x^2\) och \(25=5^2\)', mt(r'2\cdot x\cdot5=10x\ \text{stämmer med mittentermen}')),
            li(KVP, mt(r'x^2+10x+25=(x+5)^2'))],
           r'\((x+5)^2\)', 'Är mittentermen två gånger produkten av x och 5?', '(x+5)^2'), '(x+5)^2')

    fakt(K(FP, 1, p(r'Faktorisera \(4x^3+8x^2\) så långt som möjligt.'),
           [li(r'Den största gemensamma faktorn är \(4x^2\)', al(r'4x^3=4x^2\cdot x', r'8x^2=4x^2\cdot2')),
            li(BRYT, mt(r'4x^3+8x^2=4x^2(x+2)'))],
           r'\(4x^2(x+2)\)', 'Både talet 4 och x² finns i båda termerna.', '4x^2(x+2)'), '4x^2(x+2)')

    fakt(K(FP, 1, p(r'Faktorisera \(9x^2-1\).'),
           [li(r'Båda termerna är kvadrater: \(9x^2=(3x)^2\) och \(1=1^2\)', mt(r'9x^2-1=(3x)^2-1^2')),
            li(KONJ, mt(r'(3x)^2-1^2=(3x+1)(3x-1)'))],
           r'\((3x+1)(3x-1)\)', 'Vilket uttryck i kvadrat blir 9x²?', '(3x+1)(3x-1)'), '(3x+1)(3x-1)')

    fakt(K(FP, 1, p(r'Faktorisera \(x^2-x-6\).'),
           [li(PQ, mt(r'x^2-x-6=0\quad\Rightarrow\quad x=\frac12\pm\sqrt{\frac14+6}=\frac12\pm\frac52')),
            li(r'Nollställena \(3\) och \(-2\) ger faktorerna \((x-3)\) och \((x+2)\)', mt(r'x^2-x-6=(x-3)(x+2)'))],
           r'\((x-3)(x+2)\)', 'Bestäm polynomets nollställen. Varje nollställe a ger en faktor (x − a).', '(x-3)(x+2)'), '(x-3)(x+2)')

    fakt(K(FN, 1, p(r'Ett andragradspolynom \(p(x)\) har nollställena \(1\) och \(-4\). Koefficienten framför \(x^2\) är 1.')
           + p(r'Skriv \(p(x)\) i faktorform.'),
           [li(r'Varje nollställe \(a\) ger en faktor \((x-a)\)', al(r'x=1:\ (x-1)', r'x=-4:\ (x-(-4))=(x+4)')),
            li(r'Koefficienten 1 framför \(x^2\) ger ingen extra faktor', mt(r'p(x)=(x-1)(x+4)'))],
           r'\(p(x)=(x-1)(x+4)\)', 'Nollstället −4 ger en faktor med plustecken.', '(x-1)(x+4)'), '(x-1)(x+4)')

    K(FN, 1, p(r'Bestäm nollställena till \(p(x)=(2x-6)(x+1)\).'),
      [li(NOLL, mt(r'2x-6=0\quad\text{eller}\quad x+1=0')),
       li('Lös varje faktor för sig', al(r'2x=6\ \Rightarrow\ x=3', r'x=-1'))],
      r'Nollställena är \(x=3\) och \(x=-1\).', 'Produkten är noll när någon av faktorerna är noll.', [3, -1], tol=0, kg=MANGD, mangd='x',
      formaga=('procedur', 'begrepp'))

    K(FN, 1, p(r'Polynomet \(p(x)=x(x+2)(x-7)\) har tre nollställen.') + p('Vilket är det största nollstället?'),
      [li(NOLL, al(r'x=0', r'x+2=0\ \Rightarrow\ x=-2', r'x-7=0\ \Rightarrow\ x=7')),
       li(r'Jämför \(0\), \(-2\) och \(7\)', mt(r'x=7\ \text{är störst}'))],
      r'Det största nollstället är \(x=7\).', 'Sätt varje faktor lika med noll. Faktorn x ger också ett nollställe.', 7, tol=0,
      formaga=('begrepp',))

    K(FN, 1, p(r'Polynomet \(p(x)=x^2+bx+c\) kan skrivas \((x-1)(x-5)\).') + p(r'Bestäm \(c\).'),
      [li(r'Multiplicera ut faktorformen', mt(r'(x-1)(x-5)=x^2-5x-x+5=x^2-6x+5')),
       li(r'Konstanttermen är produkten av \(-1\) och \(-5\)', mt(r'c=5'))],
      r'\(c=5\)', 'Multiplicera ut parenteserna och jämför konstanttermerna.', 5, tol=0, formaga=('begrepp', 'procedur'))

    K(FN, 1, p(r'Ett polynom har faktorformen \(p(x)=3(x-1)(x+2)\).') + p(r'Bestäm \(p(0)\).'),
      [li(r'Sätt in \(x=0\) i faktorformen', mt(r'p(0)=3(0-1)(0+2)')),
       li('Multiplicera faktorerna', mt(r'p(0)=3\cdot(-1)\cdot2=-6'))],
      r'\(p(0)=-6\)', 'Du behöver inte multiplicera ut. Sätt in x = 0 direkt.', -6, tol=0, formaga=('procedur',))

    g = PF.graf(-4, 5, -8, 8, lambda x: (x + 2) * (x - 3), [-3, -2, -1, 1, 2, 3, 4], [-6, -4, -2, 2, 4, 6],
                'Grafen till ett andragradspolynom som skär x-axeln i x = −2 och x = 3', -3.6, 4.6, pkt=((-2, 0, '', 0, 0), (3, 0, '', 0, 0)))
    fakt(K(FN, 1, p(r'Figuren visar grafen till \(p(x)=x^2+bx+c\).') + g + p(r'Skriv \(p(x)\) i faktorform.'),
           [li('Grafen skär x-axeln i nollställena', mt(r'x=-2\quad\text{och}\quad x=3')),
            li(r'Varje nollställe \(a\) ger en faktor \((x-a)\)', mt(r'p(x)=(x+2)(x-3)'))],
           r'\(p(x)=(x+2)(x-3)\)', 'Var skär grafen x-axeln?', '(x+2)(x-3)'), '(x+2)(x-3)')

    # ================================================================== nivå 2
    fakt(K(FP, 2, p(r'Faktorisera \(2x^2-8\) fullständigt.'),
           [li(BRYT, mt(r'2x^2-8=2(x^2-4)')),
            li(KONJ, mt(r'2(x^2-4)=2(x+2)(x-2)'))],
           r'\(2(x+2)(x-2)\)', 'Bryt ut 2 först. Kan det som blir kvar faktoriseras igen?', '2(x+2)(x-2)'), '2(x+2)(x-2)')

    fakt(K(FP, 2, p(r'Faktorisera \(3x^3-12x^2+12x\) fullständigt.'),
           [li(BRYT, mt(r'3x^3-12x^2+12x=3x(x^2-4x+4)')),
            li(KVM, mt(r'x^2-4x+4=(x-2)^2\quad\Rightarrow\quad3x(x-2)^2'))],
           r'\(3x(x-2)^2\)', 'Bryt ut 3x. Känner du igen parentesen?', '3x(x-2)^2'), '3x(x-2)^2')

    fakt(K(FP, 2, p(r'Faktorisera \(3x^2-3x-18\) fullständigt.'),
           [li(BRYT, mt(r'3x^2-3x-18=3(x^2-x-6)')),
            li(r'Nollställena till \(x^2-x-6\) med pq-formeln: \(x=\frac12\pm\frac52\)', mt(r'x^2-x-6=(x-3)(x+2)\quad\Rightarrow\quad3(x-3)(x+2)'))],
           r'\(3(x-3)(x+2)\)', 'Bryt ut 3 så att koefficienten framför x² blir 1.', '3(x-3)(x+2)'), '3(x-3)(x+2)')

    r = r'\(2x(x^2-9)\)'
    K(FP, 2, p('Vilket av uttrycken är inte fullständigt faktoriserat?'),
      [li(KONJ, mt(r'x^2-9=(x+3)(x-3)')),
       li(r'Parentesen \((x^2-9)\) kan delas upp i två faktorer till', mt(r'2x(x^2-9)=2x(x+3)(x-3)'))],
      r, 'Kan någon av parenteserna faktoriseras igen?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(2x(x+3)(x-3)\)', 'Alla faktorer är av första graden. Det går inte att faktorisera mer.'),
           (r'\((x+1)^2\)', 'Faktorn (x + 1) står två gånger. Det är fullständigt faktoriserat.'),
           (r, None),
           (r'\(x(x^2+4)\)', 'x² + 4 har inga reella nollställen och kan inte faktoriseras med reella tal.')])

    fakt(K(FP, 2, p(r'Faktorisera \(x^4-9x^2\) fullständigt.'),
           [li(BRYT, mt(r'x^4-9x^2=x^2(x^2-9)')),
            li(KONJ, mt(r'x^2(x^2-9)=x^2(x+3)(x-3)'))],
           r'\(x^2(x+3)(x-3)\)', 'Bryt ut x². Vad blir kvar?', 'x^2(x+3)(x-3)'), 'x^2(x+3)(x-3)')

    K(FN, 2, p(r'Lös ekvationen \(x^3-9x=0\).'),
      [li(BRYT, mt(r'x^3-9x=x(x^2-9)=x(x+3)(x-3)')),
       li(NOLL, mt(r'x=0\quad x=-3\quad x=3'))],
      r'\(x=0\), \(x=-3\) och \(x=3\)', 'Faktorisera vänsterledet först. Dela inte med x, då försvinner en lösning.', [0, -3, 3], tol=0,
      kg='Skriv en lösning i varje svarsfält. Ordningen spelar ingen roll.', mangd='x', formaga=('procedur',))

    fakt(K(FN, 2, p(r'Ett andragradspolynom har nollställena 2 och 5. Grafen skär y-axeln i \((0,\,20)\).') + p(r'Skriv polynomet i faktorform.'),
           [li(r'Nollställena ger \(p(x)=k(x-2)(x-5)\)', p(r'Konstanten k bestäms av att \(p(0)=20\).')),
            li(r'Sätt in \(x=0\)', mt(r'k(0-2)(0-5)=10k=20\quad\Rightarrow\quad k=2')),
            li('Faktorformen med k = 2', mt(r'p(x)=2(x-2)(x-5)'))],
           r'\(p(x)=2(x-2)(x-5)\)', 'Skriv p(x) = k(x − 2)(x − 5) och använd punkten (0, 20).', '2(x-2)(x-5)'), '2(x-2)(x-5)')

    K(FN, 2, p(r'Polynomet \(p(x)=x^2-10x+25\) har bara ett nollställe.') + p('Vilket?'),
      [li(KVM, mt(r'x^2-10x+25=(x-5)^2')),
       li(r'\((x-5)^2=0\) bara när \(x=5\)', mt(r'x=5\ \text{är ett dubbelt nollställe}'))],
      r'Nollstället är \(x=5\).', 'Känner du igen en kvadreringsregel?', 5, tol=0, formaga=('begrepp', 'procedur'))

    K(FN, 2, p(r'Lös ekvationen \(x^3+6x^2+9x=0\).'),
      [li(BRYT, mt(r'x(x^2+6x+9)=0')),
       li(KVP, mt(r'x(x+3)^2=0\quad\Rightarrow\quad x=0\ \text{eller}\ x=-3'))],
      r'\(x=0\) och \(x=-3\)', 'Bryt ut x och titta på parentesen.', [0, -3], tol=0, kg='Skriv en lösning i varje svarsfält. Ordningen spelar ingen roll.',
      mangd='x', formaga=('procedur',))

    r = r'Det ska vara \(x(x-9)\). Man bryter ut \(x\), det finns ingen konjugatregel här.'
    K(FP, 2, p(r'Lisa ska faktorisera \(x^2-9x\) och skriver \((x+3)(x-3)\).') + p('Vad är fel?'),
      [li(r'Kontrollera genom att multiplicera ut: \((x+3)(x-3)=x^2-9\)', p('Det är inte samma polynom. Termen −9x har blivit −9.')),
       li(BRYT, mt(r'x^2-9x=x(x-9)'))],
      r, 'Multiplicera ut Lisas svar. Får du tillbaka x² − 9x?', r, fmt='text', formaga=('resonemang', 'begrepp'),
      alt=[(r'Det ska vara \((x+9)(x-9)\).', r'Det blir \(x^2-81\), inte \(x^2-9x\).'),
           ('Inget, svaret stämmer.', r'\((x+3)(x-3)=x^2-9\). Termen \(-9x\) innehåller x, men \(-9\) gör det inte.'),
           (r, None),
           (r'Det ska vara \((x-3)^2\).', r'\((x-3)^2=x^2-6x+9\), inte \(x^2-9x\).')])

    fakt(K(FP, 2, p(r'Faktorisera \(4x^2-12x+9\).'),
           [li(r'Första och sista termen är kvadrater: \(4x^2=(2x)^2\) och \(9=3^2\)', mt(r'2\cdot2x\cdot3=12x\ \text{stämmer med mittentermen}')),
            li(KVM, mt(r'4x^2-12x+9=(2x-3)^2'))],
           r'\((2x-3)^2\)', 'Vilka uttryck i kvadrat blir 4x² och 9? Stämmer mittentermen?', '(2x-3)^2'), '(2x-3)^2')

    # ================================================================== nivå 3
    fakt(K(FN, 3, p(r'Polynomet \(p(x)=x^3-7x+6\) har nollstället \(x=1\).') + p(r'Faktorisera \(p(x)\) fullständigt.'),
           [li(FS, mt(r'p(1)=1-7+6=0\quad\Rightarrow\quad(x-1)\ \text{är en faktor}')),
            li(r'Polynomdivision: \(\frac{x^3-7x+6}{x-1}\)', mt(r'\frac{x^3-7x+6}{x-1}=x^2+x-6')),
            li(r'Nollställena till \(x^2+x-6\) med pq-formeln: \(x=-\frac12\pm\frac52\)', mt(r'x^2+x-6=(x-2)(x+3)\quad\Rightarrow\quad p(x)=(x-1)(x-2)(x+3)'))],
           r'\(p(x)=(x-1)(x-2)(x+3)\)', 'Dela p(x) med (x − 1). Faktorisera sedan kvoten.', '(x-1)(x-2)(x+3)'), '(x-1)(x-2)(x+3)')

    fakt(K(FP, 3, p(r'Faktorisera \(x^3-3x^2-x+3\) fullständigt.'),
           [li(r'Gruppera två och två: \(x^2(x-3)-1\cdot(x-3)\)', mt(r'x^3-3x^2-x+3=x^2(x-3)-(x-3)')),
            li(r'Bryt ut den gemensamma faktorn \((x-3)\)', mt(r'(x-3)(x^2-1)')),
            li(KONJ, mt(r'(x-3)(x+1)(x-1)'))],
           r'\((x-3)(x+1)(x-1)\)', 'Bryt ut x² ur de två första termerna. Vad står kvar i de två sista?', '(x-3)(x+1)(x-1)'), '(x-3)(x+1)(x-1)')

    PF.ordnad(K(FN, 3, p(r'Polynomet \(p(x)=x^3+ax^2+bx\) har nollställena \(2\) och \(-5\).') + p(r'Bestäm \(a\) och \(b\).'),
                [li(r'Det finns ingen konstantterm, så \(x=0\) är också ett nollställe', mt(r'p(x)=x(x-2)(x+5)')),
                 li('Multiplicera ut faktorformen och ordna efter grad', mt(r'x(x^2+3x-10)=x^3+3x^2-10x')),
                 li('Jämför koefficienterna', mt(r'a=3,\quad b=-10'))],
                r'\(a=3\) och \(b=-10\)', 'Bryt ut x ur p(x). Vilket nollställe ger faktorn x?', [3, -10], formaga=('problemlösning', 'procedur')),
              [3, -10], ['a', 'b'])

    fakt(K(FP, 3, p(r'Ett rätblock har volymen \(V(x)=x^3+5x^2+6x\) cm³. Rätblockets kanter kan skrivas som förstagradsuttryck i \(x\).')
           + p('Skriv volymen som en produkt av tre kanter.'),
           [li(BRYT, mt(r'x^3+5x^2+6x=x(x^2+5x+6)')),
            li(r'Nollställena till \(x^2+5x+6\) med pq-formeln: \(x=-\frac52\pm\frac12\)', mt(r'x^2+5x+6=(x+2)(x+3)\quad\Rightarrow\quad V(x)=x(x+2)(x+3)'))],
           r'Kanterna är \(x\), \(x+2\) och \(x+3\) cm: \(V(x)=x(x+2)(x+3)\).', 'Bryt ut x och faktorisera det som blir kvar.', 'x(x+2)(x+3)',
           formaga=('problemlösning', 'modellering')), 'x(x+2)(x+3)')

    K(FP, 3, p(r'Bestäm det positiva talet \(k\) så att \(x^2+kx+9\) kan skrivas som en kvadrat \((x+a)^2\).'),
      [li(KVP, mt(r'(x+a)^2=x^2+2ax+a^2')),
       li(r'Jämför konstanttermerna och mittentermerna', mt(r'a^2=9\ \Rightarrow\ a=3\quad\Rightarrow\quad k=2a=6'))],
      r'\(k=6\)', 'Multiplicera ut (x + a)² och jämför med x² + kx + 9.', 6, tol=0, formaga=('problemlösning', 'begrepp'))

    # ================================================================== nivå 4
    fakt(K(FP, 4, p(r'Faktorisera \(x^4-81\) så långt som möjligt med reella koefficienter.'),
           [li(KONJ, mt(r'x^4-81=(x^2)^2-9^2=(x^2+9)(x^2-9)')),
            li('Konjugatregeln en gång till', mt(r'x^2-9=(x+3)(x-3)\quad\Rightarrow\quad(x^2+9)(x+3)(x-3)')),
            li(r'\(x^2+9\) har inga reella nollställen', p(r'\(x^2+9\ge9\) för alla x, så faktorn kan inte delas upp mer.'))],
           r'\((x^2+9)(x+3)(x-3)\)', 'Skriv x⁴ som (x²)². Använd konjugatregeln två gånger.', '(x^2+9)(x+3)(x-3)', formaga=('problemlösning', 'procedur')),
         '(x^2+9)(x+3)(x-3)')

    K(FN, 4, p(r'Polynomet \(p(x)=x^3-2x^2+kx+6\) har nollstället \(x=3\).') + p(r'Bestäm alla nollställen till \(p(x)\).'),
      [li(r'Sätt in \(x=3\) och bestäm \(k\)', mt(r'27-18+3k+6=0\quad\Rightarrow\quad k=-5')),
       li(r'Polynomdivision med \((x-3)\)', mt(r'\frac{x^3-2x^2-5x+6}{x-3}=x^2+x-2')),
       li(r'Nollställena till \(x^2+x-2\) med pq-formeln: \(x=-\frac12\pm\frac32\)', mt(r'x=1\quad\text{och}\quad x=-2'))],
      r'Nollställena är \(x=3\), \(x=1\) och \(x=-2\).', 'Bestäm k först. Dela sedan med faktorn som hör till x = 3.', [3, 1, -2], tol=0, kg=MANGD,
      mangd='x', formaga=('problemlösning', 'procedur'))

    g = PF.graf(-2, 4, -8, 12, lambda x: 2 * (x - 2) ** 2 * (x + 1), [1, 2, 3], [-4, 4, 8],
                'Grafen till ett tredjegradspolynom som skär x-axeln i x = −1, tangerar x-axeln i x = 2 och går genom punkten (0, 8)',
                -1.35, 3.1, pkt=((0, 8, '(0, 8)', 8, -8), (-1, 0, '', 0, 0), (2, 0, '', 0, 0)))
    fakt(K(FN, 4, p(r'Figuren visar grafen till ett tredjegradspolynom \(p(x)\). Grafen skär x-axeln i \(x=-1\), tangerar den i \(x=2\) och går genom \((0,\,8)\).')
           + g + p(r'Skriv \(p(x)\) i faktorform.'),
           [li(r'Ett nollställe där grafen tangerar x-axeln är dubbelt', mt(r'p(x)=k(x+1)(x-2)^2')),
            li(r'Sätt in punkten \((0,\,8)\)', mt(r'k\cdot1\cdot(-2)^2=4k=8\quad\Rightarrow\quad k=2')),
            li('Faktorformen med k = 2', mt(r'p(x)=2(x+1)(x-2)^2'))],
           r'\(p(x)=2(x+1)(x-2)^2\)', 'Vilken faktor hör till nollstället där grafen bara nuddar x-axeln?', '2(x+1)(x-2)^2',
           formaga=('problemlösning', 'begrepp')), '2(x+1)(x-2)^2')

    K(FN, 4, p(r'Ett tredjegradspolynom \(p(x)\) har nollställena \(-1\), \(2\) och \(4\), och \(p(0)=16\).') + p(r'Bestäm \(p(3)\).'),
      [li(r'Nollställena ger \(p(x)=k(x+1)(x-2)(x-4)\)', mt(r'p(0)=k\cdot1\cdot(-2)\cdot(-4)=8k=16\quad\Rightarrow\quad k=2')),
       li(r'Sätt in \(x=3\)', mt(r'p(3)=2\cdot4\cdot1\cdot(-1)=-8'))],
      r'\(p(3)=-8\)', 'Skriv p(x) med en okänd konstant framför faktorerna och använd p(0) = 16.', -8, tol=0, formaga=('problemlösning', 'procedur'))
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
