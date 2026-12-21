r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `avrundning` (2026-12-21).

Ändringar:
- Ett fyrtiotal facit var löpande text utan rubriker (0.176–0.193, 0.592, 0.901–0.914, 0.996–0.1003, 0.1075,
  0.1085–0.1087 och 0.1115–0.1117). Nu har varje steg en rubrik med uppgiftens egna tal.
- Mallrubriken ”Avrundning: titta på första siffran som tas bort; 5 eller mer avrundar uppåt, annars nedåt” (nio
  uppgifter), ”Hitta närmaste …”/”Jämför avstånden” (0.722–0.726), ”Hitta de … första värdesiffrorna”/”Använd nästa
  siffra för avrundningen” (0.729–0.731) och ”Dividera”, ”Räkna talen” m.fl. är ersatta.
- 0.997 (läkemedelsdos) hade ingen avrundning alls: 0,125 · 68 = 8,5 exakt. Patienten väger nu 67 kg och dosen
  avrundas till tiondels milligram, 8,375 → 8,4 mg.
- 0.592: facit i fem steg med rubriker; ”Eleven använder …” i bedömningsraden är nu ”Lösningen använder …”.
- Delade ledtrådar är ersatta med egna (0.717–0.721, 0.723–0.730, 0.1085–0.1087, 0.1115–0.1117 och delkorten i
  0.1377, 0.1379 och 0.1380).
- Provvarianterna 0.1085–0.1087 och 0.1115–0.1117 behåller sina parallella frågor.
- Låsta värden behålls: alternativen i 0.727, 0.728 och 0.906, rubrikerna och 60{,}37 i 0.1004 och rubrikerna med
  siffror i 0.1377–0.1380 (ma1-kap0-mangdtraning-2026-11-06).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-avrundning-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub, lt_delar  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'avrundning'
MALL = 'Avrundning: titta på första siffran som tas bort; 5 eller mer avrundar uppåt, annars nedåt'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


# --- Avrunda till heltal, decimaler, tiotal … ---------------------------------------------------------------------

def u_0_176(g):
    har(g, 'Avrunda 47,36 till heltal.')
    steg = [li('Heltalet ska stå kvar, så tiondelssiffran i 47,36 avgör', p('Tiondelssiffran är 3.')),
            li('3 är mindre än 5, så 47 står kvar', mt(r'47{,}\underline{3}6\approx47'))]
    return enkel(steg, '47')


def u_0_177(g):
    har(g, 'Avrunda 82,51 till heltal.')
    steg = [li('Tiondelssiffran i 82,51 är 5',
               p('82,51 ligger lite över mitten 82,5 och alltså närmare 83 än 82.')),
            li('En femma avrundar uppåt, så 82 blir 83', mt(r'82{,}\underline{5}1\approx83'))]
    return enkel(steg, '83')


def u_0_178(g):
    har(g, 'Avrunda 6,748 till en decimal.')
    steg = [li('En decimal ska stå kvar, så hundradelssiffran 4 avgör',
               p('Åttan på tusendelsplatsen påverkar inte avrundningen.')),
            li('4 är mindre än 5, så 6,7 står kvar', mt(r'6{,}7\underline{4}8\approx6{,}7'))]
    return enkel(steg, '6,7')


def u_0_179(g):
    har(g, 'Avrunda 3,951 till en decimal.')
    steg = [li('Hundradelssiffran i 3,951 är 5, så tiondelen ska öka med 1', mt(r'3{,}9\underline{5}1')),
            li('Nio tiondelar plus en tiondel blir en hel', mt(r'3{,}9+0{,}1=4{,}0'),
               p('Nollan skrivs ut för att visa att talet är avrundat till en decimal.'))]
    return enkel(steg, '4,0')


def u_0_180(g):
    har(g, 'Avrunda 12,486 till två decimaler.')
    steg = [li('Två decimaler ska stå kvar, så tusendelssiffran 6 avgör', p('De två decimalerna är 4 och 8.')),
            li('6 avrundar uppåt, så hundradelssiffran 8 blir 9', mt(r'12{,}48\underline{6}\approx12{,}49'))]
    return enkel(steg, '12,49')


def u_0_181(g):
    har(g, 'Avrunda 0,0746 till tre decimaler.')
    steg = [li('Tredje decimalen i 0,0746 är 4 och fjärde decimalen är 6',
               p('Räkna från decimaltecknet: 0, 7, 4 och sedan 6.')),
            li('Sexan avrundar uppåt, så 4 blir 5', mt(r'0{,}074\underline{6}\approx0{,}075'))]
    return enkel(steg, '0,075')


