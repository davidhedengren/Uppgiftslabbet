r"""Kvalitetslyft fas 5, Ma2c: jämföra exponential- och potensfunktioner, sista delen 2.1619–2.1645 (16 uppgifter, 2026-12-22).

Påfyllnaden 2026-12 hade bra innehåll men allmänna rubriker (”Slutsats”, ”Tolka”, ”Svar”, ”Läs av i figuren”,
”Differensen”), aligned-block, ⇒ och \quad mellan två räkningar på samma rad. Nu står en räkning per rad, och
rubrikerna säger vad steget visar, till exempel ”Konto B har olika kvoter: inte exponentiell” eller ”\(n=25\)
uppfyller olikheten, \(n=26\) gör det inte”. Tabellerna i facit för 2.1635, 2.1636, 2.1641 och 2.1645 var för breda
på mobil och står nu lodrätt med tre kolumner, med samma värden. Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-jamfora-exp-pot-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'jamfora_exponential_potens'


def vtab(rubriker, rader):
    """Lodrät tabell med tre smala kolumner, så att den får plats på mobil."""
    stil = 'text-align:center;white-space:nowrap'
    th = ''.join(f'<th scope="col" style="text-align:center">{r}</th>' for r in rubriker)
    tb = ''.join('<tr>' + ''.join(f'<td style="{stil}">{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data" style="width:100%;max-width:380px"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>'


def u_2_1619(g):
    return enkel(
        [li(r'Exponentiell tillväxt: samma kvot \(\frac{y(x+1)}{y(x)}\) i varje steg',
            p('Dividera varje värde med värdet veckan före.')),
         li('Konto A har kvoten 2 i varje steg', mt(r'\frac{20}{10}=\frac{40}{20}=\frac{80}{40}=2'),
            p('Konto A fördubblas varje vecka och växer exponentiellt.')),
         li('Konto B har olika kvoter: inte exponentiell', mt(r'\frac{20}{5}=4'), mt(r'\frac{45}{20}=2{,}25'),
            mt(r'\frac{80}{45}\approx1{,}8'), p(r'Konto B följer potensfunktionen \(5x^2\).'))],
        'Konto A växer exponentiellt.')


def u_2_1623(g):
    return enkel(
        [li(r'\(g(3)=4^3\): basen 4 tre gånger', mt(r'g(3)=4\cdot4\cdot4=64')),
         li(r'\(f(3)=3^4\): basen 3 fyra gånger', mt(r'f(3)=3\cdot3\cdot3\cdot3=81')),
         li(r'Subtrahera: \(g(3)-f(3)\)', mt(r'64-81=-17'), p(r'Differensen är negativ, så \(f(3)\gt g(3)\).'))],
        r'\(g(3)-f(3)=-17\)')


def u_2_1630(g):
    return enkel(
        [li(r'Den högra skärningen ligger vid \(x=3\)',
            p(r'Den andra skärningen har \(x\approx2{,}48\), som inte är ett heltal.')),
         li(r'Pröva att \(f(3)=g(3)\)', mt(r'f(3)=3^3=27'), mt(r'g(3)=3^3=27'))],
        r'Punkten är \((3,\ 27)\).')


def u_2_1632(g):
    return enkel(
        [li(r'\(g(x)=1{,}2^x\) ökar alltid med 20 % per steg', p(r'Förändringsfaktorn är 1,2, hur stort \(x\) än är.')),
         li(r'Procentökningen för \(f(x)=1000x^3\) avtar', mt(r'\left(\frac{101}{100}\right)^3\approx1{,}03'),
            p(r'Från \(x=100\) till \(x=101\) ökar \(f(x)\) bara med cirka 3 %.')),
         li(r'Vid \(x=120\) har \(g\) gått om', mt(r'f(120)\approx1{,}7\cdot10^9'), mt(r'g(120)\approx3{,}2\cdot10^9'),
            p(r'\(g(x)\) går om \(f(x)\) någonstans mellan \(x=100\) och \(x=120\) och är sedan alltid störst.'))],
        r'\(g(x)\) blir till slut större än \(f(x)\)')


def u_2_1633(g):
    return enkel(
        [li(r'Sätt in \(x=1\), där \(1^n=1\)', mt(r'y(1)=k\cdot1=k'), mt(r'k=2')),
         li(r'Sätt in \(x=2\) och lös \(2^n=8\)', mt(r'2\cdot2^n=16'), mt(r'2^n=8'), mt(r'n=3')),
         li(r'Pröva med \(x=3\): \(2\cdot3^3\)', mt(r'2\cdot27=54'), p('Det stämmer med tabellen.'))],
        r'\(k=2\) och \(n=3\).')


def u_2_1634(g):
    return enkel(
        [li(r'Öka \(x\) med 1 i \(C\cdot a^x\)', mt(r'C\cdot a^{x+1}=C\cdot a^x\cdot a')),
         li(r'Funktionsvärdet multipliceras med \(a\) i varje steg',
            p(r'Det gäller oavsett vilket \(x\) man börjar med.'))],
        r'\(y\) ändras med samma faktor varje gång \(x\) ökar med 1')


def u_2_1635(g):
    return enkel(
        [li(r'Pröva heltal \(t\) i \(A(t)\) och \(B(t)\)', vtab([r'\(t\)', r'\(A(t)\)', r'\(B(t)\)'], [[6, 720, 320], [7, 980, 640], [8, 1280, 1280], [9, 1620, 2560]])),
         li(r'\(A(8)=B(8)\)', mt(r'A(8)=20\cdot8^2=1280'), mt(r'B(8)=5\cdot2^8=1280'),
            p('Efter 8 år ger båda modellerna intäkten 1 280 000 kr. Därefter är B störst.'))],
        'Efter 8 år.')


def u_2_1636(g):
    return enkel(
        [li(r'Jämför \(P(t)\) och \(E(t)\) i en tabell',
            vtab([r'\(t\)', r'\(P(t)\)', r'\(E(t)\)'], [[16, r'\(51\,200\)', r'\(\approx32\,842\)'],
                 [17, r'\(57\,800\)', r'\(\approx49\,263\)'], [18, r'\(64\,800\)', r'\(\approx73\,895\)']])),
         li(r'\(t=17\): \(P\) är fortfarande störst', mt(r'P(17)=57\,800'), mt(r'E(17)\approx49\,263')),
         li(r'\(t=18\): \(E\) är störst', mt(r'P(18)=64\,800'), mt(r'E(18)\approx73\,895'))],
        'Efter 18 månader.')


def u_2_1637(g):
    return enkel(
        [li(r'Skärningspunkter där \(2^x=x^4\)', mt(r'x\approx1{,}24'), p('och'), mt(r'x=16'),
            p(r'Pröva: \(2^{16}=65\,536=16^4\).')),
         li(r'Pröva \(x=10\) mellan skärningarna', mt(r'2^{10}=1024\lt10^4=10\,000')),
         li(r'Pröva \(x=1\) och \(x=20\) utanför', mt(r'2^1=2\gt1^4=1'), mt(r'2^{20}\approx1{,}05\cdot10^6\gt20^4=160\,000'))],
        r'\(1{,}24\lt x\lt16\)')


def u_2_1638(g):
    return enkel(
        [li(r'Dividera \(f(4)\) med \(f(2)\) så att \(k\) försvinner', mt(r'\frac{k\cdot4^n}{k\cdot2^n}=\frac{48}{12}'),
            mt(r'2^n=4'), mt(r'n=2')),
         li(r'Bestäm \(k\) ur \(f(2)=12\)', mt(r'k\cdot2^2=12'), mt(r'k=3')),
         li(r'Pröva \(f(4)=3\cdot4^2\)', mt(r'3\cdot16=48'))],
        r'\(k=3\) och \(n=2\).')


def u_2_1639(g):
    return enkel(
        [li(r'50 % större \(x\) betyder \(1{,}5x\)', mt(r'f(1{,}5x)=(1{,}5x)^4'), mt(r'=1{,}5^4\cdot x^4')),
         li(r'Faktorn är \(1{,}5^4\) för alla \(x\)', mt(r'1{,}5^4=5{,}0625'),
            p('Funktionsvärdet blir cirka 5,06 gånger större, oavsett vilket \\(x\\) man börjar med.'))],
        'Funktionsvärdet blir 5,0625 gånger större.')


def u_2_1640(g):
    return enkel(
        [li(r'Procentökningen för \(f(x)=x^3\) beror på \(x\)', mt(r'\left(\tfrac{11}{10}\right)^3\approx1{,}33'),
            mt(r'\left(\tfrac{101}{100}\right)^3\approx1{,}03')),
         li(r'Förändringsfaktorn för \(g(x)=1{,}2^x\) är alltid 1,2',
            p(r'\(g(x)\) ökar med 20 % i varje steg, oavsett \(x\).')),
         li(r'För stora \(x\) ökar \(f(x)\) med mindre än 20 % per steg',
            p(r'Då växer \(g(x)\) snabbare och går till slut om. Ali har fel.'))],
        r'Ali har fel: procentökningen för \(f(x)\) minskar när \(x\) växer, men \(g(x)\) ökar alltid med 20 %')


def u_2_1641(g):
    return enkel(
        [li(r'För små \(n\) är \(1000n^2\) störst', mt(r'A(10)=100\,000'), mt(r'B(10)=1024')),
         li(r'Tabell över \(A(n)\) och \(B(n)\) nära skiftet',
            vtab([r'\(n\)', r'\(A(n)\)', r'\(B(n)\)'], [[17, r'\(289\,000\)', r'\(131\,072\)'],
                 [18, r'\(324\,000\)', r'\(262\,144\)'], [19, r'\(361\,000\)', r'\(524\,288\)']])),
         li(r'\(n=19\) är första heltalet där \(B(n)\gt A(n)\)', mt(r'2^{19}=524\,288'), mt(r'1000\cdot19^2=361\,000'),
            p('För problem av storlek 19 eller större behöver algoritm B fler räknesteg, och skillnaden växer snabbt.'))],
        r'\(n=19\)')


def u_2_1642(g):
    return enkel(
        [li(r'Skärningspunkter där \(10x^2=2^x\)', mt(r'x\approx0{,}36'), p('och'), mt(r'x\approx9{,}95')),
         li(r'Pröva \(x=5\) mellan skärningarna', mt(r'10\cdot5^2=250\gt2^5=32')),
         li(r'Pröva \(x=0\) och \(x=10\) utanför', mt(r'0\lt2^0=1'), mt(r'1000\lt2^{10}=1024')),
         li(r'För \(x\gt10\) fördubblas \(2^x\) men \(10x^2\) ökar med cirka 21 %',
            mt(r'\left(\frac{11}{10}\right)^2=1{,}21'), p(r'\(2^x\) förblir störst, så fler skärningar finns inte.'))],
        r'\(0{,}36\lt x\lt9{,}95\)')


def u_2_1643(g):
    return enkel(
        [li(r'Potensfunktionen: \(\frac{f(2)}{f(1)}=2^n\)', mt(r'2^n=\frac{16}{4}=4'), mt(r'n=2'),
            mt(r'k=f(1)=4'), mt(r'f(x)=4x^2')),
         li(r'Exponentialfunktionen: \(\frac{g(2)}{g(1)}=a\)', mt(r'a=\frac{16}{4}=4'), mt(r'C\cdot4=4'), mt(r'C=1'),
            mt(r'g(x)=4^x')),
         li(r'Sätt in \(x=4\) i båda', mt(r'f(4)=4\cdot4^2=64'), mt(r'g(4)=4^4=256'),
            p('Modellerna stämmer i två punkter men skiljer sig mycket längre bort.'))],
        r'\(f(4)=64\) och \(g(4)=256\).')


def u_2_1645(g):
    return enkel(
        [li(r'Jämför \(2n^3\) och \(1{,}5^n\) nära skiftet',
            vtab([r'\(n\)', r'\(2n^3\)', r'\(1{,}5^n\)'], [[24, r'\(27\,648\)', r'\(\approx16\,834\)'],
                 [25, r'\(31\,250\)', r'\(\approx25\,251\)'], [26, r'\(35\,152\)', r'\(\approx37\,877\)']])),
         li(r'\(n=25\) uppfyller olikheten, \(n=26\) gör det inte', mt(r'2\cdot25^3=31\,250\gt1{,}5^{25}\approx25\,251'),
            mt(r'2\cdot26^3=35\,152\lt1{,}5^{26}\approx37\,877')),
         li(r'\(1{,}5^n\) ökar med 50 % per steg, \(2n^3\) med mindre',
            mt(r'\left(\frac{27}{26}\right)^3\approx1{,}12'),
            p(r'Avståndet växer, så olikheten kan inte börja gälla igen. Den gäller för \(n=1,\,2,\,\ldots,\,25\).'))],
        r'\(n=25\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
