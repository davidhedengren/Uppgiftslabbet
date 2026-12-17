r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `genomsnittlig_forandring` (Genomsnittlig förändring, 57 uppgifter).

Brister:
- Mallfacit: ”Genomsnittlig förändringsfaktor: q^n = slutvärde/startvärde” som rubrik i 13 uppgifter, ”Modell: …” och
  ”Metod: …” (3.401, 3.402, 3.408, 3.409), ”Steg 1:” (3.62, 3.133, 3.135, 3.136, 3.139, 3.201) och facit utan rubriker
  (3.499–3.508, 3.601–3.612). 3.137 hade facitdelar som hamnat utanför sina delar.
- Kloner utan sammanhang: ”Ett värde ökar/minskar från … till …” i 3.37, 3.65, 3.131, 3.132, 3.401, 3.402, 3.408,
  3.409, 3.410, 3.498–3.511. 3.106 och 3.498 hade samma tal (200 → 242), liksom 3.131/3.499 (500 → 405), 3.402/3.501
  (faktorn 0,64) och 3.137/3.544 (+50 % och −50 %). Nu har alla egna sammanhang, och dubbletterna har nya tal.
  3.07, 3.134 och 3.138 var alla bilar; nu bil, traktor och segelbåt.
- rättSvar var avrundat (3.133, 3.409, 3.503–3.511, 3.605, 3.607, 3.610, 3.612, 3.137 b) eller text (”1.10”, ”10”)
  utan svarsformat. Nu exakta värden och svarsformat procent eller numeriskt.
- 3.38: delkort b hade en egen inledning. Nu har båda delkorten samma inledning, och b får priset 550 000 kr i sin
  fråga (huvuduppgiften på papper avslöjar inte a).
- 3.135 b frågade efter ”förändringen” men godtog bara 20 för en minskning; delkortet säger nu i kgInstruktion att
  minskningen anges.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-genomsnittlig-forandring-2026-12-16.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'genomsnittlig_forandring'
PROC = dict(svarstyp='numeriskt', svarFormat='procent', tolerans=1e-9)
IRR = dict(svarstyp='numeriskt', svarFormat='numeriskt', svarEnhet='%', tolerans=1e-9)  # avrundade svar godtas
FAKT = dict(svarstyp='numeriskt', svarFormat='numeriskt', tolerans=1e-9)


def proc(x):
    return (x - 1) * 100


# ================================================================== årsfaktorn ur två värden (nivå 1–2)
def u_3_106(g):
    har(g, 'Ett värde ökar från 200 till 242 på två år')
    return enkel([li('Antalet har blivit 1,21 gånger så stort', mt(r'\frac{242}{200}=1{,}21')),
                  li(r'Samma faktor två år i rad: \(q\cdot q=q^2=1{,}21\)', mt(r'q=\sqrt{1{,}21}=1{,}1'))], '1,1',
                 'Hur många gånger större är antalet efter två år? Den kvoten är årsfaktorn gånger sig själv.',
                 'Antalet häckande tranor vid en sjö ökade från 200 till 242 på två år. Antalet ökade med lika många '
                 'procent båda åren. Bestäm den årliga förändringsfaktorn.', rättSvar=1.1, **FAKT)


def u_3_498(g):
    har(g, 'Ett värde ökar från 200 till 242 på 2 år.')
    lika(576 / 400, 1.44)
    return enkel([li(r'Två år med samma faktor: \(q^2=\frac{576}{400}\)', mt(r'q^2=1{,}44')),
                  li('Kvadratroten ger årsfaktorn', mt(r'q=\sqrt{1{,}44}=1{,}2'))], '1,2',
                 'Hur många gånger fler användare finns efter två år?',
                 'Antalet som använder en app för att boka tvättstugan i ett bostadsområde ökade från 400 till 576 på '
                 'två år. Bestäm den genomsnittliga årliga förändringsfaktorn.', rättSvar=1.2)


def u_3_131(g):
    har(g, 'Ett värde minskar från 500 till 405 på två år')
    return enkel([li('Antalet är 0,81 av vad det var', mt(r'\frac{405}{500}=0{,}81'),
                     p('Faktorn är mindre än 1, eftersom antalet minskar.')),
                  li(r'Två lika stora faktorer: \(q^2=0{,}81\)', mt(r'q=\sqrt{0{,}81}=0{,}9'))], '0,9',
                 'Vilket tal gånger sig självt blir 405/500?',
                 'Antalet hyrcyklar i en stad minskade från 500 till 405 på två år. Antalet minskade med lika många '
                 'procent båda åren. Bestäm den årliga förändringsfaktorn.', rättSvar=0.9, **FAKT)


def u_3_220(g):
    har(g, 'En mängd minskar från 800 till 583,2 på tre år')
    nara(58320 / 80000, 0.729)
    return enkel([li('Husvagnen är värd 0,729 av priset', mt(r'\frac{58\,320}{80\,000}=0{,}729')),
                  li(r'Tre lika stora årsfaktorer: \(q^3=0{,}729\)', mt(r'q=\sqrt[3]{0{,}729}=0{,}9'),
                     p('Kontroll: 0,9 · 0,9 · 0,9 = 0,729.'))], '0,9',
                 'Hur stor del av inköpspriset är husvagnen värd efter tre år? Den andelen är tre lika stora faktorer '
                 'multiplicerade med varandra.',
                 'En begagnad husvagn köptes för 80 000 kr. Tre år senare var den värd 58 320 kr. Värdet minskade med '
                 'lika många procent varje år. Bestäm den årliga förändringsfaktorn.', rättSvar=0.9, **FAKT)


def u_3_500(g):
    har(g, 'Ett värde ökar från 1000 till 1331 på 3 år.')
    nara(1.3 ** 3, 2.197)
    return enkel([li('Antalet har blivit 2,197 gånger så stort', mt(r'\frac{2\,197}{1\,000}=2{,}197')),
                  li(r'Tre år: \(q^3=2{,}197\)', mt(r'q=\sqrt[3]{2{,}197}=1{,}3'),
                     p('Kontroll: 1,3 · 1,3 · 1,3 = 2,197.'))], '1,3',
                 'Vilket tal upphöjt till 3 blir 2,197?',
                 'Antalet laddstolpar för elbilar i en kommun ökade från 1 000 till 2 197 på tre år. Bestäm den '
                 'genomsnittliga årliga förändringsfaktorn.', rättSvar=1.3)


def u_3_502(g):
    har(g, 'Ett värde ökar från 625 till 1296 på 4 år.')
    nara(625 * 1.2 ** 4, 1296)
    return enkel([li('Antalet besökare har blivit 2,0736 gånger så stort', mt(r'\frac{1\,296}{625}=2{,}0736')),
                  li(r'Fyra år: \(q^4=2{,}0736\)', mt(r'q=\sqrt[4]{2{,}0736}=1{,}2'),
                     p('Kontroll: 625 · 1,2⁴ = 1 296.'))], '1,2',
                 'Bilda kvoten mellan antalen. Vilken rot hör till fyra år?',
                 'Antalet besökare på en hembygdsgårds julmarknad ökade från 625 till 1 296 på fyra år. Bestäm den '
                 'genomsnittliga årliga förändringsfaktorn.')


