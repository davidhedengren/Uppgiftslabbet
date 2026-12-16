r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `ranta` (Ränta, 51 uppgifter).

Brister:
- Mallfacit utan rubriker för uppgiften: ”Ränta: räntan = räntesats · kapital” (10 uppgifter), ”Räntan läggs till
  kapitalet varje år. Multiplicera med årets förändringsfaktor n gånger.” (7), ”Samma förändring n gånger” (2),
  ”Förändringsfaktor: 1 + p …”, ”Nytt värde: …”. 3.522–3.524 hade trasiga potenser (”20 000 · 1,04 3”), 3.526 och
  3.672 saknade punkt mellan rubrik och text, och 3.88 hade fel decimaler i lösningen (8 908,2656 i stället för
  8 908,2664).
- 3.186 hade en trasig formel i uppgiftstexten: \frac{100}{4}{,}2 visades som 100/4 följt av ”,2”.
- 3.83 beskrev inte kontona på papper (”Vilket konto ger störst ränta …?”); räntesatserna fanns bara i alternativen.
  Den var dessutom samma uppgift som 3.255. Nu frågar den hur många kronor mer ränta det bättre kontot ger (24 kr).
- Kloner med samma text och ledtråd: 3.514–3.516 (”Du sätter in … Hur mycket ränta får du efter ett år?”), 3.518–3.521
  (”… sätts in på ett konto med räntan p % per år. Räntan läggs till …”) och 3.522–3.524. De har egna sammanhang.
- 3.522–3.524 hade avrundade svar (2 497 för 2 497,28), så att ett exakt svar underkändes. Nu exakta värden.
- Delkorten i 3.40, 3.88 och 3.127 började med olika inledningar; nu samma inledning i alla delar.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-ranta-2026-12-16.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'ranta'


# ================================================================== ränta under ett år (nivå 1–2)
def u_3_81(g):
    har(g, 'Du sätter in 5 000 kr på ett konto med 4 % ränta.')
    return enkel([li('Räntan är 4 % av beloppet på kontot', mt(r'0{,}04\cdot5\,000=200'))], '200 kr',
                 'Skriv 4 % i decimalform.')


def u_3_85(g):
    har(g, 'Ett sparkapital på 18 000 kr får 3 % ränta under ett år.')
    return enkel([li('Räntan för ett år är 3 % av 18 000 kr', mt(r'0{,}03\cdot18\,000=540'))], '540 kr',
                 'Hur mycket är 1 % av 18 000 kr?',
                 'Mormor har 18 000 kr på ett sparkonto med 3 % ränta per år. Hur många kronor ränta får hon första '
                 'året?')


def u_3_514(g):
    har(g, 'Du sätter in 12 000 kr på ett konto med räntan 2,5 % per år.')
    return enkel([li('Räntan är 2,5 % av de 12 000 kr som står på kontot', mt(r'0{,}025\cdot12\,000=300'))],
                 '300 kr', 'Vilket decimaltal är 2,5 %?',
                 'Lisa sparar till körkortet och har 12 000 kr på ett sparkonto. Räntan är 2,5 % per år. Hur mycket '
                 'ränta får hon första året?')


def u_3_515(g):
    har(g, 'Du sätter in 8000 kr på ett konto med räntan 1,75 % per år.')
    return enkel([li('1,75 % i decimalform är 0,0175', mt(r'0{,}0175\cdot8\,000=140'))], '140 kr',
                 'Flytta decimalkommat två steg åt vänster i 1,75.',
                 'En schackklubb har 8 000 kr i kassan på ett konto med räntan 1,75 % per år. Hur mycket ränta får '
                 'klubben efter ett år?')


def u_3_516(g):
    har(g, 'Du sätter in 45 000 kr på ett konto med räntan 3,2 % per år.')
    return enkel([li('Räntan för ett år är 3,2 % av 45 000 kr', mt(r'0{,}032\cdot45\,000=1\,440'))], '1 440 kr',
                 'Vilken andel av beloppet är räntan?',
                 'Arvid sätter in ett arv på 45 000 kr på ett konto med fast ränta, 3,2 % per år. Hur många kronor '
                 'ränta får han efter ett år?')


def u_3_671(g):
    har(g, 'Ett utdrag från ett sparkonto.')
    return enkel([li('Läs av utdraget', p('Saldot är 15 000 kr och räntesatsen 2,4 % per år.')),
                  li('Räntan är 2,4 % av saldot', mt(r'0{,}024\cdot15\,000=360'))], '360 kr',
                 'Vilka två uppgifter i utdraget behövs? Skriv 2,4 % i decimalform.')


