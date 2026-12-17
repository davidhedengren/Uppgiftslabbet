r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `vektor_addition_subtraktion` (Addition och subtraktion av
vektorer, 42 uppgifter).

Brister:
- Facit hade rubriken ”Addera eller subtrahera vektorer komponent för komponent” i nästan alla uppgifter, även vid
  subtraktion och multiplikation. Facit i 4.486–4.489 var vanlig text (”Multiplicera först: 2u = (2, 4) och 1v = …”)
  och flera C- och A-uppgifter hade ”Steg 1:” följt av en löpande lösning. Delkorten i 4.108, 4.126, 4.154 och 4.163
  hade ledtråden ”Använd vektorreglerna på formelbladet …”, och delkorten i 4.129 och 4.132 en ledtråd om vektorn från
  A till B och Pythagoras, som inte hörde till uppgiften. Delkortsfacit i 4.129 och 4.132 var bara svaret. Nu har alla
  facit steglistor där rubriken visar räkneregeln (addition, subtraktion eller multiplikation med ett tal).
- Andragradsekvationerna i 4.24 och 4.107 löstes med faktorisering. Nu löses de grafiskt med pq-formeln som
  alternativ (4.107: pq-formeln ger de exakta bråken), och båda har `geogebra: true`.
- Mallserier: 4.482–4.489 hade samma text (”u = … och v = …. Bestäm …”) och samma ledtråd, och 4.490–4.492 samma text
  och ledtråd. Nu har alla egna frågor och ledtrådar. 4.490 handlar om en drönare och har nya tal, eftersom
  \((2,3)+\vec x=(7,1)\) i 4.154 a nästan var samma ekvation.
- Kloner: 4.130 frågade efter samma summa (6, 5) av samma vektorer som 4.125 b. Den frågar nu efter \(\vec v-\vec u\).
  4.124 var nästan samma addition som 4.106 och frågar nu efter \(\vec u-\vec v\). Figurerna visar bara \(\vec u\) och
  \(\vec v\), så de stämmer fortfarande. 4.236 var en robot, som 4.129, och är nu en skattjakt.
- 4.129 b hade svaret 20,6 med toleransen 0,1. Nu är svaret exakt (\(5+\sqrt{53}+\sqrt{37}+\sqrt5\)) med toleransen
  1e-9.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-vektor-addition-subtraktion-2026-12-17.py [--skriv]
