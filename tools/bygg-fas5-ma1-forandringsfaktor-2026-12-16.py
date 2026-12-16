r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `forandringsfaktor` (Förändringsfaktor, 42 uppgifter).

Hela området är läst som ett träningspass. Det största problemet var lösningarna och ledtrådarna:
- 24 uppgifter hade samma mallfacit (”Förändringsfaktor: 1+p vid ökning och 1−p vid minskning …” eller
  ”Förändringsfaktorns avvikelse från 1 är förändringen i procent”), och delkort hade facit som bara var svaret
  (”0,86”) eller en metodrad utan räkning.
- 3.471–3.481 hade samma ledtråd, även när den inte passade (3.478–3.481 räknar inte ut någon faktor ur procent).
- 3.159 hade en ledtråd som gick åt fel håll (procent till faktor i stället för faktor till procent).
- 3.480 hade svarsraden ”500 k r” i formeln.
- 3.102 ber eleven lösa andragradsekvationen grafiskt, men facit faktoriserade. Facit har nu grafen och pq-formeln
  som alternativ (FACITMALL).

Variation: samma fråga fanns flera gånger (faktorn 1,12 i 3.153, 3.159 a och 3.240; 0,93 i 3.159 b och 3.241; 150 %
i 3.158 c och 3.475; 35 % och 1,35 i 3.157 och 3.473; 1,006 i 3.242 och 3.476; 6 % och 0,94 i 3.33 och 3.474). Den
ena av varje par har fått nya tal och ett sammanhang. Abstrakta uppgifter (”Ett värde ändras från 500 till 575”,
”En vara kostar 840 kr”) har fått vardagliga sammanhang. Några rena övningar står kvar (3.05, 3.155, 3.158, 3.184).

