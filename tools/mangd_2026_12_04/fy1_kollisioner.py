"""Fy1, Kollisioner (kollisioner), tio uppgifter, sex på nivå 1 och fyra på nivå 2 (2026-12-08).

Området hade 47 kort på nivå 1–2, nästan alla med vagnar, skridskoåkare och gevär. Här finns andra sammanhang och
representationer: vilket fordon som har störst rörelsemängd (tabell), ett stapeldiagram över rörelsemängd före och
efter en stöt (figur), curlingstenar, en örn som fångar en fisk, en bläckfisk som sprutar vatten, en stålkula och en
lerklump, en skateboardåkare som kastar en medicinboll, en kontroll av om en stöt är elastisk (figur), energiförlusten
när två vagnar fastnar och en snöboll som träffar en mötande pulka (figur).
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 5, None, 'kollisioner'
VARDESIFFROR = 2
FAST = 'Stötar där kropparna fastnar'
REKYL = 'Rekyl och isärskjutning'
ELAST = 'Elastisk stöt och energikontroll'
ISAR = 'Stötar där vagnarna skiljs åt'
GRA = '#4a5b6a'
PB = 'Rörelsemängden bevaras: \\(m_1v_1+m_2v_2=m_1v_1\'+m_2v_2\'\\)'
P_ENH = '\\text{kg}\\cdot\\text{m/s}'


def pil(p, q, farg=INK, w=2.6, spets=11):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def vagn(x, y, namn, massa, farg):
    return (f'<rect x="{x - 34}" y="{y - 24}" width="68" height="40" rx="6" fill="#f3f6fa" stroke="{farg}" stroke-width="2.2"/>'
            f'<circle cx="{x - 18}" cy="{y + 21}" r="6" fill="{INK}"/><circle cx="{x + 18}" cy="{y + 21}" r="6" fill="{INK}"/>'
            + text(x, y - 5, namn, 15, 'middle', farg, True) + text(x, y + 11, massa, 11, 'middle', GRA))


# ------------------------------------------------------------------ figurer
def fig_staplar():
    X0, Y0, s = 70, 220, 22  # 22 px per kg·m/s
    ut = linje((X0, Y0), (420, Y0), INK, 1.6) + linje((X0, Y0 + 4), (X0, 30), INK, 1.6)
    for v in range(1, 8):
        ut += linje((X0, Y0 - s * v), (410, Y0 - s * v), '#A29EA8', 1) + text(X0 - 6, Y0 - s * v + 4, str(v), 13, 'end', GRA)
    ut += text(X0 + 6, 22, 'rörelsemängd (kg·m/s)', 13, 'start', INK)
    for x, varde, namn, farg in ((110, 6, 'A', ROD), (160, 0, 'B', BLA), (270, 2, 'A', ROD), (320, None, 'B', BLA)):
        if varde:
            ut += f'<rect x="{x - 18}" y="{Y0 - s * varde}" width="36" height="{s * varde}" fill="{farg}" fill-opacity="0.75"/>'
        elif varde is None:
            ut += text(x, Y0 - 28, '?', 16, 'middle', farg, True)
        ut += text(x, Y0 + 18, namn, 14, 'middle', farg, True)
    ut += text(135, Y0 + 38, 'före', 14, 'middle', INK, True) + text(295, Y0 + 38, 'efter', 14, 'middle', INK, True)
    return svg(440, 270, 'Stapeldiagram över rörelsemängden. Före stöten har vagn A 6 kg·m/s och vagn B 0. Efter stöten har '
                         'vagn A 2 kg·m/s, och stapeln för vagn B saknas.', ut)


def fig_elastisk():
    ut = text(20, 46, 'före', 14, 'start', INK, True) + text(20, 156, 'efter', 14, 'start', INK, True)
    ut += linje((80, 69), (460, 69), GRA, 1.5) + linje((80, 179), (460, 179), GRA, 1.5)
    ut += vagn(150, 42, 'A', '3,0 kg', ROD) + pil((186, 36), (236, 36), ROD) + text(242, 41, '2,0 m/s', 13, 'start', ROD, True)
    ut += vagn(350, 42, 'B', '1,0 kg', BLA) + text(420, 41, 'står stilla', 12, 'middle', GRA)
    ut += vagn(150, 152, 'A', '3,0 kg', ROD) + pil((186, 146), (211, 146), ROD) + text(217, 151, '1,0 m/s', 13, 'start', ROD, True)
    ut += vagn(350, 152, 'B', '1,0 kg', BLA) + pil((386, 146), (461, 146), BLA) + text(423, 132, '3,0 m/s', 13, 'middle', BLA, True)
    return svg(470, 200, 'Före stöten rullar vagn A, 3,0 kg, med farten 2,0 m/s åt höger mot vagn B, 1,0 kg, som står '
                         'stilla. Efter stöten rullar A med 1,0 m/s och B med 3,0 m/s, båda åt höger.', ut)


def fig_snoboll():
    ut = linje((20, 150), (430, 150), GRA, 2)
    ut += (f'<path d="M250 140 L360 140 Q376 140 380 124" fill="none" stroke="{INK}" stroke-width="3"/>'
           f'<rect x="256" y="114" width="100" height="24" rx="5" fill="#d9a441" stroke="{INK}" stroke-width="1.4"/>')
    ut += text(306, 176, 'pulka 3,0 kg', 13, 'middle', INK, True)
    ut += pil((290, 98), (234, 98), BLA) + text(262, 88, '1,0 m/s', 13, 'middle', BLA, True)
    ut += f'<circle cx="70" cy="110" r="12" fill="#f3f6fa" stroke="{INK}" stroke-width="2"/>'
    ut += pil((88, 110), (160, 110), ROD) + text(124, 98, '10 m/s', 13, 'middle', ROD, True)
    ut += text(70, 140, 'snöboll 0,50 kg', 13, 'middle', INK, True)
    return svg(450, 190, 'En snöboll på 0,50 kg flyger åt höger med farten 10 m/s mot en pulka på 3,0 kg som glider åt '
                         'vänster med farten 1,0 m/s.', ut)


def uppgifter():
    v_orn = 5.0 * 8.0 / 6.0
    v_skate = ((55 + 5.0 + 4.0) * 2.0 + 4.0 * 4.0) / 60.0
    v_snob = (0.50 * 10 - 3.0 * 1.0) / 3.5
    return [
    U('störst rörelsemängd', FAST,
      '<p>Tabellen visar massa och fart för fyra fordon.</p>'
      + tabell(['Fordon', 'Massa', 'Fart'], [['lastbil', '8 000 kg', '2,0 m/s'], ['personbil', '1 200 kg', '15 m/s'],
                                            ['motorcykel', '250 kg', '30 m/s'], ['cykel med cyklist', '90 kg', '8,0 m/s']])
      + '<p>Vilket fordon har störst rörelsemängd?</p>',
      Alt([('personbilen', True, '1 200 kg · 15 m/s = 18 000 kg·m/s, mest av alla.'),
           ('lastbilen', False, 'Lastbilen är tyngst men kör långsamt: 8 000 kg · 2,0 m/s = 16 000 kg·m/s.'),
           ('motorcykeln', False, 'Motorcykeln är snabbast men lätt: 250 kg · 30 m/s = 7 500 kg·m/s.'),
           ('cykeln med cyklist', False, '90 kg · 8,0 m/s = 720 kg·m/s, minst av alla.')]),
      [S('Rörelsemängd: \\(p=mv\\)', P('Både massan och farten spelar roll, så räkna ut produkten för varje fordon.')),
       S('Räkna', M(f'p_{{\\text{{lastbil}}}}=8\\,000\\cdot2{{,}}0=16\\,000\\ {P_ENH}'),
         M(f'p_{{\\text{{personbil}}}}=1\\,200\\cdot15=18\\,000\\ {P_ENH}'),
         M(f'p_{{\\text{{motorcykel}}}}=250\\cdot30=7\\,500\\ {P_ENH}'),
         M(f'p_{{\\text{{cykel}}}}=90\\cdot8{{,}}0=720\\ {P_ENH}'))],
      'Personbilen har störst rörelsemängd.', 'Räcker det att jämföra massorna?', 1,
      None, formaga=('procedur', 'begrepp')),
    U('stapeln som saknas', ISAR,
      '<p>Vagn A krockar med vagn B, som står stilla. Vagnarna studsar isär och rör sig sedan åt samma håll. '
      'Stapeldiagrammet visar vagnarnas rörelsemängd.</p>{FIG}<p>Hur stor är vagn B:s rörelsemängd efter stöten?</p>',
      Num(4.0, 'kg·m/s', 0.04),
      [S('Rörelsemängden bevaras', P('Den totala rörelsemängden är lika stor före och efter stöten.')),
       S('Före stöten', M(f'p_{{\\text{{före}}}}=6\\ {P_ENH}+0=6\\ {P_ENH}')),
       S('Efter stöten', M(f'2\\ {P_ENH}+p_B=6\\ {P_ENH}'), M(f'p_B=4\\ {P_ENH}'))],
      'Vagn B har rörelsemängden 4 kg·m/s efter stöten.', 'Hur stor är den totala rörelsemängden före stöten?', 1,
      fig_staplar(), raknare=False, formaga=('procedur',)),
    U('curlingstenarna', ELAST,
      '<p>En curlingsten glider med farten 2,0 m/s rakt mot en likadan sten som ligger stilla. Efter stöten står den '
      'första stenen stilla.</p><p>Vilken fart får den andra stenen?</p>',
      Num(2.0, 'm/s', 0.02),
      [givet('Stenarna har samma massa \\(m\\). Före: \\(v_1=2{,}0\\) m/s, \\(v_2=0\\). Efter: \\(v_1\'=0\\). '
             'Sökt: \\(v_2\'\\).'),
       S(PB, M("m\\cdot2{,}0+m\\cdot0=m\\cdot0+m\\cdot v_2'"), M("v_2'=2{,}0\\ \\text{m/s}")),
       S('Tolkning', P('Hela rörelsemängden går över till den andra stenen, som glider vidare med samma fart.'))],
      'Den andra stenen får farten 2,0 m/s.', 'Vart tar den första stenens rörelsemängd vägen?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('örnen fångar en fisk', FAST,
      '<p>En örn med massan 5,0 kg flyger med farten 8,0 m/s strax ovanför en sjö. Den griper en fisk med massan '
      '1,0 kg som ligger stilla vid ytan och flyger vidare med fisken i klorna.</p>'
      '<p>Vilken fart har örnen direkt efter att den har gripit fisken?</p>',
      Num(v_orn, 'm/s', v_orn * 0.01),
      [givet('Örnen: \\(m_1=5{,}0\\) kg, \\(v_1=8{,}0\\) m/s. Fisken: \\(m_2=1{,}0\\) kg, \\(v_2=0\\). '
             'Efteråt rör de sig tillsammans. Sökt: \\(v\'\\).'),
       S('Rörelsemängden bevaras: \\(m_1v_1+m_2v_2=(m_1+m_2)v\'\\)', M("5{,}0\\cdot8{,}0+1{,}0\\cdot0=6{,}0\\cdot v'"),
         M("v'=\\dfrac{40}{6{,}0}\\ \\text{m/s}\\approx6{,}7\\ \\text{m/s}"))],
      'Örnen har farten ungefär 6,7 m/s.', 'Hur stor massa rör sig efter att örnen har gripit fisken?', 1,
      None, formaga=('procedur',)),
    U('bläckfisken sprutar vatten', REKYL,
      '<p>En bläckfisk med massan 2,0 kg ligger stilla i vattnet. Den sprutar ut 0,10 kg vatten bakåt med farten 10 m/s.</p>'
      '<p>Vilken fart får bläckfisken framåt? Bortse från vattnets motstånd.</p>',
      Num(0.10 * 10 / 2.0, 'm/s', 0.005),
      [givet('Bläckfisken: \\(m_1=2{,}0\\) kg. Vattnet: \\(m_2=0{,}10\\) kg, \\(v_2=-10\\) m/s (bakåt). '
             'Positiv riktning framåt. Från början står allt stilla. Sökt: \\(v_1\\).'),
       S('Rörelsemängden bevaras: \\(0=m_1v_1+m_2v_2\\)', M('0=2{,}0\\cdot v_1+0{,}10\\cdot(-10)'),
         M('v_1=\\dfrac{1{,}0}{2{,}0}\\ \\text{m/s}=0{,}50\\ \\text{m/s}'))],
      'Bläckfisken får farten 0,50 m/s framåt.', 'Hur stor är rörelsemängden innan bläckfisken sprutar?', 1,
      None, formaga=('procedur',)),
    U('stålkulan och lerklumpen', ELAST,
      '<p>En stålkula och en lerklump släpps från samma höjd ner på ett stålgolv. Stålkulan studsar upp nästan lika högt '
      'igen, men lerklumpen blir liggande platt på golvet.</p><p>Vad skiljer de två stötarna åt?</p>',
      Alt([('Stålkulans stöt är nästan elastisk, men i lerklumpens stöt blir rörelseenergin värme och formändring', True,
            'Därför kan stålkulan komma upp igen, men inte lerklumpen.'),
           ('Rörelsemängden bevaras bara för stålkulan', False,
            'Golvet och jorden tar upp rörelsemängden i båda fallen. Skillnaden ligger i rörelseenergin.'),
           ('Lerklumpen har mindre massa', False, 'Även en tung lerklump blir liggande.'),
           ('Stålgolvet stöter bara bort metall', False, 'Det är lerans egenskaper som gör att den inte studsar.')]),
      [S('Elastisk stöt', P('I en elastisk stöt finns rörelseenergin kvar efteråt. Stålkulan tappar nästan ingen energi och '
         'kan därför studsa upp nästan till samma höjd.')),
       S('Oelastisk stöt', P('Lerklumpen trycks ihop. Rörelseenergin blir värme och formändring, så inget finns kvar till en '
         'studs.'))],
      'Stålkulans stöt är nästan elastisk, medan lerklumpens rörelseenergi blir värme och formändring.',
      'Vart tar lerklumpens rörelseenergi vägen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('medicinbollen från skateboarden', REKYL,
      '<p>Moa står på en skateboard och rullar framåt med farten 2,0 m/s. Moa väger 55 kg, skateboarden 5,0 kg och '
      'medicinbollen hon håller 4,0 kg. Hon kastar bollen rakt bakåt, och bollen får farten 4,0 m/s bakåt.</p>'
      '<p>Vilken fart får Moa och skateboarden?</p>',
      Num(v_skate, 'm/s', v_skate * 0.01),
      [givet('Positiv riktning framåt. Före: hela massan \\(64\\) kg har \\(v=2{,}0\\) m/s. Efter: bollen \\(4{,}0\\) kg har '
             '\\(-4{,}0\\) m/s, Moa och skateboarden \\(60\\) kg har \\(v\'\\). Sökt: \\(v\'\\).'),
       S('Rörelsemängden bevaras', M("64\\cdot2{,}0=4{,}0\\cdot(-4{,}0)+60\\cdot v'")),
       S("Lös ut \\(v'\\)", M("128=-16+60v'"), M("v'=\\dfrac{144}{60}\\ \\text{m/s}=2{,}4\\ \\text{m/s}"))],
      'Moa och skateboarden får farten 2,4 m/s framåt.', 'Vilket tecken får bollens fart?', 2,
      None, formaga=('procedur',)),
    U('är stöten elastisk', ELAST,
      '<p>Figuren visar två vagnar före och efter en stöt.</p>{FIG}<p>Är stöten elastisk?</p>',
      Alt([('Ja, rörelseenergin är 6,0 J både före och efter', True, 'Rörelseenergin är densamma, alltså elastisk.'),
           ('Nej, vagn A har tappat fart', False, 'A tappar fart, men B får fart. Det är den totala rörelseenergin som avgör.'),
           ('Nej, rörelsemängden är inte bevarad', False, 'Rörelsemängden är 6,0 kg·m/s både före och efter.'),
           ('Det går inte att avgöra utan att veta hur länge stöten varade', False,
            'Massorna och farterna räcker för att räkna ut rörelseenergin.')]),
      [S('Rörelseenergi före: \\(E_k=\\dfrac{mv^2}{2}\\)', M('E_{\\text{före}}=\\dfrac{3{,}0\\cdot2{,}0^2}{2}\\ \\text{J}=6{,}0\\ \\text{J}')),
       S('Rörelseenergi efter', M('E_{\\text{efter}}=\\dfrac{3{,}0\\cdot1{,}0^2}{2}\\ \\text{J}+\\dfrac{1{,}0\\cdot3{,}0^2}{2}\\ \\text{J}'),
         M('E_{\\text{efter}}=1{,}5\\ \\text{J}+4{,}5\\ \\text{J}=6{,}0\\ \\text{J}')),
       S('Slutsats', P('Den totala rörelseenergin är lika stor före och efter, så stöten är elastisk. Rörelsemängden är '
         'också bevarad: \\(3{,}0\\cdot2{,}0=3{,}0\\cdot1{,}0+1{,}0\\cdot3{,}0\\).'))],
      'Ja, stöten är elastisk. Rörelseenergin är 6,0 J både före och efter.', 'Räkna ut den totala rörelseenergin före och efter.', 2,
      fig_elastisk(), formaga=('procedur', 'resonemang')),
    U('energin som försvinner när vagnarna fastnar', FAST,
      '<p>En vagn med massan 2,0 kg rullar med farten 3,0 m/s mot en stillastående vagn med massan 1,0 kg. Vagnarna fastnar '
      'i varandra.</p><p>Hur mycket rörelseenergi omvandlas till andra energiformer vid stöten?</p>',
      Num(3.0, 'J', 0.03),
      [givet('\\(m_1=2{,}0\\) kg, \\(v_1=3{,}0\\) m/s, \\(m_2=1{,}0\\) kg, \\(v_2=0\\). Sökt: minskningen av rörelseenergin.'),
       S('Rörelsemängden bevaras: \\(m_1v_1=(m_1+m_2)v\'\\)', M("2{,}0\\cdot3{,}0=3{,}0\\cdot v'"), M("v'=2{,}0\\ \\text{m/s}")),
       S('Rörelseenergin: \\(E_k=\\dfrac{mv^2}{2}\\)', M('E_{\\text{före}}=\\dfrac{2{,}0\\cdot3{,}0^2}{2}\\ \\text{J}=9{,}0\\ \\text{J}'),
         M('E_{\\text{efter}}=\\dfrac{3{,}0\\cdot2{,}0^2}{2}\\ \\text{J}=6{,}0\\ \\text{J}')),
       S('Skillnaden', M('9{,}0\\ \\text{J}-6{,}0\\ \\text{J}=3{,}0\\ \\text{J}'),
         P('Energin blir framför allt värme och formändring i kopplingen.'))],
      '3,0 J rörelseenergi omvandlas till andra energiformer.', 'Räkna först ut farten efter stöten.', 2,
      None, formaga=('procedur',)),
    U('snöbollen och pulkan', FAST,
      '<p>En snöboll träffar en pulka som glider mot den. Snöbollen fastnar i pulkan.</p>{FIG}'
      '<p>Vilken fart har pulkan direkt efter träffen, och åt vilket håll rör den sig?</p>',
      Num(v_snob, 'm/s', v_snob * 0.01),
      [givet('Positiv riktning åt höger. Snöbollen: \\(0{,}50\\) kg, \\(+10\\) m/s. Pulkan: \\(3{,}0\\) kg, \\(-1{,}0\\) m/s. '
             'Efteråt rör de sig tillsammans. Sökt: \\(v\'\\).'),
       S('Rörelsemängden bevaras: \\(m_1v_1+m_2v_2=(m_1+m_2)v\'\\)',
         M("0{,}50\\cdot10+3{,}0\\cdot(-1{,}0)=3{,}5\\cdot v'"), M("5{,}0-3{,}0=3{,}5v'")),
       S("Lös ut \\(v'\\)", M("v'=\\dfrac{2{,}0}{3{,}5}\\ \\text{m/s}\\approx0{,}57\\ \\text{m/s}"),
         P('Farten är positiv, så pulkan rör sig åt höger, i snöbollens riktning.'))],
      'Pulkan får farten ungefär 0,57 m/s åt höger.', 'Pulkan rör sig åt motsatt håll. Vilket tecken får dess fart?', 2,
      fig_snoboll(), formaga=('procedur', 'resonemang')),
    ]


UPPG = uppgifter()
