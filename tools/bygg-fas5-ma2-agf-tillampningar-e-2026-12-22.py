r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner_tillampningar, sista delen 2.1278–2.1290 (10 uppgifter, 2026-12-22).

Facit hade aligned-block, \quad och ⇒, rubriker som ”Nollställen”, ”Största arean” och ”Kontroll av vinsten”, och
pq-steg utan p och q. Ledtrådarna hade \(V(x)=0\), \(x\) och liknande som vanlig text. Nu följer varje facit
sammanhanget med en räkning per rad, symmetrilinjen mitt mellan två x med samma värde och pq-formeln med p och q
utskrivna. Uppgiftstexterna och svaren är oförändrade. Området är därmed genomgånget.

Kör: python3 tools/bygg-fas5-ma2-agf-tillampningar-e-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner_tillampningar'
PQX = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
PQT = r'Pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1278(g):
    return en(
        [li(r'Två antal med samma vinst: \(V(x)=-200\)', mt(r'-0{,}5x^2+40x-200=-200'), mt(r'-0{,}5x^2+40x=0'),
            mt(r'x(-0{,}5x+40)=0'), mt(r'x=0\ \text{eller}\ x=80')),
         li(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{0+80}{2}=40\)',
            p('Parabeln är nedåtvänd, så vinsten är störst där.')),
         li(r'Vinsten när \(x=40\)', mt(r'V(40)=-0{,}5\cdot1600+1600-200'), mt(r'=600'))],
        '40 tröjor (vinsten blir då 600 kr).',
        ledtrad=r'Vinsten är lika stor för två antal där \(-0{,}5x^2+40x=0\). Toppen ligger mitt emellan dem.')


def u_2_1279(g):
    return en(
        [li(r'Arean är noll när \(x(16-2x)=0\)', mt(r'x=0\ \text{eller}\ 16-2x=0'), mt(r'x=0\ \text{eller}\ x=8')),
         li(SYM, mt(r'x=\frac{0+8}{2}=4')),
         li(r'Hagens största area \(A(4)\)', mt(r'A(4)=4\cdot(16-8)'), mt(r'=4\cdot8=32'))],
        '32 m² (med sidorna 4 m, 8 m och 4 m).')


def u_2_1280(g):
    return en(
        [li(r'Kalla ena talet \(x\). Då är det andra \(14-x\)', mt(r'P(x)=x(14-x)')),
         li(r'Nollställena 0 och 14 ger symmetrilinjen \(x=7\)', mt(r'x=\frac{0+14}{2}=7'),
            p('Parabeln är nedåtvänd, så produkten är störst där.')),
         li(r'Största produkten \(P(7)\)', mt(r'P(7)=7\cdot7=49'))],
        '49.', ledtrad=r'Kalla ena talet \(x\). Skriv produkten som en funktion av \(x\).')


def u_2_1281(g):
    return en(
        [li('Nollställena: en faktor i taget', mt(r'30+x=0\ \text{ger}\ x=-30'), mt(r'200-5x=0\ \text{ger}\ x=40')),
         li(SYM, mt(r'x=\frac{-30+40}{2}=5'), p('Intäkten är störst vid en prishöjning på 5 kr.')),
         li(r'Priset och intäkten när \(x=5\)', mt(r'30+5=35'), mt(r'I(5)=35\cdot175=6\,125'))],
        '35 kr (intäkten blir då 6 125 kr).')


def u_2_1282(g):
    return en(
        [li(r'Tvärsnittets area: \(A=\text{höjd}\cdot\text{bredd}\)', mt(r'A(x)=x(40-2x)')),
         li(r'Arean är noll när \(x=0\) eller \(40-2x=0\)', mt(r'x=0\ \text{eller}\ x=20')),
         li(SYM, mt(r'x=\frac{0+20}{2}=10')),
         li(r'Största arean \(A(10)\)', mt(r'A(10)=10\cdot(40-20)'), mt(r'=10\cdot20=200'))],
        'Kanterna ska vara 10 cm höga. Arean blir 200 cm².',
        ledtrad=r'Teckna arean av rektangeln som en funktion av \(x\).')


