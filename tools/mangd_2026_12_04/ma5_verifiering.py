"""Ma5, Verifiering av en lösning. Tio uppgifter på träningsnivå 1–2 (2026-12-05).

Området hade mest ”Alla funktioner … löser … Bestäm a”. Här: en tabell där en rad inte stämmer med
differentialekvationen, vilken ekvation \\(y=e^{x^2}\\) löser (flerval), ett te som svalnar (avläsa k och
starttemperaturen), en fjäder där fjäderkonstanten bestäms ur rörelsen (figur), vilken av tre kurvor som löser
\\(y'=x+y\\) (figur, lutningen i startpunkten), hur fort en kaninpopulation växer enligt ekvationen, en kurva
\\(y=Cx^3\\) genom en given punkt (figur), infusionstakten för ett läkemedel, om \\(y=\\sin3x+2\\) löser en
andra ordningens ekvation (flerval) och vilken ekvation en kurva med given tangent kan lösa (figur).
"""
import math

from .figurer import BLA, GRON, ROD, graf, text
from .hjalp import Alt, Flera, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermatf1.js', 4, None, 'verifiering'
VER = 'Verifiera och bestämma differentialekvation från lösning'
PRO = 'Pröva lösningar med grafer och flerval'
INSATT = 'Sätt in i båda leden och jämför'

# ------------------------------------------------------------------ kontroller
TAB_X, TAB_Y, TAB_D = (0, 1, 2, 3), (4, 6, 10, 14), (2, 3, 6, 7)
assert [x for x, y, d in zip(TAB_X, TAB_Y, TAB_D) if d != 0.5 * y] == [2]


def te(t):
    return 22 + 68 * math.exp(-0.04 * t)


for t in (0, 5, 30):
    nara((te(t + 1e-6) - te(t - 1e-6)) / 2e-6, -0.04 * (te(t) - 22), 1e-6)
nara(te(0), 90)


def fj(t):
    return 4 * math.cos(5 * t)


for t in (0.1, 0.7):
    h = 1e-4
    nara((fj(t + h) - 2 * fj(t) + fj(t - h)) / h ** 2, -25 * fj(t), 1e-3)
nara(0.5 * 25, 12.5)


def ka(x):
    return 2 * math.exp(x) - x - 1


for x in (0, 0.5, 1):
    nara((ka(x + 1e-6) - ka(x - 1e-6)) / 2e-6, x + ka(x), 1e-6)
assert ka(0) == 1 and (ka(1e-6) - ka(0)) / 1e-6 > 0.99
# Kurva B = 1 − x + x² har lutningen −1 och kurva C = 1 + x²/2 lutningen 0 i (0, 1).
nara(0.1 * 200 * (1 - 200 / 500), 12)
nara(4 / 2 ** 3, 0.5)


def lak(t):
    return 8 * (1 - math.exp(-0.5 * t))


for t in (0, 1, 3):
    nara((lak(t + 1e-6) - lak(t - 1e-6)) / 2e-6, 4 - 0.5 * lak(t), 1e-6)


def sv(x):
    return math.sin(3 * x) + 2


for x in (0.2, 1.1):
    h = 1e-4
    nara((sv(x + h) - 2 * sv(x) + sv(x - h)) / h ** 2 + 9 * sv(x), 18, 1e-3)


def tan_kurva(t):
    return 3 * math.exp(0.5 * (t - 2))


nara((tan_kurva(2 + 1e-6) - tan_kurva(2 - 1e-6)) / 2e-6, 1.5, 1e-6)
nara(0.5 * 3, 1.5)
assert 2 * 3 != 1.5 and 3 - 2 != 1.5 and 0.5 * 2 != 1.5


