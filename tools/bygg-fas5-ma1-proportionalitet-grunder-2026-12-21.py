r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `proportionalitet_grunder` (2026-12-21).

Ändringar:
- Facit utan rubriker eller utan steg får steglistor med rubriker som säger vad som görs med uppgiftens tal: värdet för
  en enhet (pris per kilo, flaskor per minut), proportionalitetskonstanten k = y/x eller skalfaktorn.
- Provvarianterna 0.1130–0.1132, 0.1139–0.1141 och 0.1154–0.1156 saknade steg och delade ledtråd. De får steg och egna
  ledtrådar. Raden ”Avrunda först i slutsvaret” i 0.1139–0.1141 är borttagen.
- Låsta värden behålls: texten i 0.987–0.992 (felrapport 2026-10-11) och svaren i 0.1231–0.1241.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-proportionalitet-grunder-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'proportionalitet_grunder'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def u_0_771(g):
    har(g, 'En maskin fyller 8 flaskor på 2 minuter')
    return enkel([
        li('Flaskor per minut', mt(r'8\div2=4')),
        li('Fem minuter', mt(r'5\cdot4=20')),
    ], '20 flaskor.')


def u_0_773(g):
    har(g, 'En vara kostar 37,50 kr för 1,5 kg.')
    return enkel([
        li('Priset för 1 kg', mt(r'\frac{37{,}50}{1{,}5}=25\,\text{kr/kg}')),
        li('Priset för 4,2 kg', mt(r'25\cdot4{,}2=105\,\text{kr}')),
    ], '105 kr')


def u_0_774(g):
    har(g, r'Kan tabellens värden beskrivas med ett proportionellt samband')
    return enkel([
        li(r'Beräkna kvoten \(\frac yx\) i varje kolumn', mt(r'\frac72=3{,}5'), mt(r'\frac{17{,}5}{5}=3{,}5'),
           mt(r'\frac{28}{8}=3{,}5')),
        li(r'Kvoten är densamma, så \(y=3{,}5x\)', p('Alla tre värdeparen ligger på samma linje genom origo.')),
    ], r'Ja, kvoten \(\frac yx\) är 3,5 i alla kolumner, så \(y=3{,}5x\).')


def u_0_775(g):
    har(g, 'En karta har skalan 1:25 000. En vandringsled är 7,6 cm på kartan.')
    return enkel([
        li('1 cm på kartan är 25 000 cm i verkligheten', mt(r'7{,}6\cdot25\,000=190\,000\,\text{cm}')),
        li('Byt enhet till kilometer', mt(r'190\,000\,\text{cm}=1\,900\,\text{m}=1{,}9\,\text{km}')),
    ], '1,9 km')


def u_0_798(g):
    har(g, '4 m av en kabel väger 1,2 kg.')
    return enkel([
        li('Massan för en meter', mt(r'\frac{1{,}2}{4}=0{,}3\,\text{kg}')),
        li('Massan för 10 meter', mt(r'10\cdot0{,}3=3{,}0\,\text{kg}')),
    ], '3,0 kg')


def u_0_799(g):
    har(g, r'När \(x=7\) är \(y=28\).')
    return enkel([
        li(r'I ett proportionellt samband är \(k=\frac yx\)', mt(r'k=\frac{28}{7}=4')),
    ], r'\(k=4\)')


def u_0_800(g):
    har(g, r'Ett proportionellt samband går genom punkten')
    return enkel([
        li(r'Proportionalitet: \(y=kx\), där \(k=\frac yx\)', mt(r'k=\frac{12{,}5}{5}=2{,}5')),
        li('Formeln', mt(r'y=2{,}5x'), p(r'Kontroll: \(2{,}5\cdot5=12{,}5\).')),
    ], r'\(y=2{,}5x\)')


def u_0_801(g):
    har(g, 'Vilken tabell visar ett proportionellt samband?')
    return enkel([
        li(r'Tabell A: kvoten \(\frac yx\) är alltid 2,5', mt(r'\frac52=\frac{10}{4}=\frac{15}{6}=2{,}5')),
        li(r'Tabell B: kvoten ändras', mt(r'\frac72=3{,}5'), mt(r'\frac{13}{4}=3{,}25')),
    ], 'Tabell A')


