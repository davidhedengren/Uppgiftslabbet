"""Ma4, polynomekvationer av högre grad. Tio uppgifter på träningsnivå 1–2 (2026-12-06).

Området hade mest ”Bestäm polynomet med rötterna …” och ”Lös … när en rot är känd”. Här: nollproduktmetoden med
en komplex faktor, en graf som visar den enda reella roten (figur), en låda med given volym där två lösningar inte är
reella (figur), hur många reella rötter ett femtegradspolynom har, substitution \\(t=z^2\\) med både reella och
imaginära rötter, vilket polynom som har givna nollställen (flerval), reella och icke-reella rötter ur en graf
(figur), räntan på ett sparande med GeoGebra, att bryta ut \\(z\\) och faktorsatsen (flerval).
"""
import cmath

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .hjalp import Alt, Flera, M, Mangd, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 5, ['2c'], 'polynomekv_hogre'
IDPREFIX = 4  # området ligger i kapitel 5 men har id:n 4.x
KOMPLEX = 'Polynomekvationer och komplexa rötter'
GRAF = 'Rötter ur grafer och faktorer'
NOLLPROD = 'Nollproduktmetoden: om \\(A\\cdot B=0\\) är \\(A=0\\) eller \\(B=0\\)'
def PQ(v='x'):
    return f'pq-formeln: \\({v}=-\\frac p2\\pm\\sqrt{{\\left(\\frac p2\\right)^2-q}}\\)'
KONJ = 'Reella koefficienter: icke-reella rötter kommer i konjugatpar \\(a\\pm bi\\)'


def p_rot(koef, z):
    return sum(c * z ** (len(koef) - 1 - k) for k, c in enumerate(koef))


def ar_rot(koef, z):
    return abs(p_rot(koef, z)) < 1e-9


# ------------------------------------------------------------------ kontroller
for z in (3, 3j, -3j):
    assert abs((z - 3) * (z * z + 9)) < 1e-9
for z in (1, 2j, -2j):
    assert ar_rot([1, -1, 4, -4], z)
S7 = cmath.sqrt(-7)
for z in (4, -1 + S7, -1 - S7):
    assert ar_rot([1, -2, 0, -32], z)
assert 4 * 4 * (4 - 2) == 32
for z in (1, -1, 2j, -2j):
    assert ar_rot([1, 0, 3, 0, -4], z)
for z in (1, 1j, -1j):
    assert ar_rot([1, -1, 1, -1], z)
assert not ar_rot([1, 1, 1, 1], 1) and not ar_rot([1, 0, 0, -1], 1j) and not ar_rot([1, -1, -1, 1], 1j)


def q4(x):
    return 0.5 * (x + 1) * (x - 2) * (x * x + 1)


assert q4(-1) == 0 and q4(2) == 0 and q4(0.5) < 0
X_RANTA = 1.032618249181541
nara(X_RANTA ** 3 + X_RANTA ** 2 + X_RANTA + 1, 4.2, 1e-9)
nara((X_RANTA - 1) * 100, 3.26, 0.005)
for z in (0, 1 + 1j, 1 - 1j):
    assert ar_rot([1, -2, 2, 0], z)
assert p_rot([1, -3, 4, -12], 2) == -8 and p_rot([1, -3, 4, -12], 3) == 0


# ------------------------------------------------------------------ figurer
def fig_kubik():
    def p(x):
        y = x ** 3 - x ** 2 + 4 * x - 4
        return y if -12 <= y <= 12 else None
    return graf(380, 240, -1.6, 2.6, -12, 12, [(p, BLA)], [(-1, '−1'), (1, '1'), (2, '2')],
                [(-10, '−10'), (5, '5'), (10, '10')], punkter=[(1, 0, True, ROD)],
                etikett='Grafen till p(x) = x³ − x² + 4x − 4. Den är växande och skär x-axeln bara i punkten x = 1, som är markerad.',
                extra=lambda X, Y: text(X(1.9), Y(7.5), 'y = p(x)', 14, 'end', BLA, True))


