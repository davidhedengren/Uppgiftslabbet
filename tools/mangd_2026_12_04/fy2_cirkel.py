"""Fy2, Cirkelrörelse. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade många karuseller, centrifuger och bilar. Här: trumman i en tvättmaskin, släggkastning, månens
acceleration mot jorden, en bil i en rondell, spetsen på en minutvisare, vart en boll tar vägen när snöret går av
(flerval), en cyklist som svänger skarpare och en salladsslunga.
Inga naturkonstanter behövs. Precisionen ligger i svarVardesiffror: 2.
"""
import math

from .figurer import BLA, GRON, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 1, None, 'cirkel'
VARDESIFFROR = 2
FART = 'Fart, varvtal och centripetalacceleration'
KRAFT = 'Centripetalkraft och konisk pendel'

V_TVATT = 2 * math.pi * 0.25 * 1200 / 60
F_SLAGGA = 7.26 * 25 ** 2 / 1.8
T_MANE = 27.3 * 24 * 3600
A_MANE = 4 * math.pi ** 2 * 3.84e8 / T_MANE ** 2
F_RONDELL = 1200 * 8 ** 2 / 15
V_VISARE = 2 * math.pi * 0.12 / 3600 * 1000
F_CYKEL = 210 * 12 / 8
A_SALLAD = 4 * math.pi ** 2 * 0.11 * 4 ** 2

VF = 'Fart i cirkelrörelse: \\(v=\\dfrac{2\\pi r}{T}=2\\pi rf\\)'
AC = 'Centripetalacceleration: \\(a_c=\\dfrac{v^2}{r}\\)'
FC = 'Centripetalkraft: \\(F_c=\\dfrac{mv^2}{r}\\)'


def cirkel(cx, cy, r, farg=BLA, w=2, streck=None):
    d = f' stroke-dasharray="{streck}"' if streck else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{farg}" stroke-width="{w}"{d}/>'


def radie(cx, cy, x, y, etikett, farg=INK, dx=0, dy=-8):
    return linje((cx, cy), (x, y), farg, 1.4, '5 4') + text((cx + x) / 2 + dx, (cy + y) / 2 + dy, etikett, 13, 'middle', farg, True)


# ------------------------------------------------------------------ figurer
def fig_tvatt():
    inre = (f'<rect x="90" y="20" width="200" height="180" rx="14" fill="#eef2f5" stroke="{INK}" stroke-width="2"/>'
            + f'<circle cx="190" cy="110" r="70" fill="#dbe4ec" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<circle cx="{190 + 52 * math.cos(math.radians(a)):.1f}" cy="{110 + 52 * math.sin(math.radians(a)):.1f}" r="4" fill="#9aa9b6"/>' for a in range(0, 360, 30))
            + radie(190, 110, 260, 110, 'r = 0,25 m', ROD, 0, -16) + f'<circle cx="190" cy="110" r="3" fill="{INK}"/>'
            + text(330, 104, '1200', 16, 'middle', BLA, True) + text(330, 124, 'varv/min', 13, 'middle', BLA, True))
    return svg(420, 220, 'Trumman i en tvättmaskin med radien 0,25 meter som snurrar 1200 varv per minut.', inre)


def fig_slagga():
    cx, cy, r = 190, 110, 80
    bx, by = cx + r * math.cos(math.radians(-30)), cy - r * math.sin(math.radians(-30))
    inre = (cirkel(cx, cy, r, '#9aa9b6', 1.6, '6 4') + f'<circle cx="{cx}" cy="{cy}" r="10" fill="{GRON}"/>'
            + linje((cx, cy), (bx, by), INK, 2) + f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="9" fill="{INK}"/>'
            + pil((bx, by), (bx + 40 * math.cos(math.radians(60)), by - 40 * math.sin(math.radians(60))), BLA, 2)
            + text(bx + 26, by - 44, 'v = 25 m/s', 13, 'start', BLA, True) + text(cx - 16, cy - 16, 'kastare', 12, 'end', GRON, True)
            + text((cx + bx) / 2 - 4, (cy + by) / 2 + 20, 'r = 1,8 m', 13, 'middle', ROD, True)
            + text(bx + 14, by + 22, 'm = 7,26 kg', 13, 'start', INK, True))
    return svg(420, 220, 'Släggkastning sedd uppifrån. Släggan rör sig i en cirkel med radien 1,8 meter och farten 25 meter per sekund.', inre)