def u_0_182(g):
    har(g, 'Avrunda 3 748 till närmaste hundratal.')
    steg = [li('3 748 ligger mellan hundratalen 3 700 och 3 800', p('Tiotalssiffran 4 avgör vilket som ligger närmast.')),
            li('4 är mindre än 5, så det blir 3 700', mt(r'3\,7\underline{4}8\approx3\,700'),
               p('Avståndet till 3 700 är 48 och till 3 800 är 52.'))]
    return enkel(steg, '3 700')


def u_0_183(g):
    har(g, 'Avrunda 8 651 till närmaste tusental.')
    steg = [li('8 651 ligger över mitten 8 500 mellan 8 000 och 9 000', mt(r'8\,651\gt8\,500')),
            li('Hundratalssiffran 6 avrundar uppåt till 9 000', mt(r'8\,\underline{6}51\approx9\,000'))]
    return enkel(steg, '9 000')


def u_0_184(g):
    har(g, 'Avrunda 149,6 till närmaste tiotal.')
    steg = [li('149,6 ligger mellan tiotalen 140 och 150', p('Entalssiffran 9 avgör.')),
            li('9 avrundar uppåt, så det blir 150', mt(r'14\underline{9}{,}6\approx150'),
               p('Avståndet till 150 är bara 0,4.'))]
    return enkel(steg, '150')


def u_0_185(g):
    har(g, 'Avrunda 0,9984 till två decimaler.')
    steg = [li('Tusendelssiffran i 0,9984 är 8, så hundradelen ska öka med 1', mt(r'0{,}99\underline{8}4')),
            li('0,99 plus en hundradel blir 1,00', mt(r'0{,}99+0{,}01=1{,}00'),
               p('Nollorna skrivs ut för att visa att talet är avrundat till två decimaler.'))]
    return enkel(steg, '1,00')


def u_0_186(g):
    har(g, 'Leo avrundar 15,049 först till två decimaler och sedan till en decimal och får 15,1.')
    steg = [li('Hundradelssiffran 4 avgör avrundningen av 15,049 till en decimal',
               mt(r'15{,}0\underline{4}9\approx15{,}0')),
            li('Leos första avrundning flyttar talet upp till 15,05', mt(r'15{,}049\approx15{,}05'),
               mt(r'15{,}05\approx15{,}1'),
               p('Mellanavrundningen ändrar resultatet. Avrunda därför direkt till den noggrannhet som efterfrågas.'))]
    return enkel(steg, '15,0 är rätt eftersom hundradelssiffran i ursprungstalet är 4.')


def u_0_189(g):
    har(g, 'Avrunda 2,675 till två decimaler.')
    steg = [li('Tusendelssiffran i 2,675 är 5', p('Talet ligger precis mitt mellan 2,67 och 2,68.')),
            li('En femma avrundar uppåt, så 7 blir 8', mt(r'2{,}67\underline{5}\approx2{,}68'))]
    return enkel(steg, '2,68')


def u_0_717(g):
    har(g, 'Avrunda 3,4567 till två decimaler.')
    steg = [li('Två decimaler i 3,4567: tredje decimalen 6 avgör', p('De två decimalerna som ska stå kvar är 4 och 5.')),
            li('6 avrundar uppåt, så 5 blir 6', mt(r'3{,}45\underline{6}7\approx3{,}46'))]
    return enkel(steg, '3,46', 'Vilken siffra står på tredje decimalplatsen i 3,4567?')


def u_0_718(g):
    har(g, 'Avrunda 12,849 till en decimal.')
    steg = [li('Andra decimalen i 12,849 är 4', p('Den avgör avrundningen till en decimal. Nian efter den spelar ingen roll.')),
            li('4 är mindre än 5, så 12,8 står kvar', mt(r'12{,}8\underline{4}9\approx12{,}8'))]
    return enkel(steg, '12,8', 'Bara en siffra avgör. Vilken siffra kommer direkt efter 8 i 12,849?')


def u_0_719(g):
    har(g, 'Avrunda 7,95 till en decimal.')
    steg = [li('Andra decimalen i 7,95 är 5, så tiondelen ska öka med 1', mt(r'7{,}9\underline{5}')),
            li('Nio tiondelar plus en tiondel blir en hel', mt(r'7{,}9+0{,}1=8{,}0'),
               p('Nollan visar att talet är avrundat till en decimal.'))]
    return enkel(steg, '8,0', 'Femman avrundar uppåt. Vad blir 7,9 om du lägger till en tiondel?')


