r"""Påfyllnad Ma2 linjära ekvationssystem (10 december 2026), omgång 33 i den löpande Ma2-påfyllnaden.

Området hade 52 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): lösa
system med additions- och substitutionsmetoden (även decimaler, bråk och negativa lösningar), kontrollera en lösning, antal
lösningar, ställa upp system i sammanhang (fika, klass, höns och kaniner, triangel, bio, böcker, mynt, saft, flygplan, ålder,
nötter, pengar mellan två personer), en linje genom två punkter och parametrar som ger en viss lösning, ingen lösning eller
oändligt många lösningar. Inga svar upprepar ett annat kort i området. Logg: agent/MA2_LINJARA_EKVATIONSSYSTEM_2026-12-10.md.

  python tools/bygg-ma2-linjara-ekvationssystem-2026-12-10.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, p, li  # noqa: E402

G = Omgang('linjara_ekvationssystem', 1, K2ABC, 'ma2 linjära ekvationssystem 2026-12-10')
K = G.K
L, P, S = 'Lösa och kontrollera ekvationssystem', 'Ekvationssystem i text och med parametrar', 'Ställa upp ekvationssystem i sammanhang'
KON = r'Kontroll: sätt in \(x\) och \(y\) i båda ekvationerna'
ANT = r'Antal lösningar: olika lutning \(k_1\ne k_2\) ger exakt en lösning'


def sy(a, b):
    return r'\begin{cases}' + a + r'\\' + b + r'\end{cases}'


def SY(a, b):
    return p(r'\[' + sy(a, b) + r'\]')


def los(e1, e2):
    """Löser a1x+b1y=c1, a2x+b2y=c2 exakt (för kontroll)."""
    (a1, b1, c1), (a2, b2, c2) = e1, e2
    d = Fr(a1) * b2 - Fr(a2) * b1
    return (Fr(c1) * b2 - Fr(c2) * b1) / d, (Fr(a1) * c2 - Fr(a2) * c1) / d


def par(q, e1, e2, svar, lab=('x', 'y'), tol=1e-9):
    if e1 is not None:
        assert los(e1, e2) == tuple(Fr(v).limit_denominator(1000) for v in svar), (los(e1, e2), svar)
    ordnad(q, list(svar), list(lab), tol=tol)
    return q


def bygg():
    # ================================================================== nivå 1
    q = K(L, 1, p('Lös ekvationssystemet med additionsmetoden.') + SY('x+y=10', 'x-y=4'),
          [li(r'Additionsmetoden: addera ekvationerna så att \(y\) och \(-y\) tar ut varandra', mt(r'2x=14\quad\Rightarrow\quad x=7')),
           li(r'Sätt in \(x=7\) i \(x+y=10\)', mt(r'7+y=10\quad\Rightarrow\quad y=3')),
           li(KON, mt(r'7+3=10,\qquad 7-3=4'))],
          r'\(x=7\) och \(y=3\)', 'Vad händer med y om du adderar ekvationerna?', [7, 3])
    par(q, (1, 1, 10), (1, -1, 4), [7, 3])

    q = K(L, 1, p('Lös ekvationssystemet.') + SY('y=3x', 'x+y=12'),
          [li(r'Substitutionsmetoden: ersätt \(y\) med \(3x\) i den andra ekvationen', mt(r'x+3x=12\quad\Rightarrow\quad 4x=12\quad\Rightarrow\quad x=3')),
           li(r'Sätt in \(x=3\) i \(y=3x\)', mt(r'y=3\cdot3=9'))],
          r'\(x=3\) och \(y=9\)', 'Den första ekvationen säger vad y är. Sätt in det i den andra.', [3, 9])
    par(q, (3, -1, 0), (1, 1, 12), [3, 9])

    q = K(L, 1, p('Bestäm lösningen till ekvationssystemet.') + SY('3x-y=5', 'x+y=7'),
          [li(r'Addera ekvationerna: \(-y+y=0\)', mt(r'4x=12\quad\Rightarrow\quad x=3')),
           li(r'Sätt in \(x=3\) i \(x+y=7\)', mt(r'3+y=7\quad\Rightarrow\quad y=4')),
           li(KON, mt(r'3\cdot3-4=5,\qquad 3+4=7'))],
          r'\(x=3\) och \(y=4\)', 'Termerna −y och +y kan tas bort på en gång.', [3, 4])
    par(q, (3, -1, 5), (1, 1, 7), [3, 4])

    r = r'\((3,\ 2)\)'
    K(L, 1, p('Vilket talpar är en lösning till ekvationssystemet?') + SY('x+2y=7', '3x-y=7'),
      [li(KON, p(r'Pröva \((3,\ 2)\):') + mt(r'3+2\cdot2=7,\qquad 3\cdot3-2=7')),
       li('En lösning måste stämma i båda ekvationerna', p(r'Bara \((3,\ 2)\) gör båda ekvationerna sanna.'))],
      r, 'Sätt in varje talpar i båda ekvationerna. Det räcker inte att en ekvation stämmer.', r, fmt='text',
      formaga=('begrepp', 'procedur'),
      alt=[(r'\((1,\ 3)\)', r'Den första ekvationen stämmer, men \(3\cdot1-3=0\), inte 7.'),
           (r'\((5,\ 1)\)', r'Den första ekvationen stämmer, men \(3\cdot5-1=14\), inte 7.'),
           (r, None),
           (r'\((2,\ -1)\)', r'Den andra ekvationen stämmer, men \(2+2\cdot(-1)=0\), inte 7.')])

    q = K(L, 1, p('Lös ekvationssystemet.') + SY('y=2x-1', 'y=x+3'),
          [li(r'Båda uttrycken är lika med \(y\), så de är lika: \(2x-1=x+3\)', mt(r'x=4')),
           li(r'Sätt in \(x=4\) i \(y=x+3\)', mt(r'y=4+3=7')),
           li(KON, mt(r'2\cdot4-1=7'))],
          r'\(x=4\) och \(y=7\)', 'Båda ekvationerna börjar med y =. Sätt högerleden lika.', [4, 7])
    par(q, (2, -1, 1), (1, -1, -3), [4, 7])

    q = K(S, 1, p('Ett kaffe och en kanelbulle kostar 55 kr tillsammans. Kaffet kostar 15 kr mer än bullen. Vad kostar kaffet och vad kostar bullen?'),
          [li(r'Ställ upp ekvationerna med \(k\) för kaffet och \(b\) för bullen', mt(sy('k+b=55', 'k=b+15'))),
           li(r'Ersätt \(k\) med \(b+15\)', mt(r'b+15+b=55\quad\Rightarrow\quad 2b=40\quad\Rightarrow\quad b=20')),
           li(r'Beräkna \(k=b+15\)', mt(r'k=20+15=35'))],
          'Kaffet kostar 35 kr och bullen 20 kr.', 'Kalla priserna k och b. Vad säger var och en av de två meningarna?', [35, 20],
          formaga=('modellering', 'procedur'))
    par(q, (1, 1, 55), (1, -1, 15), [35, 20], ('kaffe (kr)', 'bulle (kr)'))

    q = K(S, 1, p('I en klass går 28 elever. Det finns 6 fler tjejer än killar. Hur många tjejer och hur många killar går i klassen?'),
          [li(r'Ställ upp ekvationerna med \(t\) tjejer och \(k\) killar', mt(sy('t+k=28', 't-k=6'))),
           li(r'Addera ekvationerna: \(k-k=0\)', mt(r'2t=34\quad\Rightarrow\quad t=17')),
           li(r'Beräkna \(k=28-t\)', mt(r'k=28-17=11'))],
          '17 tjejer och 11 killar.', 'Vad är summan av antalen, och vad är skillnaden?', [17, 11], formaga=('modellering', 'procedur'))
    par(q, (1, 1, 28), (1, -1, 6), [17, 11], ('tjejer', 'killar'))

    r = r'\(h+k=10\) och \(2h+4k=32\)'
    K(S, 1, p(r'På en gård finns höns och kaniner, totalt 10 djur med 32 ben. Låt \(h\) vara antalet höns och \(k\) antalet kaniner. Vilket ekvationssystem beskriver situationen?'),
      [li(r'Antalet djur: \(h+k=10\)', p('Varje höna och varje kanin räknas en gång.')),
       li(r'Antalet ben: \(2h+4k=32\)', p('En höna har 2 ben och en kanin 4 ben.'))],
      r, 'En ekvation handlar om antalet djur och en om antalet ben. Hur många ben har en höna och en kanin?', r, fmt='text',
      formaga=('modellering',),
      alt=[(r'\(h+k=32\) och \(2h+4k=10\)', 'Här har antalet djur och antalet ben bytt plats.'),
           (r'\(h+k=10\) och \(4h+2k=32\)', 'Här har hönsen fått 4 ben och kaninerna 2 ben.'),
           (r'\(h+k=10\) och \(2h+2k=32\)', 'Kaninerna har 4 ben, inte 2.'),
           (r, None)])

    r = 'Exakt en lösning'
    K(P, 1, p('Hur många lösningar har ekvationssystemet?') + SY('y=3x-2', 'y=-x+2'),
      [li(ANT, p(r'Linjerna har \(k=3\) och \(k=-1\). De skär varandra i en punkt.')),
       li('Lösningen', mt(r'3x-2=-x+2\quad\Rightarrow\quad x=1,\qquad y=1'))],
      r, 'Jämför talen framför x. Vad betyder det för linjerna?', r, fmt='text', formaga=('begrepp',),
      alt=[('Ingen lösning', 'Det gäller parallella linjer, men här har linjerna olika lutning.'),
           (r, None),
           ('Två lösningar', 'Två olika räta linjer kan bara skära varandra i högst en punkt.'),
           ('Oändligt många lösningar', 'Det gäller när båda ekvationerna beskriver samma linje.')])

    r = 'Ja, punkten uppfyller båda ekvationerna.'
    K(L, 1, p(r'Ligger punkten \((-1,\ 4)\) på båda linjerna \(2x+y=2\) och \(x-y=-5\)?'),
      [li(r'Sätt in \(x=-1\) och \(y=4\) i \(2x+y=2\)', mt(r'2\cdot(-1)+4=2')),
       li(r'Sätt in i \(x-y=-5\)', mt(r'-1-4=-5')),
       li('Slutsats', p(r'Båda ekvationerna stämmer, så \((-1,\ 4)\) är lösningen till systemet.'))],
      r, 'Sätt in x = −1 och y = 4 i båda ekvationerna.', r, fmt='text', formaga=('begrepp', 'procedur'),
      alt=[('Nej, den ligger bara på den första linjen.', r'Sätt in i den andra: \(-1-4=-5\), så den stämmer också.'),
           (r, None),
           ('Nej, den ligger bara på den andra linjen.', r'Sätt in i den första: \(2\cdot(-1)+4=2\), så den stämmer också.'),
           ('Det går inte att avgöra utan att lösa systemet.', 'Det räcker att sätta in punkten i båda ekvationerna.')])

    q = K(S, 1, p('En likbent triangel har omkretsen 26 cm. Basen är 5 cm längre än var och en av de två lika långa sidorna. Hur lång är basen och hur långa är sidorna?'),
          [li(r'Ställ upp ekvationerna med basen \(b\) och sidan \(s\)', mt(sy('b+2s=26', 'b=s+5'))),
           li(r'Ersätt \(b\) med \(s+5\)', mt(r's+5+2s=26\quad\Rightarrow\quad 3s=21\quad\Rightarrow\quad s=7')),
           li(r'Beräkna \(b=s+5\)', mt(r'b=12'))],
          'Basen är 12 cm och sidorna är 7 cm.', 'Omkretsen består av basen och två lika långa sidor.', [12, 7],
          formaga=('modellering', 'procedur'))
    par(q, (1, 2, 26), (1, -1, 5), [12, 7], ('basen (cm)', 'sidan (cm)'))

    q = K(P, 1, p('Ett tal är tre gånger så stort som ett annat tal. Skillnaden mellan talen är 10. Bestäm talen.'),
          [li(r'Ställ upp ekvationerna med det större talet \(x\) och det mindre \(y\)', mt(sy('x=3y', 'x-y=10'))),
           li(r'Ersätt \(x\) med \(3y\)', mt(r'3y-y=10\quad\Rightarrow\quad y=5,\qquad x=15'))],
          'Talen är 15 och 5.', 'Skriv en ekvation för varje mening. Det större talet är 3y.', [15, 5],
          formaga=('modellering', 'procedur'))
    par(q, (1, -3, 0), (1, -1, 10), [15, 5], ('det större talet', 'det mindre talet'))

    # ================================================================== nivå 2
    q = K(L, 2, p('Lös ekvationssystemet.') + SY('3x+2y=19', 'x-2y=1'),
          [li(r'Addera ekvationerna: \(2y-2y=0\)', mt(r'4x=20\quad\Rightarrow\quad x=5')),
           li(r'Sätt in \(x=5\) i \(x-2y=1\)', mt(r'5-2y=1\quad\Rightarrow\quad y=2')),
           li(KON, mt(r'3\cdot5+2\cdot2=19'))],
          r'\(x=5\) och \(y=2\)', 'Titta på y-termerna. Vad händer om du adderar ekvationerna?', [5, 2])
    par(q, (3, 2, 19), (1, -2, 1), [5, 2])

    q = K(L, 2, p('Lös ekvationssystemet.') + SY('3x+2y=20', 'x+y=8'),
          [li(r'Multiplicera den andra ekvationen med 2: \(2x+2y=16\)', p(r'Nu har båda ekvationerna termen \(2y\).')),
           li(r'Subtrahera: \((3x+2y)-(2x+2y)=20-16\)', mt(r'x=4')),
           li(r'Sätt in \(x=4\) i \(x+y=8\)', mt(r'y=4'))],
          r'\(x=4\) och \(y=4\)', 'Ingen variabel försvinner direkt. Multiplicera den andra ekvationen så att y-termerna blir lika.', [4, 4])
    par(q, (3, 2, 20), (1, 1, 8), [4, 4])

    q = K(L, 2, p('Lös ekvationssystemet.') + SY('4x+y=5', '2x-3y=13'),
          [li(r'Lös ut \(y\) ur den första ekvationen: \(y=5-4x\)', p('Sätt in i den andra ekvationen.')
              + mt(r'2x-3(5-4x)=13\quad\Rightarrow\quad 2x-15+12x=13\quad\Rightarrow\quad 14x=28\quad\Rightarrow\quad x=2')),
           li(r'Beräkna \(y=5-4x\)', mt(r'y=5-8=-3')),
           li(KON, mt(r'2\cdot2-3\cdot(-3)=4+9=13'))],
          r'\(x=2\) och \(y=-3\)', 'Lös ut y ur den första ekvationen. Var noga med minustecknet när du sätter in.', [2, -3])
    par(q, (4, 1, 5), (2, -3, 13), [2, -3])

    q = K(L, 2, p('Lös ekvationssystemet.') + SY(r'0{,}2x+0{,}5y=4', 'x+y=11'),
          [li(r'Multiplicera den första ekvationen med 10 så att decimalerna försvinner', mt(r'2x+5y=40')),
           li(r'Lös ut \(x=11-y\) och sätt in', mt(r'2(11-y)+5y=40\quad\Rightarrow\quad 22+3y=40\quad\Rightarrow\quad y=6')),
           li(r'Beräkna \(x=11-y\)', mt(r'x=5'))],
          r'\(x=5\) och \(y=6\)', 'Gör om den första ekvationen så att den får heltal.', [5, 6])
    par(q, (Fr(1, 5), Fr(1, 2), 4), (1, 1, 11), [5, 6])

    K(P, 2, p(r'Ekvationssystemet har lösningen \(x=3\), \(y=2\). Bestäm konstanten \(a\).') + SY('ax+3y=27', 'x-y=1'),
      [li(r'En lösning uppfyller ekvationerna: sätt in \(x=3\) och \(y=2\) i \(ax+3y=27\)', mt(r'3a+6=27\quad\Rightarrow\quad 3a=21\quad\Rightarrow\quad a=7')),
       li('Kontroll med den andra ekvationen', mt(r'3-2=1'))],
      r'\(a=7\)', 'Sätt in den givna lösningen i ekvationen där a finns.', 7, formaga=('begrepp', 'procedur'))

    r = 'Ingen lösning'
    K(P, 2, p('Hur många lösningar har ekvationssystemet? Motivera med hjälp av linjerna.') + SY('x+3y=4', '2x+6y=5'),
      [li(r'Skriv om på formen \(y=kx+m\)', mt(r'y=-\frac13x+\frac43,\qquad y=-\frac13x+\frac56')),
       li(r'Samma lutning \(k\) men olika \(m\): linjerna är parallella', p('Parallella linjer skär aldrig varandra.'))],
      r, 'Multiplicera den första ekvationen med 2. Jämför sedan med den andra.', r, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('Exakt en lösning', 'Linjerna har samma lutning, så de skär inte varandra i en punkt.'),
           (r, None),
           ('Oändligt många lösningar', r'Då skulle den andra ekvationen vara \(2x+6y=8\). Nu står det 5.'),
           ('Två lösningar', 'Två räta linjer kan inte skära varandra i exakt två punkter.')])

    q = K(S, 2, p('På bio betalar 3 vuxna och 2 barn 520 kr. En annan familj med 2 vuxna och 3 barn betalar 480 kr. Vad kostar en vuxenbiljett och en barnbiljett?'),
          [li(r'Ställ upp ekvationerna med priserna \(v\) och \(b\)', mt(sy('3v+2b=520', '2v+3b=480'))),
           li(r'Addera ekvationerna och dela med 5', mt(r'5v+5b=1\,000\quad\Rightarrow\quad v+b=200')),
           li(r'Subtrahera den andra ekvationen från den första', mt(r'v-b=40')),
           li(r'Lös \(v+b=200\) och \(v-b=40\)', mt(r'2v=240\quad\Rightarrow\quad v=120,\qquad b=80'))],
          'En vuxenbiljett kostar 120 kr och en barnbiljett 80 kr.', 'Kalla priserna v och b. Pröva att addera och subtrahera ekvationerna.',
          [120, 80], formaga=('modellering', 'procedur'))
    par(q, (3, 2, 520), (2, 3, 480), [120, 80], ('vuxen (kr)', 'barn (kr)'))

    q = K(S, 2, p('En skola köper 15 böcker. Pocketböckerna kostar 89 kr styck och de inbundna 149 kr styck. Totalt kostar böckerna 1 755 kr. Hur många av varje sort köper skolan?'),
          [li(r'Ställ upp ekvationerna med \(p\) pocketböcker och \(i\) inbundna', mt(sy('p+i=15', r'89p+149i=1\,755'))),
           li(r'Ersätt \(p\) med \(15-i\)', mt(r'89(15-i)+149i=1\,755\quad\Rightarrow\quad 1\,335+60i=1\,755\quad\Rightarrow\quad i=7')),
           li(r'Beräkna \(p=15-i\)', mt(r'p=8'))],
          '8 pocketböcker och 7 inbundna böcker.', 'En ekvation gäller antalet böcker och en gäller priset.', [8, 7], mr=True,
          formaga=('modellering', 'procedur'))
    par(q, (1, 1, 15), (89, 149, 1755), [8, 7], ('pocket', 'inbundna'))

    q = K(S, 2, p('Lisa har bara femkronor och tiokronor i sin plånbok, 18 mynt som är värda 125 kr. Hur många femkronor och hur många tiokronor har hon?'),
          [li(r'Ställ upp ekvationerna med \(f\) femkronor och \(t\) tiokronor', mt(sy('f+t=18', '5f+10t=125'))),
           li(r'Ersätt \(t\) med \(18-f\)', mt(r'5f+10(18-f)=125\quad\Rightarrow\quad 180-5f=125\quad\Rightarrow\quad f=11')),
           li(r'Beräkna \(t=18-f\)', mt(r't=7'))],
          '11 femkronor och 7 tiokronor.', 'En ekvation handlar om antalet mynt och en om värdet i kronor.', [11, 7],
          formaga=('modellering', 'procedur'))
    par(q, (1, 1, 18), (5, 10, 125), [11, 7], ('femkronor', 'tiokronor'))

    q = K(P, 2, p(r'Linjen \(y=kx+m\) går genom punkterna \((2,\ 7)\) och \((5,\ 16)\). Bestäm \(k\) och \(m\) med ett ekvationssystem.'),
          [li(r'Sätt in punkterna i \(y=kx+m\)', mt(sy('2k+m=7', '5k+m=16'))),
           li('Subtrahera den första ekvationen från den andra', mt(r'3k=9\quad\Rightarrow\quad k=3')),
           li(r'Sätt in \(k=3\) i \(2k+m=7\)', mt(r'6+m=7\quad\Rightarrow\quad m=1'))],
          r'\(k=3\) och \(m=1\)', 'Varje punkt ger en ekvation där k och m är de obekanta.', [3, 1], formaga=('procedur', 'begrepp'))
    par(q, (2, 1, 7), (5, 1, 16), [3, 1], ('k', 'm'))

    # ================================================================== nivå 3
    q = K(P, 3, p(r'Ekvationssystemet har lösningen \(x=2\), \(y=1\). Bestäm konstanterna \(a\) och \(b\).') + SY('ax+by=13', 'bx-ay=1'),
          [li(r'Sätt in \(x=2\) och \(y=1\): nu är \(a\) och \(b\) de obekanta', mt(sy('2a+b=13', '-a+2b=1'))),
           li(r'Lös ut \(a=2b-1\) ur den andra ekvationen och sätt in', mt(r'2(2b-1)+b=13\quad\Rightarrow\quad 5b=15\quad\Rightarrow\quad b=3')),
           li(r'Beräkna \(a=2b-1\)', mt(r'a=5')),
           li(KON, mt(r'5\cdot2+3\cdot1=13,\qquad 3\cdot2-5\cdot1=1'))],
          r'\(a=5\) och \(b=3\)', 'Sätt in den givna lösningen. Då får du ett nytt system där a och b är obekanta.', [5, 3],
          formaga=('problemlösning', 'procedur'))
    par(q, (2, 1, 13), (-1, 2, 1), [5, 3], ('a', 'b'))

    q = K(S, 3, p('Ett saftkoncentrat finns i två styrkor: 30 % och 80 % saft. Hur många liter av varje ska blandas för att få 10 liter med 50 % saft?'),
          [li(r'Ställ upp ekvationerna med \(x\) liter av 30 % och \(y\) liter av 80 %', mt(sy('x+y=10', r'0{,}3x+0{,}8y=0{,}5\cdot10'))),
           li(r'Ersätt \(y\) med \(10-x\)', mt(r'0{,}3x+0{,}8(10-x)=5\quad\Rightarrow\quad 8-0{,}5x=5\quad\Rightarrow\quad x=6')),
           li(r'Beräkna \(y=10-x\)', mt(r'y=4'))],
          '6 liter av 30 % och 4 liter av 80 %.', 'En ekvation gäller volymen. Den andra gäller hur många liter ren saft blandningen innehåller.',
          [6, 4], formaga=('modellering', 'problemlösning'))
    par(q, (1, 1, 10), (Fr(3, 10), Fr(4, 5), 5), [6, 4], ('30 % (liter)', '80 % (liter)'))

    q = K(S, 3, p('Ett flygplan flyger 1 800 km med medvind på 2 timmar. Tillbaka, mot vinden, tar samma sträcka 2,5 timmar. Bestäm planets fart utan vind och vindens fart.'),
          [li(r'Farten med medvind är \(v+w\) och mot vinden \(v-w\): \(\text{fart}=\dfrac{\text{sträcka}}{\text{tid}}\)', mt(r'v+w=\frac{1\,800}{2}=900,\qquad v-w=\frac{1\,800}{2{,}5}=720')),
           li('Addera ekvationerna', mt(r'2v=1\,620\quad\Rightarrow\quad v=810')),
           li(r'Beräkna \(w=900-v\)', mt(r'w=90'))],
          'Planet flyger 810 km/h och vinden blåser 90 km/h.', 'Vinden hjälper åt ena hållet och bromsar åt andra. Räkna ut farten åt varje håll.',
          [810, 90], formaga=('modellering', 'problemlösning'))
    par(q, (1, 1, 900), (1, -1, 720), [810, 90], ('planet (km/h)', 'vinden (km/h)'))

    K(P, 3, p(r'Bestäm \(a\) så att ekvationssystemet saknar lösning.') + SY('2x+3y=6', '4x+ay=7'),
      [li(r'Ingen lösning: parallella linjer, \(k_1=k_2\) men \(m_1\ne m_2\)', p(r'Multiplicera den första ekvationen med 2: \(4x+6y=12\).')),
       li(r'Jämför med \(4x+ay=7\)', p(r'Med \(a=6\) blir vänsterleden lika men högerleden olika (12 och 7). Då finns ingen lösning.'))],
      r'\(a=6\)', 'Multiplicera den första ekvationen så att x-termerna blir lika.', 6, formaga=('begrepp', 'problemlösning'))

    q = K(L, 3, p('Lös ekvationssystemet.') + SY(r'\dfrac x4+\dfrac y2=4', '2x-y=2'),
          [li(r'Multiplicera den första ekvationen med 4: \(x+2y=16\)', p('Nu har ekvationen inga bråk.')),
           li(r'Lös ut \(y=2x-2\) ur den andra ekvationen och sätt in', mt(r'x+2(2x-2)=16\quad\Rightarrow\quad 5x=20\quad\Rightarrow\quad x=4')),
           li(r'Beräkna \(y=2x-2\)', mt(r'y=6')),
           li(KON, mt(r'\frac44+\frac62=1+3=4'))],
          r'\(x=4\) och \(y=6\)', 'Ta bort bråken genom att multiplicera med minsta gemensamma nämnaren.', [4, 6])
    par(q, (Fr(1, 4), Fr(1, 2), 4), (2, -1, 2), [4, 6])

    # ================================================================== nivå 4
    q = K(S, 4, p('Åsa är tre gånger så gammal som sin son. Om 12 år är hon dubbelt så gammal som han. Hur gamla är de nu?'),
          [li(r'Ställ upp ekvationerna med Åsas ålder \(a\) och sonens ålder \(s\)', mt(sy('a=3s', 'a+12=2(s+12)'))),
           li(r'Ersätt \(a\) med \(3s\)', mt(r'3s+12=2s+24\quad\Rightarrow\quad s=12')),
           li(r'Beräkna \(a=3s\)', mt(r'a=36')),
           li('Kontroll om 12 år', mt(r'36+12=48,\qquad 2\cdot(12+12)=48'))],
          'Åsa är 36 år och sonen 12 år.', 'Om 12 år har båda blivit 12 år äldre. Skriv det i den andra ekvationen.', [36, 12],
          formaga=('modellering', 'problemlösning'))
    par(q, (1, -3, 0), (1, -2, 12), [36, 12], ('Åsa (år)', 'sonen (år)'))

    K(P, 4, p(r'Ekvationssystemet har en lösning där \(y=3x\). Bestäm \(a\).') + SY('ax+y=5', 'x+ay=7'),
      [li(r'Ersätt \(y\) med \(3x\) i båda ekvationerna', mt(r'(a+3)x=5,\qquad (1+3a)x=7')),
       li(r'Dela ekvationerna med varandra: \(\dfrac{a+3}{1+3a}=\dfrac57\)', mt(r'7(a+3)=5(1+3a)\quad\Rightarrow\quad 7a+21=5+15a\quad\Rightarrow\quad a=2')),
       li(KON, p(r'Med \(a=2\) blir \(5x=5\), så \(x=1\) och \(y=3\).') + mt(r'2\cdot1+3=5,\qquad 1+2\cdot3=7'))],
      r'\(a=2\)', 'Sätt in y = 3x i båda ekvationerna. Då får du två ekvationer med x och a.', 2,
      formaga=('problemlösning', 'resonemang'))

    q = K(S, 4, p('En butik säljer cashewnötter för 160 kr/kg och pekannötter för 240 kr/kg. Butiken vill blanda 5 kg nötter som ska kosta 216 kr/kg. Hur många kg av varje sort behövs?'),
          [li(r'Ställ upp ekvationerna med \(c\) kg cashew och \(p\) kg pekan', mt(sy('c+p=5', r'160c+240p=216\cdot5'))),
           li(r'Ersätt \(c\) med \(5-p\)', mt(r'160(5-p)+240p=1\,080\quad\Rightarrow\quad 800+80p=1\,080\quad\Rightarrow\quad p=3{,}5')),
           li(r'Beräkna \(c=5-p\)', mt(r'c=1{,}5'))],
          r'1,5 kg cashewnötter och 3,5 kg pekannötter.', 'Blandningens pris är 5 kg gånger 216 kr. Skriv en ekvation för priset.',
          [1.5, 3.5], mr=True, formaga=('modellering', 'problemlösning'))
    par(q, (1, 1, 5), (160, 240, 1080), [1.5, 3.5], ('cashew (kg)', 'pekan (kg)'))

    # ================================================================== nivå 5
    q = K(P, 5, p(r'Bestäm \(a\) och \(b\) så att ekvationssystemet har oändligt många lösningar.') + SY('ax+3y=b', '2x+6y=10'),
          [li(r'Oändligt många lösningar: båda ekvationerna beskriver samma linje', p(r'Den andra ekvationen ska vara den första multiplicerad med samma tal.')),
           li(r'Dela den andra ekvationen med 2: \(\dfrac{2x+6y}{2}=\dfrac{10}{2}\)', mt(r'x+3y=5')),
           li('Jämför med den första ekvationen', p(r'\(ax+3y=b\) blir samma ekvation när \(a=1\) och \(b=5\).'))],
          r'\(a=1\) och \(b=5\)', 'Vilket tal ska den andra ekvationen delas med för att y-termen blir 3y?', [1, 5],
          formaga=('begrepp', 'resonemang'))
    par(q, None, None, [1, 5], ('a', 'b'))

    q = K(S, 5, p('Om Kalle ger Lisa 10 kr har de lika mycket pengar. Om Lisa i stället ger Kalle 10 kr har Kalle dubbelt så mycket som Lisa. Hur mycket pengar har var och en?'),
          [li(r'Ställ upp ekvationerna med \(k\) kr för Kalle och \(l\) kr för Lisa', mt(sy('k-10=l+10', 'k+10=2(l-10)'))),
           li(r'Den första ekvationen ger \(k=l+20\). Sätt in i den andra', mt(r'l+30=2l-20\quad\Rightarrow\quad l=50')),
           li(r'Beräkna \(k=l+20\)', mt(r'k=70')),
           li('Kontroll', mt(r'70-10=60=50+10,\qquad 70+10=80=2\cdot(50-10)'))],
          'Kalle har 70 kr och Lisa 50 kr.', 'När Kalle ger bort 10 kr får Lisa 10 kr mer. Skriv båda situationerna som ekvationer.',
          [70, 50], formaga=('modellering', 'problemlösning'))
    par(q, (1, -1, 20), (1, -2, -30), [70, 50], ('Kalle (kr)', 'Lisa (kr)'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
