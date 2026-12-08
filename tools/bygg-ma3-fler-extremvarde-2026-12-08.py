"""Påfyllnad Ma3c optimering, fler_extremvarde (8 december 2026), omgång 27 i den löpande Ma3c-påfyllnaden.

Området hade 62 kort men bara 3 på nivå 1. Nivå 2 var till stor del samma mall ”… modelleras av f(x) = −ax² + bx + c.
Bestäm det x-värde som ger störst …”. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5,
nivå 4: 4): derivatans nollställe när derivatan är given, avläsning i graf, teckentabell, max eller min med
andraderivatan, växande funktion på ett slutet intervall, vad som ska undersökas på ett intervall, ändpunkt som
största värde, terrasspunkt, staket mot en vägg, prishöjningar, öppen låda, hage i två delar, närmaste punkt på en
linje, genomsnittlig kostnad, parameter i en tredjegradsfunktion, rektangel under en parabel och en
produktionsgräns som gör att maximum hamnar i en ändpunkt.

  Ekonomisk optimering 13    Optimering i givna modeller 19

Kurs 1b och 1c. Alla svar räknas om här.
Logg: agent/MA3_FLER_EXTREMVARDE_2026-12-08.md.

  python tools/bygg-ma3-fler-extremvarde-2026-12-08.py [--skriv]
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
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, ORA, BLA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 fler_extremvarde 2026-12-08'
OMR = 'fler_extremvarde'
KURS = ['1b', '1c']
FE, FG = 'Ekonomisk optimering', 'Optimering i givna modeller'
NOLL = r'Största eller minsta värde där \(f^{\prime}(x)=0\)'
DER = r'Deriveringsregeln: \(D(x^n)=nx^{n-1}\)'
INT = r'Slutet intervall: jämför \(f\) i derivatans nollställen och i ändpunkterna'


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def tabell(huvud, rader):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>' for r in rader)
    return f'<table class="data" style="width:100%;max-width:420px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 3, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FE, 1, p(r'Ett café räknar med att vinsten \(V(x)\) kr per dag beror på antalet bakade bullar \(x\). Derivatan är \(V^{\prime}(x)=60-4x\).')
      + p('Hur många bullar ger störst vinst?'),
      [li(NOLL, mt(r'60-4x=0\quad\Rightarrow\quad x=15')),
       li(r'Derivatan byter tecken från + till −', p(r'För \(x\lt15\) är \(V^{\prime}(x)\gt0\) och för \(x\gt15\) är \(V^{\prime}(x)\lt0\). Det är ett maximum.'))],
      'Vinsten blir störst med 15 bullar.', r'Derivatan är given. När är den 0?', 15, tol=0)

    P = H.Plot(0, 80, 0, 105, 360, 260, 46, 18, 18, 40)
    P.axlar(range(0, 81, 10), range(0, 101, 20), 'x', 'V')
    P.kurva(lambda x: -0.05 * (x - 40) ** 2 + 90, 0, 80, BLA)
    K(FE, 1, p(r'Grafen visar vinsten \(V(x)\) tusen kronor när ett företag säljer \(x\) hundra produkter.')
      + P.svg('Graf till V(x): en nedåtvänd parabel med högsta punkten där x är 40 och V är 90')
      + p(r'Vid vilket värde på \(x\) är vinsten störst?'),
      [li(r'Största värdet är grafens högsta punkt, där \(V^{\prime}(x)=0\)', p(r'Tangenten i toppen har lutningen 0.')),
       li('Läs av', mt(r'x=40\quad(V=90)'))],
      r'\(x=40\)', 'Vinsten är störst där grafen har sin högsta punkt.', 40, tol=0, formaga=('begrepp',))

    r3 = 'En lokal maximipunkt'
    K(FG, 1, p(r'Derivatan \(f^{\prime}(x)\) byter tecken från positiv till negativ när \(x=3\).') + p(r'Vad har grafen till \(f\) där?'),
      [li(r'\(f^{\prime}(x)\gt0\) till vänster om 3', p(r'Grafen växer fram till \(x=3\).')),
       li(r'\(f^{\prime}(x)\lt0\) till höger om 3', p(r'Grafen avtar efter \(x=3\), så den har en topp där.'))],
      r3, r'Växer eller avtar grafen före och efter \(x=3\)?', r3, fmt='text', formaga=('begrepp',),
      alt=[('En lokal minimipunkt', 'Vid en minimipunkt byter derivatan tecken från negativ till positiv.'),
           ('En terrasspunkt', 'Vid en terrasspunkt har derivatan samma tecken på båda sidor.'),
           (r3, None)])

    K(FG, 1, p(r'Teckentabellen gäller funktionen \(f\). Det gäller att \(f(2)=7\).')
      + tabell([r'\(x\)', '', '2', ''], [[r"\(f^{\prime}(x)\)", '+', '0', '−'], [r'\(f(x)\)', '↗', 'max', '↘']])
      + p(r'Vilket är det största värdet som \(f\) har?'),
      [li('Läs teckentabellen', p(r'\(f\) växer fram till \(x=2\) och avtar sedan. Det finns inga andra extrempunkter.')),
       li(r'Största värdet: \(f(2)\)', mt(r'f(2)=7'))],
      r'Det största värdet är 7.', r'Var slutar funktionen att växa? Vilket värde har \(f\) där?', 7, tol=0, formaga=('begrepp',))

    K(FE, 1, p(r'Kostnaden \(K(x)\) kr för att tillverka \(x\) enheter har derivatan \(K^{\prime}(x)=2x-40\).') + p(r'Vid vilket värde på \(x\) är kostnaden lägst?'),
      [li(NOLL, mt(r'2x-40=0\quad\Rightarrow\quad x=20')),
       li(r'Derivatan byter tecken från − till +', p(r'Kostnaden minskar före \(x=20\) och ökar efter. Det är ett minimum.'))],
      r'\(x=20\)', r'Kostnaden är lägst där derivatan byter tecken från − till +. Lös \(K^{\prime}(x)=0\).', 20, tol=0)

    K(FG, 1, p(r'Temperaturen i ett rum är \(T(t)=-(t-4)^2+25\) °C, där \(t\) är tiden i timmar.') + p('Vilken är den högsta temperaturen?'),
      [li(r'\((t-4)^2\ge0\)', p(r'Termen \(-(t-4)^2\) är som störst, 0, när \(t=4\).')),
       li('Högsta temperaturen', mt(r'T(4)=0+25=25')),
       li(r'Kontroll med derivatan: \(T^{\prime}(t)=-2(t-4)\)', p(r'\(T^{\prime}(4)=0\).'))],
      'Den högsta temperaturen är 25 °C.', r'När är \(-(t-4)^2\) som störst?', 25, tol=0, enhet='°C')

    r7 = 'En maximipunkt'
    K(FG, 1, p(r'För funktionen \(f\) gäller att \(f^{\prime}(5)=0\) och \(f^{\prime\prime}(5)=-2\).') + p(r'Vad har grafen till \(f\) i \(x=5\)?'),
      [li(r'\(f^{\prime}(5)=0\)', p(r'Tangenten har lutningen 0 där.')),
       li(r'\(f^{\prime\prime}(5)\lt0\)', p('Grafen är böjd nedåt, så punkten är en maximipunkt.'))],
      r7, r'Vad säger tecknet på andraderivatan om hur grafen är böjd?', r7, fmt='text', formaga=('begrepp',),
      alt=[('En minimipunkt', r'Då skulle \(f^{\prime\prime}(5)\) vara positiv.'),
           (r7, None),
           ('En terrasspunkt', r'En terrasspunkt kräver att derivatan inte byter tecken. Här visar \(f^{\prime\prime}(5)\lt0\) att den byter.')])

    K(FE, 1, p(r'En vinstfunktion \(V\) är växande på hela intervallet \(0\le x\le6\). Det gäller att \(V(0)=3\) och \(V(6)=15\).')
      + p('Vilket är det största värdet på vinsten i intervallet?'),
      [li('Växande funktion', p('Vinsten ökar hela tiden, så den är störst i högra ändpunkten.')),
       li(r'Största värdet i högra ändpunkten: \(V(6)\)', mt(r'V(6)=15'))],
      'Det största värdet är 15.', 'Om funktionen bara växer, var i intervallet är den störst?', 15, tol=0, formaga=('begrepp',))

    K(FE, 1, p(r'Intäkten är \(I(x)=x(100-x)\) kr när priset är \(x\) kr. Derivatan är \(I^{\prime}(x)=100-2x\).')
      + p('Vilket pris ger störst intäkt?'),
      [li(NOLL, mt(r'100-2x=0\quad\Rightarrow\quad x=50')),
       li('Nedåtvänd parabel', p(r'\(I(x)=100x-x^2\) har en topp, så \(x=50\) ger maximum.'))],
      'Priset 50 kr ger störst intäkt.', r'Derivatan är given. Lös \(I^{\prime}(x)=0\).', 50, tol=0, enhet='kr')

    K(FG, 1, p(r'Arean av en rektangel är \(A(x)=x(20-x)\) cm², och \(A^{\prime}(x)=20-2x\).') + p('Hur stor kan arean högst bli?'),
      [li(NOLL, mt(r'20-2x=0\quad\Rightarrow\quad x=10')),
       li(r'Sätt in \(x=10\)', mt(r'A(10)=10\cdot10=100'))],
      'Arean kan högst bli 100 cm².', r'Bestäm först \(x\) där \(A^{\prime}(x)=0\). Sätt sedan in det i \(A(x)\).', 100, tol=0, enhet='cm²')

    Q = H.Plot(0, 600, 0, 100, 360, 260, 46, 18, 18, 40)
    Q.axlar(range(0, 601, 100), range(0, 101, 20), 'x', 'M')
    Q.kurva(lambda x: 45 + (x - 300) ** 2 / 2000, 0, 600, BLA)
    K(FE, 1, p(r'Grafen visar kostnaden \(M(x)\) kr per enhet när ett företag tillverkar \(x\) enheter.')
      + Q.svg('Graf till M(x): en uppåtvänd kurva med lägsta punkten där x är 300 och M är 45')
      + p('Vilken är den lägsta kostnaden per enhet?'),
      [li(r'Lägsta värdet är grafens lägsta punkt, där \(M^{\prime}(x)=0\)', p(r'Tangenten i botten har lutningen 0.')),
       li('Läs av', mt(r'M(300)=45'))],
      'Den lägsta kostnaden är 45 kr per enhet.', 'Frågan gäller kostnaden, det värde som står på M-axeln.',
      45, tol=0, enhet='kr', formaga=('begrepp',))

    r12 = 'Derivatans nollställen i intervallet och intervallets ändpunkter'
    K(FG, 1, p(r'Man söker det största värdet av en funktion \(f\) på intervallet \(a\le x\le b\).') + p(r'Vilka \(x\)-värden måste undersökas?'),
      [li(INT, p('Det största värdet kan ligga i en topp, men också i en ändpunkt om funktionen växer eller avtar där.'))],
      r12, 'Kan det största värdet ligga i kanten av intervallet?', r12, fmt='text', formaga=('begrepp',),
      alt=[('Bara derivatans nollställen', 'Det största värdet kan ligga i en ändpunkt.'),
           ('Bara intervallets ändpunkter', 'En topp inne i intervallet kan vara högre än ändpunkterna.'),
           (r12, None),
           (r'Bara \(x=0\)', r'\(x=0\) behöver inte ens ligga i intervallet.')])

    # ================================================================== nivå 2
    K(FE, 2, p(r'Vinsten är \(V(x)=-x^2+50x-400\) tusen kronor när \(x\) tusen varor säljs.') + p('Hur stor kan vinsten högst bli?'),
      [li(DER, mt(r'V^{\prime}(x)=-2x+50')),
       li(NOLL, mt(r'-2x+50=0\quad\Rightarrow\quad x=25')),
       li(r'Sätt in \(x=25\)', mt(r'V(25)=-625+1250-400=225'))],
      'Den största vinsten är 225 tusen kronor.', r'Bestäm \(x\) där \(V^{\prime}(x)=0\) och sätt in det i \(V(x)\).', 225, tol=0)

    K(FG, 2, p(r'En boll kastas uppåt. Höjden är \(h(t)=-4{,}9t^2+19{,}6t+1{,}5\) m efter \(t\) sekunder.') + p('Hur högt kommer bollen?'),
      [li(DER, mt(r'h^{\prime}(t)=-9{,}8t+19{,}6')),
       li(NOLL, mt(r'-9{,}8t+19{,}6=0\quad\Rightarrow\quad t=2')),
       li(r'Sätt in \(t=2\)', mt(r'h(2)=-19{,}6+39{,}2+1{,}5=21{,}1'))],
      'Bollen kommer 21,1 m högt.', 'När är bollen högst? Derivatan är 0 i toppen.', 21.1, tol=0.05, mr=True, enhet='m')

    K(FE, 2, p(r'En biograf räknar med att sälja \(N(p)=600-2p\) biljetter när priset är \(p\) kr.') + p('Vilket pris ger störst intäkt?'),
      [li('Intäkt = pris · antal', mt(r'I(p)=p(600-2p)=600p-2p^2')),
       li(DER, mt(r"I^{\prime}(p)=600-4p")),
       li(NOLL, mt(r'600-4p=0\quad\Rightarrow\quad p=150'))],
      'Priset 150 kr ger störst intäkt.', 'Intäkten är pris gånger antal sålda biljetter.', 150, tol=0, enhet='kr')

    K(FG, 2, p(r'Bestäm det största värdet av \(f(x)=x^2-4x+1\) på intervallet \(0\le x\le5\).'),
      [li(DER, mt(r'f^{\prime}(x)=2x-4=0\quad\Rightarrow\quad x=2')),
       li(INT, al(r'f(0)&=1', r'f(2)&=-3', r'f(5)&=6')),
       li('Jämför värdena', p(r'\(x=2\) ger ett minimum. Det största värdet, 6, ligger i ändpunkten \(x=5\).'))],
      'Det största värdet är 6.', r'Derivatans nollställe ger här ett minimum. Var ligger då det största värdet?', 6, tol=0)

    K(FG, 2, p(r'Bestäm det minsta värdet av \(f(x)=x^3-3x\) på intervallet \(-2\le x\le3\).'),
      [li(DER, mt(r'f^{\prime}(x)=3x^2-3=0\quad\Rightarrow\quad x=\pm1')),
       li(INT, al(r'f(-2)&=-8+6=-2', r'f(-1)&=-1+3=2', r'f(1)&=1-3=-2', r'f(3)&=27-9=18')),
       li('Det minsta av värdena', mt(r'-2'))],
      r'Det minsta värdet är \(-2\).', 'Jämför funktionsvärdena i båda nollställena och i båda ändpunkterna.', -2, tol=0)

    K(FG, 2, p('En rektangulär hage ska byggas mot en husvägg. Mot väggen behövs inget staket, och det finns 40 m staket till de tre andra sidorna.')
      + p(r'Om sidorna vinkelräta mot väggen är \(x\) m blir arean \(A(x)=x(40-2x)\) m².') + p('Hur stor kan arean högst bli?'),
      [li(DER, mt(r'A(x)=40x-2x^2\quad\Rightarrow\quad A^{\prime}(x)=40-4x')),
       li(NOLL, mt(r'40-4x=0\quad\Rightarrow\quad x=10')),
       li(r'Sätt in \(x=10\)', mt(r'A(10)=10\cdot20=200'))],
      'Arean kan högst bli 200 m².', r'Multiplicera ut \(A(x)\) innan du deriverar.', 200, tol=0, enhet='m²')

    K(FE, 2, p(r'Kostnaden för att tillverka \(x\) enheter är \(K(x)=0{,}5x^2-30x+800\) kr.') + p('Vilken är den lägsta kostnaden?'),
      [li(DER, mt(r'K^{\prime}(x)=x-30=0\quad\Rightarrow\quad x=30')),
       li(r'Sätt in \(x=30\)', mt(r'K(30)=450-900+800=350'))],
      'Den lägsta kostnaden är 350 kr.', r'Var är \(K^{\prime}(x)=0\)? Frågan gäller kostnaden, inte \(x\).', 350, tol=0, enhet='kr')

    K(FE, 2, p(r'En buss åker med 80 resenärer när biljetten kostar 200 kr. För varje höjning med 10 kr väntas 2 resenärer färre. '
               r'Intäkten blir då \(I(x)=(200+10x)(80-2x)\) kr, där \(x\) är antalet höjningar.')
      + p('Vilket biljettpris ger störst intäkt?'),
      [li(r'Multiplicera ut \((200+10x)(80-2x)\)', mt(r'I(x)=16\,000+400x-20x^2')),
       li(DER, mt(r'I^{\prime}(x)=400-40x=0\quad\Rightarrow\quad x=10')),
       li('Tio höjningar med 10 kr', mt(r'200+10\cdot10=300'))],
      'Biljettpriset 300 kr ger störst intäkt.', r'Bestäm antalet höjningar först. Frågan gäller priset \(200+10x\).', 300, tol=0, enhet='kr')

    K(FG, 2, p(r'Koncentrationen av ett läkemedel i blodet är \(C(t)=-0{,}5t^2+4t\) mg/l, där \(t\) är tiden i timmar.')
      + p('Vilken är den högsta koncentrationen?'),
      [li(DER, mt(r'C^{\prime}(t)=-t+4=0\quad\Rightarrow\quad t=4')),
       li(r'Sätt in \(t=4\)', mt(r'C(4)=-8+16=8'))],
      'Den högsta koncentrationen är 8 mg/l.', r'När är \(C^{\prime}(t)=0\)? Sätt in den tiden i \(C(t)\).', 8, tol=0, enhet='mg/l')

    r21 = r'Nej, \(x=0\) är en terrasspunkt.'
    K(FG, 2, p(r'För \(f(x)=x^3\) gäller att \(f^{\prime}(0)=0\).') + p(r'Har \(f\) en extrempunkt i \(x=0\)?'),
      [li(DER, mt(r'f^{\prime}(x)=3x^2')),
       li('Undersök tecknet', p(r'\(3x^2\gt0\) på båda sidor om 0. Derivatan byter inte tecken.')),
       li('Terrasspunkt', p(r'Grafen fortsätter att växa efter \(x=0\), så det är ingen extrempunkt.'))],
      r21, r'Byter \(f^{\prime}(x)=3x^2\) tecken när \(x\) passerar 0?', r21, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[(r'Ja, en maximipunkt.', r'\(f(x)\gt0\) för \(x\gt0\), så \(f(0)=0\) är inget största värde.'),
           (r'Ja, en minimipunkt.', r'\(f(x)\lt0\) för \(x\lt0\), så \(f(0)=0\) är inget minsta värde.'),
           (r21, None)])

    K(FG, 2, p(r'Två positiva tal \(x\) och \(y\) uppfyller \(x+4y=40\).') + p(r'Hur stor kan produkten \(xy\) högst bli?'),
      [li(r'Skriv \(x=40-4y\)', mt(r'P(y)=(40-4y)y=40y-4y^2')),
       li(DER, mt(r'P^{\prime}(y)=40-8y=0\quad\Rightarrow\quad y=5')),
       li(r'Då är \(x=20\)', mt(r'P=20\cdot5=100'))],
      'Produkten kan högst bli 100.', r'Lös ut \(x\) ur villkoret så att produkten bara innehåller \(y\).', 100, tol=0,
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 3
    K(FG, 3, p(r'Av en kvadratisk plåt med sidan 24 cm görs en öppen låda. I varje hörn klipps en kvadrat med sidan \(x\) cm bort, och kanterna viks upp.')
      + p('Hur stor kan lådans volym högst bli?'),
      [li(r'Botten är \((24-2x)\) cm i fyrkant och höjden \(x\) cm', mt(r'V(x)=x(24-2x)^2=4x^3-96x^2+576x,\quad 0\lt x\lt12')),
       li(DER, mt(r'V^{\prime}(x)=12x^2-192x+576=12(x^2-16x+48)')),
       li(r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', mt(r'x=8\pm\sqrt{64-48}=8\pm4')),
       li(r'Bara \(x=4\) ligger i intervallet', mt(r'V(4)=4\cdot16^2=1024'))],
      'Den största volymen är 1024 cm³.', r'Skriv volymen som höjd gånger bottenarea. Vilka värden kan \(x\) ha?', 1024, tol=0, enhet='cm³',
      formaga=('problemlösning', 'modellering'))

    K(FG, 3, p(r'En rektangulär hage delas i två delar med ett staket parallellt med kortsidorna. Det finns 120 m staket. Kortsidorna är \(x\) m.')
      + p('Hur stor kan hela hagens area högst bli?'),
      [li(r'Tre kortsidor och två långsidor: \(3x+2y=120\)', mt(r'y=60-1{,}5x')),
       li('Arean', mt(r'A(x)=x(60-1{,}5x)=60x-1{,}5x^2')),
       li(DER, mt(r'A^{\prime}(x)=60-3x=0\quad\Rightarrow\quad x=20')),
       li(r'Sätt in \(x=20\)', mt(r'A(20)=20\cdot30=600'))],
      'Hagens area kan högst bli 600 m².', r'Hur många kortsidor finns det? Skriv långsidan med hjälp av \(x\).', 600, tol=0, enhet='m²', formaga=('problemlösning', 'modellering'))

    K(FE, 3, p('En teater säljer 300 biljetter när priset är 200 kr. För varje höjning med 10 kr säljs 10 biljetter färre.')
      + p('Vilket biljettpris ger störst intäkt?'),
      [li(r'Med \(x\) höjningar: pris \(200+10x\) och antal \(300-10x\)', mt(r'I(x)=(200+10x)(300-10x)=60\,000+1000x-100x^2')),
       li(DER, mt(r'I^{\prime}(x)=1000-200x=0\quad\Rightarrow\quad x=5')),
       li('Fem höjningar', mt(r'200+10\cdot5=250'))],
      'Biljettpriset 250 kr ger störst intäkt.', r'Låt \(x\) vara antalet höjningar. Skriv pris och antal med \(x\).', 250, tol=0, enhet='kr',
      formaga=('problemlösning', 'modellering'))

    K(FG, 3, p(r'Punkten \(P\) ligger på linjen \(y=2x\). Bestäm den punkt \(P\) som ligger närmast punkten \((5,\,0)\).'),
      [li(r'\(P=(x,\,2x)\). Avståndsformeln i kvadrat', mt(r'D(x)=(x-5)^2+(2x)^2=5x^2-10x+25')),
       li('Kortast avstånd ger minsta värdet av kvadraten', mt(r'D^{\prime}(x)=10x-10=0\quad\Rightarrow\quad x=1')),
       li('Punkten', mt(r'P=(1,\,2)'))],
      r'\(P=(1,\,2)\)', r'Skriv avståndets kvadrat som en funktion av \(x\). Då slipper du roten.', [1, 2],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [1, 2], ['x', 'y'])

    K(FG, 3, p(r'Bestäm det största värdet av \(f(x)=2x^3-9x^2+12x\) på intervallet \(0\le x\le3\).'),
      [li(DER, mt(r'f^{\prime}(x)=6x^2-18x+12=6(x-1)(x-2)')),
       li(r'Nollställen \(x=1\) och \(x=2\). ' + INT, al(r'f(0)&=0', r'f(1)&=5', r'f(2)&=4', r'f(3)&=54-81+36=9')),
       li('Jämför', p(r'Den lokala maximipunkten ger 5, men ändpunkten \(x=3\) ger 9.'))],
      'Det största värdet är 9.', 'Glöm inte ändpunkterna. Den lokala toppen behöver inte vara högst.', 9, tol=0,
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    K(FE, 4, p(r'Kostnaden för att tillverka \(x\) enheter är \(K(x)=0{,}02x^2+10x+800\) kr.') + p('Vilken är den lägsta kostnaden per enhet?'),
      [li('Kostnad per enhet', mt(r'M(x)=\frac{K(x)}{x}=0{,}02x+10+\frac{800}{x}=0{,}02x+10+800x^{-1}')),
       li(DER, mt(r'M^{\prime}(x)=0{,}02-800x^{-2}')),
       li(NOLL, mt(r'0{,}02=\frac{800}{x^2}\quad\Rightarrow\quad x^2=40\,000\quad\Rightarrow\quad x=200')),
       li(r'Sätt in \(x=200\)', mt(r'M(200)=4+10+4=18'))],
      'Den lägsta kostnaden är 18 kr per enhet.', r'Dela kostnaden med \(x\). Skriv \(\frac{800}{x}\) som en potens innan du deriverar.', 18, tol=0,
      mr=True, enhet='kr', formaga=('problemlösning', 'procedur'))

    K(FG, 4, p(r'Funktionen \(f(x)=x^3-ax\), där \(a\) är en konstant, har en lokal minimipunkt där \(x=2\).') + p(r'Bestäm \(a\) och minimivärdet.'),
      [li(r'Extrempunkt: \(f^{\prime}(2)=0\)', mt(r'f^{\prime}(x)=3x^2-a\quad\Rightarrow\quad 12-a=0\quad\Rightarrow\quad a=12')),
       li(r'Kontroll med andraderivatan', mt(r'f^{\prime\prime}(2)=6\cdot2=12\gt0\quad\text{(minimum)}')),
       li('Minimivärdet', mt(r'f(2)=8-24=-16'))],
      r'\(a=12\) och minimivärdet är \(-16\).', r'Vad är \(f^{\prime}(2)\) i en extrempunkt?', [12, -16], formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [12, -16], ['a', 'minimivärde'])

    R = H.Plot(-4, 4, -1, 14, 340, 300, 46, 18, 18, 40)
    R.axlar(range(-4, 5), range(2, 11, 2), 'x', 'y')
    R.ut.append(H.polygon([(R.X(-2), R.Y(0)), (R.X(2), R.Y(0)), (R.X(2), R.Y(8)), (R.X(-2), R.Y(8))], fill=ORA, stroke=ORA, w=2, opacity=0.25))
    R.kurva(lambda x: 12 - x * x, -3.7, 3.7, BLA)
    R.text(2.5, 11.5, 'y = 12 − x²', BLA, 14, 'start', True)
    K(FG, 4, p(r'En rektangel har två hörn på \(x\)-axeln och två hörn på parabeln \(y=12-x^2\). Rektangeln är symmetrisk kring \(y\)-axeln.')
      + R.svg('Parabeln y = 12 − x² med en rektangel under. Rektangeln har två hörn på x-axeln och två på parabeln')
      + p('Hur stor kan rektangelns area högst bli?'),
      [li(r'Hörnet \((x,\,12-x^2)\) ger bredden \(2x\) och höjden \(12-x^2\)', mt(r'A(x)=2x(12-x^2)=24x-2x^3,\quad 0\lt x\lt\sqrt{12}')),
       li(DER, mt(r'A^{\prime}(x)=24-6x^2=0\quad\Rightarrow\quad x=2')),
       li(r'Sätt in \(x=2\)', mt(r'A(2)=4\cdot8=32'))],
      'Den största arean är 32.', r'Kalla hörnet till höger på parabeln \((x,\,12-x^2)\). Hur bred och hur hög är rektangeln?', 32, tol=0,
      formaga=('problemlösning', 'modellering'))

    K(FE, 4, p(r'Ett företag säljer \(x\) enheter per dag till priset \(100-0{,}5x\) kr per enhet. Kostnaden är \(K(x)=20x+1000\) kr. '
               'Fabriken kan tillverka högst 60 enheter per dag.')
      + p('Hur stor kan vinsten per dag högst bli?'),
      [li('Vinst = intäkt − kostnad', mt(r'V(x)=x(100-0{,}5x)-(20x+1000)=-0{,}5x^2+80x-1000')),
       li(DER, mt(r'V^{\prime}(x)=-x+80=0\quad\Rightarrow\quad x=80')),
       li(r'\(x=80\) ligger utanför \(0\le x\le60\)', p(r'\(V^{\prime}(x)\gt0\) på hela intervallet, så vinsten växer. Den är störst i ändpunkten \(x=60\).')),
       li(r'Sätt in \(x=60\)', mt(r'V(60)=-1800+4800-1000=2000'))],
      'Den största vinsten är 2000 kr per dag.', r'Ligger derivatans nollställe i det tillåtna intervallet?', 2000, tol=0, enhet='kr',
      formaga=('problemlösning', 'modellering'))

    # kontroller
    assert -625 + 1250 - 400 == 225 and abs(-4.9 * 4 + 19.6 * 2 + 1.5 - 21.1) < 1e-9 and 150 * 300 == 45000
    assert max(x * x - 4 * x + 1 for x in (0, 2, 5)) == 6 and min(x ** 3 - 3 * x for x in (-2, -1, 1, 3)) == -2
    assert (200 + 100) * (80 - 20) == max((200 + 10 * x) * (80 - 2 * x) for x in range(0, 41))
    assert max((200 + 10 * x) * (300 - 10 * x) for x in range(0, 31)) == 250 * 250
    assert max(x * (24 - 2 * x) ** 2 for x in range(1, 12)) == 1024
    assert max(2 * x ** 3 - 9 * x * x + 12 * x for x in (0, 1, 2, 3)) == 9
    assert abs(0.02 * 200 + 10 + 800 / 200 - 18) < 1e-12
    assert max(-0.5 * x * x + 80 * x - 1000 for x in range(0, 61)) == 2000
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
