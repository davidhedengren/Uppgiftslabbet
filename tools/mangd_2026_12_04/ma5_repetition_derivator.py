"""Ma5, Repetition derivator. Tio uppgifter på träningsnivå 1–2 (2026-12-05).

Området hade mest ”Funktionen f ges av … Bestäm …”. Här: kedjeregeln för ett te som svalnar, produktregeln i en
punkt, tangenten till \\(y=\\sqrt x\\) med figur, kvotregeln för en läkemedelskoncentration, en lokal maximipunkt
avläst ur grafen till \\(f'\\), rätt derivata bland alternativ (flerval), kedjeregeln ur en tabell, störst vinst
för ett sågverk, när två bakteriekulturer är lika stora (numerisk lösning med figur) och hur snabbt ett träd växer
enligt en logistisk modell (digitalt verktyg).
"""
import math

from .figurer import BLA, INK, ROD, graf, text
from .hjalp import Alt, M, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermatf1.js', 3, None, 'repetition_derivator'
DIG = 'Derivata och ekvationer med digitala verktyg'
REG = 'Deriveringsregler med grafer och tabeller'
KEDJA = 'Kedjeregeln: \\(D\\,f(g(x))=f\'(g(x))\\cdot g\'(x)\\)'
PROD = 'Produktregeln: \\(D\\,(uv)=u\'v+uv\'\\)'
KVOT = 'Kvotregeln: \\(D\\left(\\dfrac uv\\right)=\\dfrac{u\'v-uv\'}{v^2}\\)'

# ------------------------------------------------------------------ kontroller
TE = -3.5 * math.exp(-0.5)
nara(TE, -2.1229, 1e-4)


def trad(t):
    return 25 / (1 + 9 * math.exp(-0.3 * t))


TRAD = 67.5 * math.exp(-1.5) / (1 + 9 * math.exp(-1.5)) ** 2
nara(TRAD, (trad(5 + 1e-6) - trad(5 - 1e-6)) / 2e-6, 1e-6)


def bakt(t):
    return math.exp(0.5 * t) - t - 3


a, b = 2.0, 6.0
for _ in range(80):
    m = (a + b) / 2
    a, b = (a, m) if bakt(a) * bakt(m) <= 0 else (m, b)
BAKT = (a + b) / 2
nara(BAKT, 3.8479, 1e-4)


def vinst(x):
    return -0.01 * x ** 3 + 0.6 * x ** 2 + 63 * x - 500


nara(-0.03 * 70 ** 2 + 1.2 * 70 + 63, 0)
assert vinst(70) > max(vinst(69.9), vinst(70.1), vinst(0), vinst(120))
nara(vinst(70), 3420)
nara((40 - 10 * 1 ** 2) / (1 ** 2 + 4) ** 2, 1.2)
nara(math.log(math.e) + 1, 2)
# Tabellen i kedjeregeluppgiften: g(1) = 3, g'(1) = 2, f'(3) = −4.
F_DER = {1: 1, 2: 3, 3: -4}
G, G_DER = {1: 3, 2: 1, 3: 2}, {1: 2, 2: -1, 3: 6}
assert F_DER[G[1]] * G_DER[1] == -8


def fprim(x):
    return -0.5 * (x - 1) * (x - 4)


assert fprim(0.5) < 0 < fprim(2) and fprim(5) < 0


# ------------------------------------------------------------------ figurer
def tabell_fg():
    rad = lambda namn, d: f'<tr><th scope="row">{namn}</th>' + ''.join(f'<td>{str(d[x]).replace("-", "−")}</td>' for x in (1, 2, 3)) + '</tr>'  # noqa: E731
    return ('<table class="data" style="width:100%;max-width:360px;text-align:center"><thead><tr><th scope="col">\\(x\\)</th>'
            '<th scope="col">1</th><th scope="col">2</th><th scope="col">3</th></tr></thead><tbody>'
            + rad("\\(f(x)\\)", {1: 5, 2: 0, 3: 2}) + rad("\\(f'(x)\\)", F_DER) + rad('\\(g(x)\\)', G) + rad("\\(g'(x)\\)", G_DER)
            + '</tbody></table>')


