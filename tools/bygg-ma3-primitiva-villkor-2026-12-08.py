"""Påfyllnad Ma3c primitiva funktioner med villkor (8 december 2026), omgång 26 i den löpande Ma3c-påfyllnaden.

Området hade 62 kort men bara 4 på nivå 1, och 44 av korten låg på nivå 2, de flesta med samma mall ”Bestäm den
primitiva funktion F till f(x) = … som uppfyller F(a) = b.”. Här läggs 32 handskrivna kort till (nivå 1: 12,
nivå 2: 11, nivå 3: 5, nivå 4: 4): konstanten C ur ett villkor, vad villkoret betyder för grafen, graf och tabell,
e^x och e^(kx), ljus, tank, bil, bakterier och kostnad, villkor som inte räcker, minsta värde, tangent genom origo,
kast med given acceleration, två primitiva funktioner till samma funktion, derivatans graf, andraderivata med två
villkor, bromssträcka och en tank som töms.

  Primitiv funktion genom en given punkt 16    Återskapa funktion från derivata 16

Kurs 1b och 1c. Alla svar räknas om här.
Logg: agent/MA3_PRIMITIVA_VILLKOR_2026-12-08.md.

  python tools/bygg-ma3-primitiva-villkor-2026-12-08.py [--skriv]
"""
import importlib.util
import math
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

O.TILLAGD = TILLAGD = 'ma3 primitiva_villkor 2026-12-08'
OMR = 'primitiva_villkor'
KURS = ['1b', '1c']
FP, FA = 'Primitiv funktion genom en given punkt', 'Återskapa funktion från derivata'
PRIM = r'Primitiv funktion till \(x^n\): \(\dfrac{x^{n+1}}{n+1}+C\)'
PEXP = r'Primitiv funktion till \(e^{kx}\): \(\dfrac{e^{kx}}{k}+C\)'
DEC = 'Svara med en decimal.'
UTR = r'Skriv uttrycket för funktionen, till exempel x^2+3x-1.'


