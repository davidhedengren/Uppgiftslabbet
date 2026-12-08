"""Fy1, Kärnreaktioner (karnreaktioner). Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 46 kort på nivå 1–2, men nästan inga figurer, och delmomentet Energi i kärnreaktioner hade bara åtta kort.
Här finns en pil i ett N–Z-diagram, en sönderfallskedja från uran-238, neutronerna vid alfasönderfall, en tabell med en
felaktig reaktionsformel, massminskningen ur energin, vart massan tar vägen, fluor-18 i en cyklotron, toriumserien till
bly-208, Rutherfords reaktion som kräver energi och bor-10 som fångar en neutron.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Antal, Flera, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'karnreaktioner'
VARDESIFFROR = 2
RF = 'Reaktionsformler och bevarandelagar'
ALFA = 'Alfasönderfall'
EN = 'Energi i kärnreaktioner'
GRA = '#4a5b6a'
NAT = '#A29EA8'
U_MEV = 931.5


def pil(p, q, farg=INK, w=2.6, spets=11):
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ figurer
def fig_nz():
    x0, y0, k, nN, nZ = 110, 26, 40, 6, 5
    ut = ''
    for i in range(nN + 1):
        ut += linje((x0 + i * k, y0), (x0 + i * k, y0 + nZ * k), NAT, 1.2)
    for j in range(nZ + 1):
        ut += linje((x0, y0 + j * k), (x0 + nN * k, y0 + j * k), NAT, 1.2)
    for i, v in enumerate(range(124, 124 + nN)):
        ut += text(x0 + i * k + k / 2, y0 + nZ * k + 18, str(v), 12, 'middle', GRA, True)
    for j, v in enumerate(range(86, 86 - nZ, -1)):
        ut += text(x0 - 8, y0 + j * k + k / 2 + 4, str(v), 12, 'end', GRA, True)
    sx, sy = x0 + 4 * k + k / 2, y0 + 0 * k + k / 2
    ex, ey = x0 + 2 * k + k / 2, y0 + 2 * k + k / 2
    ut += (f'<rect x="{sx - k / 2 + 3}" y="{sy - k / 2 + 3}" width="{k - 6}" height="{k - 6}" fill="#cfe0f3" stroke="{BLA}" stroke-width="1.6"/>'
           + f'<rect x="{ex - k / 2 + 3}" y="{ey - k / 2 + 3}" width="{k - 6}" height="{k - 6}" fill="#f6d5d1" stroke="{ROD}" stroke-width="1.6"/>'
           + pil((sx - 8, sy + 8), (ex + 8, ey - 8), ROD, 2.8)
           + text(x0 + nN * k / 2, y0 + nZ * k + 38, 'antal neutroner N', 13, 'middle', INK, True)
           + f'<text x="{x0 - 40}" y="{y0 + nZ * k / 2}" font-size="13" text-anchor="middle" fill="{INK}" font-weight="700" '
             f'transform="rotate(-90 {x0 - 40} {y0 + nZ * k / 2})">antal protoner Z</text>')
    return svg(420, 274, 'Ett rutnät med antal neutroner N från 124 till 129 vågrätt och antal protoner Z från 82 till 86 '
               'lodrätt. En pil går från rutan N = 128, Z = 86 snett ned till vänster till rutan N = 126, Z = 84.', ut)


def fig_kedja():
    ut = ''
    lad = [('U-238', 'Z = 92'), ('Th-234', 'Z = ?'), ('Pa-234', 'Z = ?'), ('U-234', 'Z = ?')]
    xs, w = [12, 120, 228, 336], 72
    for x, (namn, z) in zip(xs, lad):
        ut += (f'<rect x="{x}" y="44" width="{w}" height="56" rx="6" fill="#f4f7fa" stroke="{INK}" stroke-width="1.6"/>'
               + text(x + w / 2, 67, namn, 14, 'middle', INK, True) + text(x + w / 2, 89, z, 13, 'middle', BLA, True))
    for x, lab in zip(xs[:3], ('α', 'β⁻', 'β⁻')):
        ut += pil((x + w + 3, 72), (x + 108 - 3, 72), ROD, 2.2) + text(x + w + 18, 36, lab, 16, 'middle', ROD, True)
    return svg(420, 112, 'En sönderfallskedja: U-238 med Z = 92 sönderfaller med alfa till Th-234, som sönderfaller med '
               'beta-minus till Pa-234, som sönderfaller med beta-minus till U-234.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    dm_N = (16.999132 + 1.007825) - (14.003074 + 4.002603)
    dm_B = (10.012937 + 1.008665) - (7.016004 + 4.002603)
    return [
    U('pil i ett N–Z-diagram', RF,
      '<p>Diagrammet visar antalet neutroner och protoner i en kärna före och efter ett sönderfall. Pilen går från '
      'moderkärnan till dotterkärnan.</p>{FIG}<p>Vilket sönderfall visar pilen?</p>',
      Alt([('Alfasönderfall', True, 'Både protonerna och neutronerna minskar med 2. Kärnan har förlorat en heliumkärna.'),
           ('Beta-minus-sönderfall', False, 'Då blir en neutron en proton. Z ökar med 1 och N minskar med 1.'),
           ('Beta-plus-sönderfall', False, 'Då blir en proton en neutron. Z minskar med 1 och N ökar med 1.'),
           ('Gammasönderfall', False, 'Vid gammasönderfall ändras varken Z eller N, så kärnan flyttar sig inte i diagrammet.')]),
      [S('Läs av före och efter', P('Före: \\(N=128\\), \\(Z=86\\). Efter: \\(N=126\\), \\(Z=84\\).')),
       S('Vad har kärnan förlorat?', P('Två protoner och två neutroner, alltså en heliumkärna \\({}^{4}_{2}\\mathrm{He}\\). '
         'Det är ett alfasönderfall.'))],
      'Pilen visar ett alfasönderfall.', 'Hur många protoner och hur många neutroner har kärnan förlorat?', 1,
      fig_nz(), raknare=False, formaga=('begrepp',)),
    U('sönderfallskedjan från uran-238', RF,
      '<p>Uran-238 sönderfaller i flera steg. Figuren visar de tre första.</p>{FIG}'
      '<p>Vilket atomnummer har protaktinium-234 (Pa-234)?</p>',
      Antal(91),
      [S('Alfasönderfall: Z minskar med 2', M('Z_{\\text{Th}}=92-2=90')),
       S('Beta-minus-sönderfall: Z ökar med 1', P('En neutron blir en proton.'), M('Z_{\\text{Pa}}=90+1=91')),
       S('Kontroll med nästa steg', P('Ett beta-minus-sönderfall till ger \\(Z=92\\), alltså uran igen. Det stämmer med figuren.'))],
      'Protaktinium-234 har atomnumret 91.', 'Hur ändras atomnumret vid ett alfasönderfall och vid ett beta-minus-sönderfall?', 1,
      fig_kedja(), raknare=False, formaga=('procedur', 'begrepp')),
    U('neutronerna vid ett alfasönderfall', ALFA,
      '<p>Radium-226 alfasönderfaller till radon-222.</p><p>Hur ändras antalet neutroner i kärnan?</p>',
      Alt([('Det minskar med 2', True, 'Alfapartikeln innehåller två neutroner.'),
           ('Det minskar med 4', False, 'Det är masstalet som minskar med 4: två protoner och två neutroner.'),
           ('Det ökar med 2', False, 'Kärnan förlorar neutroner. Den får inga nya.'),
           ('Det ändras inte', False, 'Alfapartikeln är en heliumkärna med två protoner och två neutroner.')]),
      [S('Alfapartikeln: \\({}^{4}_{2}\\mathrm{He}\\)', P('Den består av två protoner och två neutroner.')),
       S('Räkna neutronerna: \\(N=A-Z\\)', M('N_{\\text{Ra}}=226-88=138'), M('N_{\\text{Rn}}=222-86=136'),
         P('Antalet neutroner minskar med 2.'))],
      'Antalet neutroner minskar med 2.', 'Vad består en alfapartikel av?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('vilken reaktionsformel är fel', RF,
      '<p>Tabellen visar fyra reaktionsformler. En av dem är fel.</p>'
      + tabell(['Nr', 'Reaktionsformel'], [
          ['1', '\\({}^{226}_{88}\\mathrm{Ra}\\rightarrow{}^{222}_{86}\\mathrm{Rn}+{}^{4}_{2}\\mathrm{He}\\)'],
          ['2', '\\({}^{14}_{6}\\mathrm{C}\\rightarrow{}^{14}_{7}\\mathrm{N}+{}^{0}_{-1}\\mathrm{e}+\\bar\\nu\\)'],
          ['3', '\\({}^{235}_{92}\\mathrm{U}+{}^{1}_{0}\\mathrm{n}\\rightarrow{}^{141}_{56}\\mathrm{Ba}+{}^{92}_{36}\\mathrm{Kr}+3\\,{}^{1}_{0}\\mathrm{n}\\)'],
          ['4', '\\({}^{24}_{11}\\mathrm{Na}\\rightarrow{}^{24}_{12}\\mathrm{Mg}+{}^{0}_{+1}\\mathrm{e}+\\nu\\)']])
      + '<p>Vilken reaktionsformel är fel?</p>',
      Alt([('Reaktion 1', False, 'Masstal: \\(226=222+4\\). Laddning: \\(88=86+2\\). Den stämmer.'),
           ('Reaktion 2', False, 'Masstal: \\(14=14+0\\). Laddning: \\(6=7-1\\). Den stämmer.'),
           ('Reaktion 3', False, 'Masstal: \\(235+1=141+92+3\\). Laddning: \\(92=56+36\\). Den stämmer.'),
           ('Reaktion 4', True, 'Laddningen före är 11 men efter \\(12+1=13\\). Laddningen bevaras inte.')]),
      [S('Bevarandelagarna', P('Summan av masstalen och summan av laddningstalen ska vara lika före och efter.')),
       S('Kontrollera laddningen i reaktion 4', M('\\text{före: }11'), M('\\text{efter: }12+1=13'),
         P('Laddningen bevaras inte. Natrium-24 sönderfaller i själva verket med beta-minus, alltså med en elektron.')),
       S('De andra stämmer', P('I reaktion 1, 2 och 3 stämmer både masstal och laddning.'))],
      'Reaktion 4 är fel, eftersom laddningen inte bevaras.', 'Summera de nedre talen före och efter pilen.', 1,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('massminskningen ur energin', EN,
      '<p>Vid en kärnreaktion frigörs energin 4,8 MeV.</p><p>Hur stor är massminskningen?</p>',
      Num(4.8 / U_MEV, 'u', 5e-5),
      [givet('\\(E=4{,}8\\) MeV. Sökt: massminskningen \\(\\Delta m\\) i u.'),
       S('Omvandling: \\(1\\ \\text{u}\\) motsvarar \\(931{,}5\\ \\text{MeV}\\)', M('\\Delta m=\\dfrac{4{,}8}{931{,}5}\\ \\text{u}'),
         M('\\Delta m\\approx5{,}2\\cdot10^{-3}\\ \\text{u}'))],
      'Massan minskar med ungefär \\(5{,}2\\cdot10^{-3}\\) u.', 'Hur många MeV motsvarar 1 u?', 1,
      None, formaga=('procedur',)),
    U('vart den saknade massan tar vägen', EN,
      '<p>Vid ett alfasönderfall är dotterkärnan och alfapartikeln tillsammans lite lättare än moderkärnan.</p>'
      '<p>Vad har hänt med den saknade massan?</p>',
      Alt([('Den motsvarar energi som frigörs, främst som rörelseenergi hos alfapartikeln', True,
            'Massa och energi hänger ihop enligt \\(E=mc^2\\).'),
           ('Några nukleoner har försvunnit', False, 'Antalet nukleoner är lika före och efter. Masstalet bevaras.'),
           ('Massan har använts för att bygga ihop alfapartikeln', False, 'Alfapartikeln fanns redan som nukleoner i kärnan.'),
           ('Den har blivit nya elektroner', False, 'Vid alfasönderfall bildas inga elektroner.')]),
      [S('Masstalet bevaras', P('Antalet protoner och neutroner är detsamma före och efter. Ingen nukleon försvinner.')),
       S('Massa och energi: \\(E=mc^2\\)', P('Nukleonerna är hårdare bundna efter sönderfallet. Massminskningen motsvarar '
         'den energi som frigörs, och den mesta blir rörelseenergi hos alfapartikeln.'))],
      'Den saknade massan motsvarar frigjord energi, främst alfapartikelns rörelseenergi.', 'Tänk på \\(E=mc^2\\).', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('fluor-18 tillverkas i en cyklotron', RF,
      '<p>På sjukhus tillverkas fluor-18 till PET-undersökningar. Protoner skjuts mot syre-18:</p>'
      '<p>\\[{}^{18}_{8}\\mathrm{O}+{}^{1}_{1}\\mathrm{H}\\rightarrow{}^{18}_{9}\\mathrm{F}+X\\]</p>'
      '<p>Vilket masstal och vilket atomnummer har \\(X\\)?</p>',
      Flera([Antal(1), Antal(0)], ['masstal', 'atomnummer']),
      [S('Masstalet bevaras', M('18+1=18+A'), M('A=1')),
       S('Laddningen bevaras', M('8+1=9+Z'), M('Z=0')),
       S('Vilken partikel?', P('Masstal 1 och laddning 0 är en neutron.'))],
      '\\(X\\) har masstalet 1 och atomnumret 0. Det är en neutron.', 'Summan av masstalen är lika före och efter pilen.', 1,
      None, raknare=False, formaga=('procedur',)),
    U('toriumserien till bly-208', ALFA,
      '<p>Torium-232 (atomnummer 90) sönderfaller i många steg och blir till slut den stabila kärnan bly-208 '
      '(atomnummer 82). Stegen är alfasönderfall och beta-minus-sönderfall.</p>'
      '<p>Hur många alfasönderfall och hur många beta-minus-sönderfall sker?</p>',
      Flera([Antal(6), Antal(4)], ['antal alfasönderfall', 'antal beta-minus-sönderfall']),
      [S('Bara alfasönderfall ändrar masstalet', P('Masstalet minskar med 4 per alfasönderfall.'),
         M('\\dfrac{232-208}{4}=6\\ \\text{alfasönderfall}')),
       S('Atomnumret efter sex alfasönderfall', M('90-6\\cdot2=78')),
       S('Beta-minus höjer atomnumret med 1', M('82-78=4\\ \\text{beta-minus-sönderfall}'))],
      'Det sker 6 alfasönderfall och 4 beta-minus-sönderfall.', 'Vilken sorts sönderfall ändrar masstalet?', 2,
      None, raknare=False, formaga=('procedur', 'resonemang')),
    U('Rutherfords reaktion kräver energi', EN,
      '<p>År 1919 sköt Rutherford alfapartiklar mot kväve och fick syre och protoner:</p>'
      '<p>\\[{}^{14}_{7}\\mathrm{N}+{}^{4}_{2}\\mathrm{He}\\rightarrow{}^{17}_{8}\\mathrm{O}+{}^{1}_{1}\\mathrm{H}\\]</p>'
      + tabell(['Atom', 'Massa (u)'], [['kväve-14', '14,003074'], ['helium-4', '4,002603'], ['syre-17', '16,999132'],
                                       ['väte-1', '1,007825']])
      + '<p>Massan efter reaktionen är större än före. Energin tas från alfapartikelns rörelseenergi. Hur mycket energi '
        'krävs?</p>',
      Num(dm_N * U_MEV, 'MeV', 0.012),
      [S('Massan före och efter', M('m_{\\text{före}}=14{,}003074+4{,}002603\\ \\text{u}'), M('m_{\\text{före}}=18{,}005677\\ \\text{u}'),
         M('m_{\\text{efter}}=16{,}999132+1{,}007825\\ \\text{u}'), M('m_{\\text{efter}}=18{,}006957\\ \\text{u}')),
       S('Massökningen', M('\\Delta m=18{,}006957-18{,}005677\\ \\text{u}'), M('\\Delta m=0{,}001280\\ \\text{u}')),
       S('Omvandla: \\(1\\ \\text{u}\\) motsvarar \\(931{,}5\\ \\text{MeV}\\)', M('E=0{,}001280\\cdot931{,}5\\ \\text{MeV}\\approx1{,}2\\ \\text{MeV}'))],
      'Reaktionen kräver ungefär 1,2 MeV.', 'Räkna ut hur mycket större massan är efter reaktionen.', 2,
      None, formaga=('procedur',)),
    U('bor-10 fångar en neutron', EN,
      '<p>Vissa neutrondetektorer innehåller bor-10. När en borkärna fångar en neutron sker reaktionen</p>'
      '<p>\\[{}^{10}_{5}\\mathrm{B}+{}^{1}_{0}\\mathrm{n}\\rightarrow{}^{7}_{3}\\mathrm{Li}+{}^{4}_{2}\\mathrm{He}\\]</p>'
      + tabell(['Partikel', 'Massa (u)'], [['bor-10', '10,012937'], ['neutron', '1,008665'], ['litium-7', '7,016004'],
                                           ['helium-4', '4,002603']])
      + '<p>Hur mycket energi frigörs?</p>',
      Num(dm_B * U_MEV, 'MeV', 0.028),
      [S('Massan före och efter', M('m_{\\text{före}}=10{,}012937+1{,}008665\\ \\text{u}'), M('m_{\\text{före}}=11{,}021602\\ \\text{u}'),
         M('m_{\\text{efter}}=7{,}016004+4{,}002603\\ \\text{u}'), M('m_{\\text{efter}}=11{,}018607\\ \\text{u}')),
       S('Massminskningen', M('\\Delta m=11{,}021602-11{,}018607\\ \\text{u}'), M('\\Delta m=0{,}002995\\ \\text{u}')),
       S('Omvandla: \\(1\\ \\text{u}\\) motsvarar \\(931{,}5\\ \\text{MeV}\\)', M('E=0{,}002995\\cdot931{,}5\\ \\text{MeV}\\approx2{,}8\\ \\text{MeV}')),
       S('Varför det fungerar i en detektor', P('Litiumkärnan och alfapartikeln får rörelseenergi och joniserar gasen i '
         'detektorn. Neutronen själv har ingen laddning och joniserar nästan inte alls.'))],
      'Det frigörs ungefär 2,8 MeV.', 'Jämför den sammanlagda massan före och efter.', 2,
      None, formaga=('procedur',)),
    ]


UPPG = uppgifter()
