"""Fy2, Längdkontraktion. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: bredden vinkelrätt mot rörelsen, två skepp som mäter varandra, en kosmisk proton genom Vintergatan, ett
kvadratiskt solsegel (area), ett partikelpaket i en accelerator (egenlängd ur uppmätt längd), farten som krävs för en
procents kontraktion, samma tåg vid två farter och hur lång tid en sond behöver för att passera en rymdstation.
Inga naturkonstanter står i texten; c slås upp i formelsamlingen.
"""
import math

from .figurer import BLA, GRON, INK, ROD, linje, svg, text
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgifter2.js', 6, None, 'langdkontraktion'
VARDESIFFROR = 2
EGEN = 'Längdkontraktion och egenlängd'
RESOR = 'Resor, myoner och paradoxer'


def k(v):
    return math.sqrt(1 - v * v)


nara(60 * k(0.6), 48)
nara(10 * 10 * k(0.6), 80)
G99 = 1 / k(0.99)
nara(3.0 * G99, 21.27, 0.01)
V99 = k(0.99)
assert round(V99, 2) == 0.14
nara(160 / k(0.6), 200)
nara(200 * k(0.8), 120)
for c in (2.998e8, 3.00e8):
    assert round(2000 * k(0.6) / (0.6 * c) * 1e6, 1) == 8.9


# ------------------------------------------------------------------ figurer
def skepp(x, y, L, h=26, farg=BLA, namn=None):
    s = (f'<path d="M{x} {y} L{x + L - 16} {y} L{x + L} {y + h / 2} L{x + L - 16} {y + h} L{x} {y + h} Z" fill="#dbe9f7" '
         f'stroke="{farg}" stroke-width="2.2"/>')
    if namn:
        s += text(x + L / 2 - 6, y + h / 2 + 5, namn, 14, fill=farg, bold=True)
    return s


def pil(p, q, farg=INK, w=2.2):
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    h1 = (q[0] - 10 * math.cos(a - 0.4), q[1] - 10 * math.sin(a - 0.4))
    h2 = (q[0] - 10 * math.cos(a + 0.4), q[1] - 10 * math.sin(a + 0.4))
    return linje(p, q, farg, w) + f'<path d="M{h1[0]:.1f} {h1[1]:.1f} L{q[0]:.1f} {q[1]:.1f} L{h2[0]:.1f} {h2[1]:.1f}" fill="none" stroke="{farg}" stroke-width="{w}"/>'


def matt(x1, x2, y, s, farg=INK):
    return (linje((x1, y), (x2, y), farg, 1.4) + linje((x1, y - 6), (x1, y + 6), farg, 1.4) + linje((x2, y - 6), (x2, y + 6), farg, 1.4)
            + text((x1 + x2) / 2, y - 8, s, 14, fill=farg))


def fig_bredd():
    x, y, L, h = 90, 60, 240, 60
    inre = (skepp(x, y, L, h) + pil((x + L + 10, y + h / 2), (x + L + 60, y + h / 2), ROD) + text(x + L + 36, y + h / 2 - 10, '0,80c', 14, fill=ROD, bold=True)
            + matt(x, x + L - 16, y + h + 22, '80 m (i vila)') + linje((x - 18, y), (x - 18, y + h), INK, 1.4)
            + linje((x - 24, y), (x - 12, y), INK, 1.4) + linje((x - 24, y + h), (x - 12, y + h), INK, 1.4)
            + text(x - 26, y + h / 2 + 5, '20 m', 14, 'end'))
    return svg(420, 170, 'Ett rymdskepp som i vila är 80 meter långt och 20 meter brett rör sig åt höger med farten 0,80c.', inre)


def fig_tva():
    inre = (skepp(60, 40, 150, namn='A') + pil((220, 53), (260, 53), BLA)
            + f'<g transform="translate(370 110) scale(-1 1)">{skepp(0, 0, 150, farg=ROD)}</g>' + text(300, 128, 'B', 14, fill=ROD, bold=True)
            + pil((210, 123), (170, 123), ROD) + text(210, 165, 'relativ fart 0,60c', 14, fill=INK)
            + text(135, 30, 'egenlängd 60 m', 13, fill=BLA) + text(295, 158, '', 13))
    return svg(420, 180, 'Två rymdskepp A och B med egenlängden 60 meter var passerar varandra med den relativa farten 0,60c.', inre)


