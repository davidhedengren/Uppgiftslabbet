"""Fy1, Strålningens växelverkan med materia (stralning_materia). Tio uppgifter, fem på nivå 1 och fem på nivå 2 (2026-12-07).

Området hade 34 kort på nivå 1–2, och halveringstjockleksuppgifterna var nästan alla samma mening med nya tal och utan
figur. Här finns sammanhang och representationer: rökdetektorns alfakälla, betakällan som mäter papperstjocklek, en
mätserie i en tabell, pilar genom papper, aluminium och bly, vilken strålning som inte är joniserande, halveringstjockleken
ur en graf, pulser bakom en betongvägg ur en graf, ett stapeldiagram med blyplattor, vatten jämfört med bly i en tabell och
tandläkarens blyförkläde.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'stralning_materia'
VARDESIFFROR = 2
SKARM = 'Skärmning och halveringstjocklek'
JON = 'Joniserande strålning och genomträngning'
GRA = '#4a5b6a'
GRON = '#2f7d4a'

HALV = 'Andel som passerar: \\(\\left(\\tfrac{1}{2}\\right)^{n}\\), där \\(n=\\dfrac{d}{d_{1/2}}\\)'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def pil(p, q, farg=INK, w=2.2, spets=9):
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def tal(v):
    return f'{v:g}'.replace('.', ',')


# ------------------------------------------------------------------ figurer
def fig_rok():
    ut = (f'<rect x="20" y="20" width="380" height="14" fill="#d9dee4"/>' + linje((20, 34), (400, 34), INK, 1.6)
          + text(390, 56, 'tak', 13, 'end', GRA, True)
          + f'<path d="M120 34 L300 34 L285 88 Q210 108 135 88 Z" fill="#f3f5f7" stroke="{INK}" stroke-width="1.6"/>'
          + f'<rect x="185" y="52" width="50" height="26" rx="4" fill="#fff" stroke="{GRA}" stroke-width="1.4"/>'
          + f'<circle cx="198" cy="65" r="5" fill="{ROD}"/>' + pil((205, 65), (226, 65), ROD, 1.4, 6)
          + linje((198, 72), (150, 150), GRA, 1) + text(150, 166, 'alfakälla', 13, fill=ROD, bold=True)
          + linje((250, 80), (300, 140), GRA, 1) + text(300, 156, 'rökdetektor', 13, fill=INK, bold=True))
    return svg(420, 185, 'En rökdetektor i taket. Inuti detektorns plasthölje sitter en liten alfakälla.', ut)


def fig_papper():
    ut = ''
    for x in (60, 360):
        ut += f'<circle cx="{x}" cy="120" r="22" fill="#c9d3dc" stroke="{INK}" stroke-width="1.6"/>'
    ut += (f'<rect x="60" y="116" width="300" height="8" fill="#f6efe0" stroke="#b8a27a" stroke-width="1"/>'
           + text(130, 108, 'papper', 13, fill=GRA, bold=True)
           + f'<rect x="190" y="30" width="40" height="26" rx="4" fill="{INK}"/>' + text(240, 48, 'strålkälla', 13, 'start', INK, True)
           + pil((210, 58), (210, 112), ROD, 1.8, 8) + pil((210, 128), (210, 180), ROD, 1.4, 8)
           + f'<rect x="185" y="184" width="50" height="22" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
           + text(245, 200, 'detektor', 13, 'start', INK, True) + pil((380, 160), (420 - 18, 160), GRA, 1.4, 7)
           + text(395, 180, 'papperet rör sig', 11, 'end', GRA))
    return svg(420, 220, 'Ett pappersark som rör sig mellan två valsar. Ovanför papperet sitter en strålkälla och under papperet en detektor.', ut)


def fig_pilar():
    ut = (f'<circle cx="40" cy="110" r="14" fill="{INK}"/>' + text(40, 145, 'källa', 12, fill=GRA, bold=True)
          + f'<rect x="130" y="30" width="5" height="160" fill="#f6efe0" stroke="#b8a27a"/>' + text(132, 210, 'papper', 12, fill=GRA, bold=True)
          + f'<rect x="210" y="30" width="16" height="160" fill="#d6dbe0" stroke="{GRA}"/>' + text(218, 210, 'aluminium', 12, fill=GRA, bold=True)
          + f'<rect x="300" y="30" width="44" height="160" fill="#8b949e" stroke="{INK}"/>' + text(322, 210, 'bly', 12, fill=GRA, bold=True)
          + pil((52, 101), (128, 60), ROD, 2.4) + text(92, 66, '1', 14, fill=ROD, bold=True)
          + pil((55, 110), (208, 110), BLA, 2.4) + text(120, 102, '2', 14, fill=BLA, bold=True)
          + pil((52, 115), (298, 170), GRON, 2.4) + pil((346, 181), (400, 193), GRON, 1.2, 7)
          + text(110, 148, '3', 14, fill=GRON, bold=True))
    return svg(420, 225, 'Tre pilar från en strålkälla. Pil 1 stoppas av papper, pil 2 passerar papperet men stoppas av aluminium och pil 3 passerar papper och aluminium och försvagas i bly.', ut)


def fig_stal():
    def extra(X, Y):
        return text(X(6.2), Y(0) + 38, 'd (cm)', 14, 'end') + text(X(0) + 8, Y(105) - 10, 'andel (%)', 14, 'start')
    return morkt(graf(420, 300, 0, 6.2, 0, 105, [(lambda x: 100 * 0.5 ** (x / 1.5), BLA)],
                      [(v, tal(v)) for v in (1, 2, 3, 4, 5, 6)] + [(v, '') for v in (0.5, 1.5, 2.5, 3.5, 4.5, 5.5)],
                      [(v, str(v)) for v in (25, 50, 75, 100)], xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Andelen gammastrålning som passerar en stålskiva som funktion av tjockleken. Kurvan börjar vid 100 procent och avtar.'))


def fig_betong():
    def extra(X, Y):
        return text(X(8.4), Y(0) + 38, 'd (cm)', 14, 'end') + text(X(0) + 8, Y(850) - 10, 'pulser/min', 14, 'start')
    return morkt(graf(420, 300, 0, 8.4, 0, 850, [(lambda x: 800 * 0.5 ** (x / 4), BLA)],
                      [(v, str(v)) for v in (2, 4, 6, 8)] + [(v, '') for v in (1, 3, 5, 7)],
                      [(v, str(v)) for v in (200, 400, 600, 800)], xnamn='', ynamn='', marg=(52, 30, 40, 50), extra=extra,
                      etikett='Antal pulser per minut bakom en betongvägg som funktion av väggens tjocklek. Kurvan börjar vid 800 pulser per minut och avtar.'))


def fig_staplar():
    x0, yb, sk = 70, 220, 0.28
    ut = linje((x0 - 10, yb), (400, yb), INK, 1.6) + linje((x0 - 10, yb), (x0 - 10, 20), INK, 1.6)
    for v in (200, 400, 600):
        y = yb - v * sk
        ut += linje((x0 - 10, y), (400, y), '#A29EA8', 1.2) + text(x0 - 16, y + 4, str(v), 12, 'end', GRA)
    for i, (n, v) in enumerate(((0, 640), (1, 320), (2, 160), (3, None))):
        x = x0 + 15 + i * 82
        if v:
            ut += f'<rect x="{x}" y="{yb - v * sk:.1f}" width="46" height="{v * sk:.1f}" fill="{BLA}"/>' + text(x + 23, yb - v * sk + 18, str(v), 12, fill='#fff', bold=True)
        else:
            ut += f'<rect x="{x}" y="{yb - 40}" width="46" height="40" fill="none" stroke="{GRA}" stroke-dasharray="5 4"/>' + text(x + 23, yb - 14, '?', 15, fill=ROD, bold=True)
        ut += text(x + 23, yb + 18, str(n), 13, fill=INK, bold=True)
    ut += text(230, yb + 38, 'antal blyplattor', 13, fill=GRA, bold=True) + text(x0 - 6, 14, 'pulser/min', 12, 'start', GRA, True)
    return svg(420, 270, 'Stapeldiagram över pulser per minut med noll, en, två och tre blyplattor. Värdena är 640, 320, 160 och okänt.', ut)


def fig_forklade():
    ut = (pil((30, 90), (150, 90), ROD, 5, 14) + text(80, 74, '100 %', 14, fill=ROD, bold=True)
          + f'<rect x="160" y="30" width="22" height="120" rx="4" fill="#5d6874" stroke="{INK}" stroke-width="1.4"/>'
          + text(171, 172, 'blyförkläde, 0,50 mm', 13, fill=INK, bold=True)
          + pil((192, 90), (320, 90), ROD, 2, 9) + text(260, 74, '25 %', 14, fill=ROD, bold=True)
          + text(390, 95, 'patient', 13, 'end', GRA, True))
    return svg(420, 190, 'Röntgenstrålning träffar ett blyförkläde som är 0,50 millimeter tjockt. 100 procent kommer in och 25 procent passerar.', ut)


MATSERIE = ('<table class="data"><tr><th>Mellan källan och detektorn</th><th>Pulser per minut</th></tr>'
            '<tr><td>ingenting</td><td>520</td></tr><tr><td>ett papper</td><td>515</td></tr>'
            '<tr><td>3 mm aluminium</td><td>510</td></tr><tr><td>2,0 cm bly</td><td>260</td></tr></table>')
HALVTAB = ('<table class="data"><tr><th>Material</th><th>Halveringstjocklek</th></tr>'
           '<tr><td>bly</td><td>1,2 cm</td></tr><tr><td>betong</td><td>6,0 cm</td></tr><tr><td>vatten</td><td>11 cm</td></tr></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('rökdetektorns alfakälla', JON,
      '<p>En vanlig rökdetektor innehåller en liten alfakälla.</p>{FIG}<p>Varför är det ofarligt att ha rökdetektorn i taket?</p>',
      Alt([('Alfastrålning är inte joniserande', False, 'Alfastrålning är tvärtom mycket joniserande. Den når bara inte ut.'),
           ('Alfastrålningen stoppas av detektorns hölje och av några centimeter luft', True, 'Alfapartiklarna har mycket kort räckvidd.'),
           ('Alfastrålningen går rakt igenom kroppen utan att påverka den', False, 'Alfastrålning har kortast räckvidd av alla strålslag. Den stoppas redan av ett papper.'),
           ('Källan sänder bara ut strålning när det brinner', False, 'En radioaktiv källa sönderfaller hela tiden, oberoende av rök.')]),
      [S('Alfastrålningens räckvidd', P('Alfapartiklar joniserar mycket och förlorar därför sin energi snabbt. '
                                        'De stoppas av ett papper, av huden eller av några centimeter luft.')),
       S('Höljet och luften räcker som skydd', P('Strålningen stannar inuti detektorn. Det är bara om alfakällan kommer in i kroppen som den blir farlig.'))],
      'Alfastrålningen stoppas av detektorns hölje och av några centimeter luft.', 'Hur långt når alfastrålning i luft?', 1,
      fig_rok(), formaga=('begrepp',)),
    U('betakällan som mäter papperets tjocklek', JON,
      '<p>I en pappersmaskin mäts papperets tjocklek med en strålkälla ovanför papperet och en detektor under. '
      'Blir papperet tjockare registrerar detektorn färre pulser.</p>{FIG}<p>Vilket strålslag passar bäst för mätningen?</p>',
      Alt([('Alfastrålning', False, 'Alfastrålningen stoppas helt av papperet. Detektorn skulle inte märka någon skillnad mellan tunt och tjockt papper.'),
           ('Gammastrålning', False, 'Gammastrålningen går nästan opåverkad genom papper. Skillnaden mellan tunt och tjockt papper blir för liten att mäta.'),
           ('Betastrålning', True, 'En del av betastrålningen stoppas av papperet. Hur stor del beror på tjockleken.'),
           ('Alla tre fungerar lika bra', False, 'Strålslagen har mycket olika räckvidd i papper.')]),
      [S('Mätningen kräver att en del av strålningen stoppas', P('Antalet pulser ska ändras när tjockleken ändras. Strålningen får varken stoppas helt eller gå rakt igenom.')),
       S('Jämför strålslagens räckvidd', P('Alfa stoppas helt av ett papper och gamma påverkas nästan inte. '
                                           'Beta har en räckvidd på några millimeter i papper, så antalet pulser beror tydligt på tjockleken.'))],
      'Betastrålning passar bäst.', 'Vad händer med alfa-, beta- och gammastrålning i ett papper?', 2,
      fig_papper(), formaga=('begrepp', 'resonemang')),
    U('strålslaget ur en mätserie', JON,
      '<p>Mira undersöker en strålkälla. Hon sätter olika material mellan källan och en detektor och mäter antalet pulser per minut. '
      'Bakgrundsstrålningen är försumbar.</p>' + MATSERIE + '<p>Vilket strålslag sänder källan ut?</p>',
      Alt([('Alfastrålning', False, 'Alfastrålning stoppas av papper. Då hade antalet pulser sjunkit kraftigt med papperet.'),
           ('Betastrålning', False, 'Betastrålning stoppas av några millimeter aluminium. Antalet pulser är nästan detsamma med aluminiet.'),
           ('Alfa- och betastrålning', False, 'Varken papperet eller aluminiet minskar antalet pulser märkbart.'),
           ('Gammastrålning', True, 'Strålningen passerar papper och aluminium nästan oförändrad men dämpas av bly.')]),
      [S('Papper och aluminium', P('Antalet pulser är nästan detsamma med papper (515) och med aluminium (510) som utan (520). '
                                    'Strålningen innehåller varken alfa, som stoppas av papper, eller beta, som stoppas av aluminium.')),
       S('Bly', P('Med 2,0 cm bly sjunker antalet till 260, ungefär hälften. Det är typiskt för gammastrålning.'))],
      'Källan sänder ut gammastrålning.', 'Vilket material minskar antalet pulser tydligt? Vilket strålslag klarar sig igenom papper och aluminium?', 2,
      None, formaga=('begrepp', 'resonemang')),
    U('pilarna genom papper, aluminium och bly', JON,
      '<p>Figuren visar hur tre strålslag tar sig igenom papper, aluminium och bly.</p>{FIG}<p>Vilken pil visar betastrålning?</p>',
      Alt([('Pil 1', False, 'Pil 1 stoppas redan av papperet. Det är alfastrålning.'),
           ('Pil 2', True, 'Pil 2 går igenom papperet men stoppas av aluminiet.'),
           ('Pil 3', False, 'Pil 3 går igenom aluminium och försvagas först i bly. Det är gammastrålning.'),
           ('Ingen av pilarna', False, 'De tre pilarna är alfa-, beta- och gammastrålning.')]),
      [S('Strålslagens räckvidd', P('Alfa stoppas av papper, beta av några millimeter aluminium och gamma dämpas av tjockt bly.')),
       S('Jämför med pilarna', P('Pil 2 passerar papperet och stoppas av aluminiet. Den visar betastrålning.'))],
      'Pil 2 visar betastrålning.', 'Vilket strålslag stoppas av aluminium men inte av papper?', 1,
      fig_pilar(), formaga=('begrepp',)),
    U('strålning som inte är joniserande', JON,
      '<p>Joniserande strålning kan slå loss elektroner från atomer. Vilken av strålningarna nedan är inte joniserande?</p>',
      Alt([('Röntgenstrålning', False, 'Röntgenfotonerna har tillräckligt hög energi för att jonisera.'),
           ('Gammastrålning', False, 'Gammafotonerna har mycket hög energi och är joniserande.'),
           ('Betastrålning', False, 'Snabba elektroner joniserar atomer längs sin väg.'),
           ('Synligt ljus', True, 'Fotonerna i synligt ljus har för låg energi för att slå loss elektroner ur atomer i kroppen.')]),
      [S('Joniserande strålning har hög energi', P('För att slå loss en elektron från en atom krävs en viss energi. Alfa, beta, gamma och röntgen har så hög energi.')),
       S('Synligt ljus har låg fotonenergi', P('Fotonerna i synligt ljus har för låg energi. De kan värma eller påverka ögats näthinna, men de joniserar inte.'))],
      'Synligt ljus är inte joniserande.', 'Vilken av strålningarna har lägst energi per partikel eller foton?', 1,
      None, formaga=('begrepp',)),
    U('halveringstjockleken ur en graf', SKARM,
      '<p>Grafen visar hur stor andel av en gammastrålning som passerar en stålskiva, beroende på skivans tjocklek.</p>{FIG}'
      '<p>Hur stor är halveringstjockleken i stål för strålningen?</p>',
      Num(1.5, 'cm', 1e-6),
      [givet('Grafen visar andelen som passerar som funktion av tjockleken \\(d\\). Sökt: halveringstjockleken \\(d_{1/2}\\).'),
       S('Halveringstjocklek: andelen som passerar är 50 %', P('Läs av vid vilken tjocklek kurvan har sjunkit till 50 %.'),
         M('d_{1/2}=1{,}5\\ \\text{cm}'), P('Kontroll: vid 3,0 cm har andelen halverats en gång till, till 25 %.'))],
      'Halveringstjockleken är 1,5 cm.', 'Vid vilken tjocklek passerar hälften av strålningen?', 1,
      fig_stal(), formaga=('procedur',)),
    U('pulser bakom en tjockare betongvägg', SKARM,
      '<p>En detektor mäter strålningen från en gammakälla bakom betongväggar av olika tjocklek. Grafen visar resultatet. '
      'Bakgrundsstrålningen är försumbar.</p>{FIG}<p>Hur många pulser per minut registreras bakom en 12 cm tjock betongvägg?</p>',
      Num(100, None, 1e-6),
      [givet('Utan vägg: 800 pulser per minut. Sökt: antalet pulser per minut bakom 12 cm betong.'),
       S('Halveringstjockleken ur grafen', P('Kurvan når 400 pulser per minut, hälften av 800, vid 4 cm.'), M('d_{1/2}=4\\ \\text{cm}')),
       S(HALV, M('n=\\dfrac{12\\ \\text{cm}}{4\\ \\text{cm}}=3'), M('800\\cdot\\left(\\tfrac{1}{2}\\right)^{3}=\\dfrac{800}{8}=100'))],
      'Bakom 12 cm betong registreras 100 pulser per minut.', 'Läs först av halveringstjockleken. Hur många halveringstjocklekar är 12 cm?', 2,
      fig_betong(), formaga=('procedur', 'modellering')),
    U('tre blyplattor i ett stapeldiagram', SKARM,
      '<p>Joel sätter blyplattor, en i taget, mellan en gammakälla och en detektor. Diagrammet visar antalet pulser per minut med '
      'noll, en och två plattor.</p>{FIG}<p>Hur många pulser per minut registreras med tre plattor?</p>',
      Num(80, None, 1e-6),
      [givet('0 plattor: 640, 1 platta: 320, 2 plattor: 160 pulser per minut. Sökt: antalet med 3 plattor.'),
       S('Varje platta halverar strålningen', P('Från 640 till 320 och från 320 till 160 halveras antalet. Varje platta är en halveringstjocklek.'),
         M('\\dfrac{160}{2}=80'))],
      'Med tre plattor registreras 80 pulser per minut.', 'Hur ändras antalet pulser för varje ny platta?', 1,
      fig_staplar(), formaga=('procedur',)),
    U('vatten i stället för bly', SKARM,
      '<p>Tabellen visar halveringstjockleken för en viss gammastrålning i tre material.</p>' + HALVTAB
      + '<p>Hur tjockt vattenlager skyddar lika bra som 4,8 cm bly?</p>',
      Num(44, 'cm', 1e-6),
      [givet('\\(d_{1/2}=1{,}2\\) cm i bly och \\(d_{1/2}=11\\) cm i vatten. Blyet är 4,8 cm. Sökt: vattenlagrets tjocklek.'),
       S('Antal halveringstjocklekar i blyet: \\(n=\\dfrac{d}{d_{1/2}}\\)', M('n=\\dfrac{4{,}8\\ \\text{cm}}{1{,}2\\ \\text{cm}}=4')),
       S('Samma skydd kräver lika många halveringstjocklekar vatten', M('d=4\\cdot11\\ \\text{cm}=44\\ \\text{cm}'))],
      'Det behövs 44 cm vatten.', 'Hur många halveringstjocklekar är 4,8 cm bly?', 2,
      None, formaga=('procedur', 'problemlösning')),
    U('tandläkarens blyförkläde', SKARM,
      '<p>Hos tandläkaren får patienten ett blyförkläde när tänderna röntgas. Förklädet innehåller ett 0,50 mm tjockt blyskikt '
      'och släpper igenom 25 % av röntgenstrålningen.</p>{FIG}<p>Hur stor är halveringstjockleken i bly för röntgenstrålningen?</p>',
      Num(0.25, 'mm', 1e-6),
      [givet('Blyskiktet är 0,50 mm, och 25 % passerar. Sökt: halveringstjockleken \\(d_{1/2}\\).'),
       S('25 % är två halveringar', M('100\\ \\% \\to 50\\ \\% \\to 25\\ \\%'), P('Blyskiktet är alltså två halveringstjocklekar tjockt.')),
       S('Halveringstjocklek: \\(d_{1/2}=\\dfrac{d}{n}\\)', M('d_{1/2}=\\dfrac{0{,}50\\ \\text{mm}}{2}=0{,}25\\ \\text{mm}'))],
      'Halveringstjockleken är 0,25 mm.', 'Hur många gånger halveras strålningen när 25 % passerar?', 2,
      fig_forklade(), formaga=('procedur',)),
]
