"""Fy1, Elektriskt fält (falt). Tio uppgifter, nio på träningsnivå 1 och en på nivå 2 (2026-12-07).

Området hade 54 kort på nivå 1–2 men bara tre på nivå 1, och många kort var samma mening med nya tal (”En positiv
laddning på … påverkas av kraften … Bestäm fältstyrkan.”). Här finns sammanhang, figurer och begrepp: fältstyrkan när
plattavståndet halveras, kraften när laddningen fördubblas, var fältet är starkast enligt fältlinjerna (flerval),
vilken kula som är positiv (flerval), fältet på dubbla avståndet från en laddning, elektronen mellan två plattor
(flerval), kraften på en proton och en elektron i samma fält (flerval), rätt fältbild mellan plattor (flerval),
fältstyrkan vid ett dammkorn och fältet under ett åskmoln. Inga konstanter behövs i frågorna.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'falt'
VARDESIFFROR = 2
KRAFT = 'Fältstyrka och kraft (E = F/q)'
PUNKT = 'Punktladdningens fält'
HOMO = 'Homogent fält mellan plattor (E = U/d)'
PART = 'Laddade partiklar i elektriska fält'
GRA = '#4a5b6a'
GRON = '#2f7d4a'

EFQ = 'Fältstyrka: \\(E=\\dfrac{F}{Q}\\)'
EUD = 'Homogent fält mellan plattor: \\(E=\\dfrac{U}{d}\\)'
EKQ = 'Punktladdningens fält: \\(E=k\\cdot\\dfrac{Q}{r^2}\\)'


def pil(p, q, farg=INK, w=2, spets=9):
    """Pil från p till q med spetsen i q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def platta(x0, x1, y, tecken):
    farg = ROD if tecken == '+' else BLA
    return (f'<rect x="{x0}" y="{y - 4}" width="{x1 - x0}" height="8" fill="{farg}" opacity="0.85"/>'
            + text(x0 - 10, y + 6, tecken, 18, 'end', farg, True))


def laddning(x, y, tecken, r=13, farg=None):
    farg = farg or (ROD if tecken == '+' else BLA if tecken == '−' else GRA)
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{farg}"/>' + text(x, y + 5, tecken, 15, fill='#fff', bold=True)


def plattpar(x0, x1, yt, yb, n=5, upp=False, farg=INK):
    """Plus överst och minus nederst med n fältpilar mellan plattorna (nedåt om inte upp)."""
    ut = platta(x0, x1, yt, '+') + platta(x0, x1, yb, '−')
    for i in range(n):
        x = x0 + (i + 0.5) * (x1 - x0) / n
        a, b = (yt + 10, yb - 10) if not upp else (yb - 10, yt + 10)
        ut += pil((x, a), (x, b), farg, 1.6, 8)
    return ut


# ------------------------------------------------------------------ figurer
def fig_halvera():
    inre = (plattpar(50, 180, 50, 150) + text(115, 180, 'd', 15, fill=INK, bold=True) + text(115, 30, '4000 V/m', 13, fill=BLA, bold=True)
            + plattpar(270, 400, 75, 125, 5) + text(335, 155, 'd/2', 15, fill=INK, bold=True) + text(335, 55, '?', 15, fill=ROD, bold=True)
            + pil((205, 100), (245, 100), GRA, 2) + text(225, 190, 'samma spänning', 12, fill=GRA, bold=True))
    return svg(440, 205, 'Två par parallella plattor med samma spänning. Till vänster är avståndet d och fältstyrkan 4000 volt per meter. '
               'Till höger är avståndet d genom 2 och fältstyrkan okänd.', inre)


def falt_h(x0, x1, ys, farg='#7d8b97'):
    return ''.join(pil((x0, y), (x1, y), farg, 1.4, 8) for y in ys)


