"""Fy1, a–t-diagram (at_diagram), åtta uppgifter, tre på nivå 1 och fem på nivå 2 (2026-12-09).

Området hade 49 kort på nivå 1–2, de flesta av typen ”arean under grafen ger hastighetsändringen”. Här finns andra
frågeformer: vilket v–t-diagram som hör till ett a–t-diagram och tvärtom (fyra små diagram), ett krocktest där farten
före krocken ska anges i km/h, en tabell med accelerationen under två tidsintervall, i vilket skede av en hissresa
golvet trycker hårdast, en sprinter vars acceleration avtar jämnt, en bil som backar med positiv acceleration och en
sten i fritt fall. g står inte i texten (9,82 m/s² i facit); svaret blir detsamma med 9,8 och 9,81.
Tabelluppgiften har ingen figur, eftersom tabellen är representationen som tränas.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_vt_diagram import linjar, morkt
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'at_diagram'
VARDESIFFROR = 2
TOLKA = 'Tolka a-t-diagram'
HAST = 'Hastighetsändring ur a-t-diagram'
GRA = '#4a5b6a'
G = 9.82

from .hjalp import Num  # noqa: E402


def at(w, h, tmax, amin, amax, pts, xt, yt, etikett, tnamn='t (s)', anamn='a (m/s²)', extra_ut=None, fmt=str):
    """a–t-diagram. När a kan vara negativ står tidsetiketterna under diagrammet, inte vid t-axeln mitt i grafen."""
    xt = list(xt)
    under = amin < 0

    def extra(X, Y):
        ybas = Y(amin) if under else Y(0)
        ut = text(X(tmax), ybas + 38, tnamn, 14, 'end') + text(X(0) + 8, Y(amax) - 10, anamn, 14, 'start')
        if under:
            ut += ''.join(text(X(v), ybas + 18, fmt(v), 13, fill='#4a5b6a') for v in xt)
        return ut + (extra_ut(X, Y) if extra_ut else '')
    return morkt(graf(w, h, 0, tmax, amin, amax, [(linjar(pts), ROD)], [(v, '' if under else fmt(v)) for v in xt],
                      [(v, str(v).replace('.', ',')) for v in yt], xnamn='', ynamn='', marg=(52, 30, 40, 50),
                      extra=extra, etikett=etikett))


def mini(x0, y0, namn, pts, axel, w=150, h=96, mitt=False):
    """Litet diagram utan skala. pts i enheter 0–1 (y från −1 till 1 om mitt=True)."""
    y_axel = y0 + h / 2 if mitt else y0 + h
    ut = linje((x0, y_axel), (x0 + w, y_axel), INK, 1.4) + linje((x0, y0 + h), (x0, y0), INK, 1.4)
    ut += text(x0 + w, y_axel + 16, 't', 13, 'end', INK) + text(x0 + 6, y0 + 4, axel, 13, 'start', INK)
    skala = (h / 2 - 8) if mitt else (h - 12)
    p = ' '.join(f'{x0 + 4 + a * (w - 8):.1f},{y_axel - b * skala:.1f}' for a, b in pts)
    ut += f'<polyline points="{p}" fill="none" stroke="{BLA}" stroke-width="2.6" stroke-linejoin="round"/>'
    return ut + text(x0 - 14, y0 + 10, namn, 16, 'middle', ROD, True)


# ------------------------------------------------------------------ figurer
def fig_at_till_vt():
    return at(400, 250, 6, -4, 3, [(0, 2), (2, 2), (2, 0), (5, 0), (5, -4), (6, -4)], range(0, 7), [-4, -2, 0, 2],
              'a–t-diagram: accelerationen är 2 m/s² från 0 till 2 s, 0 från 2 till 5 s och −4 m/s² från 5 till 6 s.')


def fig_fyra_vt():
    ut = (mini(40, 20, 'A', [(0, 0), (1 / 3, 0.8), (5 / 6, 0.8), (1, 0)], 'v')
          + mini(260, 20, 'B', [(0, 0.8), (1 / 3, 0.8), (1 / 3, 0), (5 / 6, 0), (5 / 6, -0.0), (1, 0)], 'v')
          + mini(40, 160, 'C', [(0, 0), (1 / 3, 0.8), (5 / 6, 0.8), (1, 1.0)], 'v')
          + mini(260, 160, 'D', [(0, 0), (1 / 3, 0.5), (5 / 6, 0.95), (1, 0.6)], 'v'))
    return svg(440, 290, 'Fyra v–t-diagram. A: farten ökar, är konstant och minskar sedan till noll. B: farten är först '
                         'konstant och sedan noll. C: farten ökar, är konstant och ökar sedan igen. D: farten ökar hela '
                         'tiden men allt långsammare och minskar sist lite.', ut)


def fig_vt_till_at():
    def extra(X, Y):
        return text(X(7), Y(0) + 38, 't (s)', 14, 'end') + text(X(0) + 8, Y(8) - 10, 'v (m/s)', 14, 'start')
    return morkt(graf(400, 240, 0, 7, 0, 8, [(linjar([(0, 6), (4, 6), (7, 0)]), BLA)], [(v, str(v)) for v in range(8)],
                      [(v, str(v)) for v in (0, 2, 4, 6, 8)], xnamn='', ynamn='', marg=(44, 30, 40, 50), extra=extra,
                      etikett='v–t-diagram: farten är 6 m/s från 0 till 4 s och minskar sedan jämnt till 0 vid 7 s.'))


def fig_fyra_at():
    ut = (mini(40, 20, 'A', [(0, 0), (4 / 7, 0), (4 / 7, -0.6), (1, -0.6)], 'a', mitt=True)
          + mini(260, 20, 'B', [(0, 0.6), (4 / 7, 0.6), (4 / 7, 0), (1, 0)], 'a', mitt=True)
          + mini(40, 160, 'C', [(0, 0.8), (4 / 7, 0.8), (1, 0)], 'a', mitt=True)
          + mini(260, 160, 'D', [(0, 0), (4 / 7, 0), (4 / 7, 0.6), (1, 0.6)], 'a', mitt=True))
    return svg(440, 290, 'Fyra a–t-diagram. A: accelerationen är noll och sedan negativ och konstant. B: positiv och '
                         'konstant och sedan noll. C: positiv och konstant, sedan minskar den jämnt till noll. D: noll och '
                         'sedan positiv och konstant.', ut)


def fig_krock():
    return at(400, 250, 0.12, -330, 50, [(0, -250), (0.08, -250), (0.08, 0), (0.12, 0)], [0, 0.04, 0.08, 0.12],
              [-300, -200, -100, 0], 'a–t-diagram för ett krocktest: accelerationen är −250 m/s² från 0 till 0,08 s och '
              'sedan 0.', fmt=lambda v: f'{v:.2f}'.replace('.', ','))


def fig_hiss():
    return at(400, 250, 10, -2, 2, [(0, 1.5), (2, 1.5), (2, 0), (8, 0), (8, -1.5), (10, -1.5)], range(0, 11, 2),
              [-2, -1, 0, 1, 2], 'a–t-diagram för en hiss på väg uppåt: 1,5 m/s² från 0 till 2 s, 0 från 2 till 8 s och '
              '−1,5 m/s² från 8 till 10 s.', anamn='a (m/s²), uppåt positiv')


def fig_sprinter():
    return at(400, 240, 4, 0, 8, [(0, 6), (3, 0), (4, 0)], range(0, 5), [0, 2, 4, 6, 8],
              'a–t-diagram för en sprinter: accelerationen minskar jämnt från 6 m/s² vid start till 0 vid 3 s.')


def fig_backar():
    def bil(X, Y):
        x, y = X(1.3), Y(0) + 70
        ut = (f'<rect x="{x}" y="{y}" width="70" height="22" rx="5" fill="#9fb9d8" stroke="{INK}" stroke-width="1.5"/>'
              f'<circle cx="{x + 16}" cy="{y + 24}" r="7" fill="{INK}"/><circle cx="{x + 54}" cy="{y + 24}" r="7" fill="{INK}"/>')
        ut += linje((x - 8, y + 11), (x - 50, y + 11), BLA, 2.6) + f'<path d="M{x - 58} {y + 11} L{x - 48} {y + 5} L{x - 48} {y + 17} Z" fill="{BLA}"/>'
        ut += text(x - 30, y - 4, 'v', 15, fill=BLA, bold=True)
        ut += linje((X(4.2), y + 11), (X(5.6), y + 11), INK, 2) + f'<path d="M{X(5.6) + 8} {y + 11} L{X(5.6) - 2} {y + 5} L{X(5.6) - 2} {y + 17} Z" fill="{INK}"/>'
        ut += text(X(4.9), y - 4, 'positiv riktning', 13, fill=GRA)
        return ut
    return morkt(graf(400, 330, 0, 6, 0, 3, [(linjar([(0, 2), (6, 2)]), ROD)], [(v, str(v)) for v in range(7)],
                      [(v, str(v)) for v in (0, 1, 2, 3)], xnamn='', ynamn='', marg=(44, 30, 40, 130),
                      extra=lambda X, Y: text(X(6), Y(0) + 38, 't (s)', 14, 'end') + text(X(0) + 8, Y(3) - 10,
                                                                                            'a (m/s²)', 14, 'start') + bil(X, Y),
                      etikett='a–t-diagram med konstant acceleration 2 m/s². Under diagrammet en bil som backar åt '
                              'vänster, medan positiv riktning är åt höger.'))


def fig_fall():
    def extra(X, Y):
        return text(X(2.5), Y(-6) + 5, 'a = −g', 15, 'middle', ROD, True)
    return at(400, 240, 3, -14, 2, [(0, -G), (3, -G)], range(0, 4), [-12, -8, -4, 0],
              'a–t-diagram för en sten i fritt fall: en vågrät linje vid a = −g. Uppåt räknas positivt.',
              anamn='a (m/s²), uppåt positiv', extra_ut=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vilket v–t-diagram som hör till a–t-diagrammet', TOLKA,
      '<p>En vagn startar från stillastående och rör sig framåt. Diagrammet visar vagnens acceleration.</p>{FIG}'
      + fig_fyra_vt() + '<p>Vilket av v–t-diagrammen A–D hör till vagnens rörelse?</p>',
      Alt([('A', True, 'Farten ökar när a är positiv, är konstant när a = 0 och minskar till noll när a är negativ.'),
           ('B', False, 'B har samma form som a–t-diagrammet. Men a anger hur snabbt farten ändras, inte farten själv.'),
           ('C', False, 'Mellan 5 och 6 s är accelerationen negativ, så farten ska minska, inte öka.'),
           ('D', False, 'Accelerationen är konstant 2 m/s² i början, så farten ska öka jämnt, längs en rät linje.')]),
      [S('Positiv acceleration: farten ökar, \\(\\Delta v=a\\cdot t\\)', M('\\Delta v=2\\ \\mathrm{m/s^2}\\cdot2\\ \\mathrm s=4\\ \\mathrm{m/s}'),
         P('Mellan 0 och 2 s ökar farten jämnt från 0 till 4 m/s.')),
       S('\\(a=0\\): farten är konstant', P('Mellan 2 och 5 s är farten 4 m/s hela tiden.')),
       S('Negativ acceleration: farten minskar', M('\\Delta v=-4\\ \\mathrm{m/s^2}\\cdot1\\ \\mathrm s=-4\\ \\mathrm{m/s}'),
         P('Vid 6 s har vagnen stannat. Det stämmer med diagram A.'))],
      'Diagram A.', 'Vad händer med farten när accelerationen är positiv, noll och negativ?', 2,
      fig_at_till_vt(), raknare=False, formaga=('begrepp',)),
    U('vilket a–t-diagram som hör till v–t-diagrammet', TOLKA,
      '<p>Diagrammet visar farten hos en cyklist som först cyklar jämnt och sedan bromsar in.</p>{FIG}'
      + fig_fyra_at() + '<p>Vilket av a–t-diagrammen A–D hör till cyklistens rörelse?</p>',
      Alt([('A', True, 'Först är farten konstant, så a = 0. Sedan minskar farten jämnt, så a är negativ och konstant.'),
           ('B', False, 'B visar en positiv acceleration först, men farten ökar inte i början.'),
           ('C', False, 'C har samma form som v–t-diagrammet. Men accelerationen är lutningen, inte farten.'),
           ('D', False, 'Accelerationen är positiv i slutet i D, men farten minskar där.')]),
      [S('Accelerationen är lutningen: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', P('Mellan 0 och 4 s är grafen vågrät, så '
                                                                               'lutningen och accelerationen är noll.')),
       S('Lutningen när cyklisten bromsar', M('a=\\frac{0-6}{7-4}\\ \\mathrm{m/s^2}=-2\\ \\mathrm{m/s^2}'),
         P('Accelerationen är negativ och konstant mellan 4 och 7 s. Det stämmer med diagram A.'))],
      'Diagram A.', 'Vad är accelerationen i ett v–t-diagram?', 1, fig_vt_till_at(), raknare=False, formaga=('begrepp',)),
    U('farten före ett krocktest', HAST,
      '<p>I ett krocktest kör en bil rakt in i en betongvägg och stannar helt. Diagrammet visar bilens acceleration under '
      'krocken.</p>{FIG}<p>Hur många km/h körde bilen före krocken?</p>',
      Num(250 * 0.080 * 3.6, 'km/h', 0.7),
      [givet('\\(a=-250\\ \\mathrm{m/s^2}\\) under \\(t=0{,}080\\) s, sluthastighet 0. Sökt: farten före krocken i km/h.'),
       S('Hastighetsändringen är arean under grafen: \\(\\Delta v=a\\cdot t\\)',
         M('\\Delta v=-250\\ \\mathrm{m/s^2}\\cdot0{,}080\\ \\mathrm s=-20\\ \\mathrm{m/s}')),
       S('Farten före krocken', P('Bilen förlorade 20 m/s och stod sedan still, så den körde 20 m/s före krocken.')),
       S('Gör om till km/h: \\(1\\ \\mathrm{m/s}=3{,}6\\ \\mathrm{km/h}\\)', M('20\\cdot3{,}6=72\\ \\mathrm{km/h}'))],
      'Bilen körde 72 km/h före krocken.', 'Arean under a–t-grafen ger hastighetsändringen. Hur stor var den?', 2,
      fig_krock(), formaga=('procedur',)),
    U('accelerationen i en tabell', HAST,
      '<p>En elcykel startar från stillastående. Tabellen visar cykelns acceleration under två tidsintervall.</p>'
      '<table class="data"><thead><tr><th>Tid</th><th>Acceleration</th></tr></thead><tbody>'
      '<tr><td>0–3 s</td><td>2,0 m/s²</td></tr><tr><td>3–5 s</td><td>0</td></tr></tbody></table>'
      '<p>Vilken fart har elcykeln vid 5 s?</p>',
      Num(6.0, 'm/s', 0.06),
      [givet('\\(v_0=0\\), \\(a=2{,}0\\ \\mathrm{m/s^2}\\) i 3 s, sedan \\(a=0\\) i 2 s. Sökt: \\(v\\) vid 5 s.'),
       S('Hastighetsändring: \\(\\Delta v=a\\cdot t\\)', M('\\Delta v=2{,}0\\ \\mathrm{m/s^2}\\cdot3\\ \\mathrm s=6{,}0\\ \\mathrm{m/s}')),
       S('Ingen acceleration efter 3 s', P('När \\(a=0\\) ändras inte farten. Vid 5 s är farten fortfarande 6,0 m/s.'))],
      'Elcykeln har farten 6,0 m/s vid 5 s.', 'Under vilket intervall ändras farten?', 1, None, raknare=False,
      formaga=('procedur',)),
    U('när golvet trycker hårdast i hissen', TOLKA,
      '<p>Du åker hiss uppåt från bottenvåningen. Diagrammet visar hissens acceleration, där uppåt räknas positivt.</p>{FIG}'
      '<p>Under vilket tidsintervall trycker golvet hårdast mot dina fötter?</p>',
      Alt([('0–2 s', True, 'Hissen accelererar uppåt. Golvet måste då trycka mer än din tyngd, så att du också får en '
                           'acceleration uppåt.'),
           ('2–8 s', False, 'Hissen har konstant fart, så golvet trycker lika mycket som din tyngd.'),
           ('8–10 s', False, 'Hissen bromsar, alltså är accelerationen nedåt. Då trycker golvet mindre än din tyngd.'),
           ('Lika hårt under hela resan', False, 'Normalkraften beror på accelerationen, och den ändras under resan.')]),
      [S('Newtons andra lag: \\(F_{\\text{res}}=ma\\)', P('På dig verkar tyngdkraften \\(mg\\) nedåt och normalkraften '
                                                          '\\(F_N\\) från golvet uppåt.'), M('F_N-mg=ma\\quad\\Rightarrow\\quad F_N=m(g+a)')),
       S('Störst normalkraft när \\(a\\) är störst uppåt', P('Mellan 0 och 2 s är \\(a=1{,}5\\ \\mathrm{m/s^2}\\) uppåt, '
                                                             'så \\(F_N\\) är större än \\(mg\\). Då känner du dig tyngre.'))],
      'Golvet trycker hårdast mellan 0 och 2 s.', 'Åt vilket håll pekar accelerationen i de olika delarna av resan?', 2,
      fig_hiss(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('sprinterns avtagande acceleration', HAST,
      '<p>En sprinter startar från stillastående. Accelerationen är störst i starten och minskar sedan jämnt, som '
      'diagrammet visar.</p>{FIG}<p>Vilken fart har sprintern vid 3 s?</p>',
      Num(9.0, 'm/s', 0.09),
      [givet('\\(v_0=0\\). Accelerationen minskar jämnt från 6 m/s² till 0 under 3 s. Sökt: \\(v\\) vid 3 s.'),
       S('Hastighetsändringen är arean under grafen: triangelns area \\(\\dfrac{b\\cdot h}{2}\\)',
         M('\\Delta v=\\frac{3\\ \\mathrm s\\cdot6\\ \\mathrm{m/s^2}}{2}=9{,}0\\ \\mathrm{m/s}')),
       S('Farten vid 3 s', P('Sprintern startade från stillastående, så farten är 9,0 m/s. Efter 3 s är accelerationen 0, '
                             'och farten är sedan konstant.'))],
      'Sprintern har farten 9,0 m/s vid 3 s.', 'Vilken form har ytan under grafen?', 2, fig_sprinter(),
      formaga=('procedur',)),
    U('en bil som backar med positiv acceleration', TOLKA,
      '<p>En bil backar, alltså rör sig i negativ riktning. Diagrammet visar bilens acceleration.</p>{FIG}'
      '<p>Vad händer med bilens fart?</p>',
      Alt([('Farten minskar', True, 'Hastigheten är negativ och accelerationen positiv. De har olika tecken, så bilen '
                                    'bromsar.'),
           ('Farten ökar', False, 'Positiv acceleration betyder inte alltid ökande fart. Det beror på hur bilen rör sig.'),
           ('Farten är konstant', False, 'Då skulle accelerationen vara noll.'),
           ('Bilen byter genast riktning', False, 'Hastigheten ändras gradvis, med 2 m/s varje sekund. Bilen bromsar '
                                                  'först in.')]),
      [S('Jämför tecknen på \\(v\\) och \\(a\\)', P('Bilen backar, så hastigheten är negativ. Accelerationen är positiv.')),
       S('Olika tecken: farten minskar', P('Hastigheten ökar med 2 m/s varje sekund, till exempel från −6 m/s till −4 m/s. '
                                           'Det betyder att farten minskar. Om bilen fortsätter så länge stannar den och '
                                           'börjar sedan köra framåt.'))],
      'Farten minskar.', 'Har hastigheten och accelerationen samma tecken eller olika tecken?', 2, fig_backar(),
      raknare=False, formaga=('begrepp',)),
    U('farten efter två sekunders fritt fall', HAST,
      '<p>En sten släpps från en hög bro och faller fritt. Diagrammet visar stenens acceleration, där uppåt räknas '
      'positivt.</p>{FIG}<p>Vilken fart har stenen efter 2,0 s?</p>',
      Num(G * 2.0, 'm/s', 0.2),
      [givet('\\(v_0=0\\), \\(a=-g=-9{,}82\\ \\mathrm{m/s^2}\\) (formelsamlingen), \\(t=2{,}0\\) s. Sökt: farten.'),
       S('Hastighetsändringen är arean under grafen: \\(\\Delta v=a\\cdot t\\)',
         M('\\Delta v=-9{,}82\\ \\mathrm{m/s^2}\\cdot2{,}0\\ \\mathrm s\\approx-19{,}6\\ \\mathrm{m/s}')),
       S('Farten är hastighetens belopp', P('Minustecknet betyder att stenen rör sig nedåt. Farten är 19,6 m/s, ungefär '
                                            '71 km/h.'))],
      'Stenen har farten 19,6 m/s efter 2,0 s.', 'Arean mellan grafen och t-axeln ger hastighetsändringen.', 1,
      fig_fall(), formaga=('procedur',)),
]
