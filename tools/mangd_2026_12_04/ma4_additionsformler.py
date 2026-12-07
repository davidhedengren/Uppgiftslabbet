"""Ma4, additionsformler. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade mest ”Bestäm sin 75° och cos 15° exakt”. Här: vilket uttryck som är \\(\\sin(x+y)\\) (flerval), ett
teckenfel i \\(\\cos(x+y)\\) (flerval), \\(\\sin(u+v)\\) ur två rätvinkliga trianglar (figur), en robotarm som vrids
\\(45^\\circ\\) (figur), \\(\\cos50^\\circ\\cos10^\\circ-\\sin50^\\circ\\sin10^\\circ\\), \\(\\cos(a-b)\\) ur givna värden,
vilken sinusfunktion en graf visar (graf), \\(\\sin(x+45^\\circ)+\\sin(x-45^\\circ)\\), en ekvation med en enda lösning och
komplementvinklar i en rätvinklig triangel (figur).
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, mitt_etikett, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, Flera, Grad, M, Num, P, S, U, cosd, nara, sind
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_komplexa_ortslinjer import plan

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 1, ['2c'], 'additionsformler'
ANV = 'Använda additionsformler för sinus och cosinus'
VISA = 'Visa och förenkla med additionsformler'
SINADD = 'Additionsformeln för sinus: \\(\\sin(u+v)=\\sin u\\cos v+\\cos u\\sin v\\)'
COSADD = 'Additionsformeln för cosinus: \\(\\cos(u+v)=\\cos u\\cos v-\\sin u\\sin v\\)'
COSSUB = 'Subtraktionsformeln för cosinus: \\(\\cos(u-v)=\\cos u\\cos v+\\sin u\\sin v\\)'
KG_BRAK = 'Svara exakt, till exempel som ett bråk.'

# ------------------------------------------------------------------ kontroller
for x, y in ((20, 50), (100, 35)):
    nara(sind(x + y), sind(x) * cosd(y) + cosd(x) * sind(y))
    nara(cosd(x + y), cosd(x) * cosd(y) - sind(x) * sind(y))
U_ = math.degrees(math.atan2(3, 4))
V_ = math.degrees(math.atan2(8, 15))
nara(sind(U_ + V_), 77 / 85)
nara(10 * cosd(U_ + 45), math.sqrt(2))
nara(10 * sind(U_ + 45), 7 * math.sqrt(2))
nara(cosd(50) * cosd(10) - sind(50) * sind(10), 0.5)
A_ = math.degrees(math.atan2(5, 12))
B_ = math.degrees(math.atan2(3, 4))
nara(cosd(A_ - B_), 63 / 65)
for x in (0, 30, 200):
    nara(sind(x) * cosd(60) + cosd(x) * sind(60), sind(x + 60))
    nara(sind(x + 45) + sind(x - 45), math.sqrt(2) * sind(x))
assert [x for x in range(360) if abs(sind(x + 20) - 1) < 1e-12] == [70]
nara(cosd(90 - U_), 0.6)


# ------------------------------------------------------------------ figurer
def triangel(A, kat1, kat2, k, namn, sidor, farg, avst=40):
    """Rätvinklig triangel med vinkeln vid A, närliggande katet kat1 åt höger och motstående kat2 uppåt."""
    B, C = (A[0] + kat1 * k, A[1]), (A[0] + kat1 * k, A[1] - kat2 * k)
    v = math.degrees(math.atan2(kat2, kat1))
    return (f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.1f},{C[1]:.1f}" fill="#eef4fc" stroke="{farg}" stroke-width="2.4"/>'
            + ratvinkel(B, 180, 90) + vinkelbage(A, 26, 0, v, namn, avst, ROD)
            + mitt_etikett(A, B, str(sidor[0]), -1, 12) + mitt_etikett(B, C, str(sidor[1]), -1, 12)
            + mitt_etikett(A, C, str(sidor[2]), 1, 12))


def fig_tva():
    inre = triangel((24, 170), 4, 3, 26, 'u', (4, 3, 5), BLA) + triangel((188, 170), 15, 8, 9, 'v', (15, 8, 17), BLA, 54)
    return svg(350, 200, 'Två rätvinkliga trianglar. Den vänstra har vinkeln u, närliggande katet 4, motstående katet 3 och '
               'hypotenusan 5. Den högra har vinkeln v, närliggande katet 15, motstående katet 8 och hypotenusan 17.', inre)


def fig_robot():
    def extra(X, Y):
        x2, y2 = 10 * cosd(U_ + 45), 10 * sind(U_ + 45)
        return (linje((X(0), Y(0)), (X(8), Y(6)), BLA, 4) + linje((X(0), Y(0)), (X(x2), Y(y2)), BLA, 3, '7 5')
                + f'<circle cx="{X(8):.1f}" cy="{Y(6):.1f}" r="4.5" fill="{BLA}"/>'
                + text(X(8) + 8, Y(6) + 16, '(8, 6)', 13, 'start', INK, True)
                + vinkelbage((X(0), Y(0)), 30, 0, U_, 'v', 46, ROD)
                + vinkelbage((X(0), Y(0)), 62, U_, U_ + 45, '45°', 80, ROD, 13)
                + text(X(1.75), Y(9) + 5, 'efter', 13, 'start', BLA, True))
    return plan(-2, 11, -1, 11, extra, 'Robotarmen går från origo till punkten (8, 6), en sträcka på 10 dm. Vinkeln mellan '
                'armen och den positiva x-axeln är v. En streckad arm visar läget efter att armen vridits 45° moturs.',
                xt=[(v, str(v)) for v in (4, 6, 8, 10)], yt=[(v, str(v)) for v in (2, 4, 6, 8, 10)], w=320)


def fig_graf():
    def extra(X, Y):
        tal = ''.join(text(X(v), Y(-1.3) + 18, f'{v}°', 13, 'middle', '#4a5b6a') for v in (90, 180, 270, 360))
        return tal + text(X(30), Y(1) - 10, '(30°, 1)', 13, 'start', INK, True)
    return graf(420, 220, 0, 380, -1.3, 1.35, [(lambda x: sind(x + 60) if x <= 360 else None, BLA)],
                [(90, ''), (180, ''), (270, ''), (360, '')], [(-1, '−1'), (1, '1')], marg=(44, 22, 22, 30),
                punkter=[(30, 1, True, INK)], xnamn='x', ynamn='y',
                etikett='Grafen till g(x) för x från 0° till 360°. Kurvan går mellan −1 och 1, har ett maximum i (30°, 1) och '
                        'perioden 360°.', extra=extra)


def fig_komplement():
    A, B, C = (60, 160), (220, 160), (220, 40)
    inre = (f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#eef4fc" stroke="{BLA}" stroke-width="2.4"/>'
            + ratvinkel(B, 180, 90) + vinkelbage(A, 34, 0, math.degrees(math.atan2(120, 160)), 'u', 52, ROD)
            + vinkelbage(C, 30, 270 - math.degrees(math.atan2(160, 120)), 270, 'v', 46, ROD))
    return svg(280, 190, 'En rätvinklig triangel med den räta vinkeln nere till höger. De två spetsiga vinklarna är u, nere '
               'till vänster, och v, uppe till höger.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('flerval: vilket uttryck är sin(x + y)', VISA,
      '<p>Vilket uttryck är lika med \\(\\sin(x+y)\\) för alla \\(x\\) och \\(y\\)?</p>',
      Alt([('\\(\\sin x\\cos y+\\cos x\\sin y\\)', True, 'Det är additionsformeln för sinus.'),
           ('\\(\\sin x+\\sin y\\)', False, 'Sinus kan inte delas upp så. För \\(x=y=90^\\circ\\) är \\(\\sin180^\\circ=0\\), men \\(\\sin90^\\circ+\\sin90^\\circ=2\\).'),
           ('\\(\\cos x\\cos y+\\sin x\\sin y\\)', False, 'Det är \\(\\cos(x-y)\\).'),
           ('\\(\\sin x\\cos y-\\cos x\\sin y\\)', False, 'Det är \\(\\sin(x-y)\\). För summan ska det vara plus.')]),
      [S(SINADD, P('Med \\(u=x\\) och \\(v=y\\) blir \\(\\sin(x+y)=\\sin x\\cos y+\\cos x\\sin y\\).')),
       S('Kontroll med \\(x=y=45^\\circ\\)', M('\\sin90^\\circ=1'),
         M('\\sin45^\\circ\\cos45^\\circ+\\cos45^\\circ\\sin45^\\circ=\\tfrac12+\\tfrac12=1'))],
      '\\(\\sin(x+y)=\\sin x\\cos y+\\cos x\\sin y\\).', 'Pröva gärna med \\(x=y=90^\\circ\\) för att utesluta alternativ.', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('sin(u + v) ur två trianglar', ANV,
      '<p>Figuren visar två rätvinkliga trianglar med vinklarna \\(u\\) och \\(v\\).</p>{FIG}<p>Bestäm \\(\\sin(u+v)\\).</p>',
      Expr('77/85'),
      [S('Läs av sinus och cosinus i trianglarna', P('Sinus är motstående katet genom hypotenusan, och cosinus är närliggande katet genom hypotenusan.'),
         M('\\sin u=\\frac35,\\quad \\cos u=\\frac45'), M('\\sin v=\\frac{8}{17},\\quad \\cos v=\\frac{15}{17}')),
       S(SINADD, M('\\sin(u+v)=\\frac35\\cdot\\frac{15}{17}+\\frac45\\cdot\\frac{8}{17}')),
       S('Multiplicera och addera', M('=\\frac{45}{85}+\\frac{32}{85}=\\frac{77}{85}'))],
      '\\(\\sin(u+v)=\\frac{77}{85}\\).', 'Bestäm först \\(\\sin\\) och \\(\\cos\\) för båda vinklarna.', 2,
      fig_tva(), raknare=False, formaga=('procedur',), kg=KG_BRAK),
    U('robotarm som vrids 45°', ANV,
      '<p>En robotarm är 10 dm lång och fäst i origo. Armen pekar först mot punkten \\((8,\\ 6)\\). Sedan vrids den \\(45^\\circ\\) moturs.</p>'
      '{FIG}<p>Var hamnar armens spets?</p>',
      Flera([Expr('sqrt(2)'), Expr('7*sqrt(2)')], ['x', 'y']),
      [S('Vinkeln \\(v\\) i startläget', M('\\cos v=\\frac{8}{10}=0{,}8,\\qquad \\sin v=\\frac{6}{10}=0{,}6'),
         P('Efter vridningen är vinkeln \\(v+45^\\circ\\), och spetsen är \\(\\big(10\\cos(v+45^\\circ),\\ 10\\sin(v+45^\\circ)\\big)\\).')),
       S(COSADD, M('x=10(\\cos v\\cos45^\\circ-\\sin v\\sin45^\\circ)'), M('=10(0{,}8-0{,}6)\\cdot\\frac{\\sqrt2}2=\\sqrt2')),
       S(SINADD, M('y=10(\\sin v\\cos45^\\circ+\\cos v\\sin45^\\circ)'), M('=10(0{,}6+0{,}8)\\cdot\\frac{\\sqrt2}2=7\\sqrt2')),
       S('Kontroll: armen är fortfarande 10 dm', M('x^2+y^2=2+98=100=10^2'))],
      'Spetsen hamnar i \\((\\sqrt2,\\ 7\\sqrt2)\\), ungefär \\((1{,}4;\\ 9{,}9)\\).',
      'Spetsens koordinater är \\(10\\cos(v+45^\\circ)\\) och \\(10\\sin(v+45^\\circ)\\). Vad är \\(\\cos v\\) och \\(\\sin v\\)?', 2,
      fig_robot(), raknare=False, formaga=('modellering', 'procedur'), kg='Svara exakt. Skriv sqrt(2) för √2.'),
    U('formeln baklänges', ANV,
      '<p>Beräkna \\(\\cos50^\\circ\\cos10^\\circ-\\sin50^\\circ\\sin10^\\circ\\).</p>',
      Num(0.5),
      [S(COSADD, P('Uttrycket har precis formens högerled, med \\(u=50^\\circ\\) och \\(v=10^\\circ\\).')),
       S('Skriv som en enda cosinus', M('\\cos50^\\circ\\cos10^\\circ-\\sin50^\\circ\\sin10^\\circ'), M('=\\cos(50^\\circ+10^\\circ)')),
       S('Exakt värde', M('\\cos60^\\circ=\\frac12'))],
      'Värdet är \\(\\frac12=0{,}5\\).', 'Vilken formel har högerledet \\(\\cos u\\cos v-\\sin u\\sin v\\)?', 1,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('cos(a − b) ur givna värden', ANV,
      '<p>För två vinklar gäller</p><p>\\[\\sin a=\\frac{5}{13},\\quad \\cos a=\\frac{12}{13},\\]</p><p>\\[\\sin b=\\frac35,\\quad \\cos b=\\frac45.\\]</p>'
      '<p>Bestäm \\(\\cos(a-b)\\).</p>',
      Expr('63/65'),
      [S(COSSUB, M('\\cos(a-b)=\\frac{12}{13}\\cdot\\frac45+\\frac{5}{13}\\cdot\\frac35')),
       S('Multiplicera och addera', M('=\\frac{48}{65}+\\frac{15}{65}=\\frac{63}{65}'))],
      '\\(\\cos(a-b)=\\frac{63}{65}\\).', 'Vilket tecken står mellan termerna i formeln för \\(\\cos(a-b)\\)?', 1,
      None, raknare=False, formaga=('procedur',), kg=KG_BRAK),
    U('vilken sinusfunktion visar grafen', VISA,
      '<p>Figuren visar grafen till</p><p>\\[g(x)=\\sin x\\cos60^\\circ+\\cos x\\sin60^\\circ.\\]</p>{FIG}'
      '<p>Vilket uttryck är lika med \\(g(x)\\)?</p>',
      Alt([('\\(\\sin(x+60^\\circ)\\)', True, 'Additionsformeln för sinus med \\(u=x\\) och \\(v=60^\\circ\\).'),
           ('\\(\\sin(x-60^\\circ)\\)', False, 'Då skulle det stå minus mellan termerna. Grafen har maximum i \\(x=150^\\circ\\) i så fall.'),
           ('\\(\\sin x+\\sin60^\\circ\\)', False, 'Den funktionen går mellan \\(-1+0{,}87\\) och \\(1+0{,}87\\), men grafen går mellan \\(-1\\) och 1.'),
           ('\\(\\sin(60x)\\)', False, 'Den har perioden \\(6^\\circ\\), men grafen har perioden \\(360^\\circ\\).')]),
      [S(SINADD, M('\\sin x\\cos60^\\circ+\\cos x\\sin60^\\circ=\\sin(x+60^\\circ)')),
       S('Kontroll med grafen', P('\\(\\sin(x+60^\\circ)\\) har maximum när \\(x+60^\\circ=90^\\circ\\), alltså i \\(x=30^\\circ\\). '
                                 'Det stämmer med punkten \\((30^\\circ,\\ 1)\\) i figuren.'))],
      '\\(g(x)=\\sin(x+60^\\circ)\\).', 'Jämför uttrycket med additionsformeln för sinus.', 2,
      fig_graf(), raknare=False, formaga=('begrepp',)),
    U('sin(x + 45°) + sin(x − 45°)', VISA,
      '<p>Förenkla \\(\\sin(x+45^\\circ)+\\sin(x-45^\\circ)\\).</p>',
      Expr('sqrt(2)*sin(x)'),
      [S(SINADD + ' och \\(\\sin(u-v)=\\sin u\\cos v-\\cos u\\sin v\\)',
         M('\\sin(x+45^\\circ)=\\sin x\\cos45^\\circ+\\cos x\\sin45^\\circ'), M('\\sin(x-45^\\circ)=\\sin x\\cos45^\\circ-\\cos x\\sin45^\\circ')),
       S('Addera, så tar \\(\\cos x\\)-termerna ut varandra', M('2\\sin x\\cos45^\\circ=2\\cdot\\frac{\\sqrt2}2\\sin x=\\sqrt2\\sin x')),
       S('Kontroll med \\(x=90^\\circ\\)', M('\\sin135^\\circ+\\sin45^\\circ=\\tfrac{\\sqrt2}2+\\tfrac{\\sqrt2}2=\\sqrt2'))],
      '\\(\\sin(x+45^\\circ)+\\sin(x-45^\\circ)=\\sqrt2\\sin x\\).', 'Utveckla båda termerna. Vilka termer tar ut varandra?', 2,
      None, raknare=False, formaga=('procedur',), kg='Skriv sqrt(2) för √2.'),
    U('teckenfel i cos(x + y)', VISA,
      '<p>Hugo skriver</p><p>\\[\\cos(x+y)=\\cos x\\cos y+\\sin x\\sin y.\\]</p><p>Vad är fel?</p>',
      Alt([('Det ska vara minus mellan termerna.', True,
            '\\(\\cos(x+y)=\\cos x\\cos y-\\sin x\\sin y\\). Hugos högerled är \\(\\cos(x-y)\\).'),
           ('Det ska stå \\(\\sin x\\cos y\\) i stället för \\(\\cos x\\cos y\\).', False, 'Den termen hör till formeln för \\(\\sin(x+y)\\).'),
           ('Det ska vara \\(\\cos x+\\cos y\\).', False, 'Cosinus kan inte delas upp så. För \\(x=y=0^\\circ\\) blir det \\(1\\ne2\\).'),
           ('Inget, formeln är rätt.', False, 'För \\(x=y=90^\\circ\\) är \\(\\cos180^\\circ=-1\\), men Hugos högerled blir \\(0+1=1\\).')]),
      [S(COSADD, P('Additionsformeln för cosinus har minus mellan termerna.')),
       S('Pröva Hugos formel med \\(x=y=90^\\circ\\)', M('\\text{VL}=\\cos180^\\circ=-1'),
         M('\\text{HL}=\\cos90^\\circ\\cos90^\\circ+\\sin90^\\circ\\sin90^\\circ'), M('=0+1=1')),
       S('Slutsats', P('Leden är olika, så formeln är fel. Hugos högerled är formeln för \\(\\cos(x-y)\\).'))],
      'Det ska vara minus: \\(\\cos(x+y)=\\cos x\\cos y-\\sin x\\sin y\\).', 'Pröva formeln med \\(x=y=90^\\circ\\).', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('ekvation med en enda lösning', ANV,
      '<p>Lös ekvationen</p><p>\\[\\sin x\\cos20^\\circ+\\cos x\\sin20^\\circ=1\\]</p><p>för \\(0^\\circ\\le x&lt;360^\\circ\\).</p>',
      Grad(70),
      [S(SINADD, M('\\sin x\\cos20^\\circ+\\cos x\\sin20^\\circ=\\sin(x+20^\\circ)'), M('\\sin(x+20^\\circ)=1')),
       S('Sinus är 1 bara när vinkeln är \\(90^\\circ\\) plus hela varv', M('x+20^\\circ=90^\\circ+n\\cdot360^\\circ'),
         M('x=70^\\circ+n\\cdot360^\\circ')),
       S('Välj lösningarna i intervallet', P('Bara \\(n=0\\) ger ett \\(x\\) mellan \\(0^\\circ\\) och \\(360^\\circ\\).'))],
      '\\(x=70^\\circ\\).', 'Skriv vänsterledet som en enda sinusfunktion.', 2,
      None, raknare=False, formaga=('procedur',)),
    U('komplementvinklar i en rätvinklig triangel', VISA,
      '<p>Figuren visar en rätvinklig triangel med de spetsiga vinklarna \\(u\\) och \\(v\\). Det gäller att \\(\\sin u=0{,}6\\).</p>'
      '{FIG}<p>Bestäm \\(\\cos v\\).</p>',
      Num(0.6),
      [S('Vinkelsumman i en triangel är \\(180^\\circ\\)', M('u+v=180^\\circ-90^\\circ=90^\\circ\\ \\Rightarrow\\ v=90^\\circ-u')),
       S(COSSUB, M('\\cos(90^\\circ-u)=\\cos90^\\circ\\cos u+\\sin90^\\circ\\sin u'), M('=0\\cdot\\cos u+1\\cdot\\sin u=\\sin u')),
       S('Sätt in \\(\\sin u=0{,}6\\)', M('\\cos v=\\sin u=0{,}6'),
         P('Kontroll i triangeln: kateten mittemot \\(u\\) är närliggande katet till \\(v\\), så kvoterna är lika.'))],
      '\\(\\cos v=0{,}6\\).', 'Hur stor är \\(u+v\\)? Skriv \\(v\\) med hjälp av \\(u\\).', 1,
      fig_komplement(), raknare=False, formaga=('begrepp', 'resonemang')),
]
