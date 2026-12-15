"""Ma4, Trigonometriska ekvationer med formler. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området bestod nästan bara av hela lösningar ”Lös ekvationen …” på nivå 3. De nya uppgifterna tränar ett steg i taget
(substitution, vilka sinusvärden som är möjliga, omskrivning med trigonometriska ettan, faktorisering, nollproduktmetoden)
och två tillämpningar: polarisationsfilter och kastvinkeln där kastlängden är fyra gånger maxhöjden.
Andragradsekvationen löses grafiskt i facit med pq-formeln som alternativ (FACITMALL).
"""
from .figurer import BLA, INK, ROD, graf, kant, linje, svg, text
from .hjalp import Alt, Grad, M, Mangd, Num, P, S, U, cosd, nara, sind

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 1, ['2c'], 'trig_ekv_formler'
ID = 'Trigonometriska ekvationer med identiteter och faktorisering'
AS = 'Trigonometriska ekvationer med andragradssubstitution'

for t in (2, 0.5):
    nara(2 * t * t - 5 * t + 2, 0)
for x in range(0, 360):
    nara(2 * cosd(x) ** 2 + sind(x) - 1, -(2 * sind(x) ** 2 - sind(x) - 1), 1e-9)
for v in (60, 120):
    nara(cosd(v) ** 2, 0.25)
for x in (0, 60, 180, 300):
    nara(sind(x) * (2 * cosd(x) - 1), 0, 1e-9)
    nara(sind(2 * x), sind(x), 1e-9)
nara(sind(2 * 45), 2 * sind(45) ** 2)


# ------------------------------------------------------------------ figurer
def fig_parabel():
    def extra(X, Y):
        return ''.join(f'<circle cx="{X(t):.1f}" cy="{Y(0):.1f}" r="5" fill="#fff" stroke="{ROD}" stroke-width="2.4"/>'
                       + text(X(t), Y(0) + 22, s, 14, fill=ROD, bold=True) for t, s in ((0.5, '0,5'), (2, '2')))
    return graf(380, 210, -0.6, 3.1, -1.6, 3.4, [(lambda t: 2 * t * t - 5 * t + 2, BLA)], [(1, '1'), (3, '3')],
                [(-1, '−1'), (1, '1'), (2, '2'), (3, '3')], xnamn='t', ynamn='y', marg=(40, 22, 22, 34),
                etikett='Grafen till y = 2t² − 5t + 2. Den skär t-axeln i t = 0,5 och t = 2.', extra=extra)


def fig_filter():
    inre = (f'<rect x="60" y="40" width="22" height="110" rx="4" fill="#dbe9f7" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="250" y="40" width="22" height="110" rx="4" fill="#dbe9f7" stroke="{INK}" stroke-width="2"/>'
            + linje((71, 55), (71, 135), BLA, 3) + linje((261 - 28, 95 + 28), (261 + 28, 95 - 28), BLA, 3)
            + linje((261, 55), (261, 135), INK, 1.2, '4 4')
            + f'<path d="M261 70 A25 25 0 0 1 279 77" fill="none" stroke="{ROD}" stroke-width="2"/>' + text(292, 70, 'v', 16, fill=ROD, bold=True)
            + linje((20, 95), (60, 95), '#e0b000', 4) + linje((82, 95), (250, 95), '#e0b000', 3) + linje((272, 95), (390, 95), '#e0b000', 1.5)
            + text(30, 82, 'I₀', 15, fill=INK, bold=True) + text(370, 82, 'I', 15, fill=INK, bold=True) + text(166, 178, 'I = I₀ cos² v', 15))
    return svg(410, 195, 'Ljus med intensiteten I0 går genom två polarisationsfilter. Filtrens riktningar bildar vinkeln v. '
               'Efter filtren är intensiteten I = I0 cos² v.', inre)


def _fig_tva_grafer():
    return graf(420, 220, 0, 380, -1.3, 1.3, [(lambda x: sind(2 * x) if x <= 360 else None, BLA), (lambda x: sind(x) if x <= 360 else None, ROD)],
                [(90, '90°'), (180, '180°'), (270, '270°'), (360, '360°')], [(-1, '−1'), (1, '1')],
                extra=text(70, 30, 'y = sin 2x', 14, 'start', BLA, True) + text(300, 30, 'y = sin x', 14, 'start', ROD, True),
                etikett='Graferna till y = sin 2x och y = sin x för x från 0 till 360 grader.')


