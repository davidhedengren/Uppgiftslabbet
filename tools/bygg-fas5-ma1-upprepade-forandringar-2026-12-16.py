r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `upprepade_forandringar` (Upprepade förändringar, 59 uppgifter).

Samma brister som i förändringsfaktorn:
- 35 uppgifter hade mallfacit (”Samma förändring n gånger: nytt = startvärde · qⁿ”, ”Upprepade förändringar:
  multiplicera förändringsfaktorerna”, ”Skriv varje procentuell förändring som en förändringsfaktor …” som facit eller
  ”Steg 1:”). Delkort hade facit som bara var svaret (3.36, 3.107, 3.162, 3.165, 3.167, 3.188, 3.189, 3.192).
- Ledtrådar var samma i serier (3.482–3.485, 3.486–3.488, 3.489–3.493, 3.494–3.497).
- 3.653 hade en trasig formel i facit (saknat \]). 3.163 och 3.165 hade svar som inte var korrekt avrundade
  (8 270,52 som 8 270 och 27 258,88 som 27 260), så att det korrekt avrundade svaret underkändes.
- 3.192 hade avrundningskravet i uppgiftstexten; det står nu i kgInstruktion.
- 3.160 löser en andragradsekvation och har nu grafisk lösning med pq-formeln som alternativ (FACITMALL).

Variation: ”höjs med x % och sänks med x %” fanns i sju versioner (3.58, 3.107, 3.108, 3.486, 3.487, 3.488, 3.645).
3.107 och 3.488 har fått nya tal och de övriga egna sammanhang. 3.164 var samma uppgift som Ma1 3.543 (p = 20) och har
nya tal. 3.199 frågade efter en ”procentuell förändring” som skulle skrivas negativ; den frågar nu hur mycket priset
måste sänkas. Abstrakta uppgifter (”Ett värde ökar med 6 % per år i 3 år”) har fått sammanhang.

Lämnat: 3.06, 3.34, 3.35, 3.58, 3.168, 3.190 och provuppgifterna 8.06 och 8.16 (egna sammanhang och lösningar med
rubriker).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-upprepade-forandringar-2026-12-16.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, Plot, ROD  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'upprepade_forandringar'
OKAR = r'Ökningen är det som ligger över 100 %'
MINSKAR = r'Det som saknas till 100 % är minskningen'


# ================================================================== två förändringar i rad (nivå 1)
def u_3_482(g):
    har(g, 'Ett pris höjs med 10 % två gånger i rad.')
    return enkel([li('Varje höjning ger förändringsfaktorn 1,10', mt(r'1{,}10\cdot1{,}10=1{,}21'),
                     p('Priset har alltså ökat med 21 %, inte 20 %.'))], '1,21',
                 'Vilken förändringsfaktor hör till en höjning med 10 %? Hur många gånger används den?',
                 'Biljettpriset i en simhall höjs med 10 % två år i rad. Vilken förändringsfaktor motsvarar de två '
                 'höjningarna tillsammans?')


def u_3_483(g):
    har(g, 'Ett pris höjs med 20 % två gånger i rad.')
    return enkel([li('Varje år multipliceras antalet med 1,20', mt(r'1{,}20\cdot1{,}20=1{,}44'),
                     p('Antalet medlemmar har ökat med 44 % på två år.'))], '1,44',
                 'Vilken förändringsfaktor hör till en ökning med 20 %?',
                 'Antalet medlemmar i en schackklubb ökar med 20 % två år i rad. Vilken är den totala '
                 'förändringsfaktorn?')


def u_3_484(g):
    har(g, 'Ett pris sänks med 20 % två gånger i rad.')
    return enkel([li('Varje sänkning ger förändringsfaktorn 0,80', mt(r'0{,}80\cdot0{,}80=0{,}64')),
                  li('Vanligt fel', p('Två sänkningar med 20 % är inte samma sak som 40 % rabatt (faktorn 0,60). '
                                      'Den andra sänkningen räknas på det redan sänkta priset.'))], '0,64',
                 'Hur många procent av priset finns kvar efter en sänkning med 20 %?',
                 'En tv sänks med 20 % på rean och sedan med ytterligare 20 % sista readagen. Vilken är den totala '
                 'förändringsfaktorn?')


def u_3_485(g):
    har(g, 'Ett pris höjs med 5 % två gånger i rad.')
    return enkel([li('Varje höjning ger förändringsfaktorn 1,05', mt(r'1{,}05\cdot1{,}05=1{,}1025'))], '1,1025',
                 'Vilken förändringsfaktor hör till en höjning med 5 %?',
                 'Emmas lön höjs med 5 % två år i rad. Vilken är den totala förändringsfaktorn?')


def u_3_486(g):
    har(g, 'Ett pris höjs först med 20 % och sänks sedan med 20 %.')
    return enkel([li('Höjningen och sänkningen ger faktorerna 1,20 och 0,80', mt(r'1{,}20\cdot0{,}80=0{,}96')),
                  li(MINSKAR, mt(r'100\ \%-96\ \%=4\ \%'))], 'Priset har minskat med 4 %.',
                 'Sänkningen räknas på det höjda priset. Vilken total förändringsfaktor får du?',
                 'Priset på en konsertbiljett höjs först med 20 %. Senare sänks det nya priset med 20 %. Med hur '
                 'många procent har priset totalt minskat?')


def u_3_487(g):
    har(g, 'Ett pris höjs först med 50 % och sänks sedan med 50 %.')
    return enkel([li('Ökningen och minskningen ger faktorerna 1,50 och 0,50', mt(r'1{,}50\cdot0{,}50=0{,}75')),
                  li(MINSKAR, mt(r'100\ \%-75\ \%=25\ \%'),
                     p('Med 1 000 kr från början blir det 1 500 kr efter ett år och 750 kr efter två år.'))],
                 'Värdet har minskat med 25 %.', 'Pröva med 1 000 kr. Vad är aktierna värda efter båda åren?',
                 'Värdet på några aktier ökar med 50 % ett år och minskar med 50 % året därpå. Med hur många procent '
                 'har värdet totalt minskat?')