def u_3_37(g):
    har(g, 'Ett värde fördubblas på fyra år')
    return enkel([li('Fyra år med samma faktor', p(r'Kalla antalet bävrar i början för \(B\).'),
                     mt(r'B\cdot q\cdot q\cdot q\cdot q=B\cdot q^4')),
                  li('Fördubbling betyder att den totala faktorn är 2', mt(r'B\cdot q^4=2B'),
                     p(r'Dela båda leden med \(B\).'), mt('q^4=2'))], r'\(q^4=2\)',
                 'Om samma faktor q används fyra år i rad blir den totala faktorn q upphöjt till 4. Vilken total '
                 'faktor betyder ”fördubblas”?',
                 r'Antalet bävrar i ett naturreservat fördubblades på fyra år. Antalet ökade med lika många procent '
                 r'varje år. Skriv en ekvation som kan användas för att bestämma den årliga förändringsfaktorn \(q\).')


# ================================================================== procent per år ur två värden (nivå 1–2)
def u_3_104(g):
    har(g, 'En investering växer från 10 000 kr till 12 100 kr på två år.')
    return enkel([li(r'Två lika stora årsfaktorer: \(q^2=\frac{12\,100}{10\,000}\)', mt(r'q^2=1{,}21')),
                  li('Ta kvadratroten', mt(r'q=\sqrt{1{,}21}=1{,}1')),
                  li('Faktorn 1,1 betyder en ökning med 10 %',
                     p('Kontroll: 10 000 · 1,1 = 11 000 och 11 000 · 1,1 = 12 100.'))], '10 % per år',
                 'Med vilket tal ska 10 000 multipliceras två gånger för att det ska bli 12 100?',
                 'Elias sätter in 10 000 kr i en fond. Två år senare är fonden värd 12 100 kr. Antag att värdet har '
                 'ökat med lika många procent varje år. Hur många procent per år har värdet ökat?', rättSvar=10, **PROC)


def u_3_130(g):
    har(g, 'Värdet på en tillgång ökar från 50 000 kr till 60 500 kr på två år.')
    nara(50000 * 1.08 ** 2, 58320)
    return enkel([li(r'Två lika stora årsfaktorer: \(q^2=\frac{58\,320}{50\,000}\)', mt(r'q^2=1{,}1664')),
                  li('Kvadratroten ger årsfaktorn', mt(r'q=\sqrt{1{,}1664}=1{,}08')),
                  li('Faktorn 1,08 är en ökning med 8 %', p('Kontroll: 50 000 · 1,08 · 1,08 = 58 320.'))],
                 '8 % per år',
                 'Bilda kvoten mellan försäljningspriset och inköpspriset. Den kvoten är årsfaktorn gånger sig själv.',
                 'En tavla köptes på auktion för 50 000 kr. Två år senare såldes den för 58 320 kr. Antag att värdet '
                 'ökade med lika många procent varje år. Hur många procent per år ökade värdet?', rättSvar=8, **PROC)


def u_3_132(g):
    har(g, 'Ett värde ökar från 500 till 605 på två år')
    nara(2500 * 1.04 ** 2, 2704)
    return enkel([li('Medlemsantalet har blivit 1,0816 gånger så stort', mt(r'\frac{2\,704}{2\,500}=1{,}0816')),
                  li(r'Årsfaktorn \(q\) uppfyller \(q^2=1{,}0816\)', mt(r'q=\sqrt{1{,}0816}=1{,}04')),
                  li('Från faktor till procent', mt(r'1{,}04-1=0{,}04=4\ \%'))], '4 % per år',
                 'Hur många gånger större är medlemsantalet efter två år?',
                 'En idrottsförening hade 2 500 medlemmar. Två år senare hade den 2 704 medlemmar. Antalet ökade med '
                 'lika många procent båda åren. Hur många procent per år ökade medlemsantalet?', rättSvar=4, **PROC)


def u_3_136(g):
    har(g, 'En vara ökar i pris från 800 kr till 968 kr på två år')
    return enkel([li(r'Ställ upp en ekvation med årsfaktorn \(q\)', mt(r'800\cdot q^2=968')),
                  li(r'Lös ut \(q^2\) och ta roten', al(r'q^2=\frac{968}{800}=1{,}21', r'q=\sqrt{1{,}21}=1{,}1')),
                  li('Faktorn 1,1 är en höjning med 10 %', p('Kontroll: 800 · 1,1 = 880 och 880 · 1,1 = 968.'))],
                 '10 % per år',
                 'Vilken faktor ska 800 kr multipliceras med två gånger för att det ska bli 968 kr?',
                 'Ett årskort i simhallen kostade 800 kr. Två år senare kostar det 968 kr. Priset höjdes med lika många '
                 'procent båda åren. Med hur många procent höjdes priset per år?', rättSvar=10, **PROC)


def u_3_401(g):
    har(g, 'Ett värde minskar från 1000 till 729 på 3 år')
    nara(8000 * 0.7 ** 3, 2744)
    return enkel([li('Telefonen är värd 0,343 av nypriset', mt(r'\frac{2\,744}{8\,000}=0{,}343')),
                  li(r'Tre lika stora årsfaktorer: \(q^3=0{,}343\)', mt(r'q=\sqrt[3]{0{,}343}=0{,}7')),
                  li('Faktorn 0,7 är en minskning med 30 %', mt(r'1-0{,}7=0{,}3'),
                     p('Kontroll: 8 000 · 0,7³ = 2 744.'))], '30 % per år',
                 'Vilken faktor använd tre gånger tar 8 000 kr till 2 744 kr?',
                 'En mobiltelefon kostar 8 000 kr som ny. Efter tre år är den värd 2 744 kr. Värdet har minskat med '
                 'lika många procent varje år. Med hur många procent per år har värdet minskat?', rättSvar=30, **PROC)


def u_3_402(g):
    har(g, 'Ett värde minskar från 500 till 320 på 2 år')
    return enkel([li('Hur stor del av breven som är kvar', mt(r'\frac{32\,000}{50\,000}=0{,}64')),
                  li(r'Två år: \(q^2=0{,}64\)', mt(r'q=\sqrt{0{,}64}=0{,}8')),
                  li('Faktorn 0,8 är 80 % av förra årets antal', mt(r'1-0{,}8=0{,}2=20\ \%'))], '20 % per år',
                 'Hur stor del av det gamla antalet är kvar efter två år?',
                 'En postterminal sorterade 50 000 brev per dag. Två år senare sorterar den 32 000 brev per dag. '
                 'Antalet minskade med lika många procent båda åren. Med hur många procent per år minskade antalet '
                 'brev?', rättSvar=20, **PROC)


def u_3_408(g):
    har(g, 'En storhet minskar från 1000 till 810 på 2 år.')
    return enkel([li(r'Ekvation med årsfaktorn \(q\)', mt(r'10\,000\cdot q^2=8\,100')),
                  li(r'Lös ut \(q\)', al(r'q^2=0{,}81', r'q=\sqrt{0{,}81}=0{,}9')),
                  li('Faktorn 0,9 betyder att 10 % försvinner varje år', p('Kontroll: 10 000 → 9 000 → 8 100.'))],
                 '10 % per år', 'Vilken faktor använd två gånger tar 10 000 till 8 100?',
                 'En lokaltidning hade 10 000 prenumeranter. Två år senare hade den 8 100 prenumeranter. Antag att '
                 'antalet minskade med lika många procent varje år. Hur stor var den genomsnittliga årliga minskningen '
                 'i procent?', rättSvar=10, tolerans=1e-9)


