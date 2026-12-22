r"""Kvalitetslyft fas 5, Ma2c: exponentialgraf, första delen 2.12–2.366 (14 uppgifter, 2026-12-22).

De äldsta grafkorten hade facit utan rubriker, ibland med en lös formel (”\[y=1\].”, ”\[x=0\].”) mitt i texten, ”Elevens
modell” om Saga, ”Dessutom” och ”Alltså” i svarsraden, och flera delkort saknade ledtråd. Nu säger rubrikerna vad som
läses av i grafen (\(y\)-värdet där \(x=0\), om grafen stiger eller sjunker) eller vilket samband som används
(\(f(0)=C\), \(a\gt1\) ger en växande graf). Figuren i facit i 2.366 står kvar. Uppgiftstexterna och svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialgraf-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialgraf'


def figur(s):
    m = re.findall(r'<span class="fig[^"]*"><svg[\s\S]*?</svg></span>', s)
    assert len(m) == 1, len(m)
    return m[0]


def u_2_12(g):
    a = [li(r'Sätt in \(x=0\): \(1{,}5^0=1\)', mt(r'h(0)=2\cdot1{,}5^0'), mt(r'=2\cdot1=2'))]
    b = [li(r'I \(C\cdot a^x\) är \(a\) förändringsfaktorn: \(a=1{,}5\)',
            p(r'När \(x\) ökar med 1 tillkommer en faktor \(1{,}5\), så funktionsvärdet multipliceras med 1,5.'))]
    c = [li(r'\(a=1{,}5\gt1\) ger en växande graf', p(r'Varje steg åt höger blir funktionsvärdet 1,5 gånger så stort.'))]
    return delf(g, (a, '2', r'Vad blir \(1{,}5^0\)?'),
                (b, '1,5', r'Vilket tal upphöjs till \(x\) i formeln?'),
                (c, 'Växande.', r'Är förändringsfaktorn större eller mindre än 1?'))


def u_2_52(g):
    return enkel(
        [li(r'Sagas modell: \(3\cdot1{,}3^x\) närmar sig 0 åt vänster',
            p(r'När \(x\) blir allt mindre blir \(1{,}3^x\) allt mindre, så \(3\cdot1{,}3^x\) närmar sig 0.')),
         li(r'Grafen närmar sig linjen \(y=1\) och går genom \((0,\ 3)\)',
            p(r'Modellen måste därför ha \(+1\) och värdet 3 när \(x=0\).')),
         li(r'Pröva \(f(x)=2\cdot1{,}3^x+1\)', mt(r'f(0)=2\cdot1+1=3'),
            p(r'Åt vänster närmar sig \(2\cdot1{,}3^x\) noll, så \(f(x)\) närmar sig 1.'))],
        r'Sagas modell närmar sig 0, inte 1. En bättre modell är \(f(x)=2\cdot1{,}3^x+1\).',
        ledtrad=r'Vilken linje närmar sig grafen åt vänster? Jämför med vad \(3\cdot1{,}3^x\) närmar sig när \(x\) blir '
                r'mycket negativt.')


def u_2_90(g):
    return enkel(
        [li(r'Skriv funktionen som \(y=C\cdot a^x\)', p(r'De markerade punkterna \((2,\ 6)\) och \((4,\ 18)\) ger'),
            mt(r'C\cdot a^2=6'), mt(r'C\cdot a^4=18')),
         li(r'Dela den andra med den första så att \(C\) försvinner', mt(r'a^2=\frac{18}{6}=3')),
         li(r'Sätt in \(a^2=3\) i \(C\cdot a^2=6\)', mt(r'3C=6'), mt(r'C=2'),
            p(r'Grafen skär \(y\)-axeln där \(x=0\), och \(f(0)=C\).'))],
        r'Grafen skär \(y\)-axeln i \((0,\ 2)\).',
        ledtrad=r'Skriv funktionen som \(y=C\cdot a^x\). Dividera ekvationerna för de två markerade punkterna för att '
                r'få bort \(C\). När \(a\) är känt kan \(C=f(0)\) bestämmas.')


def u_2_101(g):
    return enkel(
        [li(r'Rita \(f\) och \(g\) i GeoGebra och bestäm skärningspunkten',
            p(r'Med <code>Skärning(f, g)</code> eller <code>NLös(4*1.25^x=10*0.9^x)</code> fås \(x\approx2{,}79\).')),
         li(r'\(f\) växer (\(1{,}25\gt1\)) och \(g\) avtar (\(0{,}9\lt1\))',
            p(r'Före skärningen ligger \(g\) högre. Efter skärningen ligger \(f\) högre, och avståndet ökar.'))],
        r'\(f\) är större än \(g\) för \(x\gt2{,}79\), där graferna har skurit varandra.')


def u_2_248(g):
    a = [li(r'Sätt in \(x=0\): \(2^0=1\)', mt(r'f(0)=2^0=1'))]
    b = [li(r'Sätt in \(x=3\)', mt(r'f(3)=2^3'), mt(r'=2\cdot2\cdot2=8'))]
    c = [li(r'I \(f(x)=2^x\) är förändringsfaktorn basen 2',
            p(r'Varje gång \(x\) ökar med 1 multipliceras funktionsvärdet med 2.'))]
    return delf(g, (a, '1', r'Var skär grafen \(y\)-axeln? Vad blir \(2^0\)?'),
                (b, '8', r'Sätt in \(x=3\) eller följ grafen till \(x=3\).'),
                (c, '2', r'Jämför \(f(1)\) med \(f(0)\), eller \(f(2)\) med \(f(1)\).'))


def u_2_260(g):
    return enkel(
        [li(r'Rita linjen \(y=12\) och sök skärningen med \(p(x)=3\cdot1{,}6^x\)',
            p(r'Kurvan når \(y=12\) strax före \(x=3\).'), mt(r'x\approx2{,}95')),
         li(r'Pröva \(x=3\)', mt(r'p(3)=3\cdot1{,}6^3=3\cdot4{,}096\approx12{,}3'),
            p(r'Det är nära 12, så \(x\approx3{,}0\) stämmer.'))],
        r'\(x\approx3{,}0\)')


def u_2_359(g):
    return enkel(
        [li(r'Grafen går genom \((0,\ 8)\): startvärdet är \(C=8\)', p('Det är där grafen skär \\(y\\)-axeln.')),
         li(r'Varje steg åt höger halveras \(y\): \(8,\ 4,\ 2\)', mt(r'a=\frac{4}{8}=0{,}5'))],
        r'En möjlig formel är \(f(x)=8\cdot0{,}5^x\).',
        ledtrad=r'Läs av \(y\)-värdet vid \(x=0\) och hur \(y\) förändras när \(x\) ökar med 1.')


def u_2_360(g):
    return enkel(
        [li(r'Linjär: samma ökning \(k\) för varje steg i \(x\)',
            p('Den linjära funktionen B ökar lika mycket hela tiden, oavsett hur stor den är.')),
         li(r'Exponentiell: samma faktor \(a\gt1\) för varje steg i \(x\)',
            p('När värdena har blivit stora ger samma faktor allt större ökningar. B kan ändå ligga högre först, '
              'om den startar högre eller ökar mycket i början.'))],
        'B kan ligga högre först, men A går till slut om och växer snabbare.')


def u_2_361(g):
    a = [li(r'Startvärdet är \(y\)-värdet där \(x=0\)', p(r'Grafen skär \(y\)-axeln vid 2.'))]
    b = [li(r'Grafen stiger åt höger, så \(a\gt1\)', p(r'När \(x\) ökar blir funktionsvärdet större.'))]
    return delf(g, (a, '2.'), (b, '&gt;1.'))


def u_2_362(g):
    return enkel(
        [li(r'Kalla det gemensamma värdet vid \(x=5\) för \(M\)',
            p(r'Gå bakåt fem steg genom att dela med faktorn fem gånger.'),
            mt(r'\text{Växande: }\frac{M}{1{,}2^5}'), mt(r'\text{Avtagande: }\frac{M}{0{,}8^5}')),
         li(r'\(0{,}8^5\lt1\lt1{,}2^5\)',
            p(r'Att dela med ett tal mindre än 1 gör värdet större, så \(\frac{M}{0{,}8^5}\) är störst.'))],
        r'Den avtagande funktionen ligger högst vid \(x=0\).',
        ledtrad=r'Utgå bakåt från det gemensamma värdet vid \(x=5\) genom att dividera med respektive faktor fem gånger.')


def u_2_363(g):
    a = [li(r'Sätt in \(x=0\): \(0{,}5^0=1\)', mt(r'f(0)=3\cdot0{,}5^0'), mt(r'=3\cdot1=3'))]
    b = [li(r'I \(C\cdot a^x\) är \(a\) förändringsfaktorn: \(a=0{,}5\)',
            p('Värdet halveras för varje steg åt höger.'))]
    c = [li(r'\(a=0{,}5\lt1\) ger en avtagande graf', p(r'Funktionsvärdet halveras när \(x\) ökar med 1.'))]
    return delf(g, (a, '3.'), (b, '0,5.'), (c, 'Avtagande.'))


def u_2_364(g):
    return enkel(
        [li(r'Startvärdet är grafens \(y\)-värde där \(x=0\)', p(r'Vid \(x=0\) ligger \(g\) högre än \(f\).')),
         li(r'Stiger grafen åt höger är \(a\gt1\)', p(r'\(f\) stiger, så dess förändringsfaktor är större än 1. '
                                                     r'\(g\) sjunker, så dess faktor ligger mellan 0 och 1.'))],
        r'\(g\) har störst startvärde, och \(f\) har förändringsfaktor större än 1.',
        ledtrad=r'Jämför grafernas höjd vid \(x=0\) och deras riktning när \(x\) ökar.')


def u_2_365(g):
    a = [li(r'Tre steg från \(x=1\) till \(x=4\): värdet multipliceras med \(a^3\)', mt(r'a^3=\frac{96}{12}=8')),
         li(r'Udda exponent: \(a=\sqrt[3]{8}\)', mt(r'a=2'))]
    b = [li(r'Sätt in \(x=1\) i \(f(x)=C\cdot2^x\)', mt(r'2C=12'), mt(r'C=6')),
         li(r'På \(y\)-axeln är \(x=0\), och \(f(0)=C\)', mt(r'f(0)=6'))]
    return delf(g, (a, r'\(a=2\)', r'Dela \(f(4)\) med \(f(1)\). Då försvinner \(C\). Hur många faktorer \(a\) blir kvar?'),
                (b, '6.'))


def u_2_366(g):
    return enkel(
        [li(r'Grafen går genom \((0,\ 5)\), så \(C=5\)', mt(r'f(x)=5\cdot a^x')),
         li(r'Punkten \((3,\ 40)\) ger \(a\)', mt(r'40=5\cdot a^3'), mt(r'a^3=8'), mt(r'a=2')),
         li(r'Värdet fördubblas för varje steg i \(x\)',
            p(r'Skissen går genom \((0,\ 5)\), \((1,\ 10)\), \((2,\ 20)\) och \((3,\ 40)\).'), figur(g['s']))],
        r'Förändringsfaktorn är 2, och \(f(x)=5\cdot2^x\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