def u_0_802(g):
    har(g, 'Ett recept för 6 portioner kräver 450 g ris.')
    return enkel([
        li('Ris per portion', mt(r'450\div6=75\,\text{g}')),
        li('Ris till 14 portioner', mt(r'14\cdot75=1\,050\,\text{g}')),
    ], '1 050 g')


def u_0_803(g):
    har(g, r'Punkten \((4,12)\) ligger på linjen. Bestäm \(y\) när \(x=7\).')
    return enkel([
        li(r'Proportionalitetskonstanten ur punkten \((4,12)\)', mt(r'k=\frac{12}{4}=3')),
        li(r'Sätt in \(x=7\) i \(y=3x\)', mt(r'y=3\cdot7=21')),
    ], r'\(y=21\)')


def u_0_804(g):
    har(g, 'Butik A tar 72 kr för 3 kg potatis.')
    return enkel([
        li('Kilopris i butik A', mt(r'72\div3=24\,\text{kr/kg}')),
        li('Kilopris i butik B', mt(r'115\div5=23\,\text{kr/kg}')),
    ], 'Butik B')


def u_0_805(g):
    har(g, 'Ett foto är 18 cm brett och 12 cm högt.')
    return enkel([
        li('Skalfaktorn för bredden', mt(r'\frac{31{,}5}{18}=1{,}75')),
        li('Samma skalfaktor gäller höjden', mt(r'12\cdot1{,}75=21\,\text{cm}')),
    ], '21 cm')


def u_0_830(g):
    har(g, 'Bestäm det saknade y-värdet.')
    return enkel([
        li(r'Proportionalitetskonstanten ur kolumnen \(x=3\)', mt(r'k=\frac{13{,}5}{3}=4{,}5')),
        li(r'Sätt in \(x=7\) i \(y=4{,}5x\)', mt(r'y=4{,}5\cdot7=31{,}5')),
    ], '31,5')


def u_0_831(g):
    har(g, 'Vilken tabell visar ett proportionellt samband?')
    return enkel([
        li(r'Första tabellen: kvoten \(\frac yx\) är alltid 3,5',
           mt(r'\frac72=\frac{14}{4}=\frac{24{,}5}{7}=3{,}5')),
        li(r'Andra tabellen: kvoten ändras', mt(r'\frac72=3{,}5'), mt(r'\frac{13}{4}=3{,}25')),
    ], '(x,y) = (2,7), (4,14), (7,24,5)')


def u_0_832(g):
    har(g, 'En karta har skalan 1:40 000. En sträcka är 7,5 cm på kartan.')
    return enkel([
        li('1 cm på kartan är 40 000 cm i verkligheten', mt(r'7{,}5\cdot40\,000=300\,000\,\text{cm}')),
        li('Byt enhet till kilometer', mt(r'300\,000\,\text{cm}=3\,000\,\text{m}=3{,}0\,\text{km}')),
    ], '3,0 km')


def u_0_833(g):
    har(g, r'Punkten \((5,20)\) ligger på linjen. Bestäm \(y\) när \(x=8\).')
    return enkel([
        li(r'Proportionalitetskonstanten ur punkten \((5,20)\)', mt(r'k=\frac{20}{5}=4')),
        li(r'Sätt in \(x=8\) i \(y=4x\)', mt(r'y=4\cdot8=32')),
    ], r'\(y=32\)')


def u_0_834(g):
    har(g, 'En taxiresa kostar 35 kr i startavgift')
    return enkel([
        li('Vad kostar 0 km?', p('Resan kostar 35 kr redan innan bilen har kört. Ett proportionellt samband ger 0 kr vid 0 km.')),
        li('Modellen har ett fast tillägg', mt(r'y=15x+35'), p(r'Det är inte av formen \(y=kx\).')),
    ], 'Nej. Startavgiften gör att resan kostar 35 kr vid 0 km, så grafen går inte genom origo.')


def u_0_836(g):
    har(g, 'En skrivare skriver ut 18 sidor på 45 sekunder.')
    return enkel([
        li('Tid per sida', mt(r'45\div18=2{,}5\,\text{s}')),
        li('Tid för 70 sidor', mt(r'70\cdot2{,}5=175\,\text{s}')),
    ], '175 s')