def fig_rot():
    def extra(X, Y):
        return (f'<circle cx="{X(4):.1f}" cy="{Y(2):.1f}" r="5" fill="{ROD}"/>' + text(X(4) + 4, Y(2) + 22, 'P = (4, 2)', 14, 'start', ROD, True)
                + text(X(8), Y(2.2), 'y = √x', 14, 'middle', BLA, True))
    return graf(380, 220, 0, 9.4, 0, 3.6, [(lambda x: math.sqrt(x), BLA)],
                [(k, str(k)) for k in range(1, 10)], [(1, '1'), (2, '2'), (3, '3')],
                etikett='Grafen till y = roten ur x för x från 0 till 9 och punkten P = (4, 2) på grafen.', extra=extra)


def fig_fprim():
    def kurva(x):
        y = fprim(x)
        return y if -2.95 <= y <= 1.6 else None

    def extra(X, Y):
        return text(X(4.4), Y(1.15), "y = f′(x)", 14, 'start', BLA, True)
    return graf(380, 240, 0, 6.4, -3.0, 1.8, [(kurva, BLA)],
                [(k, str(k)) for k in range(1, 7)], [(-2, '−2'), (-1, '−1'), (1, '1')],
                etikett="Grafen till derivatan f′. Den är en parabel som öppnar sig nedåt, skär x-axeln i x = 1 och x = 4 "
                        "och är positiv mellan dem. Högsta värdet är ungefär 1,1 vid x = 2,5.", extra=extra)