def u_0_720(g):
    har(g, 'Avrunda 0,0649 till tre decimaler.')
    steg = [li('Tre decimaler i 0,0649 är 0,064, och fjärde decimalen är 9', mt(r'0{,}064\underline{9}')),
            li('9 avrundar uppåt, så 0,064 blir 0,065', mt(r'0{,}064\underline{9}\approx0{,}065'))]
    return enkel(steg, '0,065', 'Tre decimaler ger 0,064. Vilken siffra kommer efter dem?')


def u_0_721(g):
    har(g, 'Avrunda 2,998 till två decimaler.')
    steg = [li('Tredje decimalen i 2,998 är 8, så hundradelen ska öka med 1', mt(r'2{,}99\underline{8}')),
            li('2,99 plus en hundradel blir 3,00', mt(r'2{,}99+0{,}01=3{,}00'),
               p('Nollorna visar att talet är avrundat till två decimaler.'))]
    return enkel(steg, '3,00', 'Vad blir 2,99 om du lägger till en hundradel?')


def u_0_722(g):
    har(g, 'Avrunda 12 849 till närmaste hundratal.')
    return ers(g, _=[rub('Hitta närmaste hundratal', '12 849 ligger mellan 12 800 och 12 900'),
                     rub('Jämför avstånden', '49 till 12 800 men 51 till 12 900')])


def u_0_723(g):
    har(g, 'Avrunda 4650 till närmaste tusental.')
    return dict(ers(g, _=[rub('Hitta närmaste tusental', '4650 ligger mellan 4000 och 5000'),
                          rub('Jämför avstånden', '650 till 4000 men 350 till 5000')]),
                ledtrad=p('Ligger 4650 över eller under mitten 4500?'))


def u_0_724(g):
    har(g, 'Avrunda 38 472 till närmaste tiotal.')
    return dict(ers(g, _=[rub('Hitta närmaste tiotal', '38 472 ligger mellan 38 470 och 38 480'),
                          rub('Jämför avstånden', '2 till 38 470 men 8 till 38 480')]),
                ledtrad=p('Titta på entalssiffran i 38 472. Är den mindre än 5?'))


def u_0_725(g):
    har(g, 'Avrunda 995 till närmaste tiotal.')
    return dict(ers(g, _=[rub('Hitta närmaste tiotal', '995 ligger mellan 990 och 1000'),
                          rub('Jämför avstånden', '995 ligger precis i mitten och avrundas uppåt')]),
                ledtrad=p('Vilka tiotal ligger på var sin sida om 995? Vad gäller när talet ligger precis mitt emellan?'))


def u_0_726(g):
    har(g, 'Avrunda 149 999 till närmaste tusental.')
    return dict(ers(g, _=[rub('Hitta närmaste tusental', '149 999 ligger mellan 149 000 och 150 000'),
                          rub('Jämför avstånden', '999 till 149 000 men bara 1 till 150 000')]),
                ledtrad=p('Hur långt är det från 149 999 upp till nästa tusental?'))


def u_0_727(g):
    har(g, 'Vilket tal avrundas inte till 3,2 när du avrundar till närmaste tiondel?')
    return dict(ers(g, _=[rub('Avrunda varje alternativ till tiondelar',
                              'Tal från 3,15 upp till 3,25 avrundas till 3,2, men inte 3,26')]),
                ledtrad=p('Vilket är det minsta och det största tal som avrundas till 3,2?'))


def u_0_728(g):
    har(g, 'Vilket tal avrundas inte till 50 när du avrundar till närmaste tiotal?')
    return dict(ers(g, _=[rub('Avrunda varje alternativ till tiotal',
                              'Tal från 45 upp till 55 avrundas till 50, men inte 44')]),
                ledtrad=p('Pröva alternativen ett i taget. Vilket av dem ligger närmare 40 än 50?'))


def u_0_900(g):
    har(g, 'En vara kostar 38,60 kr.')
    return ers(g, _=[rub(MALL, '0,60 kr är mer än en halv krona, så det blir 39 kr')])


def u_0_901(g):
    har(g, 'Uppsala kommun hade 242 140 invånare ett visst år.')
    steg = [li('Tusentalssiffran i 242 140 är 2, och hundratalssiffran efter den är 1', mt(r'242\,\underline{1}40')),
            li('1 är mindre än 5, så det blir 242 000', mt(r'242\,140\approx242\,000'))]
    return enkel(steg, '242 000 invånare')


def u_0_902(g):
    har(g, r'Avrunda \(\pi\) till tre decimaler.')
    steg = [li('Fjärde decimalen i 3,14159… är 5', p('De tre decimalerna som ska stå kvar är 1, 4 och 1.')),
            li('Femman avrundar uppåt, så 3,141 blir 3,142', mt(r'3{,}141\underline{5}9\ldots\approx3{,}142'))]
    return enkel(steg, '3,142')