def u_3_499(g):
    har(g, 'Ett värde minskar från 500 till 405 på 2 år.')
    nara(2000 * 0.85 ** 2, 1445)
    return enkel([li('Andelen utsläpp som är kvar', mt(r'\frac{1\,445}{2\,000}=0{,}7225')),
                  li(r'Två år: \(q^2=0{,}7225\)', mt(r'q=\sqrt{0{,}7225}=0{,}85')),
                  li('Faktorn 0,85 är en minskning med 15 %', mt(r'1-0{,}85=0{,}15'))], '15 % per år',
                 'Hur stor del av utsläppen finns kvar efter två år?',
                 'En fabrik minskade sina utsläpp av koldioxid från 2 000 ton till 1 445 ton på två år. Med hur många '
                 'procent per år minskade utsläppen i genomsnitt?', rättSvar=15)


def u_3_501(g):
    har(g, 'Ett värde minskar från 400 till 256 på 2 år.')
    nara(10000 * 0.97 ** 2, 9409)
    return enkel([li('Andelen abonnemang som finns kvar', mt(r'\frac{9\,409}{10\,000}=0{,}9409')),
                  li(r'Två år: \(q^2=0{,}9409\)', mt(r'q=\sqrt{0{,}9409}=0{,}97')),
                  li('Från faktor till procent', mt(r'1-0{,}97=0{,}03=3\ \%'))], '3 % per år',
                 'Hur stor del av abonnemangen finns kvar efter två år?',
                 'Antalet fasta telefonabonnemang i en kommun minskade från 10 000 till 9 409 på två år. Med hur många '
                 'procent per år minskade antalet i genomsnitt?', rättSvar=3)


# ================================================================== procent per år med miniräknare (nivå 2–3)
def u_3_07(g):
    har(g, 'En bil köps för 260 000 kr och säljs 5 år senare för 178 000 kr.')
    q = (178000 / 260000) ** 0.2
    nara(q, 0.92702, 1e-5)
    return enkel([li('Hela förändringen som en faktor', mt(r'\frac{178\,000}{260\,000}\approx0{,}6846'),
                     p('Bilen är värd ungefär 68,5 % av priset efter fem år.')),
                  li(r'Fem lika stora årsfaktorer: \(q^5=0{,}6846\)', mt(r'q=\sqrt[5]{0{,}6846}\approx0{,}9270')),
                  li('Från faktor till procent', mt(r'1-0{,}9270=0{,}0730=7{,}3\ \%'),
                     p('Kontroll: 260 000 · 0,9270⁵ ≈ 178 000.'))], '7,3 % per år',
                 'Hur stor del av priset är bilen värd efter fem år? Den andelen är fem lika stora årsfaktorer '
                 'multiplicerade med varandra.')


def u_3_134(g):
    har(g, 'En bils värde minskar från 250 000 kr till 170 000 kr på sex år.')
    nara(0.68 ** (1 / 6), 0.93775, 1e-5)
    return enkel([li('Traktorn är värd 68 % av priset', mt(r'\frac{170\,000}{250\,000}=0{,}68')),
                  li(r'Sex lika stora årsfaktorer: \(q^6=0{,}68\)', mt(r'q=\sqrt[6]{0{,}68}\approx0{,}9377')),
                  li('Faktorn 0,9377 är en minskning', mt(r'1-0{,}9377=0{,}0623\approx6{,}2\ \%'))],
                 'Cirka 6,2 % per år', 'Hur stor del av priset är traktorn värd efter sex år?',
                 'En lantbrukare köper en traktor för 250 000 kr. Sex år senare är den värd 170 000 kr. Antag att '
                 'värdet minskar med lika många procent varje år. Hur stor är den genomsnittliga årliga minskningen i '
                 'procent?')


def u_3_138(g):
    har(g, 'En bil minskar i värde från 300 000 kr till 192 000 kr på fyra år.')
    nara(0.64 ** 0.25, 0.894427, 1e-6)
    return enkel([li('Båten är värd 64 % av priset', mt(r'\frac{192\,000}{300\,000}=0{,}64')),
                  li(r'Fyra lika stora årsfaktorer: \(q^4=0{,}64\)', mt(r'q=\sqrt[4]{0{,}64}\approx0{,}8944')),
                  li('Från faktor till procent', mt(r'1-0{,}8944=0{,}1056\approx10{,}6\ \%'))],
                 'Cirka 10,6 % per år', 'Hur stor del av priset är båten värd efter fyra år?',
                 'En familj köper en segelbåt för 300 000 kr. Fyra år senare är båten värd 192 000 kr. Antag att värdet '
                 'minskar med lika många procent varje år. Hur stor är den årliga minskningen i procent?')


def u_3_65(g):
    har(g, 'Ett värde ökar med totalt 50 % på fem år.')
    nara(1.5 ** 0.2, 1.08447, 1e-5)
    return enkel([li('En ökning med 50 % ger den totala faktorn 1,50', mt(r'1+0{,}50=1{,}50')),
                  li(r'Fem lika stora årsfaktorer: \(q^5=1{,}50\)', mt(r'q=\sqrt[5]{1{,}50}\approx1{,}0845')),
                  li('Från faktor till procent', mt(r'1{,}0845-1=0{,}0845\approx8{,}4\ \%'),
                     p('Det är mindre än 50/5 = 10 %, eftersom varje ökning räknas på ett högre pris.'))],
                 'Cirka 8,4 % per år', 'En ökning med 50 % ger faktorn 1,50. Vilken faktor använd fem gånger ger 1,50?',
                 'Priset på villor i en kommun steg med totalt 50 % på fem år. Antag att priset steg med lika många '
                 'procent varje år. Hur stor var den genomsnittliga årliga ökningen i procent?')


def u_3_105(g):
    har(g, 'Värdet på en fond ökar totalt med 30 % på sex år.')
    nara(1.3 ** (1 / 6), 1.044698, 1e-6)
    return enkel([li('En ökning med 30 % ger den totala faktorn 1,30', mt(r'1+0{,}30=1{,}30')),
                  li(r'Sex lika stora årsfaktorer: \(q^6=1{,}30\)', mt(r'q=\sqrt[6]{1{,}30}\approx1{,}0447')),
                  li('Ökningen per år', mt(r'1{,}0447-1\approx4{,}5\ \%'), p('Kontroll: 1,0447⁶ ≈ 1,30.'))],
                 'Cirka 4,5 % per år')


def u_3_409(g):
    har(g, 'En storhet minskar från 2400 till 1680 på 4 år.')
    nara(0.7 ** 0.25, 0.914691, 1e-6)
    return enkel([li('Hur stor del av korna som finns kvar', mt(r'\frac{1\,680}{2\,400}=0{,}7')),
                  li(r'Fyra lika stora årsfaktorer: \(q^4=0{,}7\)', mt(r'q=\sqrt[4]{0{,}7}\approx0{,}91469')),
                  li('Från faktor till procent', mt(r'1-0{,}91469=0{,}08531\approx8{,}53\ \%'))], '8,53 % per år',
                 'Bilda kvoten mellan antalen. Vilken rot hör till fyra lika stora årliga förändringar?',
                 'Antalet mjölkkor i en kommun minskade från 2 400 till 1 680 på fyra år. Antag att antalet minskade med '
                 'lika många procent varje år. Hur stor var den genomsnittliga årliga minskningen i procent?',
                 rättSvar=(1 - 0.7 ** 0.25) * 100, tolerans=1e-9)


