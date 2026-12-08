"""Fy1, Fjädrar och Hookes lag (fjadrar). Tio uppgifter, sex på nivå 1 och fyra på nivå 2 (2026-12-08).

Området hade 52 kort på nivå 1–2 men bara 18 på nivå 1. De flesta räknade F = kx med en given fjäderkonstant. Här finns
en mätserie i en tabell, gränsen för Hookes lag i ett diagram, en stötdämparfjäder, tre fjädrar med samma vikt
(figur), fjäderkonstanten i N/cm omräknad till N/m, jämförelse av två fjädrar, en bungeelina, en fjäder som delas på
mitten, ett diagram över fjäderns längd mot kraften och en bil som vilar på fyra fjädrar. g = 9,82 m/s² som i övriga Fy1.
"""
from .figurer import BLA, GRON, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Flera, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'fjadrar'
VARDESIFFROR = 2
HOOKE = 'Hookes lag och fjäderkonstant'
SERIE = 'Fjädrar i serie och parallellt'
DIAGRAM = 'Fjäderdiagram, mätdata och kalibrering'
G = 9.82
GRA = '#4a5b6a'
NB = '\u00a0'

HOOKES = 'Hookes lag: \\(F=kx\\)'
BUNGEE = 70 * G / 140
BIL = 1200 * G / 4 / 25000


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def fjader(x, y0, y1, varv=8, bredd=12, farg=INK):
    """Lodrät fjäder som sicksack mellan y0 och y1."""
    steg = (y1 - y0 - 12) / (2 * varv)
    pts = [(x, y0), (x, y0 + 6)]
    for i in range(2 * varv):
        pts.append((x + (bredd if i % 2 == 0 else -bredd), y0 + 6 + steg * (i + 0.5)))
    pts += [(x, y1 - 6), (x, y1)]
    return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{farg}" stroke-width="2"/>'


# ------------------------------------------------------------------ figurer
def fig_tre():
    ut = linje((40, 30), (400, 30), INK, 4)
    for x, langd, namn, farg in ((110, 60, 'A', BLA), (220, 150, 'B', ROD), (330, 100, 'C', GRON)):
        ut += fjader(x, 30, 30 + langd, 7, 11, farg)
        ut += f'<rect x="{x - 18}" y="{30 + langd}" width="36" height="28" rx="3" fill="#dfe5ea" stroke="{INK}" stroke-width="1.8"/>'
        ut += text(x, 30 + langd + 19, '1 kg', 12, 'middle', INK, True) + text(x - 26, 30 + langd / 2 + 5, namn, 16, 'end', farg, True)
    return svg(420, 230, 'Tre fjädrar A, B och C hänger från samma bom med var sin vikt på 1 kilogram. De är lika långa '
                         'obelastade. Fjäder A är kortast med vikten, B är längst och C är mitt emellan.', ut)


def fig_grans():
    def F(x):
        return 4 * x if x <= 6 else 24 + 4 * (x - 6) - 0.75 * (x - 6) ** 2 if x <= 8.5 else None

    def extra(X, Y):
        return text(X(9.4), Y(0) + 38, 'x (cm)', 14, 'end') + text(X(0) + 8, Y(30) - 10, 'F (N)', 14, 'start')
    return morkt(graf(420, 280, 0, 9.4, 0, 30, [(F, BLA)],
                      [(v, str(v)) for v in (2, 4, 6, 8)], [(v, str(v)) for v in (5, 10, 15, 20, 25)],
                      xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Fjäderkraften F som funktion av förlängningen x. Grafen är en rät linje från origo till 24 '
                              'newton vid 6 centimeter. Efter 6 centimeter böjer grafen av och planar ut.'))


