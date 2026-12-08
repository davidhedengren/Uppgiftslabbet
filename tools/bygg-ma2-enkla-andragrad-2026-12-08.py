"""Påfyllnad Ma2 enkla_andragradsekvationer (8 december 2026), omgång 6 i den löpande Ma2-påfyllnaden.

Området hade 38 kort, och x² = 49 fanns i fyra nästan likadana versioner. Här läggs 32 handskrivna kort till (nivå 1:
12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): x² = a med olika tal, decimaltal, bråk och exakta rötter, ax² = b,
x² + c = d, (x + a)² = b, (x − a)² = 0, ekvation utan reell lösning (flerval), ett vanligt fel (flerval), grafisk
avläsning med y = x², kvadrat, cirkel, fall, värdeminskning, ram runt en tavla, Pythagoras, (x² − a)² = b,
(ax + b)² = (cx + d)², två kvadrater och parametrar. Ma2-undantaget i FACITMALL gäller: kvadratrotsmetoden används
utan grafisk huvudlösning. Alla svar räknas om här. Logg: agent/MA2_ENKLA_ANDRAGRAD_2026-12-08.md.

  python tools/bygg-ma2-enkla-andragrad-2026-12-08.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, svg, rekt, tt, linje, cirkel, ORA, ROD, GRA, INK, BLA  # noqa: E402

G = Omgang('enkla_andragradsekvationer', 2, K2ABC, 'ma2 enkla andragrad 2026-12-08')
K = G.K
FX, FA = 'Ekvationer av typen x² = a', 'Ekvationer av typen (x + a)² = b'
ROT = r'\(x^2=a\) med \(a\gt0\) har två lösningar: \(x=\pm\sqrt a\)'
ROTU = r'Om \(u^2=b\) är \(u=\sqrt b\) eller \(u=-\sqrt b\)'
R7, R2 = math.sqrt(7), math.sqrt(2)


def los(f, kand):
    """Kontroll: varje kandidat ska satisfiera ekvationen f(x) = 0."""
    for x in kand:
        assert abs(f(x)) < 1e-9, (x, f(x))
    return sorted(kand)


def bygg():
    # ================================================================== nivå 1
    K(FX, 1, p(r'Lös ekvationen \(x^2=64\).'),
      [li(ROT, mt(r'x=\pm\sqrt{64}=\pm8')),
       li('Kontroll', p(r'\(8^2=64\) och \((-8)^2=64\).'))],
      r'\(x=-8\) och \(x=8\).', r'Vilket tal gånger sig självt blir 64? Det finns ett negativt tal också.', los(lambda x: x * x - 64, [-8, 8]),
      mangd='x')

    K(FX, 1, p(r'Lös ekvationen \(x^2-25=0\).'),
      [li(r'Addera 25 till båda leden', mt(r'x^2=25')),
       li(ROT, mt(r'x=\pm5'))],
      r'\(x=-5\) och \(x=5\).', r'Flytta över 25 så att \(x^2\) står ensamt. Vilka tal har kvadraten 25?', los(lambda x: x * x - 25, [-5, 5]),
      mangd='x')

    K(FX, 1, p(r'Lös ekvationen \(3x^2=12\).'),
      [li('Dividera båda leden med 3', mt(r'x^2=4')),
       li(ROT, mt(r'x=\pm2'))],
      r'\(x=-2\) och \(x=2\).', r'Få \(x^2\) ensamt genom att dividera med talet framför. Glöm inte den negativa lösningen.',
      los(lambda x: 3 * x * x - 12, [-2, 2]), mangd='x')

    r = r'\(x^2=-9\)'
    K(FX, 1, p('Vilken av ekvationerna saknar reella lösningar?'),
      [li(r'En kvadrat \(x^2\) är aldrig negativ', p(r'Därför kan \(x^2\) aldrig bli \(-9\).')),
       li('De andra ekvationerna', p(r'\(x^2=9\) och \(x^2-9=0\) har lösningarna \(\pm3\), och \((x-9)^2=0\) har lösningen \(x=9\).'))],
      r, r'Kan ett tal i kvadrat bli negativt?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x^2=9\)', r'Den har två lösningar, \(x=3\) och \(x=-3\).'),
           (r'\(x^2-9=0\)', r'Den kan skrivas \(x^2=9\) och har lösningarna \(\pm3\).'),
           (r'\((x-9)^2=0\)', r'En kvadrat kan vara 0. Den här ekvationen har lösningen \(x=9\).'),
           (r, None)])

    K(FX, 1, p(r'Lös ekvationen \(x^2+7=43\).'),
      [li(r'Subtrahera 7 från båda leden', mt(r'x^2=36')),
       li(ROT, mt(r'x=\pm6'))],
      r'\(x=-6\) och \(x=6\).', r'Börja med att få \(x^2\) ensamt i vänsterledet.', los(lambda x: x * x + 7 - 43, [-6, 6]), mangd='x')

    Pl = Plot(-4.6, 4.6, -2, 14, W=380, H=290).axlar(xt=range(-4, 5), yt=range(0, 15, 2))
    Pl.streck(-4.6, 9, 4.6, 9, ROD, 1.8, '7 5')
    Pl.text(0.3, 9.7, 'y = 9', ROD, 14, 'start')
    Pl.kurva(lambda x: x * x)
    Pl.text(2.25, 3.6, 'y = x²', BLA, 14, 'start')
    K(FX, 1, p(r'Figuren visar grafen till \(y=x^2\) och linjen \(y=9\).')
      + Pl.svg('Grafen till y = x² och den streckade linjen y = 9, som skär parabeln där x = −3 och x = 3')
      + p(r'Lös ekvationen \(x^2=9\) med hjälp av figuren.'),
      [li(r'Lösningarna är \(x\)-värdena där parabeln och linjen \(y=9\) skär varandra', p(r'Skärningspunkterna är \((-3,\ 9)\) och \((3,\ 9)\).')),
       li(r'Kontroll: \(x=\pm\sqrt{9}=\pm3\)', p(r'\(3^2=(-3)^2=9\).'))],
      r'\(x=-3\) och \(x=3\).', r'Var skär den streckade linjen parabeln? Läs av \(x\)-koordinaterna.', los(lambda x: x * x - 9, [-3, 3]),
      mangd='x', formaga=('begrepp', 'procedur'))

    K(FA, 1, p(r'Lös ekvationen \((x-1)^2=36\).'),
      [li(ROTU, mt(r'x-1=6\quad\text{eller}\quad x-1=-6')),
       li('Lös båda ekvationerna', mt(r'x=7\quad\text{eller}\quad x=-5'))],
      r'\(x=-5\) och \(x=7\).', r'Vilka tal har kvadraten 36? Parentesen \(x-1\) kan vara vilket som helst av dem.',
      los(lambda x: (x - 1) ** 2 - 36, [-5, 7]), mangd='x')

    K(FA, 1, p(r'Lös ekvationen \((x+2)^2=1\).'),
      [li(ROTU, mt(r'x+2=1\quad\text{eller}\quad x+2=-1')),
       li('Lös båda ekvationerna', mt(r'x=-1\quad\text{eller}\quad x=-3'))],
      r'\(x=-3\) och \(x=-1\).', r'Parentesen \(x+2\) ska ha kvadraten 1. Vilka två värden kan den ha?',
      los(lambda x: (x + 2) ** 2 - 1, [-3, -1]), mangd='x')

    K(FA, 1, p(r'Lös ekvationen \((x-4)^2=0\).'),
      [li('Bara talet 0 har kvadraten 0', mt(r'x-4=0')),
       li(r'Lös ut \(x\)', mt(r'x=4')),
       li('En enda lösning', p('Ekvationen har en dubbelrot. Grafen till \\(y=(x-4)^2\\) nuddar \\(x\\)-axeln där \\(x=4\\).'))],
      r'\(x=4\)', r'Vilket tal har kvadraten 0? Då måste parentesen vara det talet.', 4, formaga=('procedur', 'begrepp'))

    def kvadrat(sida, area):
        b = rekt(140, 20, 120, 120, '#e8f1f8', INK, 2, 0) + tt(200, 87, area, 16)
        b += tt(200, 162, sida, 16, italic=sida == 'x') + tt(272, 85, sida, 16, 'start', italic=sida == 'x')
        return svg(400, 175, b, f'En kvadrat med sidan {sida} och arean {area}')
    K(FX, 1, p('En kvadrat har arean 49 cm². Hur lång är sidan?') + kvadrat('x', '49 cm²'),
      [li(r'Arean av en kvadrat: \(x\cdot x=x^2\)', mt(r'x^2=49')),
       li(ROT, mt(r'x=\pm7')),
       li('En sida kan inte vara negativ', p(r'Bara \(x=7\) är rimligt.'))],
      'Sidan är 7 cm.', r'Ställ upp en ekvation för arean. Vilken av lösningarna kan vara en längd?', 7, enhet='cm',
      formaga=('procedur', 'problemlösning'))

    K(FX, 1, p(r'Lös ekvationen \(x^2=0{,}25\).'),
      [li(ROT, mt(r'x=\pm\sqrt{0{,}25}')),
       li(r'\(0{,}5\cdot0{,}5=0{,}25\)', mt(r'x=\pm0{,}5'))],
      r'\(x=-0{,}5\) och \(x=0{,}5\).', r'Skriv 0,25 som ett bråk, \(\frac14\). Vilket tal i kvadrat blir \(\frac14\)?',
      los(lambda x: x * x - 0.25, [-0.5, 0.5]), mangd='x')

    r = r'Den negativa roten: \(x-3=-4\).'
    K(FA, 1, p(r'Kim löser ekvationen \((x-3)^2=16\) så här:') + mt(r'x-3=4,\qquad x=7')
      + p('Vad har Kim missat?'),
      [li(ROTU, p(r'Både \(4^2\) och \((-4)^2\) är 16, så \(x-3=4\) eller \(x-3=-4\).')),
       li('Den andra lösningen', mt(r'x-3=-4\quad\Rightarrow\quad x=-1')),
       li('Kontroll', p(r'\((-1-3)^2=(-4)^2=16\). Ekvationen har lösningarna \(x=-1\) och \(x=7\).'))],
      r, r'Vilka tal har kvadraten 16? Kim har bara använt ett av dem.', r, fmt='text', formaga=('resonemang', 'begrepp'),
      alt=[(r'Kim skulle ha subtraherat 3 i stället för att addera.', r'\(x-3=4\) ger \(x=7\) när man adderar 3. Det steget är rätt.'),
           (r, None),
           (r'Kim skulle ha dividerat 16 med 2.', r'Motsatsen till att kvadrera är att dra roten ur, inte att dividera med 2.'),
           (r'Ingenting, \(x=7\) är den enda lösningen.', r'\(x=-1\) ger också \((-4)^2=16\), så det finns en lösning till.')])

    # ================================================================== nivå 2
    K(FX, 2, p(r'Lös ekvationen \(2x^2-242=0\).'),
      [li(r'Flytta över och dividera med 2', al(r'2x^2=242', r'x^2=121')),
       li(ROT, mt(r'x=\pm11'))],
      r'\(x=-11\) och \(x=11\).', r'Få \(x^2\) ensamt i två steg: flytta konstanten och dividera med koefficienten.',
      los(lambda x: 2 * x * x - 242, [-11, 11]), mangd='x')

    K(FX, 2, p(r'Lös ekvationen \(\dfrac{x^2}{2}=50\).'),
      [li('Multiplicera båda leden med 2', mt(r'x^2=100')),
       li(ROT, mt(r'x=\pm10'))],
      r'\(x=-10\) och \(x=10\).', r'Multiplicera bort nämnaren först så att \(x^2\) står ensamt.', los(lambda x: x * x / 2 - 50, [-10, 10]),
      mangd='x')

    K(FX, 2, p(r'Lös ekvationen \(4x^2=9\).'),
      [li('Dividera båda leden med 4', mt(r'x^2=\frac94')),
       li(ROT, mt(r'x=\pm\sqrt{\frac94}=\pm\frac32=\pm1{,}5'))],
      r'\(x=-1{,}5\) och \(x=1{,}5\).', r'Dividera med 4. Dra sedan roten ur täljare och nämnare var för sig.',
      los(lambda x: 4 * x * x - 9, [-1.5, 1.5]), mangd='x')

    K(FX, 2, p(r'Lös ekvationen \(x^2=7\).'),
      [li(ROT, mt(r'x=\pm\sqrt7')),
       li('Närmevärde', p(r'\(\sqrt7\approx2{,}65\), eftersom \(2{,}65^2\approx7{,}02\).'))],
      r'\(x=-\sqrt7\) och \(x=\sqrt7\).', r'7 är inte en jämn kvadrat. Skriv lösningarna med rottecken.', los(lambda x: x * x - 7, [-R7, R7]),
      mangd='x', tol=1e-9, kg=r'Du kan svara exakt, till exempel sqrt(7), eller med ett närmevärde.')

    K(FA, 2, p(r'Lös ekvationen \((x+3)^2=25\).'),
      [li(ROTU, mt(r'x+3=5\quad\text{eller}\quad x+3=-5')),
       li('Subtrahera 3', mt(r'x=2\quad\text{eller}\quad x=-8'))],
      r'\(x=-8\) och \(x=2\).', r'Parentesen \(x+3\) kan vara 5 eller \(-5\). Lös de två förstagradsekvationerna.',
      los(lambda x: (x + 3) ** 2 - 25, [-8, 2]), mangd='x')

    K(FA, 2, p(r'Lös ekvationen \(2(x-1)^2=18\).'),
      [li('Dividera båda leden med 2', mt(r'(x-1)^2=9')),
       li(ROTU, mt(r'x-1=3\quad\text{eller}\quad x-1=-3')),
       li('Addera 1', mt(r'x=4\quad\text{eller}\quad x=-2'))],
      r'\(x=-2\) och \(x=4\).', r'Få kvadraten ensam genom att dividera med 2. Dra sedan roten ur.', los(lambda x: 2 * (x - 1) ** 2 - 18, [-2, 4]),
      mangd='x')

    K(FA, 2, p(r'Lös ekvationen \((2x-1)^2=9\).'),
      [li(ROTU, mt(r'2x-1=3\quad\text{eller}\quad 2x-1=-3')),
       li('Lös båda', al(r'2x=4\quad\Rightarrow\quad x=2', r'2x=-2\quad\Rightarrow\quad x=-1'))],
      r'\(x=-1\) och \(x=2\).', r'Parentesen \(2x-1\) ska vara 3 eller \(-3\). Lös två förstagradsekvationer.',
      los(lambda x: (2 * x - 1) ** 2 - 9, [-1, 2]), mangd='x')

    def cirkelfig():
        b = cirkel(200, 90, 70, '#e8f1f8', INK, 2) + linje(200, 90, 270, 90, ROD, 2.2) + cirkel(200, 90, 3.5, INK, INK, 1)
        b += tt(235, 82, 'r', 16, italic=True)
        return svg(400, 185, b, 'En cirkel med radien r')
    K(FX, 2, p(r'En cirkel har arean \(144\pi\) cm². Hur stor är radien?') + cirkelfig(),
      [li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'\pi r^2=144\pi')),
       li(r'Dividera med \(\pi\)', mt(r'r^2=144')),
       li('Radien är positiv', mt(r'r=\sqrt{144}=12'))],
      'Radien är 12 cm.', r'Ställ upp \(\pi r^2=144\pi\). Vad händer om du dividerar båda leden med \(\pi\)?', 12, enhet='cm',
      formaga=('procedur', 'problemlösning'))

    K(FX, 2, p(r'En sten släpps från en bro. Efter \(t\) sekunder har den fallit \(s=5t^2\) meter. '
               'Hur lång tid tar det för stenen att falla 20 m?'),
      [li(r'Sätt \(s=20\)', al(r'5t^2=20', r't^2=4')),
       li('Tiden är positiv', mt(r't=\sqrt4=2'))],
      'Det tar 2 s.', r'Sätt in \(s=20\) och lös ut \(t^2\). Vilken av rötterna är en rimlig tid?', 2, enhet='s',
      formaga=('procedur', 'problemlösning'))

    K(FA, 2, p(r'Lös ekvationen \((x-5)^2=2\).'),
      [li(ROTU, mt(r'x-5=\sqrt2\quad\text{eller}\quad x-5=-\sqrt2')),
       li('Addera 5', mt(r'x=5+\sqrt2\quad\text{eller}\quad x=5-\sqrt2')),
       li('Närmevärden', p(r'\(x\approx6{,}41\) och \(x\approx3{,}59\).'))],
      r'\(x=5-\sqrt2\) och \(x=5+\sqrt2\).', r'2 är inte en jämn kvadrat. Låt \(\sqrt2\) stå kvar och addera 5 till båda rötterna.',
      los(lambda x: (x - 5) ** 2 - 2, [5 - R2, 5 + R2]), mangd='x', tol=1e-9,
      kg=r'Du kan svara exakt, till exempel 5+sqrt(2), eller med närmevärden.')

    # ================================================================== nivå 3
    K(FA, 3, p(r'Lös ekvationen \(4(x+5)^2-1=99\).'),
      [li('Få kvadraten ensam', al(r'4(x+5)^2=100', r'(x+5)^2=25')),
       li(ROTU, mt(r'x+5=5\quad\text{eller}\quad x+5=-5')),
       li('Lös båda', mt(r'x=0\quad\text{eller}\quad x=-10'))],
      r'\(x=-10\) och \(x=0\).', r'Räkna baklänges: addera 1 och dividera med 4 innan du drar roten ur.',
      los(lambda x: 4 * (x + 5) ** 2 - 1 - 99, [-10, 0]), mangd='x')

    def tavla():
        b = rekt(130, 15, 140, 140, '#c9a46a', INK, 2, 0) + rekt(150, 35, 100, 100, '#e8f1f8', INK, 1.6, 0)
        b += tt(200, 90, 'x', 16, italic=True) + tt(200, 178, '1 dm ram runt om', 14)
        b += linje(150, 125, 130, 125, ROD, 2) + tt(126, 129, '1', 14, 'end', ROD)
        return svg(400, 190, b, 'En kvadratisk tavla med sidan x dm och en ram som är 1 dm bred runt om')
    K(FA, 3, p('En kvadratisk tavla med sidan \\(x\\) dm har en ram som är 1 dm bred runt om. Tavlan med ram har arean 121 dm².')
      + tavla() + p('Hur lång är tavlans sida utan ram?'),
      [li(r'Med ram blir sidan \(x+2\) dm', p('Ramen lägger till 1 dm på varje sida.')),
       li(r'Arean med ram: \((x+2)^2=121\)', mt(r'x+2=\pm11')),
       li('Sidan är positiv', mt(r'x+2=11\quad\Rightarrow\quad x=9'))],
      'Tavlans sida är 9 dm.', r'Hur lång blir sidan med ram när ramen sitter på båda sidor? Ställ upp en ekvation för arean.', 9, enhet='dm',
      formaga=('problemlösning', 'procedur'))

    x = math.sqrt(20)

    def triangel():
        b = f'<polygon points="80,150 320,150 80,30" fill="#e8f1f8" stroke="{INK}" stroke-width="2"/>'
        b += rekt(80, 136, 14, 14, 'none', INK, 1.4, 0)
        b += tt(200, 172, '2x', 16) + tt(70, 95, 'x', 16, 'end', italic=True) + tt(212, 82, '10', 16, 'start')
        return svg(400, 185, b, 'En rätvinklig triangel med kateterna x och 2x och hypotenusan 10')
    K(FX, 3, p('En rätvinklig triangel har kateterna \\(x\\) cm och \\(2x\\) cm. Hypotenusan är 10 cm.') + triangel()
      + p(r'Bestäm \(x\).'),
      [li(r'Pythagoras sats: \(a^2+b^2=c^2\)', al(r'x^2+(2x)^2=10^2', r'x^2+4x^2=100', r'5x^2=100', r'x^2=20')),
       li('Sidan är positiv', mt(r'x=\sqrt{20}=2\sqrt5\approx4{,}47'))],
      r'\(x=\sqrt{20}=2\sqrt5\approx4{,}47\)', r'Använd Pythagoras sats. Tänk på att \((2x)^2=4x^2\).', x,
      tol=1e-9, kg='Du kan svara exakt, till exempel sqrt(20), eller med ett närmevärde.', formaga=('problemlösning', 'procedur'))

    for a in (-1, 5):
        assert 2 in (a + 3, a - 3)
    K(FA, 3, p(r'Ekvationen \((x-a)^2=9\) har lösningen \(x=2\). Den andra lösningen är negativ. Bestäm \(a\).'),
      [li(ROTU, p(r'\(x-a=\pm3\), så lösningarna är \(x=a+3\) och \(x=a-3\).')),
       li(r'Pröva båda fallen med \(x=2\)', p(r'\(a+3=2\) ger \(a=-1\) och den andra lösningen \(-4\). \(a-3=2\) ger \(a=5\) och den andra lösningen 8.')),
       li('Den andra lösningen ska vara negativ', p(r'Det gäller bara när \(a=-1\).'))],
      r'\(a=-1\)', r'Lösningarna är \(a+3\) och \(a-3\). Vilken av dem kan vara 2 om den andra ska vara negativ?', -1,
      formaga=('problemlösning', 'resonemang'))

    assert abs(200000 * 0.8 ** 2 - 128000) < 1e-6
    K(FX, 3, p(r'En bil är värd 200 000 kr. Värdet minskar med lika många procent varje år, och efter två år är bilen värd 128 000 kr.')
      + p('Med hur många procent minskar värdet varje år?'),
      [li(r'Förändringsfaktorn \(k\) per år', al(r'200\,000\cdot k^2=128\,000', r'k^2=0{,}64')),
       li('Faktorn är positiv', mt(r'k=\sqrt{0{,}64}=0{,}8')),
       li('Tolka faktorn', p(r'\(0{,}8=1-0{,}2\), så värdet minskar med 20 % per år.'))],
      'Värdet minskar med 20 % per år.', r'Kalla förändringsfaktorn för \(k\). Efter två år har värdet multiplicerats med \(k^2\).', 20,
      enhet='%', formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    K(FA, 4, p(r'Lös ekvationen \((x^2-10)^2=36\).'),
      [li(ROTU, mt(r'x^2-10=6\quad\text{eller}\quad x^2-10=-6')),
       li('Två nya ekvationer', al(r'x^2=16\quad\Rightarrow\quad x=\pm4', r'x^2=4\quad\Rightarrow\quad x=\pm2')),
       li('Alla lösningar', p(r'\(x=-4,\ -2,\ 2\) och \(4\).'))],
      r'\(x=-4\), \(x=-2\), \(x=2\) och \(x=4\).', r'Börja med att lösa ut \(x^2-10\). Varje fall ger en ny ekvation av typen \(x^2=a\).',
      los(lambda x: (x * x - 10) ** 2 - 36, [-4, -2, 2, 4]), mangd='x', formaga=('procedur', 'problemlösning'))

    K(FA, 4, p(r'Lös ekvationen \((3x-1)^2=(x+5)^2\).'),
      [li(r'Om \(A^2=B^2\) är \(A=B\) eller \(A=-B\)', mt(r'3x-1=x+5\quad\text{eller}\quad 3x-1=-(x+5)')),
       li('Första fallet', al(r'2x=6', r'x=3')),
       li('Andra fallet', al(r'3x-1=-x-5', r'4x=-4', r'x=-1')),
       li('Kontroll', p(r'\(x=3\): \(8^2=8^2\). \(x=-1\): \((-4)^2=4^2\).'))],
      r'\(x=-1\) och \(x=3\).', r'Två tal har samma kvadrat om de är lika eller motsatta. Skriv upp båda fallen.',
      los(lambda x: (3 * x - 1) ** 2 - (x + 5) ** 2, [-1, 3]), mangd='x', formaga=('procedur', 'resonemang'))

    def kvadrater():
        b = rekt(60, 70, 80, 80, '#e8f1f8', INK, 2, 0) + rekt(190, 30, 120, 120, '#fde9d9', INK, 2, 0)
        b += tt(100, 172, 'x', 16, italic=True) + tt(250, 172, 'x + 3', 16)
        return svg(400, 185, b, 'En liten kvadrat med sidan x och en större kvadrat med sidan x + 3')
    K(FA, 4, p('Två kvadrater har sidorna \\(x\\) cm och \\((x+3)\\) cm. Den stora kvadratens area är 4 gånger så stor som den lilla '
               'kvadratens area.') + kvadrater() + p(r'Bestäm \(x\).'),
      [li('Ställ upp en ekvation för areorna', mt(r'(x+3)^2=4x^2')),
       li(r'Båda sidorna är positiva, så dra roten ur båda leden', mt(r'x+3=2x')),
       li(r'Lös ut \(x\)', mt(r'x=3')),
       li('Kontroll', p(r'Den lilla kvadraten har arean 9 cm² och den stora \(6^2=36\) cm², fyra gånger så stor.'))],
      r'\(x=3\)', r'Skriv areorna som \(x^2\) och \((x+3)^2\). Vad blir \(\sqrt{4x^2}\) när \(x\) är positivt?', 3, enhet='cm',
      formaga=('problemlösning', 'resonemang'))

    # ================================================================== nivå 5
    for k in (-2, 3):
        assert (0 - k) ** 2 == k + 6 and k + 6 >= 0
    K(FA, 5, p(r'Ekvationen \((x-k)^2=k+6\), där \(k\) är en konstant, har lösningen \(x=0\).')
      + p(r'Bestäm alla möjliga värden på \(k\).'),
      [li(r'Sätt in \(x=0\)', al(r'(0-k)^2=k+6', r'k^2-k-6=0')),
       li('pq-formeln', mt(r'k=\frac12\pm\sqrt{\frac14+6}=\frac12\pm\frac52')),
       li('Två värden', p(r'\(k=3\) eller \(k=-2\).')),
       li('Kontroll', p(r'\(k=3\): \((x-3)^2=9\) har lösningarna 0 och 6. \(k=-2\): \((x+2)^2=4\) har lösningarna 0 och \(-4\).'))],
      r'\(k=-2\) eller \(k=3\).', r'Sätt in \(x=0\) i ekvationen. Då får du en andragradsekvation där \(k\) är den obekanta.',
      [-2, 3], mangd='k', formaga=('problemlösning', 'procedur'))

    K(FA, 5, p(r'Ekvationen \(x^2=c\) har två lösningar som ligger 10 enheter från varandra på tallinjen.')
      + p(r'Lös ekvationen \((x-3)^2=c\).'),
      [li(r'Lösningarna till \(x^2=c\) är \(\sqrt c\) och \(-\sqrt c\)', p(r'Avståndet mellan dem är \(2\sqrt c=10\), så \(\sqrt c=5\) och \(c=25\).')),
       li(ROTU, mt(r'(x-3)^2=25\quad\Rightarrow\quad x-3=\pm5')),
       li('Lösningarna', mt(r'x=8\quad\text{eller}\quad x=-2')),
       li('Kontroll', p(r'8 och \(-2\) ligger också 10 från varandra, med mittpunkten 3.'))],
      r'\(x=-2\) och \(x=8\).', r'Lösningarna till \(x^2=c\) ligger symmetriskt kring 0. Hur långt från 0 ligger var och en?',
      los(lambda x: (x - 3) ** 2 - 25, [-2, 8]), mangd='x', formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