def fig_dubbel():
    inre = (falt_h(30, 410, (40, 90, 140, 190)) + text(400, 30, 'E', 15, 'end', GRA, True)
            + f'<rect x="96" y="104" width="68" height="22" fill="#fff"/>' + laddning(130, 115, 'q', 14, ROD) + pil((146, 115), (200, 115), INK, 2.4)
            + text(130, 160, '3,0 mN', 13, fill=BLA, bold=True)
            + f'<rect x="266" y="104" width="68" height="22" fill="#fff"/>' + laddning(300, 115, '2q', 16, ROD) + pil((318, 115), (372, 115), INK, 2.4)
            + text(300, 160, '?', 15, fill=ROD, bold=True))
    return svg(440, 210, 'Ett homogent elektriskt fält åt höger. En laddning q påverkas av kraften 3,0 millinewton. En laddning 2q i samma fält påverkas av en okänd kraft.', inre)


def fig_tathet():
    cx, cy = 200, 140
    ut = ''
    for i in range(8):
        a = math.radians(45 * i)
        ut += pil((cx + 18 * math.cos(a), cy + 18 * math.sin(a)), (cx + 125 * math.cos(a), cy + 125 * math.sin(a)), '#7d8b97', 1.6, 8)
    ut += laddning(cx, cy, '+', 15)
    for n, r, v in (('A', 42, 0), ('B', 72, 0), ('C', 102, 0)):
        x, y = cx + r, cy
        ut += f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>' + text(x, y - 10, n, 14, fill=INK, bold=True)
    return svg(400, 280, 'Fältlinjer som går rakt ut från en positiv laddning. Punkterna A, B och C ligger på samma fältlinje på olika avstånd från laddningen, A närmast och C längst bort.', ut)


def fig_dipol():
    xa, xb, y = 110, 330, 130
    ut = pil((xa + 16, y), (xb - 16, y), '#7d8b97', 1.6, 8)
    for h in (40, 80):
        for s in (-1, 1):
            ym = y + s * h * 1.25
            ut += (f'<path d="M{xa + 12} {y + s * 8} Q{(xa + xb) / 2} {ym + s * h * 0.3} {xb - 12} {y + s * 8}" fill="none" stroke="#7d8b97" stroke-width="1.6"/>')
            # pil på kurvans mitt (t = 0,5), riktad åt höger
            mx, my = (xa + xb) / 2, 0.25 * (y + s * 8) + 0.5 * (ym + s * h * 0.3) + 0.25 * (y + s * 8)
            ut += pil((mx - 10, my), (mx + 6, my), '#7d8b97', 1.6, 8)
    ut += laddning(xa, y, 'A', 16, GRA) + laddning(xb, y, 'B', 16, GRA)
    return svg(440, 260, 'Fältlinjer mellan två laddade kulor A och B. Fältlinjerna börjar vid A och slutar vid B.', ut)


def fig_avstand():
    inre = (laddning(60, 100, '+', 15) + linje((76, 100), (380, 100), '#c9d3dc', 1.4, '5 4')
            + f'<circle cx="190" cy="100" r="4" fill="{INK}"/>' + f'<circle cx="340" cy="100" r="4" fill="{INK}"/>'
            + text(190, 82, '1200 N/C', 13, fill=BLA, bold=True) + text(340, 82, '?', 15, fill=ROD, bold=True)
            + pil((70, 140), (186, 140), GRA, 1.4, 7) + text(128, 160, '10 cm', 13, fill=GRA, bold=True)
            + pil((70, 180), (336, 180), GRA, 1.4, 7) + text(205, 200, '20 cm', 13, fill=GRA, bold=True))
    return svg(420, 215, 'En positiv punktladdning. Fältstyrkan är 1200 newton per coulomb 10 centimeter från laddningen. Fältstyrkan 20 centimeter från laddningen är okänd.', inre)


def fig_elektron():
    inre = (plattpar(80, 340, 50, 190, 6) + f'<rect x="190" y="106" width="40" height="28" fill="#fff"/>' + laddning(210, 120, 'e⁻', 14, BLA)
            + text(360, 125, 'E', 15, 'start', GRA, True))
    return svg(420, 230, 'Två horisontella plattor, den övre positiv och den undre negativ. Fältet pekar nedåt. En elektron befinner sig mitt mellan plattorna.', inre)