def fig_lf():
    def extra(X, Y):
        return text(X(6.4), Y(0) + 38, 'F (N)', 14, 'end') + text(X(0) + 8, Y(30) - 10, 'L (cm)', 14, 'start')
    return morkt(graf(420, 280, 0, 6.4, 0, 30, [(lambda f: 12 + 2 * f if f <= 6 else None, BLA)],
                      [(v, str(v)) for v in (1, 2, 3, 4, 5, 6)], [(v, str(v)) for v in (6, 12, 18, 24, 30)],
                      xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Fjäderns hela längd L som funktion av kraften F. Grafen är en rät linje från 12 centimeter '
                              'vid 0 newton till 24 centimeter vid 6 newton.'))


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    return [
    U('mätserie med vikter', DIAGRAM,
      '<p>Wilma hänger olika vikter i en fjäder och mäter förlängningen. Tabellen visar resultatet.</p>'
      + tabell(['Massa (g)', 'Förlängning (cm)'], [['100', '2,0'], ['200', '4,0'], ['300', '6,0']])
      + '<p>Hur mycket förlängs fjädern när en vikt med massan 500 g hänger i den?</p>',
      Num(10, 'cm', 0.1),
      [S(HOOKES + ', förlängningen är proportionell mot kraften', P('Tabellen visar att förlängningen ökar med 2,0 cm '
         'för varje 100 g.')),
       S('500 g är fem gånger 100 g', M('x=5\\cdot2{,}0\\ \\text{cm}=10\\ \\text{cm}'))],
      'Fjädern förlängs 10 cm.', 'Hur mycket förlängs fjädern för varje 100 g?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('när Hookes lag slutar gälla', DIAGRAM,
      '<p>En fjäder dras ut allt mer. Diagrammet visar fjäderkraften F som funktion av förlängningen x.</p>{FIG}'
      '<p>Upp till vilken förlängning gäller Hookes lag för fjädern?</p>',
      Num(6, 'cm', 0.06),
      [S(HOOKES, P('När Hookes lag gäller är kraften proportionell mot förlängningen. Grafen är då en rät linje genom '
         'origo.')),
       S('Läs av var linjen böjer av', P('Grafen är rak från origo fram till \\(x=6\\) cm och böjer sedan av. Där har '
         'fjädern dragits ut så mycket att den inte längre följer Hookes lag.'))],
      'Hookes lag gäller upp till förlängningen 6 cm.', 'Var slutar grafen att vara en rät linje?', 1,
      fig_grans(), raknare=False, formaga=('begrepp',)),
    U('stötdämparfjädern', HOOKE,
      f'<p>En fjäder i en bils hjulupphängning har fjäderkonstanten 30{NB}kN/m. När bilen kör över ett gupp trycks '
      'fjädern ihop 2,0 cm extra.</p><p>Hur mycket ökar kraften från fjädern?</p>',
      Num(600, 'N', 6),
      [givet('\\(k=30\\ \\text{kN/m}=30\\,000\\ \\text{N/m}\\), \\(x=2{,}0\\ \\text{cm}=0{,}020\\) m. Sökt: kraftökningen \\(F\\).'),
       S(HOOKES, M('F=30\\,000\\ \\text{N/m}\\cdot0{,}020\\ \\text{m}=600\\ \\text{N}'))],
      'Kraften från fjädern ökar med 600 N.', 'Gör om kN/m till N/m och cm till m.', 1,
      None, formaga=('procedur',)),
    U('tre fjädrar med samma vikt', HOOKE,
      '<p>Tre fjädrar som är lika långa obelastade har fått var sin vikt med massan 1 kg.</p>{FIG}'
      '<p>Vilken av fjädrarna har störst fjäderkonstant?</p>',
      Alt([('Fjäder A', True, 'Den förlängs minst av samma kraft och är därför styvast.'),
           ('Fjäder B', False, 'B förlängs mest. Den är mjukast och har minst fjäderkonstant.'),
           ('Fjäder C', False, 'C förlängs mer än A, så den är mindre styv än A.'),
           ('Alla har samma fjäderkonstant', False, 'Samma kraft ger olika förlängning, så fjäderkonstanterna är olika.')]),
      [S('Hookes lag: \\(k=\\dfrac{F}{x}\\)', P(f'Alla fjädrar dras med samma kraft, tyngden av 1{NB}kg.')),
       S('Minst förlängning ger störst \\(k\\)', P('När \\(F\\) är densamma blir \\(k\\) störst där \\(x\\) är minst. '
         'Fjäder A förlängs minst.'))],
      'Fjäder A har störst fjäderkonstant.', 'Vilken fjäder förlängs minst av samma kraft?', 1,
      fig_tre(), raknare=False, formaga=('begrepp',)),
    U('fjäderkonstant i N/cm', HOOKE,
      '<p>På en förpackning med fjädrar står det att fjäderkonstanten är 0,25 N/cm.</p>'
      '<p>Hur stor är fjäderkonstanten i N/m?</p>',
      Num(25, 'N/m', 0.25),
      [S('Fjäderkonstant: \\(k=\\dfrac{F}{x}\\), kraft per förlängning', P('0,25 N/cm betyder att kraften 0,25 N förlänger fjädern 1 cm.')),
       S('En meter är 100 cm', P('För att förlänga fjädern 1 m, alltså 100 cm, behövs 100 gånger så stor kraft.'),
         M('k=0{,}25\\cdot100\\ \\text{N/m}=25\\ \\text{N/m}'))],
      'Fjäderkonstanten är 25 N/m.', 'Hur stor kraft behövs för att förlänga fjädern 100 cm?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('två fjädrar med samma kraft', HOOKE,
      '<p>Två fjädrar, A och B, dras med samma kraft. Fjäder A förlängs 3,0 cm och fjäder B förlängs 6,0 cm.</p>'
      '<p>Hur många gånger större är fjäderkonstanten för A än för B?</p>',
      Num(2, None, 0.02),
      [S('Hookes lag: \\(k=\\dfrac{F}{x}\\)', P('Med samma kraft \\(F\\) är fjäderkonstanten omvänt proportionell mot '
         'förlängningen.')),
       S('Jämför', M('\\dfrac{k_A}{k_B}=\\dfrac{F/3{,}0}{F/6{,}0}=\\dfrac{6{,}0}{3{,}0}=2'))],
      'Fjäderkonstanten för A är 2 gånger så stor som för B.', 'Vilken av fjädrarna är styvast?', 1,
      None, raknare=False, formaga=('procedur', 'begrepp'), kg='Svara med ett tal.'),
    U('bungeelinan', HOOKE,
      '<p>Efter ett bungeehopp hänger Kim stilla i linan. Kim väger 70 kg, och linan fungerar som en fjäder med '
      'fjäderkonstanten 140 N/m.</p><p>Hur mycket är linan förlängd?</p>',
      Num(BUNGEE, 'm', BUNGEE * 0.01),
      [givet('\\(m=70\\) kg, \\(k=140\\) N/m, \\(g=9{,}82\\ \\text{m/s}^2\\). Kim hänger stilla. Sökt: förlängningen \\(x\\).'),
       S('Jämvikt: \\(kx=mg\\)', P('Linans kraft uppåt är lika stor som tyngdkraften.'),
         M('mg=70\\cdot9{,}82\\ \\text{N}\\approx687\\ \\text{N}')),
       S('Lös ut förlängningen: \\(x=\\dfrac{mg}{k}\\)', M('x=\\dfrac{687\\ \\text{N}}{140\\ \\text{N/m}}\\approx4{,}9\\ \\text{m}'))],
      'Linan är förlängd ungefär 4,9 m.', 'Hur stor kraft måste linan dra uppåt med?', 2,
      None, formaga=('procedur', 'modellering')),
    U('fjädern som delas på mitten', SERIE,
      '<p>En fjäder har fjäderkonstanten 200 N/m. Den klipps av på mitten, så att det blir två lika långa fjädrar.</p>'
      '<p>Hur stor är fjäderkonstanten för en av halvorna?</p>',
      Num(400, 'N/m', 4),
      [S('Hela fjädern är två halvor i serie', P('När hela fjädern dras med kraften \\(F\\) dras varje halva med samma '
         'kraft, och varje halva förlängs halva sträckan.')),
       S('Hookes lag: \\(k=\\dfrac{F}{x}\\)', P('Samma kraft ger halva förlängningen, så fjäderkonstanten blir dubbelt så stor.'),
         M('k_{\\text{halva}}=2\\cdot200\\ \\text{N/m}=400\\ \\text{N/m}'))],
      'En halva har fjäderkonstanten 400 N/m.', 'Hur mycket förlängs en halva när hela fjädern förlängs 2 cm?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('fjäderns längd mot kraften', DIAGRAM,
      '<p>Diagrammet visar en fjäders hela längd L när den dras med olika stor kraft F.</p>{FIG}'
      '<p>Hur lång är fjädern obelastad, och hur stor är fjäderkonstanten?</p>',
      Flera([Num(12, 'cm', 0.12), Num(50, 'N/m', 0.5)], ['obelastad längd', 'fjäderkonstant']),
      [S('Obelastad längd', P('Utan kraft, \\(F=0\\), är längden 12 cm. Det är där grafen skär den lodräta axeln.')),
       S('Förlängning vid 6 N', M('x=24\\ \\text{cm}-12\\ \\text{cm}=12\\ \\text{cm}=0{,}12\\ \\text{m}')),
       S('Hookes lag: \\(k=\\dfrac{F}{x}\\)', M('k=\\dfrac{6\\ \\text{N}}{0{,}12\\ \\text{m}}=50\\ \\text{N/m}'))],
      'Fjädern är 12 cm obelastad och har fjäderkonstanten 50 N/m.', 'Grafen visar hela längden, inte förlängningen.', 2,
      fig_lf(), raknare=False, formaga=('procedur', 'begrepp')),
    U('bilen på fyra fjädrar', SERIE,
      f'<p>En bil med massan 1{NB}200{NB}kg står på plan mark. Tyngden fördelas lika på fyra fjädrar, en vid varje hjul. '
      f'Varje fjäder har fjäderkonstanten 25{NB}kN/m.</p><p>Hur mycket är varje fjäder hoptryckt?</p>',
      Num(BIL, 'm', BIL * 0.01),
      [givet('\\(m=1\\,200\\) kg, fyra fjädrar med \\(k=25\\,000\\) N/m, \\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: hoptryckningen \\(x\\).'),
       S('Kraften på en fjäder', M('F=\\dfrac{mg}{4}=\\dfrac{1\\,200\\cdot9{,}82}{4}\\ \\text{N}\\approx2\\,950\\ \\text{N}')),
       S('Hookes lag: \\(x=\\dfrac{F}{k}\\)', M('x=\\dfrac{2\\,950\\ \\text{N}}{25\\,000\\ \\text{N/m}}\\approx0{,}12\\ \\text{m}'))],
      'Varje fjäder är hoptryckt ungefär 0,12 m.', 'Hur stor del av bilens tyngd bär en fjäder?', 2,
      None, formaga=('procedur', 'modellering')),
    ]


UPPG = uppgifter()
