r"""Kvalitetslyft fas 5, Ma2c: rata_linjens_ekvation, första delen 1.10–1.349 (20 uppgifter, 2026-12-21).

Facit saknade ofta rubriker, hade ⇒-kedjor och hakparenteser med punkt efter (\[...\].). Åtta uppgifter hade samma
ledtråd (”Utgå från vad riktningskoefficienten och skärningen med y-axeln berättar om linjen”), och delkorten saknade
ledtrådar. I 1.18, 1.57 och 1.103 läste delfacit a) av punkten där linjen skär y-axeln, alltså svaret på b); nu
används andra punkter på linjen. Flervalet 1.66 hade samma kommentar på alla fel grafer. Linjen i 1.10 hade
etiketten m, som lätt blandas ihop med m-värdet; den heter nu L. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-rata-linjens-ekvation-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'rata_linjens_ekvation'
K = r'Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
VINK = r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)'


def gt(t):
    r"""&lt; och &gt; inne i formler blir \lt och \gt."""
    return re.sub(r'\\\(.*?\\\)', lambda m: m[0].replace('&lt;', r'\lt ').replace('&gt;', r'\gt '), t)


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def delar(g, *d, ledtrad=None, **ovr):
    ut = sla_ihop(delf(g, *d), ovr)
    if ledtrad is not None:
        ut['ledtrad'] = p(ledtrad)
    return ut


def fraga(g, etikett, gammal, ny):
    """Ny text i ett delkorts fråga (Ma2-delkort har frågan i `fraga`)."""
    d = [x for x in g['spelDelar'] if x['etikett'] == etikett][0]
    assert d['fraga'] == gammal, (g['id'], d['fraga'])
    return ny


# ---------------------------------------------------------------- läsa av linjer i figurer

def u_1_10(g):
    t = g['t']
    assert t.count('>m</text>') == 1 and t.startswith('<p>Grafen visar en linje.</p>')
    t = t.replace('>m</text>', '>L</text>').replace('<p>Grafen visar en linje.</p>', r'<p>Grafen visar linjen \(L\).</p>')
    return delar(g, (
        [li('Leta upp punkter där linjen går genom ett rutkryss',
            p(r'Linjen går exakt genom rutkryssen \((-1,1)\) och \((1,2)\). Även \((-3,0)\) och \((3,3)\) ligger på '
              'linjen.'))],
        r'Till exempel \((-1,1)\) och \((1,2)\)'), (
        [li(K, mt(r'k=\dfrac{2-1}{1-(-1)}=\dfrac12=0{,}5')),
         li(r'Sätt in punkten \((1,2)\) i \(y=0{,}5x+m\)', mt(r'2=0{,}5\cdot1+m'), mt(r'm=1{,}5'),
            p(r'Det stämmer med figuren: linjen skär \(y\)-axeln mitt emellan 1 och 2.'))],
        r'\(y=0{,}5x+1{,}5\)'),
        ledtrad='Välj punkter där linjen går exakt genom ett rutkryss. Med två punkter kan du räkna ut lutningen.',
        t=t)


def u_1_18(g):
    return delar(g, (
        [li(K, p(r'Linjen går genom rutkryssen \((-1,6)\) och \((1,2)\).'),
            mt(r'k=\dfrac{2-6}{1-(-1)}=\dfrac{-4}{2}=-2'))],
        r'\(k=-2\)',
        r'Välj två punkter där linjen går genom rutkryss. Hur mycket ändras \(y\) när \(x\) ökar med 1?'), (
        [li(r'\(m\) är \(y\)-värdet där linjen skär \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i punkten \((0,4)\).'))],
        r'\(m=4\)',
        r'Titta på punkten där linjen korsar \(y\)-axeln.'), (
        [li(r'Linjens ekvation: \(y=kx+m\)', p(r'Med \(k=-2\) och \(m=4\) är linjen'), mt(r'y=-2x+4')),
         li(r'I nollstället är \(y=0\)', mt(r'0=-2x+4'), mt(r'2x=4'), mt(r'x=2'),
            p(r'Det stämmer med figuren: linjen skär \(x\)-axeln vid 2.'))],
        r'\(x=2\)',
        r'Nollstället är det \(x\)-värde där linjen skär \(x\)-axeln, alltså där \(y=0\).'))


def u_1_57(g):
    return delar(g, (
        [li(K, p(r'Linjen går genom rutkryssen \((-2,-4)\) och \((4,2)\).'),
            mt(r'k=\dfrac{2-(-4)}{4-(-2)}=\dfrac66=1'))],
        r'\(k=1\)',
        r'Välj två punkter där linjen går genom rutkryss och räkna ut \(\dfrac{y_2-y_1}{x_2-x_1}\).'), (
        [li(r'\(m\) är \(y\)-värdet där linjen skär \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i \((0,-2)\).'))],
        r'\(m=-2\)',
        r'Var korsar linjen \(y\)-axeln? Tänk på tecknet.'), (
        [li(r'Räta linjens ekvation: \(y=kx+m\)', p(r'Med \(k=1\) och \(m=-2\) blir'),
            mt(r'y=1\cdot x+(-2)=x-2'))],
        r'\(y=x-2\)',
        r'Sätt in \(k\) och \(m\) i \(y=kx+m\).'))


def u_1_71(g):
    ut = delar(g, (
        [li('Läs av två punkter på linjen', p(r'Linjen går genom rutkryssen \((0,1)\) och \((2,3)\).')),
         li(K, mt(r'k=\dfrac{3-1}{2-0}=1')),
         li(r'\(m\) är där linjen skär \(y\)-axeln', p(r'Linjen skär \(y\)-axeln vid 1, så \(m=1\).'))],
        r'\(f(x)=x+1\)',
        r'Läs av var linjen skär \(y\)-axeln och hur mycket \(y\) ökar när \(x\) ökar med 1.'), (
        [li(r'Sätt in \(x=6{,}5\) i \(f(x)=x+1\)', mt(r'f(6{,}5)=6{,}5+1=7{,}5'),
            p(r'Det stämmer med grafen: vid \(x=6{,}5\) ligger linjen mitt emellan 7 och 8.'))],
        r'\(f(6{,}5)=7{,}5\)',
        r'Sätt in \(x=6{,}5\) i funktionens formel, eller läs av i grafen.'))
    ut['delar'][1]['fraga'] = fraga(g, 'b', r'<p>Bestäm \(f(6,5)\).</p>', r'<p>Bestäm \(f(6{,}5)\).</p>')
    return ut


def u_1_103(g):
    return delar(g, (
        [li(K, p(r'Linjen går genom rutkryssen \((-4,5)\) och \((2,2)\).'),
            mt(r'k=\dfrac{2-5}{2-(-4)}=\dfrac{-3}{6}=-0{,}5'))],
        r'\(k=-0{,}5\)',
        r'Välj två punkter där linjen går genom rutkryss. Linjen lutar nedåt, så \(k\) blir negativt.'), (
        [li(r'\(m\) är \(y\)-värdet där linjen skär \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i \((0,3)\).'))],
        r'\(m=3\)',
        r'Titta på punkten där linjen korsar \(y\)-axeln.'), (
        [li(r'Räta linjens ekvation: \(y=kx+m\)', p(r'Med \(k=-0{,}5\) och \(m=3\) blir'), mt(r'y=-0{,}5x+3'))],
        r'\(y=-0{,}5x+3\)',
        r'Sätt in \(k\) och \(m\) i \(y=kx+m\).'))


def u_1_197(g):
    return en(
        [li(K, p(r'Linjen går genom \((0,-3)\) och \((6,0)\).'), mt(r'k=\dfrac{0-(-3)}{6-0}=\dfrac36=0{,}5')),
         li(r'Linjen skär \(y\)-axeln i \((0,-3)\), så \(m=-3\)', mt(r'y=0{,}5x-3'))],
        r'\(y=0{,}5x-3\)')


def u_1_66(g):
    alt = [dict(a) for a in g['alternativ']]
    assert [a['txt'] for a in alt] == ['A', 'B', 'C', 'D'] and alt[1]['ratt']
    alt[0]['kommentar'] = ('Graf A lutar uppåt: där ökar y med 2 när x ökar med 1. Linjen skär dessutom y-axeln vid −1, '
                           'inte vid 3.')
    alt[2]['kommentar'] = ('Graf C lutar uppåt och skär y-axeln vid 2. Ett negativt k-värde betyder att linjen ska luta '
                           'nedåt.')
    alt[3]['kommentar'] = ('Graf D lutar nedåt, men bara ett halvt steg för varje steg åt höger, och den skär y-axeln vid '
                           '−2. Linjen ska gå 2 steg nedåt och skära y-axeln vid 3.')
    return en(
        [li(r'Läs av \(k\) och \(m\) i \(y=-2x+3\)',
            p(r'\(k=-2\): linjen lutar nedåt och går 2 steg ned för varje steg åt höger.'),
            p(r'\(m=3\): linjen skär \(y\)-axeln vid 3.')),
         li('Jämför med graferna',
            p('Graf A och C lutar uppåt. Graf D lutar nedåt men bara ett halvt steg för varje steg åt höger. Graf B '
              r'skär \(y\)-axeln vid 3 och går 2 steg ned för varje steg åt höger.'))],
        'Det är graf B.', alternativ=alt)


# ---------------------------------------------------------------- ekvationen ur k, m och punkter

def u_1_73(g):
    return en(
        [li(K, mt(r'k=\dfrac{11-5}{4-1}=\dfrac63=2')),
         li(r'Sätt in punkten \((1,5)\) i \(y=2x+m\)', mt(r'5=2\cdot1+m'), mt(r'm=3')),
         li(r'Kontroll med \((4,11)\)', mt(r'2\cdot4+3=11'))],
        r'\(y=2x+3\)',
        ledtrad='Räkna först ut lutningen mellan punkterna. Sätt sedan in en av punkterna för att få \\(m\\).')


def u_1_102(g):
    return en(
        [li(r'Räta linjens ekvation: \(y=kx+m\)', p(r'Riktningskoefficienten ger \(k=-3\).')),
         li(r'Punkten \((0,7)\) ligger på \(y\)-axeln',
            p(r'Där är \(x=0\), så \(y=m\). Alltså är \(m=7\).'), mt(r'y=-3x+7'))],
        r'\(y=-3x+7\)',
        ledtrad=r'Punkten \((0,7)\) ligger på \(y\)-axeln. Vad säger den om \(m\)?')


def u_1_113(g):
    return en(
        [li(r'Räta linjens ekvation: \(y=kx+m\)',
            p(r'\(k\) är riktningskoefficienten och \(m\) är \(y\)-värdet där linjen skär \(y\)-axeln.')),
         li(r'Sätt in \(k=4\) och \(m=-3\)', mt(r'y=4x+(-3)=4x-3'))],
        r'\(y=4x-3\)')


def u_1_132(g):
    return en(
        [li(r'Sätt in \(k=-2\) i \(y=kx+m\)', mt(r'y=-2x+m')),
         li(r'Punkten \((3,1)\) ligger på linjen', mt(r'1=-2\cdot3+m'), mt(r'1=-6+m'), mt(r'm=7')),
         li(r'Kontroll med \((3,1)\)', mt(r'-2\cdot3+7=1'))],
        r'\(y=-2x+7\)')


def u_1_348(g):
    return en(
        [li(K, mt(r'k=\dfrac{-2-7}{4-(-2)}=\dfrac{-9}{6}=-1{,}5')),
         li(r'Sätt in punkten \((4,-2)\) i \(y=-1{,}5x+m\)', mt(r'-2=-1{,}5\cdot4+m'), mt(r'-2=-6+m'), mt(r'm=4')),
         li(r'Kontroll med \((-2,7)\)', mt(r'-1{,}5\cdot(-2)+4=3+4=7'))],
        r'\(y=-1{,}5x+4\)')


def u_1_316(g):
    return en(
        [li(r'På \(x\)-axeln är \(y=0\)', mt(r'0=3x-6'), mt(r'3x=6'), mt(r'x=2'))],
        r'\(x=2\)', ledtrad=r'Vilket \(y\)-värde har alla punkter på \(x\)-axeln?')


# ---------------------------------------------------------------- vinkelräta linjer

def u_1_317(g):
    return en(
        [li(VINK, p(r'Den givna linjen har \(k_1=0{,}5\).'), mt(r'0{,}5\cdot k=-1'), mt(r'k=\dfrac{-1}{0{,}5}=-2')),
         li('Kontroll: produkten av riktningskoefficienterna är −1', mt(r'0{,}5\cdot(-2)=-1'))],
        r'\(k=-2\)', ledtrad=r'Vilket samband gäller mellan \(k\)-värdena för två vinkelräta linjer?')


def u_1_54(g):
    return en(
        [li(VINK, p(r'Den givna linjen har \(k_1=\frac12\).'), mt(r'\tfrac12\cdot k=-1'), mt(r'k=-2')),
         li(r'Sätt in punkten \((4,1)\) i \(y=-2x+m\)', mt(r'1=-2\cdot4+m'), mt(r'1=-8+m'), mt(r'm=9'))],
        r'\(y=-2x+9\)',
        ledtrad='Bestäm först lutningen med hjälp av villkoret för vinkelräta linjer. Punkten ger sedan \\(m\\).')


def u_1_347(g):
    return en(
        [li(VINK, p(r'Den givna linjen har \(k_1=-\frac13\).'), mt(r'-\tfrac13\cdot k=-1'), mt(r'k=3')),
         li(r'Sätt in punkten \((2,5)\) i \(y=3x+m\)', mt(r'5=3\cdot2+m'), mt(r'm=-1'))],
        r'\(y=3x-1\)')


def u_1_17(g):
    gammal = r'<p>\[L_1:\ y=(a-1)x+2\qquad L_2:\ y=(2a+1)x-4\]</p>'
    assert g['t'].count(gammal) == 1, g['t']
    t = g['t'].replace(gammal, r'<p>\[L_1:\ y=(a-1)x+2\]</p><p>\[L_2:\ y=(2a+1)x-4\]</p>')
    return en(t=t, svar=r'\(a=\frac12\)', steg=
        [li(VINK, mt(r'(a-1)(2a+1)=-1')),
         li('Multiplicera ut och lös ekvationen', mt(r'2a^2+a-2a-1=-1'), mt(r'2a^2-a=0'), mt(r'a(2a-1)=0'),
            p(r'Nollproduktmetoden ger \(a=0\) eller \(a=\frac12\).')),
         li(r'Pröva \(a=0\): skärningspunkten ligger under \(x\)-axeln',
            p(r'Linjerna blir \(y=-x+2\) och \(y=x-4\).'), mt(r'-x+2=x-4'), mt(r'x=3'),
            p(r'Då är \(y=-3+2=-1\), som är negativt.')),
         li(r'Pröva \(a=\frac12\): skärningspunkten ligger ovanför \(x\)-axeln',
            p(r'Linjerna blir \(y=-\frac12x+2\) och \(y=2x-4\).'), mt(r'-\tfrac12x+2=2x-4'), mt(r'6=2{,}5x'),
            mt(r'x=2{,}4'), p(r'Då är \(y=2\cdot2{,}4-4=0{,}8\), som är positivt.'))])


# ---------------------------------------------------------------- problemlösning

def u_1_58(g):
    return en(
        [li(r'Skärningspunkten: sätt \(kx=1{,}4x-6\)', mt(r'kx=1{,}4x-6'), mt(r'6=1{,}4x-kx'), mt(r'6=(1{,}4-k)x'),
            mt(r'x=\dfrac{6}{1{,}4-k}')),
         li(r'\(x\) ska vara positivt, så nämnaren måste vara positiv',
            p(r'Om \(k=1{,}4\) är linjerna parallella, och om \(k\gt1{,}4\) blir \(x\) negativt. Alltså måste '
              r'\(k\lt1{,}4\).')),
         li(r'Villkoret \(x\gt40\)', mt(r'\dfrac{6}{1{,}4-k}\gt40'),
            p(r'Multiplicera båda leden med \(1{,}4-k\), som är positivt:'), mt(r'6\gt56-40k'), mt(r'40k\gt50'),
            mt(r'k\gt1{,}25')),
         li(r'Kontroll med \(k=1{,}3\)', mt(r'x=\dfrac{6}{1{,}4-1{,}3}=\dfrac{6}{0{,}1}=60'),
            p('som är större än 40.'))],
        r'\(1{,}25\lt k\lt1{,}4\)',
        ledtrad=r'Bestäm först skärningspunktens \(x\)-koordinat uttryckt i \(k\). Därefter kan villkoret '
                r'\(x\gt40\) användas.')


def u_1_90(g):
    return en(
        [li(r'Sätt in \(f(x)=kx+m\) i sig själv', mt(r'f(f(x))=k(kx+m)+m'), mt(r'f(f(x))=k^2x+km+m')),
         li(r'Jämför med \(x\): \(x\)-termen och konstanten',
            p(r'För att \(k^2x+km+m\) ska vara lika med \(x\) för alla \(x\) måste'), mt(r'k^2=1'), p('och'),
            mt(r'km+m=0')),
         li(r'\(k=1\) går inte, så \(k=-1\)',
            p(r'Om \(k=1\) ger \(m+m=0\) att \(m=0\). Då är \(f(x)=x\) och \(f(2)=2\), inte 7.'),
            p(r'Med \(k=-1\) är \(km+m=-m+m=0\) för alla \(m\).')),
         li(r'Bestäm \(m\) med \(f(2)=7\)', mt(r'-2+m=7'), mt(r'm=9')),
         li(r'Kontroll: \(f(f(x))\) blir \(x\)', mt(r'f(f(x))=-(-x+9)+9=x'))],
        r'\(f(x)=-x+9\)',
        ledtrad=r'Sätt \(f(x)=kx+m\) och beräkna \(f(f(x))\). Jämför sedan med uttrycket \(x\).')


def u_1_349(g):
    assert g['t'].count('&lt;') == 1
    return en(
        [li('Var linjen skär axlarna', p(r'Linjen skär \(y\)-axeln i \((0,6)\). Den skär \(x\)-axeln när \(y=0\):'),
            mt(r'kx+6=0'), mt(r'x=-\dfrac6k'), p(r'Det \(x\)-värdet är positivt eftersom \(k\lt0\).')),
         li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', p(r'Kateterna är 6 och \(-\dfrac6k\).'),
            mt(r'\dfrac{6\cdot\left(-\dfrac6k\right)}{2}=27'), mt(r'-\dfrac{18}{k}=27'),
            mt(r'k=-\dfrac{18}{27}=-\dfrac23')),
         li(r'Kontroll: triangelns area med \(k=-\frac23\)', p(r'Med \(k=-\frac23\) skär linjen \(x\)-axeln i \(x=9\), och arean blir '
                          r'\(\dfrac{6\cdot9}{2}=27\).'))],
        r'\(k=-\frac23\)', t=gt(g['t']))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
