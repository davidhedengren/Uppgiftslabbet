"""Fy1, Arbete (arbete). Tio uppgifter, sex på träningsnivå 1 och fyra på nivå 2 (2026-12-08).

Området hade bara en uppgift i delmomentet ”Arbete när kraften lutar”, och de flesta korten på nivå 1 var
”kraften är … och sträckan …”. Här finns en dragkraft uppdelad i \\(F_x\\) och \\(F_y\\), när tyngdkraften uträttar ett
positivt arbete (flerval), vem som uträttar störst arbete ur en tabell, hur mycket lägesenergin minskar när ett äpple
faller, en vinsch som drar upp en båt, en hink som hissas upp ur en brunn med given tyngd, arbetet ur ett F–s-diagram
när en pilbåge spänns, lyftarbetet i en trappa, hur högt en kran lyfter en balk och om en ramp sparar arbete (flerval).

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, GRON, INK, ROD, graf, linje, svg, text
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 5, None, 'arbete'
VARDESIFFROR = 2
GRA = '#4a5b6a'
WFS = 'Arbete W = F·s'
LYFT = 'Lägesenergi och lyftarbete'
LUTAR = 'Arbete när kraften lutar'
DIAGRAM = 'Arbete ur kraftdiagram'
ARBETE = 'Arbete: \\(W=F\\cdot s\\)'
LAGE = 'Lägesenergi: \\(W_p=mgh\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def pil(p, q, farg=INK, w=3, streck=None):
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    b = (q[0] - 12 * ux, q[1] - 12 * uy)
    spets = f'<path d="M{q[0]:.1f} {q[1]:.1f} L{b[0] - 5 * uy:.1f} {b[1] + 5 * ux:.1f} L{b[0] + 5 * uy:.1f} {b[1] - 5 * ux:.1f} Z" fill="{farg}"/>'
    return linje(p, b, farg, w, streck) + spets


def matt_v(x, y0, y1, s, farg=INK, sida='start'):
    """Lodrät måttpil mellan y0 och y1 med texten s bredvid."""
    ut = pil(( x, (y0 + y1) / 2), (x, y0), farg, 1.6) + pil((x, (y0 + y1) / 2), (x, y1), farg, 1.6)
    dx = 8 if sida == 'start' else -8
    return ut + text(x + dx, (y0 + y1) / 2 + 5, s, 14, sida, farg, True)


def ljusare(s):
    return s.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


# ------------------------------------------------------------------ figurer
def KOMP(i, v):
    return f'F<tspan baseline-shift="sub" font-size="11">{i}</tspan> = {v}'


def fig_fx_fy():
    yg = 170
    ut = (linje((20, yg), (420, yg), INK, 2) + ''.join(linje((x, yg), (x - 10, yg + 10), '#9aa7b3', 1.2) for x in range(40, 420, 20))
          + f'<rect x="60" y="{yg - 60}" width="90" height="60" rx="4" fill="#e9dcc4" stroke="{INK}" stroke-width="2"/>'
          + text(105, yg - 24, 'låda', 13, fill=INK, bold=True)
          + pil((150, yg - 30), (290, yg - 90), ROD, 3) + text(296, yg - 96, 'F', 16, 'start', ROD, True)
          + pil((150, yg - 30), (290, yg - 30), BLA, 2.6, '7 4') + text(296, yg - 24, KOMP('x', '120 N'), 14, 'start', BLA, True)
          + pil((150, yg - 30), (150, yg - 90), GRON, 2.6, '7 4') + text(140, yg - 92, KOMP('y', '50 N'), 14, 'end', GRON, True)
          + linje((290, yg - 90), (290, yg - 30), '#9aa7b3', 1.2, '4 4') + linje((150, yg - 90), (290, yg - 90), '#9aa7b3', 1.2, '4 4')
          + pil((60, yg + 26), (170, yg + 26), INK, 1.8) + text(115, yg + 46, '4,0 m', 14, fill=INK, bold=True))
    return svg(440, 230, 'En låda dras åt höger längs ett golv med en kraft F snett uppåt. Kraften är uppdelad i en komposant Fx = 120 newton '
               'längs golvet och en komposant Fy = 50 newton rakt uppåt. Lådan flyttas 4,0 meter åt höger.', ut)


def fig_apple():
    yg = 200
    ut = (linje((20, yg), (400, yg), INK, 2)
          + f'<rect x="92" y="70" width="22" height="{yg - 70}" fill="#8a6a4a"/>'
          + f'<ellipse cx="103" cy="60" rx="90" ry="45" fill="#cfe5c4" stroke="#2f7d4a" stroke-width="2"/>'
          + linje((150, 82), (230, 82), '#8a6a4a', 5)
          + f'<circle cx="230" cy="94" r="10" fill="{ROD}"/>'
          + linje((230, 104), (230, 190), ROD, 1.6, '5 4') + f'<circle cx="230" cy="{yg - 8}" r="8" fill="#fff" stroke="{ROD}" stroke-width="1.6" stroke-dasharray="3 2"/>'
          + matt_v(290, 94, yg, '3,0 m') + text(230, 72, '0,15 kg', 13, 'middle', INK, True))
    return svg(420, 225, 'Ett äpple som väger 0,15 kilogram hänger på en gren 3,0 meter över marken och faller rakt ned till marken.', ut)


def fig_vinsch():
    ut = (linje((40, 190), (400, 190), '#6a8db5', 2) + f'<path d="M40 190 L360 70 L360 190 Z" fill="#eef1f4" stroke="{INK}" stroke-width="2"/>'
          + f'<g transform="rotate(-20.6 150 149)"><path d="M112 149 L188 149 L200 128 L100 128 Z" fill="#fff" stroke="{INK}" stroke-width="2"/></g>'
          + text(118, 104, 'båt', 13, fill=INK, bold=True)
          + f'<rect x="352" y="48" width="24" height="22" fill="{INK}"/>' + text(364, 40, 'vinsch', 13, fill=INK, bold=True)
          + linje((190, 112), (352, 51), GRA, 1.6)
          + pil((215, 103), (300, 71), ROD, 3) + text(250, 74, '1,6 kN', 14, 'end', ROD, True)
          + text(200, 205, 'båten dras 4,5 m längs rampen', 13, fill=INK, bold=True))
    return svg(420, 220, 'En båt dras upp längs en lutande ramp av en vinsch. Dragkraften i linan är 1,6 kilonewton och riktad längs rampen. '
               'Båten dras 4,5 meter längs rampen.', ut)


def fig_brunn():
    ut = (linje((40, 70), (150, 70), INK, 2) + linje((250, 70), (380, 70), INK, 2)
          + f'<rect x="150" y="70" width="100" height="150" fill="#eef1f4" stroke="{INK}" stroke-width="2"/>'
          + linje((140, 30), (260, 30), '#8a6a4a', 5) + linje((200, 30), (200, 128), GRA, 1.6)
          + f'<path d="M184 128 L216 128 L212 160 L188 160 Z" fill="#cfe0f2" stroke="{INK}" stroke-width="2"/>'
          + pil((200, 175), (200, 205), BLA, 2.6) + text(208, 205, '120 N', 13, 'start', BLA, True)
          + matt_v(300, 92, 160, '0,80 m') + linje((222, 160), (300, 160), '#9aa7b3', 1.2, '4 3') + linje((222, 92), (300, 92), '#9aa7b3', 1.2, '4 3'))
    return svg(420, 235, 'En hink med tyngden 120 newton hissas upp 0,80 meter med konstant fart i en brunn.', ut)


def fig_pilbage():
    def extra(X, Y):
        return f'<path d="M{X(0):.1f} {Y(0):.1f} L{X(0.5):.1f} {Y(180):.1f} L{X(0.5):.1f} {Y(0):.1f} Z" fill="#dfe8f3" opacity="0.7"/>'
    return ljusare(graf(420, 260, 0, 0.6, 0, 210, [(lambda s: 360 * s if s <= 0.5 else None, BLA)],
                        [(v, str(v).replace('.', ',')) for v in (0.1, 0.2, 0.3, 0.4, 0.5)], [(v, str(v)) for v in (30, 60, 90, 120, 150, 180)],
                        xnamn='s (m)', ynamn='F (N)', marg=(48, 30, 26, 36), extra=extra,
                        etikett='Kraften som krävs för att spänna en pilbåge som funktion av hur långt strängen dras bakåt. Grafen är en rät linje '
                                'från 0 newton vid 0 meter till 180 newton vid 0,50 meter.'))


def fig_trappa():
    x0, y0, b, h = 70, 200, 34, 17 * 0.9
    d = f'M{x0} {y0}'
    for i in range(7):
        d += f' L{x0 + i * b} {y0 - (i + 1) * h} L{x0 + (i + 1) * b} {y0 - (i + 1) * h}'
    d += f' L{x0 + 7 * b} {y0} Z'
    ut = (f'<path d="{d}" fill="#eef1f4" stroke="{INK}" stroke-width="2"/>' + linje((30, y0), (400, y0), INK, 2)
          + matt_v(x0 + 7 * b + 20, y0 - 7 * h, y0 - 6 * h, '17 cm') + text(x0 + 3.5 * b, y0 + 22, '18 steg (7 är ritade)', 13, fill=GRA, bold=True))
    return svg(420, 230, 'En trappa. Varje steg är 17 centimeter högt, och trappan har 18 steg. Figuren visar sju av stegen.', ut)


def fig_kran():
    ut = (linje((30, 210), (400, 210), INK, 2) + f'<rect x="60" y="40" width="16" height="170" fill="#f2c14e" stroke="{INK}" stroke-width="1.6"/>'
          + f'<rect x="60" y="34" width="260" height="12" fill="#f2c14e" stroke="{INK}" stroke-width="1.6"/>'
          + linje((250, 46), (250, 92), GRA, 1.6) + f'<rect x="190" y="92" width="120" height="16" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>'
          + f'<rect x="190" y="194" width="120" height="16" fill="none" stroke="{GRA}" stroke-width="1.4" stroke-dasharray="5 4"/>'
          + pil((250, 180), (250, 116), BLA, 2.4) + matt_v(340, 108, 210, 'h = ?', ROD)
          + text(150, 104, '1 250 kg', 13, 'end', INK, True))
    return svg(420, 230, 'En kran lyfter en betongbalk som väger 1 250 kilogram rakt uppåt från marken. Höjden h som balken lyfts är okänd.', ut)


def fig_ramp():
    yg, yp = 200, 120
    ut = (linje((20, yg), (420, yg), INK, 2) + f'<rect x="250" y="{yp}" width="100" height="{yg - yp}" fill="#eef1f4" stroke="{INK}" stroke-width="2"/>'
          + f'<path d="M40 {yg} L250 {yp} L250 {yg} Z" fill="#f5efe3" stroke="{INK}" stroke-width="2"/>'
          + pil((60, yg - 16), (236, yp - 12), BLA, 2.4) + text(140, 140, 'A: längs rampen', 13, 'end', BLA, True)
          + matt_v(290, yp, yg, '0,50 m')
          + linje((350, yp), (405, yp), '#9aa7b3', 1.2, '4 3') + pil((385, yg - 4), (385, yp + 2), ROD, 2.4)
          + text(385, yp - 10, 'B: rakt upp', 13, 'middle', ROD, True))
    return svg(440, 225, 'En låda flyttas från marken upp till en plattform 0,50 meter högre på två sätt: A längs en ramp och B rakt upp.', ut)


# ------------------------------------------------------------------ uppgifter
TABELL = ('<table class="data"><thead><tr><th>Person</th><th>Kraft i rörelseriktningen</th><th>Sträcka</th></tr></thead><tbody>'
          '<tr><td>Alva</td><td>200 N</td><td>3,0 m</td></tr>'
          '<tr><td>Bo</td><td>100 N</td><td>7,0 m</td></tr>'
          '<tr><td>Cleo</td><td>300 N</td><td>2,0 m</td></tr>'
          '<tr><td>Dani</td><td>50 N</td><td>12 m</td></tr></tbody></table>')


def uppgifter():
    assert 120 * 4.0 == 480 and 1.6e3 * 4.5 == 7200 and abs(120 * 0.80 - 96) < 1e-9
    assert [f * s for f, s in ((200, 3), (100, 7), (300, 2), (50, 12))] == [600, 700, 600, 600]
    assert all(4.35 <= 0.15 * g * 3.0 < 4.45 for g in (9.8, 9.81, 9.82))
    assert abs(0.5 * 180 * 0.50 - 45) < 1e-9
    assert all(1795 <= 60 * g * 18 * 0.17 <= 1805 for g in (9.8, 9.81, 9.82))
    assert all(4.45 <= 55e3 / (1250 * g) < 4.55 for g in (9.8, 9.81, 9.82))
    return [
    U('arbetet när dragkraften är uppdelad i Fx och Fy', LUTAR,
      '<p>En låda dras 4,0 m längs ett golv med en kraft \\(F\\) snett uppåt. Kraften är uppdelad i komposanten \\(F_x=120\\) N längs golvet '
      'och komposanten \\(F_y=50\\) N rakt uppåt.</p>{FIG}<p>Hur stort arbete uträttar kraften \\(F\\) på lådan?</p>',
      Num(480, 'J', 1e-6),
      [givet(['F_x=120\\ \\text{N}\\ \\text{(längs golvet)}', 'F_y=50\\ \\text{N}\\ \\text{(rakt uppåt)}', 's=4{,}0\\ \\text{m}\\ \\text{(längs golvet)}'],
             'arbetet \\(W\\).'),
       S('Bara komposanten längs rörelsen uträttar arbete: \\(W=F_x\\cdot s\\)',
         P('Lådan rör sig längs golvet. \\(F_y\\) är vinkelrät mot rörelsen och uträttar inget arbete.'),
         M('W=120\\ \\text{N}\\cdot4{,}0\\ \\text{m}=480\\ \\text{J}'))],
      '480 J.', 'Vilken av komposanterna är riktad längs lådans rörelse?', 1,
      fig_fx_fy(), formaga=('procedur', 'begrepp')),
    U('när tyngdkraften uträttar ett positivt arbete', WFS,
      '<p>En boll påverkas av tyngdkraften.</p>'
      '<p>I vilken av situationerna uträttar tyngdkraften ett positivt arbete på bollen?</p>',
      Alt([('Bollen faller från ett bord till golvet.', True, 'Tyngdkraften är riktad nedåt och bollen rör sig nedåt, alltså i kraftens riktning.'),
           ('Bollen kastas rakt uppåt och är på väg upp.', False, 'Bollen rör sig uppåt, mot tyngdkraften. Då är tyngdkraftens arbete negativt.'),
           ('Bollen rullar längs ett vågrätt golv.', False, 'Tyngdkraften är vinkelrät mot rörelsen, så den uträttar inget arbete.'),
           ('Bollen ligger stilla på en hylla.', False, 'Bollen flyttas inte, så ingen kraft uträttar något arbete.')]),
      [S(ARBETE + ' med kraften i rörelsens riktning', P('Arbetet är positivt när föremålet rör sig i kraftens riktning, negativt när det rör sig mot kraften '
                                                         'och noll när kraften är vinkelrät mot rörelsen eller inget rör sig.')),
       S('Tyngdkraften är riktad nedåt', P('Bara när bollen faller rör den sig nedåt, i tyngdkraftens riktning. Där är arbetet positivt.'))],
      'När bollen faller från bordet till golvet.', 'Åt vilket håll är tyngdkraften riktad? Åt vilket håll rör sig bollen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('vem som uträttar störst arbete ur en tabell', WFS,
      '<p>Fyra personer drar var sin vagn. Tabellen visar kraften i rörelseriktningen och hur långt vagnen dras.</p>' + TABELL +
      '<p>Vem uträttar störst arbete?</p>',
      Alt([('Alva', False, 'Alva uträttar 200 N · 3,0 m = 600 J.'),
           ('Bo', True, 'Bo uträttar 100 N · 7,0 m = 700 J, vilket är störst.'),
           ('Cleo', False, 'Cleo har störst kraft, men kortast sträcka: 300 N · 2,0 m = 600 J.'),
           ('Dani', False, 'Dani drar längst, men med minst kraft: 50 N · 12 m = 600 J.')]),
      [S(ARBETE, P('Räkna ut arbetet för varje person.'),
         M('\\begin{aligned}&\\text{Alva: }200\\ \\text{N}\\cdot3{,}0\\ \\text{m}=600\\ \\text{J}\\\\'
           '&\\text{Bo: }100\\ \\text{N}\\cdot7{,}0\\ \\text{m}=700\\ \\text{J}\\\\'
           '&\\text{Cleo: }300\\ \\text{N}\\cdot2{,}0\\ \\text{m}=600\\ \\text{J}\\\\'
           '&\\text{Dani: }50\\ \\text{N}\\cdot12\\ \\text{m}=600\\ \\text{J}\\end{aligned}'),
         P('Bo uträttar störst arbete.'))],
      'Bo.', 'Störst kraft eller längst sträcka räcker inte. Vad ska multipliceras?', 1,
      None, formaga=('procedur', 'begrepp')),
    U('hur mycket lägesenergin minskar när ett äpple faller', LYFT,
      '<p>Ett äpple som väger 0,15 kg hänger 3,0 m över marken. Det lossnar och faller till marken.</p>{FIG}'
      '<p>Hur mycket minskar äpplets lägesenergi?</p>',
      Num(4.4, 'J', 1e-6),
      [givet(['m=0{,}15\\ \\text{kg}', 'h=3{,}0\\ \\text{m}', 'g=9{,}82\\ \\text{m/s}^2'], 'minskningen av lägesenergin.'),
       S(LAGE, P('Lägesenergin minskar med \\(mgh\\), där \\(h\\) är hur långt äpplet faller.'),
         M('W_p=0{,}15\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\cdot3{,}0\\ \\text{m}\\approx4{,}4\\ \\text{J}'))],
      '4,4 J.', 'Hur långt faller äpplet? Lägesenergin beror på massan och höjden.', 1,
      fig_apple(), formaga=('procedur',)),
    U('arbetet när en vinsch drar upp en båt', WFS,
      '<p>En vinsch drar upp en båt på en ramp. Kraften i linan är 1,6 kN och riktad längs rampen. Båten dras 4,5 m längs rampen.</p>{FIG}'
      '<p>Hur stort arbete uträttar vinschen?</p>',
      Num(7200, 'J', 1e-6),
      [givet(['F=1{,}6\\ \\text{kN}=1\\,600\\ \\text{N}', 's=4{,}5\\ \\text{m}\\ \\text{(i kraftens riktning)}'], 'arbetet \\(W\\).'),
       S(ARBETE, P('Kraften och rörelsen är båda riktade längs rampen.'), M('W=1\\,600\\ \\text{N}\\cdot4{,}5\\ \\text{m}=7\\,200\\ \\text{J}=7{,}2\\ \\text{kJ}'))],
      '7 200 J (7,2 kJ).', 'Gör om kN till N. Är kraften riktad längs rörelsen?', 1,
      fig_vinsch(), formaga=('procedur',)),
    U('lyftarbetet när en hink hissas upp ur en brunn', LYFT,
      '<p>En hink med vatten har tyngden 120 N. Den hissas upp 0,80 m med konstant fart.</p>{FIG}'
      '<p>Hur stort arbete krävs?</p>',
      Num(96, 'J', 1e-6),
      [givet(['F=120\\ \\text{N}\\ \\text{(lika stor som tyngden)}', 's=0{,}80\\ \\text{m}\\ \\text{(uppåt)}'], 'arbetet \\(W\\).'),
       S(ARBETE, P('Vid konstant fart är lyftkraften lika stor som hinkens tyngd, 120 N, och riktad uppåt som rörelsen.'),
         M('W=120\\ \\text{N}\\cdot0{,}80\\ \\text{m}=96\\ \\text{J}'))],
      '96 J.', 'Hur stor kraft behövs för att lyfta hinken med konstant fart?', 1,
      fig_brunn(), formaga=('procedur',)),
    U('arbetet ur ett F–s-diagram när en pilbåge spänns', DIAGRAM,
      '<p>Diagrammet visar hur stor kraft som krävs för att dra pilbågens sträng bakåt.</p>{FIG}'
      '<p>Hur stort arbete krävs för att dra strängen 0,50 m bakåt?</p>',
      Num(45, 'J', 1e-6),
      [givet(['F\\ \\text{ökar jämnt från 0 till }180\\ \\text{N}\\ \\text{(avläst)}', 's=0{,}50\\ \\text{m}'], 'arbetet \\(W\\).'),
       S('Arbetet är arean under grafen: \\(W=\\dfrac{F\\cdot s}{2}\\)', P('Kraften ökar jämnt, så arean är en triangel.'),
         M('W=\\dfrac{180\\ \\text{N}\\cdot0{,}50\\ \\text{m}}{2}=45\\ \\text{J}'))],
      '45 J.', 'Kraften är inte konstant. Vilken figur bildar arean under grafen?', 2,
      fig_pilbage(), formaga=('procedur',)),
    U('lyftarbetet när du går uppför en trappa', LYFT,
      '<p>Du väger 60 kg och går uppför en trappa med 18 steg. Varje steg är 17 cm högt.</p>{FIG}'
      '<p>Hur stort lyftarbete uträttar du?</p>',
      Num(1.8, 'kJ', 1e-6),
      [givet(['m=60\\ \\text{kg}', 'h=18\\cdot0{,}17\\ \\text{m}=3{,}06\\ \\text{m}', 'g=9{,}82\\ \\text{m/s}^2'], 'lyftarbetet \\(W\\).'),
       S('Lyftarbetet är ökningen av lägesenergin: \\(W=mgh\\)', P('Det är bara höjden som räknas, inte hur långt du går framåt.'),
         M('W=60\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\cdot3{,}06\\ \\text{m}\\approx1\\,800\\ \\text{J}'), M('1\\,800\\ \\text{J}=1{,}8\\ \\text{kJ}'))],
      '1,8 kJ.', 'Hur högt kommer du sammanlagt? Gör om cm till m.', 2,
      fig_trappa(), formaga=('procedur',)),
    U('hur högt en kran lyfter en betongbalk', LYFT,
      '<p>En kran lyfter en betongbalk som väger 1 250 kg rakt uppåt med konstant fart. Kranen uträttar arbetet 55 kJ.</p>{FIG}'
      '<p>Hur högt lyfts balken?</p>',
      Num(4.5, 'm', 1e-6),
      [givet(['m=1\\,250\\ \\text{kg}', 'W=55\\ \\text{kJ}=55\\,000\\ \\text{J}', 'g=9{,}82\\ \\text{m/s}^2'], 'höjden \\(h\\).'),
       S('Lyftarbetet: \\(W=mgh\\), lös ut \\(h=\\dfrac{W}{mg}\\)', M('h=\\dfrac{55\\,000\\ \\text{J}}{1\\,250\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2}\\approx4{,}5\\ \\text{m}'))],
      '4,5 m.', 'Lyftarbetet är lika med ökningen av lägesenergin. Vilken storhet är okänd?', 2,
      fig_kran(), formaga=('procedur',)),
    U('om en ramp sparar arbete', LYFT,
      '<p>En låda ska upp på en plattform som är 0,50 m hög. Den kan skjutas uppför en ramp (A) eller lyftas rakt upp (B). '
      'Friktionen är så liten att den inte märks, och lådan flyttas med konstant fart.</p>{FIG}'
      '<p>Vilket påstående om arbetet stämmer?</p>',
      Alt([('Arbetet är lika stort i A och B.', True, 'Lådan får samma ökning av lägesenergi, \\(mgh\\), på båda sätten.'),
           ('Arbetet är mindre i A.', False, 'Kraften är mindre längs rampen, men sträckan blir längre. Produkten blir densamma.'),
           ('Arbetet är mindre i B.', False, 'Sträckan är kortare i B, men kraften är större. Produkten blir densamma.'),
           ('Det går inte att avgöra utan rampens längd.', False, 'Arbetet bestäms av hur mycket lägesenergin ökar, och den beror bara på höjden.')]),
      [S('Lyftarbetet: \\(W=mgh\\)', P('Utan friktion och med konstant fart går hela arbetet till att öka lådans lägesenergi.')),
       S('Samma höjd ger samma arbete', P('Lådan hamnar 0,50 m högre i både A och B, så lägesenergin ökar lika mycket.'),
         P('Rampen gör att det räcker med en mindre kraft, men kraften verkar längs en längre sträcka.'))],
      'Arbetet är lika stort i A och B.', 'Vad avgör hur mycket lådans lägesenergi ökar?', 2,
      fig_ramp(), raknare=False, formaga=('begrepp', 'resonemang')),
    ]


UPPG = uppgifter()