def u_0_903(g):
    har(g, r'Beräkna \(7\div3\) och avrunda till två decimaler.')
    return ers(g, _=[rub('Dividera', 'Dela 7 med 3'),
                     rub(MALL, 'Tredje decimalen är 3, så 2,33 står kvar')])


def u_0_908(g):
    har(g, 'Avrunda 19,996 till två decimaler.')
    steg = [li('Tredje decimalen i 19,996 är 6, så hundradelen ska öka med 1', mt(r'19{,}99\underline{6}')),
            li('19,99 plus en hundradel blir 20,00', mt(r'19{,}99+0{,}01=20{,}00'),
               p('Nollorna skrivs ut för att visa att talet är avrundat till två decimaler.'))]
    return enkel(steg, '20,00')


def u_0_995(g):
    har(g, 'Ett maratonlopp är 42,195 km långt.')
    return ers(g, _=[rub(MALL, 'Tiondelssiffran i 42,195 är 1, så det blir 42 km')])


def u_0_996(g):
    har(g, 'En cykel kostar 1 849 kr.')
    steg = [li('1 849 kr ligger mellan 1 800 kr och 1 900 kr', p('Tiotalssiffran 4 avgör.')),
            li('4 är mindre än 5, så det blir 1 800 kr', mt(r'1\,8\underline{4}9\approx1\,800'))]
    return enkel(steg, '1 800 kr')


def u_0_997(g):
    har(g, 'Dosen av ett läkemedel är 0,125 mg per kilogram kroppsvikt.')
    steg = [li(r'Dos per kilogram gånger vikten: \(0{,}125\cdot67\)', mt(r'0{,}125\cdot67=8{,}375\ \text{mg}')),
            li('Hundradelssiffran 7 avrundar uppåt till 8,4 mg', mt(r'8{,}3\underline{7}5\approx8{,}4'))]
    return enkel(steg, '8,4 mg', 'Multiplicera dosen per kilogram med vikten. Avrunda sedan till en decimal.',
                 t='Dosen av ett läkemedel är 0,125 mg per kilogram kroppsvikt, och dosen avrundas till tiondels '
                   'milligram. Hur många milligram ska en patient som väger 67 kg få?',
                 **{'rättSvar': 8.4})


def u_0_1000(g):
    har(g, 'Avrunda 4,4449 till en decimal.')
    steg = [li('Hundradelssiffran i 4,4449 är 4', p('Bara siffran direkt efter tiondelen avgör.')),
            li('4 är mindre än 5, så det blir 4,4', mt(r'4{,}4\underline{4}49\approx4{,}4')),
            li('Avrunda inte i flera steg',
               p('4,4449 → 4,445 → 4,45 → 4,5 ger fel svar, eftersom varje steg flyttar talet lite uppåt.'))]
    return enkel(steg, '4,4')


def u_0_1002(g):
    har(g, 'Bensinen kostar 19,87 kr per liter.')
    return ers(g, _=[rub('Pris per liter gånger antal liter', r'Priset: \(19{,}87\cdot43{,}56\)'),
                     rub(MALL, 'Tiondelssiffran 5 avrundar uppåt till 866 kr')])


# --- Provvarianter (parallella frågor behålls) --------------------------------------------------------------------

def u_0_1085(g):
    har(g, 'Avrunda 5,7362 till en decimal.')
    steg = [li('Hundradelssiffran i 5,7362 är 3', p('Den står direkt efter tiondelen 7.')),
            li('3 är mindre än 5, så 5,7 står kvar', mt(r'5{,}7\underline{3}62\approx5{,}7'))]
    return enkel(steg, '5,7', 'Vilken siffra står på hundradelsplatsen i 5,7362?')


def u_0_1086(g):
    har(g, 'Avrunda 8,264 till en decimal.')
    steg = [li('Hundradelssiffran i 8,264 är 6', p('Den står direkt efter tiondelen 2.')),
            li('6 avrundar uppåt, så 2 blir 3', mt(r'8{,}2\underline{6}4\approx8{,}3'))]
    return enkel(steg, '8,3', 'Är hundradelssiffran i 8,264 mindre än 5 eller minst 5?')


def u_0_1087(g):
    har(g, 'Avrunda 12,4586 till två decimaler.')
    steg = [li('Tusendelssiffran i 12,4586 är 8', p('Den står direkt efter hundradelen 5.')),
            li('8 avrundar uppåt, så 5 blir 6', mt(r'12{,}45\underline{8}6\approx12{,}46'))]
    return enkel(steg, '12,46', 'Två decimaler ska stå kvar: 12,45. Vilken siffra kommer efter dem?')


