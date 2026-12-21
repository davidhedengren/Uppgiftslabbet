r"""Kvalitetslyft fas 5, Ma2c: additionsmetoden, första delen 1.27–1.352 (25 uppgifter, 2026-12-21).

Facit var löpande text med ⇒-kedjor och mallrader (”Addera ekvationerna. y-termerna tar då ut varandra: \((6)x=18\)”,
”Insättning ger \(y=-1\)”), och insättningen saknades ofta. Nu är facit steglistor där rubriken säger vilken
ekvation som multipliceras eller adderas och vilken variabel som försvinner, insättningen står med och en kontroll
avslutar. 1.61 löser \(a^2-a-6=0\) med pq-formeln, 1.149 har ett facit per del, och 1.173 och 1.237 använder
\(v\) och \(b\) för antalet biljetter. Ledtrådar har formler som matematik. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-additionsmetoden-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'additionsmetoden'
ADD = 'Additionsmetoden'
PQ = r'x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def system(e1, e2):
    return mt(rf'\begin{{cases}}{e1}\\{e2}\end{{cases}}')


def u_1_27(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(3y\) och \(-3y\) ut varandra',
            *rader(r'(4x+3y)+(2x-3y)=5+7', r'6x=12', r'x=2')),
         li(r'Sätt in \(x=2\) i \(2x-3y=7\)', *rader(r'2\cdot2-3y=7', r'-3y=3', r'y=-1')),
         li(r'Kontroll i \(4x+3y=5\)', mt(r'4\cdot2+3\cdot(-1)=5'))],
        xy(2, -1))


def u_1_61(g):
    return en(
        [li(rf'{ADD}: multiplicera den första ekvationen med \(a-1\) och den andra med 2',
            *rader(r'a(a-1)x+2(a-1)y=8(a-1)', r'6x+2(a-1)y=18'),
            p(r'Om \(a=1\) blir den andra ekvationen \(3x=9\), och systemet har en enda lösning. Därför går det '
              r'att anta \(a\ne1\).')),
         li(r'Subtrahera, så att \(y\)-termerna tar ut varandra', *rader(r'\bigl(a(a-1)-6\bigr)x=8(a-1)-18',
                                                                       r'(a^2-a-6)x=8a-26')),
         li(r'Ingen entydig lösning när koefficienten framför \(x\) är 0', mt(r'a^2-a-6=0')),
         li(r'pq-formeln med \(p=-1\) och \(q=-6\)',
            *rader(r'a=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}', r'a=0{,}5\pm\sqrt{0{,}25+6}',
                   r'a=0{,}5\pm2{,}5'),
            p(r'Rötterna är \(a=3\) och \(a=-2\).')),
         li(r'Kontroll: med \(a=3\) och \(a=-2\) blir linjerna parallella',
            p(r'\(a=3\): ekvationerna blir \(3x+2y=8\) och \(3x+2y=9\). Samma vänsterled men olika högerled, så '
              r'systemet saknar lösning.'),
            p(r'\(a=-2\): ekvationerna blir \(-2x+2y=8\) och \(3x-3y=9\), alltså \(y=x+4\) och \(y=x-3\). '
              r'Linjerna är parallella, och systemet saknar lösning.'))],
        r'\(a=-2\) eller \(a=3\)')


def u_1_110(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(3y\) och \(-3y\) ut varandra', *rader(r'6x=18', r'x=3')),
         li(r'Sätt in \(x=3\) i \(4x+3y=18\)', *rader(r'4\cdot3+3y=18', r'3y=6', r'y=2')),
         li(r'Kontroll i \(2x-3y=0\)', mt(r'2\cdot3-3\cdot2=0'))],
        xy(3, 2))


def u_1_145(g):
    return en(
        [li(r'Ahmeds väg: multiplicera \(7x-2y=18\) med 2 och addera \(3x+4y=2\)',
            *rader(r'14x-4y=36', r'(14x-4y)+(3x+4y)=36+2', r'17x=38', r'x=\frac{38}{17}')),
         li(r'Saras väg: multiplicera \(3x+4y=2\) med \(\frac12\) och addera \(7x-2y=18\)',
            *rader(r'1{,}5x+2y=1', r'(7x-2y)+(1{,}5x+2y)=18+1', r'8{,}5x=19', r'x=\frac{19}{8{,}5}=\frac{38}{17}')),
         li(r'Båda vägarna gör \(y\)-koefficienterna till motsatta tal',
            p(r'Ahmed får \(-4y\) och \(+4y\), Sara \(-2y\) och \(+2y\). Saras ekvation \(8{,}5x=19\) är Ahmeds '
              r'\(17x=38\) delad med 2, så båda ger samma \(x\).')),
         li(r'Sätt in \(x=\frac{38}{17}\) i \(3x+4y=2\)',
            *rader(r'\frac{114}{17}+4y=2', r'4y=\frac{34}{17}-\frac{114}{17}=-\frac{80}{17}', r'y=-\frac{20}{17}')),
         li(r'Kontroll i \(7x-2y=18\)', mt(r'\frac{266}{17}+\frac{40}{17}=\frac{306}{17}=18'))],
        r'Båda vägarna eliminerar \(y\) och ger \(x=\frac{38}{17}\). Lösningen är \(x=\frac{38}{17}\) och '
        r'\(y=-\frac{20}{17}\).',
        r'Båda valen kan göra \(y\)-koefficienterna motsatta. Jämför vad som händer innan du räknar färdigt.')


def u_1_146(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra', *rader(r'10x=40', r'x=4')),
         li(r'Sätt in \(x=4\) i \(7x+y=31\)', *rader(r'28+y=31', r'y=3')),
         li(r'Kontroll i \(3x-y=9\)', mt(r'3\cdot4-3=9'))],
        xy(4, 3))


def u_1_147(g):
    return en(
        [li(rf'{ADD}: multiplicera med 5 och 3, så att \(y\)-termerna blir \(15y\) och \(-15y\)',
            *rader(r'20x+15y=85', r'18x-15y=21')),
         li(r'Addera ekvationerna', *rader(r'38x=106', r'x=\frac{106}{38}=\frac{53}{19}')),
         li(r'Sätt in \(x=\frac{53}{19}\) i \(4x+3y=17\)',
            *rader(r'\frac{212}{19}+3y=17', r'3y=\frac{323}{19}-\frac{212}{19}=\frac{111}{19}', r'y=\frac{37}{19}')),
         li(r'Kontroll i \(6x-5y=7\)', mt(r'\frac{318}{19}-\frac{185}{19}=\frac{133}{19}=7'))],
        r'\(x=\frac{53}{19}\) och \(y=\frac{37}{19}\)',
        r'Minsta gemensamma multipel för 3 och 5 är 15. Gör därför \(y\)-koefficienterna till \(+15\) och \(-15\).')


def u_1_148(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(3y\) och \(-3y\) ut varandra', *rader(r'7x=21', r'x=3')),
         li(r'Sätt in \(x=3\) i \(2x+3y=7\)', *rader(r'6+3y=7', r'3y=1', r'y=\frac13')),
         li(r'Kontroll i \(5x-3y=14\)', mt(r'15-3\cdot\frac13=15-1=14'))],
        r'\(x=3\) och \(y=\frac13\)')


def u_1_149(g):
    ut = delf(
        g,
        ([li(r'Jämför \(y\)-termerna: \(6y\) är dubbelt så mycket som \(3y\)',
             p(r'Linjerna är parallella om också \(x\)-termen är dubbelt så stor, alltså om \(a=2\cdot2=4\).')),
          li(r'Med \(a\ne4\) har linjerna olika riktningskoefficienter',
             p(r'Den första linjen har \(k=-\frac23\) och den andra \(k=-\frac{a}{6}\). De är lika bara när '
               r'\(a=4\). Annars skär linjerna varandra i en punkt, vilket \(k\) som helst.'))],
         r'Exakt en lösning när \(a\ne4\), för alla \(k\).'),
        ([li(r'Med \(a=4\) är vänsterledet \(4x+6y\) dubbelt så stort som \(2x+3y\)',
             p(r'Den första ekvationen gånger 2 blir:'), mt(r'4x+6y=14')),
          li(r'Om \(k\ne14\) har ekvationerna samma vänsterled men olika högerled',
             p(r'Då är linjerna parallella och olika, och ingen punkt ligger på båda.'))],
         r'Ingen lösning när \(a=4\) och \(k\ne14\).'),
        ([li(r'Med \(a=4\) och \(k=14\) är den andra ekvationen den första gånger 2', mt(r'4x+6y=14'),
             p('Båda ekvationerna beskriver samma linje, så varje punkt på linjen är en lösning.'))],
         r'Oändligt många lösningar när \(a=4\) och \(k=14\).'))
    ut['ledtrad'] = p(r'Undersök först när den andra ekvationens vänsterled är dubbelt så stort som den första '
                      r'ekvationens vänsterled.')
    return ut


def u_1_150(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(-3y\) och \(3y\) ut varandra', *rader(r'9x=20',
                                                                                         r'x=\frac{20}{9}')),
         li(r'Sätt in \(x=\frac{20}{9}\) i \(2x+3y=9\)',
            *rader(r'\frac{40}{9}+3y=9', r'3y=\frac{81}{9}-\frac{40}{9}=\frac{41}{9}', r'y=\frac{41}{27}')),
         li(r'Kontroll i \(7x-3y=11\)', mt(r'\frac{140}{9}-\frac{41}{9}=\frac{99}{9}=11'))],
        r'\(x=\frac{20}{9}\) och \(y=\frac{41}{27}\)', r'Addera ekvationerna så att \(y\)-termerna försvinner.')


def u_1_169(g):
    return en(
        [li(rf'{ADD}: multiplicera \(x-y=5\) med 2, så att \(y\)-termerna blir \(2y\) och \(-2y\)',
            mt(r'2x-2y=10')),
         li(r'Addera \(2x-2y=10\) och \(3x+2y=10\)', *rader(r'5x=20', r'x=4')),
         li(r'Sätt in \(x=4\) i \(x-y=5\)', *rader(r'4-y=5', r'y=-1')),
         li(r'Kontroll i \(3x+2y=10\)', mt(r'3\cdot4+2\cdot(-1)=10'))],
        xy(4, -1), r'Multiplicera en av ekvationerna så att \(y\)-termerna får motsatta koefficienter.')


def u_1_170(g):
    return en(
        [li(rf'{ADD}: multiplicera \(2x-y=0\) med 2', mt(r'4x-2y=0')),
         li(r'Addera \(4x-2y=0\) och \(3x+2y=14\)', *rader(r'7x=14', r'x=2')),
         li(r'Sätt in \(x=2\) i \(2x-y=0\)', *rader(r'4-y=0', r'y=4')),
         li(r'Kontroll i \(3x+2y=14\)', mt(r'3\cdot2+2\cdot4=14'))],
        xy(2, 4), r'Multiplicera den andra ekvationen med 2 så blir \(y\)-koefficienterna motsatta.')


def u_1_171(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(2y\) och \(-2y\) ut varandra', *rader(r'8x=24', r'x=3')),
         li(r'Sätt in \(x=3\) i \(3x-2y=5\)', *rader(r'9-2y=5', r'-2y=-4', r'y=2')),
         li(r'Kontroll i \(5x+2y=19\)', mt(r'5\cdot3+2\cdot2=19'))],
        xy(3, 2), r'Addera ekvationerna direkt så försvinner \(y\).')


def u_1_172(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(2y\) och \(-2y\) ut varandra',
            *rader(r'(5x+2y)+(3x-2y)=16+8', r'8x=24', r'x=3')),
         li(r'Sätt in \(x=3\) i \(5x+2y=16\)', *rader(r'15+2y=16', r'2y=1', r'y=0{,}5')),
         li(r'Kontroll i \(3x-2y=8\)', mt(r'3\cdot3-2\cdot0{,}5=8'))],
        r'\(x=3\) och \(y=0{,}5\)')


def u_1_173(g):
    return en(
        [li(r'Ställ upp ekvationerna med \(v\) vuxenbiljetter och \(b\) barnbiljetter', system(r'v+b=6',
                                                                                             r'90v+45b=450')),
         li(rf'{ADD}: multiplicera \(v+b=6\) med 45', mt(r'45v+45b=270')),
         li(r'Subtrahera \(45v+45b=270\) från \(90v+45b=450\)', *rader(r'45v=180', r'v=4')),
         li(r'Sätt in \(v=4\) i \(v+b=6\)', mt(r'b=6-4=2'), p(r'Kontroll: \(4\cdot90+2\cdot45=450\) kr.'))],
        '4 vuxenbiljetter och 2 barnbiljetter',
        r'Låt \(v\) vara antalet vuxenbiljetter och \(b\) antalet barnbiljetter.')


def u_1_174(g):
    return en(
        [li(rf'{ADD}: multiplicera med 5 och 3, så att \(y\)-termerna blir \(15y\) och \(-15y\)',
            *rader(r'20x+15y=55', r'18x-15y=21')),
         li('Addera ekvationerna', *rader(r'38x=76', r'x=2')),
         li(r'Sätt in \(x=2\) i \(4x+3y=11\)', *rader(r'8+3y=11', r'y=1')),
         li(r'Kontroll i \(6x-5y=7\)', mt(r'6\cdot2-5\cdot1=7'))],
        xy(2, 1),
        r'Minsta gemensamma multipel för 3 och 5 är 15. Gör därför \(y\)-koefficienterna till \(+15\) och \(-15\).')


def u_1_175(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra', *rader(r'6x=9', r'x=\frac32')),
         li(r'Sätt in \(x=\frac32\) i \(4x+y=5\)', *rader(r'4\cdot\frac32+y=5', r'6+y=5', r'y=-1')),
         li(r'Kontroll i \(2x-y=4\)', mt(r'2\cdot\frac32-(-1)=3+1=4'))],
        r'\(x=\frac32\) och \(y=-1\)')


def u_1_176(g):
    return en(
        [li(rf'{ADD}: multiplicera \(x-y=-1\) med 2', mt(r'2x-2y=-2')),
         li(r'Addera \(2x-2y=-2\) och \(3x+2y=12\)', *rader(r'5x=10', r'x=2')),
         li(r'Sätt in \(x=2\) i \(x-y=-1\)', *rader(r'2-y=-1', r'y=3')),
         li(r'Kontroll i \(3x+2y=12\)', mt(r'3\cdot2+2\cdot3=12'))],
        xy(2, 3), r'Multiplicera en av ekvationerna så att \(y\)-termerna får motsatta koefficienter.')


def u_1_195(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(2y\) och \(-2y\) ut varandra', mt(r'(a+3)x=16')),
         li(r'Sätt in \(x=2\)', *rader(r'2(a+3)=16', r'a+3=8', r'a=5')),
         li(r'Sätt in \(x=2\) i \(3x-2y=6\)', *rader(r'6-2y=6', r'y=0')),
         li(r'Kontroll i \(ax+2y=10\) med \(a=5\)', mt(r'5\cdot2+2\cdot0=10'))],
        r'\(a=5\) och \(y=0\)')


def u_1_237(g):
    return en(
        [li(r'Ställ upp ekvationerna med \(v\) vuxenbiljetter och \(b\) barnbiljetter', system(r'v+b=6',
                                                                                             r'150v+80b=760')),
         li(rf'{ADD}: multiplicera \(v+b=6\) med 80', mt(r'80v+80b=480')),
         li(r'Subtrahera \(80v+80b=480\) från \(150v+80b=760\)', *rader(r'70v=280', r'v=4')),
         li(r'Sätt in \(v=4\) i \(v+b=6\)', mt(r'b=6-4=2'), p(r'Kontroll: \(4\cdot150+2\cdot80=760\) kr.'))],
        '4 vuxenbiljetter och 2 barnbiljetter',
        r'Låt \(v\) vara antalet vuxenbiljetter och \(b\) antalet barnbiljetter.')


def u_1_238(g):
    return en(
        [li(r'Minsta gemensamma multipel för 3 och 2 är 6',
            p(r'Multiplicera den första ekvationen med 2 och den andra med 3, så blir \(y\)-termerna \(6y\) och '
              r'\(-6y\):'), *rader(r'4x+6y=14', r'15x-6y=24')),
         li(rf'{ADD}: addera ekvationerna', *rader(r'19x=38', r'x=2')),
         li(r'Sätt in \(x=2\) i \(2x+3y=7\)', *rader(r'4+3y=7', r'3y=3', r'y=1')),
         li(r'Kontroll i \(5x-2y=8\)', mt(r'5\cdot2-2\cdot1=8'))],
        r'Multiplikatorerna är 2 och 3, och lösningen är \(x=2\) och \(y=1\).',
        r'För att eliminera \(y\) behöver koefficienterna 3 och \(-2\) bli motsatta tal. Utgå från deras minsta '
        r'gemensamma multipel.')


def u_1_275(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra',
            *rader(r'(4x+y)+(2x-y)=18+0', r'6x=18', r'x=3')),
         li(r'Sätt in \(x=3\) i \(2x-y=0\)', *rader(r'6-y=0', r'y=6')),
         li(r'Kontroll i \(4x+y=18\)', mt(r'4\cdot3+6=18'))],
        xy(3, 6), r'Addera ekvationerna. Koefficienterna framför \(y\) är redan motsatta tal.')


def u_1_276(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra', *rader(r'6x=3', r'x=\frac12')),
         li(r'Sätt in \(x=\frac12\) i \(4x+y=5\)', *rader(r'2+y=5', r'y=3')),
         li(r'Kontroll i \(2x-y=-2\)', mt(r'2\cdot\frac12-3=-2'))],
        r'\(x=\frac12\) och \(y=3\)')


def u_1_308(g):
    return en(
        [li(r'Koefficienterna framför \(y\) är 3 och \(-3\): addera ekvationerna', *rader(r'6x=18', r'x=3')),
         li(r'Sätt in \(x=3\) i \(2x-3y=0\)', *rader(r'6-3y=0', r'3y=6', r'y=2')),
         li(r'Kontroll i \(4x+3y=18\)', mt(r'4\cdot3+3\cdot2=18'))],
        xy(3, 2), r'Koefficienterna framför \(y\) är 3 och \(-3\). Addera ekvationerna så försvinner \(y\).')


def u_1_334(g):
    return en(
        [li(r'Inför \(u=\frac1x\) och \(v=\frac1y\): systemet blir linjärt', system(r'u+2v=4', r'3u-v=5')),
         li(rf'{ADD}: multiplicera \(3u-v=5\) med 2 och addera', *rader(r'6u-2v=10', r'(u+2v)+(6u-2v)=4+10',
                                                                       r'7u=14', r'u=2')),
         li(r'Sätt in \(u=2\) i \(u+2v=4\)', *rader(r'2+2v=4', r'v=1')),
         li(r'Gå tillbaka till \(x\) och \(y\): \(x=\frac1u\) och \(y=\frac1v\)', *rader(r'x=\frac12', r'y=1')),
         li(r'Kontroll i det givna systemet', *rader(r'\frac{1}{0{,}5}+\frac21=2+2=4', r'\frac{3}{0{,}5}-\frac11=6-1=5'))],
        r'\(x=\frac12\) och \(y=1\)')


def u_1_352(g):
    return en(
        [li(r'Inför \(u=\frac1x\) och \(v=\frac1y\): systemet blir linjärt', system(r'2u+3v=2', r'4u-3v=1')),
         li(rf'{ADD}: addera ekvationerna, så tar \(3v\) och \(-3v\) ut varandra', *rader(r'6u=3', r'u=\frac12')),
         li(r'Sätt in \(u=\frac12\) i \(2u+3v=2\)', *rader(r'1+3v=2', r'v=\frac13')),
         li(r'Gå tillbaka till \(x\) och \(y\): \(x=\frac1u\) och \(y=\frac1v\)', *rader(r'x=2', r'y=3')),
         li(r'Kontroll i det givna systemet', *rader(r'\frac22+\frac33=2', r'\frac42-\frac33=1'))],
        r'\(x=2\) och \(y=3\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
