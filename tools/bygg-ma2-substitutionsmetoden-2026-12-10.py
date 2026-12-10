r"""Påfyllnad Ma2 substitutionsmetoden (10 december 2026), omgång 34 i den löpande Ma2-påfyllnaden.

Området hade 52 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
substitution med y = ..., x = ..., parenteser, bråk, decimaler och negativa lösningar, att lösa ut en variabel först, vilken
ekvation man får efter substitutionen, teckenfel, vad 0 = 0 betyder, parametrar ur en given lösning eller så att systemet
saknar lösning, sammanhang (frukt, rep, biljetter, rektangel, åldrar) och system med en andragradskurva (skärningspunkter,
tangerande linje, cirkel och exakt en lösning). Inga svar upprepar ett annat kort i området, även inte svar som är lagrade
som text. Logg: agent/MA2_SUBSTITUTIONSMETODEN_2026-12-10.md.

  python tools/bygg-ma2-substitutionsmetoden-2026-12-10.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, p, li  # noqa: E402

G = Omgang('substitutionsmetoden', 1, K2ABC, 'ma2 substitutionsmetoden 2026-12-10')
K = G.K
SU, SP = 'Lösa med substitutionsmetoden', 'Substitution med parametrar och resonemang'
KON = r'Kontroll: sätt in \(x\) och \(y\) i båda ekvationerna'
PQ = r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)'


def sy(a, b):
    return r'\begin{cases}' + a + r'\\' + b + r'\end{cases}'


def SY(a, b):
    return p(r'\[' + sy(a, b) + r'\]')


def ok(fs, x, y):
    for f in fs:
        assert abs(f(Fr(x), Fr(y))) < 1e-12, (x, y)


def par(q, svar, lab=('x', 'y')):
    ordnad(q, list(svar), list(lab))
    return q


def bygg():
    MS = 'Lös ekvationssystemet med substitutionsmetoden.'

    # ================================================================== nivå 1
    ok([lambda x, y: y - 4 * x, lambda x, y: x + y - 15], 3, 12)
    par(K(SU, 1, p(MS) + SY('y=4x', 'x+y=15'),
          [li(r'Ersätt \(y\) med \(4x\) i \(x+y=15\)', mt(r'x+4x=15\quad\Rightarrow\quad 5x=15\quad\Rightarrow\quad x=3')),
           li(r'Sätt in \(x=3\) i \(y=4x\)', mt(r'y=12'))],
          r'\(x=3\) och \(y=12\)', 'Den första ekvationen säger att y är 4x. Skriv 4x i stället för y.', [3, 12]), [3, 12])

    ok([lambda x, y: x - 3 * y, lambda x, y: 2 * x + y - 21], 9, 3)
    par(K(SU, 1, p(MS) + SY('x=3y', '2x+y=21'),
          [li(r'Ersätt \(x\) med \(3y\) i \(2x+y=21\)', mt(r'2\cdot3y+y=21\quad\Rightarrow\quad 7y=21\quad\Rightarrow\quad y=3')),
           li(r'Sätt in \(y=3\) i \(x=3y\)', mt(r'x=9'))],
          r'\(x=9\) och \(y=3\)', 'Här är det x som är utlöst. Sätt in 3y där det står x.', [9, 3]), [9, 3])

    ok([lambda x, y: y - x + 2, lambda x, y: 2 * x + y - 13], 5, 3)
    par(K(SU, 1, p('Lös ekvationssystemet.') + SY('y=x-2', '2x+y=13'),
          [li(r'Ersätt \(y\) med \(x-2\) i \(2x+y=13\)', mt(r'2x+x-2=13\quad\Rightarrow\quad 3x=15\quad\Rightarrow\quad x=5')),
           li(r'Sätt in \(x=5\) i \(y=x-2\)', mt(r'y=3')),
           li(KON, mt(r'2\cdot5+3=13'))],
          r'\(x=5\) och \(y=3\)', 'y är redan utlöst i den första ekvationen.', [5, 3]), [5, 3])

    ok([lambda x, y: x - y - 6, lambda x, y: x + 2 * y - 12], 8, 2)
    K(SU, 1, p(r'Bestäm \(x\) i lösningen till ekvationssystemet.') + SY('x=y+6', 'x+2y=12'),
      [li(r'Ersätt \(x\) med \(y+6\) i \(x+2y=12\)', mt(r'y+6+2y=12\quad\Rightarrow\quad 3y=6\quad\Rightarrow\quad y=2')),
       li(r'Beräkna \(x=y+6\)', mt(r'x=8'))],
      r'\(x=8\)', 'Bestäm y först genom att sätta in x = y + 6. Räkna sedan ut x.', 8)

    r = r'\(2x+3x-2=13\)'
    K(SU, 1, p(r'Omar ska lösa ekvationssystemet nedan med substitutionsmetoden. Vilken ekvation får han när han har ersatt \(y\)?') + SY('y=3x-2', '2x+y=13'),
      [li(r'Ersätt \(y\) med hela uttrycket \(3x-2\)', mt(r'2x+(3x-2)=13\quad\Rightarrow\quad 2x+3x-2=13')),
       li('Lös ekvationen', mt(r'5x=15\quad\Rightarrow\quad x=3,\qquad y=7'))],
      r, 'Hela uttrycket 3x − 2 ska stå där det står y.', r, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[(r'\(2x+3x=13\)', r'Termen \(-2\) har försvunnit. Hela \(3x-2\) ska in.'),
           (r, None),
           (r'\(2(3x-2)+y=13\)', r'Uttrycket ska ersätta \(y\), inte \(x\).'),
           (r'\(2x+3x+2=13\)', r'Tecknet är fel. Det står \(-2\) i uttrycket för \(y\).')])

    r = r'\(x=4y+3\)'
    K(SP, 1, p(r'Lös ut \(x\) ur ekvationen \(x-4y=3\).'),
      [li(r'Addera \(4y\) till båda leden', mt(r'x-4y+4y=3+4y\quad\Rightarrow\quad x=4y+3'))],
      r, 'Vad ska du göra för att −4y ska försvinna från vänsterledet?', r, fmt='text', formaga=('procedur',),
      alt=[(r'\(x=3-4y\)', r'När \(-4y\) flyttas över blir det \(+4y\).'),
           (r'\(x=4y-3\)', 'Talet 3 står redan i högerledet och ska inte byta tecken.'),
           (r, None),
           (r'\(x=\dfrac{3}{4y}\)', r'Termen \(-4y\) adderas bort. Du ska inte dela.')])

    ok([lambda x, y: y + 2 * x - 11, lambda x, y: y - x - 2], 3, 5)
    par(K(SU, 1, p('Lös ekvationssystemet.') + SY('y=-2x+11', 'y=x+2'),
          [li(r'Båda högerleden är lika med \(y\): \(-2x+11=x+2\)', mt(r'9=3x\quad\Rightarrow\quad x=3')),
           li(r'Sätt in \(x=3\) i \(y=x+2\)', mt(r'y=5'))],
          r'\(x=3\) och \(y=5\)', 'Båda ekvationerna säger vad y är. Sätt uttrycken lika.', [3, 5]), [3, 5])

    ok([lambda x, y: x - 5, lambda x, y: 3 * x - y - 8], 5, 7)
    par(K(SU, 1, p('Lös ekvationssystemet.') + SY('x=5', '3x-y=8'),
          [li(r'Ersätt \(x\) med 5 i \(3x-y=8\)', mt(r'15-y=8\quad\Rightarrow\quad y=7'))],
          r'\(x=5\) och \(y=7\)', 'Värdet på x är redan givet. Sätt in det i den andra ekvationen.', [5, 7]), [5, 7])

    ok([lambda a, b: a - b - 3, lambda a, b: 2 * a + 3 * b - 46], 11, 8)
    par(K(SP, 1, p('Ett äpple kostar 3 kr mer än ett päron. Två äpplen och tre päron kostar 46 kr. Vad kostar ett äpple och vad kostar ett päron?'),
          [li(r'Ställ upp ekvationerna med \(a\) för äpplet och \(p\) för päronet', mt(sy('a=p+3', '2a+3p=46'))),
           li(r'Ersätt \(a\) med \(p+3\)', mt(r'2(p+3)+3p=46\quad\Rightarrow\quad 5p+6=46\quad\Rightarrow\quad p=8')),
           li(r'Beräkna \(a=p+3\)', mt(r'a=11'))],
          'Ett äpple kostar 11 kr och ett päron 8 kr.', 'Skriv priset på äpplet med hjälp av priset på päronet.', [11, 8],
          formaga=('modellering', 'procedur')), [11, 8], ('äpple (kr)', 'päron (kr)'))

    K(SP, 1, p(r'Ekvationssystemet har en lösning där \(x=2\). Bestäm \(k\).') + SY('y=kx', 'x+y=16'),
      [li(r'Sätt in \(x=2\) i \(x+y=16\)', mt(r'2+y=16\quad\Rightarrow\quad y=14')),
       li(r'Sätt in \(x=2\) och \(y=14\) i \(y=kx\)', mt(r'14=2k\quad\Rightarrow\quad k=7'))],
      r'\(k=7\)', 'Använd ekvationen utan k för att få y först.', 7, formaga=('procedur', 'begrepp'))

    ok([lambda x, y: y - 2 * x - 3, lambda x, y: 4 * x - y - 7], 5, 13)
    par(K(SU, 1, p(MS) + SY('y=2x+3', '4x-y=7'),
          [li(r'Ersätt \(y\) med \((2x+3)\). Minustecknet gäller hela parentesen', mt(r'4x-(2x+3)=7\quad\Rightarrow\quad 2x-3=7\quad\Rightarrow\quad x=5')),
           li(r'Sätt in \(x=5\) i \(y=2x+3\)', mt(r'y=13'))],
          r'\(x=5\) och \(y=13\)', 'Sätt uttrycket för y inom parentes. Vad händer med tecknen?', [5, 13]), [5, 13])

    ok([lambda l, k: l - 2 * k, lambda l, k: l + k - 18], 12, 6)
    par(K(SP, 1, p('Ett 18 m långt rep klipps i två delar. Den ena delen är dubbelt så lång som den andra. Hur långa är delarna?'),
          [li(r'Ställ upp ekvationerna med den långa delen \(l\) och den korta \(k\)', mt(sy('l=2k', 'l+k=18'))),
           li(r'Ersätt \(l\) med \(2k\)', mt(r'2k+k=18\quad\Rightarrow\quad k=6,\qquad l=12'))],
          'Delarna är 12 m och 6 m.', 'Den långa delen kan skrivas med hjälp av den korta.', [12, 6],
          formaga=('modellering', 'procedur')), [12, 6], ('långa delen (m)', 'korta delen (m)'))

    # ================================================================== nivå 2
    ok([lambda x, y: y - Fr(1, 2) * x - 2, lambda x, y: 3 * x - 2 * y - 8], 6, 5)
    par(K(SU, 2, p(MS) + SY(r'y=\dfrac12x+2', '3x-2y=8'),
          [li(r'Ersätt \(y\) med \(\left(\dfrac12x+2\right)\)', mt(r'3x-2\left(\frac12x+2\right)=8\quad\Rightarrow\quad 3x-x-4=8\quad\Rightarrow\quad x=6')),
           li(r'Sätt in \(x=6\)', mt(r'y=\frac12\cdot6+2=5'))],
          r'\(x=6\) och \(y=5\)', 'Multiplicera in −2 i hela parentesen.', [6, 5]), [6, 5])

    ok([lambda x, y: x + 3 * y - 10, lambda x, y: 2 * x - y + 1], 1, 3)
    par(K(SU, 2, p(MS + r' Lös först ut \(x\) ur den första ekvationen.') + SY('x+3y=10', '2x-y=-1'),
          [li(r'Lös ut \(x\): \(x=10-3y\)', p('Sätt in i den andra ekvationen.') + mt(r'2(10-3y)-y=-1\quad\Rightarrow\quad 20-7y=-1\quad\Rightarrow\quad y=3')),
           li(r'Beräkna \(x=10-3y\)', mt(r'x=1')),
           li(KON, mt(r'1+9=10,\qquad 2-3=-1'))],
          r'\(x=1\) och \(y=3\)', 'x har koefficienten 1 i den första ekvationen, så den är lätt att lösa ut.', [1, 3]), [1, 3])

    ok([lambda x, y: y + 3 * x - 4, lambda x, y: 2 * x + y - 7], -3, 13)
    par(K(SU, 2, p('Lös ekvationssystemet.') + SY('y=-3x+4', '2x+y=7'),
          [li(r'Ersätt \(y\) med \(-3x+4\)', mt(r'2x-3x+4=7\quad\Rightarrow\quad -x=3\quad\Rightarrow\quad x=-3')),
           li(r'Sätt in \(x=-3\)', mt(r'y=-3\cdot(-3)+4=13'))],
          r'\(x=-3\) och \(y=13\)', 'Var noga med tecknen. Lösningen kan bli negativ.', [-3, 13]), [-3, 13])

    ok([lambda x, y: y - Fr(1, 2) * x + 1, lambda x, y: x + 2 * y - 10], 6, 2)
    par(K(SU, 2, p(MS) + SY(r'y=0{,}5x-1', 'x+2y=10'),
          [li(r'Ersätt \(y\) med \((0{,}5x-1)\)', mt(r'x+2(0{,}5x-1)=10\quad\Rightarrow\quad 2x-2=10\quad\Rightarrow\quad x=6')),
           li(r'Sätt in \(x=6\)', mt(r'y=0{,}5\cdot6-1=2'))],
          r'\(x=6\) och \(y=2\)', '2 gånger 0,5x blir ett heltal gånger x.', [6, 2]), [6, 2])

    r = r'Det ska stå \(+8\), eftersom \(-2\cdot(-4)=+8\).'
    K(SP, 2, p(r'Theo ska lösa ekvationssystemet nedan. Han ersätter \(y\) och skriver \(5x-2x-8=11\). Vad är fel?') + SY('y=x-4', '5x-2y=11'),
      [li(r'Ersätt \(y\) med \((x-4)\): \(5x-2(x-4)=11\)', mt(r'5x-2x+8=11\quad\Rightarrow\quad 3x=3\quad\Rightarrow\quad x=1')),
       li('Theos fel', p(r'Han multiplicerade bara \(x\) med \(-2\). Termen \(-4\) ska också multipliceras: \(-2\cdot(-4)=+8\).'))],
      r, 'Skriv uttrycket för y inom parentes och multiplicera in −2 i båda termerna.', r, fmt='text',
      formaga=('resonemang', 'procedur'),
      alt=[(r'Det ska stå \(5x-2x-4=11\).', r'Talet 4 ska multipliceras med \(-2\) också.'),
           ('Han borde ha löst ut x i stället.', 'Det går bra att ersätta y. Felet är ett teckenfel.'),
           (r, None),
           ('Inget är fel.', r'Med \(-8\) blir \(x=\frac{19}{3}\), som inte uppfyller ekvationerna.')])

    ok([lambda v, b: v - 2 * b, lambda v, b: 2 * v + 3 * b - 490], 140, 70)
    par(K(SP, 2, p('En vuxenbiljett till tåget kostar dubbelt så mycket som en barnbiljett. Två vuxna och tre barn betalar 490 kr. Vad kostar biljetterna?'),
          [li(r'Ställ upp ekvationerna med priserna \(v\) och \(b\)', mt(sy('v=2b', '2v+3b=490'))),
           li(r'Ersätt \(v\) med \(2b\)', mt(r'4b+3b=490\quad\Rightarrow\quad 7b=490\quad\Rightarrow\quad b=70')),
           li(r'Beräkna \(v=2b\)', mt(r'v=140'))],
          'En vuxenbiljett kostar 140 kr och en barnbiljett 70 kr.', 'Skriv vuxenpriset med hjälp av barnpriset.', [140, 70],
          formaga=('modellering', 'procedur')), [140, 70], ('vuxen (kr)', 'barn (kr)'))

    K(SP, 2, p(r'Ekvationssystemet har en lösning där \(x=2\). Bestäm \(a\).') + SY('y=3x+a', 'x+y=9'),
      [li(r'Sätt in \(x=2\) i \(x+y=9\)', mt(r'y=7')),
       li(r'Sätt in \(x=2\) och \(y=7\) i \(y=3x+a\)', mt(r'7=6+a\quad\Rightarrow\quad a=1'))],
      r'\(a=1\)', 'Bestäm först y med ekvationen som inte innehåller a.', 1, formaga=('procedur', 'begrepp'))

    ok([lambda x, y: x - 2 * y + 1, lambda x, y: 3 * x - 4 * y - 5], 7, 4)
    par(K(SU, 2, p(MS) + SY('x=2y-1', '3x-4y=5'),
          [li(r'Ersätt \(x\) med \((2y-1)\)', mt(r'3(2y-1)-4y=5\quad\Rightarrow\quad 2y-3=5\quad\Rightarrow\quad y=4')),
           li(r'Beräkna \(x=2y-1\)', mt(r'x=7'))],
          r'\(x=7\) och \(y=4\)', 'Här är x utlöst. Sätt in 2y − 1 inom parentes.', [7, 4]), [7, 4])

    ok([lambda x, y: y - 4 * x + 3, lambda x, y: y - x - 6], 3, 9)
    par(K(SU, 2, p(r'Bestäm skärningspunkten mellan linjerna \(y=4x-3\) och \(y=x+6\).'),
          [li(r'I skärningspunkten är \(y\)-värdena lika: \(4x-3=x+6\)', mt(r'3x=9\quad\Rightarrow\quad x=3')),
           li(r'Sätt in \(x=3\) i \(y=x+6\)', mt(r'y=9'))],
          r'Skärningspunkten är \((3,\ 9)\).', 'Skärningspunkten ligger på båda linjerna. Sätt uttrycken för y lika.', [3, 9]), [3, 9])

    r = 'Systemet har oändligt många lösningar.'
    K(SP, 2, p(r'Wilma löser ekvationssystemet nedan med substitutionsmetoden och får \(0=0\). Vad betyder det?') + SY('y=2x-1', '4x-2y=2'),
      [li(r'Ersätt \(y\) med \((2x-1)\)', mt(r'4x-2(2x-1)=2\quad\Rightarrow\quad 4x-4x+2=2\quad\Rightarrow\quad 0=0')),
       li('Tolkning', p(r'Påståendet är sant för alla \(x\). Den andra ekvationen är den första multiplicerad med 2, så båda beskriver samma linje.'))],
      r, '0 = 0 är alltid sant. Vad säger det om linjerna?', r, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('Systemet saknar lösning.', r'Det gäller när man får något falskt, till exempel \(0=5\).'),
           ('Lösningen är x = 0 och y = 0.', r'\((0,\ 0)\) uppfyller inte \(y=2x-1\).'),
           ('Wilma har räknat fel.', 'Uträkningen stämmer. Båda ekvationerna beskriver samma linje.'),
           (r, None)])

    # ================================================================== nivå 3
    K(SP, 3, p(r'Bestäm \(x\)-koordinaterna för skärningspunkterna mellan kurvan \(y=x^2\) och linjen \(y=2x+3\).'),
      [li(r'Substitution: sätt \(x^2=2x+3\)', mt(r'x^2-2x-3=0')),
       li(PQ, mt(r'x=1\pm\sqrt{1+3}=1\pm2')),
       li('Kontroll', mt(r'x=3:\ 9=2\cdot3+3,\qquad x=-1:\ 1=2\cdot(-1)+3'))],
      r'\(x=-1\) och \(x=3\)', 'Båda ekvationerna säger vad y är. Sätt dem lika och lös andragradsekvationen.', [-1, 3],
      mangd='x', formaga=('procedur', 'problemlösning'))

    par(K(SP, 3, p(r'Ekvationssystemet har en lösning där \(x=2\). Bestäm \(a\) och lösningens \(y\)-värde.') + SY('y=ax+1', '2x+y=13'),
          [li(r'Sätt in \(x=2\) i \(2x+y=13\)', mt(r'4+y=13\quad\Rightarrow\quad y=9')),
           li(r'Sätt in \(x=2\) och \(y=9\) i \(y=ax+1\)', mt(r'9=2a+1\quad\Rightarrow\quad a=4'))],
          r'\(a=4\) och \(y=9\)', 'Använd först ekvationen utan a.', [4, 9], formaga=('procedur', 'problemlösning')), [4, 9], ('a', 'y'))

    ok([lambda x, y: x - 2 * (y - 1), lambda x, y: 3 * x - 2 * y - 14], 8, 5)
    par(K(SU, 3, p('Lös ekvationssystemet.') + SY('x=2(y-1)', '3x-2y=14'),
          [li(r'Ersätt \(x\) med \(2(y-1)=2y-2\)', mt(r'3(2y-2)-2y=14\quad\Rightarrow\quad 6y-6-2y=14\quad\Rightarrow\quad 4y=20\quad\Rightarrow\quad y=5')),
           li(r'Beräkna \(x=2(y-1)\)', mt(r'x=2\cdot4=8')),
           li(KON, mt(r'3\cdot8-2\cdot5=14'))],
          r'\(x=8\) och \(y=5\)', 'Multiplicera först ut 2(y − 1). Sätt sedan in i den andra ekvationen.', [8, 5]), [8, 5])

    ok([lambda l, b: l - 2 * b - 4, lambda l, b: 2 * l + 2 * b - 44], 16, 6)
    par(K(SP, 3, p('En rektangel har omkretsen 44 cm. Längden är 4 cm mer än dubbla bredden. Bestäm längden och bredden.'),
          [li(r'Ställ upp ekvationerna: omkretsen \(2l+2b=44\)', mt(sy('l=2b+4', '2l+2b=44'))),
           li(r'Ersätt \(l\) med \(2b+4\)', mt(r'2(2b+4)+2b=44\quad\Rightarrow\quad 6b+8=44\quad\Rightarrow\quad b=6')),
           li(r'Beräkna \(l=2b+4\)', mt(r'l=16'))],
          'Längden är 16 cm och bredden 6 cm.', 'Översätt ”4 cm mer än dubbla bredden” till ett uttryck i b.', [16, 6],
          formaga=('modellering', 'procedur')), [16, 6], ('längd (cm)', 'bredd (cm)'))

    ok([lambda x, y: y - (x + 3) / 2, lambda x, y: 3 * x - 4 * y + 2], 4, Fr(7, 2))
    par(K(SU, 3, p('Lös ekvationssystemet.') + SY(r'y=\dfrac{x+3}{2}', '3x-4y=-2'),
          [li(r'Ersätt \(y\): \(4\cdot\dfrac{x+3}{2}=2(x+3)\)', mt(r'3x-2(x+3)=-2\quad\Rightarrow\quad x-6=-2\quad\Rightarrow\quad x=4')),
           li(r'Sätt in \(x=4\)', mt(r'y=\frac{4+3}{2}=3{,}5'))],
          r'\(x=4\) och \(y=3{,}5\)', 'Förenkla 4 gånger bråket innan du löser ekvationen.', [4, 3.5]), [4, 3.5])

    # ================================================================== nivå 4
    par(K(SP, 4, p(r'Linjen \(y=8x-15\) och kurvan \(y=x^2+1\) har exakt en gemensam punkt. Bestäm punkten.'),
          [li(r'Substitution: sätt \(x^2+1=8x-15\)', mt(r'x^2-8x+16=0')),
           li(r'Kvadreringsregeln: \(x^2-8x+16=(x-4)^2\)', mt(r'(x-4)^2=0\quad\Rightarrow\quad x=4')),
           li(r'Sätt in \(x=4\)', mt(r'y=4^2+1=17') + p('Ekvationen har bara en rot, så linjen tangerar kurvan.'))],
          r'Punkten är \((4,\ 17)\).', 'Sätt uttrycken för y lika. Andragradsekvationen har en dubbelrot.', [4, 17],
          formaga=('procedur', 'problemlösning')), [4, 17])

    K(SP, 4, p(r'För vilket värde på \(a\) saknar ekvationssystemet lösning?') + SY('y=ax+1', '5x-y=3'),
      [li(r'Ersätt \(y\) med \((ax+1)\)', mt(r'5x-(ax+1)=3\quad\Rightarrow\quad (5-a)x=4')),
       li(r'Ingen lösning när koefficienten framför \(x\) är 0', p(r'Med \(a=5\) blir ekvationen \(0\cdot x=4\), som aldrig stämmer.')),
       li('Med linjer', p(r'Båda linjerna får då \(k=5\) men olika \(m\), så de är parallella.'))],
      r'\(a=5\)', 'Sätt in och samla x-termerna. När går ekvationen inte att lösa?', 5, formaga=('begrepp', 'problemlösning'))

    ok([lambda m, l: m - 2 * l - 5, lambda m, l: m - 3 - 3 * (l - 3)], 27, 11)
    par(K(SP, 4, p('Om 5 år är Mira dubbelt så gammal som Leo. För 3 år sedan var hon tre gånger så gammal som han. Hur gamla är de nu?'),
          [li(r'Ställ upp ekvationerna med åldrarna \(m\) och \(l\)', mt(sy('m+5=2(l+5)', 'm-3=3(l-3)'))),
           li(r'Lös ut \(m\) ur den första: \(m=2l+5\)', mt(r'2l+5-3=3l-9\quad\Rightarrow\quad l=11')),
           li(r'Beräkna \(m=2l+5\)', mt(r'm=27')),
           li('Kontroll', mt(r'27+5=32=2\cdot16,\qquad 27-3=24=3\cdot8'))],
          'Mira är 27 år och Leo 11 år.', 'Om 5 år har båda blivit 5 år äldre. För 3 år sedan var båda 3 år yngre.', [27, 11],
          formaga=('modellering', 'problemlösning')), [27, 11], ('Mira (år)', 'Leo (år)'))

    # ================================================================== nivå 5
    K(SP, 5, p(r'Lös ekvationssystemet. Ange lösningarnas \(x\)-värden.') + SY('x-y=1', 'x^2+y^2=25'),
      [li(r'Lös ut \(y=x-1\) och sätt in', mt(r'x^2+(x-1)^2=25\quad\Rightarrow\quad 2x^2-2x-24=0\quad\Rightarrow\quad x^2-x-12=0')),
       li(PQ, mt(r'x=\frac12\pm\sqrt{\frac14+12}=\frac12\pm\frac72')),
       li(r'Beräkna \(y=x-1\)', p(r'\(x=4\) ger \(y=3\) och \(x=-3\) ger \(y=-4\).') + mt(r'4^2+3^2=25,\qquad (-3)^2+(-4)^2=25'))],
      r'\(x=-3\) och \(x=4\). Lösningarna är \((4,\ 3)\) och \((-3,\ -4)\).', 'Lös ut y ur den första ekvationen. Utveckla (x − 1)² med kvadreringsregeln.',
      [-3, 4], mangd='x', formaga=('procedur', 'problemlösning'))

    K(SP, 5, p(r'Bestäm \(a\) så att ekvationssystemet har exakt en lösning med \(x>0\).') + SY('y=ax+3', 'y=x^2+12'),
      [li(r'Substitution: \(x^2+12=ax+3\)', mt(r'x^2-ax+9=0')),
       li(PQ + '. Exakt en lösning när talet under rottecknet är 0', mt(r'\left(\frac a2\right)^2-9=0\quad\Rightarrow\quad a=\pm6')),
       li(r'Lösningen är \(x=\dfrac a2\), som ska vara positiv', p(r'\(a=6\) ger \(x=3\). \(a=-6\) ger \(x=-3\), som inte är positivt.')),
       li('Kontroll', mt(r'x^2-6x+9=(x-3)^2=0,\qquad y=6\cdot3+3=21=3^2+12'))],
      r'\(a=6\)', 'Sätt uttrycken lika. När har en andragradsekvation exakt en lösning?', 6,
      formaga=('problemlösning', 'resonemang'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