def u_0_1115(g):
    har(g, 'Ett tal avrundas till en decimal och blir 6,4.')
    steg = [li('Gränsen mot 6,3 ligger en halv tiondel under 6,4', mt(r'6{,}4-0{,}05=6{,}35')),
            li('6,35 avrundas uppåt till 6,4', p('Allt under 6,35 avrundas i stället till 6,3.'))]
    return enkel(steg, '6,35', 'Vilket tal ligger mitt emellan 6,3 och 6,4?')


def u_0_1116(g):
    har(g, 'Ett tal avrundas till en decimal och blir 7,8.')
    steg = [li('Mitten mellan 7,7 och 7,8 är 7,75', mt(r'7{,}8-0{,}05=7{,}75')),
            li('Från 7,75 avrundas talet uppåt till 7,8', p('7,74 avrundas till 7,7.'))]
    return enkel(steg, '7,75', 'Vilket tal ligger mitt emellan 7,7 och 7,8?')


def u_0_1117(g):
    har(g, 'Ett tal avrundas till två decimaler och blir 2,76.')
    steg = [li('Två decimaler: gränsen ligger en halv hundradel under 2,76', mt(r'2{,}76-0{,}005=2{,}755')),
            li('2,755 är det minsta tal som avrundas till 2,76', p('2,754 avrundas till 2,75.'))]
    return enkel(steg, '2,755', 'Vilket tal ligger mitt emellan 2,75 och 2,76?')


# --- Mängdträningen 0.1377–0.1380 (rubrikerna med siffror är låsta) --------------------------------------------------

def u_0_1377(g):
    har(g, r'a) Avrunda \(4{,}62\) till heltal.')
    return lt_delar(g, a='Ligger 4,62 närmare 4 eller 5?',
                    c='Två decimaler i 0,0657 ger 0,06. Vilken siffra kommer efter dem?',
                    d='Vad blir 3,99 om du lägger till en hundradel?')


def u_0_1379(g):
    har(g, r'a) Avrunda \(9{,}95\) till en decimal.')
    return lt_delar(g, a='Hundradelssiffran är 5. Vad blir 9,9 om du lägger till en tiondel?')


def u_0_1380(g):
    har(g, r'Avrunda \(64{,}55\) till heltal.')
    return dict(ledtrad=p('Vilken siffra står direkt efter entalssiffran i 64,55?'))


# --- Värdesiffror ---------------------------------------------------------------------------------------------------

def u_0_729(g):
    har(g, 'Avrunda 0,004567 till två värdesiffror.')
    return ers(g, _=[rub('Hitta de två första värdesiffrorna', 'De två första värdesiffrorna i 0,004567 är 4 och 5'),
                     rub('Använd nästa siffra för avrundningen', 'Nästa siffra är 6, så 5 blir 6')])


def u_0_730(g):
    har(g, 'Avrunda 28 460 till två värdesiffror.')
    return dict(ers(g, _=[rub('Hitta de två första värdesiffrorna', 'De två första värdesiffrorna i 28 460 är 2 och 8'),
                          rub('Använd nästa siffra för avrundningen', 'Nästa siffra är 4, så 28 står kvar')]),
                ledtrad=p('Vilken siffra kommer efter 2 och 8? Vad skriver du på de platser som tas bort?'))


def u_0_731(g):
    har(g, 'Avrunda 0,2081 till tre värdesiffror.')
    return ers(g, _=[rub('Hitta de tre första värdesiffrorna', 'De tre första värdesiffrorna i 0,2081 är 2, 0 och 8'),
                     rub('Använd nästa siffra för avrundningen', 'Nästa siffra är 1, så 0,208 står kvar')])


def u_0_904(g):
    har(g, 'Hur många värdesiffror har talet 0,05020?')
    steg = [li('Nollorna före 5 i 0,05020 räknas inte', p('De visar bara var decimaltecknet står.')),
            li('Nollan mellan 5 och 2 och nollan i slutet räknas',
               p('Värdesiffrorna är 5, 0, 2 och 0. Den sista nollan visar att talet är angivet med fem decimaler.'))]
    return enkel(steg, '4')


def u_0_905(g):
    har(g, 'Avrunda 0,003 81 till två värdesiffror.')
    steg = [li('De två första värdesiffrorna i 0,003 81 är 3 och 8', p('Nollorna i början räknas inte.')),
            li('Nästa siffra är 1, så 0,0038 står kvar', mt(r'0{,}0038\underline{1}\approx0{,}0038'))]
    return enkel(steg, '0,0038')


