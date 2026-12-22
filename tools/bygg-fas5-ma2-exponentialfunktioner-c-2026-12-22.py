r"""Kvalitetslyft fas 5, Ma2c: exponentialfunktioner, sista delen 2.768 och 2.1550–2.1581 (21 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-09 hade allmänna rubriker (”Tolka”, ”Kontroll”, ”Svar”, ”Pröva heltal”), aligned, ⇒ och \quad. Nu
säger rubrikerna vad tolkningen eller prövningen gäller, till exempel ”Faktorn \(1{,}12\) betyder 112 % av förra årets
pris”. 2.1108 och 2.1117 hade ”Ungefär” i svarsraden. A-uppgiften 2.768 (granarna) hade facit utan rubriker och ”ungefär”. Nu har den steg per del, och c visar både
prövning med hela år och lösningen med lg. Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialfunktioner-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialfunktioner'
FAKTOR = r'Förändringsfaktor: \(a=1+\frac{p}{100}\) vid ökning, \(a=1-\frac{p}{100}\) vid minskning'


def u_2_768(g):
    a = [li(r'Planteringen är \(t=0\), och \(1{,}167^0=1\)', mt(r'h(0)=0{,}35\cdot1{,}167^0'), mt(r'=0{,}35'))]
    b = [li(r'Sätt in \(t=5\) i \(h(t)=0{,}35\cdot1{,}167^t\)', mt(r'h(5)=0{,}35\cdot1{,}167^5'), mt(r'\approx0{,}76')),
         li(r'\(t\) är år efter planteringen och \(h\) höjden i meter',
            p('Fem år efter planteringen är granen cirka 0,76 m hög.'))]
    c = [li(r'Sätt \(h(t)=3{,}0\)', mt(r'0{,}35\cdot1{,}167^t=3{,}0'), mt(r'1{,}167^t=\frac{3{,}0}{0{,}35}\approx8{,}571')),
         li(r'Pröva hela år: \(h(13)\) och \(h(14)\)', mt(r'h(13)=0{,}35\cdot1{,}167^{13}\approx2{,}61'),
            mt(r'h(14)=0{,}35\cdot1{,}167^{14}\approx3{,}04'), p('Svaret ligger mellan 13 och 14 år, nära 14.')),
         li(r'Lös \(1{,}167^t=8{,}571\) med lg', mt(r't=\frac{\lg8{,}571}{\lg1{,}167}'), mt(r'\approx13{,}9'),
            p('Ekvationen kan också lösas grafiskt, som skärningen mellan kurvan och linjen \\(y=3{,}0\\).'))]
    d = [li(r'Maries modell: \(H(t)=0{,}35+0{,}65t\)', p('Startvärdet är 0,35 m, och höjden ökar med 0,65 m varje år.')),
         li(r'Likheter: \(h(0)=H(0)=0{,}35\) och nästan samma höjd efter 25 år', mt(r'h(25)\approx16{,}6'),
            mt(r'H(25)=0{,}35+0{,}65\cdot25=16{,}6')),
         li(r'Skillnad: \(H\) ökar lika mycket varje år, \(h\) lika många procent',
            p('Sörens modell ökar med 16,7 % per år, alltid av den senaste höjden. Därför växer den allt snabbare.'))]
    e = [li(r'Sören tänker i procent (faktorn \(1{,}167\)) och Marie i meter per år (\(0{,}65\))',
            p('Sören har antagit att granen växer med lika många procent varje år. Marie har antagit att den växer lika '
              'många centimeter varje år.')),
         li(r'Båda växer obegränsat när \(t\) blir stort',
            p('Det är orimligt. En verklig gran växer troligen snabbt i början och sedan allt långsammare mot en största '
              'höjd.'))]
    return delf(g, (a, '0,35 m.'), (b, r'\(h(5)\approx0{,}76\). Fem år efter planteringen är granen cirka 0,76 m hög.'),
                (c, 'Cirka 14 år.'),
                (d, 'Båda modellerna ger 0,35 m vid planteringen och nästan samma höjd efter cirka 25 år. Maries '
                    'modell ökar med lika mycket varje år, medan Sörens ökar med lika många procent.'),
                (e, 'Sören tänker sig en procentuell tillväxt och Marie en lika stor ökning varje år. Det är orimligt att '
                    'granen växer obegränsat.'))


def u_2_1550(g):
    return enkel(
        [li(FAKTOR, mt(r'a=1+0{,}12=1{,}12')),
         li(r'Faktorn \(1{,}12\) betyder 112 % av förra årets pris', p('Varje år multipliceras priset med 1,12.'))],
        'Förändringsfaktorn är 1,12.')


def u_2_1551(g):
    return enkel(
        [li(FAKTOR, mt(r'a=1-0{,}30=0{,}70')),
         li(r'Faktorn \(0{,}70\) betyder att 70 % av värdet finns kvar',
            p('Efter ett år är cykeln värd 70 % av vad den var värd året innan.'))],
        'Förändringsfaktorn är 0,7.')


def u_2_1552(g):
    return enkel(
        [li(r'Jämför \(a=1{,}35\) med 1', mt(r'1{,}35=1+0{,}35')),
         li(r'\(a\gt1\) betyder ökning, och \(0{,}35=35\) %', p('Värdet ökar med 35 % per steg.'))],
        'En ökning med 35 %')


def u_2_1556(g):
    return enkel(
        [li(r'Förändringsfaktorn är kvoten \(\frac{y(x+1)}{y(x)}\)', mt(r'a=\frac{48}{64}=0{,}75')),
         li(r'Samma kvot för de andra paren: \(\frac{36}{48}\) och \(\frac{27}{36}\)', mt(r'\frac{36}{48}=0{,}75'),
            mt(r'\frac{27}{36}=0{,}75'))],
        'Förändringsfaktorn är 0,75.')


def u_2_1559(g):
    return enkel(
        [li(r'Förändringsfaktorn är \(a=\frac{f(1)}{f(0)}\)', mt(r'a=\frac{5}{4}=1{,}25')),
         li(r'Faktorn \(1{,}25\) betyder en ökning med 25 %',
            p(r'När \(x\) ökar med 1 multipliceras funktionsvärdet med 1,25.'))],
        'Förändringsfaktorn är 1,25.')


def u_2_1560(g):
    return enkel(
        [li(r'Förändringsfaktor: \(a=\frac{\text{nytt värde}}{\text{gammalt värde}}\)', mt(r'a=\frac{230}{200}=1{,}15')),
         li(r'Faktorn \(1{,}15\) betyder en ökning med 15 %', p('Antalet besökare ökade med 15 %.'))],
        'Förändringsfaktorn är 1,15.')


def u_2_1565(g):
    return enkel(
        [li(r'Förändringsfaktorerna: \(1{,}25\) och \(0{,}80\)', mt(r'1{,}25\cdot0{,}80=1{,}00')),
         li(r'Den totala faktorn är 1: värdet är oförändrat',
            p('Minskningen med 20 % räknas på ett större värde, så den tar ut ökningen precis.'))],
        'Den är värd lika mycket som från början.')


def u_2_1567(g):
    return enkel(
        [li(r'Förändringsfaktorn: \(a=\frac{N(1)}{N(0)}\)', mt(r'a=\frac{1800}{2000}=0{,}9')),
         li(r'Samma kvot nästa år: \(\frac{N(2)}{N(1)}\)', mt(r'\frac{1620}{1800}=0{,}9')),
         li(r'Exponentialmodell: \(N(t)=C\cdot a^t\) med \(C=N(0)=2000\)', mt(r'N(t)=2000\cdot0{,}9^t'))],
        r'\(N(t)=2000\cdot0{,}9^t\)')


def u_2_1569(g):
    return enkel(
        [li(r'Startvärdet: \(f(0)=C\cdot a^0=C\)', mt(r'C=20')),
         li(r'Två steg från \(x=0\): \(f(2)=C\cdot a^2\)', mt(r'20a^2=45'), mt(r'a^2=2{,}25')),
         li(r'Förändringsfaktorn är positiv: \(a=\sqrt{2{,}25}\)', mt(r'a=1{,}5'))],
        r'\(a=1{,}5\)')


def u_2_1571(g):
    return enkel(
        [li(r'En sänkning med 20 % ger faktorn \(0{,}80\)', mt(r'x\cdot0{,}80=360')),
         li(r'Dela med \(0{,}80\)', mt(r'x=\frac{360}{0{,}80}=450')),
         li(r'Pröva: 20 % av 450 kr dras av', mt(r'450-0{,}20\cdot450=450-90=360'))],
        'Jackan kostade 450 kr.')


def u_2_1572(g):
    return enkel(
        [li(r'Dela \(f(3)\) med \(f(1)\) så att \(C\) försvinner', mt(r'\frac{C\cdot a^3}{C\cdot a}=\frac{27}{12}'),
            mt(r'a^2=2{,}25')),
         li(r'Förändringsfaktorn är positiv: \(a=\sqrt{2{,}25}\)', mt(r'a=1{,}5')),
         li(r'Sätt in \(a=1{,}5\) i \(f(1)=C\cdot a=12\)', mt(r'1{,}5C=12'), mt(r'C=8')),
         li(r'Pröva \(f(3)=8\cdot1{,}5^3\)', mt(r'8\cdot3{,}375=27'))],
        r'\(C=8\) och \(a=1{,}5\).')


def u_2_1573(g):
    return enkel(
        [li(r'Månadsfaktorn \(a\) används 12 gånger på ett år', mt(r'a^{12}=1{,}30')),
         li(r'Ta tolfte roten: \(a=1{,}30^{1/12}\)', mt(r'a\approx1{,}0221')),
         li(r'Faktorn \(1{,}0221\) är en ökning med 2,2 %, mindre än \(\frac{30}{12}=2{,}5\) %',
            p('Varje månads ökning räknas på det redan ökade värdet, så det räcker med en mindre procentsats.'))],
        'Värdet ökar med cirka 2,2 % per månad.')


def u_2_1574(g):
    return enkel(
        [li(r'Efter \(n\) år finns \(10\,000\cdot1{,}05^n\) kr', mt(r'10\,000\cdot1{,}05^n\ge16\,000'),
            mt(r'1{,}05^n\ge1{,}6')),
         li(r'Pröva \(n=9\) och \(n=10\)', mt(r'1{,}05^9\approx1{,}551'), mt(r'1{,}05^{10}\approx1{,}629'),
            p(r'\(1{,}551\lt1{,}6\), men \(1{,}629\ge1{,}6\). Beloppet når 16 000 kr först efter 10 år.'))],
        'Efter 10 år.')


def u_2_1576(g):
    return enkel(
        [li(r'Modeller: \(A(t)=10\,000\cdot1{,}03^t\) och \(S(t)=8500\cdot1{,}05^t\)',
            p('Saras konto växer snabbare, men startar lägre.')),
         li(r'Pröva \(t=8\): Amir har fortfarande mer', mt(r'A(8)\approx12\,668'), mt(r'S(8)\approx12\,558')),
         li(r'Pröva \(t=9\): Sara har mer', mt(r'A(9)\approx13\,048'), mt(r'S(9)\approx13\,186'))],
        'Efter 9 år.')


def u_2_1577(g):
    return enkel(
        [li(r'Fördubbling på 5 år: årsfaktorn \(a\) används fem gånger', mt(r'a^5=2')),
         li(r'Ta femte roten: \(a=2^{1/5}\)', mt(r'a\approx1{,}149')),
         li(r'Faktorn \(1{,}149\) är en ökning med 14,9 %, mindre än \(\frac{100}{5}=20\) %',
            p('Ökningen räknas varje år på allt fler användare.'))],
        'Antalet ökar med cirka 14,9 % per år.')


def u_2_1579(g):
    return enkel(
        [li(r'Total förändringsfaktor: \(1{,}05^3\cdot0{,}88\)', mt(r'1{,}05^3\approx1{,}1576'),
            mt(r'1{,}1576\cdot0{,}88\approx1{,}0187')),
         li(r'Faktorn \(1{,}0187\) är större än 1: en ökning med 1,9 %', p('Priset har ökat trots rean.'),
            mt(r'800\cdot1{,}0187\approx815\text{ kr}'))],
        'Priset har ökat med cirka 1,9 %.')


def u_2_1580(g):
    return enkel(
        [li(r'Bryt ut \(C\) och \(Ca\) i villkoren', mt(r'C(1+a)=45'), mt(r'Ca(1+a)=67{,}5')),
         li(r'Dela det andra villkoret med det första: \(C(1+a)\) försvinner', mt(r'a=\frac{67{,}5}{45}=1{,}5')),
         li(r'Sätt in \(a=1{,}5\) i \(C(1+a)=45\)', mt(r'2{,}5C=45'), mt(r'C=18')),
         li(r'Pröva: \(f(0)=18\), \(f(1)=27\), \(f(2)=40{,}5\)', mt(r'18+27=45'), mt(r'27+40{,}5=67{,}5'))],
        r'\(C=18\) och \(a=1{,}5\).')


def u_2_1581(g):
    return enkel(
        [li(r'Varje dygn multipliceras mängden med \(0{,}8\)', p('Före varje ny dos har mängden minskat med 20 %.')),
         li(r'Följ mängden: det som finns kvar \((\cdot0{,}8)\) plus den nya dosen \((+100)\)', mt(r'\text{Efter dos 1: }100'),
            mt(r'\text{Efter dos 2: }100\cdot0{,}8+100=180'), mt(r'\text{Efter dos 3: }180\cdot0{,}8+100=244')),
         li(r'Samma sak som en summa: \(100\cdot0{,}8^2+100\cdot0{,}8+100\)', mt(r'64+80+100=244'))],
        'Det finns 244 mg i kroppen.')



def u_2_1108(g):
    return enkel(
        [li(r'Tio ökningar med 3 % ger förändringsfaktorn \(1{,}03^{10}\)', mt(r'1{,}03^{10}\approx1{,}344')),
         li(r'Faktorn \(1{,}344\) är 0,344 större än 1', p('Priset har ökat med cirka 34,4 % totalt.'))],
        'Cirka 34,4 %')


def u_2_1117(g):
    return enkel(
        [li(r'Priserna ökar med faktorn \(1{,}02^{10}\approx1{,}219\)',
            p('Det som kostar 100 kr i dag kostar då cirka 121,90 kr. Pengarna räcker därför till mindre.')),
         li(r'Dela med faktorn: dagens värde är \(\frac{100}{1{,}02^{10}}\)', mt(r'\frac{100}{1{,}02^{10}}\approx\frac{100}{1{,}219}'),
            mt(r'\approx82'))],
        'Cirka 82 kr')

ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
