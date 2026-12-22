r"""Kvalitetslyft fas 5, Ma2c: speciella ekvationssystem, andra delen 1.690–1.695, 1.1163–1.1173 och 1.1223–1.1228
(23 uppgifter, 2026-12-21).

1.690–1.695 hade löpande stycken utan rubriker. 1.1163–1.1228 hade steglistor, men stycket upprepade ofta rubriken
ordagrant, och \(k\), \(m\), \(x\) och \(y\) stod som vanlig text. Nu är facit steglistor där rubriken säger vad
som jämförs och stycket visar något nytt: ett exempel, en skärningspunkt eller en kontroll. 1.692, 1.1170 och 1.1225
ställer upp och jämför kostnaderna. 1.1169 förklarar att varje linje med ett annat \(k\) ger en lösning, eftersom
alternativen bara finns i Kunskapsgymmet. 1.1227 säger ”Kim säger” i stället för ”Han säger”. Linjerna i figurerna
är kontrollerade mot facit. Svaren och flervalen är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-speciella-ekvationssystem-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'speciella_ekvationssystem'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_1_690(g):
    return en(
        [li(r'Båda linjerna går ett steg ner för varje steg åt höger: \(k=-1\)',
            p(r'De skär \(y\)-axeln i \((0,3)\) och \((0,-1)\).')),
         li(r'Linjerna är \(y=-x+3\) och \(y=-x-1\)',
            p(r'De är parallella och skär aldrig varandra, så systemet saknar lösning.'))],
        r'\(y=-x+3\) och \(y=-x-1\).',
        r'Läs av lutningen och var varje linje skär \(y\)-axeln.')


def u_1_691(g):
    return en(
        [li(r'Ingen lösning kräver parallella linjer som inte sammanfaller',
            p(r'Den andra linjen ska ha \(k=2\), men ett annat \(m\) än 1.')),
         li(r'\(y=2x-3\) har \(k=2\) och \(m=-3\)',
            p(r'Den är parallell med \(y=2x+1\) och ligger 4 steg lägre. Ekvationen \(2y=4x+2\) är samma linje som '
              r'\(y=2x+1\) och ger oändligt många lösningar.'))],
        r'\(y=2x-3\).',
        r'Vilken lutning måste den andra linjen ha? Får den vara samma linje?')


def u_1_692(g):
    return en(
        [li(r'Kostnaden i kronor efter \(x\) månader', *rader(r'A:\ y=200x+500', r'B:\ y=200x+300')),
         li(r'Sätt kostnaderna lika', *rader(r'200x+500=200x+300', r'500=300'),
            p(r'Likheten stämmer aldrig, så ekvationen saknar lösning.')),
         li(r'Samma lutning 200 men olika startvärde: parallella linjer',
            p(r'Skillnaden är hela tiden \(500-300=200\) kr.'))],
        r'Aldrig. Gym A kostar alltid 200 kr mer.',
        r'Skriv kostnaderna som linjära funktioner. Vad har de gemensamt?')


def u_1_693(g):
    return en(
        [li(r'Låt ett äpple kosta \(x\) kr och ett päron \(y\) kr', *rader(r'2x+3y=21', r'4x+6y=42')),
         li(r'Den andra ekvationen är den första gånger 2', mt(r'2(2x+3y)=2\cdot21=42'),
            p(r'Den ger ingen ny information.')),
         li(r'Flera prispar passar båda ekvationerna',
            p(r'Till exempel \(x=3\), \(y=5\) och \(x=6\), \(y=3\):'),
            *rader(r'2\cdot3+3\cdot5=21', r'2\cdot6+3\cdot3=21'))],
        r'Nej. Den andra ekvationen ger ingen ny information, så systemet har oändligt många lösningar.',
        r'Jämför de två ekvationerna. Är den andra den första gånger ett tal?')


def u_1_694(g):
    return en(
        [li(r'\(0=7\) är aldrig sant',
            p(r'Inga värden på \(x\) och \(y\) kan uppfylla båda ekvationerna. Systemet saknar lösning.')),
         li(r'Grafiskt: linjerna är parallella och olika',
            p(r'Om Sara i stället hade fått \(0=0\) hade ekvationerna beskrivit samma linje, med oändligt många '
              r'lösningar.'))],
        r'Systemet saknar lösning. Linjerna är parallella.',
        r'Kan \(0=7\) någonsin vara sant?')


def u_1_695(g):
    return en(
        [li(r'Linjen i figuren går genom \((0,1)\) och \((1,3)\)', mt(r'k=\frac{3-1}{1-0}=2'),
            p(r'Linjen är \(y=2x+1\).')),
         li(r'Parallella linjer har samma \(k\): \(a=2\)',
            p(r'Linjen \(y=2x-3\) har \(m=-3\), inte 1. Linjerna är olika och skär aldrig varandra.'))],
        r'\(a=2\).',
        r'Bestäm lutningen \(k\) hos linjen i figuren.')


def u_1_1163(g):
    return en(
        [li(r'Samma \(k\) men olika \(m\) ger parallella linjer',
            p(r'Linjerna lutar lika mycket men skär \(y\)-axeln på olika ställen. De skär aldrig varandra.')),
         li(r'Exempel: \(y=x+1\) och \(y=x-2\)', p(r'\(x+1=x-2\) ger \(1=-2\), som aldrig stämmer.'))],
        r'Ingen',
        r'Rita två linjer med samma lutning som skär \(y\)-axeln på olika ställen.')


def u_1_1164(g):
    return en(
        [li(r'Två ekvationer för samma linje har alla linjens punkter gemensamma',
            p(r'Varje punkt på linjen uppfyller båda ekvationerna.')),
         li(r'Exempel: \(y=2x+1\) och \(2y=4x+2\)',
            p(r'Punkterna \((0,1)\), \((1,3)\) och \((2,5)\) är alla lösningar, och det finns oändligt många fler.'))],
        r'Oändligt många',
        r'Vilka punkter ligger på båda linjerna?')


def u_1_1165(g):
    return en(
        [li(r'Båda linjerna har \(k=3\)', p(r'För att linjerna ska sammanfalla måste även \(m\)-värdena vara lika.')),
         li(r'Jämför \(m\)-värdena', mt(r'm=-2'))],
        r'\(m=-2\)',
        r'Linjerna har redan samma \(k\). Jämför \(m\)-värdena.')


def u_1_1166(g):
    return en(
        [li(r'Ingen lösning betyder parallella linjer som inte sammanfaller',
            p(r'Linjerna ska ha samma \(k\) men olika \(m\).')),
         li(r'Samma \(k\) som \(y=-3x+5\)', mt(r'k=-3'), p(r'\(m\)-värdena är 1 och 5, så linjerna är olika.'))],
        r'\(k=-3\)',
        r'Parallella linjer har samma \(k\).')


def u_1_1167(g):
    return en(
        [li(r'Båda linjerna stiger ett steg per steg åt höger: \(k=1\)',
            p(r'De skär \(y\)-axeln i \((0,1)\) och \((0,-2)\), så linjerna är \(y=x+1\) och \(y=x-2\).')),
         li(r'Parallella och olika linjer har ingen skärningspunkt', p(r'Ingen punkt ligger på båda linjerna.'))],
        r'Ingen lösning',
        r'Finns det någon skärningspunkt? Jämför linjernas lutning.')


def u_1_1168(g):
    return en(
        [li(r'Gör \(y\)-termerna lika: multiplicera \(5x+y=5\) med 2', mt(r'10x+2y=10')),
         li(r'Ekvationerna blir identiska när \(x\)-termerna är lika', mt(r'a=10'),
            p(r'Då är \(ax+2y=10\) och \(10x+2y=10\) samma ekvation.'))],
        r'\(a=10\)',
        r'Gör \(y\)-termerna lika och jämför sedan resten.')


def u_1_1169(g):
    return en(
        [li(r'Exakt en lösning kräver ett annat \(k\) än 1',
            p(r'Linjen \(y=x+2\) har \(k=1\). Varje linje med \(k\ne1\) skär den i en punkt, till exempel '
              r'\(y=2x+2\).')),
         li(r'Linjer med \(k=1\) ger ingen eller oändligt många lösningar',
            p(r'\(y=x+5\) är parallell med \(y=x+2\). \(2y=2x+4\) och \(y-x=2\) är samma linje som \(y=x+2\).'))],
        r'\(y=2x+2\)',
        r'Jämför riktningskoefficienterna.')


def u_1_1170(g):
    return en(
        [li(r'Kostnaden i kronor för \(x\) km', *rader(r'A:\ 50+10x', r'B:\ 80+10x')),
         li(r'Sätt kostnaderna lika', *rader(r'50+10x=80+10x', r'50=80')),
         li(r'Likheten \(50=80\) är falsk, så ekvationen saknar lösning',
            p(r'Linjerna är parallella, och B kostar alltid 30 kr mer.'))],
        r'För ingen sträcka',
        r'Teckna båda kostnaderna och sätt dem lika.')


def u_1_1171(g):
    return en(
        [li(r'Högerledet 18 är 3 gånger 6: multiplicera den första ekvationen med 3', mt(r'6x+3ay=18')),
         li(r'Jämför med \(bx+6y=18\)', *rader(r'b=6', r'3a=6', r'a=2')),
         li(r'Kontroll: \(2x+2y=6\) och \(6x+6y=18\)', p(r'Båda kan delas ner till \(x+y=3\).'))],
        r'\(a=2\), \(b=6\)',
        r'Vilket tal ska den första ekvationen multipliceras med för att högerleden ska bli lika?')


def u_1_1172(g):
    return en(
        [li(r'Dela \(2x+10y=5\) med 2', mt(r'x+5y=2{,}5')),
         li(r'Med \(a=5\): samma vänsterled men olika högerled',
            p(r'\(x+5y\) kan inte vara både 3 och 2,5. Linjerna är parallella och olika.')),
         li(r'Med \(a\ne5\) har linjerna olika lutning', p(r'Då skär de varandra, och systemet har en lösning.'))],
        r'\(a=5\)',
        r'Gör \(x\)-termerna lika och jämför.')


def u_1_1173(g):
    return en(
        [li(r'\(y\)-termerna och högerleden är redan lika',
            p(r'Ekvationerna blir identiska om även \(x\)-termerna är lika.')),
         li(r'Sätt \(a-1=3\)', *rader(r'a-1=3', r'a=4')),
         li(r'Med \(a\ne4\) går båda linjerna ändå genom \((0,2)\)',
            p(r'Då skär de varandra i den punkten, och systemet har exakt en lösning.'))],
        r'\(a=4\)',
        r'Vad måste stämma för att ekvationerna ska vara likadana?')


def u_1_1223(g):
    return en(
        [li(r'Linjerna har olika \(k\), 4 och \(-1\)', p(r'Linjer med olika lutning skär varandra i exakt en punkt.')),
         li(r'Skärningspunkten är \((1,3)\)', *rader(r'4\cdot1-1=3', r'-1+4=3'))],
        r'En',
        r'Jämför \(k\) i de två ekvationerna.')


def u_1_1224(g):
    return en(
        [li(r'Oändligt många lösningar betyder att linjerna sammanfaller',
            p(r'Linjerna har redan samma \(k=2\). Även \(m\)-värdena ska vara lika.')),
         li(r'Jämför \(m\)-värdena', mt(r'b=-4'))],
        r'\(b=-4\)',
        r'Vad krävs för att två linjer ska sammanfalla?')


def u_1_1225(g):
    return en(
        [li(r'Beloppen i kronor efter \(x\) veckor', *rader(r'\text{Ali: }200+50x', r'\text{Bea: }200+50x')),
         li(r'Uttrycken är identiska, så likheten gäller för alla \(x\)', mt(r'200+50x=200+50x'),
            p(r'De har alltid lika mycket. Linjerna sammanfaller.'))],
        r'Hela tiden',
        r'Teckna båda beloppen efter \(x\) veckor.')


def u_1_1226(g):
    return en(
        [li(r'Skriv båda ekvationerna på formen \(y=kx+m\)',
            p(r'\(ax+y=3\):'), mt(r'y=-ax+3'), p(r'\(2x+4y=5\):'), *rader(r'4y=-2x+5', r'y=-0{,}5x+1{,}25')),
         li(r'Ingen lösning: samma \(k\) men olika \(m\)', *rader(r'-a=-0{,}5', r'a=0{,}5'),
            p(r'\(m\)-värdena är 3 och 1,25, så linjerna är olika.'))],
        r'\(a=0{,}5\)',
        r'Skriv båda ekvationerna på formen \(y=kx+m\).')


def u_1_1227(g):
    assert 'Han säger' in g['t']
    return en(
        [li(r'En sann likhet utan \(x\) och \(y\) är inget värde på \(x\)',
            p(r'\(x\) har försvunnit, och \(3=3\) gäller oavsett vilka \(x\) och \(y\) man väljer.')),
         li(r'Ekvationerna beskriver samma linje',
            p(r'Alla talpar som uppfyller den ena ekvationen uppfyller också den andra. Systemet har oändligt många '
              r'lösningar.'))],
        r'Systemet har oändligt många lösningar.',
        r'Finns det något \(x\) kvar i likheten?',
        t=g['t'].replace('Han säger', 'Kim säger'))


def u_1_1228(g):
    return en(
        [li(r'Den andra ekvationens vänsterled är 4 gånger den förstas', mt(r'4(3x-y)=12x-4y')),
         li(r'Samma linje kräver att även högerledet är 4 gånger så stort', mt(r'c=4\cdot2=8'))],
        r'\(c=8\)',
        r'Med vilket tal har den första ekvationen multiplicerats?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