def fig_pe():
    inre = (falt_h(30, 410, (40, 100, 160)) + text(400, 30, 'E', 15, 'end', GRA, True)
            + f'<rect x="100" y="86" width="40" height="28" fill="#fff"/>' + laddning(120, 100, 'p⁺', 15, ROD)
            + f'<rect x="280" y="86" width="40" height="28" fill="#fff"/>' + laddning(300, 100, 'e⁻', 15, BLA))
    return svg(440, 185, 'Ett homogent elektriskt fält åt höger med en proton och en elektron i fältet.', inre)


def fig_fyra():
    ut = ''
    for i, (n, typ) in enumerate((('A', 'upp'), ('B', 'ned'), ('C', 'sned'), ('D', 'sida'))):
        x0 = 20 + i * 105
        x1 = x0 + 80
        yt, yb = 50, 140
        ut += platta(x0 + 8, x1, yt, '+') + platta(x0 + 8, x1, yb, '−') + text(x0 + 44, 180, n, 15, fill=INK, bold=True)
        for k in range(3):
            x = x0 + 8 + (k + 0.5) * (x1 - x0 - 8) / 3
            if typ == 'upp':
                ut += pil((x, yb - 10), (x, yt + 10), INK, 1.4, 7)
            elif typ == 'ned':
                ut += pil((x, yt + 10), (x, yb - 10), INK, 1.4, 7)
            elif typ == 'sned':
                xm = x0 + 8 + (x1 - x0 - 8) / 2
                ut += pil((x, yt + 10), (xm + (x - xm) * 0.15, yb - 10), INK, 1.4, 7)
            else:
                y = yt + 22 + k * 23
                ut += pil((x0 + 14, y), (x1 - 6, y), INK, 1.4, 7)
    return svg(440, 200, 'Fyra figurer A till D med en positiv övre platta och en negativ undre platta. I A pekar fältpilarna uppåt, i B rakt nedåt, '
               'i C nedåt men mot mitten av den undre plattan och i D åt höger, längs plattorna.', ut)


def fig_dammkorn():
    inre = (falt_h(30, 410, (40, 90, 140, 190)) + text(400, 30, 'E', 15, 'end', GRA, True)
            + f'<rect x="170" y="100" width="40" height="30" fill="#fff"/>' + f'<circle cx="190" cy="115" r="8" fill="#a07b4f"/>'
            + pil((200, 115), (270, 115), ROD, 2.4) + text(236, 106, 'F', 15, fill=ROD, bold=True) + text(190, 160, 'dammkorn', 13, fill=GRA, bold=True))
    return svg(440, 210, 'Ett dammkorn i ett homogent elektriskt fält åt höger. Den elektriska kraften på dammkornet är riktad åt höger.', inre)


