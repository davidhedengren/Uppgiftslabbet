"""Ma4, sinusformade kurvor. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade många graf- och modelluppgifter med pariserhjul, hamnar och temperatur. Här: perioden ur en tabell, amplitud
och medellinje ur formeln (flerval), en boj på vågor (figur), en cykelpedal (figur), perioden för \\(\\sin\\frac x2\\),
andetag per minut (graf), växelspänningens 50 svängningar per sekund, den första maximipunkten, antalet maximipunkter på
ett varv och ett vanligt fel om största värdet (flerval).
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text, vinkelbage
from .hjalp import Alt, Grad, M, Num, P, S, U, cosd, nara, sind
from .fy2_langdkontraktion import pil

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 2, ['2c'], 'sinusformad_kurva'
IDPREFIX = 2
B = 'Bestäm trigonometrisk funktion från graf och egenskaper'
MOD = 'Sinusformade modeller i sammanhang'
PERIOD = 'Perioden för \\(y=a\\sin bx+c\\): \\(T=\\dfrac{360^\\circ}{b}\\)'
MAXMIN = 'Största och minsta värde: \\(c+a\\) och \\(c-a\\) när \\(a&gt;0\\)'

# ------------------------------------------------------------------ kontroller
f_tab = lambda x: 2 * sind(2 * x) + 1  # noqa: E731
TABX = list(range(0, 361, 45))
TABY = [round(f_tab(x)) for x in TABX]
assert TABY == [1, 3, 1, -1, 1, 3, 1, -1, 1]
for x in TABX:
    nara(f_tab(x), f_tab(x + 180))
assert abs(f_tab(45) - f_tab(135)) > 1  # perioden är inte 90°
nara(0.4 * sind(90 * 1), 0.4)
assert min(32 + 17 * sind(v) for v in range(360)) == 15
nara(360 / 72, 5)
assert 60 / 5 == 12
nara(360 / 18000, 0.02)
assert round(1 / 0.02) == 50
nara(2 * sind(3 * 30) + 1, 3)
assert [x / 2 for x in range(720) if abs(sind(4 * x / 2) - 1) < 1e-12] == [22.5, 112.5, 202.5, 292.5]
nara(3 * 1 + 2, 5)
V = lambda t: 2.5 + 0.4 * sind(72 * t)  # noqa: E731
nara(V(1.25), 2.9)
nara(V(6.25), 2.9)


# ------------------------------------------------------------------ figurer
TAB = ('<table class="data" style="width:100%;max-width:240px;text-align:center"><thead><tr><th scope="col">\\(x\\)</th>'
       '<th scope="col">\\(f(x)\\)</th></tr></thead><tbody>'
       + ''.join(f'<tr><td>\\({x}^\\circ\\)</td><td>\\({y}\\)</td></tr>'
                 for x, y in zip(TABX, TABY))
       + '</tbody></table>')


def fig_boj():
    yv, A = 118, 22
    pts = ' '.join(f'{x},{yv - A * sind((x - 90) * 1.5):.1f}' for x in range(20, 341, 4))
    xb = 150  # vågtopp: (150 − 90)·1,5 = 90°
    yt = yv - A
    inre = (f'<polygon points="{pts} 340,186 20,186" fill="#dbeafe"/>'
            + f'<polyline points="{pts}" fill="none" stroke="{BLA}" stroke-width="2.4"/>'
            + linje((20, yv), (340, yv), '#475569', 1.4, '6 4') + text(24, yv - 8, 'medelnivå', 13, 'start', '#475569')
            + linje((xb + 11, yt), (xb + 34, yt), '#475569', 1.2, '3 3')
            + f'<rect x="{xb - 11}" y="{yt - 30}" width="22" height="30" rx="5" fill="{ROD}"/>'
            + f'<rect x="{xb - 11}" y="{yt - 20}" width="22" height="8" fill="#fff"/>'
            + linje((xb, yt - 30), (xb, yt - 44), INK, 2) + f'<circle cx="{xb}" cy="{yt - 46}" r="3" fill="#f59e0b"/>'
            + pil((xb + 28, yv), (xb + 28, yt + 1), INK, 1.8) + text(xb + 36, yt - 2, 'h', 15, 'start', INK, True))
    return svg(360, 200, 'En boj guppar på vågor. En streckad linje visar medelnivån, och en pil visar bojens höjd h över '
               'medelnivån när den ligger på en vågtopp.', inre)


def fig_pedal():
    s = 4  # px per cm
    mark, cx = 205, 150
    cy = mark - 32 * s
    r = 17 * s
    p = (cx + r * cosd(30), cy - r * sind(30))
    inre = (linje((20, mark), (320, mark), INK, 2)
            + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRA}" stroke-width="1.4" stroke-dasharray="6 4"/>'
            + linje((cx, cy), (cx + r + 30, cy), GRA, 1.2, '4 4')
            + linje((cx, cy), p, INK, 5)
            + f'<circle cx="{cx}" cy="{cy}" r="9" fill="#475569"/>'
            + f'<rect x="{p[0] - 16:.1f}" y="{p[1] - 4:.1f}" width="32" height="8" rx="3" fill="{ROD}"/>'
            + vinkelbage((cx, cy), 30, 0, 30, 'v', 44, ROD)
            + text(p[0] - 30, p[1] + 2, '17 cm', 13, 'end')
            + linje((60, mark), (60, cy), INK, 1.4) + linje((52, cy), (68, cy), INK, 1.4) + linje((52, mark), (68, mark), INK, 1.4)
            + linje((68, cy), (cx - 12, cy), GRA, 1.2, '4 4')
            + text(54, (mark + cy) / 2 + 5, '32 cm', 13, 'end'))
    return svg(340, 225, 'En cykelvev sedd från sidan. Vevens axel sitter 32 cm över marken, och veven är 17 cm lång. Pedalen '
               'går runt i en streckad cirkel, och vinkeln v mellan veven och en streckad linje genom axeln, rakt framåt, är markerad.', inre)


GRA = '#94a3b8'


def fig_andning():
    def extra(X, Y):
        return ''.join(text(X(v), Y(1.9) + 18, str(v), 13, 'middle', '#4a5b6a') for v in (5, 10))
    return graf(400, 230, 0, 13, 1.9, 3.1, [(lambda t: V(t) if t <= 12.5 else None, BLA)], [(5, ''), (10, '')],
                [(2.1, '2,1'), (2.5, '2,5'), (2.9, '2,9')], xnamn='t (s)', ynamn='V (liter)', marg=(48, 22, 24, 30),
                extra=extra,
                etikett='Grafen till V(t) för t från 0 till 12,5 sekunder. Kurvan svänger mellan 2,1 och 2,9 liter och har '
                        'toppar vid ungefär t = 1,25, 6,25 och 11,25.')


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('perioden ur en tabell', B,
      '<p>Tabellen visar värden för en sinusformad funktion \\(f\\).</p>' + TAB + '<p>Bestäm perioden.</p>',
      Grad(180),
      [S('Perioden är avståndet mellan två maximipunkter', P('Det största värdet i tabellen är 3. Det antas vid \\(45^\\circ\\) '
                                                              'och nästa gång vid \\(225^\\circ\\).'),
         M('T=225^\\circ-45^\\circ=180^\\circ')),
       S('Kontroll: värdena upprepas efter \\(180^\\circ\\)', P('Raderna från \\(180^\\circ\\) och nedåt är samma som raderna från '
                                                                 '\\(0^\\circ\\): 1, 3, 1, −1, 1.'),
         P('Perioden är inte \\(90^\\circ\\), eftersom \\(f(45^\\circ)=3\\) men \\(f(135^\\circ)=-1\\).'))],
      'Perioden är \\(180^\\circ\\).', 'Var har \\(f\\) sitt största värde? När kommer det igen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('flerval: amplitud 3 och medellinjen y = −1', B,
      '<p>Vilken funktion har amplituden 3 och medellinjen \\(y=-1\\)?</p>',
      Alt([('\\(y=3\\sin x-1\\)', True, 'Faktorn framför sinus är amplituden, och konstanten är medellinjen.'),
           ('\\(y=-\\sin x+3\\)', False, 'Här är amplituden 1 och medellinjen \\(y=3\\).'),
           ('\\(y=3\\sin(x-1)\\)', False, 'Talet 1 förskjuter kurvan i sidled. Medellinjen är \\(y=0\\).'),
           ('\\(y=\\sin3x-1\\)', False, 'Faktorn 3 ändrar perioden till \\(120^\\circ\\). Amplituden är 1.')]),
      [S('\\(y=a\\sin bx+c\\): amplituden är \\(|a|\\) och medellinjen är \\(y=c\\)',
         P('Konstanten \\(c\\) flyttar kurvan upp eller ner, och \\(a\\) sträcker den på höjden.')),
       S('Sätt in amplituden 3 och medellinjen \\(-1\\)', M('a=3,\\quad c=-1\\ \\Rightarrow\\ y=3\\sin x-1')),
       S('Kontroll', P('Kurvan svänger mellan \\(-1-3=-4\\) och \\(-1+3=2\\), och mitt emellan ligger \\(-1\\).'))],
      'Det är \\(y=3\\sin x-1\\).', 'Vilket tal i formeln bestämmer medellinjen, och vilket bestämmer amplituden?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('en boj på vågor', MOD,
      '<p>En boj guppar upp och ner på vågor. Bojens höjd över medelnivån är</p><p>\\[h(t)=0{,}4\\sin(90t)\\ \\text{m},\\]</p>'
      '<p>där \\(t\\) är tiden i sekunder och vinkeln \\(90t\\) är i grader.</p>{FIG}'
      '<p>När är bojen för första gången högst upp?</p>',
      Num(1, 's'),
      [S('\\(\\sin v\\) är som störst, 1, när \\(v=90^\\circ\\)', P('Bojen är högst upp när vinkeln \\(90t\\) är \\(90^\\circ\\) första gången.')),
       S('Lös ut \\(t\\)', M('90t=90\\ \\Rightarrow\\ t=1')),
       S('Kontroll', M('h(1)=0{,}4\\sin90^\\circ=0{,}4\\ \\text{m}'), P('Det är amplituden, alltså den högsta höjden.'))],
      'Bojen är högst upp första gången efter 1 s.', 'För vilken vinkel är sinus som störst?', 1,
      fig_boj(), raknare=False, formaga=('modellering',)),
    U('cykelpedalens lägsta punkt', MOD,
      '<p>Vevens axel på en cykel sitter 32 cm över marken, och veven är 17 cm lång. Pedalens höjd över marken är</p>'
      '<p>\\[h(v)=32+17\\sin v\\ \\text{cm},\\]</p><p>där \\(v\\) är vinkeln i figuren.</p>{FIG}'
      '<p>Hur nära marken kommer pedalen som lägst?</p>',
      Num(15, 'cm'),
      [S(MAXMIN, P('\\(\\sin v\\) är som minst \\(-1\\), när pedalen är rakt under axeln.')),
       S('Minsta värdet', M('h_{\\min}=32+17\\cdot(-1)=32-17=15\\ \\text{cm}')),
       S('Tolkning', P('Vid \\(v=270^\\circ\\) pekar veven rakt ner, och pedalen är 15 cm över marken.'))],
      'Pedalen kommer som lägst 15 cm över marken.', 'Vilket är det minsta värdet som \\(\\sin v\\) kan ha?', 1,
      fig_pedal(), raknare=False, formaga=('modellering',)),
    U('perioden för sin(x/2)', B,
      '<p>Bestäm perioden för \\(y=5\\sin\\dfrac x2\\), där \\(x\\) är i grader.</p>',
      Grad(720),
      [S(PERIOD, P('Här är \\(b=\\frac12\\).')),
       S('Sätt in \\(b=\\frac12\\)', M('T=\\frac{360^\\circ}{\\frac12}=720^\\circ')),
       S('Kontroll', P('När \\(x\\) ökar med \\(720^\\circ\\) ökar \\(\\frac x2\\) med \\(360^\\circ\\), ett helt varv. Faktorn 5 '
                       'ändrar bara amplituden.'))],
      'Perioden är \\(720^\\circ\\).', 'Hur stort måste \\(x\\) bli för att \\(\\frac x2\\) ska bli ett helt varv?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('andetag per minut', MOD,
      '<p>När Noah vilar är luftvolymen i hans lungor</p><p>\\[V(t)=2{,}5+0{,}4\\sin(72t)\\ \\text{liter},\\]</p>'
      '<p>där \\(t\\) är tiden i sekunder och vinkeln \\(72t\\) är i grader. Figuren visar \\(V(t)\\).</p>{FIG}'
      '<p>Hur många andetag tar Noah per minut?</p>',
      Num(12),
      [S(PERIOD, M('T=\\frac{360^\\circ}{72}=5\\ \\text{s}'), P('Ett andetag, in och ut, tar en period.')),
       S('Antal perioder på en minut', M('\\frac{60\\ \\text{s}}{5\\ \\text{s}}=12')),
       S('Kontroll i figuren', P('Topparna ligger ungefär vid \\(t=1{,}25\\), \\(6{,}25\\) och \\(11{,}25\\), alltså 5 s från varandra.'))],
      'Noah tar 12 andetag per minut.', 'Hur lång tid tar ett andetag? Läs av eller räkna ut perioden.', 2,
      fig_andning(), raknare=False, formaga=('modellering', 'procedur')),
    U('växelspänningen i ett vägguttag', MOD,
      '<p>Spänningen i ett vägguttag är</p><p>\\[u(t)=325\\sin(18\\,000t)\\ \\text{V},\\]</p>'
      '<p>där \\(t\\) är tiden i sekunder och vinkeln \\(18\\,000t\\) är i grader.</p>'
      '<p>Hur många hela svängningar gör spänningen på en sekund?</p>',
      Num(50),
      [S(PERIOD, M('T=\\frac{360^\\circ}{18\\,000}=0{,}02\\ \\text{s}')),
       S('Antal perioder på en sekund', M('\\frac{1\\ \\text{s}}{0{,}02\\ \\text{s}}=50')),
       S('Tolkning', P('Spänningen byter riktning fram och tillbaka 50 gånger per sekund. Det kallas att nätet har frekvensen 50 Hz.'))],
      'Spänningen gör 50 svängningar per sekund.', 'Hur lång tid tar en svängning?', 2,
      None, formaga=('modellering', 'procedur')),
    U('första maximipunkten', B,
      '<p>Bestäm x-koordinaten för den första maximipunkten till \\(y=2\\sin3x+1\\) för \\(x&gt;0\\), där \\(x\\) är i grader.</p>',
      Grad(30),
      [S('\\(\\sin v\\) är som störst när \\(v=90^\\circ+n\\cdot360^\\circ\\)', P('Den första positiva maximipunkten får vi när \\(3x=90^\\circ\\).')),
       S('Lös ut \\(x\\)', M('3x=90^\\circ\\ \\Rightarrow\\ x=30^\\circ')),
       S('Kontroll', M('y(30^\\circ)=2\\sin90^\\circ+1=2+1=3'), P('3 är det största värdet, \\(c+a=1+2\\).'))],
      'Den första maximipunkten har \\(x=30^\\circ\\).', 'För vilken vinkel är sinus som störst? Vad ska \\(3x\\) vara då?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('antal maximipunkter på ett varv', B,
      '<p>Hur många maximipunkter har \\({y=4\\sin4x}\\) i intervallet \\({0^\\circ\\le x&lt;360^\\circ}\\)?</p>',
      Num(4),
      [S(PERIOD, M('T=\\frac{360^\\circ}{4}=90^\\circ'), P('Det finns en maximipunkt i varje period.')),
       S('Maximipunkterna: \\(4x=90^\\circ+n\\cdot360^\\circ\\)', M('x=22{,}5^\\circ+n\\cdot90^\\circ')),
       S('Välj dem i intervallet', M('x=22{,}5^\\circ,\\ 112{,}5^\\circ,\\ 202{,}5^\\circ,\\ 292{,}5^\\circ'),
         P('Nästa, \\(382{,}5^\\circ\\), ligger utanför.'))],
      'Kurvan har 4 maximipunkter i intervallet.', 'Hur många perioder får plats på \\(360^\\circ\\)?', 2,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('flerval: Elins största värde', B,
      '<p>Elin säger att \\(y=3\\sin x+2\\) har största värdet 3, eftersom amplituden är 3.</p><p>Vad är rätt?</p>',
      Alt([('Största värdet är 5, eftersom \\(\\sin x\\) högst är 1 och \\(3\\cdot1+2=5\\).', True,
            'Kurvan svänger 3 enheter kring medellinjen \\(y=2\\).'),
           ('Elin har rätt, eftersom största värdet är lika med amplituden.', False,
            'Det gäller bara när medellinjen är \\(y=0\\). Här är kurvan flyttad 2 uppåt.'),
           ('Största värdet är 6, eftersom \\(3\\cdot2=6\\).', False, 'Talet 2 ska adderas, inte multipliceras med amplituden.'),
           ('Största värdet är 2, eftersom medellinjen är \\(y=2\\).', False, 'Medellinjen ligger mitt emellan största och minsta värdet.')]),
      [S(MAXMIN, P('Här är \\(a=3\\) och \\(c=2\\).')),
       S('Räkna ut största och minsta värdet', M('y_{\\max}=2+3=5,\\qquad y_{\\min}=2-3=-1')),
       S('Elins fel', P('Amplituden är avståndet från medellinjen till en topp, inte toppens höjd. Bara när medellinjen är '
                        '\\(y=0\\) är de lika.'))],
      'Största värdet är 5, inte 3.', 'Vilket är det största värdet som \\(\\sin x\\) kan ha? Vad gör talet 2?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
]
