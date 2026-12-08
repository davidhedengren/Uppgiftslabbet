"""Fy1, Resistans och Ohms lag (kretsar), andra omgången. Nio uppgifter, sex på träningsnivå 1 och tre på nivå 2 (2026-12-08).

Området hade 15 kort på nivå 1. Nya sammanhang, skilda från första omgången (8.876–8.885): värmetråden i en brödrost,
en glödlampa i en mättabell, vad som händer med strömmen när spänningen tredubblas (flerval), en akvarievärmare,
hur en glödlampas resistans ändras enligt en I–U-graf (flerval), en tre gånger så lång tråd, en tråd med dubbla
diametern, ledningen till ett vägguttag och varför elledningar är av koppar (flerval).

Resistiviteter är tabellvärden och står bara i kgInstruktion.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_fjadrar import tabell
from .fy1_kretsar import GRA, OHM, OHMF, RES, RHO, RHO_CU, morkt
from .fy1_multimeter import batteri_v, matare, motstand_h, trad
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'kretsar'
VARDESIFFROR = 2
NB = ' '
KOPPAR = '#b8733a'


# ------------------------------------------------------------------ figurer
def kursiv(x, y, s, size=18):
    """Storhetsbeteckning i kursiv antikva, så att l inte ser ut som ett stort I."""
    return (f'<text x="{x}" y="{y}" font-family="Times New Roman,serif" font-style="italic" font-size="{size}" '
            f'text-anchor="middle" fill="{INK}">{s}</text>')


def fig_brodrost():
    inre = (f'<rect x="150" y="48" width="48" height="50" rx="6" fill="#e7c38a" stroke="{INK}" stroke-width="1.4"/>'
            f'<rect x="242" y="48" width="48" height="50" rx="6" fill="#e7c38a" stroke="{INK}" stroke-width="1.4"/>'
            f'<rect x="110" y="88" width="220" height="100" rx="22" fill="#c9d3dc" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="140" y="84" width="68" height="10" fill="{INK}"/><rect x="232" y="84" width="68" height="10" fill="{INK}"/>'
            + '<path d="M140 130 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10" fill="none" stroke="#e0662a" stroke-width="2.4"/>'
            + '<path d="M232 130 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10" fill="none" stroke="#e0662a" stroke-width="2.4"/>'
            + text(220, 166, 'värmetråd', 13, fill=GRA, bold=True)
            + text(150, 215, f'R = 28{NB}Ω', 14, fill=BLA, bold=True) + text(290, 215, f'I = 8,2{NB}A', 14, fill=BLA, bold=True))
    return svg(440, 230, 'En brödrost med två brödskivor. Inuti finns en värmetråd med resistansen 28 ohm. Strömmen genom tråden är 8,2 ampere.', inre)


def fig_krets():
    inre = (batteri_v(80, 120, 'U') + trad([(80, 114), (80, 60), (200, 60)]) + motstand_h(220, 60) + trad([(240, 60), (340, 60), (340, 106)])
            + matare(340, 120, 'A') + trad([(340, 134), (340, 180), (80, 180), (80, 126)])
            + text(220, 90, 'R', 15, fill=INK, bold=True))
    return svg(420, 200, 'En krets med en spänningskälla U, en resistor R och en amperemeter A i serie.', inre)


def fig_akvarium():
    inre = ('<rect x="40" y="80" width="220" height="120" fill="#cfe6f7"/>' + linje((40, 80), (260, 80), BLA, 1.6)
            + f'<rect x="40" y="60" width="220" height="140" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            + f'<rect x="196" y="50" width="16" height="120" rx="7" fill="#9aa6b2" stroke="{INK}" stroke-width="1.6"/>'
            + f'<path d="M204 50 C 210 15, 300 20, 340 95" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            + f'<rect x="326" y="95" width="56" height="64" rx="8" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + f'<circle cx="345" cy="127" r="4" fill="{INK}"/><circle cx="363" cy="127" r="4" fill="{INK}"/>'
            + text(354, 182, f'230{NB}V', 14, fill=BLA, bold=True) + text(50, 42, f'I = 0,22{NB}A', 14, 'start', BLA, True)
            + text(150, 225, 'akvarievärmare', 13, fill=GRA, bold=True) + linje((180, 212), (198, 172), GRA, 1.2))
    return svg(420, 240, 'En akvarievärmare i ett akvarium. Sladden går till ett vägguttag med spänningen 230 volt. Strömmen är 0,22 ampere.', inre)


def fig_lampgraf():
    def kurva(u):
        return 0.5 * math.sqrt(u / 12) if u <= 12 else None

    def extra(X, Y):
        return (text(X(13), Y(0) + 42, 'U (V)', 14, 'end') + text(X(0) + 8, Y(0.6) - 8, 'I (A)', 14, 'start'))
    return morkt(graf(420, 280, 0, 13, 0, 0.6, [(kurva, BLA)], [(v, str(v)) for v in (3, 6, 9, 12)],
                      [(v, f'{v:.1f}'.replace('.', ',')) for v in (0.1, 0.2, 0.3, 0.4, 0.5)], xnamn='', ynamn='',
                      punkter=[(3, 0.25, True, BLA), (12, 0.5, True, BLA)], marg=(48, 30, 36, 52), extra=extra,
                      etikett='Strömmen genom en glödlampa som funktion av spänningen. Grafen börjar i origo och böjer av nedåt. '
                              'Den går genom 3 volt och 0,25 ampere och genom 12 volt och 0,50 ampere.'))


def fig_langd():
    inre = (linje((60, 60), (160, 60), KOPPAR, 5) + kursiv(110, 44, 'l') + text(190, 65, f'2,0{NB}Ω', 14, 'start', BLA, True)
            + linje((60, 130), (360, 130), KOPPAR, 5) + kursiv(210, 114, '3l') + text(375, 135, '?', 16, 'start', ROD, True))
    return svg(420, 160, 'Två trådar av samma material och med samma tjocklek. Den korta tråden har längden l och resistansen 2,0 ohm. '
               'Den långa tråden har längden 3 l och okänd resistans.', inre)


def fig_diameter():
    inre = (f'<circle cx="120" cy="90" r="20" fill="{KOPPAR}" stroke="{INK}" stroke-width="1.6"/>' + linje((100, 90), (140, 90), INK, 1.4)
            + kursiv(120, 58, 'd') + text(120, 150, f'8,0{NB}Ω', 14, fill=BLA, bold=True)
            + f'<circle cx="300" cy="90" r="40" fill="{KOPPAR}" stroke="{INK}" stroke-width="1.6"/>' + linje((260, 90), (340, 90), INK, 1.4)
            + kursiv(300, 38, '2d') + text(300, 150, '?', 16, fill=ROD, bold=True))
    return svg(420, 170, 'Tvärsnitt av två trådar av samma material och med samma längd. Den smala tråden har diametern d och resistansen 8,0 ohm. '
               'Den tjocka tråden har diametern 2 d och okänd resistans.', inre)


def fig_ledning():
    inre = (f'<rect x="30" y="50" width="80" height="110" rx="4" fill="#e8edf2" stroke="{INK}" stroke-width="2"/>'
            + text(70, 180, 'elcentral', 13, fill=GRA, bold=True)
            + linje((110, 105), (330, 105), KOPPAR, 4)
            + f'<rect x="330" y="78" width="56" height="56" rx="8" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + f'<circle cx="349" cy="106" r="4" fill="{INK}"/><circle cx="367" cy="106" r="4" fill="{INK}"/>'
            + text(358, 155, 'uttag', 13, fill=GRA, bold=True)
            + text(220, 92, f'12{NB}m', 14, fill=BLA, bold=True) + text(220, 130, f'arean 2,5{NB}mm²', 13, fill=BLA, bold=True))
    return svg(420, 195, 'En kopparledare går från elcentralen till ett vägguttag. Ledaren är 12 meter lång och har tvärsnittsarean 2,5 kvadratmillimeter.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('spänningen över värmetråden i en brödrost', OHMF,
      f'<p>Värmetråden i en brödrost har resistansen 28{NB}Ω. När brödrosten är på går strömmen 8,2{NB}A genom tråden.</p>{{FIG}}'
      '<p>Hur stor är spänningen över värmetråden?</p>',
      Num(28 * 8.2, 'V', 1e-6),
      [givet('\\(R=28\\ \\Omega\\), \\(I=8{,}2\\) A. Sökt: spänningen \\(U\\).'),
       S(OHM, M('U=28\\ \\Omega\\cdot8{,}2\\ \\text{A}\\approx230\\ \\text{V}'),
         P('Det stämmer med spänningen i ett vägguttag.'))],
      'Spänningen över värmetråden är ungefär 230 V.', 'Spänningen är resistansen gånger strömmen.', 1,
      fig_brodrost(), formaga=('procedur',)),
    U('glödlampans resistans ur en mättabell', OHMF,
      '<p>Ella ökar spänningen över en glödlampa steg för steg och mäter strömmen genom lampan.</p>'
      + tabell(['Spänning (V)', 'Ström (A)'], [['2,0', '0,20'], ['4,0', '0,30'], ['6,0', '0,36'], ['12', '0,50']])
      + '<p>Hur stor är lampans resistans när spänningen är 12 V?</p>',
      Num(24, 'Ω', 1e-6),
      [givet('Vid \\(U=12\\) V är \\(I=0{,}50\\) A. Sökt: resistansen \\(R\\).'),
       S(OHM + ' ger \\(R=\\dfrac{U}{I}\\)', M('R=\\dfrac{12\\ \\text{V}}{0{,}50\\ \\text{A}}=24\\ \\Omega'),
         P('Använd raden för 12 V. Lampans resistans är inte densamma vid alla spänningar.'))],
      'Lampans resistans är 24 Ω vid 12 V.', 'Läs av strömmen vid 12 V i tabellen.', 1,
      formaga=('procedur',)),
    U('strömmen när spänningen tredubblas', OHMF,
      '<p>En resistor är kopplad till en spänningskälla. Spänningen ökas till tre gånger så hög, och resistansen är densamma.</p>{FIG}'
      '<p>Vad händer med strömmen genom resistorn?</p>',
      Alt([('Strömmen blir en tredjedel så stor', False, 'Högre spänning driver mer ström genom samma resistans, inte mindre.'),
           ('Strömmen blir tre gånger så stor', True, 'Med samma resistans är strömmen proportionell mot spänningen.'),
           ('Strömmen är densamma', False, 'Strömmen beror på spänningen. Med samma resistans ändras strömmen när spänningen ändras.'),
           ('Strömmen blir nio gånger så stor', False, 'Strömmen är proportionell mot spänningen, inte mot spänningen i kvadrat.')]),
      [S(OHM + ' ger \\(I=\\dfrac{U}{R}\\)', P('Resistansen \\(R\\) är densamma, så strömmen är proportionell mot spänningen.')),
       S('Tre gånger så hög spänning', M('I_2=\\dfrac{3U}{R}=3\\cdot\\dfrac{U}{R}=3I_1'))],
      'Strömmen blir tre gånger så stor.', 'Hur beror strömmen på spänningen när resistansen är densamma?', 1,
      fig_krets(), formaga=('begrepp',)),
    U('resistansen i en akvarievärmare', OHMF,
      f'<p>En akvarievärmare är ansluten till ett vägguttag med spänningen 230{NB}V. Strömmen genom värmaren är 0,22{NB}A.</p>{{FIG}}'
      '<p>Hur stor är värmarens resistans?</p>',
      Num(230 / 0.22, 'Ω', 1e-6),
      [givet('\\(U=230\\) V, \\(I=0{,}22\\) A. Sökt: resistansen \\(R\\).'),
       S(OHM + ' ger \\(R=\\dfrac{U}{I}\\)', M('R=\\dfrac{230\\ \\text{V}}{0{,}22\\ \\text{A}}\\approx1{,}0\\cdot10^{3}\\ \\Omega'))],
      'Värmarens resistans är ungefär 1,0 kΩ.', 'Lös ut resistansen ur Ohms lag.', 1,
      fig_akvarium(), formaga=('procedur',)),
    U('glödlampans resistans enligt en I–U-graf', OHMF,
      '<p>Grafen visar strömmen genom en glödlampa som funktion av spänningen över den.</p>{FIG}'
      '<p>Vad händer med lampans resistans när spänningen ökar?</p>',
      Alt([('Resistansen minskar', False, 'Strömmen ökar långsammare än spänningen. Då blir kvoten U/I större, inte mindre.'),
           ('Resistansen är densamma', False, 'Med konstant resistans skulle grafen vara en rät linje genom origo.'),
           ('Det går inte att avgöra från grafen', False, 'Resistansen kan räknas ut som U/I i varje punkt på grafen.'),
           ('Resistansen ökar', True, 'Kvoten U/I är 12 Ω vid 3 V och 24 Ω vid 12 V.')]),
      [S(OHM + ' ger \\(R=\\dfrac{U}{I}\\)', P('Räkna ut resistansen i två punkter på grafen.'),
         M('R_1=\\dfrac{3\\ \\text{V}}{0{,}25\\ \\text{A}}=12\\ \\Omega'), M('R_2=\\dfrac{12\\ \\text{V}}{0{,}50\\ \\text{A}}=24\\ \\Omega')),
       S('Jämför', P('Resistansen är större vid högre spänning. Glödtråden blir varmare när strömmen ökar, och då ökar resistansen.'))],
      'Lampans resistans ökar när spänningen ökar.', 'Räkna ut U/I i två punkter på grafen.', 2,
      fig_lampgraf(), formaga=('begrepp', 'procedur')),
    U('en tre gånger så lång tråd', RES,
      f'<p>En tråd har resistansen 2,0{NB}Ω. En annan tråd är av samma material och lika tjock, men den är tre gånger så lång.</p>{{FIG}}'
      '<p>Hur stor resistans har den långa tråden?</p>',
      Num(6.0, 'Ω', 1e-6),
      [givet('\\(R_1=2{,}0\\ \\Omega\\) för längden \\(l\\). Ny längd \\(3l\\), samma material och area. Sökt: \\(R_2\\).'),
       S(RHO, P('Med samma resistivitet och area är resistansen proportionell mot längden.'),
         M('R_2=3\\cdot2{,}0\\ \\Omega=6{,}0\\ \\Omega'))],
      'Den långa tråden har resistansen 6,0 Ω.', 'Hur beror resistansen på trådens längd?', 1,
      fig_langd(), formaga=('begrepp',)),
    U('en tråd med dubbla diametern', RES,
      f'<p>En tråd har resistansen 8,0{NB}Ω. En annan tråd är av samma material och lika lång, men den har dubbelt så stor diameter.</p>{{FIG}}'
      '<p>Hur stor resistans har den tjocka tråden?</p>',
      Num(2.0, 'Ω', 1e-6),
      [givet('\\(R_1=8{,}0\\ \\Omega\\) för diametern \\(d\\). Ny diameter \\(2d\\), samma material och längd. Sökt: \\(R_2\\).'),
       S('Tvärsnittsarean: \\(A=\\dfrac{\\pi d^2}{4}\\)', P('Dubbla diametern ger \\(2^2=4\\) gånger så stor area.')),
       S(RHO, P('Resistansen är omvänt proportionell mot arean. Fyra gånger så stor area ger en fjärdedel av resistansen.'),
         M('R_2=\\dfrac{8{,}0\\ \\Omega}{4}=2{,}0\\ \\Omega'))],
      'Den tjocka tråden har resistansen 2,0 Ω.', 'Hur många gånger större blir arean när diametern fördubblas?', 2,
      fig_diameter(), formaga=('begrepp', 'procedur')),
    U('ledningen till ett vägguttag', RES,
      f'<p>En kopparledare går från elcentralen till ett vägguttag. Ledaren är 12{NB}m lång och har tvärsnittsarean 2,5{NB}mm².</p>{{FIG}}'
      '<p>Hur stor resistans har ledaren?</p>',
      Num(1.7e-8 * 12 / 2.5e-6, 'Ω', 1e-9),
      [givet('\\(l=12\\) m, \\(A=2{,}5\\ \\text{mm}^2=2{,}5\\cdot10^{-6}\\ \\text{m}^2\\), \\(\\rho=1{,}7\\cdot10^{-8}\\ \\Omega\\text{m}\\) för koppar. '
             'Sökt: resistansen \\(R\\).'),
       S(RHO, M('R=\\dfrac{1{,}7\\cdot10^{-8}\\ \\Omega\\text{m}\\cdot12\\ \\text{m}}{2{,}5\\cdot10^{-6}\\ \\text{m}^2}'),
         M('R\\approx0{,}082\\ \\Omega'))],
      'Ledaren har resistansen 0,082 Ω.', 'Skriv arean i kvadratmeter. 1 mm² är \\(10^{-6}\\) m².', 2,
      fig_ledning(), formaga=('procedur',), kg=RHO_CU),
    U('varför elledningar är av koppar', RES,
      '<p>Elledningarna i ett hus är nästan alltid av koppar, fast järn är billigare.</p>'
      '<p>Varför används koppar och inte järn?</p>',
      Alt([('Järn leder inte elektrisk ström', False, 'Järn är en metall och leder ström, men sämre än koppar.'),
           ('Koppar har lägre resistivitet, så ledningen får lägre resistans', True,
            'Med samma längd och area ger lägre resistivitet lägre resistans och mindre uppvärmning av ledningen.'),
           ('Koppar har högre resistivitet, så ledningen tål mer ström', False, 'Hög resistivitet ger hög resistans, och då blir ledningen varmare.'),
           ('Koppar är starkare än järn', False, 'Det är ledningsförmågan som avgör, inte hållfastheten. Järn är dessutom starkare.')]),
      [S(RHO, P('Med samma längd \\(l\\) och area \\(A\\) är resistansen proportionell mot resistiviteten \\(\\rho\\).')),
       S('Jämför metallerna', P('Koppar har ungefär en sjättedel av järnets resistivitet. En kopparledning får därför mycket lägre resistans, '
                                 'och mindre energi blir värme i ledningen.'))],
      'Koppar har lägre resistivitet än järn, så kopparledningen får lägre resistans.', 'Vilken av metallerna har lägst resistivitet?', 1,
      formaga=('begrepp', 'resonemang'),
      kg='Resistiviteten är 1,7·10⁻⁸ Ωm för koppar och 1,0·10⁻⁷ Ωm för järn.'),
]
