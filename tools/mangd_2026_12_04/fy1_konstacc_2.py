"""Fy1, Rörelse med konstant acceleration (konstacc), andra omgången. Nio uppgifter, sju på nivå 1 och två på nivå 2 (2026-12-08).

Området hade 14 kort på nivå 1, det lägsta i Fy1. Första omgången (3.909–3.918) gav mest kort om hastighetsformeln. Den här
omgången fyller på de delmoment som hade minst på nivå 1: tidlösa formeln (en skidåkare i en backe och en pil i en båge),
reaktions- och bromssträcka (en reaktionstid ur en sträcka och en moped som bromsar), sträckan med medelhastighet (en bil
som kör på en påfart), sträckformeln (ett flygplan på startbanan), ett flerval om två kulor som släpps samtidigt, en boll som
kastas rakt upp (nivå 2) och en polisbil som kör ikapp en bil (nivå 2, grafisk lösning).

Facit följer agent/FY1_KONSTACC_FACIT_2026-11-04.md: givet och sökt, formeln i en rubrik och en svarsrad. Ikappkörningen leder
till en andragradsekvation och löses grafiskt i facit, med pq-formeln som alternativ (geogebra: true). g = 9,82 m/s².
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_acceleration import bil, pil
from .fy1_fjadrar import morkt
from .fy1_konstacc import BROMS, FALL, G, HAST, KONST, MEDEL, STR, STRACKA, TIDLOS, TIDLOSA, givet
from .hjalp import Alt, F, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'konstacc'
VARDESIFFROR = 2
NB = '\u00a0'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
MOTE = 'Möte och ikapp'
FARTSTR = 'Sträcka vid konstant fart: \\(s=v\\cdot t\\)'


# ------------------------------------------------------------------ figurer
def fig_skidor():
    inre = ('<path d="M20 60 L 420 220 L 20 220 Z" fill="#eef4fc"/>' + linje((20, 60), (420, 220), INK, 2.4)
            + f'<circle cx="101" cy="55" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + linje((103, 63), (106, 74), INK, 2.4) + linje((106, 74), (112, 90), INK, 2.4) + linje((106, 74), (100, 86), INK, 2.4)
            + linje((104, 68), (120, 74), INK, 2.2) + linje((82, 82), (136, 103.6), BLA, 2.2)
            + pil((140, 70), (190, 90), BLA) + text(150, 60, f'2,0{NB}m/s', 14, 'start', BLA, True)
            + f'<circle cx="330" cy="184" r="5" fill="{ROD}"/>' + pil((345, 160), (395, 180), ROD) + text(352, 150, f'8,0{NB}m/s', 14, 'start', ROD, True)
            + linje((101.8, 116.4), (321.8, 204.4), GRA, 1.3) + linje((104.1, 110.8), (99.6, 122.0), GRA, 1.3) + linje((324.1, 198.8), (319.6, 210.0), GRA, 1.3)
            + text(206, 180, f'30{NB}m', 14, 'middle', GRA, True))
    return svg(440, 235, 'En skidåkare åker nedför en backe. Överst är farten 2,0 meter per sekund. 30 meter längre ned är farten 8,0 meter per sekund.', inre)


def fig_kulor():
    inre = (f'<rect x="60" y="20" width="320" height="16" fill="#9aa6b2" stroke="{INK}" stroke-width="1.4"/>'
            + f'<circle cx="160" cy="60" r="20" fill="#5f6b76" stroke="{INK}" stroke-width="1.6"/>'
            + f'<circle cx="280" cy="60" r="12" fill="#f3c06b" stroke="{INK}" stroke-width="1.6"/>'
            + text(160, 105, f'5,0{NB}kg', 14, fill=INK, bold=True) + text(280, 105, f'0,50{NB}kg', 14, fill=INK, bold=True)
            + linje((160, 120), (160, 200), '#c9d3dc', 1.2, '5 4') + linje((280, 120), (280, 200), '#c9d3dc', 1.2, '5 4')
            + linje((40, 210), (400, 210), INK, 2) + text(220, 232, 'golvet', 13, fill=GRA, bold=True))
    return svg(440, 245, 'Två kulor hålls på samma höjd över golvet. Den vänstra har massan 5,0 kilogram och den högra 0,50 kilogram.', inre)


def fig_polis():
    inre = (linje((20, 120), (420, 120), INK, 2) + linje((20, 90), (420, 90), '#c9d3dc', 1.2, '10 8')
            + bil(110, 120) + bil(300, 120)
            + text(110, 60, 'polisbil', 13, fill=BLA, bold=True) + text(300, 60, 'bil', 13, fill=ROD, bold=True)
            + pil((330, 40), (400, 40), ROD) + text(335, 30, f'20{NB}m/s', 13, 'start', ROD, True)
            + text(110, 150, f'startar: a = 4,0{NB}m/s²', 13, fill=BLA, bold=True))
    return svg(440, 165, 'En polisbil står vid vägkanten. En bil passerar med den konstanta farten 20 meter per sekund. '
               'I samma ögonblick startar polisbilen med accelerationen 4,0 meter per sekundkvadrat.', inre)


def fig_polis_graf():
    def extra(X, Y):
        return (text(X(12.6), Y(0) + 40, 't (s)', 14, 'end') + text(X(0) + 8, Y(300) - 10, 's (m)', 14, 'start')
                + text(X(4.2), Y(125), 'bil', 13, 'start', ROD, True) + text(X(10.1), Y(272), 'polis', 13, 'start', BLA, True)
                + linje((X(10), Y(200)), (X(10), Y(0)), GRON, 1.4, '6 4') + text(X(10.25), Y(162), 't = 10', 13, 'start', GRON, True))
    return morkt(graf(420, 290, 0, 12.6, 0, 300, [(lambda t: 20 * t if t <= 12 else None, ROD), (lambda t: 2 * t * t if t <= 12 else None, BLA)],
                      [(v, str(v)) for v in (2, 4, 6, 8, 10, 12)], [(v, str(v)) for v in (50, 100, 150, 200, 250, 300)],
                      punkter=[(10, 200, True, GRON)], xnamn='', ynamn='', marg=(52, 30, 40, 50), extra=extra,
                      etikett='Graferna s = 20t för bilen (bil) och s = 2t² för polisbilen (polis). De skär varandra vid t = 10 sekunder och s = 200 meter.'))


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    h_boll = 9.8 ** 2 / (2 * G)
    assert abs(h_boll - 4.89) < 0.01
    return [
    U('skidåkaren i backen', TIDLOS,
      '<p>En skidåkare åker nedför en backe. Farten ökar från 2,0 m/s till 8,0 m/s på en sträcka av 30 m.</p>{FIG}'
      '<p>Hur stor är skidåkarens acceleration?</p>',
      Num(1.0, 'm/s²', 1e-9),
      [givet(['v_0=2{,}0\\ \\mathrm{m/s}', 'v=8{,}0\\ \\mathrm{m/s}', 's=30\\ \\mathrm m'], 'accelerationen \\(a\\).'),
       S(TIDLOSA, P('Tiden är inte given, så tidlösa formeln passar.'), P('Lös ut accelerationen: \\(a=\\dfrac{v^2-v_0^2}{2s}\\).'),
         M('a=\\dfrac{8{,}0^2-2{,}0^2}{2\\cdot30}=\\dfrac{60}{60}=1{,}0\\ \\mathrm{m/s^2}'))],
      'Accelerationen är \\(1{,}0\\ \\mathrm{m/s^2}\\).', 'Vilken storhet saknas bland de givna?', 1,
      fig_skidor(), formaga=('procedur',)),
    U('pilen i bågen', TIDLOS,
      '<p>När en pil skjuts iväg med en pilbåge accelereras den från stillastående till 60 m/s medan strängen trycker den 0,60 m framåt.</p>'
      '<p>Hur stor är pilens medelacceleration under den sträckan?</p>',
      Num(3000, 'm/s²', 1e-9),
      [givet(['v_0=0', 'v=60\\ \\mathrm{m/s}', 's=0{,}60\\ \\mathrm m'], 'accelerationen \\(a\\).'),
       S(TIDLOSA, P('Tiden är inte given. Med \\(v_0=0\\) blir \\(a=\\dfrac{v^2}{2s}\\).'),
         M('a=\\dfrac{60^2}{2\\cdot0{,}60}=\\dfrac{3600}{1{,}2}=3000\\ \\mathrm{m/s^2}'))],
      'Medelaccelerationen är \\(3000\\ \\mathrm{m/s^2}\\), alltså \\(3{,}0\\cdot10^3\\ \\mathrm{m/s^2}\\).', 'Vilken formel saknar tiden?', 1,
      None, formaga=('procedur',)),
    U('reaktionstiden ur en sträcka', BROMS,
      '<p>En förare kör i 25 m/s och ser ett rådjur på vägen. Bilen hinner köra 20 m innan föraren trycker ned bromsen.</p>'
      '<p>Hur lång är förarens reaktionstid?</p>',
      Num(0.80, 's', 1e-9),
      [givet(['v=25\\ \\mathrm{m/s}\\ \\text{(konstant)}', 's=20\\ \\mathrm m'], 'reaktionstiden \\(t\\).'),
       S(FARTSTR, P('Under reaktionstiden har bilen samma fart hela tiden. Lös ut tiden: \\(t=\\dfrac{s}{v}\\).'),
         M('t=\\dfrac{20}{25}=0{,}80\\ \\mathrm s'))],
      'Reaktionstiden är \\(0{,}80\\ \\mathrm s\\).', 'Bilen bromsar inte under reaktionstiden.', 1,
      None, raknare=False, formaga=('procedur',)),
    U('mopeden som bromsar', BROMS,
      '<p>En moped kör i 10 m/s. Föraren bromsar, och mopeden saktar in med 5,0 m/s² tills den står still.</p>'
      '<p>Hur lång är bromssträckan?</p>',
      Num(10, 'm', 1e-9),
      [givet(['v_0=10\\ \\mathrm{m/s}', 'v=0', 'a=-5{,}0\\ \\mathrm{m/s^2}\\ \\text{(farten minskar)}'], 'bromssträckan \\(s\\).'),
       S(TIDLOSA, P('Bromstiden är inte given. Lös ut sträckan: \\(s=\\dfrac{v^2-v_0^2}{2a}\\).'),
         M('s=\\dfrac{0-10^2}{2\\cdot(-5{,}0)}=\\dfrac{-100}{-10}=10\\ \\mathrm m'))],
      'Bromssträckan är \\(10\\ \\mathrm m\\).', 'Farten i slutet är 0. Vilken formel innehåller inte tiden?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('bilen på påfarten', STRACKA,
      '<p>En bil kör ut på motorvägen. På påfarten ökar den farten jämnt från 10 m/s till 20 m/s på 8,0 s.</p>'
      '<p>Hur lång sträcka kör bilen under de 8,0 sekunderna?</p>',
      Num(120, 'm', 1e-9),
      [givet(['v_0=10\\ \\mathrm{m/s}', 'v=20\\ \\mathrm{m/s}', 't=8{,}0\\ \\mathrm s'], 'sträckan \\(s\\).'),
       S(MEDEL, P('Farten ökar jämnt, så medelhastigheten ligger mitt emellan start- och slutfarten.'),
         M('s=\\dfrac{10+20}{2}\\cdot8{,}0=15\\cdot8{,}0=120\\ \\mathrm m'))],
      'Bilen kör \\(120\\ \\mathrm m\\).', 'Vilken är medelhastigheten när farten ökar jämnt?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('flygplanet på startbanan', STRACKA,
      '<p>Ett flygplan står stilla i början av startbanan. Det accelererar med 2,0 m/s² i 30 s innan det lyfter.</p>'
      '<p>Hur lång sträcka rullar planet på startbanan?</p>',
      Num(900, 'm', 1e-9),
      [givet(['v_0=0', 'a=2{,}0\\ \\mathrm{m/s^2}', 't=30\\ \\mathrm s'], 'sträckan \\(s\\).'),
       S(STR, P('Med \\(v_0=0\\) blir \\(s=\\dfrac{at^2}{2}\\).'),
         M('s=\\dfrac{2{,}0\\cdot30^2}{2}=\\dfrac{2{,}0\\cdot900}{2}=900\\ \\mathrm m'))],
      'Planet rullar \\(900\\ \\mathrm m\\).', 'Startfarten är 0. Vilken formel ger sträckan ur accelerationen och tiden?', 1,
      None, formaga=('procedur',)),
    U('två kulor som släpps samtidigt', FALL,
      '<p>Två kulor hålls på samma höjd. Den ena har massan 5,0 kg och den andra 0,50 kg. Båda släpps samtidigt. '
      'Bortse från luftmotståndet.</p>{FIG}<p>Vilken kula slår först i golvet?</p>',
      Alt([('Kulan på 5,0 kg', False, 'Den tunga kulan dras med större kraft, men den har också större massa. Accelerationen blir densamma.'),
           ('Kulan på 0,50 kg', False, 'En lätt kula faller inte fortare än en tung.'),
           ('Båda slår i golvet samtidigt', True, 'Utan luftmotstånd faller båda med accelerationen g.'),
           ('Det beror på hur högt de släpps', False, 'Båda faller lika långt med samma acceleration, oavsett höjden.')]),
      [S('Fritt fall: \\(a=g\\)', P('Utan luftmotstånd har alla föremål samma acceleration, \\(g\\approx9{,}82\\ \\mathrm{m/s^2}\\), oavsett massa.')),
       S(STR, P('Båda börjar med \\(v_0=0\\) och har samma \\(a\\) och samma sträcka. Då tar fallet lika lång tid för båda.'))],
      'Båda slår i golvet samtidigt.', 'Beror tyngdaccelerationen på massan?', 1,
      fig_kulor(), formaga=('begrepp',)),
    U('bollen som kastas rakt upp', FALL,
      '<p>Liv kastar en boll rakt uppåt med farten 9,8 m/s. Bortse från luftmotståndet.</p>'
      '<p>Hur högt över utkastet kommer bollen?</p>',
      Num(4.9, 'm', 0.05),
      [givet(['v_0=9{,}8\\ \\mathrm{m/s}\\ \\text{(uppåt)}', 'v=0\\ \\text{(högsta punkten)}', 'a=-9{,}82\\ \\mathrm{m/s^2}'],
             'höjden \\(s\\). Uppåt räknas positivt.'),
       S(TIDLOSA, P('I högsta punkten är farten 0. Tiden är inte given. Lös ut sträckan: \\(s=\\dfrac{v^2-v_0^2}{2a}\\).'),
         M('s=\\dfrac{0-9{,}8^2}{2\\cdot(-9{,}82)}\\approx4{,}9\\ \\mathrm m'))],
      'Bollen kommer ungefär \\(4{,}9\\ \\mathrm m\\) över utkastet.', 'Vilken fart har bollen i den högsta punkten?', 2,
      None, formaga=('procedur',)),
    U('polisbilen som kör ikapp', MOTE,
      '<p>En bil kör förbi en polisbil som står vid vägkanten. Bilen håller den konstanta farten 20 m/s. I samma ögonblick startar polisbilen '
      'med accelerationen 4,0 m/s².</p>{FIG}<p>Hur lång tid tar det innan polisbilen kommer ikapp bilen?</p>',
      Num(10, 's', 1e-9),
      [givet(['\\text{bilen:}\\ v=20\\ \\mathrm{m/s}\\ \\text{(konstant)}', '\\text{polisbilen:}\\ v_0=0,\\ a=4{,}0\\ \\mathrm{m/s^2}'],
             'tiden \\(t\\) när båda har kört lika långt.'),
       S('Bilen: \\(s=v\\cdot t\\). Polisbilen: \\(s=v_0t+\\dfrac{at^2}{2}\\)',
         M('s_\\text{bil}=20t\\qquad s_\\text{polis}=\\dfrac{4{,}0\\cdot t^2}{2}=2t^2')),
       S('Ikapp: \\(s_\\text{polis}=s_\\text{bil}\\), lös grafiskt', M('2t^2=20t'),
         F(fig_polis_graf()),
         P('Graferna skär varandra i origo (starten) och i \\(t=10\\ \\mathrm s\\), där båda har kört 200 m.')),
       S('Alternativ: pq-formeln för \\(t^2+pt+q=0\\)', M('2t^2-20t=0\\quad\\Leftrightarrow\\quad t^2-10t=0'),
         M('t=5\\pm\\sqrt{5^2-0}=5\\pm5'), P('Lösningen \\(t=0\\) är starten. Den andra lösningen är \\(t=10\\ \\mathrm s\\).'))],
      'Polisbilen kommer ikapp efter \\(10\\ \\mathrm s\\).', 'Skriv sträckan som funktion av tiden för båda bilarna.', 2,
      fig_polis(), formaga=('procedur', 'problemlösning'), geogebra=True),
    ]


UPPG = uppgifter()