def u_3_87(g):
    har(g, '20 000 kr står på ett konto med 2 % ränta.')
    return enkel([li('Saldot efter första året', mt(r'20\,000\cdot1{,}02=20\,400')),
                  li('Andra årets ränta räknas på 20 400 kr', mt(r'0{,}02\cdot20\,400=408'),
                     p('Räntan blir 8 kr större än första årets 400 kr, eftersom den räknas på ett större belopp.'))],
                 '408 kr', 'Hur mycket står på kontot när det andra året börjar?')


def u_3_112(g):
    har(g, 'Ett amorteringsfritt lån är 900 000 kr och årsräntan 4,0 %.')
    return enkel([li('Räntan för ett helt år', mt(r'0{,}040\cdot900\,000=36\,000')),
                  li('Fördela årsräntan på tolv månader', mt(r'\frac{36\,000}{12}=3\,000'),
                     p('Lånet amorteras inte, så skulden och räntan är lika stora varje månad.'))], '3 000 kr per månad',
                 'Räkna först räntan för ett helt år.')


def u_3_676(g):
    har(g, 'Ett bolån på 300 000 kr har årsräntan 4,2 %.')
    return enkel([li('Räntan för ett år är 4,2 % av skulden', mt(r'0{,}042\cdot300\,000=12\,600')),
                  li('Ett år har tolv månader', mt(r'\frac{12\,600}{12}=1\,050'))], '1 050 kr per månad',
                 'Hur stor är räntan för ett helt år?')


# ================================================================== räntesats och förändringsfaktor (nivå 1–2)
def u_3_08(g):
    har(g, 'Ett kapital på 10 000 kr har vuxit till 10 500 kr efter ett år.')
    return enkel([li('Räntan i kronor är ökningen', mt(r'10\,500-10\,000=500')),
                  li('Räntesatsen är räntan i procent av startkapitalet', mt(r'\frac{500}{10\,000}=0{,}05=5\ \%'))],
                 '5 %')


def u_3_89(g):
    har(g, 'Efter det första året får du 384 kr i ränta.')
    return enkel([li('Räntesats = ränta / kapital', mt(r'\frac{384}{12\,000}=0{,}032')),
                  li('Skriv decimaltalet i procent', mt(r'0{,}032=3{,}2\ \%'), p('Kontroll: 0,032 · 12 000 = 384.'))],
                 '3,2 %')


def u_3_672(g):
    har(g, 'Diagrammet visar saldot på ett konto vid start och efter ett år.')
    return enkel([li('Räntan är ökningen i diagrammet', mt(r'20\,700-20\,000=700')),
                  li('Räntesats = ränta / startbelopp', mt(r'\frac{700}{20\,000}=0{,}035=3{,}5\ \%'))], '3,5 %')


def u_3_517(g):
    har(g, 'Vilken förändringsfaktor används för ett sparkonto med räntan 3,2 % per år?')
    return enkel([li('Saldot ökar varje år med 3,2 %', p('Efter ett år finns 100 % + 3,2 % = 103,2 % av saldot.'),
                     mt(r'1+0{,}032=1{,}032'))], '1,032', 'Hur många procent av saldot finns efter ett år?')


def u_3_680(g):
    har(g, 'Förändringsfaktorn för ett sparkonto är 1,045.')
    return enkel([li('Det som ligger över 1 är räntan', mt(r'1{,}045-1=0{,}045=4{,}5\ \%'))], '4,5 %',
                 'Förändringsfaktorn 1 betyder att saldot är oförändrat. Hur mycket över 1 ligger 1,045?')


def u_3_679(g):
    har(g, 'Efter ett år med 2,5 % ränta finns 8 200 kr på ett konto.')
    return enkel([li('Det insatta beloppet gånger 1,025 blev 8 200 kr', mt(r'x\cdot1{,}025=8\,200')),
                  li('Dela med förändringsfaktorn', mt(r'x=\frac{8\,200}{1{,}025}=8\,000'),
                     p('Kontroll: 2,5 % av 8 000 kr är 200 kr, och 8 000 + 200 = 8 200.'))], '8 000 kr',
                 'Vilket belopp gånger 1,025 blir 8 200 kr?')


