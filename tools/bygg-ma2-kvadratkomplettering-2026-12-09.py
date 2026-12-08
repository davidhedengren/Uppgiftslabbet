"""Påfyllnad Ma2 kvadratkomplettering (9 december 2026), omgång 9 i den löpande Ma2-påfyllnaden.

Området hade 40 kort (bara Ma2c), och flera var nästan likadana (x² − 6x + 13 och x² + 4x + 1 fanns två gånger var).
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): tal som saknas för en jämn
kvadrat, areafigur, kvadratkompletterad form med heltal, stora tal och decimaler, baklänges (utveckla), minimipunkt,
största värde, ekvationer via kvadratkomplettering (även exakta rötter), b för en jämn kvadrat, ekvation utan lösning,
koefficient framför x², kastbana, hage mot en vägg, villkor på k, summan av två kvadrater, fjärdegradsuttryck och minsta
avståndet mellan en parabel och en linje. Alla svar räknas om här. Logg: agent/MA2_KVADRATKOMPLETTERING_2026-12-09.md.

  python tools/bygg-ma2-kvadratkomplettering-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2C, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, rekt, tt, linje, INK, ROD  # noqa: E402

G = Omgang('kvadratkomplettering', 2, K2C, 'ma2 kvadratkomplettering 2026-12-09')
K = G.K
Q, E = 'Skriva på kvadratkompletterad form', 'Extrempunkt och ekvationer via kvadratkomplettering'
KV = r'Kvadratkomplettering: \(x^2+bx=\left(x+\frac b2\right)^2-\left(\frac b2\right)^2\)'
MIN = r'En kvadrat är alltid \(\ge0\)'


def kk(q, svar, fmt='kvadratkompletterat'):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat=fmt)
    return q


def lika_uttryck(f, g):
    for x in (-3.7, -1, 0, 0.5, 2, 6.1):
        assert abs(f(x) - g(x)) < 1e-9, (x, f(x), g(x))


def los(f, kand):
    for x in kand:
        assert abs(f(x)) < 1e-9, (x, f(x))
    return sorted(kand)


def bygg():
    # ================================================================== nivå 1
    lika_uttryck(lambda x: x * x - 14 * x + 49, lambda x: (x - 7) ** 2)
    K(Q, 1, p(r'Vilket tal ska stå i rutan för att likheten ska gälla?') + mt(r'x^2-14x+\square=(x-7)^2'),
      [li(r'Kvadreringsregeln: \((x-7)^2=x^2-2\cdot7x+7^2\)', mt(r'(x-7)^2=x^2-14x+49')),
       li('Jämför', p('Talet i rutan är \\(7^2=49\\).'))],
      'Talet i rutan är 49.', r'Utveckla \((x-7)^2\) med kvadreringsregeln. Vilken konstantterm får du?', 49)

    lika_uttryck(lambda x: x * x + 8 * x + 20, lambda x: (x + 4) ** 2 + 4)
    q = K(Q, 1, p(r'Skriv \(x^2+8x+20\) på formen \((x+a)^2+b\).'),
          [li(KV, mt(r'x^2+8x=(x+4)^2-16')),
           li('Lägg till konstanttermen', mt(r'x^2+8x+20=(x+4)^2-16+20=(x+4)^2+4'))],
          r'\(x^2+8x+20=(x+4)^2+4\)', r'Halva koefficienten framför \(x\) är 4. Vad blir \((x+4)^2\) när du utvecklar?', '(x+4)^2+4',
          fmt='text')
    kk(q, '(x+4)^2+4')

    lika_uttryck(lambda x: x * x - 2 * x + 6, lambda x: (x - 1) ** 2 + 5)
    q = K(Q, 1, p(r'Kvadratkomplettera \(x^2-2x+6\).'),
          [li(KV, mt(r'x^2-2x=(x-1)^2-1')),
           li('Lägg till konstanttermen', mt(r'x^2-2x+6=(x-1)^2-1+6=(x-1)^2+5')),
           li(r'Kontroll: utveckla \((x-1)^2+5\)', mt(r'x^2-2x+1+5=x^2-2x+6'))],
          r'\(x^2-2x+6=(x-1)^2+5\)', r'Halva koefficienten framför \(x\) är \(-1\). Hur mycket ger \((x-1)^2\) i konstantterm?', '(x-1)^2+5',
          fmt='text')
    kk(q, '(x-1)^2+5')

    def areafig():
        b = rekt(80, 40, 150, 150, '#d9ecf2', INK, 1.6, 0) + tt(155, 122, 'x²', 17)
        b += rekt(230, 40, 50, 150, '#fbe3d6', INK, 1.6, 0) + tt(255, 122, '2x', 15)
        b += rekt(80, 190, 150, 50, '#fbe3d6', INK, 1.6, 0) + tt(155, 222, '2x', 15)
        b += f'<rect x="230" y="190" width="50" height="50" fill="none" stroke="{ROD}" stroke-width="1.8" stroke-dasharray="6 4"/>'
        b += tt(255, 222, '?', 17, fill=ROD, bold=True)
        b += tt(155, 30, 'x', 16, italic=True) + tt(255, 30, '2', 16) + tt(68, 120, 'x', 16, 'end', italic=True) + tt(68, 220, '2', 16, 'end')
        return svg(340, 260, b, 'En kvadrat x² och två rektanglar 2x. Hörnet nere till höger, 2 gånger 2, saknas och är streckat.')
    K(Q, 1, p(r'Figuren visar \(x^2+4x\) som en kvadrat och två rektanglar. Med hörnet nere till höger blir det en hel kvadrat med sidan \(x+2\).')
      + areafig() + p('Hur stor area har hörnet som saknas?'),
      [li('Hörnets sidor är 2 och 2', p('Det sitter där de två rektanglarnas korta sidor möts.')),
       li(r'Arean: \(2\cdot2=4\)', mt(r'x^2+4x+4=(x+2)^2'))],
      'Hörnet har arean 4.', r'Vilka mått har hörnet? Titta på de korta sidorna hos rektanglarna.', 4, formaga=('begrepp',))

    r = r'\((x-4)^2-6\)'
    lika_uttryck(lambda x: x * x - 8 * x + 10, lambda x: (x - 4) ** 2 - 6)
    K(Q, 1, p(r'Vilket uttryck är lika med \(x^2-8x+10\)?'),
      [li(KV, mt(r'x^2-8x=(x-4)^2-16')),
       li('Lägg till 10', mt(r'x^2-8x+10=(x-4)^2-16+10=(x-4)^2-6'))],
      r, r'Utveckla \((x-4)^2\). Hur mycket skiljer konstanttermen från 10?', r, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[(r'\((x-4)^2+10\)', r'\((x-4)^2\) innehåller redan 16, så konstanten måste justeras.'),
           (r'\((x+4)^2-6\)', r'\((x+4)^2\) ger \(+8x\), men uttrycket har \(-8x\).'),
           (r, None),
           (r'\((x-8)^2-54\)', r'Talet i parentesen ska vara halva koefficienten framför \(x\), det vill säga 4 och inte 8.')])

    q = K(E, 1, p(r'Funktionen är \(f(x)=(x+5)^2-3\). Bestäm koordinaterna för funktionens minimipunkt.'),
          [li(MIN, p(r'\((x+5)^2\) är minst 0, och det blir 0 när \(x=-5\).')),
           li('Minsta värdet', mt(r'f(-5)=0-3=-3')),
           li('Minimipunkten', p(r'\((-5,\ -3)\)'))],
          r'Minimipunkten är \((-5,\ -3)\).', r'För vilket \(x\) blir parentesen 0? Vad är \(f(x)\) då?', [-5, -3])
    ordnad(q, [-5, -3], [r'\(x\)', r'\(y\)'])

    K(E, 1, p(r'Vilket är det minsta värdet av \(f(x)=(x-1)^2+12\)?'),
      [li(MIN, p(r'\((x-1)^2\) kan bli 0 men aldrig negativt.')),
       li(r'Minsta värdet antas när \(x=1\)', mt(r'f(1)=0+12=12'))],
      'Det minsta värdet är 12.', r'Hur litet kan \((x-1)^2\) bli?', 12)

    K(E, 1, p(r'Ekvationen \(x^2-2x-24=0\) kan skrivas \((x-1)^2=25\). Lös ekvationen.'),
      [li(r'Om \(u^2=25\) är \(u=5\) eller \(u=-5\)', mt(r'x-1=5\quad\text{eller}\quad x-1=-5')),
       li('Lös båda', mt(r'x=6\quad\text{eller}\quad x=-4'))],
      r'\(x=-4\) och \(x=6\).', r'Vilka tal har kvadraten 25? Parentesen \(x-1\) kan vara vilket som helst av dem.',
      los(lambda x: x * x - 2 * x - 24, [-4, 6]), mangd='x')

    K(E, 1, p(r'För vilket \(x\) antar \(f(x)=(x-3)^2+1\) sitt minsta värde?'),
      [li(MIN, p(r'Funktionen är minst när \((x-3)^2=0\).')),
       li(r'Lös \(x-3=0\)', mt(r'x=3'))],
      r'Det minsta värdet antas när \(x=3\).', r'För vilket \(x\) blir parentesen 0?', 3)

    K(E, 1, p(r'Funktionen är \(g(x)=10-(x+2)^2\). Vilket är funktionens största värde?'),
      [li(r'\((x+2)^2\ge0\), så \(-(x+2)^2\le0\)', p('Det som dras bort från 10 är aldrig negativt.')),
       li(r'Största värdet när \(x=-2\)', mt(r'g(-2)=10-0=10'))],
      'Det största värdet är 10.', r'Från 10 dras en kvadrat bort. När dras det minsta möjliga bort?', 10, formaga=('begrepp',))

    K(Q, 1, p(r'Vilket tal måste du lägga till \(x^2+16x\) för att få en jämn kvadrat?'),
      [li(r'Halva koefficienten i kvadrat: \(\left(\frac{16}2\right)^2\)', mt(r'8^2=64')),
       li('Kontroll', mt(r'x^2+16x+64=(x+8)^2'))],
      'Man ska lägga till 64.', r'Ta halva koefficienten framför \(x\) och kvadrera den.', 64)

    lika_uttryck(lambda x: (x - 6) ** 2 + 2, lambda x: x * x - 12 * x + 38)
    q = K(Q, 1, p(r'Utveckla \((x-6)^2+2\) och förenkla.'),
          [li(r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'(x-6)^2=x^2-12x+36')),
           li('Lägg till 2', mt(r'x^2-12x+36+2=x^2-12x+38'))],
          r'\(x^2-12x+38\)', r'Använd kvadreringsregeln på parentesen och lägg sedan till 2.', 'x^2-12x+38', fmt='text')
    kk(q, 'x^2-12x+38', 'förenklat_polynom')

    # ================================================================== nivå 2
    lika_uttryck(lambda x: x * x + 5 * x + 4, lambda x: (x + 2.5) ** 2 - 2.25)
    q = K(Q, 2, p(r'Skriv \(x^2+5x+4\) på formen \((x+a)^2+b\).'),
          [li(KV, mt(r'x^2+5x=(x+2{,}5)^2-6{,}25')),
           li('Lägg till 4', mt(r'x^2+5x+4=(x+2{,}5)^2-6{,}25+4=(x+2{,}5)^2-2{,}25'))],
          r'\(x^2+5x+4=(x+2{,}5)^2-2{,}25\)', r'Halva koefficienten framför \(x\) är 2,5. Vad blir \(2{,}5^2\)?', '(x+2,5)^2-2,25', fmt='text',
          kg='Du kan skriva decimaltal eller bråk, till exempel 2,5 eller 5/2.')
    kk(q, '(x+2,5)^2-2,25')

    K(E, 2, p(r'Lös ekvationen \(x^2+2x-8=0\) med kvadratkomplettering.'),
      [li(KV, mt(r'x^2+2x=(x+1)^2-1')),
       li('Skriv om ekvationen', al(r'(x+1)^2-1-8=0', r'(x+1)^2=9')),
       li(r'\(x+1=3\) eller \(x+1=-3\)', mt(r'x=2\quad\text{eller}\quad x=-4'))],
      r'\(x=-4\) och \(x=2\).', r'Skriv \(x^2+2x\) som en kvadrat minus ett tal. Flytta sedan över konstanten.',
      los(lambda x: x * x + 2 * x - 8, [-4, 2]), mangd='x')

    q = K(E, 2, p(r'Bestäm minimipunkten till \(f(x)=x^2-10x+30\) med kvadratkomplettering.'),
          [li(KV, mt(r'x^2-10x+30=(x-5)^2-25+30=(x-5)^2+5')),
           li(MIN, p(r'Den är 0 när \(x=5\), och då är \(f(5)=5\).')),
           li('Minimipunkten', p(r'\((5,\ 5)\)'))],
          r'Minimipunkten är \((5,\ 5)\).', r'Skriv funktionen som \((x-a)^2+b\). Var blir kvadraten 0?', [5, 5])
    ordnad(q, [5, 5], [r'\(x\)', r'\(y\)'])

    K(E, 2, p(r'Bestäm det minsta värdet av \(f(x)=x^2+12x+50\).'),
      [li(KV, mt(r'x^2+12x+50=(x+6)^2-36+50=(x+6)^2+14')),
       li(MIN, p(r'Det minsta värdet antas när \(x=-6\) och är 14.'))],
      'Det minsta värdet är 14.', r'Kvadratkomplettera med halva koefficienten 6. Vilket tal blir kvar utanför kvadraten?', 14)

    r5 = math.sqrt(5)
    K(E, 2, p(r'Lös ekvationen \(x^2-6x+4=0\) med kvadratkomplettering.'),
      [li(KV, mt(r'x^2-6x=(x-3)^2-9')),
       li('Skriv om ekvationen', al(r'(x-3)^2-9+4=0', r'(x-3)^2=5')),
       li(r'\(x-3=\pm\sqrt5\)', mt(r'x=3+\sqrt5\approx5{,}24\quad\text{eller}\quad x=3-\sqrt5\approx0{,}76'))],
      r'\(x=3-\sqrt5\) och \(x=3+\sqrt5\).', r'Skriv vänsterledet som \((x-3)^2\) plus ett tal. Vilket tal har kvadraten 5?',
      los(lambda x: x * x - 6 * x + 4, [3 - r5, 3 + r5]), mangd='x', tol=1e-9,
      kg='Du kan svara exakt, till exempel 3+sqrt(5), eller med närmevärden.')

    lika_uttryck(lambda x: x * x - 14 * x + 48, lambda x: (x - 7) ** 2 - 1)
    q = K(Q, 2, p(r'Bestäm talen \(a\) och \(b\) så att \(x^2-14x+a=(x+b)^2-1\) för alla \(x\).'),
          [li(r'\(-14x\) ger \(b=-7\)', p(r'\((x-7)^2=x^2-14x+49\).')),
           li(r'Konstanttermen: \(49-1\)', mt(r'a=48')),
           li('Kontroll', mt(r'(x-7)^2-1=x^2-14x+48'))],
          r'\(a=48\) och \(b=-7\).', r'Vilket tal ska stå i parentesen för att du ska få \(-14x\)? Utveckla sedan högerledet.', [48, -7],
          formaga=('procedur', 'begrepp'))
    ordnad(q, [48, -7], [r'\(a\)', r'\(b\)'])

    K(E, 2, p(r'Funktionen \(f(x)=x^2+bx\) har sin minimipunkt där \(x=4\). Bestäm \(b\).'),
      [li(KV, mt(r'x^2+bx=\left(x+\frac b2\right)^2-\frac{b^2}4')),
       li(r'Minimum när \(x+\frac b2=0\)', p(r'Då är \(x=-\frac b2\), och det ska vara 4.')),
       li(r'Lös \(-\frac b2=4\)', mt(r'b=-8'))],
      r'\(b=-8\)', r'Var antas minimum när funktionen skrivs \(\left(x+\frac b2\right)^2\) minus ett tal?', -8, formaga=('begrepp', 'procedur'))

    K(Q, 2, p(r'För vilka värden på \(b\) är \(x^2+bx+9\) en jämn kvadrat, det vill säga kan skrivas som \((x+c)^2\)?'),
      [li(r'\((x+c)^2=x^2+2cx+c^2\)', p(r'Konstanttermen ger \(c^2=9\), så \(c=3\) eller \(c=-3\).')),
       li(r'\(b=2c\)', p(r'\(c=3\) ger \(b=6\), och \(c=-3\) ger \(b=-6\).'))],
      r'\(b=-6\) eller \(b=6\).', r'Utveckla \((x+c)^2\) och jämför konstanttermen med 9. Hur många \(c\) finns det?', [-6, 6], mangd='b',
      formaga=('begrepp', 'resonemang'))

    lika_uttryck(lambda x: x * x + 18 * x + 90, lambda x: (x + 9) ** 2 + 9)
    q = K(Q, 2, p(r'Skriv \(x^2+18x+90\) på formen \((x+a)^2+b\).'),
          [li(KV, mt(r'x^2+18x=(x+9)^2-81')),
           li('Lägg till 90', mt(r'x^2+18x+90=(x+9)^2-81+90=(x+9)^2+9'))],
          r'\(x^2+18x+90=(x+9)^2+9\)', r'Halva koefficienten framför \(x\) är 9. Vad är \(9^2\)?', '(x+9)^2+9', fmt='text')
    kk(q, '(x+9)^2+9')

    r = r'Nej, eftersom \((x+2)^2+3\) alltid är minst 3.'
    K(E, 2, p(r'Har ekvationen \(x^2+4x+7=0\) några reella lösningar?'),
      [li(KV, mt(r'x^2+4x+7=(x+2)^2-4+7=(x+2)^2+3')),
       li(MIN, p(r'Därför är \((x+2)^2+3\ge3\) för alla \(x\), och vänsterledet kan aldrig bli 0.'))],
      r, r'Kvadratkomplettera vänsterledet. Hur litet kan det bli?', r, fmt='text', formaga=('resonemang', 'begrepp'),
      alt=[(r'Ja, \(x=-2\).', r'\(x=-2\) ger \((-2)^2+4(-2)+7=3\), inte 0.'),
           (r'Ja, två lösningar eftersom alla koefficienter är positiva.', 'Tecknen på koefficienterna avgör inte antalet lösningar.'),
           (r, None),
           (r'Nej, eftersom konstanttermen 7 är positiv.', r'Konstanttermen avgör inte ensam. \(x^2+6x+7=0\) har också konstanten 7 men två lösningar.')])

    # ================================================================== nivå 3
    lika_uttryck(lambda x: 2 * x * x + 12 * x + 7, lambda x: 2 * (x + 3) ** 2 - 11)
    q = K(Q, 3, p(r'Skriv \(2x^2+12x+7\) på formen \(a(x+b)^2+c\).'),
          [li(r'Bryt ut 2 ur termerna med \(x\)', mt(r'2x^2+12x+7=2(x^2+6x)+7')),
           li(KV, mt(r'x^2+6x=(x+3)^2-9')),
           li('Multiplicera in 2', al(r'2\big((x+3)^2-9\big)+7', r'=2(x+3)^2-18+7=2(x+3)^2-11'))],
          r'\(2x^2+12x+7=2(x+3)^2-11\)', r'Bryt först ut 2 ur \(2x^2+12x\). Kvadratkomplettera sedan det som står i parentesen.',
          '2(x+3)^2-11', fmt='text', formaga=('procedur',))
    kk(q, '2(x+3)^2-11')

    h = lambda t: -5 * t * t + 20 * t + 1  # noqa: E731
    lika_uttryck(h, lambda t: -5 * (t - 2) ** 2 + 21)
    K(E, 3, p(r'En boll kastas uppåt. Höjden är \(h(t)=-5t^2+20t+1\) meter efter \(t\) sekunder. Bestäm bollens största höjd med kvadratkomplettering.'),
      [li(r'Bryt ut \(-5\) ur termerna med \(t\)', mt(r'h(t)=-5(t^2-4t)+1')),
       li(KV.replace('x', 't'), mt(r't^2-4t=(t-2)^2-4')),
       li(r'Multiplicera in \(-5\)', mt(r'h(t)=-5(t-2)^2+20+1=-5(t-2)^2+21')),
       li(r'\(-5(t-2)^2\le0\)', p(r'Höjden är störst när \(t=2\), och den är då 21 m.'))],
      'Bollens största höjd är 21 m.', r'Bryt ut \(-5\) först. Hur stort kan \(-5\) gånger en kvadrat bli?', 21, enhet='m',
      formaga=('procedur', 'problemlösning'))

    K(E, 3, p(r'Bestäm \(k\) så att minimipunkten till \(f(x)=x^2-10x+k\) ligger på linjen \(y=3\).'),
      [li(KV, mt(r'f(x)=(x-5)^2-25+k')),
       li(r'Minsta värdet är \(k-25\)', p(r'Det antas när \(x=5\).')),
       li(r'Minimipunkten ligger på \(y=3\)', mt(r'k-25=3\quad\Rightarrow\quad k=28'))],
      r'\(k=28\)', r'Kvadratkomplettera med \(k\) kvar. Vilket värde har funktionen i minimipunkten?', 28, formaga=('procedur', 'problemlösning'))

    def hage():
        b = linje(50, 34, 330, 34, INK, 5) + tt(190, 24, 'vägg', 14)
        b += f'<polyline points="110,34 110,140 270,140 270,34" fill="#eaf4e4" stroke="{INK}" stroke-width="2.4"/>'
        b += tt(100, 92, 'x', 16, 'end', italic=True) + tt(280, 92, 'x', 16, 'start', italic=True)
        return svg(380, 160, b, 'En rektangulär hage mot en vägg, med två sidor x')
    for x in (9, 10, 11):
        assert x * (40 - 2 * x) == -2 * (x - 10) ** 2 + 200
    K(E, 3, p('En hage mot en vägg byggs med 40 m stängsel. Väggen behöver inget stängsel.') + hage()
      + p(r'Arean är \(A(x)=x(40-2x)\) m². Bestäm den största möjliga arean med kvadratkomplettering.'),
      [li('Utveckla och bryt ut \\(-2\\)', al(r'A(x)=40x-2x^2', r'=-2(x^2-20x)')),
       li(KV, mt(r'x^2-20x=(x-10)^2-100')),
       li(r'Multiplicera in \(-2\)', mt(r'A(x)=-2(x-10)^2+200')),
       li('Största arean', p(r'När \(x=10\) blir kvadraten 0 och arean 200 m². Hagen är då 10 m gånger 20 m.'))],
      'Den största arean är 200 m².', r'Skriv arean som \(-2\) gånger en kvadrat plus ett tal. När blir kvadraten 0?', 200, enhet='m²',
      formaga=('problemlösning', 'procedur'))

    K(E, 3, p(r'Lös ekvationen \(2x^2-8x-10=0\) med kvadratkomplettering.'),
      [li('Dividera med 2', mt(r'x^2-4x-5=0')),
       li(KV, al(r'(x-2)^2-4-5=0', r'(x-2)^2=9')),
       li(r'\(x-2=\pm3\)', mt(r'x=5\quad\text{eller}\quad x=-1'))],
      r'\(x=-1\) och \(x=5\).', r'Gör koefficienten framför \(x^2\) till 1 först. Kvadratkomplettera sedan.',
      los(lambda x: 2 * x * x - 8 * x - 10, [-1, 5]), mangd='x', formaga=('procedur',))

    # ================================================================== nivå 4
    lika_uttryck(lambda x: -2 * x * x + 12 * x - 10, lambda x: -2 * (x - 3) ** 2 + 8)
    q = K(E, 4, p(r'Funktionen är \(f(x)=-2x^2+12x-10\). Bestäm funktionens största värde och för vilket \(x\) det antas.'),
          [li(r'Bryt ut \(-2\)', mt(r'f(x)=-2(x^2-6x)-10')),
           li(KV, mt(r'x^2-6x=(x-3)^2-9')),
           li(r'Multiplicera in \(-2\)', mt(r'f(x)=-2(x-3)^2+18-10=-2(x-3)^2+8')),
           li(r'\(-2(x-3)^2\le0\)', p(r'Största värdet är 8 och antas när \(x=3\).'))],
          r'Största värdet är 8, när \(x=3\).', r'Bryt ut \(-2\) och kvadratkomplettera. Hur stort kan \(-2\) gånger en kvadrat bli?', [3, 8],
          formaga=('procedur', 'begrepp'))
    ordnad(q, [3, 8], [r'\(x\)', 'största värdet'])

    q = K(E, 4, p(r'För vilka värden på \(k\) saknar ekvationen \(x^2+6x+k=0\) reella lösningar?'),
          [li(KV, mt(r'x^2+6x+k=(x+3)^2-9+k')),
           li(r'Ekvationen blir \((x+3)^2=9-k\)', p('En kvadrat kan inte vara negativ.')),
           li(r'Ingen lösning när \(9-k\lt0\)', mt(r'k\gt9')),
           li(r'Gränsfallet \(k=9\)', p(r'Då är \((x+3)^2=0\), som har lösningen \(x=-3\). Därför ingår inte 9.'))],
          r'\(k\gt9\)', r'Kvadratkomplettera och flytta över allt utom kvadraten. När kan en kvadrat inte vara lika med högerledet?', 'k>9',
          fmt='text', formaga=('resonemang', 'procedur'), kg='Skriv svaret som en olikhet, till exempel k<2.')
    q.update(svarstyp='uttryck', rättSvar='k>9', tolerans=0, svarFormat='intervall')

    for x in (6, 7, 8):
        assert x * x + (14 - x) ** 2 == 2 * (x - 7) ** 2 + 98
    K(E, 4, p('Två tal har summan 14. Vilket är det minsta värde som summan av talens kvadrater kan ha?'),
      [li(r'Kalla talen \(x\) och \(14-x\)', mt(r'S(x)=x^2+(14-x)^2=2x^2-28x+196')),
       li(r'Bryt ut 2 och kvadratkomplettera', al(r'S(x)=2(x^2-14x)+196', r'=2\big((x-7)^2-49\big)+196=2(x-7)^2+98')),
       li(MIN, p(r'Det minsta värdet är 98, när båda talen är 7.'))],
      'Det minsta värdet är 98.', r'Kalla det ena talet \(x\). Skriv summan av kvadraterna som en funktion av \(x\) och kvadratkomplettera.', 98,
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 5
    for x in (-2, 0, math.sqrt(2), 1.3):
        assert abs(x ** 4 - 4 * x * x + 10 - ((x * x - 2) ** 2 + 6)) < 1e-9
    K(E, 5, p(r'Bestäm det minsta värde som \(x^4-4x^2+10\) kan anta.'),
      [li(r'Se \(x^4\) som \((x^2)^2\)', mt(r'x^4-4x^2=(x^2)^2-4x^2')),
       li(r'Kvadratkomplettera i \(x^2\): \((x^2)^2-4x^2=(x^2-2)^2-4\)',
          mt(r'x^4-4x^2+10=(x^2-2)^2-4+10=(x^2-2)^2+6')),
       li(MIN, p(r'\((x^2-2)^2=0\) när \(x^2=2\), det vill säga \(x=\pm\sqrt2\). Då är värdet 6.'))],
      'Det minsta värdet är 6.', r'Kalla \(x^2\) för \(t\). Kvadratkomplettera \(t^2-4t+10\). Kan \(t\) anta det värde som behövs?', 6,
      formaga=('problemlösning', 'resonemang'))

    for x in (0, 3, 5):
        assert (x * x - 4 * x + 7) - (2 * x - 10) == (x - 3) ** 2 + 8
    K(E, 5, p(r'Parabeln \(y=x^2-4x+7\) ligger hela tiden ovanför linjen \(y=2x-10\). Bestäm det minsta avståndet i \(y\)-led mellan dem.'),
      [li(r'Avståndet i \(y\)-led för ett visst \(x\)', mt(r'd(x)=(x^2-4x+7)-(2x-10)=x^2-6x+17')),
       li(KV, mt(r'd(x)=(x-3)^2-9+17=(x-3)^2+8')),
       li(MIN, p(r'Avståndet är minst när \(x=3\) och är då 8. Eftersom \(d(x)\ge8\gt0\) ligger parabeln alltid ovanför linjen.'))],
      'Det minsta avståndet är 8.', r'Skriv avståndet i \(y\)-led som parabelns \(y\) minus linjens \(y\). Kvadratkomplettera.', 8,
      formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