# ------------------------------------------------------------------ figurer
def tabell():
    def rad(namn, v):
        return f'<tr><th scope="row">{namn}</th>' + ''.join(f'<td>{x}</td>' for x in v) + '</tr>'
    return ('<table class="data" style="width:100%;max-width:340px;text-align:center"><thead><tr><th scope="col">\\(x\\)</th>'
            + ''.join(f'<th scope="col">{x}</th>' for x in TAB_X) + '</tr></thead><tbody>'
            + rad('\\(y\\)', TAB_Y) + rad("\\(y'\\)", TAB_D) + '</tbody></table>')


def fig_kurvor():
    def kap(f):
        return lambda x: f(x) if x <= 1.2 else None

    def extra(X, Y):
        return (text(X(1.23), Y(ka(1.2)) + 5, 'Kurva A', 14, 'start', BLA, True)
                + text(X(1.23), Y(1.72) - 2, 'Kurva B', 14, 'start', GRON, True)
                + text(X(1.23), Y(1.24) + 12, 'Kurva C', 14, 'start', ROD, True))
    return graf(400, 260, 0, 1.55, 0, 4.8,
                [(kap(ka), BLA), (kap(lambda x: 1 + x * x / 2), GRON), (kap(lambda x: 1 - x + x * x), ROD)],
                [(0.5, '0,5'), (1, '1')], [(1, '1'), (2, '2'), (3, '3'), (4, '4')],
                punkter=[(0, 1, True, '#172b3a')],
                etikett='Tre kurvor som alla börjar i punkten (0, 1). Kurva A stiger direkt och allt brantare. Kurva B börjar '
                        'vågrätt och stiger sedan långsamt. Kurva C börjar med att sjunka, har sin lägsta punkt vid x = 0,5 '
                        'och stiger sedan.', extra=extra)


def fig_fjader():
    def extra(X, Y):
        return text(X(1.95), Y(4.7), 'x(t) = 4 cos 5t', 14, 'middle', BLA, True)
    return graf(400, 230, 0, 2.6, -5.5, 5.8, [(fj, BLA)],
                [(0.5, '0,5'), (1, '1'), (1.5, '1,5'), (2, '2'), (2.5, '2,5')], [(-4, '−4'), (4, '4')],
                xnamn='t (s)', ynamn='x (cm)',
                etikett='Grafen till x(t) = 4 cos 5t för t från 0 till 2,6 s. Vikten svänger mellan 4 cm och −4 cm och '
                        'börjar i det övre vändläget.', extra=extra)


def fig_cx3():
    def kurva(x):
        y = 0.5 * x ** 3
        return y if -5.2 <= y <= 5.6 else None

    def extra(X, Y):
        return (text(X(2) - 8, Y(4) + 4, 'P = (2, 4)', 14, 'end', ROD, True)
                + text(X(-1.45), Y(-4.2), 'y = Cx³', 14, 'start', BLA, True))
    return graf(380, 250, -2.6, 2.8, -5.4, 5.8, [(kurva, BLA)],
                [(-2, '−2'), (1, '1'), (2, '2')], [(-4, '−4'), (-2, '−2'), (2, '2'), (4, '4')],
                punkter=[(2, 4, True, ROD)],
                etikett='Grafen till en funktion y = C gånger x upphöjt till 3. Den går genom origo och genom punkten '
                        'P = (2, 4).', extra=extra)