def u_3_488(g):
    har(g, 'Ett pris höjs först med 10 % och sänks sedan med 10 %.')
    lika(Fr(110, 100) * Fr(95, 100), Fr(1045, 1000))
    return enkel([li('Höjningen och sänkningen ger faktorerna 1,10 och 0,95', mt(r'1{,}10\cdot0{,}95=1{,}045')),
                  li(OKAR, mt(r'104{,}5\ \%-100\ \%=4{,}5\ \%'))], 'Hyran har ökat med 4,5 %.',
                 'Skriv båda förändringarna som förändringsfaktorer och multiplicera dem.',
                 'Hyran för en förrådslokal höjs med 10 %. Året därpå sänks den med 5 %. Med hur många procent har '
                 'hyran totalt ökat?', rättSvar=4.5)


def u_3_645(g):
    har(g, 'Ett pris höjs med 30 % och sänks sedan med 30 %.')
    return enkel([li('Ökningen och minskningen ger faktorerna 1,30 och 0,70', mt(r'1{,}30\cdot0{,}70=0{,}91'),
                     p('Vinsten har alltså minskat med 9 % på två år.'))], '0,91',
                 'Skriv ökningen och minskningen som förändringsfaktorer och multiplicera dem.',
                 'Ett företags vinst ökar med 30 % ett år och minskar med 30 % året därpå. Vilken är den totala '
                 'förändringsfaktorn?')


def u_3_650(g):
    har(g, 'Ett pris höjs först med 25 % och sänks sedan med 20 %.')
    return enkel([li('Höjningen och sänkningen ger faktorerna 1,25 och 0,80', mt(r'1{,}25\cdot0{,}80=1')),
                  li('Tolka den totala faktorn',
                     p('Faktorn 1 betyder att reapriset är lika med priset från början. Med 400 kr: '
                       '400 · 1,25 = 500 kr och 500 · 0,80 = 400 kr.'))],
                 'Reapriset är detsamma som priset från början.',
                 'Skriv höjningen och sänkningen som förändringsfaktorer. Vad blir produkten?',
                 'En butik höjer priset på en lampa med 25 %. På rean sänks det nya priset med 20 %. Hur förhåller '
                 'sig reapriset till priset före höjningen?')


def u_3_654(g):
    har(g, 'Ett pris sänks med 35 %.')
    return enkel([li('Efter sänkningen finns 65 % av priset kvar', mt(r'1-0{,}35=0{,}65'))], '0,65')


def u_3_108(g):
    har(g, 'Ett pris höjs med 12 % och sänks därefter med 12 %.')
    return dict(t=p('Ett elbolag höjer elpriset med 12 % i januari och sänker det med 12 % i april. Hur många '
                    'procent lägre är priset i april än före höjningen?'))


# ================================================================== flera steg med belopp
def u_3_36(g):
    har(g, 'Ett värde är 2 500 och ökar med 4 % två år i rad.')
    lika(2500 * Fr(104, 100) ** 2, 2704)
    return flerdel([
        ('Skriv den totala förändringsfaktorn för de två åren.',
         [li('Varje år multipliceras antalet med 1,04', mt(r'1{,}04\cdot1{,}04=1{,}04^2=1{,}0816'))],
         r'\(1{,}04^2\)', 'Vilken förändringsfaktor hör till en ökning med 4 %? Hur många gånger används den?', ''),
        ('Hur många medlemmar har föreningen efter två år?',
         [li('Multiplicera antalet medlemmar med den totala faktorn', al(r'2\,500\cdot1{,}04^2', r'=2\,500\cdot1{,}0816=2\,704')),
          li('Varför inte 8 %', p('2 500 · 1,08 = 2 700 blir för lite. Den andra ökningen räknas på de 2 600 '
                                  'medlemmar som finns efter det första året.'))],
         '2 704 medlemmar', 'Multiplicera antalet medlemmar med förändringsfaktorn en gång för varje år.', ''),
    ], intro='En idrottsförening har 2 500 medlemmar. Antalet ökar med 4 % två år i rad.',
        ledtrad='Vilken förändringsfaktor hör till en ökning med 4 %? Hur många gånger används den?')


def u_3_107(g):
    har(g, 'Ett pris är 1 000 kr. Det höjs först med 10 % och sänks sedan med 10 %.')
    lika(4000 * Fr(115, 100) * Fr(85, 100), 3910)
    return flerdel([
        ('Vad kostar cykeln på höstrean?',
         [li('Höjningen och sänkningen ger faktorerna 1,15 och 0,85', mt(r'1{,}15\cdot0{,}85=0{,}9775')),
          li('Multiplicera priset från början med den totala faktorn', mt(r'4\,000\cdot0{,}9775=3\,910\ \text{kr}'))],
         '3 910 kr', 'Skriv höjningen och sänkningen som förändringsfaktorer och multiplicera dem.', ''),
        ('Hur många procent lägre än från början är priset på höstrean?',
         [li('Den totala förändringsfaktorn', mt(r'1{,}15\cdot0{,}85=0{,}9775=97{,}75\ \%')),
          li(MINSKAR, mt(r'100\ \%-97{,}75\ \%=2{,}25\ \%'),
             p('Sänkningen räknas på det högre priset, 4 600 kr, och tar därför bort mer än höjningen lade till.'))],
         'Priset är 2,25 % lägre.', 'Hur många procent av priset från början är reapriset?', ''),
    ], intro='En cykel kostar 4 000 kr. I april höjs priset med 15 %. På höstrean sänks det nya priset med 15 %.',
        ledtrad='Skriv höjningen och sänkningen som förändringsfaktorer och multiplicera dem.',
        rättSvar=['3910', '2.25'])


