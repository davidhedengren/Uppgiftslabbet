"""Fy1, Blandat – rörelse och kraft (blandat_kraft), andra omgången. Tio uppgifter, sex på nivå 1 och fyra på nivå 2
(2026-12-08). Första omgången är `fy1_blandat_kraft.py` (4.1367–4.1376).

Området hade 33 kort på nivå 1–2 och var det tunnaste i Fy1. Många handlade om vagnar och hissar. Här finns en hund
som drar en pulka (figur), en bil med konstant fart, en fallskärmshoppare i ett v–t-diagram (figur), ett godståg, ett
hopp från en båt, två kulor som släpps samtidigt, fallskärmshopparens acceleration, ett flygplan på startbanan, en
bogsering med ett rep som kan gå av och en bil vars drivkraft läses ur ett v–t-diagram (figur).
g = 9,82 m/s² som i övriga Fy1.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Flera, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'blandat_kraft'
VARDESIFFROR = 2
FAM = 'Blandat – rörelse och kraft'
G = 9.82
GRA = '#4a5b6a'

N2 = 'Newtons andra lag: \\(F=ma\\)'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def pil(p, q, farg=INK, w=2.8, spets=12):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def v_hopp(t):
    if t <= 20:
        return 55 * (1 - math.exp(-t / 2.5))
    return 5 + (55 * (1 - math.exp(-8)) - 5) * math.exp(-(t - 20) / 0.8)


# ------------------------------------------------------------------ figurer
def fig_pulka():
    ut = (linje((20, 150), (420, 150), GRA, 2)
          + f'<path d="M120 140 L230 140 Q246 140 250 124 L254 112" fill="none" stroke="{INK}" stroke-width="3"/>'
          + f'<rect x="126" y="112" width="104" height="26" rx="6" fill="#d9a441" stroke="{INK}" stroke-width="1.4"/>'
          + linje((254, 112), (330, 112), GRA, 1.6))
    ut += pil((254, 100), (364, 100), ROD) + text(310, 88, 'dragkraft 45 N', 14, 'middle', ROD, True)
    ut += pil((126, 128), (60, 128), BLA) + text(78, 112, 'friktion 15 N', 14, 'middle', BLA, True)
    ut += text(178, 176, 'pulka och barn, 30 kg', 13, 'middle', INK, True)
    return svg(440, 190, 'En pulka på snö. Hunden drar framåt med 45 N, och friktionen verkar bakåt med 15 N. Pulkan och '
                         'barnet väger tillsammans 30 kg.', ut)


def fig_hopp():
    def extra(X, Y):
        ut = ''
        ut += text(X(2) - 14, Y(v_hopp(2)) - 4, 'A', 15, 'middle', ROD, True)
        for t, v, s in ((12.5, 47, 'B'), (22.6, 28, 'C'), (27.5, 10, 'D')):
            ut += text(X(t), Y(v), s, 15, 'middle', ROD, True)
        return ut + text(X(33), Y(0) + 38, 't (s)', 14, 'end') + text(X(0) + 8, Y(70) - 10, 'v (m/s)', 14, 'start')
    return morkt(graf(420, 290, 0, 33, 0, 70, [(lambda t: v_hopp(t) if t <= 32 else None, BLA)],
                      [(v, str(v)) for v in (5, 10, 15, 20, 25, 30)], [(v, str(v)) for v in (20, 40, 60)],
                      xnamn='', ynamn='', marg=(44, 30, 40, 50), extra=extra,
                      etikett='Fallskärmshopparens fart mot tiden. Del A: farten ökar snabbt från 0. Del B: farten är '
                              'nästan konstant, 55 m/s. Del C: fallskärmen vecklas ut efter 20 s och farten minskar snabbt. '
                              'Del D: farten är konstant, ungefär 5 m/s.'))


def fig_bil():
    def extra(X, Y):
        return text(X(22), Y(0) + 38, 't (s)', 14, 'end') + text(X(0) + 8, Y(25) - 10, 'v (m/s)', 14, 'start')
    return morkt(graf(420, 270, 0, 22, 0, 25, [(lambda t: (2 * t if t <= 10 else 20) if t <= 20 else None, BLA)],
                      [(v, str(v)) for v in (5, 10, 15, 20)], [(v, str(v)) for v in (5, 10, 15, 20)],
                      xnamn='', ynamn='', marg=(44, 30, 40, 50), extra=extra,
                      etikett='Bilens fart mot tiden. Farten ökar jämnt från 0 till 20 m/s under de första 10 s och är '
                              'sedan konstant 20 m/s fram till 20 s.'))


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    a_hopp = (80 * G - 250) / 80
    a_plan = 60 ** 2 / (2 * 900)
    f_plan = 60000 * a_plan
    return [
    U('hunden drar pulkan', FAM,
      '<p>En hund drar en pulka med ett barn på plan snö. Figuren visar krafterna längs marken.</p>{FIG}'
      '<p>Hur stor acceleration får pulkan?</p>',
      Num(1.0, 'm/s²', 0.01),
      [givet('Dragkraft 45 N framåt, friktion 15 N bakåt, \\(m=30\\) kg. Sökt: accelerationen \\(a\\).'),
       S('Resulterande kraft', M('F=45\\ \\text{N}-15\\ \\text{N}=30\\ \\text{N}\\ \\text{framåt}')),
       S(N2, M('a=\\dfrac{F}{m}=\\dfrac{30\\ \\text{N}}{30\\ \\text{kg}}=1{,}0\\ \\text{m/s}^2'))],
      'Pulkan får accelerationen 1,0 m/s² framåt.', 'Hur stor blir den resulterande kraften?', 1,
      fig_pulka(), formaga=('procedur',)),
    U('bil med konstant fart', FAM,
      '<p>En bil kör med den konstanta farten 90 km/h på en rak och plan motorväg. Motorn driver bilen framåt, och '
      'luftmotståndet och friktionen bromsar.</p><p>Vad gäller för krafterna på bilen?</p>',
      Alt([('Drivkraften är lika stor som motståndskrafterna tillsammans', True,
            'Farten ändras inte, så den resulterande kraften är noll.'),
           ('Drivkraften är större än motståndskrafterna', False, 'Då skulle bilen accelerera.'),
           ('Drivkraften är mindre än motståndskrafterna', False, 'Då skulle bilen bromsa in.'),
           ('Det verkar inga krafter på bilen', False, 'Motorn och luften påverkar bilen hela tiden. Krafterna tar ut varandra.')]),
      [S('Newtons första lag', P('Ett föremål som rör sig rakt fram med konstant fart har den resulterande kraften noll.')),
       S('Krafterna tar ut varandra', P('Drivkraften framåt är lika stor som luftmotståndet och friktionen bakåt '
         'tillsammans. Motorn måste alltså arbeta hela tiden, fast farten inte ökar.'))],
      'Drivkraften är lika stor som motståndskrafterna tillsammans.', 'Ändras bilens fart?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('fallskärmshopparen i ett v–t-diagram', FAM,
      '<p>Grafen visar farten för en fallskärmshoppare. Efter 20 s vecklas fallskärmen ut.</p>{FIG}'
      '<p>I vilka delar är luftmotståndet lika stort som tyngdkraften?</p>',
      Alt([('Del B och del D', True, 'I båda delarna är farten konstant, så den resulterande kraften är noll.'),
           ('Bara del B', False, 'Farten är konstant också i del D, med fallskärmen ute.'),
           ('Del A', False, 'I del A ökar farten. Tyngdkraften är större än luftmotståndet.'),
           ('Del C', False, 'I del C minskar farten. Luftmotståndet är större än tyngdkraften.')]),
      [S('Konstant fart betyder att krafterna tar ut varandra', P('När farten inte ändras är den resulterande kraften noll, '
         'och då är luftmotståndet lika stort som tyngdkraften.')),
       S('Läs av grafen', P('Kurvan är vågrät i del B och i del D, så där är farten konstant. I del A ökar farten och i del C '
         'minskar den.'))],
      'Luftmotståndet är lika stort som tyngdkraften i del B och del D.', 'I vilka delar ändras inte farten?', 1,
      fig_hopp(), raknare=False, formaga=('begrepp',)),
    U('godståget', FAM,
      '<p>Ett godståg med massan 400 ton startar från en station och får accelerationen 0,25 m/s².</p>'
      '<p>Hur stor är den resulterande kraften på tåget?</p>',
      Num(400000 * 0.25 / 1000, 'kN', 1.0),
      [givet('\\(m=400\\ \\text{ton}=4{,}00\\cdot10^{5}\\) kg, \\(a=0{,}25\\ \\text{m/s}^2\\). Sökt: resulterande kraft \\(F\\).'),
       S(N2, M('F=4{,}00\\cdot10^{5}\\ \\text{kg}\\cdot0{,}25\\ \\text{m/s}^2'), M('F=1{,}0\\cdot10^{5}\\ \\text{N}=100\\ \\text{kN}'))],
      'Den resulterande kraften är 100 kN.', 'Hur många kilogram är 400 ton?', 1,
      None, formaga=('procedur',)),
    U('hopp från en båt', FAM,
      '<p>Klara hoppar från en liten båt upp på bryggan. Samtidigt glider båten bort från bryggan.</p>'
      '<p>Varför glider båten iväg?</p>',
      Alt([('Klara trycker båten bakåt med fötterna när hon hoppar', True,
            'Båten trycker Klara framåt, och Klara trycker båten bakåt lika mycket.'),
           ('Vattnet strömmar alltid bort från bryggor', False, 'Båten glider iväg även i stilla vatten.'),
           ('Båten blir lättare och flyter därför bort', False, 'Att båten blir lättare får den inte att röra sig åt sidan.'),
           ('Luften som Klara tränger undan knuffar båten', False, 'Luftens kraft är alldeles för liten.')]),
      [S('Newtons tredje lag', P('När Klara trycker på båten trycker båten lika mycket tillbaka på Klara, åt motsatt håll.')),
       S('Två rörelser', P('Kraften från båten sätter fart på Klara mot bryggan. Kraften från Klara sätter fart på båten åt '
         'andra hållet. Båten flyter, så den kan röra sig nästan fritt.'))],
      'Klara trycker båten bakåt när hon hoppar, och båten trycker henne framåt.',
      'Vad gör Klaras fötter mot båten i hoppet?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('en tung och en lätt kula', FAM,
      '<p>En stålkula med massan 2,0 kg och en med massan 0,20 kg släpps samtidigt från samma höjd. Bortse från '
      'luftmotstånd.</p><p>Vilken kula når marken först?</p>',
      Alt([('De når marken samtidigt', True, 'Båda får accelerationen g, så de faller lika fort.'),
           ('Den tunga kulan, eftersom tyngdkraften på den är tio gånger större', False,
            'Tyngdkraften är större, men kulan har också tio gånger så stor massa att sätta fart på.'),
           ('Den lätta kulan, eftersom den är lättare att sätta fart på', False,
            'Den lätta kulan påverkas också av en tio gånger mindre tyngdkraft.'),
           ('Det beror på hur högt de släpps', False, 'De når marken samtidigt från alla höjder.')]),
      [S('Tyngdkraft och massa', P('Tyngdkraften är \\(F=mg\\). Den tunga kulan dras tio gånger så hårt, men har tio gånger '
         'så stor massa.')),
       S(N2, M('a=\\dfrac{F}{m}=\\dfrac{mg}{m}=g'), P('Båda kulorna får accelerationen 9,82 m/s² och landar samtidigt.'))],
      'Kulorna når marken samtidigt.', 'Räkna ut accelerationen för båda kulorna.', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('fallskärmshopparens acceleration', FAM,
      '<p>En fallskärmshoppare med utrustning väger 80 kg. En stund efter hoppet är farten 20 m/s, och luftmotståndet är '
      'då 250 N.</p><p>Hur stor är hopparens acceleration i det ögonblicket?</p>',
      Num(a_hopp, 'm/s²', a_hopp * 0.01),
      [givet('\\(m=80\\) kg, luftmotstånd 250 N uppåt, \\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: accelerationen \\(a\\).'),
       S('Tyngdkraften: \\(F_g=mg\\)', M('F_g=80\\cdot9{,}82\\ \\text{N}\\approx786\\ \\text{N}\\ \\text{nedåt}')),
       S('Resulterande kraft', M('F=786\\ \\text{N}-250\\ \\text{N}=536\\ \\text{N}\\ \\text{nedåt}')),
       S(N2, M('a=\\dfrac{536\\ \\text{N}}{80\\ \\text{kg}}\\approx6{,}7\\ \\text{m/s}^2'))],
      'Accelerationen är ungefär 6,7 m/s² nedåt.', 'Hur stor är tyngdkraften på hopparen?', 2,
      None, formaga=('procedur',)),
    U('flygplanet på startbanan', FAM,
      '<p>Ett passagerarflygplan med massan 60 ton startar från stillastående. Efter 900 m på startbanan har det farten '
      '60 m/s och lyfter. Anta att accelerationen är konstant.</p>'
      '<p>Hur stor är den resulterande kraften på planet under starten?</p>',
      Num(f_plan / 1000, 'kN', f_plan / 1000 * 0.01),
      [givet('\\(m=60\\ \\text{ton}=6{,}0\\cdot10^{4}\\) kg, \\(v_0=0\\), \\(v=60\\) m/s, \\(s=900\\) m. Sökt: resulterande kraft \\(F\\).'),
       S('Tidlösa formeln: \\(v^2=v_0^2+2as\\)', P('Tiden är inte given, så formeln utan \\(t\\) passar.'),
         M('a=\\dfrac{v^2}{2s}=\\dfrac{60^2}{2\\cdot900}\\ \\text{m/s}^2=2{,}0\\ \\text{m/s}^2')),
       S(N2, M('F=6{,}0\\cdot10^{4}\\ \\text{kg}\\cdot2{,}0\\ \\text{m/s}^2'), M('F=1{,}2\\cdot10^{5}\\ \\text{N}=120\\ \\text{kN}'))],
      'Den resulterande kraften är 120 kN.', 'Räkna först ut accelerationen.', 2,
      None, formaga=('procedur',)),
    U('bogsering med ett rep', FAM,
      '<p>En bil bogserar en annan bil med massan 1 000 kg med ett rep. Repet går av om kraften i det blir större än '
      '2,5 kN. Motståndskrafterna på den bogserade bilen är 500 N.</p>'
      '<p>Hur stor acceleration kan bilarna högst ha utan att repet går av?</p>',
      Num(2.0, 'm/s²', 0.02),
      [givet('Bogserad bil: \\(m=1\\,000\\) kg, största repkraft 2 500 N, motstånd 500 N. Sökt: största acceleration.'),
       S('Resulterande kraft på den bogserade bilen', P('Repet drar framåt och motståndskrafterna bromsar.'),
         M('F=2\\,500\\ \\text{N}-500\\ \\text{N}=2\\,000\\ \\text{N}')),
       S(N2, M('a=\\dfrac{2\\,000\\ \\text{N}}{1\\,000\\ \\text{kg}}=2{,}0\\ \\text{m/s}^2'))],
      'Accelerationen får högst vara 2,0 m/s².', 'Vilka krafter verkar på bilen som bogseras?', 2,
      None, formaga=('procedur', 'resonemang')),
    U('drivkraften ur ett v–t-diagram', FAM,
      '<p>En bil med massan 1 000 kg startar. Grafen visar bilens fart. Motståndskrafterna på bilen är hela tiden 400 N.</p>'
      '{FIG}<p>Hur stor är drivkraften under de första 10 s, och hur stor är den efter 10 s?</p>',
      Flera([Num(2400, 'N', 24), Num(400, 'N', 4)], ['drivkraft under de första 10 s', 'drivkraft efter 10 s']),
      [S('Accelerationen ur grafen', P('Farten ökar från 0 till 20 m/s på 10 s.'),
         M('a=\\dfrac{20\\ \\text{m/s}}{10\\ \\text{s}}=2{,}0\\ \\text{m/s}^2')),
       S(N2 + ' under de första 10 s', P('Den resulterande kraften är drivkraften minus motståndet.'),
         M('F_d-400\\ \\text{N}=1\\,000\\cdot2{,}0\\ \\text{N}'), M('F_d=2\\,400\\ \\text{N}')),
       S('Konstant fart efter 10 s', P('Farten ändras inte, så den resulterande kraften är noll. Drivkraften är lika stor '
         'som motståndet.'), M('F_d=400\\ \\text{N}'))],
      'Drivkraften är 2 400 N under de första 10 s och 400 N efter 10 s.', 'Hur stor är accelerationen i de två delarna?', 2,
      fig_bil(), formaga=('procedur', 'resonemang')),
    ]


UPPG = uppgifter()
