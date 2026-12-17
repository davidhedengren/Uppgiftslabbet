r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `uppskattning_overslag` (Uppskattning och överslag, 42 uppgifter).
Fjärde området i kapitel 7.

Brister:
- Mallrubriken ”Överslag: avrunda talen så att räkningen går att göra i huvudet” stod i elva facit, och 7.174, 7.176,
  7.179, 7.181 och 7.183 hade mallfacit som började med ”Metod: …” och slutade med ”Andra närliggande avrundningar
  …”. 7.430–7.434 delade ledtråden ”Avrunda till jämna tal …”, och 7.436–7.441 delade ”Gör ett snabbt överslag …”,
  också i 7.438 och 7.441 där inget ska räknas. Ungefär hälften av facit saknade rubriker. Nu har varje steg en rubrik
  som säger vilka tal som avrundas och varför.
- Trasiga formler: ”2 000 k r” (7.177) och ”270 k r” (7.439).
- Sex kort hade överslaget 10 000 (47 · 198, 48 · 197, 198 · 49, 203 · 49, 198 · 51 och fakturan 9 847 kr). Fyra har
  nya tal och sammanhang:

  | Uppgift | Nu | Överslag |
  |---|---|---|
  | 7.108 | faktura på 4 847 kr | 5 000 kr |
  | 7.109 | \(6{,}9\cdot51\) | 350 |
  | 7.111 | 389 + 612 + 197 (en summa) | 1 200 |
  | 7.174 | 28 miniräknare för 149 kr styck | 4 500 kr |
  | 7.181 | 296 lådor med 12 produkter | 3 600 |

- 7.16 godtog bara exakt 10 000. Nu godtas överslag mellan 9 000 och 11 000 (till exempel 47 · 200 = 9 400).
- Avrundningskrav i uppgiftstexten (7.541) och i kgInstruktion (7.785) är borttagna.
- Låsta värden behålls: 7.178 (godtar 20–30 liter) och 7.435 (fellogg-2026-11-04-0757), verktygen i 7.104, 7.105
  och 7.541 (ma1-verktyg-2026-10-15) och 7.785–7.788 (ma1-niva3-omgang-b-2026-10-25). 7.437, 7.786, 7.787 och 7.788
  hade redan bra facit och är orörda.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-uppskattning-overslag-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'uppskattning_overslag'


def ovs(varde, tol, enhet=None):
    d = dict(rättSvar=varde, tolerans=tol, svarFormat='numeriskt')
    if enhet:
        d['svarEnhet'] = enhet
    return d


def bt(g, *par):
    t = g['t']
    for gammal, ny in par:
        mon = re.escape(gammal).replace(r'\ ', '[ \u00a0]')
        assert len(re.findall(mon, t)) == 1, (g['id'], gammal)
        t = re.sub(mon, lambda _m: ny, t)
    return t


# --- Överslag med ett tal som svar ---------------------------------------------------------------------------------

def u_7_04(g):
    har(g, 'Gör ett överslag för \\(\\frac{5980}{31}\\).')
    steg = [li('5 980 är nära 6 000 och 31 är nära 30', mt(r'\frac{5\,980}{31}\approx\frac{6\,000}{30}=200'))]
    return enkel(steg, 'Ungefär 200.')


def u_7_16(g):
    har(g, '47 delar kostar 198 kr styck.')
    steg = [li('47 är nära 50 och 198 är nära 200', mt(r'47\cdot198\approx50\cdot200=10\,000\text{ kr}')),
            li('Andra rimliga överslag', p('47 · 200 = 9 400 kr är också ett bra överslag. Det exakta värdet är '
                                           '9 306 kr.'))]
    return enkel(steg, 'Ungefär 10 000 kr.', **ovs(10000, 1000, 'kr'))


def u_7_102(g):
    har(g, 'Uppskatta 19 % av 510 utan exakt beräkning.')
    steg = [li('19 % är nära 20 % och 510 är nära 500', mt(r'0{,}20\cdot500=100')),
            li('20 % är en femtedel', mt(r'\frac{500}{5}=100'))]
    return enkel(steg, 'Ungefär 100.')


