"""Fy1, Resistans och Ohms lag (kretsar). Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade nästan bara textuppgifter, de flesta om resistivitet på nivå 2–3, och bara nio kort på nivå 1. Här finns
figurer, grafer och tabeller: resistansen ur en I–U-graf, strömmen i en bakrutevärme, ett saknat värde i en mättabell,
spänningen över en ficklampas glödtråd, en bit av en kabelrulle (proportionalitet), vilken av fyra trådar som har minst
resistans (flerval), strömmen i en hörlurssladd, vilken metall en tråd är gjord av (flerval), vilken av två komponenter
som har störst resistans i en I–U-graf (flerval) och resistiviteten ur en graf över resistans mot längd.

Resistiviteter är tabellvärden och står bara i kgInstruktion (”Rena uppgifter i Uppgiftslabbet”, CLAUDE.md). Graferna
har det mörkare rutnätet #A29EA8 (agent/FELRAPPORTER_2026-12-01_UPPFOLJNING.md).
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_multimeter import batteri_v, lampa, matare, motstand_h, trad
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'kretsar'
VARDESIFFROR = 2
RES = 'Resistivitet och ledarresistans'
OHMF = 'Ohms lag'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
TAB = 'class="data" style="width:100%;max-width:360px;text-align:center"'

OHM = 'Ohms lag: \\(U=RI\\)'
RHO = 'Resistans och resistivitet: \\(R=\\dfrac{\\rho l}{A}\\)'


def morkt(g):
    """Rutnätet i graf() blir #A29EA8 med bredden 1,2 så att det syns vid kopiering."""
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


# ------------------------------------------------------------------ figurer
def fig_iu():
    def extra(X, Y):
        return linje((X(12), Y(0)), (X(12), Y(0.40)), ROD, 1.4, '5 4') + linje((X(0), Y(0.40)), (X(12), Y(0.40)), ROD, 1.4, '5 4')
    return morkt(graf(420, 270, 0, 15, 0, 0.5, [(lambda u: u / 30, BLA)], [(v, str(v)) for v in (3, 6, 9, 12)],
                      [(v, f'{v:.1f}'.replace('.', ',')) for v in (0.1, 0.2, 0.3, 0.4)], xnamn='U (V)', ynamn='I (A)', marg=(48, 30, 26, 36),
                      etikett='Strömmen genom en resistor som funktion av spänningen. Grafen är en rät linje genom origo som går genom 12 volt och 0,40 ampere.',
                      extra=extra))


def fig_bakruta():
    # Bakrutan som en trapets med en slingrande värmetråd, kopplad till bilens batteri.
    ruta = f'<path d="M150 40 L370 40 L395 170 L125 170 Z" fill="#eaf2fb" stroke="{INK}" stroke-width="2"/>'
    pkt = [(170, 60)]
    for i, y in enumerate((60, 82, 104, 126, 148)):
        x0, x1 = 170 - i * 4, 350 + i * 4
        pkt += [(x1, y), (x1, y + 22)] if i % 2 == 0 else [(x0, y), (x0, y + 22)]
    pkt = pkt[:-1]
    slinga = '<polyline points="' + ' '.join(f'{x},{y}' for x, y in pkt) + f'" fill="none" stroke="{ROD}" stroke-width="2"/>'
    xs, ys = pkt[-1]
    inre = (ruta + slinga + batteri_v(60, 110, '12 V') + trad([(60, 104), (60, 60), (170, 60)]) + trad([(xs, ys), (xs, 195), (60, 195), (60, 116)])
            + text(260, 30, 'bakruta', 13, fill=GRA, bold=True) + text(404, 110, '1,5 Ω', 13, 'start', ROD, True))
    return svg(460, 215, 'En bils bakruta med en slingrande värmetråd på 1,5 ohm som är kopplad till bilens batteri på 12 volt.', inre)