def u_0_998(g):
    har(g, 'Sveriges area är 528 447 km².')
    steg = [li('De två första värdesiffrorna i 528 447 är 5 och 2', p('Siffran efter dem är 8.')),
            li('8 avrundar uppåt, så 52 blir 53', mt(r'528\,447\approx530\,000'),
               p('Nollorna fyller ut platserna så att talet behåller sin storlek.'))]
    return enkel(steg, '530 000 km²')


def u_0_999(g):
    har(g, 'Ljusets hastighet är 299 792 458 m/s.')
    steg = [li('De tre första värdesiffrorna i 299 792 458 är 2, 9 och 9', p('Siffran efter dem är 7.')),
            li('7 avrundar uppåt, så 299 blir 300', mt(r'299\,792\,458\approx300\,000\,000'),
               p(r'I grundpotensform syns de tre värdesiffrorna: \(3{,}00\cdot10^8\).'))]
    return enkel(steg, '300 000 000 m/s')


# --- Gränser vid avrundning -----------------------------------------------------------------------------------------

def u_0_187(g):
    har(g, 'Ett positivt tal skrivs med exakt två decimaler och avrundas till 240')
    steg = [li('Mitten mellan 239 och 240 är 239,5', mt(r'\frac{239+240}{2}=239{,}5')),
            li('239,50 avrundas uppåt till 240', p('239,49 avrundas i stället till 239.'))]
    return enkel(steg, '239,50')


def u_0_188(g):
    har(g, 'Ett avstånd anges till 7 400 m efter avrundning till närmaste hundratal meter.')
    steg = [li('Mitten mellan 7 400 m och 7 500 m är 7 450 m', p('Från 7 450 m avrundas avståndet uppåt till 7 500 m.')),
            li('Största hela antalet meter under 7 450 m', mt(r'7\,450-1=7\,449'))]
    return enkel(steg, '7 449 m')


def u_0_190(g):
    har(g, 'Vilket positivt tal avrundas till 99 000 vid avrundning till närmaste tusental?')
    steg = [li('Tal från 98 500 upp till 99 500 avrundas till 99 000', mt(r'98\,500\le x\lt99\,500'),
               p('99 500 ligger mitt mellan 99 000 och 100 000 och avrundas uppåt till 100 000.')),
            li('Bara 98 750 ligger inom gränserna',
               p('98 490 är under 98 500 och avrundas till 98 000. 99 500 och 99 501 avrundas till 100 000.'))]
    return enkel(steg, '98 750')


def u_0_191(g):
    har(g, 'En längd är 0,4449 m. Den avrundas till 0,445 m.')
    steg = [li('Skriv 0,445 med fyra decimaler: 0,4450', p('Då har båda längderna lika många decimaler.')),
            li('Subtrahera den verkliga längden från den avrundade', mt(r'0{,}4450-0{,}4449=0{,}0001\ \text{m}'))]
    return enkel(steg, '0,0001 m')


def u_0_192(g):
    har(g, 'Ett tal har avrundats till 1 250.')
    steg = [li('Avrundat till heltal: felet är högst 0,5', p('1 250 kan till exempel komma från 1 249,6.')),
            li('Avrundat till tiotal: felet är högst 5', p('1 250 kan också komma från 1 245.')),
            li('Samma tal, olika felgränser',
               p('Talet 1 250 visar inte vilken noggrannhet som användes. Det är den informationen som behövs.'))]
    return enkel(steg, 'Vilken noggrannhet talet avrundades till.')


def u_0_193(g):
    har(g, 'Två positiva längder avrundas var för sig till närmaste tiondels meter.')
    steg = [li('En avrundning till tiondels meter ändrar längden med högst 0,05 m',
               p('Den verkliga längden ligger högst en halv tiondel från det avrundade värdet.')),
            li('Två fel åt samma håll läggs ihop', mt(r'0{,}05+0{,}05=0{,}10\ \text{m}'),
               p('Om felen går åt olika håll tar de i stället delvis ut varandra.')),
            li('Exempel: 1,25 m och 2,35 m avrundas båda uppåt', mt(r'1{,}25+2{,}35=3{,}60'),
               mt(r'1{,}3+2{,}4=3{,}70'), p('Felet är 0,10 m, så gränsen kan nås.'))]
    return enkel(steg, 'Felet i summan är högst 0,10 m, eftersom varje avrundning ger högst 0,05 m fel och båda '
                       'felen kan gå åt samma håll. Exempel: 1,25 m och 2,35 m.')


