"""Ma4, förskjutna kurvor. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade många avläsningar av hur långt en sinuskurva är förskjuten. Här: förskjutning i båda leden (flerval),
fasförskjutningen ur ett markerat nollställe (graf), en flyttad minimipunkt, en förskjuten okänd funktion \\(f(x+40^\\circ)\\),
största värdet efter en förskjutning nedåt, den längsta dagen i Umeå, maximipunkten till \\(3\\cos(x-20^\\circ)-1\\),
vilka kurvor som har maximum vid \\(60^\\circ\\) (flerval), elförbrukningen under ett dygn (graf) och var två
förskjutna vågor skär varandra (graf).
"""
from .figurer import BLA, INK, ROD, graf, linje, text
from .hjalp import Alt, Flera, Grad, M, Mangd, Num, P, S, U, cosd, nara, sind

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 2, ['2c'], 'forskjutna_kurvor'
IDPREFIX = 2
FAS = 'Fasförskjutning i trigonometriska funktioner'
TOLK = 'Tolka förskjutna kurvor i grafer'
SIDLED = 'Förskjutning i sidled: \\(y=f(x-v)\\) är \\(y=f(x)\\) flyttad \\(v\\) åt höger'
HOJD = 'Förskjutning i höjdled: \\(y=f(x)+c\\) är \\(y=f(x)\\) flyttad \\(c\\) uppåt'
GRA = '#64748b'

# ------------------------------------------------------------------ kontroller
nara(sind(75 - 75), 0)
assert sind(80 - 75) > 0 > sind(70 - 75)  # uppåt genom x-axeln vid 75°
assert [x for x in range(360) if abs(sind(x + 50) + 1) < 1e-12] == [220]
f_ex = lambda x: cosd(x - 75)  # noqa: E731  ett exempel på f med maximum vid 75°
nara(f_ex(35 + 40), 1)
assert max(sind(x) - 4 for x in range(360)) == -3
L = lambda t: 12 + 7.5 * sind(0.986 * (t - 80))  # noqa: E731
assert max(range(1, 366), key=L) == 171
nara(80 + 90 / 0.986, 171.28, 0.005)
assert max(range(360), key=lambda x: 3 * cosd(x - 20) - 1) == 20
nara(3 * cosd(0) - 1, 2)
assert [x for x in range(360) if abs(sind(x + 30) - 1) < 1e-12] == [60]
assert [x for x in range(360) if abs(cosd(x - 60) - 1) < 1e-12] == [60]
assert [x for x in range(360) if abs(sind(x - 60) - 1) < 1e-12] == [150]
assert [x for x in range(360) if abs(cosd(x + 60) - 1) < 1e-12] == [300]
Pel = lambda t: 500 + 150 * sind(15 * (t - 8))  # noqa: E731
assert max(range(24), key=Pel) == 14 and Pel(14) == 650
assert [x for x in range(360) if abs(sind(x) - sind(x - 90)) < 1e-12] == [135, 315]


# ------------------------------------------------------------------ figurer
def streckad(X, Y, f, x0, x1, farg=GRA):
    pts = ' '.join(f'{X(x0 + (x1 - x0) * i / 240):.1f},{Y(f(x0 + (x1 - x0) * i / 240)):.1f}' for i in range(241))
    return f'<polyline points="{pts}" fill="none" stroke="{farg}" stroke-width="2" stroke-dasharray="7 5"/>'


def xetiketter(X, Y, yl, varden):
    return ''.join(linje((X(v), Y(0) - 4), (X(v), Y(0) + 4), INK, 1.4) + text(X(v), yl, f'{v}°', 13, 'middle', '#4a5b6a')
                   for v in varden)


def fig_nollstalle():
    def extra(X, Y):
        return (streckad(X, Y, sind, 0, 360) + xetiketter(X, Y, Y(-1.4) + 18, (90, 180, 270, 360))
                + f'<circle cx="{X(75):.1f}" cy="{Y(0):.1f}" r="5" fill="{ROD}"/>'
                + text(X(75) + 8, Y(0) + 18, '75°', 13, 'start', ROD, True)
                + text(X(300), Y(1.25), 'y = sin x', 13, 'middle', GRA, True))
    return graf(420, 230, 0, 380, -1.4, 1.45, [(lambda x: sind(x - 75) if x <= 360 else None, BLA)], [], [(-1, '−1'), (1, '1')],
                marg=(40, 22, 22, 30), extra=extra,
                etikett='Den streckade kurvan är y = sin x. Den heldragna kurvan har samma form men är förskjuten åt höger. Den '
                        'går uppåt genom x-axeln i den markerade punkten x = 75°.')