def u_3_503(g):
    har(g, 'Ett värde ökade från 50 000 till 65 000 på 5 år.')
    nara(1.3 ** 0.2, 1.05387, 1e-5)
    return enkel([li('Priset har ökat med faktorn 1,3', mt(r'\frac{650\,000}{500\,000}=1{,}3')),
                  li(r'Fem lika stora årsfaktorer: \(q^5=1{,}3\)', mt(r'q=\sqrt[5]{1{,}3}\approx1{,}0539')),
                  li('Från faktor till procent', mt(r'1{,}0539-1=0{,}0539\approx5{,}4\ \%'))], '5,4 % per år',
                 'Bilda kvoten mellan försäljningspriset och inköpspriset. Vilken rot hör till fem år?',
                 'Familjen Berg köpte ett fritidshus för 500 000 kr och sålde det fem år senare för 650 000 kr. Hur stor '
                 'var den genomsnittliga årliga ökningen av priset i procent?',
                 rättSvar=proc(1.3 ** 0.2), **IRR)


def u_3_504(g):
    har(g, 'Ett värde ökade från 120 till 150 på 3 år.')
    nara(1.25 ** (1 / 3), 1.07722, 1e-5)
    return enkel([li('Priset blev 1,25 gånger så högt', mt(r'\frac{150}{120}=1{,}25')),
                  li(r'Tre år: \(q^3=1{,}25\)', mt(r'q=\sqrt[3]{1{,}25}\approx1{,}0772')),
                  li('Ökningen per år', mt(r'1{,}0772-1\approx7{,}7\ \%'), p('Kontroll: 120 · 1,0772³ ≈ 150.'))],
                 '7,7 % per år', 'Hur många gånger högre är priset efter tre år? Vilken rot hör till tre år?',
                 'Priset på ett kilo kaffe steg från 120 kr till 150 kr på tre år. Hur stor var den genomsnittliga '
                 'årliga prisökningen i procent?', rättSvar=proc(1.25 ** (1 / 3)), **IRR)


def u_3_505(g):
    har(g, 'Ett värde minskade från 8000 till 6000 på 4 år.')
    nara(0.75 ** 0.25, 0.930605, 1e-6)
    return enkel([li('Mopeden är värd 75 % av priset', mt(r'\frac{6\,000}{8\,000}=0{,}75')),
                  li(r'Fyra år: \(q^4=0{,}75\)', mt(r'q=\sqrt[4]{0{,}75}\approx0{,}9306')),
                  li('Minskningen per år', mt(r'1-0{,}9306\approx6{,}9\ \%'))], '6,9 % per år',
                 'Hur stor del av priset är mopeden värd efter fyra år?',
                 'Emil köpte en begagnad moped för 8 000 kr. Fyra år senare var den värd 6 000 kr. Hur stor var den '
                 'genomsnittliga årliga värdeminskningen i procent?', rättSvar=-proc(0.75 ** 0.25), **IRR)


def u_3_506(g):
    har(g, 'Ett värde ökade från 2,4 till 3,1 på 6 år.')
    nara((3.1 / 2.4) ** (1 / 6), 1.043578, 1e-6)
    return enkel([li('Omsättningen blev ungefär 1,29 gånger så stor', mt(r'\frac{3{,}1}{2{,}4}\approx1{,}2917')),
                  li(r'Sex år: \(q^6=\frac{3{,}1}{2{,}4}\)', mt(r'q=\sqrt[6]{\frac{3{,}1}{2{,}4}}\approx1{,}0436')),
                  li('Ökningen per år', mt(r'1{,}0436-1\approx4{,}4\ \%'))], '4,4 % per år',
                 'Bilda kvoten mellan omsättningarna. Vilken rot hör till sex år?',
                 'Ett företags omsättning ökade från 2,4 miljoner kr till 3,1 miljoner kr på sex år. Hur stor var den '
                 'genomsnittliga årliga ökningen i procent?', rättSvar=proc((3.1 / 2.4) ** (1 / 6)), **IRR)


def u_3_507(g):
    har(g, 'Ett värde minskade från 900 till 700 på 5 år.')
    nara((7 / 9) ** 0.2, 0.950980, 1e-6)
    return enkel([li('Andelen elever som är kvar', mt(r'\frac{700}{900}\approx0{,}7778')),
                  li(r'Fem år: \(q^5=\frac{700}{900}\)', mt(r'q=\sqrt[5]{\frac{700}{900}}\approx0{,}9510')),
                  li('Minskningen per år', mt(r'1-0{,}9510\approx4{,}9\ \%'))], '4,9 % per år',
                 'Hur stor del av eleverna finns kvar efter fem år?',
                 'Antalet elever på en skola minskade från 900 till 700 på fem år. Hur stor var den genomsnittliga '
                 'årliga minskningen i procent?', rättSvar=-proc((7 / 9) ** 0.2), **IRR)


def u_3_508(g):
    har(g, 'Ett värde ökade från 15 000 till 21 000 på 8 år.')
    nara(1.4 ** 0.125, 1.042956, 1e-6)
    return enkel([li('Invånarantalet blev 1,4 gånger så stort', mt(r'\frac{21\,000}{15\,000}=1{,}4')),
                  li(r'Åtta år: \(q^8=1{,}4\)', mt(r'q=\sqrt[8]{1{,}4}\approx1{,}0430')),
                  li('Ökningen per år', mt(r'1{,}0430-1\approx4{,}3\ \%'),
                     p('Varje års ökning räknas på ett större antal, så 4,3 % per år räcker för en total ökning med '
                       '40 %, fast 8 · 4,3 % bara är 34 %.'))], '4,3 % per år',
                 'Bilda kvoten mellan invånarantalen. Vilken rot hör till åtta år?',
                 'En ort hade 15 000 invånare. Åtta år senare hade den 21 000 invånare. Hur stor var den genomsnittliga '
                 'årliga ökningen i procent?', rättSvar=proc(1.4 ** 0.125), **IRR)


# ================================================================== från genomsnitt till total förändring
def u_3_509(g):
    har(g, 'Ett värde ökade i genomsnitt med 5 % per år under 4 år.')
    return enkel([li('En ökning med 5 % per år i fyra år', mt(r'1{,}05^4\approx1{,}2155')),
                  li('Från total faktor till procent', mt(r'1{,}2155-1=0{,}2155\approx21{,}6\ \%'),
                     p('Det är mer än 4 · 5 % = 20 %, eftersom varje höjning räknas på den redan höjda hyran.'))],
                 '21,6 %', 'Vilken förändringsfaktor hör till 5 % ökning? Hur många gånger används den?',
                 'Hyran för en lägenhet ökade i genomsnitt med 5 % per år under fyra år. Hur många procent ökade hyran '
                 'totalt?', rättSvar=proc(1.05 ** 4), **IRR)


def u_3_510(g):
    har(g, 'Ett värde ökade i genomsnitt med 3 % per år under 10 år.')
    nara(1.03 ** 10, 1.343916, 1e-6)
    return enkel([li('Tio år med faktorn 1,03', mt(r'1{,}03^{10}\approx1{,}3439')),
                  li('Total ökning i procent', mt(r'1{,}3439-1\approx34{,}4\ \%'))], '34,4 %',
                 'En ökning med 3 % ger faktorn 1,03. Hur många gånger används den?',
                 'Lönen för en undersköterska ökade i genomsnitt med 3 % per år under tio år. Hur många procent ökade '
                 'lönen totalt?', rättSvar=proc(1.03 ** 10), **IRR)


