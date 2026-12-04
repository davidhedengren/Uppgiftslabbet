"""Ma3c, Derivatans definition. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området bestod mest av ”Använd derivatans definition för att bestämma f'(a) när f(x) = …”. Här: ett stearinljus som
brinner ner (linjär funktion), arean av en kvadratisk platta som värms, en sekants lutning ur en graf, en tabell med
allt mindre h, en bil som startar, rätt differenskvot i en negativ punkt (flerval), en stens medelfart under en
tiondels sekund och ett vanligt fel vid insättningen (flerval).
Enligt beslutet 2026-11-20 är insättning med flera termer och kvadreringsregeln nivå 3. Här används därför bara
linjära funktioner och en enda kvadratterm (eller en kub som eleven inte behöver utveckla).
"""
from .figurer import BLA, INK, ROD, graf, linje, text
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato1.js', 2, ['1b', '1c'], 'derivatans_definition'
DEF = 'Derivatans definition'
TOLK = 'Tolka differenskvoter och gränsvärden'


def kvot(f, a, h):
    return (f(a + h) - f(a)) / h


nara(kvot(lambda t: 12 - 0.5 * t, 4, 1e-6), -0.5, 1e-6)
nara(kvot(lambda s: s * s, 7, 1e-7), 14, 1e-5)
nara(kvot(lambda x: x * x, -1, 4), 2)
for h, v in ((0.1, 12.61), (0.01, 12.0601), (0.001, 12.006001)):
    nara(kvot(lambda x: x ** 3, 2, h), v, 1e-6)
nara(kvot(lambda t: 4 * t * t, 3, 1e-7), 24, 1e-5)
nara(kvot(lambda t: 5 * t * t, 2, 0.1), 20.5, 1e-9)

TAB = ('<table class="data" style="width:100%;max-width:420px;text-align:center"><thead><tr><th scope="col">\\(h\\)</th>'
       '<th scope="col">0,1</th><th scope="col">0,01</th><th scope="col">0,001</th></tr></thead><tbody><tr>'
       '<td>\\(\\dfrac{f(2+h)-f(2)}{h}\\)</td><td>12,61</td><td>12,0601</td><td>12,006001</td></tr></tbody></table>')
DEFF = "Derivatans definition: \\(f'(a)=\\displaystyle\\lim_{h\\to0}\\frac{f(a+h)-f(a)}{h}\\)"


# ------------------------------------------------------------------ figurer
def fig_ljus():
    def ljus(x, hojd, namn):
        top = 170 - hojd
        return (f'<rect x="{x - 16}" y="{top}" width="32" height="{hojd}" rx="3" fill="#f4efe1" stroke="{INK}" stroke-width="1.6"/>'
                + linje((x, top), (x, top - 8), INK, 1.6) + f'<path d="M{x} {top - 26} q8 10 0 18 q-8 -8 0 -18 Z" fill="#f2a93b"/>'
                + text(x, 192, namn, 13, fill=INK, bold=True))
    inre = (linje((40, 170), (380, 170), INK, 2) + ljus(110, 120, 't = 0') + ljus(210, 100, 't = 4 h')
            + text(300, 90, 'L(t) = 12 − 0,5t', 15, fill=BLA, bold=True) + text(300, 112, 'höjd i cm', 13, fill=BLA))
    from .figurer import svg
    return svg(420, 205, 'Ett stearinljus när det tänds och efter fyra timmar. Höjden är L(t) = 12 − 0,5t centimeter.', inre)


def fig_platta():
    from .figurer import svg
    inre = (f'<rect x="120" y="40" width="130" height="130" fill="#dbe4ec" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="120" y="30" width="140" height="140" fill="none" stroke="{ROD}" stroke-width="1.6" stroke-dasharray="6 4"/>'
            + text(185, 190, 's', 16, fill=INK, bold=True) + text(185, 110, 'A = s²', 16, fill=BLA, bold=True)
            + text(270, 60, 'värmd', 13, 'start', ROD, True))
    return svg(420, 205, 'En kvadratisk platta med sidan s. När den värms växer sidan, och den större kvadraten är streckad.', inre)