def u_0_592(g):
    har(g, 'Metod II: först till närmaste tiondel, sedan till närmaste heltal.')
    steg = [li('Metod I byter från 7 till 8 vid 7,5', p(r'Metod I ger 7 när \(x\lt7{,}5\) och 8 när \(x\ge7{,}5\).')),
            li('Metod II byter redan vid 7,45',
               p('Metod II ger 8 när den första avrundningen blir minst 7,5. 7,45 avrundas till 7,5, men tal under '
                 '7,45 ger högst 7,4.')),
            li(r'Olika resultat när \(7{,}45\le x\lt7{,}5\)', mt(r'7{,}45\le x\lt7{,}5'),
               p('Vid 7,45 ger metod I svaret 7 och metod II svaret 8, så den undre gränsen ingår. Vid 7,5 ger båda '
                 'svaret 8, så den övre gränsen ingår inte.')),
            li(r'Generellt: \(n+0{,}45\le x\lt n+0{,}5\)', mt(r'n+0{,}45\le x\lt n+0{,}5'),
               p(r'Metod I ger \(n+1\) från \(n+0{,}5\), metod II redan från \(n+0{,}45\). Resonemanget är detsamma '
                 r'för varje heltal \(n\).')),
            li('Metod II ger aldrig ett mindre heltal',
               p(r'Under \(n+0{,}45\) ger båda \(n\). Mellan gränserna ger metod II \(n+1\) och metod I \(n\). Från '
                 r'\(n+0{,}5\) ger båda \(n+1\). Fallen täcker hela intervallet.'))]
    svar = (r'Resultaten skiljer sig precis när \(7{,}45\le x\lt7{,}5\), generellt när \(n+0{,}45\le x\lt n+0{,}5\). '
            'Metod II kan aldrig ge ett mindre heltal än metod I.')
    s = (facit(steg, svar)
         + p('<strong>Kontrollera ditt resonemang:</strong> Har du rätt gränser, motiverat vilka som ingår och visat '
             'varför metod II aldrig ger ett mindre svar?')
         + p('<strong>Kommunikation (1 A-poäng).</strong> Lösningen använder tydliga beteckningar och redovisar hur de '
             'avgörande leden leder fram till slutsatsen.'))
    return dict(s=s)


def u_0_906(g):
    har(g, 'Vilket av talen avrundas till 6,0 när du avrundar till en decimal?')
    steg = [li('Tal från 5,95 upp till 6,05 avrundas till 6,0', mt(r'5{,}95\le x\lt6{,}05')),
            li('Bara 5,96 ligger inom gränserna',
               p('5,94 avrundas till 5,9. Både 6,05 och 6,1 avrundas till 6,1.'))]
    return enkel(steg, '5,96')


def u_0_907(g):
    har(g, 'En bräda är 2,4 m lång, avrundat till en decimal.')
    steg = [li('Gränsen mellan 2,3 m och 2,4 m är 2,35 m',
               p('Längder från 2,35 m upp till (men inte med) 2,45 m avrundas till 2,4 m.')),
            li('2,35 m avrundas uppåt till 2,4 m', p('En kortare längd, till exempel 2,34 m, avrundas till 2,3 m.'))]
    return enkel(steg, '2,35 m')


def u_0_909(g):
    har(g, r'Kim räknar ut \(12{,}6\cdot3{,}4\) genom att först avrunda båda talen till heltal.')
    steg = [li('Kim avrundar 12,6 till 13 och 3,4 till 3', mt(r'13\cdot3=39')),
            li(r'Exakt: \(12{,}6\cdot3{,}4\)', mt(r'12{,}6\cdot3{,}4=42{,}84')),
            li('Kims svar är 3,84 för litet', mt(r'42{,}84-39=3{,}84'))]
    return enkel(steg, '3,84')


def u_0_910(g):
    har(g, 'Böcker som är 3,8 cm tjocka, avrundat till millimeter')
    steg = [li('3,8 cm avrundat till millimeter: tjockleken är under 3,85 cm',
               p('Allt från 3,75 cm upp till nästan 3,85 cm avrundas till 3,8 cm.')),
            li('Räkna med den största tjockleken, 3,85 cm', mt(r'\frac{80}{3{,}85}\approx20{,}8'),
               p('Med så tjocka böcker ryms 20 hela böcker.')),
            li('Med 3,8 cm verkar 21 böcker rymmas, men det är inte säkert', mt(r'21\cdot3{,}85=80{,}85'),
               p('21 tjocka böcker kan alltså bli längre än 80 cm.'))]
    return enkel(steg, '20 böcker')


