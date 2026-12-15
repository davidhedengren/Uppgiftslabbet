"""Fy2, Kaströrelse i elektriska fält. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Fyra i familjen ”Laddningar som accelereras och böjs av i elektriska fält”: rörelseenergin i eV för en
aluminiumjon (+3e) efter 800 V, protonens acceleration mellan plattor med 200 V och 2,0 cm, spänningen som stoppar
en elektron med farten 5,0·10⁶ m/s och farten för en elektron som dras 2,0 cm i ett fält på 5,0 kV/m.
Sex i familjen ”Banor och samband i elektriska fält”: vilken platta som är positiv när banan böjs nedåt (flerval),
vilken storhet som är oförändrad mellan plattorna (flerval), farten vinkelrätt mot plattorna efter given tid,
vinkeln när elektronen lämnar plattorna, elektron och proton genom samma spänning (flerval) och antalet extra
elektroner på ett svävande plastkorn.
Inga konstanter i texten; svaren avrundas till samma två värdesiffror med e = 1,602 eller 1,60·10⁻¹⁹ C,
mₑ = 9,109 eller 9,11·10⁻³¹ kg, mₚ = 1,673 eller 1,67·10⁻²⁷ kg och g = 9,81 eller 9,82 m/s².
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, pil
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 3, None, 'kast_elfalt'
VARDESIFFROR = 2
ACC = 'Laddningar som accelereras och böjs av i elektriska fält'
BANA = 'Banor och samband i elektriska fält'
GRA = '#9aa9b6'
BRUN = '#8a6a3a'


def tva(x):
    return float(f'{x:.2g}')


for e in (1.602e-19, 1.60e-19):
    for mp in (1.673e-27, 1.67e-27):
        assert tva(e * 1.0e4 / mp) == 9.6e11
    for me in (9.109e-31, 9.11e-31):
        assert tva(me * 5.0e6 ** 2 / (2 * e)) == 71
        assert tva(math.sqrt(2 * e * 5.0e3 * 0.020 / me)) == 5.9e6
    for g in (9.81, 9.82):
        assert round(4.9e-15 * g / 1.5e5 / e) == 2 and abs(4.9e-15 * g / 1.5e5 / e - 2) < 0.02
assert tva(math.degrees(math.atan(4.0e6 / 2.0e7))) == 11
A_P = 1.602e-19 * 1.0e4 / 1.673e-27
U_STOPP = 9.109e-31 * 5.0e6 ** 2 / (2 * 1.602e-19)
V_YTA = math.sqrt(2 * 1.602e-19 * 100 / 9.109e-31)
VINKEL = math.degrees(math.atan(0.2))

ARB = 'Fältets arbete blir rörelseenergi: \\(E_k=QU\\)'
EUD = 'Homogent fält: \\(E=\\dfrac Ud\\)'


# ------------------------------------------------------------------ figurer
def laddning(x, y, r, farg, tecken):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{farg}"/>' + text(x, y + 4, tecken, 12, fill='#ffffff', bold=True)


def plattor(y1, y2, x1, x2, ovre='+', undre='−', vanster=False):
    """Två horisontella plattor. Tecknen står vid högra änden, eller vid vänstra om vanster=True."""
    xs, ank = (x1 - 12, 'end') if vanster else (x2 + 12, 'start')
    farg = {'+': ROD, '−': BLA, '?': INK}
    ut = linje((x1, y1), (x2, y1), INK, 5) + linje((x1, y2), (x2, y2), INK, 5)
    if ovre:
        ut += text(xs, y1 + 6, ovre, 18, ank, farg[ovre], True)
    if undre:
        ut += text(xs, y2 + 6, undre, 18, ank, farg[undre], True)
    return ut


def bana(x0, y0, x1, x2, y_ut, x_slut, farg=BLA):
    """Rak in till x1, parabel mellan plattorna till (x2, y_ut), sedan rak tangent till x_slut med pilspets."""
    k = (y_ut - y0) / (x2 - x1) ** 2
    pkt = [(x0, y0), (x1, y0)] + [(x1 + (x2 - x1) * i / 30, y0 + k * ((x2 - x1) * i / 30) ** 2) for i in range(1, 31)]
    lut = 2 * k * (x2 - x1)
    slut = (x_slut, y_ut + lut * (x_slut - x2))
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pkt) + f' L{slut[0]:.1f} {slut[1]:.1f}'
    a = math.atan2(slut[1] - pkt[-1][1], slut[0] - pkt[-1][0])
    h1 = (slut[0] - 10 * math.cos(a - 0.4), slut[1] - 10 * math.sin(a - 0.4))
    h2 = (slut[0] - 10 * math.cos(a + 0.4), slut[1] - 10 * math.sin(a + 0.4))
    return (f'<path d="{d}" fill="none" stroke="{farg}" stroke-width="2" stroke-dasharray="6 4"/>'
            + f'<path d="M{h1[0]:.1f} {h1[1]:.1f} L{slut[0]:.1f} {slut[1]:.1f} L{h2[0]:.1f} {h2[1]:.1f}" fill="none" stroke="{farg}" stroke-width="2"/>')


def mattlod(x, y1, y2, s):
    return (linje((x, y1), (x, y2), INK, 1.4) + linje((x - 6, y1), (x + 6, y1), INK, 1.4) + linje((x - 6, y2), (x + 6, y2), INK, 1.4)
            + text(x - 8, (y1 + y2) / 2 + 5, s, 13, 'end', INK))


def fig_jon():
    inre = (linje((100, 45), (100, 165), INK, 5) + linje((280, 45), (280, 98), INK, 5) + linje((280, 112), (280, 165), INK, 5)
            + text(100, 35, '+', 18, fill=ROD, bold=True) + text(280, 35, '−', 18, fill=BLA, bold=True)
            + laddning(118, 105, 9, ROD, '') + pil((131, 105), (350, 105), ROD, 1.6) + text(124, 138, 'Al³⁺', 15, 'start', ROD, True)
            + text(190, 186, 'U = 800 V', 15, fill=INK, bold=True))
    return svg(420, 200, 'En aluminiumjon med laddningen plus tre e accelereras från stillastående mellan två plattor med spänningen 800 volt.', inre)


def fig_proton():
    inre = (plattor(50, 150, 90, 330) + mattlod(70, 50, 150, '2,0 cm') + laddning(210, 72, 12, ROD, '+')
            + pil((210, 86), (210, 132), ROD, 2) + text(222, 116, 'a = ?', 15, 'start', ROD, True)
            + text(210, 182, 'U = 200 V', 15, fill=INK, bold=True))
    return svg(420, 195, 'En proton mellan två horisontella plattor som är 2,0 centimeter från varandra och har spänningen 200 volt. Protonen accelereras nedåt mot den negativa plattan.', inre)


def fig_nedat():
    inre = (plattor(45, 165, 110, 330, '?', '?', vanster=True) + bana(40, 105, 110, 330, 150, 392)
            + laddning(40, 105, 8, BLA, '') + text(40, 90, 'e⁻', 15, fill=BLA, bold=True))
    return svg(420, 200, 'En elektron skjuts in mitt mellan två horisontella plattor och böjs av nedåt. Plattornas tecken är okända.', inre)


def fig_inut():
    inre = (plattor(50, 170, 80, 330) + bana(30, 110, 80, 330, 80, 392)
            + laddning(30, 110, 8, BLA, '') + text(30, 95, 'in', 14, fill=BLA, bold=True) + text(384, 54, 'ut', 14, fill=BLA, bold=True))
    return svg(420, 195, 'En elektron skjuts in mitt mellan två horisontella plattor, där den övre är positiv. Banan böjs uppåt och elektronen lämnar plattorna snett uppåt.', inre)


def fig_tid():
    inre = (plattor(60, 180, 70, 340, vanster=True) + bana(20, 120, 70, 340, 90, 372)
            + laddning(20, 120, 8, BLA, '') + pil((230, 112), (230, 76), INK, 2) + text(240, 96, 'a', 16, 'start', INK, True)
            + pil((372, 86), (372, 44), ROD, 2) + text(372, 32, 'v⊥ = ?', 14, fill=ROD, bold=True))
    return svg(420, 205, 'En elektron böjs av uppåt mellan två horisontella plattor. Accelerationen är riktad uppåt, och den sökta farten vinkelrätt mot plattorna är markerad där elektronen lämnar plattorna.', inre)


def fig_vinkel():
    ox, oy, vx, vy = 245, 150, 120, 50
    inre = (plattor(50, 170, 50, 190, vanster=True) + bana(18, 110, 50, 190, 80, 222)
            + laddning(18, 110, 7, BLA, '')
            + pil((ox, oy), (ox + vx, oy), INK, 2) + pil((ox + vx, oy), (ox + vx, oy - vy), INK, 2) + pil((ox, oy), (ox + vx, oy - vy), BLA, 2.4)
            + f'<path d="M{ox + 34:.1f} {oy:.1f} A34 34 0 0 0 {ox + 34 * math.cos(math.atan(vy / vx)):.1f} {oy - 34 * math.sin(math.atan(vy / vx)):.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
            + text(ox + 56, oy - 5, 'θ', 13, 'start', INK, True) + text(ox + 50, oy - 34, 'v', 15, 'end', BLA, True)
            + text(ox + vx / 2, oy + 22, '2,0 · 10⁷ m/s', 13, fill=INK) + text(ox + vx + 8, oy - vy / 2 + 5, '4,0 · 10⁶ m/s', 13, 'start', INK)
            + text(ox + 60, 188, '(inte skalenligt)', 12, fill=INK))
    return svg(460, 200, 'En elektron lämnar två plattor snett uppåt. Hastigheten delas upp i 2,0 gånger tio upphöjt till sju meter per sekund parallellt med plattorna och 4,0 gånger tio upphöjt till sex meter per sekund vinkelrätt mot dem.', inre)


def fig_par():
    def panel(dx, namn, farg, tecken, start_vanster):
        x1, x2 = dx + 50, dx + 170
        xs = x1 + 18 if start_vanster else x2 - 18
        return (linje((x1, 50), (x1, 140), INK, 5) + linje((x2, 50), (x2, 140), INK, 5)
                + text(x1, 40, '−', 18, fill=BLA, bold=True) + text(x2, 40, '+', 18, fill=ROD, bold=True)
                + laddning(xs, 95, 12, farg, tecken) + pil((xs + (16 if start_vanster else -16), 95), (xs + (64 if start_vanster else -64), 95), farg, 1.6)
                + text((x1 + x2) / 2, 125, namn, 13, fill=farg, bold=True) + text((x1 + x2) / 2, 170, 'U', 15, fill=INK, bold=True))
    inre = panel(0, 'elektron', BLA, '', True) + panel(200, 'proton', ROD, '+', False)
    return svg(420, 185, 'Till vänster accelereras en elektron från den negativa plattan mot den positiva. Till höger accelereras en proton från den positiva plattan mot den negativa. Spänningen U är lika stor i båda fallen.', inre)


def fig_broms():
    inre = (linje((180, 45), (180, 98), INK, 5) + linje((180, 112), (180, 165), INK, 5) + linje((350, 45), (350, 165), INK, 5)
            + text(180, 35, '+', 18, fill=ROD, bold=True) + text(350, 35, '−', 18, fill=BLA, bold=True)
            + laddning(90, 105, 8, BLA, '') + pil((102, 105), (220, 105), BLA, 2) + text(30, 80, 'v = 5,0 · 10⁶ m/s', 13, 'start', BLA, True)
            + text(265, 190, 'U = ?', 15, fill=INK, bold=True))
    return svg(420, 205, 'En elektron med farten 5,0 gånger tio upphöjt till sex meter per sekund kommer in genom ett hål i den positiva plattan och rör sig mot den negativa plattan.', inre)


def fig_yta():
    inre = (plattor(50, 160, 90, 330) + ''.join(pil((x, 58), (x, 150), GRA, 1.4) for x in (120, 300))
            + text(128, 112, 'E', 15, 'start', INK, True) + mattlod(70, 50, 160, '2,0 cm')
            + laddning(210, 150, 7, BLA, '') + pil((210, 140), (210, 66), BLA, 2) + text(222, 86, 'v = ?', 14, 'start', BLA, True)
            + text(210, 186, 'E = 5,0 kV/m', 14, fill=INK, bold=True))
    return svg(420, 200, 'En elektron startar från stillastående vid den negativa plattan och dras 2,0 centimeter mot den positiva plattan. Fältet mellan plattorna är 5,0 kilovolt per meter.', inre)


def fig_svava():
    inre = (plattor(45, 165, 90, 330) + f'<circle cx="210" cy="105" r="7" fill="{BRUN}"/>'
            + pil((210, 96), (210, 58), ROD, 2) + text(220, 74, 'F', 15, 'start', ROD, True)
            + pil((210, 114), (210, 152), INK, 2) + text(220, 144, 'mg', 15, 'start', INK, True)
            + text(210, 192, 'E = 1,5 · 10⁵ V/m', 14, fill=INK, bold=True))
    return svg(420, 205, 'Ett laddat plastkorn svävar stilla mellan två horisontella plattor. Den elektriska kraften uppåt är lika stor som tyngdkraften nedåt.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('rörelseenergin för en aluminiumjon', ACC,
      '<p>En aluminiumjon har laddningen \\(+3e\\). Den startar från stillastående och accelereras mellan två plattor med spänningen 800 V.</p>{FIG}'
      '<p>Hur stor rörelseenergi får jonen, uttryckt i elektronvolt?</p>',
      Num(2400, 'eV', 0),
      [givet('\\(Q=+3e\\), \\(U=800\\) V, startfart 0. Sökt: rörelseenergin \\(E_k\\) i eV.'),
       S(ARB, P('En laddning \\(e\\) som går igenom 1 V får 1 eV. Laddningen \\(3e\\) får därför 3 eV per volt.'),
         M('E_k=3e\\cdot800\\ \\text{V}=2\\,400\\ \\text{eV}'))],
      'Jonen får rörelseenergin 2 400 eV (2,4 keV).', 'Hur många elektronvolt får laddningen e för varje volt? Jonen har tre sådana laddningar.', 1,
      fig_jon(), formaga=('procedur',)),
    U('protonens acceleration mellan plattor', ACC,
      '<p>Två horisontella plattor är 2,0 cm från varandra och har spänningen 200 V. En proton befinner sig mellan plattorna.</p>{FIG}'
      '<p>Hur stor acceleration får protonen?</p>',
      Num(A_P, 'm/s²', 0.001e11),
      [givet('\\(U=200\\) V, \\(d=0{,}020\\) m. Protonens laddning \\(e=1{,}602\\cdot10^{-19}\\) C och massa \\(m=1{,}673\\cdot10^{-27}\\) kg. Sökt: accelerationen \\(a\\).'),
       S(EUD, M('E=\\frac{200\\ \\text{V}}{0{,}020\\ \\text{m}}=1{,}0\\cdot10^4\\ \\text{V/m}')),
       S('Newtons andra lag med den elektriska kraften: \\(eE=ma\\)', P('Tyngdkraften är försumbar jämfört med den elektriska kraften.'), M('a=\\frac{eE}{m}')),
       S('Sätt in protonens laddning och massa', M('a=\\frac{1{,}602\\cdot10^{-19}\\cdot1{,}0\\cdot10^4}{1{,}673\\cdot10^{-27}}\\ \\text{m/s}^2'),
         M('a\\approx9{,}6\\cdot10^{11}\\ \\text{m/s}^2'))],
      'Protonen får accelerationen ungefär \\(9{,}6\\cdot10^{11}\\) m/s².', 'Bestäm först fältstyrkan mellan plattorna. Vilken kraft verkar då på protonen?', 2,
      fig_proton(), formaga=('procedur',)),
    U('spänningen som stoppar en elektron', ACC,
      '<p>En elektron kommer in genom ett litet hål i en positiv platta med farten \\(5{,}0\\cdot10^6\\) m/s. Den rör sig rakt mot en negativ platta '
      'och bromsas av fältet mellan plattorna.</p>{FIG}'
      '<p>Hur stor måste spänningen mellan plattorna minst vara för att elektronen ska stanna innan den når den negativa plattan?</p>',
      Num(U_STOPP, 'V', 0.01),
      [givet('\\(v=5{,}0\\cdot10^6\\) m/s, slutfart 0. Elektronens laddning \\(e=1{,}602\\cdot10^{-19}\\) C och massa \\(m=9{,}109\\cdot10^{-31}\\) kg. Sökt: spänningen \\(U\\).'),
       S('Hela rörelseenergin ska tas upp av fältet: \\(eU=\\dfrac{mv^2}{2}\\)', P('Elektronen stannar precis vid den negativa plattan när fältets arbete är lika stort som rörelseenergin.'),
         M('U=\\frac{mv^2}{2e}')),
       S('Sätt in elektronens massa, laddning och fart', M('U=\\frac{9{,}109\\cdot10^{-31}\\cdot(5{,}0\\cdot10^6)^2}{2\\cdot1{,}602\\cdot10^{-19}}\\ \\text{V}'),
         M('U\\approx71\\ \\text{V}'))],
      'Spänningen måste vara minst ungefär 71 V.', 'Hur stor rörelseenergi har elektronen? Hur stort arbete gör fältet på elektronen mellan plattorna?', 2,
      fig_broms(), formaga=('procedur',)),
    U('farten efter 2,0 cm i ett fält på 5,0 kV/m', ACC,
      '<p>En elektron startar från stillastående vid den negativa plattan och dras mot den positiva plattan 2,0 cm bort. Fältet mellan plattorna '
      'är homogent med fältstyrkan 5,0 kV/m.</p>{FIG}<p>Hur stor fart har elektronen när den når den positiva plattan?</p>',
      Num(V_YTA, 'm/s', 0.001e6),
      [givet('\\(E=5{,}0\\cdot10^3\\) V/m, \\(d=0{,}020\\) m, startfart 0. Elektronens laddning \\(e=1{,}602\\cdot10^{-19}\\) C och massa \\(m=9{,}109\\cdot10^{-31}\\) kg. Sökt: farten \\(v\\).'),
       S('Spänningen i ett homogent fält: \\(U=Ed\\)', M('U=5{,}0\\cdot10^3\\ \\text{V/m}\\cdot0{,}020\\ \\text{m}=100\\ \\text{V}')),
       S('Fältets arbete blir rörelseenergi: \\(eU=\\dfrac{mv^2}{2}\\)', M('v=\\sqrt{\\frac{2eU}{m}}'),
         M('v=\\sqrt{\\frac{2\\cdot1{,}602\\cdot10^{-19}\\cdot100}{9{,}109\\cdot10^{-31}}}\\ \\text{m/s}'), M('v\\approx5{,}9\\cdot10^6\\ \\text{m/s}'))],
      'Elektronen har farten ungefär \\(5{,}9\\cdot10^6\\) m/s.', 'Vilken spänning går elektronen igenom på 2,0 cm?', 2,
      fig_yta(), formaga=('procedur',)),
    U('vilken platta som är positiv', BANA,
      '<p>En elektron skjuts in mitt mellan två horisontella plattor. Mellan plattorna böjs banan av nedåt, som i figuren.</p>{FIG}'
      '<p>Vilken av plattorna är positiv?</p>',
      Alt([('Den undre plattan', True, 'Elektronen är negativ och dras mot den positiva plattan. Banan böjs nedåt, så den undre plattan är positiv.'),
           ('Den övre plattan', False, 'Då skulle den negativa elektronen dras uppåt, mot den övre plattan, och banan böjas uppåt.'),
           ('Båda plattorna är positiva.', False, 'Då finns inget fält mellan plattorna som drar elektronen åt ena hållet, och banan skulle inte böjas av.'),
           ('Det går inte att avgöra utan elektronens fart.', False, 'Farten påverkar hur mycket banan böjs, men inte åt vilket håll. Riktningen bestäms av laddningens tecken och plattornas laddning.')]),
      [S('Olika laddningar attraherar varandra', P('Elektronen är negativ, så den elektriska kraften pekar mot den positiva plattan.'),
         P('Banan böjs nedåt. Kraften är alltså riktad nedåt, och den undre plattan är positiv.'))],
      'Den undre plattan är positiv.', 'Åt vilket håll verkar kraften på elektronen? Vilken laddning drar en elektron till sig?', 1,
      fig_nedat(), raknare=False, formaga=('begrepp',)),
    U('vad som är oförändrat mellan plattorna', BANA,
      '<p>En elektron skjuts in mitt mellan två horisontella plattor, parallellt med dem. Den övre plattan är positiv, och elektronens bana böjs uppåt.</p>{FIG}'
      '<p>Vilken storhet är lika stor när elektronen lämnar plattorna som när den kom in?</p>',
      Alt([('Farten parallellt med plattorna', True, 'Den elektriska kraften är vinkelrät mot plattorna. Parallellt med plattorna verkar ingen kraft, så den farten ändras inte.'),
           ('Farten vinkelrätt mot plattorna', False, 'Den är noll när elektronen kommer in och växer sedan, eftersom kraften verkar i den riktningen.'),
           ('Elektronens totala fart', False, 'Farten vinkelrätt mot plattorna tillkommer, så den totala farten blir större.'),
           ('Elektronens rörelseenergi', False, 'Fältet uträttar arbete på elektronen när den förflyttas mot den positiva plattan, så rörelseenergin ökar.')]),
      [S('Kraften \\(F=eE\\) är vinkelrät mot plattorna',
         P('Fältet mellan plattorna är vinkelrätt mot dem. Därför har kraften ingen del parallellt med plattorna.'),
         P('Parallellt med plattorna är rörelsen likformig, precis som den horisontella rörelsen i ett kast. Vinkelrätt mot plattorna ökar farten.'))],
      'Farten parallellt med plattorna är oförändrad.', 'Åt vilket håll verkar den elektriska kraften? Vilken del av farten kan den då ändra?', 1,
      fig_inut(), raknare=False, formaga=('begrepp',)),
    U('farten vinkelrätt mot plattorna efter 3,0 ns', BANA,
      '<p>I ett oscilloskop passerar en elektron mellan två plattor på \\(3{,}0\\cdot10^{-9}\\) s. Den kommer in parallellt med plattorna och får '
      'accelerationen \\(5{,}0\\cdot10^{14}\\) m/s² vinkelrätt mot dem.</p>{FIG}'
      '<p>Hur stor fart vinkelrätt mot plattorna har elektronen när den lämnar plattorna?</p>',
      Num(5.0e14 * 3.0e-9, 'm/s', 0.001e6),
      [givet('\\(a=5{,}0\\cdot10^{14}\\) m/s², \\(t=3{,}0\\cdot10^{-9}\\) s. Vinkelrätt mot plattorna är startfarten 0. Sökt: farten \\(v_\\perp\\).'),
       S('Hastighetsformeln vinkelrätt mot plattorna: \\(v_\\perp=at\\)', P('Accelerationen är konstant, och elektronen har ingen fart vinkelrätt mot plattorna när den kommer in.'),
         M('v_\\perp=5{,}0\\cdot10^{14}\\ \\text{m/s}^2\\cdot3{,}0\\cdot10^{-9}\\ \\text{s}'), M('v_\\perp=1{,}5\\cdot10^6\\ \\text{m/s}'))],
      'Farten vinkelrätt mot plattorna är \\(1{,}5\\cdot10^6\\) m/s.', 'Hur stor är farten vinkelrätt mot plattorna när elektronen kommer in? Accelerationen är konstant.', 1,
      fig_tid(), formaga=('procedur',)),
    U('vinkeln när elektronen lämnar plattorna', BANA,
      '<p>När en elektron lämnar två plattor har den farten \\(2{,}0\\cdot10^7\\) m/s parallellt med plattorna och \\(4{,}0\\cdot10^6\\) m/s vinkelrätt mot dem.</p>{FIG}'
      '<p>Hur stor vinkel bildar elektronens hastighet med plattorna?</p>',
      Num(VINKEL, '°', 0.01),  # inte Grad: formatet grader struntar i svarVardesiffror (kvalitetsrapporten 2026-12-15)
      [givet('\\(v_\\parallel=2{,}0\\cdot10^7\\) m/s, \\(v_\\perp=4{,}0\\cdot10^6\\) m/s. Sökt: vinkeln \\(\\theta\\) mot plattorna.'),
       S('Delarna bildar en rätvinklig triangel: \\(\\tan\\theta=v_\\perp/v_\\parallel\\)',
         P('Farten parallellt med plattorna är den närliggande kateten och farten vinkelrätt mot dem den motstående.')),
       S('Sätt in och använd \\(\\tan^{-1}\\)', M('\\tan\\theta=\\frac{4{,}0\\cdot10^6}{2{,}0\\cdot10^7}=0{,}20'), M('\\theta=\\tan^{-1}0{,}20\\approx11^\\circ'))],
      'Hastigheten bildar vinkeln ungefär 11° med plattorna.', 'Rita hastigheten som en rätvinklig triangel. Vilken trigonometrisk funktion kopplar ihop de två kateterna?', 2,
      fig_vinkel(), formaga=('procedur',)),
    U('elektron och proton genom samma spänning', BANA,
      '<p>En elektron och en proton startar från stillastående och accelereras genom lika stora spänningar \\(U\\).</p>{FIG}'
      '<p>Vilket påstående stämmer?</p>',
      Alt([('De får lika stor rörelseenergi, men elektronen får störst fart.', True,
            'Laddningarna är lika stora, så fältet gör lika stort arbete på båda. Elektronen har mycket mindre massa och får därför större fart.'),
           ('Protonen får störst rörelseenergi eftersom den har störst massa.', False, 'Rörelseenergin beror på laddningen och spänningen, \\(E_k=QU\\), inte på massan.'),
           ('De får lika stor fart eftersom laddningarna är lika stora.', False, 'Lika stor laddning ger lika stor rörelseenergi. Med olika massor blir farterna olika.'),
           ('Elektronen får störst rörelseenergi eftersom den är lättast.', False, 'Massan påverkar farten men inte rörelseenergin, som är \\(eU\\) för båda.')]),
      [S(ARB, P('Elektronen och protonen har laddningar som är lika stora, \\(e\\). Båda får alltså rörelseenergin \\(eU\\).')),
       S('Samma rörelseenergi med olika massor: \\(E_k=\\dfrac{mv^2}{2}\\)',
         P('Protonens massa är ungefär 1 800 gånger elektronens. För att \\(\\dfrac{mv^2}{2}\\) ska bli lika stort måste elektronen ha mycket större fart.'))],
      'De får lika stor rörelseenergi, och elektronen får störst fart.', 'Vad avgör hur stort arbete fältet gör på en laddning? Vad händer med farten om massan är mindre men rörelseenergin densamma?', 1,
      fig_par(), raknare=False, formaga=('begrepp',)),
    U('antalet extra elektroner på ett svävande plastkorn', BANA,
      '<p>Ett litet plastkorn med massan \\(4{,}9\\cdot10^{-15}\\) kg har några extra elektroner. Det svävar stilla mellan två horisontella plattor '
      'där fältstyrkan är \\(1{,}5\\cdot10^5\\) V/m.</p>{FIG}<p>Hur många extra elektroner har plastkornet?</p>',
      Antal(2),
      [givet('\\(m=4{,}9\\cdot10^{-15}\\) kg, \\(E=1{,}5\\cdot10^5\\) V/m, \\(g=9{,}82\\) m/s². Sökt: antalet extra elektroner \\(n\\).'),
       S('Kornet svävar, så krafterna tar ut varandra: \\(QE=mg\\)', M('Q=\\frac{mg}{E}=\\frac{4{,}9\\cdot10^{-15}\\cdot9{,}82}{1{,}5\\cdot10^5}\\ \\text{C}'),
         M('Q\\approx3{,}2\\cdot10^{-19}\\ \\text{C}')),
       S('Antalet elektroner: \\(n=\\dfrac{Q}{e}\\)', M('n=\\frac{3{,}2\\cdot10^{-19}}{1{,}602\\cdot10^{-19}}\\approx2'),
         P('Laddningen är två elementarladdningar.'))],
      'Plastkornet har 2 extra elektroner.', 'Vilka två krafter verkar på kornet? Hur stor laddning behövs för att de ska vara lika stora?', 2,
      fig_svava(), formaga=('procedur',)),
]
