"""Ma4, trigonometriska ekvationer med formler, andra omgången. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Första omgången (ma4_trig_ekv_formler) tränade substitutionen och faktoriseringen. Området hade ändå bara 13 kort på nivå 1–2.
Här: sista steget efter substitutionen (cos och sin, enhetscirkel), \\(\\tan^2x=3\\), vilka ekvationer som blir
andragradsekvationer i \\(\\sin x\\) (flerval), lösningar ur en tabell, en tappad lösning vid division med \\(\\sin x\\), arean
\\(25\\sin2x\\) i en rätvinklig triangel (figur), \\(\\cos2x=\\frac12\\) i en graf, pröva en lösning (flerval) och
\\(\\cos^2x-\\sin^2x=0\\).
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, mitt_etikett, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, Grad, M, Mangd, P, S, U, cosd, nara, sind
from .ma3c_trig_ekvationer import CX, CY, R, axlar, pkt

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 1, ['2c'], 'trig_ekv_formler'
SUB = 'Trigonometriska ekvationer med andragradssubstitution'
ID = 'Trigonometriska ekvationer med identiteter och faktorisering'
DUBS = 'Dubbla vinkeln för sinus: \\(\\sin2x=2\\sin x\\cos x\\)'
DUBC = 'Dubbla vinkeln för cosinus: \\(\\cos2x=\\cos^2x-\\sin^2x\\)'
ETTAN = 'Trigonometriska ettan: \\(\\sin^2x+\\cos^2x=1\\)'
INT = 'för \\(0^\\circ\\le x&lt;360^\\circ\\)'
G = range(360)


def los(f):
    """Heltalsgrader i [0, 360) där f(x) = 0."""
    return [x for x in G if abs(f(x)) < 1e-9]


# ------------------------------------------------------------------ kontroller
assert los(lambda x: (cosd(x) - 0.5) * (cosd(x) + 1)) == [60, 180, 300]
assert los(lambda x: sind(x) + 0.5) == [210, 330]
assert los(lambda x: (sind(x) ** 2 - 3 * cosd(x) ** 2)) == [60, 120, 240, 300]
TABX = [0, 90, 150, 210, 270, 330]
assert [x for x in TABX if abs(2 * sind(x) ** 2 - sind(x) - 1) < 1e-9] == [90, 210, 330]
assert los(lambda x: sind(x) * cosd(x) - sind(x)) == [0, 180] and los(lambda x: cosd(x) - 1) == [0]
assert [x for x in range(1, 90) if abs(0.5 * 10 * cosd(x) * 10 * sind(x) - 12.5) < 1e-9] == [15, 75]
assert los(lambda x: cosd(2 * x) - 0.5) == [30, 150, 210, 330]
nara(cosd(60) + sind(30), 1)
assert los(lambda x: cosd(x) ** 2 - sind(x) ** 2) == [45, 135, 225, 315]


# ------------------------------------------------------------------ figurer
def fig_halv():
    y = CY + 0.5 * R
    inre = (axlar() + linje((CX - 195, y), (CX + 195, y), ROD, 1.8, '7 5')
            + text(CX - 195, y - 7, 'y = −0,5', 13, 'start', ROD, True)
            + pkt(210, 'P', INK, True, -10, -8, 'end') + pkt(330, 'Q', INK, True, 10, -8, 'start'))
    return svg(420, 250, 'Enhetscirkeln med en vågrät streckad linje y = −0,5. Linjen skär cirkeln i punkten P i tredje kvadranten '
               'och i punkten Q i fjärde kvadranten.', inre)


TAB = ('<table class="data" style="width:100%;max-width:240px;text-align:center"><thead><tr><th scope="col">\\(x\\)</th>'
       '<th scope="col">\\(\\sin x\\)</th></tr></thead><tbody>'
       + ''.join(f'<tr><td>\\({x}^\\circ\\)</td><td>\\({s}\\)</td></tr>'
                 for x, s in zip(TABX, ('0', '1', '0{,}5', '-0{,}5', '-1', '-0{,}5')))
       + '</tbody></table>')
for x, s in zip(TABX, (0, 1, 0.5, -0.5, -1, -0.5)):
    nara(sind(x), s)


def fig_triangel():
    A, B, C = (40, 170), (280, 170), (40 + 240 * cosd(35) ** 2, 170 - 240 * cosd(35) * sind(35))
    inre = (f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.1f},{C[1]:.1f}" fill="#eef4fc" stroke="{BLA}" stroke-width="2.4"/>'
            + ratvinkel(C, 180 + 35, 360 - 55) + vinkelbage(A, 34, 0, 35, 'x', 52, ROD)
            + mitt_etikett(A, B, '10 cm', -1, 14))
    return svg(320, 205, 'En rätvinklig triangel med hypotenusan 10 cm vågrätt längst ner. Den räta vinkeln är uppe. Vinkeln x '
               'sitter nere till vänster.', inre)


def fig_cos2x():
    return graf(420, 220, 0, 380, -1.3, 1.35, [(lambda x: cosd(2 * x) if x <= 360 else None, BLA)],
                [(90, ''), (180, ''), (270, ''), (360, '')], [(-1, '−1'), (1, '1')], hlinjer=[(0.5, ROD, '')],
                marg=(44, 22, 22, 30),
                extra=lambda X, Y: ''.join(text(X(v), Y(-1.3) + 18, f'{v}°', 13, 'middle', '#4a5b6a') for v in (90, 180, 270, 360))
                + text(X(115), Y(0.5) - 8, 'y = 0,5', 13, 'middle', ROD, True),
                etikett='Grafen till y = cos 2x för x från 0° till 360° och den vågräta linjen y = 0,5. Kurvan har perioden 180° '
                        'och skär linjen fyra gånger.')


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('cos x = 1/2 eller cos x = −1', SUB,
      '<p>Alva löser en ekvation med substitutionen \\(t=\\cos x\\). Hon får \\(t=\\frac12\\) eller \\(t=-1\\).</p>'
      f'<p>Bestäm alla lösningar \\(x\\) {INT}.</p>',
      Mangd([Grad(60), Grad(180), Grad(300)], ['x', 'x', 'x']),
      [S('Byt tillbaka: \\(\\cos x=t\\)', M('\\cos x=\\frac12\\quad\\text{eller}\\quad \\cos x=-1')),
       S('\\(\\cos x=\\frac12\\) i första och fjärde kvadranten', M('x=60^\\circ\\quad\\text{eller}\\quad x=360^\\circ-60^\\circ=300^\\circ')),
       S('\\(\\cos x=-1\\) längst till vänster på enhetscirkeln', M('x=180^\\circ'))],
      'Lösningarna är \\(x=60^\\circ\\), \\(180^\\circ\\) och \\(300^\\circ\\).', 'Var på enhetscirkeln är x-koordinaten \\(\\frac12\\)?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('sin x = −0,5 på enhetscirkeln', SUB,
      '<p>Efter en substitution återstår ekvationen \\(\\sin x=-0{,}5\\). Figuren visar enhetscirkeln och linjen \\(y=-0{,}5\\).</p>'
      '{FIG}<p>Vilka vinklar \\(x\\), där \\(0^\\circ\\le x&lt;360^\\circ\\), svarar punkterna P och Q mot?</p>',
      Mangd([Grad(210), Grad(330)], ['x', 'x']),
      [S('Referensvinkeln: \\(\\sin30^\\circ=0{,}5\\)', P('P och Q ligger \\(30^\\circ\\) under x-axeln, eftersom sinus är negativ där.')),
       S('P i tredje kvadranten', M('x=180^\\circ+30^\\circ=210^\\circ')),
       S('Q i fjärde kvadranten', M('x=360^\\circ-30^\\circ=330^\\circ'))],
      'P svarar mot \\(210^\\circ\\) och Q mot \\(330^\\circ\\).', 'För vilken spetsig vinkel är sinus 0,5?', 1,
      fig_halv(), raknare=False, formaga=('begrepp',)),
    U('tan²x = 3', SUB,
      f'<p>Lös ekvationen \\(\\tan^2x=3\\) {INT}.</p>',
      Mangd([Grad(60), Grad(120), Grad(240), Grad(300)], ['x', 'x', 'x', 'x']),
      [S('Dra roten ur båda leden, med båda tecknen', M('\\tan x=\\sqrt3\\quad\\text{eller}\\quad \\tan x=-\\sqrt3')),
       S('Tangens har perioden \\(180^\\circ\\): \\(\\tan(x+180^\\circ)=\\tan x\\)', M('\\tan x=\\sqrt3:\\ x=60^\\circ\\ \\text{eller}\\ 240^\\circ'),
         M('\\tan x=-\\sqrt3:\\ x=120^\\circ\\ \\text{eller}\\ 300^\\circ'))],
      'Lösningarna är \\(x=60^\\circ\\), \\(120^\\circ\\), \\(240^\\circ\\) och \\(300^\\circ\\).',
      'Glöm inte den negativa roten. Vilken period har tangens?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('flerval: vilka ekvationer blir andragradsekvationer i sin x', SUB,
      '<p>Vilka av ekvationerna kan skrivas som en andragradsekvation i \\(\\sin x\\)?</p>',
      Alt([('\\(2\\sin^2x+\\sin x=1\\)', True, 'Med \\(t=\\sin x\\) blir det \\(2t^2+t-1=0\\).'),
           ('\\(\\cos^2x+\\sin x=1\\)', True, 'Med trigonometriska ettan blir \\(\\cos^2x=1-\\sin^2x\\), och då återstår \\(\\sin^2x-\\sin x=0\\).'),
           ('\\(\\sin x=0{,}3\\)', False, 'Den innehåller bara \\(\\sin x\\) i första graden.'),
           ('\\(\\sin x=\\cos x\\)', False, 'Den löses genom att dela med \\(\\cos x\\), så att \\(\\tan x=1\\).')]),
      [S('Med \\(t=\\sin x\\) ska det bli \\(at^2+bt+c=0\\)', P('Den första ekvationen blir direkt'), M('2t^2+t-1=0')),
       S(ETTAN, P('I den andra byts \\(\\cos^2x\\) mot \\(1-\\sin^2x\\).'), M('1-\\sin^2x+\\sin x=1\\ \\Leftrightarrow\\ t^2-t=0')),
       S('De andra två', P('\\(\\sin x=0{,}3\\) är redan av första graden, och \\(\\sin x=\\cos x\\) blir \\(\\tan x=1\\).'))],
      'Det är \\(2\\sin^2x+\\sin x=1\\) och \\(\\cos^2x+\\sin x=1\\).', 'Kan \\(\\cos^2x\\) skrivas med \\(\\sin x\\)?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('lösningar ur en tabell', SUB,
      '<p>Tabellen visar \\(\\sin x\\) för några vinklar.</p>' + TAB
      + '<p>Vilka av vinklarna i tabellen är lösningar till \\(2\\sin^2x-\\sin x=1\\)?</p>',
      Mangd([Grad(90), Grad(210), Grad(330)], ['x', 'x', 'x']),
      [S('Med \\(t=\\sin x\\) blir det en andragradsekvation', M('2t^2-t-1=0\\ \\Leftrightarrow\\ t^2-\\frac12t-\\frac12=0')),
       S('pq-formeln: \\(t=-\\frac p2\\pm\\sqrt{\\left(\\frac p2\\right)^2-q}\\)', M('t=\\frac14\\pm\\sqrt{\\frac1{16}+\\frac12}=\\frac14\\pm\\frac34'),
         M('t=1\\quad\\text{eller}\\quad t=-\\frac12')),
       S('Läs i tabellen var \\(\\sin x\\) är 1 eller \\(-0{,}5\\)', P('\\(\\sin x=1\\) vid \\(90^\\circ\\), och \\(\\sin x=-0{,}5\\) vid \\(210^\\circ\\) och \\(330^\\circ\\).')),
       S('Kontroll med \\(x=210^\\circ\\)', M('2\\cdot0{,}25-(-0{,}5)=0{,}5+0{,}5=1'))],
      'Lösningarna i tabellen är \\(90^\\circ\\), \\(210^\\circ\\) och \\(330^\\circ\\).',
      'Sätt \\(t=\\sin x\\). Vilka värden på \\(t\\) löser ekvationen?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('tappad lösning vid division med sin x', ID,
      '<p>Linnea ska lösa \\(\\sin x\\cos x=\\sin x\\) ' + INT + '. Hon delar båda leden med \\(\\sin x\\) och får '
      '\\(\\cos x=1\\), alltså \\(x=0^\\circ\\).</p><p>Vilken lösning har hon tappat?</p>',
      Grad(180),
      [S('Samla allt på ena sidan och bryt ut \\(\\sin x\\)', M('\\sin x\\cos x-\\sin x=0'), M('\\sin x\\,(\\cos x-1)=0')),
       S('Nollproduktmetoden: en av faktorerna är noll', M('\\sin x=0:\\ x=0^\\circ\\ \\text{eller}\\ 180^\\circ'),
         M('\\cos x=1:\\ x=0^\\circ')),
       S('Varför försvann \\(180^\\circ\\)?', P('Man får inte dela med \\(\\sin x\\) när \\(\\sin x=0\\). Lösningarna där \\(\\sin x=0\\) försvinner då.'))],
      'Hon har tappat \\(x=180^\\circ\\).', 'Bryt ut \\(\\sin x\\) i stället för att dela med det.', 2,
      None, raknare=False, formaga=('resonemang', 'procedur')),
    U('rätvinklig triangel med arean 12,5 cm²', ID,
      '<p>En rätvinklig triangel har hypotenusan 10 cm och arean 12,5 cm². En av de spetsiga vinklarna är \\(x\\).</p>{FIG}'
      '<p>Kateterna är \\(10\\cos x\\) och \\(10\\sin x\\). Hur stor kan vinkeln \\(x\\) vara?</p>',
      Mangd([Grad(15), Grad(75)], ['x', 'x']),
      [S('Arean av en rätvinklig triangel: \\(A=\\frac{ab}2\\)', M('A=\\frac{10\\cos x\\cdot10\\sin x}{2}=50\\sin x\\cos x')),
       S(DUBS, M('50\\sin x\\cos x=25\\cdot2\\sin x\\cos x=25\\sin2x')),
       S('Lös \\(25\\sin2x=12{,}5\\)', M('\\sin2x=0{,}5'), M('2x=30^\\circ\\quad\\text{eller}\\quad 2x=180^\\circ-30^\\circ=150^\\circ')),
       S('Dela med 2', M('x=15^\\circ\\quad\\text{eller}\\quad x=75^\\circ'),
         P('Båda svaren stämmer: de är triangelns två spetsiga vinklar, \\(15^\\circ+75^\\circ=90^\\circ\\).'))],
      'Vinkeln är \\(15^\\circ\\) eller \\(75^\\circ\\).', 'Skriv arean med \\(\\sin x\\) och \\(\\cos x\\). Vilken formel liknar uttrycket?', 2,
      fig_triangel(), raknare=False, formaga=('modellering', 'procedur')),
    U('cos 2x = 0,5 i en graf', ID,
      '<p>Figuren visar grafen till \\(y=\\cos2x\\) och linjen \\(y=0{,}5\\).</p>{FIG}'
      f'<p>Lös ekvationen \\(\\cos2x=0{{,}}5\\) {INT}.</p>',
      Mangd([Grad(30), Grad(150), Grad(210), Grad(330)], ['x', 'x', 'x', 'x']),
      [S('Lös för vinkeln \\(2x\\): \\(\\cos v=0{,}5\\) när \\(v=\\pm60^\\circ+n\\cdot360^\\circ\\)', M('2x=\\pm60^\\circ+n\\cdot360^\\circ')),
       S('Dela med 2, så halveras också perioden', M('x=\\pm30^\\circ+n\\cdot180^\\circ')),
       S('Välj lösningarna i intervallet', M('x=30^\\circ,\\ 150^\\circ,\\ 210^\\circ,\\ 330^\\circ'),
         P('Det stämmer med de fyra skärningspunkterna i figuren.'))],
      'Lösningarna är \\(x=30^\\circ\\), \\(150^\\circ\\), \\(210^\\circ\\) och \\(330^\\circ\\).',
      'Lös först \\(\\cos v=0{,}5\\) för \\(v=2x\\). Hur många skärningspunkter ser du?', 2,
      fig_cos2x(), raknare=False, formaga=('procedur',)),
    U('flerval: är 30° en lösning', ID,
      '<p>Är \\(x=30^\\circ\\) en lösning till ekvationen \\(\\cos2x+\\sin x=1\\)?</p>',
      Alt([('Ja, vänsterledet blir \\(0{,}5+0{,}5=1\\).', True, '\\(\\cos60^\\circ=0{,}5\\) och \\(\\sin30^\\circ=0{,}5\\).'),
           ('Nej, vänsterledet blir \\(\\cos30^\\circ+\\sin30^\\circ\\approx1{,}37\\).', False,
            'Det ska vara \\(\\cos2x=\\cos60^\\circ\\), inte \\(\\cos30^\\circ\\).'),
           ('Nej, vänsterledet blir \\(2\\cos30^\\circ+\\sin30^\\circ\\approx2{,}2\\).', False, '\\(\\cos2x\\) är inte \\(2\\cos x\\).'),
           ('Det går inte att avgöra utan att lösa ekvationen.', False, 'Det räcker att sätta in \\(x=30^\\circ\\) och se om leden blir lika.')]),
      [S('Sätt in \\(x=30^\\circ\\) i vänsterledet', M('\\cos(2\\cdot30^\\circ)+\\sin30^\\circ=\\cos60^\\circ+\\sin30^\\circ')),
       S('Exakta värden', M('=\\frac12+\\frac12=1')),
       S('Jämför med högerledet', P('Båda leden är 1, så \\(x=30^\\circ\\) är en lösning.'))],
      'Ja, \\(x=30^\\circ\\) är en lösning.', 'Sätt in \\(x=30^\\circ\\). Vad blir \\(2x\\)?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('cos²x − sin²x = 0', ID,
      f'<p>Lös ekvationen \\(\\cos^2x-\\sin^2x=0\\) {INT}.</p>',
      Mangd([Grad(45), Grad(135), Grad(225), Grad(315)], ['x', 'x', 'x', 'x']),
      [S(DUBC, M('\\cos^2x-\\sin^2x=0\\ \\Leftrightarrow\\ \\cos2x=0')),
       S('Cosinus är noll vid \\(90^\\circ\\) plus halva varv', M('2x=90^\\circ+n\\cdot180^\\circ'), M('x=45^\\circ+n\\cdot90^\\circ')),
       S('Välj lösningarna i intervallet', M('x=45^\\circ,\\ 135^\\circ,\\ 225^\\circ,\\ 315^\\circ')),
       S('Kontroll med \\(x=135^\\circ\\)', M('\\cos^2135^\\circ=\\sin^2135^\\circ=\\frac12'))],
      'Lösningarna är \\(x=45^\\circ\\), \\(135^\\circ\\), \\(225^\\circ\\) och \\(315^\\circ\\).',
      'Vänsterledet är en av formlerna för \\(\\cos2x\\).', 2,
      None, raknare=False, formaga=('procedur',)),
]