Lämnat: 3.543, 3.682–3.685 och 8.07 (egna sammanhang och lösningar med rubriker; 3.543 fick bara rubriker),
uppgiftstexterna i 3.28, 3.101, 3.150, 3.158, 3.159 och 3.184.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-forandringsfaktor-2026-12-16.py [--skriv]
"""
import json
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad, Plot, ROD  # noqa: E402

FIL = 'uppgifterma1.js'
OMR = 'forandringsfaktor'
MARKERING = 'kvalitetslyft fas 5 2026-12-16'
BOK = 'abcdef'


def lika(a, b):
    assert a == b, (a, b)


def har(g, fras):
    assert fras in g['t'], (g['id'], fras)


def enkel(steg, svar, ledtrad=None, t=None, **ovrigt):
    d = dict(s=facit(steg, svar), **ovrigt)
    if t is not None:
        d['t'] = p(t)
    if ledtrad is not None:
        d['ledtrad'] = p(ledtrad)
    return d


def flerdel(delar, intro=None, ledtrad=None, **ovrigt):
    """delar: (fråga, steg, svar, ledtråd, tillägg i delkortet). Med intro=None behålls alla uppgiftstexter."""
    d = dict(s=delad([facit(steg, svar) for _, steg, svar, _, _ in delar]), **ovrigt)
    if ledtrad is not None:
        d['ledtrad'] = p(ledtrad)
    if intro is not None:
        d['t'] = p(intro) + p('<br>'.join(f'{BOK[i]}) {fr}' for i, (fr, *_) in enumerate(delar)))
    d['delar'] = []
    for fr, steg, svar, lt, tillagg in delar:
        dd = dict(s=facit(steg, svar), ledtrad=p(lt))
        if intro is not None:
            dd['t'] = p(intro) + p(fr) + tillagg
        d['delar'].append(dd)
    return d


# ================================================================== procent till förändringsfaktor
def u_3_05(g):
    har(g, 'en minskning med 14 %')
    return enkel([li('Efter en minskning med 14 % finns 86 % kvar', mt(r'100\ \%-14\ \%=86\ \%')),
                  li('Skriv 86 % i decimalform', mt(r'86\ \%=0{,}86'))], '0,86')


def u_3_29(g):
    har(g, 'en minskning med 18 %')
    return enkel([li('Telefonen behåller 82 % av sitt värde', mt(r'100\ \%-18\ \%=82\ \%')),
                  li('Förändringsfaktorn är 82 % skrivet i decimalform', mt(r'82\ \%=0{,}82'))], '0,82',
                 'Hur många procent av sitt värde har telefonen kvar efter ett år?',
                 'En ny mobiltelefon tappar 18 % av sitt värde under det första året. Vilken förändringsfaktor '
                 'motsvarar minskningen?')


def u_3_33(g):
    har(g, 'Priset på en jacka sänks med 6 % på rean.')
    return enkel([li('På rean kostar jackan 94 % av det ordinarie priset', mt(r'1-0{,}06=0{,}94'),
                     p('Att multiplicera priset med 0,94 är samma sak som att ta 94 % av det.'))], '0,94')


def u_3_151(g):
    har(g, 'en ökning med 12 %')
    return enkel([li('Efter höjningen kostar kortet 112 % av det gamla priset', mt(r'1+0{,}12=1{,}12'),
                     p('Faktorn är större än 1 eftersom priset ökar.'))], '1,12',
                 'Hur många procent av det gamla priset kostar kortet efter höjningen?',
                 'Ett månadskort för bussen blir 12 % dyrare vid årsskiftet. Vilken förändringsfaktor motsvarar '
                 'höjningen?')


def u_3_155(g):
    har(g, 'en ökning med 25 %')
    return enkel([li('Ett värde som ökar med 25 % blir 125 % av det ursprungliga',
                     mt(r'100\ \%+25\ \%=125\ \%=1{,}25'))], '1,25',
                 'Hur många procent av det ursprungliga värdet är det nya värdet?')


def u_3_156(g):
    har(g, 'En hyra höjs med 7 %.')
    lika(Fr(6000) * Fr(7, 100), 420)
    return enkel([li('Den nya hyran är 107 % av den gamla', mt(r'1+0{,}07=1{,}07')),
                  li('Kontroll med en tänkt hyra',
                     p('En hyra på 6 000 kr blir 6 000 · 1,07 = 6 420 kr. Det är 420 kr mer, och 420 kr är 7 % av '
                       '6 000 kr.'))], '1,07',
                 'Hur många procent av den gamla hyran är den nya hyran?')


def u_3_157(g):
    har(g, 'en prishöjning med 35 %')
    return enkel([li('Det nya priset är 135 % av det gamla', mt(r'1+0{,}35=1{,}35'))], '1,35',
                 'Hur många procent av det gamla priset är det nya priset?',
                 'Priset på kaffe steg med 35 % under ett år. Vilken förändringsfaktor motsvarar prishöjningen?')


def u_3_244(g):
    har(g, 'En bils värde minskar med 2,5 %')
    return enkel([li('Bilen behåller 97,5 % av sitt värde', mt(r'100\ \%-2{,}5\ \%=97{,}5\ \%')),
                  li('Skriv 97,5 % i decimalform', mt(r'97{,}5\ \%=0{,}975'),
                     p('Var noga med decimalerna: 2,5 % är 0,025, inte 0,25.'))], '0,975')


def u_3_471(g):
    har(g, 'Elpriset steg med 9 %')
    return enkel([li('Det nya elpriset är 109 % av det gamla', mt(r'1+0{,}09=1{,}09'))], '1,09',
                 'Hur många procent av förra månadens elpris är det nya priset?')


def u_3_472(g):
    har(g, 'minskade med 12 %')
    return enkel([li('I somras kom 88 % så många besökare som sommaren innan', mt(r'1-0{,}12=0{,}88'))], '0,88',
                 'Hur många procent av förra sommarens besökare kom i somras?')


def u_3_475(g):
    har(g, 'ökade med 150 % på en månad')
    return enkel([li('120 % i decimalform är 1,20', mt(r'120\ \%=1{,}20')),
                  li('Lägg ökningen till 1, som står för antalet följare från början', mt(r'1+1{,}20=2{,}20'),
                     p('Antalet följare har alltså mer än fördubblats.'))], '2,2',
                 'Antalet från början är 100 %. Hur många procent är antalet efter ökningen?',
                 'Antalet följare på ett konto ökade med 120 % på en månad. Vilken förändringsfaktor motsvarar '
                 'ökningen?', rättSvar=2.2)


def u_3_476(g):
    har(g, 'växte med 0,6 %')
    return enkel([li('Skriv 0,6 % som decimaltal', mt(r'0{,}6\ \%=0{,}006')),
                  li('Befolkningen är 100,6 % av befolkningen året innan', mt(r'1+0{,}006=1{,}006'))], '1,006',
                 'Skriv först 0,6 % som decimaltal. Tänk på att 1 % är 0,01.')


def u_3_477(g):
    har(g, 'sjönk med 0,5 %')
    return enkel([li('Skriv 0,5 % som decimaltal', mt(r'0{,}5\ \%=0{,}005')),
                  li('Kvar i dammen finns 99,5 % av vattnet', mt(r'1-0{,}005=0{,}995'))], '0,995',
                 'Hur många procent av vattnet finns kvar? Skriv det som decimaltal.')


# ================================================================== förändringsfaktor till procent
def u_3_153(g):
    har(g, 'Ett pris multipliceras med 1,12.')
    return enkel([li('Faktorn 1,04 betyder att den nya avgiften är 104 % av den gamla', mt(r'1{,}04=104\ \%')),
                  li('Höjningen är det som ligger över 100 %', mt(r'104\ \%-100\ \%=4\ \%'))],
                 'Avgiften höjs med 4 %.', 'Skriv 1,04 i procent. Hur mycket över 100 % är det?',
                 'En fotbollsklubb höjer medlemsavgiften genom att multiplicera den med 1,04. Hur många procent höjs '
                 'avgiften?', rättSvar=4)


def u_3_240(g):
    har(g, 'En förändringsfaktor är 1,12.')
    return enkel([li('Antalet resenärer är 119 % av antalet året innan', mt(r'1{,}19=119\ \%')),
                  li('Ökningen är det som ligger över 100 %', mt(r'119\ \%-100\ \%=19\ \%'))],
                 'Antalet resenärer ökade med 19 %.', 'Hur många procent av förra årets antal är 1,19?',
                 'Antalet resenärer på en tåglinje ändrades med förändringsfaktorn 1,19 från ett år till nästa. Hur '
                 'många procent ökade antalet resenärer?', rättSvar=19)


def u_3_241(g):
    har(g, 'En förändringsfaktor är 0,93.')
    return enkel([li('Utsläppen är nu 97 % av vad de var', mt(r'0{,}97=97\ \%')),
                  li('Det som saknas till 100 % är minskningen', mt(r'100\ \%-97\ \%=3\ \%'))],
                 'Utsläppen minskade med 3 %.', 'Hur många procent av de tidigare utsläppen finns kvar?',
                 'Ett företags utsläpp av koldioxid ändrades med förändringsfaktorn 0,97 under ett år. Hur många '
                 'procent minskade utsläppen?', rättSvar=3)


def u_3_242(g):
    har(g, 'multipliceras värdet med 1,006')
    return enkel([li('Det nya priset är 101,5 % av det gamla', mt(r'1{,}015=101{,}5\ \%')),
                  li('Höjningen är det som ligger över 100 %', mt(r'101{,}5\ \%-100\ \%=1{,}5\ \%'))],
                 'Priset höjs med 1,5 %.', 'Hur många procent är 1,015? Jämför med 100 %.',
                 'Priset på en liter mjölk multipliceras med 1,015. Hur många procent höjs priset?', rättSvar=1.5)


def u_3_243(g):
    har(g, 'Ett värde multipliceras med 0,845.')
    return enkel([li('I år räknades 84,5 % så många fåglar som förra året', mt(r'0{,}845=84{,}5\ \%')),
                  li('Minskningen är det som saknas till 100 %', mt(r'100\ \%-84{,}5\ \%=15{,}5\ \%'))],
                 'Det räknades 15,5 % färre fåglar.',
                 'Hur många procent av förra årets antal är ”0,845 gånger så många”?',
                 'Antalet fåglar som räknades vid en sjö var i år 0,845 gånger så många som förra året. Hur många '
                 'procent färre fåglar räknades i år?')


def u_3_473(g):
    har(g, 'Förändringsfaktorn är 1,35.')
    return enkel([li('Försäljningen i maj var 142 % av försäljningen i april', mt(r'1{,}42=142\ \%')),
                  li('Ökningen är det som ligger över 100 %', mt(r'142\ \%-100\ \%=42\ \%'))],
                 'Försäljningen ökade med 42 %.',
                 '”1,42 gånger så många” är en förändringsfaktor. Hur många procent är 1,42?',
                 'En webbutik sålde 1,42 gånger så många cyklar i maj som i april. Med hur många procent ökade '
                 'försäljningen?', rättSvar=42)


def u_3_474(g):
    har(g, 'Förändringsfaktorn är 0,94.')
    return enkel([li('Värdet är nu 92 % av det ursprungliga', mt(r'0{,}92=92\ \%')),
                  li('Det som saknas till 100 % är minskningen', mt(r'100\ \%-92\ \%=8\ \%'))],
                 'Värdet har minskat med 8 %.', 'Hur många procent av värdet finns kvar?',
                 'Förändringsfaktorn är 0,92. Med hur många procent har värdet minskat?', rättSvar=8)


def u_3_481(g):
    har(g, 'Förändringsfaktorn är 0,75.')
    return enkel([li('I september såldes 75 % så många glassar som i augusti', mt(r'0{,}75=75\ \%')),
                  li('Det som saknas till 100 % är minskningen', mt(r'100\ \%-75\ \%=25\ \%'),
                     p('Faktorn 0,75 betyder att tre fjärdedelar finns kvar, alltså har en fjärdedel försvunnit.'))],
                 'Försäljningen minskade med 25 %.', 'Hur många procent av augustis försäljning är 0,75?',
                 'Antalet sålda glassar i en kiosk ändrades med förändringsfaktorn 0,75 från augusti till september. '
                 'Med hur många procent minskade försäljningen?')


# ================================================================== räkna med förändringsfaktor
def u_3_478(g):
    har(g, 'från 420 kr per timme till 546 kr per timme')
    lika(Fr(546, 420), Fr(13, 10))
    return enkel([li('Förändringsfaktorn är den nya lönen delad med den gamla', mt(r'\frac{546}{420}=1{,}3')),
                  li('Tolka faktorn', p('Den nya timlönen är 130 % av den gamla, alltså 30 % högre.'))], '1,3',
                 'Dividera den nya timlönen med den gamla.')


def u_3_479(g):
    har(g, 'Ett pris på 300 kr ändras med förändringsfaktorn 0,85.')
    lika(Fr(300) * Fr(85, 100), 255)
    return enkel([li('Multiplicera det ordinarie priset med förändringsfaktorn', mt(r'300\cdot0{,}85=255\ \text{kr}')),
                  li('Tolka faktorn', p('Tröjan kostar 85 % av det ordinarie priset, alltså 15 % mindre.'))], '255 kr',
                 'Vad gör du med det ordinarie priset och faktorn 0,85?',
                 'En tröja kostar 300 kr. På rean multipliceras priset med 0,85. Vad kostar tröjan på rean?',
                 svarEnhet='kr')


def u_3_480(g):
    har(g, 'Efter en höjning med 8 % kostar en vara 540 kr.')
    lika(Fr(540) / Fr(108, 100), 500)
    lika(Fr(540) * Fr(92, 100) == 500, False)
    return enkel([li(r'540 kr är 108 % av det gamla priset \(x\)',
                     al(r'1{,}08\cdot x=540', r'x=\frac{540}{1{,}08}=500\ \text{kr}')),
                  li('Kontroll', p('500 · 1,08 = 540 kr. Att dra bort 8 % från 540 kr ger 496,80 kr, vilket är fel, '
                                   'eftersom höjningen räknas på det gamla priset.'))], '500 kr',
                 'Hur många procent av det gamla priset är 540 kr?',
                 'Efter en höjning med 8 % kostar ett årskort på simhallen 540 kr. Vad kostade årskortet före '
                 'höjningen?', svarEnhet='kr')


# ================================================================== uppgifter med deluppgifter
def u_3_28(g):
    har(g, 'Momsen på en vara är 25 % av priset utan moms.')
    return flerdel([
        (None, [li('Priset med moms är 125 % av priset utan moms', mt(r'2\,400\cdot1{,}25=3\,000\ \text{kr}'))],
         '3 000 kr', 'Med moms betalar du 125 % av priset utan moms.', ''),
        (None, [li(r'1 875 kr är 125 % av priset utan moms \(x\)',
                   al(r'1{,}25\cdot x=1\,875', r'x=\frac{1\,875}{1{,}25}=1\,500\ \text{kr}')),
                li('Vanligt fel', p('Att dra bort 25 % av 1 875 kr ger fel svar, eftersom momsen räknas på priset '
                                    'utan moms.'))],
         '1 500 kr', 'Hur många procent av priset utan moms är 1 875 kr?', ''),
        (None, [li('Räkna först ut priset utan moms', mt(r'\frac{1\,875}{1{,}25}=1\,500\ \text{kr}')),
                li('Momsen är skillnaden mellan priserna', mt(r'1\,875-1\,500=375\ \text{kr}'),
                   p('Kontroll: 25 % av 1 500 kr är 375 kr.'))],
         '375 kr', 'Ta reda på vad cykeln kostar utan moms. Hur mycket skiljer det från 1 875 kr?', ''),
    ])


def u_3_30(g):
    har(g, 'Ett pris minskar från 1 280 kr till 1 088 kr.')
    lika(Fr(1088, 1280), Fr(85, 100))
    assert abs(1280 / 1088 - 1.17647) < 1e-5
    return flerdel([
        ('Bestäm förändringsfaktorn och sänkningen i procent.',
         [li('Förändringsfaktorn är reapriset delat med det ordinarie priset', mt(r'\frac{1\,088}{1\,280}=0{,}85')),
          li('Tolka faktorn', p('Skorna kostar 85 % av det ordinarie priset, så priset har sänkts med 15 %.'))],
         'Förändringsfaktorn är 0,85 och sänkningen 15 %.', 'Dividera reapriset med det ordinarie priset.', ''),
        ('Efter rean höjs priset till 1 280 kr igen. Med hur många procent höjs priset?',
         [li('Nu är reapriset, 1 088 kr, det gamla priset', mt(r'\frac{1\,280}{1\,088}\approx1{,}176')),
          li('Faktorn 1,176 betyder en höjning med ungefär 17,6 %',
             p('Höjningen blir större än 15 %, eftersom den räknas på det lägre reapriset.'))],
         'Priset höjs med ungefär 17,6 %.', 'Vilket pris utgår du från när priset höjs igen?', ''),
    ], intro='Ett par skidskor kostar 1 280 kr. På rean kostar de 1 088 kr.',
        ledtrad='Förändringsfaktorn är det nya priset delat med det gamla. Tänk på vilket pris som är det gamla när '
                'priset höjs igen.')


def u_3_31(g):
    har(g, 'En vara kostar 840 kr.')
    lika(Fr(840) * Fr(115, 100), 966)
    lika(Fr(840) * Fr(90, 100), 756)
    return flerdel([
        ('Vad kostar kängorna om priset ändras med förändringsfaktorn 1,15?',
         [li('Multiplicera priset med förändringsfaktorn', mt(r'840\cdot1{,}15=966\ \text{kr}'),
             p('Faktorn är större än 1, så priset höjs med 15 %.'))],
         '966 kr', 'Hur räknar man ut ett nytt pris när man känner förändringsfaktorn?', ''),
        ('Vad kostar kängorna om priset i stället ändras med förändringsfaktorn 0,90?',
         [li('Multiplicera priset med förändringsfaktorn', mt(r'840\cdot0{,}90=756\ \text{kr}'),
             p('Faktorn är mindre än 1, så priset sänks med 10 %.'))],
         '756 kr', 'Är 0,90 större eller mindre än 1? Ska priset bli högre eller lägre?', ''),
    ], intro='Ett par vinterkängor kostar 840 kr.',
        ledtrad='Det nya priset är det gamla priset gånger förändringsfaktorn.', svarEnhet=['kr', 'kr'])


def u_3_100(g):
    har(g, 'Efter en ökning med 18 % är ett värde 17 700.')
    lika(Fr(17700) / Fr(118, 100), 15000)
    lika(Fr(15000) * Fr(94, 100), 14100)
    return flerdel([
        ('Vad kostade elcykeln före höjningen?',
         [li(r'17 700 kr är 118 % av det ursprungliga priset \(x\)',
             al(r'1{,}18\cdot x=17\,700', r'x=\frac{17\,700}{1{,}18}=15\,000\ \text{kr}')),
          li('Kontroll', p('15 000 · 1,18 = 17 700 kr.'))],
         '15 000 kr', 'Hur många procent av det ursprungliga priset är 17 700 kr?', ''),
        ('Anta att det ursprungliga priset i stället hade sänkts med 6 %. Vad hade elcykeln kostat då?',
         [li('Efter en sänkning med 6 % återstår 94 % av priset', mt(r'1-0{,}06=0{,}94')),
          li('Multiplicera det ursprungliga priset med 0,94', mt(r'15\,000\cdot0{,}94=14\,100\ \text{kr}'))],
         '14 100 kr', 'Utgå från priset före höjningen. Vilken förändringsfaktor hör till en sänkning med 6 %?',
         p('<em>Elcykeln kostade 15 000 kr före höjningen.</em>')),
    ], intro='Efter en prishöjning med 18 % kostar en elcykel 17 700 kr.',
        ledtrad='Hur många procent av det ursprungliga priset är 17 700 kr?', svarEnhet=['kr', 'kr'])


def u_3_101(g):
    har(g, 'En maskins energianvändning minskar från 250 kWh till 215 kWh.')
    lika(Fr(215, 250), Fr(86, 100))
    return flerdel([
        (None, [li('Förändringsfaktorn är den nya energianvändningen delad med den gamla', mt(r'\frac{215}{250}=0{,}86'),
                   p('Faktorn är mindre än 1 eftersom energianvändningen minskar.'))],
         '0,86', 'Dividera den nya energianvändningen med den gamla.', ''),
        (None, [li('Förändringsfaktorn', mt(r'\frac{215}{250}=0{,}86')),
                li('86 % av energianvändningen finns kvar, så minskningen är', mt(r'100\ \%-86\ \%=14\ \%'))],
         'Energianvändningen har minskat med 14 %.', 'Hur många procent av 250 kWh är 215 kWh?', ''),
    ])


def u_3_103(g):
    har(g, 'Ett värde ändras från 500 till 575.')
    lika(Fr(575, 500), Fr(115, 100))
    return flerdel([
        ('Bestäm förändringsfaktorn.',
         [li('Förändringsfaktorn är det nya priset delat med det gamla', mt(r'\frac{575}{500}=1{,}15'))],
         '1,15', 'Dividera årets pris med förra årets pris.', ''),
        ('Hur många procent har priset höjts?',
         [li('Årets pris är 115 % av förra årets pris', mt(r'\frac{575}{500}=1{,}15=115\ \%')),
          li('Höjningen är det som ligger över 100 %', mt(r'115\ \%-100\ \%=15\ \%'))],
         'Priset har höjts med 15 %.', 'Hur många procent av förra årets pris är årets pris?', ''),
    ], intro='En konsertbiljett kostade 500 kr förra året. I år kostar den 575 kr.',
        ledtrad='Förändringsfaktorn är det nya priset delat med det gamla.')


def u_3_150(g):
    har(g, 'En begagnad elgitarr annonseras först för 720 kr.')
    lika(Fr(900, 720), Fr(125, 100))
    lika(Fr(720, 900), Fr(80, 100))
    return flerdel([
        (None, [li('Förändringsfaktorn är det nya priset delat med det första', mt(r'\frac{900}{720}=1{,}25'))],
         '1,25', 'Dividera det nya priset med det första priset.', ''),
        (None, [li('900 kr är 125 % av 720 kr', mt(r'\frac{900}{720}=1{,}25=125\ \%')),
                li('Höjningen är det som ligger över 100 %', mt(r'125\ \%-100\ \%=25\ \%'))],
         'Priset höjdes med 25 %.', 'Hur många procent av 720 kr är 900 kr?', ''),
        (None, [li('Nu är 900 kr det gamla priset', mt(r'\frac{720}{900}=0{,}80')),
                li('80 % av priset finns kvar, så sänkningen är', mt(r'100\ \%-80\ \%=20\ \%'),
                   p('Sänkningen är bara 20 %, fast höjningen var 25 %. Det beror på att sänkningen räknas på det '
                     'högre priset, 900 kr.'))],
         'Sänkningen är 20 %.', 'Vilket pris jämför du med när priset sänks från 900 kr?', ''),
    ])


def u_3_154(g):
    har(g, 'En arbetskostnad är 25 % större än materialkostnaden.')
    lika(Fr(7500) / Fr(125, 100), 6000)
    lika((6000 + 7500) * Fr(115, 100), 15525)
    return flerdel([
        ('Hur stor är materialkostnaden?',
         [li(r'Arbetskostnaden är 125 % av materialkostnaden \(M\)',
             al(r'1{,}25\cdot M=7\,500', r'M=\frac{7\,500}{1{,}25}=6\,000\ \text{kr}')),
          li('Kontroll', p('25 % av 6 000 kr är 1 500 kr, och 6 000 + 1 500 = 7 500 kr.'))],
         '6 000 kr', 'Hur många procent av materialkostnaden är arbetskostnaden?', ''),
        ('Firman lägger sedan på 15 % på summan av arbete och material. Vad blir slutkostnaden?',
         [li('Lägg ihop arbete och material', mt(r'6\,000+7\,500=13\,500\ \text{kr}')),
          li('Ett påslag på 15 % ger förändringsfaktorn 1,15', mt(r'13\,500\cdot1{,}15=15\,525\ \text{kr}'))],
         '15 525 kr', 'Räkna först ut summan av arbete och material. Vilken förändringsfaktor hör till ett påslag '
                      'på 15 %?', p('<em>Materialkostnaden är 6 000 kr.</em>')),
    ], intro='När ett badrum renoveras är arbetskostnaden 25 % större än materialkostnaden. Arbetskostnaden är '
             '7 500 kr.',
        ledtrad='Arbetskostnaden är 25 % större än materialkostnaden. Hur många procent av materialkostnaden är '
                '7 500 kr?', svarEnhet=['kr', 'kr'])


def u_3_158(g):
    har(g, 'En ökning med 150 %')
    return flerdel([
        (None, [li('Efter ökningen är värdet 107 % av det ursprungliga', mt(r'1+0{,}07=1{,}07'))], '1,07',
         'Hur många procent av det ursprungliga värdet blir det nya värdet?', ''),
        (None, [li('Efter minskningen finns 93 % kvar', mt(r'1-0{,}07=0{,}93'))], '0,93',
         'Hur många procent av det ursprungliga värdet finns kvar?', ''),
        (None, [li('150 % läggs till de ursprungliga 100 %', mt(r'1+1{,}50=2{,}50'),
                   p('En faktor större än 2 betyder att värdet mer än fördubblas.'))], '2,50',
         'En ökning med 150 % betyder att 150 % läggs till de ursprungliga 100 %.', ''),
    ])


def u_3_184(g):
    har(g, 'ökning med 2,5 %')
    return flerdel([
        (None, [li('Det nya värdet är 108 % av det gamla', mt(r'1+0{,}08=1{,}08'))], '1,08',
         'Hur många procent av det gamla värdet är det nya?', ''),
        (None, [li('Efter minskningen finns 85 % kvar', mt(r'1-0{,}15=0{,}85'))], '0,85',
         'Hur många procent finns kvar efter minskningen?', ''),
        (None, [li('2,5 % i decimalform är 0,025', mt(r'1+0{,}025=1{,}025'),
                   p('Skriv inte 1,25. Det vore en ökning med 25 %.'))], '1,025',
         'Skriv 2,5 % som decimaltal. Hur många hundradelar är det?', ''),
    ])


def u_3_159(g):
    # Rättningen godtar −7 men inte 7 i b), som tidigare. Ingen instruktion om tecken (användarbeslut 2026-11-17).
    har(g, 'Vilken procentuell förändring motsvarar faktorn')
    return _3_159()


def _3_159():
    return flerdel([
        (None, [li('Faktorn 1,12 betyder 112 % av startvärdet', mt(r'1{,}12=112\ \%'),
                   p('Det är 12 % mer än 100 %.'))], 'ökning med 12 %',
         'Skriv faktorn i procent och jämför med 100 %.', ''),
        (None, [li('Faktorn 0,93 betyder 93 % av startvärdet', mt(r'0{,}93=93\ \%'),
                   p('Det är 7 % mindre än 100 %, alltså en minskning.'))], 'minskning med 7 %, det vill säga −7 %',
         'Är faktorn större eller mindre än 1? Vad betyder det för förändringen?', ''),
        (None, [li('Faktorn 1,004 betyder 100,4 % av startvärdet', mt(r'1{,}004=100{,}4\ \%'),
                   p('Det är 0,4 % mer än 100 %.'))], 'ökning med 0,4 %',
         'Skriv 1,004 i procent. Var noga med decimalerna.', ''),
    ], ledtrad='Skriv varje faktor i procent och jämför med 100 %.')


# ================================================================== problemlösning (nivå 4–5)
def u_3_32(g):
    har(g, 'Visa att slutpriset blir lägre än ursprungspriset')
    return enkel([
        li(r'Skriv procentsatsen som decimaltal: \(x=\frac{p}{100}\), där \(0&lt;x&lt;1\)',
           p(r'Höjningen har förändringsfaktorn \(1+x\) och sänkningen \(1-x\). Med ursprungspriset \(P\) blir '
             r'slutpriset \(P(1+x)(1-x)\).')),
        li('Multiplicera de två förändringsfaktorerna (konjugatregeln)', mt(r'P(1+x)(1-x)=P(1-x^2)')),
        li(r'Faktorn \(1-x^2\) är mindre än 1',
           p(r'Eftersom \(x&gt;0\) är \(x^2&gt;0\), och då är \(1-x^2&lt;1\). Slutpriset är alltså lägre än \(P\).')),
        li('Varför det blir så',
           p(r'Höjningen räknas på det lägre ursprungspriset, men sänkningen räknas på det högre priset efter '
             r'höjningen. Med \(p=20\) blir den totala faktorn \(1{,}2\cdot0{,}8=0{,}96\), alltså 4 % lägre.')),
    ], r'Slutpriset är \(P(1-x^2)\), som alltid är mindre än \(P\) när \(0&lt;p&lt;100\).')


def graf_3_102():
    Pl = Plot(-0.2, 3.4, -0.3, 1.45, W=380, H=270).axlar(xt=range(0, 4), yt=(0.5, 1), xlabel='q')
    Pl.streck(0, 1, 3.4, 1, ROD, 1.8, '7 5')
    Pl.kurva(lambda q: q * (1.5 - 0.5 * q), 0, 3.2)
    Pl.punkt(1, 1, '(1, 1)', -8, -12, anchor='end')
    Pl.punkt(2, 1, '(2, 1)', 8, -12)
    Pl.text(3.25, 1.12, 'y = 1', ROD, 14, 'end')
    return Pl.svg('Grafen till y = q(1,5 − 0,5q), en nedåtvänd parabel, och den vågräta linjen y = 1. De skär '
                  'varandra i punkterna (1, 1) och (2, 1).')


def u_3_102(g):
    har(g, 'Lös ekvationen grafiskt.')
    for q in (1, 2):
        lika(Fr(q) * (Fr(3, 2) - Fr(q, 2)), 1)
    a = [li(r'Intäkten är pris gånger antal, så intäktens faktor är produkten av faktorerna',
            p(r'Oförändrad intäkt betyder att den totala faktorn är 1:'), mt(r'q(1{,}5-0{,}5q)=1')),
         li(r'Rita \(y=q(1{,}5-0{,}5q)\) och linjen \(y=1\)', graf_3_102(),
            p(r'Graferna skär varandra där \(q=1\) och \(q=2\).')),
         li(r'Välj lösningen med \(q&gt;1\)', p(r'Priset ska öka, så \(q=2\).')),
         li('Alternativ: pq-formeln',
            p(r'Multiplicera ut och multiplicera båda leden med \(-2\), så att ekvationen får normalform.'),
            al(r'1{,}5q-0{,}5q^2=1', r'q^2-3q+2=0', r'q=1{,}5\pm\sqrt{1{,}5^2-2}=1{,}5\pm0{,}5'),
            p(r'Det ger \(q=1\) eller \(q=2\).'))]
    b = [li(r'Prisfaktorn \(q=2\)', p('Priset fördubblas, alltså en ökning med 100 %.')),
         li('Antalsfaktorn', mt(r'1{,}5-0{,}5\cdot2=0{,}5'),
            p('Antalet sålda produkter halveras, alltså en minskning med 50 %.')),
         li('Kontroll', p(r'\(2\cdot0{,}5=1\), så intäkten är oförändrad.'))]
    d = dict(s=delad([facit(a, r'\(q=2\)'), facit(b, 'Priset ökar med 100 % och antalet sålda minskar med 50 %.')]))
    d['delar'] = [dict(s=facit(a, r'\(q=2\)')),
                  dict(s=facit(b, 'Priset ökar med 100 % och antalet sålda minskar med 50 %.'))]
    return d


def u_3_152(g):
    har(g, 'Resultatet blir 360 större än')
    lika(Fr(240) / Fr(8, 100), 3000)
    lika(3000 * (Fr(112, 100) - 1), 360)
    lika(3000 * (Fr(104, 100) - 1), 120)
    return enkel([
        li('Ökningen i det första fallet', mt(r'V\cdot q-V=360\quad\Rightarrow\quad V(q-1)=360')),
        li(r'Ökningen i det andra fallet, med faktorn \(q-0{,}08\)', mt(r'V(q-0{,}08)-V=120\quad\Rightarrow\quad V(q-1{,}08)=120')),
        li(r'Subtrahera ekvationerna, så försvinner \(q\)', al(r'V(q-1)-V(q-1{,}08)=360-120', r'0{,}08V=240',
                                                                 r'V=3\,000')),
        li(r'Sätt in \(V\) i den första ekvationen', al(r'3\,000(q-1)=360', r'q-1=0{,}12', r'q=1{,}12')),
        li('Tolka och kontrollera', p('Faktorn 1,12 betyder en ökning med 12 %. Kontroll: 3 000 · 0,12 = 360 och '
                                      '3 000 · 0,04 = 120.')),
    ], r'\(V=3\,000\), \(q=1{,}12\) och ökningen är 12 %.')


def u_3_543(g):
    har(g, 'Slutpriset blir 4 % lägre än det ursprungliga priset.')
    return enkel([
        li('Skriv förändringarna som förändringsfaktorer',
           p(r'Med \(x=\frac{p}{100}\) är faktorerna \(1+x\) och \(1-x\). Slutpriset är 4 % lägre, så den totala '
             r'faktorn är 0,96.')),
        li('Produkten av faktorerna är 0,96', al(r'(1+x)(1-x)=0{,}96', r'1-x^2=0{,}96', r'x^2=0{,}04')),
        li(r'Välj den positiva lösningen', mt(r'x=0{,}2\quad\Rightarrow\quad p=20')),
        li('Kontroll', p(r'\(1{,}20\cdot0{,}80=0{,}96\), alltså 4 % lägre.')),
    ], r'\(p=20\), alltså 20 %')


ANDRINGAR = {k.replace('u_', '').replace('_', '.'): v for k, v in globals().items() if k.startswith('u_3_')}


def span(src, uid):
    nyckel = f'"id": "{uid}"'
    assert src.count(nyckel) == 1, uid
    start = src.rindex('{', 0, src.index(nyckel))
    _, slut = json.JSONDecoder().raw_decode(src, start)
    return start, slut


def hart_mellanslag(v):
    """Tusentalsavgränsare i löptext blir hårt mellanslag. Taggar och formler rörs inte."""
    delar = re.split(r'(<[^>]*>|\\\(.*?\\\)|\\\[.*?\\\])', v)
    return ''.join(d if d.startswith(('<', '\\(', '\\[')) else re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', d)
                   for d in delar)


def ny_uppgift(gammal, fn):
    andr = fn(gammal)
    delar = andr.pop('delar', None)
    q = json.loads(json.dumps(gammal))
    for k, v in andr.items():
        q[k] = hart_mellanslag(v) if k in ('t', 's', 'ledtrad') else v
    if delar is not None:
        assert len(delar) == len(q['spelDelar']), gammal['id']
        for dq, dd in zip(q['spelDelar'], delar):
            for k, v in dd.items():
                dq[k] = hart_mellanslag(v)
    q['ändrad'] = MARKERING
    return q


def main():
    src = (HERE.parent / FIL).read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    antal = 0
    for uid, fn in ANDRINGAR.items():
        g = finns[uid]
        assert g['omr'] == OMR, uid
        if g.get('ändrad') == MARKERING:
            continue
        q = ny_uppgift(g, fn)
        a, b = span(src, uid)
        indrag = src[src.rindex('\n', 0, a) + 1:a]
        src = src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]
        antal += 1
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in ANDRINGAR:
            assert q0 == q1, q0['id']
    print(f'{len(ANDRINGAR)} uppgifter, {antal} ändrade')
    if '--skriv' in sys.argv:
        with open(HERE.parent / FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL)


if __name__ == '__main__':
    main()