def u_3_161(g):
    har(g, 'Ett värde ökar med 4 % tre år i rad.')
    return enkel([li('Varje höjning ger förändringsfaktorn 1,04', mt(r'1+0{,}04=1{,}04')),
                  li('Tre höjningar i rad ger tre likadana faktorer', mt(r'1{,}04\cdot1{,}04\cdot1{,}04=1{,}04^3'))],
                 r'\(1{,}04^3\)', t='Priset på ett årskort i kollektivtrafiken höjs med 4 % tre år i rad. Skriv ett '
                                    'uttryck för den totala förändringsfaktorn.')


def u_3_169(g):
    har(g, 'En befolkning ökar med 2,5 % per år i fyra år.')
    return enkel([li('En ökning med 2,5 % ger faktorn 1,025', mt(r'1+0{,}025=1{,}025')),
                  li('Fyra år ger fyra likadana faktorer', al(r'1{,}025\cdot1{,}025\cdot1{,}025\cdot1{,}025', r'=1{,}025^4'))],
                 r'\(1{,}025^4\)')


def u_3_163(g):
    har(g, 'En dator tappar 18 % av sitt värde per år.')
    nara(15000 * 0.82 ** 3, 8270.52)
    return enkel([li('Varje år finns 82 % av värdet kvar', mt(r'1-0{,}18=0{,}82')),
                  li('Tre år ger faktorn 0,82 tre gånger', al(r'15\,000\cdot0{,}82^3', r'=15\,000\cdot0{,}551368\approx8\,271\ \text{kr}'))],
                 'ungefär 8 271 kr', rättSvar=8270.52, svarEnhet='kr')


def u_3_164(g):
    har(g, 'Slutvärdet är 96 % av startvärdet.')
    lika((1 - Fr(4, 10)) * (1 + Fr(4, 10)), Fr(84, 100))
    return enkel([li(r'Skriv \(p\) % som decimaltalet \(r\)', p(r'Minskningen ger faktorn \(1-r\) och ökningen '
                                                                 r'\(1+r\).')),
                  li('Efter båda förändringarna finns 84 % av hararna', al(r'(1-r)(1+r)=0{,}84', r'1-r^2=0{,}84',
                                                                           r'r^2=0{,}16')),
                  li('Välj den positiva lösningen', mt(r'r=0{,}4\quad\Rightarrow\quad p=40')),
                  li('Kontroll', p(r'\(0{,}60\cdot1{,}40=0{,}84\).'))], r'\(p=40\)',
                 r'Sätt \(r=\frac{p}{100}\). Produkten \((1-r)(1+r)\) kan förenklas med konjugatregeln.',
                 r'Under en vinter minskar antalet harar i en skog med \(p\) %. Sommaren därpå ökar antalet med '
                 r'\(p\) %. Då finns det 84 % så många harar som från början. Bestäm \(p\).', rättSvar=40)


def u_3_165(g):
    har(g, 'En maskin är värd 40 000 kr och minskar med 12 % per år i tre år.')
    nara(40000 * 0.88 ** 3, 27258.88)
    return flerdel([
        ('Skriv ett uttryck för maskinens värde efter tre år.',
         [li('Varje år finns 88 % av värdet kvar, så faktorn är 0,88',
             al(r'40\,000\cdot0{,}88\cdot0{,}88\cdot0{,}88', r'=40\,000\cdot0{,}88^3'))],
         r'\(40\,000\cdot0{,}88^3\)', '12 % värdeminskning betyder att 88 % av värdet finns kvar varje år.', ''),
        ('Beräkna maskinens värde efter tre år.',
         [li('Beräkna uttrycket', al(r'40\,000\cdot0{,}88^3', r'=40\,000\cdot0{,}681472\approx27\,259\ \text{kr}'))],
         'ungefär 27 259 kr', 'Använd förändringsfaktorn 0,88 en gång för varje år.', ''),
    ], intro='En maskin är värd 40 000 kr. Värdet minskar med 12 % per år.',
        ledtrad='12 % värdeminskning betyder att 88 % av värdet finns kvar varje år.',
        rättSvar=['40000*0.88^3', 27258.88])


def u_3_162(g):
    har(g, 'En strömningstjänst kostade 89 kr i månaden.')
    nara(89 * 1.15 ** 3, 135.357875)
    return flerdel([
        (None, [li('Varje höjning med 15 % ger faktorn 1,15', al(r'89\cdot1{,}15\cdot1{,}15\cdot1{,}15', r'=89\cdot1{,}15^3'))],
         r'\(89\cdot1{,}15^3\) kr', 'Varje höjning använder samma faktor 1,15. Hur skriver du tre likadana faktorer '
                                    'kortare?', ''),
        (None, [li('Beräkna uttrycket', al(r'89\cdot1{,}15^3', r'=89\cdot1{,}520875\approx135{,}36\ \text{kr}'))],
         'ungefär 135,36 kr', r'Räkna ut \(1{,}15^3\) först och multiplicera med 89.', ''),
        (None, [li('Den totala förändringsfaktorn', mt(r'1{,}15^3\approx1{,}521=152{,}1\ \%')),
                li(OKAR, mt(r'152{,}1\ \%-100\ \%=52{,}1\ \%'),
                   p('Det är mer än 3 · 15 = 45 %, eftersom varje höjning räknas på ett redan höjt pris.'))],
         'Priset har ökat med ungefär 52,1 %.', 'Hur många procent av 89 kr är det nya priset?', ''),
    ])


