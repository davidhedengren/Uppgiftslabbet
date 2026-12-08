"""Fy1, Fusion (fusion). Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 38 kort på nivå 1–2 men ingen figur och ingen tabell, och de flesta frågade efter massminskning eller
frigjord energi i en reaktionsformel. Här finns bindningsenergikurvan, solens gravitation som håller ihop plasmat, en
tokamak, en tabell över energi per kilogram bränsle, rekorden från JET och NIF, solens energi på en timme, en tabell
över bindningsenergi per nukleon, antal reaktioner per sekund i ett kraftverk och deuterium i havsvatten.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fusion'
VARDESIFFROR = 2
FAM = 'Fusion och energi'
GRA = '#4a5b6a'
EV = 1.602e-19
BE = [(1, 0), (2, 1.11), (3, 2.83), (4, 7.07), (6, 5.33), (7, 5.61), (9, 6.46), (12, 7.68), (16, 7.98), (20, 8.03),
      (28, 8.45), (40, 8.55), (56, 8.79), (80, 8.71), (100, 8.60), (120, 8.51), (150, 8.30), (180, 8.06), (208, 7.87),
      (238, 7.57)]


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def be(A):
    if A < 2 or A > 238:
        return None
    for (a0, y0), (a1, y1) in zip(BE, BE[1:]):
        if a0 <= A <= a1:
            return y0 + (y1 - y0) * (A - a0) / (a1 - a0)
    return None


# ------------------------------------------------------------------ figurer
def fig_bindning():
    def extra(X, Y):
        return (f'<circle cx="{X(56):.1f}" cy="{Y(8.79):.1f}" r="4.5" fill="{ROD}"/>'
                + text(X(56), Y(8.79) - 12, 'järn-56', 13, 'middle', ROD, True)
                + f'<circle cx="{X(238):.1f}" cy="{Y(7.57):.1f}" r="4" fill="{INK}"/>'
                + text(X(238) - 6, Y(7.57) + 20, 'uran-238', 12, 'end', INK, True)
                + text(240, 284, 'masstal A', 13, 'middle', INK, True)
                + text(10, 18, 'bindningsenergi per nukleon (MeV)', 13, 'start', INK, True))
    g = graf(440, 292, 0, 240, 0, 10, kurvor=[(be, BLA)],
             xtick=[(i, str(i)) for i in range(0, 241, 40)], ytick=[(i, str(i)) for i in range(0, 11, 2)],
             xnamn='', ynamn='', marg=(40, 24, 34, 52),
             etikett='Graf över bindningsenergi per nukleon i MeV mot masstal. Kurvan stiger brant från väte till '
                     'helium-4, når sin topp vid järn-56 med ungefär 8,8 MeV och sjunker sedan långsamt till ungefär '
                     '7,6 MeV vid uran-238.', extra=extra)
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def fig_tokamak():
    cx, cy = 210, 120
    ut = ''
    for dx, dy in ((-150, 0), (-106, -52), (0, -74), (106, -52), (150, 0), (106, 52), (0, 74), (-106, 52)):
        ut += (f'<rect x="{cx + dx - 9}" y="{cy + dy - 22}" width="18" height="44" rx="4" fill="#d9a441" '
               f'stroke="{INK}" stroke-width="1.4"/>')
    ut += (f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="74" fill="none" stroke="{GRA}" stroke-width="16" opacity="0.35"/>'
           + f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="74" fill="none" stroke="#e0559b" stroke-width="7"/>'
           + f'<ellipse cx="{cx}" cy="{cy}" rx="88" ry="34" fill="#f4f7fa" stroke="{GRA}" stroke-width="1.4"/>')
    ut += (linje((300, 198), (318, 222), INK, 1.4) + text(320, 236, 'magnetspole', 13, 'middle', INK, True)
           + linje((130, 183), (100, 222), INK, 1.4) + text(100, 236, 'plasma i en ring', 13, 'middle', '#b0306f', True))
    return svg(420, 246, 'En tokamak sedd snett ovanifrån: en ring av hett plasma omges av magnetspolar som sitter runt ringen.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    n_s = 500e6 / (17.6e6 * EV)
    return [
    U('bindningsenergikurvan och fusion', FAM,
      '<p>Grafen visar bindningsenergin per nukleon för olika atomkärnor.</p>{FIG}'
      '<p>För vilka kärnor kan fusion frigöra energi?</p>',
      Alt([('De lätta kärnorna, till vänster om toppen', True,
            'När lätta kärnor slås ihop hamnar produkten högre upp på kurvan. Nukleonerna blir hårdare bundna, och energi frigörs.'),
           ('De tunga kärnorna, till höger om toppen', False, 'Tunga kärnor frigör energi när de klyvs, alltså vid fission.'),
           ('Kärnor nära järn-56', False, 'Järn-56 ligger på toppen. Varken fusion eller fission av järn frigör energi.'),
           ('Alla kärnor, oavsett masstal', False, 'Om två tunga kärnor slås ihop hamnar produkten längre ned på kurvan, och då krävs energi.')]),
      [S('Hög bindningsenergi per nukleon betyder hårt bundna nukleoner', P('Energi frigörs när nukleonerna hamnar i en kärna '
         'där de är hårdare bundna, alltså högre upp på kurvan.')),
       S('Fusion av lätta kärnor', P('Till vänster om toppen stiger kurvan. När lätta kärnor slås ihop till en tyngre kärna '
         'hamnar den högre upp, och energi frigörs. Till höger om toppen är det i stället fission som frigör energi.'))],
      'Fusion frigör energi för de lätta kärnorna, till vänster om toppen vid järn-56.',
      'Var på kurvan hamnar kärnan som bildas när två lätta kärnor slås ihop?', 1,
      fig_bindning(), raknare=False, formaga=('begrepp',)),
    U('gravitationen håller ihop solens plasma', FAM,
      '<p>I solens inre är temperaturen omkring 15 miljoner kelvin, och där sker fusion. Solen har inga väggar och inga '
      'magneter som håller plasmat på plats.</p><p>Vad håller ihop det heta plasmat i solen?</p>',
      Alt([('Gravitationen från solens egen massa', True, 'Solens enorma massa drar ihop gasen och ger högt tryck och hög täthet i centrum.'),
           ('Den starka kraften mellan protonerna', False, 'Den starka kraften verkar bara på avstånd av ungefär en kärndiameter.'),
           ('Elektriska krafter mellan protonerna', False, 'Protonerna har samma laddning och stöter bort varandra.'),
           ('Solens yttre lager fungerar som en fast vägg', False, 'Solen består helt av gas och plasma. Den har ingen fast yta.')]),
      [S('Solens massa drar ihop plasmat', P('Solen har massan \\(2\\cdot10^{30}\\) kg. Gravitationen från all denna massa drar '
         'plasmat inåt, så att trycket och tätheten blir mycket höga i centrum.')),
       S('Varför det inte går på jorden', P('En reaktor på jorden har för liten massa för att gravitationen ska hålla ihop '
         'plasmat. Där används i stället starka magnetfält.'))],
      'Gravitationen från solens egen massa håller ihop plasmat.', 'Vilken kraft gör att solen är ett klot över huvud taget?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('tokamakens magnetfält', FAM,
      '<p>I en fusionsreaktor av typen tokamak är plasmat över 100 miljoner grader varmt. Magnetfält från stora spolar håller '
      'plasmat i en ring, en bit från reaktorns väggar.</p>{FIG}<p>Varför får plasmat inte ligga mot väggarna?</p>',
      Alt([('Väggarna skulle kyla plasmat så att fusionen stannar, och väggarna skulle skadas', True,
            'Ett plasma som rör väggarna förlorar snabbt sin energi, och väggarna klarar inte värmen.'),
           ('Plasmat skulle sväva bort om det inte hölls fast', False, 'Plasmat är en gas av laddade partiklar. Det är inte tyngdlöst.'),
           ('Magnetfältet ger plasmat den energi som behövs för fusion', False, 'Magnetfältet håller plasmat på plats. Det värms på andra sätt.'),
           ('Plasmat består av oladdade partiklar som väggarna laddar upp', False,
            'Plasmat består av laddade partiklar. Därför kan magnetfält styra det.')]),
      [S('Plasmat måste vara mycket varmt', P('Kärnorna måste ha så stor rörelseenergi att de kan komma nära varandra trots att '
         'de stöter bort varandra elektriskt. Det kräver temperaturer över 100 miljoner grader.')),
       S('Kontakt med väggen', P('Om plasmat rör väggen avger det sin energi dit. Plasmat kyls och fusionen stannar, och '
         'väggmaterialet skadas. Plasmat består av laddade partiklar, så magnetfält kan hålla det borta från väggarna.'))],
      'Väggarna skulle kyla plasmat så att fusionen stannar, och väggarna skulle skadas.',
      'Vad händer med en het gas som rör vid en kall vägg?', 1,
      fig_tokamak(), raknare=False, formaga=('begrepp',)),
    U('energi per kilogram bränsle', FAM,
      '<p>Tabellen visar hur mycket energi som frigörs per kilogram av tre bränslen.</p>'
      + tabell(['Bränsle', 'Energi per kilogram'], [['Stenkol (förbränning)', '30 MJ'], ['Uran-235 (fission)', '\\(8{,}2\\cdot10^{13}\\) J'],
                                                     ['Deuterium och tritium (fusion)', '\\(3{,}4\\cdot10^{14}\\) J']])
      + '<p>Hur många gånger mer energi per kilogram ger fusionsbränslet än stenkol?</p>',
      Num(3.4e14 / 30e6, None, 1.2e5),
      [givet('Stenkol \\(30\\ \\text{MJ}=3{,}0\\cdot10^7\\) J per kg, fusionsbränsle \\(3{,}4\\cdot10^{14}\\) J per kg. Sökt: kvoten.'),
       S('Dela energierna med varandra', M('\\dfrac{3{,}4\\cdot10^{14}\\ \\text{J}}{3{,}0\\cdot10^{7}\\ \\text{J}}\\approx1{,}1\\cdot10^{7}')),
       S('Vad betyder det?', P('Ett kilogram fusionsbränsle ger lika mycket energi som ungefär elva tusen ton stenkol.'))],
      'Fusionsbränslet ger ungefär \\(1{,}1\\cdot10^{7}\\) gånger så mycket energi per kilogram.',
      'Gör om 30 MJ till joule först.', 1,
      None, formaga=('procedur',)),
    U('rekordet i JET', FAM,
      '<p>År 2021 slog fusionsreaktorn JET i England rekord. Under 5,0 s frigjordes energin 59 MJ.</p>'
      '<p>Hur stor var reaktorns medeleffekt under de fem sekunderna?</p>',
      Num(59 / 5.0, 'MW', 0.12),
      [givet('\\(E=59\\) MJ, \\(t=5{,}0\\) s. Sökt: medeleffekten \\(P\\).'),
       S('Effekt: \\(P=\\dfrac{E}{t}\\)', M('P=\\dfrac{59\\ \\text{MJ}}{5{,}0\\ \\text{s}}\\approx12\\ \\text{MW}')),
       S('Jämför', P('Ett vanligt kärnkraftverk ger ungefär 1 000 MW el hela tiden. JET var ett försök och gav ingen el.'))],
      'Medeleffekten var ungefär 12 MW.', 'Effekt är energi per tid.', 1,
      None, formaga=('procedur',)),
    U('solens energi på en timme', FAM,
      '<p>Fusionen i solen gör att den strålar ut effekten \\(3{,}85\\cdot10^{26}\\) W.</p>'
      '<p>Hur mycket energi strålar solen ut under en timme?</p>',
      Num(3.85e26 * 3600, 'J', 1.4e28),
      [givet('\\(P=3{,}85\\cdot10^{26}\\) W, \\(t=1\\ \\text{h}=3\\,600\\) s. Sökt: energin \\(E\\).'),
       S('Energi: \\(E=Pt\\)', M('E=3{,}85\\cdot10^{26}\\ \\text{W}\\cdot3\\,600\\ \\text{s}'), M('E\\approx1{,}4\\cdot10^{30}\\ \\text{J}'))],
      'Solen strålar ut ungefär \\(1{,}4\\cdot10^{30}\\) J på en timme.', 'Hur många sekunder är en timme?', 1,
      None, formaga=('procedur',)),
    U('laserförsöket i USA', FAM,
      '<p>Vid ett försök i USA år 2022 träffade laserljus med energin 2,05 MJ en liten kula med fusionsbränsle. Fusionen i '
      'kulan frigjorde 3,15 MJ.</p><p>Hur många gånger mer energi frigjordes än laserljuset förde in?</p>',
      Num(3.15 / 2.05, None, 0.016),
      [givet('Tillförd energi 2,05 MJ, frigjord energi 3,15 MJ. Sökt: kvoten.'),
       S('Dela frigjord energi med tillförd energi', M('\\dfrac{3{,}15\\ \\text{MJ}}{2{,}05\\ \\text{MJ}}\\approx1{,}5')),
       S('Är det en energikälla?', P('Det var första gången fusion gav mer energi än laserljuset förde in. Men lasrarna behövde '
         'ungefär 300 MJ från elnätet, så hela anläggningen gav ingen energi över.'))],
      'Det frigjordes ungefär 1,5 gånger så mycket energi.', 'Dela den frigjorda energin med den tillförda.', 1,
      None, formaga=('procedur',)),
    U('bindningsenergi per nukleon i en tabell', FAM,
      '<p>Tabellen visar bindningsenergin per nukleon för några lätta kärnor.</p>'
      + tabell(['Kärna', 'Bindningsenergi per nukleon'], [['\\({}^{2}\\mathrm H\\)', '1,11 MeV'], ['\\({}^{3}\\mathrm H\\)', '2,83 MeV'],
                                                         ['\\({}^{3}\\mathrm{He}\\)', '2,57 MeV'], ['\\({}^{4}\\mathrm{He}\\)', '7,07 MeV']])
      + '<p>Två deuteriumkärnor, \\({}^{2}\\mathrm H\\), slås ihop till en helium-4-kärna. Hur mycket energi frigörs?</p>',
      Num(4 * 7.07 - 2 * 2 * 1.11, 'MeV', 0.24),
      [S('Bindningsenergin för hela kärnan', P('Multiplicera bindningsenergin per nukleon med antalet nukleoner.'),
         M('{}^{2}\\mathrm H:\\ 2\\cdot1{,}11=2{,}22\\ \\text{MeV}'), M('{}^{4}\\mathrm{He}:\\ 4\\cdot7{,}07=28{,}28\\ \\text{MeV}')),
       S('Frigjord energi är ökningen av bindningsenergin', M('E=28{,}28-2\\cdot2{,}22\\ \\text{MeV}'),
         M('E\\approx23{,}8\\ \\text{MeV}'))],
      'Det frigörs ungefär 24 MeV.', 'Hur stor är bindningsenergin för hela kärnan, före och efter?', 2,
      None, formaga=('procedur', 'begrepp')),
    U('reaktioner per sekund i ett fusionskraftverk', FAM,
      '<p>Ett fusionskraftverk ska ge värmeeffekten 500 MW. Varje D–T-reaktion frigör 17,6 MeV.</p>'
      '<p>Hur många reaktioner måste ske varje sekund?</p>',
      Num(n_s, None, n_s * 0.01),
      [givet('\\(P=500\\ \\text{MW}=5{,}00\\cdot10^8\\) W, energin per reaktion 17,6 MeV. Sökt: antal reaktioner per sekund.'),
       S('Energin per reaktion i joule', M('17{,}6\\cdot10^6\\cdot1{,}602\\cdot10^{-19}\\ \\text{J}'), M('\\approx2{,}82\\cdot10^{-12}\\ \\text{J}')),
       S('Antal per sekund = effekten delad med energin per reaktion',
         M('N=\\dfrac{5{,}00\\cdot10^8\\ \\text{J/s}}{2{,}82\\cdot10^{-12}\\ \\text{J}}'), M('N\\approx1{,}8\\cdot10^{20}\\ \\text{per sekund}'))],
      'Det måste ske ungefär \\(1{,}8\\cdot10^{20}\\) reaktioner varje sekund.', 'Hur många joule är 17,6 MeV?', 2,
      None, formaga=('procedur',)),
    U('deuterium i havsvatten', FAM,
      '<p>En liter havsvatten innehåller ungefär 0,033 g deuterium. Om all deuterium fusioneras frigörs ungefär '
      '\\(3{,}5\\cdot10^{11}\\) J per gram. En liter bensin ger 34 MJ när den förbränns.</p>'
      '<p>Hur många liter bensin motsvarar deuteriumet i en liter havsvatten?</p>',
      Num(0.033 * 3.5e11 / 34e6, 'liter', 3.4),
      [givet('\\(m=0{,}033\\) g, \\(3{,}5\\cdot10^{11}\\) J per gram, bensin \\(34\\ \\text{MJ}=3{,}4\\cdot10^7\\) J per liter. '
             'Sökt: antal liter bensin.'),
       S('Energin ur deuteriumet', M('E=0{,}033\\cdot3{,}5\\cdot10^{11}\\ \\text{J}\\approx1{,}16\\cdot10^{10}\\ \\text{J}')),
       S('Dela med bensinens energi per liter', M('\\dfrac{1{,}16\\cdot10^{10}\\ \\text{J}}{3{,}4\\cdot10^{7}\\ \\text{J}}\\approx340'))],
      'En liter havsvatten motsvarar ungefär 340 liter bensin.', 'Räkna först ut hur mycket energi deuteriumet ger.', 2,
      None, formaga=('procedur',)),
    ]


UPPG = uppgifter()
