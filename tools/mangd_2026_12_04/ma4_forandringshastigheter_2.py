"""Ma4, samband mellan förändringshastigheter, andra omgången. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Efter första omgången (3.538–3.545) hade området 13 kort på nivå 1–2. Här: bensinförbrukning, tryck vid dykning ur en
tabell, en rullgardin (figur), sand i en hink ur en graf, flerval om hur förändringstakter multipliceras, perioden för en last i
en kran, lufttrycket utanför ett stigande flygplan, ett fönster på en skärm (produktregeln), en gondol i ett pariserhjul
(figur) och rörelseenergin för en cyklist.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, mitt_etikett, svg, text
from .fy2_langdkontraktion import pil
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'forandringshastigheter'
F = 'Samband mellan förändringshastigheter'
KED = 'Kedjeregeln för förändringshastigheter: \\(\\frac{dy}{dt}=\\frac{dy}{dx}\\cdot\\frac{dx}{dt}\\)'

# ------------------------------------------------------------------ kontroller
nara(0.06 * 90, 5.4)
DJUP = [(0, 101), (5, 151), (10, 201), (15, 251), (20, 301)]
assert all(p - 101 == 10 * d for d, p in DJUP)
nara(10 * 0.4, 4)
nara(1.2 * 0.15, 0.18)
nara(1.6 * 0.3, 0.48)
nara(2 * 0.6 / (2 * math.sqrt(4)), 0.3)
TRYCK = 101 * 0.00012 * math.exp(-0.00012 * 3000) * 8
nara(TRYCK, 0.06765, 1e-4)
nara(0.5 * 5 + 8 * -0.2, 0.9)
nara(18 * math.sin(math.pi / 6) * 0.1, 0.9)
nara(80 * 6 * 0.5, 240)


# ------------------------------------------------------------------ figurer
TAB = ('<table class="data" style="width:100%;max-width:260px;text-align:center"><thead><tr><th scope="col">Djup \\(d\\) (m)</th>'
       '<th scope="col">Tryck \\(p\\) (kPa)</th></tr></thead><tbody>'
       + ''.join(f'<tr><td>{d}</td><td>{p}</td></tr>' for d, p in DJUP) + '</tbody></table>')


def fig_rull():
    x0, x1, y0 = 60, 240, 40
    inre = (f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="150" fill="#f4f7fb" stroke="{INK}" stroke-width="2.4"/>'
            + f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="80" fill="#d9e7f8" stroke="{BLA}" stroke-width="2"/>'
            + f'<rect x="{x0 - 8}" y="{y0 - 12}" width="{x1 - x0 + 16}" height="12" rx="6" fill="{BLA}"/>'
            + linje((x0, y0 + 80), (x1, y0 + 80), BLA, 3.5) + text((x0 + x1) / 2, y0 + 50, 'rullgardin', 14, 'middle', BLA)
            + text((x0 + x1) / 2, y0 + 172, 'fönster', 14, 'middle', INK)
            + pil((x1 + 22, y0 + 60), (x1 + 22, y0 + 110), ROD, 2.4) + text(x1 + 30, y0 + 92, '0,15 m/s', 13, 'start', ROD, True)
            + linje((x0, y0 + 206), (x1, y0 + 206), INK, 1.4) + linje((x0, y0 + 199), (x0, y0 + 213), INK, 1.4)
            + linje((x1, y0 + 199), (x1, y0 + 213), INK, 1.4) + text((x0 + x1) / 2, y0 + 228, '1,2 m', 14))
    return svg(340, 280, 'Ett fönster med en rullgardin som dras ner. Rullgardinen är 1,2 m bred, och nederkanten rör sig nedåt '
               'med 0,15 m/s.', inre)


def fig_sand():
    return graf(360, 250, 0, 5.9, 0, 9.4, [(lambda v: 0.5 + 1.6 * v if v <= 5 else None, BLA)],
                [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')], [(2, '2'), (4, '4'), (6, '6'), (8, '8')],
                punkter=[(0, 0.5, True, INK), (5, 8.5, True, INK)], xnamn='V (l)', ynamn='', marg=(66, 22, 22, 34),
                extra=lambda X, Y: text(X(5) + 6, Y(8.5) - 9, '(5; 8,5)', 13, 'start', INK, True)
                + text(X(0) - 8, Y(9.4) + 4, 'm (kg)', 14, 'end')
                + text(X(0) - 8, Y(0.5) + 4, '(0; 0,5)', 12, 'end', INK, True),
                etikett='Grafen visar hinkens massa m kg som funktion av sandens volym V liter. Det är en rät linje från '
                        '(0; 0,5) till (5; 8,5).')


def fig_hjul():
    C, r = (150, 110), 80
    v = 50
    G = (C[0] + r * math.sin(math.radians(v)), C[1] + r * math.cos(math.radians(v)))
    mark = C[1] + r + 22
    inre = (f'<circle cx="{C[0]}" cy="{C[1]}" r="{r}" fill="none" stroke="{BLA}" stroke-width="2.4"/>'
            + linje(C, (C[0], C[1] + r), INK, 1.4, '5 4') + linje(C, G, INK, 1.8)
            + f'<path d="M{C[0]} {C[1] + 28} A28 28 0 0 0 {C[0] + 28 * math.sin(math.radians(v)):.1f} {C[1] + 28 * math.cos(math.radians(v)):.1f}" '
              f'fill="none" stroke="{ROD}" stroke-width="1.8"/>'
            + text(C[0] + 46 * math.sin(math.radians(v / 2)), C[1] + 46 * math.cos(math.radians(v / 2)) + 5, 'v', 14, 'middle', ROD, True)
            + f'<circle cx="{C[0]}" cy="{C[1]}" r="3.5" fill="{INK}"/>'
            + f'<rect x="{G[0] - 9:.1f}" y="{G[1] - 9:.1f}" width="18" height="18" rx="3" fill="{ROD}"/>'
            + linje((G[0] + 20, G[1]), (G[0] + 20, mark), ROD, 1.6, '6 4') + text(G[0] + 26, (G[1] + mark) / 2 + 5, 'h', 15, 'start', ROD, True)
            + linje((20, mark), (300, mark), INK, 2) + mitt_etikett(C, G, '18 m', 1, 12)
            + text(C[0] + 8, C[1] - 8, 'centrum', 12, 'start', INK))
    return svg(320, 225, 'Ett pariserhjul med radien 18 m. Vinkeln v mäts från den streckade linjen till lägsta punkten och till '
               'gondolen. Gondolens höjd över marken är h.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('bensin per timme', F,
      '<p>Emir kör bil i 90 km/h. Bilen drar 0,06 liter bensin per kilometer.</p><p>Hur snabbt minskar mängden bensin i tanken?</p>',
      Num(5.4, 'l/h'),
      [S('Förändringstakterna', P('Bensinen per sträcka är \\(\\frac{dV}{ds}=0{,}06\\) l/km och sträckan per tid är \\(\\frac{ds}{dt}=90\\) km/h.')),
       S(KED, M('\\frac{dV}{dt}=0{,}06\\ \\text{l/km}\\cdot90\\ \\text{km/h}=5{,}4\\ \\text{l/h}')),
       S('Tolkning', P('Kilometrarna tar ut varandra. Tanken töms med 5,4 liter i timmen.'))],
      'Bensinen minskar med 5,4 liter per timme.', 'Hur många kilometer kör Emir på en timme?', 1,
      None, formaga=('modellering', 'procedur')),
    U('trycket när en dykare sjunker', F,
      '<p>Tabellen visar trycket \\(p\\) på olika djup \\(d\\) i havet.</p>' + TAB
      + '<p>Eva sjunker med 0,4 m/s. Hur snabbt ökar trycket runt henne?</p>',
      Num(4, 'kPa/s'),
      [S('Hur trycket beror på djupet', P('Tabellen visar att trycket ökar med 50 kPa för varje 5 m, alltså linjärt.'),
         M('\\frac{dp}{dd}=\\frac{50\\ \\text{kPa}}{5\\ \\text{m}}=10\\ \\text{kPa/m}')),
       S(KED, M('\\frac{dp}{dt}=\\frac{dp}{dd}\\cdot\\frac{dd}{dt}=10\\cdot0{,}4=4\\ \\text{kPa/s}'))],
      'Trycket ökar med 4 kPa/s.', 'Hur mycket ökar trycket för varje meter?', 1,
      None, raknare=False, formaga=('modellering', 'procedur')),
    U('rullgardin som dras ner', F,
      '<p>Lova drar ner en rullgardin som är 1,2 m bred. Nederkanten rör sig nedåt med 0,15 m/s.</p>{FIG}'
      '<p>Hur snabbt ökar den del av fönstret som täcks av rullgardinen?</p>',
      Num(0.18, 'm²/s'),
      [S('Täckt area: \\(A=bh\\)', P('Bredden \\(b=1{,}2\\) m är konstant och höjden \\(h\\) ökar.'), M('A=1{,}2h')),
       S(KED, M('\\frac{dA}{dt}=\\frac{dA}{dh}\\cdot\\frac{dh}{dt}=1{,}2\\cdot0{,}15=0{,}18'))],
      'Den täckta arean ökar med 0,18 m²/s.', 'Skriv arean som täcks med hjälp av höjden \\(h\\).', 1,
      fig_rull(), raknare=False, formaga=('modellering', 'procedur')),
    U('sand i en hink ur en graf', F,
      '<p>Sand rinner ner i en hink med 0,3 liter per sekund. Grafen visar hinkens massa som funktion av sandens volym.</p>{FIG}'
      '<p>Hur snabbt ökar hinkens massa?</p>',
      Num(0.48, 'kg/s'),
      [S('Grafens lutning är \\(\\frac{dm}{dV}\\)', M('\\frac{dm}{dV}=\\frac{8{,}5-0{,}5}{5-0}=1{,}6\\ \\text{kg/l}')),
       S(KED, M('\\frac{dm}{dt}=\\frac{dm}{dV}\\cdot\\frac{dV}{dt}=1{,}6\\cdot0{,}3=0{,}48\\ \\text{kg/s}'))],
      'Hinkens massa ökar med 0,48 kg/s.', 'Vad betyder grafens lutning?', 1,
      fig_sand(), raknare=False, formaga=('begrepp', 'procedur')),
    U('flerval: hur förändringstakter kombineras', F,
      '<p>Olivia fyller en vas med vatten. Hon vet hur snabbt vattennivån \\(h\\) stiger, \\(\\frac{dh}{dt}\\), och hur mycket '
      'volymen ökar per centimeter nivå, \\(\\frac{dV}{dh}\\).</p><p>Hur får hon fram hur snabbt volymen ökar, \\(\\frac{dV}{dt}\\)?</p>',
      Alt([('\\(\\dfrac{dV}{dt}=\\dfrac{dV}{dh}\\cdot\\dfrac{dh}{dt}\\)', True, 'Kedjeregeln: \\(dh\\) tar ut varandra.'),
           ('\\(\\dfrac{dV}{dt}=\\dfrac{dV}{dh}+\\dfrac{dh}{dt}\\)', False, 'Takterna har olika enheter (cm³/cm och cm/s) och kan inte adderas.'),
           ('\\(\\dfrac{dV}{dt}=\\dfrac{dV}{dh}\\Big/\\dfrac{dh}{dt}\\)', False, 'Då blir enheten cm³·s/cm², inte cm³/s.'),
           ('\\(\\dfrac{dV}{dt}=\\dfrac{dh}{dt}\\Big/\\dfrac{dV}{dh}\\)', False, 'Då blir enheten cm²/(cm³·s), inte cm³/s.')]),
      [S(KED, M('\\frac{dV}{dt}=\\frac{dV}{dh}\\cdot\\frac{dh}{dt}')),
       S('Kontroll med enheter', M('\\frac{\\text{cm}^3}{\\text{cm}}\\cdot\\frac{\\text{cm}}{\\text{s}}=\\frac{\\text{cm}^3}{\\text{s}}'),
         P('Centimetrarna tar ut varandra, och kvar blir volym per tid.'))],
      'Hon multiplicerar: \\(\\frac{dV}{dt}=\\frac{dV}{dh}\\cdot\\frac{dh}{dt}\\).', 'Vilken enhet ska \\(\\frac{dV}{dt}\\) ha?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('perioden när kranens lina förlängs', F,
      '<p>En last hänger i en kran och svänger fram och tillbaka. Perioden är ungefär \\(T=2\\sqrt L\\) sekunder, där \\(L\\) är '
      'linans längd i meter. Kranföraren sänker lasten så att linan blir 0,6 m längre per minut.</p>'
      '<p>Hur snabbt ökar perioden när linan är 4 m lång?</p>',
      Num(0.3, 's/min'),
      [S('Derivatan av en rot: \\(D(\\sqrt L)=\\frac{1}{2\\sqrt L}\\)', M('\\frac{dT}{dL}=2\\cdot\\frac{1}{2\\sqrt L}=\\frac{1}{\\sqrt L}')),
       S('Värdet när \\(L=4\\)', M('\\frac{dT}{dL}=\\frac1{\\sqrt4}=0{,}5\\ \\text{s/m}')),
       S(KED, M('\\frac{dT}{dt}=0{,}5\\cdot0{,}6=0{,}3\\ \\text{s/min}'))],
      'Perioden ökar med 0,3 s per minut.', 'Derivera \\(T\\) med avseende på \\(L\\) först.', 2,
      None, raknare=False, formaga=('procedur',)),
    U('lufttrycket utanför ett flygplan', F,
      '<p>Lufttrycket på höjden \\(h\\) meter är ungefär</p><p>\\[p=101e^{-0{,}00012h}\\ \\text{kPa}.\\]</p>'
      '<p>Ett flygplan stiger med 8 m/s. Hur snabbt minskar lufttrycket utanför planet när det är på 3000 m höjd?</p>',
      Num(0.0676, 'kPa/s', 0.0005),
      [S('Derivatan av \\(e^{kh}\\): \\(D(e^{kh})=ke^{kh}\\)', M('\\frac{dp}{dh}=101\\cdot(-0{,}00012)e^{-0{,}00012h}')),
       S('Värdet på 3000 m', M('\\frac{dp}{dh}=-0{,}01212e^{-0{,}36}\\approx-0{,}008456\\ \\text{kPa/m}')),
       S(KED, M('\\frac{dp}{dt}=-0{,}008456\\cdot8\\approx-0{,}068\\ \\text{kPa/s}'),
         P('Minustecknet betyder att trycket minskar.'))],
      'Lufttrycket minskar med ungefär 0,068 kPa/s.', 'Hur mycket ändras trycket per meter på 3000 m höjd?', 2,
      None, formaga=('procedur',), kg='Avrunda till två värdesiffror.'),
    U('fönster på en skärm med produktregeln', F,
      '<p>Hamid ändrar storlek på ett rektangulärt fönster på datorskärmen. Just nu är fönstret 8 cm brett och 5 cm högt. '
      'Bredden ökar med 0,5 cm/s och höjden minskar med 0,2 cm/s.</p><p>Hur snabbt ändras fönstrets area just nu?</p>',
      Num(0.9, 'cm²/s'),
      [S('Arean \\(A=bh\\), där både \\(b\\) och \\(h\\) ändras', P('Givet: \\(b=8\\), \\(h=5\\), \\(\\frac{db}{dt}=0{,}5\\) och \\(\\frac{dh}{dt}=-0{,}2\\).')),
       S('Produktregeln: \\(\\frac{dA}{dt}=\\frac{db}{dt}\\cdot h+b\\cdot\\frac{dh}{dt}\\)', M('\\frac{dA}{dt}=0{,}5\\cdot5+8\\cdot(-0{,}2)')),
       S('Räkna ut', M('=2{,}5-1{,}6=0{,}9'), P('Det är positivt, så arean ökar.'))],
      'Arean ökar med 0,9 cm²/s.', 'Både bredden och höjden ändras. Vilken deriveringsregel gäller för en produkt?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('gondol i ett pariserhjul', F,
      '<p>Ett pariserhjul har radien 18 m, och centrum är 20 m över marken. Vinkeln \\(v\\) räknas från lägsta punkten, och '
      'gondolens höjd över marken är \\(h=20-18\\cos v\\) meter. Hjulet snurrar så att \\(v\\) ökar med 0,1 rad/s.</p>{FIG}'
      '<p>Hur snabbt stiger gondolen när \\(v=\\frac{\\pi}{6}\\)?</p>',
      Num(0.9, 'm/s'),
      [S('Derivatan av \\(\\cos v\\): \\(D(\\cos v)=-\\sin v\\)', M('\\frac{dh}{dv}=-18\\cdot(-\\sin v)=18\\sin v')),
       S('Värdet när \\(v=\\frac{\\pi}{6}\\)', M('\\frac{dh}{dv}=18\\sin\\frac{\\pi}{6}=18\\cdot0{,}5=9\\ \\text{m/rad}')),
       S(KED, M('\\frac{dh}{dt}=9\\cdot0{,}1=0{,}9\\ \\text{m/s}'))],
      'Gondolen stiger med 0,9 m/s.', 'Derivera \\(h\\) med avseende på \\(v\\) först.', 2,
      fig_hjul(), raknare=False, formaga=('modellering', 'procedur')),
    U('rörelseenergin för en cyklist', F,
      '<p>Ida och hennes cykel har tillsammans rörelseenergin \\(E=40v^2\\) joule, där \\(v\\) är farten i m/s. När hon cyklar i 6 m/s '
      'ökar farten med 0,5 m/s varje sekund.</p><p>Hur snabbt ökar rörelseenergin då?</p>',
      Num(240, 'W'),
      [S(f'Derivatan av en potens: \\(D(v^n)=nv^{{n-1}}\\)', M('\\frac{dE}{dv}=80v=80\\cdot6=480\\ \\text{J per m/s}')),
       S(KED, M('\\frac{dE}{dt}=480\\cdot0{,}5=240\\ \\text{J/s}')),
       S('Joule per sekund är watt', M('240\\ \\text{J/s}=240\\ \\text{W}'))],
      'Rörelseenergin ökar med 240 W (240 J/s).', 'Derivera \\(E\\) med avseende på \\(v\\).', 2,
      None, raknare=False, formaga=('procedur',)),
]