def fig_moln():
    moln = ('<path d="M90 70 C 70 70, 60 45, 90 40 C 95 15, 140 15, 150 35 C 165 15, 215 20, 215 45 C 245 40, 255 70, 230 75 Z" '
            f'fill="#c9d3dc" stroke="{INK}" stroke-width="1.6"/>')
    inre = (moln + f'<rect x="40" y="200" width="340" height="14" fill="#9cbf8a"/>' + linje((40, 200), (380, 200), INK, 1.6)
            + pil((300, 120), (300, 76), GRA, 1.4, 7) + pil((300, 150), (300, 196), GRA, 1.4, 7) + text(310, 140, '1,0 km', 13, 'start', GRA, True)
            + linje((230, 76), (310, 76), '#c9d3dc', 1.2, '4 3')
            + text(160, 125, 'U = 50 MV', 14, fill=BLA, bold=True) + text(210, 232, 'mark', 13, fill=GRA, bold=True))
    return svg(420, 245, 'Ett åskmoln vars underkant ligger 1,0 kilometer över marken. Spänningen mellan molnets underkant och marken är 50 megavolt.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('fältstyrkan när plattavståndet halveras', HOMO,
      '<p>Mellan två parallella plattor är fältstyrkan 4000 V/m. Plattorna flyttas så att avståndet mellan dem blir hälften så stort, '
      'och spänningen mellan dem är densamma.</p>{FIG}<p>Hur stor blir fältstyrkan?</p>',
      Num(8000, 'V/m', 1e-6),
      [givet('\\(E_1=4000\\) V/m vid avståndet \\(d\\). Nytt avstånd \\(d/2\\), samma spänning \\(U\\). Sökt: den nya fältstyrkan \\(E_2\\).'),
       S(EUD, P('Med samma spänning är fältstyrkan omvänt proportionell mot avståndet. Halva avståndet ger dubbla fältstyrkan.'),
         M('E_2=\\dfrac{U}{d/2}=2\\cdot\\dfrac{U}{d}'), M('E_2=2\\cdot4000\\ \\text{V/m}=8000\\ \\text{V/m}'))],
      'Fältstyrkan blir 8000 V/m.', 'Spänningen är densamma. Vad händer med kvoten U/d när d blir hälften så stort?', 1,
      fig_halvera(), formaga=('begrepp',)),
    U('kraften när laddningen fördubblas', KRAFT,
      '<p>En liten laddad kula i ett elektriskt fält påverkas av kraften 3,0 mN. Kulan byts mot en kula med dubbelt så stor laddning, '
      'och fältet är detsamma.</p>{FIG}<p>Hur stor kraft påverkas den nya kulan av?</p>',
      Num(6.0, 'mN', 1e-6),
      [givet('\\(F_1=3{,}0\\) mN för laddningen \\(q\\). Ny laddning \\(2q\\) i samma fält. Sökt: den nya kraften \\(F_2\\).'),
       S(EFQ + ' ger \\(F=QE\\)', P('Fältstyrkan \\(E\\) är densamma, så kraften är proportionell mot laddningen.'),
         M('F_2=2q\\cdot E=2\\cdot3{,}0\\ \\text{mN}=6{,}0\\ \\text{mN}'))],
      'Den nya kulan påverkas av kraften 6,0 mN.', 'Fältet är detsamma. Hur beror kraften på laddningen?', 1,
      fig_dubbel(), formaga=('begrepp',)),
    U('var fältet är starkast enligt fältlinjerna', PUNKT,
      '<p>Figuren visar fältlinjerna runt en positiv laddning. Punkterna A, B och C ligger på olika avstånd från laddningen.</p>{FIG}'
      '<p>I vilken punkt är det elektriska fältet starkast?</p>',
      Alt([('I punkten C', False, 'C ligger längst bort, där fältlinjerna är glesast. Där är fältet svagast.'),
           ('I punkten A', True, 'A ligger närmast laddningen, där fältlinjerna ligger tätast.'),
           ('Fältet är lika starkt i alla tre punkterna', False, 'Fältlinjerna sprider ut sig. Ju längre bort, desto svagare fält.'),
           ('I punkten B', False, 'B ligger mellan A och C. Fältlinjerna är tätare vid A.')]),
      [S('Tätare fältlinjer betyder starkare fält', P('Fältlinjerna sprids ut ju längre från laddningen man kommer. Närmast laddningen ligger de tätast.')),
       S(EKQ, P('Fältstyrkan minskar när avståndet \\(r\\) ökar. A har minst avstånd och därför starkast fält.'))],
      'Fältet är starkast i punkten A.', 'Var ligger fältlinjerna tätast?', 1,
      fig_tathet(), formaga=('begrepp',)),
    U('vilken kula som är positivt laddad', PUNKT,
      '<p>Figuren visar fältlinjerna mellan två laddade kulor A och B. Pilarna visar fältets riktning.</p>{FIG}'
      '<p>Vilken av kulorna är positivt laddad?</p>',
      Alt([('Kula B', False, 'Fältlinjerna slutar vid B. Där finns en negativ laddning.'),
           ('Båda kulorna', False, 'Om båda vore positiva skulle fältlinjerna gå ut från båda och inte gå från den ena till den andra.'),
           ('Kula A', True, 'Fältlinjerna börjar vid A och pekar bort från den. Fältet pekar bort från en positiv laddning.'),
           ('Det går inte att avgöra utan att veta laddningarnas storlek', False, 'Fältets riktning räcker för att avgöra tecknet.')]),
      [S('Fältet pekar bort från positiv och mot negativ laddning', P('Ett elektriskt fält har samma riktning som kraften på en positiv laddning.')),
       S('Läs av pilarna', P('Pilarna går från A till B. Fältlinjerna börjar alltså vid A, som är positiv, och slutar vid B, som är negativ.'))],
      'Kula A är positivt laddad.', 'Pekar fältet bort från eller mot en positiv laddning?', 1,
      fig_dipol(), formaga=('begrepp',)),
    U('fältet på dubbla avståndet från en laddning', PUNKT,
      '<p>På avståndet 10 cm från en liten laddad kula är fältstyrkan 1200 N/C.</p>{FIG}<p>Hur stor är fältstyrkan 20 cm från kulan?</p>',
      Num(300, 'N/C', 1e-6),
      [givet('\\(E_1=1200\\) N/C vid \\(r_1=10\\) cm. Sökt: \\(E_2\\) vid \\(r_2=20\\) cm.'),
       S(EKQ, P('Fältstyrkan är omvänt proportionell mot kvadraten på avståndet. Dubbla avståndet ger \\(2^2=4\\) gånger svagare fält.'),
         M('E_2=\\dfrac{1200\\ \\text{N/C}}{4}=300\\ \\text{N/C}'))],
      'Fältstyrkan är 300 N/C.', 'Hur många gånger större är avståndet? Hur beror fältstyrkan på avståndet?', 2,
      fig_avstand(), formaga=('begrepp', 'procedur')),
    U('elektronen mellan två plattor', PART,
      '<p>En elektron befinner sig mitt mellan två horisontella plattor. Den övre plattan är positiv och den undre negativ.</p>{FIG}'
      '<p>Åt vilket håll påverkas elektronen av den elektriska kraften?</p>',
      Alt([('Nedåt, i fältets riktning', False, 'Kraften på en negativ laddning är motsatt fältets riktning.'),
           ('Kraften är noll mitt mellan plattorna', False, 'Fältet är lika starkt överallt mellan plattorna, även i mitten.'),
           ('Åt sidan, längs plattorna', False, 'Fältet går från plattan + till plattan −. Kraften verkar längs fältlinjerna.'),
           ('Uppåt, mot den positiva plattan', True, 'Elektronen är negativ och dras mot den positiva plattan, motsatt fältets riktning.')]),
      [S('Fältets riktning mellan plattorna', P('Fältet pekar från den positiva plattan mot den negativa, alltså nedåt.')),
       S('Kraften på en negativ laddning: \\(\\vec F=Q\\vec E\\) med \\(Q\\lt 0\\)', P('Kraften blir motsatt fältet, alltså uppåt mot den positiva plattan.'))],
      'Elektronen påverkas uppåt, mot den positiva plattan.', 'Åt vilket håll pekar fältet? Vad gäller för kraften på en negativ laddning?', 1,
      fig_elektron(), formaga=('begrepp',)),
    U('kraften på en proton och en elektron i samma fält', KRAFT,
      '<p>En proton och en elektron befinner sig i samma homogena elektriska fält.</p>{FIG}'
      '<p>Hur stor är den elektriska kraften på elektronen jämfört med kraften på protonen?</p>',
      Alt([('Mycket mindre, eftersom elektronen har mycket mindre massa', False, 'Den elektriska kraften beror på laddningen, inte på massan.'),
           ('Lika stor men motsatt riktad', True, 'Protonen och elektronen har lika stor laddning med olika tecken. Med \\(F=QE\\) blir krafterna lika stora och motsatt riktade.'),
           ('Lika stor och lika riktad', False, 'Laddningarna har olika tecken, så krafterna är motsatt riktade.'),
           ('Mycket större, eftersom elektronen är lättare', False, 'Massan påverkar accelerationen, inte den elektriska kraften.')]),
      [S(EFQ + ' ger \\(F=QE\\)', P('Kraften beror bara på laddningen och fältstyrkan.')),
       S('Jämför laddningarna', P('Protonen har laddningen \\(+e\\) och elektronen \\(-e\\). Krafterna blir därför lika stora men motsatt riktade: '
                                   'protonen påverkas åt höger, i fältets riktning, och elektronen åt vänster.'))],
      'Kraften på elektronen är lika stor som kraften på protonen men motsatt riktad.', 'Vilka laddningar har protonen och elektronen? Vad beror den elektriska kraften på?', 1,
      fig_pe(), formaga=('begrepp',)),
    U('rätt fältbild mellan två plattor', HOMO,
      '<p>Två parallella plattor är laddade, den övre positivt och den undre negativt. Figurerna A–D visar fyra förslag på hur fältet mellan plattorna ser ut.</p>{FIG}'
      '<p>Vilken figur visar fältet rätt?</p>',
      Alt([('Figur A', False, 'Pilarna pekar mot den positiva plattan. Fältet pekar bort från plus och mot minus.'),
           ('Figur C', False, 'Mellan plattorna är fältet homogent, med parallella och lika täta fältlinjer.'),
           ('Figur D', False, 'Fältet går från den ena plattan till den andra, inte längs plattorna.'),
           ('Figur B', True, 'Fältlinjerna går rakt från den positiva plattan till den negativa och ligger lika tätt.')]),
      [S('Fältets riktning', P('Fältet pekar från den positiva plattan mot den negativa, alltså nedåt.')),
       S('Fältet mellan plattorna är homogent', P('Fältstyrkan är lika stor överallt mellan plattorna, så fältlinjerna är raka, parallella och lika täta. Det stämmer bara i figur B.'))],
      'Figur B visar fältet rätt.', 'Var börjar och slutar fältlinjerna? Hur ser ett homogent fält ut?', 1,
      fig_fyra(), formaga=('begrepp',)),
    U('fältstyrkan vid ett dammkorn', KRAFT,
      '<p>I en luftrenare har ett dammkorn fått laddningen \\(2{,}0\\cdot10^{-9}\\) C. Det elektriska fältet ger dammkornet en kraft på \\(6{,}0\\cdot10^{-6}\\) N.</p>{FIG}'
      '<p>Hur stor är fältstyrkan?</p>',
      Num(3000, 'N/C', 1e-6),
      [givet('\\(Q=2{,}0\\cdot10^{-9}\\) C, \\(F=6{,}0\\cdot10^{-6}\\) N. Sökt: fältstyrkan \\(E\\).'),
       S(EFQ, M('E=\\dfrac{6{,}0\\cdot10^{-6}\\ \\text{N}}{2{,}0\\cdot10^{-9}\\ \\text{C}}=3{,}0\\cdot10^{3}\\ \\text{N/C}'))],
      'Fältstyrkan är 3000 N/C.', 'Fältstyrkan är kraften per laddning.', 1,
      fig_dammkorn(), formaga=('procedur',)),
    U('fältet under ett åskmoln', HOMO,
      '<p>Under ett åskmoln är spänningen mellan molnets underkant och marken 50 MV. Molnets underkant ligger 1,0 km över marken. '
      'Fältet mellan molnet och marken kan räknas som homogent.</p>{FIG}<p>Hur stor är fältstyrkan?</p>',
      Num(5.0e4, 'V/m', 1e-6),
      [givet('\\(U=50\\ \\text{MV}=50\\cdot10^{6}\\) V, \\(d=1{,}0\\ \\text{km}=1000\\) m. Sökt: fältstyrkan \\(E\\).'),
       S('Homogent fält: \\(E=\\dfrac{U}{d}\\)', M('E=\\dfrac{50\\cdot10^{6}\\ \\text{V}}{1000\\ \\text{m}}=5{,}0\\cdot10^{4}\\ \\text{V/m}'))],
      'Fältstyrkan är \\(5{,}0\\cdot10^{4}\\) V/m.', 'Skriv spänningen i volt och avståndet i meter.', 1,
      fig_moln(), formaga=('procedur',)),
]