def u_3_525(g):
    har(g, 'Varför får du mer ränta år 2 än år 1?')
    return enkel([li('Räntan år 1 läggs till på kontot', mt(r'0{,}05\cdot10\,000=500'),
                     p('År 2 står det 10 500 kr på kontot.')),
                  li('Räntan år 2 räknas på det större beloppet', mt(r'0{,}05\cdot10\,500=525'),
                     p('Räntesatsen är densamma, men räntan räknas också på förra årets ränta.'))],
                 'Räntan år 2 beräknas även på räntan från år 1.', 'Hur mycket står på kontot när år 2 börjar?')


# ================================================================== ränta på ränta (nivå 2)
def u_3_203(g):
    har(g, '10 000 kr växer med 2,5 % ränta per år.')
    return enkel([li('Varje år multipliceras saldot med 1,025', p('Efter fem år har faktorn använts fem gånger.'),
                     mt(r'10\,000\cdot1{,}025^5\approx11\,314{,}08'))], 'Cirka 11 314 kr',
                 'Hur många gånger ska faktorn 1,025 användas på fem år?')


def u_3_217(g):
    har(g, '8 000 kr sätts in på ett konto med 3 % årlig ränta.')
    return enkel([li('Två år ger faktorn 1,03 två gånger', mt(r'8\,000\cdot1{,}03^2=8\,487{,}20'),
                     p('Andra årets ränta, 247,20 kr, är större än första årets 240 kr.'))], '8 487,20 kr ≈ 8 487 kr',
                 'Vilken förändringsfaktor hör till 3 % ränta?')


def u_3_223(g):
    har(g, '7 500 kr står på ett konto med 1,8 % årlig ränta.')
    return enkel([li('Förändringsfaktorn för ett år är 1,018', mt(r'7\,500\cdot1{,}018^2\approx7\,772{,}43'))],
                 'Cirka 7 772 kr', 'Hur många gånger ska faktorn 1,018 användas?')


def u_3_518(g):
    har(g, '10 000 kr sätts in på ett konto med räntan 3 % per år.')
    return enkel([li('Saldot multipliceras med 1,03 varje år', mt(r'10\,000\cdot1{,}03^5\approx11\,592{,}74'))],
                 'Cirka 11 593 kr', 'Vilken förändringsfaktor används varje år, och hur många gånger?',
                 'När Noah föds sätter hans föräldrar in 10 000 kr på ett barnsparkonto med räntan 3 % per år. Räntan '
                 'läggs till kapitalet varje år. Hur mycket finns på kontot när Noah fyller fem år?')


def u_3_519(g):
    har(g, '25 000 kr sätts in på ett konto med räntan 2 % per år.')
    return enkel([li('Tio år med 2 % ränta ger faktorn 1,02 tio gånger', mt(r'1{,}02^{10}\approx1{,}219')),
                  li('Multiplicera insättningen med faktorn', mt(r'25\,000\cdot1{,}02^{10}\approx30\,474{,}86'),
                     p('Ökningen är cirka 22 %, mer än 10 · 2 % = 20 %, eftersom räntan ger ränta.'))],
                 'Cirka 30 475 kr', 'Skriv saldot som insättningen gånger en potens.',
                 'En idrottsförening sätter in 25 000 kr från ett lotteri på ett konto med räntan 2 % per år. Pengarna '
                 'ska användas till ett nytt klubbhus om tio år. Hur mycket finns då på kontot?')


def u_3_520(g):
    har(g, '4000 kr sätts in på ett konto med räntan 4,5 % per år.')
    return enkel([li('Tre år med faktorn 1,045', mt(r'4\,000\cdot1{,}045^3\approx4\,564{,}66'))], 'Cirka 4 565 kr',
                 'Vilken förändringsfaktor motsvarar 4,5 % ränta?',
                 'Sam sätter in 4 000 kr av sin sommarlön på ett konto med räntan 4,5 % per år. Hur mycket finns på '
                 'kontot efter tre år, om Sam inte tar ut något?')


def u_3_521(g):
    har(g, '60 000 kr sätts in på ett konto med räntan 1,5 % per år.')
    return enkel([li('Åtta år med faktorn 1,015', mt(r'60\,000\cdot1{,}015^8\approx67\,589{,}56'))],
                 'Cirka 67 590 kr', 'Hur många gånger ska faktorn användas?',
                 'Ett litet företag placerar 60 000 kr på ett konto med räntan 1,5 % per år. Räntan läggs till '
                 'kapitalet varje år. Hur mycket finns på kontot efter åtta år?', rättSvar=60000 * 1.015 ** 8)


