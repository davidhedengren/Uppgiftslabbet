r"""Kvalitetslyft fas 5, Ma1: rata_linjens_ekvation, andra delen 2.176–2.485 (33 uppgifter, 2026-12-21).

Som i första delen var de flesta facit löpande text (”Steg 1:”, ”Nyckelidé:”, ”Metod:”) med \Rightarrow-kedjor, och
flera saknade svarsrad (2.182, 2.208). Mallrubriken ”Räta linjens ekvation: y = kx + m, där m är skärningen med
y-axeln” och ledtråden om formelbladet i 2.179 är ersatta. Nu är alla facit steglistor enligt agent/FACITMALL.md med
regeln i rubriken. 2.212 leder till en andragradsekvation, som nu löses grafiskt med pq-formeln som alternativ
(geogebra: true). 2.421 nämnde parallella linjer i en uppgift om vinkelräta linjer, och 2.422 skrev (-0,5) med
komma som decimaltecken utan klamrar. Punkter i texten i 2.480–2.485 är satta som matematik, liksom k, m, x och y.
Svaren och figurerna är oförändrade; avläsningarna är kontrollerade mot figurerna.

Kör: python3 tools/bygg-fas5-ma1-rata-linjens-ekvation-b-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, Plot  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'rata_linjens_ekvation'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'
K2P = r'\(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
VINKEL = r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
PUNKT = re.compile(r'\((−?\d+), (−?\d+)\)')


def mb(t):
    """Punkter som (−2, 5) och ensamma bokstäver k, m, x och y i löptext blir matematik."""
    def text(b):
        b = PUNKT.sub(lambda m: r'\(({},{})\)'.format(m[1].replace('−', '-'), m[2].replace('−', '-')), b)
        return ''.join(c if BITAR.fullmatch(c) else re.sub(r'(?<![\w\\-])([kmxy])(?!\w)', r'\\(\1\\)', c)
                       for c in BITAR.split(b))
    return ''.join(b if BITAR.fullmatch(b) else text(b) for b in BITAR.split(t))


def texter(g, ledtrad=True):
    falt = ('t', 'spelIntro', 'ledtrad') if ledtrad else ('t', 'spelIntro')
    ut = {k: mb(g[k]) for k in falt if g.get(k) and mb(g[k]) != g[k]}
    if g.get('spelDelar'):
        ut['delar'] = [{'t': mb(d['t'])} if mb(d['t']) != d['t'] else {} for d in g['spelDelar']]
    return ut


def en(g, steg, svar, ledtrad=None, **ovr):
    return sla_ihop(enkel(steg, svar, ledtrad=ledtrad, **ovr), texter(g, ledtrad is None))


def delar(g, *d, ledtrad=None):
    ut = sla_ihop(delf(g, *d), texter(g, ledtrad is None and not g.get('spelDelar')))
    if ledtrad is not None:
        ut['ledtrad'] = p(ledtrad)
    return ut


# ---------------------------------------------------------------- läs av linjer i en graf

def u_2_177(g):
    return en(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,-1)\)', mt(r'm=-1')),
        li(r'Från \((0,-1)\) till \((2,0)\): två steg åt höger och ett steg uppåt', p('Riktningskoefficienten: ' + KFORMEL),
           mt(r'k=\dfrac{0-(-1)}{2-0}=\dfrac12=0{,}5')),
        li(r'Sätt in \(k\) och \(m\) i \(y=kx+m\)', mt(r'y=0{,}5x-1')),
    ], r'\(k=0{,}5\), \(m=-1\) och \(y=0{,}5x-1\)',
        r'Läs av var linjen skär \(y\)-axeln. Följ sedan linjen till nästa punkt där den går genom ett rutkryss.')


def u_2_206(g):
    return en(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,2)\)', mt(r'm=2')),
        li(r'Från \((0,2)\) till \((2,0)\): två steg åt höger och två steg nedåt', p('Riktningskoefficienten: ' + KFORMEL),
           mt(r'k=\dfrac{-2}{2}=-1')),
        li(r'Sätt in \(k\) och \(m\) i \(y=kx+m\)', mt(r'y=-1x+2'), mt(r'y=-x+2')),
    ], r'\(k=-1\), \(m=2\) och \(y=-x+2\)',
        r'Läs av \(m\) där linjen skär \(y\)-axeln. Var skär linjen \(x\)-axeln? Använd de två punkterna för \(k\).')


def u_2_209(g):
    return en(g, [
        li('Båda linjerna stiger en ruta för varje steg åt höger', mt(r'k=1'), p('Linjerna är parallella.')),
        li(r'\(A\) skär \(y\)-axeln i \((0,2)\)', mt(r'y=x+2')),
        li(r'\(B\) skär \(y\)-axeln i \((0,-2)\)', mt(r'y=x-2')),
    ], r'\(A\): \(k=1\), \(m=2\) och \(y=x+2\). \(B\): \(k=1\), \(m=-2\) och \(y=x-2\).')


def u_2_210(g):
    return delar(g, (
        [li(r'\(A\) skär \(y\)-axeln i \((0,1)\) och stiger en ruta per steg', mt(r'y=x+1')),
         li(r'\(B\) skär \(y\)-axeln i \((0,4)\) och \(x\)-axeln i \((2,0)\)', mt(r'k=\dfrac{0-4}{2-0}=-2'),
            mt(r'y=-2x+4'))],
        r'\(A\): \(y=x+1\) och \(B\): \(y=-2x+4\)',
        r'Läs av var varje linje skär \(y\)-axeln och hur mycket den ändras per steg åt höger.'), (
        [li(r'I skärningspunkten är \(y\)-värdena lika', mt(r'x+1=-2x+4'), mt(r'3x=3'), mt(r'x=1')),
         li(r'Sätt in \(x=1\) i \(y=x+1\)', mt(r'y=1+1=2')),
         li(r'Kontroll i grafen: linjerna korsar varandra i \((1,2)\)')],
        r'\((1,2)\)', r'Sätt linjernas \(y\)-uttryck lika och lös ut \(x\).'))


def u_2_211(g):
    return en(g, [
        li(r'Linjen är vågrät: \(y\) ändras inte när \(x\) ändras', mt(r'k=0')),
        li(r'Linjen skär \(y\)-axeln i \((0,3)\)', mt(r'm=3')),
        li(r'\(y=0\cdot x+3\) förenklas', mt(r'y=3')),
    ], r'\(k=0\), \(m=3\) och \(y=3\)')


def u_2_185(g):
    return en(g, [
        li(r'Läs av \(L\): den skär \(y\)-axeln i \((0,2)\) och \(x\)-axeln i \((2,0)\)', mt(r'k=\dfrac{0-2}{2-0}=-1'),
           mt(r'y=-x+2')),
        li(r'Skärningen ska ligga på \(x\)-axeln',
           p(r'\(L\) skär \(x\)-axeln bara i \((2,0)\). Därför måste också \(M_a\) gå genom \((2,0)\).')),
        li(r'Sätt in \(x=2\) i \(M_a\)', mt(r'y=(a-1)\cdot2+3-2a'), mt(r'y=2a-2+3-2a=1'),
           p(r'\(M_a\) har alltid \(y=1\) när \(x=2\), så \((2,0)\) ligger aldrig på \(M_a\).')),
        li(r'Parallella linjer när \(a-1=-1\)',
           p(r'Med \(a=0\) blir \(M_0\) linjen \(y=-x+3\). Den är parallell med \(L\) och skär den inte alls.')),
    ], r'Det finns inget sådant värde på \(a\). När \(a=0\) är linjerna parallella.')


# ---------------------------------------------------------------- k och m ur formel och text

def u_2_179(g):
    return delar(g, (
        [li(r'Jämför \(y=3x-5\) med \(y=kx+m\)', mt(r'k=3'), mt(r'm=-5'))],
        r'\(k=3\) och \(m=-5\)', r'Minustecknet framför 5 hör till \(m\).'), (
        [li(r'\(-2\) står framför \(x\) och 7 står för sig', mt(r'k=-2'), mt(r'm=7'))],
        r'\(k=-2\) och \(m=7\)', r'Vilket tecken har talet framför \(x\)?'), (
        [li(r'Decimaltalet står framför \(x\), och \(-4\) står för sig', mt(r'k=0{,}5'), mt(r'm=-4'))],
        r'\(k=0{,}5\) och \(m=-4\)', r'\(k\) kan vara ett decimaltal. Vilket tal står utan \(x\)?'))


def u_2_183(g):
    return en(g, [
        li(r'\(y\) ökar med 6 när \(x\) ökar med 2: ' + KFORMEL, mt(r'k=\dfrac62=3')),
        li(r'Linjen skär \(y\)-axeln vid \(-4\)', mt(r'm=-4')),
    ], r'\(y=3x-4\)',
        r'Beräkna först \(k=\dfrac{\Delta y}{\Delta x}\). Skärningen med \(y\)-axeln ger sedan \(m\) direkt.')


def u_2_447(g):
    return en(g, [
        li(r'Punkten \((0,-2)\) ligger på \(y\)-axeln', mt(r'm=-2')),
        li(r'\(y\) ökar med 4 när \(x\) ökar med 1', mt(r'k=4'), mt(r'y=4x-2')),
        li(r'Skärningen med \(x\)-axeln: sätt \(y=0\)', mt(r'4x-2=0'), mt(r'4x=2'), mt(r'x=0{,}5')),
    ], r'\(y=4x-2\). Linjen skär \(x\)-axeln i \((0{,}5;\,0)\).',
        r'Punkten \((0,-2)\) ger konstanttermen. Sätt sedan \(y=0\) för att hitta skärningen med \(x\)-axeln.')


def u_2_480(g):
    return en(g, [
        li(r'Från \((1,3)\) till \((4,9)\): ' + K2P, mt(r'k=\dfrac{9-3}{4-1}=\dfrac63=2')),
    ], r'\(k=2\)', r'Hur mycket ökar \(y\) från \((1,3)\) till \((4,9)\), och hur mycket ökar \(x\)?')


def u_2_481(g):
    return en(g, [
        li(r'Från \((-2,5)\) till \((2,-3)\): ' + K2P, mt(r'k=\dfrac{-3-5}{2-(-2)}=\dfrac{-8}{4}=-2'),
           p('Linjen lutar nedåt.')),
    ], r'\(k=-2\)', r'\(y\) minskar mellan punkterna. Vilket tecken får \(k\)?')


def u_2_482(g):
    return en(g, [
        li(r'Från \((0,-1)\) till \((6,2)\): ' + K2P, mt(r'k=\dfrac{2-(-1)}{6-0}=\dfrac36=0{,}5')),
    ], r'\(k=0{,}5\)', r'Tänk på att \(2-(-1)=3\).')


def u_2_483(g):
    return en(g, [
        li(r'Sätt in \((2,5)\) i \(y=3x+m\)', mt(r'5=3\cdot2+m'), mt(r'5=6+m'), mt(r'm=-1')),
    ], r'\(m=-1\)', r'Sätt in \(k=3\), \(x=2\) och \(y=5\) i \(y=kx+m\).')


def u_2_484(g):
    return en(g, [
        li(r'Sätt in \((1,4)\) i \(y=-2x+m\)', mt(r'4=-2\cdot1+m'), mt(r'4=-2+m'), mt(r'm=6')),
    ], r'\(m=6\)', r'Vad blir \(-2\cdot1\)? Lös sedan ut \(m\).')


def u_2_485(g):
    return en(g, [
        li(r'Sätt in \((4,1)\) i \(y=0{,}5x+m\)', mt(r'1=0{,}5\cdot4+m'), mt(r'1=2+m'), mt(r'm=-1')),
        li(r'Kontroll: \((4,1)\) ligger på \(y=0{,}5x-1\)', mt(r'0{,}5\cdot4-1=1')),
    ], r'\(m=-1\)', r'Vad blir \(0{,}5\cdot4\)? Vilket \(m\) gör då att \(y\) blir 1?')


def u_2_215(g):
    return en(g, [
        li(r'Sätt in \((2,17)\) i \(y=5x+m\)', mt(r'17=5\cdot2+m'), mt(r'17=10+m'), mt(r'm=7')),
    ], r'\(m=7\)')


# ---------------------------------------------------------------- skärningspunkter

def u_2_176(g):
    return en(g, [
        li(r'En skärningspunkt på \(y\)-axeln har \(x=0\)', mt(r'y=-3\cdot0+4=4'),
           p(r'Punkten \((0,4)\) ska ligga på båda linjerna. På \(y=kx+m\) ger \(x=0\) att \(y=m\).'), mt(r'm=4')),
        li('Exakt en skärningspunkt: linjerna får inte ha samma lutning',
           p(r'Med \(k=-3\) blir linjerna samma linje \(y=-3x+4\). Alla andra värden på \(k\) ger exakt en '
             'skärningspunkt.')),
    ], r'\(m=4\) och \(k\neq-3\)')


def u_2_178(g):
    return en(g, [
        li(r'I skärningspunkten är \(y\)-värdena lika', mt(r'2x-5=-x+7'), mt(r'3x=12'), mt(r'x=4')),
        li(r'Sätt in \(x=4\) i \(y=2x-5\)', mt(r'y=2\cdot4-5=3')),
        li(r'Kontroll i \(y=-x+7\)', mt(r'y=-4+7=3')),
    ], r'\((4,3)\)', r'I skärningspunkten har linjerna samma \(y\)-värde. Vilken ekvation ger det?')


LA_GAMMAL = r'<p>\[L_a:\quad y=(a+1)x-2\qquad M_a:\quad y=(3-a)x-10\]</p>'
LA_NY = r'<p>\[L_a\colon\ y=(a+1)x-2\]</p><p>\[M_a\colon\ y=(3-a)x-10\]</p>'


def u_2_214(g):
    assert g['t'].count(LA_GAMMAL) == 1
    return dict(_u_2_214(g), t=g['t'].replace(LA_GAMMAL, LA_NY))


def _u_2_214(g):
    return en(g, [
        li(r'I skärningspunkten är \(y\)-värdena lika', mt(r'(a+1)x-2=(3-a)x-10'), mt(r'(a+1)x-(3-a)x=-8'),
           mt(r'(2a-2)x=-8'), mt(r'x=\dfrac{-8}{2a-2}=\dfrac{4}{1-a}')),
        li(r'\(a=1\) ger parallella linjer', p('Då har båda linjerna riktningskoefficienten 2 och skär inte varandra.')),
        li(r'\(x\gt0\) kräver att nämnaren är positiv', mt(r'1-a\gt0'), mt(r'a\lt1')),
        li(r'Sätt in \(x\) i \(L_a\)', mt(r'y=(a+1)\cdot\dfrac{4}{1-a}-2'), mt(r'y=\dfrac{4(a+1)-2(1-a)}{1-a}'),
           mt(r'y=\dfrac{6a+2}{1-a}')),
        li(r'\(y\gt0\) när nämnaren är positiv', mt(r'6a+2\gt0'), mt(r'a\gt-\dfrac13')),
        li(r'Kontroll med \(a=0\)', p(r'Linjerna \(y=x-2\) och \(y=3x-10\) skär varandra i \((4,2)\), i första kvadranten.')),
    ], r'\(-\frac13\lt a\lt1\)',
        r'Bestäm skärningspunktens \(x\)- och \(y\)-koordinat med hjälp av \(a\). Båda ska vara större än 0. '
        r'Undersök också när linjerna är parallella.')


def u_2_208(g):
    return delar(g, (
        [li(r'I skärningspunkten är \(y\)-värdena lika', mt(r'ax+4=(a-2)x+10'), mt(r'ax+4=ax-2x+10')),
         li(r'Termerna \(ax\) tar ut varandra', mt(r'4=-2x+10'),
            p(r'Ekvationen innehåller inte längre \(a\), så \(x\) blir detsamma för alla \(a\).'))],
        r'\(x\)-koordinaten beror inte på \(a\).'), (
        [li(r'Lös \(4=-2x+10\)', mt(r'2x=6'), mt(r'x=3'))],
        r'\(x=3\)'), (
        [li(r'På \(L_a\) är \(y=3a+4\) när \(x=3\)', mt(r'y=a\cdot3+4=3a+4')),
         li(r'På \(y=5x-2\) är \(y=13\) när \(x=3\)', mt(r'y=5\cdot3-2=13')),
         li(r'Sätt \(y\)-värdena lika', mt(r'3a+4=13'), mt(r'3a=9'), mt(r'a=3')),
         li(r'Kontroll: \(M_3\) ger samma punkt', mt(r'y=(3-2)\cdot3+10=13'))],
        r'\(a=3\)'),
        ledtrad=r'Sätt linjernas uttryck lika. Vad händer med termerna som innehåller \(a\) när du samlar dem?')


# ---------------------------------------------------------------- parallella och vinkelräta linjer

def u_2_180(g):
    return delar(g, (
        [li(r'Lös ut \(y\) ur \(3x-2y=6\)', mt(r'2y=3x-6'), mt(r'y=\dfrac32x-3'))],
        r'\(k=\frac32\)', r'Lös ut \(y\). Vilket tal står då framför \(x\)?'), (
        [li(r'Den givna linjen på formen \(y=kx+m\)', mt(r'2y=3x-6'), mt(r'y=\dfrac32x-3')),
         li(VINKEL, mt(r'\dfrac32\cdot k_2=-1'), mt(r'k_2=-\dfrac23'))],
        r'\(k_2=-\frac23\)', 'Vilket samband gäller mellan riktningskoefficienterna för två vinkelräta linjer?'), (
        [li(r'Den givna linjen på formen \(y=kx+m\)', mt(r'2y=3x-6'), mt(r'y=\dfrac32x-3')),
         li('Parallella linjer har samma riktningskoefficient', mt(r'y=\dfrac32x+m')),
         li(r'\(m=-3\) ger tillbaka den givna linjen', p(r'Därför får \(m\) vara vilket tal som helst utom \(-3\).'))],
        r'\(y=\frac32x+m\), där \(m\neq-3\)', r'Vilket \(m\)-värde skulle ge precis den givna linjen?'))


def u_2_181(g):
    return en(g, [
        li('Parallella linjer har samma riktningskoefficient', mt(r'k=3')),
        li(r'Linjen skär \(y\)-axeln vid 5', mt(r'm=5')),
    ], r'\(y=3x+5\)')


def u_2_184(g):
    return en(g, [
        li(r'Lös ut \(y\) ur \(6x+3y=12\)', mt(r'3y=-6x+12'), mt(r'y=-2x+4')),
        li('Parallella linjer har samma riktningskoefficient', mt(r'k=-2')),
        li('Linjen går genom origo', mt(r'm=0')),
    ], r'\(y=-2x\)')


def u_2_207(g):
    return en(g, [
        li(r'Lös ut \(y\) ur \(4x-2y=8\)', mt(r'-2y=-4x+8'), mt(r'y=2x-4')),
        li('Parallella linjer har samma riktningskoefficient', mt(r'y=2x+m')),
        li(r'Sätt in \((3,7)\)', mt(r'7=2\cdot3+m'), mt(r'm=1')),
    ], r'\(y=2x+1\)')


def u_2_213(g):
    return delar(g, (
        [li('Parallella linjer har samma riktningskoefficient', mt(r'y=-2x+m')),
         li(r'Sätt in \((3,-4)\)', mt(r'-4=-2\cdot3+m'), mt(r'-4=-6+m'), mt(r'm=2'))],
        r'\(y=-2x+2\)', r'Vilket \(k\) har en linje som är parallell med \(y=-2x+5\)?'), (
        [li(r'\(L\) har ekvationen \(y=-2x+2\)', p(r'Samma lutning som \(y=-2x+5\) och genom \((3,-4)\).')),
         li(r'På \(x\)-axeln är \(y=0\)', mt(r'0=-2x+2'), mt(r'2x=2'), mt(r'x=1'))],
        r'\(L\) skär \(x\)-axeln i \((1,0)\).', r'Sätt \(y=0\) i ekvationen för \(L\).'), (
        [li(r'\(y=-2x+5\) skär \(y\)-axeln i \((0,5)\)'),
         li(r'\(L\colon y=-2x+2\) skär \(y\)-axeln i \((0,2)\)', mt(r'5-2=3'))],
        r'\(L\) skär \(y\)-axeln 3 enheter längre ned än \(y=-2x+5\).', r'Jämför \(m\)-värdena för de två linjerna.'))


def u_2_456(g):
    return en(g, [
        li('Parallella linjer har samma riktningskoefficient', mt(r'y=-2x+m')),
        li(r'Sätt in \((3,4)\)', mt(r'4=-2\cdot3+m'), mt(r'4=-6+m'), mt(r'm=10')),
        li(r'Kontroll: \((3,4)\) ligger på linjen', mt(r'-2\cdot3+10=4')),
    ], r'\(y=-2x+10\)')


def u_2_457(g):
    return en(g, [
        li(r'\(L\) skär \(y\)-axeln i \((0,-2)\)', p(r'Den sökta linjen ska skära \(L\) där, så den har också \(m=-2\).')),
        li(VINKEL, mt(r'\dfrac34\cdot k_2=-1'), mt(r'k_2=-\dfrac43')),
        li(r'Sätt in \(k\) och \(m\) i \(y=kx+m\)', mt(r'y=-\dfrac43x-2')),
    ], r'\(y=-\frac43x-2\)')


def u_2_421(g):
    return en(g, [
        li(VINKEL, mt(r'2\cdot k_2=-1'), mt(r'k_2=-\dfrac12=-0{,}5')),
    ], r'\(k=-0{,}5\)', r'För vinkelräta linjer gäller \(k_1\cdot k_2=-1\). Vilket tal gånger 2 ger \(-1\)?')


def u_2_422(g):
    return en(g, [
        li(r'Lös ut \(y\) ur \(x+2y=6\)', mt(r'2y=-x+6'), mt(r'y=-0{,}5x+3')),
        li(VINKEL, mt(r'-0{,}5\cdot k_2=-1'), mt(r'k_2=\dfrac{-1}{-0{,}5}=2')),
    ], r'\(k=2\)')


def u_2_423(g):
    return en(g, [
        li('Parallella linjer har samma riktningskoefficient', p(r'De lutar lika mycket, så \(k\) är detsamma.'),
           mt(r'k=3')),
    ], r'\(k=3\)', 'Vad har två parallella linjer gemensamt?')


def u_2_424(g):
    return en(g, [
        li(r'Lös ut \(y\) ur \(4x+y=9\)', mt(r'y=-4x+9'), p(r'Den givna linjen har \(k=-4\).')),
        li('Parallella linjer har samma riktningskoefficient', mt(r'k=-4')),
    ], r'\(k=-4\)')


# ---------------------------------------------------------------- familjer av linjer och areor

def u_2_182(g):
    return delar(g, (
        [li(r'Bryt ut \(a\) ur termerna som innehåller \(a\)', mt(r'y=ax+a+1'), mt(r'y=a(x+1)+1')),
         li(r'Med \(x=-1\) försvinner termen med \(a\)', mt(r'y=a\cdot0+1=1'),
            p(r'Alla linjer i familjen går alltså genom \((-1,1)\), vilket värde \(a\) än har.'))],
        r'Alla linjer går genom \((-1,1)\).'), (
        [li(r'En icke-vertikal linje genom \((-1,1)\) kan skrivas \(y=kx+m\)',
            p(r'Punkten \((-1,1)\) ska ligga på linjen:'), mt(r'1=k\cdot(-1)+m'), mt(r'm=k+1')),
         li('Jämför med familjens form', mt(r'y=kx+k+1'),
            p(r'Det är formen \(y=ax+a+1\) med \(a=k\).'))],
        r'Varje icke-vertikal linje genom \((-1,1)\) kan skrivas \(y=kx+k+1\), alltså med \(a=k\).'))


def parabel():
    pl = Plot(-3, 2, -3, 5, W=420, H=320).axlar(xt=range(-3, 3), yt=range(-2, 6), xlabel='a')
    pl.kurva(lambda a: a * a + a - 2)
    pl.punkt(-2, 0, '(−2, 0)', dx=8, dy=-12).punkt(1, 0, '(1, 0)', dx=-8, dy=-12, anchor='end')
    return '<span class="fig">' + pl.svg('Grafen till y = a² + a − 2 skär a-axeln där a = −2 och a = 1') + '</span>'


def u_2_212(g):
    return en(g, [
        li(r'Skärningen med \(y\)-axeln är \(2a\)', p(r'Den är positiv om \(a\gt0\).')),
        li(r'Skärningen med \(x\)-axeln: sätt \(y=0\)', mt(r'(a-2)x+2a=0'), mt(r'x=\dfrac{2a}{2-a}'),
           p(r'Den är positiv om dessutom \(a\lt2\). Alltså krävs \(0\lt a\lt2\).')),
        li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\dfrac12\cdot\dfrac{2a}{2-a}\cdot2a=\dfrac{2a^2}{2-a}')),
        li('Sätt arean lika med 2', mt(r'\dfrac{2a^2}{2-a}=2'), mt(r'2a^2=4-2a'), mt(r'a^2+a-2=0')),
        li(r'Lös \(a^2+a-2=0\) grafiskt', parabel(),
           p(r'Grafen till \(y=a^2+a-2\) skär den vågräta axeln där \(a=-2\) och \(a=1\).')),
        li(r'Alternativ: pq-formeln \(a=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)',
           mt(r'a=-\dfrac12\pm\sqrt{\dfrac14+2}=-\dfrac12\pm\dfrac32'), p(r'\(a=1\) eller \(a=-2\).')),
        li(r'Bara \(a=1\) uppfyller \(0\lt a\lt2\)', mt(r'y=(1-2)x+2\cdot1'), mt(r'y=-x+2'),
           p(r'Kontroll: skärningarna är \((2,0)\) och \((0,2)\), och arean är \(\dfrac{2\cdot2}{2}=2\).')),
    ], r'\(a=1\) och \(y=-x+2\)',
        r'Bestäm linjens skärningar med axlarna med hjälp av \(a\). Använd sedan \(A=\dfrac{b\cdot h}{2}\), och '
        r'kontrollera att båda skärningarna är positiva.', geogebra=True, miniräknare=True)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
