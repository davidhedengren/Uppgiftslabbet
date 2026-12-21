r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `brakform` (2026-12-21).

Ändringar:
- Ett tjugotal facit saknade rubriker: 0.09, 0.12, 0.81, 0.84, 0.93, 0.123, 0.126, 0.129, 0.132, 0.145, 0.146, 0.148,
  0.155, 0.591, 0.931, 0.950, 0.951, 0.955, 0.1043, 0.1202, 0.1210, 0.1212 och provvarianterna 0.1133–0.1135. 0.155 och
  0.591 hade formler i egna punkter utan text, och 0.129 började med ”Steg 1:”.
- Mallrubrikerna ”Förläng eller förkorta: multiplicera eller dividera täljare och nämnare med samma tal” (sex uppgifter)
  och ”Skriv decimaltalet som tiondelar, hundradelar eller tusendelar och förkorta” (fyra) säger nu vad som görs med
  uppgiftens tal (”Förkorta med 125”, ”Förläng med 5 så att nämnaren blir 100”).
- 0.1134 och 0.1135 hade olikheter med ett råt ”<” som visades trasigt; 0.1135 påstod nämnaren 48 utan att visa varför.
- I mängdträningen 0.1373–0.1376 och i 0.1205 är raderna med `\qquad` delade, och rubrikerna säger vilka tal som
  divideras (”Dividera 40 och 64 med 8”).
- 0.591: ”Eleven använder” i bedömningsraden heter nu ”Lösningen använder”.
- Låsta värden behålls: alternativen i 0.06, 0.306 och 0.941 och svaren i 0.1200–0.1213.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-brakform-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'brakform'
RAD = r'\]</div><div class="facit-matte">\['
FF = 'Förläng eller förkorta: multiplicera eller dividera täljare och nämnare med samma tal'
DEC = 'Skriv decimaltalet som tiondelar, hundradelar eller tusendelar och förkorta'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


# --- Mallrubriker byts ----------------------------------------------------------------------------------------------

def u_0_03(g):
    har(g, 'Hur stor del av rektangeln är blå?')
    return ers(g, _=[rub(FF, 'Förkorta med 2: både 4 och 6 är jämna')])


def u_0_30(g):
    har(g, 'Skriv 0,125 som ett bråk i enklaste form.')
    return ers(g, _=[rub(DEC, '0,125 är 125 tusendelar. Förkorta med 125'), ('<p>Förkorta med 125.</p>', '')])


def u_0_710(g):
    har(g, r'Skriv \(\frac{7}{20}\) i decimalform.')
    return ers(g, _=[rub(FF, 'Förläng med 5 så att nämnaren blir 100')])


def u_0_932(g):
    har(g, 'Skriv 0,6 som ett bråk i enklaste form.')
    return ers(g, _=[rub(DEC, '0,6 är sex tiondelar. Förkorta med 2')])


def u_0_943(g):
    har(g, 'Skriv 0,375 som ett bråk i enklaste form.')
    return ers(g, _=[rub(DEC, '0,375 är 375 tusendelar. Förkorta med 125'), ('<p>Förkorta med 125.</p>', '')])


def u_0_1201(g):
    har(g, 'Hur stor del av rektangeln är färgad?')
    return ers(g, _=[rub(FF, 'Förkorta med 2: både 6 och 20 är jämna')])


def u_0_1203(g):
    har(g, 'Hur stor del av pizzan har ätits?')
    return ers(g, _=[rub(FF, 'Förkorta med 3: både 9 och 12 finns i treans tabell')])


def u_0_1205(g):
    har(g, 'Vilket bråk är störst?')
    return ers(g, _=[rub('Skriv bråken med gemensam nämnare och räkna med täljarna',
                         'Skriv båda bråken som fyrtiondelar och jämför täljarna'),
                     (r'\frac{24}{40},\qquad\frac58', r'\frac{24}{40}' + RAD + r'\frac58')])


