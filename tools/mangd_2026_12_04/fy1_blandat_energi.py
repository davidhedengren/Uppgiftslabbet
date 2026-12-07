"""Fy1, Blandat – energi och rörelsemängd (blandat_energi). Tio uppgifter, fem på nivå 1 och fem på nivå 2 (2026-12-07).

Området hade 22 kort på nivå 1–2, varav åtta på nivå 1, och de flesta var korta textuppgifter. Här blandas energi,
effekt och rörelsemängd med figurer och grafer: en skateboardåkare i en ramp, en pendel med tre lägen, trappan i
skolan, två skridskoåkare som skjuter ifrån varandra, vad som bevaras i en krock, hissmotorns verkningsgrad, arbetet
ur ett F–s-diagram, en lerklump som fastnar på en vagn, en berg-och-dalbana och impulsen ur ett F–t-diagram.
g = 9,82 m/s² som i övriga Fy1. Svaren rättas med svarVardesiffror.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 5, None, 'blandat_energi'
VARDESIFFROR = 2
FAM = 'Blandat – energi och rörelsemängd'
G = 9.82
GRA = '#4a5b6a'
GRON = '#2f7d4a'

EP = 'Energiprincipen: \\(mgh=\\dfrac{mv^2}{2}\\)'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def pil(p, q, farg=INK, w=2.4, spets=10):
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


def matt(x, y1, y2, s):
    """Lodrät måttpil med text till vänster."""
    return (linje((x, y1), (x, y2), GRA, 1.2) + linje((x - 5, y1), (x + 5, y1), GRA, 1.2) + linje((x - 5, y2), (x + 5, y2), GRA, 1.2)
            + text(x - 8, (y1 + y2) / 2 + 5, s, 14, 'end', INK, True))


# ------------------------------------------------------------------ figurer
def fig_ramp():
    pts = ' '.join(f'{240 + 150 * math.sin(a):.1f},{40 + 130 * math.cos(a):.1f}'
                   for a in [math.pi / 2 - i * math.pi / 60 for i in range(61)])
    ut = (f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="3"/>'
          + linje((20, 170), (400, 170), GRA, 1.4)
          + f'<rect x="76" y="30" width="26" height="6" rx="2" fill="{ROD}"/>'
          + f'<circle cx="82" cy="38" r="3" fill="{INK}"/><circle cx="96" cy="38" r="3" fill="{INK}"/>'
          + linje((90, 40), (90, 170), GRA, 1, '4 4') + matt(68, 40, 170, '1,25 m')
          + text(240, 160, 'lägsta punkten', 12, fill=GRA, bold=True))
    return svg(420, 190, 'En skateboardramp formad som ett U. Skateboarden står stilla vid kanten 1,25 m över rampens lägsta punkt.', ut)


def fig_pendel():
    O = (210, 20)
    L = 150
    ut = f'<rect x="150" y="12" width="120" height="8" fill="#c9d3dc" stroke="{INK}"/>'
    for v, b, dx in ((-35, 'A', -22), (0, 'B', 20), (35, 'C', 22)):
        a = math.radians(v)
        p = (O[0] + L * math.sin(a), O[1] + L * math.cos(a))
        ut += linje(O, p, GRA if v else INK, 1.4, '5 4' if v else None)
        ut += f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="11" fill="#f2c14e" stroke="{INK}" stroke-width="1.4"/>'
        ut += text(p[0] + dx, p[1] + 5, b, 15, fill=INK, bold=True)
    return svg(420, 200, 'En pendel som svänger fram och tillbaka mellan vändlägena A och C. B är det lägsta läget.', ut)


def fig_trappa():
    ut = ''
    x, y = 60, 190
    for i in range(10):
        ut += linje((x, y), (x, y - 15), INK, 2) + linje((x, y - 15), (x + 28, y - 15), INK, 2)
        x, y = x + 28, y - 15
    ut += (linje((20, 190), (60, 190), INK, 2) + linje((x, y), (400, y), INK, 2)
           + matt(400, y, 190, '') + text(392, (y + 190) / 2 + 5, '3,0 m', 14, 'end', INK, True)
           + text(80, 60, '60 kg', 14, 'start', ROD, True) + text(80, 80, 'på 4,0 s', 14, 'start', ROD, True)
           + pil((110, 135), (300, 30), ROD, 2))
    return svg(420, 210, 'En trappa som är 3,0 m hög. En pil visar att Nora, med massan 60 kg, springer uppför trappan på 4,0 s.', ut)


def fig_skridsko():
    def person(x, farg):
        return (f'<circle cx="{x}" cy="60" r="12" fill="{farg}"/>' + linje((x, 72), (x, 120), farg, 5)
                + linje((x, 120), (x - 12, 150), farg, 4) + linje((x, 120), (x + 12, 150), farg, 4)
                + linje((x - 20, 152), (x + 20, 152), INK, 2))
    ut = (linje((10, 155), (410, 155), GRA, 1.4) + person(170, BLA) + person(250, ROD)
          + linje((170, 90), (250, 90), GRA, 2) + text(210, 82, 'skjuter', 12, fill=GRA, bold=True)
          + pil((150, 110), (60, 110), BLA, 2.4) + text(105, 100, '3,0 m/s', 14, 'middle', BLA, True)
          + pil((270, 110), (360, 110), ROD, 2.4) + text(315, 100, '?', 16, 'middle', ROD, True)
          + text(170, 178, 'Alice, 50 kg', 13, 'middle', BLA, True) + text(250, 178, 'Bo, 75 kg', 13, 'middle', ROD, True))
    return svg(420, 190, 'Två skridskoåkare står stilla på isen och skjuter ifrån varandra. Alice, 50 kg, får farten 3,0 m/s åt vänster. '
               'Bos fart åt höger är okänd.', ut)


def fig_fs():
    def extra(X, Y):
        return text(X(22), Y(0) + 38, 's (m)', 14, 'end') + text(X(0) + 8, Y(60) - 10, 'F (N)', 14, 'start')
    return morkt(graf(420, 280, 0, 22, 0, 60, [(lambda s: 50 if s <= 10 else (50 - 5 * (s - 10) if s <= 20 else None), BLA)],
                      [(v, str(v)) for v in (5, 10, 15, 20)], [(v, str(v)) for v in (10, 20, 30, 40, 50)],
                      xnamn='', ynamn='', marg=(44, 30, 40, 50), extra=extra,
                      etikett='Dragkraften som funktion av sträckan. Kraften är 50 N de första 10 m och minskar sedan jämnt till 0 vid 20 m.'))


def fig_lera():
    def vagn(x, w, txt):
        return (f'<rect x="{x}" y="{0}" width="{w}" height="30" fill="#d6dbe0" stroke="{INK}" stroke-width="1.6"/>'
                + text(x + w / 2, 20, txt, 13, fill=INK, bold=True))
    def rad(y, inner):
        return f'<g transform="translate(0 {y})">{inner}</g>'
    fore = (vagn(230, 110, '0,80 kg') + f'<circle cx="245" cy="40" r="0" fill="none"/>'
            + f'<circle cx="110" cy="15" r="13" fill="#b36b3c" stroke="{INK}"/>' + text(110, 50, '0,20 kg', 13, fill=INK, bold=True)
            + pil((128, 15), (190, 15), ROD, 2.2) + text(160, 6, '5,0 m/s', 13, 'middle', ROD, True)
            + text(290, 50, 'står stilla', 12, fill=GRA, bold=True))
    efter = (vagn(230, 110, '0,80 kg') + f'<circle cx="217" cy="15" r="13" fill="#b36b3c" stroke="{INK}"/>'
             + pil((345, 15), (400, 15), ROD, 2.2) + text(372, 6, '?', 15, 'middle', ROD, True))
    ut = (text(20, 34, 'Före', 14, 'start', GRA, True) + rad(20, fore) + linje((10, 100), (410, 100), '#d0d7df', 1)
          + text(20, 134, 'Efter', 14, 'start', GRA, True) + rad(120, efter))
    return svg(420, 175, 'Före: en lerklump på 0,20 kg med farten 5,0 m/s rör sig mot en vagn på 0,80 kg som står stilla. '
               'Efter: lerklumpen sitter fast på vagnen och de rör sig tillsammans med okänd fart.', ut)


def fig_bana():
    X = lambda x: 20 + x * 3.8  # noqa: E731
    Y = lambda h: 190 - h * 7.5  # noqa: E731
    def h(x):
        return 20 - 15 * (0.5 - 0.5 * math.cos(math.pi * min(x, 50) / 50)) if x <= 50 else 5 + 4 * math.sin(math.pi * (x - 50) / 50)
    pts = ' '.join(f'{X(x):.1f},{Y(h(x)):.1f}' for x in range(0, 101))
    ut = (f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="3"/>' + linje((10, 190), (410, 190), GRA, 1.4)
          + f'<rect x="{X(0) + 2}" y="{Y(20) - 16}" width="26" height="14" rx="3" fill="{ROD}"/>'
          + pil((X(0) + 30, Y(20) - 9), (X(0) + 62, Y(20) - 4), ROD, 1.8, 8) + text(X(0) + 70, Y(20) - 12, '4,0 m/s', 13, 'start', ROD, True)
          + f'<circle cx="{X(50):.1f}" cy="{Y(5):.1f}" r="5" fill="{BLA}"/>' + text(X(50), Y(5) - 12, 'P', 15, fill=BLA, bold=True)
          + matt(X(0) + 14, Y(20), 190, '') + text(X(0) + 20, Y(10), '20 m', 14, 'start', INK, True)
          + linje((X(50), Y(5)), (X(50), 190), GRA, 1, '4 4') + text(X(50) + 8, Y(2.5) + 5, '5,0 m', 14, 'start', INK, True))
    return svg(420, 205, 'En berg-och-dalbana. Vagnen har farten 4,0 m/s 20 m över marken. Punkten P i en dal ligger 5,0 m över marken.', ut)


def fig_ft():
    def extra(X, Y):
        return text(X(11.5), Y(0) + 38, 't (ms)', 14, 'end') + text(X(0) + 8, Y(450) - 10, 'F (N)', 14, 'start')
    return morkt(graf(420, 280, 0, 11.5, 0, 450, [(lambda t: (80 * t if t <= 5 else 80 * (10 - t)) if t <= 10 else None, BLA)],
                      [(v, str(v)) for v in (2, 4, 6, 8, 10)], [(v, str(v)) for v in (100, 200, 300, 400)],
                      xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Kraften från en klubba på en boll som funktion av tiden. Kraften ökar jämnt till 400 N vid 5 ms och minskar till 0 vid 10 ms.'))


# ------------------------------------------------------------------ uppgifter
V1 = math.sqrt(2 * G * 1.25)
UPPG = [
    U('skateboarden i rampen', FAM,
      '<p>En skateboard står stilla på kanten av en ramp och rullar sedan ner. Bortse från friktion.</p>{FIG}'
      '<p>Vilken fart har skateboarden i rampens lägsta punkt?</p>',
      Num(V1, 'm/s', 0.1),
      [givet('\\(h=1{,}25\\) m, starten sker från stillastående. Sökt: farten \\(v\\) i lägsta punkten.'),
       S(EP, P('All lägesenergi blir rörelseenergi. Massan finns i båda leden och tar ut sig.'),
         M('v=\\sqrt{2gh}'), M('v=\\sqrt{2\\cdot9{,}82\\ \\text{m/s}^2\\cdot1{,}25\\ \\text{m}}\\approx4{,}9\\ \\text{m/s}'))],
      'Skateboarden har farten ungefär 4,9 m/s.', 'Vilken energi har skateboarden högst upp, och vad blir den nere i botten?', 1,
      fig_ramp(), formaga=('procedur',)),
    U('pendelns lägen', FAM,
      '<p>En pendel svänger fram och tillbaka mellan A och C.</p>{FIG}<p>I vilket läge har kulan störst rörelseenergi?</p>',
      Alt([('I A', False, 'A är ett vändläge. Där står kulan stilla ett ögonblick och har ingen rörelseenergi.'),
           ('I B', True, 'B är lägsta läget. Där har lägesenergin blivit rörelseenergi.'),
           ('I C', False, 'C är också ett vändläge, där farten är noll.'),
           ('Lika stor i alla lägen', False, 'Den totala energin är densamma, men den fördelas olika mellan läges- och rörelseenergi.')]),
      [S('Energiprincipen: \\(E_p+E_k\\) är konstant', P('Kulans totala energi ändras inte om man bortser från luftmotståndet.')),
       S('Minst lägesenergi ger mest rörelseenergi', P('I B är kulan lägst. Där är lägesenergin minst och rörelseenergin störst.'))],
      'Kulan har störst rörelseenergi i B, det lägsta läget.', 'Var går kulan fortast?', 1,
      fig_pendel(), formaga=('begrepp',)),
    U('Nora springer uppför skoltrappan', FAM,
      '<p>Nora springer uppför trappan i skolan.</p>{FIG}<p>Hur stor effekt utvecklar Nora när hon lyfter sig själv uppför trappan?</p>',
      Num(60 * G * 3.0 / 4.0, 'W', 4.4),
      [givet('\\(m=60\\) kg, \\(h=3{,}0\\) m, \\(t=4{,}0\\) s. Sökt: effekten \\(P\\).'),
       S('Lyftarbete: \\(W=mgh\\)', M('W=60\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\cdot3{,}0\\ \\text{m}\\approx1\\,768\\ \\text{J}')),
       S('Effekt: \\(P=\\dfrac{W}{t}\\)', M('P=\\dfrac{1\\,768\\ \\text{J}}{4{,}0\\ \\text{s}}\\approx442\\ \\text{W}'))],
      'Nora utvecklar ungefär 440 W.', 'Hur stort arbete krävs för att lyfta sig 3,0 m?', 1,
      fig_trappa(), formaga=('procedur',)),
    U('skridskoåkarna som skjuter ifrån varandra', FAM,
      '<p>Alice och Bo står stilla på isen och skjuter ifrån varandra.</p>{FIG}<p>Vilken fart får Bo?</p>',
      Num(50 * 3.0 / 75, 'm/s', 1e-6),
      [givet('\\(m_A=50\\) kg, \\(v_A=3{,}0\\) m/s, \\(m_B=75\\) kg. Före knuffen står båda stilla. Sökt: Bos fart \\(v_B\\).'),
       S('Rörelsemängden bevaras: \\(m_Av_A=m_Bv_B\\)', P('Före knuffen är rörelsemängden noll. Efteråt är Alices och Bos rörelsemängder lika stora och motriktade.'),
         M('v_B=\\dfrac{50\\ \\text{kg}\\cdot3{,}0\\ \\text{m/s}}{75\\ \\text{kg}}=2{,}0\\ \\text{m/s}'))],
      'Bo får farten 2,0 m/s åt höger.', 'Hur stor är den totala rörelsemängden före knuffen?', 1,
      fig_skridsko(), formaga=('procedur',)),
    U('det som alltid bevaras i en krock', FAM,
      '<p>Två bilar krockar och fastnar i varandra. Under krocken är friktionen mot vägen liten jämfört med krafterna mellan bilarna. '
      'Vad är lika stort direkt före och direkt efter krocken?</p>',
      Alt([('Den totala rörelseenergin', False, 'En del av rörelseenergin blir värme och deformation när bilarna fastnar i varandra.'),
           ('Båda bilarnas farter', False, 'Farterna ändras i krocken.'),
           ('Den totala rörelsemängden', True, 'Krafterna mellan bilarna är lika stora och motriktade, så den totala rörelsemängden ändras inte.'),
           ('Ingenting, allt ändras i en krock', False, 'Den totala rörelsemängden bevaras.')]),
      [S('Rörelsemängden bevaras: \\(p_{\\text{före}}=p_{\\text{efter}}\\)', P('Bilarna påverkar varandra med lika stora och motriktade krafter under lika lång tid. '
                                                                            'Deras impulser tar ut varandra.')),
       S('Rörelseenergin minskar', P('När bilarna fastnar i varandra blir en del av rörelseenergin värme och deformation.'))],
      'Den totala rörelsemängden är lika stor före och efter krocken.', 'Vilken storhet bevaras när inga yttre krafter verkar?', 1,
      None, formaga=('begrepp',)),
    U('hissmotorns verkningsgrad', FAM,
      '<p>En hiss med massan 400 kg lyfts 15 m på 20 s med jämn fart. Elmotorn tar under tiden effekten 4,0 kW från elnätet.</p>'
      '<p>Hur stor är verkningsgraden?</p>',
      Num(400 * G * 15 / 20 / 4000 * 100, '%', 0.74),
      [givet('\\(m=400\\) kg, \\(h=15\\) m, \\(t=20\\) s, \\(P_{\\text{tillförd}}=4{,}0\\) kW. Sökt: verkningsgraden \\(\\eta\\).'),
       S('Nyttig effekt: \\(P=\\dfrac{mgh}{t}\\)', M('P_{\\text{nyttig}}=\\dfrac{400\\cdot9{,}82\\cdot15\\ \\text{J}}{20\\ \\text{s}}\\approx2\\,946\\ \\text{W}')),
       S('Verkningsgrad: \\(\\eta=\\dfrac{P_{\\text{nyttig}}}{P_{\\text{tillförd}}}\\)', M('\\eta=\\dfrac{2\\,946\\ \\text{W}}{4\\,000\\ \\text{W}}\\approx0{,}74=74\\ \\%'))],
      'Verkningsgraden är ungefär 74 %.', 'Hur stor effekt går åt till själva lyftet?', 2,
      None, formaga=('procedur', 'modellering')),
    U('arbetet ur ett F–s-diagram', FAM,
      '<p>En pulka med massan 30 kg står stilla på plan is. Den dras rakt framåt, och diagrammet visar dragkraften. Bortse från friktion.</p>{FIG}'
      '<p>Vilken fart har pulkan efter 20 m?</p>',
      Num(math.sqrt(2 * 750 / 30), 'm/s', 0.071),
      [givet('\\(m=30\\) kg, starten sker från stillastående. Diagrammet ger kraften längs 20 m. Sökt: farten \\(v\\).'),
       S('Arbetet är arean under grafen: \\(W=F\\cdot s\\) för varje del', M('W=50\\ \\text{N}\\cdot10\\ \\text{m}+\\dfrac{50\\ \\text{N}\\cdot10\\ \\text{m}}{2}=750\\ \\text{J}')),
       S('Arbetet blir rörelseenergi: \\(W=\\dfrac{mv^2}{2}\\)', M('v=\\sqrt{\\dfrac{2W}{m}}=\\sqrt{\\dfrac{2\\cdot750\\ \\text{J}}{30\\ \\text{kg}}}\\approx7{,}1\\ \\text{m/s}'))],
      'Pulkan har farten ungefär 7,1 m/s.', 'Vad betyder arean under grafen?', 2,
      fig_fs(), formaga=('procedur', 'modellering')),
    U('lerklumpen som fastnar på vagnen', FAM,
      '<p>En lerklump kastas mot en vagn som står stilla och fastnar. Bortse från friktion.</p>{FIG}'
      '<p>Hur mycket rörelseenergi blir värme och deformation i krocken?</p>',
      Num(0.20 * 5.0 ** 2 / 2 - 1.0 * 1.0 ** 2 / 2, 'J', 1e-6),
      [givet('Lerklump: \\(m_1=0{,}20\\) kg, \\(v_1=5{,}0\\) m/s. Vagn: \\(m_2=0{,}80\\) kg, står stilla. Sökt: förlorad rörelseenergi.'),
       S('Rörelsemängden bevaras: \\(m_1v_1=(m_1+m_2)v\\)', M('v=\\dfrac{0{,}20\\ \\text{kg}\\cdot5{,}0\\ \\text{m/s}}{1{,}00\\ \\text{kg}}=1{,}0\\ \\text{m/s}')),
       S('Rörelseenergi: \\(E_k=\\dfrac{mv^2}{2}\\) före och efter', M('E_{\\text{före}}=\\dfrac{0{,}20\\cdot5{,}0^2}{2}\\ \\text{J}=2{,}5\\ \\text{J}'),
         M('E_{\\text{efter}}=\\dfrac{1{,}00\\cdot1{,}0^2}{2}\\ \\text{J}=0{,}50\\ \\text{J}')),
       S('Skillnaden blir värme och deformation', M('2{,}5\\ \\text{J}-0{,}50\\ \\text{J}=2{,}0\\ \\text{J}'))],
      'Rörelseenergin minskar med 2,0 J.', 'Ta först reda på farten efter krocken.', 2,
      fig_lera(), formaga=('procedur', 'problemlösning')),
    U('berg-och-dalbanans fart i dalen', FAM,
      '<p>En vagn i en berg-och-dalbana rullar nedför. Bortse från friktion och luftmotstånd.</p>{FIG}<p>Vilken fart har vagnen i punkten P?</p>',
      Num(math.sqrt(4.0 ** 2 + 2 * G * 15), 'm/s', 0.176),
      [givet('Överst: \\(v_0=4{,}0\\) m/s på höjden 20 m. P ligger på höjden 5,0 m. Sökt: farten \\(v\\) i P.'),
       S('Energiprincipen: \\(\\dfrac{mv_0^2}{2}+mgh_0=\\dfrac{mv^2}{2}+mgh\\)', P('Massan finns i alla termer och tar ut sig. Vagnen sjunker 15 m.'),
         M('v^2=v_0^2+2g(h_0-h)')),
       S('Sätt in startfarten 4,0 m/s och höjdskillnaden 15 m', M('v=\\sqrt{4{,}0^2+2\\cdot9{,}82\\cdot15}\\ \\text{m/s}\\approx17{,}6\\ \\text{m/s}'))],
      'Vagnen har farten 17,6 m/s i P, ungefär 18 m/s.', 'Vagnen har både rörelseenergi och lägesenergi överst.', 2,
      fig_bana(), formaga=('procedur', 'modellering')),
    U('impulsen ur ett F–t-diagram', FAM,
      '<p>En boll med massan 0,25 kg ligger stilla och träffas av en klubba. Diagrammet visar kraften från klubban.</p>{FIG}'
      '<p>Vilken fart får bollen?</p>',
      Num(0.5 * 400 * 0.010 / 0.25, 'm/s', 1e-6),
      [givet('\\(m=0{,}25\\) kg, \\(v_0=0\\). Kraften är en triangel med toppen 400 N och bredden 10 ms \\(=0{,}010\\) s. Sökt: farten \\(v\\).'),
       S('Impulsen är arean under grafen: \\(I=\\dfrac{F_{\\max}\\cdot\\Delta t}{2}\\)', M('I=\\dfrac{400\\ \\text{N}\\cdot0{,}010\\ \\text{s}}{2}=2{,}0\\ \\text{Ns}')),
       S('Impulslagen: \\(I=\\Delta p=mv\\)', M('v=\\dfrac{2{,}0\\ \\text{Ns}}{0{,}25\\ \\text{kg}}=8{,}0\\ \\text{m/s}'))],
      'Bollen får farten 8,0 m/s.', 'Vad betyder arean under en F–t-graf?', 2,
      fig_ft(), formaga=('procedur', 'modellering')),
]