def fig_bakt():
    def ex(t):
        y = math.exp(0.5 * t)
        return y if y <= 12.5 else None

    def extra(X, Y):
        return (text(X(4.55), Y(11.2), 'N(t)', 14, 'end', BLA, True) + text(X(5.3), Y(7.0), 'L(t)', 14, 'middle', ROD, True))
    return graf(380, 240, 0, 5.8, 0, 13, [(ex, BLA), (lambda t: t + 3, ROD)],
                [(k, str(k)) for k in range(1, 6)], [(k, str(k)) for k in (2, 4, 6, 8, 10, 12)], xnamn='t', ynamn='tusen',
                etikett='Graferna till N(t) = e upphöjt till 0,5t, en kurva som växer allt snabbare, och den räta linjen L(t) = t + 3 '
                        'för t från 0 till 5,8. Linjen ligger först över kurvan, och kurvan går förbi linjen mellan t = 3 och t = 4.',
                extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('te som svalnar, kedjeregeln', REG,
      '<p>Ett te hälls upp i en kopp. Temperaturen i °C efter \\(t\\) minuter är</p><p>\\[T(t)=20+70e^{-0{,}05t}.\\]</p>'
      "<p>Bestäm \\(T'(10)\\).</p>",
      Num(TE, '°C/min', 0.006),
      [S('Derivatan av en exponentialfunktion: \\(D\\,e^{kt}=ke^{kt}\\)', M("T'(t)=70\\cdot(-0{,}05)e^{-0{,}05t}=-3{,}5e^{-0{,}05t}"),
         P('Konstanten 20 har derivatan 0.')),
       S('Sätt in \\(t=10\\)', M("T'(10)=-3{,}5e^{-0{,}5}\\approx-2{,}12")),
       S('Tolka tecknet och enheten', P('Efter 10 minuter sjunker temperaturen med ungefär 2,1 °C per minut.'))],
      "\\(T'(10)\\approx-2{,}12\\) °C/min. Temperaturen sjunker med ungefär 2,1 °C per minut efter 10 minuter.",
      'Vilken derivata har \\(e^{kt}\\)? Glöm inte att 20 är en konstant.', 1,
      None, raknare=True, formaga=('procedur', 'modellering'), kg='Svara i °C/min med två decimaler.'),
    U('produktregeln i x = e', REG,
      '<p>Bestäm lutningen för tangenten till kurvan \\(y=x\\ln x\\) i punkten där \\(x=e\\).</p>',
      Num(2),
      [S(PROD, M("u=x,\\ u'=1,\\qquad v=\\ln x,\\ v'=\\frac1x"), M("y'=1\\cdot\\ln x+x\\cdot\\frac1x=\\ln x+1")),
       S('Sätt in \\(x=e\\) och använd \\(\\ln e=1\\)', M("y'(e)=\\ln e+1=1+1=2"))],
      'Tangentens lutning är 2.', 'Funktionen är en produkt av \\(x\\) och \\(\\ln x\\).', 1,
      None, raknare=False, formaga=('procedur',)),
    U('tangenten till y = √x, med figur', REG,
      '<p>Figuren visar grafen till \\(y=\\sqrt x\\) och punkten \\(P=(4,\\,2)\\).</p>{FIG}<p>Bestäm ekvationen för tangenten i \\(P\\).</p>',
      Expr('y=x/4+1'),
      [S('Derivatan av en potens: \\(D\\,x^n=nx^{n-1}\\)', M("y=x^{1/2}\\ \\Rightarrow\\ y'=\\frac12x^{-1/2}=\\frac{1}{2\\sqrt x}")),
       S('Lutningen i \\(x=4\\)', M("k=y'(4)=\\frac{1}{2\\sqrt4}=\\frac14")),
       S('Räta linjens ekvation: \\(y=kx+m\\) genom \\((4,\\,2)\\)', M('2=\\frac14\\cdot4+m\\ \\Rightarrow\\ m=1'), M('y=\\frac x4+1')),
       S('Kontroll i figuren', P('Linjen skär \\(y\\)-axeln i 1 och går genom \\((4,\\,2)\\), där den nuddar grafen.'))],
      'Tangentens ekvation är \\(y=\\frac x4+1\\).', 'Skriv \\(\\sqrt x\\) som \\(x^{1/2}\\) och derivera.', 2,
      fig_rot(), raknare=False, formaga=('procedur',), kg='Skriv ekvationen som y = kx + m.'),
    U('läkemedelskoncentration, kvotregeln', REG,
      '<p>Koncentrationen av ett läkemedel i blodet \\(t\\) timmar efter en tablett är</p><p>\\[c(t)=\\frac{10t}{t^2+4}\\ \\text{mg/l}.\\]</p>'
      "<p>Bestäm \\(c'(1)\\).</p>",
      Num(1.2, 'mg/l per timme'),
      [S(KVOT, M("u=10t,\\ u'=10,\\qquad v=t^2+4,\\ v'=2t"),
         M("c'(t)=\\frac{10(t^2+4)-10t\\cdot2t}{(t^2+4)^2}"), M('=\\frac{40-10t^2}{(t^2+4)^2}')),
       S('Sätt in \\(t=1\\)', M("c'(1)=\\frac{40-10}{5^2}=\\frac{30}{25}=1{,}2")),
       S('Tolka', P('En timme efter tabletten ökar koncentrationen med ungefär 1,2 mg/l per timme.'))],
      "\\(c'(1)=1{,}2\\) mg/l per timme.", 'Funktionen är en kvot. Vad är \\(u\\) och vad är \\(v\\)?', 2,
      None, raknare=True, formaga=('procedur',), kg='Svara i mg/l per timme.'),
    U('maximipunkt ur grafen till derivatan', REG,
      "<p>Figuren visar grafen till derivatan \\(f'\\), inte till \\(f\\).</p>{FIG}<p>För vilket \\(x\\) har \\(f\\) en lokal maximipunkt?</p>",
      Num(4),
      [S("Lokal maximipunkt: \\(f'(x)=0\\) och \\(f'\\) byter tecken från \\(+\\) till \\(-\\)",
         P('I en maximipunkt slutar \\(f\\) att växa och börjar avta.')),
       S("Läs av var \\(f'\\) skär \\(x\\)-axeln", P("\\(f'(x)=0\\) för \\(x=1\\) och \\(x=4\\).")),
       S('Undersök tecknet runt nollställena', P("Vid \\(x=1\\) går \\(f'\\) från negativ till positiv. Det ger en minimipunkt."),
         P("Vid \\(x=4\\) går \\(f'\\) från positiv till negativ. Det ger en maximipunkt."),
         P("Det högsta värdet på \\(f'\\), vid \\(x=2{,}5\\), är där \\(f\\) växer snabbast. Det är ingen extrempunkt för \\(f\\)."))],
      '\\(f\\) har en lokal maximipunkt för \\(x=4\\).', "Var är \\(f'(x)=0\\), och hur byter \\(f'\\) tecken där?", 2,
      fig_fprim(), raknare=False, formaga=('begrepp', 'procedur')),
    U('rätt derivata till x·e^(2x)', REG,
      '<p>Vilket uttryck är derivatan av \\(f(x)=xe^{2x}\\)?</p>',
      Alt([('\\((1+2x)e^{2x}\\)', True, 'Produktregeln ger \\(1\\cdot e^{2x}+x\\cdot2e^{2x}\\).'),
           ('\\(2e^{2x}\\)', False, 'Det är derivatan av \\(e^{2x}\\) ensam. Faktorn \\(x\\) har glömts bort.'),
           ('\\(2xe^{2x}\\)', False, 'Här har bara den andra faktorn deriverats. Termen \\(1\\cdot e^{2x}\\) saknas.'),
           ('\\(e^{2x}+2x\\)', False, 'Faktorerna har deriverats var för sig och lagts ihop. Så fungerar inte produktregeln.')]),
      [S(PROD, M("u=x,\\ u'=1,\\qquad v=e^{2x},\\ v'=2e^{2x}")),
       S('Sätt ihop och bryt ut \\(e^{2x}\\)', M("f'(x)=1\\cdot e^{2x}+x\\cdot2e^{2x}"), M('=(1+2x)e^{2x}'))],
      "\\(f'(x)=(1+2x)e^{2x}\\).", 'Funktionen är en produkt. Derivera en faktor i taget.', 1,
      None, raknare=False, formaga=('procedur',)),
    U('kedjeregeln ur en tabell', REG,
      "<p>Tabellen visar några värden för funktionerna \\(f\\) och \\(g\\) och deras derivator.</p>{TAB}"
      "<p>Funktionen \\(h\\) är \\(h(x)=f\\big(g(x)\\big)\\). Bestäm \\(h'(1)\\).</p>",
      Num(-8),
      [S(KEDJA, M("h'(1)=f'\\big(g(1)\\big)\\cdot g'(1)")),
       S('Läs av \\(g(1)\\) och \\(g\'(1)\\) i tabellen', M("g(1)=3,\\qquad g'(1)=2")),
       S("Läs av \\(f'(3)\\) och multiplicera", M("f'(3)=-4"), M("h'(1)=-4\\cdot2=-8"))],
      "\\(h'(1)=-8\\).", "Den yttre derivatan ska tas i \\(g(1)\\), inte i 1.", 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('störst vinst för ett sågverk', DIG,
      '<p>Ett sågverk räknar med att vinsten i tusen kronor är</p><p>\\[V(x)=-0{,}01x^3+0{,}6x^2+63x-500\\]</p>'
      '<p>när det säljer \\(x\\) ton spån i månaden, där \\(0\\le x\\le120\\).</p><p>Hur många ton ska sågverket sälja för att få störst vinst?</p>',
      Num(70, 'ton'),
      [S("Störst vinst där \\(V'(x)=0\\)", M("V'(x)=-0{,}03x^2+1{,}2x+63")),
       S('Dela med \\(-0{,}03\\) för normalform \\(x^2+px+q=0\\)', M('x^2-40x-2100=0')),
       S('pq-formeln: \\(x=-\\frac p2\\pm\\sqrt{\\left(\\frac p2\\right)^2-q}\\)', M('x=20\\pm\\sqrt{400+2100}=20\\pm50'),
         P('\\(x=70\\) eller \\(x=-30\\). Bara \\(x=70\\) ligger i intervallet.')),
       S('Kontrollera att det är ett maximum', M("V''(x)=-0{,}06x+1{,}2,\\quad V''(70)=-3&lt;0"),
         P('Ändpunkterna ger mindre vinst: \\(V(0)=-500\\) och \\(V(120)=-1580\\), medan \\(V(70)=3420\\).')),
       S('Med digitalt verktyg', P('Rita \\(V\\) i GeoGebra för \\(0\\le x\\le120\\) och använd Extrempunkt. Toppen ligger i \\((70,\\,3420)\\).'))],
      'Sågverket ska sälja 70 ton i månaden.', "Var är \\(V'(x)=0\\)? Ett digitalt verktyg kan också hitta grafens högsta punkt.", 2,
      None, raknare=True, geogebra=True, formaga=('procedur', 'problemlösning'), kg='Svara i ton.'),
    U('när två bakteriekulturer är lika stora', DIG,
      '<p>Två bakteriekulturer växer i ett laboratorium. Efter \\(t\\) timmar innehåller den ena \\(N(t)=e^{0{,}5t}\\) tusen bakterier '
      'och den andra \\(L(t)=t+3\\) tusen bakterier.</p>{FIG}<p>Efter hur lång tid är de lika stora? Använd ett digitalt verktyg.</p>',
      Num(BAKT, 'h', 0.006),
      [S('Ställ upp ekvationen \\(N(t)=L(t)\\)', M('e^{0{,}5t}=t+3'),
         P('Ekvationen går inte att lösa exakt med logaritmer, eftersom \\(t\\) finns både i exponenten och utanför.')),
       S('Lös numeriskt med digitalt verktyg', P('Skriv in båda funktionerna i GeoGebra och använd Skärning för \\(t&gt;0\\).'),
         M('t\\approx3{,}85')),
       S('Kontroll', M('e^{0{,}5\\cdot3{,}85}\\approx6{,}85,\\qquad 3{,}85+3=6{,}85'),
         P('Det stämmer med figuren, där kurvan går förbi linjen mellan \\(t=3\\) och \\(t=4\\).'))],
      'De är lika stora efter ungefär 3,85 timmar.', 'Sätt \\(N(t)=L(t)\\) och låt verktyget hitta skärningspunkten.', 2,
      fig_bakt(), raknare=True, geogebra=True, formaga=('procedur', 'modellering'), kg='Svara i timmar med två decimaler.'),
    U('hur snabbt ett träd växer, logistisk modell', DIG,
      '<p>Höjden av ett träd \\(t\\) år efter planteringen beskrivs av</p><p>\\[h(t)=\\frac{25}{1+9e^{-0{,}3t}}\\ \\text{m}.\\]</p>'
      '<p>Hur snabbt växer trädet 5 år efter planteringen? Använd ett digitalt verktyg.</p>',
      Num(TRAD, 'm/år', 0.006),
      [S("Tillväxthastigheten är derivatan \\(h'(5)\\)", P("Skriv in \\(h(t)\\) i GeoGebra och beräkna \\(h'(5)\\), till exempel med kommandot h'(5)."),
         M("h'(5)\\approx1{,}66")),
       S(KEDJA.replace('Kedjeregeln', 'Kontroll med kedjeregeln'),
         P('Skriv \\(h(t)=25(1+9e^{-0{,}3t})^{-1}\\). Den inre derivatan är \\(-2{,}7e^{-0{,}3t}\\).'),
         M("h'(t)=\\frac{25\\cdot2{,}7e^{-0{,}3t}}{(1+9e^{-0{,}3t})^2}=\\frac{67{,}5e^{-0{,}3t}}{(1+9e^{-0{,}3t})^2}"),
         M("h'(5)=\\frac{67{,}5e^{-1{,}5}}{(1+9e^{-1{,}5})^2}\\approx1{,}66"))],
      'Trädet växer ungefär 1,66 m per år efter 5 år.', 'Hur snabbt något växer är derivatan. Låt verktyget räkna ut den.', 1,
      None, raknare=True, geogebra=True, formaga=('procedur', 'modellering'), kg='Svara i m/år med två decimaler.'),
]

# Tabellen i kedjeregeluppgiften läggs in i texten.
UPPG[6]['t'] = UPPG[6]['t'].replace('{TAB}', tabell_fg())
assert '{TAB}' not in UPPG[6]['t']
_ = INK
