"""Fy1, Medelhastighet (medelhastighet). Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 44 kort på nivå 1–2. Många var beräkningar av typen ”färdas … på …” och omvandlingar. Här finns en
löparapp, en snigel i cm/s, fyra löpare i en tabell, åskan, en sköldpadda, två klockor, en jämförelse mellan km/h och m/s,
en karta med skala, ett rullband på flygplatsen och ett bi som flyger en krokig väg (medelfart och medelhastighet).
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 2, None, 'medelhastighet'
VARDESIFFROR = 2
STF = 'Sträcka, tid och fart'
MED = 'Medelhastighet och medelfart'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
FART = 'Medelfart: \\(v=\\dfrac{s}{t}\\)'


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


# ------------------------------------------------------------------ figurer
def fig_app():
    ut = (f'<rect x="140" y="10" width="140" height="250" rx="18" fill="#1d2733" stroke="{INK}" stroke-width="2"/>'
          + f'<rect x="150" y="34" width="120" height="204" rx="6" fill="#f4f8fc"/>'
          + text(210, 60, 'Löprunda klar', 13, 'middle', INK, True)
          + text(210, 100, 'Distans', 12, 'middle', GRA, True) + text(210, 126, '5,4 km', 22, 'middle', BLA, True)
          + text(210, 166, 'Tid', 12, 'middle', GRA, True) + text(210, 192, '30:00', 22, 'middle', BLA, True)
          + text(210, 216, 'min:s', 11, 'middle', GRA))
    return svg(420, 270, 'En löparapp efter en runda. Distansen är 5,4 km och tiden är 30 minuter och 0 sekunder.', ut)


def klocka(x, y, tid, rubrik):
    return (text(x, y - 14, rubrik, 13, 'middle', GRA, True)
            + f'<rect x="{x - 66}" y="{y - 4}" width="132" height="54" rx="8" fill="#1d2733" stroke="{INK}" stroke-width="1.6"/>'
            + text(x, y + 34, tid, 28, 'middle', '#7CFC9A', True))


def fig_klockor():
    ut = (klocka(100, 46, '14:05', 'start') + klocka(320, 46, '14:35', 'framme')
          + pil((180, 72), (240, 72), GRA, 2) + text(210, 144, '9,0 km', 15, 'middle', INK, True)
          + linje((40, 120), (380, 120), GRA, 1.2) + linje((40, 114), (40, 126), GRA, 1.2) + linje((380, 114), (380, 126), GRA, 1.2))
    return svg(420, 156, 'Klockan visar 14:05 vid starten och 14:35 vid framkomsten. Sträckan är 9,0 km.', ut)


def fig_karta():
    ut = (f'<rect x="20" y="14" width="380" height="200" rx="6" fill="#eef5e6" stroke="{GRA}" stroke-width="1.4"/>'
          + f'<path d="M20 160 C 120 140 200 190 400 150" fill="none" stroke="#8fbce6" stroke-width="10"/>'
          + linje((80, 70), (320, 70), ROD, 2.4, '6 4')
          + f'<circle cx="80" cy="70" r="7" fill="{ROD}"/><circle cx="320" cy="70" r="7" fill="{ROD}"/>'
          + text(80, 52, 'hemma', 13, 'middle', INK, True) + text(320, 52, 'badplatsen', 13, 'middle', INK, True))
    # skalstock: 3 cm på kartan ritas som 240 px, alltså 80 px per cm
    ut += (linje((80, 100), (80, 112), INK, 1.4) + linje((320, 100), (320, 112), INK, 1.4) + linje((80, 106), (320, 106), INK, 1.4)
           + text(200, 124, 'på kartan: 3,0 cm', 13, 'middle', INK, True)
           + text(390, 204, 'skala 1 : 50 000', 13, 'end', INK, True))
    return svg(420, 228, 'En karta i skala 1 till 50 000. Vägen från hemma till badplatsen är rak och 3,0 cm lång på kartan.', ut)


def fig_rullband():
    ut = (f'<rect x="30" y="120" width="360" height="22" rx="11" fill="#9aa5b1" stroke="{INK}" stroke-width="1.6"/>')
    for x in range(50, 380, 30):
        ut += linje((x, 124), (x + 10, 138), '#6d7882', 1.2)
    ut += (f'<circle cx="90" cy="54" r="10" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
           + linje((90, 64), (90, 94), INK, 2.6) + linje((90, 94), (80, 118), INK, 2.6) + linje((90, 94), (102, 118), INK, 2.6)
           + linje((90, 74), (78, 88), INK, 2.6) + linje((90, 74), (104, 84), INK, 2.6)
           + pil((110, 40), (170, 40), BLA, 2.4) + text(176, 44, 'går 1,4 m/s på bandet', 13, 'start', BLA, True)
           + pil((260, 170), (330, 170), GRON, 2.4) + text(256, 174, 'bandet 0,80 m/s', 13, 'end', GRON, True)
           + linje((30, 196), (390, 196), GRA, 1.2) + linje((30, 190), (30, 202), GRA, 1.2) + linje((390, 190), (390, 202), GRA, 1.2)
           + text(210, 216, '66 m', 14, 'middle', INK, True))
    return svg(420, 226, 'En person går på ett rullband som är 66 m långt. Personen går 1,4 m/s på bandet, och bandet rör sig 0,80 m/s åt samma håll.', ut)


def fig_bi():
    ut = ''
    for i in range(0, 6):
        x = 50 + i * 64
        ut += linje((x, 20), (x, 196), '#BDB9C2', 1)
    for j in range(0, 4):
        y = 20 + j * 58.7
        ut += linje((50, y), (370, y), '#BDB9C2', 1)
    ax, ay, bx, by = 50 + 64 * 0.5, 196 - 58.7 * 0.5, 50 + 64 * 4.5, 196 - 58.7 * 0.5
    ut += (f'<path d="M{ax} {ay} C {ax + 20} 40 160 40 180 110 S 250 40 280 60 S {bx + 10} 120 {bx} {by}" '
           f'fill="none" stroke="{BLA}" stroke-width="2.6" stroke-dasharray="7 5"/>'
           + f'<circle cx="{ax}" cy="{ay}" r="8" fill="#f2c94c" stroke="{INK}" stroke-width="1.4"/>'
           + f'<circle cx="{bx}" cy="{by}" r="8" fill="#e87ba0" stroke="{INK}" stroke-width="1.4"/>'
           + text(ax, 214, 'blomma A', 12, 'middle', INK, True) + text(bx, 214, 'blomma B', 12, 'middle', INK, True)
           + text(370, 236, 'rutornas sida: 1,0 m', 12, 'end', GRA, True))
    return svg(420, 246, 'Ett bi flyger en krokig väg från blomma A till blomma B. Blommorna ligger på samma rad i ett rutnät med '
               'rutsidan 1,0 meter, 4,0 meter från varandra.', ut)


LOPARE = ('<table class="data"><tr><th>Löpare</th><th>Sträcka</th><th>Tid</th></tr>'
          '<tr><td>Alva</td><td>100 m</td><td>14 s</td></tr>'
          '<tr><td>Bo</td><td>200 m</td><td>30 s</td></tr>'
          '<tr><td>Cleo</td><td>60 m</td><td>8,0 s</td></tr>'
          '<tr><td>Dani</td><td>400 m</td><td>64 s</td></tr></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('löparappen efter en runda', MED,
      '<p>Efter en löprunda visar Emmas löparapp det här.</p>{FIG}<p>Hur stor var Emmas medelfart i km/h?</p>',
      Num(5.4 / 0.5, 'km/h', 0.11),
      [givet('\\(s=5{,}4\\) km, \\(t=30\\ \\text{min}=0{,}50\\) h. Sökt: medelfarten \\(v\\) i km/h.'),
       S(FART, M('v=\\dfrac{5{,}4\\ \\text{km}}{0{,}50\\ \\text{h}}=10{,}8\\ \\text{km/h}\\approx11\\ \\text{km/h}'))],
      'Medelfarten var ungefär 11 km/h.', 'Hur många timmar är 30 minuter?', 1,
      fig_app(), formaga=('procedur',)),
    U('snigeln på trädgårdsplattan', STF,
      '<p>En snigel kryper 12 cm på 1,0 minut. Hur många centimeter kryper den varje sekund?</p>',
      Num(0.20, 'cm/s', 0.002),
      [givet('\\(s=12\\) cm, \\(t=1{,}0\\ \\text{min}=60\\) s. Sökt: farten i cm/s.'),
       S(FART, M('v=\\dfrac{12\\ \\text{cm}}{60\\ \\text{s}}=0{,}20\\ \\text{cm/s}'),
         P('Det är 0,0020 m/s, så snigeln behöver ungefär åtta minuter för en meter.'))],
      'Snigeln kryper 0,20 cm varje sekund.', 'Gör om minuten till sekunder.', 1,
      None, formaga=('procedur',)),
    U('vilken löpare som har högst medelfart', MED,
      '<p>Fyra löpare har sprungit olika långt. Tabellen visar sträckor och tider.</p>' + LOPARE
      + '<p>Vem har högst medelfart?</p>',
      Alt([('Alva', False, 'Alva har \\(100/14\\approx7{,}1\\) m/s.'),
           ('Bo', False, 'Bo har \\(200/30\\approx6{,}7\\) m/s.'),
           ('Cleo', True, 'Cleo har \\(60/8{,}0=7{,}5\\) m/s, högst av de fyra, trots kortast sträcka.'),
           ('Dani', False, 'Dani har \\(400/64\\approx6{,}3\\) m/s. Längst sträcka betyder inte högst fart.')]),
      [S(FART + ' för varje löpare', M('v_{\\text{Alva}}=\\dfrac{100}{14}\\approx7{,}1\\ \\text{m/s}'), M('v_{\\text{Bo}}=\\dfrac{200}{30}\\approx6{,}7\\ \\text{m/s}'),
         M('v_{\\text{Cleo}}=\\dfrac{60}{8{,}0}=7{,}5\\ \\text{m/s}'), M('v_{\\text{Dani}}=\\dfrac{400}{64}\\approx6{,}3\\ \\text{m/s}')),
       S('Jämför', P('Cleo har högst medelfart. Hon sprang kortast, men hon hann längst varje sekund.'))],
      'Cleo har högst medelfart, 7,5 m/s.', 'Räkna ut hur långt varje löpare springer per sekund.', 1,
      None, formaga=('procedur', 'begrepp')),
    U('hur långt bort åskan är', STF,
      '<p>Under ett åskväder ser du en blixt. Muller hörs 6,0 s senare. Ljuset når dig nästan direkt.</p>'
      '<p>Hur långt bort slog blixten ned?</p>',
      Num(340 * 6.0, 'm', 21),
      [givet('\\(t=6{,}0\\) s, ljudets fart \\(v=340\\) m/s. Ljuset tar nästan ingen tid. Sökt: avståndet \\(s\\).'),
       S('Sträcka vid konstant fart: \\(s=v\\cdot t\\)', M('s=340\\ \\text{m/s}\\cdot6{,}0\\ \\text{s}\\approx2\\,000\\ \\text{m}'),
         P('Blixten slog ned ungefär 2 km bort. En tumregel är att ljudet går en kilometer på tre sekunder.'))],
      'Blixten slog ned ungefär 2,0 km bort.', 'Ljuset kommer nästan direkt. Hur långt går ljudet på 6,0 s?', 1,
      None, formaga=('procedur', 'modellering'), kg='Ljudets fart i luft är 340 m/s.'),
    U('sköldpaddan i terrariet', STF,
      '<p>En sköldpadda går med den konstanta farten 0,25 m/s. Hur långt går den på 2,0 minuter?</p>',
      Num(0.25 * 120, 'm', 0.3),
      [givet('\\(v=0{,}25\\) m/s, \\(t=2{,}0\\ \\text{min}=120\\) s. Sökt: sträckan \\(s\\).'),
       S('Sträcka vid konstant fart: \\(s=v\\cdot t\\)', M('s=0{,}25\\ \\text{m/s}\\cdot120\\ \\text{s}=30\\ \\text{m}'))],
      'Sköldpaddan går 30 m.', 'Farten är i meter per sekund. Hur många sekunder är 2,0 minuter?', 1,
      None, formaga=('procedur',)),
    U('cykelturen mellan två klockslag', MED,
      '<p>Amir cyklar 9,0 km till en kompis. Klockan visar tiden när han startar och när han kommer fram.</p>{FIG}'
      '<p>Hur stor var hans medelfart i km/h?</p>',
      Num(18, 'km/h', 0.18),
      [givet('\\(s=9{,}0\\) km. Tiden är 14:35 − 14:05 = 30 min = 0,50 h. Sökt: medelfarten \\(v\\) i km/h.'),
       S(FART, M('v=\\dfrac{9{,}0\\ \\text{km}}{0{,}50\\ \\text{h}}=18\\ \\text{km/h}'))],
      'Medelfarten var 18 km/h.', 'Hur lång tid tog turen? Skriv tiden i timmar.', 1,
      fig_klockor(), formaga=('procedur',)),
    U('36 km/h jämfört med 12 m/s', STF,
      '<p>En moped kör i 36 km/h och en cyklist i 12 m/s. Vem kör fortast?</p>',
      Alt([('Mopeden', False, '36 km/h är 10 m/s, alltså långsammare än cyklisten.'),
           ('Cyklisten', True, '12 m/s är 43 km/h, alltså mer än 36 km/h.'),
           ('De kör lika fort', False, 'Talen är olika när de står i samma enhet.'),
           ('Det går inte att jämföra olika enheter', False, 'Det går, om man först gör om till samma enhet.')]),
      [S('Från km/h till m/s: dela med 3,6', M('36\\ \\text{km/h}=\\dfrac{36}{3{,}6}\\ \\text{m/s}=10\\ \\text{m/s}')),
       S('Jämför', P('Cyklisten kör 12 m/s och mopeden 10 m/s. Cyklisten kör fortast.'))],
      'Cyklisten kör fortast.', 'Gör om farterna till samma enhet.', 1,
      None, formaga=('procedur', 'begrepp')),
    U('promenaden till badplatsen på kartan', MED,
      '<p>Lova mäter vägen till badplatsen på en karta. Vägen är rak.</p>{FIG}'
      '<p>Promenaden tar 20 minuter. Hur stor är Lovas medelfart i km/h?</p>',
      Num(1.5 / (20 / 60), 'km/h', 0.045),
      [givet('3,0 cm på kartan, skala 1&nbsp;:&nbsp;50&nbsp;000, \\(t=20\\ \\text{min}=\\tfrac13\\) h. Sökt: medelfarten \\(v\\) i km/h.'),
       S('Verklig sträcka ur skalan', M('s=3{,}0\\ \\text{cm}\\cdot50\\,000=150\\,000\\ \\text{cm}=1{,}5\\ \\text{km}')),
       S(FART, M('v=\\dfrac{1{,}5\\ \\text{km}}{\\tfrac13\\ \\text{h}}=4{,}5\\ \\text{km/h}'))],
      'Medelfarten är 4,5 km/h.', 'Hur långt är 3,0 cm i verkligheten med skalan 1&nbsp;:&nbsp;50&nbsp;000?', 2,
      fig_karta(), formaga=('procedur', 'modellering')),
    U('rullbandet på flygplatsen', STF,
      '<p>På en flygplats går en resenär på ett rullband.</p>{FIG}<p>Hur lång tid tar det för resenären att komma från ena änden '
      'av bandet till den andra?</p>',
      Num(30, 's', 0.3),
      [givet('Bandets längd 66 m. Resenären går 1,4 m/s relativt bandet, och bandet rör sig 0,80 m/s åt samma håll. Sökt: tiden \\(t\\).'),
       S('Farten relativt golvet', P('Farterna är åt samma håll och läggs ihop.'), M('v=1{,}4+0{,}80=2{,}2\\ \\text{m/s}')),
       S('Tid: \\(t=\\dfrac{s}{v}\\)', M('t=\\dfrac{66\\ \\text{m}}{2{,}2\\ \\text{m/s}}=30\\ \\text{s}'))],
      'Det tar 30 s.', 'Hur snabbt rör sig resenären relativt golvet?', 2,
      fig_rullband(), formaga=('procedur', 'modellering')),
    U('biets medelhastighet mellan två blommor', MED,
      '<p>Ett bi flyger från blomma A till blomma B längs den streckade vägen. Vägen är 9,0 m lång, och flygningen tar 6,0 s.</p>{FIG}'
      '<p>Hur stor är biets medelhastighet?</p>',
      Num(4.0 / 6.0, 'm/s', 0.007),
      [givet('Sträcka längs vägen 9,0 m. Förflyttning från A till B: 4,0 m (fyra rutor åt höger). \\(t=6{,}0\\) s. Sökt: medelhastigheten.'),
       S('Medelhastighet: \\(\\bar v=\\dfrac{\\text{förflyttning}}{t}\\)', P('Medelhastigheten bygger på förflyttningen, alltså den raka vägen från A till B.'),
         M('\\bar v=\\dfrac{4{,}0\\ \\text{m}}{6{,}0\\ \\text{s}}\\approx0{,}67\\ \\text{m/s}')),
       S('Jämför med medelfarten', P('Medelfarten bygger på hela vägen: \\(\\dfrac{9{,}0}{6{,}0}=1{,}5\\) m/s. Den är större, eftersom vägen är krokig.'))],
      'Medelhastigheten är ungefär 0,67 m/s.', 'Medelhastigheten bygger på förflyttningen. Hur långt är det rakt från A till B?', 2,
      fig_bi(), formaga=('begrepp', 'procedur')),
]
