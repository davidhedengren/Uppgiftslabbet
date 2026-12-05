"""Fy2, Induktion. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade många slingor där bara strömriktningen efterfrågas och några ”flödet ändras med … på … s”. Här: flödet
genom en cirkulär ring, spänningen ur en flödesgraf, en spole som dras ut ur ett fält, den trådlösa laddaren i en
mobil, tiden som krävs för en viss spänning, en magnet som faller genom en ring (flerval), den inducerade strömmen i
en spole med resistans och en elastisk slinga som dras ihop.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet, matt, pil
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgifter2.js', 3, None, 'induktion'
VARDESIFFROR = 2
FAR = 'Magnetiskt flöde och Faradays lag'
LENZ = 'Lenz lag'
FLODE = 'Magnetiskt flöde: \\(\\Phi=BA\\) när fältet är vinkelrätt mot ytan'
IND = 'Induktionslagen: \\(|e|=N\\dfrac{\\Delta\\Phi}{\\Delta t}\\)'

RING = 0.050 * math.pi * 0.040 ** 2
LADD = 10 * 0.40e-3 * 8.0e-4 / 2.5e-6
nara(RING, 2.51e-4, 1e-6)
nara(1 * 9.0e-3 / 0.30, 0.030)
nara(20 * 0.50 * 0.10 ** 2 / 0.40, 0.25)
nara(LADD, 1.28)
nara(400 * 2.5e-4 / 4.0, 0.025)
nara(50 * 4.0e-4 / 0.10 / 2.0, 0.10)
nara(0.80 * (50 - 20) * 1e-4 / 0.25, 9.6e-3)


# ------------------------------------------------------------------ figurer
def prickar(x0, y0, x1, y1, steg=30, farg='#6f8499'):
    ut = []
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            ut.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{farg}"/>')
            x += steg
        y += steg
    return ''.join(ut)


def fig_ring():
    inre = (prickar(40, 30, 380, 170) + f'<circle cx="210" cy="100" r="58" fill="none" stroke="{ROD}" stroke-width="4"/>'
            + linje((210, 100), (268, 100), INK, 1.6) + '<rect x="200" y="74" width="62" height="18" rx="4" fill="#fff"/>' + text(231, 88, 'r = 4,0 cm', 12, 'middle', INK, True)
            + text(380, 192, 'B = 0,050 T ut ur bilden', 13, 'end', '#4a5b6a'))
    return svg(420, 205, 'En cirkulär metallring med radien 4,0 cm i ett magnetfält på 0,050 tesla riktat ut ur bilden, vinkelrätt mot ringen.', inre)


def fig_flodesgraf():
    return graf(380, 230, 0, 0.42, 0, 11, [(lambda t: 30 * t if t <= 0.3 else 9.0, BLA)],
                [(0.1, '0,10'), (0.2, '0,20'), (0.3, '0,30'), (0.4, '0,40')], [(3, '3'), (6, '6'), (9, '9')],
                xnamn='t (s)', ynamn='Φ (mWb)', marg=(48, 34, 26, 36),
                etikett='Flödet genom en slinga med ett varv växer jämnt från 0 till 9,0 milliweber under 0,30 sekunder och är sedan konstant.')


def fig_utdragning():
    inre = (f'<rect x="30" y="40" width="200" height="140" fill="#eef4fc" stroke="#9aa9b6" stroke-dasharray="6 4"/>'
            + prickar(45, 55, 215, 170, 28) + text(130, 200, 'B = 0,50 T', 13, 'middle', '#4a5b6a')
            + f'<rect x="150" y="70" width="80" height="80" fill="none" stroke="{ROD}" stroke-width="3.5"/>'
            + pil((240, 110), (300, 110), ROD) + text(270, 100, 'dras ut', 13, 'middle', ROD, True)
            + matt(150, 230, 28, '10 cm', INK) + text(320, 160, '20 varv', 14, 'middle', ROD, True))
    return svg(420, 215, 'En kvadratisk spole med sidan 10 centimeter och 20 varv som dras ut ur ett område med magnetfältet 0,50 tesla.', inre)


def fig_magnet():
    inre = (f'<rect x="185" y="20" width="50" height="40" fill="{ROD}"/>' + text(210, 46, 'N', 16, 'middle', '#fff', True)
            + f'<rect x="185" y="60" width="50" height="40" fill="{BLA}"/>' + text(210, 86, 'S', 16, 'middle', '#fff', True)
            + pil((260, 40), (260, 100), INK) + text(270, 76, 'faller', 13, 'start', INK)
            + f'<ellipse cx="210" cy="150" rx="70" ry="14" fill="none" stroke="#b07a2a" stroke-width="5"/>'
            + text(300, 155, 'kopparring', 13, 'start', '#b07a2a', True))
    return svg(420, 185, 'En stavmagnet som faller med nordpolen nedåt mot en kopparring som ligger horisontellt under den.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('flödet genom en cirkulär ring', FAR,
      '<p>En cirkulär metallring har radien 4,0 cm. Den ligger vinkelrätt mot ett magnetfält med flödestätheten 0,050 T.</p>{FIG}'
      '<p>Hur stort är det magnetiska flödet genom ringen?</p>',
      Num(RING, 'Wb', 0.03e-4),
      [givet('\\(r=4{,}0\\) cm \\(=0{,}040\\) m, \\(B=0{,}050\\) T vinkelrätt mot ringen. Sökt: \\(\\Phi\\).'),
       S('Ringens area: \\(A=\\pi r^2\\)', M('A=\\pi\\cdot0{,}040^2=5{,}03\\cdot10^{-3}\\ \\text{m}^2')),
       S(FLODE, M('\\Phi=0{,}050\\ \\text{T}\\cdot5{,}03\\cdot10^{-3}\\ \\text{m}^2'), M('\\Phi\\approx2{,}5\\cdot10^{-4}\\ \\text{Wb}'))],
      'Flödet är ungefär \\(2{,}5\\cdot10^{-4}\\) Wb.', 'Räkna först ut ringens area i m².', 1,
      fig_ring(), formaga=('procedur',)),
    U('spänningen ur en flödesgraf', FAR,
      '<p>Grafen visar magnetflödet genom en slinga med ett varv.</p>{FIG}'
      '<p>Hur stor är den inducerade spänningen under de första 0,30 sekunderna?</p>',
      Num(30, 'mV', 0.4),
      [givet('\\(N=1\\), \\(\\Delta\\Phi=9{,}0\\) mWb \\(=9{,}0\\cdot10^{-3}\\) Wb på \\(\\Delta t=0{,}30\\) s (avläst). Sökt: \\(|e|\\).'),
       S(IND, M('|e|=1\\cdot\\frac{9{,}0\\cdot10^{-3}\\ \\text{Wb}}{0{,}30\\ \\text{s}}=0{,}030\\ \\text{V}'),
         P('Spänningen är grafens lutning. Efter 0,30 s är flödet konstant och spänningen noll.'))],
      'Spänningen är 0,030 V (30 mV).', 'Spänningen beror på hur snabbt flödet ändras. Läs av lutningen.', 1,
      fig_flodesgraf(), formaga=('procedur', 'begrepp'), kg='Svara i mV.'),
    U('en spole som dras ut ur ett fält', FAR,
      '<p>En kvadratisk spole med sidan 10 cm och 20 varv ligger helt inne i ett magnetfält på 0,50 T, vinkelrätt mot fältet. '
      'Spolen dras ut ur fältet på 0,40 s.</p>{FIG}<p>Hur stor är den inducerade medelspänningen?</p>',
      Num(0.25, 'V', 0.003),
      [givet('\\(N=20\\), \\(A=0{,}10^2=0{,}010\\) m², \\(B=0{,}50\\) T, \\(\\Delta t=0{,}40\\) s. Sökt: \\(|e|\\).'),
       S(FLODE + ' före och efter', M('\\Phi_{\\text{före}}=0{,}50\\cdot0{,}010=5{,}0\\cdot10^{-3}\\ \\text{Wb}'), M('\\Phi_{\\text{efter}}=0')),
       S(IND, M('|e|=20\\cdot\\frac{5{,}0\\cdot10^{-3}\\ \\text{Wb}}{0{,}40\\ \\text{s}}=0{,}25\\ \\text{V}'))],
      'Medelspänningen är 0,25 V.', 'Hur stort är flödet när spolen är inne i fältet, och när den är ute?', 2,
      fig_utdragning(), formaga=('procedur',)),
    U('den trådlösa laddaren i en mobil', FAR,
      '<p>I en trådlös laddare skapar en spole i laddplattan ett magnetfält som hela tiden ändras. Mottagarspolen i mobilen har 10 varv '
      'och arean 8,0 cm². På 2,5 µs ökar flödestätheten genom spolen med 0,40 mT.</p>'
      '<p>Hur stor medelspänning induceras i mobilens spole under den tiden?</p>',
      Num(LADD, 'V', 0.015),
      [givet('\\(N=10\\), \\(A=8{,}0\\) cm² \\(=8{,}0\\cdot10^{-4}\\) m², \\(\\Delta B=0{,}40\\) mT \\(=4{,}0\\cdot10^{-4}\\) T, '
             '\\(\\Delta t=2{,}5\\cdot10^{-6}\\) s. Sökt: \\(|e|\\).'),
       S('Flödesändring: \\(\\Delta\\Phi=\\Delta B\\cdot A\\)', M('\\Delta\\Phi=4{,}0\\cdot10^{-4}\\cdot8{,}0\\cdot10^{-4}=3{,}2\\cdot10^{-7}\\ \\text{Wb}')),
       S(IND, M('|e|=10\\cdot\\frac{3{,}2\\cdot10^{-7}\\ \\text{Wb}}{2{,}5\\cdot10^{-6}\\ \\text{s}}\\approx1{,}3\\ \\text{V}'),
         P('Fältet är svagt, men det ändras mycket snabbt. Därför blir spänningen användbar.'))],
      'Medelspänningen är ungefär 1,3 V.', 'Omvandla cm², mT och µs till SI-enheter först.', 2,
      None, formaga=('procedur', 'modellering')),
    U('tiden som krävs för en viss spänning', FAR,
      '<p>Flödet genom en spole med 400 varv ska ändras med \\(2{,}5\\cdot10^{-4}\\) Wb. Den inducerade spänningen ska bli 4,0 V.</p>'
      '<p>Hur snabbt måste ändringen ske?</p>',
      Num(25, 'ms', 0.3),
      [givet('\\(N=400\\), \\(\\Delta\\Phi=2{,}5\\cdot10^{-4}\\) Wb, \\(|e|=4{,}0\\) V. Sökt: \\(\\Delta t\\).'),
       S(IND + ', lös ut \\(\\Delta t\\)', M('\\Delta t=\\frac{N\\,\\Delta\\Phi}{|e|}')),
       S('Sätt in värdena', M('\\Delta t=\\frac{400\\cdot2{,}5\\cdot10^{-4}\\ \\text{Wb}}{4{,}0\\ \\text{V}}=0{,}025\\ \\text{s}'))],
      'Ändringen måste ske på 0,025 s (25 ms).', 'Lös ut tiden ur induktionslagen.', 2,
      None, formaga=('procedur',), kg='Svara i ms.'),
    U('en magnet som faller genom en kopparring', LENZ,
      '<p>En stavmagnet släpps med nordpolen nedåt rakt ovanför en kopparring som ligger horisontellt.</p>{FIG}'
      '<p>Hur påverkar ringen magnetens fall medan magneten närmar sig ringen?</p>',
      Alt([('Magneten bromsas, eftersom strömmen i ringen skapar en nordpol uppåt som stöter bort magneten.', True,
            'Den inducerade strömmen motverkar att flödet genom ringen ökar.'),
           ('Magneten dras in mot ringen och faller snabbare.', False, 'Då skulle strömmen förstärka förändringen. Det strider mot Lenz lag.'),
           ('Ingenting händer, eftersom koppar inte är magnetiskt.', False, 'Koppar leder ström. Det räcker för att en inducerad ström ska bildas.'),
           ('Magneten bromsas bara om ringen är kopplad till ett batteri.', False, 'Strömmen induceras av det ändrade flödet. Inget batteri behövs.')]),
      [S('Lenz lag: den inducerade strömmen motverkar flödesändringen', P('När nordpolen närmar sig ökar flödet nedåt genom ringen.')),
       S('Ringens magnetfält', P('Strömmen i ringen skapar ett fält uppåt, alltså en nordpol på ringens översida. Två nordpoler stöter bort varandra, så magneten bromsas.'))],
      'Magneten bromsas av ringen.', 'Vilken pol får ringens översida enligt Lenz lag?', 1,
      fig_magnet(), formaga=('begrepp', 'resonemang')),
    U('den inducerade strömmen i en spole', FAR,
      '<p>En spole har 50 varv och resistansen 2,0 Ω. Ändarna är ihopkopplade. Flödet genom spolen ändras jämnt med '
      '\\(4{,}0\\cdot10^{-4}\\) Wb på 0,10 s.</p><p>Hur stor ström går i spolen?</p>',
      Num(0.10, 'A', 0.0012),
      [givet('\\(N=50\\), \\(R=2{,}0\\) Ω, \\(\\Delta\\Phi=4{,}0\\cdot10^{-4}\\) Wb, \\(\\Delta t=0{,}10\\) s. Sökt: \\(I\\).'),
       S(IND, M('|e|=50\\cdot\\frac{4{,}0\\cdot10^{-4}\\ \\text{Wb}}{0{,}10\\ \\text{s}}=0{,}20\\ \\text{V}')),
       S('Ohms lag: \\(I=\\dfrac{U}{R}\\)', M('I=\\frac{0{,}20\\ \\text{V}}{2{,}0\\ \\Omega}=0{,}10\\ \\text{A}'))],
      'Strömmen är 0,10 A.', 'Räkna först den inducerade spänningen.', 2,
      None, formaga=('procedur',)),
    U('en elastisk slinga som dras ihop', FAR,
      '<p>En elastisk slinga ligger vinkelrätt mot ett konstant magnetfält på 0,80 T. Slingan dras ihop så att arean minskar från '
      '50 cm² till 20 cm² på 0,25 s.</p><p>Hur stor medelspänning induceras i slingan?</p>',
      Num(9.6, 'mV', 0.1),
      [givet('\\(N=1\\), \\(B=0{,}80\\) T, \\(\\Delta A=30\\) cm² \\(=3{,}0\\cdot10^{-3}\\) m², \\(\\Delta t=0{,}25\\) s. Sökt: \\(|e|\\).'),
       S('Flödesändring när arean ändras: \\(\\Delta\\Phi=B\\,\\Delta A\\)', M('\\Delta\\Phi=0{,}80\\cdot3{,}0\\cdot10^{-3}=2{,}4\\cdot10^{-3}\\ \\text{Wb}')),
       S(IND, M('|e|=\\frac{2{,}4\\cdot10^{-3}\\ \\text{Wb}}{0{,}25\\ \\text{s}}=9{,}6\\cdot10^{-3}\\ \\text{V}'),
         P('Fältet är konstant, men flödet ändras ändå eftersom arean ändras.'))],
      'Medelspänningen är \\(9{,}6\\cdot10^{-3}\\) V (9,6 mV).', 'Flödet ändras fast fältet är konstant. Varför?', 2,
      None, formaga=('procedur', 'begrepp'), kg='Svara i mV.'),
]