def u_0_837(g):
    har(g, 'Ett recept för 8 portioner innehåller 600 g ris.')
    return enkel([
        li('Ris per portion', mt(r'600\div8=75\,\text{g}')),
        li('Ris till 22 portioner, i kilogram', mt(r'22\cdot75=1\,650\,\text{g}=1{,}65\,\text{kg}')),
    ], '1,65 kg')


def u_0_839(g):
    har(g, 'Skalan är 1:250.')
    return enkel([
        li('Skalan gäller längder: multiplicera varje sida med 250',
           mt(r'7{,}2\cdot250=1\,800\,\text{cm}=18\,\text{m}'), mt(r'4{,}8\cdot250=1\,200\,\text{cm}=12\,\text{m}')),
        li('Den verkliga arean', mt(r'18\cdot12=216\,\text{m}^2')),
    ], '216 m²')


def u_0_840(g):
    har(g, 'Vilken av situationerna beskriver ett direkt proportionellt samband?')
    return enkel([
        li('Parkeringen har en startavgift', p('Den kostar 20 kr vid 0 timmar och går inte genom origo.')),
        li(r'Fahrenheit: \(F=1{,}8C+32\)', p('0 °C är 32 °F, så inte heller den grafen går genom origo.')),
        li(r'Konstant fart: \(s=vt\)', p(r'Sträckan är farten gånger tiden, av formen \(y=kx\).')),
    ], 'Vid konstant fart är färdsträckan proportionell mot tiden.')


def u_0_841(g):
    har(g, 'En maskin tillverkar 240 detaljer på 6 minuter.')
    return enkel([
        li('Detaljer per minut', mt(r'240\div6=40')),
        li('Detaljer på 17,5 minuter', mt(r'40\cdot17{,}5=700')),
        li('92 % blir godkända', mt(r'0{,}92\cdot700=644')),
    ], '644 godkända detaljer.')


def u_0_985(g):
    har(g, 'Under ett åskväder ser Elin blixten')
    return enkel([
        li('Ljudet färdas 340 m varje sekund', mt(r'7\cdot340=2\,380\,\text{m}'),
           p('Ljuset från blixten når Elin nästan direkt, så det är ljudets färd som tar tid.')),
        li('Byt enhet till kilometer', mt(r'2\,380\,\text{m}=2{,}38\,\text{km}')),
    ], '2,38 km, ungefär 2,4 km')


def u_0_986(g):
    har(g, 'Vilket av sambanden är direkt proportionellt?')
    return enkel([
        li('Bensin: priset är literpriset gånger antalet liter',
           p('Noll liter kostar 0 kr, och dubbelt så många liter kostar dubbelt så mycket.')),
        li('Taxin och temperaturen går inte genom origo',
           p('Taxiresan kostar startavgiften vid 0 km, och 0 °C är 32 °F.')),
        li('Längd och ålder', p('Man växer inte lika mycket varje år och slutar till slut att växa.')),
    ], 'Priset och antalet liter bensin')


def u_0_987(g):
    har(g, r'Bestäm \(a+b\).')
    return enkel([
        li(r'Proportionalitetskonstanten ur första kolumnen', mt(r'k=\frac72=3{,}5')),
        li(r'\(b\) är y-värdet när \(x=5\)', mt(r'b=3{,}5\cdot5=17{,}5')),
        li(r'\(a\) är x-värdet när \(y=21\)', mt(r'a=\frac{21}{3{,}5}=6')),
        li('Summan', mt(r'a+b=6+17{,}5=23{,}5')),
    ], '23,5')


def u_0_988(g):
    har(g, 'En bagare använder 2,5 kg mjöl till 40 bullar.')
    return enkel([
        li('Bullar per kilogram mjöl', mt(r'40\div2{,}5=16')),
        li('Bullar av 6 kg mjöl', mt(r'6\cdot16=96')),
    ], '96 bullar.')


def u_0_990(g):
    har(g, '350 g kostar 42 kr.')
    return enkel([
        li('Pris per gram', mt(r'\frac{42}{350}=0{,}12\,\text{kr/g}')),
        li('Gram för 100 kr', mt(r'\frac{100}{0{,}12}\approx833\,\text{g}')),
    ], '833 g')


