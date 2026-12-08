"""Fy1, Standardmodellen (standardmodellen), andra omgången. Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 35 kort på nivå 1–2. Läraren vill inte ha nivå 3 här. Nytt är gluonerna i en proton (figur), standardmodellens
tabell (figur), higgsbosonen, neutriner från solen, antiväte, laddningen hos lambdapartikeln, myonen som lepton, en baryon
med en s-kvark, en tabell med en reaktion som bryter mot laddningens bevarande och antalet kvarkar i en vattenmolekyl.
Kvarkarnas laddningar står bara i facit, eftersom eleverna slår upp dem i formelsamlingen.
"""
from .figurer import BLA, GRON, INK, ROD, svg, text
from .hjalp import Alt, Antal, M, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'standardmodellen'
VARDESIFFROR = 2
ELEM = 'Elementarpartiklar och kvarkar'
LADD = 'Kvarkarnas laddning'
GRA = '#4a5b6a'
GUL = '#d9a441'


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def kula(x, y, r, farg, tecken='', size=14):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{farg}" stroke="#fff" stroke-width="1.5"/>' + (
        text(x, y + size / 3, tecken, size, fill='#fff', bold=True) if tecken else '')


def fjader(p, q, varv=5, amp=6, farg=GUL, kant=22):
    """Sicksacklinje mellan två punkter (en gluon ritad som fjäder)."""
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    p = (p[0] + kant * ux, p[1] + kant * uy)
    q = (q[0] - kant * ux, q[1] - kant * uy)
    dx, dy = q[0] - p[0], q[1] - p[1]
    nx, ny = -uy, ux
    pts = [p]
    n = 2 * varv
    for i in range(1, n):
        t = i / n
        s = amp if i % 2 else -amp
        pts.append((p[0] + dx * t + nx * s, p[1] + dy * t + ny * s))
    pts.append(q)
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polyline points="{d}" fill="none" stroke="{farg}" stroke-width="2.6" stroke-linejoin="round"/>'


# ------------------------------------------------------------------ figurer
def fig_gluoner():
    cx, cy = 150, 118
    a, b, c = (cx, cy - 52), (cx - 48, cy + 32), (cx + 48, cy + 32)
    ut = f'<circle cx="{cx}" cy="{cy}" r="92" fill="#f4f7fa" stroke="{GRA}" stroke-width="1.6"/>'
    ut += fjader(a, b) + fjader(b, c) + fjader(c, a)
    ut += kula(*a, 20, ROD, 'u', 16) + kula(*b, 20, ROD, 'u', 16) + kula(*c, 20, BLA, 'd', 16)
    ut += text(cx, 232, 'proton', 14, 'middle', INK, True)
    ut += (f'<line x1="{cx + 6}" y1="{cy + 38}" x2="246" y2="212" stroke="{INK}" stroke-width="1.3"/>'
           + text(250, 220, '?', 18, 'start', INK, True))
    return svg(300, 244, 'En proton ritad som en cirkel med två uppkvarkar och en nedkvark. Kvarkarna är förbundna med '
                         'tre fjädrar, och en av fjädrarna är markerad med ett frågetecken.', ut)