def fig_mat():
    inre = (batteri_v(80, 130) + text(56, 135, 'U', 15, 'end', INK, True) + trad([(80, 124), (80, 60), (180, 60)]) + motstand_h(200, 60)
            + trad([(220, 60), (330, 60), (330, 116)]) + matare(330, 130, 'A') + trad([(330, 144), (330, 200), (80, 200), (80, 136)])
            + trad([(170, 60), (170, 110), (186, 110)]) + matare(200, 110, 'V') + trad([(214, 110), (230, 110), (230, 60)])
            + text(200, 40, 'R', 15, fill=INK, bold=True))
    return svg(420, 220, 'En resistor R kopplad till en spänningskälla med ställbar spänning. En amperemeter i serie och en voltmeter över resistorn.', inre)


def fig_ficklampa():
    yt, yb = 70, 190
    inre = (batteri_v(80, 130) + trad([(80, 124), (80, yt), (238, yt)]) + lampa(250, yt)
            + trad([(262, yt), (350, yt), (350, yb), (80, yb), (80, 136)])
            + text(250, yt - 22, 'glödtråd 10 Ω', 13, fill=BLA, bold=True) + text(370, 135, 'I = 0,30 A', 13, 'start', BLA, True)
            + text(56, 136, 'U = ?', 13, 'end', ROD, True))
    return svg(460, 215, 'En ficklampa med ett batteri och en lampa. Glödtrådens resistans är 10 ohm och strömmen 0,30 ampere.', inre)


def fig_kabel():
    x0, s = 40, 6.4  # 6,4 px per meter
    inre = (f'<rect x="{x0}" y="50" width="{50 * s}" height="10" rx="5" fill="#f0a35e" stroke="{INK}" stroke-width="1.6"/>'
            + text(x0 + 25 * s, 40, '50 m: 0,80 Ω', 13, fill=BLA, bold=True)
            + f'<rect x="{x0}" y="120" width="{20 * s}" height="10" rx="5" fill="#f0a35e" stroke="{INK}" stroke-width="1.6"/>'
            + text(x0 + 10 * s, 110, '20 m: R = ?', 13, fill=ROD, bold=True))
    return svg(420, 160, 'Två bitar av samma kabel. Den långa biten är 50 meter och har resistansen 0,80 ohm. Den korta biten är 20 meter, och dess resistans är okänd.', inre)


def fig_fyra():
    rader = [('A', 300, 4), ('B', 150, 12), ('C', 300, 12), ('D', 150, 4)]
    inre = ''
    for i, (n, l, d) in enumerate(rader):
        y = 40 + i * 40
        inre += (text(40, y + 5, n, 15, fill=INK, bold=True)
                 + f'<rect x="64" y="{y - d / 2}" width="{l}" height="{d}" fill="#c98a3d" stroke="{INK}" stroke-width="1.2"/>')
    return svg(420, 190, 'Fyra trådar av samma metall. A är lång och tunn, B är kort och tjock, C är lång och tjock och D är kort och tunn. '
               'De långa trådarna är dubbelt så långa som de korta.', inre)


def fig_horlur():
    inre = (f'<path d="M60 120 C 60 40, 200 40, 200 120" fill="none" stroke="{INK}" stroke-width="5"/>'
            + f'<rect x="44" y="110" width="32" height="46" rx="10" fill="{GRA}"/><rect x="184" y="110" width="32" height="46" rx="10" fill="{GRA}"/>'
            + f'<path d="M200 156 C 210 200, 300 190, 330 130 L 395 130" fill="none" stroke="#c98a3d" stroke-width="3"/>'
            + f'<rect x="395" y="122" width="22" height="16" rx="3" fill="{INK}"/>'
            + text(300, 112, '1,2 m', 13, fill=BLA, bold=True) + text(300, 200, 'koppar, 0,050 mm²', 13, fill=BLA, bold=True))
    return svg(440, 220, 'Hörlurar med en 1,2 meter lång sladd. Varje ledare i sladden är av koppar och har tvärsnittsarean 0,050 kvadratmillimeter.', inre)


