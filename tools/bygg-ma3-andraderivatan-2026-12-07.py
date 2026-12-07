"""Påfyllnad Ma3 andraderivatan (7 december 2026).

Området hade 55 uppgifter men bara 7 på nivå 1 och 19 på nivå 2. Här läggs 28 handskrivna kort till (nivå 1: 12,
nivå 2: 11, nivå 3: 5) med egna sammanhang och representationer: beräkna f'' för polynom och potensfunktioner,
acceleration som andraderivata, grafen till f och f', tabell, extrempunkternas karaktär och flerval.

  Andraderivatan och funktionens graf 17    Andraderivatans tecken och grafens form 11

Ordval som i banken: ”grafen böjer uppåt/nedåt”, inte konvex/konkav eller inflexionspunkt. Alla svar räknas om här.
Logg: agent/MA3_ANDRADERIVATAN_2026-12-07.md.

  python tools/bygg-ma3-andraderivatan-2026-12-07.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA  # noqa: E402

TILLAGD = 'ma3 andraderivatan 2026-12-07'
OMR = 'andraderivatan'
K3 = ['1b', '1c']
FG, FT = 'Andraderivatan och funktionens graf', 'Andraderivatans tecken och grafens form'
D = r'^{\prime}'
DD = r'^{\prime\prime}'
POT = r'\(\frac{d}{dx}x^n=nx^{n-1}\)'


def tabell(huvud, rader):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return f'<table class="data" style="width:100%;max-width:360px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 3, K3, fam, tn, t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        U.append(q)
        return q

    # ============================================================ nivå 1
    # A1: x^4
    K(FG, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^4\). Bestäm \(f' + DD + r'(1)\).'),
      [li(r'Derivera två gånger med ' + POT, al(r'f' + D + r'(x)=4x^3', r'f' + DD + r'(x)=12x^2')),
       li(r'Sätt in \(x=1\)', mt(r'f' + DD + r'(1)=12\cdot1^2=12'))],
      r'\(f' + DD + r'(1)=12\)', 'Derivera först en gång och sedan en gång till. Sätt in x = 1 sist.', 12)

    # A2: konstant andraderivata
    K(FG, 1, p(r'Funktionen \(f(x)=5x^2-3x+2\) är given. Bestäm \(f' + DD + r'(7)\).'),
      [li(r'Första derivatan med ' + POT, mt(r'f' + D + r'(x)=10x-3')),
       li(r'Andraderivatan: derivatan av \(10x-3\)', mt(r'f' + DD + r'(x)=10')),
       li(r'\(f' + DD + r'(x)\) är 10 för alla \(x\)', mt(r'f' + DD + r'(7)=10'))],
      r'\(f' + DD + r'(7)=10\)', 'Derivera två gånger. Beror andraderivatan på x?', 10)

    # A3: negativt värde
    K(FG, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-6x\).') + p(r'Bestäm \(f' + DD + r'(-1)\).'),
      [li(r'Derivera två gånger med ' + POT, al(r'f' + D + r'(x)=3x^2-6', r'f' + DD + r'(x)=6x')),
       li(r'Sätt in \(x=-1\)', mt(r'f' + DD + r'(-1)=6\cdot(-1)=-6'))],
      r'\(f' + DD + r'(-1)=-6\)', 'Konstanten −6 i f′(x) försvinner när du deriverar igen.', -6)

    # A4: f' given
    K(FG, 1, p(r'För en funktion gäller att \(f' + D + r'(x)=x^3-x\). Bestäm \(f' + DD + r'(2)\).'),
      [li(r'Andraderivatan är derivatan av \(f' + D + r'(x)\)', mt(r'f' + DD + r'(x)=3x^2-1')),
       li(r'Sätt in \(x=2\)', mt(r'f' + DD + r'(2)=3\cdot4-1=11'))],
      r'\(f' + DD + r'(2)=11\)', 'Här är f′(x) redan given. Derivera den en gång.', 11)

    # A5: acceleration
    K(FG, 1, p(r'En bil startar och kör sträckan \(s(t)=2t^3+t\) meter på \(t\) sekunder. Accelerationen är \(a(t)=s' + DD + r'(t)\).')
      + p(r'Bestäm accelerationen när \(t=0{,}5\).'),
      [li(r'Hastigheten är \(v(t)=s' + D + r'(t)\)', mt(r'v(t)=6t^2+1')),
       li(r'Accelerationen är \(a(t)=v' + D + r'(t)=s' + DD + r'(t)\)', al(r'a(t)=12t', r'a(0{,}5)=12\cdot0{,}5=6'))],
      r'\(6\) m/s²', 'Derivera sträckan två gånger. Den första derivatan är hastigheten.', 6, enhet='m/s²',
      formaga=('procedur', 'modellering'))

    # A6: tecken ur en graf som böjer nedåt
    P6 = Plot(0, 5, 0, 5, W=360, H=260).axlar(xt=range(0, 5), yt=range(0, 6), xlabel='x', ylabel='y')
    P6.kurva(lambda x: -0.5 * (x - 2) ** 2 + 4, 0, 4.6).punkt(3.5, -0.5 * 1.5 ** 2 + 4, 'P', dx=8, dy=-8)
    svg6 = P6.svg('En parabel som öppnar sig nedåt med toppen i (2, 4) och punkten P till höger om toppen')
    ratt6 = r'\(f' + DD + r'(x)<0\)'
    K(FT, 1, p(r'Figuren visar grafen till en andragradsfunktion \(f\). Punkten \(P\) ligger på grafen.') + svg6
      + p(r'Vilket tecken har \(f' + DD + r'(x)\) i \(P\)?'),
      [li(r'Lutningen \(f' + D + r'(x)\) minskar hela tiden', p('Grafen lutar uppåt till vänster om toppen och allt brantare nedåt till höger.')),
       li(r'När \(f' + D + r'(x)\) minskar är \(f' + DD + r'(x)<0\)', p('Grafen böjer nedåt överallt, också i P.'))],
      ratt6, 'Följ lutningen från vänster till höger. Ökar eller minskar den?', ratt6, formaga=('begrepp',),
      alt=[(ratt6, None),
           (r'\(f' + DD + r'(x)>0\)', 'Grafen böjer nedåt, så lutningen minskar. Då är andraderivatan negativ.'),
           (r'\(f' + DD + r'(x)=0\)', 'Andraderivatan är 0 bara om grafen är en rät linje. Parabeln böjer nedåt.'),
           ('Det beror på om P ligger till höger eller vänster om toppen.', 'Parabeln böjer nedåt överallt, så tecknet är detsamma på båda sidor.')])

    # A7: grafen till f' är en rät linje
    P7 = Plot(0, 4.4, -3, 4, W=360, H=260).axlar(xt=range(0, 5), yt=range(-3, 5), xlabel='x', ylabel='y')
    P7.kurva(lambda x: 3 - 1.5 * x, 0, 4.4).text(3.0, 1.6, "y = f′(x)", BLA, 14)
    P7.punkt(0, 3, '', color=ORA).punkt(2, 0, '', color=ORA)
    svg7 = P7.svg('Grafen till derivatan är en rät linje genom (0, 3) och (2, 0)')
    K(FG, 1, p(r'Figuren visar grafen till derivatan \(f' + D + r'\).') + svg7 + p(r'Bestäm \(f' + DD + r'(3)\).'),
      [li(r'\(f' + DD + r'(x)\) är lutningen hos grafen till \(f' + D + r'\): \(k=\frac{\Delta y}{\Delta x}\)',
          mt(r'k=\frac{0-3}{2-0}=-1{,}5')),
       li('Linjen har samma lutning överallt', mt(r'f' + DD + r'(3)=-1{,}5'))],
      r'\(f' + DD + r'(3)=-1{,}5\)', 'Andraderivatan är derivatan av f′. Vilken lutning har linjen?', -1.5)

    # A8: f''(x) = 0
    K(FT, 1, p(r'För en funktion gäller att \(f' + DD + r'(x)=6x-12\).') + p(r'För vilket \(x\) är \(f' + DD + r'(x)=0\)?'),
      [li(r'Lös \(6x-12=0\)', al('6x=12', 'x=2')),
       li('Tolka', p(r'Till vänster om \(x=2\) är \(f' + DD + r'(x)<0\) och grafen böjer nedåt. Till höger böjer den uppåt.'))],
      r'\(x=2\)', 'Sätt uttrycket lika med 0 och lös ekvationen.', 2)

    # A9: tabell för f'
    t9 = tabell([r'\(x\)', '0', '1', '2', '3'], [[r'\(f' + D + r'(x)\)', '1', '3', '5', '7']])
    K(FT, 1, p(r'Derivatan \(f' + D + r'\) är en linjär funktion. Tabellen visar några av dess värden.') + t9
      + p(r'Bestäm \(f' + DD + r'(x)\).'),
      [li(r'\(f' + DD + r'(x)\) är lutningen hos \(f' + D + r'\): \(k=\frac{\Delta y}{\Delta x}\)', mt(r'k=\frac{3-1}{1-0}=2')),
       li(r'Linjär \(f' + D + r'\) har samma lutning överallt', mt(r'f' + DD + r'(x)=2'))],
      r'\(f' + DD + r'(x)=2\)', 'Hur mycket ökar f′(x) när x ökar med 1?', 2)

    # A10: flerval, f'' > 0 överallt
    ratt10 = 'Lutningen ökar hela tiden, och grafen böjer uppåt.'
    K(FT, 1, p(r'För en funktion gäller att \(f' + DD + r'(x)>0\) för alla \(x\). Vad betyder det för grafen?'),
      [li(r'\(f' + DD + r'(x)\) är derivatan av \(f' + D + r'(x)\)', p(r'\(f' + DD + r'(x)>0\) betyder att lutningen \(f' + D + r'(x)\) ökar.')),
       li('En lutning som ökar hela tiden', p(r'Grafen böjer uppåt, som \(y=x^2\).'))],
      ratt10, 'Andraderivatan är derivatan av lutningen. Vad händer med lutningen om dess derivata är positiv?', ratt10,
      formaga=('begrepp',),
      alt=[(ratt10, None),
           ('Funktionen är växande överallt.', r'Det är lutningen som ökar. \(y=x^2\) har \(f' + DD + r'(x)=2\) men är avtagande när \(x<0\).'),
           ('Funktionsvärdena är positiva.', r'Andraderivatan säger något om lutningen, inte om \(f(x)\) är positivt.'),
           ('Grafen är en rät linje.', r'En rät linje har \(f' + DD + r'(x)=0\).')])

    # A11: linjär funktion
    K(FG, 1, p(r'För funktionen \(f\) gäller att \(f(x)=7x-3\). Bestäm \(f' + DD + r'(5)\).'),
      [li(r'Derivatan av \(7x-3\)', mt(r'f' + D + r'(x)=7')),
       li('Derivatan av en konstant är 0', mt(r'f' + DD + r'(x)=0')),
       li('Tolka', p('En rät linje har samma lutning överallt, så lutningen ändras inte.'))],
      r'\(f' + DD + r'(5)=0\)', 'Vad blir derivatan av en konstant?', 0)

    # A12: uttryck
    q12 = K(FG, 1, p(r'Bestäm \(f' + DD + r'(x)\) om \(f(x)=x^3+4x^2\).'),
            [li(r'Första derivatan med ' + POT, mt(r'f' + D + r'(x)=3x^2+8x')),
             li('Derivera en gång till', mt(r'f' + DD + r'(x)=6x+8'))],
            r'\(f' + DD + r'(x)=6x+8\)', 'Derivera en term i taget, två gånger.', None)
    q12.update(svarstyp='uttryck', rättSvar='6x+8', tolerans=None, svarFormat='uttryck')

    # ============================================================ nivå 2
    # B1: maximivärde
    f1 = lambda x: x ** 3 - 12 * x + 1
    assert f1(-2) == 17
    K(FG, 2, p(r'Funktionen \(f(x)=x^3-12x+1\) har två extrempunkter.') + p('Bestäm funktionens lokala maximivärde.'),
      [li(r'Extrempunkter där \(f' + D + r'(x)=0\)', al(r'3x^2-12=0', r'x^2=4', r'x=\pm2')),
       li(r'Andraderivatan \(f' + DD + r'(x)=6x\) avgör karaktären', al(r'f' + DD + r'(-2)=-12<0\quad\text{maximipunkt}',
                                                                        r'f' + DD + r'(2)=12>0\quad\text{minimipunkt}')),
       li(r'Maximivärdet är \(f(-2)\)', mt(r'f(-2)=-8+24+1=17'))],
      r'Maximivärdet är \(17\).', 'Hitta först extrempunkterna. Andraderivatans tecken visar vilken som är maximipunkt.', 17)

    # B2: (0, 0) för -x^4 + 2x^2
    ratt22 = 'Minimipunkt'
    K(FG, 2, p(r'För funktionen \(f\) gäller att \(f(x)=-x^4+2x^2\). Grafen har en extrempunkt i origo.')
      + p(r'Avgör med andraderivatan vilken sorts punkt \((0,\ 0)\) är.'),
      [li(r'Derivera två gånger med ' + POT, al(r'f' + D + r'(x)=-4x^3+4x', r'f' + DD + r'(x)=-12x^2+4')),
       li(r'\(f' + D + r'(0)=0\) och \(f' + DD + r'(0)=4>0\)', p('Grafen böjer uppåt i origo, så punkten är en minimipunkt.'))],
      ratt22, 'Räkna ut f″(0). Vad betyder ett positivt värde?', ratt22, formaga=('procedur', 'begrepp'),
      alt=[(ratt22, None),
           ('Maximipunkt', r'\(f' + DD + r'(0)=4>0\), och då böjer grafen uppåt. Maximipunkterna ligger där \(x=\pm1\).'),
           ('Terrasspunkt', r'\(f' + DD + r'(0)\) är inte 0 utan 4, så grafen har en minimipunkt där.'),
           ('Det går inte att avgöra', r'Eftersom \(f' + DD + r'(0)\ne0\) avgör tecknet saken.')])

    # B3: byter böjning
    K(FT, 2, p(r'För funktionen \(f\) gäller att \(f(x)=2x^3+6x^2\).')
      + p(r'För vilket \(x\) byter grafen från att böja nedåt till att böja uppåt?'),
      [li(r'Derivera två gånger med ' + POT, al(r'f' + D + r'(x)=6x^2+12x', r'f' + DD + r'(x)=12x+12')),
       li(r'Grafen byter böjning där \(f' + DD + r'(x)\) byter tecken', al('12x+12=0', 'x=-1')),
       li('Kontroll av tecknen', p(r'\(f' + DD + r'(-2)=-12<0\) och \(f' + DD + r'(0)=12>0\).'))],
      r'\(x=-1\)', 'Grafen böjer nedåt där f″(x) < 0 och uppåt där f″(x) > 0.', -1)

    # B4: grafen till f' är en parabel
    P4 = Plot(0, 4.6, -2, 3, W=360, H=260).axlar(xt=range(0, 5), yt=range(-2, 4), xlabel='x', ylabel='y')
    P4.kurva(lambda x: -0.5 * (x - 2) ** 2 + 2, 0, 4.6).text(3.4, 2.4, "y = f′(x)", BLA, 14)
    svg4 = P4.svg('Grafen till derivatan är en parabel som öppnar sig nedåt med toppen i (2, 2)')
    ratt4 = r'\(x>2\)'
    K(FT, 2, p(r'Figuren visar grafen till derivatan \(f' + D + r'\).') + svg4 + p(r'För vilka \(x\) är \(f' + DD + r'(x)<0\)?'),
      [li(r'\(f' + DD + r'(x)\) är lutningen hos grafen till \(f' + D + r'\)', p('Grafen till f′ stiger fram till toppen och sjunker sedan.')),
       li(r'Grafen till \(f' + D + r'\) sjunker när \(x>2\)', p(r'Där är \(f' + DD + r'(x)<0\).'))],
      ratt4, 'Andraderivatan är lutningen hos f′. Var lutar grafen i figuren nedåt?', ratt4, formaga=('begrepp',),
      alt=[(ratt4, None),
           (r'\(x<2\)', r'Där stiger grafen till \(f' + D + r'\), så \(f' + DD + r'(x)>0\).'),
           (r'\(0<x<4\)', r'Där är \(f' + D + r'(x)>0\). Frågan gäller lutningen hos grafen, inte dess värden.'),
           (r'\(x>4\)', r'Där är \(f' + D + r'(x)<0\). Andraderivatan är lutningen hos grafen till \(f' + D + r'\).')])

    # B5: bestäm a
    K(FG, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax^3\) och \(f' + DD + r'(1)=12\).') + p(r'Bestäm \(a\).'),
      [li(r'Derivera två gånger med ' + POT, al(r'f' + D + r'(x)=3ax^2', r'f' + DD + r'(x)=6ax')),
       li(r'Sätt \(f' + DD + r'(1)=12\)', al('6a=12', 'a=2'))],
      r'\(a=2\)', 'Derivera två gånger och behandla a som en konstant.', 2)

    # B6: rotfunktion
    assert abs(-(4 ** -1.5) + 0.125) < 1e-12
    K(FG, 2, p(r'För funktionen \(f\) gäller att \(f(x)=4\sqrt{x}\). Bestäm \(f' + DD + r'(4)\).'),
      [li(r'Skriv som potens: \(4\sqrt{x}=4x^{1/2}\), och derivera med ' + POT,
          al(r'f' + D + r'(x)=2x^{-1/2}', r'f' + DD + r'(x)=-x^{-3/2}')),
       li(r'Sätt in \(x=4\): \(4^{3/2}=8\)', mt(r'f' + DD + r'(4)=-\frac{1}{8}=-0{,}125'))],
      r'\(f' + DD + r'(4)=-0{,}125\)', 'Skriv roten som en potens med exponenten 1/2 innan du deriverar.', -0.125)

    # B7: 1/x
    K(FG, 2, p(r'Bestäm \(f' + DD + r'(2)\) om \(f(x)=\dfrac{1}{x}\).'),
      [li(r'Skriv som potens: \(\frac1x=x^{-1}\), och derivera med ' + POT, al(r'f' + D + r'(x)=-x^{-2}', r'f' + DD + r'(x)=2x^{-3}=\frac{2}{x^3}')),
       li(r'Sätt in \(x=2\)', mt(r'f' + DD + r'(2)=\frac{2}{8}=0{,}25'))],
      r'\(f' + DD + r'(2)=0{,}25\)', 'Skriv 1/x som x upphöjt till −1.', 0.25)

    # B8: raket
    K(FG, 2, p(r'En raket stiger så att höjden är \(h(t)=0{,}2t^3+2t^2\) meter efter \(t\) sekunder.')
      + p(r'Bestäm raketens acceleration \(h' + DD + r'(t)\) efter 5 s.'),
      [li(r'Hastigheten \(h' + D + r'(t)\) med ' + POT, mt(r'h' + D + r'(t)=0{,}6t^2+4t')),
       li(r'Accelerationen \(h' + DD + r'(t)\)', al(r'h' + DD + r'(t)=1{,}2t+4', r'h' + DD + r'(5)=6+4=10'))],
      r'\(10\) m/s²', 'Derivera höjden två gånger och sätt in t = 5.', 10, enhet='m/s²', formaga=('procedur', 'modellering'))

    # B9: graf till x^3 - 3x
    f9 = lambda x: x ** 3 - 3 * x
    P9 = Plot(-2.4, 2.4, -3, 3, W=360, H=280).axlar(xt=range(-2, 3), yt=range(-3, 4), xlabel='x', ylabel='y')
    P9.kurva(f9, -2.4, 2.4).punkt(-1, 2, 'A', dx=-6, dy=-12).punkt(1, -2, 'B', dx=-4, dy=22)
    svg9 = P9.svg('Grafen till f(x) = x³ − 3x med maximipunkten A i (−1, 2) och minimipunkten B i (1, −2)')
    K(FG, 2, p(r'Figuren visar grafen till \(f(x)=x^3-3x\) med extrempunkterna \(A\) och \(B\).') + svg9
      + p(r'Bestäm \(f' + DD + r'(x)\) i maximipunkten.'),
      [li(r'Maximipunkten \(A\) har \(x=-1\)', p(r'Kontroll: \(f' + D + r'(x)=3x^2-3=0\) ger \(x=\pm1\).')),
       li(r'\(f' + DD + r'(x)=6x\)', mt(r'f' + DD + r'(-1)=-6')),
       li('Tolka', p(r'\(f' + DD + r'(-1)<0\) stämmer med att grafen böjer nedåt i en maximipunkt.'))],
      r'\(f' + DD + r'(-1)=-6\)', 'Vilken av punkterna är maximipunkten? Läs av dess x-koordinat.', -6, formaga=('procedur', 'begrepp'))

    # B10: välj maximipunkten
    K(FT, 2, p(r'För en funktion gäller att \(f' + D + r'(1)=0\), \(f' + D + r'(5)=0\) och \(f' + DD + r'(x)=2x-6\).')
      + p(r'För vilket av \(x\)-värdena har grafen en maximipunkt?'),
      [li(r'Tecknet på \(f' + DD + r'\) i de två punkterna', al(r'f' + DD + r'(1)=2-6=-4<0', r'f' + DD + r'(5)=10-6=4>0')),
       li(r'\(f' + DD + r'<0\) ger maximipunkt', p(r'Grafen har en maximipunkt där \(x=1\) och en minimipunkt där \(x=5\).'))],
      r'\(x=1\)', 'Sätt in båda x-värdena i f″(x). Vilket tecken hör till en maximipunkt?', 1)

    # B11: andragradsfunktion med f'' = -4
    ratt11 = 'Grafen har en maximipunkt.'
    K(FT, 2, p(r'För andragradsfunktionen \(f\) gäller att \(f' + DD + r'(x)=-4\) för alla \(x\). Vilket påstående stämmer?'),
      [li(r'\(f' + DD + r'(x)<0\) överallt', p('Grafen böjer nedåt överallt, så parabeln öppnar sig nedåt.')),
       li('En parabel som öppnar sig nedåt', p(r'Den har en högsta punkt, \(f(x)=ax^2+bx+c\) med \(a=-2\).'))],
      ratt11, 'Vad säger tecknet på f″ om hur grafen böjer? Hur ser en sådan parabel ut?', ratt11, formaga=('begrepp', 'resonemang'),
      alt=[(ratt11, None),
           ('Grafen har en minimipunkt.', 'Negativ andraderivata betyder att grafen böjer nedåt. Då har parabeln en topp.'),
           ('Grafen saknar extrempunkt.', 'Varje andragradsfunktion har en extrempunkt.'),
           ('Funktionen är avtagande överallt.', 'Det är lutningen som minskar. Till vänster om toppen är funktionen växande.')])

    # ============================================================ nivå 3
    # C1: försäljning ökar snabbast
    S = lambda t: -t ** 3 + 12 * t ** 2 + 10 * t
    K(FT, 3, p(r'Försäljningen av en ny app är \(S(t)=-t^3+12t^2+10t\) tusen kronor efter \(t\) månader, där \(0\le t\le8\).')
      + p('Efter hur många månader ökar försäljningen snabbast?'),
      [li(r'Ökningstakten är \(S' + D + r'(t)\)', mt(r'S' + D + r'(t)=-3t^2+24t+10')),
       li(r'\(S' + D + r'(t)\) är störst där \(S' + DD + r'(t)=0\)', al(r'S' + DD + r'(t)=-6t+24=0', 't=4')),
       li(r'\(S' + DD + r'\) byter tecken från + till − där \(t=4\)', p(r'Då är \(S' + D + r'\) som störst. Kontroll: \(S' + D + r'(4)=58\), \(S' + D + r'(3)=55\), \(S' + D + r'(5)=55\).'))],
      'Efter 4 månader.', 'Ökningstakten är S′(t). När är den som störst?', 4, formaga=('modellering', 'problemlösning'))
    assert -3 * 16 + 96 + 10 == 58 and -27 + 72 + 10 == 55 and -75 + 120 + 10 == 55

    # C2: bestäm a ur byte av böjning
    K(FT, 3, p(r'Grafen till \(f(x)=x^3+ax^2\) byter från att böja nedåt till att böja uppåt där \(x=2\).') + p(r'Bestäm \(a\).'),
      [li(r'Derivera två gånger med ' + POT, al(r'f' + D + r'(x)=3x^2+2ax', r'f' + DD + r'(x)=6x+2a')),
       li(r'\(f' + DD + r'(2)=0\)', al('12+2a=0', 'a=-6')),
       li('Kontroll', p(r'\(f' + DD + r'(x)=6x-12\) är negativ när \(x<2\) och positiv när \(x>2\).'))],
      r'\(a=-6\)', 'Där grafen byter böjning är f″(x) = 0.', -6, formaga=('problemlösning', 'procedur'))

    # C3: terrasspunkt
    ratt3 = 'Terrasspunkt'
    K(FT, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^4-4x^3\). Både \(f' + D + r'(0)=0\) och \(f' + DD + r'(0)=0\).')
      + p(r'Vilken sorts punkt är \((0,\ 0)\)?'),
      [li(r'\(f' + DD + r'(0)=0\) avgör inget', p('Undersök i stället tecknet på derivatan runt x = 0.')),
       li(r'Faktorisera \(f' + D + r'(x)=4x^3-12x^2=4x^2(x-3)\)', al(r'f' + D + r'(-1)=4\cdot1\cdot(-4)=-16<0', r'f' + D + r'(1)=4\cdot1\cdot(-2)=-8<0')),
       li('Derivatan byter inte tecken', p('Funktionen är avtagande på båda sidor, så (0, 0) är en terrasspunkt.'))],
      ratt3, 'När f″ = 0 måste du titta på tecknet hos f′ på båda sidor.', ratt3, formaga=('resonemang', 'begrepp'),
      alt=[(ratt3, None),
           ('Maximipunkt', r'Derivatan är negativ på båda sidor, så funktionen avtar hela tiden runt \(x=0\).'),
           ('Minimipunkt', r'Minimipunkten ligger där \(x=3\). Runt \(x=0\) är derivatan negativ på båda sidor.'),
           ('Det går inte att avgöra', r'Andraderivatan räcker inte, men tecknet på \(f' + D + r'\) avgör saken.')])

    # C4: bestäm k ur minimivärdet
    K(FG, 3, p(r'Funktionen \(f(x)=x^3-3x^2+k\) har det lokala minimivärdet 1.') + p(r'Bestäm \(k\).'),
      [li(r'Extrempunkter där \(f' + D + r'(x)=0\)', al(r'3x^2-6x=3x(x-2)=0', r'x=0\quad\text{eller}\quad x=2')),
       li(r'\(f' + DD + r'(x)=6x-6\) visar vilken som är minimipunkt', al(r'f' + DD + r'(0)=-6<0\quad\text{max}', r'f' + DD + r'(2)=6>0\quad\text{min}')),
       li(r'Minimivärdet \(f(2)=1\)', al(r'8-12+k=1', 'k=5'))],
      r'\(k=5\)', 'Hitta minimipunkten med andraderivatan. Sätt sedan funktionsvärdet där lika med 1.', 5,
      formaga=('problemlösning', 'procedur'))

    # C5: bestäm a så att minimipunkt i x = 2
    K(FG, 3, p(r'Bestäm \(a\) så att funktionen \(f(x)=x^3-ax\) har en minimipunkt där \(x=2\).'),
      [li(r'Villkor för extrempunkt: \(f' + D + r'(2)=0\)', al(r'f' + D + r'(x)=3x^2-a', r'12-a=0', 'a=12')),
       li(r'Kontroll med \(f' + DD + r'(x)=6x\)', p(r'\(f' + DD + r'(2)=12>0\), så det är en minimipunkt.'))],
      r'\(a=12\)', 'En extrempunkt har f′(x) = 0. Kontrollera sedan med andraderivatan att det är en minimipunkt.', 12,
      formaga=('problemlösning', 'procedur'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['familj'][:14], q['svarstyp'], str(q['rättSvar'])[:30], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
