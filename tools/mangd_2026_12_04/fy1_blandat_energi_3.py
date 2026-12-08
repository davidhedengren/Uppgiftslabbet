"""Fy1, Blandat – energi och rörelsemängd (blandat_energi), tredje omgången. Tio uppgifter, sex på nivå 1 och fyra på
nivå 2 (2026-12-08). Tidigare omgångar: `fy1_blandat_energi.py` (5.818–5.827) och `fy1_blandat_energi_2.py` (5.828–5.837).

Området hade 42 kort på nivå 1–2 och var fortfarande det tunnaste i Fy1. Här finns energin i en rutschkana (tabell),
en LED-lampas verkningsgrad, rörelsemängden hos fyra föremål (tabell), en elbil som laddas, impulsen från en
modellraketmotor, en cykel som bromsar, en stuntperson som hoppar ned på en madrass (figur), ett p–t-diagram, en gunga
(figur) och en boll som kastas uppåt från en balkong. g = 9,82 m/s² som i övriga Fy1.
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
NB = '\u00a0'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def matt(x, y1, y2, s, sida='end'):
    """Lodrät måttlinje med ändstreck och etikett."""
    dx = -8 if sida == 'end' else 8
    return (linje((x, y1), (x, y2), GRA, 1.2) + linje((x - 5, y1), (x + 5, y1), GRA, 1.2)
            + linje((x - 5, y2), (x + 5, y2), GRA, 1.2) + text(x + dx, (y1 + y2) / 2 + 5, s, 15, sida, INK, True))


# ------------------------------------------------------------------ figurer
def fig_stunt():
    mark = 230
    ut = linje((20, mark), (440, mark), GRA, 2)
    ut += f'<rect x="90" y="50" width="110" height="{mark - 50}" fill="#eef1f5" stroke="{GRA}" stroke-width="1.6"/>'
    for r in range(3):
        for k in range(2):
            ut += f'<rect x="{108 + 46 * k}" y="{70 + 52 * r}" width="28" height="30" fill="#dbe6f3" stroke="{GRA}" stroke-width="1"/>'
    ut += f'<circle cx="190" cy="38" r="8" fill="{ROD}"/>'
    ut += f'<rect x="250" y="{mark - 36}" width="130" height="36" rx="8" fill="#f4c56a" stroke="{INK}" stroke-width="1.6"/>'
    ut += text(315, mark - 13, 'madrass', 13, 'middle', INK)
    ut += matt(66, 50, mark, '12 m', 'end') + matt(405, mark - 36, mark, '2,0 m', 'start')
    return svg(460, 250, 'Ett hus som är 12 m högt. Stuntpersonen står på taket. Bredvid huset ligger en luftmadrass vars '
                         'ovansida är 2,0 m över marken.', ut)


def fig_pt():
    def extra(X, Y):
        return text(X(5.4), Y(0) + 38, 't (s)', 14, 'end') + text(X(0) + 8, Y(12) - 10, 'p (kg·m/s)', 14, 'start')
    return morkt(graf(420, 280, 0, 5.4, 0, 12, [(lambda t: 2 + 2 * t if t <= 4 else None, BLA)],
                      [(v, str(v)) for v in (1, 2, 3, 4, 5)], [(v, str(v)) for v in (2, 4, 6, 8, 10)],
                      xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Vagnens rörelsemängd som funktion av tiden. Grafen är en rät linje från 2 kg·m/s vid 0 s '
                              'till 10 kg·m/s vid 4 s.'))


def fig_gunga():
    O, L = (220, 30), 150
    v = math.radians(42)
    low = (O[0], O[1] + L)
    hog = (O[0] - L * math.sin(v), O[1] + L * math.cos(v))
    ut = linje((150, O[1]), (290, O[1]), INK, 3)
    ut += linje(O, low, GRA, 1.6, '5 4') + linje(O, hog, INK, 2.2)
    bana = ' '.join(f'{O[0] - L * math.sin(v * i / 24):.1f},{O[1] + L * math.cos(v * i / 24):.1f}' for i in range(25))
    ut += f'<polyline points="{bana}" fill="none" stroke="{BLA}" stroke-width="1.5" stroke-dasharray="4 4"/>'
    ut += f'<rect x="{low[0] - 18}" y="{low[1] - 4}" width="36" height="8" rx="3" fill="{GRA}" fill-opacity="0.45"/>'
    ut += f'<rect x="{hog[0] - 18:.1f}" y="{hog[1] - 4:.1f}" width="36" height="8" rx="3" fill="{ROD}"/>'
    ut += linje((hog[0] + 20, hog[1]), (low[0] + 60, hog[1]), GRA, 1, '3 3') + linje((low[0] + 20, low[1]), (low[0] + 60, low[1]), GRA, 1, '3 3')
    ut += matt(low[0] + 50, hog[1], low[1], 'h', 'start')
    ut += text(low[0], low[1] + 26, 'lägsta punkten', 13, 'middle', GRA) + text(low[0], low[1] + 44, '4,0 m/s', 14, 'middle', BLA, True)
    ut += text(hog[0] - 26, hog[1] + 5, 'vänder', 13, 'end', ROD)
    return svg(340, 240, 'En gunga hänger från en bom. Gungan är i lägsta punkten med farten 4,0 m/s och svänger upp till '
                         'ett läge där den vänder. Höjdskillnaden mellan lägena är markerad med h.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    v_stunt = math.sqrt(2 * G * 10)
    h_gunga = 4.0 ** 2 / (2 * G)
    h_boll = 1.5 + 8.0 ** 2 / (2 * G)
    return [
    U('energin i en rutschkana', FAM,
      '<p>Ett barn åker ned för en rutschkana. Tabellen visar barnets lägesenergi och rörelseenergi i två punkter. '
      'Bortse från friktion.</p>'
      + tabell(['Punkt', 'Lägesenergi (J)', 'Rörelseenergi (J)'], [['högst upp', '720', '0'], ['en bit ned', '300', '?']])
      + '<p>Hur stor rörelseenergi har barnet en bit ned?</p>',
      Num(420, 'J', 4.2),
      [S('Energiprincipen: \\(E_p+E_k\\) är konstant', P('Utan friktion blir lägesenergin rörelseenergi, och summan är '
         'densamma i alla punkter.'), M('E_p+E_k=720\\ \\text{J}+0\\ \\text{J}=720\\ \\text{J}')),
       S('Rörelseenergin en bit ned', M('E_k=720\\ \\text{J}-300\\ \\text{J}=420\\ \\text{J}'))],
      'Barnet har rörelseenergin 420 J.', 'Hur stor är den totala energin högst upp?', 1,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('LED-lampans verkningsgrad', FAM,
      f'<p>En LED-lampa tar effekten 8,0{NB}W från elnätet. Den sänder ut ljus med effekten 3,2{NB}W, och resten blir värme.</p>'
      '<p>Hur stor är lampans verkningsgrad?</p>',
      Num(40, '%', 0.4),
      [givet('\\(P_{\\text{tillförd}}=8{,}0\\) W, \\(P_{\\text{nyttig}}=3{,}2\\) W (ljuset). Sökt: verkningsgraden \\(\\eta\\).'),
       S('Verkningsgrad: \\(\\eta=\\dfrac{P_{\\text{nyttig}}}{P_{\\text{tillförd}}}\\)',
         M('\\eta=\\dfrac{3{,}2\\ \\text{W}}{8{,}0\\ \\text{W}}=0{,}40=40\\ \\%'))],
      'Verkningsgraden är 40 %.', 'Vilken del av effekten är den nyttiga?', 1,
      None, formaga=('procedur',)),
    U('vem har störst rörelsemängd', FAM,
      '<p>Tabellen visar massa och fart för fyra föremål.</p>'
      + tabell(['Föremål', 'Massa', 'Fart'], [['lastbil som backar', f'2{NB}000 kg', '1,0 m/s'], ['cyklist med cykel', '80 kg', '10 m/s'],
                                              ['fotboll', '0,45 kg', '30 m/s'], ['gevärskula', '0,010 kg', '400 m/s']])
      + '<p>Vilket av föremålen har störst rörelsemängd?</p>',
      Alt([('Lastbilen', True, f'\\(p=2\\,000\\cdot1{{,}}0=2\\,000\\) kg·m/s, mest av de fyra.'),
           ('Cyklisten', False, '\\(p=80\\cdot10=800\\) kg·m/s, mindre än lastbilens.'),
           ('Fotbollen', False, '\\(p=0{,}45\\cdot30\\approx14\\) kg·m/s. Hög fart räcker inte när massan är liten.'),
           ('Gevärskulan', False, '\\(p=0{,}010\\cdot400=4{,}0\\) kg·m/s. Kulan har störst fart men mycket liten massa.')]),
      [S('Rörelsemängd: \\(p=mv\\)', P('Räkna ut produkten av massa och fart för varje föremål.')),
       S('Jämför', M('p_{\\text{lastbil}}=2\\,000\\cdot1{,}0=2\\,000\\ \\text{kg}\\cdot\\text{m/s}'),
         M('p_{\\text{cyklist}}=80\\cdot10=800\\ \\text{kg}\\cdot\\text{m/s}'),
         M('p_{\\text{fotboll}}=0{,}45\\cdot30\\approx14\\ \\text{kg}\\cdot\\text{m/s}'),
         M('p_{\\text{kula}}=0{,}010\\cdot400=4{,}0\\ \\text{kg}\\cdot\\text{m/s}'))],
      'Lastbilen har störst rörelsemängd, 2 000 kg·m/s.', 'Rörelsemängden beror både på massan och på farten.', 1,
      None, formaga=('begrepp', 'procedur')),
    U('elbilen laddas', FAM,
      f'<p>En elbil laddas med effekten 11{NB}kW i 4,0 timmar.</p><p>Hur många kilowattimmar energi tar batteriet emot?</p>',
      Num(44, 'kWh', 0.44),
      [givet('\\(P=11\\) kW, \\(t=4{,}0\\) h. Sökt: energin \\(E\\) i kWh.'),
       S('Energi: \\(E=P\\cdot t\\)', P('Med effekten i kW och tiden i timmar blir energin i kWh.'),
         M('E=11\\ \\text{kW}\\cdot4{,}0\\ \\text{h}=44\\ \\text{kWh}'))],
      'Batteriet tar emot 44 kWh.', 'Vilken enhet får du om du multiplicerar kW med timmar?', 1,
      None, formaga=('procedur',)),
    U('impulsen från en raketmotor', FAM,
      f'<p>Motorn i en modellraket ger kraften 12{NB}N under 1,5 s.</p><p>Hur stor impuls ger motorn raketen?</p>',
      Num(18, 'Ns', 0.18),
      [givet('\\(F=12\\) N, \\(\\Delta t=1{,}5\\) s. Sökt: impulsen \\(I\\).'),
       S('Impuls: \\(I=F\\cdot\\Delta t\\)', M('I=12\\ \\text{N}\\cdot1{,}5\\ \\text{s}=18\\ \\text{N}\\cdot\\text{s}'))],
      'Impulsen är 18 N·s.', 'Impulsen är kraften gånger tiden som kraften verkar.', 1,
      None, formaga=('procedur',)),
    U('när en cykel bromsar', FAM,
      '<p>Moa bromsar sin cykel på en plan väg och stannar. Efteråt är bromsarna varma.</p>'
      '<p>Vad har cykelns rörelseenergi blivit?</p>',
      Alt([('Inre energi (värme) i bromsarna, hjulen och omgivningen', True,
            'Friktionen i bromsarna gör att rörelseenergin blir värme.'),
           ('Lägesenergi', False, 'Vägen är plan, så cykeln kommer inte högre upp.'),
           ('Rörelsemängd', False, 'Rörelsemängd är ingen energiform. Den minskar också när cykeln stannar.'),
           ('Ingenting, energin försvinner när cykeln stannar', False, 'Energi kan inte försvinna, bara omvandlas.')]),
      [S('Energiprincipen', P('Energi kan inte förstöras. När cykeln stannar måste rörelseenergin ha blivit något annat.')),
       S('Friktion ger värme', P('Bromsklossarna gnids mot hjulet. Friktionen omvandlar rörelseenergin till inre energi, '
         'och därför blir bromsarna varma.'))],
      'Rörelseenergin har blivit inre energi (värme).', 'Varför blir bromsarna varma?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('stuntpersonen och madrassen', FAM,
      '<p>En stuntperson hoppar från taket på ett hus ned på en luftmadrass. Hoppet börjar från stillastående. '
      'Bortse från luftmotstånd.</p>{FIG}<p>Vilken fart har stuntpersonen precis innan landningen på madrassen?</p>',
      Num(v_stunt, 'm/s', v_stunt * 0.01),
      [givet('Fallhöjd ned till madrassen: \\(h=12\\ \\text{m}-2{,}0\\ \\text{m}=10\\) m, \\(v_0=0\\), '
             '\\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: farten \\(v\\).'),
       S('Lägesenergi blir rörelseenergi: \\(mgh=\\dfrac{mv^2}{2}\\)', P('Massan finns i båda leden och tar ut sig.'),
         M('v=\\sqrt{2gh}')),
       S('Sätt in', M('v=\\sqrt{2\\cdot9{,}82\\ \\text{m/s}^2\\cdot10\\ \\text{m}}\\approx14\\ \\text{m/s}'))],
      'Stuntpersonen har farten ungefär 14 m/s.', 'Hur högt faller stuntpersonen innan madrassen tar emot?', 2,
      fig_stunt(), formaga=('procedur', 'modellering')),
    U('kraften ur ett p–t-diagram', FAM,
      '<p>En vagn dras längs ett bord. Diagrammet visar vagnens rörelsemängd under 4 s.</p>{FIG}'
      '<p>Hur stor är den resulterande kraften på vagnen?</p>',
      Num(2.0, 'N', 0.02),
      [S('Impuls: \\(F\\cdot\\Delta t=\\Delta p\\)', P('Den resulterande kraften är ändringen av rörelsemängd per sekund, '
         'alltså lutningen på grafen.'), M('F=\\dfrac{\\Delta p}{\\Delta t}')),
       S('Läs av två punkter', P('Vid \\(t=0\\) är \\(p=2\\) kg·m/s, och vid \\(t=4\\) s är \\(p=10\\) kg·m/s.'),
         M('F=\\dfrac{10-2}{4-0}\\ \\text{N}=\\dfrac{8}{4}\\ \\text{N}=2{,}0\\ \\text{N}'))],
      'Den resulterande kraften är 2,0 N.', 'Vad visar lutningen i ett diagram där rörelsemängden är ritad mot tiden?', 2,
      fig_pt(), formaga=('procedur', 'begrepp')),
    U('hur högt gungan kommer', FAM,
      '<p>Ella gungar. I den lägsta punkten är farten 4,0 m/s. Bortse från luftmotstånd och friktion.</p>{FIG}'
      '<p>Hur högt över den lägsta punkten kommer Ella?</p>',
      Num(h_gunga, 'm', h_gunga * 0.01),
      [givet('\\(v=4{,}0\\) m/s i lägsta punkten, farten är 0 där gungan vänder, \\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: höjden \\(h\\).'),
       S('Rörelseenergi blir lägesenergi: \\(\\dfrac{mv^2}{2}=mgh\\)', P('Massan tar ut sig.'), M('h=\\dfrac{v^2}{2g}')),
       S('Sätt in', M('h=\\dfrac{(4{,}0\\ \\text{m/s})^2}{2\\cdot9{,}82\\ \\text{m/s}^2}\\approx0{,}81\\ \\text{m}'))],
      'Ella kommer ungefär 0,81 m över den lägsta punkten.', 'Vilken fart har gungan där den vänder?', 2,
      fig_gunga(), formaga=('procedur', 'modellering')),
    U('bollen från balkongen', FAM,
      '<p>Leo står på en balkong och kastar en boll rakt uppåt med farten 8,0 m/s. Bollen lämnar handen 1,5 m över '
      'balkonggolvet. Bortse från luftmotstånd.</p><p>Hur högt över balkonggolvet kommer bollen som högst?</p>',
      Num(h_boll, 'm', h_boll * 0.01),
      [givet('\\(v_0=8{,}0\\) m/s uppåt, starthöjd 1,5 m, farten är 0 i högsta punkten, \\(g=9{,}82\\ \\text{m/s}^2\\). '
             'Sökt: högsta höjden över golvet.'),
       S('Rörelseenergi blir lägesenergi: \\(\\dfrac{mv_0^2}{2}=mg\\Delta h\\)', P('\\(\\Delta h\\) är hur högt bollen '
         'stiger över handen.'), M('\\Delta h=\\dfrac{v_0^2}{2g}=\\dfrac{8{,}0^2}{2\\cdot9{,}82}\\ \\text{m}\\approx3{,}26\\ \\text{m}')),
       S('Lägg till starthöjden', M('h=1{,}5\\ \\text{m}+3{,}26\\ \\text{m}\\approx4{,}8\\ \\text{m}'))],
      'Bollen kommer som högst ungefär 4,8 m över balkonggolvet.', 'Räkna först ut hur högt bollen stiger över handen.', 2,
      None, formaga=('procedur', 'modellering')),
    ]


UPPG = uppgifter()