def u_7_106(g):
    har(g, 'Gör ett överslag för \\(398\\cdot21\\).')
    steg = [li('398 är nära 400 och 21 kr är nära 20 kr', mt(r'398\cdot21\approx400\cdot20=8\,000\text{ kr}'))]
    # Texten var nästan samma som 7.04 (validatorn: ”Mycket lik textmall”), så uppgiften har fått ett sammanhang.
    return enkel(steg, 'Ungefär 8 000 kr.', t='Ett café säljer 398 koppar kaffe för 21 kr styck under en vecka. Gör ett '
                 'överslag av vad kaffet ger i intäkt.', svarEnhet='kr')


def u_7_108(g):
    har(g, 'En faktura är 9 847 kr.')
    steg = [li('Jämför avståndet till varje alternativ', mt(r'5\,000-4\,847=153'), mt(r'4\,847-4\,000=847'),
               mt(r'6\,000-4\,847=1\,153')),
            li('Närmast är bäst', p('4 847 kr ligger närmast 5 000 kr.'))]
    return enkel(steg, '5 000 kr.', '4 847 ligger mellan 4 000 och 5 000. Vilket av dem är närmast?',
                 t='En faktura är på 4 847 kr. Vilket av 4 000 kr, 5 000 kr och 6 000 kr är bäst som snabbt överslag?',
                 **ovs(5000, 0, 'kr'))


def u_7_109(g):
    har(g, 'Gör ett snabbt överslag för \\(203\\cdot49\\).')
    steg = [li('6,9 är nära 7 och 51 är nära 50', mt(r'6{,}9\cdot51\approx7\cdot50=350'))]
    return enkel(steg, 'Ungefär 350.', 'Avrunda 6,9 till ett heltal och 51 till ett jämnt tiotal.',
                 t='Gör ett snabbt överslag för \\(6{,}9\\cdot51\\).', **ovs(350, 30))


def u_7_111(g):
    har(g, 'Gör ett överslag för \\(198\\cdot49\\) genom att avrunda till lämpliga tal.')
    steg = [li('Avrunda varje term till närmaste hundratal', mt(r'389+612+197\approx400+600+200')),
            li('Lägg ihop', mt(r'400+600+200=1\,200'))]
    return enkel(steg, 'Ungefär 1 200.', 'Avrunda varje tal till närmaste hundratal.',
                 t='Gör ett överslag för \\(389+612+197\\).', **ovs(1200, 100))


def u_7_174(g):
    har(g, 'En butik köper 48 varor för 197 kr styck.')
    steg = [li('28 är nära 30 och 149 är nära 150', mt(r'28\cdot149\approx30\cdot150=4\,500\text{ kr}')),
            li('Andra rimliga överslag', p('28 · 150 = 4 200 kr går också bra. Det exakta värdet är 4 172 kr.'))]
    return enkel(steg, 'Ungefär 4 500 kr.', 'Avrunda 149 kr till 150 kr. Ett antal nära 30 är lätt att räkna med.',
                 t='En skola köper 28 miniräknare för 149 kr styck. Gör ett rimligt överslag av kostnaden.',
                 **ovs(4500, 500, 'kr'))


def u_7_176(g):
    har(g, 'En tank rymmer 1 980 liter och fylls med cirka 49 liter per minut.')
    steg = [li('Fyllnadstid = volym / flöde', p('1 980 är nära 2 000 och 49 är nära 50.')),
            li('Dela de avrundade talen', mt(r't\approx\frac{2\,000}{50}=40\text{ min}'))]
    return enkel(steg, 'Ungefär 40 minuter.', svarEnhet='min')


