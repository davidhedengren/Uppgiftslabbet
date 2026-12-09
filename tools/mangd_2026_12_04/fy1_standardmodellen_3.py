"""Fy1, Standardmodellen (standardmodellen), tredje omgången. Åtta uppgifter, fem på nivå 1 och tre på nivå 2 (2026-12-09).

Området hade 45 kort på nivå 1–2. Läraren vill inte ha nivå 3 här. Nytt: laddningen hos en antiuppkvark, tauleptonens
massa jämförd med myonens, laddningen hos en kaon (u och anti-s), s-kvarkens generation i standardmodellens tabell,
varför toppkvarkar inte finns i vanlig materia, W-partikelns laddning vid betasönderfall, vilket grundämne en kärna med
20 uppkvarkar och 19 nedkvarkar är och vilka partiklar i en egenskapstabell som är leptoner. Kvarkarnas laddningar står
bara i facit, eftersom eleverna slår upp dem i formelsamlingen. Toppkvarkens uppgift har en tabell i stället för figur.
"""
from .figurer import BLA, INK, ROD, svg, text
from .fy1_standardmodellen_2 import GRA, fig_tabell, kula, tabell
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'standardmodellen'
VARDESIFFROR = 2
ELEM = 'Elementarpartiklar och kvarkar'
LADD = 'Kvarkarnas laddning'
LILA = '#7b3fa0'
GUL = '#d9a441'


# ------------------------------------------------------------------ figurer
def fig_antiupp():
    ut = kula(110, 92, 34, ROD, 'u', 22) + kula(290, 92, 34, '#e7a39d', 'ū', 22)
    ut += text(110, 158, 'uppkvark', 14, bold=True) + text(290, 158, 'antiuppkvark', 14, bold=True)
    ut += text(110, 180, 'laddning +⅔ e', 14, fill=GRA) + text(290, 180, 'laddning ?', 14, fill=GRA)
    return svg(400, 200, 'En uppkvark med laddningen plus två tredjedels e och dess antipartikel, antiuppkvarken, vars '
                         'laddning är markerad med ett frågetecken.', ut)


def fig_massor(myon, tau):
    w, l, r = 420, 104, 30
    X = lambda m: l + m / 2000 * (w - l - r)  # noqa: E731
    ut = ''
    for i, (namn, m, farg) in enumerate((('myon', myon, BLA), ('tauon', tau, LILA))):
        y = 42 + i * 56
        ut += f'<rect x="{l}" y="{y}" width="{X(m) - l:.1f}" height="30" rx="4" fill="{farg}"/>'
        ut += text(l - 10, y + 21, namn, 15, 'end', INK, True)
        ut += text(X(m) + 8, y + 21, f'{m:,}'.replace(',', ' '), 14, 'start', INK)
    ut += f'<line x1="{l}" y1="30" x2="{l}" y2="140" stroke="{INK}" stroke-width="1.6"/>'
    ut += text(w / 2 + 30, 166, 'massa (MeV/c²)', 14)
    return svg(w, 180, f'Stapeldiagram över massan: myonen {myon} MeV/c² och tauonen {tau} MeV/c².', ut)


def fig_kaon():
    ut = f'<circle cx="200" cy="96" r="78" fill="#f4f7fa" stroke="{GRA}" stroke-width="1.6"/>'
    ut += kula(160, 96, 28, ROD, 'u', 20) + kula(240, 96, 28, '#8fb3e0', 's̄', 20)
    ut += text(200, 196, 'kaon K', 14, bold=True)
    return svg(400, 210, 'En kaon ritad som en cirkel med en uppkvark och en anti-s-kvark.', ut)


def fig_beta():
    ut = ''
    ut += f'<line x1="60" y1="190" x2="180" y2="120" stroke="{INK}" stroke-width="2.4"/>'
    ut += f'<line x1="180" y1="120" x2="60" y2="40" stroke="{INK}" stroke-width="2.4"/>'
    ut += text(46, 204, 'd', 18, bold=True, fill=BLA) + text(46, 36, 'u', 18, bold=True, fill=ROD)
    pts = []
    import math
    for i in range(41):
        x = 180 + 130 * i / 40
        pts.append(f'{x:.1f},{120 + 7 * math.sin(i * math.pi / 2.5):.1f}')
    ut += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GUL}" stroke-width="2.6"/>'
    ut += text(245, 102, 'W', 18, bold=True, fill='#8a6410') + text(268, 102, '?', 16, 'start', '#8a6410', True)
    ut += f'<line x1="310" y1="120" x2="400" y2="50" stroke="{INK}" stroke-width="2.4"/>'
    ut += f'<line x1="310" y1="120" x2="400" y2="190" stroke="{INK}" stroke-width="2.4" stroke-dasharray="6 4"/>'
    ut += text(410, 46, 'e⁻', 18, 'start', bold=True) + text(410, 204, 'ν̄', 18, 'start', bold=True)
    ut += text(120, 140, 'tid →', 12, fill=GRA)
    return svg(460, 230, 'Beta-minus-sönderfall: en nedkvark blir en uppkvark och sänder ut en '
                         'W-partikel med okänd laddning, som blir en elektron och en antineutrino.', ut)