def u_2_1283(g):
    return en(
        [li(r'Två antal med samma kostnad: \(K(x)=250\)', mt(r'0{,}02x^2-4x+250=250'), mt(r'0{,}02x^2-4x=0'),
            mt(r'x(0{,}02x-4)=0'), mt(r'x=0\ \text{eller}\ x=200')),
         li(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{0+200}{2}=100\)',
            p('Parabeln är uppåtvänd, så kostnaden per bulle är lägst där.')),
         li(r'Kostnaden när \(x=100\)', mt(r'0{,}02\cdot100^2=200'), mt(r'4\cdot100=400'), mt(r'K(100)=200-400+250=50'))],
        '100 bullar i timmen (50 öre per bulle).',
        ledtrad=r'Funktionen saknar heltalsnollställen. Vilka \(x\) ger samma värde som när \(x=0\)?')


def u_2_1287(g):
    return en(
        [li(r'Gränsen: lös \(T(t)=28\)', mt(r'-0{,}5t^2+8t+4=28'), mt(r'-0{,}5t^2+8t-24=0'),
            p(r'Multiplicera med \(-2\).'), mt(r't^2-16t+48=0')),
         li(PQT, p(r'Här är \(p=-16\) och \(q=48\).'), mt(r't=8\pm\sqrt{64-48}'), mt(r't=8\pm4'),
            mt(r't=4\ \text{eller}\ t=12')),
         li('Parabeln är nedåtvänd: det är minst 28 °C mellan gränserna',
            p(r'\(4\le t\le12\) betyder mellan klockan 10.00 och 18.00.'))],
        r'\(4\le t\le12\), mellan klockan 10.00 och 18.00.',
        ledtrad=r'Lös först \(T(t)=28\). Grafen är en parabel som vänder nedåt.')


def u_2_1288(g):
    return en(
        [li(r'Gränsen: lös \(V(x)=0\)', mt(r'-x^2+50x-400=0'), p(r'Multiplicera med \(-1\).'), mt(r'x^2-50x+400=0')),
         li(PQX, p(r'Här är \(p=-50\) och \(q=400\).'), mt(r'x=25\pm\sqrt{625-400}'), mt(r'x=25\pm15'),
            mt(r'x=10\ \text{eller}\ x=40')),
         li('Parabeln är nedåtvänd: vinsten är positiv mellan nollställena', mt(r'10\lt x\lt40'))],
        'När kiosken säljer mellan 10 och 40 glassar (fler än 10 och färre än 40).',
        ledtrad=r'Lös \(V(x)=0\). Är vinsten positiv mellan nollställena eller utanför dem?')


def u_2_1289(g):
    return en(
        [li(r'Gränsen: lös \(A(x)=21\)', mt(r'x(10-x)=21'), mt(r'10x-x^2=21'), mt(r'x^2-10x+21=0')),
         li(PQX, p(r'Här är \(p=-10\) och \(q=21\).'), mt(r'x=5\pm\sqrt{25-21}'), mt(r'x=5\pm2'),
            mt(r'x=3\ \text{eller}\ x=7')),
         li(r'\(A(x)\) är nedåtvänd: arean är minst 21 m² mellan gränserna', mt(r'3\le x\le7'))],
        r'\(3\le x\le7\) (meter).',
        ledtrad=r'Lös \(A(x)=21\). Arean är som störst när \(x=5\), så svaret är ett intervall runt 5.')


def u_2_1290(g):
    return en(
        [li(r'Gränsen: lös \(h(x)=8\)', mt(r'-0{,}02x^2+1{,}2x=8'), mt(r'-0{,}02x^2+1{,}2x-8=0'),
            p(r'Dela med \(-0{,}02\).'), mt(r'x^2-60x+400=0')),
         li(PQX, p(r'Här är \(p=-60\) och \(q=400\).'), mt(r'x=30\pm\sqrt{900-400}'), mt(r'x=30\pm\sqrt{500}'),
            mt(r'x\approx7{,}64\ \text{eller}\ x\approx52{,}36')),
         li('Bollen är högre än 8 m mellan gränserna', mt(r'52{,}36-7{,}64\approx44{,}7'))],
        r'\(\approx45\) m (44,7 m).',
        ledtrad=r'Lös \(h(x)=8\) och dela med \(-0{,}02\). Sträckan är skillnaden mellan lösningarna.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
