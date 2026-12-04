"""Fy2, Växelström. Tio uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: frekvensen ur en oscilloskopbild, effektivvärdet ur en annan bild, strömmens toppvärde i en hårtork,
uttrycket för spänningen i det amerikanska elnätet (flerval), momentanvärdet vid en given tid, antalet varv i en
mobilladdares transformator, strömmen i ett svetsaggregat, vad som händer när en dynamo snurrar dubbelt så fort
(flerval), hur många gånger per sekund strömmen byter riktning och den största momentana effekten i en lampa.
Inga konstanter behövs. Antal rättas exakt (Antal), övriga svar med svarVardesiffror: 2.
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet, pil
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 3, None, 'vaxelstrom'
VARDESIFFROR = 2
SIN = 'Sinusformad växelspänning och effektivvärde'
GEN = 'Generatorn'
TRAFO = 'Transformatorn och kraftöverföring'

R2 = math.sqrt(2)
EFF_B = 15 / R2
TOPP_C = 1600 / 230 * R2
MOMENT = 325 * math.sin(100 * math.pi * 2.5e-3)
SVETS = 230 * 4.0 / 20
assert round(EFF_B) == 11 and round(TOPP_C, 1) == 9.8 and round(MOMENT, -1) == 230 and SVETS == 46

EFF = 'Effektivvärde: \\(U=\\dfrac{\\hat u}{\\sqrt2}\\)'
FREK = 'Frekvens och periodtid: \\(f=\\dfrac1T\\)'
TRAFOF = 'Ideal transformator: \\(\\dfrac{U_2}{U_1}=\\dfrac{N_2}{N_1}\\)'


# ------------------------------------------------------------------ figurer
def oscilloskop(topp, period, tmax, yt, xt, etikett, farg=BLA):
    def extra(X, Y):
        return ''.join(text(X(v), Y(-topp * 1.25) + 18, s, 13, fill='#4a5b6a') for v, s in xt)
    return graf(420, 230, 0, tmax, -topp * 1.25, topp * 1.25, [(lambda t: topp * math.sin(2 * math.pi * t / period), farg)],
                [(v, '') for v, _ in xt], [(v, s) for v, s in yt], xnamn='t (ms)', ynamn='u (V)', marg=(48, 28, 24, 34),
                etikett=etikett, extra=extra)


def fig_tongenerator():
    return oscilloskop(6, 4, 10, [(6, '6'), (3, '3'), (-3, '−3'), (-6, '−6')], [(v, f'{v}') for v in range(0, 11)],
                       'Spänningen från en tongenerator. Toppvärdet är 6 volt och kurvan upprepar sig var fjärde millisekund.')


def fig_effektiv():
    return oscilloskop(15, 20, 40, [(15, '15'), (10, '10'), (5, '5'), (-5, '−5'), (-10, '−10'), (-15, '−15')],
                       [(v, f'{v}') for v in range(0, 41, 5)],
                       'En sinusformad växelspänning med toppvärdet 15 volt och periodtiden 20 millisekunder.', GRON)


def fig_hartork():
    inre = (f'<rect x="80" y="60" width="150" height="70" rx="34" fill="#dbe4ec" stroke="{INK}" stroke-width="2.2"/>'
            + f'<rect x="230" y="78" width="40" height="34" rx="6" fill="#c9d3dc" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="120" y="128" width="40" height="70" rx="10" fill="#dbe4ec" stroke="{INK}" stroke-width="2.2"/>'
            + ''.join(pil((280, 80 + 15 * i), (340, 80 + 15 * i), ROD, 1.6) for i in range(3))
            + text(155, 100, '230 V', 15, fill=INK, bold=True) + text(260, 172, '1600 W', 16, fill=BLA, bold=True))
    return svg(380, 215, 'En hårtork märkt 230 volt och 1600 watt.', inre)


def fig_moment():
    def extra(X, Y):
        return (linje((X(2.5), Y(0)), (X(2.5), Y(325 * math.sin(math.pi / 4))), ROD, 1.6, '5 4')
                + f'<circle cx="{X(2.5):.1f}" cy="{Y(325 * math.sin(math.pi / 4)):.1f}" r="5" fill="{ROD}"/>'
                + text(X(2.5) + 8, Y(0) + 18, '2,5 ms', 13, 'start', ROD, True) + text(X(2.5) + 10, Y(325 * math.sin(math.pi / 4)) + 18, 'u = ?', 14, 'start', ROD, True)
                + ''.join(text(X(v), Y(-406) + 18, s, 13, fill='#4a5b6a') for v, s in ((10, '10'), (20, '20'))))
    return graf(420, 230, 0, 25, -406, 406, [(lambda t: 325 * math.sin(100 * math.pi * t / 1000), BLA)],
                [(10, ''), (20, '')], [(325, '325'), (-325, '−325')], xnamn='t (ms)', ynamn='u (V)', marg=(52, 28, 24, 34),
                etikett='Kurvan u = 325 sin(100πt) med en markerad punkt vid 2,5 millisekunder.', extra=extra)


def trafo(n1, n2, u1, u2, tit):
    inre = (f'<rect x="150" y="40" width="120" height="130" fill="none" stroke="#7d8b97" stroke-width="16"/>'
            + ''.join(f'<path d="M150 {58 + 12 * i} q -16 6 0 12" fill="none" stroke="{BLA}" stroke-width="2.5"/>' for i in range(8))
            + ''.join(f'<path d="M270 {84 + 12 * i} q 16 6 0 12" fill="none" stroke="{ROD}" stroke-width="2.5"/>' for i in range(3))
            + linje((60, 58), (150, 58), BLA, 2) + linje((60, 154), (150, 154), BLA, 2)
            + linje((270, 84), (360, 84), ROD, 2) + linje((270, 120), (360, 120), ROD, 2)
            + text(70, 112, u1, 15, 'start', BLA, True) + text(350, 108, u2, 15, 'end', ROD, True)
            + text(112, 196, n1, 14, fill=BLA) + text(310, 196, n2, 14, fill=ROD) + text(210, 26, tit, 14, fill=INK))
    return svg(420, 210, 'En transformator med primärlindning till vänster och sekundärlindning till höger.', inre)


def fig_dynamo():
    inre = (f'<circle cx="120" cy="110" r="80" fill="none" stroke="{INK}" stroke-width="5"/>'
            + ''.join(linje((120, 110), (120 + 78 * math.cos(a), 110 + 78 * math.sin(a)), '#9aa9b6', 1.4) for a in [i * math.pi / 8 for i in range(16)])
            + f'<rect x="196" y="58" width="22" height="46" rx="6" fill="#dbe4ec" stroke="{INK}" stroke-width="2"/>'
            + f'<circle cx="207" cy="54" r="7" fill="#7d8b97"/>'
            + text(230, 86, 'dynamo', 14, 'start', INK, True)
            + f'<path d="M 60 30 A 95 95 0 0 1 180 30" fill="none" stroke="{ROD}" stroke-width="2.4"/>'
            + pil((170, 25), (182, 31), ROD) + text(300, 150, 'varvtalet fördubblas', 14, fill=ROD, bold=True))
    return svg(420, 210, 'Ett cykelhjul med en dynamo som ligger an mot däcket.', inre)


def fig_nat():
    return graf(420, 220, 0, 40, -400, 400, [(lambda t: 325 * math.sin(2 * math.pi * t / 20), BLA)],
                [(20, ''), (40, '')], [(325, '+'), (-325, '−')], xnamn='t (ms)', ynamn='u', marg=(40, 28, 24, 30),
                etikett='Spänningen i elnätet under 40 millisekunder, två hela perioder.',
                extra=lambda X, Y: text(X(20), Y(-400) + 16, '20', 13, fill='#4a5b6a') + text(X(40), Y(-400) + 16, '40', 13, fill='#4a5b6a'))


def fig_lampa():
    inre = (f'<circle cx="150" cy="80" r="42" fill="#fff4c2" stroke="{INK}" stroke-width="2.2"/>'
            + f'<rect x="132" y="120" width="36" height="34" fill="#c9d3dc" stroke="{INK}" stroke-width="2"/>'
            + f'<path d="M136 92 l7 -16 l7 16 l7 -16 l7 16" fill="none" stroke="#d99a00" stroke-width="2"/>'
            + text(270, 76, '230 V', 16, fill=INK, bold=True) + text(270, 104, '60 W', 16, fill=BLA, bold=True))
    return svg(380, 180, 'En glödlampa märkt 230 volt och 60 watt.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('frekvensen ur en oscilloskopbild', SIN,
      '<p>Figuren visar spänningen från en tongenerator.</p>{FIG}<p>Bestäm frekvensen.</p>',
      Num(250, 'Hz', 0),
      [givet('En hel period i figuren tar 4,0 ms, till exempel från 0 till 4 ms. Sökt: frekvensen \\(f\\).'),
       S(FREK, M('f=\\frac{1}{4{,}0\\cdot10^{-3}\\ \\text{s}}=250\\ \\text{Hz}'))],
      'Frekvensen är 250 Hz.', 'Hur lång tid tar det innan kurvan börjar om på samma sätt?', 1,
      fig_tongenerator(), formaga=('procedur',)),
    U('effektivvärdet ur en graf', SIN,
      '<p>Figuren visar en sinusformad växelspänning.</p>{FIG}<p>Bestäm spänningens effektivvärde.</p>',
      Num(EFF_B, 'V', 0.01),
      [givet('Toppvärdet läses av: \\(\\hat u=15\\) V. Sökt: effektivvärdet \\(U\\).'),
       S(EFF, M('U=\\frac{15\\ \\text{V}}{\\sqrt2}\\approx11\\ \\text{V}'),
         P('Periodtiden behövs inte för effektivvärdet.'))],
      'Effektivvärdet är ungefär 11 V.', 'Läs av kurvans högsta värde. Hur hänger det ihop med effektivvärdet?', 1,
      fig_effektiv(), formaga=('procedur',)),
    U('strömmens toppvärde i en hårtork', SIN,
      '<p>En hårtork är märkt 230 V och 1600 W.</p>{FIG}<p>Bestäm strömmens toppvärde.</p>',
      Num(TOPP_C, 'A', 0.01),
      [givet('\\(U=230\\) V och \\(P=1600\\) W är effektivvärde och medeleffekt. Sökt: strömmens toppvärde \\(\\hat\\imath\\).'),
       S('Effekt: \\(P=UI\\), lös ut \\(I=\\dfrac PU\\)', M('I=\\frac{1600\\ \\text{W}}{230\\ \\text{V}}\\approx6{,}96\\ \\text{A}'),
         P('Det är strömmens effektivvärde.')),
       S('Toppvärde: \\(\\hat\\imath=\\sqrt2\\cdot I\\)', M('\\hat\\imath=\\sqrt2\\cdot6{,}96\\ \\text{A}\\approx9{,}8\\ \\text{A}'))],
      'Strömmens toppvärde är ungefär 9,8 A.', 'Märkningen anger effektivvärden. Räkna först ut den vanliga strömmen.', 2,
      fig_hartork(), formaga=('procedur',)),
    U('spänningen i det amerikanska elnätet', SIN,
      '<p>I USA har elnätet effektivvärdet 120 V och frekvensen 60 Hz.</p><p>Vilket uttryck beskriver spänningen?</p>',
      Alt([('\\(u=170\\sin(120\\pi t)\\) V', True, 'Toppvärdet är \\(\\sqrt2\\cdot120\\approx170\\) V och \\(2\\pi f=120\\pi\\) rad/s.'),
           ('\\(u=120\\sin(120\\pi t)\\) V', False, '120 V är effektivvärdet. Uttrycket ska innehålla toppvärdet.'),
           ('\\(u=170\\sin(60\\pi t)\\) V', False, 'Talet framför \\(t\\) är \\(2\\pi f\\), inte \\(\\pi f\\).'),
           ('\\(u=170\\sin(60t)\\) V', False, 'Talet framför \\(t\\) är vinkelhastigheten \\(2\\pi f\\), inte frekvensen.')]),
      [givet('\\(U=120\\) V, \\(f=60\\) Hz. Sökt: \\(u(t)=\\hat u\\sin(\\omega t)\\).'),
       S('Toppvärde: \\(\\hat u=\\sqrt2\\cdot U\\)', M('\\hat u=\\sqrt2\\cdot120\\ \\text{V}\\approx170\\ \\text{V}')),
       S('Vinkelhastighet: \\(\\omega=2\\pi f\\)', M('\\omega=2\\pi\\cdot60=120\\pi\\ \\text{rad/s}'), M('u=170\\sin(120\\pi t)\\ \\text{V}'))],
      'Spänningen är \\(u=170\\sin(120\\pi t)\\) V.', 'Vilka två tal i uttrycket ska räknas fram ur effektivvärdet och frekvensen?', 2,
      formaga=('procedur', 'begrepp')),
    U('momentanvärdet vid en viss tid', SIN,
      '<p>Spänningen i ett eluttag kan beskrivas med \\(u=325\\sin(100\\pi t)\\) V.</p>{FIG}'
      '<p>Bestäm spänningen vid tiden \\(t=2{,}5\\) ms.</p>',
      Num(MOMENT, 'V', 0.1),
      [givet('\\(u=325\\sin(100\\pi t)\\) V och \\(t=2{,}5\\cdot10^{-3}\\) s. Sökt: \\(u\\) vid den tiden.'),
       S('Sätt in tiden i \\(u=\\hat u\\sin(\\omega t)\\)', M('100\\pi\\cdot2{,}5\\cdot10^{-3}=0{,}25\\pi\\ \\text{rad}'),
         M('u=325\\sin(0{,}25\\pi)\\ \\text{V}\\approx230\\ \\text{V}'),
         P('Vinkeln är i radianer. \\(0{,}25\\pi\\) rad är en åttondels period.'))],
      'Spänningen är ungefär 230 V.', 'Sätt in tiden i sekunder. Vinkeln \\(100\\pi t\\) är i radianer.', 2,
      fig_moment(), formaga=('procedur',)),
    U('varven i en mobilladdares transformator', TRAFO,
      '<p>En transformator i en mobilladdare sänker spänningen från 230 V till 5,0 V. Primärlindningen har 2300 varv.</p>{FIG}'
      '<p>Hur många varv har sekundärlindningen?</p>',
      Antal(50, 'varv'),
      [givet('\\(U_1=230\\) V, \\(U_2=5{,}0\\) V, \\(N_1=2300\\). Sökt: \\(N_2\\).'),
       S(TRAFOF + ', lös ut \\(N_2=N_1\\cdot\\dfrac{U_2}{U_1}\\)', M('N_2=2300\\cdot\\frac{5{,}0}{230}=50'))],
      'Sekundärlindningen har 50 varv.', 'Spänningen sänks lika många gånger som antalet varv minskar.', 1,
      trafo('2300 varv', 'N₂ = ?', '230 V', '5,0 V', 'mobilladdare'), raknare=True, formaga=('procedur',)),
    U('strömmen i ett svetsaggregat', TRAFO,
      '<p>Ett svetsaggregat innehåller en transformator som sänker 230 V till 20 V. Från elnätet går strömmen 4,0 A. '
      'Räkna med att transformatorn är förlustfri.</p>{FIG}<p>Hur stor ström går genom svetsen?</p>',
      Num(SVETS, 'A', 0),
      [givet('\\(U_1=230\\) V, \\(I_1=4{,}0\\) A, \\(U_2=20\\) V. Sökt: \\(I_2\\).'),
       S('Förlustfri transformator: \\(U_1I_1=U_2I_2\\)', P('Effekten in är lika stor som effekten ut.'),
         M('I_2=\\frac{U_1I_1}{U_2}=\\frac{230\\cdot4{,}0}{20}\\ \\text{A}=46\\ \\text{A}'))],
      'Strömmen genom svetsen är 46 A.', 'Ingen effekt försvinner i transformatorn. Vad betyder det för spänning gånger ström?', 2,
      trafo('I₁ = 4,0 A', 'I₂ = ?', '230 V', '20 V', 'svetsaggregat'), formaga=('procedur',)),
    U('dynamon när hjulet snurrar dubbelt så fort', GEN,
      '<p>En cykeldynamo ger en växelspänning. Cyklisten ökar farten så att dynamon snurrar dubbelt så fort.</p>{FIG}'
      '<p>Vad händer med spänningens toppvärde och frekvens?</p>',
      Alt([('Båda fördubblas.', True, 'Flödet ändras dubbelt så snabbt, så toppvärdet fördubblas. Varje varv blir en period, så frekvensen fördubblas också.'),
           ('Toppvärdet fördubblas men frekvensen är densamma.', False, 'Frekvensen är antalet varv per sekund, och det fördubblas.'),
           ('Frekvensen fördubblas men toppvärdet är detsamma.', False, 'Den inducerade spänningen beror på hur snabbt flödet ändras, och det går dubbelt så fort.'),
           ('Toppvärdet fyrdubblas och frekvensen fördubblas.', False, 'Toppvärdet \\(\\hat u=NBA\\omega\\) är proportionellt mot \\(\\omega\\), inte mot \\(\\omega^2\\).')]),
      [S('Generatorns toppvärde: \\(\\hat u=NBA\\omega\\)', P('\\(N\\), \\(B\\) och \\(A\\) är desamma. När \\(\\omega\\) fördubblas fördubblas \\(\\hat u\\).')),
       S('Frekvens: \\(f=\\dfrac{\\omega}{2\\pi}\\)', P('Ett varv ger en period. Dubbelt så många varv per sekund ger dubbelt så hög frekvens.'))],
      'Både toppvärdet och frekvensen fördubblas.', 'Tänk på Faradays induktionslag. Vad händer med hur snabbt flödet ändras?', 1,
      fig_dynamo(), raknare=False, formaga=('begrepp',)),
    U('hur ofta strömmen byter riktning i elnätet', SIN,
      '<p>Elnätet i Sverige har frekvensen 50 Hz.</p>{FIG}<p>Hur många gånger per sekund byter strömmen i en lampa riktning?</p>',
      Antal(100, 'gånger'),
      [givet('\\(f=50\\) Hz. Sökt: antalet riktningsbyten per sekund.'),
       S(FREK, M('T=\\frac{1}{50}\\ \\text{s}=20\\ \\text{ms}')),
       S('Två riktningsbyten per period', P('Under en period går strömmen först åt ena hållet och sedan åt det andra. Den byter riktning två gånger.'),
         M('2\\cdot50=100'))],
      'Strömmen byter riktning 100 gånger per sekund.', 'Hur många gånger byter kurvan tecken under en hel period?', 1,
      fig_nat(), raknare=False, formaga=('begrepp',)),
    U('lampans största momentana effekt', SIN,
      '<p>En glödlampa är märkt 230 V och 60 W. Effekten i lampan varierar hela tiden.</p>{FIG}'
      '<p>Hur stor är den största effekten i lampan under en period?</p>',
      Num(120, 'W', 0),
      [givet('\\(U=230\\) V och \\(P=60\\) W är effektivvärde och medeleffekt. Sökt: största momentana effekten \\(\\hat p\\).'),
       S('Momentan effekt: \\(p=ui\\), störst när \\(u=\\hat u\\) och \\(i=\\hat\\imath\\)',
         M('\\hat p=\\hat u\\,\\hat\\imath=\\sqrt2\\,U\\cdot\\sqrt2\\,I=2UI')),
       S('Medeleffekt: \\(P=UI\\)', M('\\hat p=2P=2\\cdot60\\ \\text{W}=120\\ \\text{W}'),
         P('Medeleffekten är hälften av den största effekten.'))],
      'Den största effekten är 120 W.', 'Både spänning och ström har sina toppvärden samtidigt. Hur stort är toppvärdet jämfört med effektivvärdet?', 2,
      fig_lampa(), formaga=('procedur', 'begrepp')),
]