def fig_sekant():
    def extra(X, Y):
        return (linje((X(-2), Y(2 * -2 + 3)), (X(4), Y(2 * 4 + 3)), ROD, 1.8)
                + text(X(-1) - 10, Y(1) + 4, 'P', 15, 'end', INK, True) + text(X(3) - 10, Y(9) - 4, 'Q', 15, 'end', INK, True))
    return graf(400, 260, -2.5, 4.2, 0, 12, [(lambda x: x * x, BLA)], [(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2'), (3, '3'), (4, '4')],
                [(1, '1'), (3, '3'), (5, '5'), (7, '7'), (9, '9'), (11, '11')], punkter=[(-1, 1, True, INK), (3, 9, True, INK)],
                etikett='Grafen till f(x) = x² med punkterna P = (−1, 1) och Q = (3, 9) och en rät sekant genom dem.', extra=extra)


def fig_negativ():
    def extra(X, Y):
        h = 1.4
        return (linje((X(-1), Y(0)), (X(-1), Y(1)), INK, 1, '4 3') + linje((X(-1 + h), Y(0)), (X(-1 + h), Y((-1 + h) ** 2)), INK, 1, '4 3')
                + text(X(-1), Y(0) + 18, 'a = −1', 13, fill=INK, bold=True) + text(X(-1 + h), Y(0) + 18, '−1 + h', 13, fill=ROD, bold=True)
                + text(X(-1) - 8, Y(1) - 6, 'P', 15, 'end', INK, True) + text(X(-1 + h) + 8, Y((-1 + h) ** 2) - 6, 'Q', 15, 'start', INK, True))
    return graf(400, 230, -2.2, 2.2, -0.6, 4.4, [(lambda x: x * x, BLA)], [], [(1, '1'), (2, '2'), (3, '3'), (4, '4')],
                punkter=[(-1, 1, True, INK), (0.4, 0.16, True, ROD)],
                etikett='Grafen till f(x) = x² med punkten P vid x = −1 och punkten Q vid x = −1 + h.', extra=extra)


def fig_sten():
    from .figurer import svg
    inre = (f'<rect x="40" y="40" width="150" height="18" fill="#a9b4bf"/>' + linje((40, 58), (40, 200), INK, 1.4)
            + ''.join(f'<circle cx="220" cy="{50 + 5 * t * t * 6:.1f}" r="7" fill="#7d6b5a" fill-opacity="{0.35 + 0.3 * (t / 2):.2f}"/>'
                      + text(240, 55 + 5 * t * t * 6, f't = {t} s', 13, 'start', INK) for t in (0, 1, 2))
            + linje((205, 50), (205, 170), BLA, 1.2, '4 3') + text(198, 120, 's(t) = 5t²', 14, 'end', BLA, True))
    return svg(420, 215, 'En sten släpps från en bro. Den faller 5 meter första sekunden och 20 meter på två sekunder.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('ett stearinljus som brinner ner', DEF,
      '<p>Ett stearinljus är 12 cm högt när det tänds. Höjden efter \\(t\\) timmar är \\(L(t)=12-0{,}5t\\) cm.</p>{FIG}'
      "<p>Använd derivatans definition och bestäm \\(L'(4)\\).</p>",
      Num(-0.5, 'cm/h'),
      [S("Derivatans definition: \\(L'(4)=\\displaystyle\\lim_{h\\to0}\\frac{L(4+h)-L(4)}{h}\\)", M('L(4+h)=12-0{,}5(4+h)=10-0{,}5h'), M('L(4)=12-0{,}5\\cdot4=10')),
       S('Förenkla differenskvoten', M('\\frac{L(4+h)-L(4)}{h}=\\frac{10-0{,}5h-10}{h}'), M('=\\frac{-0{,}5h}{h}=-0{,}5')),
       S('Låt \\(h\\to0\\)', M("L'(4)=-0{,}5"),
         P('Ljuset blir 0,5 cm kortare per timme. Kvoten beror inte på \\(h\\), eftersom grafen är en rät linje.'))],
      "\\(L'(4)=-0{,}5\\) cm/h.", 'Sätt in \\(4+h\\) och \\(4\\) i \\(L(t)\\). Vad blir kvar i täljaren?', 1,
      fig_ljus(), raknare=False, formaga=('procedur', 'begrepp')),
    U('arean av en platta som värms', DEF,
      '<p>En kvadratisk metallplatta värms så att sidan växer. Arean är \\(A(s)=s^2\\) cm² när sidan är \\(s\\) cm.</p>{FIG}'
      "<p>Använd derivatans definition och bestäm \\(A'(7)\\).</p>",
      Num(14),
      [S("Derivatans definition: \\(A'(7)=\\displaystyle\\lim_{h\\to0}\\frac{A(7+h)-A(7)}{h}\\)", M('A(7+h)=(7+h)^2=49+14h+h^2'), M('A(7)=49')),
       S('Förenkla differenskvoten', M('\\frac{49+14h+h^2-49}{h}=\\frac{14h+h^2}{h}=14+h')),
       S('Låt \\(h\\to0\\)', M("A'(7)=14"), P('När sidan är 7 cm växer arean med ungefär 14 cm² för varje centimeter som sidan växer.'))],
      "\\(A'(7)=14\\)", 'Skriv differenskvoten och utveckla \\((7+h)^2\\).', 2,
      fig_platta(), raknare=False, formaga=('procedur',)),
    U('en sekants lutning ur en graf', TOLK,
      '<p>Figuren visar grafen till \\(f(x)=x^2\\) och en sekant genom punkterna \\(P\\) och \\(Q\\).</p>{FIG}<p>Bestäm sekantens lutning.</p>',
      Num(2),
      [S('Sekantens lutning är differenskvoten: \\(k=\\dfrac{f(b)-f(a)}{b-a}\\)', P('I figuren är \\(P=(-1,\\,1)\\) och \\(Q=(3,\\,9)\\).'),
         M('k=\\frac{9-1}{3-(-1)}=\\frac84=2')),
       S('Sekanten och derivatan', P('Om \\(Q\\) flyttas längs grafen mot \\(P\\) närmar sig sekantens lutning tangentens lutning i \\(P\\). '
                                     'Det gränsvärdet är derivatan.'))],
      'Sekantens lutning är 2.', 'Läs av koordinaterna för P och Q. Hur räknar du lutningen för en linje genom två punkter?', 1,
      fig_sekant(), raknare=False, formaga=('procedur', 'begrepp')),
    U('differenskvoter med allt mindre h', TOLK,
      '<p>En elev räknar differenskvoten för \\(f(x)=x^3\\) i \\(a=2\\) med allt mindre \\(h\\) i ett kalkylprogram.</p>' + TAB
      + "<p>Vilket värde har \\(f'(2)\\)?</p>",
      Num(12),
      [S(DEFF.replace('(a', '(2').replace('f(a+h)-f(a)', 'f(2+h)-f(2)'),
         P('När \\(h\\) blir tio gånger mindre blir skillnaden mot 12 ungefär tio gånger mindre: 0,61, sedan 0,0601 och 0,006001.'),
         M("f'(2)=12")),
       S('Kontroll: utveckla \\((2+h)^3=8+12h+6h^2+h^3\\)', M('\\frac{(2+h)^3-8}{h}=12+6h+h^2\\ \\to\\ 12'))],
      "\\(f'(2)=12\\)", 'Vilket tal närmar sig kvoterna när \\(h\\) blir mindre och mindre?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('farten för en bil som startar', DEF,
      '<p>En bil startar från stillastående. Efter \\(t\\) sekunder har den kört \\(s(t)=4t^2\\) meter.</p>'
      '<p>Använd derivatans definition och bestäm bilens fart efter 3 sekunder.</p>',
      Num(24, 'm/s'),
      [S("Farten är derivatan av sträckan: \\(s'(3)=\\displaystyle\\lim_{h\\to0}\\frac{s(3+h)-s(3)}{h}\\)",
         M('s(3+h)=4(3+h)^2=4(9+6h+h^2)'), M('s(3+h)=36+24h+4h^2'), M('s(3)=4\\cdot9=36')),
       S('Förenkla differenskvoten', M('\\frac{36+24h+4h^2-36}{h}=\\frac{24h+4h^2}{h}'), M('=24+4h')),
       S('Låt \\(h\\to0\\)', M("s'(3)=24"))],
      'Bilens fart är 24 m/s efter 3 sekunder.', 'Farten är derivatan av sträckan. Skriv differenskvoten med \\(a=3\\).', 2,
      None, raknare=False, formaga=('procedur', 'modellering')),
    U('differenskvoten i en negativ punkt', DEF,
      "<p>För \\(f(x)=x^2\\) ska \\(f'(-1)\\) bestämmas med derivatans definition.</p>{FIG}"
      '<p>Vilket uttryck är differenskvoten \\(\\dfrac{f(-1+h)-f(-1)}{h}\\)?</p>',
      Alt([('\\(\\dfrac{(-1+h)^2-1}{h}\\)', True, '\\(f(-1)=(-1)^2=1\\), och det dras bort.'),
           ('\\(\\dfrac{(-1+h)^2+1}{h}\\)', False, 'Det blir så om man tror att \\(f(-1)=-1\\). Men \\((-1)^2=1\\).'),
           ('\\(\\dfrac{-1+h^2-1}{h}\\)', False, 'Hela \\(-1+h\\) ska kvadreras, inte bara \\(h\\).'),
           ('\\(\\dfrac{(-1+h)^2-1}{-1+h}\\)', False, 'Nämnaren är steget \\(h\\), inte den nya x-koordinaten.')]),
      [S('Differenskvot: \\(\\dfrac{f(a+h)-f(a)}{h}\\) med \\(a=-1\\)', M('f(-1+h)=(-1+h)^2'), M('f(-1)=(-1)^2=1'),
         M('\\frac{f(-1+h)-f(-1)}{h}=\\frac{(-1+h)^2-1}{h}')),
       S('Så fortsätter lösningen', M('\\frac{1-2h+h^2-1}{h}=-2+h'), P("När \\(h\\to0\\) blir \\(f'(-1)=-2\\)."))],
      'Differenskvoten är \\(\\dfrac{(-1+h)^2-1}{h}\\).', 'Vad är \\(f(-1)\\)? Tänk på tecknet när du kvadrerar.', 2,
      fig_negativ(), raknare=False, formaga=('begrepp', 'procedur')),
    U('en stens medelfart under en tiondels sekund', TOLK,
      '<p>En sten släpps från en bro. Efter \\(t\\) sekunder har den fallit \\(s(t)=5t^2\\) meter.</p>{FIG}'
      '<p>Bestäm stenens medelfart mellan \\(t=2\\) s och \\(t=2{,}1\\) s.</p>',
      Num(20.5, 'm/s'),
      [S('Medelfart är en differenskvot: \\(\\bar v=\\dfrac{s(2{,}1)-s(2)}{2{,}1-2}\\)', M('s(2{,}1)=5\\cdot2{,}1^2=22{,}05'), M('s(2)=5\\cdot2^2=20')),
       S('Stenen faller 2,05 m på 0,1 s', M('\\bar v=\\frac{22{,}05-20}{0{,}1}=20{,}5')),
       S('Medelfart och momentanfart', P('Om tidsintervallet görs ännu kortare närmar sig medelfarten momentanfarten vid \\(t=2\\), som är 20 m/s.'))],
      'Medelfarten är 20,5 m/s.', 'Hur långt faller stenen mellan \\(t=2\\) och \\(t=2{,}1\\)? Dela med tiden.', 1,
      fig_sten(), raknare=True, formaga=('procedur', 'modellering')),
    U('ett vanligt fel vid insättningen', DEF,
      "<p>En elev ska bestämma \\(f'(3)\\) för \\(f(x)=x^2\\) med derivatans definition. Eleven skriver \\(f(3+h)=3+h^2\\).</p>"
      '<p>Vad är fel?</p>',
      Alt([('Hela \\(3+h\\) ska kvadreras: \\((3+h)^2=9+6h+h^2\\).', True, 'Man sätter in \\(x=3+h\\) i \\(x^2\\), så hela summan kvadreras.'),
           ('Det ska vara \\(f(3)+f(h)=9+h^2\\).', False, 'Funktionsvärdet av en summa är inte summan av funktionsvärdena.'),
           ('Inget, eftersom \\(h\\) är litet.', False, 'Termen \\(6h\\) försvinner inte före gränsövergången. Det är den som ger derivatan.'),
           ('Det ska vara \\(3(1+h)^2\\).', False, 'Det är inte samma sak som att sätta in \\(x=3+h\\).')]),
      [S('Insättning: \\(f(3+h)=(3+h)^2\\)', P('Uttrycket \\(3+h\\) ersätter \\(x\\), så hela uttrycket kvadreras.'),
         M('(3+h)^2=9+6h+h^2')),
       S('Varför felet spelar roll', M('\\frac{9+6h+h^2-9}{h}=6+h\\ \\to\\ 6'),
         P('Med elevens uttryck blir täljaren \\(3+h^2-9\\), och kvoten saknar gränsvärde. Termen \\(6h\\) ger derivatan.'))],
      'Hela \\(3+h\\) ska kvadreras.', 'Vilket tal ska ersätta \\(x\\) i \\(x^2\\)?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
]