def fig_material():
    inre = (f'<rect x="60" y="60" width="24" height="40" fill="{GRA}"/><rect x="336" y="60" width="24" height="40" fill="{GRA}"/>'
            + linje((84, 80), (336, 80), '#9aa4ad', 3) + text(210, 66, '2,0 m', 13, fill=BLA, bold=True) + text(210, 104, '0,20 mm²', 13, fill=BLA, bold=True)
            + trad([(72, 100), (72, 160), (190, 160)]) + f'<rect x="190" y="142" width="60" height="36" rx="6" fill="#c9d8c2" stroke="{INK}" stroke-width="1.6"/>'
            + text(220, 166, '0,56 Ω', 14, fill=INK, bold=True) + trad([(250, 160), (348, 160), (348, 100)]))
    return svg(420, 200, 'En 2,0 meter lång metalltråd med tvärsnittsarean 0,20 kvadratmillimeter mellan två klämmor. En resistansmätare visar 0,56 ohm.', inre)


def fig_tva_iu():
    def extra(X, Y):
        # 10 V får ett eget streck utan rutnätslinje, och A och B står utanför rutnätet.
        return (text(X(11) + 6, Y(0.55) + 5, 'A', 15, 'start', BLA, True) + text(X(11) + 6, Y(0.22) + 5, 'B', 15, 'start', GRON, True)
                + linje((X(10), Y(0) - 4), (X(10), Y(0) + 4), INK, 1.4) + text(X(10), Y(0) + 18, '10', 13, fill=GRA))
    return morkt(graf(420, 270, 0, 11, 0, 0.6, [(lambda u: u / 20, BLA), (lambda u: u / 50, GRON)], [(v, str(v)) for v in (2, 4, 6, 8)],
                      [(v, f'{v:.1f}'.replace('.', ',')) for v in (0.1, 0.2, 0.3, 0.4, 0.5)], xnamn='U (V)', ynamn='I (A)', marg=(48, 30, 26, 36),
                      etikett='Strömmen som funktion av spänningen för två komponenter A och B. Båda graferna är räta linjer genom origo. '
                              'Vid 10 volt är strömmen 0,50 ampere genom A och 0,20 ampere genom B.', extra=extra))


def fig_rl():
    def extra(X, Y):
        return linje((X(2.0), Y(0)), (X(2.0), Y(10)), ROD, 1.4, '5 4') + linje((X(0), Y(10)), (X(2.0), Y(10)), ROD, 1.4, '5 4')
    return morkt(graf(420, 270, 0, 2.6, 0, 13, [(lambda l: 5 * l, BLA)], [(v, f'{v:.1f}'.replace('.', ',')) for v in (0.5, 1.0, 1.5, 2.0)],
                      [(v, str(v)) for v in (2, 4, 6, 8, 10, 12)], xnamn='l (m)', ynamn='R (Ω)', marg=(48, 30, 26, 36),
                      etikett='Resistansen hos en tråd som funktion av trådens längd. Grafen är en rät linje genom origo som går genom 2,0 meter och 10 ohm.',
                      extra=extra))


# ------------------------------------------------------------------ uppgifter
RHO_CU = 'Kopparns resistivitet är 1,7·10⁻⁸ Ωm.'
RHO_4 = 'Resistiviteten är 1,7·10⁻⁸ Ωm för koppar, 2,7·10⁻⁸ Ωm för aluminium, 5,6·10⁻⁸ Ωm för volfram och 1,0·10⁻⁷ Ωm för järn.'

