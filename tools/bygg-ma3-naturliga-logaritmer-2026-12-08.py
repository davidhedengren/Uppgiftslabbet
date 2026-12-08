"""Påfyllnad Ma3c/Ma3b naturliga_logaritmer (8 december 2026), omgång 19 i den löpande Ma3c-påfyllnaden.

Området hade 50 kort i ett enda delmoment, med många nästan likadana ekvationer av typen C · e^(kx) = d. Här läggs
32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): ln som invers till eˣ (avläsning i graf,
e^(ln 5), ln x = −1, mellan vilka heltal ln 10 ligger, spegling i y = x), logaritmlagarna (en enda logaritm,
ln 8 ur ln 2, ln(5x), e^(2 ln 3), ekvationer med ln på båda sidor) och exponentialekvationer i sammanhang
(läkemedel, fördubbling, halveringstid, avsvalning, ränta, två ämnen, 2ˣ = 3^(x−1), eˣ + 2e^(−x) = 3).

  Naturliga logaritmer och ekvationer 14    Logaritmlagarna 10    ln x som invers till e^x 8

Kurs 1b och 1c. Räknare bara där svaret är ett närmevärde. Alla svar räknas om här.
Logg: agent/MA3_NATURLIGA_LOGARITMER_2026-12-08.md.

  python tools/bygg-ma3-naturliga-logaritmer-2026-12-08.py [--skriv]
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
PF = _mod('pf', 'bygg-ma3-polynomfunktioner-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, p, li, tt, ORA, BLA, GRON, GRA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 naturliga_logaritmer 2026-12-08'
OMR = 'naturliga_logaritmer'
KURS = ['1b', '1c']
FE, FL, FI = 'Naturliga logaritmer och ekvationer', 'Logaritmlagarna', 'ln x som invers till e^x'
DEF = r'Definitionen: \(\ln a=x\;\Leftrightarrow\;e^x=a\)'
INV = r'ln och e tar ut varandra: \(\ln(e^x)=x\) och \(e^{\ln a}=a\)'
PROD = r'Logaritmlagen för produkt: \(\ln(ab)=\ln a+\ln b\)'
KVOT = r'Logaritmlagen för kvot: \(\ln\frac{a}{b}=\ln a-\ln b\)'
POT = r'Logaritmlagen för potens: \(\ln(a^p)=p\ln a\)'
EXP, LN = math.exp, math.log
EXAKT = 'Svara exakt.'


def utr(q, svar, kg=None):
    return PF.uttryck(q, svar, kg)


def fig(s):
    return f'<span class="fig">{s}</span>'


def graf(x0, x1, y0, y1, kurvor, xt, yt, xn, yn, label, linjer=(), texter=(), W=380, H_=300):
    """Graf med kurvor [(f, a, färg, dash)], streckade linjer och etiketter (x, y, text, färg, anchor)."""
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xt, yt=yt, siffror=False)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2.0, dash)
    for f, a, col, dash in kurvor:
        P.kurva(f, a=a, color=col, dash=dash)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in xn:
        P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yn:
        P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, s, col, anc) in texter:
        P.ut.append(tt(P.X(x), P.Y(y), s, 14, anc, col, bold=True, halo=True))
    return P.svg(label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 2, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FI, 1, p(r'Figuren visar grafen till \(y=\ln x\).')
      + fig(graf(0, 8, -1.4, 2.4, [(LN, 0.2, BLA, None)], [0.5 * i for i in range(17)], [-1.4 + 0.2 * i for i in range(20)],
                 range(1, 9), (-1, 1, 2), 'Grafen till y = ln x för x mellan 0 och 8. Rutnätet har steget 0,5 i x-led och 0,2 i y-led.',
                 texter=((7.9, 2.25, 'y = ln x', BLA, 'end'),)))
      + p(r'Använd grafen för att bestämma \(\ln5\).'),
      [li(r'\(\ln5\) är kurvans \(y\)-värde där \(x=5\)', p(r'Gå upp från \(x=5\) till kurvan och läs av mot \(y\)-axeln.')),
       li(r'Avläsning: \(\ln5\approx1{,}6\)', p(r'Kontroll med räknare: \(\ln5\approx1{,}61\).'))],
      r'\(\ln5\approx1{,}6\)', r'Var på kurvan är \(x=5\)? Läs av höjden där.', 1.6, tol=0.1, kg='Svara med en decimal.',
      formaga=('begrepp',))

    K(FI, 1, p(r'Bestäm det exakta värdet av \(e^{\ln5}+\ln(e^2)\).'),
      [li(INV, mt(r'e^{\ln5}=5\qquad\ln(e^2)=2')),
       li('Lägg ihop de två termerna', mt(r'5+2=7'))],
      r'\(7\)', r'Vad betyder \(\ln5\)? Vad händer när \(e\) upphöjs till just det talet?', 7,
      formaga=('begrepp',))

    utr(K(FI, 1, p(r'Lös ekvationen \(\ln x=-1\).'),
          [li(DEF, mt(r'\ln x=-1\;\Leftrightarrow\;x=e^{-1}')),
           li(r'\(x\) blir ett positivt tal mindre än 1', mt(r'x=e^{-1}=\frac{1}{e}\approx0{,}37'))],
          r'\(x=e^{-1}=\dfrac1e\)', r'Vilket tal ska \(e\) upphöjas till för att \(\ln x\) ska bli \(-1\)?', 'e^(-1)', kg=EXAKT), 'e^(-1)')

    K(FI, 1, p(r'Lös ekvationen \(e^{x-1}=1\).'),
      [li(r'Bara exponenten 0 ger 1: \(e^0=1\)', mt(r'x-1=0')),
       li(r'Lös ut \(x\)', mt(r'x=1'))],
      r'\(x=1\)', 'Vilken exponent ger alltid potensen 1?', 1, formaga=('begrepp',))

    K(FI, 1, p(r'Utan räknare: mellan vilka två heltal ligger \(\ln10\)?'),
      [li(r'\(\ln10\) är exponenten som ger \(e^x=10\)', p(r'Jämför 10 med potenser av \(e\approx2{,}7\).')),
       li(r'Uppskatta \(e^2\) och \(e^3\)', mt(r'e^2\approx7{,}4\qquad e^3\approx20')),
       li(r'Eftersom \(e^2\lt10\lt e^3\) gäller \(2\lt\ln10\lt3\)', p(r'Med räknare: \(\ln10\approx2{,}30\).'))],
      'Mellan 2 och 3', r'Vilka potenser av \(e\) ligger närmast 10, en under och en över?', 'Mellan 2 och 3',
      alt=[('Mellan 1 och 2', r'\(e^2\approx7{,}4\) är mindre än 10, så \(\ln10\) är större än 2.'),
           ('Mellan 9 och 10', r'\(\ln10\) är en exponent till \(e\), inte ett tal nära 10.'),
           ('Mellan 2 och 3', None),
           ('Mellan 4 och 5', r'\(e^4\approx55\) är mycket större än 10.')], formaga=('begrepp',))

    K(FE, 1, p(r'Lös ekvationen \(e^{3x}=e^{12}\).'),
      [li(r'Samma bas \(e\): exponenterna måste vara lika', mt(r'3x=12')),
       li(r'Lös ut \(x\)', mt(r'x=4'))],
      r'\(x=4\)', 'När två potenser med samma bas är lika, vad gäller då för exponenterna?', 4)

    r6 = r'\(x=\ln6\)'
    K(FE, 1, p(r'Vilket värde på \(x\) är lösningen till \(e^x=6\)?'),
      [li(DEF, mt(r'e^x=6\;\Leftrightarrow\;x=\ln6')),
       li('Kontroll', mt(r'e^{\ln6}=6'))],
      r6, r'Vilken funktion ”tar bort” \(e\) och lämnar exponenten?', r6,
      alt=[(r'\(x=\dfrac6e\)', r'Man kan inte dividera bort basen \(e\). Den sitter som bas, inte som faktor.'),
           (r'\(x=e^6\)', r'\(e^6\approx403\). Det är \(e\) upphöjt till 6, inte exponenten som ger 6.'),
           (r6, None),
           (r'\(x=\sqrt6\)', r'Roten ur ger inte exponenten. Ta \(\ln\) av båda leden.')], formaga=('begrepp',))

    utr(K(FE, 1, p(r'Lös ekvationen \(5e^x=35\).'),
          [li(r'Dividera båda leden med 5 så att \(e^x\) står ensam', mt(r'e^x=7')),
           li(r'Ta \(\ln\) av båda leden: \(\ln(e^x)=x\)', mt(r'x=\ln7\approx1{,}95'))],
          r'\(x=\ln7\)', r'Få \(e^x\) ensam först. Vad ska du dividera båda leden med?', 'ln(7)', kg=EXAKT), 'ln(7)')

    utr(K(FL, 1, p(r'Skriv \(\ln24-\ln3\) som en enda logaritm.'),
          [li(KVOT, mt(r'\ln24-\ln3=\ln\frac{24}{3}')),
           li('Förenkla kvoten', mt(r'\ln\frac{24}{3}=\ln8'))],
          r'\(\ln8\)', 'Vilken logaritmlag hör ihop med en skillnad mellan två logaritmer?', 'ln(8)',
          kg='Skriv svaret som ln av ett tal.'), 'ln(8)')

    K(FL, 1, p(r'Det gäller att \(\ln2\approx0{,}693\).') + p(r'Bestäm \(\ln8\) utan att använda ln-knappen på räknaren.'),
      [li(r'Skriv 8 som en potens av 2', mt(r'8=2^3')),
       li(POT, mt(r'\ln8=\ln(2^3)=3\ln2\approx3\cdot0{,}693=2{,}079'))],
      r'\(\ln8\approx2{,}079\)', 'Vilken potens av 2 är 8? Vilken logaritmlag flyttar sedan ner exponenten?', 2.079, tol=0.001, kg='Svara med tre decimaler.')

    r8 = r'\(\ln5+\ln x\)'
    K(FL, 1, p(r'Vilket uttryck är lika med \(\ln(5x)\) för alla \(x\gt0\)?'),
      [li(PROD, mt(r'\ln(5x)=\ln5+\ln x')),
       li('Produkten inne i logaritmen blir en summa', p(r'Det är \(5x\) som är en produkt, och därför delas logaritmen upp i två termer.'))],
      r8, 'Vad händer med en produkt inne i en logaritm?', r8,
      alt=[(r'\(5\ln x\)', r'\(5\ln x=\ln(x^5)\). Faktorn 5 är ingen exponent här.'),
           (r'\(\ln5\cdot\ln x\)', 'En produkt inne i logaritmen ger en summa, inte en produkt av logaritmer.'),
           (r8, None),
           (r'\(\ln5+x\)', r'Även \(x\) ska stå inne i en logaritm.')], formaga=('begrepp',))

    K(FL, 1, p(r'Bestäm det exakta värdet av \(e^{2\ln3}\).'),
      [li(POT, mt(r'2\ln3=\ln(3^2)=\ln9')),
       li(INV, mt(r'e^{2\ln3}=e^{\ln9}=9'))],
      r'\(9\)', r'Skriv om \(2\ln3\) som logaritmen av ett enda tal.', 9)

    # ================================================================== nivå 2
    K(FE, 2, p(r'Mängden av ett läkemedel i blodet är \(M(t)=40e^{-0{,}25t}\) mg, där \(t\) är tiden i timmar efter att det togs.')
      + p('Hur lång tid tar det tills 10 mg är kvar?'),
      [li(r'Sätt \(M(t)=10\) och dividera med 40', mt(r'40e^{-0{,}25t}=10\quad\Rightarrow\quad e^{-0{,}25t}=0{,}25')),
       li(r'Ta \(\ln\) av båda leden', mt(r'-0{,}25t=\ln0{,}25')),
       li(r'Lös ut \(t\)', mt(r't=\frac{\ln0{,}25}{-0{,}25}\approx5{,}55'))],
      'Det tar cirka 5,5 timmar.', r'Få \(e^{-0{,}25t}\) ensam innan du logaritmerar.', LN(0.25) / -0.25, tol=0.05,
      kg='Svara med en decimal.', enhet='h', mr=True, formaga=('procedur', 'modellering'))

    utr(K(FE, 2, p(r'Lös ekvationen \(e^{2x}=3e^x\).'),
          [li(r'Dividera båda leden med \(e^x\), som aldrig är 0', mt(r'\frac{e^{2x}}{e^x}=e^{x}=3')),
           li(r'Ta \(\ln\) av båda leden', mt(r'x=\ln3\approx1{,}10'))],
          r'\(x=\ln3\)', r'Vad blir \(\dfrac{e^{2x}}{e^x}\)?', 'ln(3)', kg=EXAKT), 'ln(3)')

    utr(K(FE, 2, p(r'Lös ekvationen \(2^x=e^3\).'),
          [li(r'Ta \(\ln\) av båda leden', mt(r'\ln(2^x)=\ln(e^3)')),
           li(POT + r' och \(\ln(e^3)=3\)', mt(r'x\ln2=3')),
           li(r'Lös ut \(x\)', mt(r'x=\frac{3}{\ln2}\approx4{,}33'))],
          r'\(x=\dfrac{3}{\ln2}\)', r'Logaritmera båda leden. Vad blir \(\ln(e^3)\)?', '3/ln(2)', kg=EXAKT), '3/ln(2)')

    K(FE, 2, p(r'Ett kapital växer enligt \(K(t)=5\,000e^{0{,}04t}\) kr, där \(t\) är tiden i år.')
      + p('Efter hur lång tid har kapitalet fördubblats?'),
      [li('Fördubbling betyder att kapitalet är 10 000 kr', mt(r'5\,000e^{0{,}04t}=10\,000\quad\Rightarrow\quad e^{0{,}04t}=2')),
       li(r'Ta \(\ln\) av båda leden', mt(r'0{,}04t=\ln2')),
       li(r'Lös ut \(t\)', mt(r't=\frac{\ln2}{0{,}04}\approx17{,}3'))],
      'Kapitalet har fördubblats efter cirka 17,3 år.', 'Hur stort är kapitalet när det har fördubblats?', round(LN(2) / 0.04, 1),
      tol=0.05, kg='Svara med en decimal.', enhet='år', mr=True, formaga=('procedur', 'modellering'))

    K(FL, 2, p(r'Förenkla \(\ln(e^2x)-\ln x\) för \(x\gt0\).'),
      [li(PROD, mt(r'\ln(e^2x)=\ln(e^2)+\ln x=2+\ln x')),
       li(r'\(\ln x\) tar ut varandra', mt(r'2+\ln x-\ln x=2'))],
      r'\(2\)', r'Dela upp \(\ln(e^2x)\) i två logaritmer.', 2)

    utr(K(FL, 2, p(r'Skriv \(2\ln3+\ln5-\ln15\) som en enda logaritm och förenkla.'),
          [li(POT, mt(r'2\ln3=\ln9')),
           li(PROD + ' och ' + KVOT, mt(r'\ln9+\ln5-\ln15=\ln\frac{9\cdot5}{15}')),
           li('Förenkla kvoten', mt(r'\ln\frac{45}{15}=\ln3'))],
          r'\(\ln3\)', 'Börja med att flytta in 2:an som en exponent.', 'ln(3)', kg='Skriv svaret som ln av ett tal.'), 'ln(3)')

    K(FL, 2, p(r'Lös ekvationen \(\ln x+\ln4=\ln20\).'),
      [li(PROD, mt(r'\ln(4x)=\ln20')),
       li('Samma logaritm ger samma tal', mt(r'4x=20\quad\Rightarrow\quad x=5'))],
      r'\(x=5\)', 'Skriv vänsterledet som en enda logaritm.', 5)

    K(FL, 2, p(r'Lös ekvationen \(2\ln x=\ln49\).'),
      [li(POT, mt(r'\ln(x^2)=\ln49\quad\Rightarrow\quad x^2=49')),
       li(r'Bara positiva \(x\) går att ta logaritmen av', mt(r'x=7')),
       li(r'\(x=-7\) är ingen lösning', p(r'\(\ln(-7)\) är inte definierat, så den negativa roten stryks.'))],
      r'\(x=7\)', r'Vilka \(x\) kan stå i \(\ln x\)?', 7, formaga=('procedur', 'resonemang'))

    K(FI, 2, p(r'Lös ekvationen \(\ln(2x-1)=0\).'),
      [li(DEF + r' med \(\ln1=0\)', mt(r'2x-1=e^0=1')),
       li(r'Lös ut \(x\)', mt(r'2x=2\quad\Rightarrow\quad x=1'))],
      r'\(x=1\)', r'Vilket tal har logaritmen 0?', 1)

    utr(K(FI, 2, p(r'Lös ekvationen \(\ln(x+3)=2\).'),
          [li(DEF, mt(r'x+3=e^2')),
           li(r'Lös ut \(x\)', mt(r'x=e^2-3\approx4{,}39'))],
          r'\(x=e^2-3\)', r'Skriv om ekvationen utan ln. Vad måste \(x+3\) vara?', 'e^2-3', kg=EXAKT), 'e^2-3')

    rs = r'\(y=\ln x\)'
    K(FI, 2, p(r'Figuren visar grafen till \(y=e^x\), den streckade linjen \(y=x\) och en kurva \(K\) som är spegelbilden av \(y=e^x\) i linjen.')
      + fig(graf(-2, 5, -2, 5, [(EXP, -2, BLA, None), (LN, 0.13, ORA, None), (lambda x: x, -2, GRA, '6 5')],
                 range(-2, 6), range(-2, 6), (1, 2, 3, 4), (1, 2, 3, 4),
                 'Grafen till y = e upphöjt till x, linjen y = x streckad och kurvan K som är spegelbilden av y = e upphöjt till x i linjen y = x',
                 texter=((1.75, 3.6, 'y = eˣ', BLA, 'start'), (4.9, 1.95, 'K', ORA, 'end'), (4.95, 3.55, 'y = x', GRA, 'end'))))
      + p(r'Vilken funktion har grafen \(K\)?'),
      [li(r'Spegling i \(y=x\) byter plats på \(x\) och \(y\)', p(r'Punkten \((a,e^a)\) på \(y=e^x\) blir \((e^a,a)\) på \(K\).')),
       li(r'Om \(x=e^y\) så är \(y=\ln x\)', p(r'\(\ln x\) och \(e^x\) är inverser till varandra, därför är graferna spegelbilder i \(y=x\).'))],
      rs, r'Vilken funktion ”gör baklänges” det som \(e^x\) gör?', rs,
      alt=[(r'\(y=e^{-x}\)', r'\(y=e^{-x}\) är spegelbilden i \(y\)-axeln, inte i linjen \(y=x\).'),
           (rs, None),
           (r'\(y=-e^x\)', r'\(y=-e^x\) är spegelbilden i \(x\)-axeln och ligger helt under den.'),
           (r'\(y=\dfrac{1}{e^x}\)', r'\(\dfrac1{e^x}=e^{-x}\), som är spegelbilden i \(y\)-axeln.')], formaga=('begrepp',))

    # ================================================================== nivå 3
    K(FE, 3, p(r'En radioaktiv isotop sönderfaller så att mängden efter \(t\) dygn är \(N(t)=N_0e^{-0{,}0866t}\), där \(N_0\) är mängden från början.')
      + p('Bestäm halveringstiden.'),
      [li(r'Halveringstiden: \(N(t)=\frac{N_0}{2}\)', mt(r'N_0e^{-0{,}0866t}=\frac{N_0}{2}\quad\Rightarrow\quad e^{-0{,}0866t}=0{,}5')),
       li(r'\(N_0\) tar ut sig, så svaret beror inte på startmängden', mt(r'-0{,}0866t=\ln0{,}5')),
       li(r'Lös ut \(t\)', mt(r't=\frac{\ln0{,}5}{-0{,}0866}\approx8{,}0'))],
      'Halveringstiden är cirka 8,0 dygn.', 'Vad gäller för mängden när halva har sönderfallit? Du behöver inte veta startmängden.',
      round(LN(0.5) / -0.0866, 1), tol=0.05, kg='Svara med en decimal.', enhet='dygn', mr=True, formaga=('procedur', 'modellering'))

    K(FE, 3, p(r'En kastrull med soppa svalnar enligt \(T(t)=22+70e^{-0{,}05t}\), där \(T\) är temperaturen i °C och \(t\) tiden i minuter.')
      + p('Efter hur lång tid är soppan 50 °C?'),
      [li(r'Sätt \(T(t)=50\) och få exponentialtermen ensam', mt(r'70e^{-0{,}05t}=28\quad\Rightarrow\quad e^{-0{,}05t}=0{,}4')),
       li(r'Ta \(\ln\) av båda leden', mt(r'-0{,}05t=\ln0{,}4')),
       li(r'Lös ut \(t\)', mt(r't=\frac{\ln0{,}4}{-0{,}05}\approx18{,}3'))],
      'Soppan är 50 °C efter cirka 18,3 minuter.', 'Dra först bort 22 från båda leden.', round(LN(0.4) / -0.05, 1), tol=0.05,
      kg='Svara med en decimal.', enhet='min', mr=True, formaga=('procedur', 'modellering'))

    K(FE, 3, p(r'Ett sparkonto har räntan 3 % per år, så kapitalet efter \(t\) år är \(K(t)=K_0\cdot1{,}03^t\).')
      + p('Efter hur många år har kapitalet ökat med 50 %?'),
      [li('Ökning med 50 % betyder förändringsfaktorn 1,5', mt(r'K_0\cdot1{,}03^t=1{,}5K_0\quad\Rightarrow\quad1{,}03^t=1{,}5')),
       li(r'Ta \(\ln\) av båda leden. ' + POT, mt(r't\ln1{,}03=\ln1{,}5')),
       li(r'Lös ut \(t\)', mt(r't=\frac{\ln1{,}5}{\ln1{,}03}\approx13{,}7'))],
      'Kapitalet har ökat med 50 % efter cirka 13,7 år.', 'Vilken förändringsfaktor motsvarar en ökning med 50 %?',
      round(LN(1.5) / LN(1.03), 1), tol=0.05, kg='Svara med en decimal.', enhet='år', mr=True, formaga=('procedur', 'modellering'))

    K(FE, 3, p(r'Mängden av ämnet A minskar enligt \(A(t)=80e^{-0{,}3t}\) och mängden av ämnet B ökar enligt \(B(t)=10e^{0{,}2t}\), där \(t\) är tiden i timmar.')
      + p('Vid vilken tidpunkt är mängden av A dubbelt så stor som mängden av B?'),
      [li(r'Ställ upp \(A(t)=2B(t)\)', mt(r'80e^{-0{,}3t}=20e^{0{,}2t}')),
       li(r'Samla potenserna: \(\frac{e^{a}}{e^{b}}=e^{a-b}\)', mt(r'4=\frac{e^{0{,}2t}}{e^{-0{,}3t}}=e^{0{,}5t}')),
       li(r'Ta \(\ln\) av båda leden', mt(r'0{,}5t=\ln4\quad\Rightarrow\quad t=2\ln4\approx2{,}77'))],
      'Efter cirka 2,8 timmar.', r'Ställ upp \(A(t)=2\cdot B(t)\) och samla alla potenser av \(e\) på samma sida.', 2 * LN(4),
      tol=0.05, kg='Svara med en decimal.', enhet='h', mr=True, formaga=('procedur', 'modellering'))

    K(FL, 3, p(r'Lös ekvationen \(\ln(x+4)-\ln x=\ln3\).'),
      [li(KVOT, mt(r'\ln\frac{x+4}{x}=\ln3')),
       li('Samma logaritm ger samma tal', mt(r'\frac{x+4}{x}=3\quad\Rightarrow\quad x+4=3x\quad\Rightarrow\quad x=2')),
       li(r'Kontroll: \(x=2\) ger positiva tal i båda logaritmerna', mt(r'\ln6-\ln2=\ln3'))],
      r'\(x=2\)', 'Skriv vänsterledet som logaritmen av en kvot.', 2, formaga=('procedur', 'resonemang'))

    # ================================================================== nivå 4
    utr(K(FE, 4, p(r'Lös ekvationen \(2^x=3^{x-1}\).'),
          [li(r'Ta \(\ln\) av båda leden. ' + POT, mt(r'x\ln2=(x-1)\ln3')),
           li(r'Samla termerna med \(x\)', mt(r'x\ln3-x\ln2=\ln3\quad\Rightarrow\quad x(\ln3-\ln2)=\ln3')),
           li(r'Lös ut \(x\)', mt(r'x=\frac{\ln3}{\ln3-\ln2}\approx2{,}71'))],
          r'\(x=\dfrac{\ln3}{\ln3-\ln2}\approx2{,}71\)', r'Logaritmera båda leden och samla alla termer med \(x\) på ena sidan.',
          'ln(3)/(ln(3)-ln(2))', kg=EXAKT), 'ln(3)/(ln(3)-ln(2))')

    K(FE, 4, p(r'Lös ekvationen \(e^x+2e^{-x}=3\).'),
      [li(r'Multiplicera båda leden med \(e^x\): \(e^{-x}\cdot e^x=1\)', mt(r'e^{2x}+2=3e^x')),
       li(r'Sätt \(t=e^x\) och använd pq-formeln: \(t=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
          mt(r't^2-3t+2=0\quad\Rightarrow\quad t=1{,}5\pm\sqrt{2{,}25-2}=1{,}5\pm0{,}5')),
       li(r'Båda \(t=1\) och \(t=2\) är positiva', mt(r'e^x=1\Rightarrow x=0\qquad e^x=2\Rightarrow x=\ln2'))],
      r'\(x=0\) eller \(x=\ln2\)', r'Multiplicera med \(e^x\). Då får du en andragradsekvation i \(e^x\).', ['0', 'ln(2)'],
      fmt='uttryck', tol=None, mangd='x', kg='Svara exakt. Skriv en lösning i varje svarsfält. Ordningen spelar ingen roll.',
      formaga=('procedur', 'problemlösning'))

    K(FE, 4, p(r'Grafen till \(f(x)=e^{kx}\) går genom punkten \((4,\,10)\).')
      + p(r'För vilket \(x\) är \(f(x)=100\)?'),
      [li(r'Sätt in punkten och lös ut \(k\)', mt(r'e^{4k}=10\quad\Rightarrow\quad k=\frac{\ln10}{4}')),
       li(r'Sätt \(f(x)=100\)', mt(r'e^{kx}=100\quad\Rightarrow\quad kx=\ln100')),
       li(POT + r': \(\ln100=2\ln10\)', mt(r'x=\frac{2\ln10}{\frac{\ln10}{4}}=8'))],
      r'\(x=8\)', r'Bestäm först \(k\). Kan \(\ln100\) skrivas med hjälp av \(\ln10\)?', 8, formaga=('problemlösning', 'resonemang'))

    K(FL, 4, p(r'Lös ekvationen \(\ln x+\ln(x+5)=2\ln6\).'),
      [li(PROD + ' och ' + POT, mt(r'\ln\big(x(x+5)\big)=\ln36\quad\Rightarrow\quad x^2+5x-36=0')),
       li(r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
          mt(r'x=-2{,}5\pm\sqrt{6{,}25+36}=-2{,}5\pm6{,}5')),
       li(r'Rötterna är \(x=4\) och \(x=-9\)', p(r'\(\ln(-9)\) är inte definierat, så bara \(x=4\) är en lösning.')),
       li('Kontroll', mt(r'\ln4+\ln9=\ln36=2\ln6'))],
      r'\(x=4\)', r'Skriv båda leden som en enda logaritm. Kontrollera att rötterna går att sätta in i \(\ln x\).', 4,
      formaga=('procedur', 'resonemang'))

    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