def u_7_178(g):
    har(g, 'En resa är 398 km och bilen drar ungefär 0,61 liter per mil.')
    steg = [li('Gör sträckan till mil: 1 mil = 10 km', mt(r'398\text{ km}=39{,}8\text{ mil}\approx40\text{ mil}')),
            li('0,61 är nära 0,6', mt(r'40\cdot0{,}6=24\text{ liter}')),
            li('Andra rimliga överslag', p('Överslag mellan 20 och 30 liter godtas.'))]
    return enkel(steg, 'Ungefär 24 liter.', svarEnhet='liter')


def u_7_179(g):
    har(g, 'Ett lager har 2 970 artiklar.')
    steg = [li('9,8 % är nära 10 % och 2 970 är nära 3 000', mt(r'2\,970\cdot0{,}098\approx3\,000\cdot0{,}10')),
            li('10 % är en tiondel', mt(r'\frac{3\,000}{10}=300'))]
    return enkel(steg, 'Ungefär 300 artiklar.', svarEnhet='artiklar')


def u_7_181(g):
    har(g, 'En leverans består av 198 lådor med 51 produkter i varje.')
    steg = [li('296 är nära 300', mt(r'296\cdot12\approx300\cdot12=3\,600')),
            li('Rimligt?', p('Det exakta värdet är 3 552, så överslaget är bara lite för stort.'))]
    return enkel(steg, 'Ungefär 3 600 produkter.', 'Avrunda antalet lådor till ett jämnt hundratal.',
                 t='En leverans består av 296 lådor med 12 produkter i varje. Gör ett rimligt överslag av antalet '
                   'produkter.', **ovs(3600, 400, 'produkter'))


def u_7_183(g):
    har(g, 'Ett företag har 4 980 kunder och 2,1 % väntas säga upp tjänsten.')
    steg = [li('2,1 % är nära 2 % och 4 980 är nära 5 000', mt(r'4\,980\cdot0{,}021\approx5\,000\cdot0{,}02')),
            li('1 % av 5 000 är 50, så 2 % är dubbelt så mycket', mt(r'2\cdot50=100'))]
    return enkel(steg, 'Ungefär 100 kunder.', svarEnhet='kunder')


def u_7_430(g):
    har(g, 'Gör ett överslag: 19 plattor för 98 kr styck.')
    return enkel([li('19 är nära 20 och 98 kr är nära 100 kr', mt(r'20\cdot100=2\,000\text{ kr}'))], 'Ungefär 2 000 kr.',
                 'Vilket jämnt tiotal ligger nära 19? Vilket jämnt hundratal ligger nära 98?')


def u_7_431(g):
    har(g, 'Gör ett överslag: ett rum är 3,9 m × 5,1 m.')
    return enkel([li('3,9 är nära 4 och 5,1 är nära 5', mt(r'4\cdot5=20\text{ m}^2'))], 'Ungefär 20 m².',
                 'Arean är längd gånger bredd. Avrunda båda måtten till heltal.')


def u_7_432(g):
    har(g, 'Gör ett överslag: 312 liter fördelas på 29 dunkar.')
    return enkel([li('312 är nära 300 och 29 är nära 30', mt(r'\frac{300}{30}=10\text{ liter}'))], 'Ungefär 10 liter.',
                 'Välj tal som går jämnt upp när du delar.')


def u_7_433(g):
    har(g, 'Gör ett överslag: en arbetare tjänar 207 kr i timmen och arbetar 41 timmar.')
    return enkel([li('207 kr är nära 200 kr och 41 är nära 40', mt(r'200\cdot40=8\,000\text{ kr}'))],
                 'Ungefär 8 000 kr.', 'Lönen är timlön gånger antal timmar.')


def u_7_434(g):
    har(g, 'Gör ett överslag: 0,48 kg ost à 189 kr/kg.')
    return enkel([li('0,48 kg är nära ett halvt kilo och 189 kr är nära 200 kr', mt(r'0{,}5\cdot200=100\text{ kr}'))],
                 'Ungefär 100 kr.', 'Ett halvt kilo kostar hälften av kilopriset.')


