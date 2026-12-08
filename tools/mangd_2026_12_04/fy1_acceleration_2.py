"""Fy1, Acceleration (acceleration), andra omgången. Nio uppgifter, sju på träningsnivå 1 och två på nivå 2 (2026-12-08).

Området hade 17 kort på nivå 1. Nya sammanhang och representationer, skilda från första omgången (3.889–3.898):
medelaccelerationen ur en v–t-graf, en bob som skjuts iväg, en motorbåt som ökar farten, hur lång tid ett
tunnelbanetåg behöver, vad accelerationen noll betyder (flerval), vilken graf som visar störst acceleration (flerval),
en elbil från 0 till 100 km/h, hur länge en sten faller innan den når en viss fart och en boll som rullar uppför en
backe och stannar (negativ acceleration).

Facit följer agent/FY1_KONSTACC_FACIT_2026-11-04.md: givet och sökt med vald positiv riktning, formeln i en rubrik och
en svarsrad. Tyngdaccelerationen står inte i texten.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_acceleration import ACC, HAST, HT, MED, GRA, GRON, G, pil
from .fy1_fjadrar import morkt
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'acceleration'
VARDESIFFROR = 2
NB = '\u00a0'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


# ------------------------------------------------------------------ figurer
def fig_vt():
    def extra(X, Y):
        return (text(X(5.5), Y(0) + 40, 't (s)', 14, 'end') + text(X(0) + 8, Y(10) - 10, 'v (m/s)', 14, 'start'))
    return morkt(graf(420, 280, 0, 5.5, 0, 10, [(lambda t: 2 + 1.5 * t if t <= 5 else None, BLA)],
                      [(v, str(v)) for v in (1, 2, 3, 4, 5)], [(v, str(v)) for v in (2, 4, 6, 8, 10)],
                      punkter=[(0, 2, True, BLA), (4, 8, True, BLA)], xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Farten v i meter per sekund som funktion av tiden t i sekunder för en cyklist. Grafen är en rät linje '
                              'som börjar vid 2 meter per sekund och går genom 8 meter per sekund vid 4 sekunder.'))


def fig_tre():
    def extra(X, Y):
        return (text(X(6.6), Y(0) + 40, 't (s)', 14, 'end') + text(X(0) + 8, Y(12) - 10, 'v (m/s)', 14, 'start')
                + text(X(6) + 6, Y(6) + 16, 'A', 15, 'start', BLA, True) + text(X(5.5) + 8, Y(11) + 5, 'B', 15, 'start', ROD, True)
                + text(X(6) + 6, Y(7) + 5, 'C', 15, 'start', GRON, True))
    return morkt(graf(420, 280, 0, 6.6, 0, 12, [(lambda t: t if t <= 6 else None, BLA), (lambda t: 2 * t if t <= 5.5 else None, ROD),
                                                (lambda t: 4 + 0.5 * t if t <= 6 else None, GRON)],
                      [(v, str(v)) for v in (1, 2, 3, 4, 5, 6)], [(v, str(v)) for v in (2, 4, 6, 8, 10, 12)],
                      xnamn='', ynamn='', marg=(48, 34, 40, 50), extra=extra,
                      etikett='Tre v–t-grafer. A går från 0 till 6 meter per sekund på 6 sekunder. B går från 0 till 11 meter per sekund '
                              'på 5,5 sekunder. C börjar vid 4 meter per sekund och når 7 meter per sekund vid 6 sekunder.'))


def fig_bro():
    inre = (f'<rect x="20" y="60" width="200" height="16" fill="#9aa6b2" stroke="{INK}" stroke-width="1.6"/>'
            + f'<rect x="40" y="76" width="16" height="150" fill="#c9d3dc" stroke="{INK}" stroke-width="1.2"/>'
            + '<rect x="20" y="226" width="400" height="20" fill="#cfe6f7"/>' + linje((20, 226), (420, 226), BLA, 1.6)
            + f'<circle cx="240" cy="96" r="9" fill="#8d8d86" stroke="{INK}" stroke-width="1.4"/>'
            + linje((240, 110), (240, 200), '#c9d3dc', 1.2, '5 4') + pil((270, 110), (270, 180), ROD)
            + text(282, 150, 'v ökar', 14, 'start', ROD, True) + text(240, 50, f'v₀ = 0', 14, fill=BLA, bold=True))
    return svg(440, 255, 'En sten släpps från en bro och faller nedåt mot vattnet. Stenen släpps och farten ökar under fallet.', inre)


def fig_boll():
    inre = ('<path d="M20 200 L 400 60" fill="none" stroke="' + INK + '" stroke-width="3"/>'
            + linje((20, 200), (400, 200), '#c9d3dc', 1.2, '5 4')
            + f'<circle cx="130" cy="146" r="14" fill="#f3c06b" stroke="{INK}" stroke-width="1.6"/>'
            + pil((152, 128), (222, 102), BLA) + text(176, 96, f'v₀ = 4,0{NB}m/s', 14, 'middle', BLA, True)
            + pil((280, 170), (350, 144), INK, 2) + text(340, 180, '+', 18, 'middle', INK, True)
            + text(320, 220, 'uppför räknas +', 13, 'middle', GRA, True))
    return svg(440, 232, 'En boll rullar uppför en backe med farten 4,0 meter per sekund. En pil visar att hastigheter uppför backen räknas positiva.', inre)


# ------------------------------------------------------------------ uppgifter
ELBIL = 100 / 3.6 / 4.0
# Stenen lagras med tre värdesiffror (1,53 s), så att svar räknade med g = 9,81 (1,529 s) också godtas.
STEN = 15 / G
assert abs(STEN - 1.53) < 0.005 and abs(15 / 9.81 - 1.53) < 0.005

UPPG = [
    U('medelaccelerationen ur en v–t-graf', MED,
      '<p>Grafen visar farten hos en cyklist som ökar farten längs en rak väg.</p>{FIG}'
      '<p>Hur stor är cyklistens acceleration?</p>',
      Num(1.5, 'm/s²', 1e-9),
      [givet(['v_0=2{,}0\\ \\text{m/s}\\ \\text{vid}\\ t=0', 'v=8{,}0\\ \\text{m/s}\\ \\text{vid}\\ t=4{,}0\\ \\text{s}'], 'accelerationen \\(a\\).'),
       S(ACC, P('Läs av två punkter på linjen. Accelerationen är linjens lutning.'),
         M('a=\\dfrac{8{,}0\\ \\text{m/s}-2{,}0\\ \\text{m/s}}{4{,}0\\ \\text{s}}=1{,}5\\ \\text{m/s}^2'))],
      'Cyklistens acceleration är 1,5 m/s².', 'Läs av farten vid två tider. Hur mycket ökar farten per sekund?', 1,
      fig_vt(), formaga=('procedur',)),
    U('bob som skjuts iväg', MED,
      '<p>Fyra personer skjuter iväg en bob i starten av ett bobåk. Boben ökar farten från stillastående till 12 m/s på 4,8 s.</p>'
      '<p>Hur stor är bobens medelacceleration?</p>',
      Num(2.5, 'm/s²', 1e-9),
      [givet(['v_0=0', 'v=12\\ \\text{m/s}', '\\Delta t=4{,}8\\ \\text{s}'], 'medelaccelerationen \\(a\\).'),
       S(ACC, M('a=\\dfrac{12\\ \\text{m/s}-0}{4{,}8\\ \\text{s}}=2{,}5\\ \\text{m/s}^2'))],
      'Bobens medelacceleration är 2,5 m/s².', 'Dela fartökningen med tiden.', 1,
      formaga=('procedur',)),
    U('motorbåten som ökar farten', HT,
      '<p>En motorbåt kör med farten 2,0 m/s när föraren ökar gasen. Båten får accelerationen 0,50 m/s² under 8,0 s.</p>'
      '<p>Vilken fart har båten efter de 8,0 sekunderna?</p>',
      Num(6.0, 'm/s', 1e-9),
      [givet(['v_0=2{,}0\\ \\text{m/s}', 'a=0{,}50\\ \\text{m/s}^2', 't=8{,}0\\ \\text{s}'], 'farten \\(v\\).'),
       S(HAST, M('v=2{,}0\\ \\text{m/s}+0{,}50\\ \\text{m/s}^2\\cdot8{,}0\\ \\text{s}=6{,}0\\ \\text{m/s}'))],
      'Båten har farten 6,0 m/s.', 'Hur mycket ökar farten på 8,0 s? Lägg till startfarten.', 1,
      formaga=('procedur',)),
    U('tunnelbanetåget som startar', HT,
      '<p>Ett tunnelbanetåg lämnar en station. Tåget startar från stillastående och har accelerationen 1,2 m/s².</p>'
      '<p>Hur lång tid tar det innan tåget har farten 18 m/s?</p>',
      Num(15, 's', 1e-9),
      [givet(['v_0=0', 'a=1{,}2\\ \\text{m/s}^2', 'v=18\\ \\text{m/s}'], 'tiden \\(t\\).'),
       S(HAST + ' ger \\(t=\\dfrac{v-v_0}{a}\\)', M('t=\\dfrac{18\\ \\text{m/s}-0}{1{,}2\\ \\text{m/s}^2}=15\\ \\text{s}'))],
      'Det tar 15 s.', 'Hur många sekunder behövs om farten ökar med 1,2 m/s varje sekund?', 1,
      formaga=('procedur',)),
    U('vad accelerationen noll betyder', MED,
      '<p>En bil kör längs en rak väg. Under en halv minut är bilens acceleration noll.</p>'
      '<p>Vad gäller för bilens rörelse under den halva minuten?</p>',
      Alt([('Bilen står still', False, 'Bilen kör, så den står inte still. Accelerationen noll betyder att hastigheten inte ändras.'),
           ('Bilen saktar in', False, 'När en bil saktar in ändras hastigheten, och då är accelerationen inte noll.'),
           ('Bilen kör med samma fart hela tiden', True, 'Accelerationen är hastighetens ändring per sekund. Noll betyder att farten inte ändras.'),
           ('Bilen ökar farten jämnt', False, 'Om farten ökar är accelerationen positiv, inte noll.')]),
      [S(ACC, P('Accelerationen är hur mycket hastigheten ändras per sekund.')),
       S('Accelerationen noll', M('\\Delta v=a\\cdot\\Delta t=0'),
         P('Hastigheten ändras inte. Bilen kör rakt fram med samma fart hela den halva minuten.'))],
      'Bilen kör med samma fart hela tiden.', 'Vad betyder accelerationen? Vad ändras inte om den är noll?', 1,
      formaga=('begrepp',)),
    U('vilken graf som visar störst acceleration', MED,
      '<p>Grafen visar farten som funktion av tiden för tre olika föremål A, B och C.</p>{FIG}'
      '<p>Vilket föremål har störst acceleration?</p>',
      Alt([('Föremålet C', False, 'C har högst fart i början, men farten ökar långsamt. Grafen är minst brant.'),
           ('Föremålet A', False, 'A ökar farten med 1 m/s varje sekund. B ökar snabbare.'),
           ('Alla tre har samma acceleration', False, 'Graferna har olika lutning, så accelerationerna är olika.'),
           ('Föremålet B', True, 'B har den brantaste grafen. Farten ökar med 2 m/s varje sekund.')]),
      [S(ACC, P('I en v–t-graf är accelerationen grafens lutning.')),
       S('Jämför lutningarna', M('a_A=\\dfrac{6\\ \\text{m/s}}{6\\ \\text{s}}=1\\ \\text{m/s}^2'),
         M('a_B=\\dfrac{10\\ \\text{m/s}}{5\\ \\text{s}}=2\\ \\text{m/s}^2'),
         M('a_C=\\dfrac{7\\ \\text{m/s}-4\\ \\text{m/s}}{6\\ \\text{s}}=0{,}5\\ \\text{m/s}^2'))],
      'Föremålet B har störst acceleration.', 'Vilken graf är brantast?', 1,
      fig_tre(), formaga=('begrepp',)),
    U('elbilen från 0 till 100 km/h', MED,
      '<p>En elbil kan öka farten från stillastående till 100 km/h på 4,0 s.</p><p>Hur stor är elbilens medelacceleration?</p>',
      Num(ELBIL, 'm/s²', 0.05),
      [givet(['v_0=0', 'v=100\\ \\text{km/h}=\\dfrac{100}{3{,}6}\\ \\text{m/s}\\approx27{,}8\\ \\text{m/s}', '\\Delta t=4{,}0\\ \\text{s}'],
             'medelaccelerationen \\(a\\).'),
       S(ACC, M('a=\\dfrac{27{,}8\\ \\text{m/s}-0}{4{,}0\\ \\text{s}}\\approx6{,}9\\ \\text{m/s}^2'))],
      'Elbilens medelacceleration är ungefär 6,9 m/s².', 'Skriv farten i m/s innan du räknar.', 2,
      formaga=('procedur',)),
    U('stenen som faller från en bro', HT,
      '<p>Lina släpper en sten från en bro. Bortse från luftmotståndet.</p>{FIG}'
      '<p>Hur lång tid tar det innan stenen har farten 15 m/s?</p>',
      Num(1.53, 's', 0.05),
      [givet(['v_0=0', 'v=15\\ \\text{m/s}', 'a=g=9{,}82\\ \\text{m/s}^2\\ \\text{(positiv riktning nedåt)}'], 'tiden \\(t\\).'),
       S(HAST + ' ger \\(t=\\dfrac{v-v_0}{a}\\)', M('t=\\dfrac{15\\ \\text{m/s}}{9{,}82\\ \\text{m/s}^2}\\approx1{,}5\\ \\text{s}'))],
      'Det tar ungefär 1,5 s.', 'Stenen faller fritt. Vilken acceleration har den?', 1,
      fig_bro(), formaga=('procedur',)),
    U('bollen som rullar uppför och stannar', HT,
      '<p>En boll rullar uppför en backe med farten 4,0 m/s. Efter 2,0 s stannar bollen. Hastigheter uppför backen räknas positiva.</p>{FIG}'
      '<p>Vilken acceleration har bollen?</p>',
      Num(-2.0, 'm/s²', 1e-9),
      [givet(['v_0=+4{,}0\\ \\text{m/s}\\ \\text{(uppför)}', 'v=0', 't=2{,}0\\ \\text{s}'], 'accelerationen \\(a\\).'),
       S(HAST + ' ger \\(a=\\dfrac{v-v_0}{t}\\)', M('a=\\dfrac{0-4{,}0\\ \\text{m/s}}{2{,}0\\ \\text{s}}=-2{,}0\\ \\text{m/s}^2'),
         P('Minustecknet betyder att accelerationen är riktad nedför backen, motsatt rörelsen.'))],
      'Bollens acceleration är −2,0 m/s², alltså 2,0 m/s² nedför backen.', 'Farten minskar. Vilket tecken får accelerationen?', 2,
      fig_boll(), formaga=('procedur', 'begrepp')),
]
