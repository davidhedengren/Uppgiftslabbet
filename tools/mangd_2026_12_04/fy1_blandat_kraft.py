"""Fy1, Blandat – rörelse och kraft (blandat_kraft). Tio uppgifter, fem på nivå 1 och fem på nivå 2 (2026-12-07).

Området hade 23 kort på nivå 1–2, nästan alla i textform med en vagn eller bil och utan figur. Här kopplas Newtons andra
lag till grafer och mätvärden: cyklistens start i ett v–t-diagram, hissens tre faser, hisskabeln under starten, en
mätserie från ett luftspår, en vagn i ett s–t-diagram, en låda som dras svagare än friktionen, en boll i banans högsta
punkt, en curlingsten som glider till stopp, en traktor med två släpvagnar och en bil som bromsar enligt en tabell.
g = 9,82 m/s² som i övriga Fy1. Svaren rättas med svarVardesiffror.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'blandat_kraft'
VARDESIFFROR = 2
FAM = 'Blandat – rörelse och kraft'
G = 9.82
GRA = '#4a5b6a'
GRON = '#2f7d4a'

N2 = 'Newtons andra lag: \\(F=ma\\)'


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


def vt(x1, y1, f, xt, yt, etikett, xn='t (s)', yn='v (m/s)', ml=48):
    def extra(X, Y):
        return text(X(x1), Y(0) + 38, xn, 14, 'end') + text(X(0) + 8, Y(y1) - 10, yn, 14, 'start')
    return morkt(graf(420, 290, 0, x1, 0, y1, [(f, BLA)], [(v, tal(v)) for v in xt], [v if isinstance(v, tuple) else (v, tal(v)) for v in yt],
                      xnamn='', ynamn='', marg=(ml, 30, 40, 50), extra=extra, etikett=etikett))


# ------------------------------------------------------------------ figurer
def fig_cyklist():
    return vt(5.4, 7.4, lambda t: 1.5 * t if t <= 4 else (6.0 if t <= 5.0 else None), [1, 2, 3, 4, 5], [2, 4, 6],
              'v–t-diagram för en cyklist. Farten ökar jämnt från 0 till 6,0 m/s på 4,0 s och är sedan konstant.')


def fig_hiss_faser():
    def f(t):
        if t <= 2:
            return t
        if t <= 6:
            return 2.0
        if t <= 8:
            return 2.0 - (t - 6)
        return None
    return vt(8.6, 2.6, f, [1, 2, 3, 4, 5, 6, 7, 8], [(0.5, '0,5'), (1.0, '1,0'), (1.5, '1,5'), (2.0, '2,0')],
              'v–t-diagram för en hiss på väg uppåt. Farten ökar från 0 till 2,0 m/s mellan 0 och 2 s, är konstant mellan 2 och 6 s '
              'och minskar till 0 mellan 6 och 8 s.')


def fig_hiss_start():
    return vt(4.4, 3.8, lambda t: 1.5 * t if t <= 2 else (3.0 if t <= 4 else None), [1, 2, 3, 4], [1, 2, 3],
              'v–t-diagram för en hiss som startar uppåt. Farten ökar jämnt från 0 till 3,0 m/s på 2,0 s och är sedan konstant.')


def fig_st():
    def extra(X, Y):
        return (text(X(3.2), Y(0) + 38, 't (s)', 14, 'end') + text(X(0) + 8, Y(5) - 10, 's (m)', 14, 'start')
                + f'<circle cx="{X(2):.1f}" cy="{Y(2):.1f}" r="5" fill="{ROD}"/>')
    return morkt(graf(420, 290, 0, 3.2, 0, 5, [(lambda t: 0.5 * t * t if t <= 3.0 else None, BLA)],
                      [(v, tal(v)) for v in (0.5, 1, 1.5, 2, 2.5, 3)], [(v, str(v)) for v in (1, 2, 3, 4, 5)],
                      xnamn='', ynamn='', marg=(44, 30, 40, 50), extra=extra,
                      etikett='s–t-diagram för en vagn som startar från stillastående. Kurvan är en parabel genom punkten (2,0 s; 2,0 m), som är markerad.'))


def fig_lada():
    ut = (linje((20, 150), (400, 150), INK, 2)
          + f'<rect x="160" y="80" width="100" height="70" fill="#e8d9b8" stroke="{INK}" stroke-width="1.8"/>'
          + pil((260, 115), (340, 115), BLA, 3) + text(345, 108, '30 N', 14, 'start', BLA, True)
          + pil((160, 136), (40, 136), ROD, 3) + text(100, 126, 'friktion 45 N', 13, 'middle', ROD, True)
          + pil((185, 60), (235, 60), GRA, 1.6, 8) + text(210, 48, 'rörelseriktning', 12, 'middle', GRA, True))
    return svg(420, 175, 'En låda som glider åt höger. En kraft på 30 N drar åt höger och friktionen 45 N verkar åt vänster.', ut)


def fig_tag():
    ut = linje((10, 150), (410, 150), INK, 2)
    # traktor
    ut += (f'<rect x="300" y="88" width="80" height="44" rx="6" fill="#c9e2c9" stroke="{INK}" stroke-width="1.6"/>'
           + f'<rect x="345" y="62" width="30" height="30" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
           + f'<circle cx="320" cy="136" r="14" fill="{INK}"/><circle cx="364" cy="140" r="10" fill="{INK}"/>'
           + text(340, 172, 'traktor', 13, fill=GRA, bold=True))
    for x0, n in ((30, 2), (165, 1)):
        ut += (f'<rect x="{x0}" y="100" width="105" height="34" fill="#e8d9b8" stroke="{INK}" stroke-width="1.6"/>'
               + f'<circle cx="{x0 + 25}" cy="140" r="9" fill="{INK}"/><circle cx="{x0 + 80}" cy="140" r="9" fill="{INK}"/>'
               + text(x0 + 52, 122, '500 kg', 13, fill=INK, bold=True) + text(x0 + 52, 172, f'vagn {n}', 13, fill=GRA, bold=True))
    ut += (linje((135, 117), (165, 117), INK, 3) + linje((270, 117), (300, 117), INK, 3)
           + text(280, 82, '1 200 N', 13, 'middle', BLA, True) + text(150, 92, '?', 15, 'middle', ROD, True)
           + pil((180, 40), (260, 40), GRA, 1.6, 8) + text(220, 30, 'rörelseriktning', 12, 'middle', GRA, True))
    return svg(420, 185, 'En traktor drar två släpvagnar på 500 kg vardera. Kraften i kopplingen mellan traktorn och vagn 1 är 1 200 N. '
               'Kraften i kopplingen mellan vagn 1 och vagn 2 är okänd.', ut)


def fig_boll():
    X = lambda x: 40 + x * 34  # noqa: E731
    Y = lambda y: 170 - y * 34  # noqa: E731
    pts = ' '.join(f'{X(x / 10):.1f},{Y(4 - (x / 10 - 5) ** 2 * 4 / 25):.1f}' for x in range(0, 101))
    ut = (linje((20, 170), (400, 170), INK, 2)
          + f'<polyline points="{pts}" fill="none" stroke="{GRA}" stroke-width="1.6" stroke-dasharray="6 5"/>'
          + f'<circle cx="{X(5):.1f}" cy="{Y(4):.1f}" r="10" fill="#f2c14e" stroke="{INK}" stroke-width="1.4"/>'
          + text(X(5) + 18, Y(4) - 8, 'högsta punkten', 13, 'start', INK, True))
    return svg(420, 190, 'En boll som kastats snett uppåt följer en båge. Bollen är ritad i bågens högsta punkt.', ut)


BROMS = ('<table class="data"><tr><th>Tid (s)</th><td>0</td><td>1,0</td><td>2,0</td><td>3,0</td></tr>'
         '<tr><th>Fart (m/s)</th><td>20</td><td>16</td><td>12</td><td>8,0</td></tr></table>')
TABELL = ('<table class="data"><tr><th>Dragkraft (N)</th><td>0,20</td><td>0,40</td><td>0,60</td><td>0,80</td></tr>'
          '<tr><th>Acceleration (m/s²)</th><td>0,25</td><td>0,50</td><td>0,75</td><td>1,00</td></tr></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('cyklistens start i ett v–t-diagram', FAM,
      '<p>Grafen visar farten för en cyklist som startar. Cyklisten och cykeln har tillsammans massan 80 kg.</p>{FIG}'
      '<p>Hur stor är den resulterande kraften under de första 4 sekunderna?</p>',
      Num(120, 'N', 1e-6),
      [givet('\\(m=80\\) kg. Grafen: farten ökar från 0 till 6,0 m/s på 4,0 s. Sökt: resulterande kraft \\(F\\).'),
       S('Accelerationen är grafens lutning: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', M('a=\\dfrac{6{,}0\\ \\text{m/s}}{4{,}0\\ \\text{s}}=1{,}5\\ \\text{m/s}^2')),
       S(N2, M('F=80\\ \\text{kg}\\cdot1{,}5\\ \\text{m/s}^2=120\\ \\text{N}'))],
      'Den resulterande kraften är 120 N.', 'Läs av hur mycket farten ökar och hur lång tid det tar.', 1,
      fig_cyklist(), formaga=('procedur',)),
    U('hissens tre faser', FAM,
      '<p>Grafen visar farten för en hiss som åker uppåt från bottenvåningen.</p>{FIG}'
      '<p>Under vilken del av resan är den resulterande kraften på hissen noll?</p>',
      Alt([('Mellan 0 s och 2 s', False, 'Där ökar farten. Då är den resulterande kraften riktad uppåt.'),
           ('Mellan 6 s och 8 s', False, 'Där minskar farten. Då är den resulterande kraften riktad nedåt.'),
           ('Mellan 2 s och 6 s', True, 'Farten är konstant, så accelerationen och den resulterande kraften är noll.'),
           ('Under hela resan, eftersom hissen hela tiden åker uppåt', False, 'Att hissen rör sig betyder inte att kraften är noll. Det är farten som avgör.')]),
      [S(N2, P('Den resulterande kraften är noll när accelerationen är noll.')),
       S('Accelerationen är noll där grafen är vågrät', P('Mellan 2 s och 6 s är farten konstant 2,0 m/s. Där tar kabelns kraft och tyngdkraften ut varandra.'))],
      'Mellan 2 s och 6 s är den resulterande kraften noll.', 'Vad gäller för accelerationen när farten är konstant?', 1,
      fig_hiss_faser(), formaga=('begrepp',)),
    U('kraften i hisskabeln när hissen startar', FAM,
      '<p>En hiss med massan 500 kg startar uppåt. Grafen visar hissens fart.</p>{FIG}'
      '<p>Hur stor kraft drar kabeln i hissen med under de första 2 sekunderna?</p>',
      Num(500 * (G + 1.5), 'N', 1e-6),
      [givet('\\(m=500\\) kg. Grafen: farten ökar från 0 till 3,0 m/s på 2,0 s. Uppåt är positiv riktning. Sökt: kabelkraften \\(F_k\\).'),
       S('Accelerationen ur grafen: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', M('a=\\dfrac{3{,}0\\ \\text{m/s}}{2{,}0\\ \\text{s}}=1{,}5\\ \\text{m/s}^2')),
       S('Newtons andra lag: \\(F_k-mg=ma\\)', P('Kabeln drar uppåt och tyngdkraften verkar nedåt.'),
         M('F_k=m(g+a)'), M('F_k=500\\ \\text{kg}\\cdot(9{,}82+1{,}5)\\ \\text{m/s}^2=5{,}66\\cdot10^{3}\\ \\text{N}'))],
      'Kabeln drar med ungefär 5,7 kN.', 'Kabeln ska både bära hissen och ge den en acceleration uppåt.', 2,
      fig_hiss_start(), formaga=('procedur', 'modellering')),
    U('vagnens massa ur en mätserie', FAM,
      '<p>Elias drar en vagn på ett luftspår med olika krafter och mäter accelerationen.</p>' + TABELL
      + '<p>Vilken massa har vagnen?</p>',
      Num(0.80, 'kg', 1e-6),
      [givet('Tabellen ger dragkraften \\(F\\) och accelerationen \\(a\\). Luftspåret har nästan ingen friktion. Sökt: massan \\(m\\).'),
       S('Newtons andra lag: \\(m=\\dfrac{F}{a}\\)', P('Välj till exempel första mätningen.'),
         M('m=\\dfrac{0{,}20\\ \\text{N}}{0{,}25\\ \\text{m/s}^2}=0{,}80\\ \\text{kg}')),
       S('Kontroll med en annan mätning', M('\\dfrac{0{,}80\\ \\text{N}}{1{,}00\\ \\text{m/s}^2}=0{,}80\\ \\text{kg}'))],
      'Vagnen har massan 0,80 kg.', 'Vilket samband finns mellan kraft, massa och acceleration?', 1,
      None, formaga=('procedur',)),
    U('kraften på en vagn ur ett s–t-diagram', FAM,
      '<p>En vagn med massan 3,0 kg startar från stillastående och dras med en konstant kraft. Grafen visar hur långt vagnen har rullat.</p>{FIG}'
      '<p>Hur stor är den resulterande kraften på vagnen?</p>',
      Num(3.0, 'N', 1e-6),
      [givet('\\(m=3{,}0\\) kg, \\(v_0=0\\). Den markerade punkten: \\(s=2{,}0\\) m vid \\(t=2{,}0\\) s. Sökt: resulterande kraft \\(F\\).'),
       S('Sträckformeln: \\(s=\\dfrac{at^2}{2}\\) ger \\(a=\\dfrac{2s}{t^2}\\)', M('a=\\dfrac{2\\cdot2{,}0\\ \\text{m}}{(2{,}0\\ \\text{s})^2}=1{,}0\\ \\text{m/s}^2')),
       S(N2, M('F=3{,}0\\ \\text{kg}\\cdot1{,}0\\ \\text{m/s}^2=3{,}0\\ \\text{N}'))],
      'Den resulterande kraften är 3,0 N.', 'Ta fram accelerationen med en punkt på kurvan och sträckformeln.', 2,
      fig_st(), formaga=('procedur', 'modellering')),
    U('lådan som dras svagare än friktionen', FAM,
      '<p>En låda glider åt höger på ett golv. Figuren visar krafterna längs golvet.</p>{FIG}<p>Vad händer med lådans fart?</p>',
      Alt([('Farten ökar, eftersom någon drar lådan åt höger', False, 'Friktionen är större än dragkraften, så den resulterande kraften är riktad åt vänster.'),
           ('Lådan byter genast riktning och glider åt vänster', False, 'Den resulterande kraften bromsar lådan. Den börjar inte glida åt vänster av sig själv.'),
           ('Farten är konstant, eftersom lådan redan rör sig', False, 'Farten är bara konstant när krafterna tar ut varandra.'),
           ('Farten minskar', True, 'Den resulterande kraften är 15 N åt vänster, mot rörelsen.')]),
      [S('Resulterande kraft: \\(F_R=F_1-F_2\\)', M('F_R=45\\ \\text{N}-30\\ \\text{N}=15\\ \\text{N}'), P('Den resulterande kraften är riktad åt vänster.')),
       S('Kraften mot rörelsen bromsar', P('Lådan rör sig åt höger och accelerationen är riktad åt vänster. Farten minskar.'))],
      'Lådans fart minskar.', 'Åt vilket håll är den resulterande kraften riktad?', 1,
      fig_lada(), formaga=('begrepp',)),
    U('bollen i banans högsta punkt', FAM,
      '<p>En boll kastas snett uppåt. Bortse från luftmotstånd.</p>{FIG}<p>Vilken kraft verkar på bollen i banans högsta punkt?</p>',
      Alt([('Ingen kraft, eftersom bollen inte är på väg uppåt eller nedåt', False, 'Bollen har fortfarande en tyngd. Den ändrar riktning just för att en kraft verkar.'),
           ('Kraften från kastet, riktad framåt', False, 'Kastet är över när bollen lämnat handen. Den fortsätter framåt utan att någon kraft behövs.'),
           ('Bara tyngdkraften, riktad nedåt', True, 'Tyngdkraften verkar under hela flykten.'),
           ('Tyngdkraften nedåt och kraften från kastet framåt', False, 'Ingen kraft från kastet följer med bollen.')]),
      [S('Krafter verkar bara vid kontakt eller som tyngdkraft', P('Efter kastet rör inget bollen, och luftmotståndet är försumbart. Kvar finns tyngdkraften \\(F_g=mg\\).')),
       S('Newtons första lag: ingen kraft behövs för att fortsätta framåt', P('Bollens fart framåt är konstant. Tyngdkraften ändrar bara farten uppåt och nedåt.'))],
      'Bara tyngdkraften, riktad nedåt, verkar på bollen.', 'Vad rör bollen när den har lämnat handen?', 1,
      fig_boll(), formaga=('begrepp',)),
    U('curlingstenen som glider till stopp', FAM,
      '<p>En curlingsten med massan 19 kg släpps och glider 28 m på isen. Den stannar efter 14 s.</p>'
      '<p>Hur stor är friktionskraften på stenen?</p>',
      Num(19 * (2 * 28 / 14) / 14, 'N', 0.054),
      [givet('\\(m=19\\) kg, \\(s=28\\) m, \\(t=14\\) s, \\(v=0\\). Rörelseriktningen är positiv. Sökt: friktionskraften \\(F_f\\).'),
       S('Medelfarten: \\(s=\\dfrac{v_0+v}{2}\\cdot t\\)', P('Farten minskar jämnt till noll.'),
         M('v_0=\\dfrac{2s}{t}=\\dfrac{2\\cdot28\\ \\text{m}}{14\\ \\text{s}}=4{,}0\\ \\text{m/s}')),
       S('Acceleration: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', M('a=\\dfrac{0-4{,}0\\ \\text{m/s}}{14\\ \\text{s}}\\approx-0{,}286\\ \\text{m/s}^2')),
       S(N2, P('Friktionen är den enda kraften längs isen.'), M('F_f=19\\ \\text{kg}\\cdot0{,}286\\ \\text{m/s}^2\\approx5{,}43\\ \\text{N}'))],
      'Friktionskraften är ungefär 5,4 N.', 'Ta först reda på stenens fart när den släpps.', 2,
      None, formaga=('procedur', 'problemlösning')),
    U('traktorn med två släpvagnar', FAM,
      '<p>En traktor drar två släpvagnar efter varandra på en plan väg. Bortse från friktion.</p>{FIG}'
      '<p>Hur stor är kraften i kopplingen mellan vagn 1 och vagn 2?</p>',
      Num(500 * 1200 / 1000, 'N', 1e-6),
      [givet('Vagnarna har massan 500 kg vardera. Kraften från traktorn på vagn 1 är 1 200 N. Sökt: kraften \\(F\\) på vagn 2.'),
       S('Newtons andra lag för båda vagnarna: \\(a=\\dfrac{F}{m}\\)', P('Vagnarna har samma acceleration. Tillsammans har de massan 1 000 kg.'),
         M('a=\\dfrac{1\\,200\\ \\text{N}}{1\\,000\\ \\text{kg}}=1{,}2\\ \\text{m/s}^2')),
       S('Newtons andra lag för vagn 2: \\(F=ma\\)', P('Bara kopplingen drar vagn 2 framåt.'),
         M('F=500\\ \\text{kg}\\cdot1{,}2\\ \\text{m/s}^2=600\\ \\text{N}'))],
      'Kraften i kopplingen mellan vagnarna är 600 N.', 'Börja med accelerationen för båda vagnarna tillsammans.', 2,
      fig_tag(), formaga=('procedur', 'problemlösning')),
    U('bromskraften ur en tabell med farter', FAM,
      '<p>En bil med massan 1 200 kg bromsar. Tabellen visar bilens fart varje sekund under inbromsningen.</p>' + BROMS
      + '<p>Hur stor är bromskraften?</p>',
      Num(1200 * 4.0, 'N', 1e-6),
      [givet('\\(m=1\\,200\\) kg. Ur tabellen: 20 m/s vid 0 s och 8,0 m/s vid 3,0 s. Rörelseriktningen är positiv. Sökt: bromskraften \\(F\\).'),
       S('Acceleration: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', P('Farten minskar lika mycket varje sekund, så accelerationen är konstant.'),
         M('a=\\dfrac{8{,}0\\ \\text{m/s}-20\\ \\text{m/s}}{3{,}0\\ \\text{s}}=-4{,}0\\ \\text{m/s}^2')),
       S(N2, P('Bromskraften är den resulterande kraften och är riktad bakåt.'),
         M('F=1\\,200\\ \\text{kg}\\cdot4{,}0\\ \\text{m/s}^2=4{,}8\\cdot10^{3}\\ \\text{N}'))],
      'Bromskraften är 4 800 N, ungefär 4,8 kN.', 'Hur mycket minskar farten varje sekund?', 2,
      None, formaga=('procedur', 'modellering')),
]