def utr(q, svar):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='uttryck', kgInstruktion=UTR)
    return q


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
    K(FP, 1, p(r'En primitiv funktion skrivs \(F(x)=x^3+C\). Det gäller att \(F(2)=10\).') + p(r'Bestäm \(C\).'),
      [li(r'Sätt in \(x=2\) i \(F(x)=x^3+C\)', mt(r'F(2)=2^3+C=8+C')),
       li(r'Villkoret \(F(2)=10\)', mt(r'8+C=10\quad\Rightarrow\quad C=2'))],
      r'\(C=2\)', r'Räkna ut \(F(2)\) med \(C\) kvar och sätt det lika med 10.', 2, tol=0)

    K(FP, 1, p(r'En primitiv funktion till \(f(x)=e^x\) skrivs \(F(x)=e^x+C\). Det gäller att \(F(0)=5\).') + p(r'Bestäm \(C\).'),
      [li(r'Sätt in \(x=0\): \(e^0=1\)', mt(r'F(0)=e^0+C=1+C')),
       li(r'Villkoret \(F(0)=5\)', mt(r'1+C=5\quad\Rightarrow\quad C=4'))],
      r'\(C=4\)', r'Vad är \(e^0\)? Konstanten blir inte 5.', 4, tol=0)

    r3 = r'\(2x^2\)'
    K(FP, 1, p(r'Vilken av funktionerna har derivatan \(4x\) och en graf som går genom origo?'),
      [li(r'Primitiv funktion till \(4x\): \(F(x)=2x^2+C\)', p(r'Alla funktioner med derivatan \(4x\) har den formen.')),
       li(r'Genom origo: \(F(0)=0\)', mt(r'2\cdot0^2+C=0\quad\Rightarrow\quad C=0'))],
      r'\(F(x)=2x^2\)', r'Derivera alternativen. Vilka får derivatan \(4x\)? Vilken av dem är 0 när \(x=0\)?', r3, fmt='text',
      formaga=('begrepp', 'procedur'),
      alt=[(r'\(4x^2\)', r'Derivatan av \(4x^2\) är \(8x\).'),
           (r'\(2x^2+1\)', r'Derivatan stämmer, men grafen skär \(y\)-axeln i 1, inte i origo.'),
           (r3, None),
           (r'\(4\)', r'En konstant har derivatan 0.')])

    P = H.Plot(-1, 5, -1, 11.5, 340, 290, 46, 18, 18, 40)
    P.axlar(range(-1, 6), range(0, 11, 2), 'x', 'y')
    P.kurva(lambda x: x * x - 4 * x + 5, -1, 5, BLA)
    P.punkt(0, 5, '', color=ORA)
    K(FP, 1, p(r'Grafen visar en primitiv funktion \(F\) till \(f(x)=2x-4\).')
      + P.svg('Parabeln y = F(x) med minsta värdet 1 där x är 2. Grafen skär y-axeln där y är 5')
      + p(r'Funktionen kan skrivas \(F(x)=x^2-4x+C\). Bestäm \(C\).'),
      [li(r'Sätt in \(x=0\): \(F(0)=0^2-4\cdot0+C=C\)', p(r'Konstanten är grafens skärning med \(y\)-axeln.')),
       li(r'Läs av: grafen skär \(y\)-axeln i \(y=5\)', mt(r'C=F(0)=5'))],
      r'\(C=5\)', r'Vad blir \(F(0)\)? Var i figuren kan du läsa av det?', 5, tol=0, formaga=('begrepp', 'procedur'))

    r5 = r'Grafen till \(F\) går genom punkten \((1,\,4)\).'
    K(FP, 1, p(r'Funktionen \(F(x)=x^2+C\) är en primitiv funktion till \(2x\). Det gäller att \(F(1)=4\).')
      + p(r'Vad betyder villkoret \(F(1)=4\)?'),
      [li(r'\(F(1)=4\) betyder att \(y=4\) när \(x=1\)', p(r'Punkten \((1,\,4)\) ligger på grafen till \(F\).')),
       li(r'Villkoret bestämmer \(C\)', mt(r'1^2+C=4\quad\Rightarrow\quad C=3'))],
      r5, r'I \(F(1)=4\) står 1 för \(x\) och 4 för \(y\).', r5, fmt='text', formaga=('begrepp',),
      alt=[(r'Grafen till \(F\) går genom punkten \((4,\,1)\).', r'Det första talet i en punkt är \(x\)-värdet, här 1.'),
           (r'Lutningen är 4 där \(x=1\).', r'Lutningen är \(F^{\prime}(1)=2\). Villkoret gäller funktionsvärdet.'),
           (r5, None),
           (r'Konstanten \(C\) är 4.', r'Då skulle \(F(1)=1+4=5\).')])

    K(FA, 1, p(r'För funktionen \(F\) gäller att \(F^{\prime}(x)=2\) och \(F(0)=1\).') + p(r'Bestäm \(F(x)\).'),
      [li(r'En funktion med derivatan 2: \(F(x)=2x+C\)', p('Grafen är en rät linje med lutningen 2.')),
       li(r'\(F(0)=1\)', mt(r'2\cdot0+C=1\quad\Rightarrow\quad C=1'))],
      r'\(F(x)=2x+1\)', r'Vilken rät linje har lutningen 2 och skär \(y\)-axeln i 1?', '2x+1', formaga=('begrepp', 'procedur'))
    utr(U[-1], '2x+1')

    K(FA, 1, p(r'Ett stearinljus är 20 cm högt när det tänds. Höjden \(h(t)\) cm minskar så att \(h^{\prime}(t)=-0{,}5\), där \(t\) är tiden i timmar.')
      + p('Hur högt är ljuset efter 8 timmar?'),
      [li(r'Funktionen med derivatan \(-0{,}5\): \(h(t)=-0{,}5t+C\)', p('Höjden minskar lika mycket varje timme.')),
       li(r'\(h(0)=20\)', mt(r'C=20\quad\Rightarrow\quad h(t)=20-0{,}5t')),
       li(r'Sätt in \(t=8\)', mt(r'h(8)=20-0{,}5\cdot8=16'))],
      'Ljuset är 16 cm högt.', r'Höjden börjar på 20 cm och ändras med \(-0{,}5\) cm varje timme.', 16, tol=0, enhet='cm',
      formaga=('procedur', 'modellering'))

    tab = ('<table class="data" style="width:100%;max-width:420px"><thead><tr>'
           + ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in (r'\(x\)', r'\(F(x)\)'))
           + '</tr></thead><tbody>'
           + ''.join(f'<tr><td style="text-align:center">{a}</td><td style="text-align:center">{b}</td></tr>' for a, b in ((0, 3), (1, 4), (2, 7)))
           + '</tbody></table>')
    K(FP, 1, p(r'Tabellen visar några värden för en primitiv funktion \(F(x)=x^2+C\).') + tab + p(r'Bestäm \(C\).'),
      [li(r'Välj \(x=0\): \(F(0)=0^2+C=C\)', p(r'Värdet i tabellen där \(x=0\) är just konstanten.')),
       li('Läs i tabellen', mt(r'F(0)=3\quad\Rightarrow\quad C=3')),
       li(r'Kontroll med \(x=2\)', mt(r'F(2)=4+3=7'))],
      r'\(C=3\)', r'Vilket värde i tabellen är lättast att använda? Pröva \(x=0\).', 3, tol=0)

    r9 = 'Exakt en'
    K(FP, 1, p(r'Funktionen \(f(x)=2x\) har oändligt många primitiva funktioner.') + p(r'Hur många av dem går genom punkten \((1,\,5)\)?'),
      [li(r'Alla primitiva funktioner: \(F(x)=x^2+C\)', p('Graferna är samma parabel, flyttad uppåt eller nedåt.')),
       li(r'Punkten \((1,\,5)\) ger ett värde på \(C\)', mt(r'1+C=5\quad\Rightarrow\quad C=4')),
       li('Bara en funktion', p(r'Det finns bara ett \(C\), så bara \(F(x)=x^2+4\) går genom punkten.'))],
      r'Exakt en, \(F(x)=x^2+4\).', 'Graferna till de primitiva funktionerna är parallellförflyttade uppåt och nedåt.', r9,
      fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('Ingen', r'\(x^2+4\) går genom punkten.'), (r9, None),
           ('Två', 'Graferna skär aldrig varandra, så två av dem kan inte gå genom samma punkt.'),
           ('Oändligt många', r'Villkoret bestämmer \(C\), så alla går inte genom punkten.')])

    K(FP, 1, p(r'En primitiv funktion skrivs \(F(x)=2x^3+C\). Det gäller att \(F(1)=-3\).') + p(r'Bestäm \(C\).'),
      [li(r'Sätt in \(x=1\) i \(F(x)=2x^3+C\)', mt(r'F(1)=2\cdot1^3+C=2+C')),
       li(r'Villkoret \(F(1)=-3\)', mt(r'2+C=-3\quad\Rightarrow\quad C=-5'))],
      r'\(C=-5\)', r'Räkna ut \(F(1)\) med \(C\) kvar. Konstanten kan bli negativ.', -5, tol=0)

    K(FP, 1, p(r'För funktionen \(F\) gäller att \(F^{\prime}(x)=3x^2+1\). Grafen till \(F\) går genom punkten \((0,\,6)\).') + p(r'Bestäm \(F(x)\).'),
      [li(PRIM, mt(r'F(x)=x^3+x+C')),
       li(r'Punkten \((0,\,6)\): \(F(0)=6\)', mt(r'0+0+C=6\quad\Rightarrow\quad C=6'))],
      r'\(F(x)=x^3+x+6\)', r'Punkten ligger på \(y\)-axeln. Vad blir \(F(0)\) med \(C\) kvar?', 'x^3+x+6')
    utr(U[-1], 'x^3+x+6')

    K(FA, 1, p(r'En tank med 60 liter vatten töms. Volymen \(V(t)\) liter ändras så att \(V^{\prime}(t)=-3\), där \(t\) är tiden i minuter.')
      + p('Efter hur lång tid är tanken tom?'),
      [li(r'Funktionen med derivatan \(-3\) och \(V(0)=60\)', mt(r'V(t)=60-3t')),
       li(r'Tom tank: \(V(t)=0\)', mt(r'60-3t=0\quad\Rightarrow\quad t=20'))],
      'Tanken är tom efter 20 minuter.', 'Tanken tappar 3 liter varje minut. Hur många minuter tar 60 liter?', 20, tol=0, enhet='min',
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 2
    K(FP, 2, p(r'Bestäm den primitiva funktion \(F\) till \(f(x)=4x^3-6x\) som uppfyller \(F(1)=2\).'),
      [li(PRIM, mt(r'F(x)=x^4-3x^2+C')),
       li(r'Villkoret \(F(1)=2\)', mt(r'1-3+C=2\quad\Rightarrow\quad C=4'))],
      r'\(F(x)=x^4-3x^2+4\)', r'Ta fram \(F\) term för term. Sätt sedan in \(x=1\) och lös ut \(C\).', 'x^4-3x^2+4')
    utr(U[-1], 'x^4-3x^2+4')

    K(FP, 2, p(r'Bestäm den primitiva funktion \(F\) till \(f(x)=6e^{3x}\) som uppfyller \(F(0)=5\).'),
      [li(PEXP, mt(r'F(x)=6\cdot\frac{e^{3x}}{3}+C=2e^{3x}+C')),
       li(r'Villkoret \(F(0)=5\) med \(e^0=1\)', mt(r'2+C=5\quad\Rightarrow\quad C=3'))],
      r'\(F(x)=2e^{3x}+3\)', r'Vilken faktor får du när du tar fram en primitiv funktion till \(e^{3x}\)? Tänk på att \(e^0=1\).', '2e^(3x)+3')
    utr(U[-1], '2e^(3x)+3')

    K(FA, 2, p(r'För funktionen \(F\) gäller att \(F^{\prime}(x)=x^2-1\) och \(F(3)=10\).') + p(r'Bestäm \(F(x)\).'),
      [li(PRIM, mt(r'F(x)=\frac{x^3}{3}-x+C')),
       li(r'Villkoret \(F(3)=10\)', mt(r'\frac{27}{3}-3+C=10\quad\Rightarrow\quad 6+C=10\quad\Rightarrow\quad C=4'))],
      r'\(F(x)=\dfrac{x^3}{3}-x+4\)', r'Den primitiva funktionen till \(x^2\) har nämnaren 3. Sätt in \(x=3\).', 'x^3/3-x+4')
    utr(U[-1], 'x^3/3-x+4')

    K(FP, 2, p(r'Funktionen \(F\) är en primitiv funktion till \(f(x)=2x+1\), och \(F(1)=4\).') + p(r'Bestäm \(F(2)\).'),
      [li(PRIM, mt(r'F(x)=x^2+x+C')),
       li(r'Villkoret \(F(1)=4\)', mt(r'1+1+C=4\quad\Rightarrow\quad C=2')),
       li(r'Sätt in \(x=2\) i \(F(x)=x^2+x+2\)', mt(r'F(2)=4+2+2=8'))],
      r'\(F(2)=8\)', r'Bestäm \(C\) med villkoret innan du sätter in \(x=2\).', 8, tol=0)

    K(FA, 2, p(r'En robot kör längs en rak bana. Hastigheten är \(v(t)=3t^2+2\) m/s, där \(t\) är tiden i sekunder. '
               r'Vid \(t=0\) är roboten 5 m från startlinjen.')
      + p('Hur långt från startlinjen är roboten efter 2 sekunder?'),
      [li(r'Läget \(s(t)\) är en primitiv funktion till \(v(t)\). ' + PRIM, mt(r's(t)=t^3+2t+C')),
       li(r'\(s(0)=5\)', mt(r'C=5')),
       li(r'Sätt in \(t=2\)', mt(r's(2)=8+4+5=17'))],
      'Roboten är 17 m från startlinjen.', r'Läget har hastigheten som derivata. Glöm inte startläget 5 m.', 17, tol=0, enhet='m',
      formaga=('procedur', 'modellering'))

    Q = H.Plot(-3, 4, -4, 5, 320, 300, 46, 18, 18, 40)
    Q.axlar(range(-3, 5), range(-4, 6), 'x', 'y')
    Q.punkt(2, 1, 'P', color=ORA)
    K(FP, 2, p(r'För funktionen \(F\) gäller att \(F^{\prime}(x)=2x\). Grafen till \(F\) går genom punkten \(P\) i figuren.')
      + Q.svg('Koordinatsystem med punkten P där x är 2 och y är 1')
      + p(r'Bestäm \(F(x)\).'),
      [li(PRIM, mt(r'F(x)=x^2+C')),
       li(r'Läs av \(P=(2,\,1)\): \(F(2)=1\)', mt(r'4+C=1\quad\Rightarrow\quad C=-3'))],
      r'\(F(x)=x^2-3\)', r'Läs av koordinaterna för \(P\). Vilket villkor ger punkten?', 'x^2-3')
    utr(U[-1], 'x^2-3')

    v17 = 3 * math.e + 7
    K(FA, 2, p(r'Antalet bakterier \(N(t)\) tusen i en odling ökar så att \(N^{\prime}(t)=0{,}6e^{0{,}2t}\), där \(t\) är tiden i timmar. '
               'Från början finns 10 tusen bakterier.')
      + p('Hur många bakterier finns efter 5 timmar?'),
      [li(PEXP, mt(r'N(t)=0{,}6\cdot\frac{e^{0{,}2t}}{0{,}2}+C=3e^{0{,}2t}+C')),
       li(r'\(N(0)=10\)', mt(r'3+C=10\quad\Rightarrow\quad C=7')),
       li(r'Sätt in \(t=5\)', mt(r'N(5)=3e^{1}+7\approx15{,}15'))],
      'Det finns 15,2 tusen bakterier.', r'Dividera med \(0{,}2\) när du tar fram den primitiva funktionen. Startvärdet ger \(C\).',
      round(v17, 1), tol=0.05, mr=True, kg='Svara i tusental med en decimal.', formaga=('procedur', 'modellering'))

    K(FA, 2, p(r'För funktionen \(F\) gäller att \(F^{\prime}(x)=3x^2-4\) och \(F(2)=1\).') + p(r'Bestäm \(F(0)\).'),
      [li(PRIM, mt(r'F(x)=x^3-4x+C')),
       li(r'Villkoret \(F(2)=1\)', mt(r'8-8+C=1\quad\Rightarrow\quad C=1')),
       li(r'Sätt in \(x=0\)', mt(r'F(0)=0-0+1=1'))],
      r'\(F(0)=1\)', r'Bestäm \(C\) med \(F(2)=1\). Vad blir sedan \(F(0)\)?', 1, tol=0)

    r19 = r'\(F^{\prime}(1)=5\)'
    K(FP, 2, p(r'Om \(F\) vet man att \(F^{\prime}(x)=6x-1\). Vilket av villkoren räcker inte för att bestämma \(F(x)\)?'),
      [li(r'Alla primitiva funktioner: \(F(x)=3x^2-x+C\)', p(r'Villkoret måste ge ett värde på \(C\).')),
       li(r'\(F^{\prime}(1)=5\) gäller för alla \(C\)', mt(r"F^{\prime}(1)=6\cdot1-1=5")),
       li('De andra villkoren gäller funktionsvärden', p(r'\(F(0)=3\), punkten \((1,\,4)\) och \(F(2)=10\) ger var sitt värde på \(C\).'))],
      r19, r'Konstanten \(C\) försvinner när man deriverar. Vilket villkor säger något om \(F\), inte bara om \(F^{\prime}\)?', r19, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(F(0)=3\)', r'Villkoret ger \(0+C=3\), så \(C=3\).'),
           (r'Grafen går genom \((1,\,4)\).', r'Det ger \(3-1+C=4\), så \(C=2\).'),
           (r19, None),
           (r'\(F(2)=10\)', r'Det ger \(12-2+C=10\), så \(C=0\).')])

    K(FA, 2, p(r'Vatten rinner in i en tank med flödet \(q(t)=12-2t\) liter per minut, där \(t\) är tiden i minuter. Från början finns 40 liter i tanken.')
      + p('Hur mycket vatten finns i tanken efter 4 minuter?'),
      [li(r'Volymen \(V(t)\) har flödet som derivata. ' + PRIM, mt(r'V(t)=12t-t^2+C')),
       li(r'\(V(0)=40\)', mt(r'C=40')),
       li(r'Sätt in \(t=4\)', mt(r'V(4)=48-16+40=72'))],
      'Det finns 72 liter i tanken.', 'Volymen är en primitiv funktion till flödet. Startvolymen ger konstanten.', 72, tol=0, enhet='liter',
      formaga=('procedur', 'modellering'))

    K(FA, 2, p(r'Ett företag har fasta kostnader på 5000 kr. Kostnaden \(K(x)\) kr för att tillverka \(x\) enheter ökar så att '
               r'\(K^{\prime}(x)=40-0{,}02x\).')
      + p('Vad kostar det att tillverka 100 enheter?'),
      [li(r'\(K\) är en primitiv funktion till \(K^{\prime}\). ' + PRIM, mt(r'K(x)=40x-0{,}01x^2+C')),
       li(r'De fasta kostnaderna: \(K(0)=5000\)', mt(r'C=5000')),
       li(r'Sätt in \(x=100\)', mt(r'K(100)=4000-100+5000=8900'))],
      'Det kostar 8900 kr.', r'Vad är \(K(0)\)? Det är kostnaden när inget tillverkas.', 8900, tol=0, mr=True, enhet='kr',
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    K(FA, 3, p(r'För funktionen \(f\) gäller att \(f^{\prime}(x)=6x-6\). Funktionens minsta värde är 2.') + p(r'Bestäm \(f(x)\).'),
      [li(PRIM, mt(r'f(x)=3x^2-6x+C')),
       li(r'Minsta värdet där \(f^{\prime}(x)=0\)', mt(r'6x-6=0\quad\Rightarrow\quad x=1')),
       li(r'\(f(1)=2\)', mt(r'3-6+C=2\quad\Rightarrow\quad C=5'))],
      r'\(f(x)=3x^2-6x+5\)', r'Var har \(f\) sitt minsta värde? Använd derivatan.', '3x^2-6x+5', formaga=('problemlösning', 'procedur'))
    utr(U[-1], '3x^2-6x+5')

    K(FP, 3, p(r'För funktionen \(F\) gäller att \(F^{\prime}(x)=2x-2\). Tangenten till grafen i punkten där \(x=3\) går genom origo.')
      + p(r'Bestäm \(F(x)\).'),
      [li(PRIM, mt(r'F(x)=x^2-2x+C')),
       li(r'Tangentens lutning: \(F^{\prime}(3)=4\)', mt(r'y=4(x-3)+F(3)')),
       li(r'Tangenten går genom \((0,\,0)\)', mt(r'0=-12+F(3)\quad\Rightarrow\quad F(3)=12')),
       li(r'Bestäm \(C\)', mt(r'9-6+C=12\quad\Rightarrow\quad C=9'))],
      r'\(F(x)=x^2-2x+9\)', r'Skriv tangentens ekvation med \(F(3)\) som okänd. Vad gäller när \(x=0\)?', 'x^2-2x+9',
      formaga=('problemlösning', 'procedur'))
    utr(U[-1], 'x^2-2x+9')

    K(FA, 3, p(r'En boll kastas rakt uppåt från 2 m höjd med farten 15 m/s. Accelerationen är \(-10\) m/s².')
      + p('Hur högt kommer bollen?'),
      [li(r'Hastigheten är en primitiv funktion till accelerationen, \(v(0)=15\)', mt(r'v(t)=-10t+15')),
       li(r'Höjden är en primitiv funktion till hastigheten, \(h(0)=2\)', mt(r'h(t)=-5t^2+15t+2')),
       li(r'Högst upp är \(v(t)=0\)', mt(r'-10t+15=0\quad\Rightarrow\quad t=1{,}5')),
       li(r'Sätt in \(t=1{,}5\)', mt(r'h(1{,}5)=-11{,}25+22{,}5+2=13{,}25'))],
      'Bollen kommer 13,25 m högt.', 'Ta fram hastigheten först och sedan höjden. När är bollen högst upp?', 13.25, tol=0.05, mr=True,
      enhet='m', kg='Svara med två decimaler.', formaga=('problemlösning', 'modellering'))

    K(FP, 3, p(r'\(F\) och \(G\) är två primitiva funktioner till samma funktion \(f\). Det gäller att \(F(1)=5\), \(G(1)=2\) och \(G(4)=10\).')
      + p(r'Bestäm \(F(4)\).'),
      [li('Två primitiva funktioner till samma funktion skiljer sig med en konstant', mt(r'F(x)=G(x)+k')),
       li(r'Bestäm \(k\) med \(x=1\)', mt(r'5=2+k\quad\Rightarrow\quad k=3')),
       li(r'Sätt in \(x=4\)', mt(r'F(4)=G(4)+3=13'))],
      r'\(F(4)=13\)', r'Vad har \(F(x)-G(x)\) för derivata? Vilken sorts funktion är det?', 13, tol=0, formaga=('resonemang', 'begrepp'))

    R = H.Plot(-1, 5, -3, 3.8, 340, 270, 46, 18, 18, 40)
    R.axlar(range(-1, 6), range(-3, 4), 'x', 'y')
    R.kurva(lambda x: 2 - x, -1, 5, BLA)
    R.text(3.3, 1.3, "y = f′(x)", BLA, 14, 'start', True)
    K(FA, 3, p(r'Figuren visar grafen till derivatan \(f^{\prime}\). Det gäller att \(f(0)=3\).')
      + R.svg('Rät linje y = f′(x) som skär y-axeln där y är 2 och x-axeln där x är 2')
      + p(r'Bestäm \(f(2)\).'),
      [li(r'Linjen: \(f^{\prime}(x)=kx+m\)', p(r'Linjen skär \(y\)-axeln i 2 och går ned 1 för varje steg åt höger, så \(f^{\prime}(x)=2-x\).')),
       li(PRIM, mt(r'f(x)=2x-\frac{x^2}{2}+C')),
       li(r'\(f(0)=3\)', mt(r'C=3')),
       li(r'Sätt in \(x=2\)', mt(r'f(2)=4-2+3=5'))],
      r'\(f(2)=5\)', r'Bestäm först ett uttryck för \(f^{\prime}(x)\) ur grafen.', 5, tol=0, formaga=('problemlösning', 'begrepp'))

    # ================================================================== nivå 4
    K(FA, 4, p(r'För funktionen \(f\) gäller att \(f^{\prime\prime}(x)=6x\), \(f^{\prime}(1)=0\) och \(f(1)=-1\).') + p(r'Bestäm \(f(x)\).'),
      [li(r'\(f^{\prime}\) är en primitiv funktion till \(f^{\prime\prime}\). ' + PRIM, mt(r"f^{\prime}(x)=3x^2+C_1")),
       li(r"\(f^{\prime}(1)=0\)", mt(r'3+C_1=0\quad\Rightarrow\quad C_1=-3')),
       li(r'\(f\) är en primitiv funktion till \(f^{\prime}(x)=3x^2-3\)', mt(r'f(x)=x^3-3x+C_2')),
       li(r'\(f(1)=-1\)', mt(r'1-3+C_2=-1\quad\Rightarrow\quad C_2=1'))],
      r'\(f(x)=x^3-3x+1\)', r'Gå baklänges två gånger. Varje steg ger en ny konstant.', 'x^3-3x+1', formaga=('problemlösning', 'procedur'))
    utr(U[-1], 'x^3-3x+1')

    K(FA, 4, p(r'En bil kör i 20 m/s och bromsar sedan med konstant retardation \(a\) m/s². Hastigheten är \(v(t)=20-at\) och '
               'sträckan räknas från det ögonblick då bromsningen börjar.')
      + p(r'Hur stor måste \(a\) vara för att bilen ska stanna efter 40 m?'),
      [li(r'Sträckan är en primitiv funktion till hastigheten, \(s(0)=0\)', mt(r's(t)=20t-\frac{at^2}{2}')),
       li(r'Bilen står still när \(v(t)=0\)', mt(r'20-at=0\quad\Rightarrow\quad t=\frac{20}{a}')),
       li(r'Bromssträckan', mt(r's\!\left(\frac{20}{a}\right)=\frac{400}{a}-\frac{a}{2}\cdot\frac{400}{a^2}=\frac{200}{a}')),
       li(r'Sätt bromssträckan till 40 m', mt(r'\frac{200}{a}=40\quad\Rightarrow\quad a=5'))],
      r'\(a=5\) m/s²', r'Ta fram \(s(t)\). När står bilen still, och hur långt har den då kört?', 5, tol=0, enhet='m/s²',
      formaga=('problemlösning', 'modellering'))

    K(FA, 4, p(r'För funktionen \(F\) gäller att \(F^{\prime}(x)=3x^2+k\), där \(k\) är en konstant. Grafen till \(F\) går genom origo och '
               r'har en extrempunkt där \(x=2\).')
      + p(r'Bestäm funktionens lokala minimivärde.'),
      [li(r'Extrempunkt: \(F^{\prime}(2)=0\)', mt(r'12+k=0\quad\Rightarrow\quad k=-12')),
       li(PRIM + r', och origo ger \(C=0\)', mt(r'F(x)=x^3-12x')),
       li(r'\(F^{\prime}(x)=3x^2-12\) byter tecken från − till + i \(x=2\)', p(r'Det är en minimipunkt. I \(x=-2\) finns maximipunkten.')),
       li(r'Minimivärdet', mt(r'F(2)=8-24=-16'))],
      r'Det lokala minimivärdet är \(-16\).', r'Extrempunkten ger \(k\). Origo ger integrationskonstanten.', -16, tol=0,
      formaga=('problemlösning', 'procedur'))

    K(FA, 4, p(r'Vatten rinner in i en tank med flödet \(q(t)=10-2t\) liter per minut, där \(t\) är tiden i minuter. När flödet är negativt '
               'rinner vatten ut. Från början finns 24 liter i tanken.')
      + p('Efter hur lång tid är tanken tom?'),
      [li(r'Volymen har flödet som derivata, \(V(0)=24\)', mt(r'V(t)=24+10t-t^2')),
       li(r'Tom tank: \(V(t)=0\)', mt(r't^2-10t-24=0')),
       li(r'pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', mt(r't=5\pm\sqrt{25+24}=5\pm7')),
       li('Tiden måste vara positiv', p(r'\(t=12\) eller \(t=-2\). Roten \(t=-2\) förkastas.'))],
      'Tanken är tom efter 12 minuter.', 'Ta fram volymen som funktion av tiden. När är den 0?', 12, tol=0, enhet='min',
      formaga=('problemlösning', 'modellering'))

    # kontroller
    F = lambda x: x * x - 4 * x + 5  # noqa: E731
    assert F(0) == 5 and abs(v17 - 15.1548) < 1e-3
    h = lambda t: -5 * t * t + 15 * t + 2  # noqa: E731
    assert h(1.5) == 13.25 and max(h(t / 100) for t in range(0, 400)) == 13.25
    assert 24 + 10 * 12 - 144 == 0 and 200 / 5 == 40
    s = lambda t: 2 * t - t * t / 2 + 3  # noqa: E731
    assert s(2) == 5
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