def u_3_673(g):
    har(g, 'Tabellen visar ett konto med ränta på ränta.')
    return enkel([li('Förändringsfaktorn mellan två år', mt(r'\frac{10\,400}{10\,000}=1{,}04'),
                     p('Kontroll: 10 400 · 1,04 = 10 816, så räntan är 4 % varje år.')),
                  li('Saldot efter år 3', mt(r'10\,816\cdot1{,}04=11\,248{,}64'))], '11 248,64 kr',
                 'Med vilken faktor ändras saldot från ett år till nästa?')


def u_3_674(g):
    har(g, '8 000 kr sätts in på ett konto med 5 % ränta per år.')
    return enkel([li('Tio år med faktorn 1,05', mt(r'8\,000\cdot1{,}05^{10}\approx13\,031{,}16'),
                     p('Det stämmer med grafen, som är strax över 13 000 kr vid 10 år.'))], 'Cirka 13 031 kr',
                 'Grafen ger en uppskattning. Beräkna med förändringsfaktorn.')


def u_3_675(g):
    har(g, 'Graferna visar saldot på två konton som startar med samma belopp.')
    return enkel([li('Ränta på ränta ger allt större ökning i kronor',
                     p('Räntan räknas varje år på ett saldo som redan har vuxit. Därför böjer grafen uppåt.')),
                  li('Jämför graferna', p('A är en rät linje: saldot ökar lika många kronor varje år. B böjer uppåt.'))],
                 'B', 'Ökar saldot lika många kronor varje år, eller allt fler?')


def u_3_39(g):
    har(g, 'Efter tre år med 5,5 % årlig ränta finns 16 439,38 kr på ett konto.')
    return enkel([li('Startkapitalet har multiplicerats med 1,055 tre gånger', mt(r'K\cdot1{,}055^3=16\,439{,}38')),
                  li('Dela med 1,055³', mt(r'K=\frac{16\,439{,}38}{1{,}055^3}\approx14\,000'),
                     p('Kontroll: 14 000 · 1,055³ ≈ 16 439,38.'))], '14 000 kr',
                 'Vilket startkapital gånger 1,055³ blir 16 439,38 kr?')


def u_3_522(g):
    har(g, '20 000 kr sätts in till räntan 4 % per år.')
    return enkel([li('Saldot efter tre år', mt(r'20\,000\cdot1{,}04^3=22\,497{,}28')),
                  li('Räntan är det som tillkommit', mt(r'22\,497{,}28-20\,000=2\,497{,}28'),
                     p('Det är mer än 3 · 800 = 2 400 kr, eftersom räntan också ger ränta.'))], '2 497,28 kr',
                 'Räkna först ut saldot efter tre år.',
                 'Elsa sätter in 20 000 kr på ett konto med räntan 4 % per år. Hur mycket ränta har hon fått '
                 'sammanlagt efter tre år?', rättSvar=20000 * 1.04 ** 3 - 20000)


def u_3_523(g):
    har(g, '7500 kr sätts in till räntan 2 % per år.')
    return enkel([li('Saldot efter sex år', mt(r'7\,500\cdot1{,}02^6\approx8\,446{,}22')),
                  li('Dra bort insättningen', mt(r'8\,446{,}22-7\,500=946{,}22'))], 'Cirka 946 kr',
                 'Hur mycket finns på kontot efter sex år?',
                 'Omar har 7 500 kr på ett konto med räntan 2 % per år. Hur mycket ränta har pengarna gett sammanlagt '
                 'efter sex år?', rättSvar=7500 * 1.02 ** 6 - 7500)


def u_3_524(g):
    har(g, '150 000 kr sätts in till räntan 3,5 % per år.')
    return enkel([li('Saldot efter fyra år', mt(r'150\,000\cdot1{,}035^4\approx172\,128{,}45')),
                  li('Räntan är skillnaden mot insättningen', mt(r'172\,128{,}45-150\,000=22\,128{,}45'))],
                 'Cirka 22 128 kr', 'Börja med saldot efter fyra år.',
                 'En familj säljer sin sommarstuga och sätter in 150 000 kr på ett konto med räntan 3,5 % per år. Hur '
                 'mycket ränta har pengarna gett sammanlagt efter fyra år?', rättSvar=150000 * 1.035 ** 4 - 150000)