def u_0_991(g):
    har(g, 'Bil A drar 0,55 liter bensin per mil')
    return enkel([
        li('1 mil = 10 km, så skriv bil A:s förbrukning per 100 km', mt(r'10\cdot0{,}55=5{,}5\,\text{liter per 100 km}'),
           p('Bil A är snålast.')),
        li('Skillnaden per 100 km', mt(r'6{,}8-5{,}5=1{,}3\,\text{liter}')),
        li('250 km är 2,5 gånger 100 km', mt(r'2{,}5\cdot1{,}3=3{,}25\,\text{liter}')),
    ], '3,25 liter')


def u_0_992(g):
    har(g, 'En tom pool med raka väggar fylls med vatten från en pump.')
    return enkel([
        li('Djupet ökar proportionellt mot tiden', p('Flödet är konstant och väggarna lodräta. Måldjupet är 1,35 m = 135 cm.')),
        li('Hur många gånger djupare är 135 cm än 18 cm?', mt(r'\frac{135}{18}=7{,}5')),
        li('Tiden blir 7,5 gånger så lång', mt(r'7{,}5\cdot25=187{,}5\,\text{min}'),
           mt(r'\frac{187{,}5}{60}=3{,}125\,\text{h}\approx3{,}1\,\text{h}')),
    ], '3,1 timmar.')


def u_0_993(g):
    har(g, r'När \(x\) ökar med 3 ökar \(y\) med 7,5.')
    return enkel([
        li(r'I \(y=kx\) ökar \(y\) med \(k\) när \(x\) ökar med 1', mt(r'k=\frac{7{,}5}{3}=2{,}5')),
        li(r'Sätt in \(x=10\)', mt(r'y=2{,}5\cdot10=25')),
    ], '25')


def u_0_994(g):
    har(g, r'Bestäm \(a\) när \(c=20\).')
    return enkel([
        li(r'Från \(c\) till \(b\): \(c=\frac54b\)', mt(r'20=\frac54b'), mt(r'b=16')),
        li(r'Från \(b\) till \(a\): \(a=\frac{12}{8}b=1{,}5b\)', mt(r'a=1{,}5\cdot16=24')),
        li(r'Kontroll: \(a\) är proportionell mot \(c\)', mt(r'a=\frac65c=\frac65\cdot20=24')),
    ], '24')


def u_0_1036(g):
    har(g, r'Vilken tabell visar ett proportionellt samband mellan \(x\) och \(y\)?')
    return enkel([
        li(r'Beräkna \(\frac yx\) för talparen (1, 3), (2, 6), (5, 15)', mt(r'\frac31=\frac62=\frac{15}5=3'),
           p(r'Kvoten är konstant, så \(y=3x\).')),
        li('De andra tabellerna har kvoter som ändras',
           p('(1, 4), (2, 7), (3, 10) ger 4, 3,5 och 3,33. (2, 5), (4, 9), (6, 13) ger 2,5, 2,25 och 2,17. '
             '(1, 2), (3, 9), (4, 16) ger 2, 3 och 4.')),
    ], '(1, 3), (2, 6), (5, 15)')


def u_0_1038(g):
    har(g, 'En cyklist håller jämn fart och cyklar 15 km på 40 minuter.')
    return enkel([
        li('Hur många gånger längre är 42 km än 15 km?', mt(r'\frac{42}{15}=2{,}8')),
        li('Tiden blir lika många gånger längre', mt(r'2{,}8\cdot40=112\,\text{min}'), p('Det är 1 h 52 min.')),
    ], '112 min')


def u_0_1039(g):
    har(g, 'En elbil förbrukar 18 kWh per 100 km')
    return enkel([
        li('Elbilen kör 100 km', mt(r'18\cdot2{,}40=43{,}20\,\text{kr}')),
        li('Bensinbilen kör 10 mil', mt(r'10\cdot0{,}6=6\,\text{liter}'), mt(r'6\cdot18{,}50=111\,\text{kr}')),
        li('Skillnaden', mt(r'111-43{,}20=67{,}80\,\text{kr}')),
    ], '67,80 kr')


