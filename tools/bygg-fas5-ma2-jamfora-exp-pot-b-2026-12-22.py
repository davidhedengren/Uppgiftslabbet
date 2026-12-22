r"""Kvalitetslyft fas 5, Ma2c: jämföra exponential- och potensfunktioner, andra delen 2.444–2.803 (14 uppgifter, 2026-12-22).

Facit hade ⇒ och \quad, x³ och 3ˣ som vanlig text, ”Avrunda” i rubriker, ”alltså” och ”därför” i svarsraderna
och korta stycken utan rubriker (2.798–2.803). Nu har varje uppgift numrerade steg, och rubrikerna säger vad som
prövas eller visas, till exempel ”Pröva heltalen \(x=27\) och \(x=28\)” eller ”\(x^4\) växer med faktorn
\(\left(\frac{x+1}{x}\right)^4\)”. Ledtrådarna i 2.444b och 2.445b har fått \(x\) i matematikläge.
Uppgiftstexterna och svaren är oförändrade, och huvudledtrådarna som testet ma2-jamfora-exp-pot (2026-12-09)
kräver står kvar.

Kör: python3 tools/bygg-fas5-ma2-jamfora-exp-pot-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'jamfora_exponential_potens'


def u_2_444(g):
    a = [li(r'\(x\) är basen: ta kubikroten', mt(r'x=\sqrt[3]{50}'), mt(r'x\approx3{,}684'))]
    b = [li(r'\(x\) står i exponenten: logaritmera båda leden', mt(r'\lg(3^x)=\lg50'), mt(r'x\cdot\lg3=\lg50')),
         li(r'Dela med \(\lg3\)', mt(r'x=\frac{\lg50}{\lg3}'), mt(r'x\approx3{,}561'),
            p('I a) är basen okänd och man tar en rot. Här är exponenten okänd och man använder logaritmer.'))]
    return delf(g, (a, r'\(x\approx3{,}7\)', r'Vilken rot tar bort att ett tal är upphöjt till 3?'),
                (b, r'\(x\approx3{,}6\)', r'Här står \(x\) i exponenten. Använd en logaritm för att få ner exponenten.'))


def u_2_445(g):
    a = [li(r'I \(x^3\) är basen okänd och exponenten är 3',
            p(r'Därför är \(x^3=20\) en potensekvation. Den löses med kubikroten:'), mt(r'x=\sqrt[3]{20}'))]
    b = [li(r'I \(3^x\) är basen 3 och exponenten okänd',
            p(r'Därför är \(3^x=20\) en exponentialekvation. Den löses med logaritmer:'), mt(r'x\cdot\lg3=\lg20'),
            mt(r'x=\frac{\lg20}{\lg3}'))]
    return delf(g, (a, 'Potensekvation.', r'Står det okända talet i basen eller i exponenten i \(x^3\)?'),
                (b, 'Exponentialekvation.', r'Vilken del av potensen \(3^x\) innehåller det okända talet?'))


def u_2_446(g):
    return enkel(
        [li(r'Rita \(y=x^3\) och \(y=2^x\) och bestäm skärningen',
            p(r'Med <code>NLös(2^x=x^3)</code> fås skärningen där \(2^x\) går om:'), mt(r'x\approx9{,}94')),
         li(r'Pröva heltalen \(x=9\) och \(x=10\)', mt(r'2^9=512\lt9^3=729'), mt(r'2^{10}=1024\gt10^3=1000'))],
        r'Det minsta heltalet \(x\ge2\) är \(x=10\).')


def u_2_447(g):
    return enkel(
        [li(r'Fördubbla \(x\) i en potensfunktion \(f(x)=Cx^n\)', mt(r'f(2x)=C\cdot(2x)^n'), mt(r'=2^n\cdot Cx^n'),
            mt(r'=2^n\cdot f(x)')),
         li(r'Med \(n=1\) blir \(f(2x)=2\cdot f(x)\)',
            p(r'Motexempel: \(f(x)=5x\) fördubblas när \(x\) fördubblas, men den är inte exponentiell.'))],
        r'Påståendet är fel. Att en fördubbling av \(x\) ger en fördubbling av \(y\) räcker inte för att avgöra '
        'vilken typ av modell det är.')


def u_2_456(g):
    return enkel(
        [li(r'Rita \(y=5x^2\) och \(y=2\cdot1{,}6^x\) och bestäm skärningen',
            p(r'Med <code>NLös(2*1.6^x=5x^2)</code> fås skärningen där \(g\) går om \(f\):'), mt(r'x\approx12{,}80')),
         li(r'Pröva \(x=12\): \(g(12)\lt f(12)\)', mt(r'f(12)=720'), mt(r'g(12)\approx562{,}9')),
         li(r'Pröva \(x=13\): \(g(13)\gt f(13)\)', mt(r'f(13)=845'), mt(r'g(13)\approx900{,}7'))],
        r'Det minsta heltalet är \(x=13\).')


def u_2_511(g):
    return enkel(
        [li(r'Pröva \(x=27\): \(P\) är fortfarande större', mt(r'P(27)=30\cdot27^2=21\,870'),
            mt(r'E(27)=2\cdot1{,}4^{27}\approx17\,640')),
         li(r'Pröva \(x=28\): \(E\) har gått om', mt(r'P(28)=30\cdot28^2=23\,520'),
            mt(r'E(28)=2\cdot1{,}4^{28}\approx24\,695'))],
        r'Det minsta heltalsvärdet är \(x=28\).',
        ledtrad=r'Rita \(y=30x^2\) och \(y=2\cdot1{,}4^x\). Jämför värdena för heltalen närmast den punkt där '
                'graferna byter ordning.')


def u_2_512(g):
    return enkel(
        [li(r'\(1{,}5^x\) multipliceras alltid med \(1{,}5\) när \(x\) ökar med 1',
            p(r'Basen är konstant och \(x\) står i exponenten.')),
         li(r'\(x^4\) multipliceras med \(\left(\frac{x+1}{x}\right)^4\)',
            p(r'Den faktorn närmar sig 1 när \(x\) blir stort, till exempel från \(x=100\) till \(x=101\).'),
            mt(r'\left(\frac{101}{100}\right)^4\approx1{,}04'),
            p(r'Det är en ökning med cirka 4 %, mot 50 % för \(1{,}5^x\).'))],
        r'På lång sikt växer \(1{,}5^x\) snabbast.')


def u_2_757(g):
    return enkel(
        [li(r'Rita \(y=x^3\) och \(y=2^x\) och bestäm skärningarna för \(x\gt0\)', mt(r'x\approx1{,}37'), p('och'),
            mt(r'x\approx9{,}94')),
         li(r'Pröva \(x=2\) och \(x=5\) mellan skärningarna', mt(r'f(2)=8\gt g(2)=4'), mt(r'f(5)=125\gt g(5)=32')),
         li(r'Pröva \(x=10\) efter den andra skärningen', mt(r'f(10)=1000\lt g(10)=1024'),
            p(r'\(2^x\) fördubblas för varje steg, medan \(x^3\) ökar med en allt mindre faktor. Därför är \(2^x\) '
              'störst för alla större \\(x\\).'))],
        r'\(1{,}37\lt x\lt9{,}94\)')


def u_2_798(g):
    return enkel(
        [li(r'Graferna skär varandra där \(x^2=2^x\)', mt(r'2^2=2^2=4'), mt(r'2^4=4^2=16'),
            p(r'Skärningarna ligger vid \(x=2\) och \(x=4\).')),
         li(r'Mellan skärningarna ligger \(y=x^2\) överst',
            p(r'Efter \(x=4\) växer \(2^x\) förbi och förblir störst.'))],
        r'\(2\lt x\lt4\).')


def u_2_799(g):
    return enkel(
        [li(r'A multipliceras med 2 i varje steg', p(r'\(3,\ 6,\ 12,\ 24,\ 48\) ger \(A=3\cdot2^x\), en '
                                                    'exponentialfunktion.')),
         li(r'B följer \(3x^2\)', mt(r'3\cdot4^2=48'), p('Det är en potensfunktion.')),
         li(r'C ökar med 4 i varje steg', p(r'\(C=3+4x\) är linjär.'))],
        'A.')


def u_2_800(g):
    return enkel(
        [li(r'\(x\) står i basen: upphöj båda leden till \(\frac{1}{1{,}5}=\frac{2}{3}\)', mt(r'x=27^{2/3}'),
            mt(r'=\left(\sqrt[3]{27}\right)^2'), mt(r'=3^2=9')),
         li(r'Pröva \(x=9\) i ekvationen', mt(r'9^{1{,}5}=9\cdot\sqrt{9}'), mt(r'=9\cdot3=27'))],
        r'\(x=9\).')


def u_2_801(g):
    return enkel(
        [li(r'Pröva en potensfunktion \(f(x)=5x^2\)', mt(r'f(2x)=5\cdot(2x)^2'), mt(r'=5\cdot4x^2=4f(x)'),
            p(r'En fördubbling av \(x\) ger alltid fyra gånger så stort värde.')),
         li(r'Jämför med en exponentialfunktion \(5\cdot2^x\)', mt(r'f(2x)=5\cdot2^{2x}=5\cdot4^x'),
            p(r'Det är inte 4 gånger \(f(x)\) för alla \(x\).'))],
        r'\(f(x)=5x^2\) (eller en annan funktion \(f(x)=Cx^2\)).')


def u_2_802(g):
    return enkel(
        [li(r'En potensfunktion med \(n\gt0\) har \(a\cdot0^n=0\)', p('Grafen går genom origo: A.')),
         li(r'En exponentialfunktion har \(C\cdot b^0=C\gt0\)', p('Grafen skär \\(y\\)-axeln ovanför origo och blir '
                                                                  'aldrig 0: B.'))],
        'A.')


def u_2_803(g):
    return enkel(
        [li(r'Punkten \((1,\ 3)\): \(1^n=1\) för alla \(n\)', mt(r'a\cdot1^n=3'), mt(r'a=3')),
         li(r'Punkten \((2,\ 24)\): sätt in \(a=3\)', mt(r'3\cdot2^n=24'), mt(r'2^n=8'), mt(r'n=3')),
         li(r'Funktionen är \(y=3x^3\)', p(r'Pröva: \(3\cdot2^3=24\).'))],
        r'\(a=3\) och \(n=3\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
