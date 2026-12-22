r"""Kvalitetslyft fas 5, Ma2c: exponentialekvationer, tredje delen 2.650–2.665 (14 uppgifter, 2026-12-22).

Förut:
- Facit till de svåra uppgifterna på nivå 3–5 var löptext med ”Alltså”, ”ungefär” och ⇒.
- De fyra ekvationerna som blir andragradsekvationer i \(u=2^x\) eller \(u=3^x\) (2.650, 2.654, 2.655, 2.657)
  löstes genom faktorisering.

Nu:
- Facit har numrerade steg. Rubriken säger vad som görs, till exempel ”Sätt \(u=3^x\), där \(u\gt0\)” eller
  ”Kvoten tar bort \(C\)”.
- Andragradsekvationerna i \(u\) löses med pq-formeln. Den negativa roten förkastas med motiveringen att en
  potens alltid är positiv.
- Uppgifterna med två modeller samlar potenserna till en kvot.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialekvationer-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialekvationer'


def u_2_650(g):
    return enkel(
        [li(r'Skriv \(9^x=(3^x)^2\) och sätt \(u=3^x\), där \(u\gt0\)', mt(r'u^2-4u=45'), mt(r'u^2-4u-45=0')),
         li(r'pq-formeln med \(p=-4\) och \(q=-45\)', mt(r'u=2\pm\sqrt{4+45}'), mt(r'=2\pm7'), mt(r'u=9'), p('eller'),
            mt(r'u=-5')),
         li(r'\(3^x\) är alltid positivt, så bara \(u=9\) duger', mt(r'3^x=9=3^2'), mt(r'x=2'),
            p(r'Pröva: \(81-4\cdot9=45\).'))],
        r'\(x=2\).')


def u_2_651(g):
    return enkel(
        [li(r'Skriv båda termerna med \(2^x\): \(2^{x+2}=4\cdot2^x\) och \(2^{x-1}=\frac{1}{2}\cdot2^x\)',
            mt(r'4\cdot2^x+\frac{1}{2}\cdot2^x=36')),
         li(r'Bryt ut \(2^x\)', mt(r'\frac{9}{2}\cdot2^x=36'), mt(r'2^x=8')),
         li(r'\(8=2^3\)', mt(r'x=3'), p(r'Pröva: \(2^5+2^2=32+4=36\).'))],
        r'\(x=3\).')


def u_2_653(g):
    return enkel(
        [li(r'Skriv 125 som en femma-potens: \(125=5^3\)', mt(r'5^{x^2-4x}=5^3')),
         li(r'Samma bas ger samma exponent', mt(r'x^2-4x=3'), mt(r'x^2-4x-3=0')),
         li(r'pq-formeln med \(p=-4\) och \(q=-3\)', mt(r'x=2\pm\sqrt{4+3}'), mt(r'x=2\pm\sqrt7'))],
        r'\(x=2-\sqrt7\) eller \(x=2+\sqrt7\).')


def u_2_654(g):
    return enkel(
        [li(r'Skriv allt med basen 2 och sätt \(u=2^x\), där \(u\gt0\)', mt(r'4^x=(2^x)^2=u^2'),
            mt(r'2^{x+1}=2\cdot2^x=2u'), mt(r'u^2+2u-48=0')),
         li(r'pq-formeln med \(p=2\) och \(q=-48\)', mt(r'u=-1\pm\sqrt{1+48}'), mt(r'=-1\pm7'), mt(r'u=6'), p('eller'),
            mt(r'u=-8')),
         li(r'\(2^x\gt0\), så bara \(2^x=6\) duger', mt(r'x\lg2=\lg6'), mt(r'x=\frac{\lg6}{\lg2}\approx2{,}58'),
            p(r'Pröva: \(2^x=6\) ger \(4^x=36\) och \(2^{x+1}=12\), och \(36+12=48\).'))],
        r'\(x=\dfrac{\lg6}{\lg2}\).')


def u_2_655(g):
    return enkel(
        [li(r'Skriv \(3^{2x+1}=3\cdot(3^x)^2\) och sätt \(u=3^x\)', mt(r'3u^2-10u+3=0')),
         li(r'Dela med 3 för att få normalform', mt(r'u^2-\frac{10}{3}u+1=0')),
         li(r'pq-formeln med \(p=-\frac{10}{3}\) och \(q=1\)', mt(r'u=\frac{5}{3}\pm\sqrt{\frac{25}{9}-1}'),
            mt(r'=\frac{5}{3}\pm\frac{4}{3}'), mt(r'u=3'), p('eller'), mt(r'u=\frac{1}{3}')),
         li(r'Tillbaka till \(3^x\)', mt(r'3^x=3^1'), mt(r'x=1'), p('eller'), mt(r'3^x=3^{-1}'), mt(r'x=-1'))],
        r'\(x=-1\) eller \(x=1\).')


def u_2_657(g):
    return enkel(
        [li(r'Skriv alla baser som potenser av 2', mt(r'2^x+2^{3x}=10\cdot2^{2x-2}')),
         li(r'Dela med \(2^x\), som aldrig är 0', mt(r'1+2^{2x}=10\cdot2^{x-2}')),
         li(r'Sätt \(u=2^x\): \(2^{2x}=u^2\) och \(2^{x-2}=\frac{u}{4}\)', mt(r'1+u^2=\frac{10u}{4}'),
            mt(r'u^2-2{,}5u+1=0')),
         li(r'pq-formeln med \(p=-2{,}5\) och \(q=1\)', mt(r'u=1{,}25\pm\sqrt{1{,}5625-1}'), mt(r'=1{,}25\pm0{,}75'),
            mt(r'u=2'), p('eller'), mt(r'u=0{,}5')),
         li(r'\(2^x=2\) eller \(2^x=2^{-1}\)', mt(r'x=1'), p('eller'), mt(r'x=-1'),
            p(r'Pröva \(x=1\): \(2+8=10=10\cdot4^0\).'))],
        r'\(x=-1\) eller \(x=1\).')


def u_2_658(g):
    return enkel(
        [li('En modell för varje kultur', mt(r'A(t)=12\,000\cdot1{,}35^t'), mt(r'B(t)=30\,000\cdot1{,}08^t')),
         li(r'Lika många: dela med \(12\,000\cdot1{,}08^t\)', mt(r'\left(\frac{1{,}35}{1{,}08}\right)^t=\frac{30\,000}{12\,000}'),
            mt(r'1{,}25^t=2{,}5')),
         li(r'Logaritmera: \(t\lg1{,}25=\lg2{,}5\)', mt(r't=\frac{\lg2{,}5}{\lg1{,}25}'), mt(r't\approx4{,}11'))],
        'Efter cirka 4,1 timmar.')


def u_2_659(g):
    return enkel(
        [li(r'Räkna \(t\) från klockan 11.00: första dosen har verkat i \(t+3\) timmar',
            mt(r'24\cdot0{,}8^{t+3}+15\cdot0{,}8^t=10')),
         li(r'Bryt ut \(0{,}8^t\)', mt(r'0{,}8^t\left(24\cdot0{,}8^3+15\right)=10'), mt(r'24\cdot0{,}8^3=12{,}288'),
            mt(r'27{,}288\cdot0{,}8^t=10')),
         li(r'Logaritmera: \(t\lg0{,}8=\lg\frac{10}{27{,}288}\)', mt(r't=\frac{\lg(10/27{,}288)}{\lg0{,}8}'),
            mt(r't\approx4{,}50'))],
        'Cirka 4,5 timmar efter den andra dosen.')


def u_2_660(g):
    return enkel(
        [li(r'Samma startkapital \(K\), faktorn \(b\) för konto B', mt(r'K\cdot b^6=1{,}20\cdot K\cdot1{,}04^6'),
            mt(r'b^6=1{,}20\cdot1{,}04^6')),
         li(r'Sjätteroten: \(\left(b^6\right)^{1/6}=b\)', mt(r'b=1{,}04\cdot1{,}20^{1/6}'), mt(r'b\approx1{,}0721'),
            p('Förändringsfaktorn 1,0721 betyder en ökning med 7,2 % per år.'))],
        'Cirka 7,2 % per år.')


def u_2_661(g):
    return enkel(
        [li(r'En ekvation för varje mätning', mt(r'C\cdot a^4=72'), mt(r'C\cdot a^{10}=30')),
         li(r'Kvoten tar bort \(C\): \(\frac{Ca^{10}}{Ca^4}=a^6\)', mt(r'a^6=\frac{30}{72}=\frac{5}{12}'),
            mt(r'a=\left(\frac{5}{12}\right)^{1/6}\approx0{,}8642')),
         li(r'Startmängden ur \(C\cdot a^4=72\)', mt(r'C=\frac{72}{a^4}'), mt(r'C\approx129{,}1')),
         li(r'Halveringstiden \(T\): \(a^T=0{,}5\)', mt(r'T=\frac{\lg0{,}5}{\lg a}'), mt(r'T\approx4{,}75'))],
        'Cirka 129 g från början och halveringstiden cirka 4,8 år.')


def u_2_662(g):
    return enkel(
        [li(r'Dubbelt så stor: \(A(t)=2\cdot B(t)\)', mt(r'800\cdot1{,}12^t=2800\cdot1{,}04^t')),
         li(r'Dela med \(800\cdot1{,}04^t\): potenserna blir en kvot', mt(r'\left(\frac{1{,}12}{1{,}04}\right)^t=3{,}5'),
            mt(r'\left(\frac{14}{13}\right)^t=3{,}5')),
         li(r'Logaritmera: \(t\lg\frac{14}{13}=\lg3{,}5\)', mt(r't=\frac{\lg3{,}5}{\lg(14/13)}'), mt(r't\approx16{,}9'),
            p('A växer snabbast, så efter den tiden förblir A mer än dubbelt så stor.'))],
        'Efter cirka 16,9 år.')


def u_2_663(g):
    return enkel(
        [li(r'År 3 och år \(3+4=7\)', mt(r'C\cdot a^3=180\,000'), mt(r'C\cdot a^7=120\,000')),
         li(r'Kvoten tar bort \(C\): \(\frac{Ca^7}{Ca^3}=a^4\)', mt(r'a^4=\frac{120\,000}{180\,000}=\frac{2}{3}'),
            mt(r'a=\left(\frac{2}{3}\right)^{1/4}\approx0{,}9036'),
            p('Förändringsfaktorn 0,9036 betyder en minskning med cirka 9,6 % per år.')),
         li(r'Ursprungligt värde ur \(C\cdot a^3=180\,000\)', mt(r'C=\frac{180\,000}{a^3}'), mt(r'C\approx243\,973'))],
        'Cirka 244 000 kr och 9,6 % värdeminskning per år.')


def u_2_664(g):
    return enkel(
        [li(r'Tre steg: tillväxt i \(t\) timmar, 60 % kvar, två timmars tillväxt',
            mt(r'5000\cdot1{,}25^t\cdot0{,}60\cdot1{,}25^2=18\,000')),
         li(r'Slå ihop potenserna: \(1{,}25^t\cdot1{,}25^2=1{,}25^{t+2}\)', mt(r'3000\cdot1{,}25^{t+2}=18\,000'),
            mt(r'1{,}25^{t+2}=6')),
         li(r'Logaritmera: \((t+2)\lg1{,}25=\lg6\)', mt(r't+2=\frac{\lg6}{\lg1{,}25}'), mt(r't+2\approx8{,}03'),
            mt(r't\approx6{,}03'))],
        'Ämnet tillsattes cirka 6,0 timmar efter start.')


def u_2_665(g):
    return enkel(
        [li(r'Från år 2 till år 5 går tre år: \(Ca^5=1{,}40\cdot Ca^2\)', mt(r'a^3=1{,}40')),
         li(r'Från år 5 till år 11 går sex år: \(a^6=(a^3)^2\)', mt(r'a^6=1{,}40^2'), mt(r'=1{,}96')),
         li(r'Förändringsfaktorn 1,96 är en ökning med \(96\,\%\)', mt(r'1{,}96-1=0{,}96'))],
        '96 %.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