def u_3_167(g):
    har(g, 'Du placerar 18 000 kr i en fond som ökar med 9,5 % per år.')
    nara(18000 * 1.095 ** 8, 37203.64, 0.01)
    assert 18000 * 1.095 ** 5 < 30000 < 18000 * 1.095 ** 6
    return flerdel([
        (None, [li('Värdet multipliceras med 1,095 varje år', mt(r'18\,000\cdot1{,}095^8\approx37\,204\ \text{kr}'))],
         'ungefär 37 204 kr', 'Vilken förändringsfaktor hör till 9,5 % ökning? Hur många gånger används den?', ''),
        (None, [li('Pröva olika antal år', al(r'18\,000\cdot1{,}095^5\approx28\,336\ \text{kr}',
                                              r'18\,000\cdot1{,}095^6\approx31\,028\ \text{kr}')),
                li('Tolka', p('Efter 5 år är värdet under 30 000 kr och efter 6 år över. I GeoGebra kan du också '
                              'rita y = 18 000 · 1,095^x och y = 30 000 och läsa av skärningen, x ≈ 5,6.'))],
         '6 år', 'Räkna ut fondens värde år för år, eller pröva några värden på antalet år.', ''),
    ], ledtrad='Fondens värde multipliceras med 1,095 varje år.')


def u_3_173(g):
    har(g, 'Alternativ A börjar på 10 000 och ökar med 8 % per år.')
    nara(10000 * 1.08 ** 5 - 11500 * 1.04 ** 5, 701.77, 0.01)
    return enkel([li('Konto A efter 5 år', mt(r'10\,000\cdot1{,}08^5\approx14\,693{,}28\ \text{kr}')),
                  li('Konto B efter 5 år', mt(r'11\,500\cdot1{,}04^5\approx13\,991{,}51\ \text{kr}')),
                  li('Skillnaden', al(r'14\,693{,}28-13\,991{,}51', r'\approx702\ \text{kr}'),
                     p('Konto B börjar högre, men konto A växer snabbare och har gått om efter fem år.'))],
                 'Konto A har ungefär 702 kr mer.', None,
                 'Konto A har från början 10 000 kr och växer med 8 % per år. Konto B har från början 11 500 kr '
                 'och växer med 4 % per år. Vilket konto har mest pengar efter 5 år, och hur stor är skillnaden?')


def u_3_174(g):
    har(g, 'Den totala ökningen under två år är 44 %.')
    return enkel([li(r'En ökning med 44 % ger den totala faktorn 1,44',
                     p(r'Med den årliga förändringsfaktorn \(q\) gäller'), mt(r'q\cdot q=q^2=1{,}44')),
                  li(r'Lös ut \(q\)', mt(r'q=\sqrt{1{,}44}=1{,}2'),
                     p('Faktorn måste vara positiv, så den negativa roten är inte intressant.')),
                  li('Tolka och kontrollera', p('1,2 betyder en ökning med 20 % per år, och 1,2 · 1,2 = 1,44. Att '
                                                'dela 44 % med 2 ger 22 %, men 1,22 · 1,22 ≈ 1,49.'))],
                 '20 % per år')


def u_3_188(g):
    har(g, 'Ett värde förändras enligt tidslinjen.')
    return flerdel([
        (None, [li('Multiplicera de tre förändringsfaktorerna', mt(r'1{,}05\cdot0{,}90\cdot1{,}20=1{,}134'))],
         '1,134', 'Läs av förändringsfaktorerna i tidslinjen och multiplicera dem.', ''),
        (None, [li('Den totala förändringsfaktorn', mt(r'1{,}05\cdot0{,}90\cdot1{,}20=1{,}134=113{,}4\ \%')),
                li(OKAR, mt(r'113{,}4\ \%-100\ \%=13{,}4\ \%'),
                   p('Att lägga ihop procenttalen, 5 − 10 + 20 = 15 %, ger fel svar.'))],
         'Värdet har ökat med 13,4 %.', 'Hur många procent av startvärdet är slutvärdet?', ''),
    ], g=g, byt=[('<p>Ett värde förändras enligt tidslinjen.</p>',
                  '<p>Värdet på en aktie förändras under tre år enligt tidslinjen.</p>')],
        ledtrad='Läs av förändringsfaktorerna i tidslinjen och multiplicera dem.')


def u_3_189(g):
    har(g, 'Elpriset i ett område var 1,45 kr/kWh.')
    nara(1.45 * 1.0304, 1.49408)
    return flerdel([
        (None, [li('Höjningen och sänkningen som förändringsfaktorer', mt(r'1+0{,}12=1{,}12\qquad1-0{,}08=0{,}92')),
                li('Multiplicera faktorerna', mt(r'1{,}12\cdot0{,}92=1{,}0304'))],
         '1,0304', 'Skriv höjningen och sänkningen som förändringsfaktorer.', ''),
        (None, [li('Faktorn 1,0304 är 103,04 % av det första priset', mt(r'103{,}04\ \%-100\ \%=3{,}04\ \%'),
                   p('Det blir inte 12 − 8 = 4 %, eftersom sänkningen räknas på det högre vinterpriset.'))],
         'Priset har ökat med ungefär 3,0 %.', 'Hur många procent av det första priset är priset efter båda '
                                               'förändringarna?', ''),
        (None, [li('Multiplicera det första priset med den totala faktorn', mt(r'1{,}45\cdot1{,}0304\approx1{,}49'))],
         'ungefär 1,49 kr/kWh', 'Multiplicera 1,45 kr/kWh med den totala förändringsfaktorn.', ''),
    ])


