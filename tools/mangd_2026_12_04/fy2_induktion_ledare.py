"""Fy2, Induktion i rörliga ledare. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade många kort där bara e = Blv sätts in. Här: kraften på staven när strömmen är given, kraftens riktning
enligt Lenz lag (flerval), halverat fält och dubbel fart, en stång som faller genom ett fält, samma sak efter en
given fallhöjd, tiden en stav är i ett fältområde, strömmen när staven själv har resistans, spänningen i en
bilantenn i jordens fält, vilken av tre stavar som får störst spänning (flerval) och värmen i ett motstånd.
Inga konstanter i texten; fallet räknas med g = 9,81 eller 9,82 m/s² och ger samma två värdesiffror.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, matt, pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 3, None, 'induktion_ledare'
VARDESIFFROR = 2
LED = 'Inducerad spänning i en rörlig ledare'
TIL = 'Induktion i grafer, riktningar och tillämpningar'
GRA = '#8a96a3'
STAV = '#b07a2a'


def tva(x):
    return float(f'{x:.2g}')


for g in (9.81, 9.82):
    assert tva(0.30 * 0.50 * math.sqrt(2 * g * 1.8)) == 0.89
V_FALL = math.sqrt(2 * 9.82 * 1.8)
assert tva(0.40 * 0.50 * 0.30) == 0.060 and tva(0.25 * 0.80 * 6.0) == 1.2 and 0.60 / 2.0 == 0.30
assert tva(0.80 / (1.5 + 0.50)) == 0.40 and tva(15e-6 * 0.80 * 20) == 2.4e-4 and tva(0.90 ** 2 / 4.5 * 10) == 1.8

BLV = 'Inducerad spänning i en rörlig ledare: \\(e=Blv\\)'
BIL = 'Kraft på en strömförande ledare: \\(F=BIl\\)'


# ------------------------------------------------------------------ figurer
def kryss(xs, ys, farg=GRA, undvik=()):
    """Fältkryss i ett rutnät. Kryss som skulle hamna i någon av rutorna (x0, y0, x1, y1) i undvik ritas inte."""
    def fritt(x, y):
        return all(not (x0 - 7 <= x <= x1 + 7 and y0 - 7 <= y <= y1 + 7) for x0, y0, x1, y1 in undvik)
    return ''.join(f'<path d="M{x - 5} {y - 5} L{x + 5} {y + 5} M{x + 5} {y - 5} L{x - 5} {y + 5}" stroke="{farg}" stroke-width="1.6"/>'
                   for x in xs for y in ys if fritt(x, y))


def lapp(x, y, s, size=13, anchor='middle', fill=INK, bold=True):
    """Text med vit bakgrund, så att den syns ovanpå kryssen."""
    b = len(s) * size * 0.58 + 8
    x0 = x - b / 2 if anchor == 'middle' else (x - 4 if anchor == 'start' else x - b + 4)
    return f'<rect x="{x0:.1f}" y="{y - size - 1:.1f}" width="{b:.1f}" height="{size + 7:.1f}" rx="3" fill="#ffffff"/>' + text(x, y, s, size, anchor, fill, bold)


def skenor(x0, x1, y1, y2, stav_x, motstand=True, etikett_r=None):
    ut = linje((x0, y1), (x1, y1), INK, 3) + linje((x0, y2), (x1, y2), INK, 3)
    if motstand:
        ym = (y1 + y2) / 2
        ut += (linje((x0, y1), (x0, ym - 20), INK, 3) + linje((x0, ym + 20), (x0, y2), INK, 3)
               + f'<rect x="{x0 - 8}" y="{ym - 20}" width="16" height="40" fill="#fff" stroke="{INK}" stroke-width="2.4"/>')
        if etikett_r:
            ut += text(x0 - 14, ym + 5, etikett_r, 13, 'end', INK, True)
    ut += linje((stav_x, y1 - 12), (stav_x, y2 + 12), STAV, 6)
    return ut


def fig_kraft():
    inre = (kryss(range(120, 400, 40), (60, 95, 130), undvik=[(254, 28, 266, 162), (272, 95, 335, 122), (160, 68, 250, 90)])
            + skenor(80, 390, 40, 150, 260, etikett_r='R')
            + pil((272, 115), (330, 115), BLA, 2) + lapp(300, 108, 'v', 14, fill=BLA)
            + lapp(204, 84, 'I = 0,50 A', 13, fill=ROD) + text(260, 184, 'l = 0,30 m, B = 0,40 T in i bilden', 13, fill=INK, bold=True))
    return svg(420, 200, 'En stav som glider på två skenor kopplade till ett motstånd. Strömmen i staven är 0,50 ampere, avståndet mellan skenorna 0,30 meter och magnetfältet 0,40 tesla in i bilden.', inre)


def fig_lenz():
    inre = (kryss(range(120, 400, 40), (60, 95, 130), undvik=[(254, 28, 266, 162), (272, 75, 345, 102)])
            + skenor(80, 390, 40, 150, 260, etikett_r='R')
            + pil((272, 95), (340, 95), BLA, 2.4) + lapp(306, 87, 'v', 14, fill=BLA)
            + text(240, 184, 'B in i bilden', 13, fill=INK, bold=True))
    return svg(420, 200, 'En stav dras åt höger på två skenor som är kopplade till ett motstånd. Magnetfältet är riktat in i bilden.', inre)


def fig_fore_efter():
    def panel(dx, rubrik, b, v):
        return (text(dx + 95, 30, rubrik, 14, fill=INK, bold=True) + kryss(range(dx + 30, dx + 180, 30), (55, 85, 115, 145), GRA if b == 'B' else '#c4ccd4',
                                                                      undvik=[(dx + 64, 45, dx + 76, 155), (dx + 82, 92, dx + 172, 108)])
                + linje((dx + 70, 45), (dx + 70, 155), STAV, 6) + pil((dx + 82, 100), (dx + 82 + (40 if v == 'v' else 80), 100), BLA, 2.2)
                + text(dx + 95, 182, f'fält {b}, fart {v}', 13, fill=INK, bold=True))
    inre = panel(10, 'före', 'B', 'v') + panel(220, 'efter', 'B/2', '2v')
    return svg(420, 200, 'Två bilder av samma stav. Före rör den sig med farten v i fältet B. Efter rör den sig med dubbel fart i ett fält som är hälften så starkt.', inre)


def fig_fall(hojd=False):
    inre = (kryss(range(60, 380, 40), (45, 90, 130, 170), undvik=[(146, 40, 294, 76), (214, 82, 330, 150)])
            + linje((150, 70), (290, 70), STAV, 6)
            + pil((220, 82), (220, 150), BLA, 2.4))
    if hojd:
        inre += (lapp(232, 125, 'faller 1,8 m', 13, 'start', BLA) + lapp(220, 56, 'l = 0,50 m', 13, fill=STAV)
                 + text(210, 206, 'B = 0,30 T in i bilden', 13, fill=INK, bold=True))
        etikett = 'En horisontell stång med längden 0,50 meter släpps och faller 1,8 meter genom ett magnetfält på 0,30 tesla, riktat in i bilden.'
    else:
        inre += (lapp(232, 125, 'v = 6,0 m/s', 13, 'start', BLA) + lapp(220, 56, 'l = 0,80 m', 13, fill=STAV)
                 + text(210, 206, 'B = 0,25 T in i bilden', 13, fill=INK, bold=True))
        etikett = 'En horisontell stång med längden 0,80 meter faller med farten 6,0 meter per sekund genom ett magnetfält på 0,25 tesla, riktat in i bilden.'
    return svg(420, 220, etikett, inre)


def fig_remsa():
    inre = (f'<rect x="190" y="40" width="150" height="120" fill="#eef4fc" stroke="#9aa9b6" stroke-dasharray="6 4"/>'
            + kryss(range(205, 330, 30), (65, 100, 135)) + linje((90, 45), (90, 155), STAV, 6)
            + pil((102, 100), (160, 100), BLA, 2.2) + text(130, 90, 'v', 14, fill=BLA, bold=True)
            + matt(190, 340, 186, '0,60 m') + text(265, 30, 'magnetfält', 13, fill=INK, bold=True))
    return svg(420, 205, 'En stav rör sig åt höger mot ett 0,60 meter brett område med magnetfält. Utanför området finns inget fält.', inre)


def fig_inre():
    inre = (kryss(range(120, 400, 40), (60, 95, 130), undvik=[(254, 28, 266, 162), (272, 95, 335, 122), (205, 68, 248, 90)])
            + skenor(80, 390, 40, 150, 260, etikett_r='1,5 Ω')
            + pil((272, 115), (330, 115), BLA, 2) + lapp(300, 108, 'v', 14, fill=BLA)
            + lapp(225, 84, '0,50 Ω', 13, fill=STAV) + text(260, 184, 'e = 0,80 V i staven', 13, fill=INK, bold=True))
    return svg(420, 200, 'En stav med resistansen 0,50 ohm glider på skenor som är kopplade till ett motstånd på 1,5 ohm. Den inducerade spänningen i staven är 0,80 volt.', inre)


def fig_bil():
    inre = (kryss(range(40, 400, 40), (35, 80, 115), '#c4ccd4', undvik=[(284, 55, 296, 150), (298, 88, 352, 108), (30, 48, 232, 70), (110, 120, 320, 180)]) + linje((20, 180), (400, 180), '#5b7a3a', 3)
            + f'<path d="M120 172 L120 150 L160 150 L182 130 L250 130 L276 150 L310 152 L310 172 Z" fill="#dbe4ec" stroke="{INK}" stroke-width="2.2"/>'
            + f'<circle cx="150" cy="174" r="11" fill="{INK}"/><circle cx="282" cy="174" r="11" fill="{INK}"/>'
            + linje((290, 150), (290, 62), ROD, 3) + lapp(300, 104, '0,80 m', 13, 'start', ROD)
            + pil((330, 160), (390, 160), BLA, 2.2) + text(360, 150, 'öster', 13, fill=BLA, bold=True)
            + lapp(130, 64, 'B = 15 µT norrut (in i bilden)', 13, fill=INK))
    return svg(420, 200, 'En bil kör österut. Antennen är 0,80 meter lång och står rakt upp. Jordmagnetfältets horisontella del, 15 mikrotesla, pekar norrut, in i bilden.', inre)


def fig_tre():
    stavar = [(70, 40, 120, 'A', '0,20 m', 3.0), (200, 30, 150, 'B', '0,30 m', 1.5), (320, 60, 100, 'C', '0,10 m', 5.0)]
    undvik = []
    inre = ''
    for x, y1, y2, namn, l, v in stavar:
        ym = (y1 + y2) / 2
        undvik += [(x - 6, y1, x + 6, y2), (x + 10, ym - 8, x + 14 + 14 * v, ym + 8), (x - 50, y2 + 8, x + 70, y2 + 52)]
        inre += (linje((x, y1), (x, y2), STAV, 6) + pil((x + 12, ym), (x + 12 + 14 * v, ym), BLA, 2)
                 + text(x, y2 + 26, namn, 14, fill=INK, bold=True) + text(x + 10, y2 + 46, f'{l}, {v:.1f} m/s'.replace('.', ','), 12, fill=INK))
    inre = kryss(range(40, 420, 40), (35, 75, 115), undvik=undvik) + inre
    return svg(440, 215, 'Tre stavar i samma magnetfält. A är 0,20 meter lång och rör sig med 3,0 meter per sekund, B är 0,30 meter med 1,5 meter per sekund och C är 0,10 meter med 5,0 meter per sekund.', inre)


def fig_varme():
    inre = (kryss(range(120, 400, 40), (60, 95, 130), undvik=[(254, 28, 266, 162), (272, 95, 335, 122)])
            + skenor(80, 390, 40, 150, 260, etikett_r='4,5 Ω')
            + pil((272, 115), (330, 115), BLA, 2) + lapp(300, 108, 'v', 14, fill=BLA)
            + text(260, 184, 'e = 0,90 V under 10 s', 13, fill=INK, bold=True))
    return svg(420, 200, 'En stav dras med konstant fart på skenor som är kopplade till ett motstånd på 4,5 ohm. Den inducerade spänningen är 0,90 volt under 10 sekunder.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('kraften på staven när strömmen är given', LED,
      '<p>En metallstav glider på två skenor som är 0,30 m från varandra. Magnetfältet är 0,40 T och riktat in i bilden, vinkelrätt mot skenornas plan. '
      'Strömmen genom staven är 0,50 A.</p>{FIG}<p>Hur stor magnetisk kraft verkar på staven?</p>',
      Num(0.40 * 0.50 * 0.30, 'N', 1e-4),
      [givet('\\(B=0{,}40\\) T, \\(I=0{,}50\\) A, \\(l=0{,}30\\) m, staven vinkelrät mot fältet. Sökt: kraften \\(F\\).'),
       S(BIL, M('F=0{,}40\\ \\text{T}\\cdot0{,}50\\ \\text{A}\\cdot0{,}30\\ \\text{m}=0{,}060\\ \\text{N}'),
         P('Kraften bromsar staven. För att farten ska vara konstant måste man dra med lika stor kraft.'))],
      'Kraften är 0,060 N.', 'Det går ström i en ledare som ligger i ett magnetfält. Vilket samband ger kraften?', 1,
      fig_kraft(), formaga=('procedur',)),
    U('kraftens riktning på staven', TIL,
      '<p>En stav dras åt höger på två skenor. Skenorna är kopplade till ett motstånd, så det går en inducerad ström i staven.</p>{FIG}'
      '<p>Åt vilket håll verkar den magnetiska kraften på staven?</p>',
      Alt([('Åt vänster, mot rörelsen', True, 'Enligt Lenz lag motverkar den inducerade strömmen rörelsen som orsakar den. Kraften bromsar staven.'),
           ('Åt höger, i rörelsens riktning', False, 'Då skulle staven få fart av sig själv och ge ström utan att någon drar. Energin skulle inte bevaras.'),
           ('Längs staven', False, 'Kraften på en strömförande ledare är vinkelrät mot strömmen, alltså vinkelrät mot staven.'),
           ('Det verkar ingen magnetisk kraft på staven.', False, 'Det går ström i staven, och en strömförande ledare i ett magnetfält påverkas av en kraft.')]),
      [S('Lenz lag: den inducerade strömmen motverkar sin orsak', P('Orsaken är att staven rör sig åt höger. Kraften på den inducerade strömmen verkar därför åt vänster.'),
         P('Det är därför man måste dra i staven för att den ska behålla farten. Arbetet man gör blir elektrisk energi i motståndet.'))],
      'Kraften verkar åt vänster, mot rörelsen.', 'Vad säger Lenz lag om den inducerade strömmen? Vad skulle hända med energin om kraften verkade åt höger?', 1,
      fig_lenz(), raknare=False, formaga=('begrepp',)),
    U('halverat fält och dubbel fart', TIL,
      '<p>En stav rör sig vinkelrätt mot ett magnetfält, och mellan dess ändar mäts spänningen 0,40 V. Sedan halveras magnetfältet, '
      'samtidigt som stavens fart fördubblas.</p>{FIG}<p>Hur stor blir spänningen?</p>',
      Num(0.40, 'V', 1e-6),
      [givet('Före: \\(e=0{,}40\\) V. Efter: fältet \\(B/2\\), farten \\(2v\\), samma längd \\(l\\). Sökt: den nya spänningen.'),
       S(BLV + ' före och efter', M('e_{\\text{efter}}=\\frac{B}{2}\\cdot l\\cdot2v=Blv')),
       S('Faktorerna tar ut varandra', P('Halveringen och fördubblingen tar ut varandra, så spänningen blir densamma som före.'),
         M('e_{\\text{efter}}=0{,}40\\ \\text{V}'))],
      'Spänningen blir oförändrad, 0,40 V.', 'Spänningen är proportionell mot både B och v. Vad blir produkten när den ena halveras och den andra fördubblas?', 2,
      fig_fore_efter(), raknare=False, formaga=('procedur', 'begrepp')),
    U('en stång som faller genom ett fält', LED,
      '<p>En horisontell metallstång med längden 0,80 m faller genom ett horisontellt magnetfält på 0,25 T. Fältet är vinkelrätt mot stången.</p>{FIG}'
      '<p>Hur stor spänning induceras mellan stångens ändar när farten är 6,0 m/s?</p>',
      Num(0.25 * 0.80 * 6.0, 'V', 1e-4),
      [givet('\\(B=0{,}25\\) T, \\(l=0{,}80\\) m, \\(v=6{,}0\\) m/s. Stången, rörelsen och fältet är vinkelräta mot varandra. Sökt: \\(e\\).'),
       S(BLV, M('e=0{,}25\\ \\text{T}\\cdot0{,}80\\ \\text{m}\\cdot6{,}0\\ \\text{m/s}=1{,}2\\ \\text{V}'),
         P('Det spelar ingen roll att rörelsen är nedåt. Det viktiga är att stången skär fältlinjerna.'))],
      'Spänningen är 1,2 V.', 'Stången rör sig nedåt och fältet är horisontellt. Är rörelsen vinkelrät mot fältet?', 1,
      fig_fall(), formaga=('procedur',)),
    U('spänningen efter en given fallhöjd', LED,
      '<p>En horisontell metallstång med längden 0,50 m släpps. Den faller genom ett horisontellt magnetfält på 0,30 T, '
      'som är vinkelrätt mot stången. Bortse från luftmotståndet.</p>{FIG}<p>Hur stor spänning induceras mellan stångens ändar när den har fallit 1,8 m?</p>',
      Num(0.30 * 0.50 * V_FALL, 'V', 1e-4),
      [givet('\\(l=0{,}50\\) m, \\(B=0{,}30\\) T, fallhöjd \\(h=1{,}8\\) m, startfart 0, \\(g=9{,}82\\) m/s². Sökt: \\(e\\).'),
       S('Farten efter fallet: \\(\\dfrac{mv^2}{2}=mgh\\)', M('v=\\sqrt{2gh}=\\sqrt{2\\cdot9{,}82\\cdot1{,}8}\\ \\text{m/s}'), M('v\\approx5{,}95\\ \\text{m/s}')),
       S(BLV, M('e=0{,}30\\ \\text{T}\\cdot0{,}50\\ \\text{m}\\cdot5{,}95\\ \\text{m/s}\\approx0{,}89\\ \\text{V}'))],
      'Spänningen är ungefär 0,89 V.', 'Bestäm först stångens fart efter 1,8 m fritt fall.', 2,
      fig_fall(True), formaga=('procedur',)),
    U('tiden en stav är i fältet', TIL,
      '<p>En stav rör sig med den konstanta farten 2,0 m/s rakt mot ett område med magnetfält. Området är 0,60 m brett, och '
      'utanför det finns inget fält. Staven är vinkelrät mot både fältet och rörelsen.</p>{FIG}'
      '<p>Under hur lång tid induceras det en spänning i staven?</p>',
      Num(0.30, 's', 1e-6),
      [givet('\\(v=2{,}0\\) m/s, fältområdets bredd \\(s=0{,}60\\) m. Sökt: tiden \\(t\\) i fältet.'),
       S('Spänning induceras bara när staven skär fältlinjer: \\(e=Blv\\) inne i fältet', P('Utanför området är \\(B=0\\), och då är spänningen noll.')),
       S('Tid vid konstant fart: \\(t=\\dfrac sv\\)', M('t=\\frac{0{,}60\\ \\text{m}}{2{,}0\\ \\text{m/s}}=0{,}30\\ \\text{s}'))],
      'Spänning induceras under 0,30 s.', 'När finns det ett magnetfält vid staven? Hur lång tid tar det att passera området?', 1,
      fig_remsa(), formaga=('procedur', 'begrepp')),
    U('strömmen när staven har resistans', LED,
      '<p>I en stav som glider på skenor induceras spänningen 0,80 V. Staven har resistansen 0,50 Ω, och skenorna är kopplade till ett motstånd '
      'på 1,5 Ω. Skenornas resistans är försumbar.</p>{FIG}<p>Hur stor ström går det i kretsen?</p>',
      Num(0.80 / 2.0, 'A', 1e-6),
      [givet('\\(e=0{,}80\\) V, stavens resistans \\(r=0{,}50\\ \\Omega\\), motståndet \\(R=1{,}5\\ \\Omega\\). Sökt: strömmen \\(I\\).'),
       S('Staven och motståndet är seriekopplade: \\(R_{\\text{tot}}=R+r\\)', M('R_{\\text{tot}}=1{,}5\\ \\Omega+0{,}50\\ \\Omega=2{,}0\\ \\Omega')),
       S('Ohms lag för hela kretsen: \\(I=\\dfrac{e}{R_{\\text{tot}}}\\)', M('I=\\frac{0{,}80\\ \\text{V}}{2{,}0\\ \\Omega}=0{,}40\\ \\text{A}'))],
      'Strömmen är 0,40 A.', 'Staven fungerar som en spänningskälla med egen resistans. Hur stor är kretsens totala resistans?', 2,
      fig_inre(), formaga=('procedur',)),
    U('spänningen i en bilantenn', TIL,
      '<p>En bil kör österut med farten 20 m/s. Bilen har en antenn som är 0,80 m lång och står rakt upp. Jordmagnetfältets horisontella del är 15 µT och pekar norrut.</p>{FIG}'
      '<p>Hur stor spänning induceras mellan antennens ändar?</p>',
      Num(15e-6 * 0.80 * 20, 'V', 1e-8),
      [givet('\\(B=15\\cdot10^{-6}\\) T norrut, \\(l=0{,}80\\) m rakt upp, \\(v=20\\) m/s österut. Sökt: \\(e\\).'),
       S('Antennen, rörelsen och fältet är vinkelräta mot varandra', P('Antennen står rakt upp, rörelsen går österut och fältet pekar norrut. Alla tre riktningarna är vinkelräta.')),
       S(BLV, M('e=15\\cdot10^{-6}\\ \\text{T}\\cdot0{,}80\\ \\text{m}\\cdot20\\ \\text{m/s}'), M('e=2{,}4\\cdot10^{-4}\\ \\text{V}=0{,}24\\ \\text{mV}'))],
      'Spänningen är \\(2{,}4\\cdot10^{-4}\\) V (0,24 mV).', 'Är antennen, rörelsen och fältet vinkelräta mot varandra? Omvandla µT till T.', 2,
      fig_bil(), formaga=('procedur',)),
    U('vilken stav som får störst spänning', TIL,
      '<p>Tre stavar rör sig i samma homogena magnetfält, vinkelrätt mot fältet. Varje stav är vinkelrät mot sin rörelse. '
      'Längder och farter står i figuren.</p>{FIG}<p>Vilken stav får störst spänning mellan sina ändar?</p>',
      Alt([('Staven A', True, 'Produkten av längd och fart är 0,60 m²/s för A, större än för B (0,45) och C (0,50).'),
           ('Staven B', False, 'B är längst, men den rör sig långsamt. Produkten av längd och fart är 0,45 m²/s, mindre än för A.'),
           ('Staven C', False, 'C är snabbast, men den är kort. Produkten av längd och fart är 0,50 m²/s, mindre än för A.'),
           ('Alla får lika stor spänning, eftersom fältet är detsamma.', False, 'Spänningen beror också på stavens längd och fart, och de är olika.')]),
      [S(BLV, P('Fältet är detsamma för alla tre, så spänningen är proportionell mot produkten \\(lv\\).')),
       S('Jämför produkten av längd och fart', M('\\text{A: }0{,}20\\cdot3{,}0=0{,}60'), M('\\text{B: }0{,}30\\cdot1{,}5=0{,}45'), M('\\text{C: }0{,}10\\cdot5{,}0=0{,}50'),
         P('Staven A har störst produkt och får därför störst spänning.'))],
      'Staven A får störst spänning.', 'Vilka storheter avgör spänningen när fältet är detsamma för alla stavar?', 1,
      fig_tre(), formaga=('procedur', 'begrepp')),
    U('värmen i motståndet', TIL,
      '<p>En stav dras med konstant fart på skenor, och den inducerade spänningen är 0,90 V. Skenorna är kopplade till ett motstånd på 4,5 Ω. '
      'Staven och skenorna har försumbar resistans.</p>{FIG}<p>Hur mycket energi omvandlas till värme i motståndet på 10 s?</p>',
      Num(0.90 ** 2 / 4.5 * 10, 'J', 1e-6),
      [givet('\\(e=0{,}90\\) V, \\(R=4{,}5\\ \\Omega\\), \\(t=10\\) s. Sökt: värmeenergin \\(W\\).'),
       S('Effekt i motståndet: \\(P=\\dfrac{U^2}{R}\\)', M('P=\\frac{(0{,}90\\ \\text{V})^2}{4{,}5\\ \\Omega}=0{,}18\\ \\text{W}')),
       S('Energi vid konstant effekt: \\(W=Pt\\)', M('W=0{,}18\\ \\text{W}\\cdot10\\ \\text{s}=1{,}8\\ \\text{J}'),
         P('Energin kommer från arbetet som görs när man drar staven mot den bromsande kraften.'))],
      'I motståndet omvandlas 1,8 J till värme.', 'Bestäm först effekten i motståndet. Hur hänger effekt, tid och energi ihop?', 2,
      fig_varme(), formaga=('procedur',)),
]
