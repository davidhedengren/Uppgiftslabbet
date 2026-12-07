"""Fy1, De fyra fundamentala krafterna (fyra_krafterna). Tio uppgifter, fem på träningsnivå 1 och fem på nivå 2 (2026-12-07).

Området var Fy1:s tunnaste: 17 kort på nivå 1–2, nästan bara frågor av typen ”Vilken kraft …?” utan figur. Här finns
egna sammanhang och figurer: vad som håller ihop solen, tidvattnet, ballongen som lyfter håret, räckvidderna i en tabell
(kvot), gravitationskraften i väteatomen ur den elektriska kraften, krafternas ordning efter styrka, varför den starka
kraften inte märks i vardagen, kraften mellan protonerna men inte neutronerna i en heliumkärna, luftmotståndet på en
fallskärm och den elektriska kraften mellan två protoner när avståndet halveras. Inga konstanter behövs i frågorna.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fyra_krafterna'
VARDESIFFROR = 2
FAM = 'De fyra fundamentala krafterna'
GRA = '#4a5b6a'
LJ = '#7d8b97'

KOUL = 'Coulombs lag: \\(F=k\\cdot\\dfrac{Q_1Q_2}{r^2}\\)'


def pil(p, q, farg=INK, w=2, spets=9):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def kula(x, y, r, farg, tecken='', size=14):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{farg}" stroke="#fff" stroke-width="1.5"/>' + (
        text(x, y + size / 3, tecken, size, fill='#fff', bold=True) if tecken else '')


# ------------------------------------------------------------------ figurer
def fig_solen():
    cx, cy, R = 200, 120, 70
    ut = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#f4c542" stroke="#d9a21b" stroke-width="2"/>'
    for i in range(8):
        a = math.radians(45 * i + 22.5)
        ut += pil((cx + (R + 38) * math.cos(a), cy + (R + 38) * math.sin(a)), (cx + (R + 6) * math.cos(a), cy + (R + 6) * math.sin(a)), GRA, 1.8, 8)
    ut += text(cx, cy + 6, 'het gas', 15, fill=INK, bold=True)
    return svg(400, 240, 'Solen ritad som ett klot av het gas. Pilar runt solen pekar inåt mot dess mitt.', ut)


def fig_tidvatten():
    jx, jy = 120, 110
    ut = (f'<ellipse cx="{jx}" cy="{jy}" rx="82" ry="62" fill="#cfe2f6" stroke="{BLA}" stroke-width="1.6" stroke-dasharray="5 4"/>'
          f'<circle cx="{jx}" cy="{jy}" r="60" fill="#9cbf8a" stroke="{INK}" stroke-width="1.6"/>'
          + text(jx, jy + 5, 'jorden', 14, fill=INK, bold=True)
          + text(jx + 88, jy - 30, 'högvatten', 12, 'start', BLA, True)
          + f'<circle cx="370" cy="{jy}" r="17" fill="#c9d3dc" stroke="{INK}" stroke-width="1.6"/>' + text(370, jy + 40, 'månen', 14, fill=INK, bold=True)
          + text(250, 205, 'inte skalenlig', 11, fill=GRA))
    return svg(420, 220, 'Jorden med ett vattenlager som buktar ut mot månen och på motsatt sida. Månen ligger till höger. Figuren är inte skalenlig.', ut)


def fig_ballong():
    hx, hy = 110, 150
    ut = f'<circle cx="{hx}" cy="{hy}" r="42" fill="#f1d3b8" stroke="{INK}" stroke-width="1.6"/>'
    for i in range(7):
        x0 = hx - 30 + i * 10
        y0 = hy - 30 - (6 if 1 <= i <= 5 else 0)
        ut += f'<path d="M{x0} {y0} Q{x0 + 25 + i * 6} {y0 - 50} {250 - 6 + i * 2} {75 + i * 3}" fill="none" stroke="#6b4a2b" stroke-width="1.6"/>'
    ut += ('<ellipse cx="300" cy="80" rx="42" ry="52" fill="#d9534f" stroke="#a83a36" stroke-width="1.6"/>'
           + linje((300, 132), (305, 210), GRA, 1.2) + text(300, 85, 'ballong', 13, fill='#fff', bold=True))
    return svg(400, 225, 'Ett huvud till vänster. Håret reser sig och böjer sig mot en röd ballong till höger.', ut)


def fig_vateatom():
    ut = (kula(100, 90, 18, ROD, '+', 18) + kula(320, 90, 9, BLA, '−', 13)
          + text(100, 135, 'proton', 13, fill=INK, bold=True) + text(320, 135, 'elektron', 13, fill=INK, bold=True)
          + pil((122, 90), (175, 90), ROD, 2.2) + pil((308, 90), (255, 90), ROD, 2.2)
          + text(210, 172, 'elektrisk kraft: 8,2·10⁻⁸ N', 13, fill=ROD, bold=True)
          + text(210, 195, 'gravitationskraft: ?', 13, fill=GRA, bold=True))
    return svg(420, 210, 'En proton och en elektron i en väteatom drar varandra mot sig. Den elektriska kraften är 8,2 gånger tio upphöjt till minus 8 newton. Gravitationskraften är okänd.', ut)


def fig_helium():
    ut = (kula(190, 95, 22, ROD, 'p') + kula(232, 95, 22, LJ, 'n') + kula(190, 137, 22, LJ, 'n') + kula(232, 137, 22, ROD, 'p')
          + kula(40, 205, 9, ROD) + text(56, 210, 'proton', 13, 'start', INK, True)
          + kula(170, 205, 9, LJ) + text(186, 210, 'neutron', 13, 'start', INK, True))
    return svg(420, 230, 'En heliumkärna med två protoner och två neutroner tätt packade.', ut)


def fig_fallskarm():
    ut = ('<path d="M90 90 Q200 0 310 90 Z" fill="#f0a64a" stroke="#b56d16" stroke-width="1.8"/>'
          + linje((92, 90), (200, 175), GRA, 1.1) + linje((150, 82), (200, 175), GRA, 1.1)
          + linje((250, 82), (200, 175), GRA, 1.1) + linje((308, 90), (200, 175), GRA, 1.1)
          + f'<circle cx="200" cy="184" r="9" fill="{INK}"/>' + linje((200, 193), (200, 225), INK, 4)
          + pil((350, 140), (350, 70), BLA, 2.6) + text(360, 100, 'luftmotstånd', 13, 'start', BLA, True)
          + pil((200, 232), (200, 290), ROD, 2.6) + text(212, 270, 'tyngdkraft', 13, 'start', ROD, True))
    return svg(470, 305, 'En fallskärmshoppare med utvecklad fallskärm. Luftmotståndet pekar uppåt och tyngdkraften nedåt.', ut)


def fig_protoner():
    ut = (kula(120, 80, 20, ROD, '+', 18) + kula(300, 80, 20, ROD, '+', 18)
          + pil((98, 80), (40, 80), INK, 2.4) + pil((322, 80), (380, 80), INK, 2.4)
          + text(60, 66, '58 N', 13, fill=INK, bold=True) + text(360, 66, '58 N', 13, fill=INK, bold=True)
          + linje((120, 125), (300, 125), GRA, 1.3) + linje((120, 117), (120, 133), GRA, 1.3) + linje((300, 117), (300, 133), GRA, 1.3)
          + text(210, 150, '2,0 fm', 14, fill=GRA, bold=True))
    return svg(420, 170, 'Två protoner 2,0 femtometer från varandra stöter bort varandra med den elektriska kraften 58 newton.', ut)


TABELL = ('<table class="data"><tr><th>Kraft</th><th>Räckvidd</th></tr>'
          '<tr><td>gravitationen</td><td>obegränsad</td></tr>'
          '<tr><td>den elektromagnetiska kraften</td><td>obegränsad</td></tr>'
          '<tr><td>den starka kraften</td><td>ungefär \\(10^{-15}\\) m</td></tr>'
          '<tr><td>den svaga kraften</td><td>ungefär \\(10^{-18}\\) m</td></tr></table>')

STARK_KORT = 'Den starka kraften verkar bara inne i atomkärnor. Den räcker inte längre än ungefär en kärnas storlek.'
SVAG_KORT = 'Den svaga kraften verkar bara inne i atomkärnor och orsakar till exempel betasönderfall.'

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vad som håller ihop solen', FAM,
      '<p>Solen är ett jättelikt klot av het gas.</p>{FIG}<p>Vilken av de fyra fundamentala krafterna håller ihop gasen så att solen inte sprids ut i rymden?</p>',
      Alt([('Den starka kraften', False, STARK_KORT),
           ('Gravitationen', True, 'Solen har enorm massa, och all gas dras in mot mitten av gravitationen.'),
           ('Den elektromagnetiska kraften', False, 'Gasen innehåller lika mycket positiv som negativ laddning, så de elektriska krafterna tar ut varandra på stora avstånd.'),
           ('Den svaga kraften', False, SVAG_KORT)]),
      [S('Vilka krafter når över stora avstånd?', P('Bara gravitationen och den elektromagnetiska kraften har obegränsad räckvidd. '
                                                   'Den starka och den svaga kraften verkar bara inne i atomkärnor.')),
       S('Gasen är oladdad som helhet men har stor massa', P('De elektriska krafterna tar ut varandra. Gravitationen verkar på all massa och drar alltid ihop, '
                                                            'så den håller ihop solen.'))],
      'Gravitationen håller ihop solen.', 'Vilka krafter når över så stora avstånd som solens storlek? Vilken av dem kan inte tas ut av motsatt laddning?', 1,
      fig_solen(), formaga=('begrepp',)),
    U('vad som orsakar tidvattnet', FAM,
      '<p>Vid kusten stiger och sjunker havsytan ungefär två gånger per dygn. Det kallas tidvatten och beror på månen.</p>{FIG}'
      '<p>Vilken av de fyra fundamentala krafterna orsakar tidvattnet?</p>',
      Alt([('Den elektromagnetiska kraften', False, 'Månen och haven är oladdade som helhet. Det är månens massa som spelar roll.'),
           ('Den svaga kraften', False, SVAG_KORT),
           ('Gravitationen', True, 'Månens gravitation drar olika mycket i havet på olika sidor av jorden.'),
           ('Den starka kraften', False, STARK_KORT)]),
      [S('Månen påverkar jorden på avstånd', P('Avståndet till månen är ungefär 380 000 km. Bara gravitationen och den elektromagnetiska kraften når så långt.')),
       S('Månens massa drar i havet', P('Månen är oladdad som helhet, men den har stor massa. Dess gravitation drar i havet, '
                                        'och vattnet buktar ut mot månen och på motsatt sida.'))],
      'Gravitationen orsakar tidvattnet.', 'Vad har månen som påverkar jorden på så långt avstånd?', 1,
      fig_tidvatten(), formaga=('begrepp',)),
    U('räckvidden för den starka och den svaga kraften', FAM,
      '<p>Tabellen visar ungefär hur långt de fyra fundamentala krafterna når.</p>' + TABELL
      + '<p>Hur många gånger längre räckvidd har den starka kraften än den svaga?</p>',
      Num(1000, None, 1e-6),
      [givet('Den starka kraftens räckvidd är ungefär \\(10^{-15}\\) m och den svaga kraftens ungefär \\(10^{-18}\\) m. Sökt: kvoten mellan räckvidderna.'),
       S('Dela räckvidderna: \\(\\dfrac{10^{a}}{10^{b}}=10^{a-b}\\)', M('\\dfrac{10^{-15}\\ \\text{m}}{10^{-18}\\ \\text{m}}=10^{-15-(-18)}=10^{3}=1000'))],
      'Den starka kraften når ungefär 1000 gånger längre än den svaga.', 'Dela den starka kraftens räckvidd med den svaga kraftens.', 1,
      None, formaga=('procedur',)),
    U('ballongen som lyfter håret', FAM,
      '<p>Du gnider en ballong mot håret. När du sedan håller ballongen nära huvudet reser sig håret mot ballongen.</p>{FIG}'
      '<p>Vilken av de fyra fundamentala krafterna lyfter håret?</p>',
      Alt([('Gravitationen', False, 'Gravitationen mellan ballongen och håret är alldeles för svag. Dessutom drar jordens gravitation håret nedåt.'),
           ('Den starka kraften', False, STARK_KORT),
           ('Den svaga kraften', False, SVAG_KORT),
           ('Den elektromagnetiska kraften', True, 'Ballongen och håret har fått laddningar av olika slag och dras mot varandra elektriskt.')]),
      [S('Gnidningen flyttar elektroner', P('När ballongen gnids mot håret går elektroner över från håret till ballongen. '
                                           'Ballongen blir negativt laddad och håret positivt.')),
       S('Olika laddningar attraherar varandra', P('Den elektriska kraften mellan ballongen och håret är större än tyngdkraften på hårstråna, så håret lyfts.'))],
      'Den elektromagnetiska kraften lyfter håret.', 'Vad händer med laddningarna när du gnider ballongen mot håret?', 1,
      fig_ballong(), formaga=('begrepp',)),
    U('gravitationskraften i väteatomen', FAM,
      '<p>I en väteatom drar protonen och elektronen varandra mot sig, både med en elektrisk kraft och med gravitationskraft. '
      'Den elektriska kraften är \\(8{,}2\\cdot10^{-8}\\) N och ungefär \\(2{,}3\\cdot10^{39}\\) gånger större än gravitationskraften.</p>{FIG}'
      '<p>Hur stor är gravitationskraften mellan protonen och elektronen?</p>',
      Num(8.2e-8 / 2.3e39, 'N', 1e-6),
      [givet('Elektrisk kraft \\(F_e=8{,}2\\cdot10^{-8}\\) N, \\(F_e=2{,}3\\cdot10^{39}\\cdot F_g\\). Sökt: gravitationskraften \\(F_g\\).'),
       S('Dela den elektriska kraften med kvoten: \\(F_g=\\dfrac{F_e}{2{,}3\\cdot10^{39}}\\)',
         M('F_g=\\dfrac{8{,}2\\cdot10^{-8}\\ \\text{N}}{2{,}3\\cdot10^{39}}\\approx3{,}6\\cdot10^{-47}\\ \\text{N}'),
         P('Gravitationskraften är så liten att man kan bortse från den när man beskriver atomen.'))],
      'Gravitationskraften är ungefär \\(3{,}6\\cdot10^{-47}\\) N.', 'Den elektriska kraften är ett visst antal gånger större. Vilket räknesätt ger då den mindre kraften?', 1,
      fig_vateatom(), formaga=('procedur',)),
    U('krafterna ordnade efter styrka', FAM,
      '<p>Jämför de fyra fundamentala krafterna mellan två protoner som ligger tätt intill varandra i en atomkärna.</p>'
      '<p>Vilket alternativ visar krafterna i ordning från starkast till svagast?</p>',
      Alt([('Den elektromagnetiska – den starka – gravitationen – den svaga', False, 'Den starka kraften är starkare än den elektromagnetiska, annars skulle kärnan inte hålla ihop. Gravitationen är svagast av alla.'),
           ('Gravitationen – den elektromagnetiska – den starka – den svaga', False, 'Gravitationen är den svagaste av de fyra krafterna, inte den starkaste.'),
           ('Den starka – den elektromagnetiska – den svaga – gravitationen', True, 'Den starka kraften håller ihop kärnan trots den elektriska repulsionen, och gravitationen är svagast.'),
           ('Den starka – den svaga – den elektromagnetiska – gravitationen', False, 'Den svaga kraften är mycket svagare än den elektromagnetiska.')]),
      [S('Den starka kraften vinner över den elektriska', P('Protonerna stöter bort varandra elektriskt, men kärnan hålls ändå ihop. Den starka kraften är därför starkast.')),
       S('Den svaga kraften och gravitationen', P('Den svaga kraften är mycket svagare än den elektromagnetiska. Gravitationen är den överlägset svagaste, '
                                                   'ungefär \\(10^{-38}\\) gånger den starka kraften.'))],
      'Den starka kraften, den elektromagnetiska, den svaga och sist gravitationen.', 'Vilken kraft vinner när protonerna i en kärna stöter bort varandra? Vilken kraft är svagast av alla?', 2,
      None, formaga=('begrepp',)),
    U('varför den starka kraften inte märks i vardagen', FAM,
      '<p>Den starka kraften är den starkaste av de fyra fundamentala krafterna. Ändå märker vi inget av den när vi lyfter, skjuter eller drar i saker.</p>'
      '<p>Vad är förklaringen?</p>',
      Alt([('Den verkar bara på avstånd som är ungefär lika stora som en atomkärna', True, 'Utanför kärnan har den starka kraften i princip ingen verkan alls.'),
           ('Den verkar bara inne i solen och andra stjärnor', False, 'Den starka kraften håller ihop alla atomkärnor, även här på jorden.'),
           ('Den verkar bara mellan elektroner, som är för små för att märkas', False, 'Den starka kraften verkar mellan kvarkar, alltså mellan protoner och neutroner, inte på elektroner.'),
           ('Attraktion och repulsion tar ut varandra', False, 'Det gäller den elektriska kraften i oladdade föremål. Den starka kraften har i stället mycket kort räckvidd.')]),
      [S('Räckvidden är mycket kort', P('Den starka kraften verkar bara på avstånd kring \\(10^{-15}\\) m, ungefär storleken av en atomkärna.')),
       S('Vardagens krafter verkar mellan atomer', P('När vi lyfter eller skjuter verkar krafter mellan atomerna i händerna och i föremålet. '
                                                    'Atomerna är ungefär \\(10^{-10}\\) m stora, så den starka kraften når inte mellan dem.'))],
      'Den starka kraften når bara ungefär lika långt som en atomkärnas storlek.', 'Hur långt når den starka kraften jämfört med en atom?', 2,
      None, formaga=('begrepp', 'resonemang')),
    U('kraften mellan protonerna i en heliumkärna', FAM,
      '<p>En heliumkärna består av två protoner och två neutroner.</p>{FIG}'
      '<p>Vilken kraft verkar mellan de två protonerna men inte mellan de två neutronerna?</p>',
      Alt([('Den starka kraften', False, 'Den starka kraften verkar både mellan protoner och mellan neutroner.'),
           ('Gravitationen', False, 'Gravitationen verkar mellan allt som har massa, även mellan neutronerna.'),
           ('Den svaga kraften', False, 'Den svaga kraften påverkar både protoner och neutroner.'),
           ('Den elektriska kraften', True, 'Protonerna är laddade och stöter bort varandra. Neutronerna är oladdade.')]),
      [S('Neutronerna är oladdade', P('Den elektriska kraften verkar bara mellan laddningar. Två neutroner påverkar inte varandra elektriskt.')),
       S('De andra krafterna verkar på alla nukleoner', P('Gravitationen verkar på all massa. Den starka kraften håller ihop både protoner och neutroner, '
                                                         'och den svaga kraften påverkar båda.'))],
      'Den elektriska kraften verkar mellan protonerna men inte mellan neutronerna.', 'Vad skiljer en proton från en neutron?', 2,
      fig_helium(), formaga=('begrepp',)),
    U('luftmotståndet på en fallskärm', FAM,
      '<p>En fallskärmshoppare har vecklat ut fallskärmen och bromsas av luftmotståndet.</p>{FIG}'
      '<p>Vilken av de fyra fundamentala krafterna ligger bakom luftmotståndet?</p>',
      Alt([('Gravitationen', False, 'Gravitationen drar hopparen nedåt. Luftmotståndet verkar uppåt och bromsar.'),
           ('Den elektromagnetiska kraften', True, 'Luftmolekylerna stöter mot tyget. Det är krafter mellan atomernas elektroner, alltså elektromagnetiska krafter.'),
           ('Den starka kraften', False, STARK_KORT),
           ('Den svaga kraften', False, SVAG_KORT)]),
      [S('Luftmotstånd uppstår när luft stöter mot skärmen', P('Skärmen trycker undan luftmolekyler, och molekylerna trycker tillbaka på tyget.')),
       S('Kontaktkrafter är elektromagnetiska', P('När molekylerna kommer nära tygets atomer stöter elektronerna bort varandra. '
                                                 'Alla kontaktkrafter, som luftmotstånd, friktion och normalkraft, är elektromagnetiska.'))],
      'Den elektromagnetiska kraften ligger bakom luftmotståndet.', 'Vad händer mellan luftmolekylerna och tygets atomer när de möts?', 2,
      fig_fallskarm(), formaga=('begrepp',)),
    U('kraften mellan två protoner på halva avståndet', FAM,
      '<p>Två protoner i en atomkärna är 2,0 fm från varandra. De stöter bort varandra med den elektriska kraften 58 N.</p>{FIG}'
      '<p>Hur stor blir den elektriska kraften om avståndet i stället är 1,0 fm?</p>',
      Num(232, 'N', 1e-6),
      [givet('\\(F_1=58\\) N vid \\(r_1=2{,}0\\) fm. Sökt: kraften \\(F_2\\) vid \\(r_2=1{,}0\\) fm. Laddningarna är desamma.'),
       S(KOUL, P('Kraften är omvänt proportionell mot kvadraten på avståndet. Halva avståndet ger \\(2^2=4\\) gånger större kraft.'),
         M('F_2=4\\cdot58\\ \\text{N}=232\\ \\text{N}\\approx230\\ \\text{N}'))],
      'Den elektriska kraften blir ungefär 230 N.', 'Hur många gånger mindre är avståndet? Hur beror kraften i Coulombs lag på avståndet?', 2,
      fig_protoner(), formaga=('begrepp', 'procedur')),
]