def u_3_511(g):
    har(g, 'Ett värde minskade i genomsnitt med 6 % per år under 3 år.')
    nara(0.94 ** 3, 0.830584, 1e-6)
    return enkel([li('Tre år med faktorn 0,94', mt(r'0{,}94^3\approx0{,}8306')),
                  li('Total minskning i procent', mt(r'1-0{,}8306=0{,}1694\approx16{,}9\ \%'),
                     p('Det är mindre än 3 · 6 % = 18 %, eftersom varje minskning räknas på ett mindre antal.'))],
                 '16,9 %', 'En minskning med 6 % ger faktorn 0,94. Hur många gånger används den?',
                 'Antalet besökare på en biograf minskade i genomsnitt med 6 % per år under tre år. Hur många procent '
                 'minskade antalet besökare totalt?', rättSvar=-proc(0.94 ** 3), **IRR)


def u_3_512(g):
    har(g, 'Ett värde ökade med totalt 30 % på 3 år.')
    nara(1.3 ** (1 / 3), 1.091393, 1e-6)
    return enkel([li('Pröva Ellens 10 % per år', mt(r'1{,}10^3=1{,}331'), p('Det ger 33,1 % totalt, inte 30 %.')),
                  li(r'Den rätta årsfaktorn: \(q^3=1{,}30\)', mt(r'q=\sqrt[3]{1{,}30}\approx1{,}0914'),
                     p('Ökningen är cirka 9,1 % per år.'))],
                 'Ellen har fel, eftersom 1,1³ ≈ 1,33 och inte 1,30. Rätt ökning är cirka 9,1 % per år.',
                 t='Antalet medlemmar i en klätterklubb ökade med totalt 30 % på tre år. Ellen säger att ökningen var '
                   '10 % per år, om den var lika stor i procent varje år. Vilket påstående stämmer?')


def u_3_513(g):
    har(g, 'Vad betyder att en kommuns befolkning i genomsnitt ökade med 2 % per år under en period?')
    return enkel([li('Ett genomsnitt kan dölja olika år', p('Vissa år kan befolkningen ha ökat med 1 % och andra år '
                                                            'med 3 %.')),
                  li('Genomsnittet ger samma slutresultat', p('Om befolkningen i stället hade ökat med exakt 2 % varje '
                                                              'år hade den blivit lika stor efter tio år.'),
                     mt(r'\text{slutvärde}=\text{startvärde}\cdot1{,}02^{10}'))],
                 'Samma totala ökning hade fåtts om befolkningen ökat med exakt 2 % varje år.',
                 'Ett genomsnitt behöver inte stämma för varje enskilt år. Vad är det som blir lika?',
                 'En kommuns befolkning ökade i genomsnitt med 2 % per år under tio år. Vad betyder det?')


def u_3_606(g):
    har(g, 'En bil kostar 240 000 kr som ny.')
    nara(240000 * 0.85 ** 3, 147390)
    return enkel([li('Värdet minskar med 15 % varje år', mt(r'1-0{,}15=0{,}85')),
                  li('Tre år med faktorn 0,85', mt(r'240\,000\cdot0{,}85^3=147\,390'))], '147 390 kr')


# ================================================================== diagram och tabeller
def u_3_600(g):
    har(g, 'Diagrammet visar antalet invånare i en ort.')
    return enkel([li('Läs av diagrammet', p('År 2022 bodde 5 000 personer i orten och år 2024 bodde 5 618 där. Det är '
                                            'två år.')),
                  li(r'Två lika stora årsfaktorer: \(q^2=\frac{5\,618}{5\,000}\)', mt(r'q^2=1{,}1236')),
                  li('Kvadratroten ger årsfaktorn', mt(r'q=\sqrt{1{,}1236}=1{,}06'))], '1,06')


def u_3_601(g):
    har(g, 'Priset på en begagnad cykel sjönk från 6 400 kr till 4 900 kr på två år')
    return enkel([li(r'Två år: \(q^2=\frac{4\,900}{6\,400}\)', mt(r'q^2=0{,}765625')),
                  li('Årsfaktorn', mt(r'q=\sqrt{0{,}765625}=0{,}875')),
                  li('Från faktor till procent', mt(r'1-0{,}875=0{,}125=12{,}5\ \%'),
                     p('Kontroll: 6 400 · 0,875 = 5 600 och 5 600 · 0,875 = 4 900.'))], '12,5 % per år')


def u_3_602(g):
    har(g, 'Diagrammet visar värdet på en fond.')
    return enkel([li('Läs av diagrammet', p('Fonden var värd 20 000 kr år 2021 och 23 152 kr år 2024. Det är tre år.')),
                  li(r'Tre år: \(q^3=\frac{23\,152}{20\,000}\)', mt(r'q^3=1{,}1576')),
                  li('Tredje roten ger årsfaktorn', mt(r'q=\sqrt[3]{1{,}1576}\approx1{,}05'),
                     p('Faktorn 1,05 betyder 5 % ökning per år.'))], '5 % per år')


def u_3_603(g):
    har(g, 'Antalet besökare på ett museum ökade totalt med 26,25 % på fyra år.')
    nara(1.06 ** 4, 1.2625, 1e-4)
    return enkel([li('En ökning med 26,25 % ger den totala faktorn 1,2625', mt(r'1+0{,}2625=1{,}2625')),
                  li(r'Fyra år: \(q^4=1{,}2625\)', mt(r'q=\sqrt[4]{1{,}2625}\approx1{,}06')),
                  li('Faktorn 1,06 är en ökning med 6 %', p('Kontroll: 1,06⁴ ≈ 1,2625.'))], '6 % per år')


def u_3_604(g):
    har(g, 'Diagrammet visar omsättningen för två företag.')
    nara(1.5 ** 0.2, 1.0845, 1e-4)
    nara(1.4 ** 0.25, 1.0878, 1e-4)
    return enkel([li('Företag A: fem år', mt(r'q_A=\sqrt[5]{\frac{150}{100}}\approx1{,}0845'),
                     p('Det är cirka 8,4 % per år.')),
                  li('Företag B: fyra år', mt(r'q_B=\sqrt[4]{\frac{140}{100}}\approx1{,}0878'),
                     p('Det är cirka 8,8 % per år. B ökar mindre totalt men på kortare tid.'))], 'Företag B')


def u_3_605(g):
    har(g, 'En kommun hade 12 000 invånare år 2014 och 15 000 invånare år 2024.')
    return enkel([li('Läs av diagrammet', p('12 000 invånare år 2014 och 15 000 år 2024. Det är tio år.')),
                  li(r'Tio år: \(q^{10}=\frac{15\,000}{12\,000}=1{,}25\)', mt(r'q=\sqrt[10]{1{,}25}\approx1{,}0226')),
                  li('Ökningen per år', mt(r'1{,}0226-1\approx2{,}3\ \%'))], 'Cirka 2,3 % per år',
                 rättSvar=proc(1.25 ** 0.1), **IRR)


def u_3_607(g):
    har(g, 'Ett hus ökade i värde med 12 % det första året och med 4 % det andra året.')
    return enkel([li('Multiplicera de två årens faktorer', mt(r'1{,}12\cdot1{,}04=1{,}1648')),
                  li(r'Samma faktor två år i rad: \(q^2=1{,}1648\)', mt(r'q=\sqrt{1{,}1648}\approx1{,}0793')),
                  li('Ökningen per år', mt(r'1{,}0793-1\approx7{,}9\ \%'),
                     p('Det är lite mindre än medelvärdet (12 + 4)/2 = 8 %.'))], 'Cirka 7,9 % per år',
                 rättSvar=proc(1.1648 ** 0.5), **IRR)