def u_0_1207(g):
    har(g, 'På en skylt står det att 0,65 av alla besökare kommer med buss.')
    return ers(g, _=[rub(DEC, '0,65 är 65 hundradelar. Förkorta med 5'), ('<p>Förkorta med 5.</p>', '')])


def u_0_1208(g):
    har(g, r'Vilken punkt markerar \(\frac23\)?')
    return ers(g, _=[rub(FF, 'Förläng \\(\\frac23\\) med 4, eftersom tallinjen har tolftedelar')])


def u_0_1209(g):
    har(g, r'\(\frac46=\frac{\square}{15}\)')
    return ers(g, _=[rub(FF, 'Förkorta \\(\\frac46\\) till \\(\\frac23\\) och förläng sedan med 5')])


# --- Mängdträningen 0.1373–0.1376: dela raderna och säg vilka tal som divideras -----------------------------------

def forkorta(g):
    def byten(s, t):
        a, b = re.search(r'\\frac\{(\d+)\}\{(\d+)\}', t).groups()
        x = re.search(r'Dividera täljare och nämnare med (\d+)', s).group(1)
        return [rub(f'Dividera täljare och nämnare med {x}', f'Dividera {a} och {b} med {x}'),
                (r'\qquad ', ',' + RAD)]
    if g.get('spelDelar'):
        return ers(g, **{d['etikett']: byten(d['s'], d['t']) for d in g['spelDelar']})
    return ers(g, _=byten(g['s'], g['t']))


def u_0_1373(g): har(g, r'a) Förkorta \(\frac{6}{8}\)'); return forkorta(g)
def u_0_1374(g): har(g, r'Förkorta \(\frac{30}{42}\)'); return forkorta(g)
def u_0_1375(g): har(g, r'a) Förkorta \(\frac{9}{12}\)'); return forkorta(g)
def u_0_1376(g): har(g, r'a) Förkorta \(\frac{15}{25}\)'); return forkorta(g)


# --- Facit som saknade rubriker -------------------------------------------------------------------------------------

def u_0_09(g):
    har(g, 'Vilket tal markerar P?')
    return enkel([
        li(r'Mellan 0 och 1 finns fyra lika steg, så varje steg är \(\frac14\)'),
        li('P ligger sju steg från 0', mt(r'7\cdot\frac14=\frac74=1{,}75')),
    ], r'\(\frac74\)')


def u_0_12(g):
    har(g, r'Fyll i täljaren: \(\frac35=\frac{\square}{20}\).')
    return enkel([
        li('Nämnaren 5 multipliceras med 4 och blir 20'),
        li('Täljaren 3 multipliceras också med 4', mt(r'\frac35=\frac{3\cdot4}{5\cdot4}=\frac{12}{20}')),
    ], '12')


def u_0_81(g):
    har(g, 'Två positiva bråk har nämnarna 6 respektive 4')
    return enkel([
        li('Skriv båda bråken som tolftedelar', mt(r'\frac a6+\frac b4=\frac{2a}{12}+\frac{3b}{12}=\frac{11}{12}'),
           mt(r'2a+3b=11')),
        li(r'Bråken är mindre än 1, så \(1\le a\le5\) och \(1\le b\le3\)',
           p(r'\(2a\) är jämnt och 11 är udda, så \(3b\) måste vara udda. Då är \(b\) udda.')),
        li(r'Pröva \(b=1\) och \(b=3\)', mt(r'b=1:\ 2a=8,\ a=4'), mt(r'b=3:\ 2a=2,\ a=1')),
    ], r'2 täljarpar: \(\frac46+\frac14\) och \(\frac16+\frac34\).')