def u_0_1040(g):
    har(g, 'Bildens area var 96 cm².')
    return enkel([
        li('Längdskalan', mt(r'\frac{18}{12}=1{,}5')),
        li('Areaskalan är längdskalan i kvadrat', mt(r'1{,}5^2=2{,}25'),
           p('Både bredden och höjden blir 1,5 gånger större.')),
        li('Den nya arean', mt(r'2{,}25\cdot96=216\,\text{cm}^2')),
    ], '216 cm²')


def u_0_1041(g):
    har(g, 'En kran läcker en droppe per sekund')
    return enkel([
        li('Sekunder på ett år', mt(r'365\cdot24\cdot3\,600=31\,536\,000')),
        li('20 droppar är 1 ml', mt(r'\frac{31\,536\,000}{20}=1\,576\,800\,\text{ml}')),
        li('Byt enhet till liter och avrunda till tiotal', mt(r'1\,576\,800\,\text{ml}\approx1\,577\,\text{liter}'),
           mt(r'1\,577\,\text{liter}\approx1\,580\,\text{liter}')),
    ], '1 580 liter')


def _loneokning(proc, kr, ny, lt):
    en = kr / proc
    tal = lambda x: f'{x:g}'.replace('.', '{,}')  # noqa: E731
    return enkel([
        li('1 % av lönen', mt(rf'\frac{{{kr}}}{{{tal(proc)}}}={tal(en)}\,\text{{kr}}')),
        li(f'{ny} % av lönen', mt(rf'{ny}\cdot{tal(en)}={tal(ny * en)}\,\text{{kr}}')),
    ], f'{ny * en:g} kr'.replace('.', ','), lt)


def u_0_1130(g):
    har(g, 'En löneökning på 1,5 % motsvarar 300 kr.')
    return _loneokning(1.5, 300, 4, 'Om 1,5 % är 300 kr, hur mycket är då 0,5 %? Och 1 %?')


def u_0_1131(g):
    har(g, 'En löneökning på 2 % motsvarar 500 kr.')
    return _loneokning(2, 500, 5, 'Hur många kronor är 1 % av lönen om 2 % är 500 kr?')


def u_0_1132(g):
    har(g, 'En löneökning på 2,5 % motsvarar 450 kr.')
    return _loneokning(2.5, 450, 6, 'Dela 450 kr med 2,5 för att få 1 % av lönen.')


def u_0_1139(g):
    har(g, 'En burk energidryck innehåller 355 ml och kostar 23 kr.')
    return enkel([
        li('Skriv volymen i liter', mt(r'355\,\text{ml}=0{,}355\,\text{liter}')),
        li('Literpriset är priset genom volymen', mt(r'\frac{23}{0{,}355}\approx64{,}79\,\text{kr/l}')),
    ], '64,79 kr/l', 'Hur många liter är 355 ml? Dela priset med den volymen.')


def u_0_1140(g):
    har(g, 'En flaska juice innehåller 500 ml och kostar 18 kr.')
    return enkel([
        li('Skriv volymen i liter', mt(r'500\,\text{ml}=0{,}5\,\text{liter}')),
        li('Literpriset är priset genom volymen', mt(r'\frac{18}{0{,}5}=36\,\text{kr/l}')),
    ], '36 kr/l', 'Flaskan är en halv liter. Vad kostar då en hel liter?')


def u_0_1141(g):
    har(g, 'En flaska tvål innehåller 750 ml och kostar 49,50 kr.')
    return enkel([
        li('Skriv volymen i liter', mt(r'750\,\text{ml}=0{,}75\,\text{liter}')),
        li('Literpriset är priset genom volymen', mt(r'\frac{49{,}50}{0{,}75}=66\,\text{kr/l}')),
    ], '66 kr/l', '750 ml är tre fjärdedels liter. Vad kostar en fjärdedels liter, och vad kostar en hel?')


def u_0_1154(g):
    har(g, 'Den ena fyller den ensam på 12 minuter och den andra på 6 minuter.')
    return enkel([
        li('Del av behållaren per minut', mt(r'\frac1{12}+\frac16=\frac1{12}+\frac2{12}=\frac3{12}=\frac14')),
        li('Hela behållaren är 1', mt(r'1\div\frac14=4\,\text{min}')),
    ], '4 min', 'Hur stor del av behållaren fyller varje kran på en minut? Lägg ihop delarna.')