def u_7_435(g):
    har(g, 'Gör ett överslag: 6 070 kr ska delas lika på 11 personer.')
    steg = [li('6 070 kr är nära 6 000 kr och 11 är nära 10', mt(r'\frac{6\,000}{10}=600\text{ kr}'))]
    return enkel(steg, 'Ungefär 600 kr per person.')


# --- Avrundade mått och säkra marginaler ---------------------------------------------------------------------------

def u_7_103(g):
    har(g, 'Ett rum uppmäts till 7,8 m × 4,6 m')
    steg = [li('Största möjliga mått', p('7,8 m kan vara nästan 7,85 m och 4,6 m nästan 4,65 m.')),
            li('Största möjliga area', mt(r'7{,}85\cdot4{,}65=36{,}5025\text{ m}^2')),
            li('5 % extra för spill', mt(r'36{,}5025\cdot1{,}05\approx38{,}33\text{ m}^2')),
            li('Antal paket, avrundat uppåt', mt(r'\frac{38{,}33}{0{,}42}\approx91{,}3'),
               p('91 paket räcker till 38,22 m², vilket inte räcker. 92 paket räcker till 38,64 m².'))]
    return enkel(steg, '92 paket.', svarEnhet='paket')


def u_7_107(g):
    har(g, 'En kartong är märkt 12,5 kg.')
    a = [li('Största möjliga massa per kartong', p('12,5 kg avrundat till närmaste 0,1 kg kan vara nästan 12,55 kg.')),
         li('84 kartonger i värsta fall', mt(r'84\cdot12{,}55=1\,054{,}2\text{ kg}'),
            p('Det är mer än 1 050 kg, så det går inte att garantera.'))]
    b = [li('Antal kartonger med den största massan', mt(r'\frac{1\,050}{12{,}55}\approx83{,}7')),
         li('Kontroll', mt(r'83\cdot12{,}55=1\,041{,}65\text{ kg}'), p('83 kartonger ryms alltid under gränsen.'))]
    return flerdel([('', a, 'Nej.', 'Hur mycket kan en kartong väga som mest, om 12,5 kg är avrundat?', ''),
                    ('', b, '83 kartonger.', 'Dela gränsen med den största möjliga massan per kartong.', '')], g=g)


def u_7_28(g):
    har(g, 'Längden 12,4 m och bredden 6,8 m är avrundade till närmaste tiondels meter.')
    steg = [li('Intervallen för de verkliga måtten', mt(r'12{,}35\le L\lt12{,}45'), mt(r'6{,}75\le B\lt6{,}85')),
            li('Omkretsen P = 2(L + B) i båda ändarna', mt(r'2(12{,}35+6{,}75)=38{,}2'),
               mt(r'2(12{,}45+6{,}85)=38{,}6'))]
    return enkel(steg, '38,2 m ≤ P &lt; 38,6 m.')


def u_7_785(g):
    har(g, 'Ett rum mäts till 4,6 m × 3,2 m.')
    steg = [li('Största möjliga mått', p('Ett mått som avrundats till 4,6 m kan vara upp till 4,65 m, och 3,2 m upp '
                                         'till 3,25 m.')),
            li('Största möjliga area', mt(r'4{,}65\cdot3{,}25=15{,}1125\approx15{,}11\text{ m}^2'))]
    # KG godtog inte ”15,11” mot det exakta 15,1125 (frågan gäller ett största värde), så 15,11 lagras med
    # toleransen 0,005. Då godtas 15,11, 15,1125 och 15,1 utan avrundningskrav i kgInstruktion.
    return enkel(steg, 'Ungefär 15,11 m².', kgInstruktion=None)


def u_7_529(g):
    har(g, 'Väggarna i ett rum ska målas två gånger.')
    steg = [li('Väggarnas yta = omkrets · takhöjd', mt(r'2\cdot(4{,}2+3{,}8)=16\text{ m}'),
               mt(r'16\cdot2{,}5=40\text{ m}^2')),
            li('Dra bort dörr och fönster', mt(r'40-4=36\text{ m}^2')),
            li('Två strykningar', mt(r'2\cdot36=72\text{ m}^2')),
            li('En liter räcker till 8 m²', mt(r'\frac{72}{8}=9\text{ liter}'),
               p('I praktiken köper man lite extra, till exempel två burkar på 5 liter.'))]
    return enkel(steg, 'Ungefär 9 liter.', svarEnhet='liter')


