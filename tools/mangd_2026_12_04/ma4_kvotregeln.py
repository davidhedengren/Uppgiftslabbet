"""Ma4, kvotregeln. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade nästan bara ”Derivera …” med samma slags kvoter (\\(\\frac{x}{x+1}\\) flera gånger). Här: kvotregeln ur en
tabell, ett teckenfel (flerval), lutningen i origo för \\(\\frac{4x}{x^2+1}\\) (graf), belysningen under en lampa, ett
läkemedel i blodet, bildavståndet för en lins, effekten i en krets, en tangent till \\(\\frac{x+3}{x-1}\\) (graf), ett
fiskbestånd (graf) och om \\(\\frac{x}{x+3}\\) är växande (flerval).
"""
from fractions import Fraction as Fr

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import matt, pil
from .hjalp import Alt, M, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'kvotregeln'
IDPREFIX = 2  # området ligger i kapitel 3 men har id:n 2.x
F = 'Derivering med kvotregeln'
KVOT = 'Kvotregeln: \\(\\left(\\frac uv\\right)\'=\\frac{u\'v-uv\'}{v^2}\\)'

# ------------------------------------------------------------------ kontroller
d = lambda f, x, h=1e-6: (f(x + h) - f(x - h)) / (2 * h)  # noqa: E731
assert Fr(4 * 3 - 6 * 1, 3 ** 2) == Fr(2, 3)
C = lambda t: 20 * t / (t * t + 4)  # noqa: E731
nara(d(C, 1), 2.4)
f3 = lambda x: 4 * x / (x * x + 1)  # noqa: E731
nara(d(f3, 0), 4)
b = lambda a: 10 * a / (a - 10)  # noqa: E731
nara(d(b, 20), -1)
Pk = lambda R: 144 * R / (R + 2) ** 2  # noqa: E731
assert max((r / 100 for r in range(1, 1001)), key=Pk) == 2
E = lambda x: 200 / (x * x + 4)  # noqa: E731
nara(d(E, 2), -12.5)
g = lambda x: (x + 3) / (x - 1)  # noqa: E731
nara(g(3), 3)
nara(d(g, 3), -1)
N = lambda t: 600 * t / (t + 2)  # noqa: E731
nara(d(N, 2), 75)
assert all(d(lambda x: x / (x + 3), x) > 0 for x in (-2.9, -1, 0, 5, 50))


# ------------------------------------------------------------------ figurer
TAB = ('<table class="data" style="width:100%;max-width:240px;text-align:center"><tbody>'
       + ''.join(f'<tr><th scope="row">\\({k}\\)</th><td>{v}</td></tr>'
                 for k, v in (("u(2)", 6), ("u'(2)", 4), ("v(2)", 3), ("v'(2)", 1)))
       + '</tbody></table>')


def fig_puckel():
    return graf(380, 240, -4.2, 4.2, -2.6, 2.6, [(f3, BLA)], [(-3, '−3'), (-1, '−1'), (1, '1'), (3, '3')],
                [(-2, '−2'), (2, '2')], punkter=[(0, 0, True, INK)],
                extra=lambda X, Y: text(X(2), Y(f3(2)) + 24, 'y = f(x)', 13, 'middle', BLA, True),
                etikett='Grafen till f(x) = 4x/(x² + 1). Den går genom origo, har ett maximum 2 vid x = 1 och ett minimum −2 vid '
                        'x = −1, och närmar sig x-axeln långt ut åt båda hållen.')


def fig_hyperbel():
    return graf(340, 280, -1.5, 7.5, -3.5, 8.5,
                [(lambda x: g(x) if abs(x - 1) > 0.36 and -3.5 <= g(x) <= 8.5 else None, BLA),
                 (lambda x: -x + 6 if 0.8 <= x <= 6.6 else None, ROD)],
                [(2, ''), (3, '3'), (5, '5'), (7, '7')], [(3, '3'), (6, '6')], punkter=[(3, 3, True, INK)],
                extra=lambda X, Y: text(X(3) + 10, Y(3) - 10, '(3, 3)', 13, 'start', INK, True),
                etikett='Grafen till y = (x + 3)/(x − 1) med två grenar på var sin sida om x = 1, och en röd rät linje som tangerar '
                        'den högra grenen i punkten (3, 3).')