def u_3_192(g):
    har(g, 'Du lånar 3 000 kr och skulden växer med 18 % per månad')
    nara(3000 * 1.18 ** 2, 4177.2)
    nara(3000 * 1.18 ** 12, 21862.78, 0.01)
    nara((1.18 ** 12 - 1) * 100, 628.76, 0.01)
    avr = '<p>Avrunda beloppen till hela kronor och procentökningen till en decimal.</p>'
    return flerdel([
        (None, [li('Skulden multipliceras med 1,18 varje månad', al(r'3\,000\cdot1{,}18^2', r'=3\,000\cdot1{,}3924\approx4\,177\ \text{kr}'))],
         'ungefär 4 177 kr', '18 % per månad ger faktorn 1,18. Hur många gånger används den på två månader?', '',
         dict(kgInstruktion='Avrunda till hela kronor.')),
        (None, [li('Ett år är tolv månader', mt(r'3\,000\cdot1{,}18^{12}\approx21\,863\ \text{kr}'))],
         'ungefär 21 863 kr', 'Hur många månader är ett år?', '', dict(kgInstruktion='Avrunda till hela kronor.')),
        (None, [li('Den totala förändringsfaktorn för ett år', mt(r'1{,}18^{12}\approx7{,}288=728{,}8\ \%')),
                li(OKAR, mt(r'728{,}8\ \%-100\ \%=628{,}8\ \%'),
                   p('Skulden har blivit mer än sju gånger så stor. Det är mycket mer än 12 · 18 = 216 %.'))],
         'Skulden har ökat med ungefär 628,8 %.', 'Hur många gånger större än 3 000 kr är skulden efter ett år?', '',
         dict(kgInstruktion='Avrunda till en decimal.')),
    ], g=g, byt=[(avr, '')], kgInstruktion='Avrunda beloppen till hela kronor och procentökningen till en decimal.',
        ledtrad='18 % per månad ger förändringsfaktorn 1,18, och ett år är tolv månader.')


def u_3_199(g):
    har(g, 'Därefter sänks det så att slutpriset blir exakt samma som ursprungspriset.')
    return enkel([li('Efter höjningen är priset 1,20 gånger det ursprungliga',
                     p(r'Sänkningen ska ge en faktor \(q\) så att den totala faktorn blir 1:'),
                     al(r'1{,}20\cdot q=1', r'q=\frac{1}{1{,}20}\approx0{,}833')),
                  li('Faktorn 0,833 betyder att 83,3 % av priset finns kvar', mt(r'100\ \%-83{,}3\ \%=16{,}7\ \%'),
                     p('Sänkningen är mindre än 20 %, eftersom den räknas på det högre priset.'))],
                 'Priset måste sänkas med ungefär 16,7 %.', None,
                 'En butik höjer priset på en mobiltelefon med 20 %. Senare sänks priset så att det blir lika med '
                 'priset före höjningen. Med hur många procent måste priset sänkas?',
                 rättSvar=16.7, kgInstruktion='Avrunda till en decimal.')


def u_3_219(g):
    har(g, 'Under 22 handelsdagar förändras en aktie så här')
    nara(1.012 ** 10 * 1.025 ** 6 * 0.982 ** 4 * 0.98 ** 2, 1.16693, 1e-5)
    return enkel([li('Varje grupp av dagar ger en potens', p(r'Tio dagar med +1,2 % ger faktorn \(1{,}012^{10}\), '
                                                             r'sex dagar med +2,5 % ger \(1{,}025^6\) och så vidare.')),
                  li('Multiplicera de fyra potenserna', al(r'1{,}012^{10}\cdot1{,}025^6\cdot0{,}982^4\cdot0{,}98^2', r'\approx1{,}167')),
                  li(OKAR, mt(r'116{,}7\ \%-100\ \%=16{,}7\ \%'))], 'Värdet har ökat med ungefär 16,7 %.')


def u_3_222(g):
    har(g, 'En befolkning på 18 000 ökar först med 3 % och året därpå med 5 %.')
    lika(18000 * Fr(103, 100) * Fr(105, 100), 19467)
    return enkel([li('Den första ökningen', mt(r'18\,000\cdot1{,}03=18\,540')),
                  li('Den andra ökningen räknas på 18 540', mt(r'18\,540\cdot1{,}05=19\,467'))], '19 467')


# ================================================================== samma förändring flera år
def u_3_489(g):
    har(g, 'En sparsumma på 5 000 kr växer med 3 % per år.')
    nara(5000 * 1.03 ** 4, 5627.54, 0.01)
    return enkel([li('Sparsumman multipliceras med 1,03 varje år', mt(r'5\,000\cdot1{,}03^4\approx5\,627{,}54\ \text{kr}'))],
                 'ungefär 5 628 kr', 'Vilken förändringsfaktor hör till 3 % ökning? Hur många gånger används den?',
                 rättSvar=5627.54405, svarEnhet='kr')


def u_3_490(g):
    har(g, 'Ett fordon värt 18 000 kr minskar i värde med 10 % per år.')
    lika(18000 * Fr(9, 10) ** 3, 13122)
    return enkel([li('Varje år finns 90 % av värdet kvar', mt(r'1-0{,}10=0{,}90')),
                  li('Tre år ger faktorn 0,90 tre gånger', al(r'18\,000\cdot0{,}90^3', r'=18\,000\cdot0{,}729=13\,122\ \text{kr}'))],
                 '13 122 kr', 'Hur många procent av värdet finns kvar efter varje år?',
                 'En moped köps för 18 000 kr och minskar i värde med 10 % per år. Vad är mopeden värd efter 3 år?',
                 svarEnhet='kr')


def u_3_491(g):
    har(g, 'En hyra på 2 000 kr höjs med 5 % per år.')
    lika(2000 * Fr(105, 100) ** 2, 2205)
    return enkel([li('Hyran multipliceras med 1,05 varje år', al(r'2\,000\cdot1{,}05^2', r'=2\,000\cdot1{,}1025=2\,205\ \text{kr}')),
                  li('Kontroll steg för steg', p('Efter ett år: 2 100 kr. Efter två år: 2 100 · 1,05 = 2 205 kr.'))],
                 '2 205 kr', 'Den andra höjningen räknas på hyran efter det första året.',
                 'Hyran för en parkeringsplats är 2 000 kr per år. Den höjs med 5 % varje år. Hur stor är hyran '
                 'efter 2 år?', svarEnhet='kr')