def u_0_84(g):
    har(g, r'Två olika positiva heltal a och b uppfyller')
    return enkel([
        li(r'Kalla det mindre talet \(a\). Med \(a=1\) blir summan för stor',
           mt(r'\frac11=1\gt\frac34')),
        li(r'Med \(a\ge3\) blir summan för liten',
           p(r'Då är \(b\ge4\), och summan blir högst'), mt(r'\frac13+\frac14=\frac7{12}\lt\frac34')),
        li(r'Alltså är \(a=2\). Bestäm \(b\)', mt(r'\frac1b=\frac34-\frac12=\frac14'), p(r'Då är \(b=4\).')),
    ], '4')


def u_0_93(g):
    har(g, r'Använd siffrorna 1, 2, 3 och 4 en gång var')
    return enkel([
        li('Den större täljaren ska stå över den mindre nämnaren',
           p(r'Om täljarna är \(u\gt v\) och nämnarna \(r\lt s\) ger det placeringen'),
           mt(r'\frac ur+\frac vs-\left(\frac us+\frac vr\right)'),
           mt(r'=(u-v)\left(\frac1r-\frac1s\right)\gt0')),
        li('Pröva de sex sätten att välja nämnare',
           p(r'Nämnarparen (1; 2), (1; 3), (1; 4), (2; 3), (2; 4) och (3; 4) ger som mest '
             r'\(\frac{11}{2}\), \(\frac{14}{3}\), \(\frac72\), \(\frac73\), \(\frac74\) och \(\frac{11}{12}\).')),
        li(r'Störst är \(\frac41+\frac32\)', mt(r'\frac41+\frac32=\frac82+\frac32=\frac{11}{2}')),
    ], r'\(\frac{11}{2}\)')


def u_0_123(g):
    har(g, r'Bestäm två olika positiva bråk som har summan \(\frac5{12}\).')
    return enkel([
        li('Dela fem tolftedelar i två delar', mt(r'\frac5{12}=\frac3{12}+\frac2{12}')),
        li('Förkorta båda delarna', mt(r'\frac3{12}=\frac14'), mt(r'\frac2{12}=\frac16')),
        li('Kontrollera villkoren',
           p(r'\(\frac14\) och \(\frac16\) är olika, har olika nämnare och är i enklaste form. Flera svar är möjliga.')),
    ], r'Till exempel \(\frac14\) och \(\frac16\).')


def u_0_126(g):
    har(g, r'Ett bråk kan förkortas till \(\frac7{12}\).')
    return enkel([
        li(r'Täljaren och nämnaren är \(7k\) och \(12k\)',
           p(r'Bråket har förkortats med ett heltal \(k\).')),
        li(r'Summan \(19k=57\) ger \(k=3\)', mt(r'7k+12k=19k=57'), mt(r'k=\frac{57}{19}=3')),
        li(r'Bråket är \(\frac{21}{36}\)', mt(r'\frac{7\cdot3}{12\cdot3}=\frac{21}{36}'),
           p('Kontroll: 21 + 36 = 57.')),
    ], r'\(\frac{21}{36}\)')


def u_0_129(g):
    har(g, r'Ange ett bråk i enklaste form som ligger mellan')
    return enkel([
        li(r'Välj \(\frac{17}{20}\): täljarna och nämnarna lagda ihop',
           mt(r'\frac{11+6}{13+7}=\frac{17}{20}'),
           p('Ett sådant bråk ligger alltid mellan de två bråken, men det behöver kontrolleras.')),
        li(r'\(\frac{11}{13}\lt\frac{17}{20}\): skriv båda med nämnaren 260',
           mt(r'\frac{11}{13}=\frac{220}{260}\lt\frac{221}{260}=\frac{17}{20}')),
        li(r'\(\frac{17}{20}\lt\frac67\): skriv båda med nämnaren 140',
           mt(r'\frac{17}{20}=\frac{119}{140}\lt\frac{120}{140}=\frac67'),
           p('17 och 20 har ingen gemensam faktor, så bråket är i enklaste form.')),
    ], r'Till exempel \(\frac{17}{20}\).')