def fig_lins():
    y0, xl, xo, xb = 82, 190, 70, 300
    inre = (linje((20, y0), (360, y0), '#94a3b8', 1.4, '6 4')
            + f'<ellipse cx="{xl}" cy="{y0}" rx="9" ry="56" fill="#dbeafe" stroke="{BLA}" stroke-width="2"/>'
            + f'<rect x="{xo - 5}" y="{y0 - 38}" width="10" height="38" fill="#fde68a" stroke="{INK}" stroke-width="1.5"/>'
            + f'<path d="M{xo} {y0 - 54} C{xo + 7} {y0 - 46} {xo + 5} {y0 - 40} {xo} {y0 - 40} C{xo - 5} {y0 - 40} {xo - 7} {y0 - 46} {xo} {y0 - 54} Z" fill="#f97316"/>'
            + pil((xb, y0), (xb, y0 + 44), ROD, 2.4)
            + text(xo, 18, 'ljus', 13) + text(xl, 18, 'lins', 13) + text(xb + 8, y0 + 62, 'bild', 13, 'middle', ROD)
            + matt(xo, xl, 160, '<tspan font-style="italic">a</tspan> cm')
            + matt(xl, xb, 160, '<tspan font-style="italic">b</tspan> cm'))
    return svg(380, 180, 'Ett ljus står a cm till vänster om en lins. Bilden av ljuset, upp och ned, hamnar b cm till höger om linsen.', inre)


