"""Fy1, Fission och energiutvinning (fission). Tio uppgifter, fem på nivå 1 och fem på nivå 2 (2026-12-07).

Området hade många beräkningar med 200 MeV per klyvning men bara två figurer. Här finns en kokvattenreaktor med
bokstäver, en kedjereaktion där en av tre neutroner klyver en ny kärna, energin per klyvning ur bindningsenergikurvan,
uran jämfört med stenkol, grundämnet i en klyvning till cesium, ett dygns elproduktion i villor, verkningsgraden ur ett
energiflöde, massminskningen i u, vad som minskar när energi frigörs och varför klyvningsprodukterna är radioaktiva.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fission'
VARDESIFFROR = 2
FAM = 'Fission och energiutvinning'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
ORANGE = '#d9822b'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def pil(p, q, farg=INK, w=2.2, spets=9):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def bokstav(x, y, b):
    return (f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
            + text(x, y + 5, b, 14, fill=INK, bold=True))


# ------------------------------------------------------------------ figurer
def fig_reaktor():
    ut = (f'<rect x="30" y="40" width="130" height="180" rx="14" fill="#eef4fc" stroke="{INK}" stroke-width="2"/>'
          + text(95, 62, 'reaktortank', 12, fill=GRA, bold=True))
    for x in (55, 80, 105, 130):
        ut += f'<rect x="{x - 5}" y="110" width="10" height="70" fill="{ORANGE}" stroke="{INK}" stroke-width="1"/>'
    for x in (67, 92, 117):
        ut += f'<rect x="{x - 3}" y="150" width="6" height="90" fill="#5d6874"/>'
    ut += (linje((95, 40), (95, 20), INK, 4) + linje((95, 20), (250, 20), INK, 4) + linje((250, 20), (250, 70), INK, 4)
           + pil((175, 20), (215, 20), GRA, 1.6, 8) + text(175, 12, 'ånga', 12, fill=GRA, bold=True)
           + f'<path d="M230 70 L270 70 L290 130 L210 130 Z" fill="#d6dbe0" stroke="{INK}" stroke-width="1.6"/>'
           + linje((290, 100), (340, 100), INK, 4)
           + f'<circle cx="370" cy="100" r="28" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
           + text(370, 105, 'G', 15, fill=INK, bold=True)
           + linje((250, 130), (250, 190), INK, 4) + linje((250, 190), (160, 190), INK, 4)
           + pil((215, 190), (175, 190), GRA, 1.6, 8) + text(205, 210, 'vatten', 12, fill=GRA, bold=True)
           + linje((80, 145), (20, 262), GRA, 1) + bokstav(20, 262, 'A')
           + linje((117, 225), (150, 262), GRA, 1) + bokstav(150, 262, 'B')
           + linje((270, 100), (300, 160), GRA, 1) + bokstav(300, 160, 'C')
           + linje((390, 120), (395, 160), GRA, 1) + bokstav(395, 160, 'D'))
    return svg(420, 285, 'En kokvattenreaktor. I reaktortanken står bränslestavar (A) och underifrån går styrstavar (B) in. '
               'Ånga leds till en turbin (C) som driver en generator (D), och vattnet går tillbaka till tanken.', ut)


def karna(x, y, r=13, farg=ORANGE):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{farg}" stroke="{INK}" stroke-width="1.4"/>'


def fig_kedja():
    ut = (f'<rect x="10" y="40" width="370" height="170" rx="10" fill="none" stroke="{GRA}" stroke-width="1.4" stroke-dasharray="6 4"/>'
          + text(375, 230, 'reaktorns kant', 11, 'end', GRA))
    for i, x in enumerate((50, 170, 290)):
        ut += karna(x, 115) + text(x + 6, 150, 'klyvning', 11, 'end', GRA)
        ut += pil((x + 13, 112), (x + (105 if i < 2 else 60), 112), BLA, 1.8, 8)
        ut += pil((x + 6, 103), (x + 36, 16), BLA, 1.6, 8)
        ut += f'<rect x="{x + 40}" y="164" width="40" height="10" fill="#5d6874"/>'
        ut += pil((x + 6, 127), (x + 46, 162), BLA, 1.6, 8)
    ut += (text(14, 230, 'neutron', 11, 'start', BLA, True) + pil((64, 226), (90, 226), BLA, 1.4, 7) + text(362, 117, '…', 18, fill=BLA, bold=True))
    for x in (50, 170, 290):
        ut += text(x + 60, 192, 'styrstav', 11, fill=GRA, bold=True)
    ut += text(412, 16, 'neutroner ut', 11, 'end', GRA) + text(412, 30, 'ur reaktorn', 11, 'end', GRA)
    return svg(420, 240, 'En kedjereaktion i tre steg. Varje klyvning ger tre neutroner. En neutron lämnar reaktorn, '
               'en fångas av en styrstav och en klyver nästa urankärna.', ut)


def bindning(A):
    Z = A / (1.98 + 0.0155 * A ** (2 / 3))
    B = 15.8 * A - 18.3 * A ** (2 / 3) - 0.714 * Z * (Z - 1) / A ** (1 / 3) - 23.2 * (A - 2 * Z) ** 2 / A
    return B / A


def fig_bindning():
    def extra(X, Y):
        u = ((X(235), Y(7.6)), 'uran-235: 7,6 MeV')
        f = ((X(118), Y(8.5)), 'A = 118: 8,5 MeV')
        ut = ''
        for (p, s), dy in ((u, 30), (f, 34)):
            bx = p[0] - 64 if dy == 34 else p[0] + 6 - 128
            ut += f'<rect x="{bx:.1f}" y="{p[1] + dy - 14:.1f}" width="128" height="19" fill="#fff"/>'
            ut += f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="5" fill="{ROD}"/>' + text(p[0] + (0 if dy == 34 else 6), p[1] + dy, s, 13, 'middle' if dy == 34 else 'end', ROD, True)
        return ut + text(X(250), Y(0) + 38, 'masstal A', 14, 'end') + text(X(0) + 8, Y(10) - 10, 'bindningsenergi per nukleon (MeV)', 13, 'start')
    return morkt(graf(420, 310, 0, 250, 0, 10, [(lambda a: bindning(a) if a >= 12 else None, BLA)],
                      [(v, str(v)) for v in (50, 100, 150, 200, 250)], [(v, str(v)) for v in (2, 4, 6, 8, 10)],
                      xnamn='', ynamn='', marg=(42, 24, 40, 50), extra=extra,
                      etikett='Bindningsenergin per nukleon som funktion av masstalet. Uran-235 har 7,6 MeV per nukleon och '
                              'en kärna med masstalet 118 har 8,5 MeV per nukleon.'))


def fig_floede():
    ut = (f'<rect x="20" y="70" width="110" height="80" rx="8" fill="#eef4fc" stroke="{INK}" stroke-width="1.8"/>'
          + text(75, 102, 'reaktor', 14, fill=INK, bold=True) + text(75, 126, '2 900 MW', 14, fill=INK, bold=True)
          + f'<path d="M130 85 L300 60 L300 42 L360 70 L300 98 L300 82 L130 100 Z" fill="{BLA}"/>'
          + text(330, 30, 'el: 1 000 MW', 14, 'middle', BLA, True)
          + f'<path d="M130 105 L290 150 L290 130 L360 170 L290 205 L290 185 L130 145 Z" fill="#9fb6cc"/>'
          + text(300, 228, 'värme till havet', 13, 'middle', GRA, True))
    return svg(420, 245, 'Energiflödet i ett kärnkraftverk. Reaktorn ger 2 900 MW. Av det blir 1 000 MW el, och resten går '
               'som värme till havet.', ut)


REAKTION = ('\\[{}^{235}_{92}\\mathrm U+{}^{1}_{0}\\mathrm n\\rightarrow{}^{137}_{55}\\mathrm{Cs}+X+2\\,{}^{1}_{0}\\mathrm n\\]')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('styrstavarna i en kokvattenreaktor', FAM,
      '<p>Figuren visar en kokvattenreaktor.</p>{FIG}<p>Vilken del i figuren används för att bromsa eller stoppa kedjereaktionen?</p>',
      Alt([('Del A', False, 'A är bränslestavarna. Där finns uranet som klyvs.'),
           ('Del C', False, 'C är turbinen. Den drivs av ångan och påverkar inte kedjereaktionen.'),
           ('Del B', True, 'B är styrstavarna. De fångar in neutroner.'),
           ('Del D', False, 'D är generatorn. Den omvandlar turbinens rörelse till el.')]),
      [S('Kedjereaktionen hålls igång av neutroner', P('Varje klyvning ger nya neutroner som kan klyva fler urankärnor.')),
       S('Styrstavarna fångar neutroner', P('Styrstavarna (B) innehåller ämnen som absorberar neutroner, till exempel bor. '
                                             'Förs de längre in blir det färre klyvningar, och förs de in helt stannar kedjereaktionen.'))],
      'Del B, styrstavarna, bromsar eller stoppar kedjereaktionen.', 'Vad är det som håller igång en kedjereaktion? Vilken del kan ta bort det?', 1,
      fig_reaktor(), formaga=('begrepp',)),
    U('en av tre neutroner klyver nästa kärna', FAM,
      '<p>Figuren visar en kedjereaktion i en reaktor. Varje klyvning ger tre neutroner. En neutron lämnar reaktorn, '
      'en fångas av en styrstav och en klyver nästa urankärna.</p>{FIG}<p>Hur ändras reaktorns effekt med tiden?</p>',
      Alt([('Effekten ökar snabbt, eftersom varje klyvning ger tre neutroner', False, 'Bara en av de tre neutronerna ger en ny klyvning.'),
           ('Effekten minskar, eftersom två neutroner går förlorade', False, 'En neutron räcker för att ersätta klyvningen som gav den.'),
           ('Effekten blir noll direkt', False, 'Det sker hela tiden en ny klyvning, så reaktionen fortsätter.'),
           ('Effekten är konstant, eftersom varje klyvning ger precis en ny klyvning', True, 'Antalet klyvningar per sekund ändras inte.')]),
      [S('Räkna klyvningarna i varje steg', P('Varje klyvning leder till exakt en ny klyvning. Antalet klyvningar per steg är 1, 1, 1, …')),
       S('Effekten följer antalet klyvningar per sekund', P('Varje klyvning frigör ungefär lika mycket energi. När antalet klyvningar per sekund är konstant '
                                                           'är effekten också konstant. Så körs en reaktor normalt.'))],
      'Effekten är konstant, eftersom varje klyvning ger precis en ny klyvning.', 'Hur många nya klyvningar ger varje klyvning?', 2,
      fig_kedja(), formaga=('begrepp', 'resonemang')),
    U('energin per klyvning ur bindningsenergikurvan', FAM,
      '<p>Diagrammet visar bindningsenergin per nukleon för atomkärnor med olika masstal.</p>{FIG}'
      '<p>En urankärna med 235 nukleoner klyvs i två lika stora delar. Uppskatta hur mycket energi som frigörs.</p>',
      Num(211.5, 'MeV', 1e-6),
      [givet('Bindningsenergi per nukleon: 7,6 MeV i uran-235 och 8,5 MeV i kärnor med masstalet 118. Sökt: frigjord energi \\(E\\).'),
       S('Ökningen av bindningsenergin per nukleon', P('Delarna har masstalet ungefär 118, och där är nukleonerna hårdare bundna.'),
         M('8{,}5\\ \\text{MeV}-7{,}6\\ \\text{MeV}=0{,}9\\ \\text{MeV}')),
       S('Frigjord energi: \\(E=A\\cdot\\Delta\\varepsilon\\), där \\(\\Delta\\varepsilon\\) är ökningen per nukleon', P('Alla 235 nukleoner blir 0,9 MeV hårdare bundna.'),
         M('E=235\\cdot0{,}9\\ \\text{MeV}\\approx 210\\ \\text{MeV}'))],
      'Det frigörs ungefär 210 MeV.', 'Hur mycket ökar bindningsenergin för varje nukleon när kärnan klyvs?', 2,
      fig_bindning(), formaga=('procedur', 'modellering')),
    U('uran jämfört med stenkol', FAM,
      '<p>Ett gram uran-235 ger \\(8{,}2\\cdot10^{10}\\) J när alla kärnor klyvs. När ett kilogram stenkol eldas frigörs 29 MJ.</p>'
      '<p>Hur stor massa stenkol ger lika mycket energi som ett gram uran-235?</p>',
      Num(8.2e10 / 29e6, 'kg', 1e-6),
      [givet('Uran: \\(E=8{,}2\\cdot10^{10}\\) J per gram. Stenkol: 29 MJ \\(=29\\cdot10^{6}\\) J per kilogram. Sökt: massan stenkol \\(m\\).'),
       S('Massa: \\(m=\\dfrac{E}{\\text{energi per kg}}\\)', M('m=\\dfrac{8{,}2\\cdot10^{10}\\ \\text{J}}{29\\cdot10^{6}\\ \\text{J/kg}}\\approx 2{,}8\\cdot10^{3}\\ \\text{kg}')),
       S('Jämförelse', P('Ett gram uran ersätter nästan tre ton stenkol.'))],
      'Det behövs ungefär \\(2{,}8\\cdot10^{3}\\) kg stenkol.', 'Hur många gånger får 29 MJ plats i uranets energi?', 2,
      None, formaga=('procedur',)),
    U('grundämnet bredvid cesium-137', FAM,
      '<p>En urankärna klyvs enligt</p>' + REAKTION + '<p>Vilket grundämne är \\(X\\)?</p>',
      Alt([('Strontium (Sr)', False, 'Strontium har atomnumret 38. Det ger fel laddning i reaktionen.'),
           ('Rubidium (Rb)', True, 'Atomnumret blir 92 − 55 = 37, och det är rubidium.'),
           ('Barium (Ba)', False, 'Barium har atomnumret 56. Det är ett vanligt fragment i andra klyvningar, men här blir atomnumret ett annat.'),
           ('Krypton (Kr)', False, 'Krypton har atomnumret 36. Räkna om laddningen.')]),
      [S('Atomnumret bevaras: summan av de nedre talen är lika i båda leden', P('Neutronerna har atomnumret 0.'),
         M('92+0=55+Z+2\\cdot0'), M('Z=92-55=37')),
       S('Läs i periodiska systemet', P('Atomnummer 37 är rubidium. Masstalet blir \\(236-137-2=97\\), alltså rubidium-97.'))],
      'X är rubidium (Rb).', 'Summan av de nedre talen, atomnumren, är lika i båda leden. Vilket atomnummer får X?', 1,
      None, formaga=('procedur',)),
    U('ett dygns el räcker till villor', FAM,
      '<p>En reaktor i ett kärnkraftverk ger 1 100 MW el. En villa använder 20 000 kWh el på ett år.</p>'
      '<p>Hur många villor kan få sin el för ett helt år från det reaktorn ger på ett dygn?</p>',
      Num(1100e3 * 24 / 20000, None, 1e-6),
      [givet('\\(P=1\\,100\\) MW \\(=1{,}1\\cdot10^{6}\\) kW, \\(t=24\\) h. En villa: 20 000 kWh per år. Sökt: antal villor.'),
       S('Elenergi: \\(E=P\\cdot t\\)', P('Räkna i kWh, eftersom villans förbrukning står i kWh.'),
         M('E=1{,}1\\cdot10^{6}\\ \\text{kW}\\cdot24\\ \\text{h}=2{,}64\\cdot10^{7}\\ \\text{kWh}')),
       S('Dela med en villas årsförbrukning', M('\\dfrac{2{,}64\\cdot10^{7}\\ \\text{kWh}}{20\\,000\\ \\text{kWh}}=1\\,320'))],
      'Det räcker till 1 320 villor, ungefär 1 300.', 'Räkna ut dygnets energi i kWh.', 2,
      None, formaga=('procedur', 'modellering')),
    U('verkningsgraden ur energiflödet', FAM,
      '<p>Figuren visar energiflödet i ett kärnkraftverk.</p>{FIG}<p>Hur stor är verkningsgraden?</p>',
      Num(1000 / 2900 * 100, '%', 1e-6),
      [givet('Tillförd effekt från reaktorn: 2 900 MW. Nyttig effekt: 1 000 MW el. Sökt: verkningsgraden \\(\\eta\\).'),
       S('Verkningsgrad: \\(\\eta=\\dfrac{P_{\\text{nyttig}}}{P_{\\text{tillförd}}}\\)', M('\\eta=\\dfrac{1\\,000\\ \\text{MW}}{2\\,900\\ \\text{MW}}\\approx0{,}34=34\\ \\%')),
       S('Resten går till havet', P('Ungefär två tredjedelar, 1 900 MW, värmer kylvattnet.'))],
      'Verkningsgraden är 34 %.', 'Vilken del av pilen är nyttig energi?', 1,
      fig_floede(), formaga=('procedur',)),
    U('massminskningen vid en klyvning', FAM,
      '<p>Vid en klyvning av uran-235 frigörs 200 MeV. Hur mycket minskar massan, räknat i u?</p>',
      Num(200 / 931.494, 'u', 1e-6),
      [givet('\\(E=200\\) MeV. Sökt: massminskningen \\(\\Delta m\\) i u.'),
       S('Energin motsvarar en massa: 1 u ger 931,5 MeV', P('Värdet finns i formelsamlingen.'),
         M('\\Delta m=\\dfrac{200\\ \\text{MeV}}{931{,}5\\ \\text{MeV/u}}\\approx0{,}21\\ \\text{u}'))],
      'Massan minskar med ungefär 0,21 u.', 'Hur många MeV motsvarar 1 u?', 1,
      None, formaga=('procedur',), kg='1 u motsvarar 931,5 MeV.'),
    U('det som minskar när energin frigörs', FAM,
      '<p>När en urankärna klyvs frigörs energi. Vad är mindre efter klyvningen än före?</p>',
      Alt([('Antalet nukleoner', False, 'Protoner och neutroner räknas likadant före och efter. Masstalen stämmer i båda leden.'),
           ('Laddningen', False, 'Laddningen bevaras alltid.'),
           ('Massan', True, 'Produkterna väger lite mindre. Massminskningen motsvarar den frigjorda energin.'),
           ('Antalet protoner', False, 'Atomnumren stämmer i båda leden, så antalet protoner är detsamma.')]),
      [S('Det som bevaras', P('Antalet nukleoner, antalet protoner och laddningen är lika före och efter.')),
       S('Massan minskar: \\(E=\\Delta m\\cdot c^2\\)', P('Fragmenten och neutronerna har tillsammans lite mindre massa än urankärnan och neutronen. '
                                                          'Den saknade massan har blivit energi.'))],
      'Massan är mindre efter klyvningen.', 'Vilken storhet hänger ihop med energin genom \\(E=mc^2\\)?', 1,
      None, formaga=('begrepp',)),
    U('varför klyvningsprodukterna strålar', FAM,
      '<p>Det använda bränslet från en kärnreaktor är starkt radioaktivt, eftersom det innehåller klyvningsprodukter som '
      'cesium-137 och strontium-90. Varför är klyvningsprodukterna radioaktiva?</p>',
      Alt([('De har för många protoner och sönderfaller med alfastrålning', False, 'Problemet är inte protonerna. De lätta fragmenten sönderfaller sällan med alfa.'),
           ('De har för många neutroner och sönderfaller med betastrålning', True, 'Urankärnan har fler neutroner per proton än vad lättare stabila kärnor har.'),
           ('De har fått för lite energi vid klyvningen', False, 'Det är kärnornas sammansättning, inte energin, som gör dem instabila.'),
           ('De har för få elektroner', False, 'Radioaktivitet handlar om atomkärnan, inte om elektronerna.')]),
      [S('Jämför neutronöverskottet', P('Uran-235 har 143 neutroner och 92 protoner, ungefär 1,55 neutroner per proton. '
                                         'Stabila kärnor kring masstalet 100–140 har färre neutroner per proton.')),
       S('Fragmenten får för många neutroner', P('Fragmenten får ungefär samma blandning som uran och har därför för många neutroner. '
                                                 'De sönderfaller med betaminus, där en neutron blir en proton, tills de blir stabila.'))],
      'De har för många neutroner och sönderfaller med betastrålning.', 'Jämför antalet neutroner per proton i uran och i lättare stabila kärnor.', 2,
      None, formaga=('begrepp', 'resonemang')),
]
