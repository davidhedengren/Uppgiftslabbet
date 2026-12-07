"""Fy1, Seriekoppling (seriekoppling). Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade många kort med två givna resistorer och frågan om ersättningsresistans, ström och spänning. Här finns
andra sammanhang och representationer: en ljusslinga med 16 lampor, den andra voltmeterns värde ur batteriets
spänning, över vilken resistor spänningen är störst (flerval), spänningen som blir kvar till en resistor framför en
lampa, strömmen i en eluppvärmd handske, en seriekoppling avläst i en U–I-graf, ett volymreglage (potentiometer), en
okänd resistans ur två voltmetrar, en resistor som ska minska strömmen i en terrarievärmare och vad som händer när en
resistor byts mot en större (flerval).
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_multimeter import batteri_v, lampa, matare, motstand_h, motstand_v, trad
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'seriekoppling'
VARDESIFFROR = 2
ERS = 'Ersättningsresistans och ström i serie'
DELN = 'Spänningsdelning i seriekoppling'
GRA = '#4a5b6a'

SERIE_R = 'Seriekoppling: \\(R=R_1+R_2\\)'
SERIE_U = 'Spänningarna i en seriekrets: \\(U=U_1+U_2\\)'
OHM = 'Ohms lag: \\(U=RI\\)'


def pil_v(x0, x1, y, farg=ROD):
    """Pil från x0 till x1 på höjden y (spetsen vid x1)."""
    s = 1 if x1 > x0 else -1
    return linje((x0, y), (x1 - 8 * s, y), farg, 2) + f'<path d="M{x1} {y} L{x1 - 10 * s} {y - 5} L{x1 - 10 * s} {y + 5} Z" fill="{farg}"/>'


# ------------------------------------------------------------------ figurer
def fig_slinga():
    y0, y1 = 60, 130
    xs = [110, 160, 210, 260, 350, 400]
    inre = (f'<circle cx="40" cy="{y0}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + f'<circle cx="40" cy="{y1}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + trad([(45, y0), (98, y0)]))
    for i, x in enumerate(xs):
        inre += lampa(x, y0)
        if i < len(xs) - 1:
            nx = xs[i + 1]
            if nx - x > 60:
                inre += trad([(x + 12, y0), (x + 28, y0)]) + text((x + nx) / 2, y0 + 5, '• • •', 14, fill=INK, bold=True) + trad([(nx - 28, y0), (nx - 12, y0)])
            else:
                inre += trad([(x + 12, y0), (nx - 12, y0)])
    inre += trad([(412, y0), (420, y0), (420, y1), (45, y1)]) + text(230, 102, '16 lampor, 15 Ω var', 14, fill=BLA, bold=True)
    return svg(450, 160, 'En ljusslinga med 16 lampor kopplade efter varandra i en enda slinga. Varje lampa har resistansen 15 ohm. '
               'Figuren visar några av lamporna och tre punkter för de lampor som inte är ritade.', inre)


def fig_tva_volt(batt, v1, v2, r1, r2, etikett):
    """Batteri, R₁ och R₂ i serie och en voltmeter över varje resistor."""
    yb, yt = 200, 110
    inre = (batteri_v(80, 156, batt) + trad([(80, 150), (80, yt), (150, yt)]) + motstand_h(170, yt) + trad([(190, yt), (280, yt)])
            + motstand_h(300, yt) + trad([(320, yt), (390, yt), (390, yb), (80, yb), (80, 162)])
            + trad([(135, yt), (135, 50), (156, 50)]) + matare(170, 50, 'V') + trad([(184, 50), (205, 50), (205, yt)])
            + trad([(265, yt), (265, 50), (286, 50)]) + matare(300, 50, 'V') + trad([(314, 50), (335, 50), (335, yt)])
            + text(170, 140, 'R₁', 14, fill=INK, bold=True) + text(300, 140, 'R₂', 14, fill=INK, bold=True)
            + text(170, 26, v1, 13, fill=ROD if v1.startswith('?') else BLA, bold=True)
            + text(300, 26, v2, 13, fill=ROD if v2.startswith('?') else BLA, bold=True))
    if r1:
        inre += text(170, 160, r1, 13, fill=BLA, bold=True)
    if r2:
        inre += text(300, 160, r2, 13, fill=ROD if r2.startswith('?') else BLA, bold=True)
    return svg(430, 225, etikett, inre)


def fig_tre():
    yt, yb = 90, 190
    inre = batteri_v(70, 140) + trad([(70, 134), (70, yt), (110, yt)])
    for x, n, r in ((130, 'R₁', '10 Ω'), (230, 'R₂', '20 Ω'), (330, 'R₃', '30 Ω')):
        inre += motstand_h(x, yt) + text(x, yt - 18, n, 14, fill=INK, bold=True) + text(x, yt + 30, r, 13, fill=BLA, bold=True)
    inre += trad([(150, yt), (210, yt)]) + trad([(250, yt), (310, yt)]) + trad([(350, yt), (390, yt), (390, yb), (70, yb), (70, 146)])
    return svg(430, 215, 'Tre resistorer i serie med ett batteri: R1 är 10 ohm, R2 är 20 ohm och R3 är 30 ohm.', inre)


def fig_lampa_r():
    yt, yb = 70, 200
    inre = (batteri_v(80, 140, '9,0 V') + trad([(80, 134), (80, yt), (218, yt)]) + lampa(230, yt) + trad([(242, yt), (340, yt), (340, 115)])
            + motstand_v(340, 135) + trad([(340, 155), (340, yb), (80, yb), (80, 146)])
            + text(230, yt - 22, 'lampa för 6,0 V', 13, fill=INK, bold=True) + text(326, 140, 'R', 15, 'end', INK, True)
            + text(358, 140, 'U = ?', 13, 'start', ROD, True))
    return svg(430, 225, 'En lampa gjord för 6,0 volt och en resistor R i serie med ett batteri på 9,0 volt. Spänningen över resistorn är okänd.', inre)


def fig_handske():
    yt, yb = 80, 200
    inre = (batteri_v(80, 140, '7,2 V') + trad([(80, 134), (80, yt), (150, yt)]) + motstand_h(170, yt) + trad([(190, yt), (260, yt)])
            + motstand_h(280, yt) + trad([(300, yt), (370, yt), (370, 126)]) + matare(370, 140, 'A') + trad([(370, 154), (370, yb), (80, yb), (80, 146)])
            + text(170, yt - 18, '1,6 Ω', 13, fill=BLA, bold=True) + text(280, yt - 18, '2,4 Ω', 13, fill=BLA, bold=True)
            + text(170, yt + 30, 'tråd 1', 13, fill=GRA, bold=True) + text(280, yt + 30, 'tråd 2', 13, fill=GRA, bold=True)
            + text(390, 145, '?', 15, 'start', ROD, True))
    return svg(430, 225, 'Två värmetrådar på 1,6 och 2,4 ohm i serie med ett batteri på 7,2 volt och en amperemeter. Strömmen är okänd.', inre)


def fig_ui():
    def extra(X, Y):
        return (linje((X(0.20), Y(0)), (X(0.20), Y(6)), ROD, 1.4, '5 4')
                + text(X(0.36) + 6, Y(10.8) + 5, 'A', 15, 'start', BLA, True) + text(X(0.36) + 6, Y(7.2) + 5, 'B', 15, 'start', '#2f7d4a', True))
    # Rutnätet får den mörkare färgen #A29EA8 som syns vid kopiering (agent/FELRAPPORTER_2026-12-01_UPPFOLJNING.md).
    return graf(420, 270, 0, 0.36, 0, 11, [(lambda i: 30 * i, BLA), (lambda i: 20 * i, '#2f7d4a')],
                [(v, str(v).replace('.', ',')) for v in (0.1, 0.2, 0.3)], [(v, str(v)) for v in (2, 4, 6, 8, 10)],
                xnamn='I (A)', ynamn='U (V)', marg=(44, 40, 26, 36),
                etikett='Spänningen som funktion av strömmen för två resistorer A och B. Båda graferna är räta linjer genom origo. '
                        'Linje A går genom 0,3 ampere och 9 volt, linje B genom 0,3 ampere och 6 volt.', extra=extra
                ).replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def fig_pot():
    x, ya, yb = 300, 60, 200
    yg = yb - 0.4 * (yb - ya)  # glidkontakten delar banan 6,0 kΩ / 4,0 kΩ
    inre = (batteri_v(80, 150, '5,0 V') + trad([(80, 144), (80, 30), (x, 30), (x, ya)]) + trad([(x, yb), (x, 240), (80, 240), (80, 156)])
            + f'<rect x="{x - 8}" y="{ya}" width="16" height="{yb - ya}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + pil_v(360, x + 9, yg, INK) + trad([(360, yg), (390, yg), (390, 186)]) + matare(390, 200, 'V') + trad([(390, 214), (390, 240), (x, 240)])
            + text(x - 16, (ya + yg) / 2 + 5, '6,0 kΩ', 13, 'end', BLA, True) + text(x - 16, (yg + yb) / 2 + 5, '4,0 kΩ', 13, 'end', BLA, True)
            + text(362, yg - 12, 'glidkontakt', 12, 'start', GRA, True) + text(410, 205, '?', 15, 'start', ROD, True))
    return svg(460, 260, 'En potentiometer: en resistansbana på 10 kiloohm ansluten till 5,0 volt. En glidkontakt delar banan i 6,0 kiloohm överst '
               'och 4,0 kiloohm nederst. En voltmeter är kopplad mellan glidkontakten och banans nedre ände.', inre)


def fig_terrarium():
    yt, yb = 80, 200
    inre = (batteri_v(70, 140, '12 V') + trad([(70, 134), (70, yt), (140, yt)]) + motstand_h(170, yt, 60, 18) + trad([(200, yt), (260, yt)])
            + f'<rect x="260" y="{yt - 7}" width="40" height="14" fill="#fff" stroke="{ROD}" stroke-width="2" stroke-dasharray="5 3"/>'
            + trad([(300, yt), (370, yt), (370, 126)]) + matare(370, 140, 'A') + trad([(370, 154), (370, yb), (70, yb), (70, 146)])
            + text(170, yt - 20, 'värmeelement', 13, fill=INK, bold=True) + text(170, yt + 32, '60 Ω', 13, fill=BLA, bold=True)
            + text(280, yt - 20, 'R = ?', 13, fill=ROD, bold=True) + text(390, 145, '0,050 A', 13, 'start', BLA, True))
    return svg(450, 225, 'Ett värmeelement på 60 ohm i serie med en ny resistor R med okänd resistans, ett batteri på 12 volt och en amperemeter '
               'som ska visa 0,050 ampere.', inre)


def fig_byt():
    yt, yb = 90, 200
    inre = (batteri_v(70, 145) + trad([(70, 139), (70, yt), (140, yt)]) + motstand_h(160, yt) + trad([(180, yt), (260, yt)])
            + motstand_h(280, yt) + trad([(300, yt), (380, yt), (380, 131)]) + matare(380, 145, 'A') + trad([(380, 159), (380, yb), (70, yb), (70, 151)])
            + text(160, yt - 18, 'R₁', 14, fill=INK, bold=True) + text(280, yt - 18, 'R₂', 14, fill=INK, bold=True)
            + text(280, yt + 32, 'byts mot', 12, fill=ROD, bold=True) + text(280, yt + 48, 'en större', 12, fill=ROD, bold=True))
    return svg(430, 225, 'Två resistorer R1 och R2 i serie med ett batteri och en amperemeter. R2 byts mot en resistor med större resistans.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('en ljusslinga med 16 lampor', ERS,
      '<p>En ljusslinga har 16 likadana lampor som sitter efter varandra i en enda slinga. Varje lampa har resistansen 15 Ω.</p>{FIG}'
      '<p>Hur stor resistans har hela slingan?</p>',
      Num(240, 'Ω', 1e-6),
      [givet('16 lampor i serie, \\(R_{\\text{lampa}}=15\\ \\Omega\\). Sökt: hela slingans resistans \\(R\\).'),
       S('Seriekoppling: \\(R=R_1+R_2+\\dots+R_{16}\\)', P('Alla 16 lampor har samma resistans, så summan blir 16 gånger en lampas resistans.'),
         M('R=16\\cdot15\\ \\Omega=240\\ \\Omega'))],
      'Slingan har resistansen 240 Ω.', 'Strömmen måste gå genom lampa efter lampa. Hur räknar man ihop resistanser i serie?', 1,
      fig_slinga(), formaga=('procedur',)),
    U('den andra voltmetern ur batteriets spänning', DELN,
      '<p>Två resistorer är seriekopplade till ett batteri på 9,0 V. Voltmetern över R₁ visar 5,5 V.</p>{FIG}'
      '<p>Vad visar voltmetern över R₂?</p>',
      Num(3.5, 'V', 1e-6),
      [givet('\\(U=9{,}0\\) V från batteriet, \\(U_1=5{,}5\\) V över R₁. Sökt: spänningen \\(U_2\\) över R₂.'),
       S(SERIE_U + ', lös ut \\(U_2\\)', P('Batteriets spänning delas mellan de två resistorerna.'),
         M('U_2=U-U_1'), M('U_2=9{,}0\\ \\text{V}-5{,}5\\ \\text{V}=3{,}5\\ \\text{V}'))],
      'Voltmetern över R₂ visar 3,5 V.', 'Batteriets spänning delas mellan R₁ och R₂. Hur mycket är kvar när R₁ har fått sin del?', 1,
      fig_tva_volt('9,0 V', '5,5 V', '? V', None, None,
                   'Två resistorer R1 och R2 i serie med ett batteri på 9,0 volt. Voltmetern över R1 visar 5,5 volt. Voltmetern över R2 visar ett okänt värde.'),
      formaga=('procedur',)),
    U('över vilken resistor spänningen är störst', DELN,
      '<p>Tre resistorer på 10 Ω, 20 Ω och 30 Ω är seriekopplade till ett batteri.</p>{FIG}'
      '<p>Över vilken resistor är spänningen störst?</p>',
      Alt([('Över R₁, eftersom strömmen kommer dit först', False, 'Strömmen förbrukas inte på vägen. Samma ström går genom alla tre resistorerna.'),
           ('Spänningen är lika stor över alla tre', False, 'Det är strömmen som är lika stor i en seriekrets, inte spänningen.'),
           ('Över R₃, som har störst resistans', True, 'Samma ström går genom alla tre. Med \\(U=RI\\) blir spänningen störst där resistansen är störst.'),
           ('Över R₂, som sitter i mitten', False, 'Placeringen spelar ingen roll. Det är resistansen som avgör spänningen.')]),
      [S('I en seriekrets går samma ström \\(I\\) genom alla delar', P('Det finns bara en väg för strömmen, så den är lika stor genom R₁, R₂ och R₃.')),
       S(OHM + ' för varje resistor', P('Med samma \\(I\\) är spänningen proportionell mot resistansen. R₃ har störst resistans, 30 Ω, och får därför störst spänning. '
                                         'Spänningen över R₃ är tre gånger så stor som över R₁.'))],
      'Spänningen är störst över R₃, resistorn på 30 Ω.', 'Vilken storhet är lika stor genom alla tre resistorerna? Använd Ohms lag för var och en.', 1,
      fig_tre(), formaga=('begrepp',)),
    U('spänningen som blir kvar till resistorn framför en lampa', DELN,
      '<p>En lampa är gjord för spänningen 6,0 V. Den ska drivas av ett batteri på 9,0 V och seriekopplas därför med en resistor R.</p>{FIG}'
      '<p>Hur stor spänning ska ligga över resistorn när lampan får rätt spänning?</p>',
      Num(3.0, 'V', 1e-6),
      [givet('\\(U=9{,}0\\) V från batteriet, \\(U_{\\text{lampa}}=6{,}0\\) V. Sökt: spänningen \\(U_R\\) över resistorn.'),
       S('Spänningarna i en seriekrets: \\(U=U_{\\text{lampa}}+U_R\\)', P('Det som lampan inte får av batteriets spänning ligger över resistorn.'),
         M('U_R=U-U_{\\text{lampa}}'), M('U_R=9{,}0\\ \\text{V}-6{,}0\\ \\text{V}=3{,}0\\ \\text{V}'))],
      'Spänningen över resistorn ska vara 3,0 V.', 'Lampan och resistorn delar på batteriets spänning. Hur mycket får lampan?', 1,
      fig_lampa_r(), formaga=('procedur',)),
    U('strömmen i en eluppvärmd handske', ERS,
      '<p>En eluppvärmd handske har två värmetrådar som är seriekopplade till ett batteri på 7,2 V. '
      'Den ena tråden har resistansen 1,6 Ω och den andra 2,4 Ω.</p>{FIG}<p>Hur stor ström går genom värmetrådarna?</p>',
      Num(1.8, 'A', 1e-6),
      [givet('\\(R_1=1{,}6\\ \\Omega\\), \\(R_2=2{,}4\\ \\Omega\\), \\(U=7{,}2\\) V. Sökt: strömmen \\(I\\).'),
       S(SERIE_R, M('R=1{,}6\\ \\Omega+2{,}4\\ \\Omega=4{,}0\\ \\Omega')),
       S('Ohms lag: \\(I=\\dfrac{U}{R}\\)', P('Hela batterispänningen ligger över de två trådarna tillsammans.'),
         M('I=\\dfrac{7{,}2\\ \\text{V}}{4{,}0\\ \\Omega}=1{,}8\\ \\text{A}'))],
      'Strömmen genom värmetrådarna är 1,8 A.', 'Börja med trådarnas sammanlagda resistans. Vilken spänning ligger över båda trådarna tillsammans?', 2,
      fig_handske(), formaga=('procedur',)),
    U('en seriekoppling avläst i en U–I-graf', ERS,
      '<p>Grafen visar hur spänningen beror på strömmen för två resistorer A och B.</p>{FIG}'
      '<p>Resistorerna seriekopplas till en spänningskälla, och strömmen i kretsen blir 0,20 A. Hur stor spänning ger spänningskällan?</p>',
      Num(10, 'V', 1e-6),
      [givet('Graferna för A och B. Strömmen genom seriekopplingen är \\(I=0{,}20\\) A. Sökt: spänningen \\(U\\) från spänningskällan.'),
       S('Samma ström genom båda resistorerna', P('I en seriekoppling går strömmen 0,20 A genom både A och B. Läs av båda graferna vid \\(I=0{,}20\\) A: '
                                                 'A visar 6,0 V och B visar 4,0 V.')),
       S(SERIE_U, M('U=U_A+U_B'), M('U=6{,}0\\ \\text{V}+4{,}0\\ \\text{V}=10\\ \\text{V}'))],
      'Spänningskällan ger 10 V.', 'Vilken ström går genom A och genom B? Läs av varje graf vid den strömmen.', 2,
      fig_ui(), formaga=('procedur',)),
    U('ett volymreglage (potentiometer)', DELN,
      '<p>Ett volymreglage är en potentiometer: en resistansbana på 10 kΩ med en glidkontakt som kan flyttas längs banan. '
      'Banan är ansluten till 5,0 V. Glidkontakten står så att den delar banan i 6,0 kΩ och 4,0 kΩ.</p>{FIG}'
      '<p>Vad visar voltmetern mellan glidkontakten och banans nedre ände?</p>',
      Num(2.0, 'V', 1e-6),
      [givet('Banan 10 kΩ ansluten till \\(U=5{,}0\\) V. Delarna är 6,0 kΩ och 4,0 kΩ. Sökt: spänningen \\(U_1\\) över delen på 4,0 kΩ.'),
       S('Ohms lag: \\(I=\\dfrac{U}{R}\\) genom hela banan', P('Voltmetern tar nästan ingen ström, så båda delarna av banan är seriekopplade.'),
         M('I=\\dfrac{5{,}0\\ \\text{V}}{10\\,000\\ \\Omega}=0{,}00050\\ \\text{A}')),
       S(OHM + ' för delen på 4,0 kΩ', M('U_1=4000\\ \\Omega\\cdot0{,}00050\\ \\text{A}=2{,}0\\ \\text{V}'),
         P('Kontroll: delen är 4,0 av 10 kΩ, och spänningen 2,0 V är 4,0 tiondelar av 5,0 V.'))],
      'Voltmetern visar 2,0 V.', 'Banans två delar är seriekopplade. Hur stor ström går genom banan, och vilken spänning ger den över delen på 4,0 kΩ?', 2,
      fig_pot(), formaga=('procedur',)),
    U('en okänd resistans ur två voltmetrar', DELN,
      '<p>I en sensorkrets är två resistorer seriekopplade. R₁ har resistansen 100 Ω. Voltmetern över R₁ visar 1,6 V och voltmetern över R₂ visar 4,0 V.</p>{FIG}'
      '<p>Vilken resistans har R₂?</p>',
      Num(250, 'Ω', 1e-6),
      [givet('\\(R_1=100\\ \\Omega\\), \\(U_1=1{,}6\\) V, \\(U_2=4{,}0\\) V. Sökt: \\(R_2\\).'),
       S('Ohms lag för R₁: \\(I=\\dfrac{U_1}{R_1}\\)', P('Strömmen är densamma genom båda resistorerna, så den kan räknas ut med R₁.'),
         M('I=\\dfrac{1{,}6\\ \\text{V}}{100\\ \\Omega}=0{,}016\\ \\text{A}')),
       S('Ohms lag för R₂: \\(R_2=\\dfrac{U_2}{I}\\)', M('R_2=\\dfrac{4{,}0\\ \\text{V}}{0{,}016\\ \\text{A}}=250\\ \\Omega'))],
      'R₂ har resistansen 250 Ω.', 'För R₁ vet du både spänning och resistans. Vad säger det om strömmen genom R₂?', 2,
      fig_tva_volt('', '1,6 V', '4,0 V', '100 Ω', '? Ω',
                   'Två resistorer R1 och R2 i serie med ett batteri. R1 är 100 ohm och voltmetern över den visar 1,6 volt. Voltmetern över R2 visar 4,0 volt. R2 är okänd.'),
      formaga=('procedur',)),
    U('en resistor som minskar strömmen i en terrarievärmare', ERS,
      '<p>Ett värmeelement i ett terrarium har resistansen 60 Ω och är anslutet till 12 V. Det blir för varmt, så strömmen ska minskas till 0,050 A. '
      'Det görs genom att en resistor R seriekopplas med värmeelementet.</p>{FIG}<p>Vilken resistans ska R ha?</p>',
      Num(180, 'Ω', 1e-6),
      [givet('\\(R_v=60\\ \\Omega\\), \\(U=12\\) V, önskad ström \\(I=0{,}050\\) A. Sökt: resistansen \\(R\\).'),
       S('Ohms lag: \\(R_{\\text{tot}}=\\dfrac{U}{I}\\)', P('Hela kretsen måste ha så stor resistans att strömmen blir 0,050 A.'),
         M('R_{\\text{tot}}=\\dfrac{12\\ \\text{V}}{0{,}050\\ \\text{A}}=240\\ \\Omega')),
       S('Seriekoppling: \\(R_{\\text{tot}}=R_v+R\\), lös ut \\(R\\)', M('R=240\\ \\Omega-60\\ \\Omega=180\\ \\Omega'))],
      'Resistorn ska ha resistansen 180 Ω.', 'Hur stor måste hela kretsens resistans vara för att strömmen ska bli 0,050 A? Hur mycket av den har värmeelementet redan?', 2,
      fig_terrarium(), formaga=('procedur', 'problemlösning')),
    U('vad som händer när en resistor byts mot en större', ERS,
      '<p>Två resistorer R₁ och R₂ är seriekopplade till ett batteri. R₂ byts mot en resistor med större resistans. R₁ och batteriet är desamma.</p>{FIG}'
      '<p>Hur ändras strömmen i kretsen och spänningen över R₁?</p>',
      Alt([('Strömmen ökar och spänningen över R₁ ökar.', False, 'Större resistans i kretsen ger mindre ström, inte större.'),
           ('Strömmen minskar och spänningen över R₁ minskar.', True,
            'Den sammanlagda resistansen ökar, så strömmen minskar. Med \\(U_1=R_1I\\) och samma \\(R_1\\) minskar då också spänningen över R₁.'),
           ('Strömmen minskar men spänningen över R₁ är oförändrad.', False, 'Spänningen över R₁ är \\(R_1I\\). När strömmen minskar blir den också mindre.'),
           ('Strömmen är oförändrad, eftersom batteriet är detsamma.', False, 'Batteriets spänning är densamma, men strömmen beror också på kretsens resistans.')]),
      [S(SERIE_R + ' ökar', P('När R₂ blir större blir den sammanlagda resistansen större.')),
       S('Ohms lag: \\(I=\\dfrac{U}{R}\\)', P('Batteriets spänning är densamma men resistansen större, så strömmen minskar.')),
       S('Ohms lag för R₁: \\(U_1=R_1I\\)', P('R₁ är oförändrad och strömmen mindre, så spänningen över R₁ minskar. Mer av batteriets spänning hamnar över R₂.'))],
      'Strömmen minskar och spänningen över R₁ minskar.', 'Vad händer med kretsens sammanlagda resistans? Använd sedan Ohms lag, först för hela kretsen och sedan för R₁.', 2,
      fig_byt(), formaga=('begrepp', 'resonemang')),
]
