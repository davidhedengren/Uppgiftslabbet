r"""Kvalitetslyft fas 5, Ma2c: jämföra exponential- och potensfunktioner, första delen 2.27–2.380 (12 uppgifter, 2026-12-22).

De äldsta korten hade facit utan rubriker, lösa formler som ”\[t=5\]:” mitt i en mening, ”alltså”, ”ungefär” och
”eleven” om Ali. Flera delkort saknade facit eller ledtråd. Nu säger rubrikerna vilket värde som prövas och vad
jämförelsen visar, till exempel ”Pröva \(x=13\) och \(x=14\)” eller ”För stora \(x\) vinner \(2^x\)”. Delkorten
har fått eget facit och egen ledtråd. I 2.201 stod funktionerna på en rad med \qquad, som blev för bred på mobil. Nu står de i löptext. Övriga
uppgiftstexter, huvudledtrådarna och svaren är oförändrade, och testet
ma2-jamfora-exp-pot (2026-12-09) kräver ledtrådarna i 2.27, 2.68, 2.200, 2.202 och 2.204.

Kör: python3 tools/bygg-fas5-ma2-jamfora-exp-pot-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'jamfora_exponential_potens'


def u_2_27(g):
    return enkel(
        [li(r'Rita \(y=3x^2\) och \(y=2\cdot1{,}6^x\) och bestäm skärningarna',
            p(r'Med <code>Skärning</code> eller <code>NLös(3x^2=2*1.6^x)</code> fås två skärningar för \(x\ge0\):'),
            mt(r'x\approx1{,}04'), p('och'), mt(r'x\approx11{,}11')),
         li(r'Pröva \(x=0\): \(g(0)=2\gt0=f(0)\)', p('Före den första skärningen är den exponentiella modellen större.')),
         li(r'Pröva \(x=3\) mellan skärningarna', mt(r'f(3)=27'), mt(r'g(3)=2\cdot1{,}6^3=8{,}192'),
            p('Där är potensmodellen större.')),
         li(r'För stora \(x\) växer \(2\cdot1{,}6^x\) snabbast', p('Efter den andra skärningen är den exponentiella '
                                                                    'modellen större igen.'))],
        r'Modellerna är lika vid \(x\approx1{,}04\) och \(x\approx11{,}11\). Den exponentiella modellen är större för '
        r'\(0\le x\lt1{,}04\) och för \(x\gt11{,}11\).')


def u_2_68(g):
    a = [li(r'Sätt in \(x=3\) i båda', mt(r'f(3)=3^3=27'), mt(r'g(3)=2^3=8'), p(r'\(27\gt8\), så \(f\) är störst.'))]
    b = [li(r'Sätt in \(x=10\) i båda', mt(r'f(10)=10^3=1000'), mt(r'g(10)=2^{10}=1024'),
            p(r'\(1024\gt1000\), så \(g\) är störst.'))]
    return delf(g, (a, r'\(f\)', r'Beräkna \(3^3\) och \(2^3\).'), (b, r'\(g\)', r'Beräkna \(10^3\) och \(2^{10}\).'))


def u_2_110(g):
    return enkel(
        [li(r'För negativa \(x\) är \(4^x\) ett litet positivt tal', mt(r'x=-3\text{: }9\gt\tfrac{1}{64}'),
            mt(r'x=-2\text{: }4\gt\tfrac{1}{16}'), mt(r'x=-1\text{: }1\gt\tfrac{1}{4}')),
         li(r'Pröva \(x=0,\ 1,\ 2,\ 3,\ 4\)', mt(r'x=0\text{: }0\lt1'), mt(r'x=1\text{: }1\lt4'),
            mt(r'x=2\text{: }4\lt16'), p(r'För större \(x\) växer \(4^x\) ännu snabbare än \(x^2\).'))],
        r'\(x=-3,-2,-1\).')


def u_2_199(g):
    return enkel(
        [li(r'Vid \(x=4\) är \(2^4=4^2=16\)', p(r'Där är funktionerna lika.')),
         li(r'Pröva det minsta tillåtna heltalet \(x=5\)', mt(r'2^5=32'), mt(r'5^2=25'),
            p(r'Redan där gäller \(2^5\gt5^2\).'))],
        r'Det minsta heltalet \(x\ge5\) är \(x=5\).')


def u_2_200(g):
    return enkel(
        [li(r'Vid \(x=10\) är \(x^5\) mycket större', mt(r'10^5=100\,000'), mt(r'2^{10}=1024')),
         li(r'Pröva ett större värde, \(x=23\)', mt(r'23^5=6\,436\,343'), mt(r'2^{23}=8\,388\,608'),
            p(r'Där har \(2^x\) gått om \(x^5\).')),
         li(r'\(2^x\) fördubblas för varje steg i \(x\)',
            p(r'Den procentuella ökningen hos \(x^5\) blir allt mindre när \(x\) växer. Därför vinner \(2^x\) till slut.'))],
        'Påståendet är fel. Ett enda exempel, som \\(x=10\\), räcker inte för att bevisa ett påstående om alla \\(x\\).')


def u_2_201(g):
    return enkel(
        [li(r'Rita \(f(x)=50x^2\) och \(g(x)=200\cdot1{,}15^x\) och bestäm skärningarna',
            mt(r'x\approx2{,}36'), p('och'), mt(r'x\approx44{,}34')),
         li(r'Pröva \(x=10\) mellan skärningarna', mt(r'f(10)=5000'), mt(r'g(10)\approx809'), p(r'Där är \(f\gt g\).')),
         li(r'Pröva \(x=0\) och \(x=60\) utanför', mt(r'f(0)=0\lt g(0)=200'), mt(r'f(60)=180\,000'),
            mt(r'g(60)\approx8{,}7\cdot10^5'), p(r'Där är \(g\gt f\).'))],
        r'\(f(x)\gt g(x)\) för \(2{,}36\lt x\lt44{,}34\)',
        t=g['t'].replace(r'<p>\[f(x)=50x^2\qquad\text{och}\qquad g(x)=200\cdot1{,}15^x.\]</p>',
                         r'<p>\(f(x)=50x^2\) och \(g(x)=200\cdot1{,}15^x\).</p>'))


def u_2_202(g):
    a = [li(r'Sätt in \(t=5\) i båda', mt(r'f(5)=40\cdot5^{1{,}5}\approx447'), mt(r'g(5)=100\cdot1{,}25^5\approx305'),
            p(r'\(f(5)\gt g(5)\).'))]
    b = [li(r'Sätt in \(t=15\) i båda', mt(r'f(15)=40\cdot15^{1{,}5}\approx2324'),
            mt(r'g(15)=100\cdot1{,}25^{15}\approx2842'), p(r'\(g(15)\gt f(15)\).'))]
    return delf(g, (a, 'f', r'Beräkna \(f(5)\) och \(g(5)\) och jämför.'),
                (b, 'g', r'Beräkna \(f(15)\) och \(g(15)\) och jämför.'))


def u_2_203(g):
    return enkel(
        [li(r'Lös \(10\cdot1{,}3^n=15n^2\) digitalt', p(r'Skärningen för \(n\ge1\) ligger vid \(n\approx26{,}54\).')),
         li(r'Pröva heltalen \(n=26\) och \(n=27\)', mt(r'A(26)=10\,140'), mt(r'B(26)\approx9170'),
            mt(r'A(27)=10\,935'), mt(r'B(27)\approx11\,921')),
         li(r'Faktorn \(1{,}3\) säger hur \(B\) växer, inte när \(B\) går om \(A\)',
            p('Det beror också på startnivåerna 15 och 10 och på hur snabbt \\(15n^2\\) växer. Hela uttrycken måste '
              'jämföras.'))],
        r'B går om A mellan 26 och 27 delar. För heltal sker det första gången vid \(n=27\).')


def u_2_204(g):
    return enkel(
        [li(r'Pröva \(x=13\)', mt(r'f(13)=4\cdot13^2=676'), mt(r'g(13)=3\cdot1{,}5^{13}\approx584'),
            p(r'Där är \(g(x)\lt f(x)\).')),
         li(r'Pröva \(x=14\)', mt(r'f(14)=4\cdot14^2=784'), mt(r'g(14)=3\cdot1{,}5^{14}\approx876'),
            p(r'Där är \(g(x)\gt f(x)\).'))],
        r'Det minsta heltalet är \(x=14\).')


def u_2_230(g):
    return enkel(
        [li(r'I \(x^4=80\) är \(x\) basen: en potensekvation',
            p(r'Den löses med fjärderoten: \(x=\pm\sqrt[4]{80}\).')),
         li(r'I \(4^x=80\) står \(x\) i exponenten: en exponentialekvation',
            p('Den löses med logaritmer eller digitalt:'), mt(r'x=\frac{\lg80}{\lg4}'))],
        r'\(x^4=80\) är en potensekvation och löses med fjärderoten. \(4^x=80\) är en exponentialekvation och löses '
        'med logaritmer.')


def u_2_232(g):
    a = [li(r'\(x\) är basen: en potensekvation', mt(r'x^4=81=3^4'), p('Jämn exponent ger två lösningar:'),
            mt(r'x=3'), p('eller'), mt(r'x=-3'))]
    b = [li(r'\(x\) står i exponenten: skriv 81 som en potens av 3', mt(r'3^x=3^4'), mt(r'x=4'))]
    return delf(g, (a, r'\(x=-3\) eller \(x=3\). Här är \(x\) basen, så man tar fjärderoten.',
                    r'Vilket tal upphöjt till 4 blir 81? Glöm inte den negativa lösningen.'),
                (b, r'\(x=4\). Här står \(x\) i exponenten, så man jämför exponenter.',
                    r'Skriv 81 som en potens av 3.'))


def u_2_380(g):
    return enkel(
        [li(r'Rita \(y=x^5\) och \(y=2^x\) och bestäm alla positiva skärningar',
            p(r'Med <code>NLös(x^5=2^x)</code> i olika intervall fås två skärningar:'), mt(r'x\approx1{,}18'),
            p('och'), mt(r'x\approx22{,}44')),
         li(r'\(x=10\) ligger mellan skärningarna', mt(r'10^5=100\,000\gt1024=2^{10}'),
            p('Ali ser bara hur funktionerna beter sig där.')),
         li(r'För stora \(x\) vinner \(2^x\)', p(r'\(2^x\) växer snabbare än varje fast potens som \(x^5\). Efter den '
                                                  r'andra skärningen är \(g(x)\gt f(x)\).'))],
        r'Påståendet är fel. Graferna har två positiva skärningspunkter, och ett testvärde kan inte avgöra en olikhet '
        r'för alla \(x\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