def u_3_492(g):
    har(g, 'En maskin värd 64 000 kr minskar i värde med 25 % per år.')
    lika(64000 * Fr(3, 4) ** 2, 36000)
    return enkel([li('Varje år finns 75 % av värdet kvar', al(r'64\,000\cdot0{,}75^2', r'=64\,000\cdot0{,}5625=36\,000\ \text{kr}')),
                  li('Vanligt fel', p('Två år med 25 % är inte 50 %. Då skulle maskinen vara värd 32 000 kr.'))],
                 '36 000 kr', 'Vilken förändringsfaktor hör till en värdeminskning med 25 %?', svarEnhet='kr')


def u_3_493(g):
    har(g, 'En befolkning på 12 000 ökar med 2 % per år.')
    nara(12000 * 1.02 ** 5, 13248.97, 0.01)
    return enkel([li('Antalet multipliceras med 1,02 varje år', mt(r'12\,000\cdot1{,}02^5\approx13\,248{,}97'),
                     p('Antalet invånare avrundas till ett heltal.'))], 'ungefär 13 249 invånare',
                 'Vilken förändringsfaktor används, och hur många gånger?',
                 'En ort har 12 000 invånare. Antalet ökar med 2 % per år. Hur många invånare har orten efter 5 år?',
                 rättSvar=13248.9679)


def u_3_494(g):
    har(g, 'Ett värde ökar med 6 % per år i 3 år.')
    nara(1.06 ** 3, 1.191016)
    return enkel([li('Den totala förändringsfaktorn för tre år', mt(r'1{,}06^3\approx1{,}191=119{,}1\ \%')),
                  li(OKAR, mt(r'119{,}1\ \%-100\ \%=19{,}1\ \%'),
                     p('Det är mer än 3 · 6 = 18 %, eftersom varje ökning räknas på ett större antal.'))],
                 'Antalet elever har ökat med ungefär 19,1 %.',
                 'Vilken förändringsfaktor får du efter tre år? Jämför den med 1.',
                 'Antalet elever på en skola ökar med 6 % per år i tre år. Hur många procent har antalet elever ökat '
                 'totalt?')


def u_3_495(g):
    har(g, 'Ett värde ökar med 4 % per år i 5 år.')
    nara(1.04 ** 5, 1.2166529, 1e-7)
    return enkel([li('Den totala förändringsfaktorn för fem år', mt(r'1{,}04^5\approx1{,}217=121{,}7\ \%')),
                  li(OKAR, mt(r'121{,}7\ \%-100\ \%=21{,}7\ \%'),
                     p('Det är mer än 5 · 4 = 20 %, eftersom varje höjning räknas på ett redan höjt pris.'))],
                 'Priset har ökat med ungefär 21,7 %.', r'Räkna ut \(1{,}04^5\). Hur många procent är det?',
                 'Ett kafé höjer priset på en kopp kaffe med 4 % per år i fem år. Hur många procent har priset ökat '
                 'totalt?')


def u_3_496(g):
    har(g, 'Ett värde minskar med 8 % per år i 2 år.')
    return enkel([li('Den totala förändringsfaktorn för två år', mt(r'0{,}92^2=0{,}8464=84{,}64\ \%')),
                  li(MINSKAR, mt(r'100\ \%-84{,}64\ \%\approx15{,}4\ \%'),
                     p('Det är mindre än 2 · 8 = 16 %, eftersom den andra minskningen räknas på ett mindre antal.'))],
                 'Försäljningen har minskat med ungefär 15,4 %.',
                 'Hur många procent av försäljningen finns kvar efter två år?',
                 'En tidning säljer 8 % färre exemplar varje år. Hur många procent har försäljningen minskat på två '
                 'år?')


def u_3_497(g):
    har(g, 'Ett värde ökar med 12 % per år i 2 år.')
    return enkel([li('Den totala förändringsfaktorn för två år', mt(r'1{,}12^2=1{,}2544=125{,}44\ \%')),
                  li(OKAR, mt(r'125{,}44\ \%-100\ \%\approx25{,}4\ \%'),
                     p('Det är mer än 2 · 12 = 24 %.'))],
                 'Antalet besökare har ökat med ungefär 25,4 %.',
                 'Multiplicera förändringsfaktorn för ett år med sig själv.',
                 'Antalet besökare på en webbplats ökar med 12 % per år i två år. Hur många procent har antalet '
                 'besökare ökat totalt?')


# ================================================================== figurer och tabeller
def u_3_644(g):
    har(g, 'En jacka är nedsatt i två steg.')
    return enkel([li('Rabatterna ger förändringsfaktorerna 0,75 och 0,80',
                     p('Först 25 % rabatt, sedan 20 % extra på det nedsatta priset.')),
                  li('Multiplicera det ordinarie priset med båda faktorerna',
                     al(r'800\cdot0{,}75\cdot0{,}80', r'=600\cdot0{,}80=480\ \text{kr}'))], '480 kr')


def u_3_646(g):
    har(g, 'Tidslinjen visar hur priset på en vara förändrades.')
    return enkel([li('Läs av förändringsfaktorerna i tidslinjen', p('+8 %, +5 % och −10 % ger faktorerna 1,08, 1,05 '
                                                                     'och 0,90.')),
                  li('Multiplicera startpriset med alla tre faktorerna',
                     al(r'2\,000\cdot1{,}08\cdot1{,}05\cdot0{,}90', r'=2\,041{,}20\ \text{kr}'))], '2 041,20 kr')


def u_3_647(g):
    har(g, 'Ett sparkonto växer med 4 % per år.')
    return enkel([li('Saldot multipliceras med 1,04 varje år', p('Startvärdet 10 000 kr står i figuren.'),
                     mt(r'10\,000\cdot1{,}04^6\approx12\,653\ \text{kr}'))], 'ungefär 12 653 kr')


