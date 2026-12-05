"""Fy2, Elektriska fält. Tio uppgifter på träningsnivå 1–2 (2026-12-04).

Kondensatorerna är pausade i Kunskapsgymmet (beslut 2026-11-20), så alla tio uppgifter ligger i familjen
”Elektrisk kraft och fältstyrka” och handlar inte om kondensatorer. Sammanhang: spänningen mellan huvud och fötter
i jordens fält, kraften på ett dammkorn i ett elektrofilter, farten för en elektron efter 500 V, kraften mellan
proton och elektron i väteatomen, kraftens riktning på en elektron (flerval), dubbel laddning och dubbelt avstånd,
rörelseenergin för en heliumkärna, fältstyrkan för en given acceleration, var fältet runt en punktladdning är
starkast (flerval) och arbetet längs en väg med en del vinkelrätt mot fältet.
Inga konstanter i texten; svaren avrundas till samma två värdesiffror med e = 1,602 eller 1,60·10⁻¹⁹ C och
mₑ = 9,109 eller 9,11·10⁻³¹ kg.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, matt, pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 3, None, 'elektriska_falt'
VARDESIFFROR = 2
FALT = 'Elektrisk kraft och fältstyrka'
K = 8.99e9


def tva(x):
    return float(f'{x:.2g}')


for e in (1.602e-19, 1.60e-19):
    assert tva(K * e * e / 5.3e-11 ** 2) == 8.2e-8
    assert tva(2 * e * 4000) == 1.3e-15
    for me in (9.109e-31, 9.11e-31):
        assert tva(math.sqrt(2 * e * 500 / me)) == 1.3e7
        assert tva(me * 1e15 / e) == 5.7e3
V_E = math.sqrt(2 * 1.602e-19 * 500 / 9.109e-31)

EUD = 'Homogent fält: \\(E=\\dfrac Ud\\)'
COUL = 'Coulombs lag: \\(F=\\dfrac{kQ_1Q_2}{r^2}\\)'
GRA = '#9aa9b6'


# ------------------------------------------------------------------ figurer
def laddning(x, y, r, farg, tecken):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{farg}"/>' + text(x, y + 5, tecken, 15, fill='#ffffff', bold=True)


def plattor_vagrata(y1, y2, x1=70, x2=350):
    return (linje((x1, y1), (x2, y1), INK, 5) + linje((x1, y2), (x2, y2), INK, 5)
            + text(x2 + 12, y1 + 5, '+', 18, 'start', ROD, True) + text(x2 + 12, y2 + 5, '−', 18, 'start', BLA, True))


def fig_vate():
    inre = (laddning(110, 90, 16, ROD, '+') + laddning(310, 90, 10, BLA, '−') + matt(110, 310, 140, 'r = 5,3 · 10⁻¹¹ m')
            + text(110, 55, 'proton', 14, fill=ROD, bold=True) + text(310, 55, 'elektron', 14, fill=BLA, bold=True)
            + text(210, 178, '(inte skalenligt)', 12, fill=INK))
    return svg(420, 190, 'En proton och en elektron i en väteatom, 5,3 gånger tio upphöjt till minus elva meter från varandra.', inre)


def fig_riktning():
    inre = (plattor_vagrata(45, 165) + ''.join(pil((x, 53), (x, 155), GRA, 1.4) for x in (90, 140, 300, 340))
            + text(98, 112, 'E', 15, 'start', INK, True) + laddning(210, 105, 9, BLA, '−') + text(224, 100, 'elektron', 13, 'start', BLA, True))
    return svg(420, 190, 'En elektron mellan två horisontella plattor. Den övre plattan är positiv och fältlinjerna pekar nedåt.', inre)


def fig_dubbel():
    inre = (text(30, 66, 'före', 14, 'start', INK, True) + laddning(140, 60, 11, ROD, '+') + laddning(220, 60, 11, ROD, '+')
            + text(140, 38, 'Q', 14, fill=INK, bold=True) + text(220, 38, 'Q', 14, fill=INK, bold=True) + matt(140, 220, 98, '4,0 cm')
            + text(30, 151, 'efter', 14, 'start', INK, True) + laddning(140, 145, 11, ROD, '+') + laddning(300, 145, 11, ROD, '+')
            + text(140, 123, '2Q', 14, fill=INK, bold=True) + text(300, 123, 'Q', 14, fill=INK, bold=True) + matt(140, 300, 183, '8,0 cm'))
    return svg(420, 200, 'Två laddade kulor 4,0 centimeter från varandra. Efteråt har den ena dubbel laddning och avståndet är 8,0 centimeter.', inre)


def fig_helium():
    inre = (linje((100, 45), (100, 165), INK, 5) + linje((280, 45), (280, 98), INK, 5) + linje((280, 112), (280, 165), INK, 5)
            + text(100, 35, '+', 18, fill=ROD, bold=True) + text(280, 35, '−', 18, fill=BLA, bold=True)
            + laddning(118, 105, 8, ROD, '') + pil((130, 105), (350, 105), ROD, 1.6) + text(124, 138, 'heliumkärna', 13, 'start', ROD, True)
            + text(190, 186, 'U = 4,0 kV', 15, fill=INK, bold=True))
    return svg(420, 200, 'En heliumkärna accelereras från stillastående mellan två plattor med spänningen 4,0 kilovolt.', inre)


def fig_osc():
    inre = (plattor_vagrata(45, 165) + laddning(210, 135, 9, BLA, '−') + pil((210, 124), (210, 70), BLA, 2)
            + text(220, 96, 'a', 16, 'start', BLA, True) + text(236, 140, 'elektron', 13, 'start', BLA, True))
    return svg(420, 190, 'En elektron mellan två horisontella plattor accelereras uppåt mot den positiva plattan.', inre)


def fig_punkt():
    cx, cy = 210, 105
    linjer = ''.join(pil((cx + 18 * math.cos(v), cy - 18 * math.sin(v)), (cx + 92 * math.cos(v), cy - 92 * math.sin(v)), GRA, 1.4)
                     for v in (math.radians(45 * i) for i in range(8)))

    def punkt(r, grad, namn):
        v = math.radians(grad)
        x, y = cx + r * math.cos(v), cy - r * math.sin(v)
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{INK}"/>' + text(x + 8, y + 5, namn, 15, 'start', INK, True)
    inre = linjer + laddning(cx, cy, 12, ROD, '+') + punkt(38, 22.5, 'A') + punkt(62, 157.5, 'B') + punkt(84, 292.5, 'C')
    return svg(420, 210, 'Fältlinjer runt en positiv punktladdning. Punkten A ligger nära laddningen, B längre bort och C längst bort.', inre)


def fig_arbete():
    inre = (plattor_vagrata(40, 190, 50, 370) + ''.join(pil((x, 48), (x, 180), GRA, 1.4) for x in (80, 330))
            + f'<circle cx="140" cy="160" r="4" fill="{INK}"/><circle cx="140" cy="100" r="4" fill="{INK}"/><circle cx="240" cy="100" r="4" fill="{INK}"/>'
            + pil((140, 156), (140, 106), BLA, 2) + pil((144, 100), (234, 100), BLA, 2)
            + text(150, 172, 'A', 15, 'start', INK, True) + text(130, 92, 'B', 15, 'end', INK, True) + text(250, 96, 'C', 15, 'start', INK, True)
            + text(132, 136, '3,0 cm', 13, 'end', BLA) + text(190, 90, '5,0 cm', 13, fill=BLA)
            + text(210, 214, 'E = 2,0 kV/m nedåt, Q = 4,0 µC', 14, fill=INK, bold=True))
    return svg(420, 225, 'Ett homogent fält mellan två horisontella plattor. En laddning flyttas 3,0 centimeter uppåt från A till B och sedan 5,0 centimeter åt sidan till C.', inre)


def fig_person():
    inre = (linje((30, 200), (390, 200), '#5b7a3a', 3) + ''.join(pil((x, 30), (x, 190), '#9aa9b6', 1.4) for x in (60, 120, 300, 360))
            + f'<circle cx="210" cy="64" r="12" fill="none" stroke="{BLA}" stroke-width="2.4"/>' + linje((210, 76), (210, 140), BLA, 2.6)
            + linje((210, 140), (196, 198), BLA, 2.4) + linje((210, 140), (224, 198), BLA, 2.4) + linje((210, 92), (190, 128), BLA, 2.2) + linje((210, 92), (230, 128), BLA, 2.2)
            + linje((250, 52), (250, 200), ROD, 1.4) + text(258, 130, '1,8 m', 14, 'start', ROD, True)
            + text(70, 22, 'E = 150 V/m nedåt', 14, 'start', INK, True))
    return svg(420, 215, 'En 1,8 meter lång person står i jordens elektriska fält, 150 volt per meter riktat nedåt.', inre)


def fig_filter():
    inre = (linje((60, 50), (360, 50), INK, 5) + linje((60, 150), (360, 150), INK, 5) + text(370, 54, '−', 18, 'start', BLA, True)
            + text(370, 154, '+', 18, 'start', ROD, True) + linje((40, 50), (40, 150), INK, 1.4)
            + text(34, 104, '10 cm', 13, 'end', INK) + f'<circle cx="200" cy="100" r="6" fill="#8a6a3a"/>' + pil((206, 100), (260, 100), '#8a6a3a', 1.6)
            + text(210, 182, 'U = 40 kV, dammkorn med Q = 2,0 · 10⁻¹⁵ C', 13, fill=INK))
    return svg(420, 195, 'Ett elektrofilter med två plattor 10 centimeter från varandra och spänningen 40 kilovolt. Ett laddat dammkorn rör sig mellan plattorna.', inre)


def fig_kanon():
    inre = (linje((90, 50), (90, 150), INK, 5) + linje((260, 50), (260, 98), INK, 5) + linje((260, 112), (260, 150), INK, 5)
            + f'<circle cx="100" cy="105" r="5" fill="{BLA}"/>' + pil((110, 105), (330, 105), BLA, 1.6)
            + text(90, 40, '−', 18, fill=BLA, bold=True) + text(260, 40, '+', 18, fill=ROD, bold=True) + text(175, 180, '500 V', 15, fill=ROD, bold=True)
            + text(340, 92, 'v = ?', 14, 'start', BLA, True))
    return svg(420, 195, 'En elektron accelereras från stillastående mellan två plattor med spänningen 500 volt.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('spänningen mellan huvud och fötter', FALT,
      '<p>Vid marken finns ett elektriskt fält på ungefär 150 V/m riktat nedåt, även när det är fint väder.</p>{FIG}'
      '<p>Hur stor är potentialskillnaden mellan huvudet och fötterna på en person som är 1,8 m lång?</p>',
      Num(150 * 1.8, 'V', 0),
      [givet('\\(E=150\\) V/m, \\(d=1{,}8\\) m längs fältet. Sökt: potentialskillnaden \\(U\\).'),
       S(EUD + ', lös ut \\(U=Ed\\)', M('U=150\\ \\text{V/m}\\cdot1{,}8\\ \\text{m}=270\\ \\text{V}'),
         P('Personen märker inget. Kroppen leder ström, så fältet ändras runt den.'))],
      'Potentialskillnaden är ungefär 270 V.', 'Fältet är homogent nära marken. Vilket samband kopplar ihop fältstyrka, spänning och avstånd?', 1,
      fig_person(), formaga=('procedur',)),
    U('kraften på ett dammkorn i ett elektrofilter', FALT,
      '<p>I ett elektrofilter fångas damm mellan två plattor som är 10 cm från varandra och har spänningen 40 kV. Ett dammkorn har '
      'laddningen \\(2{,}0\\cdot10^{-15}\\) C.</p>{FIG}<p>Hur stor elektrisk kraft verkar på dammkornet?</p>',
      Num(2.0e-15 * 40e3 / 0.10, 'N', 0.001e-10),
      [givet('\\(U=40\\cdot10^3\\) V, \\(d=0{,}10\\) m, \\(Q=2{,}0\\cdot10^{-15}\\) C. Sökt: kraften \\(F\\).'),
       S(EUD, M('E=\\frac{40\\cdot10^3\\ \\text{V}}{0{,}10\\ \\text{m}}=4{,}0\\cdot10^5\\ \\text{V/m}')),
       S('Elektrisk kraft: \\(F=QE\\)', M('F=2{,}0\\cdot10^{-15}\\ \\text{C}\\cdot4{,}0\\cdot10^5\\ \\text{V/m}'), M('F=8{,}0\\cdot10^{-10}\\ \\text{N}'))],
      'Kraften är \\(8{,}0\\cdot10^{-10}\\) N.', 'Bestäm först fältstyrkan mellan plattorna.', 2,
      fig_filter(), formaga=('procedur',)),
    U('farten för en elektron efter 500 V', FALT,
      '<p>En elektron startar från stillastående och accelereras mellan två plattor med spänningen 500 V.</p>{FIG}'
      '<p>Hur stor fart får elektronen?</p>',
      Num(V_E, 'm/s', 0.001e7),
      [givet('\\(U=500\\) V, startfart 0. Elektronens laddning \\(e=1{,}602\\cdot10^{-19}\\) C och massa \\(m=9{,}109\\cdot10^{-31}\\) kg. Sökt: \\(v\\).'),
       S('Fältets arbete blir rörelseenergi: \\(eU=\\dfrac{mv^2}{2}\\)', M('v=\\sqrt{\\frac{2eU}{m}}')),
       S('Sätt in elektronens laddning och massa', M('v=\\sqrt{\\frac{2\\cdot1{,}602\\cdot10^{-19}\\cdot500}{9{,}109\\cdot10^{-31}}}\\ \\text{m/s}'), M('v\\approx1{,}3\\cdot10^7\\ \\text{m/s}'))],
      'Elektronen får farten ungefär \\(1{,}3\\cdot10^7\\) m/s.', 'Hur stort arbete uträttar fältet på elektronen? Vart tar den energin vägen?', 2,
      fig_kanon(), formaga=('procedur',)),
    U('kraften mellan proton och elektron i väteatomen', FALT,
      '<p>I en väteatom är elektronen i genomsnitt \\(5{,}3\\cdot10^{-11}\\) m från protonen.</p>{FIG}'
      '<p>Hur stor är den elektriska kraften mellan dem?</p>',
      Num(K * 1.602e-19 ** 2 / 5.3e-11 ** 2, 'N', 0.001e-8),
      [givet('\\(r=5{,}3\\cdot10^{-11}\\) m. Båda har laddningen \\(e=1{,}602\\cdot10^{-19}\\) C (med olika tecken), \\(k=8{,}99\\cdot10^9\\) N·m²/C². Sökt: kraften \\(F\\).'),
       S(COUL, M('F=\\frac{8{,}99\\cdot10^9\\cdot(1{,}602\\cdot10^{-19})^2}{(5{,}3\\cdot10^{-11})^2}\\ \\text{N}'), M('F\\approx8{,}2\\cdot10^{-8}\\ \\text{N}'),
         P('Laddningarna har olika tecken, så kraften är attraktiv. Den håller kvar elektronen i atomen.'))],
      'Kraften är ungefär \\(8{,}2\\cdot10^{-8}\\) N.', 'Vilken laddning har protonen och elektronen? Vilket samband ger kraften mellan två punktladdningar?', 2,
      fig_vate(), formaga=('procedur',)),
    U('kraftens riktning på en elektron mellan plattor', FALT,
      '<p>En elektron befinner sig mellan två horisontella plattor. Den övre plattan är positiv och den undre negativ.</p>{FIG}'
      '<p>Åt vilket håll verkar den elektriska kraften på elektronen?</p>',
      Alt([('Uppåt, mot den positiva plattan.', True, 'Elektronen är negativ och dras mot den positiva plattan, alltså mot fältets riktning.'),
           ('Nedåt, i fältets riktning.', False, 'Fältets riktning är riktningen på kraften på en positiv laddning. Elektronen är negativ.'),
           ('Åt höger, längs plattorna.', False, 'Fältlinjerna är vinkelräta mot plattorna, och kraften är parallell med fältlinjerna.'),
           ('Ingen kraft, eftersom fältet är lika starkt överallt.', False, 'Ett homogent fält ger en lika stor kraft överallt, men kraften är inte noll.')]),
      [S('Kraft i elektriskt fält: \\(F=QE\\)', P('Fältet pekar från den positiva plattan mot den negativa, alltså nedåt.'),
         P('Elektronens laddning är negativ. Då är kraften motriktad fältet, alltså uppåt mot den positiva plattan.'))],
      'Kraften är riktad uppåt, mot den positiva plattan.', 'Åt vilket håll pekar fältet? Vad betyder det att elektronen är negativ?', 1,
      fig_riktning(), raknare=False, formaga=('begrepp',)),
    U('dubbel laddning och dubbelt avstånd', FALT,
      '<p>Två små laddade kulor sitter 4,0 cm från varandra och stöter bort varandra med kraften 0,36 N. Laddningen på den ena kulan '
      'fördubblas, och kulorna flyttas till 8,0 cm från varandra.</p>{FIG}<p>Hur stor blir kraften nu?</p>',
      Num(0.36 * 2 / 4, 'N', 0.001),
      [givet('Före: \\(F=0{,}36\\) N. Efter: ena laddningen \\(2\\) gånger så stor, avståndet \\(2\\) gånger så stort. Sökt: nya kraften.'),
       S(COUL, P('Kraften är proportionell mot laddningarna och omvänt proportionell mot avståndet i kvadrat.')),
       S('Dubbel laddning ger faktorn 2, dubbelt avstånd ger faktorn \\(\\dfrac{1}{2^2}\\)', M('F_{\\text{ny}}=0{,}36\\ \\text{N}\\cdot\\frac{2}{2^2}=0{,}18\\ \\text{N}'))],
      'Kraften blir 0,18 N.', 'Hur påverkar laddningen och avståndet kraften i Coulombs lag? Ta en ändring i taget.', 2,
      fig_dubbel(), formaga=('procedur', 'begrepp')),
    U('rörelseenergin för en heliumkärna', FALT,
      '<p>En heliumkärna, med två protoner, startar från stillastående och accelereras genom spänningen 4,0 kV.</p>{FIG}'
      '<p>Hur stor rörelseenergi får heliumkärnan?</p>',
      Num(2 * 1.602e-19 * 4000, 'J', 0.001e-15),
      [givet('Laddningen \\(Q=2e=2\\cdot1{,}602\\cdot10^{-19}\\) C, \\(U=4{,}0\\cdot10^3\\) V, startfart 0. Sökt: rörelseenergin \\(W_k\\).'),
       S('Fältets arbete blir rörelseenergi: \\(W_k=QU\\)', M('W_k=2\\cdot1{,}602\\cdot10^{-19}\\ \\text{C}\\cdot4{,}0\\cdot10^3\\ \\text{V}'),
         M('W_k\\approx1{,}3\\cdot10^{-15}\\ \\text{J}'), P('Det är 8,0 keV, eftersom laddningen är \\(2e\\) och spänningen 4,0 kV.'))],
      'Heliumkärnan får rörelseenergin ungefär \\(1{,}3\\cdot10^{-15}\\) J.', 'Hur stor laddning har heliumkärnan? Hur stort arbete uträttar fältet på den?', 1,
      fig_helium(), formaga=('procedur',)),
    U('fältstyrkan som ger en viss acceleration', FALT,
      '<p>I ett oscilloskop ska en elektron få accelerationen \\(1{,}0\\cdot10^{15}\\) m/s² mellan två plattor.</p>{FIG}'
      '<p>Hur stor fältstyrka behövs?</p>',
      Num(9.109e-31 * 1e15 / 1.602e-19, 'V/m', 1),
      [givet('\\(a=1{,}0\\cdot10^{15}\\) m/s², \\(e=1{,}602\\cdot10^{-19}\\) C, \\(m=9{,}109\\cdot10^{-31}\\) kg. Sökt: fältstyrkan \\(E\\).'),
       S('Newtons andra lag med den elektriska kraften: \\(eE=ma\\)', P('Tyngdkraften är försumbar jämfört med den elektriska kraften.'), M('E=\\frac{ma}{e}')),
       S('Sätt in elektronens massa och laddning', M('E=\\frac{9{,}109\\cdot10^{-31}\\cdot1{,}0\\cdot10^{15}}{1{,}602\\cdot10^{-19}}\\ \\text{V/m}'),
         M('E\\approx5{,}7\\cdot10^3\\ \\text{V/m}'))],
      'Fältstyrkan behöver vara ungefär \\(5{,}7\\cdot10^3\\) V/m.', 'Vilken kraft ger elektronen accelerationen? Ställ upp Newtons andra lag.', 2,
      fig_osc(), formaga=('procedur',)),
    U('var fältet runt en punktladdning är starkast', FALT,
      '<p>Figuren visar fältlinjerna runt en positiv punktladdning.</p>{FIG}<p>I vilken punkt är fältstyrkan störst?</p>',
      Alt([('Punkten A', True, 'A ligger närmast laddningen, där fältlinjerna ligger tätast.'),
           ('Punkten B', False, 'B ligger längre från laddningen än A, och fältstyrkan avtar med avståndet.'),
           ('Punkten C', False, 'C ligger längst bort. Där är fältlinjerna glesast och fältet svagast.'),
           ('Fältstyrkan är lika stor i alla tre punkterna.', False, 'Det gäller i ett homogent fält mellan plattor, inte runt en punktladdning.')]),
      [S('Fältet runt en punktladdning: \\(E=\\dfrac{kQ}{r^2}\\)', P('Fältstyrkan avtar med kvadraten på avståndet \\(r\\). I figuren syns det som att fältlinjerna ligger tätare nära laddningen.'),
         P('A ligger närmast laddningen, så där är fältet starkast.'))],
      'Fältstyrkan är störst i punkten A.', 'Var ligger fältlinjerna tätast?', 1,
      fig_punkt(), raknare=False, formaga=('begrepp',)),
    U('arbetet längs en väg i ett homogent fält', FALT,
      '<p>Mellan två horisontella plattor är fältet homogent med fältstyrkan 2,0 kV/m, riktat nedåt. En laddning på 4,0 µC flyttas '
      'från A till B, 3,0 cm uppåt, och sedan från B till C, 5,0 cm åt sidan.</p>{FIG}'
      '<p>Hur stort arbete måste man uträtta för att flytta laddningen från A till C?</p>',
      Num(4.0e-6 * 2000 * 0.030, 'J', 0.001e-4),
      [givet('\\(E=2{,}0\\cdot10^3\\) V/m, \\(Q=4{,}0\\cdot10^{-6}\\) C, 3,0 cm mot fältet och 5,0 cm vinkelrätt mot det. Sökt: arbetet \\(W\\).'),
       S('Bara förflyttningen längs fältlinjerna kräver arbete', P('Från B till C går laddningen vinkelrätt mot fältet. Där är kraften vinkelrät mot rörelsen, och inget arbete uträttas.')),
       S('Arbete i homogent fält: \\(W=QEd\\)', M('W=4{,}0\\cdot10^{-6}\\ \\text{C}\\cdot2{,}0\\cdot10^3\\ \\text{V/m}\\cdot0{,}030\\ \\text{m}'),
         M('W=2{,}4\\cdot10^{-4}\\ \\text{J}'))],
      'Arbetet är \\(2{,}4\\cdot10^{-4}\\) J.', 'Vilken del av vägen går längs fältlinjerna, och vilken går vinkelrätt mot dem?', 2,
      fig_arbete(), formaga=('procedur', 'begrepp')),
]
