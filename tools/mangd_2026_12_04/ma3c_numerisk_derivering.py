"""Ma3c, Numerisk derivering. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området bestod mest av ”Rita … i ett digitalt verktyg” (inte självrättande) och ”Bestäm f′(a) när f(x) = …”. Här:
temperaturen i en ugn ur en tabell, vilken differenskvot som är bäst (flerval), en tangents lutning avläst i en graf,
en radiostyrd bils fart ur en mätserie, algernas tillväxthastighet med digitalt verktyg, framåt- och symmetrisk
differenskvot för samma funktion, hur snabbt ett läkemedel bryts ned och vad ett negativt derivatavärde betyder
(flerval).
"""
import math

from .figurer import BLA, INK, ROD, graf, text
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato1.js', 2, ['1b', '1c'], 'numerisk_derivering'
NUM = 'Numerisk derivering och tangenter med digitalt verktyg'
ANA = 'Analysera funktioner med digitalt verktyg'
SYM = "Symmetrisk differenskvot: \\(f'(a)\\approx\\dfrac{f(a+h)-f(a-h)}{2h}\\)"

BIL = (2.1 ** 3 - 1.9 ** 3) / 0.2
ALG = 3 * math.log(1.2) * 1.2 ** 4
LAK = -10 * math.exp(-1)
nara((189 - 180) / 1.0, 9)
nara(BIL, 12.01)
nara(ALG, 1.134, 0.001)
nara(LAK, -3.679, 0.001)
nara((3.1 ** 2 - 9) / 0.1, 6.1)
nara((3.1 ** 2 - 2.9 ** 2) / 0.2, 6.0)
nara((5 - 0) / (4.5 - 2.5), 2.5)  # tangenten y = 2,5x − 6,25 till y = x²/4 i x = 5


def tabell(rubrik, xs, ys):
    h = ''.join(f'<th scope="col">{x}</th>' for x in xs)
    d = ''.join(f'<td>{y}</td>' for y in ys)
    return (f'<table class="data" style="width:100%;max-width:420px;text-align:center"><thead><tr><th scope="col">{rubrik[0]}</th>{h}</tr></thead>'
            f'<tbody><tr><th scope="row">{rubrik[1]}</th>{d}</tr></tbody></table>')


