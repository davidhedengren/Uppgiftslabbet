"""Fy1, Fission (fission), andra omgången. Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 34 kort på nivå 1–2 efter första omgången (fy1_fission.py). Många räknade energi per klyvning eller
antal klyvningar för uran-235. Här finns
klyvning av plutonium-239, en graf över neutroner per generation i tre reaktorer, anrikat uran, energikedjan i ett
kraftverk, energi per nukleon, ett dygns produktion, förbrukat uran-235 per dygn, massminskningen under ett år och
en tabell över bindningsenergi per nukleon.
"""
from .figurer import BLA, GRON, INK, ROD, graf, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fission'
VARDESIFFROR = 2
FAM = 'Fission och energiutvinning'
C = 2.998e8


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ figurer
def fig_generationer():
    kurvor = [(lambda x: 100 * 1.5 ** x if x <= 5 else None, ROD), (lambda x: 100.0 if x <= 5 else None, BLA),
              (lambda x: 100 * 0.7 ** x if x <= 5 else None, GRON)]

    def extra(X, Y):
        ut = ''
        for f, farg in kurvor:
            for g in range(6):
                ut += f'<circle cx="{X(g):.1f}" cy="{Y(f(g)):.1f}" r="4" fill="{farg}"/>'
        ut += (text(X(5) + 12, Y(759) + 5, 'A', 15, 'start', ROD, True)
               + text(X(5) + 12, Y(100) - 4, 'B', 15, 'start', BLA, True)
               + text(X(5) + 12, Y(17) - 3, 'C', 15, 'start', GRON, True)
               + text(232, 284, 'generation', 13, 'middle', INK, True)
               + text(10, 18, 'antal fria neutroner', 13, 'start', INK, True))
        return ut
    g = graf(440, 292, 0, 5.6, 0, 800, kurvor=kurvor,
             xtick=[(i, str(i)) for i in range(6)], ytick=[(i, str(i)) for i in range(0, 801, 200)],
             xnamn='', ynamn='', marg=(48, 30, 34, 52),
             etikett='Graf över antalet fria neutroner i generation 0 till 5 för tre reaktorer. I reaktor A ökar antalet '
                     'från 100 till ungefär 760. I reaktor B är det 100 i varje generation. I reaktor C minskar det från '
                     '100 till ungefär 17.', extra=extra)
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    e_dygn = 3000e6 * 24 * 3600
    m_dygn = e_dygn / 8.2e10 / 1000
    e_ar = 2800e6 * 365 * 24 * 3600
    dm_ar = e_ar / C ** 2
    q_tab = 141 * 8.33 + 92 * 8.51 - 235 * 7.59
    return [
    U('klyvning av plutonium-239', FAM,
      '<p>I en reaktor bildas plutonium-239, som också kan klyvas av neutroner. En möjlig klyvning är</p>'
      '\\[{}^{239}_{94}\\mathrm{Pu}+{}^{1}_{0}\\mathrm n\\rightarrow{}^{134}_{54}\\mathrm{Xe}+X+3\\,{}^{1}_{0}\\mathrm n\\]'
      '<p>Vilket masstal har kärnan \\(X\\)?</p>',
      Antal(103),
      [S('Masstalet bevaras', P('Summan av masstalen är lika stor före och efter pilen. De tre neutronerna har masstalet 1 var.'),
         M('239+1=134+A+3\\cdot1'), M('A=240-137=103')),
       S('Kontrollera med atomnumret', M('94+0=54+Z'), M('Z=40'),
         P('Atomnummer 40 är zirkonium, så \\(X\\) är zirkonium-103.'))],
      'Kärnan \\(X\\) har masstalet 103.', 'Glöm inte de tre neutronerna efter pilen.', 1,
      None, raknare=False, formaga=('procedur',)),
    U('neutroner per generation i tre reaktorer', FAM,
      '<p>Grafen visar antalet fria neutroner i tre reaktorer, generation för generation. Varje generation är de neutroner '
      'som bildas vid klyvningarna i generationen före.</p>{FIG}<p>Vilken reaktor är i jämn drift, med samma effekt hela '
      'tiden?</p>',
      Alt([('Reaktor B', True, 'Antalet neutroner är detsamma i varje generation, så det sker lika många klyvningar per sekund.'),
           ('Reaktor A', False, 'I A växer antalet neutroner för varje generation. Klyvningarna blir fler och effekten ökar.'),
           ('Reaktor C', False, 'I C minskar antalet neutroner. Kedjereaktionen dör ut, som när reaktorn stängs av.'),
           ('Alla tre, eftersom alla började med 100 neutroner', False,
            'Det som avgör är hur antalet ändras från generation till generation, inte hur många det var från början.')]),
      [S('Jämn drift betyder lika många klyvningar hela tiden', P('Varje klyvning ger samma energi. Lika många klyvningar per '
         'sekund ger samma effekt.')),
       S('Läs av kurvorna', P('B ligger kvar på 100 neutroner. Där orsakar i genomsnitt exakt en neutron från varje klyvning '
         'en ny klyvning. A växer och C minskar.'))],
      'Reaktor B är i jämn drift.', 'Vilken kurva ändras inte från generation till generation?', 1,
      fig_generationer(), raknare=False, formaga=('begrepp',)),
    U('anrikat uran', FAM,
      '<p>Naturligt uran består till 0,7 % av uran-235. Resten är nästan bara uran-238, som inte klyvs av långsamma '
      'neutroner. Bränslet i de svenska reaktorerna är anrikat uran.</p><p>Vad betyder det att uranet är anrikat?</p>',
      Alt([('Andelen uran-235 har ökats till några procent', True,
            'Med fler uran-235-kärnor fångas tillräckligt många neutroner av kärnor som kan klyvas.'),
           ('Allt uran-238 har tagits bort', False, 'Bränslet består fortfarande mest av uran-238. Bara några procent är uran-235.'),
           ('Uranet har blandats med vatten som bromsar neutronerna', False,
            'Vattnet är moderatorn och finns runt bränslestavarna. Det är inte det som menas med anrikning.'),
           ('Uranet har gjorts mer radioaktivt i en accelerator', False,
            'Vid anrikning skiljs isotoperna åt. Inga kärnor ändras.')]),
      [S('Bara uran-235 klyvs av långsamma neutroner', P('I naturligt uran är bara 7 kärnor av 1 000 uran-235. Det räcker inte '
         'för att hålla igång en kedjereaktion i en vanlig reaktor.')),
       S('Anrikning', P('Vid anrikning ökas andelen uran-235 till några procent. Resten av bränslet är fortfarande uran-238.'))],
      'Anrikat uran har en högre andel uran-235 än naturligt uran, några procent i stället för 0,7 %.',
      'Vilken av isotoperna behövs för kedjereaktionen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('energin i ett kilogram uran-235 i kWh', FAM,
      '<p>Om alla kärnor i ett kilogram uran-235 klyvs frigörs \\(8{,}2\\cdot10^{13}\\) J.</p>'
      '<p>Hur många kWh är det?</p>',
      Num(8.2e13 / 3.6e6, 'kWh', 2.3e5),
      [givet('\\(E=8{,}2\\cdot10^{13}\\) J. Sökt: energin i kWh.'),
       S('Omvandling: \\(1\\ \\text{kWh}=3{,}6\\cdot10^{6}\\ \\text{J}\\)', P('En kilowattimme är 1 000 W under 3 600 s.'),
         M('E=\\dfrac{8{,}2\\cdot10^{13}}{3{,}6\\cdot10^{6}}\\ \\text{kWh}'), M('E\\approx2{,}3\\cdot10^{7}\\ \\text{kWh}')),
       S('Vad betyder det?', P('En villa använder ungefär 20 000 kWh på ett år. Ett kilogram uran-235 ger alltså lika mycket '
         'energi som drygt tusen villor använder på ett år.'))],
      'Det är ungefär \\(2{,}3\\cdot10^{7}\\) kWh.', 'Hur många joule är en kilowattimme?', 1,
      None, formaga=('procedur',)),
    U('energi per nukleon vid klyvning', FAM,
      '<p>När en urankärna med 235 nukleoner klyvs frigörs ungefär 200 MeV.</p>'
      '<p>Hur mycket energi är det per nukleon?</p>',
      Num(200 / 235, 'MeV', 0.0085),
      [givet('\\(E=200\\) MeV, 235 nukleoner. Sökt: energin per nukleon.'),
       S('Dela energin med antalet nukleoner', M('\\dfrac{200\\ \\text{MeV}}{235}\\approx0{,}85\\ \\text{MeV}')),
       S('Jämför med kemi', P('Vid förbränning frigörs bara några elektronvolt per molekyl. Vid klyvning är det nästan en '
         'miljon elektronvolt per nukleon.'))],
      'Det frigörs ungefär 0,85 MeV per nukleon.', 'Dela upp energin lika på alla nukleoner.', 1,
      None, formaga=('procedur',)),
    U('ett dygns elproduktion', FAM,
      '<p>En reaktor i ett kärnkraftverk ger den elektriska effekten 1 200 MW.</p>'
      '<p>Hur många GWh elektrisk energi ger den under ett dygn?</p>',
      Num(1200 * 24 / 1000, 'GWh', 0.29),
      [givet('\\(P=1\\,200\\ \\text{MW}=1{,}2\\ \\text{GW}\\), \\(t=24\\) h. Sökt: energin \\(E\\) i GWh.'),
       S('Energi: \\(E=Pt\\)', M('E=1{,}2\\ \\text{GW}\\cdot24\\ \\text{h}'), M('E\\approx29\\ \\text{GWh}'))],
      'Reaktorn ger ungefär 29 GWh el under ett dygn.', 'Räkna med effekten i GW och tiden i timmar.', 1,
      None, formaga=('procedur',)),
    U('energikedjan i ett kärnkraftverk', FAM,
      '<p>I ett kärnkraftverk omvandlas energi i flera steg innan den når elnätet.</p>'
      '<p>Vilken ordning är rätt?</p>',
      Alt([('kärnenergi → värme i vattnet → rörelseenergi i ånga och turbin → elektrisk energi', True,
            'Klyvningarna värmer vattnet, ångan driver turbinen och generatorn ger el.'),
           ('kärnenergi → elektrisk energi → värme i vattnet → rörelseenergi i turbinen', False,
            'Reaktorn ger ingen el direkt. Elen kommer från generatorn, som drivs av turbinen.'),
           ('kärnenergi → rörelseenergi i turbinen → värme i vattnet → elektrisk energi', False,
            'Det är ångan från det uppvärmda vattnet som driver turbinen, så värmen kommer före turbinen.'),
           ('värme i vattnet → kärnenergi → rörelseenergi i turbinen → elektrisk energi', False,
            'Energin kommer från klyvningarna i bränslet. Det är de som värmer vattnet.')]),
      [S('I reaktorn', P('Klyvningsprodukterna får stor rörelseenergi. De bromsas i bränslet, som blir varmt och värmer '
         'vattnet, så att det bildas ånga.')),
       S('I turbinen och generatorn', P('Ångan sätter turbinen i rörelse. Turbinen driver generatorn, där rörelseenergin '
         'omvandlas till elektrisk energi.'))],
      'Kärnenergi blir värme i vattnet, sedan rörelseenergi i ångan och turbinen och sist elektrisk energi i generatorn.',
      'Vad är det som får turbinen att snurra?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('uran-235 som går åt på ett dygn', FAM,
      '<p>En reaktor utvecklar värmeeffekten 3 000 MW. Ett gram uran-235 ger \\(8{,}2\\cdot10^{10}\\) J när alla kärnor '
      'klyvs.</p><p>Hur stor massa uran-235 klyvs i reaktorn under ett dygn?</p>',
      Num(m_dygn, 'kg', 0.032),
      [givet('\\(P=3\\,000\\ \\text{MW}=3{,}0\\cdot10^{9}\\) W, \\(t=24\\ \\text{h}=86\\,400\\) s, '
             '\\(8{,}2\\cdot10^{10}\\) J per gram. Sökt: massan uran-235.'),
       S('Energi: \\(E=Pt\\)', M('E=3{,}0\\cdot10^{9}\\ \\text{W}\\cdot86\\,400\\ \\text{s}'),
         M('E\\approx2{,}59\\cdot10^{14}\\ \\text{J}')),
       S('Dela med energin per gram', M('m=\\dfrac{2{,}59\\cdot10^{14}\\ \\text{J}}{8{,}2\\cdot10^{10}\\ \\text{J/g}}'),
         M('m\\approx3\\,200\\ \\text{g}=3{,}2\\ \\text{kg}'))],
      'Det klyvs ungefär 3,2 kg uran-235 under ett dygn.', 'Hur mycket energi utvecklar reaktorn under ett dygn?', 2,
      None, formaga=('procedur',)),
    U('massminskningen i en reaktor under ett år', FAM,
      '<p>En reaktor utvecklar värmeeffekten 2 800 MW under ett helt år. Värmen förs bort med vatten och ånga.</p>'
      '<p>Hur mycket har massan av bränslet och klyvningsprodukterna minskat efter året?</p>',
      Num(dm_ar, 'kg', 0.0098),
      [givet('\\(P=2\\,800\\ \\text{MW}=2{,}8\\cdot10^{9}\\) W, \\(t=365\\cdot24\\cdot3\\,600\\ \\text{s}\\approx3{,}15\\cdot10^{7}\\) s. '
             'Sökt: massminskningen \\(\\Delta m\\).'),
       S('Energi: \\(E=Pt\\)', M('E=2{,}8\\cdot10^{9}\\ \\text{W}\\cdot3{,}15\\cdot10^{7}\\ \\text{s}'),
         M('E\\approx8{,}83\\cdot10^{16}\\ \\text{J}')),
       S('Massa och energi: \\(E=\\Delta m\\,c^2\\)', M('\\Delta m=\\dfrac{E}{c^2}=\\dfrac{8{,}83\\cdot10^{16}\\ \\text{J}}'
         '{(3{,}00\\cdot10^{8}\\ \\text{m/s})^2}'), M('\\Delta m\\approx0{,}98\\ \\text{kg}')),
       S('Vart tog massan vägen?', P('Bränslet förvandlas till klyvningsprodukter, men nästan all massa finns kvar. Bara '
         'knappt ett kilogram motsvarar energin som har förts bort som värme.'))],
      'Massan minskar med ungefär 0,98 kg under året.', 'Räkna först ut hur mycket energi som förs bort under året.', 2,
      None, formaga=('procedur', 'begrepp')),
    U('frigjord energi ur en tabell över bindningsenergi', FAM,
      '<p>En urankärna klyvs enligt</p>'
      '\\[{}^{235}_{92}\\mathrm U+{}^{1}_{0}\\mathrm n\\rightarrow{}^{141}_{56}\\mathrm{Ba}+{}^{92}_{36}\\mathrm{Kr}+3\\,{}^{1}_{0}\\mathrm n\\]'
      '<p>Tabellen visar bindningsenergin per nukleon för kärnorna.</p>'
      + tabell(['Kärna', 'Bindningsenergi per nukleon'], [['uran-235', '7,59 MeV'], ['barium-141', '8,33 MeV'],
                                                         ['krypton-92', '8,51 MeV']])
      + '<p>Hur mycket energi frigörs vid klyvningen?</p>',
      Num(q_tab, 'MeV', 1.7),
      [S('Bindningsenergin för hela kärnan', P('Multiplicera bindningsenergin per nukleon med antalet nukleoner. Fria '
         'neutroner har ingen bindningsenergi.'),
         M('{}^{235}\\mathrm U:\\ 235\\cdot7{,}59\\approx1\\,784\\ \\text{MeV}'),
         M('{}^{141}\\mathrm{Ba}:\\ 141\\cdot8{,}33\\approx1\\,175\\ \\text{MeV}'),
         M('{}^{92}\\mathrm{Kr}:\\ 92\\cdot8{,}51\\approx783\\ \\text{MeV}')),
       S('Frigjord energi är ökningen av bindningsenergin', M('E=1\\,175+783-1\\,784\\ \\text{MeV}'),
         M('E\\approx174\\ \\text{MeV}'))],
      'Det frigörs ungefär 170 MeV.', 'Hur stor är bindningsenergin för hela kärnan, före och efter?', 2,
      None, formaga=('procedur', 'begrepp')),
    ]


UPPG = uppgifter()
