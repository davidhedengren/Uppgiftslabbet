"""Fy1, De fyra fundamentala krafterna (fyra_krafterna), fjärde omgången. Sju uppgifter, fem på nivå 1 och två på
nivå 2 (2026-12-09). Tidigare omgångar: `fy1_fyra_krafterna.py`, `_2.py` och `_3.py` (9.755–9.894).

Området hade 47 kort på nivå 1–2. Nytt: vilken kraft som är störst mellan två protoner 1 mm från varandra (räckvidd),
den starka kraften som är 100 gånger den elektriska i en heliumkärna, urankärnans diameter jämförd med den starka
kraftens räckvidd, vilken kraft som saknas i standardmodellen, högtalaren, lyftkraften på en båt och två dammkorn med
var sin extra elektron, där den elektriska kraften och gravitationen blir ungefär lika stora.
k, e och G står bara i facit (formelsamlingen).
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_fyra_krafterna_3 import GRA, pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fyra_krafterna'
VARDESIFFROR = 2
FAM = 'De fyra fundamentala krafterna'
K, E, G = 8.99e9, 1.602e-19, 6.674e-11


def matt(x1, x2, y, s, farg=INK):
    return (linje((x1, y), (x2, y), farg, 1.4) + linje((x1, y - 6), (x1, y + 6), farg, 1.4)
            + linje((x2, y - 6), (x2, y + 6), farg, 1.4) + text((x1 + x2) / 2, y - 8, s, 14, fill=farg))


def proton(x, y, r=16):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROD}" stroke="#fff" stroke-width="1.5"/>'
            + text(x, y + 5, '+', 16, fill='#fff', bold=True))


# ------------------------------------------------------------------ figurer
def fig_mm():
    ut = proton(80, 80) + proton(340, 80) + matt(80, 340, 130, '1 mm')
    ut += text(210, 40, 'två fria protoner', 14, fill=GRA)
    return svg(420, 160, 'Två protoner på avståndet 1 mm från varandra.', ut)


def fig_helium():
    ut = ''
    for (x, y, farg) in ((180, 80, ROD), (212, 80, '#9aa8b5'), (180, 112, '#9aa8b5'), (212, 112, ROD)):
        ut += f'<circle cx="{x}" cy="{y}" r="16" fill="{farg}" stroke="#fff" stroke-width="1.5"/>'
    ut += text(180, 85, '+', 15, fill='#fff', bold=True) + text(212, 117, '+', 15, fill='#fff', bold=True)
    ut += text(196, 160, 'heliumkärna', 14, bold=True) + text(196, 180, '2 protoner och 2 neutroner', 13, fill=GRA)
    return svg(400, 196, 'En heliumkärna med två protoner och två neutroner tätt intill varandra.', ut)


def fig_uran():
    ut = f'<circle cx="150" cy="124" r="90" fill="#eef2f6" stroke="{GRA}" stroke-width="1.8"/>'
    ut += matt(60, 240, 236, '15 fm')
    ut += (f'<circle cx="150" cy="124" r="4" fill="{INK}"/>')
    ut += matt(290, 326, 124, '3 fm', ROD)
    ut += text(308, 154, 'den starka', 13, fill=ROD) + text(308, 170, 'kraftens räckvidd', 13, fill=ROD)
    ut += text(150, 22, 'urankärna', 14, bold=True)
    return svg(420, 262, 'En urankärna ritad som en cirkel med diametern 15 femtometer. Bredvid en sträcka på 3 '
                         'femtometer, den starka kraftens räckvidd, i samma skala.', ut)


def fig_hogtalare():
    ut = (f'<rect x="60" y="80" width="54" height="80" rx="4" fill="#5a6570"/>'
          f'<rect x="114" y="100" width="40" height="40" fill="#c08a3e" stroke="{INK}" stroke-width="1.2"/>'
          f'<path d="M154 100 L250 40 L250 200 L154 140 Z" fill="#dfe6ee" stroke="{INK}" stroke-width="1.6"/>')
    ut += (f'<line x1="134" y1="96" x2="168" y2="22" stroke="{INK}" stroke-width="1.2"/>' + text(172, 22, 'spole', 13, 'start'))
    ut += (f'<line x1="86" y1="164" x2="96" y2="210" stroke="{INK}" stroke-width="1.2"/>' + text(100, 214, 'magnet', 13, 'start'))
    ut += (f'<line x1="232" y1="170" x2="300" y2="200" stroke="{INK}" stroke-width="1.2"/>' + text(304, 204, 'membran', 13, 'start'))
    for r in (30, 50, 70):
        ut += f'<path d="M{262 + r * 0.2:.0f} {120 - r} A{r} {r} 0 0 1 {262 + r * 0.2:.0f} {120 + r}" fill="none" stroke="{BLA}" stroke-width="2"/>'
    return svg(400, 230, 'En högtalare i genomskärning: en magnet, en spole och ett membran. Ljudvågor går ut från membranet.', ut)


def fig_bat():
    ut = (f'<rect x="20" y="120" width="380" height="100" fill="#cfe3f7"/>'
          f'<line x1="20" y1="120" x2="400" y2="120" stroke="{BLA}" stroke-width="2"/>'
          f'<path d="M110 100 L310 100 L280 150 L140 150 Z" fill="#b9805a" stroke="{INK}" stroke-width="1.6"/>')
    ut += f'<circle cx="230" cy="122" r="3.5" fill="{INK}"/>'
    ut += pil((230, 122), (230, 200), ROD) + text(242, 196, 'tyngdkraft', 14, 'start', ROD, True)
    ut += pil((185, 205), (185, 154), BLA) + text(175, 196, 'lyftkraft', 14, 'end', BLA, True)
    return svg(420, 230, 'En båt flyter på vatten. Tyngdkraften pekar nedåt och lyftkraften från vattnet uppåt.', ut)


def fig_damm():
    ut = ''
    for x in (90, 330):
        ut += f'<circle cx="{x}" cy="80" r="22" fill="#c9b49a" stroke="{INK}" stroke-width="1.4"/>'
        ut += f'<circle cx="{x + 8}" cy="72" r="6" fill="{BLA}"/>' + linje((x + 5, 72), (x + 11, 72), '#fff', 1.8)
    ut += matt(90, 330, 140, '1,0 cm')
    ut += text(210, 40, 'massa 1,0 · 10⁻⁹ kg var', 13, fill=GRA)
    return svg(420, 165, 'Två dammkorn med massan en miljarddels kilogram var, på avståndet 1,0 centimeter. Varje '
                         'dammkorn har en extra elektron.', ut)


# ------------------------------------------------------------------ uppgifter
F_EL_HE = 230
FE_D = K * E ** 2 / 0.010 ** 2
FG_D = G * (1.0e-9) ** 2 / 0.010 ** 2

UPPG = [
    U('två protoner en millimeter ifrån varandra', FAM,
      '<p>Två fria protoner befinner sig 1 mm från varandra.</p>{FIG}<p>Vilken av de fyra fundamentala krafterna mellan '
      'dem är störst?</p>',
      Alt([('Den elektromagnetiska kraften', True, 'Den starka och den svaga kraften når bara en bråkdel av en '
                                                   'atomkärna. På 1 mm finns bara den elektriska kraften och gravitationen '
                                                   'kvar, och den elektriska är mycket större.'),
           ('Den starka kraften', False, 'Den starka kraften är störst inne i en kärna, men den når bara ungefär '
                                         '\\(10^{-15}\\) m.'),
           ('Gravitationen', False, 'Gravitationen når långt, men mellan två protoner är den ungefär \\(10^{36}\\) gånger '
                                    'svagare än den elektriska kraften.'),
           ('Den svaga kraften', False, 'Den svaga kraften har ännu kortare räckvidd än den starka.')]),
      [S('Vilka krafter når 1 mm?', P('Den starka kraften når ungefär \\(10^{-15}\\) m och den svaga ungefär '
                                      '\\(10^{-18}\\) m. 1 mm är \\(10^{-3}\\) m, alltså alldeles för långt.')),
       S('Jämför de två som är kvar', P('Både den elektromagnetiska kraften och gravitationen når hur långt som helst. '
                                        'Mellan två protoner är den elektriska kraften mycket större.'))],
      'Den elektromagnetiska kraften är störst.', 'Hur långt når den starka kraften?', 1, fig_mm(), raknare=False,
      formaga=('begrepp',)),
    U('den starka kraften i en heliumkärna', FAM,
      f'<p>I en heliumkärna stöter de två protonerna bort varandra med en elektrisk kraft på ungefär {F_EL_HE} N. Den '
      'starka kraften som håller ihop dem är ungefär 100 gånger så stor.</p>{FIG}<p>Hur stor är den starka kraften?</p>',
      Num(F_EL_HE * 100, 'N', 230),
      [S('Givet och sökt', P(f'Elektrisk kraft {F_EL_HE} N. Den starka kraften är 100 gånger så stor. Sökt: den starka '
                             'kraften.')),
       S('Den starka kraften är 100 gånger den elektriska: \\(F_{\\text{stark}}=100\\cdot F_e\\)', M(f'F_{{\\text{{stark}}}}=100\\cdot{F_EL_HE}\\ \\mathrm N=23\\,000\\ \\mathrm N')),
       S('Tolka svaret', P('23 000 N är ungefär tyngden av en personbil, men den verkar mellan två partiklar som är '
                           'ungefär \\(10^{-15}\\) m från varandra.'))],
      'Den starka kraften är ungefär 23 000 N.', 'Hur många gånger större än den elektriska kraften är den?', 1,
      fig_helium(), raknare=False, formaga=('procedur',)),
    U('urankärnan och den starka kraftens räckvidd', FAM,
      '<p>Den starka kraften mellan två kärnpartiklar når ungefär 3 fm. En urankärna har diametern ungefär 15 fm '
      '(1 fm = 10⁻¹⁵ m).</p>{FIG}<p>Hur många gånger större än räckvidden är urankärnans diameter?</p>',
      Num(5, None, 0.05),
      [S('Givet och sökt', P('Räckvidd 3 fm, diameter 15 fm. Sökt: kvoten diameter/räckvidd.')),
       S('Kvot: \\(\\dfrac{\\text{diameter}}{\\text{räckvidd}}\\)', M('\\frac{15\\ \\mathrm{fm}}{3\\ \\mathrm{fm}}=5')),
       S('Vad betyder det?', P('En kärnpartikel känner bara den starka kraften från sina närmaste grannar. Den elektriska '
                               'repulsionen verkar däremot mellan alla protoner i hela kärnan. Därför blir stora kärnor '
                               'som uran instabila.'))],
      'Diametern är ungefär 5 gånger så stor som räckvidden.', 'Dividera diametern med räckvidden.', 1, fig_uran(),
      raknare=False, formaga=('procedur', 'begrepp')),
    U('kraften som saknas i standardmodellen', FAM,
      '<p>Standardmodellen beskriver elementarpartiklarna och de partiklar som förmedlar krafterna mellan dem. Men en av de '
      'fyra fundamentala krafterna ingår inte.</p><p>Vilken kraft saknas i standardmodellen?</p>',
      Alt([('Gravitationen', True, 'Den förklaras med allmänna relativitetsteorin. En förmedlande partikel, gravitonen, '
                                   'har aldrig observerats.'),
           ('Den svaga kraften', False, 'Den förmedlas av W- och Z-bosonerna, som ingår i standardmodellen.'),
           ('Den starka kraften', False, 'Den förmedlas av gluonerna, som ingår i standardmodellen.'),
           ('Den elektromagnetiska kraften', False, 'Den förmedlas av fotonen, som ingår i standardmodellen.')]),
      [S('Kraftförmedlarna i standardmodellen', P('Fotonen förmedlar den elektromagnetiska kraften, gluonerna den starka '
                                                   'och W- och Z-bosonerna den svaga.')),
       S('Gravitationen står utanför', P('Gravitationen beskrivs av allmänna relativitetsteorin. Ingen har lyckats '
                                         'förena den med standardmodellen.'))],
      'Gravitationen ingår inte i standardmodellen.', 'Vilka partiklar förmedlar de olika krafterna?', 1, None,
      raknare=False, formaga=('begrepp',)),
    U('krafterna i en högtalare', FAM,
      '<p>I en högtalare sitter en spole nära en magnet. När ström går genom spolen rör sig spolen och membranet fram och '
      'tillbaka, och det blir ljud.</p>{FIG}<p>Vilken av de fyra fundamentala krafterna får membranet att röra sig?</p>',
      Alt([('Den elektromagnetiska kraften', True, 'Magneten påverkar strömmen i spolen. Elektriska och magnetiska '
                                                   'krafter är samma fundamentala kraft.'),
           ('Gravitationen', False, 'Gravitationen drar membranet nedåt, inte fram och tillbaka.'),
           ('Den svaga kraften', False, 'Den svaga kraften märks bara vid vissa sönderfall i atomkärnor.'),
           ('Den starka kraften', False, 'Den starka kraften verkar bara inne i atomkärnor.')]),
      [S('Vad händer i högtalaren?', P('Strömmen i spolen ger ett magnetfält. Magneten och spolen drar i varandra eller '
                                       'stöter bort varandra.')),
       S('En kraft, två sidor', P('Elektriska och magnetiska krafter är två sidor av den elektromagnetiska kraften.'))],
      'Den elektromagnetiska kraften får membranet att röra sig.', 'Vilken sorts kraft verkar mellan en magnet och en '
      'ledare med ström?', 1, fig_hogtalare(), raknare=False, formaga=('begrepp',)),
    U('lyftkraften på en båt', FAM,
      '<p>En båt flyter eftersom vattnet trycker uppåt på skrovet med en lyftkraft.</p>{FIG}'
      '<p>Vilken av de fyra fundamentala krafterna ligger bakom lyftkraften?</p>',
      Alt([('Den elektromagnetiska kraften', True, 'Vattenmolekylerna stöter mot skrovet. Kraften mellan molekylerna '
                                                   'och skrovet är elektromagnetisk.'),
           ('Gravitationen', False, 'Gravitationen ger tyngdkraften och gör att trycket ökar med djupet, men själva '
                                    'knuffen mot skrovet är elektromagnetisk.'),
           ('Den starka kraften', False, 'Den starka kraften verkar bara inne i atomkärnorna.'),
           ('Den svaga kraften', False, 'Den svaga kraften märks bara vid vissa sönderfall i atomkärnor.')]),
      [S('Lyftkraften kommer från trycket', P('Vattnet trycker mot skrovet. Trycket är molekyler som stöter mot ytan.')),
       S('Krafter mellan molekyler', P('När molekyler kommer nära varandra stöter elektronerna bort varandra. Det är den '
                                       'elektromagnetiska kraften, precis som för normalkraften från ett golv. '
                                       'Gravitationen behövs bara för att trycket ska öka med djupet.'))],
      'Lyftkraften beror på den elektromagnetiska kraften.', 'Vad är det som rör vid skrovet?', 2, fig_bat(),
      raknare=False, formaga=('begrepp', 'resonemang')),
    U('två dammkorn med en extra elektron', FAM,
      '<p>Två små dammkorn har massan \\(1{,}0\\cdot10^{-9}\\) kg var och ligger 1,0 cm från varandra. Varje dammkorn har '
      'fått en enda extra elektron.</p>{FIG}<p>Vilken kraft är störst mellan dammkornen, den elektriska kraften eller '
      'gravitationen?</p>',
      Alt([('Den elektriska kraften, men bara några gånger större', True,
            'Den elektriska kraften blir ungefär 3,5 gånger gravitationen. Redan en elektron räcker alltså för att den '
            'elektriska kraften ska vinna.'),
           ('Gravitationen, eftersom dammkornen är mycket tyngre än elektronerna', False,
            'Gravitationen blir större än för två elektroner, men en enda elementarladdning ger ändå en större kraft.'),
           ('Den elektriska kraften, ungefär \\(10^{36}\\) gånger större', False,
            'Den kvoten gäller två protoner. Dammkornen har mycket större massa per laddning.'),
           ('De är exakt lika stora', False, 'Räkna ut båda. De blir inte lika.')]),
      [S('Coulombs lag: \\(F_e=k\\cdot\\dfrac{Q_1Q_2}{r^2}\\)', P('Laddningen är \\(e\\) på varje dammkorn '
                                                                   '(formelsamlingen).'),
         M('F_e=\\frac{8{,}99\\cdot10^9\\cdot(1{,}602\\cdot10^{-19})^2}{0{,}010^2}\\ \\mathrm N'),
         M(f'F_e\\approx{FE_D / 1e-24:.1f}\\cdot10^{{-24}}\\ \\mathrm N'.replace('.', '{,}'))),
       S('Newtons gravitationslag: \\(F_g=G\\cdot\\dfrac{m_1m_2}{r^2}\\)',
         M('F_g=\\frac{6{,}674\\cdot10^{-11}\\cdot(1{,}0\\cdot10^{-9})^2}{0{,}010^2}\\ \\mathrm N'),
         M(f'F_g\\approx{FG_D / 1e-25:.1f}\\cdot10^{{-25}}\\ \\mathrm N'.replace('.', '{,}'))),
       S('Jämför', M(f'\\frac{{F_e}}{{F_g}}\\approx{FE_D / FG_D:.1f}'.replace('.', '{,}')),
         P('Den elektriska kraften är störst, men bara ungefär 3,5 gånger. Dammkorn är tunga jämfört med en enda '
           'elementarladdning.'))],
      'Den elektriska kraften är störst, ungefär 3,5 gånger större än gravitationen.',
      'Räkna ut båda krafterna med Coulombs lag och Newtons gravitationslag.', 2, fig_damm(),
      formaga=('procedur', 'resonemang')),
]