def fig_tva_grafer():
    # Vit kant: kurvan eller linjen går genom etiketterna (kvalitetsrapporten 2026-12-15).
    return kant(_fig_tva_grafer(), ['90°', '180°', '270°', '360°'])


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('substitutionen t = sin x', AS,
      '<p>För att lösa ekvationen \\(2\\sin^2x-5\\sin x+2=0\\) sätter man \\(t=\\sin x\\).</p>'
      '<p>Lös andragradsekvationen \\(2t^2-5t+2=0\\).</p>',
      Mangd([Num(2), Num(0.5)], ['t', 't']),
      [S('Grafisk lösning: rita \\(y=2t^2-5t+2\\) och läs av var grafen skär \\(t\\)-axeln',
         P(f'<span class="fig">{fig_parabel()}</span>'), M('t=0{,}5\\quad\\text{eller}\\quad t=2')),
       S('Alternativ: pq-formeln efter division med 2', M('t^2-2{,}5t+1=0'),
         M('t=1{,}25\\pm\\sqrt{1{,}25^2-1}=1{,}25\\pm0{,}75')),
       S('Tillbaka till \\(\\sin x\\)', P('\\(\\sin x=2\\) saknar lösning eftersom \\(-1\\le\\sin x\\le1\\). Bara \\(\\sin x=0{,}5\\) ger vinklar, '
                                         'nämligen \\(30^\\circ\\) och \\(150^\\circ\\) i ett varv.'))],
      '\\(t=0{,}5\\) eller \\(t=2\\)', 'Lös som en vanlig andragradsekvation, grafiskt eller med pq-formeln efter att du delat med 2.', 1,
      raknare=True, geogebra=True, formaga=('procedur',), kg='Ange båda lösningarna.'),
    U('vilka sinusvärden som går att använda', AS,
      '<p>När Elin löste en trigonometrisk ekvation med substitutionen \\(t=\\sin x\\) fick hon \\(t=-3\\) eller \\(t=\\dfrac12\\).</p>'
      '<p>Hur många lösningar har den ursprungliga ekvationen i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\)?</p>',
      Num(2),
      [S('\\(\\sin x\\) ligger alltid mellan \\(-1\\) och 1', P('\\(\\sin x=-3\\) är omöjligt och ger inga lösningar.')),
       S('\\(\\sin x=\\dfrac12\\) ger två vinklar i ett varv', M('x=30^\\circ\\quad\\text{eller}\\quad x=180^\\circ-30^\\circ=150^\\circ'))],
      '2 lösningar: \\(x=30^\\circ\\) och \\(x=150^\\circ\\).', 'Kan \\(\\sin x\\) vara \\(-3\\)? Hur många vinklar i ett varv har sinusvärdet \\(\\frac12\\)?', 1,
      raknare=False, formaga=('begrepp',), kg='Svara med ett heltal.'),
    U('skriva om till bara sin x', AS,
      '<p>Ekvationen \\(2\\cos^2x+\\sin x-1=0\\) ska skrivas om så att bara \\(\\sin x\\) ingår.</p>'
      '<p>Vilken ekvation får man med hjälp av trigonometriska ettan?</p>',
      Alt([('\\(2\\sin^2x-\\sin x-1=0\\)', True, 'Med \\(\\cos^2x=1-\\sin^2x\\) blir det \\(-2\\sin^2x+\\sin x+1=0\\). Multiplicera med \\(-1\\).'),
           ('\\(2\\sin^2x+\\sin x-1=0\\)', False, '\\(\\cos^2x\\) har bytts mot \\(\\sin^2x\\). Det måste vara \\(1-\\sin^2x\\).'),
           ('\\(-2\\sin^2x+\\sin x=0\\)', False, 'Konstanten saknas: \\(2(1-\\sin^2x)\\) ger \\(+2\\), och \\(2-1=1\\).'),
           ('\\(2\\sin^2x+\\sin x+1=0\\)', False, 'Tecknen blev fel. Pröva med \\(x=90^\\circ\\): den ursprungliga ekvationen ger 0, men denna ger 4.')]),
      [S('Trigonometriska ettan: \\(\\cos^2x=1-\\sin^2x\\)', M('2\\left(1-\\sin^2x\\right)+\\sin x-1=0')),
       S('Multiplicera in och förenkla', M('2-2\\sin^2x+\\sin x-1=0'), M('-2\\sin^2x+\\sin x+1=0')),
       S('Multiplicera båda leden med \\(-1\\)', M('2\\sin^2x-\\sin x-1=0'),
         P('Nu kan man sätta \\(t=\\sin x\\) och lösa en andragradsekvation.'))],
      '\\(2\\sin^2x-\\sin x-1=0\\)', 'Ersätt \\(\\cos^2x\\) med ett uttryck i \\(\\sin x\\).', 2,
      raknare=False, formaga=('procedur',)),
    U('vinkeln mellan två polarisationsfilter', AS,
      '<p>Ljus går genom två polarisationsfilter. Om vinkeln mellan filtrens riktningar är \\(v\\) blir intensiteten efter filtren '
      '\\(I=I_0\\cos^2v\\), där \\(I_0\\) är intensiteten när filtren är parallella.</p>{FIG}'
      '<p>Bestäm de vinklar \\(v\\) i intervallet \\(0^\\circ\\le v\\le180^\\circ\\) som ger \\(I=0{,}25I_0\\).</p>',
      Mangd([Grad(60), Grad(120)], ['v', 'v']),
      [S('Sätt upp ekvationen och dela med \\(I_0\\)', M('I_0\\cos^2v=0{,}25I_0\\quad\\Rightarrow\\quad\\cos^2v=0{,}25')),
       S('Dra roten ur. Glöm inte minustecknet', M('\\cos v=0{,}5\\quad\\text{eller}\\quad\\cos v=-0{,}5')),
       S('Vinklarna mellan \\(0^\\circ\\) och \\(180^\\circ\\)', M('\\cos v=0{,}5:\\ v=60^\\circ'), M('\\cos v=-0{,}5:\\ v=120^\\circ'),
         P('Båda vinklarna ger samma intensitet, eftersom \\(\\cos^2\\) inte bryr sig om tecknet.'))],
      '\\(v=60^\\circ\\) eller \\(v=120^\\circ\\)', 'Lös ut \\(\\cos^2v\\). Vilka två värden kan \\(\\cos v\\) då ha?', 2,
      fig_filter(), raknare=False, formaga=('procedur', 'modellering'), kg='Svara i grader.'),
    U('nollproduktmetoden med sin och cos', ID,
      '<p>Lös ekvationen \\(\\sin x\\,(2\\cos x-1)=0\\) för \\(0^\\circ\\le x&lt;360^\\circ\\).</p>',
      Mangd([Grad(0), Grad(60), Grad(180), Grad(300)], ['x', 'x', 'x', 'x']),
      [S('Nollproduktmetoden: minst en faktor är 0', M('\\sin x=0\\quad\\text{eller}\\quad2\\cos x-1=0')),
       S('Första faktorn: \\(\\sin x=0\\)', M('x=0^\\circ\\quad\\text{eller}\\quad x=180^\\circ')),
       S('Andra faktorn: \\(\\cos x=\\dfrac12\\)', M('x=60^\\circ\\quad\\text{eller}\\quad x=360^\\circ-60^\\circ=300^\\circ'),
         P('\\(x=360^\\circ\\) ingår inte i intervallet.'))],
      '\\(x=0^\\circ,\\ 60^\\circ,\\ 180^\\circ\\) eller \\(300^\\circ\\)', 'En produkt är noll när någon av faktorerna är noll. Lös två enkla ekvationer.', 2,
      raknare=False, formaga=('procedur',), kg='Svara i grader. Ange alla fyra lösningarna.'),
    U('faktorisera med sin 2x', ID,
      '<p>Ekvationen \\(\\sin2x-\\sin x=0\\) ska lösas genom faktorisering.</p>'
      '<p>Vilken faktorisering är rätt?</p>',
      Alt([('\\(\\sin x\\,(2\\cos x-1)=0\\)', True, 'Med \\(\\sin2x=2\\sin x\\cos x\\) är \\(\\sin x\\) en gemensam faktor.'),
           ('\\(\\sin x\\,(2-1)=0\\)', False, '\\(\\sin2x\\) är inte \\(2\\sin x\\). Formeln är \\(\\sin2x=2\\sin x\\cos x\\).'),
           ('\\(\\cos x\\,(2\\sin x-1)=0\\)', False, 'Multiplicera ihop: det ger \\(\\sin2x-\\cos x\\), inte \\(\\sin2x-\\sin x\\).'),
           ('\\(\\sin x\\,(2\\cos x-\\sin x)=0\\)', False, 'Multiplicera ihop: \\(2\\sin x\\cos x-\\sin^2x\\). Det ska vara \\(-\\sin x\\).')]),
      [S('Formeln för dubbla vinkeln: \\(\\sin2x=2\\sin x\\cos x\\)', M('2\\sin x\\cos x-\\sin x=0')),
       S('Bryt ut den gemensamma faktorn \\(\\sin x\\)', M('\\sin x\\,(2\\cos x-1)=0'),
         P('Kontroll: multiplicera in igen och få \\(2\\sin x\\cos x-\\sin x\\).'))],
      '\\(\\sin x\\,(2\\cos x-1)=0\\)', 'Skriv först om \\(\\sin2x\\). Vilken faktor finns då i båda termerna?', 1,
      raknare=False, formaga=('procedur',)),
    U('kastvinkel där kastlängden är fyra gånger höjden', ID,
      '<p>För ett kast från marken med utgångsfarten \\(v_0\\) och kastvinkeln \\(\\theta\\) är kastlängden '
      '\\(R=\\dfrac{v_0^2\\sin2\\theta}{g}\\) och maxhöjden \\(H=\\dfrac{v_0^2\\sin^2\\theta}{2g}\\).</p>'
      '<p>Bestäm den kastvinkel \\(\\theta\\), \\(0^\\circ&lt;\\theta&lt;90^\\circ\\), som gör att kastlängden blir fyra gånger maxhöjden.</p>',
      Grad(45),
      [S('Sätt upp villkoret \\(R=4H\\)', M('\\frac{v_0^2\\sin2\\theta}{g}=4\\cdot\\frac{v_0^2\\sin^2\\theta}{2g}'),
         P('Förkorta med \\(\\dfrac{v_0^2}{g}\\).'), M('\\sin2\\theta=2\\sin^2\\theta')),
       S('Formeln för dubbla vinkeln: \\(\\sin2\\theta=2\\sin\\theta\\cos\\theta\\)', M('2\\sin\\theta\\cos\\theta=2\\sin^2\\theta')),
       S('Dela med \\(2\\sin\\theta\\), som inte är 0 här', M('\\cos\\theta=\\sin\\theta\\quad\\Rightarrow\\quad\\tan\\theta=1'), M('\\theta=45^\\circ'))],
      '\\(\\theta=45^\\circ\\)', 'Ställ upp \\(R=4H\\), förkorta och skriv om \\(\\sin2\\theta\\).', 2,
      raknare=False, formaga=('procedur', 'modellering'), kg='Svara i grader.'),
    U('antal skärningar mellan sin 2x och sin x', ID,
      '<p>Figuren visar graferna till \\(y=\\sin2x\\) och \\(y=\\sin x\\) för \\(0^\\circ\\le x\\le360^\\circ\\).</p>{FIG}'
      '<p>Hur många lösningar har ekvationen \\(\\sin2x=\\sin x\\) i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\)?</p>',
      Num(4),
      [S('Räkna skärningspunkterna i figuren', P('Graferna skär varandra vid \\(x=0^\\circ\\), \\(60^\\circ\\), \\(180^\\circ\\), \\(300^\\circ\\) och '
                                                 '\\(360^\\circ\\). Den sista ingår inte i intervallet.')),
       S('Kontroll med faktorisering', M('\\sin x\\,(2\\cos x-1)=0'),
         P('\\(\\sin x=0\\) ger \\(0^\\circ\\) och \\(180^\\circ\\), och \\(\\cos x=\\frac12\\) ger \\(60^\\circ\\) och \\(300^\\circ\\).'))],
      '4 lösningar.', 'Räkna skärningspunkterna. Ingår \\(x=360^\\circ\\)?', 1,
      fig_tva_grafer(), raknare=False, formaga=('begrepp',), kg='Svara med ett heltal.'),
]
