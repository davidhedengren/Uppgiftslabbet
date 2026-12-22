r"""Kvalitetslyft fas 5, Ma2c: speciella ekvationssystem, första delen 1.31–1.343 (24 uppgifter, 2026-12-21).

Facit var löpande text utan rubriker, och 1.285–1.288 hade samma allmänna facit (”Skriv ekvationerna på jämförbar
form …”) oavsett system och svar. Nu är facit steglistor där rubriken säger vad som jämförs: vilken ekvation som
delas eller multipliceras, vilka \(k\) och \(m\) linjerna har och varför det ger ingen, en eller oändligt många
lösningar. Uppgifter med a), b) och c) har ett facit per del. 1.36 och 1.89 förklarar med en gemensam punkt på
\(y\)-axeln varför systemet aldrig saknar lösning. 1.31 och 1.115 tar också upp fallen där en koefficient blir 0,
och 1.343 räknar med faktorn mellan ekvationerna. I 1.130 är ”Endast svar krävs.” borttaget. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-speciella-ekvationssystem-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'speciella_ekvationssystem'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_1_31(g):
    ut = delf(
        g,
        ([li(r'Linjerna är parallella eller sammanfaller när koefficienterna är proportionella',
             *rader(r'\frac{a-1}{2}=\frac{2}{a-1}', r'(a-1)^2=4', r'a-1=2\ \text{ eller }\ a-1=-2'),
             p(r'Det ger \(a=3\) eller \(a=-1\).')),
          li(r'För alla andra \(a\) har linjerna olika lutning',
             p(r'Med \(a=1\) blir ekvationerna \(2y=4\) och \(2x=4\), som har den enda lösningen \((2,2)\). Även då '
               r'skär linjerna varandra i en punkt.'))],
         r'Exakt en lösning för alla \(a\) utom \(a=3\) och \(a=-1\).'),
        ([li(r'Med \(a=-1\) blir ekvationerna \(-2x+2y=4\) och \(2x-2y=4\)',
             p(r'På formen \(y=kx+m\):'), *rader(r'y=x+2', r'y=x-2')),
          li(r'Samma \(k\) men olika \(m\): parallella och olika linjer', p(r'Linjerna skär aldrig varandra.'))],
         r'Ingen lösning för \(a=-1\).'),
        ([li(r'Med \(a=3\) blir båda ekvationerna \(2x+2y=4\)',
             p(r'Ekvationerna är identiska, så varje punkt på linjen \(y=-x+2\) är en lösning.'))],
         r'Oändligt många lösningar för \(a=3\).'))
    ut['ledtrad'] = p(r'Jämför koefficienterna framför \(x\) och \(y\). När är de proportionella? Pröva sedan de '
                      r'värdena på \(a\) ett i taget.')
    return ut


def u_1_34(g):
    return en(
        [li(r'Dela \(2y=4x+8\) med 2', mt(r'y=2x+4'), p(r'Det är samma ekvation som den första.')),
         li(r'Ekvationerna beskriver samma linje',
            p(r'Varje punkt på linjen är en lösning, till exempel \((0,4)\) och \((1,6)\).'))],
        r'Oändligt många lösningar.',
        r'Dela den andra ekvationen med 2 och jämför den med den första.')


def u_1_35(g):
    return en(
        [li(r'Den andra ekvationens vänsterled är dubbelt så stort som den första',
            p(r'\((a+1)x\) gånger 2 blir \(2(a+1)x\), och \(2y\) gånger 2 blir \(4y\). Det gäller vilket '
              r'värde \(a\) än har.')),
         li(r'Multiplicera den första ekvationen med 2', mt(r'2(a+1)x+4y=10'),
            p(r'Med \(b=10\) är ekvationerna samma, och systemet har oändligt många lösningar.')),
         li(r'Med \(b\ne10\) har ekvationerna samma vänsterled men olika högerled',
            p(r'Samma uttryck kan inte vara både 10 och \(b\). Linjerna är parallella och olika, och systemet saknar '
              r'lösning.'))],
        r'Oändligt många lösningar för alla \(a\) när \(b=10\). Ingen lösning för alla \(a\) när \(b\ne10\).',
        r'Jämför den andra ekvationens vänsterled med den första. När beskriver ekvationerna samma linje, och när '
        r'säger de emot varandra?')


def u_1_36(g):
    return en(
        [li(r'Dela \(2y=6x+4\) med 2', mt(r'y=3x+2')),
         li(r'Båda linjerna går genom \((0,2)\)',
            p(r'Linjerna \(y=ax+2\) och \(y=3x+2\) har samma \(m=2\). Punkten \((0,2)\) ligger alltid på båda, så '
              r'systemet har alltid minst en lösning.')),
         li(r'\(a=3\) ger samma linje, andra \(a\) ger en skärningspunkt',
            p(r'Inget värde på \(a\) gör linjerna parallella och olika.'))],
        r'Det finns inget sådant värde på \(a\).',
        r'Skriv om den andra ekvationen på formen \(y=kx+m\). För ingen lösning måste linjerna vara parallella men '
        r'olika.')


def u_1_63(g):
    return en(
        [li(r'Vänsterledet i den andra ekvationen är den första gånger 2',
            p(r'\((a-2)x\) gånger 2 blir \(2(a-2)x\), och \(3y\) gånger 2 blir \(6y\). Det gäller för alla '
              r'\(a\).')),
         li(r'Samma linje när även högerledet är dubbelt: \(b=2\cdot6\)', mt(r'b=12'),
            p(r'Då har systemet oändligt många lösningar, vilket \(a\) som helst.')),
         li(r'Med \(b\ne12\) säger ekvationerna emot varandra',
            p(r'Samma vänsterled ska vara både 12 och \(b\). Linjerna är parallella och olika, och systemet saknar '
              r'lösning.'))],
        r'Oändligt många lösningar: alla \(a\) och \(b=12\). Ingen lösning: alla \(a\) och \(b\ne12\).',
        r'Den andra ekvationens vänsterled är alltid dubbelt så stort som den första. Jämför därför bara vad som '
        r'måste gälla för högerleden.')


def u_1_81(g):
    return delf(
        g,
        ([li(r'Dela \(2y=4x+6\) med 2', mt(r'y=2x+3'), p(r'Det är samma ekvation som den första.')),
          li(r'Samma linje: varje punkt på linjen är en lösning')],
         r'Oändligt många lösningar.',
         r'Dela den andra ekvationen med 2 och jämför med den första.'),
        ([li(r'Båda linjerna har \(k=-1\) men olika \(m\), 4 och \(-1\)',
             p(r'Linjerna är parallella och olika och skär aldrig varandra.'))],
         r'Ingen lösning.',
         r'Jämför \(k\) och \(m\) i de två ekvationerna.'),
        ([li(r'Skriv ekvationerna på formen \(y=kx+m\)', *rader(r'y=-x+5', r'y=2x-1')),
          li(r'Olika \(k\), \(-1\) och 2, så linjerna skär varandra en gång',
             p(r'Skärningspunkten är \((2,3)\), eftersom \(2+3=5\) och \(2\cdot2-3=1\).'))],
         r'En lösning.',
         r'Lös ut \(y\) ur båda ekvationerna och jämför lutningarna.'))


def u_1_89(g):
    ut = delf(
        g,
        ([li(r'Dela \(4x+4y=12\) med 2', mt(r'2x+2y=6'),
             p(r'Nu har ekvationerna samma \(y\)-term och samma högerled.')),
          li(r'Ekvationerna blir samma när \(x\)-termerna är lika', *rader(r'a-1=2', r'a=3'))],
         r'\(a=3\)'),
        ([li(r'Båda linjerna går alltid genom \((0,3)\)',
             p(r'Med \(x=0\) ger båda ekvationerna \(2y=6\), så \(y=3\). Det gäller vilket \(a\) som helst.')),
          li(r'Linjer med en gemensam punkt kan inte vara parallella och olika',
             p(r'Antingen är de samma linje (\(a=3\)), eller så skär de varandra i \((0,3)\).'))],
         r'Båda linjerna går alltid genom \((0,3)\), så systemet har alltid minst en lösning.'))
    ut['ledtrad'] = p(r'För oändligt många lösningar måste de två ekvationerna beskriva samma linje. Pröva vad '
                      r'ekvationerna ger när \(x=0\).')
    return ut


def u_1_91(g):
    return en(
        [li(r'Båda linjerna har \(k=-3\)', p(r'De skär \(y\)-axeln i \((0,1)\) och \((0,-5)\).')),
         li(r'Parallella och olika linjer möts aldrig',
            p(r'Kontroll med algebra: \(-3x+1=-3x-5\) ger \(1=-5\), vilket aldrig stämmer.'))],
        r'Systemet har ingen lösning.',
        r'Jämför \(k\) och \(m\) i de två ekvationerna.')


def u_1_93(g):
    return en(
        [li(r'Dela \(3y=6x-5\) med 3', mt(r'y=2x-\frac53')),
         li(r'Parallella linjer har samma \(k\)', mt(r'a=2')),
         li(r'Olika \(m\), 2 och \(-\frac53\), så linjerna är olika',
            p(r'De skär aldrig varandra, och systemet saknar lösning.'))],
        r'\(a=2\)',
        r'Skriv om den andra ekvationen på formen \(y=kx+m\). Den första linjen ska ha samma lutning men ett annat '
        r'\(m\).')


def u_1_97(g):
    return en(
        [li(r'Dela \(2y=-6x+8\) med 2', mt(r'y=-3x+4')),
         li(r'Ekvationerna beskriver samma linje',
            p(r'Varje punkt på linjen \(y=-3x+4\) är en lösning, till exempel \((0,4)\) och \((1,1)\).'))],
        r'Systemet har oändligt många lösningar.',
        r'Dela den andra ekvationen med 2 och jämför med den första.')


def u_1_115(g):
    ut = delf(
        g,
        ([li(r'Linjerna är parallella eller sammanfaller när koefficienterna är proportionella',
             *rader(r'\frac{a+2}{2}=\frac{3}{a+3}', r'(a+2)(a+3)=6')),
          li(r'Multiplicera ut och bryt ut \(a\)', *rader(r'a^2+5a+6=6', r'a^2+5a=0', r'a(a+5)=0'),
             p(r'Det ger \(a=0\) eller \(a=-5\).')),
          li(r'Med \(a=-2\) eller \(a=-3\) blir en koefficient 0',
             p(r'Då blir den ena ekvationen \(3y=6\) eller \(2x=6\), och systemet har ändå exakt en lösning.'))],
         r'Exakt en lösning för alla \(a\) utom \(a=0\) och \(a=-5\).'),
        ([li(r'Med \(a=-5\): skriv båda ekvationerna på formen \(y=kx+m\)',
             p(r'\(-3x+3y=6\):'), mt(r'y=x+2'), p(r'\(2x-2y=6\):'), mt(r'y=x-3')),
          li(r'Samma \(k\) men olika \(m\): parallella och olika linjer', p(r'De skär aldrig varandra.'))],
         r'\(a=-5\)'),
        ([li(r'Med \(a=0\) blir båda ekvationerna \(2x+3y=6\)',
             p(r'Ekvationerna är identiska, så varje punkt på linjen är en lösning.'))],
         r'\(a=0\)'))
    return ut


def u_1_116(g):
    return en(
        [li(r'Oändligt många lösningar: ekvationerna beskriver samma linje',
            p(r'Den andra ekvationen måste vara den första gånger ett tal. Högerledet 21 är 3 gånger 7.')),
         li(r'Multiplicera den första ekvationen med 3', *rader(r'3(3x-2y)=3\cdot7', r'9x-6y=21')),
         li(r'Jämför med \(ax+by=21\)', *rader(r'a=9', r'b=-6'))],
        r'\(a=9\) och \(b=-6\).',
        r'För oändligt många lösningar måste den andra ekvationen vara den första gånger ett tal, även högerledet.')


def u_1_130(g):
    assert '<p>Endast svar krävs.</p>' in g['t']
    return en(
        [li(r'Båda linjerna har \(k=2\)', p(r'De skär \(y\)-axeln i \((0,1)\) och \((0,-3)\).')),
         li(r'Linjerna är parallella och olika', p(r'De skär aldrig varandra, så ingen punkt ligger på båda.'))],
        r'Systemet saknar lösning.',
        r'Jämför \(k\) och \(m\) i de två ekvationerna.',
        t=g['t'].replace('<p>Endast svar krävs.</p>', ''))


def u_1_141(g):
    ut = delf(
        g,
        ([li(r'Multiplicera vänsterledet med 2 men välj ett annat högerled', mt(r'6x+4y=30'),
             p(r'På linjen \(3x+2y=12\) är \(6x+4y=2\cdot12=24\). Ekvationen \(6x+4y=30\) kan därför aldrig stämma '
               r'samtidigt. Linjerna är parallella och olika.'))],
         r'Till exempel \(6x+4y=30\).'),
        ([li(r'Multiplicera hela ekvationen med 2', mt(r'6x+4y=24'),
             p(r'Det är samma linje, så varje punkt på linjen är en lösning.'))],
         r'Till exempel \(6x+4y=24\).'),
        ([li(r'Punkten \((2,3)\) ligger på \(3x+2y=12\)', mt(r'3\cdot2+2\cdot3=12')),
          li(r'Välj en annan linje genom \((2,3)\), till exempel \(x+y=5\)', mt(r'2+3=5'),
             p(r'Linjen \(x+y=5\) har \(k=-1\) och \(3x+2y=12\) har \(k=-1{,}5\). De skär varandra bara i '
               r'\((2,3)\).'))],
         r'Till exempel \(x+y=5\).'))
    ut['ledtrad'] = p(r'För a) behövs en parallell men annan linje, för b) samma linje och för c) en annan linje genom '
                      r'\((2,3)\).')
    return ut


def u_1_199(g):
    return en(
        [li(r'Dela \(2y=6x+8\) med 2', mt(r'y=3x+4')),
         li(r'Samma linje som \(y=ax+4\) när \(a=3\)', p(r'Båda linjerna har då \(k=3\) och \(m=4\).')),
         li(r'Med \(a\ne3\) har linjerna olika \(k\) men samma \(m=4\)',
            p(r'De skär varandra i en punkt, \((0,4)\). Systemet har då exakt en lösning.'))],
        r'\(a=3\). Med andra värden på \(a\) har systemet exakt en lösning, \(x=0\) och \(y=4\).',
        r'Skriv om den andra ekvationen på formen \(y=kx+m\) och jämför med den första.')


def u_1_209(g):
    return delf(
        g,
        ([li(r'Båda linjerna har \(k=3\) men olika \(m\), 1 och \(-4\)',
             p(r'Linjerna är parallella och olika och skär aldrig varandra.'))],
         r'Ingen lösning.',
         r'Har linjerna samma lutning? Jämför också var de skär \(y\)-axeln.'),
        ([li(r'Dela \(2y=4x+6\) med 2', mt(r'y=2x+3'),
             p(r'Det är samma ekvation som den andra, så ekvationerna beskriver samma linje.'))],
         r'Oändligt många lösningar.',
         r'Dela den första ekvationen med 2.'),
        ([li(r'Olika \(k\), \(-1\) och 2, så linjerna skär varandra en gång',
             p(r'Skärningspunkten är \((1,1)\), eftersom \(-1+2=1\) och \(2\cdot1-1=1\).'))],
         r'En lösning.',
         r'Jämför linjernas lutningar.'))


def u_1_218(g):
    return en(
        [li(r'Oändligt många lösningar: ekvationerna beskriver samma linje',
            p(r'Den andra ekvationen måste vara den första gånger ett tal. Högerledet 9 är \(\frac32\) gånger 6.')),
         li(r'Multiplicera den första ekvationen med \(\frac32\)',
            *rader(r'\frac32(ax+2y)=\frac32\cdot6', r'\frac32ax+3y=9')),
         li(r'Jämför med \(3x+by=9\)', *rader(r'\frac32a=3', r'a=2', r'b=3')),
         li(r'Kontroll: \(2x+2y=6\) och \(3x+3y=9\)',
            p(r'Båda ekvationerna kan delas ner till \(x+y=3\). De beskriver samma linje.'))],
        r'\(a=2\) och \(b=3\).',
        r'För oändligt många lösningar måste hela den ena ekvationen vara den andra gånger ett tal.')


def u_1_285(g):
    return en(
        [li(r'Dela \(2y=4x+2\) med 2', mt(r'y=2x+1'), p(r'Det är samma ekvation som den första.')),
         li(r'Samma \(k\) och samma \(m\): ekvationerna beskriver samma linje',
            p(r'Varje punkt på linjen \(y=2x+1\) är en lösning.'))],
        r'Systemet har oändligt många lösningar.',
        r'Dela den andra ekvationen med 2. Vad har linjerna för \(k\) och \(m\)?')


def u_1_286(g):
    return en(
        [li(r'Båda linjerna har \(k=-1\) men olika \(m\), 4 och \(-3\)',
            p(r'Linjerna är parallella och ligger 7 steg från varandra i \(y\)-led.')),
         li(r'Parallella och olika linjer skär aldrig varandra',
            p(r'Kontroll med algebra: \(-x+4=-x-3\) ger \(4=-3\), vilket aldrig stämmer.'))],
        r'Systemet har ingen lösning.',
        r'Jämför \(k\) och \(m\) i de två ekvationerna.')


def u_1_287(g):
    return en(
        [li(r'Skriv \(2x+y=6\) på formen \(y=kx+m\)', mt(r'y=-2x+6')),
         li(r'Skriv \(4x+2y=15\) på formen \(y=kx+m\)', *rader(r'2y=-4x+15', r'y=-2x+7{,}5')),
         li(r'Samma \(k=-2\) men olika \(m\), 6 och 7,5',
            p(r'Linjerna är parallella och olika och skär aldrig varandra.'))],
        r'Systemet har ingen lösning.',
        r'Lös ut \(y\) ur båda ekvationerna och jämför \(k\) och \(m\).')


def u_1_288(g):
    return en(
        [li(r'Den andra ekvationen är den första gånger 2', mt(r'2(3x-y)=2\cdot5'), mt(r'6x-2y=10')),
         li(r'Båda ekvationerna beskriver linjen \(y=3x-5\)',
            p(r'Varje punkt på linjen är en lösning, till exempel \((0,-5)\) och \((2,1)\).'))],
        r'Systemet har oändligt många lösningar.',
        r'Jämför den andra ekvationen med den första. Är den första ekvationen multiplicerad med något tal?')


def u_1_323(g):
    return en(
        [li(r'Ingen lösning när linjerna är parallella men inte sammanfaller',
            p(r'Gör \(y\)-termerna lika genom att multiplicera den andra ekvationen med 2:'), mt(r'6x+2y=8')),
         li(r'Med \(a=6\) blir vänsterleden lika men högerleden olika',
            p(r'Ekvationerna \(6x+2y=6\) och \(6x+2y=8\) kan inte stämma samtidigt.')),
         li(r'Med \(a\ne6\) har linjerna olika lutning', p(r'Då skär de varandra, och systemet har en lösning.'))],
        r'\(a=6\)',
        r'Gör \(y\)-termerna lika. När har linjerna samma lutning?')


def u_1_324(g):
    return en(
        [li(r'Oändligt många lösningar: ekvationerna beskriver samma linje',
            p(r'Vänsterledet i den andra ekvationen är det första gånger 2.')),
         li(r'Multiplicera hela den första ekvationen med 2', mt(r'4x-2y=6'),
            p(r'Den andra ekvationen är samma ekvation när \(c=6\).'))],
        r'\(c=6\)',
        r'Med vilket tal har vänsterledet i den första ekvationen multiplicerats?')


def u_1_343(g):
    assert r'\(a&gt;0\)' in g['t']
    return en(
        [li(r'Oändligt många lösningar: den andra ekvationen är den första gånger ett tal \(c\)',
            p(r'Jämför termerna i \(8x+ay=b\) med \(c\cdot(ax+2y)=c\cdot4\):'),
            *rader(r'8=c\cdot a', r'a=c\cdot2', r'b=c\cdot4')),
         li(r'Sätt in \(a=2c\) i \(8=c\cdot a\)', *rader(r'8=2c^2', r'c^2=4', r'c=2\ \text{ eller }\ c=-2')),
         li(r'Villkoret \(a\gt0\) ger \(c=2\)', *rader(r'a=2\cdot2=4', r'b=2\cdot4=8'),
            p(r'Med \(c=-2\) hade \(a=-4\) och \(b=-8\) också fungerat, men det utesluts av \(a\gt0\).')),
         li(r'Kontroll: \(4x+2y=4\) och \(8x+4y=8\)',
            p(r'Den andra ekvationen är den första gånger 2. Båda beskriver linjen \(y=-2x+2\).'))],
        r'\(a=4\) och \(b=8\)',
        r'Om systemet har oändligt många lösningar är den andra ekvationen den första gånger ett tal. Vilket tal?',
        t=g['t'].replace(r'\(a&gt;0\)', r'\(a\gt0\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
