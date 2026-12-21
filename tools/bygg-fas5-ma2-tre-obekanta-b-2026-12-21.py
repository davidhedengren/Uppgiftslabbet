r"""Kvalitetslyft fas 5, Ma2c: ekvationssystem med tre obekanta, andra delen 1.969–1.982 och 1.1182–1.1190
(23 uppgifter, 2026-12-21).

Facit var steglistor med mallrubriker (”Lös ekvationerna en i taget, börja med den som bara har en obekant”, ”Sätt in
värdet i en av ekvationerna”, ”Substitutionsmetoden: …”) och ⇒-kedjor. Nu säger rubriken vilken ekvation som används
och vad den ger, varje beräkning står på en egen rad och de flesta facit slutar med en kontroll. 1.972 sa ”båda
ekvationerna” om tre ekvationer. 1.978 förklarar varför två ekvationer inte räcker. Ledtrådarna skriver variablerna
som matematik, och 1.980 namnger variablerna i facit. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-tre-obekanta-b-2026-12-21.py [--skriv]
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


def u_1_969(g):
    return en(
        [li(r'Den nedersta ekvationen ger \(z\) direkt', mt(r'z=2')),
         li(r'Sätt in \(z=2\) i \(y+z=5\)', *rader(r'y+2=5', r'y=3')),
         li(r'Sätt in \(y=3\) och \(z=2\) i \(x+y+z=9\)', *rader(r'x+3+2=9', r'x=4'))],
        xyz(4, 3, 2),
        r'\(z\) är känt. Sätt in det i ekvationen ovanför.')


def u_1_970(g):
    return en(
        [li(r'Den första ekvationen ger \(x\) direkt', mt(r'x=1')),
         li(r'Sätt in \(x=1\) i \(x+y=4\)', *rader(r'1+y=4', r'y=3')),
         li(r'Sätt in \(x\) och \(y\) i \(x+y+z=10\)', *rader(r'1+3+z=10', r'z=6'))],
        xyz(1, 3, 6),
        r'Sätt in \(x\) i nästa ekvation och fortsätt nedåt.')


def u_1_971(g):
    return en(
        [li(r'\(y\) och \(z\) är givna, så bara \(x\) är okänd', p(r'Sätt in \(y=3\) och \(z=2\) i den första ekvationen.'),
            *rader(r'x+3+2=10', r'x=5')),
         li(r'Kontroll i \(x+y+z=10\)', mt(r'5+3+2=10'))],
        xyz(5, 3, 2),
        r'Sätt in \(y\) och \(z\) i den första ekvationen.')


def u_1_972(g):
    return en(
        [li(r'Sätt in \(x=1\), \(y=2\) och \(z=3\) i den första ekvationen', mt(r'1+2+3=6')),
         li(r'Den andra ekvationen, \(x-y+z=2\)', mt(r'1-2+3=2')),
         li(r'Den tredje ekvationen, \(2x+y-z=1\)', mt(r'2\cdot1+2-3=1'),
            p(r'Alla tre ekvationerna stämmer, så punkten är en lösning.'))],
        r'Ja, alla tre ekvationerna stämmer.',
        r'Sätt in värdena i alla tre ekvationerna.',
        alternativ=[{'txt': 'Ja', 'ratt': True, 'kommentar': 'Vänsterleden blir 6, 2 och 1, precis som högerleden.'},
                    {'txt': 'Nej', 'ratt': False,
                     'kommentar': '1 + 2 + 3 = 6, 1 − 2 + 3 = 2 och 2 + 2 − 3 = 1, så alla tre ekvationerna stämmer.'}])


def u_1_973(g):
    return en(
        [li(r'Sätt in \(x=2\), \(y=1\) och \(z=1\) i den första ekvationen', mt(r'2+1+1=4'),
            p('Den stämmer.')),
         li(r'Den andra ekvationen, \(x-y=1\)', mt(r'2-1=1'), p('Den stämmer också.')),
         li(r'Den tredje ekvationen, \(y+z=3\), stämmer inte', mt(r'1+1=2\ne3'),
            p('En lösning måste uppfylla alla tre ekvationerna, så punkten är ingen lösning.'))],
        r'Nej, den tredje ekvationen stämmer inte.',
        r'Alla tre ekvationerna måste stämma.')


def u_1_974(g):
    return en(
        [li(r'\(x=y\) och \(y=z\) betyder att alla tre talen är lika', mt(r'x=y=z')),
         li(r'Byt \(y\) och \(z\) mot \(x\) i \(x+y+z=12\)', *rader(r'x+x+x=12', r'3x=12', r'x=4'))],
        r'\(x=y=z=4\)',
        r'Vad betyder \(x=y\) och \(y=z\) tillsammans?')


def u_1_975(g):
    return en(
        [li(r'Låt päronet kosta \(p\) kr', mt(r'4+5+p=15')),
         li(r'Lös ut \(p\)', *rader(r'9+p=15', r'p=6'))],
        r'6 kr',
        r'Äpplet och bananen kostar tillsammans 9 kr. Hur mycket är kvar till päronet?')


def u_1_976(g):
    return en(
        [li(r'Den andra ekvationen säger att \(x+y=9\)', p(r'Byt \(x+y\) mot 9 i den första ekvationen.'),
            *rader(r'9+z=15', r'z=6')),
         li(r'Den tredje ekvationen behövs inte för \(z\)',
            p(r'Den används bara om man också vill bestämma \(x\) och \(y\).'))],
        r'\(z=6\)',
        r'Du behöver inte bestämma \(x\) och \(y\) för att få \(z\). Jämför de två första ekvationerna.')


def u_1_977(g):
    return en(
        [li(r'Den första ekvationen innehåller bara \(x\)', *rader(r'2x=6', r'x=3')),
         li(r'Sätt in \(x=3\) i \(x+y=5\)', *rader(r'3+y=5', r'y=2')),
         li(r'Sätt in \(y=2\) i \(y+z=7\)', *rader(r'2+z=7', r'z=5'))],
        xyz(3, 2, 5),
        r'Börja med den ekvation som bara innehåller \(x\).')


def u_1_978(g):
    return en(
        [li('Varje ekvation bestämmer i regel en obekant',
            p('Med tre obekanta behövs därför normalt tre ekvationer.')),
         li('Två ekvationer räcker inte',
            p(r'Systemet \(x+y+z=6\) och \(x-y=0\) uppfylls till exempel av både \((1,1,4)\) och \((2,2,2)\). '
              r'En av de obekanta kan väljas fritt.'))],
        'Tre ekvationer',
        'Hur många ekvationer behöver man för två obekanta?')


def u_1_979(g):
    return en(
        [li(r'Sätt in \(b=8\) och \(c=a+4\) i summan', mt(r'a+8+(a+4)=24')),
         li(r'Lös ut \(a\)', *rader(r'2a+12=24', r'2a=12', r'a=6')),
         li(r'\(c\) är 4 större än \(a\)', mt(r'c=6+4=10')),
         li(r'Kontroll: summan av \(a\), \(b\) och \(c\)', mt(r'6+8+10=24'))],
        r'\(a=6\) och \(c=10\)',
        r'Sätt in \(b=8\) och skriv \(c\) med hjälp av \(a\).')


def u_1_980(g):
    return en(
        [li(r'Låt det finnas \(x\) äpplen, \(y\) päron och \(z\) bananer',
            system(r'x+y+z=10', r'x=y', r'z=4')),
         li(r'Byt \(y\) mot \(x\) och \(z\) mot 4 i den första ekvationen',
            *rader(r'x+x+4=10', r'2x=6', r'x=3')),
         li(r'Lika många päron som äpplen', mt(r'y=3'), p(r'Kontroll: \(3+3+4=10\) frukter.'))],
        r'3 äpplen, 3 päron och 4 bananer.',
        r'Det finns 4 bananer. Hur många frukter är då äpplen och päron tillsammans?')


def u_1_981(g):
    return en(
        [li(r'Den andra ekvationen ger \(y\) direkt', mt(r'y=2')),
         li(r'Sätt in \(y=2\) i \(x-y=1\)', *rader(r'x-2=1', r'x=3')),
         li(r'\(z\) är summan av \(x\) och \(y\)', mt(r'z=3+2=5'))],
        xyz(3, 2, 5),
        r'Börja med \(y\).')


def u_1_982(g):
    return en(
        [li(r'Sätt in \(y=2x\) och \(z=x+3\) i \(x+y+z=11\)', *rader(r'x+2x+(x+3)=11', r'4x+3=11', r'4x=8', r'x=2')),
         li(r'Beräkna \(y\) och \(z\)', *rader(r'y=2\cdot2=4', r'z=2+3=5')),
         li(r'Kontroll i \(x+y+z=11\)', mt(r'2+4+5=11'))],
        xyz(2, 4, 5),
        r'Uttryck \(y\) och \(z\) med \(x\) och sätt in i den första ekvationen.')


def u_1_1182(g):
    return en(
        [li(r'\(x\) är redan given', mt(r'x=2')),
         li(r'Sätt in \(x=2\) i \(y=x+3\)', mt(r'y=2+3=5')),
         li(r'Sätt in \(x\) och \(y\) i \(z=x+y\)', mt(r'z=2+5=7'))],
        xyz(2, 5, 7),
        r'Börja med \(x\) och sätt in i nästa ekvation.')


def u_1_1183(g):
    return en(
        [li(r'Sätt in \(x=3\) och \(z=4\) i den första ekvationen', mt(r'3+y+4=12')),
         li(r'Lös ut \(y\)', *rader(r'y+7=12', r'y=5'))],
        r'\(y=5\)',
        r'Sätt in \(x\) och \(z\) i den första ekvationen.')


def u_1_1184(g):
    return en(
        [li(r'Den första ekvationen minus den andra: \(x\) och \(z\) försvinner', *rader(r'2y=12-2', r'y=5')),
         li(r'Den första ekvationen minus den tredje: \(x\) och \(y\) försvinner', *rader(r'2z=12-4', r'z=4')),
         li(r'Sätt in \(y=5\) och \(z=4\) i \(x+y+z=12\)', mt(r'x=12-5-4=3')),
         li(r'Kontroll i \(x+y-z=4\)', mt(r'3+5-4=4'))],
        xyz(3, 5, 4),
        r'Subtrahera ekvationerna parvis. Då försvinner två variabler på en gång.')


def u_1_1185(g):
    return en(
        [li(r'Summan av \(a\), \(a+2\) och \(a+4\) är 30', mt(r'a+(a+2)+(a+4)=30')),
         li(r'Lös ut \(a\)', *rader(r'3a+6=30', r'3a=24', r'a=8')),
         li('De två andra talen', *rader(r'a+2=10', r'a+4=12'), p(r'Kontroll: \(8+10+12=30\).'))],
        '8, 10 och 12',
        r'Skriv summan med \(a\) och lös ekvationen.')


def u_1_1186(g):
    return en(
        [li(r'Låt kaffet kosta \(k\) kr och bullen \(b\) kr', system(r'2k+b=50', r'k+2b=46')),
         li(r'Multiplicera den första ekvationen med 2, så får \(b\) samma koefficient som i den andra',
            mt(r'4k+2b=100')),
         li(r'Subtrahera \(k+2b=46\), så försvinner \(b\)', *rader(r'3k=54', r'k=18')),
         li(r'Sätt in \(k=18\) i \(2k+b=50\)', *rader(r'36+b=50', r'b=14')),
         li(r'Låt kakan kosta \(c\) kr och använd det sista köpet', *rader(r'18+14+c=52', r'c=20'))],
        'Kaffe 18 kr, bulle 14 kr och kaka 20 kr',
        r'Lös först systemet med kaffe och bulle. Använd sedan det sista köpet.')


def u_1_1187(g):
    return en(
        [li(r'\(f(0)=3\) ger \(c\) direkt', mt(r'a\cdot0^2+b\cdot0+c=3'), p(r'Det ger \(c=3\).')),
         li(r'\(f(1)=4\) ger en ekvation i \(a\) och \(b\)', *rader(r'a+b+3=4', r'a+b=1')),
         li(r'\(f(2)=9\) ger en ekvation till', *rader(r'4a+2b+3=9', r'4a+2b=6', r'2a+b=3')),
         li(r'Subtrahera \(a+b=1\) från \(2a+b=3\), så försvinner \(b\)', *rader(r'a=2', r'b=1-2=-1')),
         li(r'Kontroll: \(f(x)=2x^2-x+3\)', mt(r'f(2)=8-2+3=9'))],
        r'\(a=2\), \(b=-1\) och \(c=3\)',
        r'Sätt in \(x=0\), \(x=1\) och \(x=2\) i \(f(x)=ax^2+bx+c\). Det ger tre ekvationer.')


def u_1_1188(g):
    return en(
        [li(r'Låt det yngsta syskonet vara \(y\) år', p(r'Det äldsta är \(2y\) år och mellanbarnet \(y+4\) år.')),
         li('Summan av åldrarna är 36', *rader(r'y+2y+(y+4)=36', r'4y+4=36', r'4y=32', r'y=8')),
         li('De andra åldrarna', *rader(r'2y=16', r'y+4=12'), p(r'Kontroll: \(16+12+8=36\).'))],
        '16, 12 och 8 år',
        'Uttryck de två andra åldrarna med det yngsta barnets ålder.')


def u_1_1189(g):
    return en(
        [li('Addera alla tre ekvationerna: varje variabel förekommer fyra gånger',
            *rader(r'4x+4y+4z=24', r'x+y+z=6')),
         li(r'Subtrahera \(x+y+z=6\) från varje ekvation',
            p(r'Från \(2x+y+z=7\):'), mt(r'x=7-6=1'),
            p(r'Från \(x+2y+z=8\):'), mt(r'y=8-6=2'),
            p(r'Från \(x+y+2z=9\):'), mt(r'z=9-6=3')),
         li(r'Kontroll i \(2x+y+z=7\)', mt(r'2+2+3=7'))],
        xyz(1, 2, 3),
        'Addera alla tre ekvationerna först.')


def u_1_1190(g):
    return en(
        [li(r'Låt det finnas \(e\) enkronor och \(f\) femkronor', p(r'Då finns det också \(f\) tiokronor.')),
         li('Antalet mynt', *rader(r'e+f+f=24', r'e+2f=24')),
         li('Myntens värde', *rader(r'e+5f+10f=115', r'e+15f=115')),
         li(r'Subtrahera \(e+2f=24\) från \(e+15f=115\), så försvinner \(e\)', *rader(r'13f=91', r'f=7')),
         li(r'Beräkna \(e\)', mt(r'e=24-2\cdot7=10'),
            p(r'Kontroll: \(10+5\cdot7+10\cdot7=115\) kr.'))],
        '10 enkronor, 7 femkronor och 7 tiokronor',
        r'Kalla antalet femkronor \(f\). Då är antalet tiokronor också \(f\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
