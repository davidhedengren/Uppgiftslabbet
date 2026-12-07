"""Fy1, Multimetern (multimeter). Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade mest flerval om uttag, vred och inkoppling. Här används mätarna också för att få fram värden: avläsning
av en analog amperemeter, varför en voltmeter har stor resistans (flerval), strömmen i huvudledningen ur två
grenströmmar, spänningen över två parallellkopplade lampor, resistansen ur två mätare, en lampa som visar OL
(flerval), spänningen över två av tre lika motstånd, en display i mA omräknad till A, vilken mätare som är
amperemetern (flerval) och strömmen i den gren som saknar mätvärde.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'multimeter'
VARDESIFFROR = 2
UTTAG = 'Välja uttag för sladdarna'
FUNK = 'Välja funktion och mätområde'
KOPPLA = 'Koppla in multimetern i kretsen'
GRA = '#4a5b6a'

OHM = 'Ohms lag: \\(U=RI\\)'
GREN = 'Strömmen delar sig i en förgrening: \\(I=I_1+I_2\\)'
PAR = 'Parallellkopplade delar har samma spänning: \\(U_1=U_2\\)'


# ------------------------------------------------------------------ kretssymboler
# Ledningarna ritas fram till symbolernas kant och inte bakom dem, så att bokstäverna i mätarna inte ligger på en linje.
def trad(punkter, farg=INK):
    return ''.join(linje(punkter[i], punkter[i + 1], farg, 2) for i in range(len(punkter) - 1))


def matare(x, y, bokstav, r=14):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>' + text(x, y + 5, bokstav, 14, fill=INK, bold=True)


def lampa(x, y, r=12):
    d = r * 0.7
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + linje((x - d, y - d), (x + d, y + d), INK, 1.6) + linje((x - d, y + d), (x + d, y - d), INK, 1.6))


def motstand_h(x, y, w=40, h=14):
    return f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2"/>'


def motstand_v(x, y, w=14, h=40):
    return f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2"/>'


def batteri_v(x, y, etikett=None):
    """Lodrätt batteri mellan y - 6 och y + 6: lång platta (+) överst."""
    ut = (linje((x - 18, y - 6), (x + 18, y - 6), INK, 2.4) + linje((x - 9, y + 6), (x + 9, y + 6), INK, 5)
          + text(x + 22, y - 10, '+', 15, 'start', ROD, True) + text(x + 22, y + 22, '−', 15, 'start', BLA, True))
    if etikett:
        ut += text(x - 24, y + 5, etikett, 14, 'end', INK, True)
    return ut


# ------------------------------------------------------------------ figurer
def fig_analog():
    cx, cy, r = 210, 200, 140
    vinkel = lambda v: math.radians(150 - 120 * v / 50)  # noqa: E731
    ut = f'<path d="M{cx + r * math.cos(vinkel(0)):.1f} {cy - r * math.sin(vinkel(0)):.1f} A{r} {r} 0 0 1 {cx + r * math.cos(vinkel(50)):.1f} {cy - r * math.sin(vinkel(50)):.1f}" fill="none" stroke="{INK}" stroke-width="2"/>'
    for v in range(0, 51):
        a = vinkel(v)
        lang = 16 if v % 10 == 0 else (11 if v % 5 == 0 else 6)
        ut += linje((cx + r * math.cos(a), cy - r * math.sin(a)), (cx + (r - lang) * math.cos(a), cy - (r - lang) * math.sin(a)), INK, 1.6 if v % 5 == 0 else 1)
        if v % 10 == 0:
            ut += text(cx + (r + 16) * math.cos(a), cy - (r + 16) * math.sin(a) + 5, str(v), 14, fill=INK, bold=True)
    a = vinkel(32)
    ut += (linje((cx, cy), (cx + (r - 8) * math.cos(a), cy - (r - 8) * math.sin(a)), ROD, 2.4) + f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>'
           + text(cx - 60, cy - 36, 'mA', 16, fill=GRA, bold=True))
    return svg(420, 230, 'En analog amperemeter med skalan 0 till 50 milliampere. Det finns fyra smådelar mellan varje femtal. Visaren står två smådelar efter 30.', ut)


def fig_volt_lampa():
    inre = (batteri_v(80, 120) + trad([(80, 114), (80, 60), (198, 60)]) + lampa(210, 60) + trad([(222, 60), (340, 60), (340, 190), (80, 190), (80, 126)])
            + trad([(180, 60), (180, 110), (196, 110)]) + matare(210, 110, 'V') + trad([(224, 110), (240, 110), (240, 60)])
            + text(232, 44, 'lampa', 13, 'start', INK, True))
    return svg(420, 215, 'Ett batteri och en lampa i en sluten krets. En voltmeter är kopplad parallellt med lampan.', inre)


def fig_grenar():
    inre = (batteri_v(60, 130) + trad([(60, 124), (60, 60), (106, 60)]) + matare(120, 60, 'A') + trad([(134, 60), (330, 60)])
            + trad([(60, 136), (60, 210), (330, 210)]) + text(120, 36, '? A', 13, fill=ROD, bold=True)
            + trad([(220, 60), (220, 98)]) + lampa(220, 110) + trad([(220, 122), (220, 146)]) + matare(220, 160, 'A') + trad([(220, 174), (220, 210)])
            + trad([(330, 60), (330, 98)]) + lampa(330, 110) + trad([(330, 122), (330, 146)]) + matare(330, 160, 'A') + trad([(330, 174), (330, 210)])
            + text(240, 165, '0,30 A', 13, 'start', BLA, True) + text(350, 165, '0,45 A', 13, 'start', BLA, True))
    return svg(420, 230, 'Två lampor parallellkopplade till ett batteri. Amperemetrarna i grenarna visar 0,30 och 0,45 ampere. En amperemeter i huvudledningen visar okänd ström.', inre)


def fig_parlampor():
    inre = (batteri_v(60, 130) + trad([(60, 124), (60, 60), (330, 60)]) + trad([(60, 136), (60, 200), (330, 200)])
            + trad([(190, 60), (190, 118)]) + lampa(190, 130) + trad([(190, 142), (190, 200)])
            + trad([(190, 90), (250, 90), (250, 116)]) + matare(250, 130, 'V') + trad([(250, 144), (250, 170), (190, 170)])
            + trad([(330, 60), (330, 118)]) + lampa(330, 130) + trad([(330, 142), (330, 200)])
            + text(168, 135, 'L₁', 14, 'end', INK, True) + text(346, 135, 'L₂', 14, 'start', INK, True) + text(270, 135, '4,5 V', 13, 'start', BLA, True))
    return svg(420, 220, 'Två lampor L1 och L2 parallellkopplade till ett batteri. En voltmeter över L1 visar 4,5 volt.', inre)


def fig_ohm():
    inre = (batteri_v(70, 130) + trad([(70, 124), (70, 70), (180, 70)]) + motstand_h(200, 70) + trad([(220, 70), (330, 70), (330, 116)])
            + matare(330, 130, 'A') + trad([(330, 144), (330, 200), (70, 200), (70, 136)])
            + trad([(170, 70), (170, 30), (186, 30)]) + matare(200, 30, 'V') + trad([(214, 30), (230, 30), (230, 70)])
            + text(200, 100, 'R', 15, fill=INK, bold=True) + text(242, 24, '6,0 V', 13, 'start', BLA, True) + text(350, 135, '0,25 A', 13, 'start', BLA, True))
    return svg(420, 220, 'Ett motstånd R i serie med en amperemeter. Voltmetern över motståndet visar 6,0 volt och amperemetern 0,25 ampere.', inre)


def fig_ol():
    inre = (f'<rect x="40" y="30" width="140" height="170" rx="14" fill="#e8edf2" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="58" y="48" width="104" height="44" rx="4" fill="#c9d8c2" stroke="{INK}" stroke-width="1.6"/>'
            + text(110, 80, 'OL', 26, fill=INK, bold=True) + f'<circle cx="110" cy="140" r="26" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + linje((110, 140), (110, 118), INK, 3) + text(110, 108, 'Ω', 13, fill=INK, bold=True)
            + f'<circle cx="80" cy="184" r="6" fill="{INK}"/><circle cx="140" cy="184" r="6" fill="{ROD}"/>'
            + f'<path d="M80 190 C 90 230, 240 220, 279 156" fill="none" stroke="{INK}" stroke-width="2"/>'
            + f'<path d="M140 190 C 160 215, 290 215, 300 176" fill="none" stroke="{ROD}" stroke-width="2"/>'
            + f'<circle cx="300" cy="171" r="4" fill="#7d8b97"/>'
            + f'<circle cx="300" cy="100" r="40" fill="#fffbe6" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="282" y="140" width="36" height="28" fill="#c9d3dc" stroke="{INK}" stroke-width="2"/>'
            + f'<path d="M286 116 L292 86 L300 104 L308 86 L314 116" fill="none" stroke="#8a6a3a" stroke-width="1.6"/>'
            + text(360, 70, 'glödlampa', 13, 'start', INK, True))
    return svg(460, 235, 'En multimeter inställd på resistans är kopplad till en glödlampas två anslutningar. Displayen visar OL.', inre)


def fig_tre_r():
    inre = (batteri_v(60, 140, '12 V') + trad([(60, 134), (60, 90), (110, 90)]) + motstand_h(130, 90) + trad([(150, 90), (190, 90)])
            + motstand_h(210, 90) + trad([(230, 90), (270, 90)]) + motstand_h(290, 90) + trad([(310, 90), (350, 90), (350, 200), (60, 200), (60, 146)])
            + text(130, 120, 'R', 14, fill=INK, bold=True) + text(210, 120, 'R', 14, fill=INK, bold=True) + text(290, 120, 'R', 14, fill=INK, bold=True)
            + trad([(170, 90), (170, 40), (236, 40)]) + matare(250, 40, 'V') + trad([(264, 40), (330, 40), (330, 90)])
            + text(250, 74, 'U = ?', 13, fill=ROD, bold=True))
    return svg(420, 220, 'Tre lika motstånd i serie med ett batteri på 12 volt. En voltmeter är kopplad över det andra och tredje motståndet tillsammans.', inre)


def fig_display():
    inre = (f'<rect x="120" y="20" width="180" height="200" rx="14" fill="#e8edf2" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="140" y="38" width="140" height="52" rx="4" fill="#c9d8c2" stroke="{INK}" stroke-width="1.6"/>'
            + text(210, 76, '87.0', 30, fill=INK, bold=True)
            + f'<circle cx="210" cy="152" r="34" fill="#fff" stroke="{INK}" stroke-width="2"/>' + linje((210, 152), (236, 132), INK, 3)
            + text(252, 128, 'mA', 14, 'start', ROD, True) + text(160, 128, 'V', 13, 'end', GRA, True) + text(160, 186, 'Ω', 13, 'end', GRA, True)
            + text(262, 186, 'A', 13, 'start', GRA, True))
    return svg(420, 235, 'En multimeter med vredet på milliampere. Displayen visar 87.0.', inre)


def fig_vilken():
    inre = (batteri_v(80, 130) + trad([(80, 124), (80, 60), (134, 60)]) + matare(150, 60, 'M₁', 16) + trad([(166, 60), (330, 60), (330, 118)])
            + lampa(330, 130) + trad([(330, 142), (330, 200), (80, 200), (80, 136)])
            + trad([(330, 90), (260, 90), (260, 114)]) + matare(260, 130, 'M₂', 16) + trad([(260, 146), (260, 170), (330, 170)])
            + text(346, 135, 'lampa', 13, 'start', INK, True))
    return svg(420, 220, 'En krets med ett batteri och en lampa. Mätaren M1 sitter i ledningen i serie med lampan, och mätaren M2 är kopplad parallellt med lampan.', inre)


def fig_saknad():
    inre = (batteri_v(60, 130) + trad([(60, 124), (60, 60), (106, 60)]) + matare(120, 60, 'A') + trad([(134, 60), (330, 60)])
            + trad([(60, 136), (60, 210), (330, 210)]) + text(120, 36, '0,90 A', 13, fill=BLA, bold=True)
            + trad([(220, 60), (220, 98)]) + lampa(220, 110) + trad([(220, 122), (220, 146)]) + matare(220, 160, 'A') + trad([(220, 174), (220, 210)])
            + trad([(330, 60), (330, 90)]) + motstand_v(330, 110) + trad([(330, 130), (330, 146)]) + matare(330, 160, 'A') + trad([(330, 174), (330, 210)])
            + text(240, 165, '0,35 A', 13, 'start', BLA, True) + text(350, 165, '?', 15, 'start', ROD, True))
    return svg(420, 230, 'En lampa och ett motstånd parallellkopplade. Amperemetern i huvudledningen visar 0,90 ampere och den i lampans gren 0,35 ampere. Strömmen i motståndets gren är okänd.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('avläsning av en analog amperemeter', FUNK,
      '<p>Figuren visar skalan på en analog amperemeter som mäter i milliampere.</p>{FIG}<p>Hur stor ström visar mätaren?</p>',
      Num(32, 'mA', 0.01),
      [S('Bestäm värdet av en smådel', P('Mellan 30 och 40 är det tio steg: fyra smådelar mellan 30 och 35 och fyra mellan 35 och 40. Varje steg är alltså 1 mA.')),
       S('Läs av visaren', P('Visaren står två smådelar efter 30 mA.'), M('I=30\\ \\text{mA}+2\\cdot1\\ \\text{mA}=32\\ \\text{mA}'))],
      'Mätaren visar 32 mA.', 'Hur mycket är en smådel värd? Räkna smådelarna mellan 30 och 40.', 1,
      fig_analog(), formaga=('procedur',)),
    U('varför en voltmeter har stor resistans', KOPPLA,
      '<p>En voltmeter kopplas parallellt med en lampa för att mäta spänningen över lampan.</p>{FIG}'
      '<p>Varför ska voltmetern ha mycket stor resistans?</p>',
      Alt([('Så att voltmetern inte går sönder av den höga spänningen', False, 'Spänningen över lampan är densamma oavsett voltmeterns resistans. Resistansen ska skydda kretsen från att påverkas.'),
           ('Så att nästan ingen ström går genom voltmetern och kretsen inte påverkas', True,
            'Voltmetern ligger parallellt med lampan. Med stor resistans tar den nästan ingen ström, och lampan får samma ström som utan mätare.'),
           ('Så att hela strömmen går genom voltmetern', False, 'Det är tvärtom. Om hela strömmen gick genom voltmetern skulle lampan slockna.'),
           ('Så att spänningen över lampan blir större', False, 'Voltmetern ska mäta spänningen, inte ändra den.')]),
      [S('Parallellkopplade delar har samma spänning: \\(U_V=U_{\\text{lampa}}\\)', P('Voltmetern ligger parallellt med lampan och får därför samma spänning som lampan.')),
       S('Strömmen genom voltmetern: \\(I_V=\\dfrac{U}{R_V}\\)', P('När \\(R_V\\) är mycket stor blir \\(I_V\\) nästan noll. Kretsen fungerar då som utan mätare, och mätningen blir rätt.'))],
      'Med stor resistans går nästan ingen ström genom voltmetern, så den påverkar inte kretsen.', 'Voltmetern är en extra gren bredvid lampan. Vad händer med strömmen i kretsen om grenen leder bra?', 1,
      fig_volt_lampa(), formaga=('begrepp',)),
    U('strömmen i huvudledningen ur grenströmmarna', KOPPLA,
      '<p>Två lampor är parallellkopplade. Amperemetrarna i grenarna visar 0,30 A och 0,45 A.</p>{FIG}'
      '<p>Vad visar amperemetern i huvudledningen?</p>',
      Num(0.75, 'A', 1e-6),
      [givet('\\(I_1=0{,}30\\) A och \\(I_2=0{,}45\\) A i grenarna. Sökt: strömmen \\(I\\) i huvudledningen.'),
       S(GREN, M('I=0{,}30\\ \\text{A}+0{,}45\\ \\text{A}=0{,}75\\ \\text{A}'), P('All ström som går in i förgreningen kommer ut i grenarna.'))],
      'Amperemetern i huvudledningen visar 0,75 A.', 'Strömmen i huvudledningen delar sig i de två grenarna. Hur hänger strömmarna ihop?', 1,
      fig_grenar(), formaga=('procedur',)),
    U('spänningen över två parallellkopplade lampor', KOPPLA,
      '<p>Två olika lampor, L₁ och L₂, är parallellkopplade till ett batteri. En voltmeter över L₁ visar 4,5 V.</p>{FIG}'
      '<p>Vad visar voltmetern om den i stället kopplas över L₂?</p>',
      Num(4.5, 'V', 1e-6),
      [givet('Voltmetern över \\(L_1\\) visar 4,5 V. Lamporna är parallellkopplade. Sökt: spänningen \\(U_2\\) över \\(L_2\\).'),
       S(PAR, P('Båda lamporna är kopplade direkt mellan samma två ledningar. Spänningen är därför lika stor över dem, även om lamporna är olika.'),
         M('U_2=U_1=4{,}5\\ \\text{V}'))],
      'Voltmetern visar 4,5 V även över L₂.', 'Mellan vilka två ledningar sitter L₁ och L₂? Spelar det roll att lamporna är olika?', 1,
      fig_parlampor(), formaga=('begrepp', 'procedur')),
    U('resistansen ur en voltmeter och en amperemeter', KOPPLA,
      '<p>För att bestämma resistansen hos ett motstånd kopplar Sara en voltmeter över motståndet och en amperemeter i serie med det. '
      'Voltmetern visar 6,0 V och amperemetern 0,25 A.</p>{FIG}<p>Hur stor är motståndets resistans?</p>',
      Num(24, 'Ω', 1e-6),
      [givet('\\(U=6{,}0\\) V över motståndet, \\(I=0{,}25\\) A genom det. Sökt: resistansen \\(R\\).'),
       S(OHM + ', lös ut \\(R\\)', M('R=\\frac UI=\\frac{6{,}0\\ \\text{V}}{0{,}25\\ \\text{A}}=24\\ \\Omega'))],
      'Motståndets resistans är 24 Ω.', 'Vilket samband kopplar ihop spänning, ström och resistans?', 2,
      fig_ohm(), formaga=('procedur',)),
    U('en lampa där multimetern visar OL', FUNK,
      '<p>En glödlampa lyser inte när den sitter i sin hållare. Du skruvar ur den och mäter resistansen mellan lampans två anslutningar. '
      'Displayen visar OL.</p>{FIG}<p>Vad betyder det?</p>',
      Alt([('Lampan är hel och har resistansen 0 Ω.', False, 'En hel glödtråd ger ett litet värde på displayen, några ohm, inte OL.'),
           ('Multimetern måste stå på spänning för att mäta lampan.', False, 'Resistansmätning är rätt sätt att kontrollera en lampa som inte sitter i en krets.'),
           ('Glödtråden är av, så det går ingen ström genom lampan.', True, 'OL betyder att resistansen är större än mätområdet. Kretsen genom lampan är bruten.'),
           ('Lampan är kortsluten.', False, 'En kortslutning ger nästan 0 Ω. OL betyder i stället att resistansen är mycket stor.')]),
      [S('OL betyder att värdet är större än mätområdet', P('Vid resistansmätning visar multimetern OL när det inte finns någon ledande väg mellan mätspetsarna.')),
       S('Tolka mätningen', P('En hel glödtråd har liten resistans. När displayen visar OL är glödtråden av, och därför lyser lampan inte.'))],
      'Glödtråden är av. Lampan är trasig.', 'Vad visar multimetern när mätspetsarna inte har kontakt med varandra?', 1,
      fig_ol(), formaga=('begrepp',)),
    U('spänningen över två av tre lika motstånd', KOPPLA,
      '<p>Tre lika motstånd är seriekopplade till ett batteri på 12 V. En voltmeter kopplas över det andra och det tredje motståndet tillsammans.</p>{FIG}'
      '<p>Vad visar voltmetern?</p>',
      Num(8.0, 'V', 1e-6),
      [givet('\\(U=12\\) V över tre lika motstånd i serie. Sökt: spänningen över två av dem.'),
       S('Spänningarna i en seriekrets: \\(U=U_1+U_2+U_3\\)', P('Motstånden är lika och har samma ström, så de får lika stor spänning.'),
         M('U_1=U_2=U_3=\\frac{12\\ \\text{V}}{3}=4{,}0\\ \\text{V}')),
       S('Voltmetern mäter över två motstånd', M('U_2+U_3=4{,}0\\ \\text{V}+4{,}0\\ \\text{V}=8{,}0\\ \\text{V}'))],
      'Voltmetern visar 8,0 V.', 'Hur delas batteriets spänning mellan tre lika motstånd i serie?', 2,
      fig_tre_r(), formaga=('procedur',)),
    U('displayen i mA omräknad till ampere', FUNK,
      '<p>En multimeter mäter strömmen genom en lysdiod. Vredet står på mA, och displayen visar 87.0.</p>{FIG}'
      '<p>Hur stor är strömmen i ampere?</p>',
      Num(0.087, 'A', 1e-6),
      [givet('Displayen visar 87,0 med vredet på mA. Sökt: strömmen i A.'),
       S('Prefixet milli: \\(1\\ \\text{mA}=10^{-3}\\ \\text{A}\\)', M('I=87{,}0\\ \\text{mA}=87{,}0\\cdot10^{-3}\\ \\text{A}=0{,}087\\ \\text{A}'),
         P('Multimetern visar punkt i stället för decimalkomma.'))],
      'Strömmen är 0,087 A.', 'Vredet står på mA. Hur många mA går det på en ampere?', 1,
      fig_display(), formaga=('procedur',)),
    U('vilken mätare som är amperemetern', KOPPLA,
      '<p>Kretsen har två mätare, M₁ och M₂. Den ena är en voltmeter och den andra en amperemeter. Båda är rätt inkopplade.</p>{FIG}'
      '<p>Vilken av mätarna är amperemetern?</p>',
      Alt([('M₂', False, 'M₂ är kopplad parallellt med lampan. Så kopplas en voltmeter.'),
           ('Båda kan vara amperemetrar.', False, 'En amperemeter parallellt med lampan skulle leda förbi nästan all ström. Den måste sitta i serie.'),
           ('Det går inte att avgöra utan mätvärden.', False, 'Inkopplingen räcker. Amperemetern sitter i serie och voltmetern parallellt.'),
           ('M₁', True, 'M₁ sitter i ledningen, i serie med lampan. Då går samma ström genom mätaren som genom lampan.')]),
      [S('En amperemeter mäter strömmen genom en del', P('Strömmen måste gå genom mätaren. Amperemetern kopplas därför i serie med delen.')),
       S('En voltmeter mäter spänningen över en del', P('Voltmetern kopplas parallellt, mellan delens två ändar. M₂ är voltmetern och M₁ amperemetern.'))],
      'M₁ är amperemetern.', 'Vilken mätare måste strömmen genom lampan passera?', 1,
      fig_vilken(), formaga=('begrepp',)),
    U('strömmen i grenen som saknar mätvärde', KOPPLA,
      '<p>En lampa och ett motstånd är parallellkopplade. Amperemetern i huvudledningen visar 0,90 A och amperemetern i lampans gren 0,35 A.</p>{FIG}'
      '<p>Vad visar amperemetern i motståndets gren?</p>',
      Num(0.55, 'A', 1e-6),
      [givet('\\(I=0{,}90\\) A i huvudledningen, \\(I_1=0{,}35\\) A genom lampan. Sökt: strömmen \\(I_2\\) genom motståndet.'),
       S(GREN + ', lös ut \\(I_2\\)', M('I_2=I-I_1=0{,}90\\ \\text{A}-0{,}35\\ \\text{A}=0{,}55\\ \\text{A}'))],
      'Amperemetern i motståndets gren visar 0,55 A.', 'Strömmen i huvudledningen delar sig mellan lampan och motståndet. Hur mycket blir kvar till motståndet?', 2,
      fig_saknad(), formaga=('procedur',)),
]