def fig_galax():
    inre = (f'<ellipse cx="210" cy="95" rx="170" ry="34" fill="#eef0fb" stroke="#7b7fc8" stroke-width="1.6"/>'
            + f'<ellipse cx="210" cy="95" rx="40" ry="14" fill="#d9dbf3"/>' + matt(40, 380, 150, '100 000 ljusår (i vila)')
            + pil((30, 60), (120, 60), ROD) + f'<circle cx="30" cy="60" r="5" fill="{ROD}"/>' + text(75, 48, 'proton', 14, fill=ROD, bold=True))
    return svg(420, 175, 'Vintergatans skiva, 100 000 ljusår i diameter, och en proton som rör sig parallellt med diametern.', inre)


def fig_segel():
    inre = (f'<rect x="50" y="35" width="110" height="110" fill="#fff3d6" stroke="{INK}" stroke-width="2"/>' + text(105, 165, 'i vila: 10 m × 10 m', 13)
            + f'<rect x="250" y="35" width="88" height="110" fill="#fff3d6" stroke="{INK}" stroke-width="2"/>' + text(294, 165, 'mätt från jorden: ?', 13)
            + pil((350, 90), (400, 90), ROD) + text(375, 80, '0,60c', 13, fill=ROD, bold=True))
    return svg(420, 180, 'Ett kvadratiskt solsegel med sidan 10 meter i vila och samma segel när det rör sig åt höger med farten 0,60c.', inre)


def fig_paket():
    inre = (f'<rect x="30" y="70" width="360" height="40" rx="20" fill="#f2f4f7" stroke="#9aa9b6" stroke-width="2"/>'
            + f'<ellipse cx="200" cy="90" rx="22" ry="9" fill="{ROD}" fill-opacity="0.8"/>' + matt(178, 222, 52, '3,0 mm i labbet', ROD)
            + pil((240, 90), (290, 90), ROD) + text(265, 130, '0,99c', 14, fill=ROD, bold=True) + text(60, 135, 'strålrör', 13, fill='#6b7a88'))
    return svg(420, 160, 'Ett partikelpaket i ett strålrör. Paketet är 3,0 millimeter långt mätt i labbet och rör sig med farten 0,99c.', inre)


def fig_station():
    inre = (f'<rect x="60" y="60" width="300" height="34" rx="6" fill="#e8edf2" stroke="{INK}" stroke-width="2"/>'
            + ''.join(f'<rect x="{80 + 50 * i}" y="40" width="26" height="74" fill="#c9d3dc" stroke="{INK}"/>' for i in range(6))
            + matt(60, 360, 140, '100 m i vila') + skepp(150, 5, 70, 18, ROD) + pil((228, 14), (262, 14), ROD))
    return svg(420, 160, 'En rymdstation som är 100 meter lång i vila och ett skepp som passerar den.', inre)


def fig_tag():
    inre = (linje((20, 120), (400, 120), INK, 3) + f'<rect x="80" y="70" width="220" height="44" rx="10" fill="#f6d9a8" stroke="{INK}" stroke-width="2"/>'
            + ''.join(f'<rect x="{95 + 40 * i}" y="80" width="26" height="16" fill="#fff" stroke="{INK}"/>' for i in range(5))
            + pil((310, 92), (370, 92), ROD) + text(340, 80, 'v', 15, fill=ROD, bold=True) + matt(80, 300, 148, '160 m vid 0,60c'))
    return svg(420, 175, 'Ett tåg i ett tankeexperiment som mäts till 160 meter när det rör sig med farten 0,60c.', inre)


def fig_sond():
    inre = (f'<rect x="60" y="70" width="300" height="30" rx="6" fill="#e8edf2" stroke="{INK}" stroke-width="2"/>'
            + matt(60, 360, 130, '2,0 km i stationens vilosystem') + skepp(20, 25, 50, 16, ROD) + pil((76, 33), (120, 33), ROD)
            + text(140, 38, '0,60c', 14, 'start', ROD, True))
    return svg(420, 155, 'En sond som passerar en rymdstation som är 2,0 kilometer lång i sitt vilosystem. Sonden har farten 0,60c.', inre)


def givet(*rader):
    return S('Givet och sökt', *[P(r) for r in rader])