def fig_karna(n):
    import math
    ut = ''
    pos = [(0, 0)]
    for k in range(6):
        a = math.radians(60 * k)
        pos.append((26 * math.cos(a), 26 * math.sin(a)))
    for k in range(6):
        a = math.radians(60 * k + 30)
        pos.append((46 * math.cos(a), 46 * math.sin(a)))
    for x, y in pos[:n]:
        ut += f'<circle cx="{160 + x:.1f}" cy="{108 + y:.1f}" r="14" fill="#c9d3dd" stroke="#fff" stroke-width="1.5"/>'
    ut += text(320, 92, '20 uppkvarkar', 15, 'start', ROD, True) + text(320, 120, '19 nedkvarkar', 15, 'start', BLA, True)
    return svg(470, 210, f'En atomkärna med {n} kärnpartiklar ritade som grå kulor. Bredvid står att kärnan innehåller '
                         '20 uppkvarkar och 19 nedkvarkar.', ut)


# ------------------------------------------------------------------ uppgifter
MYON, TAU = 106, 1777

UPPG = [
    U('laddningen hos en antiuppkvark', LADD,
      '<p>Varje kvark har en antikvark med samma massa men motsatt laddning.</p>{FIG}'
      '<p>Vilken laddning har antiuppkvarken?</p>',
      Alt([('\\(-\\tfrac23e\\)', True, 'Antikvarken har motsatt laddning mot uppkvarken.'),
           ('\\(+\\tfrac23e\\)', False, 'Det är uppkvarkens laddning. Antipartikeln har motsatt tecken.'),
           ('\\(-\\tfrac13e\\)', False, 'Det är nedkvarkens laddning, inte antiuppkvarkens.'),
           ('\\(0\\)', False, 'Antikvarker är laddade, precis som kvarkarna.')]),
      [S('Uppkvarkens laddning', P('Uppkvarken har laddningen \\(+\\tfrac23e\\) (formelsamlingen).')),
       S('Antipartikeln har motsatt laddning', M('q_{\\bar u}=-\\left(+\\tfrac23e\\right)=-\\tfrac23e'))],
      'Antiuppkvarken har laddningen \\(-\\tfrac23e\\).', 'Vad ändras när man går från en partikel till dess antipartikel?',
      1, fig_antiupp(), raknare=False, formaga=('begrepp',)),
    U('tauleptonens massa', ELEM,
      f'<p>Myonen och tauonen är tyngre släktingar till elektronen. Myonens massa är {MYON} MeV/c², och tauonens massa är '
      f'1 777 MeV/c².</p>{{FIG}}<p>Hur många gånger större massa har tauonen än myonen?</p>',
      Num(TAU / MYON, None, 0.17),
      [S('Givet och sökt', P(f'\\(m_\\mu={MYON}\\) MeV/c², \\(m_\\tau=1\\,777\\) MeV/c². Sökt: kvoten \\(m_\\tau/m_\\mu\\).')),
       S('Kvot mellan massorna: \\(\\dfrac{m_\\tau}{m_\\mu}\\)', M(f'\\frac{{m_\\tau}}{{m_\\mu}}=\\frac{{1\\,777}}{{{MYON}}}'
                                                                 '\\approx16{,}8')),
       S('Tolka svaret', P('Enheten MeV/c² tar ut sig. Tauonen hör till generation 3 och är mycket tyngre än myonen i '
                           'generation 2.'))],
      'Tauonen har ungefär 17 gånger större massa än myonen.', 'Dividera den större massan med den mindre.', 1,
      fig_massor(MYON, TAU), formaga=('procedur',)),
    U('laddningen hos en kaon', LADD,
      '<p>Kaoner bildas när kosmisk strålning träffar atmosfären. En kaon består av en uppkvark och en anti-s-kvark.</p>'
      '{FIG}<p>Vilken laddning har kaonen?</p>',
      Alt([('\\(+e\\)', True, 'Uppkvarken ger \\(+\\tfrac23e\\) och anti-s-kvarken \\(+\\tfrac13e\\).'),
           ('\\(+\\tfrac13e\\)', False, 'Då har s-kvarkens laddning använts. En antikvark har motsatt laddning.'),
           ('\\(0\\)', False, 'En kvark och en antikvark tar bara ut varandra om de är av samma sort.'),
           ('\\(-e\\)', False, 'Både uppkvarken och anti-s-kvarken har positiv laddning.')]),
      [S('Laddningarna (formelsamlingen)', P('Uppkvarken har \\(+\\tfrac23e\\). s-kvarken har \\(-\\tfrac13e\\), så '
                                             'anti-s-kvarken har \\(+\\tfrac13e\\).')),
       S('Laddningen är summan av kvarkarnas laddningar', M('q=+\\tfrac23e+\\tfrac13e=+e'))],
      'Kaonen har laddningen \\(+e\\).', 'Vilken laddning har en antikvark jämfört med kvarken?', 1, fig_kaon(),
      raknare=False, formaga=('procedur',)),
    U('s-kvarkens generation', ELEM,
      '<p>s-kvarken upptäcktes i kosmisk strålning på 1940-talet. Figuren visar standardmodellens tolv materiepartiklar.</p>'
      '{FIG}<p>Vilken generation hör s-kvarken till?</p>',
      Alt([('Generation 2', True, 's står i andra kolumnen, tillsammans med c, myonen och myonneutrinon.'),
           ('Generation 1', False, 'Generation 1 har u, d, elektronen och elektronneutrinon.'),
           ('Generation 3', False, 'Generation 3 har t, b, tauonen och tauneutrinon.'),
           ('Ingen, eftersom den inte finns i vanlig materia', False,
            'Alla tolv materiepartiklar hör till en generation, även de som inte finns i vanlig materia.')]),
      [S('Läs i tabellen', P('Kolumnerna är generationerna. s står i den andra kolumnen.')),
       S('Vad generationerna betyder', P('Partiklarna i en senare generation liknar dem i generation 1 men är tyngre. '
                                         's-kvarken har samma laddning som nedkvarken, \\(-\\tfrac13e\\).'))],
      's-kvarken hör till generation 2.', 'Vad visar kolumnerna i tabellen?', 1, fig_tabell(), raknare=False,
      formaga=('begrepp',)),
    U('toppkvarken i vanlig materia', ELEM,
      '<p>Tabellen visar ungefärliga massor för tre kvarkar.</p>'
      + tabell(['Kvark', 'Massa (MeV/c²)'], [['uppkvark', '2'], ['nedkvark', '5'], ['toppkvark', '173 000']])
      + '<p>Toppkvarkar bildas vid de kraftigaste kollisionerna i acceleratorn LHC, men de finns inte i atomerna omkring oss. '
      'Varför?</p>',
      Alt([('De är mycket tunga och sönderfaller nästan direkt till lättare partiklar', True,
            'Tunga kvarkar sönderfaller snabbt. Kvar blir bara de lättaste, upp- och nedkvarkarna.'),
           ('De har ingen elektrisk laddning', False, 'Toppkvarken har laddningen \\(+\\tfrac23e\\), samma som uppkvarken.'),
           ('De påverkas inte av den starka kraften', False, 'Alla kvarker påverkas av den starka kraften.'),
           ('De är antipartiklar', False, 'Toppkvarken är en vanlig kvark. Den har en egen antipartikel, antitoppkvarken.')]),
      [S('Jämför massorna', P('Toppkvarken är ungefär 35 000 gånger tyngre än en nedkvark. Det krävs väldigt mycket energi '
                              'för att skapa den.')),
       S('Tunga partiklar sönderfaller', P('En toppkvark sönderfaller på mindre än \\(10^{-24}\\) s. Vanlig materia byggs '
                                           'därför bara av de lättaste kvarkarna, u och d.'))],
      'Toppkvarkar är mycket tunga och sönderfaller nästan direkt till lättare partiklar.',
      'Vad händer med tunga partiklar efter en stund?', 1, None, raknare=False, formaga=('begrepp',)),
    U('W-partikelns laddning vid betasönderfall', LADD,
      '<p>Vid beta-minus-sönderfall blir en nedkvark i en neutron till en uppkvark. Då sänds en W-partikel ut, som genast '
      'blir en elektron och en antineutrino.</p>{FIG}<p>Vilken laddning har W-partikeln?</p>',
      Alt([('\\(-e\\)', True, 'Laddningen bevaras: \\(-\\tfrac13e=+\\tfrac23e+q_W\\) ger \\(q_W=-e\\).'),
           ('\\(+e\\)', False, 'Kvarken blir mer positiv, så W-partikeln måste föra bort negativ laddning.'),
           ('\\(0\\)', False, 'Då skulle laddningen inte bevaras, eftersom kvarkens laddning ändras med \\(e\\).'),
           ('\\(-\\tfrac13e\\)', False, 'Det är nedkvarkens laddning, men den finns kvar som en uppkvark.')]),
      [S('Laddningen bevaras: \\(q_d=q_u+q_W\\)', P('Nedkvarken har \\(-\\tfrac13e\\) och uppkvarken \\(+\\tfrac23e\\) '
                                                    '(formelsamlingen).'), M('-\\tfrac13e=+\\tfrac23e+q_W')),
       S('Lös ut \\(q_W\\)', M('q_W=-\\tfrac13e-\\tfrac23e=-e'),
         P('Det stämmer med det W-partikeln blir till: elektronen har \\(-e\\) och antineutrinon 0.'))],
      'W-partikeln har laddningen \\(-e\\). Den kallas \\(\\mathrm W^-\\).', 'Laddningen före ska vara lika stor som '
      'laddningen efter.', 2, fig_beta(), raknare=False, formaga=('procedur', 'begrepp')),
    U('grundämnet ur antalet kvarkar', LADD,
      '<p>En atomkärna innehåller 20 uppkvarkar och 19 nedkvarkar.</p>{FIG}<p>Vilket grundämne är det?</p>',
      Alt([('Kväve', True, 'Kärnan har 7 protoner och 6 neutroner. Atomnummer 7 är kväve.'),
           ('Kol', False, 'Kol har 6 protoner. Här är det neutronerna som är 6.'),
           ('Syre', False, 'Syre har 8 protoner. Det ger 8 · 2 + 5 = 21 uppkvarkar med 13 kärnpartiklar.'),
           ('Bor', False, 'Bor har 5 protoner, men då blir det för få uppkvarkar.')]),
      [S('Kvarkarna i kärnpartiklarna', P('En proton är uud och en neutron är udd. Med \\(Z\\) protoner och \\(N\\) '
                                          'neutroner blir antalen:'), M('2Z+N=20\\qquad Z+2N=19')),
       S('Lös ekvationssystemet', P('Summan ger \\(3Z+3N=39\\), alltså \\(Z+N=13\\). Subtrahera från den första '
                                    'ekvationen:'), M('Z=20-13=7\\qquad N=6')),
       S('Atomnumret avgör grundämnet', P('\\(Z=7\\) är kväve. Kärnan är \\({}^{13}\\mathrm N\\).'))],
      'Kärnan har 7 protoner, så grundämnet är kväve.', 'Hur många uppkvarkar och nedkvarkar har en proton respektive en '
      'neutron?', 2, fig_karna(13), raknare=False, formaga=('procedur', 'problemlösning')),
    U('leptoner i en egenskapstabell', ELEM,
      '<p>Tabellen visar några egenskaper hos fyra partiklar P, Q, R och S.</p>'
      + tabell(['Partikel', 'Laddning', 'Påverkas av den starka kraften'],
               [['P', '\\(+e\\)', 'ja'], ['Q', '\\(-e\\)', 'nej'], ['R', '0', 'ja'], ['S', '0', 'nej']])
      + '<p>Vilka av partiklarna är leptoner?</p>',
      Alt([('Q och S', True, 'Leptoner påverkas inte av den starka kraften. Q kan vara en elektron och S en neutrino.'),
           ('P och R', False, 'Partiklar som påverkas av den starka kraften består av kvarkar, till exempel protoner och '
                              'neutroner.'),
           ('Bara Q', False, 'S är också en lepton. Neutriner är oladdade leptoner.'),
           ('R och S', False, 'Laddningen avgör inte. R påverkas av den starka kraften och kan vara en neutron.')]),
      [S('Vad skiljer leptoner från kvarkar?', P('Kvarkar, och partiklar som består av kvarkar, påverkas av den starka '
                                                 'kraften. Leptoner gör det inte.')),
       S('Läs i tabellen', P('Q och S påverkas inte av den starka kraften. Q liknar en elektron och S en neutrino. P '
                             'liknar en proton och R en neutron.'))],
      'Q och S är leptoner.', 'Vilken av egenskaperna i tabellen skiljer leptoner från kvarkar?', 2, None, raknare=False,
      formaga=('begrepp',)),
]