def fig_fjardegrad():
    def p(x):
        y = q4(x)
        return y if y <= 7 else None
    return graf(380, 230, -1.9, 2.9, -3, 7, [(p, BLA)], [(-1, '−1'), (1, '1'), (2, '2')],
                [(-2, '−2'), (2, '2'), (4, '4'), (6, '6')], punkter=[(-1, 0, True, ROD), (2, 0, True, ROD)],
                etikett='Grafen till ett fjärdegradspolynom. Den skär x-axeln i x = −1 och x = 2 och har ett minsta värde '
                        'strax under −1 mellan dem.', extra=lambda X, Y: text(X(2.3), Y(5), 'y = p(x)', 14, 'end', BLA, True))


def fig_lada():
    x0, y0, b, h, d = 70, 170, 130, 80, 50  # framsidans nedre vänstra hörn, bredd, höjd, djup (snett)
    dx, dy = d * 0.8, -d * 0.6
    fram = f'<rect x="{x0}" y="{y0 - h}" width="{b}" height="{h}" fill="#eef4fc" stroke="{INK}" stroke-width="2"/>'
    topp = (f'<path d="M{x0} {y0 - h} L{x0 + dx} {y0 - h + dy} L{x0 + b + dx} {y0 - h + dy} L{x0 + b} {y0 - h} Z" '
            f'fill="#dfe9f6" stroke="{INK}" stroke-width="2"/>')
    sida = (f'<path d="M{x0 + b} {y0 - h} L{x0 + b + dx} {y0 - h + dy} L{x0 + b + dx} {y0 + dy} L{x0 + b} {y0} Z" '
            f'fill="#d3e0f1" stroke="{INK}" stroke-width="2"/>')
    inre = (topp + sida + fram + text(x0 + b / 2, y0 + 22, 'x', 16, 'middle', BLA, True)
            + text(x0 + b + dx / 2 + 12, y0 + dy / 2 + 14, 'x', 16, 'start', BLA, True)
            + text(x0 - 10, y0 - h / 2 + 5, 'x − 2', 16, 'end', BLA, True)
            + linje((x0 - 4, y0), (x0 - 4, y0 - h), BLA, 1.2))
    return svg(320, 205, 'En låda med kvadratisk botten. Bottnens sidor är x decimeter och höjden är x − 2 decimeter.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('nollproduktmetoden med en komplex faktor', KOMPLEX,
      '<p>Lös ekvationen \\((x-3)(x^2+9)=0\\).</p>',
      Mangd([Expr('3'), Expr('3*i'), Expr('-3*i')], ['x', 'x', 'x']),
      [S(NOLLPROD, M('x-3=0\\quad\\text{eller}\\quad x^2+9=0')),
       S('Den första faktorn ger den reella roten', M('x=3')),
       S('Den andra faktorn: \\(x^2=-9\\) och \\(i^2=-1\\)', M('x=\\pm\\sqrt{-9}=\\pm3i')),
       S('Kontroll av \\(x=3i\\)', M('(3i)^2+9=9i^2+9=-9+9=0\\ \\checkmark'))],
      '\\(x=3\\), \\(x=3i\\) och \\(x=-3i\\).',
      'När är en produkt lika med noll? Vilka tal har kvadraten \\(-9\\)?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('graf som visar den enda reella roten, figur', GRAF,
      '<p>Figuren visar grafen till \\(p(x)=x^3-x^2+4x-4\\).</p>{FIG}<p>Lös ekvationen \\(p(x)=0\\) fullständigt.</p>',
      Mangd([Expr('1'), Expr('2*i'), Expr('-2*i')], ['x', 'x', 'x']),
      [S('Läs av den reella roten i grafen', P('Grafen skär \\(x\\)-axeln bara i \\(x=1\\).'),
         M('p(1)=1-1+4-4=0\\ \\checkmark')),
       S('Faktorisera genom att gruppera termerna', M('x^3-x^2+4x-4=x^2(x-1)+4(x-1)'), M('=(x-1)(x^2+4)'),
         P('Faktorn \\((x-1)\\) hör till roten \\(x=1\\).')),
       S(NOLLPROD, M('x^2+4=0\\ \\Rightarrow\\ x^2=-4\\ \\Rightarrow\\ x=\\pm2i'),
         P('De här två rötterna syns inte i grafen eftersom de inte är reella.'))],
      '\\(x=1\\), \\(x=2i\\) och \\(x=-2i\\).',
      'En rot kan du läsa av. Vilken faktor hör till den? Försök gruppera termerna två och två.', 2,
      fig_kubik(), raknare=False, formaga=('procedur', 'begrepp')),
    U('låda med given volym: de två andra lösningarna', KOMPLEX,
      '<p>Lisa bygger en låda med kvadratisk botten. Bottnens sida är \\(x\\) dm och höjden är 2 dm kortare än sidan. '
      'Lådan ska rymma 32 dm³, och hon får ekvationen</p><p>\\[x^3-2x^2-32=0.\\]</p>{FIG}'
      '<p>Visa att \\(x=4\\) är en lösning och bestäm ekvationens två andra lösningar.</p>',
      Mangd([Expr('-1+i*sqrt(7)'), Expr('-1-i*sqrt(7)')], ['x', 'x']),
      [S('Ekvationen: volym = bottenarea · höjd', M('x\\cdot x\\cdot(x-2)=32\\ \\Rightarrow\\ x^3-2x^2-32=0')),
       S('Sätt in \\(x=4\\)', M('4^3-2\\cdot4^2-32=64-32-32=0\\ \\checkmark')),
       S('Dividera med faktorn \\((x-4)\\)', P('Polynomdivision ger'), M('\\frac{x^3-2x^2-32}{x-4}=x^2+2x+8'),
         M('(x-4)(x^2+2x+8)=x^3-2x^2-32\\ \\checkmark')),
       S(PQ() + ' med \\(p=2,\\ q=8\\)', M('x=-1\\pm\\sqrt{1-8}=-1\\pm\\sqrt{-7}'), M('x=-1\\pm i\\sqrt7')),
       S('Tolka', P('Lådans sida är 4 dm. De två andra lösningarna är inte reella och kan inte vara mått.'))],
      '\\(x=-1+i\\sqrt7\\) och \\(x=-1-i\\sqrt7\\). Lådans sida är 4 dm.',
      'Om \\(x=4\\) är en lösning är \\((x-4)\\) en faktor. Dividera och lös andragradsekvationen som blir kvar.', 2,
      fig_lada(), raknare=False, formaga=('procedur', 'modellering'), kg='Skriv sqrt(7) för √7.'),
    U('antal reella rötter hos ett femtegradspolynom', KOMPLEX,
      '<p>Ett femtegradspolynom med reella koefficienter har rötterna \\(2i\\) och \\(1-i\\). '
      'Hur många reella rötter har polynomet, räknat med multiplicitet?</p>',
      Num(1),
      [S('Ett femtegradspolynom har fem rötter', P('Rötterna räknas med multiplicitet, och komplexa rötter räknas med.')),
       S(KONJ, P('Därför är också \\(-2i\\) och \\(1+i\\) rötter.'), M('2i,\\ -2i,\\ 1-i,\\ 1+i')),
       S('Räkna de rötter som är kvar', M('5-4=1'),
         P('Den sista roten måste vara reell. Annars skulle också dess konjugat vara en rot, och då blir rötterna sex.'))],
      'Polynomet har 1 reell rot.',
      'Vilka fler rötter måste finnas när koefficienterna är reella? Hur många rötter har ett femtegradspolynom?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('substitution t = z²: reella och imaginära rötter', KOMPLEX,
      '<p>Lös ekvationen \\(z^4+3z^2-4=0\\).</p>',
      Mangd([Expr('1'), Expr('-1'), Expr('2*i'), Expr('-2*i')], ['z', 'z', 'z', 'z']),
      [S('Sätt \\(t=z^2\\)', M('t^2+3t-4=0')),
       S(PQ('t') + ' med \\(p=3,\\ q=-4\\)', M('t=-\\frac32\\pm\\sqrt{\\frac94+4}=-\\frac32\\pm\\frac52'), M('t=1\\quad\\text{eller}\\quad t=-4')),
       S('Gå tillbaka till \\(z\\)', M('z^2=1\\ \\Rightarrow\\ z=\\pm1'), M('z^2=-4\\ \\Rightarrow\\ z=\\pm2i')),
       S('Kontroll av \\(z=2i\\)', M('(2i)^4+3(2i)^2-4=16-12-4=0\\ \\checkmark'))],
      '\\(z=\\pm1\\) och \\(z=\\pm2i\\).',
      'Ekvationen innehåller bara \\(z^4\\) och \\(z^2\\). Vad händer om du kallar \\(z^2\\) för \\(t\\)?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('flerval: vilket polynom har nollställena 1, i och −i', KOMPLEX,
      '<p>Vilket polynom har nollställena \\(1\\), \\(i\\) och \\(-i\\)?</p>',
      Alt([('\\(x^3-x^2+x-1\\)', True, 'Det är \\((x-1)(x^2+1)\\). Faktorn \\(x^2+1\\) ger \\(\\pm i\\).'),
           ('\\(x^3+x^2+x+1\\)', False, 'Det är \\((x+1)(x^2+1)\\), så den reella roten är \\(-1\\), inte \\(1\\).'),
           ('\\(x^3-1\\)', False, '\\(1\\) är en rot, men \\(i^3-1=-i-1\\ne0\\).'),
           ('\\(x^3-x^2-x+1\\)', False, 'Det är \\((x-1)^2(x+1)\\), med rötterna \\(1\\), \\(1\\) och \\(-1\\).')]),
      [S('Faktorsatsen: roten \\(a\\) ger faktorn \\((x-a)\\)', M('(x-1)(x-i)(x+i)')),
       S('Konjugaten ger en reell andragradsfaktor', M('(x-i)(x+i)=x^2-i^2=x^2+1')),
       S('Multiplicera ut', M('(x-1)(x^2+1)=x^3+x-x^2-1'), M('=x^3-x^2+x-1'))],
      '\\(x^3-x^2+x-1\\).',
      'Vilka faktorer hör till nollställena? Vad blir \\((x-i)(x+i)\\)?', 1,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('reella och icke-reella rötter ur en graf, figur', GRAF,
      '<p>Figuren visar grafen till ett fjärdegradspolynom \\(p(x)\\) med reella koefficienter. '
      'Båda nollställena i figuren är enkla.</p>{FIG}'
      '<p>Hur många reella och hur många icke-reella rötter har ekvationen \\(p(x)=0\\)?</p>',
      Flera([Num(2), Num(2)], ['reella', 'icke-reella']),
      [S('Ett fjärdegradspolynom har fyra rötter', P('Rötterna räknas med multiplicitet.')),
       S('Reella rötter syns där grafen skär \\(x\\)-axeln', P('Grafen skär axeln i \\(x=-1\\) och \\(x=2\\). Det ger två reella rötter.')),
       S('Resten är icke-reella', M('4-2=2'), P('De två bildar ett konjugatpar, eftersom koefficienterna är reella.'))],
      '2 reella och 2 icke-reella rötter.',
      'Hur många rötter har en fjärdegradsekvation? Vilka av dem syns i grafen?', 1,
      fig_fjardegrad(), raknare=False, formaga=('begrepp',)),
    U('sparande: räntan ur en tredjegradsekvation med GeoGebra', GRAF,
      '<p>Mira sätter in 10 000 kr på ett sparkonto i början av varje år under fyra år. Direkt efter den fjärde '
      'insättningen finns 42 000 kr på kontot. Med förändringsfaktorn \\(x\\) gäller</p>'
      '<p>\\[10\\,000(x^3+x^2+x+1)=42\\,000.\\]</p>'
      '<p>Hur hög är räntan? Använd GeoGebra.</p>',
      Num(3.3, '%', 0.05),
      [S('Förstå ekvationen', P('Den första insättningen har vuxit i tre år, den andra i två och den tredje i ett år.'),
         P('Dela båda leden med 10 000.'), M('x^3+x^2+x+1=4{,}2')),
       S('Lös i GeoGebra', P('Skriv <code>Lös(x^3+x^2+x+1=4.2)</code> eller rita \\(y=x^3+x^2+x+1\\) och \\(y=4{,}2\\) '
                             'och använd Skärning.'),
         M('x\\approx1{,}0326'), P('Ekvationen har bara en reell lösning. De två andra är icke-reella.')),
       S('Förändringsfaktorn ger räntan', M('1{,}0326-1=0{,}0326\\approx3{,}3\\ \\%'))],
      'Räntan är ungefär 3,3 %.',
      'Hur får du räntan ur förändringsfaktorn \\(x\\)?', 2,
      None, raknare=True, geogebra=True, formaga=('procedur', 'modellering'), kg='Avrunda till en decimal.'),
    U('bryt ut z: tredjegradsekvation utan konstantterm', KOMPLEX,
      '<p>Lös ekvationen \\(z^3-2z^2+2z=0\\).</p>',
      Mangd([Expr('0'), Expr('1+i'), Expr('1-i')], ['z', 'z', 'z']),
      [S('Bryt ut \\(z\\), som finns i alla termer', M('z(z^2-2z+2)=0')),
       S(NOLLPROD, M('z=0\\quad\\text{eller}\\quad z^2-2z+2=0')),
       S(PQ('z') + ' med \\(p=-2,\\ q=2\\)', M('z=1\\pm\\sqrt{1-2}=1\\pm\\sqrt{-1}'), M('z=1\\pm i')),
       S('Kontroll av \\(z=1+i\\)', M('(1+i)^2=2i'), M('z^2-2z+2=2i-2-2i+2=0\\ \\checkmark'))],
      '\\(z=0\\), \\(z=1+i\\) och \\(z=1-i\\).',
      'Alla termer innehåller \\(z\\). Vad kan du bryta ut?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('faktorsatsen: är x − 2 en faktor?', GRAF,
      '<p>Är \\(x-2\\) en faktor i \\(p(x)=x^3-3x^2+4x-12\\)? Motivera.</p>',
      Alt([('Nej, eftersom \\(p(2)=-8\\ne0\\).', True, 'Enligt faktorsatsen är \\(x-2\\) en faktor bara om \\(p(2)=0\\).'),
           ('Ja, eftersom 2 delar konstanttermen \\(-12\\).', False, 'Det gäller för alla heltalsrötter, men det räcker inte. '
            'Man måste kontrollera att \\(p(2)=0\\).'),
           ('Ja, eftersom \\(p(2)=0\\).', False, 'Räkna igen: \\(8-12+8-12=-8\\).'),
           ('Nej, ett tredjegradspolynom kan inte ha en faktor av formen \\(x-a\\).', False,
            'Ett tredjegradspolynom med reella koefficienter har alltid minst en reell rot och därmed en sådan faktor.')]),
      [S('Faktorsatsen: \\(x-a\\) är en faktor om och endast om \\(p(a)=0\\)', M('p(2)=2^3-3\\cdot2^2+4\\cdot2-12')),
       S('Räkna ut', M('p(2)=8-12+8-12=-8\\ne0')),
       S('Slutsats', P('\\(x-2\\) är inte en faktor. Däremot är \\(p(3)=27-27+12-12=0\\), så \\(x-3\\) är en faktor: '
                       '\\(p(x)=(x-3)(x^2+4)\\).'))],
      'Nej, \\(x-2\\) är inte en faktor eftersom \\(p(2)=-8\\ne0\\).',
      'Vad ska \\(p(2)\\) vara om \\(x-2\\) är en faktor?', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
]
