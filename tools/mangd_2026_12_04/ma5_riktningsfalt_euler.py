"""Ma5, Riktningsfält och Eulers metod. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade mest ”Använd Eulers metod med h = … för y′ = x ± y” och lutningar i punkter utan sammanhang. Här: vid
vilken punkt riktningsfältet är vågrätt (flerval med figur), kaffets avsvalningshastighet, ett Eulersteg för en
befolkning, två Eulersteg för vattnet i en tank, hur många steg som behövs, om Euler ger för litet eller för stort
värde för en konvex lösning (flerval med figur), felet i en elevs Eulersteg och gränshastigheten för ett fallande
föremål med luftmotstånd.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, text
from .fy2_langdkontraktion import pil
from .hjalp import Alt, Antal, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermatf1.js', 4, None, 'riktningsfalt_euler'
FALT = 'Tolka riktningsfält och lösningskurvor'
EULER = 'Eulers metod'
EU = "Eulers metod: \\(y_{n+1}=y_n+h\\cdot y'(x_n,y_n)\\)"
LUT = "Lutningen i en punkt: sätt in punktens koordinater i \\(y'\\)"


def euler(f, x, y, h, n):
    for _ in range(n):
        y += h * f(x, y)
        x += h
    return y


nara(euler(lambda t, p: 0.02 * p, 0, 500, 1, 1), 510)
nara(euler(lambda t, v: 20 - 0.1 * v, 0, 100, 2, 2), 136)
nara(3 + 0.2 * (1 + 3), 3.8)
nara(-0.1 * (80 - 20), -6)
assert (3 - 1) / 0.25 == 8
assert 2 - 2 * 1 == 0  # y' = y − 2x är 0 i (1, 2)


# ------------------------------------------------------------------ figurer
def falt(f, x0, x1, y0, y1, steg=0.5, L=14):
    def rita(X, Y):
        ut = []
        sx = (X(1) - X(0))
        sy = (Y(0) - Y(1))
        x = x0
        while x <= x1 + 1e-9:
            y = y0
            while y <= y1 + 1e-9:
                k = f(x, y)
                dx, dy = sx, k * sy
                n = math.hypot(dx, dy)
                ux, uy = dx / n * L / 2, dy / n * L / 2
                ut.append(linje((X(x) - ux, Y(y) + uy), (X(x) + ux, Y(y) - uy), '#6f8499', 1.6))
                y += steg
            x += steg
        return ''.join(ut)
    return rita


def fig_punkter():
    f = lambda x, y: y - 2 * x  # noqa: E731
    pkt = [(1, 2, 'A'), (2, 1, 'B'), (0, 1, 'C'), (2, 3, 'D')]

    def extra(X, Y):
        s = falt(f, -0.5, 3, -0.5, 4, 0.5, 13)(X, Y)
        for x, y, n in pkt:
            s += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" fill="{ROD}"/>' + text(X(x) + 9, Y(y) - 8, n, 15, 'start', ROD, True)
        return s
    return graf(360, 330, -0.7, 3.3, -0.7, 4.3, [], [(1, '1'), (2, '2'), (3, '3')], [(1, '1'), (2, '2'), (3, '3'), (4, '4')],
                etikett="Riktningsfältet till y' = y − 2x med fyra markerade punkter A = (1, 2), B = (2, 1), C = (0, 1) och D = (2, 3).", extra=extra)


def fig_konvex():
    def extra(X, Y):
        x1, y1 = 1, 1 + 1 * 1  # ett Eulersteg från (0, 1) med h = 1 för y' = y
        return (linje((X(0), Y(1)), (X(x1), Y(y1)), ROD, 2.4, '6 4')
                + f'<circle cx="{X(0):.1f}" cy="{Y(1):.1f}" r="4.5" fill="{INK}"/>'
                + f'<circle cx="{X(x1):.1f}" cy="{Y(y1):.1f}" r="4.5" fill="{ROD}"/>' + text(X(x1) + 8, Y(y1) + 18, 'Eulers punkt', 13, 'start', ROD, True)
                + text(X(1.15), Y(math.e) - 4, 'lösningskurvan', 13, 'start', BLA, True))
    return graf(380, 260, 0, 1.9, 0, 3.4, [(lambda x: math.exp(x) if x <= 1.2 else None, BLA)], [(0.5, '0,5'), (1, '1'), (1.5, '1,5')],
                [(1, '1'), (2, '2'), (3, '3')],
                etikett="Lösningskurvan till y' = y genom (0, 1) och ett Eulersteg med steglängden 1 längs tangenten i startpunkten.", extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vågrätt riktningsstreck i en markerad punkt', FALT,
      "<p>Figuren visar riktningsfältet till differentialekvationen \\(y'=y-2x\\) och fyra punkter.</p>{FIG}"
      '<p>I vilken av punkterna har en lösningskurva lutningen 0?</p>',
      Alt([('A', True, "\\(y'=2-2\\cdot1=0\\)"),
           ('B', False, "\\(y'=1-2\\cdot2=-3\\). Lösningskurvan sjunker brant där."),
           ('C', False, "\\(y'=1-2\\cdot0=1\\). Lösningskurvan stiger där."),
           ('D', False, "\\(y'=3-2\\cdot2=-1\\). Lösningskurvan sjunker där.")]),
      [S(LUT, P("Lutningen 0 betyder att \\(y'=0\\), alltså ett vågrätt streck.")),
       S("Pröva punkterna i \\(y'=y-2x\\)", M("A=(1,2):\\ y'=2-2=0"), M("B=(2,1):\\ y'=1-4=-3"), M("C=(0,1):\\ y'=1-0=1"), M("D=(2,3):\\ y'=3-4=-1"))],
      'Punkten A.', "Sätt in punkternas koordinater i \\(y'=y-2x\\).", 1,
      fig_punkter(), raknare=False, formaga=('begrepp',)),
    U('kaffets avsvalningshastighet', FALT,
      "<p>Temperaturen \\(T\\) (°C) hos en kopp kaffe i ett rum ändras enligt</p><p>\\[T'=-0{,}1(T-20),\\]</p><p>där tiden mäts i minuter.</p>"
      '<p>Hur snabbt ändras temperaturen när kaffet är 80 °C?</p>',
      Num(-6, '°C/min'),
      [S(LUT, M("T'=-0{,}1\\cdot(80-20)=-0{,}1\\cdot60=-6")),
       S('Tolka tecknet', P('Temperaturen sjunker med 6 °C per minut just då. Ju närmare rummets 20 °C, desto långsammare svalnar kaffet.'))],
      'Temperaturen ändras med \\(-6\\) °C/min (den sjunker 6 °C per minut).', 'Sätt in \\(T=80\\) i högerledet.', 1,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Svara i °C/min. En temperatur som sjunker har negativ ändringstakt.'),
    U('ett Eulersteg för en befolkning', EULER,
      "<p>En befolkning \\(P\\) växer enligt \\(P'=0{,}02P\\), där \\(t\\) mäts i år. Vid \\(t=0\\) är \\(P=500\\).</p>"
      '<p>Använd ett Eulersteg med steglängden 1 år för att uppskatta befolkningen efter ett år.</p>',
      Num(510),
      [S(EU, P('Lutningen i startpunkten:'), M("P'(0)=0{,}02\\cdot500=10\\ \\text{per år}")),
       S('Ta ett steg på 1 år', M('P(1)\\approx500+1\\cdot10=510'))],
      'Befolkningen är ungefär 510 efter ett år.', 'Hur mycket ökar befolkningen per år just vid \\(t=0\\)?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('två Eulersteg för vattnet i en tank', EULER,
      "<p>Vattenvolymen \\(V\\) (liter) i en tank ändras enligt \\(V'=20-0{,}1V\\), där \\(t\\) mäts i minuter. Vid \\(t=0\\) är \\(V=100\\).</p>"
      '<p>Använd Eulers metod med steglängden 2 minuter för att uppskatta volymen efter 4 minuter.</p>',
      Num(136, 'liter'),
      [S(EU, P('Två steg om 2 minuter tar oss från \\(t=0\\) till \\(t=4\\).')),
       S('Första steget, från \\(t=0\\)', M("V'=20-0{,}1\\cdot100=10"), M('V(2)\\approx100+2\\cdot10=120')),
       S('Andra steget, från \\(t=2\\)', M("V'=20-0{,}1\\cdot120=8"), M('V(4)\\approx120+2\\cdot8=136'))],
      'Volymen är ungefär 136 liter efter 4 minuter.', 'Räkna ny lutning i början av varje steg.', 2,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Svara i liter.'),
    U('antal steg från x = 1 till x = 3', EULER,
      '<p>Med Eulers metod ska man gå från \\(x=1\\) till \\(x=3\\) med steglängden \\(h=0{,}25\\).</p><p>Hur många steg behövs?</p>',
      Antal(8),
      [S('Antal steg: \\(n=\\dfrac{x_{\\text{slut}}-x_{\\text{start}}}{h}\\)', M('n=\\frac{3-1}{0{,}25}=\\frac{2}{0{,}25}=8'))],
      'Det behövs 8 steg.', 'Hur många gånger får 0,25 plats i intervallets längd?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('för litet eller för stort värde för en konvex kurva', EULER,
      "<p>Figuren visar lösningskurvan till \\(y'=y\\) med \\(y(0)=1\\) och ett Eulersteg med steglängden 1.</p>{FIG}"
      '<p>Blir Eulers uppskattning av \\(y(1)\\) för liten eller för stor?</p>',
      Alt([('För liten, eftersom kurvan böjer uppåt och tangenten hamnar under den.', True,
            'Kurvan blir brantare och brantare, men Eulersteget använder lutningen i början av steget.'),
           ('För stor, eftersom tangenten alltid hamnar ovanför kurvan.', False, 'Det gäller när kurvan böjer nedåt (är konkav).'),
           ('Exakt rätt, eftersom lutningen är rätt i startpunkten.', False, 'Lutningen stämmer bara i startpunkten. Sedan ändras den.'),
           ('Det går inte att avgöra utan att lösa ekvationen.', False, 'Kurvans form räcker: den är konvex, så tangenten ligger under.')]),
      [S(EU, M("y(1)\\approx1+1\\cdot y'(0)=1+1\\cdot1=2")),
       S('Jämför med lösningskurvan', P('Lösningen är \\(y=e^x\\), så \\(y(1)=e\\approx2{,}72\\). Eulers värde 2 är för litet.')),
       S('Varför', P('Kurvan är konvex: lutningen \\(y\'=y\\) växer när \\(y\\) växer. Ett steg längs tangenten följer startlutningen och hamnar under kurvan.'))],
      'För liten. Euler ger 2, men \\(y(1)=e\\approx2{,}72\\).', 'Ligger den streckade tangenten över eller under kurvan?', 2,
      fig_konvex(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('felet i en elevs Eulersteg', EULER,
      "<p>För differentialekvationen \\(y'=x+y\\) gäller \\(y(1)=3\\). Sara tar ett Eulersteg med \\(h=0{,}2\\) och skriver</p>"
      "<p>\\[y(1{,}2)\\approx3+0{,}2\\cdot(1{,}2+3)=3{,}84.\\]</p><p>Vad ska det rätta värdet vara?</p>",
      Num(3.8),
      [S(EU, P('Lutningen ska tas i startpunkten \\((1,\\ 3)\\), inte vid \\(x=1{,}2\\).'), M("y'(1)=1+3=4")),
       S('Rätt steg', M('y(1{,}2)\\approx3+0{,}2\\cdot4=3{,}8')),
       S('Saras fel', P('Hon har använt \\(x=1{,}2\\) i lutningen, alltså slutet av steget.'))],
      'Det rätta värdet är 3,8.', 'I vilken punkt ska lutningen räknas ut?', 2,
      None, raknare=False, formaga=('procedur', 'resonemang')),
    U('gränshastigheten för ett fallande föremål', FALT,
      "<p>Ett föremål faller med luftmotstånd. Farten \\(v\\) (m/s) ändras enligt</p><p>\\[v'=10-0{,}2v.\\]</p>"
      '<p>Föremålet startar med farten 0. Vilken fart närmar sig föremålet efter lång tid?</p>',
      Num(50, 'm/s'),
      [S("Farten slutar ändras när \\(v'=0\\)", M('10-0{,}2v=0\\ \\Rightarrow\\ v=\\frac{10}{0{,}2}=50')),
       S('Tolka riktningsfältet', P("När \\(v&lt;50\\) är \\(v'&gt;0\\), så farten ökar mot 50 m/s. Riktningsstrecken är vågräta längs linjen \\(v=50\\)."))],
      'Farten närmar sig 50 m/s.', "Vad gäller för \\(v'\\) när farten inte längre ändras?", 2,
      None, raknare=False, formaga=('begrepp', 'modellering'), kg='Svara i m/s.'),
]