def u_3_648(g):
    har(g, 'Tre butiker har olika erbjudanden på samma tröja.')
    return enkel([li('A: Köp tre, betala för två', p(r'Du betalar för två av tre tröjor, alltså \(\frac23\approx0{,}667\) '
                                                     r'av priset.')),
                  li('B: 30 % rabatt', p('Du betalar 70 % av priset, alltså faktorn 0,70.')),
                  li('C: 20 % rabatt och 10 % extra', mt(r'0{,}80\cdot0{,}90=0{,}72'),
                     p('Du betalar 72 % av priset, inte 70 %, eftersom den extra rabatten räknas på det sänkta '
                       'priset.')),
                  li('Jämför faktorerna', p('0,667 är minst, så A ger lägst pris per tröja.'))],
                 'Erbjudande A ger lägst pris per tröja.')


def u_3_649(g):
    har(g, 'En skuld på 5 000 kr växer med 2 % per månad')
    nara(5000 * 1.02 ** 12, 6341.21, 0.01)
    return enkel([li('Ett år är 12 månader, så faktorn 1,02 används 12 gånger',
                     mt(r'5\,000\cdot1{,}02^{12}\approx6\,341\ \text{kr}'),
                     p('Skulden ökar med ungefär 27 %, alltså mer än 12 · 2 = 24 %.'))], 'ungefär 6 341 kr')


def u_3_651(g):
    har(g, 'En vara sänks först med 15 % och höjs sedan med 10 %.')
    return enkel([li('Den totala förändringsfaktorn', mt(r'0{,}85\cdot1{,}10=0{,}935')),
                  li(r'Priset från början, \(x\), gånger 0,935 är 935 kr',
                     al(r'0{,}935\cdot x=935', r'x=\frac{935}{0{,}935}=1\,000\ \text{kr}'))], '1 000 kr',
                 r'Vilken total förändringsfaktor ger de två förändringarna? Ställ upp en ekvation med priset \(x\) '
                 r'från början.',
                 'Priset på en dammsugare sänks först med 15 % och höjs sedan med 10 %. Nu kostar den 935 kr. Vad '
                 'kostade den från början?')


def u_3_652(g):
    har(g, 'Antalet invånare i en by minskar med 3 % per år.')
    return enkel([li('Antalet multipliceras med 0,97 varje år', p('Startvärdet 4 500 står i figuren.'),
                     mt(r'4\,500\cdot0{,}97^5\approx3\,864'))], 'ungefär 3 864 invånare',
                 'En minskning med 3 % ger förändringsfaktorn 0,97. Hur många gånger används den?')


def u_3_653(g):
    har(g, 'Tabellen visar hur ett belopp växer med 7 % per år.')
    nara(1.07 ** 10, 1.96715, 1e-5)
    nara(1.07 ** 11, 2.10485, 1e-5)
    return enkel([li('Fördubblat betyder minst 2 000 kr', p('Startbeloppet är 1 000 kr.')),
                  li('Läs av i tabellen', p('Efter 10 år är beloppet 1 967 kr, alltså inte fördubblat. Efter 11 år är '
                                            'det 2 105 kr.')),
                  li('Kontroll med förändringsfaktorn', al(r'1{,}07^{10}\approx1{,}967', r'1{,}07^{11}\approx2{,}105'))],
                 'Efter 11 år')


def u_3_655(g):
    har(g, 'Totalt har värdet ökat med 17 %.')
    return enkel([li('Skriv förändringarna som förändringsfaktorer',
                     p(r'Den första faktorn är \(q=1+\frac{p}{100}\), den andra 0,90 och den totala 1,17.')),
                  li(r'Lös ut \(q\)', al(r'q\cdot0{,}90=1{,}17', r'q=\frac{1{,}17}{0{,}90}=1{,}30')),
                  li('Tolka och kontrollera', p('1,30 betyder en ökning med 30 %. Kontroll: 1,30 · 0,90 = 1,17.'))],
                 r'\(p=30\)', None,
                 r'Antalet sålda biljetter till en teater ökar ett år med \(p\) % och minskar året därpå med 10 %. '
                 r'Totalt har antalet ökat med 17 %. Bestäm \(p\).')


# ================================================================== problemlösning (nivå 3–5)
def u_3_63(g):
    har(g, 'En befolkning ökar från 820 miljoner till 1,64 miljarder på 130 år.')
    nara(2 ** (1 / 130), 1.0053461, 1e-7)
    return enkel([li('Den totala förändringsfaktorn (1,64 miljarder = 1 640 miljoner)', mt(r'\frac{1\,640}{820}=2')),
                  li(r'Samma faktor \(q\) varje år i 130 år', al(r'q^{130}=2', r'q=2^{1/130}\approx1{,}005346')),
                  li('Tolka faktorn', p('1,005346 betyder en ökning med ungefär 0,535 % per år.'))],
                 'ungefär 0,535 % per år')