def fig_mane():
    inre = (cirkel(180, 110, 85, '#9aa9b6', 1.4, '6 4') + f'<circle cx="180" cy="110" r="22" fill="#4d84c4"/>'
            + text(180, 115, 'jorden', 12, 'middle', '#ffffff', True) + f'<circle cx="265" cy="110" r="8" fill="#b8b8b8" stroke="{INK}"/>'
            + text(278, 104, 'månen', 13, 'start', INK, True) + radie(202, 110, 257, 110, '', ROD)
            + text(262, 136, 'r = 3,84 · 10⁸ m', 13, 'start', ROD, True) + text(360, 40, 'T = 27,3 dygn', 13, 'middle', BLA, True)
            + text(360, 200, '(inte skalenligt)', 12, 'middle', INK))
    return svg(420, 215, 'Månen går i en nästan cirkulär bana runt jorden med radien 3,84 gånger tio upphöjt till åtta meter och omloppstiden 27,3 dygn.', inre)


def fig_rondell():
    inre = (f'<circle cx="190" cy="110" r="88" fill="#d9dde1"/>' + f'<circle cx="190" cy="110" r="48" fill="#cfe3c4" stroke="{GRON}" stroke-width="2"/>'
            + cirkel(190, 110, 68, '#ffffff', 1.6, '8 6')
            + f'<rect x="{190 + 68 - 9}" y="96" width="18" height="30" rx="4" fill="{ROD}"/>'
            + pil((190 + 68 - 12, 111), (190 + 30, 111), INK, 2) + text(214, 100, 'F', 15, 'middle', INK, True)
            + text(300, 40, 'r = 15 m', 13, 'start', INK, True) + text(300, 62, 'v = 8,0 m/s', 13, 'start', INK, True)
            + text(300, 84, 'm = 1200 kg', 13, 'start', INK, True))
    return svg(420, 220, 'En bil kör i en rondell sedd uppifrån. En kraft F verkar på bilen in mot rondellens mitt.', inre)


def fig_klocka():
    cx, cy = 180, 110
    inre = (f'<circle cx="{cx}" cy="{cy}" r="90" fill="#fbfaf5" stroke="{INK}" stroke-width="3"/>'
            + ''.join(linje((cx + 80 * math.sin(math.radians(30 * k)), cy - 80 * math.cos(math.radians(30 * k))),
                            (cx + 88 * math.sin(math.radians(30 * k)), cy - 88 * math.cos(math.radians(30 * k))), INK, 2) for k in range(12))
            + linje((cx, cy), (cx + 76 * math.sin(math.radians(60)), cy - 76 * math.cos(math.radians(60))), ROD, 3)
            + linje((cx, cy), (cx + 45 * math.sin(math.radians(300)), cy - 45 * math.cos(math.radians(300))), INK, 4)
            + f'<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>' + text(300, 90, 'minutvisare', 13, 'start', ROD, True)
            + text(300, 110, '12 cm lång', 13, 'start', ROD, True))
    return svg(420, 220, 'En väggklocka. Den röda minutvisaren är 12 centimeter lång.', inre)


