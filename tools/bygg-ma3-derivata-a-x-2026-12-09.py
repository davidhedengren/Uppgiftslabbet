"""Påfyllnad Ma3 derivata_a_x (9 december 2026), omgång 38 i den löpande Ma3-påfyllnaden.

Området hade 71 kort (18/31/16/5/1). Här läggs 32 handskrivna kort till (nivå 1: 8, nivå 2: 10, nivå 3: 9, nivå 4: 5):
derivera 9ˣ, −2 · 3ˣ, 5 · 2ˣ − 3x och 2^(3x), vilken funktion som har en given derivata, när derivatan är negativ,
basbyte åt båda hållen, procentuell ökning ur e^(kt), tangent i en figur, tabell, populationer, sparkonto, läkemedel,
bilens värde, halveringstid, parallella tangenter, f′ = −f, exakt f′(0) som en logaritm, lika snabb tillväxt,
tangent genom en punkt på x-axeln, C och a ur f(0) och f′(2) och startbelopp ur tillväxthastighet. Ett kort är
mängdträning med deluppgifter. Inga svar upprepar ett befintligt svar i området.

Kurs 1b och 1c, kapitel 2. Räknare bara där svaret är ett närmevärde. Alla svar räknas om här.
Logg: agent/MA3_DERIVATA_A_X_2026-12-09.md.

  python tools/bygg-ma3-derivata-a-x-2026-12-09.py [--skriv]
"""
import collections
import importlib.util
import json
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
from a_uppgifter_hjalp import mt, al, p, li, ORA, ROD  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 derivata_a_x 2026-12-09'
OMR = 'derivata_a_x'
KAP = 2
KURS = ['1b', '1c']
FS, FD = 'Skriva a^x med basen e', 'Derivera a^x'
DAX = r'Derivatan av en exponentialfunktion: \(D(a^x)=a^x\ln a\)'
DCAX = r'Derivatan av \(C\cdot a^x\): \(D(C\cdot a^x)=C\cdot a^x\ln a\)'
BASE = r'Basbyte: \(a=e^{\ln a}\), så \(a^x=e^{x\ln a}\)'
DEKX = r'Derivatan av \(e^{kx}\): \(D(e^{kx})=ke^{kx}\)'
LN = math.log


def nara(a, b, e=1e-6):
    return abs(a - b) < e