LK = 'Längdkontraktion: \\(L=L_0\\sqrt{1-\\dfrac{v^2}{c^2}}\\)'

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('bredden vinkelrätt mot rörelsen', EGEN,
      '<p>Ett rymdskepp är 80 m långt och 20 m brett i vila. Det flyger förbi jorden med farten \\(0{,}80c\\) i sin längdriktning.</p>{FIG}'
      '<p>Hur brett är skeppet mätt från jorden?</p>',
      Num(20, 'm', 0.2),
      [givet('Bredd i vila 20 m, längd i vila 80 m, \\(v=0{,}80c\\). Sökt: bredden mätt från jorden.'),
       S('Bara längden i rörelseriktningen kontraheras', P('Bredden är vinkelrät mot rörelsen och ändras inte. Längden blir '
                                                           '\\(80\\cdot\\sqrt{1-0{,}80^2}=48\\) m, men bredden är fortfarande 20 m.'))],
      'Skeppet är 20 m brett mätt från jorden.', 'I vilken riktning rör sig skeppet? Vilka mått ligger i den riktningen?', 1,
      fig_bredd(), raknare=False, formaga=('begrepp',)),
    U('två skepp som mäter varandra', EGEN,
      '<p>Två likadana rymdskepp A och B har egenlängden 60 m. De passerar varandra med den relativa farten \\(0{,}60c\\).</p>{FIG}'
      '<p>Hur långt är skepp B enligt besättningen i A?</p>',
      Num(48, 'm', 0.48),
      [givet('\\(L_0=60\\) m för B, \\(v=0{,}60c\\) relativt A. Sökt: B:s längd mätt i A.'),
       S(LK, P('I A:s system rör sig B, så B:s längd kontraheras.'), M('L=60\\cdot\\sqrt{1-0{,}60^2}=60\\cdot0{,}80=48\\ \\text{m}')),
       S('Symmetri', P('Besättningen i B mäter på samma sätt att A är 48 m. Var och en mäter sitt eget skepp till 60 m.'))],
      'Enligt A är skepp B 48 m långt.', 'Vilket skepp rör sig sett från A?', 1,
      fig_tva(), formaga=('procedur', 'begrepp')),
    U('Vintergatan sedd av en kosmisk proton', RESOR,
      '<p>Vintergatans diameter är ungefär 100 000 ljusår. En proton i den kosmiska strålningen rör sig parallellt med diametern '
      'och har gammafaktorn \\(\\gamma=1{,}0\\cdot10^7\\).</p>{FIG}<p>Hur lång är diametern i protonens vilosystem?</p>',
      Num(0.01, 'ljusår', 0.0001),
      [givet('\\(L_0=1{,}0\\cdot10^5\\) ljusår, \\(\\gamma=1{,}0\\cdot10^7\\). Sökt: \\(L\\) i protonens system.'),
       S('Längdkontraktion med gammafaktorn: \\(L=\\dfrac{L_0}{\\gamma}\\)', M('L=\\frac{1{,}0\\cdot10^5}{1{,}0\\cdot10^7}=1{,}0\\cdot10^{-2}\\ \\text{ljusår}'),
         P('Det är ungefär 600 gånger avståndet mellan jorden och solen.'))],
      'Diametern är \\(0{,}010\\) ljusår i protonens vilosystem.', 'Hur hänger \\(\\sqrt{1-v^2/c^2}\\) ihop med gammafaktorn?', 1,
      fig_galax(), formaga=('procedur',), kg='Svara i ljusår.'),
    U('arean av ett solsegel i rörelse', EGEN,
      '<p>Ett kvadratiskt solsegel har sidan 10 m i vila. Det rör sig med farten \\(0{,}60c\\) parallellt med en av sidorna.</p>{FIG}'
      '<p>Hur stor är seglets area mätt från jorden?</p>',
      Num(80, 'm²', 0.8),
      [givet('Sidan 10 m i vila, \\(v=0{,}60c\\) längs en sida. Sökt: arean mätt från jorden.'),
       S(LK + ' för sidan längs rörelsen', M('L=10\\cdot\\sqrt{1-0{,}60^2}=10\\cdot0{,}80=8{,}0\\ \\text{m}')),
       S('Den andra sidan är vinkelrät mot rörelsen och ändras inte', M('A=8{,}0\\cdot10=80\\ \\text{m}^2'))],
      'Arean är 80 m² mätt från jorden.', 'Vilken av sidorna blir kortare? Vad händer med den andra?', 2,
      fig_segel(), formaga=('procedur', 'begrepp')),
    U('partikelpaketets egenlängd', EGEN,
      '<p>I en accelerator färdas protoner i korta paket med farten \\(0{,}99c\\). Ett paket är 3,0 mm långt mätt i labbet.</p>{FIG}'
      '<p>Hur långt är paketet i sitt eget vilosystem?</p>',
      Num(3.0 * G99, 'mm', 0.21),
      [givet('\\(L=3{,}0\\) mm i labbet, \\(v=0{,}99c\\). Sökt: egenlängden \\(L_0\\).'),
       S(LK + ', lös ut \\(L_0\\)', M('L_0=\\frac{L}{\\sqrt{1-v^2/c^2}}=\\frac{3{,}0}{\\sqrt{1-0{,}99^2}}')),
       S('Sätt in', M('L_0=\\frac{3{,}0}{0{,}141}\\approx21\\ \\text{mm}'),
         P('Egenlängden är den längsta längden. I labbet ser paketet sju gånger kortare ut.'))],
      'Paketet är ungefär 21 mm långt i sitt vilosystem.', 'Labbets 3,0 mm är den kontraherade längden. Är egenlängden längre eller kortare?', 2,
      fig_paket(), formaga=('procedur', 'begrepp'), kg='Svara i mm.'),
    U('fart för en procents kontraktion', EGEN,
      '<p>En rymdstation är 100 m lång i vila. Ett skepp passerar stationen, och besättningen mäter stationen till 99 m.</p>{FIG}'
      '<p>Vilken fart har skeppet relativt stationen?</p>',
      Num(V99, None, 0.0014),
      [givet('\\(L_0=100\\) m, \\(L=99\\) m. Sökt: \\(v\\) som andel av \\(c\\).'),
       S(LK + ', lös ut \\(\\dfrac{v}{c}\\)', M('\\sqrt{1-\\frac{v^2}{c^2}}=\\frac{99}{100}=0{,}99'),
         M('\\frac{v}{c}=\\sqrt{1-0{,}99^2}=\\sqrt{0{,}0199}\\approx0{,}14')),
       S('Tolka svaret', P('Redan en procents kontraktion kräver 14 % av ljusets fart, ungefär 42 000 km/s.'))],
      'Skeppet har farten \\(0{,}14c\\).', 'Vilken andel av egenlängden mäts? Sätt den lika med roten och lös ut \\(v/c\\).', 2,
      fig_station(), formaga=('procedur',), kg='Ange farten som andel av c, till exempel 0,5 för 0,5c.'),
    U('samma tåg vid två farter', EGEN,
      '<p>I ett tankeexperiment mäts ett tåg till 160 m när det kör förbi med farten \\(0{,}60c\\).</p>{FIG}'
      '<p>Hur långt mäts samma tåg om det i stället kör med farten \\(0{,}80c\\)?</p>',
      Num(120, 'm', 1.2),
      [givet('\\(L=160\\) m vid \\(0{,}60c\\). Sökt: \\(L\\) vid \\(0{,}80c\\).'),
       S(LK + ': först egenlängden', M('L_0=\\frac{160}{\\sqrt{1-0{,}60^2}}=\\frac{160}{0{,}80}=200\\ \\text{m}')),
       S('Sedan längden vid \\(0{,}80c\\)', M('L=200\\cdot\\sqrt{1-0{,}80^2}=200\\cdot0{,}60=120\\ \\text{m}'))],
      'Tåget mäts till 120 m vid \\(0{,}80c\\).', 'Bestäm först tågets egenlängd, som inte beror på farten.', 2,
      fig_tag(), formaga=('procedur', 'problemlösning')),
    U('sondens tid för att passera en station', RESOR,
      '<p>En sond passerar en rymdstation med farten \\(0{,}60c\\). Stationen är 2,0 km lång i sitt eget vilosystem.</p>{FIG}'
      '<p>Hur lång tid tar passagen enligt sonden?</p>',
      Num(2000 * k(0.6) / (0.6 * 2.998e8) * 1e6, 'µs', 0.09),
      [givet('\\(L_0=2{,}0\\) km, \\(v=0{,}60c\\). Sökt: tiden för passagen i sondens system.'),
       S(LK + ': stationens längd enligt sonden', M('L=2{,}0\\cdot\\sqrt{1-0{,}60^2}=1{,}6\\ \\text{km}')),
       S('Tid med konstant fart: \\(t=\\dfrac{L}{v}\\)', M('t=\\frac{1{,}6\\cdot10^3\\ \\text{m}}{0{,}60\\cdot3{,}00\\cdot10^8\\ \\text{m/s}}\\approx8{,}9\\cdot10^{-6}\\ \\text{s}'),
         P('Det är 8,9 µs. Från stationen sett tar passagen \\(\\dfrac{2{,}0\\ \\text{km}}{0{,}60c}\\approx11\\) µs.'))],
      'Passagen tar ungefär 8,9 µs enligt sonden.', 'I sondens system är det stationen som rör sig. Hur lång är den då?', 2,
      fig_sond(), formaga=('procedur', 'modellering'), kg='Svara i µs.'),
]
