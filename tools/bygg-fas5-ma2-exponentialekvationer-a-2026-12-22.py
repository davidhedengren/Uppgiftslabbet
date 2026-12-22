r"""Kvalitetslyft fas 5, Ma2c: exponentialekvationer, första delen 2.14–2.279 (15 uppgifter, 2026-12-22).

Förut:
- Facit var korta stycken med en NLös-rad. Uppgifterna på nivå 1 hade en ⇒-kedja under en allmän rubrik.
- Ledtrådarna i 2.221 och 2.223 föreslog digitala verktyg, fast uppgifterna bara tillåter miniräknare.
- Ledtrådarna i 2.14 och 2.249 talade om ”verktyget”, ”modellen” och avrundning, fast uppgiften är en ren
  ekvation.

Nu:
- Varje facit isolerar potensen först. Därefter logaritmeras båda leden, och rubriken visar potenslagen
  \(\lg a^x=x\lg a\). Där GeoGebra är tillåtet står NLös som ett sista steg.
- Uppgifterna på nivå 1 med heltalssvar skriver båda leden som potenser med samma bas.
- I 2.77 och 2.117 är ”Endast svar krävs” borttaget ur uppgiftstexten. Det är en instruktion om svarets form.
- I 2.261 är ”Avrunda först nu …” borttaget ur delfacit.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialekvationer-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, har, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialekvationer'


def logsteg(bas, hl, x='x'):
    """Logaritmera \\(bas^x=hl\\) och lös ut x."""
    return li(rf'Logaritmera: \(\lg{bas}^{x}={x}\lg{bas}\)', mt(rf'{x}\lg{bas}=\lg{hl}'),
              mt(rf'{x}=\frac{{\lg{hl}}}{{\lg{bas}}}'))


def u_2_14(g):
    return enkel(
        [li(r'Dela båda leden med 500', mt(r'1{,}12^x=\frac{900}{500}'), mt(r'1{,}12^x=1{,}8')),
         logsteg(r'1{,}12', r'1{,}8'),
         li(r'Räkna ut kvoten', mt(r'x\approx5{,}19')),
         li(r'Samma lösning i GeoGebra', p(r'Skriv <code>NLös(500*1.12^x=900)</code> i CAS-fönstret.'))],
        r'\(x\approx5{,}2\).',
        ledtrad=r'\(x\) står i exponenten. Dela först med 500 och logaritmera sedan båda leden, eller lös ekvationen i '
                r'GeoGebra.')


def u_2_15(g):
    return enkel(
        [li(r'Sätt \(N(t)=1100\) och dela med 750', mt(r'750\cdot1{,}08^t=1100'), mt(r'1{,}08^t=\frac{1100}{750}'),
            mt(r'1{,}08^t\approx1{,}4667')),
         li(r'Logaritmera: \(\lg1{,}08^t=t\lg1{,}08\)', mt(r't=\frac{\lg(1100/750)}{\lg1{,}08}'), mt(r't\approx4{,}98'),
            p(r'I GeoGebra ger <code>NLös(750*1.08^t=1100)</code> samma värde.')),
         li(r'Pröva på var sin sida: \(N(4{,}9)\) och \(N(5{,}0)\)', mt(r'N(4{,}9)\approx1094'), mt(r'N(5{,}0)\approx1102'),
            p('Modellen passerar 1 100 mellan de två tiderna.'))],
        'Modellen passerar 1 100 efter cirka 5,0 år.',
        ledtrad=r'Sätt \(N(t)=1100\) och lös ekvationen med logaritmer eller i GeoGebra.')


def u_2_55(g):
    return enkel(
        [li('Dela båda leden med 3', mt(r'2^{x+1}=16')),
         li(r'Skriv 16 som en tvåpotens: \(16=2^4\)', mt(r'2^{x+1}=2^4')),
         li(r'Samma bas ger samma exponent: \(x+1=4\)', mt(r'x=3'), p(r'Pröva: \(3\cdot2^4=3\cdot16=48\).'))],
        r'\(x=3\)')


def u_2_56(g):
    return enkel(
        [li('Dela båda leden med 7', mt(r'1{,}3^x=\frac{20}{7}')),
         logsteg(r'1{,}3', r'\frac{20}{7}'),
         li(r'Räkna ut kvoten', mt(r'x\approx4{,}0014'), p(r'Pröva: \(7\cdot1{,}3^4=7\cdot2{,}8561\approx20\).'))],
        r'\(x\approx4{,}00\)')


def u_2_77(g):
    har(g, '<p><em>Endast svar krävs.</em></p>')
    return enkel(
        [li('Dela båda leden med 3', mt(r'2^x=16')),
         li(r'Skriv 16 som en tvåpotens: \(16=2^4\)', mt(r'2^x=2^4'), mt(r'x=4'))],
        r'\(x=4\)',
        t=g['t'].replace('<p><em>Endast svar krävs.</em></p>', ''))


def u_2_95(g):
    return enkel(
        [li(r'Gränsen: \(640\cdot0{,}8^t=100\)', mt(r'0{,}8^t=\frac{100}{640}'), mt(r'0{,}8^t=0{,}15625')),
         li(r'Logaritmera: \(\lg0{,}8^t=t\lg0{,}8\)', mt(r't=\frac{\lg0{,}15625}{\lg0{,}8}'), mt(r't\approx8{,}32'),
            p(r'I GeoGebra ger <code>NLös(640*0.8^t=100)</code> samma värde.')),
         li(r'Pröva hela timmar: \(N(8)\) och \(N(9)\)', mt(r'N(8)=640\cdot0{,}8^8\approx107'),
            mt(r'N(9)=640\cdot0{,}8^9\approx86'), p('Efter 8 timmar är mängden fortfarande över 100.'))],
        'Efter 9 timmar.')


def u_2_117(g):
    har(g, '<p>Endast svar krävs.</p>')
    return enkel(
        [li('Dela båda leden med 4', mt(r'3^x=27')),
         li(r'Skriv 27 som en tre-potens: \(27=3^3\)', mt(r'3^x=3^3'), mt(r'x=3'))],
        r'\(x=3\)',
        t=g['t'].replace('<p>Endast svar krävs.</p>', ''))


def u_2_196(g):
    return enkel(
        [li(r'Förändringsfaktorn per timme: \(900a^4=2025\)', mt(r'a^4=\frac{2025}{900}'), mt(r'a^4=2{,}25'),
            mt(r'a=2{,}25^{1/4}\approx1{,}2247')),
         li(r'Sätt \(900\cdot a^t=6834\)', mt(r'a^t=\frac{6834}{900}'), mt(r'a^t\approx7{,}593')),
         li(r'Logaritmera: \(t\lg a=\lg7{,}593\)', mt(r't=\frac{\lg7{,}593}{\lg1{,}2247}'), mt(r't\approx10{,}0'),
            p(r'I GeoGebra ger <code>NLös(900*1.2247^t=6834)</code> samma värde.'))],
        'Efter cirka 10,0 timmar.')


def u_2_221(g):
    return enkel(
        [li('Dela båda leden med 3', mt(r'1{,}08^x=2')),
         logsteg(r'1{,}08', '2'),
         li('Räkna ut kvoten', mt(r'x\approx9{,}01'),
            p(r'Pröva: \(3\cdot1{,}08^9\approx3\cdot2{,}00=6\).'))],
        r'\(x\approx9{,}0\).',
        ledtrad=r'Dividera först med 3. Logaritmera sedan båda leden i \(1{,}08^x=2\).')


def u_2_222(g):
    return enkel(
        [li(r'Skriv 125 som \(5^3\) och använd \(a^u=5\)', mt(r'a^{3u}=(a^u)^3'), mt(r'=5^3=125'),
            p(r'Så \(x=3u\) är en lösning till \(a^x=125\).')),
         li(r'Ekvationen \(a^x=125\) har bara en lösning',
            p(r'Funktionen \(a^x\) är växande om \(a\gt1\) och avtagande om \(0\lt a\lt1\). Den antar därför värdet 125 '
              'högst en gång.'))],
        r'Lösningen är \(x=3u\).')


def u_2_223(g):
    return enkel(
        [li('Dela båda leden med 2', mt(r'1{,}15^x=2{,}5')),
         logsteg(r'1{,}15', r'2{,}5'),
         li('Räkna ut kvoten', mt(r'x\approx6{,}56'))],
        r'\(x\approx6{,}6\).',
        ledtrad=r'Dividera först med 2. Logaritmera sedan båda leden i \(1{,}15^x=2{,}5\).')


def u_2_229(g):
    return enkel(
        [li(r'Sätt \(N(t)=300\) och dela med 120', mt(r'120\cdot1{,}18^t=300'), mt(r'1{,}18^t=2{,}5')),
         logsteg(r'1{,}18', r'2{,}5', 't'),
         li('Räkna ut kvoten', mt(r't\approx5{,}54'),
            p(r'Före den tiden är \(N(t)\lt300\), efter den är \(N(t)\gt300\), eftersom 1,18 är större än 1.'))],
        'Antalet passerar 300 efter cirka 5,5 timmar.',
        ledtrad=r'Sätt \(N(t)=300\). Dela med 120 och logaritmera båda leden.')


def u_2_249(g):
    return enkel(
        [li('Dela båda leden med 800', mt(r'1{,}06^x=\frac{1000}{800}'), mt(r'1{,}06^x=1{,}25')),
         logsteg(r'1{,}06', r'1{,}25'),
         li('Räkna ut kvoten', mt(r'x\approx3{,}83')),
         li('Samma lösning i GeoGebra', p(r'Skriv <code>NLös(800*1.06^x=1000)</code> i CAS-fönstret.'))],
        r'\(x\approx3{,}8\)',
        ledtrad=r'Dela båda leden med 800 och logaritmera, eller lös ekvationen i GeoGebra.')


def u_2_261(g):
    a = [li(r'Kvoten tar bort \(C\): \(\frac{M(5)}{M(2)}=\frac{Ca^5}{Ca^2}=a^3\)', mt(r'a^3=\frac{121{,}5}{45}'),
            mt(r'a^3=2{,}7')),
         li(r'Backa två steg från \(M(2)=45\): \(C\cdot a^2=45\)', mt(r'a^2=2{,}7^{2/3}'),
            mt(r'C=\frac{45}{2{,}7^{2/3}}'), mt(r'C\approx23{,}21'))]
    b = [li(r'Kvoten tar bort \(C\): \(\frac{121{,}5}{45}=a^{5-2}\)', mt(r'a^3=2{,}7')),
         li(r'Kubikroten ger faktorn per tidsenhet', mt(r'a=\sqrt[3]{2{,}7}'), mt(r'a\approx1{,}392'))]
    c = [li(r'Modellen från \(M(2)=45\): \(M(t)=45\cdot2{,}7^{(t-2)/3}\)', mt(r'45\cdot2{,}7^{(t-2)/3}=200'),
            mt(r'2{,}7^{(t-2)/3}=\frac{200}{45}')),
         li(r'Logaritmera: exponenten \(\frac{t-2}{3}\) kommer ned', mt(r'\frac{t-2}{3}\lg2{,}7=\lg\frac{200}{45}'),
            mt(r't-2=\frac{3\lg(200/45)}{\lg2{,}7}'), mt(r't-2\approx4{,}505'), mt(r't\approx6{,}51'))]
    return delf(g, (a, r'\(C\approx23{,}21\).'), (b, r'\(a\approx1{,}392\).'), (c, r'\(t\approx6{,}51\) tidsenheter.'))


def u_2_279(g):
    return enkel(
        [li('Dela båda leden med 1200', mt(r'0{,}92^x=\frac{700}{1200}'), mt(r'0{,}92^x\approx0{,}5833')),
         logsteg(r'0{,}92', r'0{,}5833'),
         li(r'Båda logaritmerna är negativa, så kvoten är positiv', mt(r'x\approx6{,}46')),
         li('Samma lösning i GeoGebra', p(r'Skriv <code>NLös(1200*0.92^x=700)</code> i CAS-fönstret.'))],
        r'\(x\approx6{,}5\).',
        ledtrad=r'Dela båda leden med 1200 först. Lös sedan med logaritmer eller i GeoGebra.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
