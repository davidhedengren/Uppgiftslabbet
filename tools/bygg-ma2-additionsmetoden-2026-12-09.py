"""Påfyllnad Ma2 additionsmetoden (9 december 2026), omgång 13 i den löpande Ma2-påfyllnaden.

Området hade 43 kort (Ma2a, Ma2b och Ma2c). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5,
nivå 4: 3, nivå 5: 2): addera eller subtrahera direkt, välja multiplikator, rätt räknesätt, sätta in ett känt värde,
summa och differens, kaffe och bulle, hotellrum, linjer i en figur, ekvationer som först ska ordnas, båda ekvationerna
multiplicerade, bråkkoefficienter, parametrar för ingen lösning och oändligt många lösningar, blandning av lösningar,
båt i ström och ett tvåsiffrigt tal. Alla svar räknas om här. Logg: agent/MA2_ADDITIONSMETODEN_2026-12-09.md.

  python tools/bygg-ma2-additionsmetoden-2026-12-09.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, ORA, BLA  # noqa: E402

G = Omgang('additionsmetoden', 1, K2ABC, 'ma2 additionsmetoden 2026-12-09')
K = G.K
E, M = 'Eliminera med additionsmetoden', 'Välja multiplikator och parametrar'
XY = ['x', 'y']


def sys2(a, b):
    return r'\begin{cases}' + a + r'\\' + b + r'\end{cases}'


def los(e1, e2, x, y):
    """Kontrollerar att (x, y) löser a1 x + b1 y = c1 och a2 x + b2 y = c2 (givna som tupler)."""
    x, y = Fr(x), Fr(y)
    for a, b, c in (e1, e2):
        assert a * x + b * y == c, (a, b, c, x, y)
    d = e1[0] * e2[1] - e1[1] * e2[0]
    assert d != 0, 'systemet har inte en entydig lösning'
    return [int(t) if t.denominator == 1 else float(t) for t in (x, y)]


def par(q, v, etiketter=XY, enhet=None):
    return ordnad(q, v, etiketter, enhet=enhet)


def bygg():
    # ================================================================== nivå 1
    v = los((1, 1, 14), (1, -1, 4), 9, 5)
    q = K(E, 1, p(r'Lös ekvationssystemet med additionsmetoden.') + mt(sys2('x+y=14', 'x-y=4')),
          [li(r'Addera ekvationerna: \(y\) och \(-y\) tar ut varandra', al(r'(x+y)+(x-y)=14+4', r'2x=18', r'x=9')),
           li(r'Sätt in \(x=9\) i \(x+y=14\)', mt(r'9+y=14\quad\Rightarrow\quad y=5'))],
          r'\(x=9,\ y=5\)', r'Vad händer med \(y\)-termerna om du adderar vänsterleden och högerleden var för sig?', v)
    par(q, v)

    v = los((2, 1, 13), (3, -1, 12), 5, 3)
    q = K(E, 1, p(r'Lös systemet.') + mt(sys2('2x+y=13', '3x-y=12')),
          [li(r'Addera ekvationerna: \(y+(-y)=0\)', al(r'5x=25', r'x=5')),
           li(r'Sätt in \(x=5\) i \(2x+y=13\)', mt(r'10+y=13\quad\Rightarrow\quad y=3')),
           li(r'Kontroll i \(3x-y=12\)', mt(r'15-3=12'))],
          r'\(x=5,\ y=3\)', r'Koefficienterna framför \(y\) är \(1\) och \(-1\). Vilken variabel blir kvar när du adderar?', v)
    par(q, v)

    v = los((1, 3, 10), (-1, 2, 5), 1, 3)
    q = K(E, 1, p(r'Lös systemet med additionsmetoden.') + mt(sys2('x+3y=10', '-x+2y=5')),
          [li(r'Addera ekvationerna: \(x\) och \(-x\) tar ut varandra', al(r'5y=15', r'y=3')),
           li(r'Sätt in \(y=3\) i \(x+3y=10\)', mt(r'x+9=10\quad\Rightarrow\quad x=1'))],
          r'\(x=1,\ y=3\)', r'Här är det \(x\)-termerna som har motsatta tecken. Lös ut \(y\) först.', v)
    par(q, v)

    r = r'\(5x=15\)'
    K(E, 1, p(r'Vilken ekvation får du om du adderar ekvationerna i systemet?') + mt(sys2('4x-2y=6', 'x+2y=9')),
      [li(r'Addera vänsterleden: \(-2y+2y=0\)', mt(r'4x+x=5x')),
       li('Addera högerleden', mt(r'6+9=15')),
       li('Ny ekvation', mt(r'5x=15'))],
      r, r'Addera vänsterleden för sig och högerleden för sig. Vad händer med \(-2y\) och \(2y\)?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(5x+4y=15\)', r'\(-2y\) och \(2y\) har motsatta tecken, så summan blir \(0\), inte \(4y\).'),
           (r'\(3x=-3\)', r'Det är skillnaden mellan ekvationerna. Vid addition blir det \(4x+x\) och \(6+9\).'),
           (r, None),
           (r'\(5x=54\)', r'Högerleden ska adderas, \(6+9=15\). De ska inte multipliceras.')])

    assert Fr(3) * -1 + 3 == 0
    K(M, 1, p(r'Med vilket tal ska den andra ekvationen multipliceras för att \(y\) ska försvinna när ekvationerna sedan '
              r'adderas?') + mt(sys2('2x+3y=8', 'x-y=-1')),
      [li(r'\(y\)-termerna ska bli motsatta tal: \(3y\) och \(-3y\)', p(r'Den andra ekvationen har \(-y\). Den behöver bli \(-3y\).')),
       li(r'Multiplicera \(x-y=-1\) med 3', mt(r'3x-3y=-3')),
       li(r'Kontroll: addera till \(2x+3y=8\)', mt(r'5x=5'))],
      r'Den andra ekvationen ska multipliceras med 3.', r'Den första ekvationen har \(3y\). Vad ska \(-y\) bli för att de ska ta ut varandra?', 3)

    v = los((4, 3, 27), (1, 3, 18), 3, 5)
    q = K(E, 1, p(r'Lös systemet genom att subtrahera den nedre ekvationen från den övre.') + mt(sys2('4x+3y=27', 'x+3y=18')),
          [li(r'Subtrahera: \(3y-3y=0\)', al(r'(4x+3y)-(x+3y)=27-18', r'3x=9', r'x=3')),
           li(r'Sätt in \(x=3\) i \(x+3y=18\)', mt(r'3+3y=18\quad\Rightarrow\quad 3y=15\quad\Rightarrow\quad y=5'))],
          r'\(x=3,\ y=5\)', r'Båda ekvationerna har \(3y\). Vad blir \(3y-3y\)?', v)
    par(q, v)

    v = los((1, 1, 25), (1, -1, 7), 16, 9)
    q = K(E, 1, p(r'Summan av två tal är 25 och skillnaden mellan dem är 7. Vilka är talen?'),
          [li('Ställ upp ett ekvationssystem', p(r'Kalla det större talet \(x\) och det mindre \(y\).') + mt(sys2('x+y=25', 'x-y=7'))),
           li(r'Addera ekvationerna: \(y\) och \(-y\) tar ut varandra', al(r'2x=32', r'x=16')),
           li(r'Sätt in \(x=16\) i \(x+y=25\)', mt(r'y=25-16=9'))],
          r'Talen är 16 och 9.', r'Kalla talen \(x\) och \(y\). Skriv en ekvation för summan och en för skillnaden.', v,
          formaga=('problemlösning',))
    par(q, v, ['det större talet', 'det mindre talet'])

    assert 3 * 4 + -6 == 6 and 4 - -6 == 10
    K(E, 1, p(r'Lukas adderar ekvationerna i systemet nedan och får fram att \(x=4\). Vilket värde har \(y\)?')
      + mt(sys2('3x+y=6', 'x-y=10')),
      [li(r'Sätt in \(x=4\) i \(3x+y=6\)', al(r'12+y=6', r'y=-6')),
       li(r'Kontroll i \(x-y=10\)', mt(r'4-(-6)=10'))],
      r'\(y=-6\)', r'Sätt in \(x=4\) i en av ekvationerna. Den första ger minst räkning.', -6)

    r = 'Subtrahera den nedre ekvationen från den övre.'
    K(E, 1, p(r'Vilket räknesätt eliminerar \(y\) direkt i systemet?') + mt(sys2('5x+y=17', '2x+y=8')),
      [li(r'Båda ekvationerna har \(+y\)', p(r'Termerna är lika, inte motsatta. Då försvinner \(y\) om man tar skillnaden.')),
       li(r'Subtrahera: \(y-y=0\)', al(r'(5x+y)-(2x+y)=17-8', r'3x=9'))],
      r, r'Har \(y\)-termerna samma tecken eller motsatta tecken? Vilket räknesätt gör då att de tar ut varandra?', r,
      fmt='text', formaga=('begrepp',),
      alt=[('Addera ekvationerna.', r'Då blir det \(y+y=2y\). Termerna tar bara ut varandra om de har motsatta tecken.'),
           (r, None),
           ('Multiplicera den övre ekvationen med 2 och addera.', r'Då får du \(2y+y=3y\). Variabeln \(y\) finns kvar.'),
           ('Dividera den övre ekvationen med 5.', r'Då blir \(x\)-termen \(x\), men \(y\) försvinner inte av det.')])

    v = los((2, 5, 1), (-2, 3, 7), -2, 1)
    q = K(E, 1, p(r'Lös systemet med additionsmetoden.') + mt(sys2('2x+5y=1', '-2x+3y=7')),
          [li(r'Addera ekvationerna: \(2x\) och \(-2x\) tar ut varandra', al(r'8y=8', r'y=1')),
           li(r'Sätt in \(y=1\) i \(2x+5y=1\)', al(r'2x+5=1', r'2x=-4', r'x=-2'))],
          r'\(x=-2,\ y=1\)', r'Vilka termer har motsatta tecken? Bestäm först den variabel som blir kvar.', v)
    par(q, v)

    K(M, 1, p(r'Med vilket tal ska den första ekvationen multipliceras för att \(x\) ska försvinna när ekvationerna sedan '
              r'adderas?') + mt(sys2('x+2y=4', '3x-y=5')),
      [li(r'\(x\)-termerna ska bli motsatta tal: \(-3x\) och \(3x\)', p(r'Den första ekvationen har \(x\), och den behöver bli \(-3x\).')),
       li(r'Multiplicera \(x+2y=4\) med \(-3\)', mt(r'-3x-6y=-12')),
       li(r'Kontroll: addera till \(3x-y=5\)', mt(r'-7y=-7'))],
      r'Den första ekvationen ska multipliceras med \(-3\).', r'Den andra ekvationen har \(3x\). Ska multiplikatorn vara positiv eller negativ?', -3)

    v = los((1, 1, 45), (1, -1, 15), 30, 15)
    q = K(E, 1, p(r'En kopp kaffe och en bulle kostar tillsammans 45 kr. Kaffet kostar 15 kr mer än bullen. Med \(x\) kr för '
                  r'kaffet och \(y\) kr för bullen gäller')
          + mt(sys2('x+y=45', 'x-y=15')) + p('Vad kostar kaffet och vad kostar bullen?'),
          [li(r'Addera ekvationerna: \(y\) och \(-y\) tar ut varandra', al(r'2x=60', r'x=30')),
           li(r'Sätt in \(x=30\) i \(x+y=45\)', mt(r'y=45-30=15'))],
          r'Kaffet kostar 30 kr och bullen 15 kr.', r'Addera ekvationerna. Hur mycket kostar två koppar kaffe enligt den nya ekvationen?', v)
    par(q, v, ['kaffet', 'bullen'], 'kr')

    # ================================================================== nivå 2
    v = los((3, 2, 7), (1, -1, 4), 3, -1)
    q = K(E, 2, p(r'Lös systemet med additionsmetoden.') + mt(sys2('3x+2y=7', 'x-y=4')),
          [li(r'Multiplicera \(x-y=4\) med 2 så att \(y\)-termerna blir \(2y\) och \(-2y\)', mt(r'2x-2y=8')),
           li(r'Addera till \(3x+2y=7\)', al(r'5x=15', r'x=3')),
           li(r'Sätt in \(x=3\) i \(x-y=4\)', mt(r'3-y=4\quad\Rightarrow\quad y=-1'))],
          r'\(x=3,\ y=-1\)', r'Vilken ekvation ska multipliceras, och med vad, för att \(y\)-termerna ska bli motsatta tal?', v)
    par(q, v)

    v = los((2, 3, -4), (1, -1, 3), 1, -2)
    q = K(E, 2, p(r'Lös ekvationssystemet.') + mt(sys2('2x+3y=-4', 'x-y=3')),
          [li(r'Multiplicera \(x-y=3\) med 3 så att \(y\) kan elimineras', mt(r'3x-3y=9')),
           li(r'Addera till \(2x+3y=-4\)', al(r'5x=5', r'x=1')),
           li(r'Sätt in \(x=1\) i \(x-y=3\)', mt(r'1-y=3\quad\Rightarrow\quad y=-2')),
           li(r'Kontroll i \(2x+3y=-4\)', mt(r'2-6=-4'))],
          r'\(x=1,\ y=-2\)', r'Gör om den andra ekvationen så att \(y\)-termen blir \(-3y\). Var noga med högerledet.', v)
    par(q, v)

    v = los((4, 2, 5), (1, -1, -1), Fr(1, 2), Fr(3, 2))
    q = K(E, 2, p(r'Lös systemet med additionsmetoden.') + mt(sys2('4x+2y=5', 'x-y=-1')),
          [li(r'Multiplicera \(x-y=-1\) med 2', mt(r'2x-2y=-2')),
           li(r'Addera till \(4x+2y=5\): \(2y-2y=0\)', al(r'6x=3', r'x=\tfrac12=0{,}5')),
           li(r'Sätt in \(x=0{,}5\) i \(x-y=-1\)', mt(r'0{,}5-y=-1\quad\Rightarrow\quad y=1{,}5'))],
          r'\(x=0{,}5,\ y=1{,}5\)', r'Multiplicera den andra ekvationen så att \(y\)-termerna blir motsatta. Värdena behöver inte bli heltal.', v)
    par(q, v)

    r = r'Multiplicera den övre ekvationen med \(-2\).'
    K(M, 2, p(r'Vilket steg gör att \(x\) försvinner när ekvationerna sedan adderas?') + mt(sys2('3x+2y=8', '6x-5y=7')),
      [li(r'\(x\)-termerna ska bli motsatta tal: \(-6x\) och \(6x\)', p(r'\(3x\) blir \(-6x\) om den övre ekvationen multipliceras med \(-2\).')),
       li('Kontroll', al(r'{-6x}-4y=-16', r'6x-5y=7', r'\text{Summa: }-9y=-9'))],
      r, r'Den nedre ekvationen har \(6x\). Vad ska \(3x\) bli för att summan av \(x\)-termerna ska bli noll?', r,
      fmt='text', formaga=('begrepp',),
      alt=[(r'Multiplicera den övre ekvationen med 2.', r'Då blir det \(6x+6x=12x\) vid addition. Multiplikatorn måste vara negativ.'),
           (r'Multiplicera den nedre ekvationen med 3.', r'Då blir \(x\)-termerna \(3x\) och \(18x\), som inte tar ut varandra.'),
           (r'Multiplicera den övre ekvationen med \(-3\).', r'Då blir det \(-9x+6x=-3x\). Variabeln \(x\) finns kvar.'),
           (r, None)])

    v = los((1, 4, 9), (2, 3, 8), 1, 2)
    q = K(E, 2, p(r'Lös systemet.') + mt(sys2('x+4y=9', '2x+3y=8')),
          [li(r'Multiplicera \(x+4y=9\) med 2 så att båda får \(2x\)', mt(r'2x+8y=18')),
           li(r'Subtrahera \(2x+3y=8\): \(2x-2x=0\)', al(r'5y=10', r'y=2')),
           li(r'Sätt in \(y=2\) i \(x+4y=9\)', mt(r'x+8=9\quad\Rightarrow\quad x=1'))],
          r'\(x=1,\ y=2\)', r'Gör \(x\)-termerna lika. Ska du då addera eller subtrahera ekvationerna?', v)
    par(q, v)

    K(M, 2, p(r'Bestäm talet \(a\) så att \(y\) försvinner när ekvationerna adderas.') + mt(sys2('2x+ay=5', '3x+4y=9')),
      [li(r'\(y\)-termerna ska bli motsatta tal: \(ay+4y=0\)', mt(r'a+4=0')),
       li(r'Lös ut \(a\)', mt(r'a=-4'))],
      r'\(a=-4\)', r'Vilken koefficient ska \(y\) ha i den första ekvationen för att ta ut \(4y\)?', -4, formaga=('begrepp',))

    v = los((1, 1, 40), (1, 2, 64), 16, 24)
    q = K(E, 2, p(r'Ett hotell har 40 rum. Varje rum är ett enkelrum med en säng eller ett dubbelrum med två sängar. '
                  r'Totalt finns det 64 sängar. Hur många enkelrum och hur många dubbelrum har hotellet?'),
          [li('Ställ upp ett ekvationssystem', p(r'Låt \(x\) vara antalet enkelrum och \(y\) antalet dubbelrum.') + mt(sys2('x+y=40', 'x+2y=64'))),
           li(r'Subtrahera den första ekvationen från den andra: \(x-x=0\)', mt(r'y=24')),
           li(r'Sätt in \(y=24\) i \(x+y=40\)', mt(r'x=40-24=16')),
           li('Kontroll', mt(r'16+2\cdot24=64'))],
          r'Hotellet har 16 enkelrum och 24 dubbelrum.', r'Skriv en ekvation för antalet rum och en för antalet sängar. Vilken term finns i båda?', v,
          formaga=('problemlösning',))
    par(q, v, ['enkelrum', 'dubbelrum'])

    v = los((3, -2, 1), (4, 2, 13), 2, Fr(5, 2))
    q = K(E, 2, p(r'Lös ekvationssystemet.') + mt(sys2('3x=2y+1', '4x+2y=13')),
          [li(r'Samla \(x\) och \(y\) i vänsterledet: \(3x-2y=1\)', mt(sys2('3x-2y=1', '4x+2y=13'))),
           li(r'Addera ekvationerna: \(-2y+2y=0\)', al(r'7x=14', r'x=2')),
           li(r'Sätt in \(x=2\) i \(4x+2y=13\)', al(r'8+2y=13', r'y=2{,}5'))],
          r'\(x=2,\ y=2{,}5\)', r'Skriv om den första ekvationen så att \(x\)- och \(y\)-termerna står på samma sida, som i den andra.', v)
    par(q, v)

    v = los((2, 1, 1), (1, -3, 11), 2, -3)
    Pl = Plot(-2.5, 5.5, -6.5, 5.5, W=360, H=330).axlar(xt=range(-2, 6), yt=range(-6, 6))
    Pl.kurva(lambda x: 1 - 2 * x, -2.25, 3.75, BLA, 2.5).kurva(lambda x: (x - 11) / 3, -2.5, 5.5, ORA, 2.5)
    Pl.text(3.5, -4.9, '2x + y = 1', BLA, 13, 'start').text(4.6, -1.6, 'x − 3y = 11', ORA, 13, 'middle')
    fig = Pl.svg('Två räta linjer i ett koordinatsystem som skär varandra')
    q = K(E, 2, p(r'Figuren visar linjerna \(2x+y=1\) och \(x-3y=11\). Bestäm skärningspunkten med additionsmetoden.') + fig,
          [li(r'Skärningspunkten uppfyller båda ekvationerna', mt(sys2('2x+y=1', 'x-3y=11'))),
           li(r'Multiplicera \(2x+y=1\) med 3 så att \(y\)-termerna blir \(3y\) och \(-3y\)', mt(r'6x+3y=3')),
           li(r'Addera till \(x-3y=11\)', al(r'7x=14', r'x=2')),
           li(r'Sätt in \(x=2\) i \(2x+y=1\)', mt(r'4+y=1\quad\Rightarrow\quad y=-3')),
           li('Jämför med figuren', p(r'Linjerna skär varandra i \((2,\,-3)\).'))],
          r'Skärningspunkten är \((2,\,-3)\).', r'Skärningspunkten ligger på båda linjerna. Vilken ekvation ska multipliceras så att \(y\) kan elimineras?', v)
    par(q, v)

    r = r'\(-8x+12y=-20\)'
    K(M, 2, p(r'Vilken ekvation får du om du multiplicerar båda leden i \(2x-3y=5\) med \(-4\)?'),
      [li(r'Varje term multipliceras med \(-4\)', al(r'{-4}\cdot2x=-8x', r'{-4}\cdot(-3y)=12y', r'{-4}\cdot5=-20')),
       li('Ny ekvation', mt(r'-8x+12y=-20'))],
      r, r'Alla tre termerna ska multipliceras, även högerledet. Vad blir minus gånger minus?', r, fmt='text', formaga=('procedur',),
      alt=[(r'\(-8x-12y=-20\)', r'\(-4\cdot(-3y)\) är positivt, eftersom minus gånger minus blir plus.'),
           (r, None),
           (r'\(-8x+12y=5\)', r'Högerledet ska också multipliceras med \(-4\). Annars gäller inte likheten längre.'),
           (r'\(-8x+12y=20\)', r'\(-4\cdot5=-20\). Högerledet byter tecken precis som \(2x\).')])

    # ================================================================== nivå 3
    v = los((3, 4, 10), (2, -3, -16), -2, 4)
    q = K(E, 3, p(r'Lös systemet med additionsmetoden.') + mt(sys2('3x+4y=10', '2x-3y=-16')),
          [li(r'Gör \(y\)-termerna till \(12y\) och \(-12y\): multiplicera med 3 och 4', al(r'9x+12y=30', r'8x-12y=-64')),
           li('Addera ekvationerna', al(r'17x=-34', r'x=-2')),
           li(r'Sätt in \(x=-2\) i \(3x+4y=10\)', al(r'{-6}+4y=10', r'4y=16', r'y=4')),
           li(r'Kontroll i \(2x-3y=-16\)', mt(r'-4-12=-16'))],
          r'\(x=-2,\ y=4\)', r'Ingen koefficient är en multipel av en annan. Vilken minsta gemensamma multipel har 4 och 3?', v)
    par(q, v)

    v = los((3, 2, 115), (2, 5, 150), 25, 20)
    q = K(E, 3, p(r'På ett kafé kostar 3 koppar kaffe och 2 kanelbullar 115 kr. 2 koppar kaffe och 5 kanelbullar kostar 150 kr. '
                  r'Vad kostar en kopp kaffe och vad kostar en kanelbulle?'),
          [li('Ställ upp ett ekvationssystem', p(r'Låt \(x\) kr vara priset för kaffet och \(y\) kr för bullen.') + mt(sys2('3x+2y=115', '2x+5y=150'))),
           li(r'Gör \(x\)-termerna lika: multiplicera med 2 och 3', al(r'6x+4y=230', r'6x+15y=450')),
           li(r'Subtrahera den övre från den nedre: \(6x-6x=0\)', al(r'11y=220', r'y=20')),
           li(r'Sätt in \(y=20\) i \(3x+2y=115\)', al(r'3x+40=115', r'x=25'))],
          r'En kopp kaffe kostar 25 kr och en kanelbulle 20 kr.', r'Kalla priserna \(x\) och \(y\). Vilken minsta gemensamma multipel har koefficienterna 3 och 2 framför \(x\)?', v,
          formaga=('problemlösning',))
    par(q, v, ['kaffet', 'kanelbullen'], 'kr')

    assert Fr(5, 4) != Fr(4, 2) and 2 * 2 == 4
    K(M, 3, p(r'För vilket värde på \(a\) saknar systemet lösning?') + mt(sys2('2x+3y=4', 'ax+6y=5')),
      [li(r'Multiplicera \(2x+3y=4\) med 2 så att \(y\)-termerna blir lika', mt(r'4x+6y=8')),
       li(r'Subtrahera \(ax+6y=5\): \(6y-6y=0\)', mt(r'(4-a)x=3')),
       li(r'Om \(a=4\) blir det \(0=3\)', p(r'Det är falskt för alla \(x\) och \(y\). Systemet saknar då lösning. För alla andra \(a\) går det att lösa ut \(x\).'))],
      r'\(a=4\)', r'Eliminera \(y\). När får du en ekvation där \(x\) försvinner men högerledet inte är noll?', 4,
      formaga=('resonemang', 'begrepp'))

    v = los((Fr(1, 2), Fr(1, 3), 5), (Fr(1, 4), Fr(-1, 3), 1), 8, 3)
    q = K(E, 3, p(r'Lös ekvationssystemet.') + mt(r'\begin{cases}\dfrac x2+\dfrac y3=5\\[6pt]\dfrac x4-\dfrac y3=1\end{cases}'),
          [li(r'Addera ekvationerna: \(\frac y3\) och \(-\frac y3\) tar ut varandra', al(r'\frac x2+\frac x4=6', r'\frac{3x}4=6', r'x=8')),
           li(r'Sätt in \(x=8\) i \(\frac x2+\frac y3=5\)', al(r'4+\frac y3=5', r'\frac y3=1', r'y=3'))],
          r'\(x=8,\ y=3\)', r'Titta på \(y\)-termerna innan du multiplicerar bort nämnarna. Har de redan motsatta tecken?', v)
    par(q, v)

    assert 3 * 4 + 5 == 17 and 3 * 4 - 5 == 7
    q = K(M, 3, p(r'Systemet nedan har lösningen \(x=3,\ y=1\). Bestäm konstanterna \(a\) och \(b\).') + mt(sys2('ax+by=17', 'ax-by=7')),
          [li(r'Sätt in \(x=3\) och \(y=1\)', mt(sys2('3a+b=17', '3a-b=7'))),
           li(r'Addera ekvationerna: \(b\) och \(-b\) tar ut varandra', al(r'6a=24', r'a=4')),
           li(r'Sätt in \(a=4\) i \(3a+b=17\)', mt(r'12+b=17\quad\Rightarrow\quad b=5'))],
          r'\(a=4,\ b=5\)', r'Sätt in lösningen i båda ekvationerna. Då får du ett nytt system där \(a\) och \(b\) är de obekanta.', [4, 5],
          formaga=('problemlösning',))
    par(q, [4, 5], ['a', 'b'])

    # ================================================================== nivå 4
    v = los((1, 1, 12), (Fr(1, 5), Fr(1, 2), Fr(18, 5)), 8, 4)
    q = K(E, 4, p(r'Vera ska blanda 12 liter saltlösning med halten 30 %. Hon har en lösning med halten 20 % och en med halten '
                  r'50 %. Hur många liter av varje lösning ska hon ta?'),
          [li('Ställ upp ett ekvationssystem', p(r'Låt \(x\) liter vara 20-procentig och \(y\) liter 50-procentig. Saltet i blandningen är \(0{,}30\cdot12=3{,}6\) liter.')
              + mt(sys2(r'x+y=12', r'0{,}2x+0{,}5y=3{,}6'))),
           li(r'Multiplicera \(x+y=12\) med \(0{,}2\) så att \(x\)-termerna blir lika', mt(r'0{,}2x+0{,}2y=2{,}4')),
           li(r'Subtrahera: \(0{,}5y-0{,}2y=0{,}3y\)', al(r'0{,}3y=1{,}2', r'y=4')),
           li(r'Sätt in \(y=4\) i \(x+y=12\)', mt(r'x=8')),
           li('Kontroll av saltet', mt(r'0{,}2\cdot8+0{,}5\cdot4=1{,}6+2=3{,}6'))],
          r'Hon ska ta 8 liter 20-procentig och 4 liter 50-procentig lösning.',
          r'Skriv en ekvation för mängden lösning och en för mängden salt. Hur mycket salt finns i 12 liter med halten 30 %?', v,
          formaga=('problemlösning', 'modellering'))
    par(q, v, ['20-procentig lösning', '50-procentig lösning'], 'liter')

    q = K(M, 4, p(r'Bestäm \(a\) och \(b\) så att systemet har oändligt många lösningar.') + mt(sys2('3x-2y=5', 'ax+4y=b')),
          [li(r'Oändligt många lösningar: den andra ekvationen är en multipel av den första', p(r'Båda ekvationerna beskriver då samma linje.')),
           li(r'\(-2y\) ska bli \(4y\): multiplicera med \(-2\)', mt(r'-6x+4y=-10')),
           li('Jämför med den andra ekvationen', mt(r'a=-6,\qquad b=-10')),
           li('Kontroll med additionsmetoden', p(r'Multiplicera den första ekvationen med 2 och addera:') + mt(r'(6x-4y)+(-6x+4y)=10+(-10)\quad\Rightarrow\quad0=0'))],
          r'\(a=-6,\ b=-10\)', r'Med vilket tal ska den första ekvationen multipliceras för att \(y\)-termen ska bli \(4y\)? Hela ekvationen ska då stämma med den andra.',
          [-6, -10], formaga=('resonemang', 'begrepp'))
    par(q, [-6, -10], ['a', 'b'])

    v = los((1, 1, 16), (1, -1, 12), 14, 2)
    q = K(E, 4, p(r'En båt kör 24 km medströms på 1,5 timmar. Samma sträcka motströms tar 2 timmar. Båtens fart i stilla vatten '
                  r'och strömmens fart är hela tiden desamma. Bestäm båtens fart i stilla vatten och strömmens fart.'),
          [li(r'Farten medströms och motströms: \(v=\frac st\)', al(r'\text{Medströms: }\frac{24}{1{,}5}=16\text{ km/h}', r'\text{Motströms: }\frac{24}{2}=12\text{ km/h}')),
           li('Ställ upp ett ekvationssystem', p(r'Låt \(x\) km/h vara båtens fart i stilla vatten och \(y\) km/h strömmens fart. Medströms hjälper strömmen till, motströms bromsar den.')
              + mt(sys2('x+y=16', 'x-y=12'))),
           li(r'Addera ekvationerna: \(y\) och \(-y\) tar ut varandra', al(r'2x=28', r'x=14')),
           li(r'Sätt in \(x=14\) i \(x+y=16\)', mt(r'y=2'))],
          r'Båtens fart i stilla vatten är 14 km/h och strömmens fart 2 km/h.',
          r'Beräkna först farten medströms och motströms. Hur hänger de ihop med båtens fart och strömmens fart?', v,
          formaga=('problemlösning', 'modellering'))
    par(q, v, ['båtens fart', 'strömmens fart'], 'km/h')

    # ================================================================== nivå 5
    for a in (2, -2):
        assert a * a - 4 == 0 and 6 - a != 0
    K(M, 5, p(r'Bestäm alla värden på \(a\) för vilka systemet saknar lösning.') + mt(sys2('ax+2y=3', '2x+ay=1')),
      [li(r'Eliminera \(x\): multiplicera med 2 och med \(a\)', al(r'2ax+4y=6', r'2ax+a^2y=a')),
       li(r'Subtrahera: \(2ax-2ax=0\)', mt(r'(4-a^2)\,y=6-a')),
       li(r'Om \(4-a^2\neq0\) går det att lösa ut \(y\)', p(r'Då finns exakt en lösning.')),
       li(r'\(4-a^2=0\) ger \(a=2\) eller \(a=-2\)', p(r'För \(a=2\) blir ekvationen \(0=4\) och för \(a=-2\) blir den \(0=8\). Båda är falska, så systemet saknar lösning.'))],
      r'\(a=2\) och \(a=-2\).', r'Eliminera en variabel. När blir koefficienten framför den andra variabeln noll, och vad händer då med högerledet?',
      [-2, 2], mangd='a', formaga=('resonemang', 'problemlösning'))

    assert 4 + 7 == 11 and 74 - 47 == 27
    K(E, 5, p(r'Ett tvåsiffrigt tal har siffersumman 11. Om siffrorna byter plats blir talet 27 större. Vilket är talet?'),
      [li(r'Ett tvåsiffrigt tal med tiotalssiffran \(a\) och entalssiffran \(b\) är \(10a+b\)', p(r'Med siffrorna i omvänd ordning blir talet \(10b+a\).')),
       li('Ställ upp ett ekvationssystem', al(r'a+b=11', r'(10b+a)-(10a+b)=27') + p(r'Den andra ekvationen förenklas till \(9b-9a=27\), det vill säga \(b-a=3\).')),
       li(r'Addera \(a+b=11\) och \(-a+b=3\): \(a\) och \(-a\) tar ut varandra', al(r'2b=14', r'b=7')),
       li(r'Sätt in \(b=7\) i \(a+b=11\)', mt(r'a=4')),
       li('Kontroll', mt(r'74-47=27'))],
      r'Talet är 47.', r'Skriv talet som \(10a+b\), där \(a\) är tiotalssiffran. Hur skrivs talet med siffrorna i omvänd ordning?', 47,
      formaga=('problemlösning', 'modellering'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