def fig_fisk():
    def extra(X, Y):
        return (text(X(12.5), Y(600) - 8, 'N = 600', 13, 'middle', ROD, True)
                + text(X(14), Y(N(14)) + 22, 'N(t)', 13, 'middle', BLA, True))
    return graf(380, 240, 0, 23, 0, 700, [(lambda t: N(t) if t <= 22 else None, BLA)],
                [(5, '5'), (10, '10'), (15, '15'), (20, '20')], [(200, '200'), (400, '400'), (600, '')],
                hlinjer=[(600, ROD, '')], xnamn='t (år)', ynamn='N', marg=(52, 22, 22, 34), extra=extra,
                etikett='Grafen till N(t) = 600t/(t + 2) för t från 0 till 22 år. Kurvan stiger snabbt i början och närmar sig sedan '
                        'den streckade linjen N = 600.')


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('kvotregeln ur en tabell', F,
      '<p>Funktionerna \\(u\\) och \\(v\\) har värdena i tabellen.</p>' + TAB
      + '<p>Bestäm derivatan av \\(f(x)=\\dfrac{u(x)}{v(x)}\\) då \\(x=2\\).</p>',
      Expr('2/3'),
      [S(KVOT, M("f'(2)=\\frac{u'(2)\\,v(2)-u(2)\\,v'(2)}{v(2)^2}")),
       S('Sätt in värdena ur tabellen', M("f'(2)=\\frac{4\\cdot3-6\\cdot1}{3^2}=\\frac{6}{9}=\\frac23"))],
      '\\(f\'(2)=\\frac23\\).', 'Vilka fyra värden behövs i kvotregeln?', 1,
      None, raknare=False, formaga=('procedur',), kg='Svara exakt, till exempel som ett bråk.'),
    U('flerval: fel i Saras kvotregel', F,
      '<p>Sara skriver kvotregeln så här:</p><p>\\[\\left(\\frac uv\\right)\'=\\frac{u\'v+uv\'}{v^2}.\\]</p><p>Vad är fel?</p>',
      Alt([('Det ska vara minus i täljaren.', True, 'Rätt är \\(\\frac{u\'v-uv\'}{v^2}\\). Hennes täljare är den från produktregeln.'),
           ('Nämnaren ska vara \\(v\\), inte \\(v^2\\).', False, 'Nämnaren är \\(v^2\\). Med \\(u=1\\), \\(v=x\\) ger det \\(-\\frac1{x^2}\\), som stämmer.'),
           ('Det ska vara \\(\\frac{u\'}{v\'}\\).', False, 'Man får inte derivera täljare och nämnare var för sig.'),
           ('Inget, formeln är rätt.', False, 'För \\(\\frac1x\\) ger hennes formel \\(+\\frac1{x^2}\\), men \\(\\frac1x\\) är avtagande.')]),
      [S(KVOT, P('Kvotregeln har minus i täljaren, och ordningen spelar roll: först \\(u\'v\\), sedan minus \\(uv\'\\).')),
       S('Pröva med \\(f(x)=\\frac1x\\), där \\(u=1\\) och \\(v=x\\)', M("\\text{Rätt: }\\frac{0\\cdot x-1\\cdot1}{x^2}=-\\frac1{x^2}"),
         M("\\text{Saras: }\\frac{0\\cdot x+1\\cdot1}{x^2}=\\frac1{x^2}")),
       S('Slutsats', P('\\(\\frac1x\\) är avtagande för \\(x&gt;0\\), så derivatan måste vara negativ. Saras plustecken är fel.'))],
      'Det ska vara minus i täljaren: \\(\\frac{u\'v-uv\'}{v^2}\\).', 'Pröva formeln på \\(\\frac1x\\), vars derivata du känner.', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('lutningen i origo för 4x/(x²+1)', F,
      '<p>Figuren visar grafen till \\(f(x)=\\dfrac{4x}{x^2+1}\\). Den är brantast i origo.</p>{FIG}<p>Hur stor är lutningen i origo?</p>',
      Num(4),
      [S(KVOT, P('Med \\(u=4x\\) och \\(v=x^2+1\\) är \\(u\'=4\\) och \\(v\'=2x\\).'),
         M("f'(x)=\\frac{4(x^2+1)-4x\\cdot2x}{(x^2+1)^2}=\\frac{4-4x^2}{(x^2+1)^2}")),
       S('Sätt in \\(x=0\\)', M("f'(0)=\\frac{4-0}{1^2}=4")),
       S('Kontroll i figuren', P('Grafen stiger brant genom origo och är nästan rak där, med lutningen ungefär 4.'))],
      'Lutningen i origo är 4.', 'Lutningen är \\(f\'(0)\\). Vad är \\(u\\) och \\(v\\)?', 1,
      fig_puckel(), raknare=False, formaga=('procedur',)),
    U('belysningen under en lampa', F,
      '<p>En lampa hänger över ett bord. Belysningen på bordet \\(x\\) meter från punkten rakt under lampan är</p>'
      '<p>\\[E(x)=\\frac{200}{x^2+4}\\ \\text{lux}.\\]</p><p>Bestäm \\(E\'(2)\\).</p>',
      Num(-12.5),
      [S(KVOT + ' med en konstant täljare', P('Med \\(u=200\\) och \\(v=x^2+4\\) är \\(u\'=0\\) och \\(v\'=2x\\).'),
         M("E'(x)=\\frac{0\\cdot(x^2+4)-200\\cdot2x}{(x^2+4)^2}"), M("E'(x)=-\\frac{400x}{(x^2+4)^2}")),
       S('Sätt in \\(x=2\\)', M("E'(2)=-\\frac{800}{8^2}=-12{,}5")),
       S('Tolkning', P('Två meter från punkten under lampan minskar belysningen med ungefär 12,5 lux per meter man går bort.'))],
      '\\(E\'(2)=-12{,}5\\). Belysningen minskar med 12,5 lux per meter.', 'Täljaren är konstant. Vad blir \\(u\'\\)?', 1,
      None, raknare=False, formaga=('procedur', 'modellering')),
    U('läkemedel i blodet', F,
      '<p>Koncentrationen av ett läkemedel i blodet är</p><p>\\[C(t)=\\frac{20t}{t^2+4}\\ \\text{mg/l},\\]</p>'
      '<p>där \\(t\\) är tiden i timmar efter att Sanna tog tabletten. Bestäm \\(C\'(1)\\) och förklara vad värdet betyder.</p>',
      Num(2.4),
      [S(KVOT, P('Med \\(u=20t\\) och \\(v=t^2+4\\) är \\(u\'=20\\) och \\(v\'=2t\\).'),
         M("C'(t)=\\frac{20(t^2+4)-20t\\cdot2t}{(t^2+4)^2}=\\frac{80-20t^2}{(t^2+4)^2}")),
       S('Sätt in \\(t=1\\)', M("C'(1)=\\frac{80-20}{5^2}=\\frac{60}{25}=2{,}4")),
       S('Tolkning', P('En timme efter tabletten ökar koncentrationen med 2,4 mg/l per timme.'))],
      '\\(C\'(1)=2{,}4\\). Koncentrationen ökar då med 2,4 mg/l per timme.', 'Derivera med \\(u=20t\\) och \\(v=t^2+4\\).', 2,
      None, raknare=False, formaga=('procedur', 'modellering')),
    U('bildavståndet för en lins', F,
      '<p>Lisa flyttar ett ljus framför en lins. När ljuset står \\(a\\) cm från linsen hamnar bilden \\(b\\) cm bakom linsen.</p>{FIG}'
      '<p>Bildavståndet är</p><p>\\[b(a)=\\frac{10a}{a-10},\\qquad a&gt;10.\\]</p><p>Bestäm \\(b\'(20)\\) och förklara vad värdet betyder.</p>',
      Num(-1),
      [S(KVOT, P('Med \\(u=10a\\) och \\(v=a-10\\) är \\(u\'=10\\) och \\(v\'=1\\).'),
         M("b'(a)=\\frac{10(a-10)-10a\\cdot1}{(a-10)^2}=-\\frac{100}{(a-10)^2}")),
       S('Sätt in \\(a=20\\)', M("b'(20)=-\\frac{100}{10^2}=-1")),
       S('Tolkning', P('När ljuset står 20 cm från linsen och flyttas en centimeter längre bort, flyttar sig bilden ungefär en '
                      'centimeter närmare linsen.'))],
      '\\(b\'(20)=-1\\). Bilden flyttar sig lika mycket som ljuset men åt andra hållet.', 'Vad är \\(u\'\\) och \\(v\'\\) när \\(u=10a\\) och \\(v=a-10\\)?', 2,
      fig_lins(), raknare=False, formaga=('procedur', 'modellering')),
    U('största effekten i en krets', F,
      '<p>Ett batteri driver en lampa med resistansen \\(R\\) ohm. Effekten i lampan är</p><p>\\[P(R)=\\frac{144R}{(R+2)^2}\\ \\text{W}.\\]</p>'
      '<p>För vilket \\(R\\) är \\(P\'(R)=0\\)?</p>',
      Num(2, 'Ω'),
      [S(KVOT, P('Med \\(u=144R\\) och \\(v=(R+2)^2\\) är \\(u\'=144\\) och \\(v\'=2(R+2)\\).'),
         M("P'(R)=\\frac{144(R+2)^2-144R\\cdot2(R+2)}{(R+2)^4}")),
       S('Förkorta med \\(R+2\\)', M("P'(R)=\\frac{144(R+2)-288R}{(R+2)^3}"), M("P'(R)=\\frac{144(2-R)}{(R+2)^3}")),
       S('Derivatan är noll när täljaren är noll', M('2-R=0\\ \\Rightarrow\\ R=2'),
         P('För \\(R&lt;2\\) är \\(P\'&gt;0\\) och för \\(R&gt;2\\) är \\(P\'&lt;0\\), så effekten är störst när \\(R=2\\) Ω.'))],
      '\\(P\'(R)=0\\) när \\(R=2\\) Ω. Då ger batteriet störst effekt i lampan.', 'Bryt ut \\(R+2\\) i täljaren innan du sätter den lika med noll.', 2,
      None, raknare=False, formaga=('procedur',)),
    U('tangent till (x + 3)/(x − 1)', F,
      '<p>Figuren visar grafen till \\(y=\\dfrac{x+3}{x-1}\\) och tangenten i punkten \\((3,\\ 3)\\).</p>{FIG}<p>Bestäm tangentens ekvation.</p>',
      Expr('y=-x+6'),
      [S(KVOT, P('Med \\(u=x+3\\) och \\(v=x-1\\) är \\(u\'=v\'=1\\).'),
         M("y'=\\frac{1\\cdot(x-1)-(x+3)\\cdot1}{(x-1)^2}=-\\frac{4}{(x-1)^2}")),
       S('Tangentens lutning i \\(x=3\\)', M("k=-\\frac{4}{2^2}=-1")),
       S('Enpunktsformen: \\(y-y_1=k(x-x_1)\\)', M('y-3=-1\\cdot(x-3)'), M('y=-x+6'))],
      'Tangentens ekvation är \\(y=-x+6\\).', 'Räkna ut derivatan i \\(x=3\\) med kvotregeln.', 2,
      fig_hyperbel(), raknare=False, formaga=('procedur',), kg='Skriv ekvationen som y = kx + m.'),
    U('fiskbestånd i en sjö', F,
      '<p>Fiskar planteras in i en sjö. Antalet fiskar efter \\(t\\) år är ungefär</p><p>\\[N(t)=\\frac{600t}{t+2}.\\]</p>{FIG}'
      '<p>Hur snabbt växer beståndet efter två år?</p>',
      Num(75, 'fiskar/år'),
      [S(KVOT, P('Med \\(u=600t\\) och \\(v=t+2\\) är \\(u\'=600\\) och \\(v\'=1\\).'),
         M("N'(t)=\\frac{600(t+2)-600t}{(t+2)^2}=\\frac{1200}{(t+2)^2}")),
       S('Sätt in \\(t=2\\)', M("N'(2)=\\frac{1200}{4^2}=75")),
       S('Jämför med grafen', P('Derivatan blir mindre när \\(t\\) växer. Grafen planar ut mot 600 fiskar.'))],
      'Efter två år växer beståndet med 75 fiskar per år.', 'Tillväxthastigheten är \\(N\'(2)\\).', 2,
      fig_fisk(), raknare=False, formaga=('procedur', 'modellering')),
    U('flerval: är x/(x + 3) växande', F,
      '<p>Är funktionen \\(f(x)=\\dfrac{x}{x+3}\\) växande för alla \\({x&gt;-3}\\)?</p>',
      Alt([('Ja, eftersom \\(f\'(x)=\\dfrac{3}{(x+3)^2}&gt;0\\).', True, 'Täljaren 3 och kvadraten i nämnaren är positiva.'),
           ('Nej, eftersom \\(f\'(x)=\\dfrac{-3}{(x+3)^2}&lt;0\\).', False, 'Teckenfel: \\(1\\cdot(x+3)-x\\cdot1=3\\), inte \\(-3\\).'),
           ('Bara för \\(x&gt;0\\), eftersom \\(f(x)\\) är negativ för \\(x&lt;0\\).', False,
            'Att funktionen är negativ säger inget om att den växer. Det avgörs av derivatans tecken.'),
           ('Det går inte att avgöra utan en graf.', False, 'Derivatans tecken avgör.')]),
      [S(KVOT, M("f'(x)=\\frac{1\\cdot(x+3)-x\\cdot1}{(x+3)^2}=\\frac{3}{(x+3)^2}")),
       S('Derivatans tecken', P('Täljaren är 3 och nämnaren är en kvadrat, som är positiv för \\(x\\ne-3\\). Alltså är \\(f\'(x)&gt;0\\).')),
       S('Slutsats', P('En funktion med positiv derivata är växande, så \\(f\\) är växande för alla \\({x&gt;-3}\\).'))],
      'Ja, \\(f\'(x)=\\frac{3}{(x+3)^2}&gt;0\\), så \\(f\\) är växande.', 'Bestäm derivatans tecken.', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
]