def u_0_1155(g):
    har(g, 'Den ena skulle måla hela staketet på 12 timmar och den andra på 8 timmar.')
    return enkel([
        li('Del av staketet per timme', mt(r'\frac1{12}+\frac18=\frac2{24}+\frac3{24}=\frac5{24}')),
        li('Hela staketet är 1', mt(r'1\div\frac5{24}=\frac{24}5=4{,}8\,\text{h}')),
    ], '4,8 h', 'Hur stor del av staketet målar var och en på en timme? Lägg ihop delarna.')


def u_0_1156(g):
    har(g, 'Ett utlopp tömmer en full tank på 30 minuter.')
    return enkel([
        li('Del av tanken per minut: kranarna fyller och utloppet tömmer', mt(r'\frac1{10}+\frac1{15}-\frac1{30}')),
        li('Skriv bråken som trettiondelar', mt(r'\frac3{30}+\frac2{30}-\frac1{30}=\frac4{30}=\frac2{15}')),
        li('Hela tanken är 1', mt(r'1\div\frac2{15}=\frac{15}2=7{,}5\,\text{min}')),
    ], '7,5 min')


def u_8_18(g):
    har(g, 'Två vänner delar lika på en avgift och betalar 210 kr var.')
    return enkel([
        li('Hela avgiften ändras inte', mt(r'2\cdot210=420\,\text{kr}')),
        li('Tre personer delar lika', mt(r'420\div3=140\,\text{kr}')),
        li('Skillnaden per person', mt(r'210-140=70\,\text{kr}')),
    ], '70 kr mindre.')


def u_0_1238(g):
    har(g, 'Hur mycket billigare är 6 kg äpplen i butik B än i butik A?')
    return enkel([
        li('Kilopris ur graferna', mt(r'\text{A: }\frac{170}{5}=34\,\text{kr/kg}'), mt(r'\text{B: }\frac{130}{5}=26\,\text{kr/kg}')),
        li('Skillnaden för 6 kg', mt(r'6\cdot(34-26)=48\,\text{kr}')),
    ], '48 kr')


def u_0_1253(g):
    har(g, 'Pump A ger 45 liter på 3 minuter och pump B 60 liter på 5 minuter.')
    return enkel([
        li('Skriv båda flödena i liter per minut', mt(r'\text{A: }45\div3=15'), mt(r'\text{B: }60\div5=12')),
        li('Tillsammans', mt(r'15+12=27\,\text{liter per minut}')),
        li('Tid för 300 liter', mt(r'\frac{300}{27}\approx11{,}1\,\text{min}')),
    ], '11,1 min')


def u_0_1254(g):
    har(g, 'Receptet gäller 12 portioner.')
    return enkel([
        li('Per portion', mt(r'750\div12=62{,}5\,\text{g mjöl}'), mt(r'300\div12=25\,\text{g socker}')),
        li('Hur många portioner räcker varje ingrediens till?', mt(r'2\,000\div62{,}5=32'), mt(r'900\div25=36')),
        li('Mjölet tar slut först', p('Det blir som mest 32 portioner.')),
    ], '32 portioner.')


def u_0_1255(g):
    har(g, 'Grafen visar en vandrings första 1,5 timmar, med en paus.')
    return enkel([
        li('Farten och pausen ur grafen', p('Gruppen går 3 km på 1 timme, alltså 3 km/h. Den vågräta delen är en paus på 0,5 h.')),
        li('Tid i rörelse för 9 km', mt(r'9\div3=3\,\text{h}')),
        li('Lägg till pausen', mt(r'3+0{,}5=3{,}5\,\text{h}')),
    ], '3,5 h')


def u_0_1256(g):
    har(g, 'Nora råkar hälla i ytterligare 0,4 liter blå färg.')
    return enkel([
        li('Vit färg per liter blå', mt(r'\frac{2{,}4}{0{,}8}=3')),
        li('Ny mängd blå färg och vit färg som behövs', mt(r'0{,}8+0{,}4=1{,}2\,\text{liter blå}'),
           mt(r'3\cdot1{,}2=3{,}6\,\text{liter vit}')),
        li('Vit färg som ska tillsättas', mt(r'3{,}6-2{,}4=1{,}2\,\text{liter}')),
    ], '1,2 liter')


