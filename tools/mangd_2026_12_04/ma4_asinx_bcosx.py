"""Ma4, a sin x + b cos x. Tio uppgifter på träningsnivå 1–2 (2026-12-05).

Området hade mest ”Bestäm amplituden” och ”Skriv på formen R sin(x + v)”. Här: ett pariserhjul där skillnaden mellan
högsta och lägsta läget är \\(2R\\), när vattennivån är högst när omskrivningen är given, att gå baklänges från
\\(R\\sin(x+v)\\) till \\(a\\sin x+b\\cos x\\), att pröva omskrivningar genom att sätta in \\(x=0\\) (flerval), en
ekvation som löses med en given omskrivning, amplitud och period för \\(3\\sin2x+4\\cos2x\\), en gungas lägsta läge
(figur), största och minsta temperatur i ett växthus, fasvinkeln avläst ur en graf (figur) och ett exakt värde
\\(\\sin15^\\circ+\\cos15^\\circ\\) med hjälp av omskrivningen.
"""
import math

from .figurer import BLA, ROD, graf, text
from .hjalp import Alt, Flera, Grad, M, Mangd, Num, P, S, U, cosd, nara, sind
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 2, ['2c'], 'asinx_bcosx'
OM = 'Skriva om kombinationer av sinus och cosinus'
SUM = 'Summor av svängningar i grafer'
R_FORMEL = 'Amplituden: \\(R=\\sqrt{a^2+b^2}\\) för \\(a\\sin x+b\\cos x=R\\sin(x+v)\\)'
ADD = 'Additionsformeln: \\(\\sin(x+v)=\\sin x\\cos v+\\cos x\\sin v\\)'

# ------------------------------------------------------------------ kontroller
nara(math.hypot(12, 5), 13)
assert 20 + 13 - (20 - 13) == 26
V_B = math.degrees(math.atan2(5, 12))
nara(V_B, 22.62, 0.005)
nara(90 - 22.6, 67.4)
nara(10 * cosd(36.87), 8, 0.001)
nara(10 * sind(36.87), 6, 0.001)
ALT_D = {53.1: 5 * sind(53.1), 36.9: 5 * sind(36.9), -53.1: 5 * sind(-53.1)}
assert [v for v, y in ALT_D.items() if abs(y - 4) < 0.01] == [53.1] and abs(7 * sind(53.1) - 4) > 1
nara(5 * cosd(53.13), 3, 0.001)
for x in (0, 120):
    nara(math.sqrt(3) * sind(x) + cosd(x), 1)
nara(2 * cosd(30), math.sqrt(3))
assert [x for x in range(360) if abs(math.sqrt(3) * sind(x) + cosd(x) - 1) < 1e-9] == [0, 120]
nara(math.hypot(3, 4), 5)


def gunga(x):
    return 1.2 + 0.3 * sind(x) - 0.4 * cosd(x)


nara(min(gunga(i / 10) for i in range(3600)), 0.7, 1e-4)
nara(22 + 4, 26)
nara(22 - 4, 18)
nara(2 * sind(60 + 30), 2)
nara(sind(15) + cosd(15), math.sqrt(6) / 2)


# ------------------------------------------------------------------ figurer
XT = [(90, '90°'), (180, '180°'), (270, '270°'), (360, '360°')]


def fig_gunga():
    def extra(X, Y):
        return text(X(250), Y(1.82), 'd(x)', 14, 'middle', BLA, True)
    return graf(400, 230, 0, 380, 0, 2.0, [(lambda x: gunga(x) if x <= 360 else None, BLA)], XT,
                [(0.5, '0,5'), (1, '1'), (1.5, '1,5')], xnamn='x', ynamn='d (m)',
                etikett='Grafen till d(x) för x från 0° till 360°. Kurvan svänger mellan ungefär 0,7 m och 1,7 m. Den är '
                        'lägst strax efter x = 0° och högst strax efter x = 180°.', extra=extra)


