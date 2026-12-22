r"""Kvalitetslyft fas 5, Ma2c: exponentialgraf, andra delen 2.493–2.784 (13 uppgifter, 2026-12-22).

Facit hade allmänna rubriker utan matematik (”Beräkna potensen vid x = 0”), stycken utan rubriker, ”alltså”,
”ungefär” och \Leftrightarrow i A-uppgiften 2.751. Nu säger rubrikerna vad som läses av i grafen (fördubblingstid,
halveringstid, skärningspunkt) eller vilket samband som används. Ledtrådarna med x i vanlig text har fått matematikläge. Uppgiftstexterna och
svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialgraf-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialgraf'


def u_2_493(g):
    a = [li(r'Sätt in \(x=0\): \(1{,}5^0=1\)', mt(r'f(0)=3\cdot1{,}5^0'), mt(r'=3\cdot1=3'))]
    b = [li(r'Förändringsfaktorn \(1{,}5\gt1\)',
            p(r'Startvärdet är positivt, och varje steg åt höger multiplicerar värdet med 1,5. Därför ökar '
              r'\(f(x)\) när \(x\) ökar.'))]
    return delf(g, (a, r'\(f(0)=3\).', r'En positiv bas upphöjd till noll är 1. Använd det i uttrycket för \(f(0)\).'),
                (b, 'Funktionen är växande.'))


def u_2_494(g):
    return enkel(
        [li(r'Värdet vid \(x=0\) är \(C\)', mt(r'C=f(0)=5')),
         li(r'Kvoten mellan två värden i rad är \(a\)', mt(r'\frac{10}{5}=\frac{20}{10}=2'), mt(r'a=2'))],
        r'\(f(x)=5\cdot 2^x\)',
        ledtrad=r'Värdet vid \(x=0\) ger \(C\). Kvoten mellan två funktionsvärden i rad ger \(a\).')


def u_2_495(g):
    a = [li(r'Sätt in \(x=0\): \(0{,}75^0=1\)', mt(r'g(0)=8\cdot0{,}75^0'), mt(r'=8\cdot1=8'))]
    b = [li(r'Faktorn \(0{,}75\) betyder att 75 % återstår', mt(r'100\,\%-75\,\%=25\,\%'))]
    c = [li(r'\(0\lt0{,}75\lt1\) ger en avtagande graf',
            p('Startvärdet är positivt, och varje steg åt höger ger ett mindre funktionsvärde.'))]
    return delf(g, (a, r'\(g(0)=8\).'), (b, r'Minskningen är \(25\,\%\).'), (c, 'Funktionen är avtagande.'))


def u_2_496(g):
    return enkel(
        [li(r'Startvärdena: \(f(0)=2\) och \(g(0)=5\)', p(r'\(g\) har störst värde när \(x=0\).')),
         li(r'\(f\) har faktorn \(1{,}2\gt1\) och \(g\) faktorn \(0{,}9\lt1\)',
            p(r'\(f\) ökar med 20 % per steg och \(g\) minskar med 10 % per steg. Därför går \(f\) till slut om \(g\).'))],
        r'Vid \(x=0\) är \(g\) störst. \(f\) växer medan \(g\) avtar, så \(f\) går till slut om \(g\).')


def u_2_579(g):
    return enkel(
        [li(r'Förändringsfaktor mellan 0 och 1: \(0\lt0{,}75\lt1\)',
            p('Värdet multipliceras med 0,75 i varje steg och blir mindre.'))],
        'Avtagande')


def u_2_751(g):
    return enkel(
        [li(r'Grafen till \(f\) går genom \((0,\ 2)\) och \((2,\ 18)\)', mt(r'C=f(0)=2'), mt(r'2a^2=18'), mt(r'a^2=9'),
            mt(r'a=3')),
         li(r'Grafen till \(g\) går genom \((0,\ 24)\) och \((2,\ 6)\)', mt(r'D=g(0)=24'), mt(r'24b^2=6'),
            mt(r'b^2=0{,}25'), mt(r'b=0{,}5')),
         li(r'Sätt \(f(x)=g(x)\) och dela med \(2\cdot0{,}5^x\)', mt(r'2\cdot3^x=24\cdot0{,}5^x'),
            mt(r'\left(\frac{3}{0{,}5}\right)^x=12'), mt(r'6^x=12')),
         li(r'Lös \(6^x=12\) med lg', mt(r'x=\frac{\lg12}{\lg6}'), mt(r'\approx1{,}39'),
            p(r'Det stämmer med figuren, där graferna skär varandra strax före \(x=1{,}5\).'))],
        r'\(x=\dfrac{\lg12}{\lg6}\approx1{,}39\)')


def u_2_778(g):
    return enkel(
        [li(r'Startvärdet: \(f(0)=2\)', p(r'Graferna A och B skär \(y\)-axeln i 2.')),
         li(r'Faktorn \(0{,}6\lt1\) ger en avtagande graf', p('Av A och B är det bara B som sjunker åt höger.'))],
        'Graf B.',
        ledtrad=r'Läs av var graferna skär \(y\)-axeln. Är förändringsfaktorn större eller mindre än 1?')


def u_2_779(g):
    return enkel(
        [li(r'Punkten \((0,\ 4)\) ger \(C=4\)', p(r'Från \(x=0\) till \(x=2\) multipliceras värdet med \(a\) två gånger.'),
            mt(r'4a^2=9'), mt(r'a^2=\frac{9}{4}')),
         li(r'\(a\gt0\), så \(a=\sqrt{\frac{9}{4}}\)', mt(r'a=\frac{3}{2}=1{,}5'),
            p(r'\(\frac{9}{4}\) är förändringen under två steg, inte under ett.'))],
        r'\(a=1{,}5\).',
        ledtrad=r'Från \(x=0\) till \(x=2\) multipliceras värdet med \(a\) två gånger.')


def u_2_780(g):
    return enkel(
        [li('Halveringstiden läses av i grafen: 3 timmar', p('200 mg vid 0 h, 100 mg vid 3 h och 50 mg vid 6 h.')),
         li(r'En halvering till: \(50\to25\) mg', mt(r'6+3=9\text{ h}'))],
        'Efter 9 timmar.')


def u_2_781(g):
    return enkel(
        [li(r'Graferna skär varandra vid \(x\approx2{,}9\)', p('Till höger om skärningen ligger \\(f\\) över \\(g\\).')),
         li(r'\(f\) växer (\(1{,}3\gt1\)) och \(g\) avtar (\(0{,}8\lt1\))',
            p(r'När \(f\) har gått om \(g\) förblir den större.'))],
        r'För \(x\) större än cirka 2,9.')


def u_2_782(g):
    return enkel(
        [li(r'\(2C\cdot1{,}4^x=2\cdot\left(C\cdot1{,}4^x\right)\)',
            p(r'Varje funktionsvärde blir dubbelt så stort. Grafen sträcks ut till dubbla höjden och skär \(y\)-axeln '
              r'i \(2C\).')),
         li(r'Förändringsfaktorn \(1{,}4\) är densamma', p('Ökningen per steg är fortfarande 40 %.'))],
        r'Grafen blir dubbelt så hög och skär \(y\)-axeln i \(2C\).',
        ledtrad=r'Jämför \(2C\cdot1{,}4^x\) med \(C\cdot1{,}4^x\).')


def u_2_783(g):
    return enkel(
        [li(r'Förändringsfaktorn: \(a=\frac{f(1)}{f(0)}\)', mt(r'a=\frac{64}{80}=0{,}8')),
         li(r'Faktorn \(0{,}8\) är 0,2 mindre än 1', mt(r'1-0{,}8=0{,}2'), p('Värdet minskar med 20 % per steg.'))],
        '20 %.')


def u_2_784(g):
    return enkel(
        [li('Fördubblingstiden läses av i grafen: 4 timmar', p('500 vid 0 h, 1 000 vid 4 h och 2 000 vid 8 h.')),
         li(r'12 timmar är tre fördubblingstider: \(500\cdot2^3\)', mt(r'500\cdot2^3=500\cdot8=4000'))],
        '4000 bakterier.',
        ledtrad=r'Hur lång tid tar en fördubbling? Hur många fördubblingar ryms på 12 timmar?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
