"""Påfyllnad 7 december 2026, omgång 2: Ma3 derivatan_och_grafen (3 kort på nivå 1) och Ma2 potensekvationer (4 kort på
nivå 1, nästan bara nakna ekvationer).

  Ma3 derivatan_och_grafen   12 kort (nivå 1: 5, nivå 2: 5, nivå 3: 2)
  Ma2 potensekvationer       12 kort (nivå 1: 5, nivå 2: 4, nivå 3: 3)

Hjälpfunktionerna (kort, tabell, olikheter, rutnät) kommer från tools/bygg-pafyllnad-exp-sinus-2026-12-07.py.
Alla svar räknas om här. Logg: agent/PAFYLLNAD_EXP_SINUS_2026-12-07.md (omgång 2).

  python tools/bygg-pafyllnad-derivgraf-potens-2026-12-07.py [--skriv]
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import m, mt, al, p, li, Plot, BLA, ORA, GRON, GRA, INK, ROD  # noqa: E402

TILLAGD = 'påfyllnad 2026-12-07 omgång 2'
K3B, K2ABC = ['1b', '1c'], ['2a', '2b', '2c']


def kort(*a, **k):
    q = O.kort(*a, **k)
    q['tillagd'] = TILLAGD
    return q


# ============================================================================ Ma3 derivatan_och_grafen
FG, FV = 'Funktionens graf och derivatans graf', 'Växande och avtagande'


def teckentabell(xs, f1, f=None):
    """xs: brytpunkter, f1: tecken för f′ i omväxlande intervall och punkter (2·len(xs)+1 st)."""
    kol = ['\\(x\\)']
    for i, x in enumerate(xs):
        kol += ['', m(x)]
    kol += ['']
    rader = [[m("f\\,'(x)")] + [m(s) if s else '' for s in f1]]
    if f:
        rader.append([m('f(x)')] + f)
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in kol)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>' for r in rader)
    return f'<table class="data" style="width:100%;max-width:360px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def derivgraf():
    U = []
    D = lambda *a, **k: U.append(kort('derivatan_och_grafen', 3, K3B, *a, **k))

    # D1 nivå 1: graf till f, var är f'(x) > 0
    f1 = lambda x: -(x - 2) ** 2 + 4
    P = Plot(-1, 5, -5, 5, W=380, H=320).axlar(xt=range(-1, 6), yt=range(-5, 6))
    P.kurva(f1).text(4.15, 2.6, 'y = f(x)', BLA, 14, 'start')
    r1 = r'\(x<2\)'
    D(FG, 1, p(r'Figuren visar grafen till funktionen \(f\).') + P.svg('Grafen till f, en parabel med största värdet 4 där x = 2')
      + p(r"För vilka \(x\) är \(f\,'(x)>0\)?"),
      [li(r"\(f\,'(x)>0\) där grafen lutar uppåt (funktionen växer)",
          p(r'Grafen stiger från vänster fram till toppen i \((2,\,4)\) och sjunker sedan.')),
       li(r'Toppen ligger där \(x=2\)', p(r"Till vänster om \(x=2\) är lutningen positiv, till höger negativ. I själva toppen är "
                                         r"\(f\,'(2)=0\)."))],
      r1, 'Var lutar grafen uppåt? Leta upp var den slutar stiga.', r1, mr=False, formaga=('begrepp',),
      alt=[(r1, None), (r'\(x>2\)', 'Där sjunker grafen, så derivatan är negativ.'),
           (r'\(0<x<4\)', 'Det är där f(x) är positiv. Frågan gäller derivatan, det vill säga lutningen.'),
           (r'\(x<4\)', 'Mellan x = 2 och x = 4 sjunker grafen, så derivatan är negativ där.')])

    # D2 nivå 1: f'(3) = -2, växande eller avtagande
    r2 = r'Avtagande'
    D(FV, 1, p(r"För en funktion gäller att \(f\,'(3)=-2\).") + p(r'Är funktionen växande eller avtagande där \(x=3\)?'),
      [li(r"Derivatans tecken visar om funktionen växer: \(f\,'(x)<0\) ger avtagande",
          p(r'Tangenten där \(x=3\) har lutningen −2. Den lutar nedåt, så funktionen minskar där.'))],
      r2, r"Derivatan är tangentens lutning. Vad betyder en negativ lutning?", r2, mr=False, formaga=('begrepp',),
      alt=[(r2, None), ('Växande', 'En funktion växer där derivatan är positiv. Här är derivatan negativ.'),
           ('Varken växande eller avtagande', 'Det gäller när derivatan är 0. Här är derivatan −2.'),
           ('Det går inte att avgöra', 'Derivatans tecken räcker: negativ derivata betyder att funktionen avtar.')])

    # D3 nivå 1: teckentabell, lokal maximipunkt
    D(FV, 1, p(r"Teckentabellen visar tecknet på derivatan till en funktion \(f\).")
      + teckentabell(['-1', '3'], ['+', '0', '-', '0', '+'])
      + p(r'Vid vilket \(x\) har \(f\) en lokal maximipunkt?'),
      [li(r"Vid en maximipunkt byter \(f\,'(x)\) tecken från \(+\) till \(-\)",
          p('Funktionen växer fram till punkten och avtar efter den.')),
       li('Läs i tabellen', teckentabell(['-1', '3'], ['+', '0', '-', '0', '+'], ['↗', 'max', '↘', 'min', '↗']),
          p(r'Vid \(x=-1\) byter derivatan från \(+\) till \(-\). Vid \(x=3\) byter den från \(-\) till \(+\), och där är det en minimipunkt.'))],
      m('x=-1'), 'Rita pilar under tabellen: uppåt där derivatan är positiv, nedåt där den är negativ.', -1, mr=False,
      formaga=('begrepp',))

    # D4 nivå 1: f(x) = x^2 - 6x, tangentens lutning 0
    D(FG, 1, p(r'Funktionen \(f(x)=x^2-6x\) är given.')
      + p(r'Bestäm det \(x\) där tangenten till grafen har lutningen 0.'),
      [li(r'Tangentens lutning är derivatan: \(\dfrac{d}{dx}x^n=nx^{n-1}\)', mt(r"f\,'(x)=2x-6")),
       li(r"Lutningen 0: \(f\,'(x)=0\)", al('2x-6=0', 'x=3')),
       li('Det är parabelns minimipunkt', p(r'Grafen är en parabel som vänder där \(x=3\).'))],
      m('x=3'), 'Derivera och sätt derivatan lika med 0.', 3, mr=False)

    # D5 nivå 1: graf till f', lutningen där x = 3
    P = Plot(-2, 5, -4, 5, W=380, H=320).axlar(xt=range(-2, 6), yt=range(-4, 6))
    P.kurva(lambda x: x - 1, color=GRON).text(2.4, 3.4, "y = f′(x)", GRON, 14, 'end')
    D(FG, 1, p(r"Figuren visar grafen till derivatan \(f\,'\) för en funktion \(f\).")
      + P.svg("Grafen till derivatan f′, en rät linje genom (1, 0) och (3, 2)")
      + p(r'Vilken lutning har tangenten till grafen för \(f\) där \(x=3\)?'),
      [li(r"Tangentens lutning till \(f\) där \(x=3\) är \(f\,'(3)\)",
          p(r"Grafen visar \(f\,'\), så höjden vid \(x=3\) är lutningen.")),
       li(r"Läs av \(f\,'(3)\) i figuren", mt(r"f\,'(3)=2"))],
      'Lutningen är 2.', r"Grafen visar derivatan, inte f. Läs av höjden där x = 3.", 2, mr=False, formaga=('begrepp',))

    # D6 nivå 2: f(x) = x^3 - 3x avtagande intervall
    r6 = r'\(-1<x<1\)'
    D(FV, 2, p(r'Funktionen \(f(x)=x^3-3x\) är given.') + p(r'För vilka \(x\) är \(f\) avtagande?'),
      [li(r'Derivera: \(\dfrac{d}{dx}x^n=nx^{n-1}\)', mt(r"f\,'(x)=3x^2-3=3(x-1)(x+1)")),
       li(r"Nollställen till \(f\,'\)", mt(r'x=-1\quad\text{och}\quad x=1')),
       li('Teckentabell', teckentabell(['-1', '1'], ['+', '0', '-', '0', '+'], ['↗', 'max', '↘', 'min', '↗']),
          p(r"Pröva till exempel \(x=0\): \(f\,'(0)=-3<0\).")),
       li(r"\(f\) avtar där \(f\,'(x)<0\)", mt(r'-1<x<1'))],
      r6, r"Bestäm nollställena till \(f\,'\) och undersök tecknet mellan dem.", r6, mr=False,
      alt=[(r6, None), (r'\(x<-1\) eller \(x>1\)', 'Där är derivatan positiv, så funktionen växer där.'),
           (r'\(x<0\)', 'För x < −1 är derivatan positiv. Undersök tecknet på 3x² − 3.'),
           (r'\(-3<x<3\)', 'Derivatans nollställen är −1 och 1, inte −3 och 3. Lös 3x² − 3 = 0.')])

    # D7 nivå 2: graf till f' som nuddar x-axeln, terrasspunkt
    P = Plot(-1, 5, -2, 5, W=380, H=300).axlar(xt=range(-1, 6), yt=range(-2, 6))
    P.kurva(lambda x: 0.5 * (x - 2) ** 2, color=GRON).text(4.6, 4.5, "y = f′(x)", GRON, 14, 'end')
    r7 = 'En terrasspunkt'
    D(FG, 2, p(r"Figuren visar grafen till derivatan \(f\,'\).") + P.svg("Grafen till f′, en parabel som nuddar x-axeln där x = 2")
      + p(r'Vilken sorts punkt har grafen till \(f\) där \(x=2\)?'),
      [li(r"\(f\,'(2)=0\): tangenten till \(f\) har lutningen 0 där \(x=2\)", p('Punkten kan vara en maximipunkt, en minimipunkt eller en terrasspunkt.')),
       li(r"Undersök tecknet på \(f\,'\) på båda sidor",
          teckentabell(['2'], ['+', '0', '+'], ['↗', 'terrass', '↗']),
          p(r"Grafen till \(f\,'\) ligger över x-axeln både före och efter \(x=2\). Funktionen växer hela tiden och planar bara ut i punkten."))],
      r7, "Derivatan är 0 där x = 2. Byter den tecken där?", r7, mr=False, formaga=('begrepp', 'resonemang'),
      alt=[(r7, None), ('En maximipunkt', "Då skulle f′ byta från positiv till negativ. Här är f′ positiv på båda sidor."),
           ('En minimipunkt', "Då skulle f′ byta från negativ till positiv. Här är f′ positiv på båda sidor."),
           ('En nollpunkt till f', "Figuren visar f′, inte f. Att f′(2) = 0 säger inget om värdet f(2).")])

    # D8 nivå 2: extrempunkternas x-koordinater, pq-formeln
    f8 = lambda x: 6 * x * x - 18 * x + 12
    assert f8(1) == 0 and f8(2) == 0
    D(FV, 2, p(r'Funktionen \(f(x)=2x^3-9x^2+12x\) är given.')
      + p(r'Bestäm \(x\)-koordinaterna för funktionens lokala extrempunkter.'),
      [li(r'Derivera: \(\dfrac{d}{dx}x^n=nx^{n-1}\)', mt(r"f\,'(x)=6x^2-18x+12")),
       li(r"Sätt \(f\,'(x)=0\) och dela med 6", al(r'6x^2-18x+12=0', r'x^2-3x+2=0')),
       li(r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)',
          al(r'x=1{,}5\pm\sqrt{1{,}5^2-2}=1{,}5\pm\sqrt{0{,}25}=1{,}5\pm0{,}5', r'x_1=1,\quad x_2=2')),
       li('Derivatan byter tecken i båda punkterna',
          teckentabell(['1', '2'], ['+', '0', '-', '0', '+'], ['↗', 'max', '↘', 'min', '↗']))],
      r'\(x=1\) (maximipunkt) och \(x=2\) (minimipunkt)', r"Lös \(f\,'(x)=0\). Dela först med 6 och använd pq-formeln.",
      [1, 2], mr=False, mangd='x', kg='Skriv en x-koordinat i varje svarsfält. Ordningen spelar ingen roll.')

    # D10 nivå 2: graf till f' som rät linje, max eller min
    P = Plot(-4, 3, -4, 4, W=380, H=320).axlar(xt=range(-4, 4), yt=range(-4, 5))
    P.kurva(lambda x: -x - 1, color=GRON).text(-3.6, 3.6, "y = f′(x)", GRON, 14, 'start')
    r10 = 'En maximipunkt'
    D(FG, 2, p(r"Figuren visar grafen till derivatan \(f\,'\).") + P.svg("Grafen till f′, en avtagande rät linje som skär x-axeln där x = −1")
      + p(r'Grafen till \(f\) har en extrempunkt. Är det en maximipunkt eller en minimipunkt?'),
      [li(r"Extrempunkten ligger där \(f\,'(x)=0\)", p(r"Linjen skär x-axeln där \(x=-1\).")),
       li(r"Tecknet på \(f\,'\) före och efter \(x=-1\)",
          teckentabell(['-1'], ['+', '0', '-'], ['↗', 'max', '↘']),
          p(r"Till vänster ligger linjen över x-axeln (\(f\) växer), till höger under (\(f\) avtar)."))],
      r10, "Var är f′ positiv och var är den negativ? Växer f före eller efter punkten?", r10, mr=False,
      formaga=('begrepp', 'resonemang'),
      alt=[(r10, None), ('En minimipunkt', 'Vid en minimipunkt byter f′ från negativ till positiv. Här är det tvärtom.'),
           ('En terrasspunkt', 'Vid en terrasspunkt byter f′ inte tecken. Här byter den från positiv till negativ.')])

    # D12 nivå 2: drönarens höjd, h'(t) i graf
    hp = lambda t: 0.2 * (5 - t) * (t + 1)
    P = Plot(0, 8, -6, 4, W=400, H=320).axlar(xt=range(0, 9), yt=range(-6, 5), xlabel='t', ylabel="h′")
    P.kurva(hp, 0, 8, GRON)
    D(FG, 2, p(r"En drönare flyger under 8 sekunder. Figuren visar \(h\,'(t)\), där \(h(t)\) är drönarens höjd i meter och "
               r'\(t\) är tiden i sekunder.')
      + P.svg("Grafen till h′(t) för t mellan 0 och 8. Den är positiv fram till t = 5 och negativ efter")
      + p('Vid vilken tidpunkt är drönaren som högst?'),
      [li(r"Drönaren stiger där \(h\,'(t)>0\) och sjunker där \(h\,'(t)<0\)",
          teckentabell(['5'], ['+', '0', '-'], ['↗', 'max', '↘']).replace("f\\,'(x)", "h\\,'(t)").replace('\\(x\\)', '\\(t\\)').replace('\\(f(x)\\)', '\\(h(t)\\)')),
       li(r"Byte från stigande till sjunkande där \(h\,'(t)=0\)",
          p(r'Grafen skär t-axeln där \(t=5\). Fram till dess stiger drönaren hela tiden, och efter det sjunker den. '
            r'Därför är höjden störst just där.'))],
      r'Efter 5 sekunder.', "Höjden ökar så länge h′(t) är positiv. När slutar den öka?", 5, mr=False, enhet='s',
      formaga=('begrepp', 'modellering'))

    # D9 nivå 3: f'(x) = (x-1)^2 (x+2), antal extrempunkter
    D(FV, 3, p(r"För en funktion \(f\) gäller att \(f\,'(x)=(x-1)^2(x+2)\).")
      + p(r'Hur många lokala extrempunkter har \(f\)?'),
      [li(r"Nollställen till \(f\,'\)", mt(r'x=1\quad\text{och}\quad x=-2')),
       li(r'Faktorn \((x-1)^2\) är aldrig negativ', p(r'Tecknet på \(f\,'"'"r'(x)\) bestäms av \(x+2\), utom i \(x=1\) där derivatan är 0.')),
       li('Teckentabell', teckentabell(['-2', '1'], ['-', '0', '+', '0', '+'], ['↘', 'min', '↗', 'terrass', '↗']),
          p(r'Derivatan byter tecken bara i \(x=-2\). I \(x=1\) är det en terrasspunkt, ingen extrempunkt.'))],
      'En lokal extrempunkt (en minimipunkt där \\(x=-2\\)).',
      r"Undersök tecknet på derivatan runt båda nollställena. Vad händer med \((x-1)^2\) på båda sidor om x = 1?", 1,
      mr=False, formaga=('resonemang', 'begrepp'))

    # D11 nivå 3: f(x) = x^3 + a x^2, extrempunkt där x = 4
    a = -6
    assert 3 * 16 + 2 * a * 4 == 0
    D(FV, 3, p(r'Funktionen \(f(x)=x^3+ax^2\), där \(a\) är en konstant, har en lokal extrempunkt där \(x=4\).')
      + p(r'Bestäm \(a\).'),
      [li(r'Derivera: \(\dfrac{d}{dx}x^n=nx^{n-1}\)', mt(r"f\,'(x)=3x^2+2ax")),
       li(r"I en extrempunkt är \(f\,'(4)=0\)", al(r'3\cdot4^2+2a\cdot4=0', r'48+8a=0', r'a=-6')),
       li(r'Kontroll: derivatan byter tecken i \(x=4\)',
          mt(r"f\,'(x)=3x^2-12x=3x(x-4)"),
          teckentabell(['0', '4'], ['+', '0', '-', '0', '+'], ['↗', 'max', '↘', 'min', '↗']),
          p(r'I \(x=4\) byter derivatan från \(-\) till \(+\), så det är en minimipunkt.'))],
      m('a=-6'), r"Derivera med a kvar som en konstant. Vad är f′(4) i en extrempunkt?", -6, mr=False,
      formaga=('problemlösning', 'procedur'))
    return U


# ============================================================================ Ma2 potensekvationer
FI, FS = 'Isolera potensen och ta roten', 'Skiftade potensekvationer och två rötter'


def potens():
    U = []
    Q = lambda *a, **k: U.append(kort('potensekvationer', 2, K2ABC, *a, **k))

    # P1 nivå 1: kvadrat med arean 49 cm²
    Q(FI, 1, p('En kvadrat har arean 49 cm².') + p('Hur lång är kvadratens sida?'),
      [li(r'Kvadratens area: \(A=s^2\)', mt(r's^2=49')),
       li('Ta kvadratroten', mt(r's=\sqrt{49}=7'),
          p(r'Ekvationen \(s^2=49\) har också lösningen \(-7\), men en sida kan inte ha negativ längd.'))],
      '7 cm', 'Sidan gånger sidan ger arean. Vilket tal gånger sig självt blir 49?', 7, mr=False, enhet='cm')

    # P2 nivå 1: x^3 = -27
    assert (-3) ** 3 == -27
    Q(FI, 1, p(r'Lös ekvationen \(x^3=-27\).'),
      [li(r'Tredjeroten: \(x^3=a\) ger \(x=\sqrt[3]{a}\)', mt(r'x=\sqrt[3]{-27}=-3')),
       li('Kontroll', mt(r'(-3)^3=(-3)\cdot(-3)\cdot(-3)=-27'),
          p('Med udda exponent finns bara en lösning, och den kan vara negativ.'))],
      m('x=-3'), 'Vilket tal multiplicerat med sig självt tre gånger blir −27? Tänk på tecknet.', -3, mr=False)

    # P3 nivå 1: graf y = x^3 och y = 8
    def fig3(los):
        P = Plot(-3, 3, -10, 12, W=380, H=320).axlar(xt=range(-3, 4), yt=range(-10, 13, 2))
        P.kurva(lambda x: x ** 3).kurva(lambda x: 8, color=ORA, w=2.2)
        P.text(-1.95, 9.3, 'y = 8', ORA, 14, 'middle').text(1.25, -6.5, 'y = x³', BLA, 14, 'start')
        if los:
            P.streck(2, 0, 2, 8).punkt(2, 8, '(2, 8)', -10, -10, ROD, 'end')
        return P.svg('Graferna till y = x i kubik och y = 8' + (' med skärningspunkten (2, 8)' if los else ''))
    Q(FI, 1, p(r'Figuren visar graferna till \(y=x^3\) och \(y=8\).') + fig3(False)
      + p(r'Lös ekvationen \(x^3=8\) med hjälp av figuren.'),
      [li(r'Lösningen till \(x^3=8\) är x-koordinaten där graferna skär varandra', fig3(True), mt('x=2')),
       li('Kontroll', mt(r'2^3=2\cdot2\cdot2=8'),
          p('Graferna skär varandra bara en gång, så det finns bara en lösning.'))],
      m('x=2'), 'Var skär linjen y = 8 kurvan? Läs av x-koordinaten.', 2, mr=False,
      formaga=('begrepp', 'procedur'))

    # P4 nivå 1: flerval, antal lösningar till x^4 = 10
    r4 = '2'
    P = Plot(-2.2, 2.2, -2, 14, W=360, H=280).axlar(xt=[-2, -1, 1, 2], yt=range(0, 15, 2))
    x4 = 10 ** 0.25
    P.kurva(lambda x: x ** 4).kurva(lambda x: 10, color=ORA, w=2.2).punkt(-x4, 10).punkt(x4, 10).text(0.75, 11.4, 'y = 10', ORA, 13)
    Q(FS, 1, p(r'Hur många reella lösningar har ekvationen \(x^4=10\)?'),
      [li(r'Jämn exponent: \(x^4=a\) med \(a>0\) ger två lösningar', mt(r'x=\sqrt[4]{10}\quad\text{eller}\quad x=-\sqrt[4]{10}'),
          p(r'Ett negativt tal upphöjt till 4 blir positivt, så både \(\sqrt[4]{10}\approx1{,}78\) och \(-1{,}78\) fungerar.')),
       li(r'Graferna \(y=x^4\) och \(y=10\) skär varandra två gånger', P.svg('Graferna y = x upphöjt till 4 och y = 10 skär varandra i två punkter'))],
      'Två lösningar.', 'Tänk på vad som händer med ett negativt tal som upphöjs till 4.', r4, mr=False,
      formaga=('begrepp',),
      alt=[('2', None), ('1', 'Jämn exponent ger också en negativ lösning: (−1,78)⁴ ≈ 10.'),
           ('0', 'Högerledet är positivt, och ett tal upphöjt till 4 kan bli 10. Det finns lösningar.'),
           ('4', 'Exponenten 4 ger inte fyra reella lösningar. Kurvan y = x⁴ skär linjen y = 10 bara två gånger.')])

    # P5 nivå 1: kub med volymen 125 cm³
    Q(FI, 1, p('En kub har volymen 125 cm³.') + p('Hur lång är kubens kant?'),
      [li(r'Kubens volym: \(V=s^3\)', mt(r's^3=125')),
       li('Ta tredjeroten', mt(r's=\sqrt[3]{125}=5'), p(r'Kontroll: \(5\cdot5\cdot5=125\).'))],
      '5 cm', 'Kant gånger kant gånger kant ger volymen.', 5, mr=False, enhet='cm')

    # P6 nivå 2: x^(1/3) = 4
    Q(FI, 2, p(r'Lös ekvationen \(x^{1/3}=4\).'),
      [li(r'Upphöj båda leden till 3: \(\left(x^{1/3}\right)^3=x^{\frac13\cdot3}=x\)', mt(r'x=4^3=64')),
       li('Kontroll', mt(r'64^{1/3}=\sqrt[3]{64}=4'))],
      m('x=64'), r'Vilken exponent tar bort exponenten 1/3? Gör samma sak med båda leden.', 64, mr=False)

    # P7 nivå 2: kubformad tank rymmer 2 000 liter
    s7 = 2000 ** (1 / 3)
    assert abs(s7 - 12.599) < 1e-3
    Q(FI, 2, p('En kubformad vattentank rymmer 2 000 liter.') + p('Hur lång är tankens kant?'),
      [li('Liter till kubikdecimeter: 1 liter = 1 dm³', mt(r'V=2\,000\text{ dm}^3')),
       li(r'Kubens volym \(V=s^3\) ger tredjeroten', mt(r's=\sqrt[3]{2\,000}\approx12{,}60\text{ dm}')),
       li('Omvandla till meter', mt(r'12{,}60\text{ dm}=1{,}26\text{ m}'),
          p(r'Rimligt: en kub med kanten 1 m rymmer 1 000 liter, så kanten ska vara något längre än 1 m.'))],
      r'\(s\approx1{,}26\) m', 'Hur många dm³ är 2 000 liter? Ta sedan tredjeroten.', 1.26, tol=0.005, enhet='m', mr=True,
      kg='Svara i meter. Avrunda till två decimaler.', formaga=('modellering', 'procedur'))

    # P8 nivå 2: 5x^4 - 80 = 0
    Q(FS, 2, p(r'Lös ekvationen \(5x^4-80=0\).'),
      [li('Isolera potensen', al(r'5x^4=80', r'x^4=16')),
       li(r'Jämn exponent: \(x^4=16\) ger \(x=\pm\sqrt[4]{16}\)', mt(r'x=\pm2')),
       li('Kontroll', mt(r'5\cdot(\pm2)^4-80=5\cdot16-80=0'))],
      m(r'x=2\ \text{eller}\ x=-2'), 'Flytta 80 och dela med 5 först. Glöm inte den negativa lösningen.', [-2, 2], mr=False,
      mangd='x', kg='Skriv en lösning i varje svarsfält. Ordningen spelar ingen roll.')

    # P9 nivå 2: befolkning 40 000 till 52 000 på 6 år
    a9 = 1.3 ** (1 / 6)
    assert abs(a9 - 1.0447) < 1e-4
    Q(FI, 2, p('Antalet invånare i en stad ökade från 40 000 till 52 000 på 6 år. Ökningen var lika många procent varje år.')
      + p('Hur många procent ökade antalet invånare per år?'),
      [li(r'Förändringsfaktor \(a\) per år: sex år ger \(a^6\)', al(r'40\,000\cdot a^6=52\,000', r'a^6=1{,}3')),
       li(r'Ta sjätteroten, eller upphöj till \(\tfrac16\)', mt(r'a=1{,}3^{1/6}\approx1{,}0447')),
       li('Faktorn 1,0447 betyder en ökning med 4,5 %',
          p('Ökningen per år är mindre än 30 % / 6 = 5 %, eftersom varje års ökning räknas på det nya, större antalet.'))],
      r'\(4{,}5\ \%\) per år', 'Skriv en ekvation med förändringsfaktorn a. Hur många gånger multipliceras den?', 4.5,
      tol=0.05, enhet='%', kg='Avrunda till en decimal.', formaga=('modellering', 'procedur'))

    # P10 nivå 3: (3x + 1)^4 = 16
    Q(FS, 3, p(r'Lös ekvationen \((3x+1)^4=16\).'),
      [li(r'Jämn exponent: \(u^4=16\) ger \(u=\pm2\)', mt(r'3x+1=2\quad\text{eller}\quad3x+1=-2')),
       li('Lös båda ekvationerna', al(r'3x=1\quad\Rightarrow\quad x=\tfrac13', r'3x=-3\quad\Rightarrow\quad x=-1')),
       li('Kontroll', al(r'\left(3\cdot\tfrac13+1\right)^4=2^4=16', r'\left(3\cdot(-1)+1\right)^4=(-2)^4=16'))],
      m(r'x=\tfrac13\ \text{eller}\ x=-1'), 'Låt 3x + 1 vara ett enda tal. Vilka två tal upphöjda till 4 ger 16?', [1 / 3, -1],
      mr=False, mangd='x', kg='Svara exakt. Skriv en lösning i varje svarsfält. Ordningen spelar ingen roll.')

    # P11 nivå 3: burk med höjden lika med diametern och volymen 1 liter
    r11 = (1000 / (2 * math.pi)) ** (1 / 3)
    d11 = 2 * r11
    assert abs(d11 - 10.84) < 0.01
    Q(FI, 3, p('En cylinderformad burk har höjden lika med diametern. Burken rymmer 1 liter.')
      + p('Hur stor är burkens diameter?'),
      [li(r'Cylinderns volym: \(V=\pi r^2h\) med \(h=2r\)', mt(r'V=\pi r^2\cdot2r=2\pi r^3')),
       li('1 liter = 1 000 cm³', al(r'2\pi r^3=1\,000', r'r^3=\frac{1\,000}{2\pi}\approx159{,}2')),
       li('Ta tredjeroten', mt(r'r=\sqrt[3]{159{,}2}\approx' + H.tx(r11, 2) + r'\text{ cm}')),
       li('Diametern är dubbla radien', mt(r'd=2r\approx' + H.tx(d11, 1) + r'\text{ cm}'))],
      r'\(d\approx10{,}8\) cm', 'Skriv volymen med bara r genom att ersätta h med 2r. Räkna i cm³.', 10.8, tol=0.05,
      enhet='cm', kg='Avrunda till en decimal.', formaga=('modellering', 'problemlösning'))

    # P12 nivå 3: för vilket a har x^4 = a exakt en lösning
    Q(FS, 3, p(r'Ekvationen \(x^4=a\) har olika många reella lösningar beroende på talet \(a\).')
      + p(r'För vilket värde på \(a\) har ekvationen exakt en reell lösning?'),
      [li(r'\(a>0\): två lösningar', p(r'\(x=\sqrt[4]{a}\) och \(x=-\sqrt[4]{a}\) är två olika tal.')),
       li(r'\(a<0\): inga lösningar', p(r'\(x^4\) är aldrig negativt, eftersom exponenten är jämn.')),
       li(r'\(a=0\): bara \(x=0\)', mt(r'x^4=0\quad\Rightarrow\quad x=0'),
          p(r'Då sammanfaller \(\sqrt[4]{a}\) och \(-\sqrt[4]{a}\), och det finns bara en lösning.'))],
      m('a=0'), 'Pröva ett positivt, ett negativt och ett tredje slags tal för a. Hur många lösningar ger vart och ett?', 0,
      mr=False, formaga=('resonemang', 'begrepp'))
    return U


def main():
    src2, bank2 = H.las('uppgifterma2.js')
    nya2 = [O.rutnat(q) for q in O.numrera(bank2, 2, potens())]
    src3, bank3 = H.las('uppgiftermato1.js')
    nya3 = [O.rutnat(q) for q in O.numrera(bank3, 3, derivgraf())]
    for q in nya2 + nya3:
        assert '#d7e0e7' not in json.dumps(q), q['id']
    print(json.dumps({'uppgifterma2.js': [q['id'] for q in nya2], 'uppgiftermato1.js': [q['id'] for q in nya3]}))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgifterma2.js', src2, nya2)
        H.lagg_till('uppgiftermato1.js', src3, nya3)
        print('skrivet')


if __name__ == '__main__':
    main()