def fig_tabell():
    x0, y0, bw, bh, gap = 104, 46, 62, 46, 8
    farger = {0: '#7b3fa0', 1: '#7b3fa0', 2: GRON, 3: GRON}
    sym = [['u', 'c', 't'], ['d', 's', 'b'], ['e', 'μ', 'τ'], [('ν', 'e'), ('ν', 'μ'), ('ν', 'τ')]]
    ut = ''
    for k in range(3):
        ut += text(x0 + k * (bw + gap) + bw / 2, y0 - 12, str(k + 1), 14, 'middle', INK, True)
    ut += text(x0 + 1.5 * bw + gap, y0 - 32, 'generation', 13, 'middle', GRA, True)
    for r, rad in enumerate(sym):
        y = y0 + r * (bh + gap)
        for k, s in enumerate(rad):
            x = x0 + k * (bw + gap)
            ut += (f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="#fff" stroke="{farger[r]}" '
                   f'stroke-width="2"/>')
            if isinstance(s, tuple):
                ut += (f'<text x="{x + bw / 2 - 4}" y="{y + 30}" font-family="Arial,sans-serif" font-size="20" '
                       f'font-weight="700" text-anchor="middle" fill="{INK}">{s[0]}<tspan font-size="13" dy="5">{s[1]}'
                       f'</tspan></text>')
            else:
                ut += text(x + bw / 2, y + 30, s, 20, 'middle', INK, True)
    ym_k = y0 + bh + gap / 2
    ym_l = y0 + 3 * bh + 2.5 * gap
    ut += text(x0 - 14, ym_k + 5, 'kvarkar', 14, 'end', '#7b3fa0', True)
    ut += text(x0 - 14, ym_l + 5, 'leptoner', 14, 'end', GRON, True)
    return svg(330, 260, 'Standardmodellens tolv materiepartiklar i en tabell med tre kolumner, generation 1, 2 och 3. '
                         'Kvarkar: u, c, t och d, s, b. Leptoner: e, myon, tau och de tre neutrinerna.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    return [
    U('gluonerna i en proton', ELEM,
      '<p>Figuren visar en proton. Kvarkarna hålls ihop av kraftförmedlande partiklar, som här är ritade som fjädrar.</p>'
      '{FIG}<p>Vad kallas de kraftförmedlande partiklarna?</p>',
      Alt([('Gluoner', True, 'Gluonerna förmedlar den starka kraften, som håller ihop kvarkarna.'),
           ('Fotoner', False, 'Fotoner förmedlar den elektromagnetiska kraften. Den skulle trycka isär de två positiva uppkvarkarna.'),
           ('W- och Z-bosoner', False, 'De förmedlar den svaga kraften, som gör att kärnor kan sönderfalla.'),
           ('Elektroner', False, 'Elektroner är leptoner och finns utanför kärnan. De förmedlar ingen kraft.')]),
      [S('Vilken kraft håller ihop kvarkarna?', P('Två av kvarkarna är uppkvarkar med positiv laddning, som stöter bort '
         'varandra. Det som ändå håller ihop dem är den starka kraften.')),
       S('Den starka kraftens partikel', P('Den starka kraften förmedlas av gluoner. Namnet kommer från engelskans '
         '<em>glue</em>, lim.'))],
      'Kvarkarna hålls ihop av gluoner.', 'Vilken av de fyra krafterna håller ihop kvarkarna?', 1,
      fig_gluoner(), raknare=False, formaga=('begrepp',)),
    U('partiklarna i vanlig materia', ELEM,
      '<p>Figuren visar standardmodellens tolv materiepartiklar, ordnade i tre generationer.</p>{FIG}'
      '<p>Vilka av partiklarna bygger upp atomerna i allt omkring oss?</p>',
      Alt([('Uppkvarkar, nedkvarkar och elektroner', True,
            'Protoner och neutroner består av u och d, och runt kärnan finns elektroner. Alla finns i generation 1.'),
           ('Alla tolv partiklarna i figuren', False,
            'Partiklarna i generation 2 och 3 är tyngre och sönderfaller snabbt. De bildas bara vid kollisioner med hög energi.'),
           ('Protoner, neutroner och elektroner', False,
            'Protoner och neutroner finns inte i tabellen. De är inga elementarpartiklar, eftersom de består av kvarkar.'),
           ('Uppkvarkar, nedkvarkar och neutriner', False,
            'Neutriner finns inte i atomerna. Det som kretsar runt kärnan är elektroner.')]),
      [S('Vad atomerna består av', P('En atom har en kärna av protoner och neutroner och elektroner runt kärnan.')),
       S('Från atomer till elementarpartiklar', P('En proton är uud och en neutron är udd. Atomerna består alltså av '
         'uppkvarkar, nedkvarkar och elektroner, som alla finns i generation 1.'))],
      'Atomerna består av uppkvarkar, nedkvarkar och elektroner.', 'Vilka kvarkar finns i protoner och neutroner?', 1,
      fig_tabell(), raknare=False, formaga=('begrepp',)),
    U('higgsbosonen', ELEM,
      '<p>År 2012 hittade forskare vid CERN i Genève higgsbosonen. Det var den sista partikeln i standardmodellen som ingen '
      'hade observerat. Partikeln hör ihop med higgsfältet, som finns överallt.</p>'
      '<p>Vad förklarar higgsfältet?</p>',
      Alt([('Varför elementarpartiklarna har massa', True, 'Partiklar som växelverkar med higgsfältet får massa.'),
           ('Varför kvarkarna hålls ihop i protonen', False, 'Det gör den starka kraften, som förmedlas av gluoner.'),
           ('Varför vissa atomkärnor sönderfaller', False, 'Det förklaras av den svaga och den starka kraften.'),
           ('Varför ljus böjs av när det passerar nära solen', False,
            'Det förklaras av gravitationen i allmänna relativitetsteorin. Gravitationen ingår inte i standardmodellen.')]),
      [S('Higgsfältet ger massa', P('Kvarkarna, elektronerna och W- och Z-bosonerna får sin massa genom att växelverka med '
         'higgsfältet. Higgsbosonen är en krusning i fältet, och den visade att fältet finns.')),
       S('Protonens massa', P('Kvarkarnas massa är bara någon procent av protonens massa. Resten kommer från energin i den '
         'starka kraften mellan kvarkarna.'))],
      'Higgsfältet förklarar varför elementarpartiklarna har massa.', 'Vad saknade standardmodellen en förklaring till?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('neutriner från solen', ELEM,
      '<p>Fusionen i solen ger enorma mängder neutriner. Varje sekund går ungefär 65 miljarder neutriner från solen genom '
      'varje kvadratcentimeter av din kropp. Ändå märker du ingenting.</p><p>Varför?</p>',
      Alt([('Neutriner är oladdade och påverkas nästan bara av den svaga kraften, så de går rakt igenom', True,
            'En neutrino kan gå genom hela jorden utan att stöta i något.'),
           ('Jordens atmosfär stoppar nästan alla neutriner', False,
            'Neutrinerna går rakt igenom hela jorden. De kommer upp genom marken även på natten.'),
           ('Neutrinerna rör sig så långsamt att de inte hinner fram', False, 'Neutriner rör sig nästan med ljusets fart.'),
           ('Neutrinerna sönderfaller innan de når jorden', False, 'Neutriner sönderfaller inte. De når jorden efter drygt åtta minuter.')]),
      [S('Neutrinons egenskaper', P('Neutrinon är en lepton utan laddning och med mycket liten massa. Den påverkas inte av '
         'den elektromagnetiska kraften eller den starka kraften.')),
       S('Därför märks den inte', P('Neutrinon växelverkar bara genom den svaga kraften, som har mycket kort räckvidd. '
         'Nästan alla neutriner går därför rakt igenom kroppen och hela jorden.'))],
      'Neutrinerna är oladdade och påverkas nästan bara av den svaga kraften, så de går rakt igenom kroppen.',
      'Vilken laddning har en neutrino?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('antiväte', ELEM,
      '<p>Vid CERN har forskare tillverkat antiväte, alltså väteatomer av antimateria.</p>'
      '<p>Vad består en antiväteatom av?</p>',
      Alt([('En antiproton och en positron', True, 'Både kärnan och partikeln runt den är utbytta mot sina antipartiklar.'),
           ('En proton och en positron', False, 'Kärnan måste också vara av antimateria, alltså en antiproton.'),
           ('En antiproton och en elektron', False, 'Elektronen är vanlig materia. Dess antipartikel är positronen.'),
           ('En antineutron och en positron', False, 'Vätets kärna är en proton, så antivätets kärna är en antiproton.')]),
      [S('Vanligt väte', P('En väteatom består av en proton och en elektron.')),
       S('Byt varje partikel mot sin antipartikel', P('Protonens antipartikel är antiprotonen, med laddningen \\(-e\\). '
         'Elektronens antipartikel är positronen, med laddningen \\(+e\\). Antiväteatomen är alltså också oladdad.'))],
      'En antiväteatom består av en antiproton och en positron.', 'Vad består en vanlig väteatom av?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('laddningen hos lambdapartikeln', LADD,
      '<p>Lambdapartikeln är en baryon som består av en uppkvark, en nedkvark och en s-kvark.</p>'
      '<p>Vilken laddning har lambdapartikeln?</p>',
      Antal(0, 'e'),
      [S('Kvarkarnas laddningar', P('Uppkvarken har laddningen \\(+\\tfrac23e\\). Nedkvarken och s-kvarken har båda '
         'laddningen \\(-\\tfrac13e\\).')),
       S('Addera laddningarna', M('Q=+\\tfrac23e-\\tfrac13e-\\tfrac13e'), M('Q=0'))],
      'Lambdapartikeln har laddningen 0.', 'Slå upp kvarkarnas laddningar och lägg ihop dem.', 1,
      None, raknare=False, formaga=('procedur',)),
    U('myonen är en lepton', ELEM,
      '<p>När kosmisk strålning träffar atmosfären bildas myoner, som når ner till marken. En myon har laddningen \\(-e\\) och '
      'består inte av några mindre delar. Den liknar elektronen men är ungefär 200 gånger tyngre.</p>'
      '<p>Till vilken grupp i standardmodellen hör myonen?</p>',
      Alt([('Leptonerna', True, 'Myonen är en elementarpartikel med laddningen −e, precis som elektronen.'),
           ('Kvarkarna', False, 'Kvarkar har laddningen ±⅓e eller ±⅔e, och de finns aldrig ensamma.'),
           ('De kraftförmedlande partiklarna', False, 'Myonen förmedlar ingen kraft. Den är en materiepartikel.'),
           ('Baryonerna', False, 'En baryon består av tre kvarkar. Myonen består inte av några mindre delar.')]),
      [S('Myonen är en elementarpartikel', P('Den består inte av mindre delar, så den är varken en baryon eller en meson.')),
       S('Laddningen avgör', P('Kvarkar har laddningar som är tredjedelar av \\(e\\). Myonen har laddningen \\(-e\\) och '
         'liknar elektronen. Den är alltså en lepton, i generation 2.'))],
      'Myonen hör till leptonerna.', 'Vilken grupp hör elektronen till?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('baryon med en s-kvark', LADD,
      '<p>En baryon har laddningen \\(+e\\). En av dess tre kvarkar är en s-kvark. De två andra är uppkvarkar eller '
      'nedkvarkar.</p><p>Vilka är de två andra kvarkarna?</p>',
      Alt([('Två uppkvarkar', True, 'Två uppkvarkar och en s-kvark ger +⅔e + ⅔e − ⅓e = +e.'),
           ('En uppkvark och en nedkvark', False, 'Då blir laddningen +⅔e − ⅓e − ⅓e = 0.'),
           ('Två nedkvarkar', False, 'Då blir laddningen −⅓e − ⅓e − ⅓e = −e.'),
           ('En uppkvark och en anti-nedkvark', False, 'En baryon består av tre kvarkar och innehåller inga antikvarkar.')]),
      [S('Kvarkarnas laddningar', P('Uppkvarken har \\(+\\tfrac23e\\). Nedkvarken och s-kvarken har \\(-\\tfrac13e\\).')),
       S('Vad måste de två andra ge?', M('Q_1+Q_2-\\tfrac13e=+e'), M('Q_1+Q_2=+\\tfrac43e'),
         P('Det blir \\(+\\tfrac43e\\) bara om båda är uppkvarkar.'))],
      'De två andra kvarkarna är uppkvarkar.', 'Hur stor laddning måste de två andra kvarkarna ha tillsammans?', 2,
      None, raknare=False, formaga=('procedur', 'resonemang')),
    U('en reaktion som bryter mot laddningens bevarande', ELEM,
      '<p>Tabellen visar fyra tänkta reaktioner. Där finns neutroner (n), protoner (p), elektroner och positroner (e), '
      'neutriner och antineutriner (\\(\\nu\\)) och pioner (\\(\\pi\\)). Ett upphöjt tecken visar laddningen.</p>'
      + tabell(['Nr', 'Reaktion'], [['1', '\\(\\mathrm n\\rightarrow\\mathrm p+\\mathrm e^-+\\bar\\nu\\)'],
                                    ['2', '\\(\\mathrm p+\\mathrm p\\rightarrow\\mathrm p+\\mathrm n+\\pi^+\\)'],
                                    ['3', '\\(\\pi^-+\\mathrm p\\rightarrow\\mathrm n+\\pi^0\\)'],
                                    ['4', '\\(\\mathrm n\\rightarrow\\mathrm p+\\mathrm e^++\\nu\\)']])
      + '<p>Vilken av reaktionerna kan aldrig ske?</p>',
      Alt([('Reaktion 4', True, 'Före är laddningen 0 och efter +2e.'),
           ('Reaktion 1', False, 'Före 0, efter +e − e + 0 = 0. Laddningen bevaras.'),
           ('Reaktion 2', False, 'Före +2e, efter +e + 0 + e = +2e. Laddningen bevaras.'),
           ('Reaktion 3', False, 'Före −e + e = 0, efter 0 + 0 = 0. Laddningen bevaras.')]),
      [S('Laddningen bevaras alltid', P('Summan av laddningarna måste vara lika stor före och efter reaktionen.')),
       S('Räkna i reaktion 4', M('\\text{före: }0'), M('\\text{efter: }+1+1+0=+2'),
         P('Laddningen ökar, så reaktion 4 kan aldrig ske. I reaktion 1, 2 och 3 är laddningen lika före och efter.'))],
      'Reaktion 4 kan aldrig ske, eftersom laddningen inte bevaras.', 'Lägg ihop laddningarna före och efter pilen.', 2,
      None, raknare=False, formaga=('procedur', 'resonemang')),
    U('kvarkar i en vattenmolekyl', ELEM,
      '<p>En vattenmolekyl består av två väteatomer, \\({}^{1}\\mathrm H\\), och en syreatom, \\({}^{16}\\mathrm O\\).</p>'
      '<p>Hur många kvarkar finns det i molekylens atomkärnor?</p>',
      Antal(54),
      [S('Antal nukleoner', P('Masstalet anger antalet nukleoner i kärnan.'), M('2\\cdot1+16=18\\ \\text{nukleoner}')),
       S('Tre kvarkar i varje nukleon', P('Både protoner (uud) och neutroner (udd) består av tre kvarkar.'),
         M('18\\cdot3=54\\ \\text{kvarkar}'))],
      'Det finns 54 kvarkar i vattenmolekylens atomkärnor.', 'Hur många nukleoner finns det i molekylen?', 2,
      None, raknare=False, formaga=('procedur',)),
    ]


UPPG = uppgifter()