def u_0_132(g):
    har(g, r'Vilket av bråken \(\frac{17}{23}\) och \(\frac{20}{27}\) är störst?')
    return enkel([
        li('Skriv båda bråken med nämnaren 23 · 27 = 621',
           mt(r'\frac{17}{23}=\frac{17\cdot27}{621}=\frac{459}{621}'),
           mt(r'\frac{20}{27}=\frac{20\cdot23}{621}=\frac{460}{621}')),
        li('Jämför täljarna: 460 är större än 459', p(r'Skillnaden är bara \(\frac1{621}\).')),
    ], r'\(\frac{20}{27}\) är störst.')


def u_0_145(g):
    har(g, r'\frac{a}{12}+\frac{b}{18}=\frac7{12}')
    return enkel([
        li('Skriv alla bråk med nämnaren 36', mt(r'\frac{3a}{36}+\frac{2b}{36}=\frac{21}{36}'), mt(r'3a+2b=21')),
        li(r'\(2b\) är jämnt, så \(a\) måste vara udda',
           p(r'\(a=1\), 3 och 5 ger \(b=9\), 6 respektive 3.')),
        li(r'Bara \(a=5\) och \(b=3\) ligger inom gränserna',
           mt(r'\frac5{12}+\frac3{18}=\frac5{12}+\frac2{12}=\frac7{12}')),
    ], r'\(a=5\) och \(b=3\)')


def u_0_146(g):
    har(g, r'Vilket är störst: \(\frac{n}{n+1}\) eller \(\frac{n+1}{n+2}\)')
    return enkel([
        li('Skriv båda bråken som 1 minus ett stambråk',
           mt(r'\frac n{n+1}=1-\frac1{n+1}'), mt(r'\frac{n+1}{n+2}=1-\frac1{n+2}')),
        li(r'\(\frac1{n+2}\) är mindre än \(\frac1{n+1}\), eftersom nämnaren är större'),
        li('Det andra bråket saknar mindre till 1', p('Därför är det andra bråket störst, för alla positiva heltal n.')),
    ], r'\(\frac{n+1}{n+2}\) är störst.')


def u_0_148(g):
    har(g, r'Jämför \(\frac ab\) med \(\frac{a+k}{b+k}\).')
    return enkel([
        li(r'Avståndet till 1 före ändringen är \(\frac{b-a}{b}\)', mt(r'1-\frac ab=\frac{b-a}{b}')),
        li(r'Efter ändringen är avståndet \(\frac{b-a}{b+k}\)', mt(r'1-\frac{a+k}{b+k}=\frac{b-a}{b+k}')),
        li('Samma positiva täljare men större nämnare: avståndet till 1 minskar',
           p(r'Bråket kommer närmare 1 och blir alltså större. Det är fortfarande mindre än 1, eftersom '
             r'\(a+k\lt b+k\).')),
    ], 'Värdet blir större, men fortfarande mindre än 1.')


def u_0_155(g):
    har(g, 'En sträcka består av tre delar.')
    return enkel([
        li(r'Den andra delen är \(\frac34\) av \(\frac25\) av sträckan', mt(r'\frac34\cdot\frac25=\frac6{20}=\frac3{10}')),
        li(r'De två första delarna är \(\frac7{10}\) av sträckan', mt(r'\frac25+\frac3{10}=\frac4{10}+\frac3{10}=\frac7{10}')),
        li(r'Den tredje delen, \(\frac3{10}\), är 42 m', mt(r'\frac1{10}\ \text{av sträckan}=\frac{42}{3}=14\ \text{m}'),
           mt(r'10\cdot14=140\ \text{m}')),
    ], '140 m')


KONTROLL_591 = ('<p><strong>Kommunikation (1 A-poäng).</strong> Lösningen använder tydliga beteckningar och redovisar '
                'hur de avgörande leden leder fram till slutsatsen.</p>')