def u_7_541(g):
    har(g, 'En kollega har räknat ut att det behövs 9 444 kakelplattor')
    steg = [li('Överslag: en platta är ungefär 0,1 m²', p('85 m² kräver då ungefär 850 plattor, så 9 444 är ungefär '
                                                         'tio gånger för många.')),
            li('En plattas area', mt(r'0{,}30\cdot0{,}30=0{,}09\text{ m}^2')),
            li('Antal plattor, avrundat uppåt', mt(r'\frac{85}{0{,}09}\approx944{,}4'),
               p('944 plattor räcker inte riktigt, så det behövs 945.')),
            li('Kollegans fel', p('Kollegan räknade troligen med 0,009 m² per platta, alltså fel med en tiopotens.'))]
    return dict(enkel(steg, '945 plattor.', svarEnhet='plattor'), t=bt(g, (' Avrunda uppåt till helt antal.', '')))


# --- Flerval och resonemang ----------------------------------------------------------------------------------------

def u_7_15(g):
    har(g, 'En vägg är 7,8 m bred och 2,4 m hög.')
    steg = [li('Överslag av väggens area', mt(r'7{,}8\cdot2{,}4\approx8\cdot2{,}5=20\text{ m}^2')),
            li('En burk räcker till', mt(r'2{,}5\cdot9=22{,}5\text{ m}^2')),
            li('Kontroll med exakta mått', mt(r'7{,}8\cdot2{,}4=18{,}72\text{ m}^2'),
               p('18,72 m² är mindre än 22,5 m², så en burk räcker.'))]
    return enkel(steg, 'Väggen är ungefär 20 m², en burk täcker 22,5 m², exakt area är 18,72 m², så en burk räcker.')


def u_7_104(g):
    har(g, 'Gör överslagsräkning genom att avrunda till lämpliga tal.')
    steg = [li('a) 612 är nära 600 och 0,48 är nära 0,5', mt(r'600\cdot0{,}5=300')),
            li('b) Avrunda varje term till närmaste tusental', mt(r'2\,000+3\,000+4\,000=9\,000')),
            li('c) Jämför med det exakta värdet', mt(r'612\cdot0{,}48=293{,}76'),
               p('Överslaget 300 blev lite för högt. Andra välmotiverade avrundningar kan ge andra rimliga '
                 'överslag.'))]
    return enkel(steg, 'a) ungefär 300  b) ungefär 9 000  c) för högt (exakt 293,76)')


def u_7_105(g):
    har(g, 'Tre personer uppskattar \\(398\\cdot51\\):')
    steg = [li('Hur mycket ändras varje faktor?', p('398 till 400 är en ändring på ungefär 0,5 %, men 51 till 50 är '
                                                    'ungefär 2 %.')),
            li('Ändra bara den faktor som ändras minst', p('Därför bör \\(400\\cdot51=20\\,400\\) ligga närmast.')),
            li('Kontroll', mt(r'398\cdot51=20\,298'), p('Felen blir 298, 102 och 398.'))]
    return enkel(steg, '\\(400\\cdot51=20\\,400\\)')


def u_7_110(g):
    har(g, 'Ett golv är ungefär 3,8 m × 2,1 m.')
    steg = [li('3,8 är nära 4 och 2,1 är nära 2', mt(r'4\cdot2=8\text{ m}^2')),
            li('Jämför med kalkylatorns svar', p('79,8 m² är ungefär tio gånger för stort.'))]
    return enkel(steg, '4 · 2 ≈ 8 m², så 79,8 m² är ungefär tio gånger för stort.')


def u_7_175(g):
    har(g, 'En yrkesarbetare använder 19,6 m kabel per bostad i 31 bostäder.')
    steg = [li('19,6 är nära 20 och 31 är nära 30', mt(r'20\cdot30=600\text{ m}'))]
    return enkel(steg, '20 · 30 ≈ 600 m.')