def u_3_608(g):
    har(g, 'Ett pris ökade med 20 % ett år och minskade med 20 % året därpå.')
    return enkel([li('Multiplicera förändringsfaktorerna', mt(r'1{,}20\cdot0{,}80=0{,}96'),
                     p('Priset är 4 % lägre efter två år.')),
                  li('Därför har Sara fel', p('Sänkningen räknas på det höjda priset och blir större i kronor än '
                                              'höjningen. Den genomsnittliga förändringen är negativ.'))],
                 'Priset minskade i genomsnitt, eftersom 1,2 · 0,8 = 0,96.',
                 t='Priset på en cykelhjälm höjdes med 20 % ett år och sänktes med 20 % året därpå. Sara säger att den '
                   'genomsnittliga förändringen är 0 % per år. Vilket påstående stämmer?')


def u_3_609(g):
    har(g, 'Tabellen visar hur många som följer ett konto i sociala medier.')
    return enkel([li('Dividera två månader som följer på varandra', mt(r'\frac{640}{512}=1{,}25')),
                  li('Kontrollera med de andra månaderna', al(r'\frac{800}{640}=1{,}25', r'\frac{1\,000}{800}=1{,}25'))],
                 '1,25')


def u_3_610(g):
    har(g, 'En aktie föll med 20 % under ett år.')
    return enkel([li(r'Ställ upp en ekvation med årsfaktorn \(q\)',
                     p('Efter minskningen är värdet 80 % av startvärdet. Två lika stora ökningar ska ge tillbaka 100 %.'),
                     mt(r'0{,}8\cdot q^2=1')),
                  li(r'Lös ut \(q\)', al(r'q^2=\frac{1}{0{,}8}=1{,}25', r'q=\sqrt{1{,}25}\approx1{,}118')),
                  li('Ökningen per år', mt(r'1{,}118-1\approx11{,}8\ \%'), p('Kontroll: 0,8 · 1,118² ≈ 1,00.'))],
                 'Cirka 11,8 % per år', rättSvar=proc(1.25 ** 0.5), **IRR)


def u_3_611(g):
    har(g, 'Mängden av ett läkemedel i blodet minskar med samma procent varje timme.')
    return enkel([li('Läs av diagrammet', p('400 mg vid 0 timmar och 225 mg vid 2 timmar.')),
                  li(r'Två timmar: \(q^2=\frac{225}{400}=0{,}5625\)', mt(r'q=\sqrt{0{,}5625}=0{,}75')),
                  li('Minskningen per timme', mt(r'1-0{,}75=0{,}25=25\ \%'))], '25 % per timme')


def u_3_612(g):
    har(g, 'Lönerna i ett yrke ökade från 26 000 kr till 31 000 kr per månad på sex år.')
    return enkel([li('Läs av diagrammet', p('26 000 kr år 2018 och 31 000 kr år 2024. Det är sex år.')),
                  li(r'Sex år: \(q^6=\frac{31\,000}{26\,000}\approx1{,}1923\)', mt(r'q=\sqrt[6]{1{,}1923}\approx1{,}0298')),
                  li('Ökningen per år', mt(r'1{,}0298-1\approx3{,}0\ \%'))], 'Cirka 3,0 % per år',
                 rättSvar=proc((31 / 26) ** (1 / 6)), **IRR)


# ================================================================== deluppgifter
def u_3_62(g):
    har(g, 'Antalet medlemmar i en schackklubb ökade från 100 till 121 på två år')
    a = [li('Total förändringsfaktor = nytt antal / gammalt antal', mt(r'\frac{121}{100}=1{,}21'))]
    b = [li(r'Samma faktor två år i rad: \(q^2=1{,}21\)', mt(r'q=\sqrt{1{,}21}=1{,}1'),
            p('Kontroll: 100 · 1,1 = 110 och 110 · 1,1 = 121.'))]
    c = [li('Faktorn 1,1 är 110 % av förra årets antal', mt(r'1{,}1-1=0{,}1=10\ \%'))]
    return flerdel([('', a, '1,21', 'Dela antalet efter två år med antalet från början.', ''),
                    ('', b, '1,1', 'Den totala faktorn är 1,21. Vilket tal gånger sig självt blir 1,21?', ''),
                    ('', c, '10 % per år', 'Den årliga faktorn är 1,1. Hur många procent mer än 100 % är det?', '')],
                   rättSvar=[1.21, 1.1, 10], svarFormat=['numeriskt', 'numeriskt', 'procent'])


def u_3_135(g):
    har(g, 'En surdegsodling i en bageributik växer från 1 000 g till 1 440 g på två år.')
    a = [li('Surdegen väger 1,44 gånger så mycket', mt(r'\frac{1\,440}{1\,000}=1{,}44')),
         li(r'Två år: \(q^2=1{,}44\)', mt(r'q=\sqrt{1{,}44}=1{,}2'))]
    b = [li('Butiken säljer 0,64 gånger så många', mt(r'\frac{128}{200}=0{,}64'),
            p('Faktorn är mindre än 1, så antalet minskar.')),
         li(r'Två år: \(q^2=0{,}64\)', mt(r'q=\sqrt{0{,}64}=0{,}8')),
         li('Från faktor till procent', mt(r'1-0{,}8=0{,}2=20\ \%'))]
    c = [li('Festivalen har 8 gånger så många gäster', mt(r'\frac{400}{50}=8')),
         li(r'Tre år: \(q^3=8\)', mt(r'q=\sqrt[3]{8}=2'), p('Faktorn 2 betyder att antalet fördubblas varje år.'))]
    return flerdel([('', a, 'En ökning med 20 % per år', 'Två år: årsfaktorn är kvadratroten ur 1 440/1 000.', ''),
                    ('', b, 'En minskning med 20 % per år', 'Två år: årsfaktorn är kvadratroten ur 128/200.', '',
                     {'kgInstruktion': 'Svara med hur många procent försäljningen minskar per år.'}),
                    ('', c, 'En ökning med 100 % per år', 'Tre år: årsfaktorn är tredje roten ur 400/50.', '')],
                   rättSvar=[20, 20, 100], svarFormat=['procent', 'procent', 'procent'])


def u_3_38(g):
    har(g, 'Vid köp av en bostad betalar Noor 99 000 kr i kontantinsats.')
    lika(round(99000 / 0.18), 550000)
    nara((680000 / 550000) ** 0.25, 1.054476, 1e-6)
    intro = 'Noor köper en bostad och betalar 99 000 kr i kontantinsats. Det motsvarar 18 % av priset.'
    a = [li('18 % av priset är 99 000 kr', mt(r'0{,}18\cdot\text{pris}=99\,000'),
            mt(r'\text{pris}=\frac{99\,000}{0{,}18}=550\,000'))]
    b = [li('Hela förändringen som en faktor', mt(r'\frac{680\,000}{550\,000}\approx1{,}2364')),
         li(r'Fyra lika stora årsfaktorer: \(q^4=1{,}2364\)', mt(r'q=\sqrt[4]{1{,}2364}\approx1{,}05448')),
         li('Från faktor till procent', mt(r'1{,}05448-1\approx5{,}45\ \%'))]
    fb = ('Fyra år senare säljer Noor bostaden för 680 000 kr. Antag att värdet har ökat med lika många procent varje '
          'år. Hur stor är den årliga ökningen i procent?')
    d = flerdel([('Vad kostar bostaden?', a, '550 000 kr', '99 000 kr är 18 % av priset. Hur mycket är 1 %?', ''),
                 (fb, b, '5,45 % per år', 'Fyra lika stora årsfaktorer ska tillsammans ta priset från 550 000 kr till '
                                          '680 000 kr.', '')],
                intro=intro, ledtrad='I a) är 99 000 kr 18 % av priset. I b) ska fyra lika stora årsfaktorer ta priset '
                                     'från det du fick i a) till 680 000 kr.')
    d['delar'][1]['t'] = p(intro) + p('Bostaden kostar 550 000 kr. ' + fb)
    return d


