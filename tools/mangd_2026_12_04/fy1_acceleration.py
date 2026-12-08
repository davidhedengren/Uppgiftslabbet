"""Fy1, Acceleration (acceleration). Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade bara tio kort på nivå 1, och nästan alla var textuppgifter av typen ”ökar farten från … till … på …”.
Här finns en mätserie i en tabell, en skateboardåkare i två lägen, fyra fordon att jämföra, ett äpple som faller,
berg-och-dalbanans start i antal g, en hund som springer ikapp, pilar för hastighet och acceleration, en bil som
bromsar i negativ riktning, ett tunnelbanetåg i km/h och en fotbollsspark på millisekunder.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'acceleration'
VARDESIFFROR = 2
MED = 'Medelacceleration'
HT = 'Hastighet och tid vid konstant acceleration'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
G = 9.82
ACC = 'Medelacceleration: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)'
HAST = 'Hastighetsformeln: \\(v=v_0+at\\)'


def pil(p, q, farg=INK, w=2.6, spets=11):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def bil(x, y, vand=False):
    """Bil med framänden åt höger (eller vänster om vand), nederkant vid y."""
    s = -1 if vand else 1
    kaross = (f'<path d="M{x - 60 * s} {y - 14} L{x - 60 * s} {y - 34} L{x - 30 * s} {y - 36} L{x - 14 * s} {y - 56} '
              f'L{x + 28 * s} {y - 56} L{x + 44 * s} {y - 36} L{x + 62 * s} {y - 32} L{x + 62 * s} {y - 14} Z" '
              f'fill="#dfe8f3" stroke="{INK}" stroke-width="1.8"/>')
    return (kaross + f'<circle cx="{x - 34 * s}" cy="{y - 12}" r="12" fill="{INK}"/><circle cx="{x + 36 * s}" cy="{y - 12}" r="12" fill="{INK}"/>'
            + f'<circle cx="{x - 34 * s}" cy="{y - 12}" r="4" fill="#fff"/><circle cx="{x + 36 * s}" cy="{y - 12}" r="4" fill="#fff"/>')


def skejtare(x, y):
    return (f'<circle cx="{x}" cy="{y - 92}" r="10" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
            + linje((x, y - 82), (x - 2, y - 44), INK, 2.6) + linje((x - 2, y - 72), (x - 20, y - 56), INK, 2.6)
            + linje((x - 2, y - 72), (x + 18, y - 60), INK, 2.6) + linje((x - 2, y - 44), (x - 14, y - 14), INK, 2.6)
            + linje((x - 2, y - 44), (x + 14, y - 14), INK, 2.6)
            + f'<rect x="{x - 26}" y="{y - 14}" width="52" height="6" rx="3" fill="#8a5a2b"/>'
            + f'<circle cx="{x - 16}" cy="{y - 4}" r="4" fill="{INK}"/><circle cx="{x + 16}" cy="{y - 4}" r="4" fill="{INK}"/>')


# ------------------------------------------------------------------ figurer
def fig_skejt():
    ut = linje((20, 182), (400, 182), GRA, 1.6)
    for x, t, v, L in ((90, '0', '1,0', 14), (290, '4,0', '5,0', 70)):
        ut += (skejtare(x, 182) + pil((x + 30, 70), (x + 30 + L, 70), BLA, 2.6)
               + text(x, 208, f't = {t} s', 14, 'middle', INK, True) + text(x + 30, 58, f'v = {v} m/s', 13, 'start', BLA, True))
    return svg(420, 220, 'En skateboardåkare åker rakt fram. Vid t = 0 s är farten 1,0 m/s och vid t = 4,0 s är farten 5,0 m/s.', ut)


def fig_apple():
    ut = (f'<rect x="54" y="120" width="22" height="120" fill="#8a5a2b"/>'
          + f'<ellipse cx="66" cy="82" rx="58" ry="52" fill="#7cb342" stroke="{INK}" stroke-width="1.4"/>'
          + f'<circle cx="120" cy="96" r="9" fill="#c8372d" stroke="{INK}" stroke-width="1"/>'
          + linje((120, 108), (120, 194), GRA, 1.2, '4 4')
          + f'<circle cx="120" cy="204" r="9" fill="#c8372d" stroke="{INK}" stroke-width="1"/>'
          + pil((140, 194), (140, 232), BLA, 2.2, 9) + text(150, 226, 'v = ?', 13, 'start', BLA, True)
          + text(130, 94, 't = 0', 13, 'start', INK, True) + text(150, 202, 't = 0,60 s', 13, 'start', INK, True)
          + linje((10, 240), (300, 240), GRA, 1.6))
    return svg(310, 252, 'Ett äpple lossnar från en gren vid t = 0 och faller rakt ned. Farten efter 0,60 s är okänd.', ut)


def fig_pilar():
    ut = (linje((20, 168), (400, 168), GRA, 1.6) + bil(210, 168)
          + pil((150, 42), (290, 42), BLA, 3) + text(220, 30, 'hastighet', 14, 'middle', BLA, True)
          + pil((260, 72), (170, 72), ROD, 3) + text(215, 96, 'acceleration', 14, 'middle', ROD, True))
    return svg(420, 182, 'En bil som kör åt höger. Hastighetspilen pekar åt höger och accelerationspilen pekar åt vänster.', ut)


def fig_bil_vanster():
    ut = (linje((20, 150), (400, 150), GRA, 1.6) + bil(230, 150, vand=True)
          + pil((170, 60), (90, 60), BLA, 3) + text(130, 48, 'rörelseriktning', 13, 'middle', BLA, True)
          + text(300, 96, 'bromsar', 14, 'middle', ROD, True)
          + pil((300, 186), (390, 186), INK, 2, 9) + text(304, 178, 'positiv riktning', 12, 'start', INK, True))
    return svg(420, 200, 'En bil kör åt vänster och bromsar. Positiv riktning är åt höger.', ut)


TABELL = ('<table class="data"><tr><th>t (s)</th><td>0</td><td>1,0</td><td>2,0</td><td>3,0</td><td>4,0</td></tr>'
          '<tr><th>v (m/s)</th><td>0</td><td>2,5</td><td>5,0</td><td>7,5</td><td>10,0</td></tr></table>')

FORDON = ('<table class="data"><tr><th>Fordon</th><th>Från stillastående till</th><th>Tid</th></tr>'
          '<tr><td>moped</td><td>10 m/s</td><td>4,0 s</td></tr>'
          '<tr><td>bil</td><td>27 m/s</td><td>9,0 s</td></tr>'
          '<tr><td>buss</td><td>12 m/s</td><td>6,0 s</td></tr>'
          '<tr><td>elsparkcykel</td><td>6,0 m/s</td><td>2,5 s</td></tr></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('accelerationen ur en mätserie', MED,
      '<p>Ida mäter farten hos en leksaksbil som startar. Tabellen visar mätvärdena.</p>' + TABELL
      + '<p>Hur stor är bilens acceleration?</p>',
      Num(2.5, 'm/s²', 0.025),
      [givet('Farten ökar från 0 till 10,0 m/s på 4,0 s, lika mycket varje sekund. Sökt: accelerationen \\(a\\).'),
       S('Farten ökar 2,5 m/s varje sekund', P('Mellan varje kolumn ökar farten med 2,5 m/s. Accelerationen är alltså konstant.')),
       S(ACC, M('a=\\dfrac{10{,}0-0}{4{,}0}\\ \\text{m/s}^2=2{,}5\\ \\text{m/s}^2'))],
      'Accelerationen är 2,5 m/s².', 'Hur mycket ökar farten varje sekund?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('skateboardåkaren som ökar farten', MED,
      '<p>En skateboardåkare åker rakt fram och ökar farten.</p>{FIG}<p>Hur stor är medelaccelerationen?</p>',
      Num(1.0, 'm/s²', 0.01),
      [givet('\\(v_0=1{,}0\\) m/s, \\(v=5{,}0\\) m/s, \\(\\Delta t=4{,}0\\) s. Sökt: medelaccelerationen \\(a\\).'),
       S(ACC, M('a=\\dfrac{5{,}0-1{,}0}{4{,}0}\\ \\text{m/s}^2=\\dfrac{4{,}0}{4{,}0}\\ \\text{m/s}^2=1{,}0\\ \\text{m/s}^2'))],
      'Medelaccelerationen är 1,0 m/s².', 'Hur mycket ändras farten? På hur lång tid?', 1,
      fig_skejt(), raknare=False, formaga=('procedur',)),
    U('vilket fordon som har störst acceleration', MED,
      '<p>Tabellen visar hur snabbt fyra fordon kommer upp i fart från stillastående.</p>' + FORDON
      + '<p>Vilket fordon har störst medelacceleration?</p>',
      Alt([('Mopeden', False, 'Mopeden har \\(10/4{,}0=2{,}5\\) m/s².'),
           ('Bilen', True, 'Bilen har \\(27/9{,}0=3{,}0\\) m/s², störst av de fyra.'),
           ('Bussen', False, 'Bussen har \\(12/6{,}0=2{,}0\\) m/s².'),
           ('Elsparkcykeln', False, 'Elsparkcykeln har \\(6{,}0/2{,}5=2{,}4\\) m/s². Den kortaste tiden betyder inte störst acceleration.')]),
      [S(ACC + ' för varje fordon', M('a_{\\text{moped}}=\\dfrac{10}{4{,}0}=2{,}5\\ \\text{m/s}^2'), M('a_{\\text{bil}}=\\dfrac{27}{9{,}0}=3{,}0\\ \\text{m/s}^2'),
         M('a_{\\text{buss}}=\\dfrac{12}{6{,}0}=2{,}0\\ \\text{m/s}^2'), M('a_{\\text{elspark}}=\\dfrac{6{,}0}{2{,}5}=2{,}4\\ \\text{m/s}^2')),
       S('Jämför', P('Bilen tar längst tid, men den ökar farten mest varje sekund.'))],
      'Bilen har störst medelacceleration, 3,0 m/s².', 'Räkna ut hur mycket varje fordon ökar farten per sekund.', 1,
      None, formaga=('procedur', 'begrepp')),
    U('äpplet som faller från trädet', HT,
      '<p>Ett äpple lossnar från en gren och faller rakt ned. Bortse från luftmotståndet.</p>{FIG}'
      '<p>Vilken fart har äpplet efter 0,60 s?</p>',
      Num(G * 0.60, 'm/s', 0.06),
      [givet('\\(v_0=0\\), \\(t=0{,}60\\) s, \\(a=g=9{,}82\\) m/s² nedåt. Sökt: farten \\(v\\).'),
       S(HAST, P('Äpplet faller fritt, så accelerationen är \\(g\\).'), M('v=0+9{,}82\\cdot0{,}60\\ \\text{m/s}\\approx5{,}9\\ \\text{m/s}'))],
      'Äpplet har farten 5,9 m/s.', 'Vilken acceleration har ett föremål som faller fritt?', 1,
      fig_apple(), formaga=('procedur',)),
    U('berg-och-dalbanans start i antal g', MED,
      '<p>En berg-och-dalbana skjuts iväg vid starten. Under de första sekunderna ökar farten med 29 m/s varje sekund.</p>'
      '<p>Hur många gånger tyngdaccelerationen \\(g\\) är accelerationen?</p>',
      Num(29 / G, None, 0.03),
      [givet('\\(a=29\\) m/s², \\(g=9{,}82\\) m/s². Sökt: \\(a\\) uttryckt i antal \\(g\\).'),
       S('Accelerationen ur texten', P('Farten ökar 29 m/s varje sekund, så \\(a=29\\) m/s².')),
       S('Dela med \\(g\\)', M('\\dfrac{a}{g}=\\dfrac{29\\ \\text{m/s}^2}{9{,}82\\ \\text{m/s}^2}\\approx3{,}0'),
         P('Accelerationen är ungefär 3 g. Sätet skjuter åkarna framåt med en kraft som är ungefär tre gånger deras tyngd.'))],
      'Accelerationen är ungefär 3,0 g.', 'Hur stor är accelerationen i m/s²? Jämför med 9,82 m/s².', 1,
      None, formaga=('procedur',)),
    U('hunden som springer ikapp', HT,
      '<p>Charlie, en hund, springer med farten 2,0 m/s. När hen ser en ekorre ökar hen farten med accelerationen 3,0 m/s² '
      'tills farten är 8,0 m/s.</p><p>Hur lång tid tar fartökningen?</p>',
      Num(2.0, 's', 0.02),
      [givet('\\(v_0=2{,}0\\) m/s, \\(v=8{,}0\\) m/s, \\(a=3{,}0\\) m/s². Sökt: tiden \\(t\\).'),
       S(HAST + ', lös ut \\(t\\)', M('t=\\dfrac{v-v_0}{a}=\\dfrac{8{,}0-2{,}0}{3{,}0}\\ \\text{s}=2{,}0\\ \\text{s}'))],
      'Fartökningen tar 2,0 s.', 'Hur mycket ska farten öka? Hur mycket ökar den varje sekund?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('hastighetspil och accelerationspil', MED,
      '<p>Figuren visar en bil. Pilarna visar bilens hastighet och acceleration.</p>{FIG}<p>Vad händer med bilens fart?</p>',
      Alt([('Farten ökar', False, 'Farten ökar bara när accelerationen pekar åt samma håll som hastigheten.'),
           ('Farten minskar', True, 'Accelerationen pekar mot rörelsen, så bilen bromsar.'),
           ('Farten är konstant', False, 'Bilen har en acceleration, så hastigheten ändras.'),
           ('Bilen backar', False, 'Hastighetspilen visar att bilen kör åt höger, alltså framåt.')]),
      [S('Jämför pilarnas riktningar', P('Hastigheten pekar åt höger och accelerationen åt vänster. De är motsatt riktade.')),
       S('Motsatta riktningar ger minskande fart', P('Hastigheten ändras åt det håll som accelerationen pekar. Varje sekund blir hastigheten '
                                                     'åt höger lite mindre, alltså bromsar bilen.'))],
      'Farten minskar.', 'Pekar pilarna åt samma håll eller åt olika håll?', 1,
      fig_pilar(), raknare=False, formaga=('begrepp',)),
    U('tecknet på accelerationen när bilen bromsar åt vänster', MED,
      '<p>En bil kör åt vänster och bromsar. Hastigheter åt höger räknas positiva.</p>{FIG}<p>Vilket tecken har bilens acceleration?</p>',
      Alt([('Negativt, eftersom bilen bromsar', False, 'Att bilen bromsar betyder att accelerationen är motsatt hastigheten, inte att den är negativ.'),
           ('Positivt', True, 'Hastigheten är negativ, och accelerationen pekar åt motsatt håll, alltså åt höger.'),
           ('Noll, eftersom bilen fortfarande rör sig åt vänster', False, 'Hastigheten ändras, så accelerationen är inte noll.'),
           ('Det beror på hur snabbt bilen kör', False, 'Tecknet beror bara på riktningen, inte på farten.')]),
      [S('Hastighetens tecken', P('Bilen kör åt vänster, och hastigheter åt höger räknas positiva. Hastigheten är alltså negativ, till exempel \\(-12\\) m/s.')),
       S('Accelerationen pekar mot rörelsen', P('När bilen bromsar pekar accelerationen åt motsatt håll mot rörelsen, alltså åt höger.')),
       S('Kontroll med \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', P('Om hastigheten går från \\(-12\\) m/s till \\(-4\\) m/s på 2,0 s blir'),
         M('a=\\dfrac{-4-(-12)}{2{,}0}\\ \\text{m/s}^2=+4\\ \\text{m/s}^2'))],
      'Accelerationen är positiv.', 'Vilket tecken har hastigheten? Åt vilket håll pekar accelerationen när bilen bromsar?', 2,
      fig_bil_vanster(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('tunnelbanetåget i km/h', HT,
      '<p>Ett tunnelbanetåg lämnar en station med accelerationen 1,2 m/s². Accelerationen är konstant i 15 s.</p>'
      '<p>Hur många km/h kör tåget efter 15 s?</p>',
      Num(1.2 * 15 * 3.6, 'km/h', 0.65),
      [givet('\\(v_0=0\\), \\(a=1{,}2\\) m/s², \\(t=15\\) s. Sökt: farten \\(v\\) i km/h.'),
       S(HAST, M('v=0+1{,}2\\cdot15\\ \\text{m/s}=18\\ \\text{m/s}')),
       S('Från m/s till km/h: multiplicera med 3,6', M('18\\ \\text{m/s}\\cdot3{,}6=64{,}8\\ \\text{km/h}\\approx65\\ \\text{km/h}'))],
      'Tåget kör ungefär 65 km/h.', 'Räkna först ut farten i m/s.', 2,
      None, formaga=('procedur',)),
    U('fotbollssparken', MED,
      '<p>En fotboll ligger stilla. Efter en spark har den farten 25 m/s. Foten är i kontakt med bollen i 8,0 ms.</p>'
      '<p>Hur stor är bollens medelacceleration under sparken?</p>',
      Num(25 / 8.0e-3, 'm/s²', 31),
      [givet('\\(v_0=0\\), \\(v=25\\) m/s, \\(\\Delta t=8{,}0\\ \\text{ms}=8{,}0\\cdot10^{-3}\\) s. Sökt: medelaccelerationen \\(a\\).'),
       S(ACC, M('a=\\dfrac{25-0}{8{,}0\\cdot10^{-3}}\\ \\text{m/s}^2\\approx3{,}1\\cdot10^{3}\\ \\text{m/s}^2')),
       S('Jämför med \\(g\\)', P('Det är ungefär 300 gånger tyngdaccelerationen, men bara under några tusendels sekunder.'))],
      'Medelaccelerationen är ungefär \\(3{,}1\\cdot10^{3}\\) m/s².', 'Gör om millisekunder till sekunder först.', 2,
      None, formaga=('procedur',)),
]
