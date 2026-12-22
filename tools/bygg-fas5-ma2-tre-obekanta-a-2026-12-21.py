r"""Kvalitetslyft fas 5, Ma2c: ekvationssystem med tre obekanta, första delen 1.32–1.345 (28 uppgifter, 2026-12-21).

Facit var rader utan rubriker med ⇒-kedjor, och 1.291 och 1.295 hade bara en beskrivning av metoden (”Eliminera z
… Sätt sedan in för att få z.”) utan någon räkning. Nu är facit steglistor där rubriken säger vilka ekvationer som
adderas eller subtraheras och vilken variabel som försvinner. Varje steg har en rad per beräkning, och en kontroll
i den ekvation som inte användes sist avslutar. 1.268 adderar alla tre ekvationerna, och 1.77 klarar sig utan en
hjälpvariabel. Textuppgifterna börjar med vad variablerna står för. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-tre-obekanta-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'ekvationssystem_tre_obekanta'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xyz(x, y, z):
    return rf'\(x={x}\), \(y={y}\) och \(z={z}\)'


def system(*e):
    return mt(r'\begin{cases}' + r'\\'.join(e) + r'\end{cases}')


def u_1_32(g):
    return en(
        [li(r'Låt \(v\), \(u\) och \(b\) vara antalet vuxen-, ungdoms- och barnbiljetter',
            system(r'v+u+b=120', r'140v+90u+60b=12\,900', r'v=2b')),
         li(r'Sätt in \(v=2b\) i antalsekvationen', *rader(r'2b+u+b=120', r'u=120-3b')),
         li(r'Sätt in \(v=2b\) och \(u=120-3b\) i intäktsekvationen',
            *rader(r'280b+90(120-3b)+60b=12\,900', r'280b+10\,800-270b+60b=12\,900', r'70b=2100',
                   r'b=30')),
         li(r'Beräkna \(v\) och \(u\)', *rader(r'v=2\cdot30=60', r'u=120-3\cdot30=30')),
         li(r'Kontroll av intäkten', mt(r'140\cdot60+90\cdot30+60\cdot30=12\,900'))],
        r'60 vuxenbiljetter, 30 ungdomsbiljetter och 30 barnbiljetter.',
        r'Låt \(v\), \(u\) och \(b\) vara antalen. Totalantalet, intäkten och villkoret \(v=2b\) ger tre '
        r'ekvationer.')


def u_1_33(g):
    return en(
        [li(r'Subtrahera \(x+y=7\) från \(x+y+z=12\), så försvinner \(x\) och \(y\)',
            *rader(r'(x+y+z)-(x+y)=12-7', r'z=5')),
         li(r'Sätt in \(z=5\) i \(y+z=8\)', mt(r'y=3')),
         li(r'Sätt in \(y=3\) i \(x+y=7\)', mt(r'x=4')),
         li(r'Kontroll i \(x+y+z=12\)', mt(r'4+3+5=12'))],
        xyz(4, 3, 5),
        r'Jämför den första ekvationen med den andra. Vad blir kvar om du subtraherar dem?')


def u_1_65(g):
    return en(
        [li(r'Subtrahera den andra ekvationen från den första, så försvinner \(x\) och \(z\)',
            *rader(r'2y=12-4', r'y=4')),
         li(r'Sätt in \(y=4\) i den första och den tredje ekvationen',
            *rader(r'x+z=8', r'2x-z=3')),
         li(r'Addera de två nya ekvationerna, så försvinner \(z\)', *rader(r'3x=11', r'x=\frac{11}{3}')),
         li(r'Beräkna \(z\) ur \(x+z=8\)', mt(r'z=8-\frac{11}{3}=\frac{13}{3}')),
         li(r'Kontroll i \(2x+y-z=7\)', mt(r'\frac{22}{3}+4-\frac{13}{3}=3+4=7'))],
        r'\(x=\frac{11}{3}\), \(y=4\) och \(z=\frac{13}{3}\)',
        r'Subtrahera den andra ekvationen från den första. Två variabler försvinner då på en gång.')


def u_1_74(g):
    return en(
        [li(r'Subtrahera den första ekvationen från den andra, så försvinner \(y\) och \(z\)',
            *rader(r'x=17-12', r'x=5')),
         li(r'Subtrahera den tredje ekvationen från den första, så försvinner \(x\) och \(z\)',
            *rader(r'2y=12-8', r'y=2')),
         li(r'Sätt in \(x\) och \(y\) i \(x+y+z=12\)', *rader(r'5+2+z=12', r'z=5')),
         li(r'Kontroll i \(x-y+z=8\)', mt(r'5-2+5=8'))],
        xyz(5, 2, 5),
        r'Subtrahera ekvationer parvis. Två av variablerna kan då försvinna på en gång.')


def u_1_75(g):
    return en(
        [li(r'Subtrahera \(x+z=9\) från \(x+y+z=15\), så blir bara \(y\) kvar', mt(r'y=15-9=6')),
         li(r'Sätt in \(y=6\) i \(x+y=11\)', mt(r'x=5')),
         li(r'Sätt in \(x=5\) i \(x+z=9\)', mt(r'z=4')),
         li(r'Kontroll i \(x+y+z=15\)', mt(r'5+6+4=15'))],
        xyz(5, 6, 4),
        r'Vilken variabel blir kvar om du subtraherar \(x+z=9\) från den första ekvationen?')


def u_1_77(g):
    return en(
        [li(r'Låt \(x\), \(y\) och \(z\) vara antalet biljetter för 60, 100 och 150 kr',
            system(r'x+y+z=50', r'60x+100y+150z=4700', r'60x=150z')),
         li(r'Den tredje ekvationen ger \(x\) uttryckt i \(z\)', mt(r'x=\frac{150z}{60}=2{,}5z')),
         li(r'Sätt in \(x=2{,}5z\) i antalsekvationen', *rader(r'2{,}5z+y+z=50', r'y=50-3{,}5z')),
         li(r'Intäkterna \(60x\) och \(150z\) är lika stora, så tillsammans är de \(300z\)',
            mt(r'100y+300z=4700')),
         li(r'Sätt in \(y=50-3{,}5z\)',
            *rader(r'100(50-3{,}5z)+300z=4700', r'5000-350z+300z=4700', r'-50z=-300', r'z=6')),
         li(r'Beräkna \(x\) och \(y\)', *rader(r'x=2{,}5\cdot6=15', r'y=50-3{,}5\cdot6=29')),
         li(r'Kontroll av intäkterna', *rader(r'60\cdot15=900', r'100\cdot29=2900', r'150\cdot6=900'),
            p(r'Summan är \(900+2900+900=4700\) kr, och 60- och 150-kronorsbiljetterna ger lika mycket.'))],
        r'15 biljetter för 60 kr, 29 för 100 kr och 6 för 150 kr.',
        r'Låt antalen vara \(x\), \(y\) och \(z\). Utöver antal och intäkt ger villkoret om lika stora intäkter '
        r'ekvationen \(60x=150z\).')


def u_1_78(g):
    return en(
        [li(r'Subtrahera den första ekvationen från den andra, så försvinner \(z\)',
            *rader(r'x-2y=6-6', r'x=2y')),
         li(r'Lös ut \(z\) ur den första ekvationen', mt(r'z=6-x-y=6-3y')),
         li(r'Sätt in \(x=2y\) och \(z=6-3y\) i den tredje ekvationen',
            *rader(r'2y+3y-2(6-3y)=-1', r'11y-12=-1', r'y=1')),
         li(r'Beräkna \(x\) och \(z\)', *rader(r'x=2\cdot1=2', r'z=6-3\cdot1=3')),
         li(r'Kontroll i \(x+3y-2z=-1\)', mt(r'2+3-6=-1'))],
        xyz(2, 1, 3),
        r'Subtrahera två av ekvationerna så att \(z\) försvinner. Då får du ett enkelt samband mellan \(x\) och '
        r'\(y\).')


def u_1_131(g):
    return en(
        [li(r'Addera de två första ekvationerna, så försvinner \(y\)',
            *rader(r'3x+2z=6+3', r'3x+2z=9')),
         li(r'Jämför med den tredje ekvationen \(3x+2z=c\)',
            p(r'Med \(c=9\) ger den tredje ekvationen ingen ny information. Två ekvationer med tre obekanta har '
              r'oändligt många lösningar.')),
         li(r'Med \(c\ne9\) säger ekvationerna emot varandra',
            p(r'De två första ekvationerna kräver \(3x+2z=9\), men den tredje kräver \(3x+2z=c\). Inga tal kan '
              r'uppfylla båda, så systemet saknar lösning.'))],
        r'\(c=9\) ger oändligt många lösningar. För \(c\ne9\) saknar systemet lösning.',
        r'Försök bilda vänsterledet i den tredje ekvationen genom att kombinera de två första.')


def u_1_163(g):
    return en(
        [li(r'Uttryck \(x\) och \(z\) med \(y\) ur de två sista ekvationerna', *rader(r'x=y+2', r'z=y-1')),
         li(r'Sätt in i \(x+y+z=10\)', *rader(r'(y+2)+y+(y-1)=10', r'3y+1=10', r'y=3')),
         li(r'Beräkna \(x\) och \(z\)', *rader(r'x=3+2=5', r'z=3-1=2')),
         li(r'Kontroll i \(x+y+z=10\)', mt(r'5+3+2=10'))],
        xyz(5, 3, 2),
        r'De två sista ekvationerna ger \(x\) och \(z\) uttryckta med \(y\). Sätt in båda i den första.')


def u_1_164(g):
    return en(
        [li(r'Subtrahera \(x+y=9\) från \(x+y+z=15\), så blir bara \(z\) kvar', mt(r'z=15-9=6')),
         li(r'Sätt in \(z=6\) i \(y+z=11\)', mt(r'y=5')),
         li(r'Sätt in \(y=5\) i \(x+y=9\)', mt(r'x=4')),
         li(r'Kontroll i \(x+y+z=15\)', mt(r'4+5+6=15'))],
        xyz(4, 5, 6),
        r'Subtrahera ekvationen \(x+y=9\) från \(x+y+z=15\) för att få \(z\) direkt.')


def u_1_165(g):
    return en(
        [li(r'Låt \(x\), \(y\) och \(z\) vara antalet smörgåsar, sallader och soppor',
            system(r'x+y+z=90', r'55x+70y+45z=5200', r'y=z+10')),
         li(r'Sätt in \(y=z+10\) i antalsekvationen', *rader(r'x+(z+10)+z=90', r'x=80-2z')),
         li(r'Sätt in \(x\) och \(y\) i intäktsekvationen',
            *rader(r'55(80-2z)=4400-110z', r'70(z+10)=70z+700'),
            p(r'Med \(45z\) blir intäkten'),
            *rader(r'5100+5z=5200', r'5z=100', r'z=20')),
         li(r'Beräkna \(y\) och \(x\)', *rader(r'y=20+10=30', r'x=80-2\cdot20=40')),
         li(r'Kontroll av intäkten', mt(r'55\cdot40+70\cdot30+45\cdot20=5200'))],
        r'40 smörgåsar, 30 sallader och 20 soppor.',
        r'Låt variablerna stå för antalet av varje rätt. Skriv en ekvation för antalet, en för intäkten och en för '
        r'skillnaden mellan sallader och soppor.')


def u_1_166(g):
    return en(
        [li(r'Subtrahera den första ekvationen från den andra, så försvinner \(z\)',
            *rader(r'x-2y=0', r'x=2y')),
         li(r'Addera den första och den tredje ekvationen, så försvinner \(z\) igen', mt(r'2x+3y=7')),
         li(r'Sätt in \(x=2y\) i \(2x+3y=7\)', *rader(r'4y+3y=7', r'y=1', r'x=2')),
         li(r'Beräkna \(z\) ur \(x+y+z=6\)', mt(r'z=6-2-1=3')),
         li(r'Kontroll i \(x+2y-z=1\)', mt(r'2+2-3=1'))],
        xyz(2, 1, 3),
        r'Eliminera \(z\) genom att kombinera den första ekvationen med var och en av de två andra.')


def u_1_167(g):
    return en(
        [li(r'Subtrahera den första ekvationen från den andra, så försvinner \(z\)', mt(r'x-2y=-1')),
         li(r'Addera den första och den tredje ekvationen, så försvinner \(z\) igen', mt(r'2x+3y=12')),
         li(r'Sätt in \(x=2y-1\) i \(2x+3y=12\)', *rader(r'2(2y-1)+3y=12', r'7y=14', r'y=2', r'x=3')),
         li(r'Beräkna \(z\) ur \(x+y+z=9\)', mt(r'z=9-3-2=4')),
         li(r'Kontroll i \(x+2y-z=3\)', mt(r'3+4-4=3'))],
        xyz(3, 2, 4),
        r'Skapa först två ekvationer med bara \(x\) och \(y\) genom att eliminera \(z\).')


def u_1_168(g):
    return en(
        [li(r'Uttryck \(x\) och \(z\) med \(y\) ur \(x-y=1\) och \(y-z=1\)', *rader(r'x=y+1', r'z=y-1')),
         li(r'Sätt in båda i \(x+y+z=9\)', *rader(r'(y+1)+y+(y-1)=9', r'3y=9', r'y=3')),
         li(r'Beräkna \(x\) och \(z\)', *rader(r'x=3+1=4', r'z=3-1=2')),
         li(r'Kontroll i \(x+y+z=9\)', mt(r'4+3+2=9'))],
        xyz(4, 3, 2),
        r'Från de två sista ekvationerna kan du skriva \(x\) och \(z\) med hjälp av \(y\).')


def u_1_268(g):
    return en(
        [li(r'Addera alla tre ekvationerna: varje variabel förekommer fyra gånger',
            *rader(r'4x+4y+4z=36', r'x+y+z=9')),
         li(r'Subtrahera \(x+y+z=9\) från varje ekvation',
            p(r'Från \(2x+y+z=11\):'), mt(r'x=11-9=2'),
            p(r'Från \(x+2y+z=12\):'), mt(r'y=12-9=3'),
            p(r'Från \(x+y+2z=13\):'), mt(r'z=13-9=4')),
         li(r'Kontroll i \(x+y+2z=13\)', mt(r'2+3+8=13'))],
        xyz(2, 3, 4),
        r'Varje variabel har koefficienten 2 i en ekvation och 1 i de andra. Vad händer om du adderar alla tre?')


def u_1_269(g):
    return en(
        [li(r'Låt \(u\), \(v\) och \(f\) vara antalet ungdoms-, vuxen- och familjeband',
            system(r'u+v+f=120', r'90u+150v+240f=19\,500', r'v=u+10')),
         li(r'Sätt in \(v=u+10\) i antalsekvationen', *rader(r'u+(u+10)+f=120', r'f=110-2u')),
         li(r'Sätt in \(v\) och \(f\) i intäktsekvationen',
            *rader(r'150(u+10)=150u+1500', r'240(110-2u)=26\,400-480u'),
            p(r'Med \(90u\) blir intäkten'),
            *rader(r'27\,900-240u=19\,500', r'240u=8400', r'u=35')),
         li(r'Beräkna \(v\) och \(f\)', *rader(r'v=35+10=45', r'f=110-2\cdot35=40')),
         li(r'Kontroll av intäkten', *rader(r'90\cdot35=3150', r'150\cdot45=6750', r'240\cdot40=9600'),
            p(r'Summan är \(3150+6750+9600=19\,500\) kr.'))],
        r'35 ungdomsband, 45 vuxenband och 40 familjeband.',
        r'Inför tre variabler. Du behöver en ekvation för antalet, en för intäkten och en för hur vuxen- och '
        r'ungdomsbanden hänger ihop.')


def u_1_272(g):
    return en(
        [li(r'Subtrahera den första ekvationen från den andra, så försvinner \(z\)',
            *rader(r'x-2y=13-15', r'x-2y=-2')),
         li(r'Addera den första och den tredje ekvationen, så försvinner \(z\) igen', mt(r'2x+3y=17')),
         li(r'Sätt in \(x=2y-2\) i \(2x+3y=17\)', *rader(r'2(2y-2)+3y=17', r'7y=21', r'y=3', r'x=4')),
         li(r'Beräkna \(z\) ur \(x+y+z=15\)', mt(r'z=15-4-3=8')),
         li(r'Kontroll i \(x+2y-z=2\)', mt(r'4+6-8=2'))],
        xyz(4, 3, 8),
        r'Eliminera \(z\) ur två par av ekvationer. Då får du ett system med två obekanta.')


def u_1_289(g):
    return en(
        [li(r'Den första ekvationen minus den andra ger \(z\) direkt', mt(r'z=6-5=1')),
         li(r'Sätt in \(z=1\) i \(y+z=3\)', mt(r'y=2')),
         li(r'Sätt in \(y=2\) i \(x+y=5\)', mt(r'x=3')),
         li(r'Kontroll i \(x+y+z=6\)', mt(r'3+2+1=6'))],
        xyz(3, 2, 1),
        r'Börja med att subtrahera den andra ekvationen från den första. Då får du en variabel direkt.')


def u_1_290(g):
    return en(
        [li(r'\(x+y\) är 6, så \(z\) är det som återstår av 9', mt(r'z=9-6=3')),
         li(r'\(y+z=7\) ger \(y\)', mt(r'y=7-3=4')),
         li(r'\(x+y=6\) ger \(x\)', mt(r'x=6-4=2')),
         li(r'Kontroll i \(x+y+z=9\)', mt(r'2+4+3=9'))],
        xyz(2, 4, 3),
        r'Jämför den första ekvationen med \(x+y=6\). Vad måste \(z\) vara?')


def u_1_291(g):
    return en(
        [li(r'Addera den första och den tredje ekvationen, så försvinner \(z\)',
            *rader(r'2x+3y=6+3', r'2x+3y=9')),
         li(r'Subtrahera den första ekvationen från den andra, så försvinner \(z\) igen',
            *rader(r'x-2y=7-6', r'x-2y=1')),
         li(r'Sätt in \(x=2y+1\) i \(2x+3y=9\)', *rader(r'2(2y+1)+3y=9', r'7y=7', r'y=1', r'x=3')),
         li(r'Beräkna \(z\) ur \(x+y+z=6\)', mt(r'z=6-3-1=2')),
         li(r'Kontroll i \(2x-y+z=7\)', mt(r'6-1+2=7'))],
        xyz(3, 1, 2),
        r'Eliminera samma variabel ur två par av ekvationer. Vilken variabel har motsatta tecken?')


def u_1_292(g):
    return en(
        [li(r'En ekvation för varje köp', system(r'2x+y+z=37', r'x+3y=36', r'x+y+2z=30')),
         li(r'Lös ut \(x\) ur \(x+3y=36\) och sätt in i den första ekvationen',
            *rader(r'x=36-3y', r'2(36-3y)+y+z=37', r'z=5y-35')),
         li(r'Sätt in \(x\) och \(z\) i den tredje ekvationen',
            *rader(r'(36-3y)+y+2(5y-35)=30', r'8y-34=30', r'y=8')),
         li(r'Beräkna \(x\) och \(z\)', *rader(r'x=36-3\cdot8=12', r'z=5\cdot8-35=5')),
         li(r'Kontroll: två kaffe, en bulle och en kaka', mt(r'2\cdot12+8+5=37'))],
        r'Kaffe 12 kr, bulle 8 kr och kaka 5 kr',
        r'Ställ upp en ekvation för varje köp. Den andra ekvationen har bara två variabler.')


def u_1_293(g):
    return en(
        [li(r'Addera den första och den andra ekvationen, så försvinner \(y\)',
            *rader(r'2x+3z=4+9', r'2x+3z=13')),
         li(r'Addera den andra och den tredje ekvationen, så försvinner \(y\) igen',
            *rader(r'4x+z=9+2', r'4x+z=11')),
         li(r'Sätt in \(z=11-4x\) i \(2x+3z=13\)',
            *rader(r'2x+3(11-4x)=13', r'2x+33-12x=13', r'-10x=-20', r'x=2'),
            p(r'Då är \(z=11-4\cdot2=3\).')),
         li(r'Sätt in \(x\) och \(z\) i den första ekvationen', *rader(r'2+y+3=4', r'y=-1')),
         li(r'Kontroll i \(3x+y-z=2\)', mt(r'6-1-3=2'))],
        xyz(2, -1, 3),
        r'Variabeln \(y\) har koefficienterna 1, \(-1\) och 1. Vilka ekvationer kan du addera för att bli av med '
        r'den?')


def u_1_294(g):
    return en(
        [li(r'En ekvation för varje köp', system(r'x+y+z=47', r'2x+y=52', r'x+2z=44')),
         li(r'Den andra och den tredje ekvationen ger \(y\) och \(z\) uttryckt i \(x\)',
            *rader(r'y=52-2x', r'z=\frac{44-x}{2}')),
         li(r'Sätt in i den första ekvationen och multiplicera båda leden med 2',
            *rader(r'x+(52-2x)+\frac{44-x}{2}=47', r'2x+104-4x+44-x=94', r'-3x=-54', r'x=18')),
         li(r'Beräkna \(y\) och \(z\)', *rader(r'y=52-2\cdot18=16', r'z=\frac{44-18}{2}=13')),
         li(r'Kontroll: en av varje', mt(r'18+16+13=47'))],
        r'Glass 18 kr, läsk 16 kr och godispåse 13 kr.',
        r'Skriv en ekvation för varje köp. Två av ekvationerna har bara två variabler, så börja med att lösa ut en '
        r'variabel ur var och en av dem.')


def u_1_295(g):
    return en(
        [li(r'Addera den första och den tredje ekvationen, så försvinner \(z\)',
            *rader(r'2x+3y=6+7', r'2x+3y=13')),
         li(r'Subtrahera den andra ekvationen från den första, så försvinner \(z\) igen',
            *rader(r'-x+2y=6-2', r'-x+2y=4')),
         li(r'Sätt in \(x=2y-4\) i \(2x+3y=13\)', *rader(r'2(2y-4)+3y=13', r'7y=21', r'y=3', r'x=2')),
         li(r'Beräkna \(z\) ur \(x+y+z=6\)', mt(r'z=6-2-3=1')),
         li(r'Kontroll i \(x+2y-z=7\)', mt(r'2+6-1=7'))],
        xyz(2, 3, 1),
        r'Eliminera samma variabel ur två par av ekvationer. Vilken variabel har motsatta tecken?')


def u_1_321(g):
    return en(
        [li(r'Låt \(v\), \(u\) och \(b\) vara priset i kronor för en vuxen-, ungdoms- och barnbiljett',
            system(r'3v+2u+b=630', r'v+u+2b=340', r'2v+u+b=410')),
         li(r'Den första ekvationen minus den tredje', *rader(r'v+u=630-410', r'v+u=220')),
         li(r'Sätt in \(v+u=220\) i den andra ekvationen', *rader(r'220+2b=340', r'2b=120', r'b=60')),
         li(r'Kontroll: med \(b=60\) ger ekvationerna \(v=130\) och \(u=90\)',
            mt(r'3\cdot130+2\cdot90+60=630'))],
        r'60 kr',
        r'Subtrahera två av ekvationerna så att du får ett enkelt samband mellan \(v\) och \(u\).')


def u_1_322(g):
    return en(
        [li(r'Låt det minsta talet vara \(x\), det mellersta \(y\) och det största \(z\)',
            system(r'x+y+z=30', r'z=2x', r'y=x+2')),
         li(r'Sätt in \(y\) och \(z\) i summan', *rader(r'x+(x+2)+2x=30', r'4x+2=30', r'x=7')),
         li(r'Det största talet', mt(r'z=2\cdot7=14'),
            p(r'Talen är 7, 9 och 14, och \(7+9+14=30\).'))],
        r'14',
        r'Uttryck de två andra talen med hjälp av det minsta.')


def u_1_344(g):
    return en(
        [li(r'Sätt in varje punkt i \(y=ax^2+bx+c\)', system(r'a-b+c=8', r'a+b+c=2', r'9a+3b+c=4')),
         li(r'Den andra ekvationen minus den första, så försvinner \(a\) och \(c\)',
            *rader(r'2b=-6', r'b=-3')),
         li(r'Sätt in \(b=-3\) i den andra och den tredje ekvationen', *rader(r'a+c=5', r'9a+c=13')),
         li(r'Subtrahera \(a+c=5\) från \(9a+c=13\)', *rader(r'8a=8', r'a=1', r'c=5-1=4')),
         li(r'Kontroll: \(y=x^2-3x+4\) går genom alla tre punkterna',
            *rader(r'(-1)^2-3\cdot(-1)+4=8', r'1^2-3\cdot1+4=2', r'3^2-3\cdot3+4=4'))],
        r'\(a=1\), \(b=-3\) och \(c=4\)',
        r'Varje punkt ger en ekvation. Börja med att subtrahera de två ekvationer där \(x=\pm1\).')


def u_1_345(g):
    return en(
        [li(r'Låt hundratalssiffran vara \(h\), tiotalssiffran \(t\) och entalssiffran \(e\)',
            p(r'Talet är \(100h+10t+e\), och det omvända talet är \(100e+10t+h\).'),
            system(r'h+t+e=16', r't=h+e')),
         li(r'Sätt in \(t=h+e\) i siffersumman', *rader(r'2t=16', r't=8', r'h+e=8')),
         li(r'Talet minus det omvända talet är 396',
            p(r'Hundratalen ger \(100h-h=99h\), tiotalen tar ut varandra och entalen ger \(e-100e=-99e\).'),
            *rader(r'99h-99e=396', r'h-e=4')),
         li(r'Addera \(h+e=8\) och \(h-e=4\)', *rader(r'2h=12', r'h=6', r'e=2')),
         li(r'Kontroll: talet är 682', mt(r'682-286=396'), p(r'Dessutom är \(6+8+2=16\) och \(8=6+2\).'))],
        r'682',
        r'Skriv talet som \(100h+10t+e\). Vilket tal får man när siffrorna byter ordning?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