def tangentfig():
    P = H.Plot(-2.6, 2.4, -0.6, 6.4, W=360, H=280, mr=24)
    P.axlar(xt=range(-2, 3), yt=range(1, 7), xlabel='x', ylabel='y')
    P.kurva(lambda x: 0.5 ** x, -2.6, 2.4)
    k = 0.5 ** -1 * LN(0.5)
    P.kurva(lambda x: 2 + k * (x + 1), -2.6, 0.45, color=ROD, w=2.2)
    P.punkt(-1, 2, 'P', dx=10, dy=-6, color=ORA)
    P.text(1.6, 0.95, 'y = f(x)', size=13)
    return P.svg('Grafen till f(x) = 0,5^x och tangenten i punkten P där x = −1. Tangenten lutar nedåt.')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, ordnad=None, **kw):
        mr = kw.pop('mr', False)
        if ordnad:
            q = O.kort(OMR, KAP, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mangd='x', mr=mr, **kw)
            q.update(svarsstruktur='ordnad', svarEtiketter=list(ordnad))
        else:
            q = O.kort(OMR, KAP, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=mr, **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def UT(*a, svar, **kw):
        return PF.uttryck(K(*a, **kw), svar)

    def DU(fam, intro, delar, led, mr=True, formaga=('procedur',)):
        q = H.bygg('x', KAP, OMR, fam, intro, delar, formaga, mr, False, led, {}, kurs=KURS)
        q.pop('id')
        q.update(tillagd=TILLAGD, arbetsinsats=2 if max(d['tn'] for d in delar) <= 2 else 3)
        if all(d['poang'][1] == 0 and d['poang'][2] == 0 for d in delar):
            q['niva'] = 'E'
        U.append(q)
        return q

    def D(fraga, steg, svar, led, ratt, tn, **kw):
        return H.del_(fraga, steg, svar, led, ratt, 'E' if tn <= 2 else 'C', tn, (1, 0, 0) if tn <= 2 else (0, 1, 0), **kw)

    # ================================================================== nivå 1
    UT(FD, 1, p(r'Derivera \(f(x)=9^x\).'),
       [li(DAX, mt(r'f^{\prime}(x)=9^x\ln9')),
        li(r'Basen 9 står kvar, och \(\ln9\) blir en faktor', p(r'\(\ln9\approx2{,}20\), så grafen blir allt brantare.'))],
       r'\(f^{\prime}(x)=9^x\ln9\)', 'Variabeln står i exponenten. Vilken regel gäller då?', '9^x*ln(9)', svar='9^x*ln(9)')

    UT(FD, 1, p(r'Derivera \(f(x)=-2\cdot3^x\).'),
       [li(DCAX, mt(r'f^{\prime}(x)=-2\cdot3^x\ln3')),
        li(r'Faktorn \(-2\) följer med', p(r'Derivatan är negativ för alla \(x\), så funktionen avtar hela tiden.'))],
       r'\(f^{\prime}(x)=-2\cdot3^x\ln3\)', 'Derivera 3ˣ och behåll faktorn −2.', '-2*3^x*ln(3)', svar='-2*3^x*ln(3)')

    r3 = r'\(2^x\)'
    K(FD, 1, p(r'Vilken av funktionerna har derivatan \(2^x\ln2\)?'),
      [li(DAX, mt(r'D(2^x)=2^x\ln2')),
       li('Jämför med de andra funktionerna', al(r'D(x^2)=2x', r'D(e^{2x})=2e^{2x}', r'D(x\ln2)=\ln2'))],
      r'Funktionen \(2^x\)', 'Derivera varje alternativ. Vilken regel ger faktorn ln 2?', r3, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x^2\)', r'Potensregeln ger \(D(x^2)=2x\). Här är \(x\) basen, inte exponenten.'),
           (r'\(e^{2x}\)', r'\(D(e^{2x})=2e^{2x}\). Faktorn blir 2, inte \(\ln2\).'),
           (r3, None),
           (r'\(x\ln2\)', r'Det är en rät linje med lutningen \(\ln2\). Derivatan är konstant, inte \(2^x\ln2\).')])

    UT(FS, 1, p(r'Skriv \(3^x\) som en potens med basen \(e\).'),
       [li(BASE, mt(r'3=e^{\ln3}')),
        li(r'Potenslagen \((e^{b})^x=e^{bx}\)', mt(r'3^x=\left(e^{\ln3}\right)^x=e^{x\ln3}'))],
       r'\(3^x=e^{x\ln3}\)', 'Skriv först talet 3 som e upphöjt till något.', 'e^(x*ln(3))', svar='e^(x*ln(3))')

    K(FS, 1, p(r'Vilket tal \(a\) gör att \(e^{x\ln5}=a^x\) för alla \(x\)?'),
      [li(r'Potenslagen baklänges: \(e^{x\ln5}=\left(e^{\ln5}\right)^x\)', p(r'Exponenten \(x\ln5\) delas upp i \(\ln5\) och \(x\).')),
       li(r'Definitionen av \(\ln\): \(e^{\ln5}=5\)', mt(r'e^{x\ln5}=5^x'))],
      r'\(a=5\)', 'Skriv e^(x ln 5) som (e^(ln 5))^x. Vad är e^(ln 5)?', 5, formaga=('begrepp',))

    UT(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=4\cdot2^x\). Bestäm \(f^{\prime}(0)\) exakt.'),
       [li(DCAX, mt(r'f^{\prime}(x)=4\cdot2^x\ln2')),
        li(r'Sätt in \(x=0\) och använd \(2^0=1\)', mt(r'f^{\prime}(0)=4\cdot1\cdot\ln2=4\ln2'))],
       r'\(f^{\prime}(0)=4\ln2\)', 'Derivera först. Vad är 2⁰?', '4*ln(2)', svar='4*ln(2)')

    v7 = 300 * LN(1.5)
    K(FD, 1, p(r'En population växer enligt \(N(t)=300\cdot1{,}5^t\), där \(t\) är tiden i år.') + p('Hur snabbt växer populationen när \\(t=0\\)?'),
      [li(DCAX, mt(r"N^{\prime}(t)=300\cdot1{,}5^t\ln1{,}5")),
       li(r'Sätt in \(t=0\)', mt(r"N^{\prime}(0)=300\ln1{,}5\approx121{,}6"))],
      'Populationen växer med cirka 122 individer per år.', 'Tillväxthastigheten är derivatan. Derivera och sätt in t = 0.',
      round(v7, 2), tol=0.01, mr=True, formaga=('procedur', 'modellering'))

    r8 = r'\(a=0{,}5\)'
    K(FD, 1, p(r'För vilket av värdena på \(a\) är derivatan av \(f(x)=a^x\) negativ?'),
      [li(DAX, p(r'Faktorn \(a^x\) är alltid positiv, så tecknet bestäms av \(\ln a\).')),
       li(r'\(\ln a\lt0\) när \(0\lt a\lt1\)', mt(r'\ln0{,}5\approx-0{,}69\lt0'))],
      r'\(a=0{,}5\)', 'aˣ är alltid positivt. Vilken faktor avgör tecknet på derivatan?', r8, fmt='text', formaga=('begrepp',),
      alt=[(r'\(a=2\)', r'\(\ln2\gt0\), så derivatan är positiv. Funktionen \(2^x\) växer.'),
           (r'\(a=e\)', r'\(\ln e=1\gt0\). Derivatan är \(e^x\), som är positiv.'),
           (r8, None),
           (r'\(a=10\)', r'\(\ln10\gt0\), så \(10^x\) växer och derivatan är positiv.')])

    # ================================================================== nivå 2
    UT(FD, 2, p(r'Derivera \(f(x)=5\cdot2^x-3x\).'),
       [li(DCAX, mt(r'D(5\cdot2^x)=5\cdot2^x\ln2')),
        li(r'Derivera termen \(-3x\)', mt(r'D(-3x)=-3')),
        li('Lägg ihop termernas derivator', mt(r'f^{\prime}(x)=5\cdot2^x\ln2-3'))],
       r'\(f^{\prime}(x)=5\cdot2^x\ln2-3\)', 'Derivera term för term. Vilken regel gäller för varje term?', '5*2^x*ln(2)-3',
       svar='5*2^x*ln(2)-3')

    UT(FD, 2, p(r'Derivera \(f(x)=2^{3x}\).'),
       [li(r'Potenslagen: \(2^{3x}=\left(2^3\right)^x=8^x\)', mt(r'f(x)=8^x')),
        li(DAX, mt(r'f^{\prime}(x)=8^x\ln8')),
        li(r'Skriv tillbaka: \(8^x=2^{3x}\) och \(\ln8=3\ln2\)', mt(r'f^{\prime}(x)=3\ln2\cdot2^{3x}'))],
       r'\(f^{\prime}(x)=3\ln2\cdot2^{3x}\)', 'Skriv om 2^(3x) som en potens med exponenten x.', '3*ln(2)*2^(3x)', svar='3*ln(2)*2^(3x)')

    p11 = (math.exp(0.2) - 1) * 100
    K(FS, 2, p(r'En storhet växer enligt \(N(t)=800e^{0{,}2t}\).') + p(r'Med hur många procent ökar \(N\) per tidsenhet?'),
      [li(r'Skriv om till formen \(C\cdot a^t\): \(e^{0{,}2t}=\left(e^{0{,}2}\right)^t\)', mt(r'e^{0{,}2}\approx1{,}2214')),
       li(r'Förändringsfaktorn \(1{,}2214\) betyder en ökning', mt(r'1{,}2214-1=0{,}2214\approx22{,}1\,\%'))],
      r'\(N\) ökar med cirka \(22{,}1\) % per tidsenhet.', 'Skriv modellen som 800 · aᵗ. Vilken förändringsfaktor är a?', round(p11, 2),
      tol=0.05, enhet='%', mr=True, formaga=('begrepp', 'modellering'))

    UT(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=10^x\). Bestäm \(f^{\prime}(2)\) exakt.'),
       [li(DAX, mt(r'f^{\prime}(x)=10^x\ln10')),
        li(r'Sätt in \(x=2\)', mt(r'f^{\prime}(2)=10^2\ln10=100\ln10'))],
       r'\(f^{\prime}(2)=100\ln10\)', 'Derivera och sätt in x = 2. Låt ln 10 stå kvar.', '100*ln(10)', svar='100*ln(10)')

    k13 = 0.5 ** -1 * LN(0.5)
    K(FD, 2, p(r'Figuren visar grafen till \(f(x)=0{,}5^x\) och tangenten i punkten \(P\), där \(x=-1\).') + tangentfig()
      + p('Bestäm tangentens lutning.'),
      [li(DAX, mt(r'f^{\prime}(x)=0{,}5^x\ln0{,}5')),
       li(r'Sätt in \(x=-1\): \(0{,}5^{-1}=2\)', mt(r'f^{\prime}(-1)=2\ln0{,}5\approx-1{,}39')),
       li('Tecknet stämmer med figuren', p('Grafen avtar, så tangenten lutar nedåt.'))],
      r'Lutningen är cirka \(-1{,}39\).', 'Tangentens lutning är derivatan i x = −1. Vad är 0,5 upphöjt till −1?', round(k13, 4), tol=0.005,
      mr=True, formaga=('procedur', 'begrepp'))

    UT(FS, 2, p(r'Derivera \(f(x)=e^{x\ln3}\).'),
       [li(DEKX, p(r'Här är \(k=\ln3\), som är en konstant.')),
        li(r'Derivera med \(k=\ln3\)', mt(r'f^{\prime}(x)=\ln3\cdot e^{x\ln3}')),
        li(BASE, mt(r'\ln3\cdot e^{x\ln3}=3^x\ln3'))],
       r'\(f^{\prime}(x)=\ln3\cdot e^{x\ln3}=3^x\ln3\)', 'Exponenten är k · x där k = ln 3.', 'ln(3)*e^(x*ln(3))', svar='ln(3)*e^(x*ln(3))',
       formaga=('procedur', 'begrepp'))

    v15 = 20000 * 1.03 ** 10 * LN(1.03)
    K(FD, 2, p(r'Ett sparbelopp är \(K(t)=20\,000\cdot1{,}03^t\) kr efter \(t\) år.') + p('Hur snabbt ökar beloppet efter 10 år?'),
      [li(DCAX, mt(r"K^{\prime}(t)=20\,000\cdot1{,}03^t\ln1{,}03")),
       li(r'Sätt in \(t=10\)', mt(r"K^{\prime}(10)=20\,000\cdot1{,}03^{10}\ln1{,}03\approx794{,}5"))],
      'Beloppet ökar med cirka 794 kr per år.', 'Derivatan anger hur snabbt beloppet ökar. Sätt in t = 10.', round(v15, 2), tol=0.5,
      enhet='kr per år', mr=True, formaga=('procedur', 'modellering'))

    v16 = 60 * 0.75 ** 2 * LN(0.75)
    K(FD, 2, p(r'Mängden läkemedel i blodet är \(M(t)=60\cdot0{,}75^t\) mg, där \(t\) är tiden i timmar.')
      + p(r"Bestäm \(M^{\prime}(2)\)."),
      [li(DCAX, mt(r"M^{\prime}(t)=60\cdot0{,}75^t\ln0{,}75")),
       li(r'Sätt in \(t=2\)', mt(r"M^{\prime}(2)=60\cdot0{,}5625\cdot\ln0{,}75\approx-9{,}71")),
       li(r'Tolka tecknet: \(\ln0{,}75\lt0\)', p('Efter 2 timmar minskar mängden med cirka 9,7 mg per timme.'))],
      r"\(M^{\prime}(2)\approx-9{,}71\). Mängden minskar med cirka 9,7 mg per timme.", 'Derivera och sätt in t = 2. Varför blir svaret negativt?',
      round(v16, 3), tol=0.005, mr=True, formaga=('procedur', 'modellering'))

    a18 = math.exp(0.5)
    K(FS, 2, p(r'Funktionen \(g(t)=6e^{0{,}5t}\) beskriver en tillväxt. Den kan också skrivas \(g(t)=6\cdot a^t\).') + p(r'Ange \(a\).'),
      [li(r'Potenslagen: \(e^{0{,}5t}=\left(e^{0{,}5}\right)^t\)', mt(r'a=e^{0{,}5}')),
       li(r'Beräkna \(e^{0{,}5}\)', mt(r'a\approx1{,}649'))],
      r'\(a=e^{0{,}5}\approx1{,}649\)', 'Skriv e^(0,5t) som (e^(0,5))ᵗ.', round(a18, 4), tol=0.0005, mr=True)

    v19 = 2.5 * LN(2.5)
    K(FD, 2, p(r'I tabellen visas några värden för en funktion \(f(x)=a^x\).')
      + O.tabell([r'\(x\)', '0', '1', '2'], [[r'\(f(x)\)', '1', r'\(2{,}5\)', r'\(6{,}25\)']], 280)
      + p(r"Bestäm \(f^{\prime}(1)\)."),
      [li(r'Basen ur tabellen: \(f(1)=a^1\)', mt(r'a=2{,}5')),
       li(DAX, mt(r"f^{\prime}(1)=2{,}5^1\ln2{,}5\approx2{,}29"))],
      r"\(f^{\prime}(1)\approx2{,}29\)", 'Vilken bas har funktionen? Läs av f(1).', round(v19, 4), tol=0.005, mr=True)

    # ================================================================== nivå 3
    a, b = 2 * LN(6), 12 * LN(6)
    xc = LN(50 / LN(6)) / LN(6)
    DU(FD, p(r'För funktionen \(f\) gäller att \(f(x)=2\cdot6^x\).'),
       [D(r"Bestäm \(f^{\prime}(0)\).",
          [li(DCAX, mt(r"f^{\prime}(x)=2\cdot6^x\ln6")),
           li(r'Sätt in \(x=0\)', mt(r"f^{\prime}(0)=2\ln6\approx3{,}58"))],
          r"\(f^{\prime}(0)\approx3{,}58\)", 'Derivera och sätt in x = 0. Vad är 6⁰?', round(a, 4), 1, tol=0.005),
        D(r"Bestäm \(f^{\prime}(1)\).",
          [li(DCAX, mt(r"f^{\prime}(x)=2\cdot6^x\ln6")),
           li(r'Sätt in \(x=1\)', mt(r"f^{\prime}(1)=12\ln6\approx21{,}50"))],
          r"\(f^{\prime}(1)\approx21{,}50\)", 'Derivera och sätt in x = 1.', round(b, 4), 2, tol=0.005),
        D(r"För vilket \(x\) är \(f^{\prime}(x)=100\)?",
          [li(DCAX, mt(r"2\cdot6^x\ln6=100")),
           li(r'Lös ut potensen \(6^x\)', mt(r'6^x=\frac{50}{\ln6}\approx27{,}906')),
           li(r'Logaritmera: \(x=\frac{\ln27{,}906}{\ln6}\)', mt(r'x\approx1{,}86'))],
          r'\(x\approx1{,}86\)', 'Sätt derivatan lika med 100 och lös ut 6ˣ först.', round(xc, 4), 3, tol=0.005)],
       'Använd regeln D(C · aˣ) = C · aˣ ln a i alla delar.')

    t20 = LN(5 / LN(3)) / LN(3)
    K(FD, 3, p(r'Antalet följare på ett konto är \(F(t)=100\cdot3^t\), där \(t\) är tiden i månader.')
      + p('Efter hur lång tid ökar antalet följare med 500 per månad?'),
      [li(DCAX, mt(r"F^{\prime}(t)=100\cdot3^t\ln3")),
       li(r"Sätt \(F^{\prime}(t)=500\)", al(r'100\cdot3^t\ln3=500', r'3^t=\frac{5}{\ln3}\approx4{,}551')),
       li(r'Logaritmera: \(t=\frac{\ln4{,}551}{\ln3}\)', mt(r't\approx1{,}38'))],
      'Efter cirka 1,38 månader.', 'Tillväxthastigheten är derivatan. Sätt den lika med 500 och lös ut 3ᵗ.', round(t20, 4), tol=0.005,
      enhet='månader', mr=True, formaga=('procedur', 'modellering'))

    k21 = 2 * LN(4)
    m21 = 2 - k21 * 0.5
    K(FD, 3, p(r'Tangenten till kurvan \(y=4^x\) dras i punkten där \(x=0{,}5\).') + p('Var skär tangenten y-axeln?'),
      [li(r'Punkten: \(4^{0{,}5}=2\)', p(r'Tangeringspunkten är \((0{,}5,\,2)\).')),
       li(DAX, mt(r"y^{\prime}(0{,}5)=4^{0{,}5}\ln4=2\ln4\approx2{,}773")),
       li(r'Räta linjens ekvation: \(y=kx+m\) genom \((0{,}5,\,2)\)', al(r'2=2{,}773\cdot0{,}5+m', r'm\approx0{,}61'))],
      r'Tangenten skär y-axeln där \(y\approx0{,}61\).', 'Bestäm punkten och lutningen. Sätt sedan in punkten i y = kx + m.', round(m21, 4),
      tol=0.005, mr=True, formaga=('procedur', 'problemlösning'))

    t22 = LN(0.5) / LN(0.88)
    K(FS, 3, p('Ett radioaktivt ämne minskar med 12 % per år. Mängden kan skrivas \\(M(t)=M_0e^{kt}\\).')
      + p('Bestäm \\(k\\) och ämnets halveringstid.'),
      [li(r'Förändringsfaktorn: \(e^{k}=0{,}88\)', mt(r'k=\ln0{,}88\approx-0{,}1278')),
       li(r'Halveringstid: \(e^{kt}=0{,}5\)', al(r'kt=\ln0{,}5', r't=\frac{\ln0{,}5}{\ln0{,}88}\approx5{,}42'))],
      r'\(k\approx-0{,}128\) och halveringstiden är cirka \(5{,}42\) år.', 'En minskning med 12 % ger faktorn 0,88 per år. Sätt e^(kt) = 0,5.',
      [round(LN(0.88), 4), round(t22, 4)], ordnad=['k', 'Halveringstid (år)'], tol=0.005, mr=True, formaga=('procedur', 'modellering'))

    x23 = LN(2 / LN(5)) / LN(5)
    K(FD, 3, p(r'I vilken punkt är tangenten till kurvan \(y=5^x\) parallell med linjen \(y=2x+1\)? Ange \(x\)-koordinaten.'),
      [li('Parallella linjer har samma lutning', p(r'Tangentens lutning ska vara 2.')),
       li(DAX, al(r'5^x\ln5=2', r'5^x=\frac{2}{\ln5}\approx1{,}2427')),
       li(r'Logaritmera: \(x=\frac{\ln1{,}2427}{\ln5}\)', mt(r'x\approx0{,}135'))],
      r'\(x\approx0{,}135\)', 'Vilken lutning har linjen? Sätt derivatan lika med den.', round(x23, 5), tol=0.002, mr=True,
      formaga=('procedur', 'problemlösning'))

    t24 = LN(20000 / (250000 * -LN(0.85))) / LN(0.85)
    K(FD, 3, p(r'En bils värde är \(V(t)=250\,000\cdot0{,}85^t\) kr, där \(t\) är bilens ålder i år.')
      + p('När minskar värdet med 20 000 kr per år?'),
      [li(DCAX, mt(r"V^{\prime}(t)=250\,000\cdot0{,}85^t\ln0{,}85")),
       li(r"Minskningen 20 000 kr per år: \(V^{\prime}(t)=-20\,000\)", al(r'250\,000\cdot0{,}85^t\ln0{,}85=-20\,000', r'0{,}85^t\approx0{,}4923')),
       li(r'Logaritmera: \(t=\frac{\ln0{,}4923}{\ln0{,}85}\)', mt(r't\approx4{,}36'))],
      'När bilen är cirka 4,36 år.', 'En minskning betyder att derivatan är negativ. Sätt V′(t) = −20 000.', round(t24, 4), tol=0.005,
      enhet='år', mr=True, formaga=('procedur', 'modellering'))

    r25 = r'Modell \(A\) växer snabbast.'
    K(FS, 3, p(r'Två modeller för en tillväxt är \(A(t)=50e^{0{,}3t}\) och \(B(t)=50\cdot1{,}3^t\).') + p('Vilket påstående är sant?'),
      [li(r'Skriv \(A\) med en förändringsfaktor: \(e^{0{,}3t}=\left(e^{0{,}3}\right)^t\)', mt(r'e^{0{,}3}\approx1{,}350')),
       li('Jämför förändringsfaktorerna', p(r'\(1{,}350\gt1{,}3\). Båda startar på 50, men \(A\) ökar med cirka 35 % per tidsenhet och \(B\) med 30 %.'))],
      r25, 'Skriv om A så att du kan jämföra förändringsfaktorerna.', r25, fmt='text', mr=True, formaga=('begrepp', 'resonemang'),
      alt=[(r'Modell \(B\) växer snabbast.', r'\(e^{0{,}3}\approx1{,}35\), som är större än \(1{,}3\).'),
           ('Modellerna växer lika snabbt.', r'\(e^{0{,}3}\) är inte lika med \(1{,}3\). Talet \(0{,}3\) i exponenten är inte en procentsats.'),
           (r25, None)])

    UT(FD, 3, p(r'För funktionen \(f(x)=a^x\), där \(a\gt0\), gäller att \(f^{\prime}(x)=-f(x)\) för alla \(x\). Bestäm \(a\).'),
       [li(DAX, mt(r'a^x\ln a=-a^x')),
        li(r'Dela med \(a^x\), som aldrig är 0', mt(r'\ln a=-1')),
        li(r'Definitionen av \(\ln\)', mt(r'a=e^{-1}=\frac{1}{e}'))],
       r'\(a=\dfrac{1}{e}\)', 'Ställ upp derivatan och jämför med −f(x). Vad måste ln a vara?', '1/e', svar='1/e',
       formaga=('begrepp', 'problemlösning'))

    UT(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=3\cdot2^x+2\cdot3^x\). Bestäm \(f^{\prime}(0)\) och skriv svaret som en enda logaritm.'),
       [li(DCAX, mt(r'f^{\prime}(x)=3\cdot2^x\ln2+2\cdot3^x\ln3')),
        li(r'Sätt in \(x=0\)', mt(r'f^{\prime}(0)=3\ln2+2\ln3')),
        li(r'Logaritmlagarna: \(p\ln a=\ln a^p\) och \(\ln a+\ln b=\ln ab\)', mt(r'\ln2^3+\ln3^2=\ln8+\ln9=\ln72'))],
       r'\(f^{\prime}(0)=\ln72\)', 'Derivera term för term och sätt in x = 0. Använd sedan logaritmlagarna.', 'ln(72)', svar='ln(72)',
       formaga=('procedur',))

    # ================================================================== nivå 4
    t28 = LN(800 * LN(1.1) / (250 * LN(1.2))) / LN(1.2 / 1.1)
    K(FD, 4, p(r'Två populationer växer enligt \(A(t)=250\cdot1{,}2^t\) och \(B(t)=800\cdot1{,}1^t\), där \(t\) är tiden i år.')
      + p('När växer populationerna lika snabbt?'),
      [li('Lika snabb tillväxt betyder lika derivator', mt(r'250\cdot1{,}2^t\ln1{,}2=800\cdot1{,}1^t\ln1{,}1')),
       li(r'Samla potenserna: \(\frac{1{,}2^t}{1{,}1^t}=\left(\frac{1{,}2}{1{,}1}\right)^t\)',
          mt(r'\left(\frac{1{,}2}{1{,}1}\right)^t=\frac{800\ln1{,}1}{250\ln1{,}2}\approx1{,}6728')),
       li(r'Logaritmera: \(t\ln\frac{1{,}2}{1{,}1}=\ln1{,}6728\)', mt(r't=\frac{\ln1{,}6728}{\ln\frac{1{,}2}{1{,}1}}\approx5{,}91'))],
      'Efter cirka 5,91 år.', 'Sätt derivatorna lika. Samla potenserna på ena sidan med en potenslag.', round(t28, 4), tol=0.005, enhet='år',
      mr=True, formaga=('problemlösning', 'modellering'))

    a29 = 1 + 1 / LN(3)
    K(FD, 4, p(r'Tangenten till kurvan \(y=3^x\) i punkten där \(x=a\) går genom punkten \((1,\,0)\). Bestäm \(a\).'),
      [li(r'Tangenten i \((a,\,3^a)\) med lutningen \(3^a\ln3\)', mt(r'y-3^a=3^a\ln3\,(x-a)')),
       li(r'Sätt in punkten \((1,\,0)\)', al(r'-3^a=3^a\ln3\,(1-a)', r'-1=\ln3\,(1-a)')),
       li(r'Lös ut \(a\)', mt(r'a=1+\frac{1}{\ln3}\approx1{,}91'))],
      r'\(a=1+\dfrac{1}{\ln3}\approx1{,}91\)', 'Skriv tangentens ekvation i punkten (a, 3ᵃ). Sätt in (1, 0) och dela med 3ᵃ.', round(a29, 4),
      tol=0.005, mr=True, formaga=('problemlösning', 'procedur'))

    assert nara(2 * 9 * LN(3), 18 * LN(3))
    K(FD, 4, p(r'För funktionen \(f(x)=C\cdot a^x\), där \(a\gt1\), gäller att \(f(0)=2\) och \(f^{\prime}(2)=18\ln3\). Bestäm \(C\) och \(a\).'),
      [li(r'Startvärdet: \(f(0)=C\cdot a^0=C\)', mt('C=2')),
       li(DCAX, mt(r'f^{\prime}(2)=2a^2\ln a=18\ln3')),
       li(r'Pröva \(a=3\)', mt(r'2\cdot3^2\ln3=18\ln3')),
       li(r'Lösningen är den enda: \(a^2\ln a\) växer när \(a\gt1\)', p('Därför finns bara en lösning.'))],
      r'\(C=2\) och \(a=3\)', 'Använd f(0) för att få C. Jämför sedan 2a² ln a med 18 ln 3.', [2, 3], ordnad=['C', 'a'],
      formaga=('problemlösning', 'resonemang'))

    a31 = math.exp(0.25)
    K(FS, 4, p(r'Tangenten till kurvan \(y=a^x\), där \(a\gt1\), i punkten \((0,\,1)\) skär x-axeln där \(x=-4\). Bestäm \(a\).'),
      [li(DAX, p(r'Lutningen i \((0,\,1)\) är \(a^0\ln a=\ln a\), så tangenten är \(y=1+x\ln a\).')),
       li(r'Tangenten går genom \((-4,\,0)\)', al(r'0=1-4\ln a', r'\ln a=0{,}25')),
       li(r'Definitionen av \(\ln\): \(\ln a=0{,}25\) ger \(a=e^{0{,}25}\)', mt(r'a=e^{0{,}25}\approx1{,}284'))],
      r'\(a=e^{0{,}25}\approx1{,}284\)', 'Skriv tangentens ekvation i (0, 1). Sätt in punkten där den skär x-axeln.', round(a31, 4), tol=0.0005,
      mr=True, formaga=('problemlösning', 'procedur'))

    k32 = 1500 / (1.05 ** 10 * LN(1.05))
    K(FD, 4, p(r'Ett sparbelopp växer enligt \(K(t)=K_0\cdot1{,}05^t\) kr, där \(t\) är tiden i år. Efter 10 år ökar beloppet med 1 500 kr per år.')
      + p(r'Bestäm startbeloppet \(K_0\).'),
      [li(DCAX, mt(r"K^{\prime}(10)=K_0\cdot1{,}05^{10}\ln1{,}05=1\,500")),
       li(r'Lös ut \(K_0\)', mt(r'K_0=\frac{1\,500}{1{,}05^{10}\ln1{,}05}\approx18\,874'))],
      'Startbeloppet är cirka 18 874 kr.', 'Ställ upp K′(10) = 1 500 och lös ut K₀.', round(k32, 2), tol=1, enhet='kr', mr=True,
      formaga=('modellering', 'problemlösning'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FS, FD} <= fam, fam
    gamla = {json.dumps(q['rättSvar']) for q in bank if q.get('omr') == OMR and q.get('svarstyp') != 'alternativ'}
    nya = [O.rutnat(q) for q in O.numrera(bank, KAP, bygg())]
    for q in nya:
        if q['svarstyp'] != 'alternativ':
            assert json.dumps(q['rättSvar']) not in gamla, (q['id'], q['rättSvar'])
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:34], q.get('tolerans'),
              q['miniräknare'])
    svar = [json.dumps(q['rättSvar']) for q in nya if q['svarstyp'] != 'alternativ']
    assert len(svar) == len(set(svar)), 'dubblettsvar bland de nya'
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
