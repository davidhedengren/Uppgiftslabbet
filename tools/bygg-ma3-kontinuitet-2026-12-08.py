"""Påfyllnad Ma3c/Ma3b kontinuitet (8 december 2026), omgång 23 i den löpande Ma3c-påfyllnaden.

Området hade 56 kort men bara 8 på nivå 1, och nivå 2 dominerades av samma uppgift (”Bestäm k så att
kx + 2 och 11 möts”, 1.482, 1.503, 1.517, 1.522, 3.75, 3.795). Här läggs 32 handskrivna kort till (nivå 1: 12,
nivå 2: 11, nivå 3: 5, nivå 4: 4) med grafer med hål, hopp och fyllda punkter, tre grafer att jämföra, en tabell,
porto, elpris och paketpriser, en bil som inte kan hoppa, gränsvärden från vänster och höger, att en kontinuerlig
funktion antar alla värden däremellan (”f(x) = 0 har minst en lösning”), parametrar i två skarvar, vilka x som kan fyllas i,
vilka a som gör ett hål hävbart och en styckvis funktion som alltid är kontinuerlig.

  Kontinuitet och hål i grafer 16    Bestämma parametrar för kontinuitet 16

Kurs 1b och 1c. Inga kort kräver räknare. Alla svar räknas om här.
Logg: agent/MA3_KONTINUITET_2026-12-08.md.

  python tools/bygg-ma3-kontinuitet-2026-12-08.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, tt, ORA, BLA, GRA, INK  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 kontinuitet 2026-12-08'
OMR = 'kontinuitet'
KURS = ['1b', '1c']
FK, FP = 'Kontinuitet och hål i grafer', 'Bestämma parametrar för kontinuitet'
KONT = r'Kontinuitet vid \(x=a\): \(\lim_{x\to a}f(x)=f(a)\)'
SKARV = r'I skarven ska delarna ge samma värde: \(\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)\)'
KONJ = r'Konjugatregeln: \(x^2-a^2=(x+a)(x-a)\)'


def fig(s):
    return f'<span class="fig">{s}</span>'


def tabell(huvud, rader):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return f'<table class="data" style="width:100%;max-width:420px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def ring(P, x, y):
    P.ut.append(H.cirkel(P.X(x), P.Y(y), 5.5, '#fff', BLA, 2.2))


def prick(P, x, y):
    P.ut.append(H.cirkel(P.X(x), P.Y(y), 5.5, BLA, BLA, 1))


def plot(x0, x1, y0, y1, delar, oppna=(), fyllda=(), xt=None, yt=None, xn=None, yn=None, xl='x', yl='y', W=360, H_=300,
         rut=True, marg=None):
    """delar = [(f, a, b)]; öppna ringar visar hål, fyllda punkter visar funktionsvärden."""
    xt = list(range(int(x0), int(x1) + 1)) if xt is None else list(xt)
    yt = list(range(int(y0), int(y1) + 1)) if yt is None else list(yt)
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_, **(marg or {})).axlar(xt=xt, yt=yt, xlabel=xl, ylabel=yl, siffror=False, rut=rut)
    for f, a, b in delar:
        P.kurva(f, a, b, color=BLA)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in (xt if xn is None else xn):
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in (yt if yn is None else yn):
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for x, y in oppna:
        ring(P, x, y)
    for x, y in fyllda:
        prick(P, x, y)
    return P


def graf(label, *a, **k):
    return fig(plot(*a, **k).svg(label))


def tre_grafer():
    """Tre små grafer A, B och C kring x = 1: hopp, hål med fel värde och kontinuerlig."""
    M = dict(ml=26, mr=12, mo=14, mb=26)
    panel = [
        ('A', plot(-1, 3, -1, 4, [(lambda x: x, -1, 1), (lambda x: x + 1, 1, 3)], oppna=[(1, 1)], fyllda=[(1, 2)],
                   xn=[1, 2], yn=[], W=160, H_=150, marg=M)),
        ('B', plot(-1, 3, -1, 4, [(lambda x: x + 1, -1, 3)], oppna=[(1, 2)], fyllda=[(1, 0)], xn=[1, 2], yn=[],
                   W=160, H_=150, marg=M)),
        ('C', plot(-1, 3, -1, 4, [(lambda x: 0.5 * x * x + 1, -1, 3)], fyllda=[(1, 1.5)], xn=[1, 2], yn=[], W=160, H_=150,
                   marg=M)),
    ]
    body = ''
    for i, (namn, P) in enumerate(panel):
        body += f'<g transform="translate({i * 165},0)">' + ''.join(P.ut) + tt(80, 172, 'Graf ' + namn, 15, 'middle', INK, True) + '</g>'
    return fig(H.svg(495, 182, body, 'Tre grafer kring x = 1. I graf A hoppar grafen från höjden 1 till höjden 2. '
                     'I graf B har grafen ett hål på höjden 2 och en fylld punkt på höjden 0. I graf C är grafen hel'))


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
    K(FK, 1, p(r'Figuren visar grafen till funktionen \(f\).')
      + graf('Grafen till f. Från vänster slutar den i en ring i punkten (1, 2). Från höger börjar den i en fylld punkt i '
             '(1, 4)', -1, 3, 0, 6, [(lambda x: x + 1, -1, 1), (lambda x: x + 3, 1, 3)], oppna=[(1, 2)], fyllda=[(1, 4)])
      + p(r'Bestäm \(f(1)\).'),
      [li('En ring är ett hål och en fylld punkt är ett funktionsvärde', p(r'Vid \(x=1\) är ringen i \((1,\,2)\) och den fyllda punkten i \((1,\,4)\).')),
       li(r'Funktionsvärdet \(f(1)\) är den fyllda punktens \(y\)-värde', mt(r'f(1)=4'))],
      r'\(f(1)=4\)', r'Vid \(x=1\) finns en ring och en fylld punkt. Vilken av dem visar \(f(1)\)?', 4, formaga=('begrepp',))

    K(FK, 1, p(r'Figuren visar grafen till funktionen \(f\).')
      + graf('Grafen till f, en rät linje med ett hål i punkten (3, 2) och en fylld punkt i (3, 5)', 0, 5, 0, 6,
             [(lambda x: 0.5 * x + 0.5, 0, 5)], oppna=[(3, 2)], fyllda=[(3, 5)])
      + p(r'Bestäm \(\lim_{x\to3}f(x)\).'),
      [li(r'Gränsvärdet \(\lim_{x\to3}f(x)\) är det värde grafen närmar sig', p(r'Från båda håll går linjen mot hålet i \((3,\,2)\).')),
       li('Den fyllda punkten påverkar inte gränsvärdet', mt(r'\lim_{x\to3}f(x)=2\qquad\text{men}\qquad f(3)=5'))],
      r'\(\lim_{x\to3}f(x)=2\)', 'Följ linjen mot x = 3 från båda håll. Mot vilken höjd går den?', 2, formaga=('begrepp',))

    r3 = 'Nej, portot hoppar från 22 kr till 44 kr vid 50 g.'
    K(FK, 1, p('Ett brev som väger högst 50 g kostar 22 kr att skicka. Ett brev som väger mer än 50 g men högst 100 g kostar '
               '44 kr. Portot är en funktion av brevets vikt.') + p('Är funktionen kontinuerlig vid 50 g?'),
      [li(r'Kontinuitet vid 50 g: portot precis före och precis efter ska närma sig \(f(50)\)', p('Grafen ska kunna ritas utan att pennan lyfts.')),
       li(r'Jämför portot på båda sidor om 50 g', p('Precis under och vid 50 g är portot 22 kr, precis över 50 g är det 44 kr. '
                                                  'Grafen hoppar, så funktionen är inte kontinuerlig där.'))],
      r3, 'Vad kostar ett brev på 50 g och ett brev som väger lite mer?', r3,
      alt=[('Ja, eftersom portot finns för alla vikter.', 'Att funktionen har ett värde för varje vikt räcker inte. Grafen får inte hoppa.'),
           ('Ja, eftersom 44 kr är dubbelt så mycket som 22 kr.', 'Kvoten mellan priserna spelar ingen roll. Det avgörande är att priset ändras i ett språng.'),
           (r3, None),
           ('Nej, eftersom portot inte finns för 50 g.', 'Ett brev på exakt 50 g kostar 22 kr, så portot finns där.')],
      formaga=('begrepp',))

    K(FK, 1, p(r'Funktionen \(f\) är definierad för alla \(x\) utom \(x=2\). Tabellen visar några funktionsvärden.')
      + tabell([r'\(x\)', '1,9', '1,99', '2,01', '2,1'], [[r'\(f(x)\)', '4,8', '4,98', '5,02', '5,2']])
      + p(r'Vilket värde verkar \(f(x)\) närma sig när \(x\) går mot 2?'),
      [li(r'Gränsvärdet \(\lim_{x\to2}f(x)\) är det värde som \(f(x)\) närmar sig', p('Titta på värdena när x kommer närmare 2 från båda håll.')),
       li('Från vänster och från höger', p('Från vänster: 4,8 och 4,98. Från höger: 5,2 och 5,02. Båda närmar sig 5.'))],
      r'\(f(x)\) närmar sig 5.', r'Hur ändras \(f(x)\) när \(x\) går från 1,9 till 1,99, och från 2,1 till 2,01?', 5,
      formaga=('begrepp',))

    r5 = r'Ja, båda uttrycken ger 6 när \(x=2\).'
    K(FK, 1, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}3x,&x\lt2\\x+4,&x\ge2.\end{cases}')
      + p(r'Är funktionen kontinuerlig vid \(x=2\)?'),
      [li(SKARV, p(r'Sätt in \(x=2\) i båda uttrycken.')),
       li('Jämför', mt(r'3\cdot2=6\qquad\text{och}\qquad2+4=6')),
       li('Delarna möts', p(r'Både gränsvärdet och \(f(2)\) är 6, så funktionen är kontinuerlig vid \(x=2\).'))],
      r5, r'Vilket värde ger \(3x\) och \(x+4\) när \(x=2\)?', r5,
      alt=[('Nej, eftersom uttrycken är olika.', r'Uttrycken får vara olika. Det som avgör är om de ger samma värde vid \(x=2\).'),
           (r5, None),
           (r'Nej, eftersom \(f(2)\) inte finns.', r'\(f(2)=2+4=6\) finns, eftersom \(x\ge2\) hör till den högra delen.'),
           ('Det går inte att avgöra utan en graf.', r'Det räcker att jämföra uttryckens värden vid \(x=2\).')],
      formaga=('begrepp',))

    K(FP, 1, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}k,&x\lt0\\x^2+4,&x\ge0.\end{cases}')
      + p(r'Bestäm \(k\) så att funktionen blir kontinuerlig vid \(x=0\).'),
      [li(r'Den högra delen vid \(x=0\)', mt(r'f(0)=0^2+4=4')),
       li(r'Den vänstra delen är konstant: \(f(x)=k\)', p(r'För att grafen inte ska hoppa måste \(k=4\).'))],
      r'\(k=4\)', r'Vilket värde har \(x^2+4\) när \(x=0\)? Den vänstra delen är hela tiden lika med \(k\).', 4)

    g7 = lambda x: 0.5 * x * x - x + 3
    assert g7(2) == 3
    K(FP, 1, p(r'Figuren visar grafen till \(f\). Funktionen är inte definierad för \(x=2\).')
      + graf('Grafen till f, en parabelbåge med ett hål i punkten (2, 3)', 0, 4, 0, 7, [(g7, 0, 4)], oppna=[(2, 3)])
      + p(r'Vilket värde ska \(f(2)\) få för att \(f\) ska bli kontinuerlig?'),
      [li(KONT, p(r'Hålet visar det värde grafen närmar sig när \(x\) går mot 2.')),
       li('Läs av hålets höjd', mt(r'\lim_{x\to2}f(x)=3\quad\Rightarrow\quad f(2)=3'))],
      r'\(f(2)=3\)', 'På vilken höjd ligger hålet? Där ska den saknade punkten fyllas i.', 3)

    K(FP, 1, p(r'Figuren visar grafen till \(f\) för \(x\lt2\). Grafen slutar i en ring i punkten \((2,\,3)\). '
               r'För \(x\ge2\) är \(f(x)=x+c\).')
      + graf('Den vänstra delen av grafen till f, en rät linje som slutar i en ring i punkten (2, 3)', -1, 4, 0, 5,
             [(lambda x: 0.5 * x + 2, -1, 2)], oppna=[(2, 3)])
      + p(r'Bestäm \(c\) så att \(f\) blir kontinuerlig vid \(x=2\).'),
      [li(r'Den vänstra delen närmar sig 3 när \(x\) går mot 2', p('Ringen ligger i (2, 3).')),
       li(r'Den högra delen ska börja i samma punkt: \(2+c=3\)', mt(r'c=1'))],
      r'\(c=1\)', r'Den högra delen ska börja där ringen är. Vad blir \(x+c\) när \(x=2\)?', 1)

    K(FP, 1, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}x^2,&x\lt3\\b,&x\ge3.\end{cases}')
      + p(r'Bestäm \(b\) så att funktionen blir kontinuerlig vid \(x=3\).'),
      [li(r'Den vänstra delen närmar sig \(3^2\)', mt(r'\lim_{x\to3^-}x^2=9')),
       li(r'Den högra delen är konstant lika med \(b\)', mt(r'b=9'))],
      r'\(b=9\)', r'Vilket värde närmar sig \(x^2\) när \(x\) går mot 3?', 9)

    K(FK, 1, p(r'Funktionen \(f\) är kontinuerlig vid \(x=4\), och \(\lim_{x\to4}f(x)=7\).') + p(r'Bestäm \(f(4)\).'),
      [li(KONT, p('Gränsvärdet och funktionsvärdet är lika när funktionen är kontinuerlig.')),
       li(r'Sätt in \(a=4\)', mt(r'f(4)=\lim_{x\to4}f(x)=7'))],
      r'\(f(4)=7\)', 'Vad gäller för gränsvärdet och funktionsvärdet i en punkt där funktionen är kontinuerlig?', 7,
      formaga=('begrepp',))

    r11 = r'Gränsvärdet \(\lim_{x\to3}f(x)\) finns inte.'
    K(FK, 1, p(r'Grafen till \(f\) hoppar vid \(x=3\). Från vänster närmar sig grafen höjden 1, och från höger närmar den sig '
               'höjden 4.') + p('Vilket påstående stämmer?'),
      [li(r'Ett gränsvärde kräver \(\lim_{x\to3^-}f(x)=\lim_{x\to3^+}f(x)\)', mt(r'\lim_{x\to3^-}f(x)=1\neq4=\lim_{x\to3^+}f(x)')),
       li('Slutsats', p(r'Gränsvärdet finns inte, och inget värde på \(f(3)\) kan ta bort hoppet.'))],
      r11, 'Kan ett gränsvärde finnas när grafen närmar sig olika höjder från vänster och från höger?', r11,
      alt=[(r'\(f(3)\) kan inte finnas.', r'Funktionen kan ha ett värde vid \(x=3\), till exempel en fylld punkt, men grafen hoppar ändå.'),
           ('Gränsvärdet är 2,5, mitt emellan.', 'Ett gränsvärde är inget medelvärde. När sidorna ger olika tal finns det inget gränsvärde.'),
           (r11, None),
           (r'\(f\) blir kontinuerlig om \(f(3)=4\).', r'Inget värde på \(f(3)\) kan laga ett hopp, eftersom vänster och höger närmar sig olika tal.')],
      formaga=('begrepp',))

    r12 = 'Graf C'
    K(FK, 1, p(r'Figuren visar tre grafer. Den fyllda punkten visar funktionsvärdet vid \(x=1\) och en ring visar ett hål.')
      + tre_grafer() + p(r'I vilken av graferna är funktionen kontinuerlig vid \(x=1\)?'),
      [li(KONT, p('Grafen ska varken hoppa eller ha ett hål vid x = 1.')),
       li('Jämför graferna', p('A hoppar från höjden 1 till höjden 2. I B finns ett hål på höjden 2 men funktionsvärdet är 0. '
                               'Bara C går igenom punkten utan avbrott.'))],
      'Graf C.', 'Vilken graf kan ritas genom x = 1 utan att pennan lyfts?', r12,
      alt=[('Graf A', 'Grafen hoppar vid x = 1. Från vänster närmar den sig 1 och från höger 2.'),
           ('Graf B', 'Grafen närmar sig 2 från båda håll, men funktionsvärdet är 0. Gränsvärde och funktionsvärde skiljer sig.'),
           (r12, None),
           ('Ingen av dem', 'Graf C har varken hopp eller hål vid x = 1.')],
      formaga=('begrepp',))

    # ================================================================== nivå 2
    assert 2 * 500 == 1.5 * 500 + 250
    K(FP, 2, p(r'Ett elbolag tar betalt efter hur mycket el en kund använder under en månad. För \(x\) kWh är kostnaden '
               r'\(2x\) kr när \(x\le500\) och \(1{,}5x+a\) kr när \(x\gt500\).')
      + p('Bestäm \\(a\\) så att kostnaden inte hoppar vid 500 kWh.'),
      [li('Kostnaden vid 500 kWh', mt(r'2\cdot500=1000')),
       li(r'Den andra formeln ska ge samma kostnad: \(1{,}5\cdot500+a=1000\)', al(r'750+a&=1000', r'a&=250'))],
      r'\(a=250\)', 'Vad kostar 500 kWh med den första formeln? Den andra formeln ska ge samma kostnad där.', 250)

    assert 2 * (-2 - 2) == -8
    K(FP, 2, p(r'För \(x\neq-2\) är \(f(x)=\dfrac{2x^2-8}{x+2}\).')
      + p(r'Vilket värde ska \(f(-2)\) få för att funktionen ska bli kontinuerlig?'),
      [li('Bryt ut 2 och använd ' + KONJ, mt(r'2x^2-8=2(x^2-4)=2(x+2)(x-2)')),
       li(r'Förkorta bort \(x+2\)', mt(r'f(x)=2(x-2)\qquad x\neq-2')),
       li(r'Gränsvärdet när \(x\) går mot \(-2\)', mt(r'\lim_{x\to-2}2(x-2)=2\cdot(-4)=-8'))],
      r'\(f(-2)=-8\)', r'Bryt ut 2 ur täljaren och faktorisera med konjugatregeln. Vilken faktor kan förkortas bort?', -8)

    assert (-1) ** 2 - 3 == -3 + 1
    K(FP, 2, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}x^2-3,&x\lt-1\\ax+1,&x\ge-1.\end{cases}')
      + p(r'Bestäm \(a\) så att funktionen blir kontinuerlig vid \(x=-1\).'),
      [li(r'Den vänstra delen vid \(x=-1\)', mt(r'(-1)^2-3=-2')),
       li(r'Den högra delen vid \(x=-1\)', mt(r'a\cdot(-1)+1=-a+1')),
       li(r'Sätt lika: \(-a+1=-2\)', mt(r'a=3'))],
      r'\(a=3\)', r'Sätt in \(x=-1\) i båda uttrycken. Tänk på tecknet när du kvadrerar \(-1\).', 3)

    q = K(FK, 2, p(r'Figuren visar grafen till funktionen \(f\).')
          + graf('Grafen till f. Från vänster går en linje ned mot en ring i punkten (2, 2). Från höger börjar en linje i en '
                 'fylld punkt i (2, 4)', 0, 5, 0, 6, [(lambda x: -x + 4, 0, 2), (lambda x: 0.5 * x + 3, 2, 5)],
                 oppna=[(2, 2)], fyllda=[(2, 4)])
          + p(r'Bestäm gränsvärdet från vänster och gränsvärdet från höger när \(x\) går mot 2.'),
          [li(r'Från vänster: följ den vänstra delen mot \(x=2\)', mt(r'\lim_{x\to2^-}f(x)=2')),
           li(r'Från höger: följ den högra delen mot \(x=2\)', mt(r'\lim_{x\to2^+}f(x)=4')),
           li('Slutsats', p(r'Värdena är olika, så \(\lim_{x\to2}f(x)\) finns inte och \(f\) är inte kontinuerlig vid \(x=2\).'))],
          r'Från vänster 2, från höger 4.', r'Följ var och en av de två delarna mot \(x=2\). Vilken höjd närmar sig de?', None,
          formaga=('begrepp',))
    ordnad(q, [2, 4], ['från vänster', 'från höger'])

    paket = [(lambda x: 60, 0, 2), (lambda x: 90, 2, 5), (lambda x: 140, 5, 8)]
    K(FK, 2, p('Figuren visar priset för att skicka ett paket som funktion av paketets vikt i kg.')
      + graf('Trappstegsgraf för paketpriset. 60 kr upp till 2 kg, 90 kr över 2 kg upp till 5 kg och 140 kr över 5 kg upp '
             'till 8 kg. Vid 2 kg och 5 kg finns en fylld punkt på det lägre steget och en ring på det högre', 0, 8, 0, 160,
             paket, oppna=[(2, 90), (5, 140)], fyllda=[(2, 60), (5, 90), (8, 140)], yt=range(0, 161, 20),
             yn=range(20, 161, 20), xl='vikt', yl='kr', W=380)
      + p('Vid vilka vikter är funktionen inte kontinuerlig?'),
      [li(KONT, p('Leta efter hopp i grafen. Mellan hoppen är priset konstant och grafen hel.')),
       li('Hoppen', p('Vid 2 kg hoppar priset från 60 kr till 90 kr, och vid 5 kg från 90 kr till 140 kr.'))],
      'Vid 2 kg och vid 5 kg.', 'Var gör grafen ett språng uppåt?', [2, 5], mangd='vikt (kg)', formaga=('begrepp',))

    r17 = r'Ekvationen \(f(x)=0\) har minst en lösning mellan 1 och 5.'
    K(FK, 2, p(r'Funktionen \(f\) är kontinuerlig för \(1\le x\le5\). Det gäller att \(f(1)=4\) och \(f(5)=-2\).')
      + p('Vilket påstående måste stämma?'),
      [li(r'En kontinuerlig graf från \(f(1)=4\) till \(f(5)=-2\) kan inte hoppa över 0', p('För att gå från höjden 4 till höjden −2 utan avbrott måste grafen passera höjden 0.')),
       li('Slutsats', p(r'Det finns minst ett \(x\) mellan 1 och 5 där \(f(x)=0\).'))],
      r17, 'Grafen går från höjden 4 till höjden −2 utan hopp. Vilken höjd måste den passera?', r17,
      alt=[(r'\(f(3)=1\)', 'Mittpunkten behöver inte ge medelvärdet. Grafen kan ha vilken form som helst mellan punkterna.'),
           (r'\(f\) är avtagande.', 'Grafen kan gå upp och ned flera gånger mellan x = 1 och x = 5.'),
           (r17, None),
           (r'Ekvationen \(f(x)=5\) har en lösning mellan 1 och 5.', 'Värdet 5 ligger inte mellan −2 och 4, så grafen behöver inte nå dit.')],
      formaga=('begrepp', 'resonemang'))

    K(FP, 2, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}kx^2,&x\lt2\\12,&x\ge2.\end{cases}')
      + p(r'Bestäm \(k\) så att funktionen blir kontinuerlig vid \(x=2\).'),
      [li(r'Den vänstra delen vid \(x=2\)', mt(r'k\cdot2^2=4k')),
       li(r'Sätt lika med 12', al(r'4k&=12', r'k&=3'))],
      r'\(k=3\)', r'Vad blir \(kx^2\) när \(x=2\)? Det ska vara lika med 12.', 3)

    K(FK, 2, p(r'För \(x\neq0\) är \(f(x)=\dfrac{x^2-4x}{x}\).')
      + p(r'Vilket värde närmar sig \(f(x)\) när \(x\) går mot 0?'),
      [li(r'Bryt ut \(x\) ur täljaren', mt(r'\frac{x^2-4x}{x}=\frac{x(x-4)}{x}=x-4\qquad x\neq0')),
       li(r'Låt \(x\) gå mot 0', mt(r'\lim_{x\to0}(x-4)=-4'))],
      r'\(f(x)\) närmar sig \(-4\).', r'Bryt ut \(x\) ur täljaren och förkorta.', -4)

    assert 4 ** 2 == 8 * 4 - 16
    K(FP, 2, p(r'En bil startar från stillastående. Sträckan efter \(t\) sekunder är \(s(t)=t^2\) meter när \(0\le t\le4\) '
               r'och \(s(t)=8t+b\) meter när \(t\gt4\).')
      + p(r'Bilen kan inte hoppa från en plats till en annan. Bestäm \(b\).'),
      [li('Sträckan får inte hoppa, så funktionen är kontinuerlig vid t = 4', mt(r's(4)=4^2=16')),
       li(r'Den andra formeln ska ge 16 m när \(t=4\)', al(r'8\cdot4+b&=16', r'b&=-16'))],
      r'\(b=-16\)', r'Hur långt har bilen kört efter 4 s enligt den första formeln? Den andra formeln ska ge samma sträcka.', -16)

    K(FK, 2, p(r'Funktionen \(f(x)=\dfrac{x+2}{x^2-4}\) är inte definierad för \(x=2\) och \(x=-2\). För ett av x-värdena '
               r'kan man välja ett funktionsvärde så att \(f\) blir kontinuerlig där.')
      + p('Vilket av x-värdena är det?'),
      [li('Faktorisera nämnaren med ' + KONJ, mt(r'\frac{x+2}{x^2-4}=\frac{x+2}{(x+2)(x-2)}=\frac{1}{x-2}\qquad x\neq\pm2')),
       li(r'Vid \(x=-2\)', mt(r'\lim_{x\to-2}\frac{1}{x-2}=-\frac{1}{4}')),
       li(r'Vid \(x=2\)', p(r'Nämnaren \(x-2\) går mot 0 men täljaren är 1, så \(f(x)\) växer utan gräns. Där kan inget värde hjälpa.'))],
      r'\(x=-2\)', r'Faktorisera nämnaren. Vilken faktor kan förkortas bort mot täljaren?', -2, formaga=('begrepp',))

    assert 4 + 3 == 2 * 4 - 1
    K(FP, 2, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}ax+3,&x\lt1\\2ax^2-1,&x\ge1.\end{cases}')
      + p(r'Bestäm \(a\) så att funktionen blir kontinuerlig vid \(x=1\).'),
      [li(r'Båda delarna vid \(x=1\)', mt(r'a\cdot1+3=a+3\qquad\text{och}\qquad2a\cdot1^2-1=2a-1')),
       li(r'Sätt lika: \(a+3=2a-1\)', mt(r'a=4'))],
      r'\(a=4\)', r'\(a\) finns i båda delarna. Sätt in \(x=1\) i båda och sätt uttrycken lika.', 4)

    # ================================================================== nivå 3
    assert 4 + 3 == 3 * 2 + 1 and 5 - 1 == 1 + 3
    q = K(FP, 3, p(r'För funktionen \(f\) gäller att')
          + mt(r'f(x)=\begin{cases}ax-1,&x\lt1\\x^2+b,&1\le x\le2\\3x+1,&x\gt2.\end{cases}')
          + p(r'Bestäm \(a\) och \(b\) så att funktionen blir kontinuerlig både vid \(x=1\) och vid \(x=2\).'),
          [li(r'Vid \(x=2\) finns bara \(b\) som okänd', al(r'2^2+b&=3\cdot2+1', r'4+b&=7', r'b&=3')),
           li(r'Vid \(x=1\) med \(b=3\)', al(r'a\cdot1-1&=1^2+3', r'a-1&=4', r'a&=5'))],
          r'\(a=5\) och \(b=3\)', 'Börja i den skarv där det bara finns en okänd konstant.', None, formaga=('problemlösning',))
    ordnad(q, [5, 3], ['a', 'b'])

    assert (2 + 3) / (2 + 2) == 1.25
    K(FK, 3, p(r'Funktionen \(f(x)=\dfrac{x^2+x-6}{x^2-4}\) är inte definierad för \(x=2\).')
      + p(r'Vilket värde ska \(f(2)\) få för att \(f\) ska bli kontinuerlig vid \(x=2\)?'),
      [li('Faktorisera täljaren och nämnaren', mt(r'\frac{x^2+x-6}{x^2-4}=\frac{(x+3)(x-2)}{(x+2)(x-2)}')),
       li(r'Förkorta bort \(x-2\)', mt(r'f(x)=\frac{x+3}{x+2}\qquad x\neq2')),
       li(r'Gränsvärdet när \(x\) går mot 2', mt(r'\lim_{x\to2}\frac{x+3}{x+2}=\frac{5}{4}=1{,}25'))],
      r'\(f(2)=\frac{5}{4}\)', r'Täljaren är också 0 när \(x=2\). Faktorisera båda och förkorta.', 1.25,
      formaga=('problemlösning',))

    assert 9 - 9 == 0
    q = K(FP, 3, p(r'För \(x\neq3\) är \(f(x)=\dfrac{x^2-k}{x-3}\), där \(k\) är en konstant.')
          + p(r'Bestäm \(k\) så att man kan välja \(f(3)\) och få en kontinuerlig funktion. Bestäm också \(f(3)\).'),
          [li('Täljaren måste vara 0 när x = 3', p(r'Annars går nämnaren mot 0 medan täljaren inte gör det, och då växer \(f(x)\) utan gräns.'),
              mt(r'3^2-k=0\quad\Rightarrow\quad k=9')),
           li(KONJ, mt(r'\frac{x^2-9}{x-3}=\frac{(x+3)(x-3)}{x-3}=x+3')),
           li(r'Gränsvärdet ger \(f(3)\)', mt(r'f(3)=3+3=6'))],
          r'\(k=9\) och \(f(3)=6\)', r'Vad måste täljaren vara när \(x=3\) för att hålet ska gå att fylla?', None,
          formaga=('problemlösning',))
    ordnad(q, [9, 6], ['k', 'f(3)'])

    assert 4 ** 2 - 4 == 3 * 4 and (-1) ** 2 - 4 == 3 * -1
    K(FP, 3, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}x^2-4,&x\lt c\\3x,&x\ge c.\end{cases}')
      + p(r'Bestäm alla värden på \(c\) som gör funktionen kontinuerlig.'),
      [li(r'Delarna ska ge samma värde när \(x=c\)', mt(r'c^2-4=3c\quad\Leftrightarrow\quad c^2-3c-4=0')),
       li(r'pq-formeln: \(c=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
          mt(r'c=\frac{3}{2}\pm\sqrt{\frac{9}{4}+4}=\frac{3}{2}\pm\frac{5}{2}')),
       li('Två lösningar', mt(r'c=4\qquad\text{eller}\qquad c=-1'))],
      r'\(c=4\) eller \(c=-1\)', r'Skarven ligger vid \(x=c\). Sätt in \(c\) i båda uttrycken och sätt dem lika.', [4, -1],
      mangd='c', formaga=('problemlösning',))

    f35 = lambda x: x ** 3 - 3 * x + 1
    assert [f35(x) for x in (-2, -1, 0, 1, 2)] == [-1, 3, 1, -1, 3]
    K(FK, 3, p(r'Funktionen \(f(x)=x^3-3x+1\) är kontinuerlig för alla \(x\).')
      + tabell([r'\(x\)', r'\(-2\)', r'\(-1\)', '0', '1', '2'], [[r'\(f(x)\)', r'\(-1\)', '3', '1', r'\(-1\)', '3']])
      + p(r'Hur många lösningar har ekvationen \(x^3-3x+1=0\) i intervallet \(-2\lt x\lt2\)?'),
      [li(r'Teckenbyte ger en lösning till \(f(x)=0\)', p(r'När \(f\) är kontinuerlig och byter tecken mellan två \(x\) måste grafen skära \(x\)-axeln där emellan.')),
       li('Teckenbyten i tabellen', p(r'Mellan \(-2\) och \(-1\) (från \(-1\) till 3), mellan 0 och 1 (från 1 till \(-1\)) och mellan 1 och 2 '
                                    r'(från \(-1\) till 3). Det ger minst tre lösningar.')),
       li('Högst tre lösningar', p('En tredjegradsekvation har högst tre lösningar, så det finns exakt tre.'))],
      'Tre lösningar.', r'Var byter \(f(x)\) tecken i tabellen? Hur många lösningar kan en tredjegradsekvation ha?', 3,
      formaga=('problemlösning', 'resonemang'))

    # ================================================================== nivå 4
    assert 9 - 3 * 5 + 6 == 0 and -3 + 2 == -1
    q = K(FP, 4, p(r'För \(x\neq-3\) är \(f(x)=\dfrac{x^2+ax+6}{x+3}\), där \(a\) är en konstant.')
          + p(r'Bestäm \(a\) så att man kan välja \(f(-3)\) och få en kontinuerlig funktion. Bestäm också \(f(-3)\).'),
          [li(r'Täljaren måste vara 0 när \(x=-3\)', al(r'(-3)^2+a\cdot(-3)+6&=0', r'15-3a&=0', r'a&=5')),
           li(r'Faktorisera \(x^2+5x+6\)', mt(r'x^2+5x+6=(x+2)(x+3)')),
           li(r'Förkorta och låt \(x\) gå mot \(-3\)', mt(r'f(x)=x+2\quad\Rightarrow\quad f(-3)=-3+2=-1'))],
          r'\(a=5\) och \(f(-3)=-1\)', r'Vad måste täljaren vara när \(x=-3\)? Faktorisera sedan täljaren.', None,
          formaga=('problemlösning',))
    ordnad(q, [5, -1], ['a', 'f(−3)'])

    r42 = r'För alla värden på \(a\) och \(b\).'
    K(FP, 4, p(r'För funktionen \(f\) gäller att') + mt(r'f(x)=\begin{cases}ax+b,&x\lt1\\bx^2+a,&x\ge1\end{cases}')
      + p(r'där \(a\) och \(b\) är konstanter. För vilka \(a\) och \(b\) är funktionen kontinuerlig vid \(x=1\)?'),
      [li(r'Båda delarna vid \(x=1\)', mt(r'a\cdot1+b=a+b\qquad\text{och}\qquad b\cdot1^2+a=a+b')),
       li('Delarna ger alltid samma värde', p(r'Likheten \(a+b=a+b\) gäller för alla \(a\) och \(b\), så funktionen är alltid kontinuerlig vid \(x=1\).'))],
      r42, r'Sätt in \(x=1\) i båda uttrycken och jämför. Vilket villkor får du?', r42,
      alt=[(r'Bara om \(a=b\).', r'Sätt in \(x=1\): båda delarna blir \(a+b\), vilka \(a\) och \(b\) det än är.'),
           (r'Bara om \(a=b=0\).', r'Med till exempel \(a=2\) och \(b=5\) blir båda delarna 7 vid \(x=1\).'),
           (r42, None),
           (r'För inga värden på \(a\) och \(b\).', r'Båda delarna ger \(a+b\) vid \(x=1\), så de möts alltid.')],
      formaga=('resonemang', 'problemlösning'))

    assert (1 - 2) / (1 + 1) == -0.5
    K(FK, 4, p(r'För \(x\neq\pm1\) är \(f(x)=\dfrac{x^2-3x+2}{x^2-1}\).')
      + p(r'Vilket värde ska \(f(1)\) få för att \(f\) ska bli kontinuerlig vid \(x=1\)?'),
      [li(r'Täljaren: lös \(x^2-3x+2=0\) med pq-formeln', mt(r'x=\frac{3}{2}\pm\sqrt{\frac{9}{4}-2}=\frac{3}{2}\pm\frac{1}{2}'),
          mt(r'x^2-3x+2=(x-1)(x-2)')),
       li('Nämnaren med ' + KONJ, mt(r'x^2-1=(x+1)(x-1)')),
       li(r'Förkorta bort \(x-1\) och låt \(x\) gå mot 1', mt(r'\lim_{x\to1}\frac{x-2}{x+1}=\frac{1-2}{1+1}=-\frac{1}{2}'))],
      r'\(f(1)=-\frac{1}{2}\)', r'Både täljaren och nämnaren är 0 när \(x=1\). Faktorisera båda.', -0.5,
      formaga=('problemlösning',))

    assert all(a * a - a == 0 for a in (0, 1))
    K(FP, 4, p(r'För \(x\neq a\) är \(f(x)=\dfrac{x^2-a}{x-a}\), där \(a\) är en konstant.')
      + p(r'För vilka värden på \(a\) kan man välja \(f(a)\) så att funktionen blir kontinuerlig?'),
      [li(r'Täljaren måste vara 0 när \(x=a\)', p(r'Annars går nämnaren mot 0 medan täljaren inte gör det.'),
          mt(r'a^2-a=0\quad\Leftrightarrow\quad a(a-1)=0\quad\Leftrightarrow\quad a=0\ \text{eller}\ a=1')),
       li(r'Kontroll med \(a=0\)', mt(r'\frac{x^2}{x}=x\quad\Rightarrow\quad f(0)=0')),
       li(r'Kontroll med \(a=1\)', mt(r'\frac{x^2-1}{x-1}=x+1\quad\Rightarrow\quad f(1)=2'))],
      r'\(a=0\) eller \(a=1\)', r'Sätt in \(x=a\) i täljaren. Vilka \(a\) gör den till 0?', [0, 1], mangd='a',
      formaga=('problemlösning',))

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
