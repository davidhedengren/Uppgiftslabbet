r"""Kvalitetslyft fas 5, Ma2c: exponentialgraf, tredje delen 2.1195–2.1228 (14 uppgifter, 2026-12-22).

Påfyllnaden 2026-10-25/26 hade rubriker utan matematik, ⇒ och \quad, gathered-block med flera räkningar och
”Ungefär” i svaret i 2.1228. Rubriker som ”Kontrollera ett värde till” och ”Det första heltalet med ett värde över
10 000” säger nu vad som prövas. Ledtrådarna i 2.1195, 2.1197 och 2.1227 har fått \(x\) och \(y\) i matematikläge, och i 2.1203 och 2.1224 är
”ungefär” borta.
Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialgraf-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialgraf'


def u_2_1195(g):
    return enkel(
        [li(r'\(f(0)\) är där grafen skär \(y\)-axeln', mt(r'f(0)=5')),
         li(r'\(f(1)\) läses av vid \(x=1\)', mt(r'f(1)=10'), p(r'Det stämmer med \(f(1)=5\cdot2^1\), dubbelt så stort.'))],
        r'\(f(0)=5\), \(f(1)=10\)',
        ledtrad=r'\(f(0)\) är där grafen skär \(y\)-axeln.')


def u_2_1197(g):
    return enkel(
        [li(r'Startvärdet: \(f(0)=3\)', p(r'Grafen ska skära \(y\)-axeln i 3.')),
         li(r'Faktorn \(0{,}8\lt1\) ger en avtagande graf', p('Den graf som skär i 3 och sjunker åt höger är A.'))],
        'A',
        ledtrad=r'Var skär grafen \(y\)-axeln? Växer eller avtar den?')


def u_2_1201(g):
    return enkel(
        [li(r'Förändringsfaktorn: kvoten mellan två värden ett steg isär', mt(r'a=\frac{35}{50}=0{,}7')),
         li(r'Faktorn \(0{,}7\) är 0,3 mindre än 1', mt(r'1-0{,}7=0{,}3'), p('Storheten minskar med 30 % per steg.'))],
        '30 %')


def u_2_1202(g):
    return enkel(
        [li(r'Läs av tiden från \(80\) mg till \(40\) mg', p('Det tar 6 timmar.')),
         li(r'Pröva nästa halvering: 40 mg till 20 mg', p('Det tar ytterligare 6 timmar, så halveringstiden är '
                                                          'densamma.'))],
        '6 h')


def u_2_1203(g):
    return enkel(
        [li(r'Sätt \(f(x)=g(x)\) och skriv \(0{,}5^x=\frac{1}{2^x}\)', mt(r'2^x=32\cdot0{,}5^x'), mt(r'2^x=\frac{32}{2^x}')),
         li(r'Multiplicera med \(2^x\): \(2^x\cdot2^x=2^{2x}\)', mt(r'2^{2x}=32'), mt(r'2^{2x}=2^5')),
         li(r'Samma bas: exponenterna är lika', mt(r'2x=5'), mt(r'x=2{,}5'),
            p('Det stämmer med figuren, där graferna skär varandra mitt mellan 2 och 3.'))],
        r'\(x=2{,}5\)',
        ledtrad=r'Läs av skärningen i figuren. Skriv sedan \(0{,}5^x=\frac{1}{2^x}\).')


def u_2_1204(g):
    return enkel(
        [li(r'Dela \(f(3)\) med \(f(1)\) så att \(C\) försvinner', mt(r'a^2=\frac{24}{6}=4'), mt(r'a=2')),
         li(r'Sätt in \(a=2\) och punkten \((1,\ 6)\)', mt(r'2C=6'), mt(r'C=3'))],
        r'\(f(x)=3\cdot2^x\)')


def u_2_1205(g):
    return enkel(
        [li(r'Två steg i \(x\) ger faktorn \(a^2\)', mt(r'a^2=\frac{12{,}5}{50}=0{,}25'), mt(r'a=0{,}5')),
         li(r'Två steg bakåt från \(f(2)=50\): \(C\cdot0{,}5^2=50\)', mt(r'0{,}25C=50'), mt(r'C=200'),
            p(r'\(f(0)=C\).'))],
        r'\(f(0)=200\)')


def u_2_1206(g):
    return enkel(
        [li(r'Startvärden: \(f(0)=100\) och \(g(0)=50\)', p(r'\(f\) börjar högst.')),
         li(r'Faktorer: \(1{,}2\gt1{,}1\)', p(r'\(g\) ökar med 20 % per steg och \(f\) med 10 %. \(g\) växer snabbare och '
                                              r'går till slut om \(f\), trots det lägre startvärdet.'))],
        r'\(g\) går till slut om \(f\).')


def u_2_1223(g):
    return enkel(
        [li(r'Två år mellan punkterna: faktorn \(a\) används två gånger', mt(r'400\cdot a^2=289'),
            mt(r'a^2=\frac{289}{400}=0{,}7225')),
         li(r'\(a\gt0\), så \(a=\sqrt{0{,}7225}\)', mt(r'a=0{,}85')),
         li(r'Faktorn \(0{,}85\) betyder att 85 % finns kvar', mt(r'100\,\%-85\,\%=15\,\%'))],
        'Värdet minskar med 15 % per år.')


def u_2_1224(g):
    return enkel(
        [li(r'Elsa: \(E(x)=1000+250x\). Omar: \(O(x)=1000\cdot1{,}12^x\)',
            p('Grafen visar att kurvorna skär varandra mellan 12 och 13 år.')),
         li(r'Pröva \(x=12\): Elsa har fortfarande mer', mt(r'E(12)=4000'), mt(r'O(12)=1000\cdot1{,}12^{12}\approx3896')),
         li(r'Pröva \(x=13\): Omar har mer', mt(r'E(13)=4250'), mt(r'O(13)=1000\cdot1{,}12^{13}\approx4363'))],
        'Efter 13 år.',
        ledtrad='Mellan vilka hela år skär graferna varandra? Räkna ut båda beloppen för de hela år som ligger närmast.')


def u_2_1225(g):
    return enkel(
        [li(r'Startvärdet: \(f(0)=5\cdot0{,}7^0=5\)', p('Graferna A och B börjar på 5, men C börjar på 7.')),
         li(r'Faktorn \(0{,}7\lt1\) ger en avtagande graf', p('A växer, så den kan inte vara rätt.')),
         li(r'Pröva \(f(1)=5\cdot0{,}7=3{,}5\)', p(r'Graf B går genom \((1;\ 3{,}5)\).'))],
        'Graf B.')


def u_2_1226(g):
    return enkel(
        [li(r'Tio år: faktorn \(a\) används tio gånger', mt(r'2000\cdot a^{10}=6212'), mt(r'a^{10}=3{,}106')),
         li(r'Ta tionde roten: \(a=3{,}106^{1/10}\)', mt(r'a\approx1{,}120')),
         li(r'Faktorn \(1{,}12\) betyder en ökning med 12 %', mt(r'2000\cdot1{,}12^{10}\approx6212'))],
        'Beloppet ökar med 12 % per år.')


def u_2_1227(g):
    return enkel(
        [li(r'Grafen slutar vid \(f(4)=80\), och värdet fördubblas för varje steg', mt(r'f(5)=160'), mt(r'f(6)=320'),
            mt(r'f(7)=640'), mt(r'f(8)=1280'), mt(r'f(9)=2560')),
         li(r'Fortsätt fördubbla förbi 10 000', mt(r'f(10)=5120'), mt(r'f(11)=10\,240')),
         li(r'\(f(10)\lt10\,000\lt f(11)\)', p(r'Första heltalet med ett värde över 10 000 är \(x=11\).'))],
        r'\(x=11\)',
        ledtrad=r'Vad händer med funktionsvärdet när \(x\) ökar med 1? Fortsätt från det sista värdet i grafen.')


def u_2_1228(g):
    return enkel(
        [li(r'Två år: faktorn \(a\) används två gånger', mt(r'500\cdot a^2=720'), mt(r'a^2=1{,}44'), mt(r'a=1{,}2')),
         li(r'Ett år bakåt: dela med \(a=1{,}2\)', mt(r'\frac{500}{1{,}2}\approx416{,}7'),
            p(r'Det är samma sak som att sätta in \(t=-1\) i \(N(t)=500\cdot1{,}2^t\).'))],
        'Cirka 417 fåglar.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