def u_3_681(g):
    har(g, 'Du sätter in 10 000 kr på ett konto i början av år 1')
    return enkel([li('Den första insättningen får ränta i två år', mt(r'10\,000\cdot1{,}03^2=10\,609')),
                  li('Den andra insättningen får ränta i ett år', mt(r'10\,000\cdot1{,}03=10\,300')),
                  li('Lägg ihop', mt(r'10\,609+10\,300=20\,909'))], '20 909 kr',
                 'Räkna med varje insättning för sig. Hur många år får var och en ränta?')


# ================================================================== flera delar
def u_3_40(g):
    har(g, 'Du sätter in 12 000 kr på ett sparkonto med 2,4 % ränta per år.')
    intro = ('Du sätter in 12 000 kr på ett sparkonto med 2,4 % ränta per år. Räntan läggs till kapitalet varje år. '
             'Inga andra insättningar eller uttag görs.')
    a = [li('Saldot ökar med 2,4 % varje år', mt(r'1+0{,}024=1{,}024'))]
    b = [li('Saldot multipliceras med 1,024 en gång per år', mt(r'12\,000\cdot1{,}024^5'))]
    c = [li('Beräkna uttrycket', mt(r'12\,000\cdot1{,}024^5\approx13\,510{,}80'),
            p('Kontroll: utan ränta på ränta hade räntan blivit 5 · 288 = 1 440 kr. Nu är den 1 510,80 kr.'))]
    return flerdel([('Skriv förändringsfaktorn för ett år.', a, '1,024', 'Hur många procent av saldot finns efter ett år?',
                     ''),
                    ('Skriv ett uttryck för kapitalet efter 5 år.', b, r'\(12\,000\cdot1{,}024^5\) kr',
                     'Förändringsfaktorn är 1,024. Hur många gånger ska den användas?', ''),
                    ('Beräkna kapitalet efter 5 år.', c, '13 510,80 kr',
                     r'Uttrycket för kapitalet efter 5 år är \(12\,000\cdot1{,}024^5\).', '')],
                   intro=intro, ledtrad='Samma förändringsfaktor används en gång per år.')


def u_3_88(g):
    har(g, 'En hyra är 8 200 kr i månaden. Hyran höjs med 2,8 % varje år.')
    nara(8200 * 1.028 ** 3, 8908.2664064, 1e-6)
    intro = 'En hyra är 8 200 kr i månaden. Hyran höjs med 2,8 % varje år.'
    a = [li('En höjning med 2,8 %', mt(r'1+0{,}028=1{,}028'))]
    b = [li('Hyran höjs tre gånger', mt(r'8\,200\cdot1{,}028^3\approx8\,908{,}27'))]
    c = [li('Hyran efter tre år minus dagens hyra', mt(r'8\,908{,}27-8\,200=708{,}27'),
            p('Det är mer än 3 · 2,8 % · 8 200 = 688,80 kr, eftersom varje höjning räknas på den redan höjda hyran.'))]
    return flerdel([('Skriv förändringsfaktorn för ett år.', a, '1,028', 'Skriv 2,8 % i decimalform.', ''),
                    ('Vad blir hyran efter 3 år?', b, '8 908,27 kr', 'Hur många gånger används faktorn 1,028?', ''),
                    ('Hur mycket mer betalar man per månad efter 3 år jämfört med i dag?', c, '708,27 kr',
                     r'Hyran efter 3 år är \(8\,200\cdot1{,}028^3\) kr.', '')],
                   intro=intro, ledtrad='Samma höjning sker tre gånger.')


def u_3_127(g):
    har(g, 'Ett lån på 120 000 kr återbetalas med 1 350 kr per månad i 10 år.')
    intro = 'Ett lån på 120 000 kr betalas tillbaka med 1 350 kr per månad i 10 år.'
    a = [li('Tio år har 120 månader', mt(r'10\cdot12=120')),
         li('Alla betalningar tillsammans', mt(r'120\cdot1\,350=162\,000'))]
    b = [li('Det som betalas utöver lånet är ränta och avgifter', mt(r'162\,000-120\,000=42\,000'))]
    c = [li('Räntans andel av första betalningen', mt(r'\frac{780}{1\,350}\approx0{,}578=57{,}8\ \%'),
            p('I början är skulden stor, så en stor del av betalningen är ränta.'))]
    return flerdel([('Hur mycket betalas totalt?', a, '162 000 kr', 'Hur många månadsbetalningar blir det?', ''),
                    ('Hur mycket mer betalas än lånebeloppet?', b, '42 000 kr',
                     'Totalt betalas 162 000 kr. Jämför med lånet.', ''),
                    ('Första månadens ränta är 780 kr. Hur många procent av första betalningen är ränta?', c,
                     'Cirka 57,8 %', 'Vilken andel av 1 350 kr är 780 kr?', '')],
                   intro=intro, ledtrad='Tio år med en betalning varje månad. I c) jämför du räntan med hela betalningen.')