def u_3_137(g):
    har(g, 'Ett fondinnehav ökar med 50 % under det första året')
    nara((1 - 0.75 ** 0.5) * 100, 13.3975, 1e-4)
    intro = 'Värdet på Ahmeds fondinnehav ökade med 50 % det första året och minskade sedan med 50 % det andra året.'
    a = [li('Multiplicera förändringsfaktorerna', mt(r'1{,}50\cdot0{,}50=0{,}75')),
         li('Från faktor till procent', mt(r'0{,}75-1=-0{,}25=-25\ \%'))]
    b = [li('Den totala faktorn för två år', mt(r'1{,}50\cdot0{,}50=0{,}75')),
         li(r'Samma faktor två år i rad: \(q^2=0{,}75\)', mt(r'q=\sqrt{0{,}75}\approx0{,}866')),
         li('Från faktor till procent', mt(r'1-0{,}866=0{,}134=13{,}4\ \%'))]
    c = [li('Pröva med 100 kr', mt(r'100\cdot1{,}50=150'), mt(r'150\cdot0{,}50=75')),
         li('Minskningen räknas på ett större belopp',
            p('Ökningen är 50 % av 100 kr, alltså 50 kr. Minskningen är 50 % av 150 kr, alltså 75 kr. Därför tar de '
              'inte ut varandra.')),
         li('Procent i flera steg multipliceras',
            p('Förändringsfaktorerna 1,50 och 0,50 ska multipliceras. Procenttalen +50 och −50 kan inte adderas.'))]
    return flerdel([('Hur många procent har värdet förändrats totalt under de två åren?', a,
                     'Värdet har minskat med 25 %.', 'Skriv båda förändringarna som faktorer och multiplicera dem.', '',
                     {'kgInstruktion': 'Skriv en minskning som ett negativt tal, till exempel −10.'}),
                    ('Hur stor är den genomsnittliga minskningen per år, i procent?', b, 'Cirka 13,4 % per år',
                     'Vilken faktor ger samma totala förändring om den används två år i rad?', ''),
                    ('En sparare säger: ”I genomsnitt har värdet förändrats med 0 % per år, eftersom +50 % och −50 % '
                     'tar ut varandra.” Förklara varför resonemanget är fel.', c,
                     'Den andra förändringen räknas på ett större belopp, så värdet minskar totalt.',
                     'Pröva med ett startvärde på 100 kr. Hur stor är ökningen och hur stor är minskningen i kronor?',
                     '')],
                   intro=intro, rättSvar=[-25, (1 - 0.75 ** 0.5) * 100, None], tolerans=[1e-9, 1e-9, None])


# ================================================================== resonemang och problemlösning
def u_3_201(g):
    har(g, 'Två investeringar har samma startvärde.')
    nara(1.08 ** 3, 1.259712)
    nara(1.26 ** (1 / 3), 1.08008, 1e-5)
    alt = [dict(g['alternativ'][0], txt='Fond A'), dict(g['alternativ'][1], txt='Fond B')]
    lika([a['ratt'] for a in alt], [False, True])
    return enkel([li('Fond A: tre år med faktorn 1,08', mt(r'1{,}08^3\approx1{,}2597'),
                     p('A ökar alltså med knappt 26 % totalt.')),
                  li('Fond B: den totala faktorn är 1,26', p('B ökar lite mer totalt än A under samma tid.'),
                     mt(r'q=\sqrt[3]{1{,}26}\approx1{,}0801'))],
                 'Fond B, men skillnaden är mycket liten: cirka 8,01 % mot 8 % per år.',
                 r'Jämför A:s totala faktor \(1{,}08^3\) med B:s 1,26.',
                 'Två sparfonder har samma startvärde. Fond A ökar med 8 % per år i tre år. Fond B ökar med totalt 26 % '
                 'under samma tre år. Vilken fond har högst genomsnittlig årlig ökning?', alternativ=alt)


def u_3_403(g):
    har(g, 'Ett värde minskar från 1 000 till 512 på tre år')
    nara(1000 * (1 - 0.488 / 3) ** 3, 587.1, 0.1)
    return enkel([li('Den totala förändringsfaktorn', mt(r'\frac{512}{1\,000}=0{,}512')),
                  li(r'Tre lika stora årsfaktorer: \(q^3=0{,}512\)', mt(r'q=\sqrt[3]{0{,}512}=0{,}8'),
                     p('Minskningen är 1 − 0,8 = 0,2, alltså 20 % per år.')),
                  li('Pröva Leos svar', p('Leo får 48,8/3 ≈ 16,3 % per år. Då blir antalet'),
                     mt(r'1\,000\cdot0{,}837^3\approx587'),
                     p('och inte 512. Varje års minskning räknas på det antal som är kvar, så faktorerna multipliceras. '
                       'Det går inte att dela den totala procentsatsen med antalet år.'))],
                 '20 % per år. Leos metod fungerar inte, eftersom procentuella förändringar multipliceras som faktorer.',
                 r'Sök först en årlig förändringsfaktor \(q\) med \(q^3=0{,}512\). Pröva sedan Leos svar.',
                 'Antalet ålar som passerar en fiskräknare i en älv minskade från 1 000 till 512 på tre år. Antalet '
                 'minskade med lika många procent varje år. Leo räknar ut att den totala minskningen är 48,8 % och '
                 'delar med 3. Bestäm den rätta årliga minskningen och förklara varför Leos metod inte fungerar.')


def u_3_410(g):
    har(g, 'Ett värde minskar från 500 till 320 på fem år')
    nara(0.64 ** 0.2, 0.914610, 1e-6)
    nara(500 * 0.928 ** 5, 344.1, 0.1)
    return enkel([li('Procent i flera steg multipliceras',
                     p('Varje års minskning räknas på det antal som är kvar, så fem faktorer multipliceras.')),
                  li('Den totala förändringsfaktorn', mt(r'\frac{320}{500}=0{,}64')),
                  li(r'Fem lika stora årsfaktorer: \(q^5=0{,}64\)', mt(r'q=\sqrt[5]{0{,}64}\approx0{,}9146'),
                     mt(r'1-0{,}9146\approx8{,}54\ \%')),
                  li('Pröva Moas svar', mt(r'500\cdot0{,}928^5\approx344'),
                     p('Med 7,2 % per år skulle det finnas cirka 344 stationer kvar, inte 320.'))],
                 r'Moa har fel. Den årliga minskningen är cirka 8,54 %, eftersom \(q^5=0{,}64\).',
                 'Ska fem lika stora procentuella minskningar adderas eller multipliceras?',
                 r'Antalet bensinstationer i ett län minskade från 500 till 320 på fem år, med lika många procent '
                 r'varje år. Moa säger: ”Den totala minskningen är 36 %, så den årliga minskningen är '
                 r'\(36/5=7{,}2\%\).” Vilken bedömning av hennes resonemang stämmer?')


