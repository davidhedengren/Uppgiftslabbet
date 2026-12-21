r"""Kvalitetslyft fas 5, Ma2c: bestamma_linjara_funktioner, andra delen 1.1061–1.1075 och 1.1142–1.1152
(26 uppgifter, 2026-12-21).

1.1063, 1.1067 och 1.1069–1.1075 saknade rubriker. Flera facit hade ⇒-kedjor, och rubriker hade bokstäver som
vanlig text (”Sätt in punkten (2, −3) för att få m”). Rubriker som bara beskrev steget (”Riktningskoefficienten ur de
två punkterna”) har formeln. Ledtrådarna har formlerna skrivna som matematik. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-bestamma-linjara-funktioner-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'bestamma_linjara_funktioner'
K = r'Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
LT_TVA = r'Beräkna först \(k=\dfrac{\Delta y}{\Delta x}\). Sätt sedan in en av punkterna för att få \(m\).'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def m_ur(punkt, k_txt, ekv, m_varde):
    """Steget där en punkt sätts in i y = kx + m."""
    return li(rf'Sätt in punkten \({punkt}\) i \(y={k_txt}x+m\)', mt(ekv), mt(rf'm={m_varde}'))


# ---------------------------------------------------------------- 1.1061–1.1075

def u_1_1061(g):
    return en([li(K, mt(r'k=\dfrac{10-4}{3-1}=\dfrac62=3')), m_ur(r'(1,\ 4)', '3', r'4=3\cdot1+m', '1')],
              r'\(y=3x+1\)', LT_TVA)


def u_1_1062(g):
    return en([li(K, mt(r'k=\dfrac{13-5}{6-2}=\dfrac84=2'))], r'\(k=2\)',
              r'Hur mycket ändras \(y\) när \(x\) ändras från 2 till 6?')


def u_1_1063(g):
    return en([li(K, mt(r'k=\dfrac{9-1}{2-(-2)}=\dfrac84=2')), m_ur(r'(2,\ 9)', '2', r'9=2\cdot2+m', '5')],
              r'\(y=2x+5\)', LT_TVA)


def u_1_1064(g):
    return en([li(r'\(f(0)\) är \(m\)-värdet', mt(r'm=-2')),
               li(K, p(r'Punkterna är \((0,\ -2)\) och \((3,\ 10)\).'), mt(r'k=\dfrac{10-(-2)}{3-0}=\dfrac{12}{3}=4'))],
              r'\(f(x)=4x-2\)', r'\(f(0)\) är linjens \(m\)-värde.')


def u_1_1065(g):
    return en([m_ur(r'(1,\ 2)', '-3', r'2=-3\cdot1+m', '5')], r'\(y=-3x+5\)')


def u_1_1066(g):
    return en([li(r'Parallella linjer har samma \(k\)', p(r'\(y=5x-1\) har \(k=5\).'), mt(r'k=5')),
               li(r'Skärningen med \(y\)-axeln ger \(m\)', mt(r'm=4'))],
              r'\(y=5x+4\)')


def u_1_1067(g):
    return en([li('Priset per km är lutningen', p(r'Resorna ger punkterna \((5,\ 170)\) och \((12,\ 310)\).'),
                  mt(r'k=\dfrac{310-170}{12-5}=\dfrac{140}{7}=20\ \text{kr/km}')),
               li(r'Startavgiften är \(m\) i \(y=20x+m\)', mt(r'170=20\cdot5+m'), mt(r'm=70'))],
              '70 kr', r'Bestäm först priset per km. Startavgiften är \(m\)-värdet.')


def u_1_1068(g):
    return en([li(K, mt(r'k=\dfrac{24-14}{8-3}=\dfrac{10}{5}=2\ \text{cm per dag}')),
               li(r'Höjden vid dag 0 är \(m\) i \(y=2x+m\)', mt(r'14=2\cdot3+m'), mt(r'm=8'))],
              '8 cm')


def u_1_1069(g):
    return en([li('Temperaturändringen per meter', mt(r'k=\dfrac{6-12}{1500-500}=\dfrac{-6}{1000}'),
                  mt(r'=-0{,}006\ ^\circ\text{C/m}')),
               li('Från 1500 m till 2000 m är det 500 m till', mt(r'6+500\cdot(-0{,}006)=6-3=3'))],
              '3 °C')


def u_1_1070(g):
    return en([li(K, mt(r'k=\dfrac{4-2}{4-0}=\dfrac24=0{,}5')),
               li(r'Punkten \((0,\ 2)\) ligger på \(y\)-axeln', mt(r'm=2'))],
              r'\(y=0{,}5x+2\)', r'Beräkna först \(k\). En av punkterna ligger på \(y\)-axeln.')


def u_1_1071(g):
    return en([li(K, p(r'Punkterna är \((1,\ 7)\) och \((4,\ 1)\).'), mt(r'k=\dfrac{1-7}{4-1}=\dfrac{-6}{3}=-2')),
               m_ur(r'(1,\ 7)', '-2', r'7=-2\cdot1+m', '9')],
              r'\(f(x)=-2x+9\)')


def u_1_1072(g):
    return en([li(r'Sätt in båda punkterna i \(y=2x+1\)', mt(r'2\cdot1+1=3'), mt(r'2\cdot2+1=5'),
                  p('Båda punkterna ligger på linjen.'))],
              r'\(y=2x+1\)')


def u_1_1073(g):
    return en([li('Läs av punkterna i figuren', p(r'\(A=(-3,\ 5)\) och \(B=(3,\ 1)\).')),
               li(K, mt(r'k=\dfrac{1-5}{3-(-3)}=\dfrac{-4}{6}=-\dfrac23')),
               li(r'Sätt in punkten \(B\) i \(y=-\frac23x+m\)', mt(r'1=-\dfrac23\cdot3+m'), mt(r'1=-2+m'),
                  mt(r'm=3'))],
              r'\(y=-\dfrac23x+3\)', r'Läs av punkternas koordinater. Beräkna sedan \(k\) och \(m\).')


def u_1_1074(g):
    return en([li(K, p('Priset per besök är lutningen. Den fasta avgiften påverkar inte skillnaden.'),
                  mt(r'k=\dfrac{1\,100-560}{10-4}=\dfrac{540}{6}=90'))],
              '90 kr per besök')


def u_1_1075(g):
    return en([li(r'Linjen går genom origo, så \(m=0\)', p(r'Ekvationen har formen \(y=kx\).')),
               li(r'Sätt in punkten \((4,\ 10)\) i \(y=kx\)', mt(r'10=4k'), mt(r'k=\dfrac{10}{4}=2{,}5'))],
              r'\(y=2{,}5x\)', r'En linje genom origo har formen \(y=kx\).')


# ---------------------------------------------------------------- 1.1142–1.1152

def u_1_1142(g):
    return en([li(K, mt(r'k=\dfrac{-3-6}{2-(-4)}=\dfrac{-9}{6}=-1{,}5')),
               m_ur(r'(2,\ -3)', r'-1{,}5', r'-3=-1{,}5\cdot2+m', '0'),
               li(r'\(m=0\), så linjen går genom origo', mt(r'y=-1{,}5x'))],
              r'\(y=-1{,}5x\)', LT_TVA)


def u_1_1143(g):
    return en([li('Parallella linjer har samma riktningskoefficient', mt(r'k=-2')),
               m_ur(r'(3,\ 2)', '-2', r'2=-2\cdot3+m', '8')],
              r'\(y=-2x+8\)', r'Parallella linjer har samma \(k\).')


def u_1_1144(g):
    return en(
        [li('Höjdökningen per våning', p('Från våning 2 till våning 6 ökar höjden från 7 m till 19 m.'),
            mt(r'k=\dfrac{19-7}{6-2}=\dfrac{12}{4}=3'), p('Höjden ökar med 3 m per våning.')),
         li('Från våning 6 till våning 10 är det fyra våningar till', mt(r'19+4\cdot3=31'))],
        '31 m')


def u_1_1145(g):
    return en([li(r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)', mt(r'0{,}5\cdot k=-1'), mt(r'k=-2')),
               m_ur(r'(1,\ 4)', '-2', r'4=-2\cdot1+m', '6')],
              r'\(y=-2x+6\)')


def u_1_1146(g):
    return en([li('Priset per GB är lutningen', mt(r'k=\dfrac{359-279}{20-12}=\dfrac{80}{8}=10\ \text{kr/GB}')),
               li(r'Den fasta avgiften är \(m\) i \(y=10x+m\)', mt(r'279=10\cdot12+m'), mt(r'm=159'))],
              '159 kr', r'Bestäm priset per GB först. Den fasta avgiften är \(m\).')


def u_1_1147(g):
    return en([li(r'Skärningen med \(x\)-axeln är punkten \((-6,\ 0)\)',
                  p(r'Linjen går genom \((-6,\ 0)\) och \((1,\ 7)\).')),
               li(K, mt(r'k=\dfrac{7-0}{1-(-6)}=\dfrac77=1')),
               m_ur(r'(1,\ 7)', '', r'7=1+m', '6')],
              r'\(y=x+6\)', r'Skärningen med \(x\)-axeln är punkten \((-6,\ 0)\).')


def u_1_1148(g):
    return en([li(K, p(r'Punkterna är \((2,\ 5)\) och \((6,\ -3)\).'), mt(r'k=\dfrac{-3-5}{6-2}=-2')),
               m_ur(r'(2,\ 5)', '-2', r'5=-2\cdot2+m', '9'),
               li(r'Skärningspunkten: \(f(x)\) och \(-x\) har samma värde', mt(r'-2x+9=-x')),
               li(r'Addera \(2x\) till båda leden', mt(r'9=x'))],
              r'\(x=9\)', r'Bestäm \(f(x)\) först. Lös sedan \(f(x)=-x\).')


def u_1_1149(g):
    return en([li(r'Parallell betyder samma \(k\) som linjen genom \((0,\ 0)\) och \((3,\ 6)\)',
                  mt(r'k=\dfrac{6-0}{3-0}=2')),
               m_ur(r'(2,\ 5)', '2', r'5=2\cdot2+m', '1'),
               li(r'Sätt in \(x=-1\) i \(y=2x+1\)', mt(r'y=2\cdot(-1)+1=-1'))],
              r'\(y=-1\)', r'Bestäm \(k\) ur den andra linjen och \(m\) ur punkten \((2,\ 5)\).')


def u_1_1150(g):
    return en([li('Temperaturen stiger 14 grader på 3,5 timmar', mt(r'k=\dfrac{9-(-5)}{3{,}5}=\dfrac{14}{3{,}5}=4'),
                  p(r'Temperaturen ökar med 4 °C per timme från \(-5\) °C.')),
               li(r'Noll grader: lös \(-5+4t=0\)', mt(r'4t=5'), mt(r't=1{,}25'))],
              '1,25 timmar, alltså klockan 09.15')


def u_1_1151(g):
    return en([li(r'Det första villkoret ger en ekvation i \(k\) och \(m\)', mt(r'(k+m)+(2k+m)=10'),
                  mt(r'3k+2m=10')),
               li(r'Det andra villkoret ger \(m\) uttryckt i \(k\)', mt(r'4k+m=15'), mt(r'm=15-4k')),
               li(r'Sätt in \(m=15-4k\) i den första ekvationen', mt(r'3k+2(15-4k)=10'), mt(r'30-5k=10'),
                  mt(r'k=4'), p(r'Då är \(m=15-16=-1\).'))],
              r'\(f(x)=4x-1\)', r'Ställ upp två ekvationer med \(k\) och \(m\).')


def u_1_1152(g):
    return en([li(r'Kostnaden för \(x\) besök är lika på båda gymmen', mt(r'300+20x=50x')),
               li(r'Subtrahera \(20x\) och dela med 30', mt(r'300=30x'), mt(r'x=10'))],
              '10 besök', r'Skriv kostnaden för \(x\) besök på båda gymmen.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
