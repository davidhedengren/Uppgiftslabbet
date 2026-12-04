"""Fy2, Relativistisk energi. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: ett laddat mobilbatteri, solens massförlust per sekund, energin i en fusionsreaktion i MeV, protonens fart
ur totala energin, rörelseenergin ur totala energin, kvoten mellan relativistisk och klassisk rörelseenergi, hur
totala energin ändras när farten fördubblas och gammafaktorn när rörelseenergin är lika stor som viloenergin.
Inga naturkonstanter står i texten. Svaren godtas med vanliga tabellvärden (c = 2,998·10⁸ eller 3,00·10⁸ m/s,
protonens viloenergi 938,3 MeV, 1 eV = 1,602·10⁻¹⁹ J).
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet, matt, pil
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgifter2.js', 6, None, 'relativistisk_energi'
VARDESIFFROR = 2
VILO = 'Viloenergi och E = mc²'
TOT = 'Total energi och rörelseenergi'
C = (2.998e8, 3.00e8)


def g(b):
    return 1 / math.sqrt(1 - b * b)


for c in C:
    assert round(3.6e4 / c ** 2 * 1e13, 1) == 4.0
    assert round(3.8e26 / c ** 2 / 1e9, 1) == 4.2
    assert round(3.13e-29 * c ** 2 / 1.602e-19 / 1e6) == 18
for e0 in (938.3, 938.27, 938):
    assert round(math.sqrt(1 - (e0 / 1876) ** 2), 2) == 0.87
    assert round(1500 - e0, -1) == 560
KVOT = (g(0.9) - 1) / (0.5 * 0.81)
assert round(KVOT, 1) == 3.2
assert round(g(0.8) / g(0.4), 1) == 1.5


# ------------------------------------------------------------------ figurer
def fig_batteri():
    inre = (f'<rect x="150" y="30" width="110" height="150" rx="16" fill="#e8edf2" stroke="{INK}" stroke-width="2.5"/>'
            + f'<rect x="185" y="20" width="40" height="12" rx="3" fill="{INK}"/>'
            + ''.join(f'<rect x="166" y="{150 - 28 * i}" width="78" height="20" rx="3" fill="{GRON}"/>' for i in range(4))
            + text(205, 205, '+ 3,6 · 10⁴ J vid laddning', 15, fill=GRON, bold=True))
    return svg(410, 220, 'Ett mobilbatteri som får energin 36 000 joule när det laddas.', inre)


def fig_sol():
    inre = f'<circle cx="150" cy="110" r="62" fill="#f8c537" stroke="#d99a00" stroke-width="3"/>'
    for i in range(12):
        a = 2 * math.pi * i / 12
        inre += linje((150 + 72 * math.cos(a), 110 + 72 * math.sin(a)), (150 + 92 * math.cos(a), 110 + 92 * math.sin(a)), '#d99a00', 3)
    inre += text(330, 104, 'P = 3,8 · 10²⁶ W', 15, fill=INK, bold=True) + text(330, 128, 'massa per sekund?', 14, fill=ROD)
    return svg(420, 220, 'Solen strålar ut effekten 3,8 gånger 10 upphöjt till 26 watt.', inre)


def fig_fusion():
    def kula(x, y, r, f, s):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}"/>' + text(x, y + 5, s, 13, bold=True)
    inre = (kula(50, 90, 18, '#dbe9f7', '²H') + text(88, 96, '+', 20) + kula(126, 90, 21, '#dbe9f7', '³H')
            + pil((160, 90), (215, 90), INK) + kula(255, 90, 24, '#f6d9a8', '⁴He') + text(293, 96, '+', 20) + kula(325, 90, 13, '#e3e9f0', 'n')
            + text(205, 160, 'massan minskar med 3,13 · 10⁻²⁹ kg', 14, fill=ROD))
    return svg(410, 185, 'Fusionsreaktionen där deuterium och tritium bildar helium-4 och en neutron.', inre)


def fig_ring():
    inre = (f'<circle cx="150" cy="105" r="78" fill="none" stroke="#9aa9b6" stroke-width="12"/>'
            + f'<circle cx="228" cy="105" r="7" fill="{ROD}"/>' + pil((228, 105), (228, 55), ROD)
            + text(310, 96, 'proton', 15, fill=ROD, bold=True) + text(310, 120, 'E = 1876 MeV', 15, fill=INK))
    return svg(420, 210, 'En proton i en acceleratorring med totala energin 1876 megaelektronvolt.', inre)


def stapel(x, delar, skala, bredd=70):
    ut, y = '', 190
    for h, farg, s in delar:
        ut += f'<rect x="{x}" y="{y - h * skala:.1f}" width="{bredd}" height="{h * skala:.1f}" fill="{farg}" stroke="{INK}"/>'
        ut += text(x + bredd + 8, y - h * skala / 2 + 5, s, 14, 'start')
        y -= h * skala
    return ut


def fig_proton_E():
    inre = (stapel(110, [(938, '#dbe9f7', 'viloenergi'), (562, '#f6d9a8', 'rörelseenergi ?')], 0.1)
            + linje((90, 190), (90, 190 - 1500 * 0.1), INK, 1.4) + linje((84, 40), (96, 40), INK, 1.4) + linje((84, 190), (96, 190), INK, 1.4)
            + text(84, 190 - 750 * 0.1, '1,5 GeV', 14, 'end', INK, True))
    return svg(410, 215, 'En stapel som visar protonens totala energi 1,5 gigaelektronvolt uppdelad i viloenergi och okänd rörelseenergi.', inre)


def fig_jamfor():
    return graf(420, 230, 0, 0.98, 0, 4, [(lambda b: g(b) - 1, ROD), (lambda b: 0.5 * b * b, BLA)],
                [(0.2, '0,2c'), (0.4, '0,4c'), (0.6, '0,6c'), (0.8, '0,8c')], [(1, '1'), (2, '2'), (3, '3')],
                xnamn='v', ynamn='Eₖ / (mc²)', marg=(48, 30, 26, 34),
                extra=text(250, 60, 'relativistisk', 14, 'start', ROD, True) + text(110, 140, 'klassisk ½mv²', 14, 'start', BLA, True)
                + linje((48 + 0.9 / 0.98 * 342, 26), (48 + 0.9 / 0.98 * 342, 196), INK, 1.2, '4 4'),
                etikett='Rörelseenergin delad med mc² som funktion av farten, relativistiskt och klassiskt. En streckad linje vid 0,90c.')


def fig_gamma():
    def extra(X, Y):
        return ''.join(f'<circle cx="{X(b):.1f}" cy="{Y(g(b)):.1f}" r="5" fill="{ROD}"/>' + text(X(b) - 6, Y(g(b)) - 10, s, 13, 'end', ROD, True)
                       for b, s in ((0.4, '0,40c'), (0.8, '0,80c')))
    return graf(420, 220, 0, 0.96, 0, 4, [(g, BLA)], [(0.2, '0,2c'), (0.4, '0,4c'), (0.6, '0,6c'), (0.8, '0,8c')],
                [(1, '1'), (2, '2'), (3, '3')], xnamn='v', ynamn='γ', extra=extra,
                etikett='Gammafaktorn som funktion av farten. Punkterna vid 0,40c och 0,80c är markerade.')


def fig_lika():
    inre = (stapel(150, [(1, '#dbe9f7', 'viloenergi E₀'), (1, '#f6d9a8', 'rörelseenergi = E₀')], 70))
    return svg(410, 215, 'En stapel där rörelseenergin är lika stor som viloenergin.', inre)


EMC = 'Massa och energi: \\(E=mc^2\\)'
ETOT = 'Total energi: \\(E=\\gamma mc^2=E_0+E_k\\)'

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('massökning i ett laddat mobilbatteri', VILO,
      '<p>När ett mobilbatteri laddas fullt lagras energin \\(3{,}6\\cdot10^4\\) J i batteriet.</p>{FIG}'
      '<p>Hur mycket ökar batteriets massa?</p>',
      Num(3.6e4 / 2.998e8 ** 2, 'kg', 0.04e-13),
      [givet('\\(\\Delta E=3{,}6\\cdot10^4\\) J. Sökt: massökningen \\(\\Delta m\\).'),
       S(EMC + ', lös ut \\(\\Delta m=\\dfrac{\\Delta E}{c^2}\\)', M('\\Delta m=\\frac{3{,}6\\cdot10^4\\ \\text{J}}{\\left(3{,}00\\cdot10^8\\ \\text{m/s}\\right)^2}=4{,}0\\cdot10^{-13}\\ \\text{kg}'),
         P('Det är alldeles för lite för att kunna vägas.'))],
      'Massan ökar med ungefär \\(4{,}0\\cdot10^{-13}\\) kg.', 'All energi har massa. Vilket samband kopplar ihop energi och massa?', 1,
      fig_batteri(), formaga=('procedur',)),
    U('solens massförlust per sekund', VILO,
      '<p>Solen strålar ut effekten \\(3{,}8\\cdot10^{26}\\) W.</p>{FIG}<p>Hur mycket massa förlorar solen varje sekund?</p>',
      Num(3.8e26 / 2.998e8 ** 2, 'kg', 0.05e9),
      [givet('\\(P=3{,}8\\cdot10^{26}\\) W, det vill säga \\(E=3{,}8\\cdot10^{26}\\) J varje sekund. Sökt: \\(m\\) per sekund.'),
       S(EMC + ', lös ut \\(m=\\dfrac{E}{c^2}\\)', M('m=\\frac{3{,}8\\cdot10^{26}\\ \\text{J}}{\\left(3{,}00\\cdot10^8\\ \\text{m/s}\\right)^2}\\approx4{,}2\\cdot10^{9}\\ \\text{kg}'),
         P('Fyra miljoner ton per sekund. Ändå är det en mycket liten del av solens massa.'))],
      'Solen förlorar ungefär \\(4{,}2\\cdot10^9\\) kg per sekund.', 'Hur mycket energi strålar solen ut under en sekund?', 1,
      fig_sol(), formaga=('procedur', 'modellering')),
    U('energin från en fusionsreaktion', VILO,
      '<p>När en deuteriumkärna och en tritiumkärna slås ihop bildas en heliumkärna och en neutron. Massan minskar då med '
      '\\(3{,}13\\cdot10^{-29}\\) kg.</p>{FIG}<p>Hur mycket energi frigörs i MeV?</p>',
      Num(3.13e-29 * 2.998e8 ** 2 / 1.602e-19 / 1e6, 'MeV', 0.2),
      [givet('\\(\\Delta m=3{,}13\\cdot10^{-29}\\) kg. Sökt: \\(E\\) i MeV.'),
       S(EMC, M('E=3{,}13\\cdot10^{-29}\\cdot\\left(2{,}998\\cdot10^8\\right)^2'), M('E\\approx2{,}81\\cdot10^{-12}\\ \\text{J}')),
       S('Omvandla till elektronvolt: \\(1\\ \\text{eV}=1{,}602\\cdot10^{-19}\\) J',
         M('E=\\frac{2{,}81\\cdot10^{-12}}{1{,}602\\cdot10^{-19}}\\ \\text{eV}\\approx1{,}8\\cdot10^7\\ \\text{eV}'), M('E\\approx18\\ \\text{MeV}'))],
      'Ungefär 18 MeV frigörs.', 'Räkna först energin i joule. Hur många joule är en elektronvolt?', 2,
      fig_fusion(), formaga=('procedur',), kg='Svara i MeV.'),
    U('protonens fart ur totala energin', TOT,
      '<p>En proton i en accelerator har totala energin 1876 MeV.</p>{FIG}<p>Vilken fart har protonen?</p>',
      Num(math.sqrt(1 - (938.3 / 1876) ** 2), None, 0.006),
      [givet('\\(E=1876\\) MeV, protonens viloenergi \\(E_0=938{,}3\\) MeV. Sökt: \\(v\\) som andel av \\(c\\).'),
       S(ETOT + ', lös ut \\(\\gamma\\)', M('\\gamma=\\frac{E}{E_0}=\\frac{1876}{938{,}3}\\approx2{,}0')),
       S('Gammafaktorn: \\(\\gamma=\\dfrac{1}{\\sqrt{1-v^2/c^2}}\\), lös ut \\(\\dfrac vc\\)', M('\\frac{v}{c}=\\sqrt{1-\\frac{1}{\\gamma^2}}=\\sqrt{1-\\frac14}\\approx0{,}87'))],
      'Protonen har farten \\(0{,}87c\\).', 'Jämför totala energin med protonens viloenergi. Vad säger kvoten?', 2,
      fig_ring(), formaga=('procedur',), kg='Ange farten som andel av c, till exempel 0,5 för 0,5c.'),
    U('rörelseenergin ur totala energin', TOT,
      '<p>En proton har totala energin 1,5 GeV.</p>{FIG}<p>Hur stor är protonens rörelseenergi i MeV?</p>',
      Num(1500 - 938.3, 'MeV', 6),
      [givet('\\(E=1{,}5\\) GeV \\(=1500\\) MeV, viloenergin \\(E_0=938{,}3\\) MeV. Sökt: \\(E_k\\).'),
       S(ETOT + ', lös ut \\(E_k=E-E_0\\)', M('E_k=1500-938{,}3\\approx560\\ \\text{MeV}'),
         P('Totala energin är viloenergin plus rörelseenergin.'))],
      'Rörelseenergin är ungefär 560 MeV.', 'Vilka två delar består totala energin av?', 1,
      fig_proton_E(), formaga=('procedur', 'begrepp'), kg='Svara i MeV.'),
    U('relativistisk mot klassisk rörelseenergi', TOT,
      '<p>En elektron har farten \\(0{,}90c\\).</p>{FIG}'
      '<p>Hur många gånger större är den relativistiska rörelseenergin än den klassiska \\(\\dfrac{mv^2}{2}\\)?</p>',
      Num(KVOT, None, 0.03),
      [givet('\\(v=0{,}90c\\). Sökt: kvoten mellan \\((\\gamma-1)mc^2\\) och \\(\\dfrac{mv^2}{2}\\). Massan tar ut sig.'),
       S('Relativistisk rörelseenergi: \\(E_k=(\\gamma-1)mc^2\\)', M('\\gamma=\\frac{1}{\\sqrt{1-0{,}90^2}}\\approx2{,}294'),
         M('E_k\\approx1{,}294\\,mc^2')),
       S('Klassisk rörelseenergi: \\(E_k=\\dfrac{mv^2}{2}\\)', M('E_k=\\frac{m\\cdot(0{,}90c)^2}{2}=0{,}405\\,mc^2')),
       S('Kvoten', M('\\frac{1{,}294}{0{,}405}\\approx3{,}2'),
         P('Vid så hög fart ger den klassiska formeln alldeles för liten energi.'))],
      'Den relativistiska rörelseenergin är ungefär 3,2 gånger större.', 'Skriv båda energierna som ett tal gånger \\(mc^2\\).', 2,
      fig_jamfor(), formaga=('procedur', 'begrepp')),
    U('fördubblad fart och totala energin', TOT,
      '<p>En partikels fart ökar från \\(0{,}40c\\) till \\(0{,}80c\\).</p>{FIG}<p>Vad händer med partikelns totala energi?</p>',
      Alt([('Den ökar ungefär 1,5 gånger.', True, '\\(\\gamma\\) går från 1,09 till 1,67, och totala energin är proportionell mot \\(\\gamma\\).'),
           ('Den fördubblas, precis som farten.', False, 'Totala energin är \\(\\gamma mc^2\\), och \\(\\gamma\\) är inte proportionell mot farten.'),
           ('Den fyrdubblas, eftersom energin beror på farten i kvadrat.', False, 'Det gäller klassisk rörelseenergi, inte totala energin med viloenergin inräknad.'),
           ('Den ändras inte, eftersom massan är densamma.', False, 'Viloenergin ändras inte, men rörelseenergin och därmed totala energin ökar.')]),
      [givet('Farterna \\(0{,}40c\\) och \\(0{,}80c\\). Sökt: kvoten mellan totala energierna.'),
       S(ETOT + ', så kvoten är kvoten mellan gammafaktorerna',
         M('\\gamma_1=\\frac{1}{\\sqrt{1-0{,}40^2}}\\approx1{,}091'), M('\\gamma_2=\\frac{1}{\\sqrt{1-0{,}80^2}}\\approx1{,}667')),
       S('Jämför', M('\\frac{\\gamma_2}{\\gamma_1}=\\frac{1{,}667}{1{,}091}\\approx1{,}5'))],
      'Totala energin ökar ungefär 1,5 gånger.', 'Totala energin är \\(\\gamma mc^2\\). Jämför \\(\\gamma\\) vid de två farterna.', 2,
      fig_gamma(), formaga=('begrepp', 'procedur')),
    U('gammafaktorn när rörelseenergin är lika stor som viloenergin', TOT,
      '<p>En partikels rörelseenergi är lika stor som dess viloenergi.</p>{FIG}<p>Bestäm partikelns gammafaktor \\(\\gamma\\).</p>',
      Num(2, None, 0.02),
      [givet('\\(E_k=E_0\\). Sökt: \\(\\gamma\\).'),
       S(ETOT, M('E=E_0+E_k=E_0+E_0=2E_0')),
       S('Gammafaktorn är kvoten mellan totala energin och viloenergin', M('\\gamma=\\frac{E}{E_0}=2'))],
      '\\(\\gamma=2\\)', 'Hur stor blir totala energin uttryckt i viloenergin?', 1,
      fig_lika(), raknare=False, formaga=('begrepp',)),
]