def u_3_186(g):
    har(g, 'Ett sparkonto har räntan 4,2 % per år')
    nara(15000 * 1.042 ** 16, 28971.75, 0.01)
    nara(15000 * 1.042 ** 17, 30188.57, 0.01)
    fel, ratt = r'\(\frac{100}{4}{,}2\approx24\)', r'\(\frac{100}{4{,}2}\approx24\)'
    a = [li('Varje år multipliceras kapitalet med 1,042', mt(r'K(n)=15\,000\cdot1{,}042^n'))]
    b = [li('Fördubblat betyder mer än 30 000 kr', p('Pröva antal år nära gränsen.')),
         li('Efter 16 år', mt(r'K(16)=15\,000\cdot1{,}042^{16}\approx28\,972'), p('Ännu inte fördubblat.')),
         li('Efter 17 år', mt(r'K(17)=15\,000\cdot1{,}042^{17}\approx30\,189'), p('Nu är kapitalet över 30 000 kr.'))]
    c = [li('Gissningen räknar med samma ränta i kronor varje år',
            p('4,2 % av 15 000 kr är 630 kr. 24 år · 630 kr ≈ 15 000 kr. Det gäller om räntan bara räknas på '
              'insättningen.')),
         li('Med ränta på ränta växer räntan i kronor',
            p('Räntan räknas varje år på ett kapital som har vuxit. Därför fördubblas kapitalet redan efter 17 år.'))]
    return flerdel([('', a, r'\(K(n)=15\,000\cdot1{,}042^n\)', 'Vilken förändringsfaktor hör till 4,2 % ränta?', ''),
                    ('', b, '17 år', r'Modellen är \(K(n)=15\,000\cdot1{,}042^n\). När blir \(K(n)\) större än '
                                    r'30 000?', ''),
                    ('', c, 'Gissningen glömmer att räntan också ger ränta.',
                     'Hur stor är räntan i kronor första året? Blir den lika stor varje år?', '')],
                   g=g, byt=[(fel, ratt)],
                   ledtrad='Modellen använder faktorn 1,042. Pröva olika antal år i b). Är räntan i kronor lika stor '
                           'varje år?')


# ================================================================== okänd räntesats och antal år (nivå 3–5)
def u_3_126(g):
    har(g, '10 000 kr växer till 11 255,09 kr på fyra år med samma ränta varje år.')
    nara((11255.09 / 10000) ** 0.25, 1.03, 1e-6)
    return enkel([li('Fyra år med samma förändringsfaktor \\(q\\)', mt(r'10\,000\cdot q^4=11\,255{,}09')),
                  li('Dela med 10 000 och dra fjärde roten', al(r'q^4=1{,}125509', r'q=\sqrt[4]{1{,}125509}\approx1{,}03')),
                  li('Faktorn 1,03 betyder 3 % ränta', p('Kontroll: 10 000 · 1,03⁴ ≈ 11 255,09.'))], '3 %',
                 'Skriv sambandet med en okänd faktor q. Vilken potens av q får du?')


def u_3_82(g):
    har(g, 'Ett kapital ökar med 5 % första året.')
    nara((1.21275 / 1.05) ** 0.5, 1.0747093, 1e-6)
    return enkel([li('Hela ökningen som förändringsfaktor', mt(r'1{,}05\cdot q\cdot q=1{,}21275')),
                  li('Dela med första årets faktor', mt(r'q^2=\frac{1{,}21275}{1{,}05}=1{,}155')),
                  li('Dra roten ur', mt(r'q=\sqrt{1{,}155}\approx1{,}0747'),
                     p('Faktorn 1,0747 betyder cirka 7,47 % ränta per år.'))], 'Cirka 7,47 %',
                 'De två sista åren har samma okända faktor q. Skriv hela ökningen som en produkt av faktorer.')


