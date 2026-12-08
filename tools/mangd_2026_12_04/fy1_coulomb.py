"""Fy1, Coulombs lag (coulomb), tio uppgifter, åtta på nivå 1 och två på nivå 2 (2026-12-08).

Området hade 49 kort på nivå 1–2 men bara 6 på nivå 1, och de flesta korten var Coulombs lag med två kulor och
omräkning av nC och cm. Här finns grundkort: vilka par som stöter bort varandra (figur), kraftpilar mellan olika stora
laddningar (figur), elektroskopet (figur), stöten från dörrhandtaget, extra elektroner i en kam, ballonger som flyttas
isär, en direkt insättning i Coulombs lag (figur) och en resulterande kraft ur två pilar (figur). På nivå 2 en laddning
mellan en positiv och en negativ laddning (figur) och en kula som svävar ovanför en annan (figur).
Konstanterna k, e och g står inte i texten.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Num, M, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'coulomb'
VARDESIFFROR = 2
CL = 'Coulombs lag'
RES = 'Kraftresultant från flera laddningar'
LED = 'Ledare, influens och laddningsutjämning'
K = 8.99e9
E = 1.602e-19
G = 9.82
GRA = '#4a5b6a'
LAG = 'Coulombs lag: \\(F=k\\dfrac{|Q_1Q_2|}{r^2}\\)'


def pil(p, q, farg=INK, w=2.6, spets=11):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def kula(x, y, tecken, r=15):
    farg, fyll = (ROD, '#fbe0e0') if tecken == '+' else (BLA, '#dfe9f8')
    ut = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fyll}" stroke="{farg}" stroke-width="2.4"/>'
    ut += linje((x - 6, y), (x + 6, y), farg, 2.6)
    if tecken == '+':
        ut += linje((x, y - 6), (x, y + 6), farg, 2.6)
    return ut


def matt(x1, x2, y, s):
    return (linje((x1, y), (x2, y), GRA, 1.3) + linje((x1, y - 6), (x1, y + 6), GRA, 1.2)
            + linje((x2, y - 6), (x2, y + 6), GRA, 1.2) + text((x1 + x2) / 2, y - 7, s, 14, 'middle', GRA))


# ------------------------------------------------------------------ figurer
def fig_par():
    ut = ''
    for i, (a, b) in enumerate((('+', '+'), ('+', '-'), ('-', '-'))):
        x0 = 30 + 140 * i
        ut += f'<rect x="{x0}" y="20" width="120" height="90" rx="8" fill="none" stroke="#cfd6de" stroke-width="1.2"/>'
        ut += kula(x0 + 32, 62, a) + kula(x0 + 88, 62, b) + text(x0 + 60, 132, f'par {i + 1}', 15, 'middle', INK, True)
    return svg(450, 150, 'Tre par av laddade kulor. Par 1: två positiva. Par 2: en positiv och en negativ. Par 3: två negativa.', ut)


def fig_pilar():
    ut = ''
    for i, (vl, hl, inat) in enumerate(((36, 36, True), (75, 25, True), (36, 36, False))):
        y = 42 + 82 * i
        ut += text(22, y + 5, f'{i + 1}', 16, 'middle', INK, True)
        ut += kula(150, y, '+') + kula(300, y, '-')
        if inat:
            ut += pil((166, y), (166 + vl, y), INK) + pil((284, y), (284 - hl, y), INK)
        else:
            ut += pil((134, y), (134 - vl, y), INK) + pil((316, y), (316 + hl, y), INK)
        ut += text(150, y + 32, '+2 nC', 13, 'middle', GRA) + text(300, y + 32, '−6 nC', 13, 'middle', GRA)
    return svg(450, 260, 'Tre bilder av samma två kulor, +2 nC till vänster och −6 nC till höger, med kraftpilar. '
                         'Bild 1: lika långa pilar mot varandra. Bild 2: pilar mot varandra, pilen på +2 nC är tre gånger så '
                         'lång. Bild 3: lika långa pilar bort från varandra.', ut)


def fig_elektroskop():
    d = 26
    ut = (f'<path d="M150 {230 + d} L150 {110 + d} Q150 {84 + d} 180 {84 + d} L260 {84 + d} Q290 {84 + d} 290 {110 + d} '
          f'L290 {230 + d} Z" fill="#f6f8fb" stroke="{GRA}" stroke-width="1.6"/>' + linje((130, 230 + d), (310, 230 + d), GRA, 2))
    ut += linje((220, 60 + d), (220, 160 + d), INK, 3) + f'<circle cx="220" cy="{52 + d}" r="11" fill="#d9dee5" stroke="{INK}" stroke-width="2"/>'
    ut += linje((220, 160 + d), (196, 206 + d), INK, 2.4) + linje((220, 160 + d), (244, 206 + d), INK, 2.4)
    a, b = (232, 72), (400, 24)
    ut += linje(a, b, INK, 16) + linje(a, b, '#e9dcc6', 12)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
    for i in range(5):
        t = 0.2 + 0.16 * i
        x, y = a[0] + t * (b[0] - a[0]) + 17 * nx, a[1] + t * (b[1] - a[1]) + 17 * ny
        ut += text(x, y + 5, '−', 16, 'middle', BLA, True)
    ut += text(360, 76, 'laddad stav', 13, 'middle', GRA)
    ut += text(140, 190 + d, 'blad', 13, 'end', GRA) + linje((144, 186 + d), (194, 196 + d), GRA, 1)
    return svg(450, 276, 'Ett elektroskop: en metallstav med en kula i toppen och två tunna metallblad i nedre änden, inuti '
                         'en glasburk. En negativt laddad stav nuddar kulan, och bladen står isär.', ut)


def fig_coulomb():
    ut = kula(110, 70, '+', 18) + kula(340, 70, '+', 18) + matt(110, 340, 26, '0,30 m')
    ut += text(110, 116, '+2,0 µC', 15, 'middle', INK, True) + text(340, 116, '+5,0 µC', 15, 'middle', INK, True)
    return svg(450, 136, 'Två positiva laddningar, +2,0 µC och +5,0 µC, på avståndet 0,30 m.', ut)


def fig_resultant():
    ut = kula(60, 80, '+', 18) + kula(390, 80, '+', 18) + kula(200, 80, '+', 10)
    ut += pil((212, 80), (302, 80), ROD) + text(258, 64, '3,0 mN', 14, 'middle', ROD, True)
    ut += pil((188, 80), (158, 80), BLA) + text(158, 64, '1,0 mN', 14, 'middle', BLA, True)
    ut += text(200, 120, 'liten kula', 13, 'middle', GRA)
    return svg(450, 140, 'En liten positiv kula mellan två positiva kulor. Kraften från den vänstra kulan är 3,0 mN åt höger '
                         'och kraften från den högra kulan är 1,0 mN åt vänster.', ut)


def fig_tre():
    ut = kula(70, 80, '+', 18) + kula(220, 80, '+', 10) + kula(370, 80, '-', 18)
    ut += matt(70, 220, 30, '3,0 cm') + matt(220, 370, 30, '3,0 cm')
    ut += (text(70, 124, '+4,0 nC', 14, 'middle', INK, True) + text(220, 124, '+1,0 nC', 14, 'middle', INK, True)
           + text(370, 124, '−2,0 nC', 14, 'middle', INK, True))
    return svg(450, 140, 'Tre laddningar på en rad: +4,0 nC till vänster, +1,0 nC i mitten och −2,0 nC till höger. '
                         'Avståndet mellan grannarna är 3,0 cm.', ut)


def fig_svav():
    ut = linje((120, 210), (330, 210), GRA, 2) + linje((225, 210), (225, 186), GRA, 3)
    ut += kula(225, 170, '+', 16) + kula(225, 66, '+', 16)
    ut += linje((280, 66), (280, 170), GRA, 1.3) + linje((272, 66), (288, 66), GRA, 1.2) + linje((272, 170), (288, 170), GRA, 1.2)
    ut += text(292, 123, '5,0 cm', 14, 'start', GRA)
    ut += text(200, 70, '1,0 g', 14, 'end', INK, True) + text(200, 174, 'fast', 14, 'end', GRA)
    return svg(450, 230, 'En kula med massan 1,0 g svävar 5,0 cm rakt ovanför en fastsatt kula. Båda är positivt laddade.', ut)


def uppgifter():
    F7 = K * 2.0e-6 * 5.0e-6 / 0.30 ** 2
    F9a = K * 4.0e-9 * 1.0e-9 / 0.03 ** 2
    F9b = K * 2.0e-9 * 1.0e-9 / 0.03 ** 2
    q10 = 0.05 * math.sqrt(1.0e-3 * G / K)
    return [
    U('vilka par stöter bort varandra', CL,
      '<p>Figuren visar tre par av laddade kulor.</p>{FIG}<p>Vilka par stöter bort varandra?</p>',
      Alt([('Par 1 och par 3', True, 'Båda paren har laddningar av samma slag.'),
           ('Bara par 2', False, 'I par 2 är laddningarna olika, och då dras kulorna mot varandra.'),
           ('Bara par 1', False, 'Två negativa laddningar stöter också bort varandra.'),
           ('Alla tre paren', False, 'En positiv och en negativ laddning dras mot varandra.')]),
      [S('Regeln för laddningar', P('Lika laddningar stöter bort varandra. Olika laddningar dras mot varandra.')),
       S('Gå igenom paren', P('Par 1 har två positiva och par 3 två negativa laddningar. De stöter bort varandra. Par 2 dras '
         'mot varandra.'))],
      'Par 1 och par 3 stöter bort varandra.', 'Vilka par har laddningar av samma slag?', 1,
      fig_par(), raknare=False, formaga=('begrepp',)),
    U('kraftpilarna mellan två laddningar', CL,
      '<p>Kulorna har laddningarna +2 nC och −6 nC. I figuren har tre elever ritat kraftpilarna på kulorna.</p>{FIG}'
      '<p>I vilken bild är pilarna rätt ritade?</p>',
      Alt([('Bild 1', True, 'Kulorna dras mot varandra, och krafterna är lika stora.'),
           ('Bild 2', False, 'Krafterna är lika stora fast laddningarna är olika. Det är Newtons tredje lag.'),
           ('Bild 3', False, 'Olika laddningar dras mot varandra, så pilarna ska peka mot den andra kulan.'),
           ('Ingen av bilderna', False, 'Bild 1 visar lika stora krafter mot varandra, och det stämmer.')]),
      [S('Riktningen', P('Laddningarna är olika, så kulorna dras mot varandra. Pilarna pekar mot den andra kulan.')),
       S('Storleken', P('Coulombs lag ger samma kraft på båda kulorna, eftersom produkten \\(|Q_1Q_2|\\) är densamma. '
         'Kraften och motkraften är alltid lika stora.'))],
      'Bild 1 är rätt: lika långa pilar mot varandra.', 'Är kraften på den mindre laddningen mindre?', 1,
      fig_pilar(), raknare=False, formaga=('begrepp',)),
    U('elektroskopets blad', LED,
      '<p>En negativt laddad stav nuddar kulan på ett elektroskop. Då slår de två tunna metallbladen ut.</p>{FIG}'
      '<p>Varför slår bladen ut?</p>',
      Alt([('Bladen får laddning av samma slag och stöter bort varandra', True,
            'Elektroner flyttar från staven ner i bladen, så båda blir negativa.'),
           ('Bladen får olika laddning och stöts isär', False, 'Olika laddningar dras mot varandra.'),
           ('Bladen dras mot den laddade staven', False, 'Staven är ovanför och påverkar bladen åt samma håll.'),
           ('Bladen blir varma och utvidgas', False, 'Det är laddningen som får dem att röra sig.')]),
      [S('Elektroner flyttar', P('Staven har för många elektroner. När den nuddar kulan flyttar en del elektroner över till '
         'metallen och sprids ner i bladen.')),
       S('Lika laddningar stöter bort varandra', P('Båda bladen blir negativt laddade och stöter bort varandra.'))],
      'Bladen blir laddade med samma slags laddning och stöter bort varandra.', 'Vilken laddning får bladen?', 1,
      fig_elektroskop(), raknare=False, formaga=('begrepp',)),
    U('stöten från dörrhandtaget', LED,
      '<p>Du har gått över en mjuk matta i strumplästen. När du tar i ett dörrhandtag av metall känner du en liten stöt.</p>'
      '<p>Vad händer?</p>',
      Alt([('Du har blivit laddad, och laddningen jämnas ut när elektroner hoppar mellan dig och handtaget', True,
            'Metallen leder, så laddningen jämnas ut på en gång.'),
           ('Handtaget är laddat från elnätet', False, 'Ett dörrhandtag är inte kopplat till elnätet.'),
           ('Metallen är magnetisk och ger en stöt', False, 'Stöten beror på laddning, inte på magnetism.'),
           ('Mattan skickar ström genom dig till handtaget', False, 'Mattan är inte kopplad till något. Det är du som '
            'har fått laddning när du gick.')]),
      [S('Du blir laddad', P('När strumporna gnids mot mattan flyttas elektroner mellan dem. Du får ett överskott eller ett '
         'underskott av elektroner.')),
       S('Laddningen jämnas ut', P('Handtaget är en ledare. När handen kommer nära hoppar elektroner mellan dig och handtaget, '
         'och det känns som en liten stöt.'))],
      'Du har blivit laddad, och laddningen jämnas ut genom handtaget.', 'Vad händer när strumporna gnids mot mattan?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('extra elektroner i kammen', LED,
      '<p>En plastkam har efter kamningen laddningen −3,2\u00a0nC.</p><p>Hur många extra elektroner har kammen?</p>',
      Num(3.2e-9 / E, None, 3.2e-9 / E * 0.01),
      [givet('\\(Q=-3{,}2\\ \\text{nC}=-3{,}2\\cdot10^{-9}\\) C. Elektronens laddning: \\(-e\\), där '
             '\\(e=1{,}602\\cdot10^{-19}\\) C. Sökt: antalet extra elektroner \\(N\\).'),
       S('Laddningen är ett antal elementarladdningar: \\(Q=Ne\\)',
         M('N=\\dfrac{3{,}2\\cdot10^{-9}\\ \\text{C}}{1{,}602\\cdot10^{-19}\\ \\text{C}}\\approx2{,}0\\cdot10^{10}'))],
      'Kammen har ungefär \\(2{,}0\\cdot10^{10}\\) extra elektroner.', 'Hur stor laddning har en elektron?', 1,
      None, formaga=('procedur',)),
    U('ballongerna flyttas isär', CL,
      '<p>Två laddade ballonger stöter bort varandra med kraften 0,36 mN. Avståndet mellan dem tredubblas, och laddningarna '
      'är desamma.</p><p>Hur stor blir kraften?</p>',
      Num(0.04, 'mN', 0.0004),
      [S('Kraften är omvänt proportionell mot \\(r^2\\)', P('I Coulombs lag står \\(r^2\\) i nämnaren. Tre gånger så långt '
         'avstånd ger \\(3^2=9\\) gånger så liten kraft.')),
       S('Räkna', M('F=\\dfrac{0{,}36\\ \\text{mN}}{9}=0{,}040\\ \\text{mN}'))],
      'Kraften blir 0,040 mN.', 'Vad händer med \\(r^2\\) när avståndet tredubblas?', 1,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('kraften mellan två mikrocoulomb', CL,
      '<p>Figuren visar två laddningar.</p>{FIG}<p>Hur stor är kraften mellan dem?</p>',
      Num(F7, 'N', F7 * 0.01),
      [givet('\\(Q_1=2{,}0\\cdot10^{-6}\\) C, \\(Q_2=5{,}0\\cdot10^{-6}\\) C, \\(r=0{,}30\\) m, '
             '\\(k=8{,}99\\cdot10^{9}\\ \\text{N}\\,\\text{m}^2/\\text{C}^2\\). Sökt: kraften \\(F\\).'),
       S(LAG, M('F=8{,}99\\cdot10^{9}\\cdot\\dfrac{2{,}0\\cdot10^{-6}\\cdot5{,}0\\cdot10^{-6}}{0{,}30^2}\\ \\text{N}'),
         M('F\\approx1{,}0\\ \\text{N}'))],
      'Kraften är ungefär 1,0 N.', 'Skriv laddningarna i coulomb.', 1,
      fig_coulomb(), formaga=('procedur',)),
    U('resulterande kraft ur två pilar', RES,
      '<p>En liten laddad kula ligger mellan två andra laddade kulor. Figuren visar de två krafterna på den lilla kulan.</p>'
      '{FIG}<p>Hur stor är den resulterande kraften på den lilla kulan?</p>',
      Num(2.0, 'mN', 0.02),
      [S('Krafterna är motriktade', P('Kraften åt höger är 3,0 mN och kraften åt vänster 1,0 mN. Den resulterande kraften '
         'blir skillnaden.')),
       S('Räkna', M('F=3{,}0\\ \\text{mN}-1{,}0\\ \\text{mN}=2{,}0\\ \\text{mN}'), P('Den är riktad åt höger.'))],
      'Den resulterande kraften är 2,0 mN åt höger.', 'Pekar pilarna åt samma håll?', 1,
      fig_resultant(), raknare=False, formaga=('procedur',)),
    U('laddningen mellan plus och minus', RES,
      '<p>Tre laddningar ligger på en rad.</p>{FIG}<p>Hur stor är den resulterande elektriska kraften på laddningen i '
      'mitten?</p>',
      Num(F9a + F9b, 'N', (F9a + F9b) * 0.01),
      [givet('Mitten: \\(q=1{,}0\\cdot10^{-9}\\) C. Vänster: \\(4{,}0\\cdot10^{-9}\\) C, höger: \\(-2{,}0\\cdot10^{-9}\\) C. '
             'Båda avstånden är \\(r=0{,}030\\) m. Sökt: resulterande kraft.'),
       S('Riktningarna', P('Den vänstra laddningen är positiv och stöter bort mittladdningen åt höger. Den högra är negativ '
         'och drar mittladdningen åt höger. Båda krafterna pekar alltså åt höger.')),
       S(LAG, M('F_1=8{,}99\\cdot10^{9}\\cdot\\dfrac{4{,}0\\cdot10^{-9}\\cdot1{,}0\\cdot10^{-9}}{0{,}030^2}\\ \\text{N}'),
         M('F_1\\approx4{,}0\\cdot10^{-5}\\ \\text{N}'),
         M('F_2=8{,}99\\cdot10^{9}\\cdot\\dfrac{2{,}0\\cdot10^{-9}\\cdot1{,}0\\cdot10^{-9}}{0{,}030^2}\\ \\text{N}'),
         M('F_2\\approx2{,}0\\cdot10^{-5}\\ \\text{N}')),
       S('Lägg ihop krafterna', M('F=4{,}0\\cdot10^{-5}\\ \\text{N}+2{,}0\\cdot10^{-5}\\ \\text{N}'),
         M('F=6{,}0\\cdot10^{-5}\\ \\text{N}'),
         P('Den resulterande kraften är riktad åt höger, mot den negativa laddningen.'))],
      'Den resulterande kraften är \\(6{,}0\\cdot10^{-5}\\) N åt höger.', 'Åt vilket håll drar eller trycker var och en av laddningarna?', 2,
      fig_tre(), formaga=('procedur', 'resonemang')),
    U('kulan som svävar', CL,
      '<p>En kula med massan 1,0 g svävar stilla 5,0 cm rakt ovanför en fastsatt kula. Kulorna har lika stor positiv '
      'laddning.</p>{FIG}<p>Hur stor är laddningen på varje kula?</p>',
      Num(q10, 'C', q10 * 0.01),
      [givet('\\(m=1{,}0\\cdot10^{-3}\\) kg, \\(r=0{,}050\\) m, \\(Q_1=Q_2=Q\\), \\(g=9{,}82\\ \\text{m/s}^2\\). '
             'Sökt: laddningen \\(Q\\).'),
       S(LAG, P('Kulan svävar, så den elektriska kraften är lika stor som tyngdkraften.'), M('k\\dfrac{Q^2}{r^2}=mg')),
       S('Tyngdkraften: \\(F_g=mg\\)', M('mg=1{,}0\\cdot10^{-3}\\cdot9{,}82\\ \\text{N}\\approx9{,}8\\cdot10^{-3}\\ \\text{N}')),
       S('Lös ut \\(Q\\) och sätt in', M('Q=r\\sqrt{\\dfrac{mg}{k}}=0{,}050\\cdot\\sqrt{\\dfrac{9{,}82\\cdot10^{-3}}{8{,}99\\cdot10^{9}}}\\ \\text{C}'),
         M('Q\\approx5{,}2\\cdot10^{-8}\\ \\text{C}=52\\ \\text{nC}'))],
      'Varje kula har laddningen ungefär 5,2·10⁻⁸ C, alltså 52 nC.', 'Vilka två krafter verkar på den översta kulan?', 2,
      fig_svav(), formaga=('procedur', 'resonemang')),
    ]


UPPG = uppgifter()