def fig_snore():
    cx, cy, r = 170, 140, 80
    px, py = cx, cy - r
    inre = (cirkel(cx, cy, r, '#9aa9b6', 1.6, '6 4') + f'<circle cx="{cx}" cy="{cy}" r="4" fill="{INK}"/>'
            + linje((cx, cy), (px, py), INK, 1.2, '3 3') + f'<circle cx="{px}" cy="{py}" r="8" fill="{ROD}"/>'
            + pil((px, py), (px + 120, py), BLA, 2) + text(px + 124, py + 5, 'A', 15, 'start', BLA, True)
            + pil((px, py), (px, py - 40), BLA, 2) + text(px - 8, py - 36, 'B', 15, 'end', BLA, True)
            + f'<path d="M{px} {py} A{r} {r} 0 0 1 {cx + r * math.cos(math.radians(30)):.1f} {cy - r * math.sin(math.radians(30)):.1f}" fill="none" stroke="{BLA}" stroke-width="2"/>'
            + text(cx + r * math.cos(math.radians(30)) + 8, cy - r * math.sin(math.radians(30)) + 4, 'C', 15, 'start', BLA, True)
            + pil((px, py), (px + 80, py - 18), BLA, 2) + text(px + 84, py - 20, 'D', 15, 'start', BLA, True)
            + text(px - 12, py + 22, 'P', 14, 'end', ROD, True) + text(cx - 40, cy + r + 18, 'rörelse medurs, sedd uppifrån', 12, 'start', INK))
    return svg(420, 260, 'En boll svängs runt medurs i ett snöre i en horisontell cirkel sedd uppifrån. I punkten P går snöret av. Fyra möjliga banor är ritade: A rakt åt höger längs tangenten, B rakt utåt från mitten, C längs cirkeln och D snett utåt.', inre)


def fig_cykel():
    inre = (f'<path d="M40 190 A150 150 0 0 1 190 40" fill="none" stroke="#9aa9b6" stroke-width="14" stroke-linecap="round"/>'
            + f'<path d="M110 190 A80 80 0 0 1 190 110" fill="none" stroke="#c9b28a" stroke-width="14" stroke-linecap="round"/>'
            + text(80, 70, 'r = 12 m', 13, 'middle', INK, True) + text(160, 160, 'r = 8,0 m', 13, 'middle', '#8a6a1a', True)
            + text(300, 70, 'v = 6,0 m/s', 13, 'start', INK, True) + text(300, 92, 'i båda kurvorna', 12, 'start', INK))
    return svg(420, 215, 'Två kurvor sedda uppifrån, en med radien 12 meter och en snävare med radien 8,0 meter. Cyklisten har farten 6,0 meter per sekund i båda.', inre)