UPPG = [
    U('resistansen ur en I–U-graf', OHMF,
      '<p>Grafen visar hur strömmen genom en resistor beror på spänningen över den.</p>{FIG}<p>Hur stor resistans har resistorn?</p>',
      Num(30, 'Ω', 1e-6),
      [givet('En punkt på linjen: \\(U=12\\) V och \\(I=0{,}40\\) A. Sökt: resistansen \\(R\\).'),
       S('Ohms lag: \\(R=\\dfrac{U}{I}\\)', P('Linjen går genom origo, så kvoten \\(U/I\\) är densamma i alla punkter. Välj en punkt som är lätt att läsa av.'),
         M('R=\\dfrac{12\\ \\text{V}}{0{,}40\\ \\text{A}}=30\\ \\Omega'))],
      'Resistorn har resistansen 30 Ω.', 'Välj en punkt på linjen där både spänning och ström går att läsa av exakt.', 1,
      fig_iu(), formaga=('procedur',)),
    U('strömmen i en bakrutevärme', OHMF,
      '<p>Värmetråden i en bils bakruta har resistansen 1,5 Ω och är kopplad till bilens batteri på 12 V.</p>{FIG}'
      '<p>Hur stor ström går genom värmetråden?</p>',
      Num(8.0, 'A', 1e-6),
      [givet('\\(R=1{,}5\\ \\Omega\\), \\(U=12\\) V. Sökt: strömmen \\(I\\).'),
       S('Ohms lag: \\(I=\\dfrac{U}{R}\\)', M('I=\\dfrac{12\\ \\text{V}}{1{,}5\\ \\Omega}=8{,}0\\ \\text{A}'))],
      'Strömmen genom värmetråden är 8,0 A.', 'Du vet spänningen och resistansen. Skriv om Ohms lag så att strömmen står ensam.', 1,
      fig_bakruta(), formaga=('procedur',)),
    U('ett saknat värde i en mättabell', OHMF,
      '<p>Spänningen över en resistor ändras, och strömmen mäts för varje spänning.</p>{FIG}'
      f'<table {TAB}><tr><th>\\(U\\) (V)</th><td>2,0</td><td>4,0</td><td>6,0</td></tr>'
      '<tr><th>\\(I\\) (A)</th><td>0,050</td><td>0,10</td><td>?</td></tr></table>'
      '<p>Resistorns resistans är densamma vid alla mätningar. Hur stor är strömmen vid 6,0 V?</p>',
      Num(0.15, 'A', 1e-6),
      [givet('\\(U=2{,}0\\) V ger \\(I=0{,}050\\) A och \\(U=4{,}0\\) V ger \\(I=0{,}10\\) A. Sökt: strömmen vid 6,0 V.'),
       S('Ohms lag: \\(R=\\dfrac{U}{I}\\)', M('R=\\dfrac{2{,}0\\ \\text{V}}{0{,}050\\ \\text{A}}=40\\ \\Omega')),
       S('Ohms lag: \\(I=\\dfrac{U}{R}\\) vid 6,0 V', M('I=\\dfrac{6{,}0\\ \\text{V}}{40\\ \\Omega}=0{,}15\\ \\text{A}'),
         P('Kontroll: spänningen 6,0 V är tre gånger 2,0 V, så strömmen blir tre gånger 0,050 A.'))],
      'Strömmen vid 6,0 V är 0,15 A.', 'Hur ändras strömmen när spänningen fördubblas från 2,0 V till 4,0 V?', 1,
      fig_mat(), formaga=('procedur',)),
    U('spänningen över en ficklampas glödtråd', OHMF,
      '<p>När en ficklampa lyser har glödtråden resistansen 10 Ω, och strömmen är 0,30 A.</p>{FIG}<p>Hur stor spänning ligger över glödtråden?</p>',
      Num(3.0, 'V', 1e-6),
      [givet('\\(R=10\\ \\Omega\\), \\(I=0{,}30\\) A. Sökt: spänningen \\(U\\).'),
       S(OHM, M('U=10\\ \\Omega\\cdot0{,}30\\ \\text{A}=3{,}0\\ \\text{V}'))],
      'Spänningen över glödtråden är 3,0 V.', 'Du vet resistansen och strömmen. Vilken form av Ohms lag ger spänningen direkt?', 1,
      fig_ficklampa(), formaga=('procedur',)),
    U('en bit av en kabelrulle', RES,
      '<p>På en kabelrulle finns 50 m kabel, och den har resistansen 0,80 Ω. En bit på 20 m klipps av.</p>{FIG}<p>Hur stor resistans har den avklippta biten?</p>',
      Num(0.32, 'Ω', 1e-6),
      [givet('50 m kabel har \\(R=0{,}80\\ \\Omega\\). Sökt: resistansen för 20 m av samma kabel.'),
       S('Resistansen är proportionell mot längden: \\(R=\\dfrac{\\rho l}{A}\\)', P('Materialet och arean är desamma, så bara längden ändras. Resistansen per meter är'),
         M('\\dfrac{0{,}80\\ \\Omega}{50\\ \\text{m}}=0{,}016\\ \\Omega/\\text{m}')),
       S('Resistansen för 20 m', M('R=20\\ \\text{m}\\cdot0{,}016\\ \\Omega/\\text{m}=0{,}32\\ \\Omega'))],
      'Den avklippta biten har resistansen 0,32 Ω.', 'Kabeln är likadan hela vägen. Hur stor resistans har en meter av den?', 1,
      fig_kabel(), formaga=('procedur',)),
    U('vilken av fyra trådar som har minst resistans', RES,
      '<p>Figuren visar fyra trådar av samma metall. De långa trådarna är dubbelt så långa som de korta, och de tjocka har större tvärsnittsarea än de tunna.</p>{FIG}'
      '<p>Vilken tråd har minst resistans?</p>',
      Alt([('Tråd A', False, 'A är både lång och tunn. Den har störst resistans av de fyra.'),
           ('Tråd C', False, 'C är tjock, men den är dubbelt så lång som B och har därför större resistans än B.'),
           ('Tråd D', False, 'D är kort, men den är tunn. B är lika kort och har större area.'),
           ('Tråd B', True, 'B är kort och tjock. Kort längd och stor area ger båda liten resistans.')]),
      [S(RHO, P('Samma metall betyder samma \\(\\rho\\). Resistansen blir liten när längden \\(l\\) är liten och arean \\(A\\) är stor.')),
       S('Jämför trådarna', P('B är kort (litet \\(l\\)) och tjock (stort \\(A\\)). Ingen annan tråd är både kortare och tjockare, så B har minst resistans. '
                              'A är lång och tunn och har störst resistans.'))],
      'Tråd B, den korta och tjocka, har minst resistans.', 'Hur påverkar längden resistansen? Hur påverkar tjockleken?', 1,
      fig_fyra(), formaga=('begrepp',)),
    U('resistansen i en hörlurssladd', RES,
      '<p>Sladden till ett par hörlurar är 1,2 m lång. Varje ledare i sladden är av koppar och har tvärsnittsarean 0,050 mm².</p>{FIG}'
      '<p>Hur stor resistans har en av ledarna?</p>',
      Num(1.7e-8 * 1.2 / 0.050e-6, 'Ω', 0.005),
      [givet('\\(l=1{,}2\\) m, \\(A=0{,}050\\ \\text{mm}^2=0{,}050\\cdot10^{-6}\\ \\text{m}^2\\), koppar: \\(\\rho=1{,}7\\cdot10^{-8}\\ \\Omega\\text{m}\\). '
             'Sökt: resistansen \\(R\\) för en ledare.'),
       S(RHO, M('R=\\dfrac{1{,}7\\cdot10^{-8}\\ \\Omega\\text{m}\\cdot1{,}2\\ \\text{m}}{0{,}050\\cdot10^{-6}\\ \\text{m}^2}'), M('R\\approx0{,}41\\ \\Omega'))],
      'En ledare har resistansen 0,41 Ω.', 'Slå upp kopparns resistivitet. Glöm inte att skriva arean i kvadratmeter.', 2,
      fig_horlur(), formaga=('procedur',), kg=RHO_CU),
    U('vilken metall en tråd är gjord av', RES,
      '<p>En metalltråd är 2,0 m lång och har tvärsnittsarean 0,20 mm². Resistansmätaren visar 0,56 Ω.</p>{FIG}'
      '<p>Vilken metall är tråden troligen gjord av?</p>',
      Alt([('Koppar', False, 'Koppar har resistiviteten 1,7·10⁻⁸ Ωm. Tråden har ungefär tre gånger så stor resistivitet.'),
           ('Aluminium', False, 'Aluminium har resistiviteten 2,7·10⁻⁸ Ωm, ungefär hälften av trådens.'),
           ('Volfram', True, 'Trådens resistivitet blir 5,6·10⁻⁸ Ωm, och det stämmer med volfram.'),
           ('Järn', False, 'Järn har resistiviteten 1,0·10⁻⁷ Ωm, nästan dubbelt så stor som trådens.')]),
      [givet('\\(l=2{,}0\\) m, \\(A=0{,}20\\ \\text{mm}^2=0{,}20\\cdot10^{-6}\\ \\text{m}^2\\), \\(R=0{,}56\\ \\Omega\\). Sökt: resistiviteten \\(\\rho\\).'),
       S('Lös ut \\(\\rho\\) ur \\(R=\\dfrac{\\rho l}{A}\\): \\(\\rho=\\dfrac{RA}{l}\\)', M('\\rho=\\dfrac{0{,}56\\ \\Omega\\cdot0{,}20\\cdot10^{-6}\\ \\text{m}^2}{2{,}0\\ \\text{m}}'),
         M('\\rho=5{,}6\\cdot10^{-8}\\ \\Omega\\text{m}')),
       S('Jämför med tabellen', P('Volfram har resistiviteten 5,6·10⁻⁸ Ωm. Koppar och aluminium har mindre och järn större resistivitet.'))],
      'Tråden är troligen av volfram.', 'Räkna ut trådens resistivitet och jämför med tabellen i formelsamlingen.', 2,
      fig_material(), formaga=('procedur', 'problemlösning'), kg=RHO_4),
    U('vilken av två komponenter som har störst resistans', OHMF,
      '<p>Grafen visar strömmen som funktion av spänningen för två komponenter A och B.</p>{FIG}<p>Vilken av komponenterna har störst resistans?</p>',
      Alt([('A, eftersom linjen är brantast', False, 'Den branta linjen betyder att A släpper igenom mest ström vid en viss spänning. Då är resistansen liten.'),
           ('B, eftersom den ger minst ström vid samma spänning', True,
            'Vid 10 V går 0,20 A genom B men 0,50 A genom A. Mindre ström vid samma spänning betyder större resistans.'),
           ('De har samma resistans, eftersom båda linjerna går genom origo', False, 'Att linjerna går genom origo betyder bara att resistanserna är konstanta, inte att de är lika.'),
           ('Det går inte att avgöra utan att veta spänningen', False, 'Grafen visar strömmen vid alla spänningar. Jämför vid samma spänning.')]),
      [S('Jämför vid samma spänning', P('Vid \\(U=10\\) V är strömmen 0,50 A genom A och 0,20 A genom B.')),
       S('Ohms lag: \\(R=\\dfrac{U}{I}\\)', M('R_A=\\dfrac{10\\ \\text{V}}{0{,}50\\ \\text{A}}=20\\ \\Omega'), M('R_B=\\dfrac{10\\ \\text{V}}{0{,}20\\ \\text{A}}=50\\ \\Omega'),
         P('När strömmen står på y-axeln har den flackaste linjen störst resistans.'))],
      'B har störst resistans.', 'Välj en spänning och jämför strömmarna. Vad betyder liten ström för resistansen?', 2,
      fig_tva_iu(), formaga=('begrepp',)),
    U('resistiviteten ur en graf över resistans mot längd', RES,
      '<p>En tråd har tvärsnittsarean 0,10 mm². Resistansen mäts för olika längder av tråden, och resultatet visas i grafen.</p>{FIG}'
      '<p>Bestäm materialets resistivitet.</p>',
      Num(5.0e-7, 'Ωm', 1e-12),
      [givet('\\(A=0{,}10\\ \\text{mm}^2=0{,}10\\cdot10^{-6}\\ \\text{m}^2\\). En punkt på linjen: \\(l=2{,}0\\) m och \\(R=10\\ \\Omega\\). Sökt: \\(\\rho\\).'),
       S('Lös ut \\(\\rho\\) ur \\(R=\\dfrac{\\rho l}{A}\\): \\(\\rho=\\dfrac{RA}{l}\\)', P('Linjen går genom origo, så \\(R/l\\) är densamma i alla punkter.'),
         M('\\rho=\\dfrac{10\\ \\Omega\\cdot0{,}10\\cdot10^{-6}\\ \\text{m}^2}{2{,}0\\ \\text{m}}'), M('\\rho=5{,}0\\cdot10^{-7}\\ \\Omega\\text{m}'))],
      'Resistiviteten är 5,0·10⁻⁷ Ωm.', 'Läs av en punkt på linjen. Hur hänger resistans, längd och area ihop?', 2,
      fig_rl(), formaga=('procedur',)),
]
