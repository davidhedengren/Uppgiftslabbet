"""Fy1, friktion (friktion). Nio uppgifter, sex på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 20 kort på nivå 1, men 16 av dem var i ”Vilo- och glidfriktion” och nästan alla handlade om en låda på ett golv.
Här får delmomenten ”Friktion och Newtons andra lag” och ”Rita krafter med friktion” fler kort, och sammanhangen är nya: en
hundspann med en kälke, en soffa som skjuts med konstant fart, en bok som ligger still, en låda på ett lastbilsflak, en tegelsten
på två olika sidor, en tabell över friktionen mot olika underlag, en häst som drar en släde, en bil som tvärbromsar och en kälke
där friktionen ska räknas fram ur accelerationen.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_acceleration import pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'friktion'
VARDESIFFROR = 2
NB = '\u00a0'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
TRA = '#e9d3b0'
N2F = 'Friktion och Newtons andra lag'
VILO = 'Vilo- och glidfriktion'
RITA = 'Rita krafter med friktion'
FRIK = 'Friktionskraft: \\(F_f=\\mu\\cdot F_N\\)'
N2 = 'Newtons andra lag: \\(F_\\text{res}=ma\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def lada(x, y, b, h, etikett=None, fyll='#c99a63'):
    ut = f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{fyll}" stroke="{INK}" stroke-width="1.6"/>'
    return ut + (text(x + b / 2, y + h / 2 + 5, etikett, 13, 'middle', INK, True) if etikett else '')


# ------------------------------------------------------------------ figurer
def fig_hund():
    hund = (f'<ellipse cx="330" cy="140" rx="34" ry="13" fill="#8a6a3c" stroke="{INK}" stroke-width="1.4"/>'
            + f'<circle cx="368" cy="126" r="11" fill="#8a6a3c" stroke="{INK}" stroke-width="1.4"/>'
            + f'<polygon points="362,118 366,106 372,117" fill="#8a6a3c" stroke="{INK}" stroke-width="1.2"/>'
            + ''.join(linje((x, 150), (x + d, 172), INK, 2.4) for x, d in ((306, -4), (316, 4), (344, -4), (352, 4)))
            + f'<path d="M296 136 Q 284 124 290 114" fill="none" stroke="{INK}" stroke-width="2"/>')
    inre = (linje((20, 172), (420, 172), INK, 2) + '<rect x="20" y="172" width="400" height="12" fill="#eef4fc"/>'
            + f'<path d="M60 160 L 170 160 Q 186 160 190 150" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            + lada(70, 132, 90, 26, f'30{NB}kg', '#dfe8f3') + linje((190, 150), (296, 140), INK, 1.4) + hund
            + pil((200, 100), (290, 100), ROD) + text(245, 88, f'90{NB}N', 14, 'middle', ROD, True)
            + pil((70, 150), (20, 150), BLA) + text(46, 138, f'30{NB}N', 13, 'middle', BLA, True)
            + text(46, 202, 'friktion', 13, 'middle', GRA, True))
    return svg(440, 215, 'En hund drar en kälke med massan 30 kilogram över snön med kraften 90 newton åt höger. Friktionen 30 newton verkar åt vänster.', inre)


def fig_soffa():
    inre = (linje((20, 180), (420, 180), INK, 2)
            + f'<rect x="150" y="110" width="150" height="50" rx="8" fill="#7fa7cf" stroke="{INK}" stroke-width="1.6"/>'
            + f'<rect x="150" y="80" width="150" height="34" rx="8" fill="#6f97bf" stroke="{INK}" stroke-width="1.6"/>'
            + linje((162, 160), (162, 180), INK, 3) + linje((288, 160), (288, 180), INK, 3)
            + pil((60, 122), (148, 122), ROD) + text(100, 110, f'200{NB}N', 14, 'middle', ROD, True)
            + pil((150, 170), (92, 170), BLA) + text(122, 160, '?', 16, 'middle', BLA, True)
            + text(122, 200, 'friktion', 13, 'middle', GRA, True)
            + pil((170, 40), (260, 40), GRON, 2) + text(270, 45, 'konstant fart', 13, 'start', GRON, True))
    return svg(440, 215, 'En soffa skjuts åt höger med kraften 200 newton och glider med konstant fart. Friktionen från golvet är okänd och verkar åt vänster.', inre)


def fig_bok():
    inre = (f'<rect x="60" y="130" width="320" height="14" fill="{TRA}" stroke="{INK}" stroke-width="1.6"/>'
            + linje((80, 144), (80, 210), INK, 3) + linje((360, 144), (360, 210), INK, 3)
            + f'<rect x="170" y="104" width="100" height="26" rx="3" fill="#c8372d" stroke="{INK}" stroke-width="1.6"/>'
            + linje((176, 112), (264, 112), '#f3d6d3', 1.2))
    return svg(440, 220, 'En bok ligger still på ett bord. Ingen skjuter eller drar i boken.', inre)


def fig_lastbil():
    inre = (linje((20, 190), (420, 190), INK, 2)
            + f'<rect x="60" y="120" width="230" height="16" fill="#9aa6b2" stroke="{INK}" stroke-width="1.6"/>'
            + f'<rect x="290" y="80" width="80" height="80" rx="8" fill="#dfe8f3" stroke="{INK}" stroke-width="1.6"/>'
            + f'<rect x="330" y="90" width="32" height="26" fill="#bcd3ea" stroke="{INK}" stroke-width="1.2"/>'
            + f'<rect x="60" y="136" width="310" height="24" fill="#dfe8f3" stroke="{INK}" stroke-width="1.6"/>'
            + ''.join(f'<circle cx="{x}" cy="168" r="20" fill="{INK}"/><circle cx="{x}" cy="168" r="7" fill="#9aa6b2"/>' for x in (110, 330))
            + lada(140, 82, 60, 38, 'låda')
            + pil((300, 40), (390, 40), GRON, 2.2) + text(345, 30, 'a', 15, 'middle', GRON, True)
            + text(200, 30, 'lastbilen startar', 13, 'middle', GRA, True))
    return svg(440, 205, 'En lastbil startar och accelererar åt höger. En låda står på flaket och glider inte.', inre)


def fig_tegel():
    def sten(x, y, b, h, n):
        return (f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="#c8664a" stroke="{INK}" stroke-width="1.6"/>'
                + text(x + b / 2, y - 10, n, 15, 'middle', INK, True))
    inre = (linje((20, 170), (420, 170), INK, 2) + sten(50, 140, 140, 30, '1') + pil((190, 155), (230, 155), ROD)
            + sten(270, 110, 70, 60, '2') + pil((340, 140), (390, 140), ROD))
    return svg(440, 185, 'Samma tegelsten dras över ett golv på två sätt. I läge 1 ligger den på sin stora sida. I läge 2 står den på en smalare sida.', inre)


def fig_slade():
    hast = (f'<ellipse cx="330" cy="104" rx="44" ry="20" fill="#6b4a2b" stroke="{INK}" stroke-width="1.4"/>'
            + f'<path d="M366 96 L 392 62 L 404 70 L 380 104 Z" fill="#6b4a2b" stroke="{INK}" stroke-width="1.4"/>'
            + ''.join(linje((x, 120), (x + d, 168), INK, 3) for x, d in ((298, -6), (310, 6), (350, -6), (362, 6))))
    inre = (linje((20, 168), (420, 168), INK, 2) + '<rect x="20" y="168" width="400" height="12" fill="#eef4fc"/>'
            + f'<path d="M50 160 L 180 160 Q 196 160 200 148" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            + lada(60, 120, 110, 38, None, '#c99a63') + linje((200, 148), (288, 110), INK, 1.4) + hast
            + pil((210, 70), (290, 70), ROD) + text(250, 58, f'400{NB}N', 14, 'middle', ROD, True)
            + pil((60, 150), (18, 150), BLA) + text(40, 199, 'friktion', 13, 'middle', GRA, True))
    return svg(440, 210, 'En häst drar en släde över snön med konstant fart. Hästen drar med kraften 400 newton. Friktionen verkar bakåt.', inre)


# ------------------------------------------------------------------ uppgifter
for _g in (9.8, 9.81, 9.82):
    assert abs(0.70 * _g - 6.9) < 0.05

UPPG = [
    U('hundspannet med kälken', N2F,
      '<p>En hund drar en kälke med massan 30 kg över snön. Hunden drar med kraften 90 N, och friktionen på kälken är 30 N.</p>{FIG}'
      '<p>Hur stor acceleration får kälken?</p>',
      Num(2.0, 'm/s²', 1e-9),
      [givet(['m=30\\ \\text{kg}', 'F_\\text{drag}=90\\ \\text{N}', 'F_f=30\\ \\text{N}\\ \\text{(bakåt)}'], 'accelerationen \\(a\\).'),
       S('Resulterande kraft: \\(F_\\text{res}=F_\\text{drag}-F_f\\)', M('F_\\text{res}=90\\ \\text{N}-30\\ \\text{N}=60\\ \\text{N}')),
       S(N2, M('a=\\dfrac{60\\ \\text{N}}{30\\ \\text{kg}}=2{,}0\\ \\text{m/s}^2'))],
      'Kälken får accelerationen 2,0 m/s².', 'Friktionen bromsar. Hur stor kraft blir kvar framåt?', 1,
      fig_hund(), raknare=False, formaga=('procedur',)),
    U('soffan som skjuts med konstant fart', RITA,
      '<p>Elsa skjuter en soffa över golvet med kraften 200 N. Soffan glider med konstant fart.</p>{FIG}'
      '<p>Hur stor är friktionen på soffan?</p>',
      Num(200, 'N', 1e-9),
      [givet(['F=200\\ \\text{N}', 'v\\ \\text{konstant}'], 'friktionen \\(F_f\\).'),
       S('Konstant fart ger \\(a=0\\), alltså \\(F_\\text{res}=0\\)', P('Newtons första lag: krafterna längs golvet tar ut varandra.')),
       S('Kraftjämvikt längs golvet: \\(F_f=F\\)', M('F_f=200\\ \\text{N}'), P('Friktionen är lika stor som skjutkraften men riktad åt andra hållet.'))],
      'Friktionen är 200 N.', 'Vad betyder konstant fart för den resulterande kraften?', 1,
      fig_soffa(), raknare=False, formaga=('begrepp',)),
    U('boken som ligger still', RITA,
      '<p>En bok ligger still på ett bord. Bordsskivan är plan, och ingen skjuter eller drar i boken.</p>{FIG}'
      '<p>Hur stor är friktionen på boken?</p>',
      Alt([('Lika stor som bokens tyngd', False, 'Tyngden verkar nedåt och tas ut av normalkraften från bordet. Den har inget med friktionen att göra här.'),
           ('Noll', True, 'Ingen kraft försöker flytta boken längs bordet. Då behövs ingen friktion.'),
           ('Lika stor som den största vilofriktionen', False, 'Det är bara den största möjliga vilofriktionen. Friktionen blir bara så stor som behövs.'),
           ('Friktionstalet gånger normalkraften', False, 'Det gäller glidfriktion, och boken glider inte.')]),
      [S('Kraftjämvikt längs bordet: \\(F_f=F_\\text{längs bordet}\\)', P('Boken är i vila, så de krafter som verkar längs bordet tar ut varandra.')),
       S('Ingen annan kraft verkar längs bordet', P('Då behövs ingen friktion för att hålla boken kvar, och friktionen är noll.'))],
      'Friktionen är noll.', 'Finns det någon kraft som försöker flytta boken längs bordet?', 1,
      fig_bok(), raknare=False, formaga=('begrepp',)),
    U('lådan på lastbilsflaket', RITA,
      '<p>En låda står på flaket till en lastbil. Lastbilen startar och accelererar framåt, och lådan följer med utan att glida.</p>{FIG}'
      '<p>Åt vilket håll verkar friktionen från flaket på lådan?</p>',
      Alt([('Bakåt, eftersom lådan vill glida bakåt', False, 'Lådan vill glida bakåt i förhållande till flaket. Friktionen motverkar det och verkar därför framåt.'),
           ('Framåt', True, 'Lådan accelererar framåt. Den enda kraften längs flaket är friktionen, så den måste peka framåt.'),
           ('Det verkar ingen friktion, eftersom lådan inte glider', False, 'Lådan accelererar. Då måste en kraft verka på den. Det är vilofriktionen.'),
           ('Nedåt, mot flaket', False, 'Friktionen verkar längs ytan, inte vinkelrätt mot den.')]),
      [S(N2, P('Lådan har samma acceleration som lastbilen, framåt. Då måste den resulterande kraften på lådan peka framåt.')),
       S('Vilofriktionen är den enda kraften längs flaket', P('Friktionen är alltså riktad framåt. Den hindrar lådan från att halka bakåt på flaket.'))],
      'Friktionen verkar framåt.', 'Lådan accelererar framåt. Vilken kraft ger den accelerationen?', 2,
      fig_lastbil(), raknare=False, formaga=('begrepp',)),
    U('tegelstenen på två olika sidor', VILO,
      '<p>Samma tegelsten dras med konstant fart över ett golv, först på sin stora sida och sedan på en smalare sida.</p>{FIG}'
      '<p>Hur ändras glidfriktionen?</p>',
      Alt([('Den blir mindre på den smala sidan', False, 'Glidfriktionen beror på normalkraften och friktionstalet, inte på hur stor kontaktytan är.'),
           ('Den blir större på den smala sidan', False, 'Trycket mot golvet blir större, men normalkraften är densamma. Friktionen ändras inte.'),
           ('Den är lika stor i båda lägena', True, 'Normalkraften är tegelstenens tyngd i båda lägena, och underlaget är detsamma.'),
           ('Den blir noll på den smala sidan', False, 'Stenen ligger fortfarande mot golvet. Då finns det friktion.')]),
      [S(FRIK, P('Friktionen beror bara på friktionstalet \\(\\mu\\) och normalkraften \\(F_N\\).')),
       S('Jämför de två lägena', P('Samma sten på samma golv ger samma \\(\\mu\\) och samma \\(F_N=mg\\). Kontaktytan finns inte med i formeln.'))],
      'Glidfriktionen är lika stor i båda lägena.', 'Vilka storheter finns med i formeln för glidfriktion?', 1,
      fig_tegel(), raknare=False, formaga=('begrepp',)),
    U('friktionstalet ur en tabell', VILO,
      '<p>En kloss dras med konstant fart över tre olika underlag. Normalkraften på klossen är 5,0 N. Tabellen visar glidfriktionen.</p>'
      + tabell(['underlag', 'glidfriktion (N)'], [['is', '0,25'], ['trä', '1,5'], ['gummi', '4,0']]) +
      '<p>Hur stort är friktionstalet mellan klossen och trä?</p>',
      Num(0.30, None, 1e-9),
      [givet(['F_N=5{,}0\\ \\text{N}', 'F_f=1{,}5\\ \\text{N}\\ \\text{(trä)}'], 'friktionstalet \\(\\mu\\).'),
       S(FRIK, P('Lös ut friktionstalet: \\(\\mu=\\dfrac{F_f}{F_N}\\).'), M('\\mu=\\dfrac{1{,}5\\ \\text{N}}{5{,}0\\ \\text{N}}=0{,}30'))],
      'Friktionstalet är 0,30.', 'Läs av friktionen för trä i tabellen.', 1,
      None, raknare=False, formaga=('procedur',)),
    U('hästen som drar en släde', VILO,
      '<p>En häst drar en släde över snön med konstant fart. Hästen drar med kraften 400 N, och normalkraften på släden är 2000 N.</p>{FIG}'
      '<p>Hur stort är friktionstalet mellan släden och snön?</p>',
      Num(0.20, None, 1e-9),
      [givet(['F_\\text{drag}=400\\ \\text{N}', 'F_N=2000\\ \\text{N}', 'v\\ \\text{konstant}'], 'friktionstalet \\(\\mu\\).'),
       S('Konstant fart: \\(F_f=F_\\text{drag}\\)', M('F_f=400\\ \\text{N}')),
       S(FRIK, M('\\mu=\\dfrac{F_f}{F_N}=\\dfrac{400\\ \\text{N}}{2000\\ \\text{N}}=0{,}20'))],
      'Friktionstalet är 0,20.', 'Hur stor är friktionen när släden har konstant fart?', 1,
      fig_slade(), raknare=False, formaga=('procedur',)),
    U('bilen som tvärbromsar', N2F,
      '<p>En bil tvärbromsar på torr asfalt och glider med låsta hjul. Friktionstalet mellan däcken och vägen är 0,70.</p>'
      '<p>Hur stor är bilens retardation?</p>',
      Num(6.9, 'm/s²', 0.05),
      [givet(['\\mu=0{,}70', 'F_N=mg\\ \\text{(plan väg)}'], 'retardationen \\(a\\).'),
       S(FRIK, M('F_f=0{,}70\\cdot mg')),
       S(N2 + ' där friktionen är den resulterande kraften', M('ma=0{,}70\\cdot mg\\quad\\Rightarrow\\quad a=0{,}70\\cdot g'),
         P('Massan tar ut sig, så svaret gäller för alla bilar med samma friktionstal.'),
         M('a=0{,}70\\cdot9{,}82\\ \\text{m/s}^2\\approx6{,}9\\ \\text{m/s}^2'))],
      'Retardationen är ungefär 6,9 m/s².', 'Bilens massa är inte given. Skriv friktionen med m och se vad som händer.', 2,
      None, formaga=('procedur', 'problemlösning')),
    U('friktionen på kälken ur accelerationen', N2F,
      '<p>Ida drar en kälke med massan 12 kg över snön med kraften 30 N. Kälken får accelerationen 0,50 m/s².</p>'
      '<p>Hur stor är friktionen på kälken?</p>',
      Num(24, 'N', 1e-9),
      [givet(['m=12\\ \\text{kg}', 'F_\\text{drag}=30\\ \\text{N}', 'a=0{,}50\\ \\text{m/s}^2'], 'friktionen \\(F_f\\).'),
       S(N2, M('F_\\text{res}=12\\ \\text{kg}\\cdot0{,}50\\ \\text{m/s}^2=6{,}0\\ \\text{N}')),
       S('Resulterande kraft: \\(F_\\text{res}=F_\\text{drag}-F_f\\)', M('F_f=30\\ \\text{N}-6{,}0\\ \\text{N}=24\\ \\text{N}'))],
      'Friktionen är 24 N.', 'Räkna först ut hur stor resulterande kraft som behövs för accelerationen.', 2,
      None, formaga=('procedur',)),
]