def u_7_177(g):
    har(g, 'Ett material kostar 82 kr/kg och det behövs 24,5 kg.')
    steg = [li('82 är nära 80 och 24,5 är nära 25', mt(r'80\cdot25=2\,000\text{ kr}')),
            li('Välj intervallet runt 2 000 kr', p('2 000 kr ligger i intervallet 1 500–2 500 kr.'))]
    return enkel(steg, '1 500–2 500 kr.')


def u_7_180(g):
    har(g, 'En yta är 7,9 m lång och 5,1 m bred.')
    steg = [li('Rektangelns area = längd · bredd', p('Selma adderade längderna. Det ger halva omkretsen, inte arean.')),
            li('Överslag med de avrundade måtten', mt(r'8\cdot5=40\text{ m}^2'))]
    return enkel(steg, 'Arean ska beräknas med längd · bredd, så överslaget blir cirka 40 m².')


def u_7_182(g):
    har(g, 'En maskin producerar 149 delar per timme i 8,1 timmar.')
    steg = [li('149 är nära 150 och 8,1 är nära 8', mt(r'150\cdot8=1\,200')),
            li('Jämför med kollegans uppskattning', p('12 000 är ungefär tio gånger för mycket.'))]
    return enkel(steg, 'Orimligt, eftersom 150 · 8 ≈ 1 200, alltså ungefär en tiondel så mycket.')


def u_7_436(g):
    har(g, 'Theo räknar ut att 12 lister à 2,4 m blir 288 m.')
    steg = [li('12 är nära 10 och 2,4 är nära 3', mt(r'10\cdot3=30\text{ m}')),
            li('Var hamnade felet?', p('Det exakta värdet är 12 · 2,4 = 28,8 m. Theo har tappat decimaltecknet.'))]
    return enkel(steg, 'Svaret är orimligt, det ska vara ungefär 30 m.',
                 'Är 12 lister på drygt 2 m vardera närmare 30 m eller 300 m?')


def u_7_438(g):
    har(g, 'Vilken är en rimlig takhöjd i ett vanligt bostadsrum?')
    steg = [li('Jämför med något du känner till', p('En vuxen person är ungefär 1,8 m lång, och en vanlig takhöjd är '
                                                    '2,4–2,7 m.'))]
    return enkel(steg, '2,5 m.', 'Hur långt över huvudet på en vuxen är taket hemma?')


def u_7_439(g):
    har(g, 'En kund ska betala för 3,2 kg färs à 89,50 kr/kg.')
    steg = [li('3,2 är nära 3 och 89,50 är nära 90', mt(r'3\cdot90=270\text{ kr}')),
            li('Jämför med kassan', p('Rätt belopp är 286,40 kr. Kassan visar ungefär tio gånger för mycket.'))]
    return enkel(steg, 'Beloppet är orimligt, det borde vara knappt 300 kr.',
                 'Ungefär 3 kg för ungefär 90 kr per kg. Vad blir det?')


def u_7_440(g):
    har(g, 'En elektriker beräknar att en 60 m lång kabel väger 450 kg.')
    steg = [li('Vikt = längd · vikt per meter', mt(r'60\cdot0{,}075=4{,}5\text{ kg}')),
            li('Jämför med elektrikerns svar', p('450 kg är hundra gånger för mycket.'))]
    return enkel(steg, 'Svaret är orimligt, kabeln väger ungefär 4,5 kg.',
                 '0,075 kg är 75 gram. Hur mycket väger då 60 meter?')


def u_7_441(g):
    har(g, 'Vilken hastighet är rimlig för en person som promenerar?')
    steg = [li('Jämför med något du känner till', p('En promenad på en kilometer tar ungefär 10–15 minuter. Det är '
                                                    '4–6 km på en timme.'))]
    return enkel(steg, '5 km/h.', 'Hur lång tid tar det ungefär att promenera en kilometer?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
