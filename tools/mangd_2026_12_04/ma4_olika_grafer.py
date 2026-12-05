"""Ma4, Olika typer av grafer. Tio uppgifter på träningsnivå 1–2 (2026-12-05).

Området hade mest abstrakta ”Funktionen ges av … Bestäm extrempunkterna”. Här: när koncentrationen av ett läkemedel är
högst (figur), en kaninpopulation som planar ut, medelkostnaden per tröja, vilken funktion en graf med två asymptoter
hör till (flerval med figur), en exponentialfunktion genom två punkter (figur), asymptot och skärning för
\\(\\ln(x+3)\\), nollställen till en rationell funktion, vilka kurvor som begränsar en dämpad svängning (flerval med
figur), den billigaste farten för en lastbil och spegling mellan \\(e^x\\) och \\(\\ln x\\) (figur).
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, text
from .hjalp import Alt, Flera, M, Mangd, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'olika_grafer'
IDPREFIX = 2  # området ligger i kapitel 3 men har id:n 2.x
ANA = 'Grafanalys av specialfunktioner'
KAN = 'Känna igen och beskriva grafer'
PROD = 'Produktregeln: \\(D\\,(uv)=u\'v+uv\'\\)'

# ------------------------------------------------------------------ kontroller


def lak(t):
    return 20 * t * math.exp(-0.5 * t)


assert max(range(0, 1001), key=lambda i: lak(i / 100)) == 200
nara(lak(2), 40 / math.e)


def kanin(t):
    return 800 / (1 + 7 * math.exp(-0.4 * t))


nara(kanin(0), 100)
assert 799 < kanin(30) < 800
nara(80 + 4000 / 200, 100)


def hyp(x):
    return 2 + 1 / (x + 1)


assert hyp(0) == 3 and hyp(-2) == 1
B_EXP = math.log(2)
nara(3 * math.exp(2 * B_EXP), 12)
nara(math.log(3), 1.0986, 1e-4)
assert all(abs((x * x - 4) / (x - 1)) < 1e-12 for x in (-2, 2))


def damp(t):
    return 5 * math.exp(-0.2 * t) * math.sin(2 * t)


for t in (math.pi / 4, 5 * math.pi / 4, 9 * math.pi / 4):  # sin 2t = 1: grafen nuddar 5e^{-0,2t}
    nara(damp(t), 5 * math.exp(-0.2 * t))
assert all(abs(damp(i / 50)) <= 5 * math.exp(-0.2 * i / 50) + 1e-12 for i in range(700))


def lastbil(v):
    return v / 10 + 250 / v


assert min(range(30, 91), key=lastbil) == 50
nara(lastbil(50), 10)
nara(math.exp(2), 7.389, 1e-3)


# ------------------------------------------------------------------ figurer
def fig_lak():
    def extra(X, Y):
        return text(X(5.2), Y(12.6), 'c(t)', 14, 'start', BLA, True)
    return graf(400, 240, 0, 10.5, 0, 17, [(lambda t: lak(t) if t <= 9.4 else None, BLA)],
                [(k, str(k)) for k in (2, 4, 6, 8, 10)], [(k, str(k)) for k in (5, 10, 15)], xnamn='t (h)', ynamn='mg/l',
                etikett='Grafen till koncentrationen c(t) för t från 0 till 10 timmar. Den stiger snabbt från 0, når en '
                        'topp på knappt 15 mg/l efter ett par timmar och sjunker sedan långsamt.', extra=extra)


def fig_hyp():
    def kurva(x):
        if abs(x + 1) < 0.12:
            return None
        y = hyp(x)
        return y if -2.8 <= y <= 6.8 else None

    def extra(X, Y):
        return (linje((X(-1), Y(-3)), (X(-1), Y(7)), INK, 1.4, '6 5')
                + linje((X(-5), Y(2)), (X(3.4), Y(2)), INK, 1.4, '6 5'))
    return graf(380, 260, -5, 3.4, -3, 7, [(kurva, BLA)],
                [(k, str(k).replace('-', '−')) for k in (-4, -3, -2, 1, 2, 3)],
                [(k, str(k).replace('-', '−')) for k in (-2, -1, 1, 2, 3, 4, 5, 6)],
                etikett='Grafen till en funktion med två streckade asymptoter: en lodrät linje vid x = −1 och en vågrät '
                        'linje vid y = 2. Till höger om x = −1 ligger grafen ovanför y = 2 och går genom (0, 3). Till '
                        'vänster ligger den under y = 2 och går genom (−2, 1).', extra=extra)


def fig_exp():
    def kurva(x):
        y = 3 * math.exp(B_EXP * x)
        return y if y <= 15.5 else None

    def extra(X, Y):
        return (text(X(0) + 8, Y(3) + 18, '(0, 3)', 14, 'start', ROD, True)
                + text(X(2) - 8, Y(12) + 2, '(2, 12)', 14, 'end', ROD, True))
    return graf(360, 240, -1.6, 3.1, 0, 16, [(kurva, BLA)],
                [(-1, '−1'), (1, '1'), (2, '2'), (3, '3')], [(k, str(k)) for k in (4, 8, 12)],
                punkter=[(0, 3, True, ROD), (2, 12, True, ROD)],
                etikett='Grafen till en exponentialfunktion som växer allt snabbare. Den går genom de markerade punkterna '
                        '(0, 3) och (2, 12).', extra=extra)


def fig_damp():
    def extra(X, Y):
        return text(X(4.4), Y(4.6), 'y(t)', 14, 'start', BLA, True)
    return graf(420, 240, 0, 12.5, -5.5, 5.5, [(damp, BLA)],
                [(k, str(k)) for k in (2, 4, 6, 8, 10, 12)], [(-4, '−4'), (-2, '−2'), (2, '2'), (4, '4')],
                xnamn='t (s)', ynamn='y (cm)',
                etikett='Grafen till y(t) som svänger upp och ned kring t-axeln. Topparna blir lägre och lägre: den första '
                        'är ungefär 4,2 cm och efter tio sekunder är de under 1 cm.', extra=extra)


def fig_spegel():
    def ex(x):
        y = math.exp(x)
        return y if y <= 8.6 else None

    def ln(x):
        return math.log(x) if x > 0.12 else None

    def extra(X, Y):
        return (linje((X(-2), Y(-2)), (X(8.6), Y(8.6)), INK, 1.4, '6 5')
                + text(X(2) + 12, Y(7.39) + 5, '(2; 7,39)', 14, 'start', ROD, True)
                + text(X(1.35), Y(5.2), 'y = eˣ', 14, 'end', BLA, True)
                + text(X(6.4), Y(1.25), 'y = ln x', 14, 'middle', GRON, True)
                + text(X(7.2), Y(8.0), 'y = x', 14, 'end', INK))
    return graf(380, 340, -2, 8.8, -2, 8.8, [(ex, BLA), (ln, GRON)],
                [(k, str(k)) for k in (2, 4, 6, 8)], [(k, str(k)) for k in (2, 4, 6, 8)],
                punkter=[(2, math.exp(2), True, ROD)],
                etikett='Graferna till y = e upphöjt till x och y = ln x och den streckade linjen y = x mellan dem. '
                        'Punkten (2; 7,39) på grafen till e upphöjt till x är markerad.', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('läkemedel: när är koncentrationen högst, med figur', ANA,
      '<p>Koncentrationen av ett läkemedel i blodet \\(t\\) timmar efter att en patient tagit en tablett är</p>'
      '<p>\\[c(t)=20t\\,e^{-0{,}5t}\\ \\text{mg/l}.\\]</p>{FIG}<p>Bestäm exakt när koncentrationen är som högst.</p>',
      Num(2, 'h'),
      [S(PROD, M("u=20t,\\quad u'=20"), M("v=e^{-0{,}5t},\\quad v'=-0{,}5e^{-0{,}5t}"),
         M("c'(t)=20e^{-0{,}5t}-10t\\,e^{-0{,}5t}"), M('=10e^{-0{,}5t}(2-t)')),
       S("Högsta värdet där \\(c'(t)=0\\). Faktorn \\(e^{-0{,}5t}\\) är aldrig 0",
         M('2-t=0\\ \\Rightarrow\\ t=2')),
       S('Kontrollera att det är ett maximum',
         P("\\(c'(t)>0\\) när \\(t<2\\) och \\(c'(t)<0\\) när \\(t>2\\). Grafen vänder alltså nedåt vid \\(t=2\\), som i figuren."))],
      'Koncentrationen är som högst efter 2 timmar.',
      'Derivera med produktregeln och bryt ut \\(e^{-0{,}5t}\\).', 2,
      fig_lak(), raknare=False, formaga=('procedur', 'modellering'), kg='Svara i timmar.'),
    U('kaniner: startantal och antal på lång sikt', KAN,
      '<p>Antalet kaniner på en ö \\(t\\) år efter att de släpptes ut är</p>'
      '<p>\\[N(t)=\\frac{800}{1+7e^{-0{,}4t}}.\\]</p>'
      '<p>Hur många kaniner släpptes ut? Vilket antal närmar sig populationen när lång tid har gått?</p>',
      Flera([Num(100), Num(800)], ['antal från början', 'antal på lång sikt']),
      [S('Antalet från början är \\(N(0)\\), och \\(e^0=1\\)', M('N(0)=\\frac{800}{1+7\\cdot1}=\\frac{800}{8}=100')),
       S('På lång sikt: \\(e^{-0{,}4t}\\to0\\) när \\(t\\to\\infty\\)',
         M('N(t)\\to\\frac{800}{1+0}=800'), P('Linjen \\(y=800\\) är en vågrät asymptot till grafen.'))],
      '100 kaniner släpptes ut, och antalet närmar sig 800.',
      'Sätt in \\(t=0\\). Vad händer med \\(e^{-0{,}4t}\\) när \\(t\\) blir mycket stort?', 1,
      None, raknare=False, formaga=('procedur', 'modellering'), poang='2/0/0'),
    U('medelkostnad per tröja: gränsvärde och antal', ANA,
      '<p>Ett tryckeri gör tröjor med eget tryck. Medelkostnaden per tröja när \\(x\\) tröjor tillverkas är</p>'
      '<p>\\[K(x)=80+\\frac{4000}{x}\\ \\text{kr}.\\]</p>'
      '<p>Hur många tröjor måste tillverkas för att medelkostnaden ska bli 100 kr? Vilket värde närmar sig '
      'medelkostnaden när mycket många tröjor tillverkas?</p>',
      Flera([Num(200), Num(80, 'kr')], ['antal tröjor', 'gränsvärde']),
      [S('Sätt \\(K(x)=100\\)', M('80+\\frac{4000}{x}=100'), M('\\frac{4000}{x}=20\\ \\Rightarrow\\ x=\\frac{4000}{20}=200')),
       S('När \\(x\\to\\infty\\) går \\(\\dfrac{4000}{x}\\to0\\)', M('K(x)\\to80'),
         P('Startkostnaden 4000 kr delas på allt fler tröjor. Kvar blir kostnaden 80 kr för varje tröja.'))],
      '200 tröjor. Medelkostnaden närmar sig 80 kr.',
      'Lös \\(K(x)=100\\). Vad händer med \\(\\dfrac{4000}{x}\\) när \\(x\\) blir mycket stort?', 1,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Ange gränsvärdet i kr.'),
    U('flerval: graf med två asymptoter, med figur', KAN,
      '<p>Figuren visar grafen till en funktion och dess två asymptoter, streckade.</p>{FIG}<p>Vilken funktion är det?</p>',
      Alt([('\\(f(x)=2+\\dfrac{1}{x+1}\\)', True, 'Lodrät asymptot \\(x=-1\\), vågrät \\(y=2\\) och \\(f(0)=3\\) som i figuren.'),
           ('\\(f(x)=2+\\dfrac{1}{x-1}\\)', False, 'Den har den lodräta asymptoten \\(x=1\\), men i figuren är den \\(x=-1\\).'),
           ('\\(f(x)=1+\\dfrac{2}{x+1}\\)', False, 'Den har den vågräta asymptoten \\(y=1\\), men i figuren är den \\(y=2\\).'),
           ('\\(f(x)=2-\\dfrac{1}{x+1}\\)', False, 'Den har rätt asymptoter, men \\(f(0)=1\\). Grafen går genom \\((0,\\,3)\\).')]),
      [S('Lodrät asymptot där nämnaren är 0', P('Asymptoten \\(x=-1\\) kräver nämnaren \\(x+1\\).')),
       S('Vågrät asymptot: \\(\\dfrac{1}{x+1}\\to0\\) när \\(x\\to\\pm\\infty\\)',
         P('Då går \\(f(x)\\) mot konstanten framför bråket. Den ska vara 2.')),
       S('Avgör grenarnas läge med en punkt', P('Grafen går genom \\((0,\\,3)\\).'), M('2+\\frac{1}{0+1}=3\\ \\checkmark'),
         M('2-\\frac{1}{0+1}=1'))],
      '\\(f(x)=2+\\dfrac{1}{x+1}\\).',
      'Var är nämnaren 0? Vad går funktionen mot när \\(x\\) blir stort? Pröva sedan en punkt på grafen.', 2,
      fig_hyp(), raknare=False, formaga=('begrepp', 'resonemang'), poang='2/0/0'),
    U('exponentialfunktion genom två punkter, med figur', KAN,
      '<p>Figuren visar grafen till \\(f(x)=a\\cdot e^{bx}\\). Grafen går genom punkterna \\((0,\\,3)\\) och \\((2,\\,12)\\).</p>'
      '{FIG}<p>Bestäm \\(a\\) och \\(b\\).</p>',
      Flera([Num(3), Num(B_EXP, None, 0.0005)], ['a', 'b']),
      [S('Punkten \\((0,\\,3)\\): \\(e^0=1\\)', M('f(0)=a\\cdot e^{0}=a=3')),
       S('Punkten \\((2,\\,12)\\)', M('3e^{2b}=12\\ \\Rightarrow\\ e^{2b}=4')),
       S('Logaritmera: \\(\\ln e^{k}=k\\)', M('2b=\\ln4\\ \\Rightarrow\\ b=\\frac{\\ln4}{2}=\\ln2\\approx0{,}693'))],
      '\\(a=3\\) och \\(b=\\ln2\\approx0{,}693\\).',
      'Börja med punkten där \\(x=0\\).', 2,
      fig_exp(), raknare=True, formaga=('procedur',), kg='Ange b med tre decimaler.'),
    U('ln(x + 3): asymptot och skärning med y-axeln', ANA,
      '<p>Funktionen \\(f(x)=\\ln(x+3)\\) är definierad för \\(x>-3\\).</p>'
      '<p>Ange grafens lodräta asymptot. Var skär grafen \\(y\\)-axeln?</p>',
      Flera([Num(-3), Num(math.log(3), None, 0.005)], ['asymptoten x =', 'y-koordinat för skärningen']),
      [S('\\(\\ln u\\to-\\infty\\) när \\(u\\to0^+\\)',
         P('\\(x+3\\to0\\) när \\(x\\to-3\\). Grafen går då mot \\(-\\infty\\), så \\(x=-3\\) är en lodrät asymptot.')),
       S('Skärningen med \\(y\\)-axeln: sätt in \\(x=0\\)', M('f(0)=\\ln3\\approx1{,}10'))],
      'Asymptoten är \\(x=-3\\). Grafen skär \\(y\\)-axeln i \\((0;\\,\\ln3)\\approx(0;\\,1{,}10)\\).',
      'För vilket \\(x\\) blir det som står i logaritmen 0? Sätt sedan in \\(x=0\\).', 1,
      None, raknare=True, formaga=('begrepp', 'procedur'), kg='Ange y-koordinaten med två decimaler.'),
    U('nollställen till en rationell funktion', ANA,
      '<p>Funktionen \\(f\\) ges av</p><p>\\[f(x)=\\frac{x^2-4}{x-1}.\\]</p><p>Bestäm funktionens nollställen.</p>',
      Mangd([Num(-2), Num(2)], ['x', 'x']),
      [S('Ett bråk är 0 när täljaren är 0 och nämnaren inte är 0', M('x^2-4=0\\ \\Rightarrow\\ x^2=4\\ \\Rightarrow\\ x=\\pm2')),
       S('Kontrollera nämnaren', P('Nämnaren \\(x-1\\) är 2 − 1 = 1 och −2 − 1 = −3, alltså inte 0. Båda värdena är nollställen.'))],
      'Nollställena är \\(x=-2\\) och \\(x=2\\).',
      'När är ett bråk lika med 0?', 1,
      None, raknare=False, formaga=('procedur',), kg='Skriv ett nollställe i varje fält.'),
    U('flerval: dämpad svängning i en bilfjädring, med figur', KAN,
      '<p>När en bil kör över ett gupp svänger karossen upp och ned. Läget i cm efter \\(t\\) sekunder är</p>'
      '<p>\\[y(t)=5e^{-0{,}2t}\\sin2t.\\]</p>{FIG}'
      '<p>Grafen ligger hela tiden mellan två kurvor som den nuddar i varje topp och dal. Vilka?</p>',
      Alt([('\\(y=5e^{-0{,}2t}\\) och \\(y=-5e^{-0{,}2t}\\)', True,
            '\\(\\sin2t\\) ligger mellan −1 och 1, så \\(y\\) ligger mellan \\(-5e^{-0{,}2t}\\) och \\(5e^{-0{,}2t}\\).'),
           ('\\(y=5\\) och \\(y=-5\\)', False, 'Topparna blir lägre med tiden. Grafen nuddar inte \\(y=5\\).'),
           ('\\(y=e^{-0{,}2t}\\) och \\(y=-e^{-0{,}2t}\\)', False, 'Faktorn 5 saknas. Den första toppen är över 4 cm.'),
           ('\\(y=5e^{0{,}2t}\\) och \\(y=-5e^{0{,}2t}\\)', False, 'De kurvorna växer, men svängningen dör ut.')]),
      [S('Sinus ligger mellan −1 och 1', M('-1\\le\\sin2t\\le1')),
       S('Multiplicera med \\(5e^{-0{,}2t}\\), som alltid är positiv', M('-5e^{-0{,}2t}\\le y(t)\\le5e^{-0{,}2t}'),
         P('Grafen nuddar den övre kurvan när \\(\\sin2t=1\\) och den undre när \\(\\sin2t=-1\\).')),
       S('Jämför med figuren', P('Kurvorna \\(\\pm5e^{-0{,}2t}\\) avtar mot 0, precis som topparna i figuren.'))],
      'Kurvorna \\(y=5e^{-0{,}2t}\\) och \\(y=-5e^{-0{,}2t}\\).',
      'Mellan vilka värden ligger \\(\\sin2t\\)?', 2,
      fig_damp(), raknare=False, formaga=('begrepp', 'resonemang'), poang='2/0/0'),
    U('lastbil: fart med lägst kostnad per km', ANA,
      '<p>Kostnaden för att köra en lastbil beror på farten \\(v\\) km/h. Kostnaden per km är</p>'
      '<p>\\[K(v)=\\frac{v}{10}+\\frac{250}{v}\\ \\text{kr/km},\\quad 30\\le v\\le90.\\]</p>'
      '<p>Den första termen är bränslet och den andra förarens lön. Vid vilken fart är kostnaden per km lägst?</p>',
      Num(50, 'km/h'),
      [S('Derivera: \\(D\\,\\dfrac1v=-\\dfrac1{v^2}\\)', M("K'(v)=\\frac{1}{10}-\\frac{250}{v^2}")),
       S("Lägsta värdet där \\(K'(v)=0\\)", M('\\frac{250}{v^2}=\\frac1{10}\\ \\Rightarrow\\ v^2=2500\\ \\Rightarrow\\ v=50'),
         P('Den negativa lösningen ligger utanför intervallet.')),
       S('Kontrollera att det är ett minimum',
         P("\\(K'(v)<0\\) när \\(v<50\\) och \\(K'(v)>0\\) när \\(v>50\\). Kostnaden är då \\(K(50)=5+5=10\\) kr/km."))],
      'Kostnaden per km är lägst vid 50 km/h.',
      'Derivera och sätt derivatan lika med 0. Skriv \\(\\dfrac{250}{v}\\) som \\(250v^{-1}\\).', 2,
      None, raknare=True, geogebra=True, formaga=('procedur', 'modellering'), kg='Svara i km/h.'),
    U('spegling mellan e^x och ln x, med figur', KAN,
      '<p>Graferna till \\(y=e^x\\) och \\(y=\\ln x\\) är spegelbilder av varandra i linjen \\(y=x\\). '
      'Punkten \\((2;\\,7{,}39)\\) ligger på grafen till \\(y=e^x\\).</p>{FIG}'
      '<p>Vilken punkt på grafen till \\(y=\\ln x\\) får man när punkten speglas i \\(y=x\\)?</p>',
      Flera([Num(7.39, None, 0.005), Num(2)], ['x', 'y']),
      [S('Spegling i \\(y=x\\) byter plats på koordinaterna', M('(a,\\,b)\\ \\mapsto\\ (b,\\,a)'),
         M('(2;\\,7{,}39)\\ \\mapsto\\ (7{,}39;\\,2)')),
       S('Kontroll: \\(\\ln e^2=2\\)', M('\\ln7{,}39\\approx\\ln e^2=2\\ \\checkmark'),
         P('\\(e^x\\) och \\(\\ln x\\) är varandras inverser, så \\(\\ln\\) tar oss tillbaka från \\(e^2\\) till 2.'))],
      'Punkten \\((7{,}39;\\,2)\\).',
      'Vad händer med koordinaterna när en punkt speglas i linjen \\(y=x\\)?', 1,
      fig_spegel(), raknare=False, formaga=('begrepp',)),
]