def u_3_80(g):
    har(g, '20 000 kr sätts in på ett konto.')
    lika(20000 * Fr(102, 100) + 5000, 25400)
    nara(27208.48 / 1.04, 26162, 1e-6)
    lika(Fr(26162, 25400), Fr(103, 100))
    return enkel([li('Saldot efter första året och insättningen', mt(r'20\,000\cdot1{,}02+5\,000=25\,400')),
                  li('Räkna baklänges genom tredje året', mt(r'\frac{27\,208{,}48}{1{,}04}=26\,162'),
                     p('Så mycket fanns efter andra året.')),
                  li('Andra årets förändringsfaktor', mt(r'\frac{26\,162}{25\,400}=1{,}03'),
                     p('Faktorn 1,03 betyder 3 % ränta.'))], '3 %',
                 'Följ pengarna år för år. Vad fanns på kontot när det andra året började, och när det slutade?')


def u_3_678(g):
    har(g, 'Efter hur många hela år har saldot för första gången passerat 32 000 kr?')
    return enkel([li('Saldot efter n år', mt(r'25\,000\cdot1{,}04^n')),
                  li('Pröva antal år nära gränsen', al(r'25\,000\cdot1{,}04^6\approx31\,633',
                                                       r'25\,000\cdot1{,}04^7\approx32\,898'),
                     p('Efter 6 år är saldot under 32 000 kr, efter 7 år över.'))], 'Efter 7 år',
                 'Skriv saldot efter n år och pröva olika n.')


# ================================================================== jämföra sparformer
def u_3_83(g):
    har(g, 'Vilket konto ger störst ränta första året på 8 000 kr?')
    lika(Fr(24, 1000) * 8000 - Fr(21, 1000) * 8000, 24)
    return enkel([li('Räntan på de två kontona', al(r'0{,}024\cdot8\,000=192', r'0{,}021\cdot8\,000=168')),
                  li('Skillnaden', mt(r'192-168=24'),
                     p('Snabbare: skillnaden i ränta är 0,3 procentenheter, och 0,003 · 8 000 = 24.'))], '24 kr',
                 'Räkna räntan i kronor på båda kontona.',
                 'Mira ska sätta in 8 000 kr och jämför två sparkonton. Det ena ger 2,4 % ränta per år och det andra '
                 '2,1 %. Hur många kronor mer ränta ger det bättre kontot första året?',
                 svarstyp='numeriskt', alternativ=None, rättSvar=24, svarEnhet='kr', svarFormat='numeriskt',
                 traningsniva=2)


def u_3_255(g):
    har(g, 'Konto A ger 2,0 % ränta och konto B 2,4 %.')
    return enkel([li('Samma belopp och inga avgifter',
                     p('Då är det bara räntesatsen som skiljer. Med beloppet 1 000 kr ger A 20 kr och B 24 kr i ränta.'))],
                 'Konto B', 'Vad är det enda som skiljer kontona åt?')


def u_3_256(g):
    har(g, 'Du sparar 10 000 kr i ett år.')
    return enkel([li('Saldot på konto A', mt(r'10\,000\cdot1{,}03=10\,300')),
                  li('Saldot på konto B efter avgiften', mt(r'10\,000\cdot1{,}035-100=10\,250')),
                  li('Jämför', p('Den högre räntan på B ger 50 kr mer, men avgiften är 100 kr.'))], 'Konto A',
                 'Räkna saldot på båda kontona. Glöm inte avgiften på B.')


def u_3_258(g):
    har(g, 'Konto A har 1,8 % ränta och konto B har 1,6 % ränta.')
    return enkel([li('Saldot på konto A efter avgiften', mt(r'2\,000\cdot1{,}018-50=1\,986')),
                  li('Saldot på konto B', mt(r'2\,000\cdot1{,}016=2\,032'),
                     p('På A är saldot till och med lägre än insättningen, eftersom avgiften är större än räntan.'))],
                 'Konto B', 'Hur många kronor ränta ger A? Är räntan större än avgiften?')


def u_3_677(g):
    har(g, 'Du ska spara 10 000 kr i ett år och jämför två konton.')
    return enkel([li('Räntan på konto A', mt(r'0{,}031\cdot10\,000=310')),
                  li('Räntan på konto B minus avgiften', mt(r'0{,}036\cdot10\,000-60=300'))], 'Konto A',
                 'Räkna vad varje konto ger i kronor. Dra av avgiften på B.')


def u_3_259(g):
    har(g, 'Två konton har samma ränta.')
    return enkel([li('Räkna antalet år med ränta',
                     p('Pengarna på A står inne i två år, pengarna på B bara i ett år. Båda börjar med 5 000 kr.'))],
                 'Konto A', 'Hur länge hinner pengarna på varje konto få ränta?')


