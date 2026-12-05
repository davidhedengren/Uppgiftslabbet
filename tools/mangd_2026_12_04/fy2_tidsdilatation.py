"""Fy2, Tidsdilatation. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade många rymdskepp som mäter sömn eller uppdragstid och myoner i atmosfären. Här: laserpulser från en sond,
vilka tider jorden kan mäta (flerval), myoner i en lagringsring med given gammafaktor, farten ur en film som tar
längre tid sett från jorden, en resa till närmaste stjärnan (tid på jorden och ombord), hur långt pioner hinner i en
stråle, astronautens puls sedd från jorden och hur många sekunder en timme ombord skiljer vid 0,10c.
Inga naturkonstanter står i texten; c slås upp i formelsamlingen.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, matt, pil, skepp
from .hjalp import Alt, Flera, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgifter2.js', 6, None, 'tidsdilatation'
VARDESIFFROR = 2
EGEN = 'Tidsdilatation och egentid'
GAMMA = 'Gammafaktorn'
TOLKA = 'Tolka tidsdilatation i grafer och situationer'
TD = 'Tidsdilatation: \\(\\Delta t=\\dfrac{\\Delta t_0}{\\sqrt{1-\\dfrac{v^2}{c^2}}}\\)'
C, C3 = 2.998e8, 3.00e8


def g(b):
    return 1 / math.sqrt(1 - b * b)


PULS = 4.0 * g(0.50)
MYON = 2.2 * 29.3
FART = math.sqrt(1 - (60 / 90) ** 2)
JORD = 4.2 / 0.90
OMBORD = JORD / g(0.90)
PION = [0.95 * c * 26e-9 * g(0.95) for c in (C, C3)]
EXTRA = 3600 * (g(0.10) - 1)
nara(PULS, 4.62, 0.01)
nara(FART, 0.745, 0.001)
nara(OMBORD, 2.03, 0.01)
nara(PION[0], 23.7, 0.05)
nara(PION[1], 23.7, 0.05)
nara(60 / g(0.80), 36)
nara(EXTRA, 18.1, 0.05)


# ------------------------------------------------------------------ figurer
def fig_sond():
    inre = (skepp(60, 60, 150, 30, BLA, 'sond') + pil((222, 75), (272, 75), BLA) + text(247, 62, '0,50c', 14, fill=BLA, bold=True)
            + ''.join(linje((70 - 26 * i, 75), (58 - 26 * i, 75), ROD, 3) for i in range(1, 3))
            + text(150, 125, 'en laserpuls var 4,0 ns enligt sondens klocka', 13, fill=ROD))
    return svg(420, 150, 'En rymdsond som rör sig med farten 0,50c och skickar ut korta laserpulser bakåt.', inre)


def fig_ring():
    inre = (f'<circle cx="210" cy="100" r="70" fill="none" stroke="#9aa9b6" stroke-width="12"/>'
            + f'<circle cx="280" cy="100" r="6" fill="{ROD}"/>' + pil((280, 100), (280, 58), ROD)
            + text(292, 66, 'myon', 14, 'start', ROD, True) + text(210, 105, 'γ = 29,3', 16, 'middle', INK, True))
    return svg(420, 200, 'En lagringsring där myoner cirkulerar med gammafaktorn 29,3.', inre)


def fig_resa():
    inre = (f'<circle cx="50" cy="80" r="18" fill="#cfe3f6" stroke="{BLA}" stroke-width="2"/>' + text(50, 120, 'jorden', 13)
            + f'<circle cx="370" cy="80" r="12" fill="#ffe08a" stroke="#c99a00" stroke-width="2"/>' + text(370, 120, 'stjärnan', 13)
            + matt(68, 358, 150, '4,2 ljusår') + skepp(120, 68, 80, 24, ROD) + pil((206, 80), (250, 80), ROD)
            + text(228, 66, '0,90c', 14, fill=ROD, bold=True))
    return svg(420, 175, 'Ett rymdskepp på väg från jorden till en stjärna 4,2 ljusår bort med farten 0,90c.', inre)


def fig_pion():
    inre = (f'<rect x="30" y="60" width="360" height="40" rx="20" fill="#f2f4f7" stroke="#9aa9b6" stroke-width="2"/>'
            + f'<circle cx="60" cy="80" r="7" fill="{ROD}"/>' + pil((70, 80), (130, 80), ROD) + text(100, 52, '0,95c', 14, fill=ROD, bold=True)
            + text(60, 125, 'pionen bildas', 13) + matt(60, 360, 148, 'sträcka innan den sönderfaller?'))
    return svg(420, 175, 'En pion som bildas i ett strålrör och rör sig med farten 0,95c tills den sönderfaller.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('laserpulser från en sond', EGEN,
      '<p>En rymdsond rör sig bort från jorden med farten \\(0{,}50c\\). Enligt sondens egen klocka skickar den ut en laserpuls var 4,0 ns.</p>{FIG}'
      '<p>Hur lång tid går det mellan pulserna enligt klockor på jorden? (Bortse från ljusets gångtid till jorden.)</p>',
      Num(PULS, 'ns', 0.05),
      [givet('Egentid \\(\\Delta t_0=4{,}0\\) ns (mätt i sonden, där pulserna skickas ut), \\(v=0{,}50c\\). Sökt: \\(\\Delta t\\) enligt jorden.'),
       S(TD, M('\\Delta t=\\frac{4{,}0\\ \\text{ns}}{\\sqrt{1-0{,}50^2}}=\\frac{4{,}0\\ \\text{ns}}{0{,}866}\\approx4{,}6\\ \\text{ns}'))],
      'Det går ungefär 4,6 ns mellan pulserna enligt jorden.', 'Vilken klocka är i vila i förhållande till pulserna?', 1,
      fig_sond(), formaga=('procedur',), kg='Svara i ns.'),
    U('vilken tid jorden kan mäta', TOLKA,
      '<p>En astronaut i ett rymdskepp som rör sig snabbt förbi jorden mäter att hon kokar ägg i 10 minuter. '
      'Från jorden mäts hur länge äggkokningen pågår.</p><p>Vilket värde kan man få från jorden?</p>',
      Alt([('12 minuter', True, 'Astronauten mäter egentiden. Alla andra mäter en längre tid.'),
           ('8 minuter', False, 'Egentiden är den kortaste tiden. Från jorden mäts aldrig en kortare tid.'),
           ('10 minuter, eftersom det är samma ägg', False, 'Det gäller bara om skeppet står still i förhållande till jorden.'),
           ('Det beror på om skeppet rör sig mot eller från jorden', False, 'Tidsdilatationen beror bara på farten, inte på riktningen.')]),
      [S('Egentiden \\(\\Delta t_0\\) mäts av den som är i vila i förhållande till händelsen',
         P('Äggen kokar i skeppet, så astronautens 10 minuter är egentiden.')),
       S(TD, P('Eftersom \\(\\sqrt{1-v^2/c^2}&lt;1\\) blir \\(\\Delta t&gt;\\Delta t_0\\). Från jorden mäts mer än 10 minuter, till exempel 12 minuter.'))],
      'Från jorden kan man mäta 12 minuter.', 'Vem mäter egentiden, och är den längst eller kortast?', 1,
      None, raknare=True, formaga=('begrepp',)),
    U('myoner i en lagringsring', EGEN,
      '<p>I ett experiment cirkulerar myoner i en lagringsring med gammafaktorn \\(\\gamma=29{,}3\\). '
      'En myon i vila har medellivslängden 2,2 µs.</p>{FIG}<p>Hur lång är myonernas medellivslängd mätt i laboratoriet?</p>',
      Num(MYON, 'µs', 0.7),
      [givet('\\(\\Delta t_0=2{,}2\\) µs (myonens egen klocka), \\(\\gamma=29{,}3\\). Sökt: \\(\\Delta t\\) i laboratoriet.'),
       S('Tidsdilatation med gammafaktorn: \\(\\Delta t=\\gamma\\,\\Delta t_0\\)', M('\\Delta t=29{,}3\\cdot2{,}2\\ \\mu\\text{s}\\approx64\\ \\mu\\text{s}'),
         P('Myonerna lever nästan 30 gånger längre i laboratoriet än i vila.'))],
      'Medellivslängden är ungefär 64 µs i laboratoriet.', 'Gammafaktorn är kvoten mellan de två tiderna.', 1,
      fig_ring(), formaga=('procedur',), kg='Svara i µs.'),
    U('farten ur en film som tar längre tid', GAMMA,
      '<p>En astronaut tittar på en film som är 60 minuter lång. Enligt klockor på jorden tar filmen 90 minuter.</p>'
      '<p>Vilken fart har rymdskeppet i förhållande till jorden?</p>',
      Num(FART, 'c', 0.008),
      [givet('\\(\\Delta t_0=60\\) min (ombord), \\(\\Delta t=90\\) min (jorden). Sökt: \\(v\\) som andel av \\(c\\).'),
       S(TD + ', lös ut roten', M('\\sqrt{1-\\frac{v^2}{c^2}}=\\frac{\\Delta t_0}{\\Delta t}=\\frac{60}{90}=0{,}667')),
       S('Kvadrera och lös ut \\(v\\)', M('\\frac{v^2}{c^2}=1-0{,}667^2=0{,}556'), M('v=\\sqrt{0{,}556}\\,c\\approx0{,}75c'))],
      'Skeppets fart är ungefär \\(0{,}75c\\).', 'Kvoten mellan tiderna ger roten \\(\\sqrt{1-v^2/c^2}\\).', 2,
      None, formaga=('procedur',), kg='Svara som andel av c, till exempel 0,50c.'),
    U('en resa till närmaste stjärnan', TOLKA,
      '<p>Ett rymdskepp reser från jorden till en stjärna som ligger 4,2 ljusår bort enligt jorden. Farten är \\(0{,}90c\\).</p>{FIG}'
      '<p>Hur lång tid tar resan</p><p>a) enligt klockor på jorden</p><p>b) enligt besättningens klockor?</p>',
      Flera([Num(JORD, 'år', 0.05), Num(OMBORD, 'år', 0.04)], ['jorden', 'ombord']),
      [givet('Avstånd \\(4{,}2\\) ljusår enligt jorden, \\(v=0{,}90c\\). Sökt: tiden enligt jorden och ombord.'),
       S('Tid på jorden: \\(t=\\dfrac{s}{v}\\)', P('Ljuset går ett ljusår på ett år, så med farten \\(0{,}90c\\) tar varje ljusår \\(\\frac1{0{,}90}\\) år.'),
         M('\\Delta t=\\frac{4{,}2\\ \\text{ljusår}}{0{,}90c}=4{,}67\\ \\text{år}\\approx4{,}7\\ \\text{år}')),
       S(TD + ', lös ut \\(\\Delta t_0\\)', P('Besättningen är med vid både avfärd och ankomst och mäter egentiden.'),
         M('\\Delta t_0=\\Delta t\\sqrt{1-0{,}90^2}'), M('=4{,}67\\ \\text{år}\\cdot0{,}436\\approx2{,}0\\ \\text{år}'))],
      'a) Ungefär 4,7 år enligt jorden. b) Ungefär 2,0 år enligt besättningen.', 'Räkna först tiden enligt jorden med \\(t=s/v\\).', 2,
      fig_resa(), formaga=('procedur', 'modellering'), kg='Svara i år.'),
    U('hur långt pioner hinner i en stråle', EGEN,
      '<p>Pioner bildas i ett strålrör och rör sig med farten \\(0{,}95c\\). En pion i vila har medellivslängden 26 ns.</p>{FIG}'
      '<p>Hur lång sträcka hinner en pion i genomsnitt färdas i röret innan den sönderfaller?</p>',
      Num(PION[0], 'm', 0.4),
      [givet('\\(\\Delta t_0=26\\) ns, \\(v=0{,}95c\\). Sökt: sträckan \\(s\\) mätt i laboratoriet.'),
       S(TD, M('\\Delta t=\\frac{26\\ \\text{ns}}{\\sqrt{1-0{,}95^2}}=\\frac{26\\ \\text{ns}}{0{,}312}=83\\ \\text{ns}')),
       S('Sträcka: \\(s=v\\,\\Delta t\\)', M('s=0{,}95\\cdot3{,}00\\cdot10^8\\ \\text{m/s}\\cdot83\\cdot10^{-9}\\ \\text{s}'), M('s\\approx24\\ \\text{m}'),
         P('Utan tidsdilatation skulle pionen bara hinna 7,4 m.'))],
      'Pionen hinner ungefär 24 m.', 'Räkna först livslängden mätt i laboratoriet.', 2,
      fig_pion(), formaga=('procedur', 'modellering')),
    U('astronautens puls sedd från jorden', TOLKA,
      '<p>En astronaut har pulsen 60 slag per minut enligt sin egen klocka. Rymdskeppet rör sig med farten \\(0{,}80c\\) i förhållande till jorden.</p>'
      '<p>Vilken puls har astronauten enligt klockor på jorden?</p>',
      Num(36, 'slag/min', 0.4),
      [givet('60 slag på \\(\\Delta t_0=1\\) min ombord, \\(v=0{,}80c\\). Sökt: antal slag per minut enligt jorden.'),
       S(TD, M('\\Delta t=\\frac{1\\ \\text{min}}{\\sqrt{1-0{,}80^2}}=\\frac{1\\ \\text{min}}{0{,}60}=1{,}67\\ \\text{min}'),
         P('De 60 slagen tar 1,67 minuter enligt jorden.')),
       S('Puls: antal slag delat med tiden', M('\\frac{60\\ \\text{slag}}{1{,}67\\ \\text{min}}=36\\ \\text{slag/min}'),
         P('Allt i skeppet går långsammare sett från jorden, även hjärtat.'))],
      'Pulsen är 36 slag per minut enligt jorden.', 'Hur lång tid tar 60 hjärtslag enligt jorden?', 2,
      None, formaga=('procedur', 'begrepp'), kg='Svara i slag per minut.'),
    U('en timme ombord vid 0,10c', GAMMA,
      '<p>Ett rymdskepp rör sig med farten \\(0{,}10c\\) i förhållande till jorden. Ombord går det 1,0 timme.</p>'
      '<p>Hur många sekunder längre än en timme går det enligt klockor på jorden?</p>',
      Num(EXTRA, 's', 0.2),
      [givet('\\(\\Delta t_0=1{,}0\\) h \\(=3600\\) s, \\(v=0{,}10c\\). Sökt: \\(\\Delta t-\\Delta t_0\\).'),
       S(TD, M('\\Delta t=\\frac{3600\\ \\text{s}}{\\sqrt{1-0{,}10^2}}=\\frac{3600\\ \\text{s}}{0{,}99499}=3618\\ \\text{s}')),
       S('Skillnaden', M('\\Delta t-\\Delta t_0=3618-3600\\approx18\\ \\text{s}'),
         P('Även vid en tiondel av ljusfarten är effekten liten, ungefär en halv procent.'))],
      'Det går ungefär 18 s längre enligt jorden.', 'Räkna med många decimaler i roten. Skillnaden är liten.', 2,
      None, formaga=('procedur',)),
]