def u_0_1258(g):
    har(g, 'En drönare har använt 20 % av ett fulladdat batteri för att flyga 12 km.')
    return enkel([
        li('Batteri som får användas nu', mt(r'80-25=55\,\text{procentenheter}')),
        li('20 procentenheter räcker till 12 km', mt(r'12\cdot\frac{55}{20}=33\,\text{km}')),
    ], '33 km')


def u_0_1259(g):
    har(g, 'Ett liggande foto är 18 cm brett och 12 cm högt.')
    return enkel([
        li('Om fotot fyller hela bredden 44 cm', mt(r'h=44\cdot\frac{12}{18}\approx29{,}33\,\text{cm}'),
           p('Höjden ryms inom 31 cm, så det är bredden som begränsar förstoringen.')),
        li('Tomrum ovanför och under tillsammans', mt(r'31-29{,}33\approx1{,}7\,\text{cm}')),
    ], '1,7 cm')


# Mallrubriker byts mot rubriker med uppgiftens egna storheter.
RAD = r'\]</div><div class="facit-matte">\['
EB = 'Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, 1 h = 60 min, 1 l = 1 000 ml, 1 m³ = 1 000 l'
R1, R2 = 'Räkna först ut värdet för en enhet', 'Multiplicera med antalet'


def u_0_770(g):
    har(g, '3 kg äpplen kostar 72 kr.')
    return ers(g, _=[(R1, 'Dela priset med antalet kilogram')])


def u_0_796(g):
    har(g, '5 likadana anteckningsböcker kostar 90 kr.')
    return ers(g, _=[(R1, 'Dela priset lika på fem böcker')])


def u_0_835(g):
    har(g, 'Butik A tar 84 kr för 3,5 kg potatis.')
    return ers(g, _=[(R1, 'Kilopriset i varje butik'), (r',\qquad', RAD)])


def u_0_981(g):
    har(g, '3 pennor kostar 27 kr. Vad kostar 7 pennor?')
    return ers(g, _=[(R1, 'Priset för en penna'), (R2, 'Sju pennor kostar sju gånger så mycket')])


def u_0_982(g):
    har(g, 'Två platser ligger 4 cm från varandra på kartan.')
    return ers(g, _=[(EB, '100 cm = 1 m och 1 000 m = 1 km')])


def u_0_989(g):
    har(g, 'Det riktiga loket är 26,1 m långt.')
    return ers(g, _=[(EB, '1 m = 100 cm')])


def u_0_1035(g):
    har(g, 'Ett recept för 4 personer innehåller 300 g köttfärs.')
    return ers(g, _=[(R1, 'Köttfärs per person'), (R2, 'Tio personer behöver tio gånger så mycket')])


def u_0_1037(g):
    har(g, 'Hur många centimeter blir en sträcka på 3,5 km på kartan?')
    return ers(g, _=[(EB, 'Skriv sträckan i centimeter: 1 km = 100 000 cm')])


def u_0_1231(g):
    har(g, 'Grafen visar priset för lösgodis.')
    return ers(g, _=[(R1, 'Priset för 1 hg ur grafen'), (R2, 'Priset för 5 hg')])


def u_0_1232(g):
    har(g, 'Vad kostar 8 juice, om priset är proportionellt mot antalet?')
    return ers(g, _=[(R1, 'Erbjudandet ger priset för en juice'), (R2, 'Priset för åtta juice')])


def u_0_1236(g):
    har(g, 'Hur mycket vetemjöl behövs till 20 muffins?')
    return ers(g, _=[(R1, 'Mjöl till en muffin'), (R2, 'Mjöl till 20 muffins')])


def u_0_1240(g):
    har(g, 'Grafen visar hur mycket vatten som finns i ett badkar när det fylls.')
    return ers(g, _=[(R1, 'Vattenflödet ur grafen'), ('Dela den totala mängden', 'Tid för 250 liter med samma flöde')])


def u_0_1241(g):
    har(g, 'En bil drar 0,62 liter bensin per mil.')
    return ers(g, _=[(EB + ' och 1 mil = 10 km', 'Skriv sträckan i mil: 1 mil = 10 km')])


def u_0_1260(g):
    har(g, 'Lea')
    return ers(g, _=[(r'\text{ h},\qquad 4', r'\text{ h}' + RAD + '4')])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