def u_3_257(g):
    har(g, 'Ett sparkonto ger 4 % årlig ränta.')
    return enkel([li('Årsräntan 4 %', mt(r'q=1{,}04')),
                  li('Två halvår med 2 %', mt(r'1{,}02\cdot1{,}02=1{,}0404'),
                     p('Andra halvåret ger ränta även på första halvårets ränta.'))], '2 % per halvår',
                 'Jämför faktorn 1,04 med två halvårsfaktorer.')


def u_3_526(g):
    har(g, 'Två konton har samma positiva räntesats.')
    return enkel([li('Samma räntesats ger samma förändringsfaktor', p('Kalla räntan \\(r\\) i decimalform.'),
                     al(r'A=5\,000(1+r)^{10}', r'B=10\,000(1+r)^{10}')),
                  li('B började med dubbelt så mycket',
                     p('Båda beloppen multipliceras med samma faktor, så B är dubbelt så stort även efter tio år. '
                       'Skillnaden i kronor växer, men kvoten är kvar.'))],
                 'B har dubbelt så mycket som A.', 'Skriv båda beloppen efter tio år med samma faktor.')


def u_3_84(g):
    har(g, 'Konto A ger 2,5 % ränta utan avgift.')
    nara(120 / 0.007, 17142.857, 1e-3)
    return enkel([li(r'Saldot efter ett år med startkapitalet \(K\)', al(r'A:\ 1{,}025K', r'B:\ 1{,}032K-120')),
                  li('B ska ge mer än A', al(r'1{,}032K-120>1{,}025K', r'0{,}007K>120', r'K>17\,142{,}9')),
                  li('Minsta hela antalet kronor', p('17 142 kr räcker inte, eftersom 17 142 < 17 142,9.'))], '17 143 kr',
                 r'Skriv saldot efter ett år för båda kontona med startkapitalet \(K\).')


def u_3_86(g):
    har(g, 'Två femåriga sparkonton jämförs.')
    a, b = 1.03 ** 5, 1.045 ** 2 * 1.022 ** 3
    nara(300 * b / (b - a), 54456.30, 0.01)
    return enkel([li(r'Saldot efter fem år med startkapitalet \(K\)',
                     al(r'A:\ K\cdot1{,}03^5\approx1{,}159274K', r'B:\ (K-300)\cdot1{,}045^2\cdot1{,}022^3',
                        r'\quad\approx1{,}165696(K-300)')),
                  li('B ska ge mer än A', al(r'1{,}165696(K-300)>1{,}159274K', r'1{,}165696K-349{,}71>1{,}159274K',
                                             r'0{,}006422K>349{,}71')),
                  li(r'Dela med 0,006422', mt(r'K>54\,456'),
                     p('Räkna med alla decimaler i faktorerna: små avrundningar ändrar gränsen mycket.'))],
                 r'Konto B ger mer när startkapitalet är större än cirka 54 456 kr.')


def u_3_111(g):
    har(g, 'Två sparformer erbjuds för en insättning på 20 000 kr')
    nara(20000 * 1.035 ** 8, 26336.18, 0.01)
    return enkel([li('Alternativ A: ränta på ränta i åtta år', mt(r'20\,000\cdot1{,}035^8\approx26\,336')),
                  li('Alternativ B: en ökning med 30 %', mt(r'20\,000\cdot1{,}30=26\,000')),
                  li('Jämför', mt(r'26\,336-26\,000=336'),
                     p('A ger en total ökning på cirka 31,7 %. Det är mer än 8 · 3,5 % = 28 %, eftersom räntan '
                       'ger ränta.'))], 'Alternativ A ger mest, cirka 336 kr mer.')


def u_3_542(g):
    har(g, 'Du sätter in 50 000 kr i 5 år.')
    return enkel([li('Bank A: fem år med faktorn 1,036', mt(r'50\,000\cdot1{,}036^5\approx59\,672')),
                  li('Bank B: 60 månader med faktorn 1,003', mt(r'50\,000\cdot1{,}003^{60}\approx59\,845')),
                  li('Skillnaden', mt(r'59\,845-59\,672=173'),
                     p(r'Båda motsvarar 12 · 0,3 % = 3,6 % per år räknat enkelt. I bank B ger räntan ränta varje '
                       r'månad, så räntan blir i själva verket \(1{,}003^{12}-1\approx3{,}66\ \%\) per år.'))],
                 'Bank B ger cirka 173 kr mer.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