def u_3_61(g):
    har(g, 'Efter de tre förändringarna är värdet totalt 15,2 % större än från början.')
    nara(1.2 ** 2 * 0.8, 1.152)
    r = -0.6 + 1.12 ** 0.5  # andra roten: (r − 0,2)(r² + 1,2r − 0,76) = 0
    nara((1 + r) ** 2 * (1 - r), 1.152, 1e-6)
    return enkel([li(r'Skriv \(p\) % som decimaltalet \(r=\frac{p}{100}\)',
                     p(r'Två ökningar och en minskning ger den totala faktorn \((1+r)^2(1-r)\).')),
                  li('Den totala faktorn är 1,152', mt(r'(1+r)^2(1-r)=1{,}152')),
                  li('Lös ekvationen grafiskt med ett digitalt verktyg',
                     p(r'Rita \(y=(1+x)^2(1-x)\) och \(y=1{,}152\). För \(0\le x\le1\) skär graferna varandra där '
                       r'\(x=0{,}2\) och \(x\approx0{,}458\).')),
                  li('Tolka och kontrollera', p(r'\(p=20\) eller \(p\approx45{,}8\). Kontroll: '
                                                r'\(1{,}2^2\cdot0{,}8=1{,}152\).')),
                  li('Varför det finns två lösningar',
                     p(r'Den totala faktorn växer först med \(p\) och avtar sedan (den är störst, ungefär 1,185, när '
                       r'\(p\approx33\)). Den vågräta linjen \(y=1{,}152\) skär därför grafen två gånger.'))],
                 r'\(p=20\) eller \(p\approx45{,}8\)')


def graf_3_160():
    Pl = Plot(0, 0.34, 1.296, 1.326, W=380, H=270, ml=54).axlar(xt=(0.1, 0.2, 0.3), yt=(1.30, 1.31, 1.32),
                                                                 xlabel='r')
    Pl.streck(0, 1.32, 0.34, 1.32, ROD, 1.8, '7 5')
    Pl.kurva(lambda r: (1 + r) * (1.3 - r), 0, 0.3)
    Pl.punkt(0.1, 1.32, '(0,1; 1,32)', -6, 22, anchor='end')
    Pl.punkt(0.2, 1.32, '(0,2; 1,32)', 6, 22)
    Pl.text(0.335, 1.3225, 'y = 1,32', ROD, 14, 'end')
    return Pl.svg('Grafen till y = (1 + r)(1,3 − r) för r mellan 0 och 0,3, en flack nedåtvänd parabel, och den '
                  'vågräta linjen y = 1,32. De skär varandra där r = 0,1 och r = 0,2.')


def u_3_160(g):
    har(g, 'Det är känt att \\(p+q=30\\) procentenheter')
    for r in (Fr(1, 10), Fr(2, 10)):
        lika((1 + r) * (1 + Fr(3, 10) - r), Fr(132, 100))
    return enkel([li(r'Skriv procentsatserna som decimaltal \(r\) och \(s\)',
                     p(r'\(r+s=0{,}30\), så \(s=0{,}30-r\). Den totala faktorn är 1,32:'),
                     al(r'(1+r)(1+s)=1{,}32', r'(1+r)(1{,}3-r)=1{,}32')),
                  li(r'Rita \(y=(1+r)(1{,}3-r)\) och linjen \(y=1{,}32\)', graf_3_160(),
                     p(r'Graferna skär varandra där \(r=0{,}1\) och \(r=0{,}2\).')),
                  li('Alternativ: pq-formeln',
                     p(r'Multiplicera ut och flytta över: \(1{,}3+0{,}3r-r^2=1{,}32\) ger normalformen'),
                     al(r'r^2-0{,}3r+0{,}02=0', r'r=0{,}15\pm\sqrt{0{,}15^2-0{,}02}', r'r=0{,}15\pm0{,}05')),
                  li('Tolka och kontrollera', p(r'Är \(r=0{,}1\) blir \(s=0{,}2\), och tvärtom. Kontroll: '
                                                r'\(1{,}10\cdot1{,}20=1{,}32\).'))],
                 'Ökningarna är 10 % och 20 %, i valfri ordning.')


def u_3_166(g):
    har(g, 'Ett kantmönster börjar som en liksidig triangel med omkrets 12.')
    assert 12 * Fr(4, 3) ** 7 < 100 < 12 * Fr(4, 3) ** 8
    return enkel([li('Varje sträcka ersätts av fyra sträckor som är en tredjedel så långa', mt(r'4\cdot\frac13=\frac43'),
                     p(r'Omkretsen multipliceras alltså med \(\frac43\) i varje steg.')),
                  li('a) Omkretsen efter ett och två steg', al(r'12\cdot\frac43=16', r'16\cdot\frac43=\frac{64}{3}\approx21{,}3')),
                  li(r'b) Förändringsfaktorn per steg är \(\frac43\)', p('Omkretsen ökar med en tredjedel, ungefär 33 %, '
                                                                         'i varje steg.')),
                  li(r'c) Samma faktor \(n\) gånger', mt(r'O_n=12\cdot\left(\frac43\right)^n')),
                  li('d) Pröva värden på n', al(r'12\cdot\left(\frac43\right)^7\approx89{,}9',
                                                r'12\cdot\left(\frac43\right)^8\approx119{,}9'),
                     p('Omkretsen är större än 100 första gången efter 8 steg.'))],
                 r'a) 16 och \(\frac{64}{3}\) b) \(\frac43\) c) \(O_n=12\cdot\left(\frac43\right)^n\) d) \(n=8\)')


def u_3_191(g):
    har(g, 'Efter tre års minskning med 8 % per år är ett värde 38 934,40.')
    lika(50000 * Fr(92, 100) ** 3, Fr(3893440, 100))
    return enkel([li('En minskning med 8 % ger förändringsfaktorn 0,92', mt(r'1-0{,}08=0{,}92')),
                  li(r'Efter tre år har värdet \(V\) från början multiplicerats med \(0{,}92^3\)',
                     mt(r'V\cdot0{,}92^3=38\,934{,}40')),
                  li(r'Dela båda leden med \(0{,}92^3=0{,}778688\)',
                     al(r'V=\frac{38\,934{,}40}{0{,}778688}', r'=50\,000\ \text{kr}')),
                  li('Kontroll', p('50 000 · 0,92³ = 38 934,40 kr.'))], '50 000 kr', None,
                 'I ett företags bokföring minskar värdet av en maskin med 8 % per år. Efter tre år är maskinens '
                 'bokförda värde 38 934,40 kr. Vad var maskinen värd från början?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