def fig_el():
    def extra(X, Y):
        return ''.join(text(X(v), Y(300) + 18, str(v), 13, 'middle', '#4a5b6a') for v in (6, 12, 18, 24))
    return graf(420, 240, 0, 27.5, 300, 700, [(lambda t: Pel(t) if t <= 24 else None, BLA)], [(6, ''), (12, ''), (18, ''), (24, '')],
                [(350, '350'), (500, '500'), (650, '650')], xnamn='t (h)', ynamn='P (MW)', marg=(50, 22, 22, 30), extra=extra,
                etikett='Grafen till P(t) = 500 + 150 sin(15(t − 8)) för ett dygn, t från 0 till 24 timmar. Kurvan är lägst '
                        'tidigt på morgonen och högst på eftermiddagen.')


def fig_vagor():
    def extra(X, Y):
        return (streckad(X, Y, lambda x: sind(x - 90), 0, 360, ROD) + xetiketter(X, Y, Y(-1.4) + 18, (90, 180, 270, 360))
                + text(X(60), Y(1.2), 'y₁', 14, 'middle', BLA, True) + text(X(170), Y(1.2), 'y₂', 14, 'middle', ROD, True))
    return graf(420, 230, 0, 380, -1.4, 1.45, [(lambda x: sind(x) if x <= 360 else None, BLA)], [], [(-1, '−1'), (1, '1')],
                marg=(40, 22, 22, 30), extra=extra,
                etikett='Två kurvor för x från 0° till 360°: den heldragna blå är y₁ = sin x och den streckade röda är '
                        'y₂ = sin(x − 90°), som ligger 90° längre åt höger. Kurvorna skär varandra två gånger.')


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('flerval: förskjuten åt höger och uppåt', FAS,
      '<p>Kurvan \\(y=\\cos x\\) flyttas \\(60^\\circ\\) åt höger och 2 enheter uppåt. Vilken ekvation har den nya kurvan?</p>',
      Alt([('\\(y=\\cos(x-60^\\circ)+2\\)', True, 'Minus inne i parentesen flyttar åt höger, och +2 utanför flyttar uppåt.'),
           ('\\(y=\\cos(x+60^\\circ)+2\\)', False, 'Plus inne i parentesen flyttar kurvan åt vänster.'),
           ('\\(y=\\cos(x-60^\\circ)-2\\)', False, '−2 flyttar kurvan nedåt.'),
           ('\\(y=\\cos(x-2)+60^\\circ\\)', False, 'Talen har bytt plats. Förskjutningen i sidled står inne i parentesen.')]),
      [S(SIDLED, P('\\(60^\\circ\\) åt höger ger \\(\\cos(x-60^\\circ)\\).')),
       S(HOJD, P('2 enheter uppåt ger \\(+2\\) sist.'), M('y=\\cos(x-60^\\circ)+2')),
       S('Kontroll med maximipunkten', P('\\(y=\\cos x\\) har maximum i \\((0^\\circ,\\ 1)\\). Den nya kurvan har maximum i '
                                          '\\((60^\\circ,\\ 3)\\), och \\(\\cos(60^\\circ-60^\\circ)+2=3\\).'))],
      'Den nya kurvan är \\(y=\\cos(x-60^\\circ)+2\\).', 'Var i formeln står förskjutningen i sidled, och var står den uppåt?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('fasförskjutningen ur ett nollställe', TOLK,
      '<p>Den streckade kurvan är \\(y=\\sin x\\). Den heldragna kurvan är \\(y=\\sin(x-v)\\), där \\(0^\\circ&lt;v&lt;90^\\circ\\). '
      'Den går uppåt genom x-axeln i den markerade punkten.</p>{FIG}<p>Bestäm \\(v\\).</p>',
      Grad(75),
      [S(SIDLED, P('\\(y=\\sin x\\) går uppåt genom x-axeln vid \\(x=0^\\circ\\).')),
       S('Samma punkt på den heldragna kurvan ligger vid \\(75^\\circ\\)', M('v=75^\\circ-0^\\circ=75^\\circ')),
       S('Kontroll', M('\\sin(75^\\circ-75^\\circ)=\\sin0^\\circ=0'))],
      '\\(v=75^\\circ\\).', 'Var går \\(y=\\sin x\\) uppåt genom x-axeln? Hur långt har den punkten flyttats?', 1,
      fig_nollstalle(), raknare=False, formaga=('begrepp',)),
    U('flyttad minimipunkt', FAS,
      '<p>Kurvan \\(y=\\sin x\\) har en minimipunkt i \\((270^\\circ,\\ -1)\\).</p>'
      '<p>Vid vilket \\(x\\) ligger motsvarande minimipunkt för \\({y=\\sin(x+50^\\circ)}\\)?</p>',
      Grad(220),
      [S(SIDLED, P('\\(\\sin(x+50^\\circ)=\\sin(x-(-50^\\circ))\\), så kurvan är flyttad \\(50^\\circ\\) åt vänster.')),
       S('Flytta minimipunkten \\(50^\\circ\\) åt vänster', M('x=270^\\circ-50^\\circ=220^\\circ')),
       S('Kontroll', M('\\sin(220^\\circ+50^\\circ)=\\sin270^\\circ=-1'))],
      'Minimipunkten ligger vid \\(x=220^\\circ\\).', 'Åt vilket håll flyttar \\(+50^\\circ\\) inne i parentesen kurvan?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('förskjuten okänd funktion', FAS,
      '<p>En periodisk funktion \\(f\\) har en maximipunkt vid \\({x=75^\\circ}\\). Funktionen \\(g\\) är \\(g(x)=f(x+40^\\circ)\\).</p>'
      '<p>Vid vilket \\(x\\) har \\(g\\) motsvarande maximipunkt?</p>',
      Grad(35),
      [S(SIDLED, P('\\(g(x)=f(x+40^\\circ)\\) är grafen till \\(f\\) flyttad \\(40^\\circ\\) åt vänster.')),
       S('Flytta maximipunkten', M('x=75^\\circ-40^\\circ=35^\\circ')),
       S('Kontroll', M('g(35^\\circ)=f(35^\\circ+40^\\circ)=f(75^\\circ)'), P('Det är \\(f\\):s största värde.'))],
      'Maximipunkten ligger vid \\(x=35^\\circ\\).', 'Vilket \\(x\\) gör att \\(x+40^\\circ\\) blir \\(75^\\circ\\)?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('största värdet efter förskjutning nedåt', FAS,
      '<p>Kurvan \\(y=\\sin x\\) flyttas 4 enheter nedåt. Vilket är det största värdet för den nya funktionen?</p>',
      Num(-3),
      [S(HOJD, M('y=\\sin x-4')),
       S('\\(\\sin x\\) är högst 1', M('y_{\\max}=1-4=-3')),
       S('Tolkning', P('Hela kurvan ligger under x-axeln och svänger mellan \\(-5\\) och \\(-3\\).'))],
      'Det största värdet är \\(-3\\).', 'Vilket är det största värdet för \\(\\sin x\\)? Vad händer med det när kurvan flyttas?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('den längsta dagen i Umeå', TOLK,
      '<p>Dagens längd i Umeå kan beskrivas med</p><p>\\[L(t)=12+7{,}5\\sin\\bigl(0{,}986(t-80)\\bigr),\\]</p>'
      '<p>där \\(L\\) är dagens längd i timmar, \\(t\\) är dagens nummer under året och vinkeln är i grader.</p><p>Vilken dag är dagen längst?</p>',
      Num(171, None, 0.5),
      [S('\\(\\sin v\\) är som störst när \\(v=90^\\circ\\)', M('0{,}986(t-80)=90')),
       S('Lös ut \\(t\\)', M('t-80=\\frac{90}{0{,}986}\\approx91{,}3'), M('t\\approx171{,}3')),
       S('Tolkning', P('Dag 171 är den 20 juni, nära midsommar. Dagen är då \\(12+7{,}5=19{,}5\\) timmar lång. Talet 80 i formeln '
                       'förskjuter kurvan så att dagen är 12 timmar lång vid vårdagjämningen, dag 80.'))],
      'Dagen är längst dag 171.', 'För vilken vinkel är sinus som störst? Vad ska \\(t-80\\) vara då?', 2,
      None, formaga=('modellering', 'procedur')),
    U('maximipunkten till 3cos(x − 20°) − 1', FAS,
      '<p>Bestäm koordinaterna för maximipunkten till \\({y=3\\cos(x-20^\\circ)-1}\\) i intervallet \\({0^\\circ\\le x&lt;360^\\circ}\\).</p>',
      Flera([Grad(20), Num(2)], ['x', 'y']),
      [S('\\(y=\\cos x\\) har maximum i \\((0^\\circ,\\ 1)\\)', P('Den nya kurvan flyttas, sträcks och lyfts från den punkten.')),
       S(SIDLED, M('x=0^\\circ+20^\\circ=20^\\circ')),
       S('Största värdet: amplituden plus förskjutningen i höjdled', M('y=3\\cdot1-1=2'))],
      'Maximipunkten är \\((20^\\circ,\\ 2)\\).', 'Börja i maximipunkten till \\(y=\\cos x\\). Hur flyttas den?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('flerval: maximum vid 60°', FAS,
      '<p>Vilka av funktionerna har en maximipunkt vid \\({x=60^\\circ}\\)?</p>',
      Alt([('\\(y=\\sin(x+30^\\circ)\\)', True, '\\(\\sin x\\) har maximum vid \\(90^\\circ\\). Flyttad \\(30^\\circ\\) åt vänster blir det \\(60^\\circ\\).'),
           ('\\(y=\\cos(x-60^\\circ)\\)', True, '\\(\\cos x\\) har maximum vid \\(0^\\circ\\). Flyttad \\(60^\\circ\\) åt höger blir det \\(60^\\circ\\).'),
           ('\\(y=\\sin(x-60^\\circ)\\)', False, 'Maximum vid \\(90^\\circ+60^\\circ=150^\\circ\\).'),
           ('\\(y=\\cos(x+60^\\circ)\\)', False, 'Maximum vid \\(0^\\circ-60^\\circ\\), alltså \\(300^\\circ\\) inom ett varv.')]),
      [S('Utgå från maximipunkterna', P('\\(y=\\sin x\\) har maximum vid \\(90^\\circ\\), och \\(y=\\cos x\\) vid \\(0^\\circ\\).')),
       S(SIDLED, M('\\sin(x+30^\\circ):\\ 90^\\circ-30^\\circ=60^\\circ'), M('\\cos(x-60^\\circ):\\ 0^\\circ+60^\\circ=60^\\circ')),
       S('Kontroll', M('\\sin(60^\\circ+30^\\circ)=\\sin90^\\circ=1'), M('\\cos(60^\\circ-60^\\circ)=\\cos0^\\circ=1'))],
      'Det är \\(y=\\sin(x+30^\\circ)\\) och \\(y=\\cos(x-60^\\circ)\\).', 'Var har \\(\\sin x\\) och \\(\\cos x\\) sina maximipunkter?', 2,
      None, raknare=False, formaga=('begrepp',)),
    U('elförbrukningen under ett dygn', TOLK,
      '<p>Elförbrukningen i en stad under ett dygn beskrivs av</p><p>\\[P(t)=500+150\\sin\\bigl(15(t-8)\\bigr)\\ \\text{MW},\\]</p>'
      '<p>där \\(t\\) är antalet timmar efter midnatt och vinkeln är i grader.</p>{FIG}'
      '<p>Hur många timmar efter midnatt är förbrukningen störst?</p>',
      Num(14),
      [S('\\(\\sin v\\) är som störst när \\(v=90^\\circ\\)', M('15(t-8)=90')),
       S('Lös ut \\(t\\)', M('t-8=6\\ \\Rightarrow\\ t=14')),
       S('Tolkning', P('Förbrukningen är störst klockan 14, och då är den \\(500+150=650\\) MW. Talet 8 förskjuter kurvan så att '
                       'förbrukningen passerar medelvärdet 500 MW på väg uppåt klockan 8.'))],
      'Förbrukningen är störst 14 timmar efter midnatt, klockan 14.', 'Vad ska vinkeln \\(15(t-8)\\) vara när sinus är störst?', 2,
      fig_el(), raknare=False, formaga=('modellering', 'procedur')),
    U('där två förskjutna vågor skär varandra', TOLK,
      '<p>Figuren visar \\(y_1=\\sin x\\) och \\({y_2=\\sin(x-90^\\circ)}\\).</p>{FIG}'
      '<p>För vilka \\(x\\) i intervallet \\({0^\\circ\\le x&lt;360^\\circ}\\) är \\(y_1=y_2\\)?</p>',
      Mangd([Grad(135), Grad(315)], ['x', 'x']),
      [S(SIDLED, P('\\(y_2\\) är \\(\\sin x\\) flyttad \\(90^\\circ\\) åt höger. '
                    'Den streckade kurvan har maximum vid \\(180^\\circ\\) och minimum vid '
                                                            '\\(360^\\circ\\). Det är kurvan \\(y=-\\cos x\\).'),
         M('\\sin(x-90^\\circ)=-\\cos x')),
       S('Sätt kurvorna lika och dela med \\(\\cos x\\)', M('\\sin x=-\\cos x\\ \\Leftrightarrow\\ \\tan x=-1')),
       S('Lösningarna ligger ett halvt varv från varandra', M('x=135^\\circ\\quad\\text{eller}\\quad x=315^\\circ')),
       S('Kontroll i figuren', P('Vid \\(135^\\circ\\) skär kurvorna varandra ovanför x-axeln, och vid \\(315^\\circ\\) under den.'))],
      'Kurvorna skär varandra vid \\(x=135^\\circ\\) och \\(x=315^\\circ\\).',
      'Läs av skärningspunkterna i figuren. Kontrollera genom att sätta in värdena.', 2,
      fig_vagor(), raknare=False, formaga=('begrepp', 'procedur')),
]
