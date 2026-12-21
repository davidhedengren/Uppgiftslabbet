r"""Kvalitetslyft fas 5, Ma1: rata_linjens_ekvation, första delen 2.07–2.165 (28 uppgifter, 2026-12-21).

De flesta facit saknade rubriker och var skrivna som löpande text med ”Steg 1:” och \Rightarrow-kedjor. Andra hade
samma mallrubrik (”Räta linjens ekvation: y = kx + m, där m är skärningen med y-axeln”, ”Sätt in x i linjens ekvation
och jämför med punktens y”) och delkort med samma ledtråd om formelbladet. Nu är alla facit steglistor enligt
agent/FACITMALL.md, med rubriker för just den uppgiften och regeln (k₁·k₂ = −1, Δy/Δx) i rubriken. Delkorten har
egna ledtrådar, och olikheter skrivs med \lt och \gt. Bokstäverna k, m, x och y i texterna är satta som matematik.
Svaren och figurerna är oförändrade; avläsningarna är kontrollerade mot figurerna.

Kör: python3 tools/bygg-fas5-ma1-rata-linjens-ekvation-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'rata_linjens_ekvation'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)


def mb(t):
    """Ensamma bokstäver k, m, x och y i löptext blir matematik; taggar, figurer och formler rörs inte."""
    return ''.join(b if BITAR.fullmatch(b) else re.sub(r'(?<![\w\\-])([kmxy])(?!\w)', r'\\(\1\\)', b)
                   for b in BITAR.split(t))


def texter(g, ledtrad=True):
    falt = ('t', 'spelIntro', 'ledtrad') if ledtrad else ('t', 'spelIntro')
    ut = {k: mb(g[k]) for k in falt if g.get(k) and mb(g[k]) != g[k]}
    if g.get('spelDelar'):
        ut['delar'] = [{'t': mb(d['t'])} if mb(d['t']) != d['t'] else {} for d in g['spelDelar']]
    return ut


def en(g, steg, svar, ledtrad=None):
    """Ett facit. Utan ny ledtråd behålls den gamla, med k, m, x och y som matematik."""
    return sla_ihop(enkel(steg, svar, ledtrad=ledtrad), texter(g, ledtrad is None))


def delar(g, *d):
    return sla_ihop(delf(g, *d), texter(g, False))


# ---------------------------------------------------------------- läs av k och m i en graf

def u_2_07(g):
    return en(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,1)\)', mt(r'm=1')),
        li(r'Från \((0,1)\) till \((1,3)\): ett steg åt höger och två steg uppåt', p('Riktningskoefficienten: ' + KFORMEL),
           mt(r'k=\dfrac{2}{1}=2')),
        li(r'Sätt in \(k\) och \(m\) i \(y=kx+m\)', mt(r'y=2x+1')),
    ], r'\(k=2\), \(m=1\) och \(y=2x+1\)',
        r'Läs först av var linjen skär \(y\)-axeln. Välj sedan två punkter i rutnätets hörn och beräkna '
        r'\(k=\dfrac{\Delta y}{\Delta x}\).')


def u_2_17(g):
    return en(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,3)\)', mt(r'm=3')),
        li(r'Från \((0,3)\) till \((1,5)\) ökar \(y\) med 2', mt(r'k=2')),
        li(r'Räta linjens ekvation \(y=kx+m\) med \(k=2\) och \(m=3\)', mt(r'f(x)=2x+3')),
    ], r'\(f(x)=2x+3\)')


def u_2_51(g):
    return delar(g, (
        [li(r'Linjen skär \(y\)-axeln i \((0,-3)\)', mt(r'm=-3'))],
        r'\(m=-3\)', r'Var skär linjen \(y\)-axeln?'), (
        [li(r'Linjen går genom \((0,-3)\) och \((2,1)\)', p('Riktningskoefficienten: ' + KFORMEL),
            mt(r'k=\dfrac{1-(-3)}{2-0}=\dfrac42=2'))],
        r'\(k=2\)', r'Välj två punkter där linjen går genom rutnätets hörn, till exempel den på \(y\)-axeln.'), (
        [li(r'Linjen skär \(y\)-axeln i \((0,-3)\) och stiger två rutor per steg åt höger', mt(r'm=-3'), mt(r'k=2')),
         li(r'Räta linjens ekvation \(y=kx+m\)', mt(r'y=2x-3')),
         li(r'Kontroll: linjen går genom \((5,7)\)', mt(r'2\cdot5-3=7'))],
        r'\(y=2x-3\)', r'Läs av både var linjen skär \(y\)-axeln och hur mycket den stiger per steg.'))


# ---------------------------------------------------------------- bestäm m med en punkt

def u_2_32(g):
    return delar(g, (
        [li(r'Sätt in \((4,11)\) i \(y=2x+m\)', mt(r'11=2\cdot4+m'), mt(r'm=3')),
         li(r'Nollstället: där \(y=0\)', mt(r'0=2x+3'), mt(r'2x=-3'), mt(r'x=-1{,}5'))],
        r'\(x=-1{,}5\)', r'Bestäm först \(m\) med punkten \((4,11)\). Nollstället är där \(y=0\).'), (
        [li(r'Sätt in \((-2,10)\) i \(y=-3x+m\)', mt(r'10=-3\cdot(-2)+m'), mt(r'10=6+m'), mt(r'm=4')),
         li(r'Sätt \(y=-2\) i \(y=-3x+4\)', mt(r'-2=-3x+4'), mt(r'3x=6'), mt(r'x=2'))],
        r'\(x=2\)', r'Tänk på att \(-3\cdot(-2)\) är positivt när du bestämmer \(m\).'), (
        [li(r'Sätt in \((6,-1)\) i \(y=0{,}5x+m\)', mt(r'-1=0{,}5\cdot6+m'), mt(r'-1=3+m'), mt(r'm=-4')),
         li(r'Sätt \(x=-4\) i \(y=0{,}5x-4\)', mt(r'y=0{,}5\cdot(-4)-4'), mt(r'y=-2-4=-6'))],
        r'\(y=-6\)', r'Bestäm \(m\) med \((6,-1)\) och sätt sedan in \(x=-4\).'))


def u_2_45(g):
    return en(g, [
        li('Skriv linjen med den givna riktningskoefficienten', mt(r'y=-\dfrac32x+m')),
        li(r'Sätt in \((4,-1)\)', mt(r'-1=-\dfrac32\cdot4+m'), mt(r'-1=-6+m'), mt(r'm=5')),
    ], r'\(y=-\frac32x+5\)')


def u_2_47(g):
    return en(g, [
        li(r'Punkten \((0,-4)\) ligger på \(y\)-axeln', p(r'Där skär linjen \(y\)-axeln.'), mt(r'm=-4')),
        li(r'Sätt in \(k=\frac12\) och \(m=-4\) i \(y=kx+m\)', mt(r'y=\dfrac12x-4')),
    ], r'\(y=\frac12x-4\)')


def u_2_49(g):
    return en(g, [
        li(r'Två punkter på linjen: \((6,0)\) och \((0,-3)\)', p('Riktningskoefficienten: ' + KFORMEL),
           mt(r'k=\dfrac{0-(-3)}{6-0}=\dfrac36=\dfrac12')),
        li(r'Skärningen med \(y\)-axeln ger \(m\)', mt(r'm=-3')),
        li(r'Kontroll: \((6,0)\) ligger på \(y=\frac12x-3\)', mt(r'\dfrac12\cdot6-3=0')),
    ], r'\(y=\frac12x-3\)',
        r'Du känner två punkter på linjen. Beräkna \(k=\dfrac{\Delta y}{\Delta x}\); skärningen med \(y\)-axeln ger '
        r'sedan \(m\).')


def u_2_124(g):
    return en(g, [
        li(r'Skriv \(y=-2x+m\)', p(r'\(k\) är given, så bara \(m\) saknas.')),
        li(r'Sätt in \((3,1)\)', mt(r'1=-2\cdot3+m'), mt(r'1=-6+m'), mt(r'm=7')),
    ], r'\(y=-2x+7\)')


def u_2_157(g):
    return en(g, [
        li(r'Skriv \(y=-1{,}5x+m\) och sätt in \((2,1)\)', mt(r'1=-1{,}5\cdot2+m'), mt(r'1=-3+m'), mt(r'm=4')),
        li(r'Kontroll: \((2,1)\) ligger på linjen', mt(r'-1{,}5\cdot2+4=1')),
    ], r'\(y=-1{,}5x+4\)')


def u_2_158(g):
    return en(g, [
        li(r'På \(y=-x+7\) är \(y=4\) när \(x=3\)', mt(r'y=-3+7=4'), p(r'Skärningspunkten är alltså \((3,4)\).')),
        li(r'Linjen \(y=2x+m\) går också genom \((3,4)\)', mt(r'4=2\cdot3+m'), mt(r'm=-2')),
    ], r'\(m=-2\) och skärningspunkten är \((3,4)\).')


# ---------------------------------------------------------------- k och m ur en formel

def u_2_117(g):
    return en(g, [
        li(r'Subtrahera \(2x\) från båda leden', mt(r'2x+y-2x=6-2x'), mt(r'y=-2x+6')),
        li(r'Jämför med \(y=kx+m\)', mt(r'k=-2'), mt(r'm=6')),
    ], r'\(y=-2x+6\), \(k=-2\) och \(m=6\)')


def u_2_123(g):
    return en(g, [
        li(r'Räta linjens ekvation \(y=kx+m\) med \(k=4\) och \(m=-3\)', mt(r'y=4x+(-3)'), mt(r'y=4x-3')),
    ], r'\(y=4x-3\)')


def u_2_125(g):
    return en(g, [
        li(r'Byt ordning på termerna i \(y=7-2x\)', mt(r'y=-2x+7'), p(r'Minustecknet följer med \(x\)-termen.')),
        li(r'Jämför med \(y=kx+m\)', mt(r'k=-2'), mt(r'm=7')),
    ], r'\(k=-2\) och \(m=7\)')


def u_2_161(g):
    return delar(g, (
        [li(r'Sätt in \(k=4\) och \(m=-1\) i \(y=kx+m\)', mt(r'y=4x+(-1)'), mt(r'y=4x-1'))],
        r'\(y=4x-1\)', r'Hur skriver du \(+(-1)\) enklare?'), (
        [li(r'\(k=-3\) står framför \(x\) och \(m=5\) sist', mt(r'y=-3x+5'))],
        r'\(y=-3x+5\)', r'Vilket tal ska stå framför \(x\)?'), (
        [li(r'Decimaltalet \(0{,}25\) står framför \(x\)', mt(r'y=0{,}25x+2'),
            p(r'Det kan också skrivas \(y=\dfrac x4+2\).'))],
        r'\(y=0{,}25x+2\)', r'Sätt in \(0{,}25\) och 2 på rätt platser i \(y=kx+m\).'))


def u_2_163(g):
    return en(g, [
        li('Parallella linjer har samma riktningskoefficient', mt(r'k=-0{,}75')),
        li(r'Linjen skär \(y\)-axeln vid 3', mt(r'm=3')),
    ], r'\(y=-0{,}75x+3\)')


# ---------------------------------------------------------------- skärning med axlarna och punkter på linjen

def u_2_119(g):
    return delar(g, (
        [li(r'Sätt \(x=0\) i \(y=5x+8\)', mt(r'y=5\cdot0+8=8'))],
        r'\((0,8)\)', r'På \(y\)-axeln är \(x=0\). Vad blir \(5x\) då?'), (
        [li(r'Sätt \(x=0\): termen \(-x\) blir noll', mt(r'y=-0-3=-3'))],
        r'\((0,-3)\)', r'Vilket tal i \(y=-x-3\) blir kvar när \(x=0\)?'), (
        [li(r'Sätt \(x=0\) i \(y=0{,}2x+6\)', mt(r'y=0{,}2\cdot0+6=6'), p(r'Skärningen är linjens \(m\)-värde.'))],
        r'\((0,6)\)', r'Skärningen med \(y\)-axeln är linjens \(m\)-värde. Skriv den som en punkt.'))


def u_2_121(g):
    return en(g, [
        li(r'På \(y\)-axeln är \(x=0\)', mt(r'y=4\cdot0-8=-8'), p(r'Punkten är \((0,-8)\).')),
        li(r'På \(x\)-axeln är \(y=0\)', mt(r'0=4x-8'), mt(r'4x=8'), mt(r'x=2'), p(r'Punkten är \((2,0)\).')),
    ], r'\((2,0)\) och \((0,-8)\)')


def u_2_33(g):
    return en(g, [
        li(r'Sätt in \(x=3\) i \(y=2x-5\)', mt(r'y=2\cdot3-5=1')),
        li(r'Linjen ger \(y=1\), precis som punkten', p('Värdena stämmer.')),
    ], 'Ja, punkten ligger på linjen.')


def u_2_159(g):
    return en(g, [
        li(r'Sätt in \(x=2\) och \(y=4\) i vänsterledet', mt(r'3\cdot2+4=10')),
        li('Vänsterledet blir 10, precis som högerledet', p('Likheten stämmer.')),
    ], 'Ja, punkten ligger på linjen.')


def u_2_165(g):
    return delar(g, (
        [li(r'Sätt in \(x=2\) i \(y=3x+1\)', mt(r'y=3\cdot2+1=7')),
         li(r'Linjen ger \(y=7\), samma som punkten')],
        'Ja', r'Vilket \(y\) ger linjen när \(x=2\)?'), (
        [li(r'Sätt in \(x=-1\) i \(y=-2x+3\)', mt(r'y=-2\cdot(-1)+3=5')),
         li(r'Linjen ger \(y=5\), samma som punkten')],
        'Ja', r'Var försiktig med tecknet när du räknar \(-2\cdot(-1)\).'), (
        [li(r'Sätt in \(x=4\) i \(y=x-4\)', mt(r'y=4-4=0')),
         li(r'Linjen ger \(y=0\), men punkten har \(y=1\)', p('Värdena är olika.'))],
        'Nej', r'Jämför linjens \(y\)-värde vid \(x=4\) med punktens \(y\)-koordinat.'))


# ---------------------------------------------------------------- parallella och vinkelräta linjer

def u_2_116(g):
    return en(g, [
        li(r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)', mt(r'0{,}5\cdot k=-1'), mt(r'k=\dfrac{-1}{0{,}5}=-2')),
        li(r'Sätt in \((3,1)\) i \(y=-2x+m\)', mt(r'1=-2\cdot3+m'), mt(r'1=-6+m'), mt(r'm=7')),
    ], r'\(y=-2x+7\)')


def u_2_122(g):
    return en(g, [
        li(r'Läs av \(k\) för \(L\): från \((0,-1)\) till \((2,3)\)', mt(r'k_L=\dfrac{3-(-1)}{2-0}=2')),
        li(r'Vinkelrät linje: \(k_1\cdot k_2=-1\)', mt(r'2\cdot k=-1'), mt(r'k=-0{,}5')),
        li(r'Sätt in \(P=(2,3)\) i \(y=-0{,}5x+m\)', mt(r'3=-0{,}5\cdot2+m'), mt(r'3=-1+m'), mt(r'm=4')),
    ], r'\(y=-0{,}5x+4\)')


def u_2_164(g):
    return en(g, [
        li(r'Läs av \(k\) för \(L\): från \((0,2)\) till \((4,0)\)', mt(r'k=\dfrac{0-2}{4-0}=-0{,}5')),
        li('Parallella linjer har samma riktningskoefficient', mt(r'y=-0{,}5x+m')),
        li(r'Sätt in \(P=(-2,-1)\)', mt(r'-1=-0{,}5\cdot(-2)+m'), mt(r'-1=1+m'), mt(r'm=-2')),
    ], r'\(y=-0{,}5x-2\)')


def u_2_160(g):
    return en(g, [
        li(r'Läs av \(k\) för \(L\): från \((0,0)\) till \((4,2)\)', mt(r'k_L=\dfrac24=\dfrac12')),
        li(r'Vinkelrät linje: \(k_1\cdot k_2=-1\)', mt(r'\dfrac12\cdot k=-1'), mt(r'k=-2'),
           p(r'\(M\) kan skrivas \(y=-2x+m\).')),
        li(r'Triangelns kateter är sträckorna till axelskärningarna',
           p(r'\(M\) skär \(y\)-axeln i \((0,m)\). På \(x\)-axeln är \(y=0\):'), mt(r'0=-2x+m'), mt(r'x=\dfrac m2')),
        li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\dfrac{|m|\cdot\left|\frac m2\right|}{2}=\dfrac{m^2}{4}')),
        li('Sätt arean lika med 16', mt(r'\dfrac{m^2}{4}=16'), mt(r'm^2=64'), p(r'\(m=8\) eller \(m=-8\).')),
    ], r'\(y=-2x+8\) eller \(y=-2x-8\)')


# ---------------------------------------------------------------- villkor och parametrar

def u_2_118(g):
    return en(g, [
        li(r'I skärningspunkten ger linjerna samma \(y\)', mt(r'kx=3x-4'), mt(r'4=3x-kx'), mt(r'4=(3-k)x'),
           mt(r'x=\dfrac{4}{3-k}')),
        li(r'\(x\) kan bara bli positivt om nämnaren är positiv',
           p(r'Täljaren 4 är positiv, så \(3-k\gt0\), alltså \(k\lt3\).')),
        li(r'Lös \(\dfrac{4}{3-k}\gt40\)', p(r'Multiplicera båda leden med det positiva talet \(3-k\).'),
           mt(r'4\gt40(3-k)'), mt(r'0{,}1\gt3-k'), mt(r'k\gt2{,}9')),
        li(r'Kontroll med \(k=2{,}95\)', mt(r'x=\dfrac{4}{0{,}05}=80'), p(r'80 är större än 40.')),
    ], r'\(2{,}9\lt k\lt3\)',
        r'Sätt linjernas \(y\)-uttryck lika och skriv skärningspunktens \(x\)-koordinat med hjälp av \(k\). Kravet är '
        r'inte bara att \(x\) är positivt utan att \(x\gt40\).')


def u_2_120(g):
    return en(g, [
        li(r'Riktningskoefficienten mellan \((2,5)\) och \((a+4,a)\): ' + KFORMEL,
           mt(r'k=\dfrac{a-5}{(a+4)-2}=\dfrac{a-5}{a+2}')),
        li('Sätt kvoten lika med 3', mt(r'\dfrac{a-5}{a+2}=3'), mt(r'a-5=3(a+2)'), mt(r'a-5=3a+6'), mt(r'-2a=11'),
           mt(r'a=-\dfrac{11}{2}')),
        li(r'Kontroll: punkterna har olika \(x\)-koordinater',
           p(r'Med \(a=-5{,}5\) är den första punkten \((-1{,}5;\,-5{,}5)\).'),
           mt(r'k=\dfrac{-5{,}5-5}{-1{,}5-2}=\dfrac{-10{,}5}{-3{,}5}=3')),
    ], r'\(a=-\frac{11}{2}\)')


def u_2_156(g):
    return en(g, [
        li(r'Skärningen med \(y\)-axeln: sätt \(x=0\)', mt(r'y=a+2')),
        li(r'Skärningen med \(x\)-axeln: sätt \(y=0\)', mt(r'(a-1)x+a+2=0'), mt(r'(a-1)x=-(a+2)'),
           mt(r'x=-\dfrac{a+2}{a-1}')),
        li(r'\(x\)-skärningen är dubbelt så stor som \(y\)-skärningen', mt(r'-\dfrac{a+2}{a-1}=2(a+2)'),
           p(r'\(y\)-skärningen är positiv, så \(a+2\neq0\). Dela båda leden med \(a+2\).'),
           mt(r'-\dfrac{1}{a-1}=2'), mt(r'-1=2(a-1)'), mt(r'a-1=-0{,}5'), mt(r'a=0{,}5')),
        li(r'Linjens ekvation med \(a=0{,}5\)', mt(r'y=(0{,}5-1)x+0{,}5+2'), mt(r'y=-0{,}5x+2{,}5')),
        li('Kontroll: båda skärningarna är positiva',
           p(r'Skärningarna är \((5,0)\) och \((0;\,2{,}5)\), och \(5=2\cdot2{,}5\).')),
    ], r'\(a=0{,}5\) och \(y=-0{,}5x+2{,}5\)',
        r'Bestäm skärningarna med axlarna med hjälp av \(a\). Glöm inte att villkoret ”positiva koordinataxlar” '
        r'begränsar vilka värden på \(a\) som går att använda.')


def u_2_162(g):
    return en(g, [
        li('Skärningarna med axlarna', p(r'\(y\)-axeln: \((0,m)\). På \(x\)-axeln är \(y=0\):'), mt(r'0=kx+m'),
           mt(r'x=-\dfrac mk')),
        li('Båda skärningarna ligger på positiva axelhalvor',
           p(r'\(m\gt0\) och \(-\dfrac mk\gt0\), så \(k\lt0\).')),
        li(r'\(y\)-skärningen ligger dubbelt så långt från origo', mt(r'm=2\cdot\left(-\dfrac mk\right)'),
           p(r'Dela med \(m\), som inte är 0:'), mt(r'1=-\dfrac2k'), mt(r'k=-2')),
        li(r'Sätt in \((2,5)\) i \(y=-2x+m\)', mt(r'5=-2\cdot2+m'), mt(r'm=9')),
        li(r'Kontroll: skärningarna är \((0,9)\) och \((4{,}5;\,0)\)', p('9 är dubbelt så mycket som 4,5.')),
    ], r'\(y=-2x+9\)',
        r'Skriv skärningen med \(x\)-axeln med hjälp av \(k\) och \(m\). Gör sedan om avståndsvillkoret till en '
        r'ekvation, och använd punkten \((2,5)\) sist.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
