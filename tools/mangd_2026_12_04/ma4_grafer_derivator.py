"""Ma4, grafer och derivator. Tio uppgifter på träningsnivå 1–2 (2026-12-06).

Området hade mest ”Grafen visar f′ – ange intervall” och ”Bestäm extrempunkterna till …”. Här: punktens typ ur en
teckentabell, en damms lägsta vattennivå, vilken punkt på en graf som har \\(f'\\lt0\\) och \\(f''\\gt0\\) (flerval
med figur), en terrasspunkt, när försäljningen ökar snabbast (inflexion), extrempunkter när \\(f'\\) har en dubbelrot,
att jämföra \\(f(-1)\\) och \\(f(2)\\) ur grafen till \\(f'\\) (figur), en öppen låda med given volymformel (figur),
andraderivatan i en punkt med vågrät tangent och största och minsta värde på ett slutet intervall.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .hjalp import Alt, Flera, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'grafer_derivator'
IDPREFIX = 2  # området ligger i kapitel 3 men har id:n 2.x
ANALYS = 'Grafanalys med derivata'
EXTREM = 'Extrempunkter, terrasspunkter och inflexion'
POT = "Deriveringsregeln: \\(D\\,x^n=nx^{n-1}\\)"

# ------------------------------------------------------------------ kontroller
h = lambda t: t ** 3 - 12 * t + 20  # noqa: E731
assert 3 * 2 ** 2 - 12 == 0 and h(2) == 4 and h(0) == 20 and h(4) == 36
assert min(h(i / 100) for i in range(401)) == h(2)
f3 = lambda x: x ** 3 - 3 * x  # noqa: E731
d1 = lambda x: 3 * x * x - 3  # noqa: E731
PUNKTER = {'A': -1.5, 'B': -0.5, 'C': 0.5, 'D': 1.5}
ratt = [k for k, x in PUNKTER.items() if d1(x) < 0 and 6 * x > 0]
assert ratt == ['C']
ter = lambda x: x ** 3 - 3 * x ** 2 + 3 * x + 1  # noqa: E731
assert ter(1) == 2 and all(3 * (x - 1) ** 2 >= 0 for x in range(-5, 6))
N = lambda t: -t ** 3 + 12 * t ** 2 + 20  # noqa: E731
dN = lambda t: -3 * t * t + 24 * t  # noqa: E731
assert all(dN(i / 10) >= 0 for i in range(81)) and max(range(81), key=lambda i: dN(i / 10)) == 40
fp = lambda x: (x + 2) ** 2 * (x - 3)  # noqa: E731
assert fp(-2.1) < 0 and fp(-1.9) < 0 and fp(2.9) < 0 and fp(3.1) > 0
g1 = lambda x: 0.5 * (x + 1) * (x - 2)  # noqa: E731
V = lambda x: x * (12 - 2 * x) ** 2  # noqa: E731
assert V(2) == 128 and max(range(1, 600), key=lambda i: V(i / 100)) == 200
f10 = lambda x: x ** 3 - 3 * x ** 2  # noqa: E731
vals = [f10(x) for x in (-1, 0, 2, 4)]
assert vals == [-4, 0, -4, 16]
nara(max(f10(-1 + i / 1000) for i in range(5001)), 16)
nara(min(f10(-1 + i / 1000) for i in range(5001)), -4)

# ------------------------------------------------------------------ figurer
TECKEN = ('<table class="data" style="width:100%;max-width:420px;text-align:center"><thead><tr><th scope="col">\\(x\\)</th>'
          '<th scope="col"></th><th scope="col">\\(-1\\)</th><th scope="col"></th><th scope="col">\\(3\\)</th><th scope="col"></th>'
          '</tr></thead><tbody><tr><td>\\(f\'(x)\\)</td><td>\\(+\\)</td><td>\\(0\\)</td><td>\\(-\\)</td><td>\\(0\\)</td>'
          '<td>\\(+\\)</td></tr></tbody></table>')


def fig_punkter():
    def kurva(x):
        y = f3(x)
        return y if -3 <= y <= 3 else None

    def extra(X, Y):
        ut = ''
        for k, x in PUNKTER.items():
            dy = -10 if f3(x) > 0 else 22
            ut += text(X(x), Y(f3(x)) + dy, k, 15, 'middle', ROD, True)
        return ut + text(X(0.5), Y(2.5), 'y = f(x)', 14, 'start', BLA, True)
    return graf(380, 240, -2.4, 2.4, -3, 3, [(kurva, BLA)], [(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')],
                [(-2, '−2'), (2, '2')], punkter=[(x, f3(x), True, ROD) for x in PUNKTER.values()],
                etikett='Grafen till f(x) med fyra markerade punkter: A vid x = −1,5 och B vid x = −0,5 på den del av grafen '
                        'som ligger över x-axeln, C vid x = 0,5 och D vid x = 1,5 på den del som ligger under x-axeln. '
                        'Grafen har en topp vid x = −1 och en dal vid x = 1.', extra=extra)


def fig_derivata():
    def kurva(x):
        return g1(x)
    return graf(380, 230, -2.5, 3.5, -2, 4, [(kurva, BLA)], [(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2'), (3, '3')],
                [(1, '1'), (2, '2'), (3, '3')], punkter=[(-1, 0, True, ROD), (2, 0, True, ROD)],
                etikett="Grafen till derivatan f′(x). Den är en uppåtvänd parabel som skär x-axeln i x = −1 och x = 2. "
                        "Derivatan är positiv utanför intervallet och negativ mellan −1 och 2.",
                extra=lambda X, Y: text(X(-1.6), Y(3.5), "y = f′(x)", 14, 'middle', BLA, True))


def fig_plat():
    x0, y0, s, k = 70, 25, 170, 28  # plåtens hörn, sida och hörnrutornas sida i bilden
    ut = f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="#eef4fc" stroke="{INK}" stroke-width="2"/>'
    for cx, cy in ((x0, y0), (x0 + s - k, y0), (x0, y0 + s - k), (x0 + s - k, y0 + s - k)):
        ut += f'<rect x="{cx}" y="{cy}" width="{k}" height="{k}" fill="#f6d7d3" stroke="{ROD}" stroke-width="1.6"/>'
    for a in (k, s - k):
        ut += linje((x0 + a, y0 + k), (x0 + a, y0 + s - k), '#8a96a3', 1.4, '6 4')
        ut += linje((x0 + k, y0 + a), (x0 + s - k, y0 + a), '#8a96a3', 1.4, '6 4')
    ut += (text(x0 + k / 2, y0 + k / 2 + 5, 'x', 15, 'middle', ROD, True)
           + text(x0 + s - k / 2, y0 + k / 2 + 5, 'x', 15, 'middle', ROD, True)
           + text(x0 + s / 2, y0 + s + 22, '12 cm', 15, 'middle', INK, True)
           + text(x0 + s + 10, y0 + s / 2 + 5, '12 cm', 15, 'start', INK, True))
    return svg(330, 230, 'En kvadratisk plåt med sidan 12 cm. I varje hörn klipps en kvadrat med sidan x bort, och kanterna viks '
               'upp längs de streckade linjerna.', ut)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('punktens typ ur en teckentabell', EXTREM,
      "<p>Teckentabellen visar tecknet på \\(f'(x)\\) för en funktion \\(f\\).</p>" + TECKEN
      + '<p>Vilken typ av punkt har grafen till \\(f\\) i \\(x=3\\)?</p>',
      Alt([('En minimipunkt', True, "\\(f'\\) byter tecken från minus till plus, så \\(f\\) slutar avta och börjar växa."),
           ('En maximipunkt', False, 'En maximipunkt finns i \\(x=-1\\), där tecknet går från plus till minus.'),
           ('En terrasspunkt', False, "I en terrasspunkt har \\(f'\\) samma tecken på båda sidor om nollstället."),
           ('En inflexionspunkt', False, "Teckentabellen för \\(f'\\) visar extrempunkter. Inflexion avgörs av \\(f''\\).")]),
      [S("Läs av tecknet på \\(f'\\) runt \\(x=3\\)", P("Till vänster är \\(f'(x)\\lt0\\), så \\(f\\) avtar. Till höger är "
                                                      "\\(f'(x)\\gt0\\), så \\(f\\) växer.")),
       S('Avtagande följt av växande ger en dal', P('Grafen har en minimipunkt i \\(x=3\\).')),
       S('Jämför med \\(x=-1\\)', P('Där går tecknet från \\(+\\) till \\(-\\). Det är en maximipunkt.'))],
      'Grafen har en minimipunkt i \\(x=3\\).',
      "Växer eller avtar \\(f\\) strax före och strax efter \\(x=3\\)?", 1,
      None, raknare=False, formaga=('begrepp',)),
    U('dammens lägsta vattennivå', ANALYS,
      '<p>Vattennivån i en damm under fyra dygn är</p><p>\\[h(t)=t^3-12t+20\\ \\text{dm},\\qquad 0\\le t\\le4,\\]</p>'
      '<p>där \\(t\\) är tiden i dygn. När är vattennivån som lägst, och hur låg är den då?</p>',
      Flera([Num(2, 'dygn'), Num(4, 'dm')], ['tid', 'nivå']),
      [S(POT, M("h'(t)=3t^2-12")),
       S("Lägsta punkten där \\(h'(t)=0\\)", M('3t^2-12=0\\ \\Rightarrow\\ t^2=4\\ \\Rightarrow\\ t=2'),
         P('\\(t=-2\\) ligger utanför intervallet.')),
       S("Tecknet på \\(h'\\) visar att det är ett minimum", M("h'(1)=-9\\lt0,\\qquad h'(3)=15\\gt0"),
         P('Nivån sjunker före \\(t=2\\) och stiger efter.')),
       S('Vattennivån vid \\(t=2\\), jämfört med ändpunkterna', M('h(2)=8-24+20=4'), M('h(0)=20,\\qquad h(4)=36'))],
      'Vattennivån är lägst efter 2 dygn, och då är den 4 dm.',
      'Var har \\(h(t)\\) en vågrät tangent? Glöm inte att jämföra med ändpunkterna.', 2,
      None, raknare=False, formaga=('procedur', 'modellering')),
    U("flerval: punkten där f' är negativ och f'' positiv, figur", EXTREM,
      "<p>Figuren visar grafen till \\(f\\) med fyra markerade punkter.</p>{FIG}"
      "<p>I vilken punkt gäller både \\(f'(x)\\lt0\\) och \\(f''(x)\\gt0\\)?</p>",
      Alt([('Punkten C', True, 'Grafen lutar nedåt (avtar) och böjer sig uppåt mot dalen. Den är konvex där.'),
           ('Punkten B', False, "Grafen avtar i B, så \\(f'\\lt0\\), men den är böjd nedåt efter toppen, så \\(f''\\lt0\\)."),
           ('Punkten A', False, "Grafen växer i A, så \\(f'\\gt0\\)."),
           ('Punkten D', False, "Grafen växer i D efter dalen, så \\(f'\\gt0\\).")]),
      [S("\\(f'(x)\\lt0\\): grafen avtar", P('Grafen avtar mellan toppen och dalen, alltså i B och C.')),
       S("\\(f''(x)\\gt0\\): grafen är böjd uppåt (konvex)", P('Efter inflexionspunkten mitt emellan toppen och dalen böjer grafen '
                                                              'uppåt. Det gäller C men inte B.')),
       S('Båda villkoren', P('Bara punkten C uppfyller båda.'))],
      'Punkten C.',
      "Vad säger tecknet på \\(f'\\) om lutningen? Vad säger tecknet på \\(f''\\) om hur grafen böjer sig?", 2,
      fig_punkter(), raknare=False, formaga=('begrepp',)),
    U('terrasspunkt hos x³ − 3x² + 3x + 1', EXTREM,
      '<p>Grafen till \\(f(x)=x^3-3x^2+3x+1\\) har en terrasspunkt. Bestäm terrasspunktens koordinater.</p>',
      Flera([Num(1), Num(2)], ['x', 'y']),
      [S(POT, M("f'(x)=3x^2-6x+3")),
       S("Bryt ut 3 och använd kvadreringsregeln", M("f'(x)=3(x^2-2x+1)=3(x-1)^2"), M("f'(x)=0\\ \\Rightarrow\\ x=1")),
       S('Tecknet byter inte', P("\\(3(x-1)^2\\ge0\\) för alla \\(x\\). Funktionen växer på båda sidor om \\(x=1\\), så punkten är en "
                                 'terrasspunkt.')),
       S('\\(y\\)-koordinaten', M('f(1)=1-3+3+1=2'))],
      'Terrasspunkten är \\((1,\\ 2)\\).',
      "Var är \\(f'(x)=0\\)? Försök skriva derivatan som en kvadrat.", 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('när försäljningen ökar snabbast: inflexion', EXTREM,
      '<p>Ett nytt spel säljs i \\(N(t)=-t^3+12t^2+20\\) tusen exemplar efter \\(t\\) veckor, \\(0\\le t\\le8\\). '
      'Försäljningen ökar hela tiden.</p><p>Efter hur många veckor ökar försäljningen som snabbast?</p>',
      Num(4, 'veckor'),
      [S('Ökningstakten är derivatan', M("N'(t)=-3t^2+24t"), P("Vi söker var \\(N'(t)\\) är störst.")),
       S("\\(N'\\) är störst där dess derivata \\(N''\\) är noll", M("N''(t)=-6t+24=0\\ \\Rightarrow\\ t=4")),
       S('Kontroll', M("N'(3)=45,\\quad N'(4)=48,\\quad N'(5)=45"),
         P('Det är en inflexionspunkt hos \\(N\\): grafen går från att böja uppåt till att böja nedåt.'))],
      'Försäljningen ökar snabbast efter 4 veckor.',
      "Ökningstakten är \\(N'(t)\\). Hur hittar du var en funktion är som störst?", 2,
      None, raknare=False, formaga=('procedur', 'modellering', 'begrepp')),
    U("extrempunkter när f' har en dubbelrot", EXTREM,
      "<p>För en funktion \\(f\\) gäller \\(f'(x)=(x+2)^2(x-3)\\). För vilket eller vilka \\(x\\) har \\(f\\) en extrempunkt?</p>",
      Num(3),
      [S("Nollställen till \\(f'\\)", M('x=-2\\quad\\text{och}\\quad x=3')),
       S('Teckenstudie', P("\\((x+2)^2\\ge0\\), så tecknet på \\(f'\\) bestäms av \\(x-3\\)."),
         M("f'(-3)=-6\\lt0,\\quad f'(0)=-12\\lt0"), M("f'(4)=36\\gt0")),
       S('Tolka', P("Vid \\(x=-2\\) är \\(f'\\) negativ på båda sidor. Det är en terrasspunkt, inte en extrempunkt. "
                    "Vid \\(x=3\\) byter \\(f'\\) från minus till plus. Det är en minimipunkt."))],
      'Bara \\(x=3\\), som är en minimipunkt.',
      "Byter \\(f'\\) tecken vid båda nollställena? Vad händer med tecknet på \\((x+2)^2\\)?", 2,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U("jämför f(−1) och f(2) ur grafen till f', figur", ANALYS,
      "<p>Figuren visar grafen till derivatan \\(f'\\) till en funktion \\(f\\).</p>{FIG}"
      '<p>Vilket värde är störst, \\(f(-1)\\) eller \\(f(2)\\)? Motivera.</p>',
      Alt([('\\(f(-1)\\)', True, "Mellan \\(x=-1\\) och \\(x=2\\) är \\(f'\\lt0\\), så \\(f\\) avtar där."),
           ('\\(f(2)\\)', False, "\\(f'\\) är negativ mellan \\(-1\\) och \\(2\\), så \\(f\\) minskar på vägen dit."),
           ('De är lika stora', False, "\\(f'\\) är noll i båda punkterna, men det betyder bara att tangenterna är vågräta."),
           ('Det går inte att avgöra', False, "Tecknet på \\(f'\\) mellan punkterna räcker för att avgöra det.")]),
      [S("Läs av tecknet på \\(f'\\) mellan \\(-1\\) och \\(2\\)", P('Grafen ligger under \\(x\\)-axeln där.'),
         M("f'(x)\\lt0\\quad\\text{för}\\quad -1\\lt x\\lt2")),
       S('Negativ derivata betyder att \\(f\\) avtar', P('När \\(x\\) går från \\(-1\\) till \\(2\\) minskar \\(f(x)\\) hela tiden.'),
         M('f(-1)\\gt f(2)')),
       S('Tolka', P('\\(x=-1\\) är en maximipunkt och \\(x=2\\) en minimipunkt.'))],
      '\\(f(-1)\\) är störst, eftersom \\(f\\) avtar mellan \\(x=-1\\) och \\(x=2\\).',
      "Växer eller avtar \\(f\\) mellan \\(x=-1\\) och \\(x=2\\)? Det ser du på tecknet på \\(f'\\).", 2,
      fig_derivata(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('öppen låda av en plåt: största volym, figur', ANALYS,
      '<p>Oskar klipper bort en kvadrat med sidan \\(x\\) cm i varje hörn av en kvadratisk plåt med sidan 12 cm och viker upp '
      'kanterna till en öppen låda.</p>{FIG}<p>Lådans volym är \\(V(x)=x(12-2x)^2\\) cm³, där \\(0\\lt x\\lt6\\). '
      'Bestäm den största möjliga volymen.</p>',
      Num(128, 'cm³'),
      [S('Derivera med produktregeln: \\((uv)\'=u\'v+uv\'\\)', M("V'(x)=(12-2x)^2+x\\cdot2(12-2x)(-2)"),
         M('=(12-2x)(12-2x-4x)'), M('=(12-2x)(12-6x)')),
       S("\\(V'(x)=0\\)", M('12-2x=0\\ \\Rightarrow\\ x=6'), M('12-6x=0\\ \\Rightarrow\\ x=2'),
         P('\\(x=6\\) ligger utanför intervallet.')),
       S('Teckenstudie', M("V'(1)=10\\cdot6=60\\gt0"), M("V'(3)=6\\cdot(-6)=-36\\lt0"), P('Det är ett maximum.')),
       S('Volymen', M('V(2)=2\\cdot8^2=128'))],
      'Den största volymen är 128 cm³, när \\(x=2\\) cm.',
      "Derivera och lös \\(V'(x)=0\\). Det går att bryta ut \\((12-2x)\\).", 2,
      fig_plat(), raknare=False, formaga=('procedur', 'modellering')),
    U('andraderivatan i en punkt med vågrät tangent', EXTREM,
      "<p>Grafen till \\(f\\) har en vågrät tangent i punkten \\((2,\\ 5)\\), och \\(f''(2)=-4\\). Vilken typ av punkt är "
      '\\((2,\\ 5)\\)?</p>',
      Alt([('En maximipunkt', True, "\\(f''(2)\\lt0\\) betyder att grafen böjer nedåt, så den vågräta tangenten ligger i en topp."),
           ('En minimipunkt', False, "Då skulle \\(f''(2)\\) vara positiv."),
           ('En terrasspunkt', False, "Vid en terrasspunkt är \\(f''\\) noll. Här är \\(f''(2)=-4\\)."),
           ('Det går inte att avgöra', False, "När \\(f'(2)=0\\) och \\(f''(2)\\ne0\\) avgör tecknet på \\(f''(2)\\) typen.")]),
      [S("Vågrät tangent: \\(f'(2)=0\\)", P('Punkten är en maximi-, minimi- eller terrasspunkt.')),
       S("Tecknet på \\(f''(2)\\) visar hur grafen böjer sig", M("f''(2)=-4\\lt0"),
         P('Grafen böjer nedåt runt \\(x=2\\), som toppen på en sluttning.')),
       S('Slutsats', P('Punkten \\((2,\\ 5)\\) är en maximipunkt.'))],
      'Punkten \\((2,\\ 5)\\) är en maximipunkt.',
      "Vad betyder det att \\(f''\\) är negativ?", 1,
      None, raknare=False, formaga=('begrepp',)),
    U('största och minsta värde på ett slutet intervall', ANALYS,
      '<p>Bestäm det största och det minsta värdet av \\(f(x)=x^3-3x^2\\) i intervallet \\(-1\\le x\\le4\\).</p>',
      Flera([Num(16), Num(-4)], ['största', 'minsta']),
      [S(POT, M("f'(x)=3x^2-6x=3x(x-2)")),
       S("\\(f'(x)=0\\)", M('x=0\\quad\\text{eller}\\quad x=2'), P('Båda ligger i intervallet.')),
       S('Jämför funktionsvärden i nollställena och i ändpunkterna', M('f(-1)=-1-3=-4'), M('f(0)=0'),
         M('f(2)=8-12=-4'), M('f(4)=64-48=16')),
       S('Välj största och minsta', P('Det största värdet 16 antas i ändpunkten \\(x=4\\). Det minsta värdet \\(-4\\) antas både i '
                                      '\\(x=-1\\) och i \\(x=2\\).'))],
      'Största värdet är 16 och minsta värdet är \\(-4\\).',
      'Största och minsta värde kan finnas där derivatan är noll, men också i intervallets ändpunkter.', 2,
      None, raknare=False, formaga=('procedur',)),
]
