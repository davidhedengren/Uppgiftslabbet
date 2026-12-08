"""Fy1, Elektriskt fält (falt), andra omgången. Elva uppgifter, nio på träningsnivå 1 och två på nivå 2 (2026-12-08).

Området hade 12 kort på nivå 1. Nya sammanhang: bläckstråleskrivarens plattor, plattavståndet ur en mättabell,
fältstyrkan ur en graf över kraft mot laddning, spindlar som svävar i luftens elektriska fält, fältets riktning nära
en negativ laddning (flerval), fältet mitt emellan två lika laddningar (flerval), en alfapartikel jämfört med en proton,
en såpbubbla som svävar mellan plattor (flerval), elektronerna i ett röntgenrör, fältet i en nervcells membran och vad
som händer med fältet när testladdningen tas bort (flerval). Inga konstanter står i frågorna.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_falt import EFQ, EKQ, EUD, GRA, HOMO, KRAFT, PART, PUNKT, falt_h, laddning, pil, plattpar
from .fy1_fjadrar import morkt, tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'falt'
VARDESIFFROR = 2
FQE = 'Kraften i ett elektriskt fält: \\(F=QE\\)'


def dubbelpil(x, y1, y2, farg=GRA):
    ym = (y1 + y2) / 2
    return pil((x, ym), (x, y1), farg, 1.4, 7) + pil((x, ym), (x, y2), farg, 1.4, 7)


def vitruta(x, y, b, h):
    return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="#fff"/>'


# ------------------------------------------------------------------ figurer
def fig_black():
    droppar = ''.join(f'<circle cx="{x}" cy="110" r="5" fill="{BLA}"/>' for x in (30, 55, 80, 105))
    inre = (plattpar(150, 330, 60, 160, 5) + droppar + text(68, 140, 'bläckdroppar', 13, fill=GRA, bold=True)
            + dubbelpil(365, 64, 156) + text(376, 115, '2,0 mm', 13, 'start', GRA, True)
            + text(240, 38, 'U = 400 V', 14, fill=BLA, bold=True))
    return svg(440, 190, 'Bläckdroppar på väg in mellan två parallella plattor, den övre positiv och den undre negativ. '
               'Avståndet mellan plattorna är 2,0 millimeter och spänningen 400 volt.', inre)


def fig_fq():
    def extra(X, Y):
        return text(X(5.4), Y(0) + 38, 'Q (nC)', 14, 'end') + text(X(0) + 8, Y(16.5) - 10, 'F (µN)', 14, 'start')
    return morkt(graf(420, 290, 0, 5.4, 0, 16.5, [(lambda q: 3 * q if q <= 5 else None, BLA)],
                      [(v, str(v)) for v in (1, 2, 3, 4, 5)], [(v, str(v)) for v in (3, 6, 9, 12, 15)],
                      punkter=[(q, 3 * q, True, BLA) for q in (1, 2, 3, 4)],
                      xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Kraften F i mikronewton som funktion av laddningen Q i nanocoulomb. Grafen är en rät linje genom origo. '
                              'Mätpunkterna ligger vid 1, 2, 3 och 4 nanocoulomb och 3, 6, 9 och 12 mikronewton.'))


def fig_spindel():
    ben = ''.join(linje((150, 160), (150 + dx, 160 + dy), INK, 1.6) for dx, dy in ((-14, -6), (-15, 4), (-12, 13), (14, -6), (15, 4), (12, 13)))
    inre = (f'<rect x="20" y="215" width="320" height="12" fill="#9cbf8a"/>' + linje((20, 215), (340, 215), INK, 1.6)
            + '<path d="M150 152 C 160 110, 150 80, 175 50 S 200 20, 215 12" fill="none" stroke="#7d8b97" stroke-width="1.4"/>'
            + ben + f'<circle cx="150" cy="160" r="8" fill="{INK}"/>'
            + text(172, 182, 'Q = 2,0 nC', 13, 'start', BLA, True) + text(30, 40, 'E = 120 N/C', 14, 'start', GRA, True)
            + text(180, 248, 'mark', 13, fill=GRA, bold=True))
    return svg(360, 260, 'En liten spindel svävar i luften på en lång silkestråd ovanför marken. Spindeln med tråden har laddningen 2,0 nanocoulomb '
               'och fältstyrkan i luften är 120 newton per coulomb.', inre)


def fig_negpil():
    inre = (laddning(110, 130, '−', 16) + f'<circle cx="270" cy="130" r="4.5" fill="{INK}"/>' + text(282, 152, 'P', 15, 'start', INK, True)
            + pil((262, 130), (212, 130), ROD, 2) + text(214, 118, 'A', 14, fill=ROD, bold=True)
            + pil((278, 130), (328, 130), ROD, 2) + text(326, 118, 'B', 14, fill=ROD, bold=True)
            + pil((270, 122), (270, 72), ROD, 2) + text(284, 80, 'C', 14, 'start', ROD, True)
            + pil((270, 138), (270, 188), ROD, 2) + text(284, 190, 'D', 14, 'start', ROD, True))
    return svg(380, 210, 'En negativ laddning till vänster och punkten P till höger om den. Från P går fyra pilar: '
               'A åt vänster mot laddningen, B åt höger bort från laddningen, C uppåt och D nedåt.', inre)


def fig_mitt():
    inre = (linje((106, 110), (334, 110), '#c9d3dc', 1.4, '5 4') + laddning(90, 110, '+', 15) + laddning(350, 110, '+', 15)
            + f'<circle cx="220" cy="110" r="4.5" fill="{INK}"/>' + text(220, 92, 'M', 15, fill=INK, bold=True)
            + linje((90, 140), (218, 140), GRA, 1.2) + linje((222, 140), (350, 140), GRA, 1.2)
            + text(155, 160, 'r', 15, fill=GRA, bold=True) + text(285, 160, 'r', 15, fill=GRA, bold=True))
    return svg(440, 180, 'Två lika stora positiva laddningar. Punkten M ligger mitt emellan dem, på avståndet r från var och en.', inre)


def fig_alfa():
    inre = (falt_h(30, 410, (40, 100, 170)) + text(400, 30, 'E', 15, 'end', GRA, True)
            + vitruta(98, 84, 44, 32) + laddning(120, 100, 'p⁺', 15, ROD)
            + vitruta(276, 80, 48, 40) + laddning(300, 100, 'α', 19, ROD)
            + vitruta(80, 124, 80, 20) + text(120, 139, 'proton', 13, fill=GRA, bold=True)
            + vitruta(250, 124, 100, 20) + text(300, 139, 'alfapartikel', 13, fill=GRA, bold=True))
    return svg(440, 190, 'Ett homogent elektriskt fält åt höger. I fältet finns en proton och en alfapartikel.', inre)


def fig_bubbla():
    inre = (plattpar(100, 340, 50, 190, 6) + vitruta(192, 96, 56, 48)
            + f'<circle cx="220" cy="120" r="18" fill="#e8f2fb" stroke="{BLA}" stroke-width="2"/>'
            + '<circle cx="213" cy="112" r="4" fill="#fff"/>'
            + text(360, 125, 'E', 15, 'start', GRA, True))
    return svg(400, 215, 'En såpbubbla svävar stilla mellan två horisontella plattor. Den övre plattan är positiv och den undre negativ. '
               'Fältpilarna pekar nedåt.', inre)


def fig_rontgen():
    katod = f'<rect x="40" y="50" width="14" height="110" fill="{BLA}" opacity="0.85"/>'
    anod = f'<rect x="386" y="50" width="14" height="110" fill="{ROD}" opacity="0.85"/>'
    inre = (katod + anod + text(47, 40, '−', 18, fill=BLA, bold=True) + text(393, 40, '+', 18, fill=ROD, bold=True)
            + ''.join(pil((376, y), (64, y), '#7d8b97', 1.4, 8) for y in (65, 145)) + text(220, 186, 'E = 2,0·10⁶ N/C', 14, fill=GRA, bold=True)
            + vitruta(150, 88, 140, 34) + laddning(170, 105, 'e⁻', 14, BLA) + text(194, 110, 'elektron', 13, 'start', GRA, True))
    return svg(440, 200, 'Två elektroder i ett röntgenrör, den vänstra negativ och den högra positiv. Fältet mellan dem pekar åt vänster '
               'och har fältstyrkan 2,0 gånger 10 upphöjt till 6 newton per coulomb. En elektron befinner sig mellan elektroderna.', inre)


def fig_membran():
    plus = ''.join(text(x, 62, '+', 16, fill=ROD, bold=True) for x in (70, 130, 190, 250, 310))
    minus = ''.join(text(x, 152, '−', 16, fill=BLA, bold=True) for x in (70, 130, 190, 250, 310))
    inre = (f'<rect x="40" y="70" width="300" height="60" fill="#f3e2c4"/>' + linje((40, 70), (340, 70), INK, 1.6) + linje((40, 130), (340, 130), INK, 1.6)
            + plus + minus + text(40, 30, 'utsidan', 13, 'start', GRA, True) + text(40, 182, 'insidan', 13, 'start', GRA, True)
            + text(190, 106, 'membran', 13, fill=GRA, bold=True)
            + dubbelpil(360, 72, 128) + text(372, 104, '7,0 nm', 13, 'start', GRA, True)
            + text(250, 30, 'U = 70 mV', 14, fill=BLA, bold=True))
    return svg(440, 195, 'Ett tvärsnitt av membranet runt en nervcell. Utsidan är positiv och insidan negativ. '
               'Membranet är 7,0 nanometer tjockt och spänningen över det är 70 millivolt.', inre)


def fig_test():
    plus = ''.join(text(110 + dx, 115 + dy, '+', 14, fill='#fff', bold=True) for dx, dy in ((-14, -10), (14, -10), (0, 14), (-18, 12), (18, 12)))
    inre = (f'<circle cx="110" cy="110" r="42" fill="{ROD}"/>' + plus
            + f'<circle cx="300" cy="110" r="8" fill="{ROD}"/>' + text(300, 92, 'P', 15, fill=INK, bold=True)
            + text(300, 140, 'testladdning', 13, fill=GRA, bold=True))
    return svg(400, 170, 'En stor positivt laddad kula till vänster. I punkten P till höger finns en liten testladdning.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('fältet mellan plattorna i en bläckstråleskrivare', HOMO,
      '<p>I en bläckstråleskrivare passerar laddade bläckdroppar mellan två parallella plattor. Avståndet mellan plattorna är 2,0 mm '
      'och spänningen mellan dem är 400 V.</p>{FIG}<p>Hur stor är fältstyrkan mellan plattorna?</p>',
      Num(2.0e5, 'V/m', 1e-6),
      [givet('\\(U=400\\) V, \\(d=2{,}0\\ \\text{mm}=2{,}0\\cdot10^{-3}\\) m. Sökt: fältstyrkan \\(E\\).'),
       S(EUD, P('Fältet mellan två parallella plattor är homogent.'),
         M('E=\\dfrac{400\\ \\text{V}}{2{,}0\\cdot10^{-3}\\ \\text{m}}=2{,}0\\cdot10^{5}\\ \\text{V/m}'))],
      'Fältstyrkan är \\(2{,}0\\cdot10^{5}\\) V/m.', 'Skriv avståndet i meter innan du räknar.', 1,
      fig_black(), formaga=('procedur',)),
    U('plattavståndet ur en mättabell', HOMO,
      '<p>Alva mäter fältstyrkan mellan två parallella plattor vid tre olika spänningar. Plattorna sitter kvar på samma avstånd hela tiden.</p>'
      + tabell(['Spänning (V)', 'Fältstyrka (V/m)'], [['60', '1500'], ['120', '3000'], ['180', '4500']])
      + '<p>Hur stort är avståndet mellan plattorna?</p>',
      Num(0.040, 'm', 1e-6),
      [givet('Till exempel \\(U=60\\) V och \\(E=1500\\) V/m. Sökt: avståndet \\(d\\).'),
       S(EUD + ' ger \\(d=\\dfrac{U}{E}\\)', P('Välj en rad i tabellen. Alla rader ger samma avstånd.'),
         M('d=\\dfrac{60\\ \\text{V}}{1500\\ \\text{V/m}}=0{,}040\\ \\text{m}'))],
      'Avståndet mellan plattorna är 0,040 m, alltså 4,0 cm.', 'Fältstyrkan är spänningen delad med avståndet. Lös ut avståndet.', 1,
      formaga=('procedur',)),
    U('fältstyrkan ur en graf över kraft och laddning', KRAFT,
      '<p>Små laddade kulor placeras en i taget i samma punkt i ett elektriskt fält. Grafen visar den elektriska kraften \\(F\\) på kulan '
      'som funktion av kulans laddning \\(Q\\).</p>{FIG}<p>Hur stor är fältstyrkan i punkten?</p>',
      Num(3000, 'N/C', 1e-6),
      [givet('Läs av en punkt på linjen, till exempel \\(Q=4{,}0\\ \\text{nC}=4{,}0\\cdot10^{-9}\\) C och '
             '\\(F=12\\ \\mu\\text{N}=12\\cdot10^{-6}\\) N. Sökt: fältstyrkan \\(E\\).'),
       S(EFQ, P('Kvoten \\(F/Q\\) är densamma för alla punkter på linjen. Den är linjens lutning.'),
         M('E=\\dfrac{12\\cdot10^{-6}\\ \\text{N}}{4{,}0\\cdot10^{-9}\\ \\text{C}}=3{,}0\\cdot10^{3}\\ \\text{N/C}'))],
      'Fältstyrkan är 3000 N/C.', 'Läs av kraften och laddningen i en punkt. Tänk på prefixen µ och n.', 2,
      fig_fq(), formaga=('procedur', 'begrepp')),
    U('spindeln som svävar i luftens fält', KRAFT,
      '<p>Små spindlar kan sväva iväg på en lång silkestråd. Det beror delvis på att luften nära marken har ett svagt elektriskt fält. '
      'En dag är fältstyrkan 120 N/C, och en spindel med sin tråd har laddningen 2,0 nC.</p>{FIG}'
      '<p>Hur stor elektrisk kraft påverkas spindeln av?</p>',
      Num(2.4e-7, 'N', 1e-12),
      [givet('\\(E=120\\) N/C, \\(Q=2{,}0\\ \\text{nC}=2{,}0\\cdot10^{-9}\\) C. Sökt: kraften \\(F\\).'),
       S(FQE, M('F=2{,}0\\cdot10^{-9}\\ \\text{C}\\cdot120\\ \\text{N/C}=2{,}4\\cdot10^{-7}\\ \\text{N}'))],
      'Spindeln påverkas av kraften \\(2{,}4\\cdot10^{-7}\\) N.', 'Fältstyrkan är kraften per laddning. Skriv laddningen i coulomb.', 1,
      fig_spindel(), formaga=('procedur',)),
    U('fältets riktning nära en negativ laddning', PUNKT,
      '<p>Figuren visar en negativ laddning och en punkt P till höger om den. Pilarna A–D visar fyra olika riktningar från P.</p>{FIG}'
      '<p>Vilken pil visar det elektriska fältets riktning i P?</p>',
      Alt([('Pil B', False, 'Fältet pekar bort från en positiv laddning. Den här laddningen är negativ.'),
           ('Pil C', False, 'Fältet från en punktladdning går längs linjen genom laddningen, inte åt sidan.'),
           ('Pil A', True, 'Fältet pekar mot en negativ laddning, och laddningen ligger till vänster om P.'),
           ('Pil D', False, 'Fältet från en punktladdning går längs linjen genom laddningen, inte åt sidan.')]),
      [S('Fältets riktning är kraftens riktning på en positiv laddning: \\(\\vec F=Q\\vec E\\)',
         P('En positiv testladdning i P skulle dras mot den negativa laddningen.')),
       S('Läs av figuren', P('Den negativa laddningen ligger till vänster om P. Fältet i P pekar därför åt vänster, längs pil A.'))],
      'Pil A visar fältets riktning.', 'Åt vilket håll skulle en liten positiv laddning i P dras?', 1,
      fig_negpil(), formaga=('begrepp',)),
    U('fältet mitt emellan två lika laddningar', PUNKT,
      '<p>Två lika stora positiva laddningar sitter en bit från varandra. Punkten M ligger mitt emellan dem.</p>{FIG}'
      '<p>Hur stort är det elektriska fältet i M?</p>',
      Alt([('Dubbelt så starkt som fältet från en av laddningarna', False, 'Fälten från de två laddningarna pekar åt motsatta håll i M.'),
           ('Fältet är noll', True, 'Fälten är lika starka och motsatt riktade, så de tar ut varandra.'),
           ('Lika starkt som fältet från en av laddningarna', False, 'Båda laddningarna ger ett fält i M. De två fälten måste läggas ihop.'),
           ('Det går inte att avgöra utan att veta laddningarnas storlek', False, 'Laddningarna är lika stora och avstånden lika långa. Det räcker.')]),
      [S(EKQ, P('Båda laddningarna har samma \\(Q\\) och samma avstånd \\(r\\) till M. Fälten i M är därför lika starka.')),
       S('Fälten pekar åt motsatta håll', P('Fältet pekar bort från en positiv laddning. Den vänstra laddningen ger ett fält åt höger i M '
                                             'och den högra ett fält åt vänster.')),
       S('Lägg ihop fälten: \\(E_M=E-E=0\\)', P('Två lika stora och motsatt riktade fält tar ut varandra.'))],
      'Det elektriska fältet i M är noll.', 'Rita fältet från varje laddning för sig i M. Åt vilket håll pekar de?', 2,
      fig_mitt(), formaga=('begrepp', 'resonemang')),
    U('kraften på en alfapartikel jämfört med en proton', PART,
      '<p>En proton i ett homogent elektriskt fält påverkas av kraften \\(4{,}0\\cdot10^{-15}\\) N. En alfapartikel placeras i samma fält. '
      'Alfapartikeln består av två protoner och två neutroner.</p>{FIG}<p>Hur stor elektrisk kraft påverkas alfapartikeln av?</p>',
      Num(8.0e-15, 'N', 1e-20),
      [givet('\\(F_p=4{,}0\\cdot10^{-15}\\) N för protonen. Alfapartikeln har laddningen \\(2e\\), eftersom neutronerna är oladdade. '
             'Sökt: kraften \\(F_\\alpha\\).'),
       S(FQE, P('Fältet är detsamma, så kraften är proportionell mot laddningen. Dubbla laddningen ger dubbla kraften.'),
         M('F_\\alpha=2\\cdot4{,}0\\cdot10^{-15}\\ \\text{N}=8{,}0\\cdot10^{-15}\\ \\text{N}'))],
      'Alfapartikeln påverkas av kraften \\(8{,}0\\cdot10^{-15}\\) N.', 'Vilken laddning har alfapartikeln jämfört med protonen?', 1,
      fig_alfa(), formaga=('begrepp',)),
    U('såpbubblan som svävar mellan plattorna', PART,
      '<p>En laddad såpbubbla svävar stilla mellan två horisontella plattor. Den övre plattan är positiv och den undre negativ.</p>{FIG}'
      '<p>Är såpbubblan positivt eller negativt laddad?</p>',
      Alt([('Positivt laddad', False, 'En positiv laddning dras nedåt mot den negativa plattan, åt samma håll som tyngdkraften. Då skulle bubblan falla.'),
           ('Negativt laddad', True, 'Den elektriska kraften måste peka uppåt, motsatt fältet. Det gäller för en negativ laddning.'),
           ('Den är oladdad', False, 'En oladdad bubbla påverkas bara av tyngdkraften och skulle falla.'),
           ('Det går inte att avgöra', False, 'Fältets riktning och att bubblan svävar räcker för att avgöra tecknet.')]),
      [S('Krafterna tar ut varandra', P('Bubblan svävar stilla. Tyngdkraften pekar nedåt, så den elektriska kraften måste peka uppåt.')),
       S('Kraften i fältet: \\(\\vec F=Q\\vec E\\)', P('Fältet pekar från den positiva plattan mot den negativa, alltså nedåt. '
                                                      'Kraften är uppåt, motsatt fältet. Då är \\(Q\\) negativ.'))],
      'Såpbubblan är negativt laddad.', 'Åt vilket håll måste den elektriska kraften peka för att bubblan ska sväva?', 1,
      fig_bubbla(), formaga=('begrepp', 'resonemang')),
    U('elektronerna i ett röntgenrör', PART,
      '<p>I ett röntgenrör accelereras elektroner av ett elektriskt fält mellan två elektroder. Fältstyrkan är \\(2{,}0\\cdot10^{6}\\) N/C.</p>{FIG}'
      '<p>Hur stor elektrisk kraft påverkas en elektron av?</p>',
      Num(2.0e6 * 1.602e-19, 'N', 3e-15),
      [givet('\\(E=2{,}0\\cdot10^{6}\\) N/C. Elektronens laddning är \\(-e\\), där \\(e=1{,}602\\cdot10^{-19}\\) C enligt formelsamlingen. '
             'Sökt: kraftens storlek \\(F\\).'),
       S(FQE, M('F=1{,}602\\cdot10^{-19}\\ \\text{C}\\cdot2{,}0\\cdot10^{6}\\ \\text{N/C}'),
         M('F\\approx3{,}2\\cdot10^{-13}\\ \\text{N}'))],
      'Elektronen påverkas av kraften \\(3{,}2\\cdot10^{-13}\\) N.', 'Slå upp elektronens laddning i formelsamlingen.', 1,
      fig_rontgen(), formaga=('procedur',)),
    U('fältet i en nervcells membran', HOMO,
      '<p>Över membranet runt en nervcell är spänningen 70 mV. Membranet är 7,0 nm tjockt, och fältet i membranet kan räknas som homogent.</p>{FIG}'
      '<p>Hur stor är fältstyrkan i membranet?</p>',
      Num(1.0e7, 'V/m', 1e-6),
      [givet('\\(U=70\\ \\text{mV}=70\\cdot10^{-3}\\) V, \\(d=7{,}0\\ \\text{nm}=7{,}0\\cdot10^{-9}\\) m. Sökt: fältstyrkan \\(E\\).'),
       S(EUD, M('E=\\dfrac{70\\cdot10^{-3}\\ \\text{V}}{7{,}0\\cdot10^{-9}\\ \\text{m}}=1{,}0\\cdot10^{7}\\ \\text{V/m}'))],
      'Fältstyrkan är \\(1{,}0\\cdot10^{7}\\) V/m.', 'Skriv spänningen i volt och tjockleken i meter.', 1,
      fig_membran(), formaga=('procedur',)),
    U('fältet när testladdningen tas bort', KRAFT,
      '<p>Lina placerar en liten testladdning i punkten P nära en laddad kula och mäter kraften på testladdningen. '
      'Sedan tar Lina bort testladdningen.</p>{FIG}<p>Vad händer med det elektriska fältet i P när testladdningen tas bort?</p>',
      Alt([('Fältet försvinner', False, 'Fältet kommer från den laddade kulan, inte från testladdningen.'),
           ('Fältet blir starkare', False, 'Testladdningen är liten och påverkar inte fältet från kulan.'),
           ('Fältet finns kvar och är lika starkt', True, 'Fältet kommer från kulan. Testladdningen används bara för att mäta det.'),
           ('Fältet blir svagare', False, 'Fältstyrkan beror inte på testladdningen. Med dubbla testladdningen blir kraften dubbelt så stor, men kvoten är densamma.')]),
      [S('Fältstyrkan: \\(E=\\dfrac{F}{Q}\\)', P('Kraften på testladdningen är proportionell mot dess laddning. Kvoten \\(F/Q\\) blir därför densamma '
                                                 'hur stor testladdningen än är.')),
       S('Fältet kommer från kulan', P('Det är den laddade kulan som skapar fältet. Testladdningen visar bara hur starkt fältet är. '
                                         'Fältet i P finns kvar och är lika starkt utan testladdningen.'))],
      'Fältet i P finns kvar och är lika starkt.', 'Vilken laddning är det som skapar fältet i P?', 1,
      fig_test(), formaga=('begrepp',)),
]
