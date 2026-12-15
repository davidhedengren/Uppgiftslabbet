"""Fy2, Pendlar. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: periodtiden för en gunga, längden ur en avläst graf, längden ur en video där bara en halv period syns,
höjden en gunga når ur farten i bottenläget, ett barn som ställer sig upp på gungan (flerval), tiden för en
rivningskula från ena vändläget till det andra, hur stor andel av energin som har gått förlorad och hur många
svängningar en kort pendel hinner med medan en lång gör tio.
g står inte i texten (9,82 m/s² i facit); svaren blir desamma med 9,81. Precisionen ligger i svarVardesiffror: 2.
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, kant, linje, svg, text
from .fy2_langdkontraktion import givet, matt, pil
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 2, None, 'pendlar'
VARDESIFFROR = 2
PER = 'Pendelns period'
ENERGI = 'Tyngdacceleration, energi och pendelförsök'
G = 9.82


def T(L, g=G):
    return 2 * math.pi * math.sqrt(L / g)


def L(T_, g=G):
    return g * T_ ** 2 / (4 * math.pi ** 2)


def tva(x):
    return float(f'{x:.2g}')


for g in (9.82, 9.81):
    assert tva(T(2.4, g)) == 3.1 and tva(L(1.2, g)) == 0.36 and tva(L(1.5, g)) == 0.56
    assert tva(3.0 ** 2 / (2 * g)) == 0.46 and tva(T(12, g) / 2) == 3.5

PERF = 'Pendelns period: \\(T=2\\pi\\sqrt{\\dfrac{L}{g}}\\)'
LF = 'Pendelns period: \\(T=2\\pi\\sqrt{\\dfrac{L}{g}}\\), lös ut \\(L=\\dfrac{gT^2}{4\\pi^2}\\)'


# ------------------------------------------------------------------ figurer
def gunga(x, top, L_, vinkel=0, farg=BLA, sitter=True):
    a = math.radians(vinkel)
    sx, sy = x + L_ * math.sin(a), top + L_ * math.cos(a)
    ut = linje((x, top), (sx, sy), INK, 2) + f'<rect x="{sx - 22:.0f}" y="{sy:.0f}" width="44" height="7" rx="2" fill="#8a6a3a"/>'
    if sitter:
        ut += (f'<circle cx="{sx:.0f}" cy="{sy - 34:.0f}" r="8" fill="none" stroke="{farg}" stroke-width="2.2"/>'
               + linje((sx, sy - 26), (sx, sy - 2), farg, 2.4) + linje((sx, sy - 2), (sx + 16, sy + 4), farg, 2.2) + linje((sx + 16, sy + 4), (sx + 14, sy + 22), farg, 2.2))
    else:
        ut += (f'<circle cx="{sx:.0f}" cy="{sy - 62:.0f}" r="8" fill="none" stroke="{farg}" stroke-width="2.2"/>'
               + linje((sx, sy - 54), (sx, sy - 22), farg, 2.4) + linje((sx, sy - 22), (sx - 6, sy), farg, 2.2) + linje((sx, sy - 22), (sx + 6, sy), farg, 2.2))
    return ut


def fig_gunga():
    inre = (linje((60, 26), (300, 26), '#8a6a3a', 6) + gunga(180, 26, 140) + linje((60, 26), (40, 200), '#8a6a3a', 5) + linje((300, 26), (320, 200), '#8a6a3a', 5)
            + linje((205, 30), (205, 164), ROD, 1.4) + text(212, 100, '2,4 m', 15, 'start', ROD, True))
    return svg(360, 210, 'En gunga där kedjorna är 2,4 meter långa.', inre)


def fig_graf():
    return graf(420, 220, 0, 3.0, -9, 9, [(lambda t: 6 * math.cos(2 * math.pi * t / 1.2), BLA)],
                [(0.6, ''), (1.2, ''), (1.8, ''), (2.4, '')], [(6, '6'), (-6, '−6')], xnamn='t (s)', ynamn='x (cm)',
                marg=(44, 26, 24, 34), etikett='Pendelkulans läge x som funktion av tiden. Kurvan upprepar sig efter 1,2 sekunder.',
                extra=lambda X, Y: ''.join(text(X(v), Y(-9) + 18, s, 13, fill='#4a5b6a') for v, s in ((0.6, '0,6'), (1.2, '1,2'), (1.8, '1,8'), (2.4, '2,4'))))


def fig_video():
    top = (210, 30)
    inre = linje((120, 30), (300, 30), INK, 3)
    for v, s in ((-20, '0,00 s'), (20, '0,75 s')):
        a = math.radians(v)
        p = (top[0] + 130 * math.sin(a), top[1] + 130 * math.cos(a))
        inre += linje(top, p, '#9aa9b6' if v < 0 else INK, 1.8) + f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="10" fill="{BLA if v > 0 else "#c7d6ea"}" stroke="{INK}"/>'
        inre += text(p[0] + (-16 if v < 0 else 16), p[1] + 30, s, 14, 'end' if v < 0 else 'start', ROD, True)
    inre += text(60, 200, 'vändläge', 13, 'start', '#4a5b6a') + text(360, 200, 'vändläge', 13, 'end', '#4a5b6a')
    return svg(420, 215, 'Två bilder ur en video. Pendeln är i ena vändläget vid 0,00 sekunder och i det andra vändläget vid 0,75 sekunder.', inre)


def fig_gunga_fart():
    inre = (linje((80, 26), (280, 26), '#8a6a3a', 6) + gunga(180, 26, 130) + pil((210, 168), (270, 168), ROD)
            + text(240, 196, 'v = 3,0 m/s', 14, fill=ROD, bold=True) + linje((40, 182), (330, 182), '#c9d3dc', 1.4, '5 4')
            + text(40, 176, 'lägsta läget', 12, 'start', '#5b6b78'))
    return svg(360, 210, 'En gunga i sitt lägsta läge med farten 3,0 meter per sekund.', inre)


def fig_star():
    inre = (linje((40, 26), (380, 26), '#8a6a3a', 6) + gunga(120, 26, 150) + gunga(300, 26, 150, sitter=False, farg=GRON)
            + text(160, 222, 'sitter', 14, fill=BLA, bold=True) + text(340, 222, 'står', 14, fill=GRON, bold=True))
    return svg(420, 235, 'Samma gunga två gånger. Till vänster sitter barnet, till höger står det upp på sitsen.', inre)


def _fig_kran():
    inre = (linje((60, 200), (60, 30), INK, 5) + linje((60, 30), (330, 30), INK, 4) + linje((60, 60), (100, 30), INK, 2)
            + linje((250, 30), (250, 160), INK, 1.8) + f'<circle cx="250" cy="175" r="16" fill="#4a5b6a" stroke="{INK}"/>'
            + linje((250, 30), (200, 152), '#9aa9b6', 1.4, '5 4') + linje((250, 30), (300, 152), '#9aa9b6', 1.4, '5 4')
            + text(256, 104, '12 m', 15, 'start', ROD, True) + f'<rect x="340" y="110" width="50" height="90" fill="#c9b79a" stroke="{INK}"/>')
    return svg(420, 215, 'En kran med en rivningskula i en 12 meter lång vajer som svänger mellan två vändlägen.', inre)


def fig_kran():
    # Vit kant: kurvan eller linjen går genom etiketterna (kvalitetsrapporten 2026-12-15).
    return kant(_fig_kran(), ['12 m'])


def fig_hojder():
    top = (130, 26)
    inre = linje((60, 26), (200, 26), INK, 3) + linje(top, (130, 186), '#c3ccd5', 1.2, '4 4')
    for v, farg in ((-40, BLA), (36.5, GRON)):
        a = math.radians(v)
        p = (top[0] + 160 * math.sin(a), top[1] + 160 * math.cos(a))
        inre += linje(top, p, farg, 1.8) + f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="9" fill="{farg}"/>'
    inre += (linje((30, 186), (390, 186), '#c9d3dc', 1.4, '5 4') + text(390, 180, 'lägsta läget', 12, 'end', '#5b6b78')
             + text(30, 178, 'släpps: 12 cm', 14, 'start', BLA, True) + text(246, 160, 'vänder: 10 cm', 14, 'start', GRON, True))
    return svg(420, 200, 'En pendelkula släpps 12 centimeter över sitt lägsta läge och vänder på andra sidan 10 centimeter över det.', inre)


def fig_tva():
    inre = (linje((60, 20), (360, 20), INK, 3) + linje((120, 20), (120, 70), INK, 1.8) + f'<circle cx="120" cy="78" r="9" fill="{ROD}"/>'
            + linje((280, 20), (280, 180), INK, 1.8) + f'<circle cx="280" cy="188" r="9" fill="{BLA}"/>'
            + text(130, 52, '0,25 m', 14, 'start', ROD, True) + text(290, 110, '1,0 m', 14, 'start', BLA, True))
    return svg(420, 210, 'Två pendlar, en som är 0,25 meter lång och en som är 1,0 meter lång.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('periodtiden för en gunga', PER,
      '<p>Kedjorna på en gunga är 2,4 m långa. Barnet som gungar svänger med små utslag.</p>{FIG}<p>Bestäm gungans periodtid.</p>',
      Num(T(2.4), 's', 0.001),
      [givet('\\(L=2{,}4\\) m, \\(g=9{,}82\\) m/s². Sökt: periodtiden \\(T\\).'),
       S(PERF, M('T=2\\pi\\sqrt{\\frac{2{,}4\\ \\text{m}}{9{,}82\\ \\text{m/s}^2}}\\approx3{,}1\\ \\text{s}'),
         P('Gungan med barnet fungerar ungefär som en pendel med kedjornas längd.'))],
      'Periodtiden är ungefär 3,1 s.', 'Gungan är en pendel. Vilken längd ska du använda?', 1,
      fig_gunga(), formaga=('procedur', 'modellering')),
    U('pendelns längd ur en graf', PER,
      '<p>Grafen visar hur en pendelkulas läge ändras med tiden.</p>{FIG}<p>Bestäm pendelns längd.</p>',
      Num(L(1.2), 'm', 0.001),
      [givet('En hel period i grafen tar 1,2 s, till exempel från topp till topp. Sökt: längden \\(L\\).'),
       S(LF, M('L=\\frac{9{,}82\\ \\text{m/s}^2\\cdot(1{,}2\\ \\text{s})^2}{4\\pi^2}\\approx0{,}36\\ \\text{m}'),
         P('Utslaget på 6 cm behövs inte. Vid små utslag beror perioden inte på det.'))],
      'Pendeln är ungefär 0,36 m lång.', 'Läs av hur lång tid det tar innan kurvan upprepar sig.', 2,
      fig_graf(), formaga=('procedur',)),
    U('längden ur en video med en halv period', PER,
      '<p>Oskar filmar en pendel. I videon går pendeln från det ena vändläget till det andra på 0,75 s.</p>{FIG}'
      '<p>Bestäm pendelns längd.</p>',
      Num(L(1.5), 'm', 0.001),
      [givet('Från ena vändläget till det andra är en halv period: \\(\\dfrac T2=0{,}75\\) s, så \\(T=1{,}5\\) s. Sökt: \\(L\\).'),
       S(LF, M('L=\\frac{9{,}82\\ \\text{m/s}^2\\cdot(1{,}5\\ \\text{s})^2}{4\\pi^2}\\approx0{,}56\\ \\text{m}'))],
      'Pendeln är ungefär 0,56 m lång.', 'Är rörelsen från ena vändläget till det andra en hel period?', 2,
      fig_video(), formaga=('procedur', 'begrepp')),
    U('hur högt gungan når', ENERGI,
      '<p>En gunga har farten 3,0 m/s när den passerar sitt lägsta läge. Bortse från luftmotstånd och friktion.</p>{FIG}'
      '<p>Hur högt över det lägsta läget kommer gungan?</p>',
      Num(3.0 ** 2 / (2 * G), 'm', 0.001),
      [givet('\\(v=3{,}0\\) m/s i lägsta läget, \\(g=9{,}82\\) m/s². Sökt: höjden \\(h\\) i vändläget.'),
       S('Energiprincipen: \\(\\dfrac{mv^2}{2}=mgh\\)', P('All rörelseenergi i lägsta läget har blivit lägesenergi i vändläget. Massan tar ut sig.'),
         M('h=\\frac{v^2}{2g}=\\frac{(3{,}0\\ \\text{m/s})^2}{2\\cdot9{,}82\\ \\text{m/s}^2}\\approx0{,}46\\ \\text{m}'))],
      'Gungan når ungefär 0,46 m över det lägsta läget.', 'Vart tar rörelseenergin vägen när gungan stannar i vändläget?', 1,
      fig_gunga_fart(), formaga=('procedur',)),
    U('barnet ställer sig upp på gungan', PER,
      '<p>Ett barn gungar sittande med små utslag. Sedan ställer sig barnet upp på sitsen och gungar vidare.</p>{FIG}'
      '<p>Hur ändras periodtiden?</p>',
      Alt([('Den blir kortare.', True, 'Barnets tyngdpunkt hamnar högre upp, närmare upphängningen. Pendeln blir i praktiken kortare.'),
           ('Den blir längre.', False, 'Pendeln blir längre bara om tyngdpunkten hamnar längre från upphängningen. Här kommer den närmare.'),
           ('Den ändras inte, eftersom barnets massa är densamma.', False, 'Det stämmer att massan inte spelar roll. Men längden till tyngdpunkten ändras.'),
           ('Den ändras inte, eftersom kedjorna är lika långa.', False, 'Det är avståndet till tyngdpunkten som räknas som pendelns längd, inte kedjornas längd.')]),
      [S(PERF, P('Längden \\(L\\) mäts från upphängningen till tyngdpunkten.')),
       S('Tyngdpunkten flyttas uppåt', P('När barnet står ligger tyngdpunkten högre än när det sitter. \\(L\\) blir mindre, och då blir \\(T\\) kortare.'))],
      'Periodtiden blir kortare.', 'Vilken längd är det som räknas i pendelformeln?', 2,
      fig_star(), raknare=False, formaga=('begrepp', 'modellering')),
    U('rivningskulan från vändläge till vändläge', PER,
      '<p>En rivningskula hänger i en 12 m lång vajer från en kran och svänger med små utslag.</p>{FIG}'
      '<p>Hur lång tid tar det för kulan att gå från det ena vändläget till det andra?</p>',
      Num(T(12) / 2, 's', 0.001),
      [givet('\\(L=12\\) m, \\(g=9{,}82\\) m/s². Sökt: tiden för en halv period.'),
       S(PERF, M('T=2\\pi\\sqrt{\\frac{12\\ \\text{m}}{9{,}82\\ \\text{m/s}^2}}\\approx6{,}95\\ \\text{s}')),
       S('Från vändläge till vändläge: \\(\\dfrac T2\\)', M('\\frac{T}{2}\\approx3{,}5\\ \\text{s}'),
         P('En hel period är fram och tillbaka.'))],
      'Det tar ungefär 3,5 s.', 'Hur stor del av en hel period är det från ena vändläget till det andra?', 2,
      fig_kran(), formaga=('procedur', 'begrepp')),
    U('andelen energi som har gått förlorad', ENERGI,
      '<p>En pendelkula släpps 12 cm över sitt lägsta läge. På andra sidan vänder den 10 cm över det lägsta läget.</p>{FIG}'
      '<p>Hur stor del av den mekaniska energin har gått förlorad?</p>',
      Num(100 * 2 / 12, '%', 0.01),
      [givet('\\(h_1=12\\) cm och \\(h_2=10\\) cm. Sökt: förlorad andel av energin.'),
       S('Lägesenergi: \\(E_p=mgh\\)', P('I vändlägena är farten noll, så all mekanisk energi är lägesenergi. Den är proportionell mot höjden.')),
       S('Andelen som försvunnit: \\(\\dfrac{h_1-h_2}{h_1}\\)', M('\\frac{12-10}{12}\\approx0{,}17=17\\ \\%'))],
      'Ungefär 17 % av energin har gått förlorad.', 'I vändlägena är all mekanisk energi lägesenergi. Hur beror den på höjden?', 2,
      fig_hojder(), formaga=('procedur', 'begrepp')),
    U('svängningar för en kort och en lång pendel', PER,
      '<p>Två pendlar är 0,25 m och 1,0 m långa och svänger med små utslag. Den långa pendeln gör 10 hela svängningar.</p>{FIG}'
      '<p>Hur många hela svängningar gör den korta pendeln under samma tid?</p>',
      Antal(20, 'svängningar'),
      [S(PERF + ', alltså \\(T\\propto\\sqrt L\\)', P('Den långa pendeln är 4 gånger så lång. Då är dess period \\(\\sqrt4=2\\) gånger så lång.')),
       S('Dubbelt så kort period ger dubbelt så många svängningar', M('2\\cdot10=20'))],
      'Den korta pendeln gör 20 svängningar.', 'Hur många gånger längre är den långa pendeln? Hur påverkar det perioden?', 1,
      fig_tva(), raknare=False, formaga=('begrepp',)),
]