def u_0_911(g):
    har(g, 'Ett tal avrundas till heltal och blir 15. Samma tal avrundas till tiotal och blir 20.')
    steg = [li('Avrundat till heltal 15: från 14,5 upp till 15,5', mt(r'14{,}5\le x\lt15{,}5')),
            li('Avrundat till tiotal 20: från 15 upp till 25', mt(r'15\le x\lt25')),
            li('Båda villkoren gäller från 15 upp till 15,5', p('Det minsta talet med en decimal där är 15,0.'))]
    return enkel(steg, '15,0')


def u_0_912(g):
    har(g, 'En rektangel har måtten 4,6 cm och 2,8 cm, avrundat till närmaste millimeter.')
    steg = [li('Största möjliga mått: nästan 4,65 cm och 2,85 cm',
               p('Avrundat till millimeter kan varje mått vara upp till en halv millimeter längre.')),
            li(r'Arean blir högst \(4{,}65\cdot2{,}85\)', mt(r'4{,}65\cdot2{,}85=13{,}2525\approx13{,}25'))]
    return enkel(steg, '13,25 cm²')


def u_0_913(g):
    har(g, 'Fem vänner delar en restaurangnota på 1 243 kr.')
    steg = [li('Varje persons del av 1 243 kr', mt(r'\frac{1\,243}{5}=248{,}60\ \text{kr}')),
            li('Avrundat uppåt betalar var och en 249 kr', mt(r'5\cdot249=1\,245\ \text{kr}')),
            li('Jämför med notan', mt(r'1\,245-1\,243=2\ \text{kr}'))]
    return enkel(steg, '2 kr')


def u_0_914(g):
    har(g, r'Talet \(x\) blir 3,7 när det avrundas till en decimal.')
    steg = [li(r'\(x\) avrundas till 3,7: \(3{,}65\le x\lt3{,}75\)', mt(r'3{,}65\le x\lt3{,}75')),
            li(r'Dubbla gränserna för \(2x\)', mt(r'7{,}30\le 2x\lt7{,}50')),
            li(r'Tre möjliga avrundningar av \(2x\)',
               p('Från 7,30 till 7,35 blir det 7,3, från 7,35 till 7,45 blir det 7,4 och från 7,45 till 7,50 blir '
                 'det 7,5.'))]
    return enkel(steg, '3 (7,3, 7,4 eller 7,5)')


def u_0_1001(g):
    har(g, 'En sträcka anges till 12,4 km, avrundat till närmaste 100 m.')
    steg = [li('Avrundat till närmaste 100 m: från 12,35 km upp till 12,45 km',
               p('Den verkliga längden ligger högst en halv hundrameter från 12,4 km.')),
            li('Halva 100 m är 50 m', mt(r'\frac{100}{2}=50\ \text{m}'))]
    return enkel(steg, '50 m')


def u_0_1003(g):
    har(g, 'Vilket är det största talet med två decimaler som blir 7 när det avrundas till heltal?')
    steg = [li('Tal från 6,5 upp till (men inte med) 7,5 avrundas till 7', mt(r'6{,}5\le x\lt7{,}5')),
            li('Största talet med två decimaler under 7,5', p('7,50 avrundas till 8, så talet är en hundradel mindre.'),
               mt(r'7{,}50-0{,}01=7{,}49'))]
    return enkel(steg, '7,49')


def u_0_1005(g):
    har(g, 'Ett heltal blir 3 400 när det avrundas till två värdesiffror.')
    return ers(g, _=[rub('Vilka heltal avrundas till 3 400 med två värdesiffror?',
                         'Heltalen från 3 350 till 3 449 avrundas till 3 400'),
                     rub('Räkna talen', 'Antalet heltal från 3 350 till 3 449')])


def u_0_1075(g):
    har(g, 'Ett rektangulärt golv mäts till 4,3 m gånger 3,7 m.')
    steg = [li('Avrundat till decimeter: varje mått kan vara 0,05 m fel',
               p('Längden ligger mellan 4,25 m och 4,35 m och bredden mellan 3,65 m och 3,75 m.')),
            li('Minsta arean: de minsta måtten', mt(r'4{,}25\cdot3{,}65=15{,}5125\approx15{,}51')),
            li('Största arean: de största måtten', mt(r'4{,}35\cdot3{,}75=16{,}3125\approx16{,}31'),
               p(r'Den beräknade arean \(4{,}3\cdot3{,}7=15{,}91\) m² kan alltså vara fel med ungefär 0,4 m². Därför '
                 'ska arean inte anges med fler värdesiffror än måtten.'))]
    return enkel(steg, 'Mellan cirka 15,51 m² och 16,31 m²')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
