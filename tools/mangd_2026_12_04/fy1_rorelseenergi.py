"""Fy1, Rörelseenergi och energiprincipen (rorelseenergi). Nio uppgifter, sju på träningsnivå 1 och två på nivå 2 (2026-12-08).

Området hade 17 kort på nivå 1, och de flesta var en insättning i \\(E_k=mv^2/2\\). Här finns andra delmoment och
representationer: en skateboardåkare i en ramp (figur), arbetet för att dra igång en kälke, rörelseenergin ur en
v–t-graf, vilket av fyra föremål som har störst rörelseenergi (tabell, flerval), en bil som kör dubbelt så fort,
en berg-och-dalbana (figur), energiförlusten när en kälke åker nedför en backe (stapeldiagram), hur högt en vagn
rullar upp för en backe och vilken graf som visar \\(E_k\\) mot farten (flerval).

Tyngdfaktorn g står inte i texten.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_blandat_energi import matt, pil
from .fy1_fjadrar import morkt, tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 5, None, 'rorelseenergi'
VARDESIFFROR = 2
G = 9.82
NB = '\u00a0'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
EKF = 'Rörelseenergi Ek = mv²/2'
EPR = 'Energiprincipen'
NETTO = 'Nettoarbete och energiförluster'

EK = 'Rörelseenergi: \\(E_k=\\dfrac{mv^2}{2}\\)'
LAGE = 'Lägesenergi: \\(E_p=mgh\\)'
ENP = 'Energiprincipen: \\(E_{p,A}+E_{k,A}=E_{p,B}+E_{k,B}\\)'
ARB = 'Arbete och rörelseenergi: \\(W=\\Delta E_k\\)'


def punkt(x, y, namn, dx, dy, anchor='middle'):
    return f'<circle cx="{x}" cy="{y}" r="5" fill="{ROD}"/>' + text(x + dx, y + dy, namn, 15, anchor, ROD, True)


# ------------------------------------------------------------------ figurer
def fig_ramp():
    bana = '<path d="M40 40 C 60 200, 120 210, 220 210 C 320 210, 380 200, 400 40" fill="none" stroke="' + INK + '" stroke-width="3"/>'
    inre = (bana + punkt(44, 60, 'A', 14, 4, 'start') + punkt(372, 150, 'B', -14, 5, 'end') + punkt(220, 210, 'C', 0, -14)
            + text(58, 40, f'Eₚ = 900{NB}J', 14, 'start', BLA, True) + text(352, 128, f'Eₚ = 400{NB}J', 14, 'end', BLA, True)
            + text(220, 238, f'Eₚ = 0{NB}J', 14, fill=BLA, bold=True))
    return svg(440, 250, 'En ramp formad som ett U. Punkten A ligger högt upp på vänster sida, där lägesenergin är 900 joule. '
               'Punkten B ligger halvvägs upp på höger sida, där lägesenergin är 400 joule. Punkten C ligger i botten, där lägesenergin är noll.', inre)


def fig_kalke():
    inre = (linje((20, 150), (420, 150), INK, 2) + '<rect x="200" y="112" width="100" height="22" rx="6" fill="#c99a5b" stroke="' + INK + '" stroke-width="1.6"/>'
            + '<path d="M196 140 L304 140 Q316 140 316 128" fill="none" stroke="' + INK + '" stroke-width="2.4"/>'
            + linje((316, 124), (400, 100), INK, 1.4) + f'<circle cx="406" cy="98" r="6" fill="{INK}"/>'
            + pil((200, 80), (280, 80), ROD) + text(240, 66, f'v = 2,0{NB}m/s', 14, fill=ROD, bold=True)
            + text(250, 178, f'm = 40{NB}kg', 14, fill=BLA, bold=True))
    return svg(440, 195, 'En kälke med massan 40 kilogram dras i ett rep. Kälken har fått farten 2,0 meter per sekund.', inre)


def fig_vt():
    def extra(X, Y):
        return (text(X(6.6), Y(0) + 40, 't (s)', 14, 'end') + text(X(0) + 8, Y(5) - 10, 'v (m/s)', 14, 'start'))
    return morkt(graf(420, 280, 0, 6.6, 0, 5, [(lambda t: 0.75 * t if t <= 6 else None, BLA)],
                      [(v, str(v)) for v in (1, 2, 3, 4, 5, 6)], [(v, str(v)) for v in (1, 2, 3, 4, 5)],
                      xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Farten v i meter per sekund som funktion av tiden t i sekunder. Grafen är en rät linje från origo '
                              'till 4,5 meter per sekund vid 6 sekunder. Vid 4 sekunder är farten 3 meter per sekund.'))


def fig_bana():
    bana = '<path d="M30 60 C 70 55, 90 60, 130 120 C 170 190, 200 205, 260 205 L 420 205" fill="none" stroke="' + INK + '" stroke-width="3"/>'
    vagn = f'<rect x="34" y="36" width="44" height="20" rx="4" fill="{ROD}"/><circle cx="44" cy="58" r="5" fill="{INK}"/><circle cx="68" cy="58" r="5" fill="{INK}"/>'
    inre = (bana + vagn + linje((30, 205), (260, 205), '#c9d3dc', 1.2, '5 4') + matt(20, 62, 205, '')
            + text(30, 140, f'20{NB}m', 14, 'start', INK, True) + text(340, 228, 'botten', 13, fill=GRA, bold=True)
            + text(56, 26, 'start', 13, fill=GRA, bold=True))
    return svg(440, 240, 'En berg-och-dalbana. Vagnen startar uppe på toppen och rullar ned till botten, som ligger 20 meter lägre.', inre)


def fig_staplar():
    bas = 190
    s = 0.11  # pixlar per joule
    inre = (linje((60, bas), (400, bas), INK, 1.6)
            + f'<rect x="100" y="{bas - 1200 * s}" width="70" height="{1200 * s}" fill="{BLA}"/>'
            + text(135, bas - 1200 * s - 8, f'1200{NB}J', 14, fill=BLA, bold=True)
            + text(135, bas + 20, 'minskning av Eₚ', 13, fill=INK, bold=True)
            + f'<rect x="270" y="{bas - 900 * s}" width="70" height="{900 * s}" fill="{GRON}"/>'
            + text(305, bas - 900 * s - 8, f'900{NB}J', 14, fill=GRON, bold=True)
            + text(305, bas + 20, 'ökning av Eₖ', 13, fill=INK, bold=True))
    return svg(440, 220, 'Ett stapeldiagram. Kälkens lägesenergi minskar med 1200 joule och dess rörelseenergi ökar med 900 joule.', inre)


def fig_backe():
    inre = ('<path d="M20 190 L 220 190 L 400 70 L 420 70" fill="none" stroke="' + INK + '" stroke-width="3"/>'
            + f'<rect x="60" y="164" width="50" height="20" rx="4" fill="{BLA}"/><circle cx="72" cy="186" r="5" fill="{INK}"/><circle cx="98" cy="186" r="5" fill="{INK}"/>'
            + pil((118, 170), (180, 170), ROD) + text(150, 156, f'Eₖ = 18{NB}J', 14, fill=ROD, bold=True)
            + linje((220, 190), (400, 190), '#c9d3dc', 1.2, '5 4') + linje((330, 117), (420, 117), '#c9d3dc', 1.2, '5 4')
            + text(85, 215, f'm = 1,5{NB}kg', 14, fill=BLA, bold=True)
            + linje((410, 117), (410, 190), GRA, 1.2) + linje((405, 117), (415, 117), GRA, 1.2) + linje((405, 190), (415, 190), GRA, 1.2)
            + text(402, 160, 'h = ?', 14, 'end', INK, True))
    return svg(440, 230, 'En vagn med massan 1,5 kilogram rullar på plan mark med rörelseenergin 18 joule mot en backe. '
               'Den höjd vagnen når upp till i backen är okänd.', inre)


def fig_fyra():
    kurvor = [('A', lambda v: v), ('B', lambda v: v * v), ('C', lambda v: 1 - v), ('D', lambda v: 0.6)]
    ut = ''
    for i, (n, f) in enumerate(kurvor):
        x0, y0, b, h = 20 + 106 * i, 150, 80, 100
        ut += linje((x0, y0), (x0 + b + 6, y0), INK, 1.4) + linje((x0, y0), (x0, y0 - h - 6), INK, 1.4)
        pts = ' '.join(f'{x0 + b * k / 40:.1f},{y0 - h * 0.92 * f(k / 40):.1f}' for k in range(41))
        ut += f'<polyline points="{pts}" fill="none" stroke="{BLA}" stroke-width="2.4"/>'
        ut += text(x0 + 4, y0 - h - 10, 'Eₖ', 12, 'start', GRA, True) + text(x0 + b + 4, y0 + 16, 'v', 13, 'end', GRA, True)
        ut += text(x0 + b / 2, y0 + 38, n, 15, fill=INK, bold=True)
    return svg(440, 200, 'Fyra grafer A till D med rörelseenergin mot farten. A: en rät linje genom origo. B: en kurva genom origo som blir allt brantare. '
               'C: en rät linje som minskar. D: en vågrät linje.', ut)


# ------------------------------------------------------------------ uppgifter
OBJ = [('En fotboll', 0.43, 25), ('En springande katt', 4.0, 8.0), ('En tennisboll', 0.058, 50), ('En promenerande person', 70, 1.5)]
EKS = [m * v ** 2 / 2 for _, m, v in OBJ]
assert max(range(4), key=lambda i: EKS[i]) == 0


def tal(x):
    return f'{x:g}'.replace('.', ',')


UPPG = [
    U('skateboardåkaren i rampen', EPR,
      '<p>En skateboardåkare åker fram och tillbaka i en ramp. I punkten A står åkaren still ett ögonblick. '
      'Figuren visar åkarens lägesenergi i tre punkter. Bortse från friktion och luftmotstånd.</p>{FIG}'
      '<p>Hur stor rörelseenergi har åkaren i punkten B?</p>',
      Num(500, 'J', 1e-9),
      [givet('I A: \\(E_p=900\\) J och \\(E_k=0\\). I B: \\(E_p=400\\) J. Sökt: rörelseenergin \\(E_k\\) i B.'),
       S(ENP, P('Utan friktion är den totala energin densamma i alla punkter.'),
         M('900\\ \\text{J}+0=400\\ \\text{J}+E_{k,B}'), M('E_{k,B}=900\\ \\text{J}-400\\ \\text{J}=500\\ \\text{J}'))],
      'Åkaren har rörelseenergin 500 J i punkten B.', 'Hur stor är den totala energin i A? Den är densamma i B.', 1,
      fig_ramp(), formaga=('procedur', 'begrepp')),
    U('arbetet för att dra igång en kälke', NETTO,
      '<p>Sara drar sin lillebror på en kälke. Kälken och lillebror har tillsammans massan 40 kg. Kälken startar från stillastående '
      'och får farten 2,0 m/s. Bortse från friktion.</p>{FIG}<p>Hur stort arbete har Sara uträttat på kälken?</p>',
      Num(80, 'J', 1e-9),
      [givet('\\(m=40\\) kg, \\(v_0=0\\), \\(v=2{,}0\\) m/s. Sökt: arbetet \\(W\\).'),
       S(ARB, P('Utan friktion blir allt arbete rörelseenergi hos kälken.'),
         M('W=\\dfrac{mv^2}{2}-0=\\dfrac{40\\ \\text{kg}\\cdot(2{,}0\\ \\text{m/s})^2}{2}=80\\ \\text{J}'))],
      'Sara har uträttat arbetet 80 J.', 'Arbetet blir kälkens rörelseenergi.', 1,
      fig_kalke(), formaga=('procedur',)),
    U('rörelseenergin ur en v–t-graf', EKF,
      '<p>En radiostyrd bil med massan 2,0 kg kör rakt fram. Grafen visar bilens fart som funktion av tiden.</p>{FIG}'
      '<p>Hur stor rörelseenergi har bilen vid tiden 4,0 s?</p>',
      Num(9.0, 'J', 1e-9),
      [givet('\\(m=2{,}0\\) kg. Ur grafen: \\(v=3{,}0\\) m/s vid \\(t=4{,}0\\) s. Sökt: rörelseenergin \\(E_k\\).'),
       S(EK, M('E_k=\\dfrac{2{,}0\\ \\text{kg}\\cdot(3{,}0\\ \\text{m/s})^2}{2}=9{,}0\\ \\text{J}'))],
      'Bilen har rörelseenergin 9,0 J vid 4,0 s.', 'Läs av farten vid 4,0 s i grafen.', 1,
      fig_vt(), formaga=('procedur',)),
    U('vilket föremål som har störst rörelseenergi', EKF,
      '<p>Tabellen visar massan och farten för fyra föremål.</p>'
      + tabell(['Föremål', 'Massa (kg)', 'Fart (m/s)'], [['Fotboll', '0,43', '25'], ['Springande katt', '4,0', '8,0'], ['Tennisboll', '0,058', '50'], ['Promenerande person', '70', '1,5']])
      + '<p>Vilket av föremålen har störst rörelseenergi?</p>',
      Alt([('En springande katt', False, f'Katten har {tal(round(EKS[1]))}\u00a0J. Det är nästan lika mycket som fotbollen, men lite mindre.'),
           ('En fotboll', True, f'Fotbollen har {tal(round(EKS[0]))}\u00a0J, mest av de fyra. Den höga farten väger tyngst, eftersom farten är i kvadrat.'),
           ('En tennisboll', False, f'Tennisbollen har högst fart men liten massa. Den har {tal(round(EKS[2]))}\u00a0J.'),
           ('En promenerande person', False, f'Personen har störst massa men låg fart. Det ger bara {tal(round(EKS[3]))}\u00a0J.')]),
      [S(EK, P('Räkna ut rörelseenergin för varje föremål.')),
       S('Jämför', M('E_\\text{fotboll}=\\dfrac{0{,}43\\cdot25^2}{2}\\ \\text{J}\\approx134\\ \\text{J}'),
         M('E_\\text{katt}=\\dfrac{4{,}0\\cdot8{,}0^2}{2}\\ \\text{J}=128\\ \\text{J}'),
         M('E_\\text{tennisboll}=\\dfrac{0{,}058\\cdot50^2}{2}\\ \\text{J}\\approx73\\ \\text{J}'),
         M('E_\\text{person}=\\dfrac{70\\cdot1{,}5^2}{2}\\ \\text{J}\\approx79\\ \\text{J}'))],
      'Fotbollen har störst rörelseenergi, ungefär 134 J.', 'Räkna ut mv²/2 för varje föremål.', 2,
      formaga=('procedur', 'begrepp')),
    U('bilen som kör dubbelt så fort', EKF,
      '<p>En bil som kör i 50 km/h har rörelseenergin 120 kJ. Sedan kör bilen i 100 km/h.</p>'
      '<p>Hur stor rörelseenergi har bilen i 100 km/h?</p>',
      Num(480, 'kJ', 1e-9),
      [givet('\\(E_{k,1}=120\\) kJ vid 50 km/h. Ny fart 100 km/h, alltså dubbelt så hög. Sökt: \\(E_{k,2}\\).'),
       S(EK, P('Rörelseenergin är proportionell mot farten i kvadrat. Dubbla farten ger \\(2^2=4\\) gånger så stor rörelseenergi.'),
         M('E_{k,2}=4\\cdot120\\ \\text{kJ}=480\\ \\text{kJ}'))],
      'Bilen har rörelseenergin 480 kJ i 100 km/h.', 'Hur många gånger högre är farten? Farten står i kvadrat i formeln.', 1,
      formaga=('begrepp',)),
    U('berg-och-dalbanan', EPR,
      '<p>En vagn i en berg-och-dalbana har massan 500 kg. Vagnen startar nästan stilla på toppen och rullar ned till botten, '
      'som ligger 20 m lägre. Bortse från friktion och luftmotstånd.</p>{FIG}<p>Hur stor rörelseenergi har vagnen i botten?</p>',
      Num(500 * G * 20, 'J', 500),
      [givet('\\(m=500\\) kg, \\(h=20\\) m, \\(E_k=0\\) på toppen. Sökt: rörelseenergin \\(E_k\\) i botten.'),
       S(LAGE, P('Hela lägesenergin blir rörelseenergi på vägen ned.'),
         M('E_k=mgh=500\\ \\text{kg}\\cdot9{,}82\\ \\text{N/kg}\\cdot20\\ \\text{m}'), M('E_k\\approx98\\ \\text{kJ}=9{,}8\\cdot10^{4}\\ \\text{J}'))],
      'Vagnen har rörelseenergin ungefär 98 kJ i botten.', 'Vilken energi omvandlas till rörelseenergi när vagnen rullar ned?', 1,
      fig_bana(), formaga=('procedur',)),
    U('kälken som åker nedför en backe', NETTO,
      '<p>En kälke åker nedför en backe. Under åkningen minskar kälkens lägesenergi med 1200 J, och rörelseenergin ökar med 900 J.</p>{FIG}'
      '<p>Hur mycket energi har omvandlats till inre energi genom friktionen?</p>',
      Num(300, 'J', 1e-9),
      [givet('\\(\\Delta E_p=-1200\\) J, \\(\\Delta E_k=+900\\) J. Sökt: energin \\(E_\\text{inre}\\) som blir inre energi.'),
       S('Energiprincipen: \\(|\\Delta E_p|=\\Delta E_k+E_\\text{inre}\\)', P('Den lägesenergi som inte blir rörelseenergi har blivit inre energi.'),
         M('E_\\text{inre}=1200\\ \\text{J}-900\\ \\text{J}=300\\ \\text{J}'))],
      'Energin 300 J har omvandlats till inre energi.', 'Vart har den lägesenergi tagit vägen som inte blev rörelseenergi?', 1,
      fig_staplar(), formaga=('begrepp', 'procedur')),
    U('hur högt vagnen rullar upp i backen', EPR,
      '<p>En vagn med massan 1,5 kg rullar på plan mark med rörelseenergin 18 J. Vagnen rullar upp för en backe tills den stannar. '
      'Bortse från friktion.</p>{FIG}<p>Hur högt upp kommer vagnen?</p>',
      Num(18 / (1.5 * G), 'm', 0.05),
      [givet('\\(m=1{,}5\\) kg, \\(E_k=18\\) J nedanför backen. Sökt: höjden \\(h\\) där vagnen stannar.'),
       S(LAGE + ' och energiprincipen', P('När vagnen stannar har all rörelseenergi blivit lägesenergi.'),
         M('mgh=18\\ \\text{J}'), M('h=\\dfrac{18\\ \\text{J}}{1{,}5\\ \\text{kg}\\cdot9{,}82\\ \\text{N/kg}}\\approx1{,}2\\ \\text{m}'))],
      'Vagnen kommer ungefär 1,2 m upp.', 'När vagnen stannar har all rörelseenergi blivit lägesenergi.', 2,
      fig_backe(), formaga=('procedur',)),
    U('grafen för rörelseenergi mot fart', EKF,
      '<p>Graferna A–D visar fyra förslag på hur rörelseenergin \\(E_k\\) hos en boll beror på bollens fart \\(v\\).</p>{FIG}'
      '<p>Vilken graf visar sambandet rätt?</p>',
      Alt([('Graf A', False, 'En rät linje skulle betyda att dubbla farten ger dubbla rörelseenergin. Men farten står i kvadrat.'),
           ('Graf C', False, 'Rörelseenergin ökar när farten ökar, den minskar inte.'),
           ('Graf B', True, 'Rörelseenergin är proportionell mot \\(v^2\\). Grafen går genom origo och blir allt brantare.'),
           ('Graf D', False, 'Rörelseenergin beror på farten. En boll som står still har ingen rörelseenergi.')]),
      [S(EK, P('Massan är densamma, så \\(E_k\\) är proportionell mot \\(v^2\\).')),
       S('Formen på grafen', P('När farten är noll är rörelseenergin noll, så grafen går genom origo. Dubbla farten ger fyra gånger så stor energi, '
                                 'så grafen blir allt brantare. Det stämmer bara för graf B.'))],
      'Graf B visar sambandet rätt.', 'Vad händer med rörelseenergin när farten fördubblas?', 1,
      fig_fyra(), formaga=('begrepp',)),
]