def fig_sallad():
    inre = (f'<path d="M110 70 L130 190 L290 190 L310 70 Z" fill="#eef5ea" stroke="{GRON}" stroke-width="2.4"/>'
            + f'<ellipse cx="210" cy="70" rx="100" ry="16" fill="#dcebd3" stroke="{GRON}" stroke-width="2.4"/>'
            + linje((210, 70), (210, 30), INK, 3) + f'<circle cx="210" cy="28" r="6" fill="{INK}"/>'
            + linje((210, 120), (296, 120), ROD, 1.4, '5 4') + text(253, 112, 'r = 0,11 m', 13, 'middle', ROD, True)
            + text(330, 50, '4,0 varv/s', 14, 'start', BLA, True))
    return svg(420, 210, 'En salladsslunga med korgens radie 0,11 meter som snurrar 4,0 varv per sekund.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('trumman i en tvättmaskin', FART,
      '<p>Trumman i en tvättmaskin har radien 0,25 m. Vid centrifugering snurrar den 1200 varv per minut.</p>{FIG}'
      '<p>Hur stor fart har kläderna som ligger mot trummans vägg?</p>',
      Num(V_TVATT, 'm/s', 0.001),
      [givet('\\(r=0{,}25\\) m, \\(f=1200\\) varv/min \\(=\\dfrac{1200}{60}\\) varv/s \\(=20\\) Hz. Sökt: farten \\(v\\).'),
       S(VF, M('v=2\\pi\\cdot0{,}25\\ \\text{m}\\cdot20\\ \\text{s}^{-1}\\approx31\\ \\text{m/s}'),
         P('Det är ungefär 110 km/h. Vattnet slungas ut genom hålen i trumman.'))],
      'Kläderna har farten ungefär 31 m/s.', 'Hur många varv per sekund är 1200 varv per minut? Hur lång är ett varv?', 1,
      fig_tvatt(), formaga=('procedur',)),
    U('kraften på släggan', KRAFT,
      '<p>En släggkastare snurrar runt med släggan. Släggan har massan 7,26 kg och rör sig i en cirkel med radien 1,8 m. '
      'Strax före utkastet är farten 25 m/s.</p>{FIG}<p>Hur stor kraft måste kastaren dra i vajern med?</p>',
      Num(F_SLAGGA, 'N', 0.1),
      [givet('\\(m=7{,}26\\) kg, \\(r=1{,}8\\) m, \\(v=25\\) m/s. Sökt: kraften \\(F\\) in mot centrum.'),
       S(FC, M('F=\\frac{7{,}26\\ \\text{kg}\\cdot(25\\ \\text{m/s})^2}{1{,}8\\ \\text{m}}\\approx2{,}5\\cdot10^3\\ \\text{N}'),
         P('Vajern drar släggan in mot centrum. Det är den kraften som håller släggan i cirkelbanan.'))],
      'Kastaren måste dra med ungefär 2,5 kN.', 'Vilken kraft håller släggan kvar i cirkelbanan? Vilket samband ger den?', 1,
      fig_slagga(), formaga=('procedur',)),
    U('månens acceleration mot jorden', FART,
      '<p>Månen går i en nästan cirkulär bana runt jorden. Banradien är \\(3{,}84\\cdot10^8\\) m och ett varv tar 27,3 dygn.</p>{FIG}'
      '<p>Hur stor är månens centripetalacceleration?</p>',
      Num(A_MANE, 'm/s²', 1e-7),
      [givet('\\(r=3{,}84\\cdot10^8\\) m, \\(T=27{,}3\\cdot24\\cdot3600\\) s \\(\\approx2{,}36\\cdot10^6\\) s. Sökt: \\(a_c\\).'),
       S(VF, M('v=\\frac{2\\pi\\cdot3{,}84\\cdot10^8\\ \\text{m}}{2{,}359\\cdot10^6\\ \\text{s}}\\approx1{,}02\\cdot10^3\\ \\text{m/s}')),
       S(AC, M('a_c=\\frac{(1{,}02\\cdot10^3\\ \\text{m/s})^2}{3{,}84\\cdot10^8\\ \\text{m}}\\approx2{,}7\\cdot10^{-3}\\ \\text{m/s}^2'),
         P('Accelerationen är mycket liten, men den räcker för att hålla månen i banan.'))],
      'Månens centripetalacceleration är ungefär \\(2{,}7\\cdot10^{-3}\\) m/s².', 'Räkna om omloppstiden till sekunder och bestäm först månens fart.', 2,
      fig_mane(), formaga=('procedur', 'modellering')),
    U('en bil i en rondell', KRAFT,
      '<p>En bil med massan 1200 kg kör runt i en rondell med farten 8,0 m/s. Bilen följer en cirkel med radien 15 m.</p>{FIG}'
      '<p>Hur stor kraft in mot rondellens mitt verkar på bilen?</p>',
      Num(F_RONDELL, 'N', 0.1),
      [givet('\\(m=1200\\) kg, \\(v=8{,}0\\) m/s, \\(r=15\\) m. Sökt: kraften \\(F\\) in mot mitten.'),
       S(FC, M('F=\\frac{1200\\ \\text{kg}\\cdot(8{,}0\\ \\text{m/s})^2}{15\\ \\text{m}}\\approx5{,}1\\cdot10^3\\ \\text{N}'),
         P('Kraften kommer från friktionen mellan däcken och vägen.'))],
      'Kraften är ungefär 5,1 kN.', 'Vilket samband ger kraften som behövs för att bilen ska svänga?', 1,
      fig_rondell(), formaga=('procedur',)),
    U('spetsen på en minutvisare', FART,
      '<p>Minutvisaren på en väggklocka är 12 cm lång.</p>{FIG}<p>Hur stor fart har visarens spets?</p>',
      Num(V_VISARE, 'mm/s', 1e-5),
      [givet('\\(r=0{,}12\\) m. Minutvisaren går ett varv på en timme: \\(T=3600\\) s. Sökt: farten \\(v\\).'),
       S(VF, M('v=\\frac{2\\pi\\cdot0{,}12\\ \\text{m}}{3600\\ \\text{s}}\\approx2{,}1\\cdot10^{-4}\\ \\text{m/s}'), M('v\\approx0{,}21\\ \\text{mm/s}'))],
      'Spetsen har farten ungefär 0,21 mm/s.', 'Hur lång tid tar ett varv för minutvisaren?', 1,
      fig_klocka(), formaga=('procedur', 'modellering'), kg='Svara i mm/s.'),
    U('när snöret går av', KRAFT,
      '<p>En boll svängs runt i ett snöre i en horisontell cirkel. Figuren visar rörelsen uppifrån, och bollen rör sig medurs. I punkten \\(P\\) går snöret av.</p>{FIG}'
      '<p>Vilken av banorna följer bollen, sedd uppifrån?</p>',
      Alt([('Pil A, rakt fram längs tangenten', True, 'Ingen kraft verkar längre in mot centrum, så bollen fortsätter rakt fram med hastigheten den hade.'),
           ('Pil B, rakt ut från centrum', False, 'Det finns ingen kraft som drar bollen utåt. Hastigheten i P är riktad längs tangenten.'),
           ('Bågen C, längs cirkeln', False, 'För att följa cirkeln krävs en kraft in mot centrum, och den försvann med snöret.'),
           ('Pil D, snett utåt', False, 'Bollen får ingen ny riktning när snöret går av. Den fortsätter i hastighetens riktning.')]),
      [S('Utan snöret verkar ingen kraft in mot centrum: \\(F_{\\text{res}}=0\\) i horisontalplanet',
         P('Enligt tröghetslagen fortsätter bollen då rakt fram med konstant hastighet.')),
       S('Hastigheten i en cirkelrörelse är riktad längs tangenten', P('I \\(P\\) pekar hastigheten åt höger i figuren. Bollen fortsätter längs pil A.'))],
      'Bollen följer pil A, längs tangenten.', 'Vilken kraft verkar på bollen i horisontalplanet efter att snöret har gått av?', 1,
      fig_snore(), raknare=False, formaga=('begrepp',)),
    U('en cyklist som svänger skarpare', KRAFT,
      '<p>En cyklist svänger med farten 6,0 m/s i en kurva med radien 12 m. Friktionskraften in mot kurvans mitt är då 210 N.</p>{FIG}'
      '<p>Hur stor friktionskraft behövs om cyklisten tar en kurva med radien 8,0 m med samma fart?</p>',
      Num(F_CYKEL, 'N', 0.1),
      [givet('Kurva 1: \\(r_1=12\\) m, \\(F_1=210\\) N. Kurva 2: \\(r_2=8{,}0\\) m, samma fart och massa. Sökt: \\(F_2\\).'),
       S(FC, P('Med samma massa och fart är kraften omvänt proportionell mot radien.'), M('\\frac{F_2}{F_1}=\\frac{r_1}{r_2}')),
       S('Radien blir två tredjedelar, så kraften blir 1,5 gånger större', M('F_2=210\\ \\text{N}\\cdot\\frac{12\\ \\text{m}}{8{,}0\\ \\text{m}}\\approx3{,}2\\cdot10^2\\ \\text{N}'))],
      'Det behövs en friktionskraft på ungefär 320 N.', 'Vad händer med \\(\\dfrac{mv^2}{r}\\) när bara radien ändras?', 2,
      fig_cykel(), formaga=('procedur', 'begrepp')),
    U('salladsslungan', FART,
      '<p>Korgen i en salladsslunga har radien 0,11 m och snurrar 4,0 varv per sekund.</p>{FIG}'
      '<p>Hur stor är centripetalaccelerationen för ett salladsblad som ligger mot korgens kant?</p>',
      Num(A_SALLAD, 'm/s²', 0.01),
      [givet('\\(r=0{,}11\\) m, \\(f=4{,}0\\) Hz. Sökt: \\(a_c\\).'),
       S(VF, M('v=2\\pi\\cdot0{,}11\\ \\text{m}\\cdot4{,}0\\ \\text{s}^{-1}\\approx2{,}76\\ \\text{m/s}')),
       S(AC, M('a_c=\\frac{(2{,}76\\ \\text{m/s})^2}{0{,}11\\ \\text{m}}\\approx69\\ \\text{m/s}^2'),
         P('Det är ungefär sju gånger tyngdaccelerationen. Vattendropparna hålls inte kvar och slungas av bladen.'))],
      'Centripetalaccelerationen är ungefär 69 m/s².', 'Bestäm först farten för bladet vid kanten.', 2,
      fig_sallad(), formaga=('procedur',)),
]