def fig_fas():
    def kurva(x):
        return 2 * sind(x + 30) if x <= 345 else None

    def extra(X, Y):
        return (text(X(60) + 10, Y(2) + 2, '(60°, 2)', 14, 'start', ROD, True)
                + text(X(300), Y(1.6), 'y = 2 sin(x + v)', 14, 'middle', BLA, True))
    return graf(400, 230, -30, 380, -2.6, 2.7, [(kurva, BLA)], XT, [(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')],
                punkter=[(60, 2, True, ROD)],
                etikett='Grafen till y = 2 sin(x + v) för x från 0° till 345°. Kurvan har sitt största värde 2 i den '
                        'markerade punkten (60°, 2) och sitt minsta värde −2 vid x = 240°.', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('pariserhjul: skillnaden mellan högsta och lägsta läget', OM,
      '<p>En gondol i ett pariserhjul är på höjden</p><p>\\[h(x)=20+12\\sin x-5\\cos x\\ \\text{m},\\]</p>'
      '<p>där \\(x\\) är hur många grader hjulet har vridits. Hur stor är skillnaden mellan gondolens högsta och lägsta höjd?</p>',
      Num(26, 'm'),
      [S(R_FORMEL, M('R=\\sqrt{12^2+(-5)^2}=\\sqrt{144+25}'), M('=\\sqrt{169}=13'),
         P('Alltså är \\(h(x)=20+13\\sin(x+v)\\) för någon vinkel \\(v\\).')),
       S('Sinus varierar mellan −1 och 1', M('h_{\\max}=20+13=33'), M('h_{\\min}=20-13=7')),
       S('Skillnaden är \\(2R\\)', M('33-7=26'), P('Det är hjulets diameter.'))],
      'Skillnaden är 26 m, vilket är hjulets diameter.',
      'Skriv \\(12\\sin x-5\\cos x\\) som \\(R\\sin(x+v)\\). Du behöver bara \\(R\\).', 2,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Svara i meter.'),
    U('vattennivå: när är den högst, omskrivning given', OM,
      '<p>Vattennivån i en hamn i förhållande till medelnivån är \\(h(x)=12\\sin x+5\\cos x\\) dm, där \\(x\\) är en vinkel '
      'i grader som växer med tiden. Det gäller att</p><p>\\[12\\sin x+5\\cos x=13\\sin(x+22{,}6^\\circ).\\]</p>'
      '<p>För vilket \\(x\\) i intervallet \\(0^\\circ\\le x\\lt360^\\circ\\) är vattennivån som högst?</p>',
      Grad(67.4, None, 0.05),
      [S('\\(13\\sin(x+22{,}6^\\circ)\\) är störst när sinus är 1', M('\\sin(x+22{,}6^\\circ)=1')),
       S('Sinus är 1 för vinkeln \\(90^\\circ\\)', M('x+22{,}6^\\circ=90^\\circ\\ \\Rightarrow\\ x=67{,}4^\\circ'),
         P('Nästa lösning, \\(x=67{,}4^\\circ+360^\\circ\\), ligger utanför intervallet.'))],
      'Vattennivån är som högst för \\(x=67{,}4^\\circ\\), och då är den 13 dm över medelnivån.',
      'För vilken vinkel är sinus som störst?', 2,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Svara i grader med en decimal.'),
    U('baklänges: från R sin(x + v) till a sin x + b cos x', OM,
      '<p>Skriv \\(10\\sin(x+36{,}87^\\circ)\\) på formen \\(a\\sin x+b\\cos x\\).</p>',
      Flera([Num(8, None, 0.01), Num(6, None, 0.01)], ['a', 'b']),
      [S(ADD, M('10\\sin(x+36{,}87^\\circ)'), M('=10\\cos36{,}87^\\circ\\cdot\\sin x+10\\sin36{,}87^\\circ\\cdot\\cos x')),
       S('Beräkna koefficienterna', M('a=10\\cos36{,}87^\\circ\\approx8{,}00'), M('b=10\\sin36{,}87^\\circ\\approx6{,}00')),
       S('Kontroll med amplituden', M('\\sqrt{8^2+6^2}=\\sqrt{100}=10\\ \\checkmark'))],
      '\\(10\\sin(x+36{,}87^\\circ)\\approx8\\sin x+6\\cos x\\).',
      'Använd additionsformeln för \\(\\sin(x+v)\\).', 2,
      None, raknare=True, formaga=('procedur',), kg='Ange a och b med två decimaler.'),
    U('flerval: pröva omskrivningar med x = 0', OM,
      '<p>Moa har skrivit om \\(3\\sin x+4\\cos x\\) på fyra sätt. Vilken omskrivning stämmer? '
      'Sätt in \\(x=0^\\circ\\) i båda uttrycken och jämför.</p>',
      Alt([('\\(5\\sin(x+53{,}1^\\circ)\\)', True, '\\(5\\sin53{,}1^\\circ\\approx4{,}00\\), samma som \\(3\\sin0^\\circ+4\\cos0^\\circ=4\\).'),
           ('\\(5\\sin(x+36{,}9^\\circ)\\)', False, '\\(5\\sin36{,}9^\\circ\\approx3{,}00\\), men värdet ska vara 4. Vinkeln hör till \\(4\\sin x+3\\cos x\\).'),
           ('\\(5\\sin(x-53{,}1^\\circ)\\)', False, '\\(5\\sin(-53{,}1^\\circ)\\approx-4{,}00\\). Tecknet blir fel.'),
           ('\\(7\\sin(x+53{,}1^\\circ)\\)', False, '\\(7\\sin53{,}1^\\circ\\approx5{,}60\\). Amplituden är \\(\\sqrt{3^2+4^2}=5\\), inte 3 + 4.')]),
      [S('Värdet av \\(3\\sin x+4\\cos x\\) för \\(x=0^\\circ\\)', M('3\\cdot0+4\\cdot1=4')),
       S('Sätt in \\(x=0^\\circ\\) i alternativen', M('5\\sin53{,}1^\\circ\\approx4{,}00'), M('5\\sin36{,}9^\\circ\\approx3{,}00'),
         M('5\\sin(-53{,}1^\\circ)\\approx-4{,}00'), M('7\\sin53{,}1^\\circ\\approx5{,}60')),
       S('Bara ett alternativ ger 4', P('Det är \\(5\\sin(x+53{,}1^\\circ)\\). Det stämmer också med \\(R=\\sqrt{3^2+4^2}=5\\).'))],
      '\\(3\\sin x+4\\cos x=5\\sin(x+53{,}1^\\circ)\\).',
      'Vilket värde har \\(3\\sin x+4\\cos x\\) när \\(x=0^\\circ\\)?', 1,
      None, raknare=True, formaga=('procedur', 'resonemang')),
    U('ekvation med given omskrivning', OM,
      '<p>Det gäller att \\(\\sqrt3\\sin x+\\cos x=2\\sin(x+30^\\circ)\\). Lös ekvationen</p>'
      '<p>\\[\\sqrt3\\sin x+\\cos x=1\\]</p><p>för \\(0^\\circ\\le x\\lt360^\\circ\\).</p>',
      Mangd([Grad(0), Grad(120)], ['x', 'x']),
      [S('Byt vänsterledet mot omskrivningen', M('2\\sin(x+30^\\circ)=1\\ \\Rightarrow\\ \\sin(x+30^\\circ)=\\frac12')),
       S('Sinus är \\(\\frac12\\) för \\(30^\\circ\\) och \\(180^\\circ-30^\\circ=150^\\circ\\)',
         M('x+30^\\circ=30^\\circ+n\\cdot360^\\circ'), M('x=n\\cdot360^\\circ'),
         M('x+30^\\circ=150^\\circ+n\\cdot360^\\circ'), M('x=120^\\circ+n\\cdot360^\\circ')),
       S('Välj lösningarna i intervallet', P('\\(x=0^\\circ\\) och \\(x=120^\\circ\\).'),
         M('\\sqrt3\\cdot\\frac{\\sqrt3}2+\\left(-\\frac12\\right)=\\frac32-\\frac12=1\\ \\checkmark'))],
      '\\(x=0^\\circ\\) och \\(x=120^\\circ\\).',
      'Ersätt vänsterledet med \\(2\\sin(x+30^\\circ)\\). Vilka vinklar har sinusvärdet \\(\\frac12\\)?', 2,
      None, raknare=False, formaga=('procedur',), kg='Skriv en lösning i varje fält.'),
    U('amplitud och period för 3 sin 2x + 4 cos 2x', SUM,
      '<p>Bestäm amplitud och period för \\(f(x)=3\\sin2x+4\\cos2x\\), där \\(x\\) mäts i grader.</p>',
      Flera([Num(5), Grad(180)], ['amplitud', 'period']),
      [S(R_FORMEL, P('Formeln gäller också när vinkeln är \\(2x\\).'), M('R=\\sqrt{3^2+4^2}=5'),
         P('Alltså är \\(f(x)=5\\sin(2x+v)\\) för någon vinkel \\(v\\).')),
       S('Perioden för \\(\\sin kx\\) är \\(\\dfrac{360^\\circ}{k}\\)', M('\\frac{360^\\circ}{2}=180^\\circ'))],
      'Amplituden är 5 och perioden är \\(180^\\circ\\).',
      'Faktorn 2 i \\(2x\\) påverkar perioden men inte amplituden.', 2,
      None, raknare=False, formaga=('begrepp', 'procedur'), kg='Ange perioden i grader.'),
    U('gunga: lägsta läget, med figur', SUM,
      '<p>En gunga svänger fram och tillbaka. Sitsens avstånd till marken är</p>'
      '<p>\\[d(x)=1{,}2+0{,}3\\sin x-0{,}4\\cos x\\ \\text{m},\\]</p><p>där \\(x\\) är en vinkel i grader som växer med tiden.</p>'
      '{FIG}<p>Bestäm exakt det minsta avståndet mellan sitsen och marken.</p>',
      Num(0.7, 'm'),
      [S(R_FORMEL, M('R=\\sqrt{0{,}3^2+(-0{,}4)^2}=\\sqrt{0{,}09+0{,}16}'), M('=\\sqrt{0{,}25}=0{,}5'),
         P('Alltså är \\(d(x)=1{,}2+0{,}5\\sin(x+v)\\) för någon vinkel \\(v\\).')),
       S('Minst när sinus är −1', M('d_{\\min}=1{,}2-0{,}5=0{,}7')),
       S('Jämför med figuren', P('Kurvans lägsta punkter ligger strax under 0,75 m.'))],
      'Det minsta avståndet är 0,7 m.',
      'Skriv \\(0{,}3\\sin x-0{,}4\\cos x\\) som \\(R\\sin(x+v)\\). Vilket är det minsta värdet av sinus?', 2,
      fig_gunga(), raknare=False, formaga=('procedur', 'modellering'), kg='Svara i meter.'),
    U('växthus: största och minsta temperatur', SUM,
      '<p>Temperaturen i ett växthus är \\(T(x)=22+4\\sin(x+25^\\circ)\\) °C, där \\(x\\) är en vinkel i grader som växer '
      'med tiden under dygnet. Bestäm den högsta och den lägsta temperaturen.</p>',
      Flera([Num(26, '°C'), Num(18, '°C')], ['högsta', 'lägsta']),
      [S('Sinus varierar mellan −1 och 1', M('-1\\le\\sin(x+25^\\circ)\\le1')),
       S('Multiplicera med 4 och lägg till 22', M('T_{\\max}=22+4\\cdot1=26'), M('T_{\\min}=22+4\\cdot(-1)=18'),
         P('Fasvinkeln \\(25^\\circ\\) påverkar bara när det är varmast, inte hur varmt det blir.'))],
      'Högsta temperaturen är 26 °C och lägsta 18 °C.',
      'Vilket är det största och det minsta värdet av sinus?', 1,
      None, raknare=False, formaga=('begrepp',), kg='Svara i °C.'),
    U('fasvinkeln ur en graf, med figur', SUM,
      '<p>Figuren visar grafen till \\(y=2\\sin(x+v)\\), där \\(0^\\circ\\lt v\\lt90^\\circ\\). '
      'Grafen har sitt största värde i punkten \\((60^\\circ,\\,2)\\).</p>{FIG}<p>Bestäm \\(v\\).</p>',
      Grad(30),
      [S('\\(2\\sin(x+v)\\) är störst när \\(x+v=90^\\circ\\)', M('60^\\circ+v=90^\\circ\\ \\Rightarrow\\ v=30^\\circ')),
       S('Kontroll', M('2\\sin(60^\\circ+30^\\circ)=2\\sin90^\\circ=2\\ \\checkmark'),
         P('Grafen är förskjuten \\(30^\\circ\\) åt vänster jämfört med \\(y=2\\sin x\\), som har sitt största värde vid \\(90^\\circ\\).'))],
      '\\(v=30^\\circ\\).',
      'För vilken vinkel har sinus sitt största värde?', 1,
      fig_fas(), raknare=False, formaga=('begrepp',), kg='Svara i grader.'),
    U('exakt värde av sin 15° + cos 15° med omskrivning', OM,
      '<p>Det gäller att \\(\\sin x+\\cos x=\\sqrt2\\sin(x+45^\\circ)\\).</p>'
      '<p>Använd omskrivningen och bestäm \\(\\sin15^\\circ+\\cos15^\\circ\\) exakt.</p>',
      Expr('sqrt(6)/2'),
      [S('Sätt in \\(x=15^\\circ\\) i omskrivningen', M('\\sin15^\\circ+\\cos15^\\circ=\\sqrt2\\sin(15^\\circ+45^\\circ)'), M('=\\sqrt2\\sin60^\\circ')),
       S('Exakt värde: \\(\\sin60^\\circ=\\dfrac{\\sqrt3}2\\)', M('\\sqrt2\\cdot\\frac{\\sqrt3}{2}=\\frac{\\sqrt6}{2}')),
       S('Kontroll med räknare', M('\\sin15^\\circ+\\cos15^\\circ\\approx0{,}259+0{,}966'), M('=1{,}225\\approx\\frac{\\sqrt6}2'))],
      '\\(\\sin15^\\circ+\\cos15^\\circ=\\dfrac{\\sqrt6}{2}\\).',
      'Vilken vinkel får du i sinus när \\(x=15^\\circ\\)? Den har ett exakt värde.', 2,
      None, raknare=False, formaga=('procedur', 'resonemang'), kg='Svara exakt. Skriv sqrt för roten.'),
]
