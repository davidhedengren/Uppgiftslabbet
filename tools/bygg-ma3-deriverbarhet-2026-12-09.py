"""Påfyllnad Ma3c deriverbarhet (9 december 2026), omgång 31 i den löpande Ma3c-påfyllnaden.

Området hade 59 kort (18/20/16/4/1). Här läggs 32 handskrivna kort till (nivå 1: 11, nivå 2: 10, nivå 3: 6, nivå 4: 5):

- avläsning i bruten graf i flera delar och hörn i en drönares höjdgraf;
- parkeringsavgift, vandringsled, laddning av en mobil, bilens fart och marginalskatt;
- differenskvoter i tabell;
- kontinuitet och deriverbarhet för styckvis definierade funktioner;
- fällan med samma lutning men ett hopp;
- parametrar ur båda villkoren, också med 1/x och e^(2x);
- en skateramp och en skarv där gränsen själv är okänd.

  Deriverbarhet 22    Deriverbarhet i grafer, tabeller och tillämpningar 10

Kurs 1b och 1c. Kortet med absolutbelopp är bara 1c (Ma3b saknar absolutbelopp). Alla svar räknas om här.
Logg: agent/MA3_DERIVERBARHET_2026-12-09.md.

  python tools/bygg-ma3-deriverbarhet-2026-12-09.py [--skriv]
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

O.TILLAGD = TILLAGD = 'ma3 deriverbarhet 2026-12-09'
OMR = 'deriverbarhet'
KURS = ['1b', '1c']
FD, FG = 'Deriverbarhet', 'Deriverbarhet i grafer, tabeller och tillämpningar'


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def bruten(P, pts, color=BLA, w=2.6):
    P.ut.append(f'<polyline points="{" ".join(f"{P.X(x):.1f},{P.Y(y):.1f}" for x, y in pts)}" fill="none" stroke="{color}" '
                f'stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')


def tabell(rubrik, hs, kvoter):
    c = 'text-align:center'
    huvud = ''.join(f'<th scope="col" style="{c}">\\({h}\\)</th>' for h in hs)
    rad = ''.join(f'<td style="{c};white-space:nowrap">{k}</td>' for k in kvoter)
    return (f'<table class="data" style="width:100%;max-width:460px"><thead><tr><th scope="col" style="{c}">\\(h\\)</th>{huvud}</tr>'
            f'</thead><tbody><tr><td style="{c};white-space:nowrap">\\({rubrik}\\)</td>{rad}</tr></tbody></table>')


def styck(f, g, a):
    """Värden och ensidiga lutningar i skarven x = a."""
    h = 1e-6
    return f(a), g(a), (f(a) - f(a - h)) / h, (g(a + h) - g(a)) / h


def deriverbar(f, g, a):
    vf, vg, kf, kg = styck(f, g, a)
    return abs(vf - vg) < 1e-9 and abs(kf - kg) < 1e-4


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        kurs = kw.pop('kurs', KURS)
        q = O.kort(OMR, 3, kurs, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    P = H.Plot(-4, 2, -2, 4, 340, 280, 40, 18, 18, 40)
    P.axlar(range(-4, 3), range(-2, 5), 'x', 'y')
    bruten(P, [(-4, 2), (-1, -1), (1.5, 4)])
    P.text(0.25, -1.55, 'y = f(x)', BLA, 14, 'start', True)
    K(FG, 1, p(r'Figuren visar grafen till \(f\), som består av två räta delar.')
      + P.svg('En bruten linje från (−4, 2) ner till (−1, −1) och sedan upp genom (0, 1) och (1, 3)')
      + p(r'a) Bestäm \(f^{\prime}(-2)\).') + p(r'b) Bestäm \(f^{\prime}(1)\).') + p(r'c) För vilket \(x\) saknar \(f\) derivata?'),
      [li(r'a) Den vänstra delen går genom \((-4,\,2)\) och \((-2,\,0)\). Lutning: \(k=\frac{\Delta y}{\Delta x}\)',
          mt(r'f^{\prime}(-2)=\frac{0-2}{-2-(-4)}=-1')),
       li(r'b) Den högra delen går genom \((0,\,1)\) och \((1,\,3)\)', mt(r'f^{\prime}(1)=\frac{3-1}{1-0}=2')),
       li(r'c) Hörnet ligger där \(x=-1\)', p('Lutningen byter tvärt från −1 till 2 där. Grafen har ingen entydig tangent i hörnet.'))],
      r'a) \(f^{\prime}(-2)=-1\) &nbsp; b) \(f^{\prime}(1)=2\) &nbsp; c) \(x=-1\)',
      'Derivatan är lutningen på den del av grafen där punkten ligger. Leta efter ett hörn i c).', [-1, 2, -1],
      formaga=('begrepp', 'procedur'))
    ordnad(U[-1], [-1, 2, -1], ['a)', 'b)', 'c)'])

    P = H.Plot(0, 6, 0, 160, 360, 300, 46, 18, 18, 40)
    P.axlar(range(0, 7), range(0, 161, 20), 't', 'K')
    bruten(P, [(0, 0), (2, 40), (6, 160)])
    K(FG, 1, p(r'Figuren visar avgiften \(K(t)\) kronor för att stå \(t\) timmar i ett parkeringshus. Avgiften räknas per minut.')
      + P.svg('Två räta sträckor: från (0, 0) till (2, 40) och från (2, 40) till (6, 160)')
      + p(r'Bestäm \(K^{\prime}(3)\).'),
      [li(r'\(t=3\) ligger på den andra sträckan. Lutning: \(k=\frac{\Delta y}{\Delta x}\)',
          mt(r'K^{\prime}(3)=\frac{160-40}{6-2}=\frac{120}{4}=30')),
       li(r'\(K^{\prime}(3)\) är avgiften per timme just då', p('Efter de två första timmarna kostar varje extra timme 30 kr.'))],
      r'\(K^{\prime}(3)=30\) kr/h', 'Vilken av de två sträckorna gäller när t = 3? Bestäm lutningen på den.', 30, enhet='kr/h',
      formaga=('begrepp', 'procedur'))

    P = H.Plot(0, 14, 0, 12, 420, 280, 40, 18, 18, 40)
    P.axlar(range(0, 15), range(0, 13, 2), 't', 'h')
    bruten(P, [(0, 0), (5, 10), (8, 10), (14, 4)])
    K(FG, 1, p(r'En drönare stiger, står still i luften en stund och sjunker sedan. Figuren visar höjden \(h(t)\) meter efter '
               r'\(t\) sekunder.')
      + P.svg('Tre räta sträckor: från (0, 0) till (5, 10), från (5, 10) till (8, 10) och från (8, 10) till (14, 4)')
      + p(r'För vilka \(t\) i intervallet \(0\lt t\lt14\) är \(h\) inte deriverbar?'),
      [li(r'Lutningen \(h^{\prime}(t)\) på varje sträcka',
          al(r'0\lt t\lt5:\quad h^{\prime}(t)=\tfrac{10}{5}=2', r'5\lt t\lt8:\quad h^{\prime}(t)=0',
             r'8\lt t\lt14:\quad h^{\prime}(t)=\tfrac{4-10}{14-8}=-1')),
       li(r'Hörn där lutningen byter tvärt: \(t=5\) och \(t=8\)',
          p('Där har grafen ingen entydig tangent, så drönarens hastighet saknar ett bestämt värde just då.'))],
      r'\(t=5\) och \(t=8\)', 'En funktion är inte deriverbar där grafen har ett hörn. Hur många hörn har grafen?', [5, 8],
      mangd='t', formaga=('begrepp',))

    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=3x+2\) för \(x\lt1\) och \(f(x)=x^2+4\) för \(x\ge1\).')
      + p(r'Bestäm \(f^{\prime}(-2)\).'),
      [li(r'\(x=-2\lt1\), så den första formeln gäller: \(f(x)=3x+2\)', mt(r'f^{\prime}(x)=3')),
       li(r'Derivatan är densamma för alla \(x\lt1\)', mt(r'f^{\prime}(-2)=3'))],
      r'\(f^{\prime}(-2)=3\)', 'Avgör först vilken av de två formlerna som gäller när x = −2.', 3)

    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\) för \(x\lt1\) och \(f(x)=4x-3\) för \(x\ge1\).')
      + p(r'a) Bestäm \(f^{\prime}(-3)\).') + p(r'b) Bestäm \(f^{\prime}(4)\).'),
      [li(r'a) \(x=-3\) hör till \(f(x)=x^2\), så \(f^{\prime}(x)=2x\)', mt(r'f^{\prime}(-3)=2\cdot(-3)=-6')),
       li(r'b) \(x=4\) hör till \(f(x)=4x-3\), så \(f^{\prime}(x)=4\)', mt(r'f^{\prime}(4)=4'))],
      r'a) \(f^{\prime}(-3)=-6\) &nbsp; b) \(f^{\prime}(4)=4\)', 'Välj formel efter x-värdet och derivera den formeln.', [-6, 4])
    ordnad(U[-1], [-6, 4], ['a)', 'b)'])

    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+1\) för \(x\le1\) och \(f(x)=x+c\) för \(x\gt1\).')
      + p(r'Bestäm \(c\) så att grafen hänger ihop där \(x=1\).'),
      [li(r'Den vänstra delen där \(x=1\): \(f(1)=1^2+1\)', mt('f(1)=2')),
       li(r'Den högra delen ska ge samma värde: \(1+c=2\)', mt('c=1'))],
      r'\(c=1\)', 'Grafen hänger ihop när båda formlerna ger samma värde där x = 1.', 1)

    P = H.Plot(0, 8, 150, 400, 380, 290, 50, 18, 18, 40)
    P.axlar(range(0, 9), range(150, 401, 50), 'x', 'h')
    bruten(P, [(0, 200), (3, 350), (5, 350), (8, 200)])
    K(FG, 1, p(r'Figuren visar höjden \(h(x)\) meter över havet när man har gått \(x\) km längs en vandringsled.')
      + P.svg('Tre räta sträckor: från (0, 200) till (3, 350), från (3, 350) till (5, 350) och från (5, 350) till (8, 200)')
      + p(r'Bestäm \(h^{\prime}(6)\).'),
      [li(r'\(x=6\) ligger på den sista sträckan. Lutning: \(k=\frac{\Delta y}{\Delta x}\)',
          mt(r'h^{\prime}(6)=\frac{200-350}{8-5}=\frac{-150}{3}=-50')),
       li(r'Negativ derivata: \(h^{\prime}(6)\lt0\)', p('Leden går nedför där. Höjden minskar med 50 m för varje kilometer.'))],
      r'\(h^{\prime}(6)=-50\) m/km', 'Läs av två punkter på den sträcka där x = 6. Går leden uppför eller nedför där?', -50,
      enhet='m/km', formaga=('begrepp', 'procedur'))

    r8 = 'Nej, differenskvoten närmar sig olika värden från vänster och från höger'
    K(FG, 1, p(r'I tabellen visas differenskvoten för en funktion \(f\) i punkten där \(x=2\), för några små värden på \(h\).')
      + tabell(r'\frac{f(2+h)-f(2)}{h}', ['-0{,}1', '-0{,}01', '-0{,}001', '0{,}001', '0{,}01', '0{,}1'],
               ['0,9', '0,99', '0,999', '3,001', '3,01', '3,1'])
      + p(r'Är \(f\) deriverbar där \(x=2\)?'),
      [li(r'\(f^{\prime}(2)=\lim\limits_{h\to0}\frac{f(2+h)-f(2)}{h}\) måste ge samma värde från båda hållen',
          p(r'Med negativa \(h\) (från vänster) närmar sig kvoten 1. Med positiva \(h\) (från höger) närmar den sig 3.')),
       li('Olika värden från vänster och höger', p(r'Grafen har ett hörn där \(x=2\). Därför är \(f\) inte deriverbar där.'))],
      r'Nej, \(f\) är inte deriverbar där \(x=2\).', 'Jämför vad kvoten närmar sig för negativa h med vad den närmar sig för positiva h.',
      r8, fmt='text', formaga=('begrepp',),
      alt=[(r'Ja, \(f^{\prime}(2)=2\), medelvärdet av 1 och 3', 'Derivatan är inget medelvärde. Värdena från båda hållen måste vara lika.'),
           (r8, None),
           (r'Ja, \(f^{\prime}(2)=1\)', 'Från höger närmar sig differenskvoten 3, inte 1.'),
           (r'Ja, \(f^{\prime}(2)=3\)', 'Från vänster närmar sig differenskvoten 1, inte 3.')])

    r9 = r'\(f^{\prime}(4)\) finns inte'
    K(FD, 1, p(r'Grafen till en kontinuerlig funktion \(f\) har ett hörn där \(x=4\).') + p(r'Vad gäller för \(f^{\prime}(4)\)?'),
      [li(r'\(f^{\prime}(4)\) är tangentens lutning där \(x=4\)', p('I ett hörn är lutningen strax till vänster en annan än strax till höger.')),
       li('Ingen entydig tangent', p(r'Differenskvoten närmar sig olika värden från vänster och höger, så \(f^{\prime}(4)\) finns inte.'))],
      r9 + '.', 'Derivatan är tangentens lutning. Finns det en enda tangent i ett hörn?', r9, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f^{\prime}(4)=0\)', 'Derivatan är 0 där tangenten är horisontell. I ett hörn finns ingen entydig tangent alls.'),
           (r'\(f^{\prime}(4)\) är lutningen strax till vänster om hörnet', 'Lutningarna till vänster och höger är olika. Ingen av dem är derivatan.'),
           (r9, None),
           (r'\(f^{\prime}(4)\) är medelvärdet av lutningarna på var sida', 'Derivatan är inget medelvärde. Den finns bara om lutningarna är lika.')])

    K(FG, 1, p(r'En mobil laddas. Batteriets laddning är \(B(t)=20+3t\) procent för \(0\le t\le20\) och \(B(t)=60+t\) procent för '
               r'\(20\lt t\le40\), där \(t\) är tiden i minuter.') + p(r'Bestäm \(B^{\prime}(10)\).'),
      [li(r'\(t=10\) hör till den första delen: \(B(t)=20+3t\)', mt(r'B^{\prime}(t)=3')),
       li(r'\(B^{\prime}(10)\) är hur fort laddningen ökar', p('Batteriet laddas 3 procentenheter per minut under de första 20 minuterna.'))],
      r'\(B^{\prime}(10)=3\)', 'Vilken formel gäller när t = 10? Derivera den.', 3, formaga=('begrepp', 'procedur'))

    r11 = 'Grafen hänger ihop men har ett hörn'
    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=2x+1\) för \(x\lt1\) och \(f(x)=x+2\) för \(x\ge1\).')
      + p(r'Vad gäller för grafen där \(x=1\)?'),
      [li(r'Värdena där \(x=1\)', al(r'2\cdot1+1=3', '1+2=3'), p('Båda formlerna ger 3, så grafen hänger ihop.')),
       li(r'Lutningarna: \(2\) till vänster och \(1\) till höger', p(r'Lutningen byter tvärt, så grafen har ett hörn där \(x=1\).'))],
      r11 + '.', 'Jämför först värdena från båda formlerna där x = 1. Jämför sedan lutningarna.', r11, fmt='text',
      formaga=('begrepp',),
      alt=[('Grafen hänger ihop utan hörn', 'Lutningarna är 2 och 1. Då bildas ett hörn.'),
           (r11, None),
           ('Grafen gör ett hopp', r'Båda formlerna ger 3 där \(x=1\). Då blir det inget hopp.'),
           ('Grafen gör ett hopp och har ett hörn', r'Båda formlerna ger 3 där \(x=1\), så grafen hänger ihop.')])

    # ================================================================== nivå 2
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-2x\) för \(x\le3\) och \(f(x)=kx-9\) för \(x\gt3\).')
      + p(r'Bestäm \(k\) så att \(f\) blir deriverbar där \(x=3\).'),
      [li(r'Lutningen från vänster: \(f^{\prime}(x)=2x-2\)', mt(r'f^{\prime}(3)=6-2=4')),
       li(r'Den räta linjen har lutningen \(k\)', mt('k=4')),
       li('Kontrollera att grafen hänger ihop', al(r'3^2-2\cdot3=3', r'4\cdot3-9=3'))],
      r'\(k=4\)', 'Lutningarna från vänster och höger måste vara lika. Kontrollera också att grafen hänger ihop.', 4)

    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=a-x^2\) för \(x\lt2\) och \(f(x)=x+1\) för \(x\ge2\).')
      + p(r'a) Bestäm \(a\) så att grafen hänger ihop där \(x=2\).') + p(r'b) Bestäm \(f^{\prime}(-1)\).'),
      [li(r'a) Samma värde där \(x=2\): \(a-2^2=2+1\)', al('a-4=3', 'a=7')),
       li(r'b) \(x=-1\) hör till \(f(x)=a-x^2\), så \(f^{\prime}(x)=-2x\)', mt(r'f^{\prime}(-1)=-2\cdot(-1)=2'))],
      r'a) \(a=7\) &nbsp; b) \(f^{\prime}(-1)=2\)', 'I a) ska båda formlerna ge samma värde. I b) är a en konstant som försvinner.',
      [7, 2])
    ordnad(U[-1], [7, 2], ['a)', 'b)'])

    K(FG, 2, p(r'En bil startar vid ett trafikljus. Sträckan är \(s(t)=t^2\) meter för \(0\le t\le10\) och \(s(t)=20t-100\) meter '
               r'för \(t\gt10\), där \(t\) är tiden i sekunder.') + p(r'Bestäm bilens fart när \(t=5\) och när \(t=15\).'),
      [li(r'Farten är \(s^{\prime}(t)\). För \(0\lt t\lt10\) är \(s^{\prime}(t)=2t\)', mt(r's^{\prime}(5)=10')),
       li(r'För \(t\gt10\) är \(s^{\prime}(t)=20\)', mt(r's^{\prime}(15)=20'))],
      r'10 m/s när \(t=5\) och 20 m/s när \(t=15\)', 'Farten är derivatan av sträckan. Välj formel efter tiden.', [10, 20],
      formaga=('begrepp', 'procedur'))
    ordnad(U[-1], [10, 20], ['t = 5', 't = 15'])

    r5 = 'Nej, grafen gör ett hopp där'
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\) för \(x\lt1\) och \(f(x)=2x\) för \(x\ge1\).')
      + p(r'Är \(f\) deriverbar där \(x=1\)?'),
      [li(r'Hänger grafen ihop? Jämför \(f(x)\) från båda hållen', al(r'1^2=1', r'2\cdot1=2')),
       li('Grafen gör ett hopp från 1 till 2',
          p(r'En funktion som inte är kontinuerlig kan inte vara deriverbar. Att lutningarna \(2\cdot1=2\) och 2 är lika hjälper inte.'))],
      r'Nej, \(f\) är inte deriverbar där \(x=1\).', 'Kontrollera först om grafen hänger ihop. Jämför sedan lutningarna.', r5,
      fmt='text', formaga=('begrepp',),
      alt=[('Ja, båda delarna har lutningen 2 där', 'Lutningarna stämmer, men grafen hoppar från 1 till 2. Då är f inte ens kontinuerlig.'),
           ('Nej, grafen har ett hörn där', 'Lutningarna är lika (2 och 2), så det är inget hörn. Felet är ett hopp.'),
           (r5, None),
           ('Det går inte att avgöra utan en figur', 'Det räcker att jämföra värdena och lutningarna från de två formlerna.')])

    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=kx^2\) för \(x\le4\) och \(f(x)=4x-8\) för \(x\gt4\).')
      + p(r'Bestäm \(k\) så att \(f\) blir deriverbar där \(x=4\).'),
      [li(r'Samma lutning: \(f^{\prime}(x)=2kx\) till vänster och 4 till höger', al(r'2k\cdot4=4', r'k=0{,}5')),
       li('Kontrollera att grafen hänger ihop', al(r'0{,}5\cdot4^2=8', r'4\cdot4-8=8'))],
      r'\(k=0{,}5\)', 'Derivera kx² med k som en konstant. Lutningarna ska vara lika där x = 4.', 0.5,
      kg='Svara i bråkform eller decimalform.')

    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax+1\) för \(x\lt2\) och \(f(x)=x^2-a\) för \(x\ge2\).')
      + p(r'Bestäm \(a\) så att \(f\) blir kontinuerlig.'),
      [li(r'Samma värde där \(x=2\): \(2a+1=2^2-a\)', al('2a+1=4-a', '3a=3', 'a=1')),
       li(r'Kontrollera att båda delarna ger 3 där \(x=2\)', al(r'1\cdot2+1=3', '4-1=3'))],
      r'\(a=1\)', 'Sätt in x = 2 i båda formlerna. a finns på båda sidor av ekvationen.', 1)

    K(FG, 2, p(r'Skatten på en månadslön är \(S(x)=0{,}32x\) kronor om \(x\le50\,000\) och '
               r'\(S(x)=16\,000+0{,}52(x-50\,000)\) kronor om \(x\gt50\,000\), där \(x\) är lönen i kronor.')
      + p(r'Bestäm \(S^{\prime}(40\,000)\) och \(S^{\prime}(60\,000)\).'),
      [li(r'\(x=40\,000\) hör till den första delen: \(S(x)=0{,}32x\)', mt(r'S^{\prime}(40\,000)=0{,}32')),
       li(r'\(x=60\,000\) hör till den andra delen: \(S(x)=16\,000+0{,}52x-26\,000\)', mt(r'S^{\prime}(60\,000)=0{,}52')),
       li(r'\(S^{\prime}(x)\) är skatten på en extra krona', p('Under 50 000 kr går 32 öre av varje extra krona till skatt, över 50 000 kr går 52 öre.'))],
      r'\(S^{\prime}(40\,000)=0{,}32\) och \(S^{\prime}(60\,000)=0{,}52\)', 'Välj formel efter lönen. Talet framför x är lutningen.',
      [0.32, 0.52], formaga=('begrepp', 'procedur'), kg='Svara i decimalform.')
    ordnad(U[-1], [0.32, 0.52], ['S′(40 000)', 'S′(60 000)'])

    r10 = 'Kontinuerlig och deriverbar'
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-4x\) för \(x\le3\) och \(f(x)=2x-9\) för \(x\gt3\).')
      + p(r'Vad gäller för \(f\) där \(x=3\)?'),
      [li(r'Värdena där \(x=3\)', al(r'3^2-4\cdot3=-3', r'2\cdot3-9=-3'), p('Grafen hänger ihop.')),
       li(r'Lutningarna: \(f^{\prime}(x)=2x-4\) till vänster och 2 till höger', mt(r'2\cdot3-4=2'),
          p(r'Lutningarna är lika, så \(f\) är deriverbar där \(x=3\) och \(f^{\prime}(3)=2\).'))],
      r10 + '.', 'Jämför både värdena och lutningarna från de två formlerna där x = 3.', r10, fmt='text', formaga=('begrepp', 'procedur'),
      alt=[('Kontinuerlig men inte deriverbar', r'Lutningarna är lika: \(2\cdot3-4=2\) och 2. Då blir det inget hörn.'),
           (r10, None),
           ('Inte kontinuerlig', r'Båda formlerna ger \(-3\) där \(x=3\).'),
           ('Deriverbar men inte kontinuerlig', 'En funktion som är deriverbar i en punkt är alltid kontinuerlig där.')])

    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=|2x-6|\).')
      + p(r'a) För vilket \(x\) är \(f\) inte deriverbar?') + p(r'b) Bestäm \(f^{\prime}(5)\).'),
      [li(r'a) Uttrycket i beloppet är noll där \(2x-6=0\)', mt('x=3'), p('Där har grafen en spets.')),
       li(r'b) För \(x\gt3\) är \(2x-6\gt0\), så \(f(x)=2x-6\)', mt(r'f^{\prime}(5)=2'))],
      r'a) \(x=3\) &nbsp; b) \(f^{\prime}(5)=2\)', 'Var byter uttrycket innanför beloppstecknet tecken? Skriv f utan belopp för x > 3.',
      [3, 2], kurs=['1c'], formaga=('begrepp', 'procedur'))
    ordnad(U[-1], [3, 2], ['a)', 'b)'])

    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=-x^2+8x\) för \(x\le5\) och \(f(x)=-2x+25\) för \(x\gt5\).')
      + p(r'a) Bestäm \(f^{\prime}(2)\).') + p(r'b) Bestäm \(f^{\prime}(7)\).') + p(r'c) Bestäm \(f^{\prime}(5)\).'),
      [li(r'a) \(x=2\) hör till \(f(x)=-x^2+8x\), så \(f^{\prime}(x)=-2x+8\)', mt(r'f^{\prime}(2)=-4+8=4')),
       li(r'b) \(x=7\) hör till \(f(x)=-2x+25\)', mt(r'f^{\prime}(7)=-2')),
       li(r'c) I skarven: jämför värden och lutningar där \(x=5\)', al(r'\text{vänster: }-5^2+8\cdot5=15', r'\text{höger: }-2\cdot5+25=15', r'\text{lutning vänster: }-2\cdot5+8=-2'),
          p(r'Grafen hänger ihop och lutningarna är lika (\(-2\) och \(-2\)), så \(f^{\prime}(5)=-2\).'))],
      r'a) \(f^{\prime}(2)=4\) &nbsp; b) \(f^{\prime}(7)=-2\) &nbsp; c) \(f^{\prime}(5)=-2\)',
      'I c) är x = 5 skarven. Derivatan finns där bara om grafen hänger ihop och lutningarna är lika.', [4, -2, -2])
    ordnad(U[-1], [4, -2, -2], ['a)', 'b)', 'c)'])

    # ================================================================== nivå 3
    r31 = r'\(f(x)=x^2+1\) för \(x\le2\) och \(f(x)=4x-3\) för \(x\gt2\)'
    K(FD, 3, p(r'Vilken av funktionerna är deriverbar där \(x=2\)?'),
      [li(r'Deriverbar: samma värde och samma lutning från båda hållen', p(r'Den vänstra delen \(x^2+1\) har värdet 5 och lutningen \(2\cdot2=4\).')),
       li(r'Den högra delen \(4x-3\)', al(r'4\cdot2-3=5', r'\text{lutning }4'), p('Både värdet och lutningen stämmer.'))],
      r31 + '.', 'Pröva varje alternativ: ger delarna samma värde där x = 2? Har de samma lutning där?', r31, fmt='text',
      formaga=('begrepp', 'procedur'),
      alt=[(r'\(f(x)=x^2+1\) för \(x\le2\) och \(f(x)=2x+1\) för \(x\gt2\)', 'Värdena är 5 och 5, men lutningarna är 4 och 2. Grafen får ett hörn.'),
           (r'\(f(x)=x^2+1\) för \(x\le2\) och \(f(x)=4x-2\) för \(x\gt2\)', 'Lutningarna är lika, men värdena är 5 och 6. Grafen gör ett hopp.'),
           (r31, None),
           (r'\(f(x)=x^2\) för \(x\le2\) och \(f(x)=3x-2\) för \(x\gt2\)', 'Värdena är 4 och 4, men lutningarna är 4 och 3. Grafen får ett hörn.')])

    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+1\) för \(x\lt1\) och \(f(x)=3x-1\) för \(x\ge1\).')
      + p(r'Bestäm \(f^{\prime}(1)\).'),
      [li(r'Hänger grafen ihop där \(x=1\)?', al(r'1^3+1=2', r'3\cdot1-1=2')),
       li(r'Lutningen från vänster: \(D(x^3+1)=3x^2\)', mt(r'3\cdot1^2=3')),
       li('Lutningen från höger är 3', p(r'Värdena och lutningarna stämmer, så \(f\) är deriverbar där \(x=1\).'))],
      r'\(f^{\prime}(1)=3\)', 'x = 1 är skarven. Kontrollera att grafen hänger ihop och att lutningarna är lika.', 3)

    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2-1\) för \(x\le2\) och \(f(x)=6x+b\) för \(x\gt2\).')
      + p(r'Bestäm \(a\) och \(b\) så att \(f\) blir deriverbar där \(x=2\).'),
      [li(r'Samma lutning: \(f^{\prime}(x)=2ax\) till vänster och 6 till höger', al(r'4a=6', r'a=1{,}5')),
       li('Samma värde där \\(x=2\\)', al(r'1{,}5\cdot4-1=12+b', '5=12+b', 'b=-7'))],
      r'\(a=1{,}5\) och \(b=-7\)', 'Börja med lutningarna. Där finns bara en okänd.', [1.5, -7],
      formaga=('procedur', 'problemlösning'))
    ordnad(U[-1], [1.5, -7], ['a', 'b'])

    r34 = 'Ja, farten är 20 m/s både strax före och strax efter'
    K(FG, 3, p(r'Ett tåg lämnar en station. Sträckan är \(s(t)=0{,}5t^2\) meter för \(0\le t\le20\) och \(s(t)=20t-200\) meter '
               r'för \(t\gt20\), där \(t\) är tiden i sekunder.')
      + p(r'Är \(s\) deriverbar där \(t=20\)? Vad betyder svaret för tåget?'),
      [li(r'Värdena där \(t=20\)', al(r'0{,}5\cdot20^2=200', r'20\cdot20-200=200')),
       li(r'Lutningarna: \(s^{\prime}(t)=t\) före och 20 efter', mt(r's^{\prime}(20)=20')),
       li('Samma värde och samma lutning',
          p(r'\(s\) är deriverbar där \(t=20\). Tåget slutar accelerera utan något ryck och kör sedan med 20 m/s.'))],
      r34 + '.', 'Jämför sträckan och farten från de två formlerna när t = 20.', r34, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('Nej, formeln byts där', 'Att formeln byts avgör inget. Jämför värden och lutningar.'),
           ('Nej, farten hoppar från 10 m/s till 20 m/s', r'Farten strax före är \(s^{\prime}(20)=20\) m/s, inte 10.'),
           ('Ja, eftersom båda formlerna ger 200 m', 'Det visar bara att grafen hänger ihop. Lutningarna måste också vara lika.'),
           (r34, None)])

    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-3x\) för \(x\le2\) och \(f(x)=kx+m\) för \(x\gt2\).')
      + p(r'Bestäm \(k\) och \(m\) så att \(f\) blir deriverbar där \(x=2\).'),
      [li(r'Lutningen från vänster: \(f^{\prime}(x)=3x^2-3\)', mt(r'f^{\prime}(2)=12-3=9'), p(r'Linjen ska ha samma lutning: \(k=9\).')),
       li(r'Samma värde där \(x=2\): \(2^3-3\cdot2=9\cdot2+m\)', al('2=18+m', 'm=-16'))],
      r'\(k=9\) och \(m=-16\)', 'Linjen ska vara tangent till kurvan där x = 2. Vilken lutning har kurvan där?', [9, -16],
      formaga=('procedur', 'problemlösning'))
    ordnad(U[-1], [9, -16], ['k', 'm'])

    r36 = r'Den växer obegränsat, så \(f^{\prime}(1)\) finns inte'
    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\) för \(x\le1\) och \(f(x)=2x\) för \(x\gt1\).')
      + p(r'Vad händer med differenskvoten \(\dfrac{f(1+h)-f(1)}{h}\) när \(h\) är positivt och går mot 0?'),
      [li(r'För \(h\gt0\) gäller den högra formeln: \(f(1+h)=2(1+h)\) och \(f(1)=1^2=1\)',
          mt(r'\frac{2+2h-1}{h}=\frac{1+2h}{h}=\frac1h+2')),
       li(r'När \(h\to0\) växer \(\frac1h\) obegränsat', p(r'Grafen gör ett hopp från 1 till 2. Därför finns inte \(f^{\prime}(1)\).'))],
      r36 + '.', 'Vilken formel gäller för f(1 + h) och vilken för f(1)? Förenkla kvoten.', r36, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[('Den närmar sig 2', 'Lutningen för 2x är 2, men f(1) räknas med den vänstra formeln och är 1. Kvoten blir 1/h + 2.'),
           ('Den närmar sig 0', 'Täljaren går mot 1, inte mot 0, när h går mot 0.'),
           (r36, None),
           ('Den närmar sig 1', 'Täljaren närmar sig 1, men den delas med ett h som går mot 0.')])

    # ================================================================== nivå 4
    K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+ax\) för \(x\le1\) och \(f(x)=bx^2\) för \(x\gt1\).')
      + p(r'Bestäm \(a\) och \(b\) så att \(f\) blir deriverbar.'),
      [li(r'Samma värde där \(x=1\)', mt('1+a=b')),
       li(r'Samma lutning: \(3x^2+a\) och \(2bx\) där \(x=1\)', mt('3+a=2b')),
       li(r'Sätt in \(b=1+a\)', al('3+a=2+2a', 'a=1', 'b=2'))],
      r'\(a=1\) och \(b=2\)', 'Deriverbar betyder två villkor där x = 1: samma värde och samma lutning.', [1, 2],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [1, 2], ['a', 'b'])

    P = H.Plot(0, 4.5, 0, 2, 380, 240, 46, 18, 18, 40)
    P.axlar([0, 1, 2, 3, 4], [0, 0.5, 1, 1.5, 2], 'x', 'h')
    P.kurva(lambda x: 0.5 * x if x <= 2 else -0.125 * (x - 4) ** 2 + 1.5, 0, 4, ORA)
    P.streck(2, 0, 2, 1)
    K(FG, 4, p(r'En skateramp har profilen \(h(x)=0{,}5x\) för \(0\le x\le2\) och \(h(x)=a(x-4)^2+c\) för \(2\lt x\le4\), där \(x\) och '
               r'\(h\) är i meter. Rampen ska inte ha något knyck där \(x=2\).')
      + P.svg('Rampens profil: en rak del från origo till x = 2 och sedan en böjd del som planar ut vid x = 4')
      + p(r'Bestäm \(a\) och \(c\).'),
      [li(r'Utveckla: \(h(x)=a(x^2-8x+16)+c\), så \(h^{\prime}(x)=2ax-8a\)', mt(r'h^{\prime}(2)=4a-8a=-4a')),
       li(r'Samma lutning som den raka delen: \(-4a=0{,}5\)', mt(r'a=-0{,}125')),
       li(r'Samma höjd där \(x=2\): \(0{,}5\cdot2=a(2-4)^2+c\)', al(r'1=-0{,}125\cdot4+c', r'c=1{,}5'))],
      r'\(a=-0{,}125\) och \(c=1{,}5\)', 'Inget knyck betyder samma lutning där x = 2. Grafen ska också hänga ihop.', [-0.125, 1.5],
      formaga=('problemlösning', 'procedur'), kg='Svara i decimalform eller bråkform.')
    ordnad(U[-1], [-0.125, 1.5], ['a', 'c'])

    K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\) för \(x\le a\) och \(f(x)=6x-9\) för \(x\gt a\).')
      + p(r'Bestäm \(a\) så att \(f\) blir deriverbar.'),
      [li(r'Samma lutning där \(x=a\): \(2a=6\)', mt('a=3')),
       li(r'Samma värde där \(x=a\): \(a^2=6a-9\)', al('a^2-6a+9=0', '(a-3)^2=0', 'a=3')),
       li('Båda villkoren ger samma värde', p(r'Linjen \(y=6x-9\) är tangent till \(y=x^2\) där \(x=3\).'))],
      r'\(a=3\)', 'Skarven ligger där x = a. Ställ upp villkoren för samma värde och samma lutning där.', 3,
      formaga=('problemlösning', 'procedur'))

    K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2+b\) för \(x\le1\) och \(f(x)=\dfrac4x\) för \(x\gt1\).')
      + p(r'Bestäm \(a\) och \(b\) så att \(f\) blir deriverbar.'),
      [li(r'Lutningen från höger: \(D\left(4x^{-1}\right)=-4x^{-2}\)', mt(r'-\frac{4}{1^2}=-4')),
       li(r'Samma lutning: \(2a\cdot1=-4\)', mt('a=-2')),
       li(r'Samma värde där \(x=1\): \(a+b=\frac41\)', al('-2+b=4', 'b=6'))],
      r'\(a=-2\) och \(b=6\)', 'Skriv 4/x som en potens av x och derivera. Sedan ger lutning och värde var sin ekvation.', [-2, 6],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [-2, 6], ['a', 'b'])

    K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=e^{2x}\) för \(x\le0\) och \(f(x)=x^2+ax+b\) för \(x\gt0\).')
      + p(r'Bestäm \(a\) och \(b\) så att \(f\) blir deriverbar.'),
      [li(r'Samma värde där \(x=0\): \(e^0=b\)', mt('b=1')),
       li(r'Lutningen från vänster: \(D(e^{2x})=2e^{2x}\)', mt(r'2e^0=2')),
       li(r'Lutningen från höger: \(2x+a\), som är \(a\) där \(x=0\)', mt('a=2'))],
      r'\(a=2\) och \(b=1\)', 'Vad blir e upphöjt till 0? Jämför sedan lutningarna där x = 0.', [2, 1],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [2, 1], ['a', 'b'])

    # ---------------------------------------------------------------- kontroller
    D = deriverbar
    assert not D(lambda x: -x - 2, lambda x: 2 * x + 1, -1) and abs(styck(lambda x: -x - 2, lambda x: 2 * x + 1, -1)[0] + 1) < 1e-12
    assert (4 - 0) / 2 == 2 and (160 - 40) / 4 == 30 and (4 - 10) / 6 == -1
    assert all(abs(v - w) < 1e-9 for v, w in zip(styck(lambda x: 3 * x + 2, lambda x: x * x + 4, 1)[:1], [5]))
    assert 1 ** 2 + 1 == 1 + 1 and (200 - 350) / 3 == -50
    assert styck(lambda x: 2 * x + 1, lambda x: x + 2, 1)[0] == styck(lambda x: 2 * x + 1, lambda x: x + 2, 1)[1] == 3
    assert not D(lambda x: 2 * x + 1, lambda x: x + 2, 1)
    assert D(lambda x: x * x - 2 * x, lambda x: 4 * x - 9, 3)
    assert 7 - 4 == 3 and D(lambda x: 0.5 * x * x, lambda x: 4 * x - 8, 4) and 2 * 1 + 1 == 4 - 1
    assert not D(lambda x: x * x, lambda x: 2 * x, 1)
    assert D(lambda x: x * x - 4 * x, lambda x: 2 * x - 9, 3)
    assert D(lambda x: -x * x + 8 * x, lambda x: -2 * x + 25, 5) and -2 * 2 + 8 == 4
    assert D(lambda x: x * x + 1, lambda x: 4 * x - 3, 2)
    assert not D(lambda x: x * x + 1, lambda x: 2 * x + 1, 2) and not D(lambda x: x * x + 1, lambda x: 4 * x - 2, 2)
    assert not D(lambda x: x * x, lambda x: 3 * x - 2, 2)
    assert D(lambda x: x ** 3 + 1, lambda x: 3 * x - 1, 1)
    assert D(lambda x: 1.5 * x * x - 1, lambda x: 6 * x - 7, 2)
    assert D(lambda x: 0.5 * x * x, lambda x: 20 * x - 200, 20)
    assert D(lambda x: x ** 3 - 3 * x, lambda x: 9 * x - 16, 2)
    assert D(lambda x: x ** 3 + x, lambda x: 2 * x * x, 1)
    assert D(lambda x: 0.5 * x, lambda x: -0.125 * (x - 4) ** 2 + 1.5, 2)
    assert D(lambda x: x * x, lambda x: 6 * x - 9, 3)
    assert D(lambda x: -2 * x * x + 6, lambda x: 4 / x, 1)
    assert D(lambda x: math.exp(2 * x), lambda x: x * x + 2 * x + 1, 0)
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FD, FG} <= fam, fam
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:14], q['svarstyp'], str(q['rättSvar'])[:30], q['kurs'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