# ------------------------------------------------------------------ figurer
def fig_tangent():
    def tang(x):
        y = 2.5 * x - 6.25
        return y if -1 <= y <= 8.5 else None

    def extra(X, Y):
        s = ''
        for x, y in ((2.5, 0), (4.5, 5)):
            s += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="{ROD}"/>'
        return (s + f'<circle cx="{X(5):.1f}" cy="{Y(6.25):.1f}" r="5" fill="{INK}"/>' + text(X(5) + 10, Y(6.25) + 14, 'P', 15, 'start', INK, True)
                + text(X(1.2), Y(1.5), 'y = f(x)', 14, 'middle', BLA, True) + text(X(3.6), Y(6.6), 'tangent', 14, 'end', ROD, True))
    return graf(380, 300, -0.5, 6.5, -1, 8.5, [(lambda x: x * x / 4 if x * x / 4 <= 8.5 else None, BLA), (tang, ROD)],
                [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5'), (6, '6')], [(2, '2'), (4, '4'), (6, '6'), (8, '8')],
                etikett='Grafen till y = f(x) och tangenten i punkten P där x = 5. Tangenten går genom rutnätspunkterna (2,5; 0) och (4,5; 5).', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('temperaturen i en ugn ur en tabell', NUM,
      '<p>En ugn värms upp. Tabellen visar temperaturen \\(T\\) (°C) vid några tidpunkter \\(t\\) (min).</p>'
      + tabell(('\\(t\\) (min)', '\\(T\\) (°C)'), ['9,5', '10,0', '10,5'], ['180', '185', '189'])
      + "<p>Uppskatta \\(T'(10)\\) med en symmetrisk differenskvot.</p>",
      Num(9, '°C/min'),
      [S(SYM, P('Använd värdena på var sin sida om \\(t=10{,}0\\), alltså \\(h=0{,}5\\).')),
       S('Sätt in tabellvärdena', M("T'(10)\\approx\\frac{T(10{,}5)-T(9{,}5)}{10{,}5-9{,}5}"),
         M('=\\frac{189-180}{1{,}0}=9')),
       S('Tolka', P('Vid \\(t=10\\) min ökar temperaturen med ungefär 9 °C per minut.'))],
      "\\(T'(10)\\approx9\\) °C/min.", 'Använd tidpunkterna på var sin sida om 10,0 min.', 1,
      None, raknare=True, formaga=('procedur',), kg='Svara i °C/min.'),
    U('vilken differenskvot som är bäst', NUM,
      "<p>Vilken differenskvot ger normalt den bästa uppskattningen av \\(f'(3)\\)?</p>",
      Alt([('\\(\\dfrac{f(3{,}01)-f(2{,}99)}{0{,}02}\\)', True, 'Symmetrisk kring 3 och med litet \\(h\\).'),
           ('\\(\\dfrac{f(3{,}5)-f(2{,}5)}{1}\\)', False, 'Symmetrisk, men \\(h=0{,}5\\) är stort, så sekanten kan avvika mycket från tangenten.'),
           ('\\(\\dfrac{f(3)-f(2)}{1}\\)', False, 'Det är sekantens lutning mellan \\(x=2\\) och \\(x=3\\), inte nära lutningen just i 3.'),
           ('\\(\\dfrac{f(3{,}01)+f(2{,}99)}{0{,}02}\\)', False, 'Täljaren ska vara en skillnad mellan funktionsvärdena, inte en summa.')]),
      [S(SYM, P('En liten steglängd \\(h\\) och punkter på båda sidor om \\(a=3\\) ger en sekant som ligger nära tangenten.')),
       S('Jämför alternativen', P('Bara \\(\\frac{f(3{,}01)-f(2{,}99)}{0{,}02}\\) är både symmetrisk kring 3 och har litet \\(h\\) (\\(h=0{,}01\\)).'))],
      'Differenskvoten \\(\\dfrac{f(3{,}01)-f(2{,}99)}{0{,}02}\\).', 'Vilken sekant ligger närmast tangenten i \\(x=3\\)?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('tangentens lutning avläst i en graf', NUM,
      '<p>Figuren visar grafen till \\(y=f(x)\\) och tangenten i punkten P där \\(x=5\\). Tangenten går genom de två markerade rutnätspunkterna.</p>{FIG}'
      "<p>Uppskatta \\(f'(5)\\).</p>",
      Num(2.5),
      [S("Derivatan är tangentens lutning: \\(k=\\dfrac{\\Delta y}{\\Delta x}\\)", P('Läs av två punkter på tangenten: \\((2{,}5;\\ 0)\\) och \\((4{,}5;\\ 5)\\).')),
       S('Beräkna lutningen', M("f'(5)\\approx\\frac{5-0}{4{,}5-2{,}5}=\\frac52=2{,}5"))],
      "\\(f'(5)\\approx2{,}5\\).", 'Läs av två punkter på tangenten, inte på kurvan.', 2,
      fig_tangent(), raknare=False, formaga=('procedur', 'begrepp')),
    U('en radiostyrd bils fart ur en mätserie', NUM,
      '<p>En sensor mäter hur långt en radiostyrd bil har kört. Tabellen visar sträckan \\(s\\) (m) vid några tidpunkter \\(t\\) (s).</p>'
      + tabell(('\\(t\\) (s)', '\\(s\\) (m)'), ['1,9', '2,0', '2,1'], ['6,859', '8,000', '9,261'])
      + '<p>Uppskatta bilens fart vid \\(t=2{,}0\\) s.</p>',
      Num(BIL, 'm/s', 0.006),
      [S("Farten är derivatan \\(s'(t)\\)", P('Använd en symmetrisk differenskvot med \\(h=0{,}1\\).')),
       S(SYM, M("s'(2{,}0)\\approx\\frac{9{,}261-6{,}859}{2{,}1-1{,}9}=\\frac{2{,}402}{0{,}2}=12{,}01"))],
      'Farten är ungefär 12,01 m/s.', 'Farten är sträckans förändringshastighet. Vilka tabellvärden ligger på var sin sida om 2,0 s?', 2,
      None, raknare=True, formaga=('procedur', 'modellering'), kg='Svara i m/s med två decimaler.'),
    U('algernas tillväxthastighet med digitalt verktyg', ANA,
      '<p>En algmatta i en damm täcker arean \\(A(t)=3\\cdot1{,}2^t\\) m², där \\(t\\) är tiden i dygn.</p>'
      '<p>Bestäm med ett digitalt verktyg hur snabbt arean växer efter 4 dygn.</p>',
      Num(ALG, 'm²/dygn', 0.006),
      [S("Tillväxthastigheten är derivatan \\(A'(4)\\)", P('Skriv in \\(A(t)=3\\cdot1{,}2^t\\) och låt verktyget beräkna \\(A\'(4)\\), till exempel med kommandot <code>A\'(4)</code> i GeoGebra.')),
       S('Verktygets värde', M("A'(4)\\approx1{,}13"),
         P('Kontroll med symmetrisk differenskvot: \\(\\frac{A(4{,}01)-A(3{,}99)}{0{,}02}\\approx1{,}13\\).'))],
      'Arean växer med ungefär 1,13 m² per dygn.', 'Tillväxthastigheten är derivatan. Låt verktyget räkna ut den.', 2,
      None, raknare=True, geogebra=True, formaga=('procedur', 'modellering'), kg='Svara i m²/dygn med två decimaler.'),
    U('framåt- och symmetrisk differenskvot', NUM,
      "<p>För \\(f(x)=x^2\\) ger differenskvoten \\(\\dfrac{f(3{,}1)-f(3)}{0{,}1}\\) värdet 6,1.</p>"
      '<p>Vilket värde ger den symmetriska differenskvoten \\(\\dfrac{f(3{,}1)-f(2{,}9)}{0{,}2}\\)?</p>',
      Num(6),
      [S(SYM, M('\\frac{f(3{,}1)-f(2{,}9)}{0{,}2}=\\frac{9{,}61-8{,}41}{0{,}2}'),
         M('=\\frac{1{,}20}{0{,}2}=6{,}0')),
       S("Jämför med \\(f'(3)\\)", P("Derivatan är \\(f'(x)=2x\\), så \\(f'(3)=6\\). Den symmetriska kvoten träffar exakt för en andragradsfunktion, "
                                   'medan kvoten framåt blir 0,1 för stor.'))],
      'Den symmetriska differenskvoten ger 6,0.', 'Beräkna \\(2{,}9^2\\) och \\(3{,}1^2\\).', 2,
      None, raknare=True, formaga=('procedur', 'begrepp')),
    U('hur snabbt ett läkemedel bryts ned', ANA,
      '<p>Koncentrationen av ett läkemedel i blodet är \\(c(t)=50e^{-0{,}2t}\\) mg/l, där \\(t\\) är tiden i timmar efter injektionen.</p>'
      "<p>Bestäm \\(c'(5)\\) med ett digitalt verktyg.</p>",
      Num(LAK, None, 0.006),
      [S("Låt verktyget beräkna derivatan i \\(t=5\\)", P('Skriv in \\(c(t)=50e^{-0{,}2t}\\) och beräkna \\(c\'(5)\\).'), M("c'(5)\\approx-3{,}68")),
       S('Kontroll med deriveringsregel: \\(D\\,e^{kt}=ke^{kt}\\)', M("c'(t)=50\\cdot(-0{,}2)e^{-0{,}2t}=-10e^{-0{,}2t}"),
         M("c'(5)=-10e^{-1}\\approx-3{,}68")),
       S('Tolka', P('Fem timmar efter injektionen minskar koncentrationen med ungefär 3,7 mg/l per timme.'))],
      "\\(c'(5)\\approx-3{,}68\\).", 'Derivatan ska bli negativ. Varför?', 2,
      None, raknare=True, geogebra=True, formaga=('procedur', 'modellering'), kg='Svara med två decimaler.'),
    U('vad ett negativt derivatavärde betyder', NUM,
      "<p>Ett digitalt verktyg ger \\(f'(2)=-0{,}75\\) för en funktion \\(f\\).</p><p>Vad betyder det?</p>",
      Alt([('Grafen lutar nedåt i \\(x=2\\), och tangenten där har lutningen \\(-0{,}75\\).', True, 'Derivatan är tangentens lutning.'),
           ('Funktionsvärdet är \\(-0{,}75\\) när \\(x=2\\).', False, 'Det är \\(f(2)\\), inte \\(f\'(2)\\).'),
           ('Grafen har en minpunkt i \\(x=2\\).', False, 'I en minpunkt är derivatan 0.'),
           ('Grafen skär x-axeln i \\(x=-0{,}75\\).', False, 'Derivatan säger inget om var grafen skär x-axeln.')]),
      [S("Derivatan \\(f'(a)\\) är tangentens lutning i \\(x=a\\)", P("\\(f'(2)=-0{,}75\\) betyder att tangenten i \\(x=2\\) har lutningen \\(-0{,}75\\).")),
       S('Tecknet', P('En negativ lutning betyder att funktionen avtar där: när \\(x\\) ökar en enhet minskar \\(y\\) med ungefär 0,75.'))],
      'Grafen lutar nedåt i \\(x=2\\) med lutningen \\(-0{,}75\\).', 'Vad är derivatan i en punkt för något på grafen?', 1,
      None, raknare=False, formaga=('begrepp',)),
]