def u_0_591(g):
    har(g, 'Amir säger:')
    steg = [
        li('Skillnaden mellan det nya och det gamla värdet',
           mt(r'\frac{a+k}{b+k}-\frac ab=\frac{k(b-a)}{b(b+k)}'),
           p(r'Nämnaren och \(k\) är positiva, så tecknet bestäms av \(b-a\).')),
        li(r'Amirs påstående stämmer bara när \(a\lt b\)',
           p(r'Värdet ökar om \(a\lt b\), minskar om \(a\gt b\) och är oförändrat om \(a=b\).')),
        li('Jämför det nya värdet med 1',
           mt(r'\frac{a+k}{b+k}-1=\frac{a-b}{b+k}'),
           p('Det nya värdet ligger på samma sida om 1 som det gamla.')),
        li('Ett påstående som alltid stämmer',
           p(r'Om \(a\lt b\): \(\frac ab\lt\frac{a+k}{b+k}\lt1\).'),
           p(r'Om \(a\gt b\): \(1\lt\frac{a+k}{b+k}\lt\frac ab\).'),
           p(r'Om \(a=b\) är båda värdena 1.')),
        li('Kontrollera ditt resonemang',
           p('Har du bevisat båda jämförelserna och skiljt mellan alla tre fallen?')),
    ]
    svar = ('Amirs påstående gäller bara när a &lt; b. Det nya värdet ligger mellan det gamla värdet och 1, '
            'och när a = b är alla tre lika.')
    return dict(s=facit(steg, svar) + KONTROLL_591)


def u_0_931(g):
    har(g, r'Skriv \(2\frac13\) i bråkform.')
    return enkel([
        li('Två hela är sex tredjedelar', mt(r'2=\frac63')),
        li('Lägg till en tredjedel', mt(r'2\frac13=\frac63+\frac13=\frac73')),
    ], r'\(\frac73\)')


def u_0_950(g):
    har(g, r'Hur många bråk med nämnaren 20')
    return enkel([
        li('Skriv gränserna som tjugondelar', mt(r'\frac14=\frac5{20}'), mt(r'\frac12=\frac{10}{20}')),
        li('Täljarna 6, 7, 8 och 9 ligger mellan 5 och 10',
           mt(r'\frac5{20}\lt\frac6{20},\ \frac7{20},\ \frac8{20},\ \frac9{20}\lt\frac{10}{20}')),
    ], '4')


def u_0_951(g):
    har(g, r'Vilket tal ligger mitt emellan \(\frac13\) och \(\frac12\)?')
    return enkel([
        li('Skriv bråken som tolftedelar', mt(r'\frac13=\frac4{12}'), mt(r'\frac12=\frac6{12}')),
        li(r'Mitt emellan 4 och 6 tolftedelar ligger 5 tolftedelar', mt(r'\frac4{12}\lt\frac5{12}\lt\frac6{12}')),
        li('Kontrollera med medelvärdet', mt(r'\frac{\frac13+\frac12}{2}=\frac{\frac56}{2}=\frac5{12}')),
    ], r'\(\frac5{12}\)')


def u_0_955(g):
    har(g, r'Hur mycket större är \(\frac{99}{100}\) än \(\frac{98}{99}\)?')
    return enkel([
        li('Skriv båda bråken som 1 minus ett stambråk',
           mt(r'\frac{99}{100}=1-\frac1{100}'), mt(r'\frac{98}{99}=1-\frac1{99}')),
        li(r'Skillnaden är \(\frac1{99}-\frac1{100}\), med nämnaren 9 900',
           mt(r'\frac1{99}-\frac1{100}=\frac{100-99}{9\,900}=\frac1{9\,900}')),
    ], r'\(\frac1{9\,900}\)')


def u_0_1043(g):
    har(g, r'Hur många av bråken')
    return enkel([
        li('Ändligt många decimaler när nämnaren kan förlängas till 10, 100, 1 000 …',
           p(r'Till exempel är \(\frac14=\frac{25}{100}=0{,}25\).')),
        li('Det går bara när nämnaren har primfaktorerna 2 och 5 och inga andra',
           p(r'10 = 2 · 5, så nämnaren måste gå jämnt upp i någon tiopotens.')),
        li('Bland 2–20 gäller det 2, 4, 5, 8, 10, 16 och 20',
           p(r'Till exempel har 6 = 2 · 3 och 12 = 2² · 3 primfaktorn 3, så \(\frac16\) och \(\frac1{12}\) får oändligt '
             'många decimaler.')),
    ], '7')


