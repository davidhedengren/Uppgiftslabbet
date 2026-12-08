"""Fy1, Seriekoppling (seriekoppling), andra omgången. Tio uppgifter, sex på träningsnivå 1 och fyra på nivå 2 (2026-12-08).

Första omgången (fy1_seriekoppling.py) gav ljusslinga, voltmetrar, potentiometer, terrarium och U–I-graf. Här finns
battericeller i serie i en elcykel, vad som händer med spänningen över varje lampa när en fjärde lampa kopplas in
(flerval), en ersättningsresistans med kΩ och Ω, två högtalare i serie, en voltmeter över tre av fyra lika
resistorer, hur många lampor en adapter räcker till, strömmen i en eluppvärmd bilstol, vad en reglerbar resistor är
inställd på, spänningen över en leksaksmotor och resistorn som behövs för att en lampa ska få rätt spänning.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, INK, ROD, svg, text
from .fy1_multimeter import batteri_v, lampa, matare, motstand_h, trad
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'seriekoppling'
VARDESIFFROR = 2
ERS = 'Ersättningsresistans och ström i serie'
DELN = 'Spänningsdelning i seriekoppling'
GRA = '#4a5b6a'

SERIE_R = 'Seriekoppling: \\(R=R_1+R_2\\)'
OHM = 'Ohms lag: \\(U=RI\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


# ------------------------------------------------------------------ figurer
def symbol(typ, x, y, farg=INK):
    """Komponent på en vågrät ledning. Returnerar (svg, halv bredd)."""
    if typ == 'R':
        return motstand_h(x, y), 20
    if typ == 'L':
        return lampa(x, y), 12
    if typ == 'M':
        return (f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{farg}" stroke-width="2"/>'
                + text(x, y + 6, 'M', 16, fill=farg, bold=True)), 16
    raise ValueError(typ)


def serie(el, batt=None, amp=None, volt=(), w=440, h=200, yt=70, yb=170, xb=70, x0=140, x1=None, etikett=''):
    """Batteri till vänster och komponenterna i rad på den övre ledningen.

    el: [(typ, namn, värde, färg, streckad)]; amp: (x, text, färg) på den nedre ledningen;
    volt: [(xa, xb, text, färg)] voltmetrar ovanför komponenterna.
    """
    x1 = x1 or w - 80
    n = len(el)
    xs = [x0 + (x1 - x0) * i / max(n - 1, 1) for i in range(n)]
    xh = x1 + 50
    ym = (yt + yb) / 2
    ut = batteri_v(xb, ym, batt) + trad([(xb, ym - 6), (xb, yt)]) + trad([(xb, ym + 6), (xb, yb)])
    x_fore = xb
    for (typ, namn, varde, farg, streck), x in zip(el, xs):
        s, hb = symbol(typ, x, yt)
        if streck:
            s = s.replace(f'stroke="{INK}"', f'stroke="{ROD}" stroke-dasharray="5 3"')
        ut += trad([(x_fore, yt), (x - hb, yt)]) + s
        x_fore = x + hb
        if namn:
            ut += text(x, yt + (34 if typ != 'M' else 38), namn, 13, fill=GRA if not streck else ROD, bold=True)
        if varde:
            ut += text(x, yt + (52 if typ != 'M' else 56), varde, 13, fill=farg, bold=True)
    ut += trad([(x_fore, yt), (xh, yt), (xh, yb)])
    if amp:
        xa, s, farg = amp
        ut += trad([(xh, yb), (xa + 14, yb)]) + matare(xa, yb, 'A') + trad([(xa - 14, yb), (xb, yb)]) + text(xa, yb - 22, s, 13, fill=farg, bold=True)
    else:
        ut += trad([(xh, yb), (xb, yb)])
    for xa, xbv, s, farg in volt:
        xm = (xa + xbv) / 2
        ut += (f'<circle cx="{xa}" cy="{yt}" r="3.5" fill="{INK}"/><circle cx="{xbv}" cy="{yt}" r="3.5" fill="{INK}"/>'
               + trad([(xa, yt), (xa, yt - 55), (xm - 14, yt - 55)]) + matare(xm, yt - 55, 'V') + trad([(xm + 14, yt - 55), (xbv, yt - 55), (xbv, yt)])
               + text(xm, yt - 77, s, 13, fill=farg, bold=True))
    return svg(w, h, etikett, ut)


def fig_celler():
    y = 85
    ut = ''
    xs = [70, 120, 170, 290, 340]
    for i, x in enumerate(xs):
        ut += (f'<rect x="{x - 20}" y="{y - 30}" width="40" height="60" rx="6" fill="#eef4fc" stroke="{INK}" stroke-width="2"/>'
               + f'<rect x="{x - 6}" y="{y - 36}" width="12" height="6" fill="{INK}"/>' + text(x, y + 5, '3,6 V', 12, fill=INK, bold=True))
        if i < len(xs) - 1 and xs[i + 1] - x < 60:
            ut += trad([(x + 20, y), (xs[i + 1] - 20, y)])
    ut += trad([(190, y), (205, y)]) + text(230, y + 5, '• • •', 15, fill=INK, bold=True) + trad([(255, y), (270, y)])
    ut += text(205, y + 62, '10 celler i serie', 14, fill=BLA, bold=True)
    return svg(410, 170, 'Ett elcykelbatteri med 10 likadana celler på 3,6 volt kopplade efter varandra i serie. Figuren visar fem av cellerna '
               'och tre punkter för de celler som inte är ritade.', ut)


def fig_fjarde():
    return serie([('L', 'L₁', None, BLA, False), ('L', 'L₂', None, BLA, False), ('L', 'L₃', None, BLA, False), ('L', 'L₄', 'kopplas in', ROD, True)],
                 w=460, etikett='Tre likadana lampor L1, L2 och L3 i serie med ett batteri. En fjärde likadan lampa L4, ritad streckad, kopplas in i serie.')


def fig_k_ohm():
    return serie([('R', 'R₁', '2,2 kΩ', BLA, False), ('R', 'R₂', '470 Ω', BLA, False)], x0=160, x1=300, w=420,
                 etikett='Två resistorer i serie med ett batteri. R1 har resistansen 2,2 kiloohm och R2 har 470 ohm.')


def fig_hogtalare():
    def hogtalare(x, y):
        return (f'<rect x="{x - 10}" y="{y - 14}" width="12" height="28" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                + f'<path d="M{x + 2} {y - 14} L{x + 20} {y - 30} L{x + 20} {y + 30} L{x + 2} {y + 14}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    yt, yb = 90, 200
    ut = (f'<rect x="30" y="{yt + 20}" width="90" height="70" rx="8" fill="#dfe8f3" stroke="{INK}" stroke-width="2"/>'
          + text(75, yt + 60, 'förstärkare', 12, fill=INK, bold=True)
          + trad([(120, yt + 35), (150, yt + 35), (150, yt), (190, yt)]) + hogtalare(200, yt) + trad([(220, yt), (290, yt)])
          + hogtalare(300, yt) + trad([(320, yt), (380, yt), (380, yb), (150, yb), (150, yt + 75), (120, yt + 75)])
          + text(205, yt + 52, '8 Ω', 13, fill=BLA, bold=True) + text(305, yt + 52, '8 Ω', 13, fill=BLA, bold=True))
    return svg(420, 225, 'En förstärkare och två högtalare på 8 ohm vardera kopplade i serie.', ut)


def fig_tre_av_fyra():
    return serie([('R', None, 'R', BLA, False)] * 4, batt='28 V', volt=[(195, 405, '?', ROD)], x0=160, x1=380, w=470, h=240, yt=120, yb=215,
                 etikett='Fyra likadana resistorer i serie med ett batteri på 28 volt. En voltmeter är kopplad över de tre högra resistorerna '
                         'och visar ett okänt värde.')


def fig_adapter():
    return serie([('L', None, '2,4 V', BLA, False), ('L', None, '2,4 V', BLA, False), ('L', None, '2,4 V', BLA, False)], batt='12 V',
                 x0=150, x1=300, w=440,
                 etikett='En adapter på 12 volt och några lampor gjorda för 2,4 volt i serie. Figuren visar tre lampor, men antalet är okänt.'
                 ).replace('</svg>', text(343, 58, '• • •', 14, fill=INK, bold=True) + '</svg>')


def fig_bilstol():
    return serie([('R', 'sits', '150 Ω', BLA, False), ('R', 'rygg', '330 Ω', BLA, False)], batt='24 V', amp=(260, '?', ROD), x0=170, x1=320,
                 w=430, etikett='Två värmeslingor i en bilstol i serie: sitsen har 150 ohm och ryggen 330 ohm. Batteriet ger 24 volt. '
                                'En amperemeter i kretsen visar ett okänt värde.')


def fig_reglerbar():
    ut = serie([('L', 'lampa', '56 Ω', BLA, False), ('R', 'R', '?', ROD, False)], batt='12 V', amp=(260, '0,125 A', BLA), x0=170, x1=320, w=430,
               etikett='En lampa på 56 ohm i serie med en reglerbar resistor R med okänd resistans och ett batteri på 12 volt. '
                       'Amperemetern visar 0,125 ampere.')
    # Pilen genom resistorn visar att den är reglerbar.
    return ut.replace('</svg>', f'<line x1="300" y1="84" x2="338" y2="56" stroke="{INK}" stroke-width="2"/>'
                                f'<path d="M343 52 L332 55 L338 63 Z" fill="{INK}"/></svg>')


def fig_motor():
    return serie([('M', 'motor', '15 Ω', BLA, False), ('R', 'R', '45 Ω', BLA, False)], batt='10 V', volt=[(140, 210, 'U = ?', ROD)],
                 x0=175, x1=320, w=430, h=240, yt=120, yb=215,
                 etikett='En leksaksmotor på 15 ohm och en resistor på 45 ohm i serie med ett batteri på 10 volt. En voltmeter är kopplad '
                         'över motorn och visar ett okänt värde.')


def fig_lampa_r():
    return serie([('L', 'lampa', '3,0 V, 0,20 A', BLA, False), ('R', 'R', '?', ROD, False)], batt='9,0 V', x0=170, x1=320, w=440,
                 etikett='En lampa märkt 3,0 volt och 0,20 ampere i serie med en resistor R med okänd resistans och ett batteri på 9,0 volt.')


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    assert 10 * 3.6 == 36 and 2200 + 470 == 2670 and 3 * 28 / 4 == 21 and abs(12 / 2.4 - 5) < 1e-12
    assert abs(24 / 480 - 0.050) < 1e-12 and abs(12 / 0.125 - 56 - 40) < 1e-9
    assert abs(10 * 15 / 60 - 2.5) < 1e-12 and abs((9.0 - 3.0) / 0.20 - 30) < 1e-9
    return [
    U('battericeller i serie i en elcykel', DELN,
      '<p>Batteriet i en elcykel består av 10 likadana celler som är seriekopplade. Varje cell har spänningen 3,6 V.</p>{FIG}'
      '<p>Vilken spänning har hela batteriet?</p>',
      Num(36, 'V', 1e-6),
      [givet(['10\\ \\text{celler i serie}', 'U_{\\text{cell}}=3{,}6\\ \\text{V}'], 'batteriets spänning \\(U\\).'),
       S('Spänningar i serie adderas: \\(U=U_1+U_2+\\dots+U_{10}\\)', P('Alla celler har samma spänning, så summan blir 10 gånger en cells spänning.'),
         M('U=10\\cdot3{,}6\\ \\text{V}=36\\ \\text{V}'))],
      '36 V.', 'När celler seriekopplas läggs deras spänningar ihop.', 1,
      fig_celler(), formaga=('procedur',)),
    U('spänningen över varje lampa när en fjärde lampa kopplas in', DELN,
      '<p>Tre likadana lampor är seriekopplade till ett batteri. Sedan kopplas en fjärde likadan lampa in i serie med dem.</p>{FIG}'
      '<p>Vad händer med spänningen över lampa L₁?</p>',
      Alt([('Den ökar', False, 'Batteriets spänning är densamma men ska nu delas mellan fler lampor.'),
           ('Den minskar', True, 'Batteriets spänning delas nu lika mellan fyra lampor i stället för tre.'),
           ('Den är oförändrad', False, 'Det gäller i en parallellkoppling. I en seriekoppling delar lamporna på batteriets spänning.'),
           ('Den blir noll', False, 'Kretsen är fortfarande sluten, så det går ström genom alla lamporna.')]),
      [S('Spänningarna i en seriekrets: \\(U=U_1+U_2+U_3+\\dots\\)', P('Lamporna är likadana, så batteriets spänning \\(U\\) delas lika mellan dem.')),
       S('Före och efter', M('\\text{före: }U_1=\\dfrac{U}{3}\\qquad\\text{efter: }U_1=\\dfrac{U}{4}'),
         P('En fjärdedel är mindre än en tredjedel, så spänningen över L₁ minskar.'))],
      'Den minskar.', 'Hur delas batteriets spänning mellan likadana lampor i serie?', 1,
      fig_fjarde(), raknare=False, formaga=('begrepp',)),
    U('ersättningsresistans med kΩ och Ω', ERS,
      '<p>Två resistorer på 2,2 kΩ och 470 Ω är seriekopplade.</p>{FIG}<p>Hur stor är ersättningsresistansen?</p>',
      Num(2670, 'Ω', 1e-6),
      [givet(['R_1=2{,}2\\ \\text{k}\\Omega=2\\,200\\ \\Omega', 'R_2=470\\ \\Omega'], 'ersättningsresistansen \\(R\\).'),
       S(SERIE_R, P('Gör om till samma enhet innan du lägger ihop.'), M('R=2\\,200\\ \\Omega+470\\ \\Omega=2\\,670\\ \\Omega\\approx2{,}7\\ \\text{k}\\Omega'))],
      '2 670 Ω (2,67 kΩ).', 'Gör om kΩ till Ω innan du lägger ihop.', 1,
      fig_k_ohm(), formaga=('procedur',)),
    U('två högtalare i serie', ERS,
      '<p>Två högtalare med resistansen 8 Ω vardera är seriekopplade till en förstärkare.</p>{FIG}'
      '<p>Hur stor resistans är förstärkaren ansluten till?</p>',
      Num(16, 'Ω', 1e-6),
      [givet(['R_1=R_2=8\\ \\Omega', '\\text{seriekopplade}'], 'ersättningsresistansen \\(R\\).'),
       S(SERIE_R, M('R=8\\ \\Omega+8\\ \\Omega=16\\ \\Omega'))],
      '16 Ω.', 'Förstärkaren ser de två högtalarna som en enda resistans. Hur får man den i en seriekoppling?', 1,
      fig_hogtalare(), raknare=False, formaga=('procedur',)),
    U('en voltmeter över tre av fyra lika resistorer', DELN,
      '<p>Fyra likadana resistorer är seriekopplade till ett batteri på 28 V. En voltmeter kopplas över tre av dem.</p>{FIG}'
      '<p>Vad visar voltmetern?</p>',
      Num(21, 'V', 1e-6),
      [givet(['U=28\\ \\text{V}', '4\\ \\text{likadana resistorer i serie}'], 'spänningen över tre av resistorerna.'),
       S('Spänningarna i en seriekrets: \\(U=U_1+U_2+U_3+U_4\\)', P('Resistorerna är likadana och har samma ström, så de får lika stor spänning.'),
         M('U_1=\\dfrac{28\\ \\text{V}}{4}=7{,}0\\ \\text{V}')),
       S('Voltmetern mäter över tre resistorer', M('3\\cdot7{,}0\\ \\text{V}=21\\ \\text{V}'))],
      '21 V.', 'Hur stor spänning ligger över en av resistorerna?', 1,
      fig_tre_av_fyra(), raknare=False, formaga=('procedur', 'begrepp')),
    U('hur många lampor en adapter räcker till', DELN,
      '<p>Några likadana lampor ska seriekopplas till en adapter som ger 12 V. Varje lampa är gjord för spänningen 2,4 V.</p>{FIG}'
      '<p>Hur många lampor ska seriekopplas för att varje lampa ska få rätt spänning?</p>',
      Antal(5),
      [givet(['U=12\\ \\text{V}', 'U_{\\text{lampa}}=2{,}4\\ \\text{V}'], 'antalet lampor \\(n\\).'),
       S('Spänningarna i en seriekrets: \\(U=n\\cdot U_{\\text{lampa}}\\)', P('Lamporna är likadana, så adapterns spänning delas lika mellan dem.'),
         M('n=\\dfrac{12\\ \\text{V}}{2{,}4\\ \\text{V}}=5'))],
      '5 lampor.', 'Lamporna delar lika på adapterns spänning.', 1,
      fig_adapter(), raknare=False, formaga=('procedur', 'begrepp')),
    U('strömmen i en eluppvärmd bilstol', ERS,
      '<p>En eluppvärmd bilstol har två värmeslingor som är seriekopplade, en i sitsen på 150 Ω och en i ryggen på 330 Ω. '
      'De är anslutna till 24 V.</p>{FIG}<p>Hur stor ström går genom värmeslingorna?</p>',
      Num(0.050, 'A', 1e-6),
      [givet(['R_1=150\\ \\Omega', 'R_2=330\\ \\Omega', 'U=24\\ \\text{V}'], 'strömmen \\(I\\).'),
       S(SERIE_R, M('R=150\\ \\Omega+330\\ \\Omega=480\\ \\Omega')),
       S(OHM + ' ger \\(I=\\dfrac{U}{R}\\)', M('I=\\dfrac{24\\ \\text{V}}{480\\ \\Omega}=0{,}050\\ \\text{A}'))],
      '0,050 A (50 mA).', 'Räkna först ut den totala resistansen.', 2,
      fig_bilstol(), formaga=('procedur',)),
    U('vad en reglerbar resistor är inställd på', ERS,
      '<p>En lampa med resistansen 56 Ω är seriekopplad med en reglerbar resistor R till ett batteri på 12 V. Amperemetern visar 0,125 A.</p>{FIG}'
      '<p>Vilken resistans är R inställd på?</p>',
      Num(40, 'Ω', 1e-6),
      [givet(['R_{\\text{lampa}}=56\\ \\Omega', 'U=12\\ \\text{V}', 'I=0{,}125\\ \\text{A}'], 'resistansen \\(R\\).'),
       S('Ohms lag för hela kretsen: \\(R_{\\text{tot}}=\\dfrac{U}{I}\\)', M('R_{\\text{tot}}=\\dfrac{12\\ \\text{V}}{0{,}125\\ \\text{A}}=96\\ \\Omega')),
       S('Seriekoppling: \\(R_{\\text{tot}}=R_{\\text{lampa}}+R\\)', M('R=96\\ \\Omega-56\\ \\Omega=40\\ \\Omega'))],
      '40 Ω.', 'Räkna ut hela kretsens resistans ur batteriets spänning och strömmen.', 2,
      fig_reglerbar(), formaga=('procedur',)),
    U('spänningen över en leksaksmotor', DELN,
      '<p>En leksaksmotor med resistansen 15 Ω är seriekopplad med en resistor på 45 Ω till ett batteri på 10 V.</p>{FIG}'
      '<p>Hur stor spänning ligger över motorn?</p>',
      Num(2.5, 'V', 1e-6),
      [givet(['R_{\\text{motor}}=15\\ \\Omega', 'R=45\\ \\Omega', 'U=10\\ \\text{V}'], 'spänningen över motorn.'),
       S(SERIE_R + ' och ' + OHM, M('R_{\\text{tot}}=15\\ \\Omega+45\\ \\Omega=60\\ \\Omega'),
         M('I=\\dfrac{10\\ \\text{V}}{60\\ \\Omega}=\\dfrac{1}{6}\\ \\text{A}')),
       S(OHM + ' för motorn', M('U_{\\text{motor}}=15\\ \\Omega\\cdot\\dfrac{1}{6}\\ \\text{A}=2{,}5\\ \\text{V}'),
         P('Motorn har en fjärdedel av den totala resistansen och får därför en fjärdedel av spänningen.'))],
      '2,5 V.', 'Räkna ut strömmen i kretsen först. Strömmen är lika stor genom motorn och resistorn.', 2,
      fig_motor(), formaga=('procedur',)),
    U('resistorn som ger en lampa rätt spänning', DELN,
      '<p>En lampa är märkt 3,0 V och 0,20 A. Den ska drivas av ett batteri på 9,0 V och seriekopplas därför med en resistor R.</p>{FIG}'
      '<p>Vilken resistans ska R ha för att lampan ska få spänningen 3,0 V?</p>',
      Num(30, 'Ω', 1e-6),
      [givet(['U=9{,}0\\ \\text{V}', 'U_{\\text{lampa}}=3{,}0\\ \\text{V}', 'I=0{,}20\\ \\text{A}'], 'resistansen \\(R\\).'),
       S('Spänningarna i en seriekrets: \\(U=U_{\\text{lampa}}+U_R\\)', M('U_R=9{,}0\\ \\text{V}-3{,}0\\ \\text{V}=6{,}0\\ \\text{V}')),
       S(OHM + ' för resistorn: \\(R=\\dfrac{U_R}{I}\\)', P('Strömmen är densamma i hela seriekretsen, alltså 0,20 A.'),
         M('R=\\dfrac{6{,}0\\ \\text{V}}{0{,}20\\ \\text{A}}=30\\ \\Omega'))],
      '30 Ω.', 'Hur stor spänning blir kvar till resistorn? Vilken ström går genom den?', 2,
      fig_lampa_r(), formaga=('procedur',)),
    ]


UPPG = uppgifter()