def u_3_411(g):
    har(g, 'Två modeller utgår från samma positiva startvärde')
    nara(0.93 ** 6, 0.64699, 1e-5)
    gamla = g['alternativ']
    lika([a['ratt'] for a in gamla], [False, False, False, True])
    alt = [dict(txt='Båda har 65 % av svinnet kvar, eftersom 7 % per år i sex år är 35 % totalt.', ratt=False,
                kommentar='7 % minskning per år ger faktorn 0,93⁶ ≈ 0,647, alltså inte exakt 65 %.'),
           dict(txt='A har 65 % av svinnet kvar och B cirka 64,7 %, så A har något mer svinn kvar.', ratt=False,
                kommentar='Det är tvärtom: A har cirka 64,7 % kvar och B 65 %.'),
           dict(txt='A har 58 % av svinnet kvar och B 65 %, så B har mycket mer svinn kvar.', ratt=False,
                kommentar='0,93⁶ ≈ 0,647, inte 0,58. Skillnaden mellan A och B är liten.'),
           dict(txt='A har cirka 64,7 % av svinnet kvar och B 65 %, så B har något mer svinn kvar.', ratt=True)]
    return enkel([li('Kommun A: sex år med faktorn 0,93', mt(r'0{,}93^6\approx0{,}647'),
                     p('A har cirka 64,7 % av svinnet kvar.')),
                  li('Kommun B: 35 % mindre totalt', mt(r'1-0{,}35=0{,}65'),
                     p('B har 65 % kvar, alltså något mer än A.'))],
                 'A har cirka 64,7 % kvar och B 65 %, så B har något mer svinn kvar.',
                 r'Jämför hur stor del av svinnet som finns kvar efter sex år: \(0{,}93^6\) för A och 0,65 för B.',
                 'Två kommuner ska minska sitt matsvinn under sex år, och båda börjar med lika mycket svinn. Kommun A '
                 'minskar svinnet med 7 % per år. Kommun B minskar svinnet med totalt 35 % under de sex åren. Vilket '
                 'påstående jämför kommunerna korrekt?', alternativ=alt)


def u_3_544(g):
    har(g, 'En fond ökade med 50 % ett år och minskade med 50 % året därpå.')
    nara(1.6 * 0.6, 0.96)
    return enkel([li('Multiplicera förändringsfaktorerna', mt(r'1{,}60\cdot0{,}60=0{,}96'),
                     p('Aktien har alltså sjunkit med 4 % på två år.')),
                  li(r'Samma faktor två år i rad: \(q^2=0{,}96\)', mt(r'q=\sqrt{0{,}96}\approx0{,}9798')),
                  li('Från faktor till procent', mt(r'0{,}9798-1\approx-0{,}020=-2{,}0\ \%'),
                     p('Max räknar (60 − 40)/2 = 10. Men procenten räknas på olika belopp, så faktorerna ska '
                       'multipliceras.'))],
                 r'Cirka \(-2{,}0\) % per år, alltså en minskning med ungefär 2 % per år.',
                 'Beräkna den totala förändringsfaktorn för båda åren. Vilken lika stor faktor per år ger samma resultat?',
                 'En aktie steg med 60 % ett år och sjönk med 40 % året därpå. Max säger att aktien ”i genomsnitt har '
                 'gått upp 10 % per år”. Hur stor är den verkliga genomsnittliga procentuella förändringen per år?',
                 rättSvar=proc(0.96 ** 0.5), tolerans=1e-9)


def u_3_133(g):
    har(g, 'Ett värde förändras under fem år.')
    r = 0.08418021061985447
    nara((1 + r) ** 2 * (1 + r - 0.04) ** 3, 1.06 ** 5, 1e-12)
    return enkel([li('Skriv förändringarna som faktorer',
                     p(r'Låt \(r=p/100\). De två första åren är faktorn \(1+r\) och de tre sista \(1+r-0{,}04\).')),
                  li('Samma slutvärde som 6 % per år i fem år', mt(r'(1+r)^2(1+r-0{,}04)^3=1{,}06^5')),
                  li('Lös ekvationen grafiskt i GeoGebra',
                     p(r'Rita \(y=(1+x)^2(x+0{,}96)^3\) och \(y=1{,}06^5\). Skärningspunkten är \(x\approx0{,}0842\).')),
                  li('Kontroll av rimligheten',
                     p('Ökningen är cirka 8,42 % de två första åren och 4,42 % de tre sista. Genomsnittet 6 % ligger '
                       'mellan dem och närmare 4,42 %, eftersom den lägre ökningen gäller tre av fem år.'))],
                 r'\(p\approx8{,}42\)',
                 r'Skriv båda sorternas år som förändringsfaktorer. Två faktorer \(1+p/100\) och tre faktorer '
                 r'\(1+(p-4)/100\) ska ge samma totala faktor som fem år med 6 %.',
                 r'Värdet på en aktiefond förändrades under fem år. De två första åren ökade värdet med \(p\) % per år. '
                 r'De tre sista åren ökade det med \((p-4)\) % per år. Över hela femårsperioden blev den genomsnittliga '
                 r'årliga ökningen exakt 6 %. Bestäm \(p\). Kontrollera att svaret är rimligt.',
                 rättSvar=r * 100, tolerans=0.005)


def u_3_139(g):
    har(g, 'Ett värde ökar med \\(p\\) % per år under de två första åren.')
    f = lambda r: (1 + r) ** 2 * (1 - r / 2) ** 3  # noqa: E731
    nara(f(0.1109927749992391), 1.04, 1e-12)
    nara(f(0.29050007708754823), 1.04, 1e-12)
    nara(f(0.2), 1.04976, 1e-12)
    return enkel([li('Skriv de fem åren som faktorer',
                     p(r'Låt \(r=p/100\). Två år med faktorn \(1+r\) och tre år med faktorn \(1-r/2\).'),
                     mt(r'(1+r)^2(1-r/2)^3=1{,}04')),
                  li('Lös grafiskt i GeoGebra',
                     p(r'Rita \(y=(1+x)^2(1-x/2)^3\) för \(0\le x\le0{,}5\) och linjen \(y=1{,}04\). Kurvan skär '
                       r'linjen två gånger: \(x\approx0{,}1110\) och \(x\approx0{,}2905\).')),
                  li('Varför två lösningar?',
                     p(r'För små \(p\) väger de två ökningarna tyngst, så den totala faktorn växer när \(p\) växer. '
                       r'För stora \(p\) blir de tre minskningarna allt kraftigare och drar ner faktorn igen. Kurvan '
                       r'har sin topp, ungefär 1,05, vid \(p=20\) och passerar 1,04 en gång på väg upp och en gång på '
                       r'väg ner.'))],
                 r'\(p\approx11{,}10\) eller \(p\approx29{,}05\)',
                 r'Sätt \(r=p/100\). Skriv de fem åren som en produkt av faktorer och undersök den grafiskt för '
                 r'\(0\le r\le0{,}5\).',
                 r'Antalet resenärer på en färjelinje ökade med \(p\) % per år under två år. Under de följande tre åren '
                 r'minskade antalet med \(p/2\) % per år. Efter fem år var antalet 4 % större än från början. Bestäm alla '
                 r'möjliga värden på \(p\) mellan 0 och 50. Förklara varför det kan finnas två lösningar.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
