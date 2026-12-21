r"""Kvalitetslyft fas 5, Ma2c: rata_linjens_ekvation, andra delen 1.708–1.713, 1.1076–1.1089 och 1.1153–1.1162
(30 uppgifter, 2026-12-21).

1.708–1.713 hade facit i löpande text utan steg. Elva facit hade ⇒-kedjor, och flera rubriker var mallfraser
(”Lös ut x”, ”Lös ut a”). Ledtrådar med formler i vanlig text (”Sätt y = 0.”) är nu skrivna som matematik.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-rata-linjens-ekvation-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'rata_linjens_ekvation'
K = r'Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
VINK = r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)'
PARA = r'Parallella linjer har samma riktningskoefficient'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


# ---------------------------------------------------------------- 1.708–1.713

def u_1_708(g):
    return en(
        [li(K, p(r'Linjen i figuren går genom de markerade punkterna \((0,1)\) och \((2,5)\).'),
            mt(r'k_1=\dfrac{5-1}{2-0}=\dfrac42=2')),
         li(VINK, mt(r'2\cdot k_2=-1'), mt(r'k_2=-\dfrac12=-0{,}5'))],
        r'\(k=-0{,}5\)',
        r'Bestäm först lutningen hos linjen i figuren. Produkten av de två riktningskoefficienterna ska vara \(-1\).')


def u_1_709(g):
    return en(
        [li(r'Sätt in punktens \(x\)-värde i \(y=3x-2\)',
            p(r'Om resultatet blir punktens \(y\)-värde ligger punkten på linjen.')),
         li(r'Pröva \((2,4)\)', mt(r'3\cdot2-2=4'), p(r'Det är punktens \(y\)-värde.')),
         li('De andra punkterna stämmer inte',
            p(r'\((4,2)\) ger \(3\cdot4-2=10\), \((0,2)\) ger \(-2\) och \((1,3)\) ger \(3\cdot1-2=1\).'))],
        r'\((2,4)\)',
        r'Sätt in punktens \(x\)-värde i ekvationen. Blir det punktens \(y\)-värde?')


def u_1_710(g):
    return en(
        [li(PARA, p(r'Linjen \(y=2x+5\) har \(k=2\), så den sökta linjen är \(y=2x+m\).')),
         li(r'Sätt in punkten \((1,-1)\) i \(y=2x+m\)', mt(r'-1=2\cdot1+m'), mt(r'm=-3'))],
        r'\(y=2x-3\)',
        r'Vilken lutning har en parallell linje? Sätt sedan in punkten för att bestämma \(m\).')


def u_1_711(g):
    return en(
        [li(r'Sätt in punkten \((2,7)\) i \(y=3x+m\)', mt(r'7=3\cdot2+m')),
         li(r'\(m\) är det som fattas till 7', mt(r'm=7-6=1'),
            p(r'Linjen skär alltså \(y\)-axeln i \((0,1)\).'))],
        r'\(m=1\)', r'Sätt in punkten i \(y=3x+m\).')


def u_1_712(g):
    return en(
        [li(r'Sätt in \(x=0\) dagar', mt(r'y=150\cdot0+300=300'),
            p('Även om släpet inte hyrs någon dag kostar det 300 kr. Det är en fast avgift.')),
         li(r'Talet framför \(x\) är kostnaden per dag', p('Varje dag kostar 150 kr extra.'))],
        '300 kr är den fasta avgiften, som betalas oavsett antal dagar.',
        r'Vad blir kostnaden om \(x=0\)?')


def u_1_713(g):
    return en(
        [li(r'I skärningspunkten har linjerna samma \(y\)-värde', mt(r'x+1=-2x+7')),
         li(r'Samla \(x\)-termerna i vänsterledet', mt(r'3x=6'), mt(r'x=2')),
         li(r'Sätt in \(x=2\) i \(y=x+1\)', mt(r'y=2+1=3'),
            p(r'Figuren visar samma punkt, \((2,3)\).'))],
        r'\((2,3)\)', r'Sätt uttrycken lika, eller läs av i figuren och kontrollera med ekvationerna.')


# ---------------------------------------------------------------- 1.1076–1.1089

def u_1_1076(g):
    return en(
        [li(r'Jämför med \(y=kx+m\)',
            p(r'\(k\) är talet framför \(x\), och \(m\) är talet som står ensamt.'), mt(r'k=-4'), mt(r'm=9'))],
        r'\(k=-4\), \(m=9\)')


def u_1_1077(g):
    return en(
        [li(r'Subtrahera \(2x\) från båda leden', mt(r'2x+y-2x=6-2x'), mt(r'y=-2x+6'))],
        r'\(y=-2x+6\)', r'Subtrahera \(2x\) från båda leden.')


def u_1_1078(g):
    return en(
        [li('Dela varje term med 2', mt(r'\dfrac{2y}{2}=\dfrac{4x}{2}+\dfrac{10}{2}'), mt(r'y=2x+5'))],
        r'\(y=2x+5\)')


def u_1_1079(g):
    return en(
        [li(r'På \(x\)-axeln är \(y=0\)', mt(r'0=2x+8'), mt(r'-2x=8'), mt(r'x=-4')),
         li(r'Kontroll: \(x=-4\) ger \(y=0\)', mt(r'2\cdot(-4)+8=0'))],
        r'\(x=-4\)', r'Sätt \(y=0\).')


def u_1_1080(g):
    return en(
        [li(PARA, p(r'Linjen \(y=3x-4\) har \(k=3\). Den sökta linjen ska också ha \(k=3\).')),
         li('Jämför alternativen',
            p(r'Bara \(y=3x+2\) har \(k=3\). Den har ett annat \(m\)-värde, så linjerna är parallella och inte '
              'samma linje.'))],
        r'\(y=3x+2\)')


def u_1_1081(g):
    return en(
        [li(VINK, mt(r'4\cdot k_2=-1'), mt(r'k_2=-\dfrac14'))],
        r'\(-\frac14\)')


def u_1_1082(g):
    return en(
        [li(r'I skärningspunkten har linjerna samma \(y\)-värde', mt(r'2x=-x+6')),
         li(r'Addera \(x\) till båda leden', mt(r'3x=6'), mt(r'x=2')),
         li(r'Sätt in \(x=2\) i \(y=2x\)', mt(r'y=2\cdot2=4'))],
        r'\((2,4)\)')


def u_1_1083(g):
    return en(
        [li(r'Sätt in \(x=3\) i \(y=2x-1\)', mt(r'y=2\cdot3-1=5')),
         li(r'Jämför med punktens \(y\)-värde', p(r'Linjen har \(y=5\) när \(x=3\), precis som punkten.'))],
        r'Ja, punkten \((3,5)\) ligger på linjen.', r'Sätt in \(x=3\) och jämför med \(y=5\).')


def u_1_1084(g):
    return en(
        [li(r'En vågrät linje har samma \(y\)-värde i alla punkter',
            p(r'Punkten \((-3,4)\) har \(y=4\), så alla punkter på linjen har \(y=4\). Linjen har \(k=0\).'))],
        r'\(y=4\)')


def u_1_1085(g):
    return en(
        [li(r'En lodrät linje har samma \(x\)-värde i alla punkter',
            p(r'Punkten \((2,-1)\) har \(x=2\), så linjen är \(x=2\).')),
         li(r'En lodrät linje kan inte skrivas som \(y=kx+m\)',
            p(r'Den har ingen riktningskoefficient. Ekvationerna \(y=2\) och \(y=-1\) är vågräta linjer.'))],
        r'\(x=2\)', r'En lodrät linje kan inte skrivas på formen \(y=kx+m\). Vilken koordinat är samma i alla punkter?')


def u_1_1086(g):
    return en(
        [li(r'\(m\) är där linjen skär \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i 4, så \(m=4\).')),
         li(r'\(k\): hur mycket \(y\) ändras när \(x\) ökar med 1',
            p(r'För varje steg åt höger går linjen ett steg ned, så \(k=-1\).')),
         li(r'Räta linjens ekvation: \(y=kx+m\)', mt(r'y=-1\cdot x+4=-x+4'))],
        r'\(y=-x+4\)', r'Läs av \(m\) på \(y\)-axeln. Räkna rutor för att få \(k\).')


def u_1_1087(g):
    return en(
        [li(r'Ändring längs en linje: \(\Delta y=k\cdot\Delta x\)',
            p(r'\(k=0{,}5\) betyder att \(y\) ökar med 0,5 när \(x\) ökar med 1.'), mt(r'\Delta y=0{,}5\cdot6=3'))],
        r'\(y\) ökar med 3.', r'\(k\) anger hur mycket \(y\) ändras när \(x\) ökar med 1.')


def u_1_1088(g):
    return en(
        [li(r'Jämför \(k\) och \(m\)',
            p(r'Båda linjerna har \(k=3\), men \(m\)-värdena är \(-1\) och 4.')),
         li(r'Samma lutning men olika skärning med \(y\)-axeln: parallella linjer',
            p('Linjerna går bredvid varandra och möts aldrig.'))],
        'Ingen', r'Jämför \(k\) och \(m\) för de två linjerna.')


def u_1_1089(g):
    return en(
        [li(r'Sätt in punkten \((2,11)\) i \(y=kx+3\)', mt(r'11=2k+3')),
         li(r'Subtrahera 3 och dela med 2', mt(r'2k=8'), mt(r'k=4')),
         li(r'Kontroll: punkten \((2,11)\) ligger på \(y=4x+3\)', mt(r'4\cdot2+3=11'))],
        r'\(k=4\)', r'Sätt in \(x=2\) och \(y=11\).')


# ---------------------------------------------------------------- 1.1153–1.1162

def u_1_1153(g):
    return en(
        [li(r'I skärningspunkten har båda linjerna samma \(y\)', mt(r'2x-2=-x+7')),
         li(r'Addera \(x\) och 2 till båda leden', mt(r'3x=9'), mt(r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=2x-2\)', mt(r'y=2\cdot3-2=4'),
            p(r'Kontroll i den andra linjen: \(-3+7=4\).'))],
        r'\((3,4)\)', r'Sätt högerleden lika med varandra.')


def u_1_1154(g):
    return en(
        [li(r'Flytta \(x\)-termen till högerledet', mt(r'2y=-3x+12')),
         li(r'Dela med 2 så att \(y\) står ensamt', mt(r'y=-1{,}5x+6'))],
        r'\(k=-1{,}5\), \(m=6\)', r'Lös ut \(y\), så att ekvationen får formen \(y=kx+m\).')


def u_1_1155(g):
    return en(
        [li(r'Sätt in \(x=a\) och \(y=10\) i linjens ekvation', mt(r'10=3a-5')),
         li(r'Addera 5 och dela med 3', mt(r'3a=15'), mt(r'a=5')),
         li(r'Kontroll: \(x=5\) ger \(y=10\)', mt(r'3\cdot5-5=10'))],
        r'\(a=5\)')


def u_1_1156(g):
    return en(
        [li('Triangelns hörn ligger där linjen skär axlarna',
            p(r'Linjen skär \(y\)-axeln i 8. Den skär \(x\)-axeln där \(y=0\):'), mt(r'0=-2x+8'), mt(r'x=4')),
         li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', p('Basen är 4 och höjden är 8.'),
            mt(r'A=\dfrac{4\cdot8}{2}=16'))],
        '16 areaenheter')


def u_1_1157(g):
    return en(
        [li(VINK, mt(r'-\dfrac23\cdot k=-1'), mt(r'k=\dfrac32=1{,}5')),
         li(r'Genom origo betyder \(m=0\)', mt(r'y=1{,}5x'))],
        r'\(y=1{,}5x\)')


def u_1_1158(g):
    return en(
        [li(PARA, mt(r'a=3-a')),
         li(r'Addera \(a\) till båda leden', mt(r'2a=3'), mt(r'a=1{,}5')),
         li('Kontroll: båda riktningskoefficienterna blir 1,5', p(r'Båda linjerna får \(k=1{,}5\), eftersom \(3-1{,}5=1{,}5\).'))],
        r'\(a=1{,}5\)')


def u_1_1159(g):
    return en(
        [li(r'Var \(y=-x+4\) skär \(x\)-axeln', mt(r'0=-x+4'), mt(r'x=4'),
            p(r'Skärningspunkten är \((4,0)\).')),
         li(r'Den andra linjen går också genom \((4,0)\)', mt(r'0=2\cdot4+b'), mt(r'b=-8'))],
        r'\(b=-8\)', r'Var skär \(y=-x+4\) \(x\)-axeln?')


def u_1_1160(g):
    return en(
        [li(r'Lutningen från \(A\) till \(B\)', mt(r'k_{AB}=\dfrac{8-2}{4-1}=\dfrac63=2')),
         li(r'Lutningen från \(B\) till \(C\) måste också vara 2', mt(r'\dfrac{k-8}{6-4}=2'), mt(r'k-8=4'),
            mt(r'k=12')),
         li(r'Kontroll med linjen \(y=2x\)', p(r'Linjen genom \(A\) och \(B\) är \(y=2x\). Den ger \(2\cdot6=12\).'))],
        r'\(k=12\)', r'Lutningen från \(B\) till \(C\) måste vara samma som från \(A\) till \(B\).')


def u_1_1161(g):
    return en(
        [li(r'Läs av hörnen \(B\) och \(C\) i figuren', p(r'\(B=(6,0)\) och \(C=(2,4)\).')),
         li(K, mt(r'k=\dfrac{4-0}{2-6}=\dfrac{4}{-4}=-1')),
         li(r'Sätt in \(B=(6,0)\) i \(y=-x+m\)', mt(r'0=-6+m'), mt(r'm=6')),
         li(r'Kontroll med \(C\)', mt(r'-2+6=4'))],
        r'\(y=-x+6\)', r'Läs av \(B\) och \(C\). Beräkna \(k\) och sedan \(m\).')


def u_1_1162(g):
    return en(
        [li(r'Skärningspunkten ligger på linjen \(y=x-1\)', mt(r'y=2-1=1'),
            p(r'Skärningspunkten är \((2,1)\).')),
         li(r'Sätt in punkten \((2,1)\) i \(y=kx+3\)', mt(r'1=2k+3'), mt(r'2k=-2'), mt(r'k=-1'))],
        r'\(k=-1\)', r'Bestäm skärningspunktens \(y\)-koordinat med den kända linjen.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