def fig_tangent():
    def kurva(t):
        y = tan_kurva(t)
        return y if y <= 9.6 else None

    def tangent(t):
        y = 1.5 * t
        return y if 0 <= y <= 9.2 else None

    def extra(X, Y):
        return (text(X(2) + 10, Y(3) + 16, '(2, 3)', 14, 'start', ROD, True)
                + text(X(4) + 8, Y(6) + 14, '(4, 6)', 14, 'start', ROD, True)
                + text(X(3.9), Y(9.1), 'y(t)', 14, 'end', BLA, True)
                + text(X(5.4), Y(7.9), 'tangent', 14, 'end', GRON, True))
    return graf(400, 260, 0, 5.6, 0, 10, [(kurva, BLA), (tangent, GRON)],
                [(k, str(k)) for k in range(1, 6)], [(k, str(k)) for k in (2, 4, 6, 8)],
                punkter=[(2, 3, True, ROD), (4, 6, True, ROD)], xnamn='t', ynamn='y',
                etikett='En kurva y(t) som växer allt snabbare och dess tangent i punkten (2, 3). Tangenten är en rät linje '
                        'som går genom origo, (2, 3) och (4, 6).', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('tabell: vid vilket x stämmer inte y′ = 0,5y', PRO,
      "<p>Tabellen visar några värden på en funktion \\(y\\) och dess derivata \\(y'\\).</p>{FIG}"
      "<p>Ali påstår att funktionen löser differentialekvationen \\(y'=0{,}5y\\). Vid vilket \\(x\\) visar tabellen att det "
      "inte stämmer?</p>",
      Num(2),
      [S("Differentialekvationen \\(y'=0{,}5y\\): derivatan ska vara hälften av funktionsvärdet",
         P('Jämför \\(y\'\\) med \\(0{,}5y\\) i varje kolumn.')),
       S('Kontrollera kolumnerna en i taget',
         M('x=0:\\ 0{,}5\\cdot4=2\\ \\checkmark'), M('x=1:\\ 0{,}5\\cdot6=3\\ \\checkmark'),
         M("x=2:\\ 0{,}5\\cdot10=5\\ne6"), M('x=3:\\ 0{,}5\\cdot14=7\\ \\checkmark'))],
      'Vid \\(x=2\\) är \\(0{,}5y=5\\) men \\(y\'=6\\), så där stämmer det inte.',
      "Vad ska \\(y'\\) vara om \\(y'=0{,}5y\\) och \\(y=10\\)?", 1,
      tabell(), raknare=False, formaga=('procedur', 'resonemang')),
    U('flerval: vilken ekvation löser y = e^(x²)', PRO,
      '<p>Vilken differentialekvation har \\(y=e^{x^2}\\) som lösning?</p>',
      Alt([("\\(y'=2xy\\)", True, 'Kedjeregeln ger \\(y\'=2x\\,e^{x^2}=2xy\\).'),
           ("\\(y'=2y\\)", False, 'Då skulle \\(y\'=2e^{x^2}\\), men den inre derivatan är \\(2x\\), inte 2.'),
           ("\\(y'=x^2y\\)", False, 'Exponenten \\(x^2\\) står inte framför. Derivatan av exponenten, \\(2x\\), gör det.'),
           ("\\(y'=y^2\\)", False, '\\(y^2=e^{2x^2}\\), men \\(y\'=2x\\,e^{x^2}\\). Leden är olika.')]),
      [S("Kedjeregeln: \\(D\\,e^{g(x)}=g'(x)\\,e^{g(x)}\\)", M("y'=2x\\cdot e^{x^2}")),
       S('Skriv derivatan med hjälp av \\(y\\)', P('Eftersom \\(e^{x^2}=y\\) blir'), M("y'=2x\\cdot y")),
       S('Kontrollera alternativen', P('Bara \\(y\'=2xy\\) stämmer för alla \\(x\\).'))],
      "\\(y=e^{x^2}\\) löser \\(y'=2xy\\).",
      'Derivera med kedjeregeln och försök skriva derivatan med \\(y\\) i stället för \\(e^{x^2}\\).', 2,
      None, raknare=False, formaga=('procedur', 'resonemang'), poang='2/0/0'),
    U('te som svalnar: avläs k och starttemperaturen', VER,
      '<p>Ett te svalnar i ett rum. Temperaturen i °C efter \\(t\\) minuter är</p>'
      '<p>\\[T(t)=22+68e^{-0{,}04t}.\\]</p>'
      "<p>Funktionen löser differentialekvationen \\(T'=k(T-22)\\).</p>"
      '<p>Bestäm konstanten \\(k\\) och teets temperatur när det hälls upp.</p>',
      Flera([Num(-0.04), Num(90, '°C')], ['k', 'Temperatur vid t = 0']),
      [S("Derivera: \\(D\\,e^{kt}=ke^{kt}\\)", M("T'(t)=68\\cdot(-0{,}04)e^{-0{,}04t}=-2{,}72e^{-0{,}04t}")),
       S('Högerledet: \\(T-22=68e^{-0{,}04t}\\)', M('k(T-22)=68k\\,e^{-0{,}04t}')),
       S('Leden är lika för alla \\(t\\) när koefficienterna är lika', M('68k=-2{,}72\\ \\Rightarrow\\ k=-0{,}04')),
       S('Temperaturen när teet hälls upp är \\(T(0)\\)', M('T(0)=22+68e^{0}=22+68=90'))],
      '\\(k=-0{,}04\\) och teet är 90 °C när det hälls upp.',
      'Vad blir \\(T-22\\)? Jämför med derivatan. Vad är \\(e^0\\)?', 1,
      None, raknare=False, formaga=('procedur',), kg='Ange temperaturen i °C.'),
    U('fjäder: fjäderkonstanten ur rörelsen, med figur', VER,
      '<p>En vikt med massan 0,50 kg hänger i en fjäder och svänger upp och ned. Vikten är \\(x\\) cm från jämviktsläget, '
      'där</p><p>\\[x(t)=4\\cos5t\\]</p><p>och \\(t\\) är tiden i sekunder.</p>{FIG}'
      "<p>Rörelsen löser differentialekvationen \\(m\\,x''=-c\\,x\\), där \\(m\\) är massan och \\(c\\) är fjäderkonstanten. "
      'Bestäm \\(c\\).</p>',
      Num(12.5, 'N/m'),
      [S('Derivera två gånger: \\(D\\cos kt=-k\\sin kt\\) och \\(D\\sin kt=k\\cos kt\\)',
         M("x'(t)=-20\\sin5t"), M("x''(t)=-100\\cos5t")),
       S("Skriv \\(x''\\) med hjälp av \\(x\\)", M("x''=-100\\cos5t=-25\\cdot4\\cos5t=-25x")),
       S(f'{INSATT}: \\(m\\,x\'\'=-c\\,x\\) med \\(m=0{{,}}50\\)',
         M('0{,}50\\cdot(-25x)=-c\\,x'), M('-12{,}5x=-c\\,x\\ \\Rightarrow\\ c=12{,}5')),
       S('Enheten', P('\\(c=m\\cdot25\\) har enheten kg/s², det vill säga N/m. Svaret beror inte på att \\(x\\) mäts i cm.'))],
      'Fjäderkonstanten är 12,5 N/m.',
      "Bestäm \\(x''\\) och se hur många gånger \\(x\\) det är.", 2,
      fig_fjader(), raknare=True, formaga=('procedur', 'modellering'), kg='Svara i N/m.'),
    U('vilken kurva löser y′ = x + y, med figur', PRO,
      "<p>Figuren visar tre kurvor som alla börjar i punkten \\((0,\\,1)\\).</p>{FIG}"
      "<p>En av dem är lösningen till \\(y'=x+y\\), \\(y(0)=1\\). Vilken?</p>",
      Alt([('Kurva A', True, 'Lutningen i startpunkten ska vara \\(0+1=1\\). Kurva A stiger direkt i (0, 1).'),
           ('Kurva B', False, 'Kurva B börjar vågrätt, alltså med lutningen 0. Den ska vara 1.'),
           ('Kurva C', False, 'Kurva C sjunker i början, med negativ lutning. Lutningen ska vara 1.')]),
      [S("Differentialekvationen ger lutningen: \\(y'=x+y\\)",
         P('I startpunkten \\((0,\\,1)\\) är'), M("y'(0)=0+1=1")),
       S('Jämför med kurvorna i startpunkten',
         P('Kurva A stiger direkt, kurva B börjar vågrätt (lutning 0) och kurva C sjunker först (negativ lutning).')),
       S('Kontroll längre bort',
         P('Både \\(x\\) och \\(y\\) är positiva när \\(x>0\\), så \\(y\'\\) ska vara positiv och växa. Kurva A blir allt brantare.'))],
      'Kurva A är lösningen.',
      "Vilken lutning ska lösningen ha i \\((0,\\,1)\\) enligt \\(y'=x+y\\)?", 2,
      fig_kurvor(), raknare=False, formaga=('procedur', 'resonemang'), poang='2/0/0'),
    U('kaniner: hur fort växer populationen', VER,
      '<p>Antalet kaniner \\(N\\) på en ö efter \\(t\\) år antas uppfylla</p>'
      "<p>\\[N'=0{,}1N\\left(1-\\frac{N}{500}\\right).\\]</p>"
      '<p>Hur snabbt växer populationen när det finns 200 kaniner?</p>',
      Num(12, 'kaniner/år'),
      [S("Differentialekvationen ger tillväxthastigheten \\(N'\\) direkt",
         P('Man behöver inte lösa ekvationen. Sätt in \\(N=200\\) i högerledet.')),
       S('Sätt in \\(N=200\\)', M("N'=0{,}1\\cdot200\\left(1-\\frac{200}{500}\\right)=20\\cdot0{,}6=12"))],
      'Populationen växer med 12 kaniner per år när den är 200 kaniner.',
      "Vad betyder \\(N'\\)? Du behöver inte lösa ekvationen.", 1,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Svara i kaniner/år.'),
    U('y = Cx³ genom en given punkt, med figur', VER,
      "<p>Alla funktioner \\(y=Cx^3\\) löser differentialekvationen \\(xy'=3y\\). Figuren visar den lösning som går "
      'genom punkten \\(P=(2,\\,4)\\).</p>{FIG}<p>Bestäm \\(C\\).</p>',
      Num(0.5),
      [S('Kontroll att \\(y=Cx^3\\) löser ekvationen',
         M("xy'=x\\cdot3Cx^2=3Cx^3=3y\\ \\checkmark")),
       S('Punkten \\((2,\\,4)\\) ligger på kurvan: sätt in \\(x=2\\) och \\(y=4\\)', M('4=C\\cdot2^3=8C'), M('C=\\frac48=0{,}5'))],
      '\\(C=0{,}5\\).',
      'Sätt in koordinaterna för \\(P\\) i \\(y=Cx^3\\).', 1,
      fig_cx3(), raknare=False, formaga=('procedur',)),
    U('läkemedel i dropp: infusionstakten', VER,
      '<p>En patient får ett läkemedel i dropp. Koncentrationen i blodet efter \\(t\\) timmar är</p>'
      '<p>\\[c(t)=8\\left(1-e^{-0{,}5t}\\right)\\ \\text{mg/l}.\\]</p>'
      "<p>Funktionen löser differentialekvationen \\(c'=a-0{,}5c\\), där konstanten \\(a\\) beror på hur snabbt "
      'läkemedlet tillförs. Bestäm \\(a\\).</p>',
      Num(4, 'mg/l per timme'),
      [S("Derivera: \\(D\\,e^{kt}=ke^{kt}\\)", M('c(t)=8-8e^{-0{,}5t}'), M("c'(t)=-8\\cdot(-0{,}5)e^{-0{,}5t}=4e^{-0{,}5t}")),
       S('Högerledet', M('a-0{,}5c=a-0{,}5\\left(8-8e^{-0{,}5t}\\right)'), M('=a-4+4e^{-0{,}5t}')),
       S('Leden ska vara lika för alla \\(t\\)', M('4e^{-0{,}5t}=a-4+4e^{-0{,}5t}\\ \\Rightarrow\\ a-4=0'), M('a=4'))],
      '\\(a=4\\) mg/l per timme.',
      'Derivera \\(c(t)\\), förenkla högerledet och jämför de termer som inte innehåller \\(e^{-0{,}5t}\\).', 2,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Svara i mg/l per timme.'),
    U('flerval: löser y = sin 3x + 2 ekvationen y″ + 9y = 18', PRO,
      "<p>Löser funktionen \\(y=\\sin3x+2\\) differentialekvationen \\(y''+9y=18\\)?</p>",
      Alt([('Ja, för alla \\(x\\)', True, "\\(y''=-9\\sin3x\\) och \\(9y=9\\sin3x+18\\). Summan är 18 för alla \\(x\\)."),
           ('Nej, vänsterledet blir 0', False, 'Konstanten 2 ger \\(9\\cdot2=18\\) i vänsterledet. Sinustermerna tar ut varandra, inte allt.'),
           ('Bara när \\(\\sin3x=0\\)', False, 'Sinustermerna tar ut varandra för alla \\(x\\), inte bara där \\(\\sin3x=0\\).'),
           ('Nej, vänsterledet blir 20', False, 'Konstanten 2 ska multipliceras med 9 och ger 18. Derivatan av 2 är 0.')]),
      [S("Derivera två gånger: \\(D\\sin kx=k\\cos kx\\) och \\(D\\cos kx=-k\\sin kx\\)",
         M("y'=3\\cos3x"), M("y''=-9\\sin3x")),
       S(f'{INSATT}', M("y''+9y=-9\\sin3x+9(\\sin3x+2)"), M("=-9\\sin3x+9\\sin3x+18=18")),
       S('Slutsats', P('Vänsterledet är 18 för alla \\(x\\), alltså lika med högerledet.'))],
      'Ja, \\(y=\\sin3x+2\\) löser ekvationen för alla \\(x\\).',
      "Bestäm \\(y''\\) och sätt in i vänsterledet. Vad händer med sinustermerna?", 2,
      None, raknare=False, formaga=('procedur', 'resonemang'), poang='2/0/0'),
    U('vilken ekvation kan kurvan lösa, tangent i figur', PRO,
      '<p>Figuren visar en kurva \\(y(t)\\) och dess tangent i punkten \\((2,\\,3)\\). Tangenten går genom origo och '
      '\\((4,\\,6)\\).</p>{FIG}<p>Vilken av differentialekvationerna kan kurvan vara en lösning till?</p>',
      Alt([("\\(y'=0{,}5y\\)", True, 'I \\((2,\\,3)\\) ger den \\(y\'=0{,}5\\cdot3=1{,}5\\), samma som tangentens lutning.'),
           ("\\(y'=2y\\)", False, 'Den ger \\(y\'=2\\cdot3=6\\) i punkten, men tangentens lutning är 1,5.'),
           ("\\(y'=y-2\\)", False, 'Den ger \\(y\'=3-2=1\\) i punkten, men tangentens lutning är 1,5.'),
           ("\\(y'=0{,}5t\\)", False, 'Den ger \\(y\'=0{,}5\\cdot2=1\\) i punkten, men tangentens lutning är 1,5.')]),
      [S('Tangentens lutning: \\(k=\\dfrac{\\Delta y}{\\Delta t}\\)', M('k=\\frac{6-3}{4-2}=\\frac32=1{,}5'),
         P("Alltså är \\(y'(2)=1{,}5\\).")),
       S('Sätt in \\(t=2\\) och \\(y=3\\) i varje ekvation',
         M("y'=0{,}5y:\\ 0{,}5\\cdot3=1{,}5\\ \\checkmark"), M("y'=2y:\\ 2\\cdot3=6"),
         M("y'=y-2:\\ 3-2=1"), M("y'=0{,}5t:\\ 0{,}5\\cdot2=1")),
       S('Slutsats', P('Bara \\(y\'=0{,}5y\\) ger lutningen 1,5 i punkten.'))],
      "Kurvan kan lösa \\(y'=0{,}5y\\).",
      'Bestäm tangentens lutning. Den är derivatan i punkten \\((2,\\,3)\\).', 2,
      fig_tangent(), raknare=False, formaga=('procedur', 'resonemang'), poang='2/0/0'),
]
