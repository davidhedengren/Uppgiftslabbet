r"""Kvalitetslyft fas 5, Ma2c: kvadreringsreglerna, tredje delen 1.1337–1.1368 (32 uppgifter, 2026-12-21).

Påfyllnaden från 2026-12-09 hade redan regeln i rubriken, men många andra rubriker var allmänna (”Beräkna termerna”,
”Ordna termerna”, ”Lägg ihop”, ”Räkna”, ”Subtrahera”, ”Sätt in”, ”Lös ut \(x\)”), flera steg hade aligned-block och
⇒, och ekvationerna saknade kontroll. Nu säger varje rubrik vad som händer i just den uppgiften: vilka termerna är,
vad dubbla produkten blir och vad som tar ut varandra. Ekvationer och konstantbestämningar avslutas med en kontroll.
Där uppgiftens variabel heter \(a\) eller \(b\) står regeln kvar med små bokstäver (det äldre testet kräver det),
men termerna anges med ord (”Här är termerna \(3a\) och 1”) i stället för ”\(a=3a\)”, och i 1.1364 heter talen
\(x\) och \(y\). Ledtrådar med x², s² och xy i vanlig text är skrivna som matematik. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-kvadreringsreglerna-c-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kvadreringsreglerna'
K1 = r'Första kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)'
K2 = r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)'
PQ = r'pq-formeln: \(n=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_1_1337(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=9\)', mt(r'(x+9)^2=x^2+2\cdot x\cdot9+9^2')),
         li(r'Dubbla produkten är \(18x\) och \(9^2=81\)', mt(r'=x^2+18x+81'))],
        r'\(x^2+18x+81\)',
        r'Första kvadreringsregeln med termerna \(x\) och 9. Glöm inte mittentermen \(2\cdot x\cdot9\).')


def u_1_1338(g):
    return en(
        [li(K2 + r' med \(b=4\)', mt(r'(a-4)^2=a^2-2\cdot a\cdot4+4^2')),
         li(r'Dubbla produkten är \(8a\) och \(4^2=16\) är positivt', mt(r'=a^2-8a+16'))],
        r'\(a^2-8a+16\)')


def u_1_1339(g):
    return en(
        [li(K1 + r' med \(a=2x\) och \(b=1\)', mt(r'(2x+1)^2=(2x)^2+2\cdot2x\cdot1+1^2')),
         li(r'\((2x)^2=4x^2\) och dubbla produkten är \(4x\)', mt(r'=4x^2+4x+1'))],
        r'\(4x^2+4x+1\)')


def u_1_1340(g):
    return en(
        [li(K2 + r' med \(a=5\) och \(b=y\)', mt(r'(5-y)^2=5^2-2\cdot5\cdot y+y^2'), mt(r'=25-10y+y^2')),
         li(r'Skriv \(y^2\)-termen först', mt(r'=y^2-10y+25'))],
        r'\(y^2-10y+25\)')


def u_1_1341(g):
    return en(
        [li(K1 + r' med \(a=20\) och \(b=1\)', mt(r'21^2=(20+1)^2'), mt(r'=20^2+2\cdot20\cdot1+1^2')),
         li(r'\(20^2=400\) och dubbla produkten är 40', mt(r'=400+40+1=441'))],
        r'\(21^2=441\)')


def u_1_1342(g):
    return en(
        [li(K2 + r' med \(a=100\) och \(b=1\)', mt(r'99^2=(100-1)^2'), mt(r'=100^2-2\cdot100\cdot1+1^2')),
         li(r'\(100^2=10\,000\) och dubbla produkten är 200', mt(r'=10\,000-200+1'), mt(r'=9\,801'))],
        r'\(99^2=9\,801\)')


def u_1_1343(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=6\)', mt(r'(x+6)^2=x^2+2\cdot x\cdot6+6^2')),
         li(r'Elsa har tagit med \(x^2\) och \(6^2=36\), men inte dubbla produkten', mt(r'2\cdot x\cdot6=12x'),
            mt(r'(x+6)^2=x^2+12x+36'))],
        r'Hon har glömt mellantermen \(12x\).')


def u_1_1344(g):
    return en(
        [li(r'Kvadratens area: \(A=s^2\) med \(s=x+2\)', mt(r'A=(x+2)^2')),
         li(K1 + r' med \(a=x\) och \(b=2\)', mt(r'(x+2)^2=x^2+2\cdot x\cdot2+2^2'), mt(r'=x^2+4x+4'))],
        r'Arean är \(x^2+4x+4\) m².')


def u_1_1345(g):
    return en(
        [li(K2 + r' med \(a=x\) och \(b=7\)', mt(r'(x-7)^2=x^2-14x+49')),
         li(r'Konstanttermen är \(b^2=7^2\), som saknar \(x\)', mt(r'7^2=49'))],
        r'Konstanttermen är 49.',
        r'Konstanttermen är den term som saknar \(x\). Vad blir 7 i kvadrat?')


def u_1_1346(g):
    return en(
        [li(K2 + r' med \(a=x\) och \(b=10\)', mt(r'(x-10)^2=x^2-2\cdot x\cdot10+10^2')),
         li(r'Dubbla produkten är \(20x\) och \(10^2=100\)', mt(r'=x^2-20x+100'))],
        r'\(x^2-20x+100\)')


def u_1_1347(g):
    return en(
        [li(K1 + r' med \(a=4\) och \(b=x\)', mt(r'(4+x)^2=4^2+2\cdot4\cdot x+x^2'), mt(r'=16+8x+x^2')),
         li(r'Skriv \(x^2\)-termen först', mt(r'=x^2+8x+16'))],
        r'\(x^2+8x+16\)')


def u_1_1348(g):
    return en(
        [li(K1, p(r'Här är termerna \(3a\) och 1.'), mt(r'(3a+1)^2=(3a)^2+2\cdot3a\cdot1+1^2')),
         li(r'\((3a)^2=9a^2\) och dubbla produkten är \(6a\)', mt(r'=9a^2+6a+1'))],
        r'\(9a^2+6a+1\)')


def u_1_1349(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=\frac{1}{2}\)', mt(r'\left(x+\frac{1}{2}\right)^2'),
            mt(r'=x^2+2\cdot x\cdot\frac{1}{2}+\left(\frac{1}{2}\right)^2')),
         li(r'\(2\cdot\frac{1}{2}=1\) och \(\left(\frac{1}{2}\right)^2=\frac{1}{4}\)', mt(r'=x^2+x+\frac{1}{4}'))],
        r'\(x^2+x+\frac{1}{4}\)')


def u_1_1350(g):
    return en(
        [li(K2 + r' med \(a=2x\) och \(b=3y\)', mt(r'(2x-3y)^2'), mt(r'=(2x)^2-2\cdot2x\cdot3y+(3y)^2')),
         li(r'\((2x)^2=4x^2\), dubbla produkten \(12xy\) och \((3y)^2=9y^2\)', mt(r'=4x^2-12xy+9y^2'))],
        r'\(4x^2-12xy+9y^2\)')


def u_1_1351(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=3\)', mt(r'(x+3)^2=x^2+6x+9')),
         li(r'\(x^2\) och \(-x^2\) tar ut varandra', mt(r'x^2+6x+9-x^2=6x+9'))],
        r'\(6x+9\)',
        r'Utveckla kvadraten först. Vad händer med \(x^2\)-termerna?')


def u_1_1352(g):
    return en(
        [li(K2 + r' med \(a=x\) och \(b=1\)', mt(r'(x-1)^2=x^2-2x+1')),
         li(r'Första kvadreringsregeln ger samma termer men \(+2x\)', mt(r'(x+1)^2=x^2+2x+1')),
         li(r'Addera: \(-2x\) och \(2x\) tar ut varandra', mt(r'x^2-2x+1+x^2+2x+1'), mt(r'=2x^2+2'))],
        r'\(2x^2+2\)')


def u_1_1353(g):
    return en(
        [li(K2 + r' på vänsterledet', mt(r'(x-2)^2=x^2-4x+4'), mt(r'x^2-4x+4=x^2-16')),
         li(r'\(x^2\) finns i båda leden och tar ut varandra', mt(r'-4x+4=-16'), mt(r'-4x=-20')),
         li(r'Dela båda leden med \(-4\)', mt(r'x=5')),
         li(r'Kontroll med \(x=5\)', mt(r'(5-2)^2=9'), mt(r'5^2-16=9'))],
        r'\(x=5\)',
        r'Utveckla vänsterledet. Vad händer med \(x^2\) när du jämför leden?')


def u_1_1354(g):
    return en(
        [li(K2 + r' med \(a=\sqrt5\) och \(b=1\)', mt(r'\left(\sqrt5-1\right)^2'),
            mt(r'=\left(\sqrt5\right)^2-2\cdot\sqrt5\cdot1+1^2')),
         li(r'\(\left(\sqrt5\right)^2=5\); slå ihop heltalen', mt(r'=5-2\sqrt5+1'), mt(r'=6-2\sqrt5'))],
        r'\(6-2\sqrt5\)')


def u_1_1355(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=4\), innan du multiplicerar med 2', mt(r'(x+4)^2=x^2+8x+16')),
         li(r'Multiplicera varje term i kvadraten med 2', mt(r'2\left(x^2+8x+16\right)'), mt(r'=2x^2+16x+32'))],
        r'\(2x^2+16x+32\)')


def u_1_1356(g):
    return en(
        [li(K2 + r' med \(a=50\) och \(b=2\)', mt(r'48^2=(50-2)^2'), mt(r'=50^2-2\cdot50\cdot2+2^2')),
         li(r'\(50^2=2\,500\) och dubbla produkten är 200', mt(r'=2\,500-200+4'), mt(r'=2\,304'))],
        r'\(48^2=2\,304\)')


def u_1_1357(g):
    return en(
        [li(r'Kvadratens area: \(A=s^2\). Ökningen är ny area minus gammal', mt(r'(x+5)^2-x^2')),
         li(K1 + r' med \(a=x\) och \(b=5\)', mt(r'=x^2+10x+25-x^2')),
         li(r'\(x^2\) och \(-x^2\) tar ut varandra', mt(r'=10x+25'))],
        r'Arean ökar med \(10x+25\) cm².')


def u_1_1358(g):
    return en(
        [li(K1 + r' med \(a=x^2\) och \(b=3\)', mt(r'\left(x^2+3\right)^2'), mt(r'=\left(x^2\right)^2+2\cdot x^2\cdot3+3^2')),
         li(r'\(\left(x^2\right)^2=x^4\) och dubbla produkten är \(6x^2\)', mt(r'=x^4+6x^2+9'))],
        r'\(x^4+6x^2+9\)')


def u_1_1359(g):
    return en(
        [li(K1, p(r'Här är termerna \(ax\) och \(b\).'), mt(r'(ax+b)^2=a^2x^2+2abx+b^2')),
         li(r'\(x^2\)-termerna ska vara lika: \(a^2=9\)', p(r'Eftersom \(a\gt0\) är \(a=3\).')),
         li(r'\(x\)-termerna ska vara lika: \(2ab=-24\)', mt(r'2\cdot3\cdot b=-24'), *rader(r'6b=-24', r'b=-4')),
         li(r'Kontroll av konstanttermen: \(b^2=16\)', mt(r'(-4)^2=16'), mt(r'(3x-4)^2=9x^2-24x+16'))],
        r'\(a=3\) och \(b=-4\)')


def u_1_1360(g):
    return en(
        [li(r'Kalla talen \(x\) och \(y\). ' + K1, mt(r'(x+y)^2=x^2+2xy+y^2')),
         li(r'Lös ut summan av kvadraterna \(x^2+y^2\)', mt(r'x^2+y^2=(x+y)^2-2xy')),
         li(r'Sätt in summan \(x+y=9\) och produkten \(xy=14\)', mt(r'=9^2-2\cdot14'), mt(r'=81-28=53'))],
        r'Summan av kvadraterna är 53.',
        r'Kalla talen \(x\) och \(y\). Vilken kvadreringsregel innehåller både \(x+y\), \(xy\) och \(x^2+y^2\)?')


def u_1_1361(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=5\)', mt(r'(x+5)^2=x^2+10x+25')),
         li(K2 + r' med \(a=x\) och \(b=3\)', mt(r'(x-3)^2=x^2-6x+9')),
         li('Minustecknet byter tecken på varje term i den andra kvadraten', mt(r'x^2+10x+25-(x^2-6x+9)'),
            mt(r'=x^2+10x+25-x^2+6x-9'), mt(r'=16x+16')),
         li(r'Lös \(16x+16=80\)', *rader(r'16x=64', r'x=4')),
         li(r'Kontroll med \(x=4\)', mt(r'9^2-1^2=81-1=80'))],
        r'\(x=4\)')


def u_1_1362(g):
    return en(
        [li(K1 + r' med \(a=\sqrt7\) och \(b=\sqrt3\)', mt(r'\left(\sqrt7+\sqrt3\right)^2'),
            mt(r'=\left(\sqrt7\right)^2+2\sqrt7\sqrt3+\left(\sqrt3\right)^2')),
         li(r'\(\sqrt7\cdot\sqrt3=\sqrt{21}\); slå ihop \(7\) och \(3\)', mt(r'=7+2\sqrt{21}+3'), mt(r'=10+2\sqrt{21}'))],
        r'\(10+2\sqrt{21}\)')


def u_1_1363(g):
    return en(
        [li(r'Kvadratens area: \(A=s^2\). Areaskillnaden är 120 m²', mt(r'(s+4)^2-s^2=120')),
         li(K1 + r' med \(a=s\) och \(b=4\)', mt(r's^2+8s+16-s^2=120'), mt(r'8s+16=120')),
         li(r'Lös \(8s+16=120\)', *rader(r'8s=104', r's=13')),
         li('Kontroll: sidorna 13 m och 17 m', mt(r'17^2-13^2=289-169=120'))],
        r'\(s=13\) m',
        r'Teckna areaskillnaden och utveckla. Vad händer med \(s^2\)?')


def u_1_1364(g):
    return en(
        [li(r'Kalla talen \(x\) och \(y\). ' + K1, mt(r'(x+y)^2=x^2+2xy+y^2')),
         li(K2, mt(r'(x-y)^2=x^2-2xy+y^2')),
         li(r'Subtrahera: \(x^2\) och \(y^2\) tar ut varandra, och \(2xy-(-2xy)=4xy\)', mt(r'(x+y)^2-(x-y)^2=4xy')),
         li(r'Sätt in summan \(x+y=11\) och differensen \(x-y=5\)', mt(r'11^2-5^2=4xy'), mt(r'96=4xy')),
         li('Dela båda leden med 4', mt(r'xy=24')),
         li('Kontroll: talen är 8 och 3', mt(r'8+3=11'), mt(r'8-3=5'), mt(r'8\cdot3=24'))],
        r'Produkten är 24.',
        r'Kalla talen \(x\) och \(y\). Vad blir \((x+y)^2-(x-y)^2\) när du utvecklar?')


def u_1_1365(g):
    return en(
        [li(K1, p(r'Här är termerna \(x\) och \(a\).'), mt(r'(x+a)^2+b=x^2+2ax+a^2+b')),
         li(r'\(x\)-termerna ska vara lika: \(2a=-6\)', mt(r'a=-3')),
         li(r'Konstanttermerna ska vara lika: \(a^2+b=14\)', mt(r'(-3)^2+b=14'), *rader(r'9+b=14', r'b=5')),
         li(r'Kontroll: \((x-3)^2+5\)', mt(r'(x-3)^2+5=x^2-6x+9+5'), mt(r'=x^2-6x+14'))],
        r'\(a=-3\) och \(b=5\)')


def u_1_1366(g):
    return en(
        [li(r'Ramen är 1 dm på varje sida, så hela kvadratens sida är \(x+2\)',
            p('Ramens area är hela arean minus tavlans area.'), mt(r'(x+2)^2-x^2=32')),
         li(K1 + r' med \(a=x\) och \(b=2\)', mt(r'x^2+4x+4-x^2=32'), mt(r'4x+4=32')),
         li(r'Lös \(4x+4=32\)', *rader(r'4x=28', r'x=7')),
         li('Kontroll: hela sidan är 9 dm', mt(r'9^2-7^2=81-49=32'))],
        r'\(x=7\) dm')


def u_1_1367(g):
    return en(
        [li(r'Kalla talen \(n\) och \(n+1\). ' + K1, mt(r'(n+1)^2=n^2+2n+1'), mt(r'n^2+n^2+2n+1=365')),
         li(r'Samla termerna och dela med 2', mt(r'2n^2+2n-364=0'), mt(r'n^2+n-182=0')),
         li(PQ, p(r'Här är \(p=1\) och \(q=-182\):'), mt(r'n=-0{,}5\pm\sqrt{0{,}25+182}'), mt(r'n=-0{,}5\pm13{,}5')),
         li(r'Talen ska vara positiva, så \(n=13\)', p(r'Roten \(n=-14\) ger negativa tal.'),
            mt(r'13^2+14^2=169+196=365'))],
        r'Talen är 13 och 14.')


def u_1_1368(g):
    return en(
        [li(K2 + r' på \(x-\frac{1}{x}\); dubbla produkten är \(2\cdot x\cdot\frac{1}{x}=2\)',
            mt(r'\left(x-\frac{1}{x}\right)^2=x^2-2+\frac{1}{x^2}')),
         li(K1 + r' på \(x+\frac{1}{x}\)', mt(r'\left(x+\frac{1}{x}\right)^2=x^2+2+\frac{1}{x^2}')),
         li(r'Kvadraterna skiljer sig med \(2-(-2)=4\)', mt(r'\left(x-\frac{1}{x}\right)^2=\left(x+\frac{1}{x}\right)^2-4')),
         li(r'Sätt in \(x+\frac{1}{x}=4\)', mt(r'\left(x-\frac{1}{x}\right)^2=4^2-4=12'))],
        r'\(\left(x-\frac{1}{x}\right)^2=12\)',
        r'Utveckla båda kvadraterna. Vad blir \(2\cdot x\cdot\frac{1}{x}\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