def u_0_1202(g):
    har(g, 'Vilket tal markerar P?')
    return enkel([
        li(r'Mellan 0 och 1 finns fem delar, så varje del är \(\frac15=0{,}2\)'),
        li('P ligger två delar efter 1', mt(r'1+2\cdot0{,}2=1{,}4')),
    ], '1,4')


def u_0_1210(g):
    har(g, 'En chokladkaka har 18 rutor.')
    return enkel([
        li(r'Lina äter \(\frac13\) av 18 rutor', mt(r'\frac{18}{3}=6'), p('Då finns 12 rutor kvar.')),
        li('Omar äter en tredjedel av de 12 rutorna som är kvar', mt(r'\frac{12}{3}=4'), p('Då finns 8 rutor kvar.')),
        li('8 av 18 rutor är kvar. Förkorta med 2', mt(r'\frac8{18}=\frac49')),
    ], r'\(\frac49\) av kakan.')


def u_0_1212(g):
    har(g, 'Den stora triangeln är delad i lika stora trianglar.')
    return enkel([
        li('Den stora triangeln består av 4 lika stora trianglar, och 1 är färgad', mt(r'\frac14')),
    ], r'\(\frac14\)')


# --- Provvarianterna 0.1133–0.1135 ----------------------------------------------------------------------------------

ANDRA = p('Andra bråk mellan gränserna är också rätt.')


def u_0_1133(g):
    har(g, r'större än \(\frac{3}{5}\) och mindre än \(\frac{2}{3}\)')
    return enkel([
        li('Skriv gränserna med nämnaren 30', mt(r'\frac35=\frac{18}{30}'), mt(r'\frac23=\frac{20}{30}')),
        li('Välj täljaren 19, som ligger mellan 18 och 20', mt(r'\frac{18}{30}\lt\frac{19}{30}\lt\frac{20}{30}'), ANDRA),
    ], r'Till exempel \(\frac{19}{30}\).', 'Vilken gemensam nämnare har 5 och 3? Finns det en täljare mellan gränserna?')


def u_0_1134(g):
    har(g, r'större än \(\frac{1}{4}\) och mindre än \(\frac{1}{2}\)')
    return enkel([
        li('Skriv gränserna med nämnaren 12', mt(r'\frac14=\frac3{12}'), mt(r'\frac12=\frac6{12}')),
        li(r'Välj \(\frac4{12}=\frac13\), som ligger mellan', mt(r'\frac3{12}\lt\frac4{12}\lt\frac6{12}'), ANDRA),
    ], r'Till exempel \(\frac13\).', r'Skriv \(\frac14\) och \(\frac12\) som tolftedelar.')


def u_0_1135(g):
    har(g, r'större än \(\frac{5}{6}\) och mindre än \(\frac{7}{8}\)')
    return enkel([
        li('Skriv gränserna med nämnaren 24', mt(r'\frac56=\frac{20}{24}'), mt(r'\frac78=\frac{21}{24}')),
        li('Det finns inget heltal mellan 20 och 21, så förläng med 2 till 48', mt(r'\frac{20}{24}=\frac{40}{48}'),
           mt(r'\frac{21}{24}=\frac{42}{48}')),
        li('Välj täljaren 41, som ligger mellan 40 och 42', mt(r'\frac{40}{48}\lt\frac{41}{48}\lt\frac{42}{48}'), ANDRA),
    ], r'Till exempel \(\frac{41}{48}\).',
        'Skriv bråken som tjugofjärdedelar. Om det inte finns plats mellan täljarna, förläng en gång till.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