"""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad, Plot, ROD  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'vektor_addition_subtraktion'

ADD = r'Addera komponent för komponent: \((x_1,\ y_1)+(x_2,\ y_2)=(x_1+x_2,\ y_1+y_2)\)'
SUB = r'Subtrahera komponent för komponent: \((x_1,\ y_1)-(x_2,\ y_2)=(x_1-x_2,\ y_1-y_2)\)'
MUL = r'Multiplicera båda komponenterna med talet: \(k(x,\ y)=(kx,\ ky)\)'
ABS = r'Vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)'


def v(x, y):
    return rf'\(({x},\ {y})\)'.replace('-', '−')


def byt_t(g, gammal, ny):
    assert g['t'].count(gammal) == 1, (g['id'], gammal)
    return g['t'].replace(gammal, ny)


def u_4_07(g):
    har(g, 'Bestäm \\(\\vec u-\\vec v\\).')
    steg = [li(SUB, al(r'\vec u-\vec v=(4-(-1),\ 1-3)', r'=(5,\ -2)'))]
    return enkel(steg, v(5, -2), r'Dra \(\vec v\):s x-komponent från \(\vec u\):s och gör likadant med y-komponenterna.')


def graf_4_24():
    f = lambda a: (a + 3) ** 2 + (a + 2) ** 2  # noqa: E731
    Pl = Plot(-8.5, 3.5, 0, 70, W=380, H=270, ml=46).axlar(xt=(-8, -6, -4, -2, 2), yt=(10, 20, 30, 40, 50, 60),
                                                            xlabel='a')
    Pl.streck(-8.5, 25, 3.5, 25, ROD, 1.8, '7 5')
    Pl.kurva(f, -8.4, 3.4)
    Pl.punkt(-6, 25, '(−6, 25)', 8, 22)
    Pl.punkt(1, 25, '(1, 25)', 8, 22)
    Pl.text(-4, 31, 'y = 25', ROD, 14)
    return Pl.svg('Grafen till y = (a + 3)² + (a + 2)², en uppåtvänd parabel, och den vågräta linjen y = 25. De skär '
                  'varandra där a = −6 och a = 1.')


def u_4_24(g):
    har(g, 'Summavektorn \\(\\vec u+\\vec v\\) har längden 5.')
    for a in (-6, 1):
        lika((a + 3) ** 2 + (a + 2) ** 2, 25)
    a_ = [li(ADD, mt(r'\vec u+\vec v=(a+3,\ 2+a)')),
          li('Längden 5 ger en ekvation', mt(r'(a+3)^2+(a+2)^2=25')),
          li('Lös ekvationen grafiskt', p(r'Rita \(y=(a+3)^2+(a+2)^2\) och den vågräta linjen \(y=25\).'), graf_4_24(),
             p(r'Graferna skär varandra där \(a=-6\) och \(a=1\).')),
          li('Alternativ: pq-formeln', p(r'Utveckla: \(2a^2+10a+13=25\), alltså \(2a^2+10a-12=0\). Dela med 2:'),
             al(r'a^2+5a-6=0', r'a=-\frac52\pm\sqrt{\frac{25}{4}+6}', r'=-\frac52\pm\frac72'))]
    b_ = [li('Sätt in värdena i summavektorn', al(r'a=1:\ (1+3,\ 1+2)', r'=(4,\ 3)', r'a=-6:\ (-6+3,\ -6+2)', r'=(-3,\ -4)')),
          li('Åt höger och uppåt: båda komponenterna är positiva', p(r'Det gäller bara för \(a=1\).'))]
    return dict(s=delad([facit(a_, r'\(a=-6\) eller \(a=1\)'), facit(b_, r'\(a=1\)')]),
                ledtrad=p('Skriv summavektorn med a. Kvadrera längdvillkoret och lös ekvationen grafiskt. Kontrollera '
                          'sedan riktningen för varje lösning.'),
                geogebra=True, miniräknare=True)


def u_4_25(g):
    har(g, 'Bestäm \\(\\vec u+\\vec v\\).')
    steg = [li(ADD, al(r'\vec u+\vec v=(3+(-2),\ -1+4)', r'=(1,\ 3)'))]
    return enkel(steg, v(1, 3))


def u_4_105(g):
    har(g, 'Bestäm \\(\\vec w\\) och \\(|\\vec w|\\).')
    steg = [li(MUL, mt(r'2\vec u=(2\cdot2,\ 2\cdot5)=(4,\ 10)')),
            li(SUB, al(r'\vec w=(4-(-3),\ 10-1)', r'=(7,\ 9)')),
            li(ABS, al(r'|\vec w|=\sqrt{7^2+9^2}=\sqrt{130}', r'\approx11{,}4'))]
    return enkel(steg, r'\(\vec w=(7,\ 9)\) och \(|\vec w|=\sqrt{130}\approx11{,}4\)')


def u_4_106(g):
    har(g, 'Addera vektorerna \\(\\vec u=(4,-2)\\) och \\(\\vec v=(-1,5)\\).')
    steg = [li(ADD, al(r'(4,\ -2)+(-1,\ 5)', r'=(4+(-1),\ -2+5)=(3,\ 3)'))]
    return enkel(steg, v(3, 3), 'Vilka två tal ska läggas ihop till x-komponenten? Och till y-komponenten?')


def graf_4_107():
    f = lambda a: 13 * a ** 2 - 30 * a + 17  # noqa: E731
    Pl = Plot(0.8, 1.5, -0.5, 1.3, W=380, H=270, ml=50).axlar(xt=(0.9, 1.0, 1.1, 1.2, 1.3, 1.4), yt=(-0.4, 0.4, 0.8, 1.2),
                                                               xlabel='a')
    Pl.kurva(f, 0.815, 1.49)
    Pl.punkt(1, 0, 'a = 1', -8, -10, anchor='end')
    Pl.punkt(17 / 13, 0, 'a ≈ 1,31', 8, -10)
    return Pl.svg('Grafen till y = 13a² − 30a + 17 för a mellan 0,8 och 1,5, en uppåtvänd parabel. Den skär a-axeln där '
                  'a = 1 och a ≈ 1,31.')


def u_4_107(g):
    har(g, 'Bestäm alla möjliga par \\((a,b)\\).')
    for a in (Fr(1), Fr(17, 13)):
        b = (5 - 3 * a) / 2
        lika((a + 3) ** 2 + (b + 2) ** 2, 25)
        lika((a - 3) ** 2 + (2 - b) ** 2, 5)
    steg = [li('Kvadrera båda längdvillkoren',
               al(r'\vec u+\vec v=(a+3,\ b+2)', r'(a+3)^2+(b+2)^2=25', r'\vec u-\vec v=(a-3,\ 2-b)', r'(a-3)^2+(2-b)^2=5')),
            li('Subtrahera ekvationerna, så försvinner kvadraterna',
               p(r'\((a+3)^2-(a-3)^2=12a\) och \((b+2)^2-(2-b)^2=8b\).'),
               al(r'12a+8b=25-5=20', r'b=\frac{5-3a}{2}')),
            li('Sätt in b i den första ekvationen', p(r'\(b+2=\dfrac{9-3a}{2}\), så'),
               al(r'(a+3)^2+\frac{(9-3a)^2}{4}=25', r'13a^2-30a+17=0')),
            li('Lös ekvationen grafiskt', p(r'Rita \(y=13a^2-30a+17\). Grafen skär a-axeln där \(a=1\) och \(a\approx1{,}31\).'),
               graf_4_107()),
            li('pq-formeln ger exakta värden',
               al(r'a^2-\frac{30}{13}a+\frac{17}{13}=0', r'a=\frac{15}{13}\pm\sqrt{\frac{225}{169}-\frac{221}{169}}',
                  r'=\frac{15}{13}\pm\frac{2}{13}'),
               p(r'Alltså \(a=1\) eller \(a=\frac{17}{13}\).')),
            li(r'Bestäm b med \(b=\frac{5-3a}{2}\)', al(r'a=1:\ b=\frac{5-3}{2}=1', r'a=\frac{17}{13}:\ b=\frac{14/13}{2}=\frac{7}{13}')),
            li('Kontroll med (1, 1)', p(r'\(\vec u+\vec v=(4,\ 3)\) har längden 5 och \(\vec u-\vec v=(-2,\ 1)\) har längden '
                                       r'\(\sqrt5\).'))]
    return enkel(steg, r'\((a,\ b)=(1,\ 1)\) eller \(\left(\frac{17}{13},\ \frac{7}{13}\right)\)',
                 geogebra=True, miniräknare=True)


def u_4_108(g):
    har(g, 'Skriv svaren i koordinatform.')
    a = [li(ADD, mt(r'(3+2,\ 5+(-1))=(5,\ 4)'))]
    b = [li(SUB, mt(r'(3-2,\ 5-(-1))=(1,\ 6)'))]
    c = [li(SUB, mt(r'(2-3,\ -1-5)=(-1,\ -6)')),
         li('Jämför med b)', p(r'\(\vec v-\vec u\) är den motsatta vektorn till \(\vec u-\vec v\).'))]
    return flerdel([('', a, v(5, 4), 'Lägg ihop x-komponenterna för sig och y-komponenterna för sig.', ''),
                    ('', b, v(1, 6), r'Var noga med \(5-(-1)\).', ''),
                    ('', c, v(-1, -6), r'Jämför med \(\vec u-\vec v\). Vad händer när ordningen byts?', '')])


def u_4_123(g):
    har(g, 'blir horisontell')
    k = Fr(10, 6)
    lika(-10 + 6 * k, 0)
    lika(9 + k, Fr(32, 3))
    steg = [li(r'Räkna först ut \(2\vec u-\vec v\)', al(r'2\vec u=(4,\ -6)', r'2\vec u-\vec v=(4-(-5),\ -6-4)', r'=(9,\ -10)')),
            li(r'Lägg till \(k\vec w=(k,\ 6k)\)', mt(r'(9+k,\ -10+6k)')),
            li('Horisontell vektor: y-komponenten är 0', al(r'-10+6k=0', r'k=\frac{10}{6}=\frac53')),
            li('Den horisontella vektorn', mt(r'\left(9+\frac53,\ 0\right)=\left(\frac{32}{3},\ 0\right)'))]
    return enkel(steg, r'\(k=\frac53\) och vektorn \(\left(\frac{32}{3},\ 0\right)\)')


def u_4_124(g):
    har(g, 'Bestäm \\(\\vec u+\\vec v\\).')
    # u + v var nästan samma addition som 4.106. Figuren visar bara u och v.
    steg = [li(SUB, al(r'\vec u-\vec v=(4-(-1),\ -3-5)', r'=(5,\ -8)'))]
    d = enkel(steg, v(5, -8), r'Vid subtraktion byter båda komponenterna i \(\vec v\) tecken.', rättSvar=[5, -8])
    d['t'] = byt_t(g, 'Bestäm \\(\\vec u+\\vec v\\).',
                   'Vilken vektor får du om du drar \\(\\vec v\\) från \\(\\vec u\\)? Skriv den i koordinatform.')
    return d


def u_4_125(g):
    har(g, 'förklara hur du ritar summavektorn i figuren')
    a = [li('Räkna rutor från origo till varje spets', p(r'\(\vec u\) slutar i (2, 4) och \(\vec v\) i (4, 1).'))]
    b = [li(ADD, mt(r'\vec u+\vec v=(2+4,\ 4+1)=(6,\ 5)')),
         li('Rita summan med spets mot svans',
            p(r'Flytta \(\vec v\) så att den börjar där \(\vec u\) slutar, i (2, 4). Summavektorn går från origo till den '
              r'flyttade spetsen i (6, 5).'))]
    c = [li(ABS, mt(r'|(6,\ 5)|=\sqrt{36+25}=\sqrt{61}'))]
    return flerdel([('', a, r'\(\vec u=(2,\ 4)\) och \(\vec v=(4,\ 1)\)', 'Båda vektorerna börjar i origo. Var ligger spetsarna?', ''),
                    ('', b, v(6, 5), r'Addera komponenterna. Var ska \(\vec v\) börja när du ritar summan?', ''),
                    ('', c, r'\(\sqrt{61}\)', 'Summans komponenter är kateter i en rätvinklig triangel.', '')])


def u_4_126(g):
    har(g, 'Bestäm \\(3\\vec u-2\\vec v\\).')
    a = [li(ADD, mt(r'(-2+2,\ 1+(-3))=(0,\ -2)'))]
    b = [li(MUL, mt(r'3\cdot(-2,\ 1)=(-6,\ 3)'))]
    c = [li(MUL, al(r'3\vec u=(-6,\ 3)', r'2\vec v=(4,\ -6)')),
         li(SUB, al(r'3\vec u-2\vec v=(-6-4,\ 3-(-6))', r'=(-10,\ 9)'))]
    return flerdel([('', a, v(0, -2), 'Summera x-komponenterna och y-komponenterna var för sig.', ''),
                    ('', b, v(-6, 3), 'Multiplicera båda komponenterna med 3.', ''),
                    ('', c, v(-10, 9), r'Bestäm först \(3\vec u\) och \(2\vec v\). Subtrahera sedan.', '')])


def u_4_127(g):
    har(g, 'blir parallell med \\(x\\)-axeln')
    steg = [li(r'Teckna vektorn: \(\vec u+t\vec v=(6+t,\ -2+2t)\)'),
            li('Parallell med x-axeln: y-komponenten är 0', mt(r'-2+2t=0\quad\Rightarrow\quad t=1')),
            li('Den resulterande vektorn', mt(r'(6,\ -2)+1\cdot(1,\ 2)=(7,\ 0)'), p('Den pekar rakt åt höger.'))]
    return enkel(steg, r'\(t=1\) och vektorn \((7,\ 0)\)',
                 'Vad gäller för y-komponenten hos en vektor som är parallell med x-axeln?')


def u_4_128(g):
    har(g, 'Addera vektorerna \\((0,5)\\), \\((6,0)\\) och \\((0,-3)\\).')
    steg = [li(ADD, al(r'(0,\ 5)+(6,\ 0)+(0,\ -3)', r'=(0+6+0,\ 5+0-3)=(6,\ 2)'))]
    return enkel(steg, v(6, 2), 'Två av vektorerna är lodräta och en är vågrät. Vilken bidrar till x-komponenten?')


def u_4_129(g):
    har(g, 'Den fjärde ska föra roboten exakt tillbaka till startpunkten.')
    s = 5 + math.sqrt(53) + math.sqrt(37) + math.sqrt(5)
    nara(s, 20.6, 0.005)
    a = [li('Lägg ihop de tre första', al(r'(4,\ 3)+(-7,\ 2)+(1,\ -6)', r'=(4-7+1,\ 3+2-6)', r'=(-2,\ -1)')),
         li('Den fjärde är den motsatta vektorn', mt(r'-(-2,\ -1)=(2,\ 1)'))]
    b = [li('Den totala sträckan är summan av längderna', al(r'\sqrt{4^2+3^2}+\sqrt{(-7)^2+2^2}', r'+\sqrt{1^2+(-6)^2}+\sqrt{2^2+1^2}')),
         li('Räkna ut', al(r'=5+\sqrt{53}+\sqrt{37}+\sqrt5', r'\approx20{,}6'))]
    return flerdel([('', a, v(2, 1), 'Var står roboten efter tre förflyttningar? Vilken vektor tar den tillbaka?', ''),
                    ('', b, 'Cirka 20,6 längdenheter',
                     'Räkna ut längden av varje förflyttning och lägg ihop. Den fjärde räknas också.', '')],
                   g=g, byt=[('föra roboten exakt tillbaka', 'föra roboten tillbaka')],
                   rättSvar=['(2,1)', s], tolerans=[None, 1e-9])


def u_4_130(g):
    har(g, 'Bestäm \\(\\vec u+\\vec v\\).')
    # u + v = (6, 5) var samma summa av samma vektorer som 4.125 b.
    steg = [li(SUB, mt(r'\vec v-\vec u=(4-2,\ 1-4)=(2,\ -3)')),
            li('Tolka i figuren', p(r'\(\vec v-\vec u\) går från spetsen av \(\vec u\) till spetsen av \(\vec v\).'))]
    d = enkel(steg, v(2, -3), r'Det är \(\vec u\) som ska dras från \(\vec v\), inte tvärtom.', rättSvar=[2, -3])
    d['t'] = byt_t(g, 'Bestäm \\(\\vec u+\\vec v\\).', 'Bestäm \\(\\vec v-\\vec u\\).')
    return d


def u_4_131(g):
    har(g, 'Bestäm \\(\\vec u\\) och \\(\\vec v\\).')
    u = (Fr(13, 5), Fr(2))
    w = (2 * u[0] - 7, 2 * u[1] - 1)
    lika(w, (Fr(-9, 5), 3))
    lika((u[0] + 2 * w[0], u[1] + 2 * w[1]), (-1, 8))
    steg = [li(r'Lös ut \(\vec v\) ur den första ekvationen', mt(r'\vec v=2\vec u-(7,\ 1)')),
            li('Sätt in i den andra ekvationen',
               al(r'\vec u+2\bigl(2\vec u-(7,\ 1)\bigr)=(-1,\ 8)', r'5\vec u-(14,\ 2)=(-1,\ 8)', r'5\vec u=(13,\ 10)',
                  r'\vec u=\left(\frac{13}{5},\ 2\right)')),
            li(r'Bestäm \(\vec v\)', al(r'\vec v=2\left(\frac{13}{5},\ 2\right)-(7,\ 1)', r'=\left(\frac{26}{5}-7,\ 4-1\right)',
                                       r'=\left(-\frac95,\ 3\right)')),
            li('Kontroll', p(r'\(2\vec u-\vec v=\left(\frac{26}{5}+\frac95,\ 4-3\right)=(7,\ 1)\).'))]
    return enkel(steg, r'\(\vec u=\left(\frac{13}{5},\ 2\right)\) och \(\vec v=\left(-\frac95,\ 3\right)\)')


def u_4_132(g):
    har(g, 'Vektorerna är \\(\\vec u=(5,-2)\\) och \\(\\vec v=(-3,6)\\).')
    a = [li(ADD, mt(r'(5+(-3),\ -2+6)=(2,\ 4)'))]
    b = [li(SUB, mt(r'(5-(-3),\ -2-6)=(8,\ -8)'))]
    c = [li(SUB, mt(r'(-3-5,\ 6-(-2))=(-8,\ 8)')), li('Jämför med b)', p('Svaret är den motsatta vektorn till svaret i b).'))]
    return flerdel([('', a, v(2, 4), 'Lägg ihop komponenterna två och två.', ''),
                    ('', b, v(8, -8), r'Var noga med \(5-(-3)\).', ''),
                    ('', c, v(-8, 8), 'Ordningen är omvänd jämfört med b). Hur påverkar det svaret?', '')])


def u_4_153(g):
    har(g, 'Välj tre egna vektorer')
    steg = [li('Välj tre vektorer', p(r'Till exempel \(\vec u=(2,\ -1)\), \(\vec v=(-3,\ 4)\) och \(\vec w=(5,\ -2)\).')),
            li(r'Räkna \((\vec u+\vec v)+\vec w\)', al(r'\vec u+\vec v=(-1,\ 3)', r'(-1,\ 3)+(5,\ -2)=(4,\ 1)')),
            li(r'Räkna \(\vec u+(\vec v+\vec w)\)', al(r'\vec v+\vec w=(2,\ 2)', r'(2,\ -1)+(2,\ 2)=(4,\ 1)')),
            li('Därför blir det alltid samma resultat',
               p('Komponenterna adderas var för sig, och för vanliga tal spelar det ingen roll i vilken ordning man lägger '
                 'ihop dem.'))]
    return enkel(steg, 'Båda beräkningarna ger (4, 1).')


def u_4_154(g):
    har(g, 'Bestäm den saknade vektorn.')
    a = [li(r'Dra \((2,\ 3)\) från båda leden', mt(r'\vec x=(7,\ 1)-(2,\ 3)=(5,\ -2)'))]
    b = [li(r'Dra \((-4,\ 2)\) från båda leden', al(r'\vec x=(1,\ 9)-(-4,\ 2)', r'=(5,\ 7)'))]
    c = [li(r'Lös ut \(\vec x\): \(\vec x=(5,\ -2)-(3,\ 4)\)', mt(r'\vec x=(2,\ -6)')),
         li('Kontroll', mt(r'(5,\ -2)-(2,\ -6)=(3,\ 4)'))]
    return flerdel([('', a, v(5, -2), 'Vilken vektor ska läggas till (2, 3) för att det ska bli (7, 1)?', ''),
                    ('', b, v(5, 7), 'Lös ekvationen som en vanlig ekvation: subtrahera den kända vektorn.', ''),
                    ('', c, v(2, -6), r'Här står \(\vec x\) med minustecken. Flytta över den först.', '')])


def u_4_158(g):
    har(g, 'Bestäm talen \\(a\\) och \\(b\\) så att')
    a, b = Fr(12, 7), Fr(-8, 7)
    lika((a - 2 * b, 3 * a + b), (4, 4))
    steg = [li('Läs av vektorerna i figuren', al(r'\vec u=(1,\ 3),\quad\vec v=(-2,\ 1)', r'\vec w=(4,\ 4)')),
            li(r'Jämför komponenterna i \(a\vec u+b\vec v=\vec w\)', al(r'a-2b=4', r'3a+b=4')),
            li('Lös ekvationssystemet', p('Den andra ekvationen ger b = 4 − 3a. Sätt in i den första:'),
               al(r'a-2(4-3a)=4', r'7a=12\quad\Rightarrow\quad a=\frac{12}{7}', r'b=4-\frac{36}{7}=-\frac87')),
            li('Kontroll', al(r'\frac{12}{7}(1,\ 3)-\frac87(-2,\ 1)', r'=\left(\frac{12+16}{7},\ \frac{36-8}{7}\right)=(4,\ 4)'))]
    return enkel(steg, r'\(a=\frac{12}{7}\) och \(b=-\frac87\)')


def u_4_163(g):
    har(g, '\\(\\vec a=(-4,2)\\) och \\(\\vec b=(1,6)\\)')
    a = [li(ADD, mt(r'(-4+1,\ 2+6)=(-3,\ 8)'))]
    b = [li(SUB, mt(r'(-4-1,\ 2-6)=(-5,\ -4)'))]
    c = [li('Motsatt vektor: byt tecken på båda komponenterna', mt(r'-\vec a=-(-4,\ 2)=(4,\ -2)'))]
    return flerdel([('', a, v(-3, 8), 'Addera x-komponenterna −4 och 1 för sig. Gör likadant med y.', ''),
                    ('', b, v(-5, -4), r'Dra båda komponenterna i \(\vec b\) från \(\vec a\):s.', ''),
                    ('', c, v(4, -2), r'\(-\vec a\) är lika lång som \(\vec a\) men pekar åt motsatt håll.', '')])


def u_4_173(g):
    har(g, 'Bestäm därefter absolutbeloppet av vektorn \\((x,y)\\).')
    steg = [li('Räkna ut vänsterledet komponent för komponent',
               al(r'2(x,\ 2)-(3,\ y)+(1,\ -4)', r'=(2x-3+1,\ 4-y-4)', r'=(2x-2,\ -y)')),
            li('Jämför med högerledet', al(r'2x-2=8\quad\Rightarrow\quad x=5', r'-y=-10\quad\Rightarrow\quad y=10')),
            li(ABS, al(r'|(5,\ 10)|=\sqrt{25+100}=\sqrt{125}', r'=\sqrt{25\cdot5}=5\sqrt5'))]
    return enkel(steg, r'\(x=5\), \(y=10\) och absolutbeloppet \(5\sqrt5\)')


def u_4_187(g):
    har(g, 'Bestäm \\(\\vec u+\\vec v\\) och \\(\\vec u-\\vec v\\).')
    steg = [li(ADD, al(r'\vec u+\vec v=(4+(-1),\ 2+5)', r'=(3,\ 7)')),
            li(SUB, al(r'\vec u-\vec v=(4-(-1),\ 2-5)', r'=(5,\ -3)'))]
    return enkel(steg, r'\(\vec u+\vec v=(3,\ 7)\) och \(\vec u-\vec v=(5,\ -3)\)')


def u_4_192(g):
    har(g, 'Tre vektorer har längderna 5, 12 och 13.')
    steg = [li('Summan av de två första', p(r'De två första ger summavektorn \((5,\ 12)\), som har längden '
                                           r'\(\sqrt{5^2+12^2}=13\).')),
            li('Den tredje vektorn är likadan', p(r'Den går från startpunkten till spetsen av summan, så den är också '
                                                   r'\((5,\ 12)\).')),
            li('Summan av alla tre', al(r'(5,\ 12)+(5,\ 12)=(10,\ 24)', r'|(10,\ 24)|=\sqrt{100+576}=26'))]
    return enkel(steg, '26')


def u_4_194(g):
    har(g, 'Sam går först från startpunkten')
    steg = [li(ADD, mt(r'(6,\ 1)+(-2,\ 4)=(4,\ 5)'))]
    return enkel(steg, v(4, 5), 'Hela förflyttningen är summan av de två vektorerna.')


def u_4_235(g):
    har(g, 'Bestäm resultanten \\(\\vec r\\)')
    steg = [li('Resultanten är summan av alla tre vektorerna', al(r'\vec r=(3-2+1,\ 1+4-3)', r'=(2,\ 2)'))]
    return enkel(steg, v(2, 2), 'Resultanten är summan av alla tre. Hur många x-komponenter ska läggas ihop?')


def u_4_236(g):
    har(g, 'En robot följer i tur och ordning vektorerna')
    steg = [li(ADD, al(r'(4,\ -1)+(-3,\ 5)+(2,\ 2)', r'=(4-3+2,\ -1+5+2)', r'=(3,\ 6)'))]
    return enkel(steg, v(3, 6), t=r'I en skattjakt står det: gå \((4,-1)\), sedan \((-3,5)\) och sist \((2,2)\). Vilken '
                                  'vektor går från starten direkt till skatten?')


def u_4_237(g):
    har(g, 'Tre krafter i ett koordinatsystem')
    steg = [li('Resultanten är summan av krafterna', al(r'(5,\ 0)+(-2,\ 3)+(-1,\ -4)', r'=(5-2-1,\ 0+3-4)', r'=(2,\ -1)'))]
    return enkel(steg, v(2, -1))


def u_4_238(g):
    har(g, 'Bestäm \\(2\\vec u+\\vec v+\\vec w\\).')
    steg = [li(MUL, mt(r'2\vec u=(4,\ 6)')),
            li(ADD, al(r'2\vec u+\vec v+\vec w', r'=(4-5+4,\ 6+1-6)', r'=(3,\ 1)'))]
    return enkel(steg, v(3, 1))


def u_4_239(g):
    har(g, 'Vilken tredje vektor \\(\\vec c\\) behövs')
    steg = [li('Summan av de två första', mt(r'\vec a+\vec b=(6-1,\ -2+5)=(5,\ 3)')),
            li('Den tredje måste ta ut summan', p(r'För att totalsumman ska bli \((0,\ 0)\) måste \(\vec c\) vara den '
                                                  r'motsatta vektorn.'), mt(r'\vec c=-(5,\ 3)=(-5,\ -3)'))]
    return enkel(steg, v(-5, -3))


SERIE = {
    # id: (gammal text, ny text, facitsteg, svar, ledtråd)
    '4.482': ('\\(\\vec u=(2,3)\\) och \\(\\vec v=(4,1)\\). Bestäm \\(\\vec u+\\vec v\\).',
              'Figuren visar \\(\\vec u=(2,3)\\) och \\(\\vec v=(4,1)\\). Skriv summan \\(\\vec u+\\vec v\\) i koordinatform.',
              [li(ADD, mt(r'\vec u+\vec v=(2+4,\ 3+1)=(6,\ 4)'))], (6, 4),
              'Lägg ihop de två x-komponenterna och de två y-komponenterna.'),
    '4.483': ('\\(\\vec u=(5,-2)\\) och \\(\\vec v=(-1,6)\\). Bestäm \\(\\vec u+\\vec v\\).',
              'Vektorerna \\(\\vec u=(5,-2)\\) och \\(\\vec v=(-1,6)\\) är ritade i figuren. Bestäm \\(\\vec u+\\vec v\\).',
              [li(ADD, al(r'\vec u+\vec v=(5+(-1),\ -2+6)', r'=(4,\ 4)'))], (4, 4),
              'Att lägga till −1 är samma sak som att dra bort 1.'),
    '4.484': ('\\(\\vec u=(7,4)\\) och \\(\\vec v=(2,9)\\). Bestäm \\(\\vec u-\\vec v\\).',
              'Bestäm \\(\\vec u-\\vec v\\) när \\(\\vec u=(7,4)\\) och \\(\\vec v=(2,9)\\).',
              [li(SUB, mt(r'\vec u-\vec v=(7-2,\ 4-9)=(5,\ -5)'))], (5, -5),
              r'Dra \(\vec v\):s komponenter från \(\vec u\):s. Blir y-komponenten positiv eller negativ?'),
    '4.485': ('\\(\\vec u=(-3,0)\\) och \\(\\vec v=(4,-5)\\). Bestäm \\(\\vec u-\\vec v\\).',
              'Figuren visar \\(\\vec u=(-3,0)\\) och \\(\\vec v=(4,-5)\\). Beräkna differensen \\(\\vec u-\\vec v\\).',
              [li(SUB, al(r'\vec u-\vec v=(-3-4,\ 0-(-5))', r'=(-7,\ 5)'))], (-7, 5), r'Var noga med \(0-(-5)\).'),
    '4.486': ('\\(\\vec u=(1,2)\\) och \\(\\vec v=(3,-1)\\). Bestäm \\(2\\vec u+\\vec v\\).',
              'Vad blir \\(2\\vec u+\\vec v\\) när \\(\\vec u=(1,2)\\) och \\(\\vec v=(3,-1)\\)?',
              [li(MUL, mt(r'2\vec u=(2,\ 4)')), li(ADD, mt(r'2\vec u+\vec v=(2+3,\ 4-1)=(5,\ 3)'))], (5, 3),
              r'Dubbla först \(\vec u\). Lägg sedan till \(\vec v\).'),
    '4.487': ('\\(\\vec u=(4,-3)\\) och \\(\\vec v=(1,2)\\). Bestäm \\(\\vec u-2\\vec v\\).',
              'Beräkna \\(\\vec u-2\\vec v\\) för vektorerna \\(\\vec u=(4,-3)\\) och \\(\\vec v=(1,2)\\) i figuren.',
              [li(MUL, mt(r'2\vec v=(2,\ 4)')), li(SUB, al(r'\vec u-2\vec v=(4-2,\ -3-4)', r'=(2,\ -7)'))], (2, -7),
              r'Bestäm \(2\vec v\) först och dra den sedan från \(\vec u\).'),
    '4.488': ('\\(\\vec u=(-2,5)\\) och \\(\\vec v=(3,3)\\). Bestäm \\(3\\vec u-\\vec v\\).',
              'Figuren visar \\(\\vec u=(-2,5)\\) och \\(\\vec v=(3,3)\\). Bestäm \\(3\\vec u-\\vec v\\).',
              [li(MUL, mt(r'3\vec u=(-6,\ 15)')), li(SUB, al(r'3\vec u-\vec v=(-6-3,\ 15-3)', r'=(-9,\ 12)'))], (-9, 12),
              r'Multiplicera båda komponenterna i \(\vec u\) med 3 innan du subtraherar.'),
    '4.489': ('\\(\\vec u=(6,1)\\) och \\(\\vec v=(-2,4)\\). Bestäm \\(2\\vec u+3\\vec v\\).',
              'Skriv \\(2\\vec u+3\\vec v\\) i koordinatform, där \\(\\vec u=(6,1)\\) och \\(\\vec v=(-2,4)\\).',
              [li(MUL, al(r'2\vec u=(12,\ 2)', r'3\vec v=(-6,\ 12)')), li(ADD, al(r'2\vec u+3\vec v=(12-6,\ 2+12)', r'=(6,\ 14)'))],
              (6, 14), 'Multiplicera varje vektor med sitt tal och addera sedan komponenterna.'),
}


def serieuppgift(uid):
    gammal, ny, steg, svar, ledtrad = SERIE[uid]

    def fn(g):
        lika(list(g['rättSvar']), list(svar))
        d = enkel(steg, v(*svar), ledtrad)
        d['t'] = byt_t(g, gammal, ny)
        return d
    return fn


for _uid in SERIE:
    globals()['u_' + _uid.replace('.', '_')] = serieuppgift(_uid)


def u_4_490(g):
    har(g, 'så att \\((2,5)+\\vec x=(7,1)\\)')
    # (2, 3) + x = (7, 1) fanns redan i 4.154 a. Nya tal och ett sammanhang.
    steg = [li(r'Det som redan har flugits plus det som återstår ger hela vägen', mt(r'(-2,\ 4)+\vec x=(7,\ 1)')),
            li(r'Lös ut \(\vec x\)', al(r'\vec x=(7,\ 1)-(-2,\ 4)', r'=(9,\ -3)'))]
    return enkel(steg, v(9, -3), 'Vilken vektor ska läggas till det som redan flugits för att det ska bli hela vägen?',
                 t=r'En drönare ska flyga till en landningsplats som ligger enligt vektorn \((7,\ 1)\) från starten. '
                   r'Hittills har den flugit \((-2,\ 4)\). Vilken vektor återstår?', rättSvar=[9, -3])


def u_4_491(g):
    har(g, 'så att \\((-3,4)+\\vec x=(0,-2)\\)')
    steg = [li(r'Dra \((-3,\ 4)\) från båda leden', al(r'\vec x=(0,\ -2)-(-3,\ 4)', r'=(3,\ -6)')),
            li('Kontroll', mt(r'(-3,\ 4)+(3,\ -6)=(0,\ -2)'))]
    return enkel(steg, v(3, -6))


def u_4_492(g):
    har(g, 'så att \\((1,-6)+\\vec x=(-4,-6)\\)')
    steg = [li('Teckna en vektorekvation', mt(r'(1,\ -6)+\vec x=(-4,\ -6)')),
            li(r'Lös ut \(\vec x\)', al(r'\vec x=(-4,\ -6)-(1,\ -6)', r'=(-5,\ 0)')),
            li('Tolka svaret', p('y-komponenten är 0, eftersom summan har samma y-komponent som (1, −6).'))]
    return enkel(steg, v(-5, 0), 'Jämför y-komponenterna först. Vad måste läggas till −6 för att det ska bli −6?',
                 t=r'Vilken vektor ska adderas till \((1,-6)\) för att summan ska bli \((-4,-6)\)?')


def u_4_577(g):
    har(g, 'Floden är 200 m bred.')
    a = [li('Välj riktningar', p(r'Öster är x-riktning och norr y-riktning. Båtens fart i vattnet ger '
                                 r'\(\vec v_\text{båt}=(0,\ 4)\) m/s och strömmen \(\vec v_\text{ström}=(3,\ 0)\) m/s.')),
         li('Hastigheten mot land är summan', al(r'\vec v=(0+3,\ 4+0)=(3,\ 4)', r'|\vec v|=\sqrt{3^2+4^2}=5\text{ m/s}'))]
    b = [li('Tiden för överfarten bestäms av rörelsen norrut', mt(r't=\frac{200}{4}=50\text{ s}')),
         li('Avdriften österut under den tiden', mt(r's=3\cdot50=150\text{ m}'))]
    return dict(s=delad([facit(a, '5 m/s'), facit(b, '150 m')]))


ANDRINGAR = andringar(globals())
lika(len(ANDRINGAR), 42)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
