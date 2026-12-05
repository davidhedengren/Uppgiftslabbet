"""Ma3c, När ger sinussatsen två fall? Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: likbent triangel i figuren, fyr och båtkurs, passarkonstruktion, mobilmast utan träff, ett fall där den
trubbiga vinkeln inte fungerar, vinkeln C när B redan är känd, rät vinkel som gränsfall och val mellan fyra datamängder.
"""
from .figurer import BLA, GRON, INK, ROD, Lage, linje, mitt_etikett, punkt, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, Grad, M, Mangd, Num, P, S, U, asind, cosd, nara, sind

BANK, KAP, KURS, OMR = 'uppgiftermato1.js', 4, ['1c'], 'sinussatsen_tva_fall'
TV, ANT = 'Sinussatsen med två fall', 'Antal möjliga trianglar'


# ------------------------------------------------------------------ figurer
def fig_likbent():
    A, b, B2 = 35, 10, 58
    a = b * sind(A) / sind(B2)
    L = Lage(A, b, 27, 13.2)
    x1, x2 = L.skarningar(a)
    p1, p2 = L.pa_stralen(x1), L.pa_stralen(x2)
    inre = (f'<polygon points="{L.c[0]:.1f},{L.c[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="#eef4fc"/>'
            + linje(L.a0, L.slut) + linje(L.a0, L.c) + linje(L.c, p1, ROD) + linje(L.c, p2, BLA)
            + vinkelbage(p2, 26, 180 - B2, 180, '58°', 44, BLA) + vinkelbage(p1, 22, B2, 180, '?', 36, ROD, 17)
            + punkt(L.a0, 'A', -10, 20) + punkt(L.c, 'C') + punkt(p1, 'B₁', 0, 24) + punkt(p2, 'B₂', 0, 24))
    return svg(L.w, L.h, 'Punkten C förbinds med två punkter B1 och B2 på en stråle från A. CB1 och CB2 är lika långa. '
               'Vinkeln vid B2 är 58 grader och vinkeln AB1C är okänd.', inre)


def fig_fyr():
    L = Lage(30, 12, 22.5, 16)
    f = L.fot()
    inre = (linje(L.a0, L.slut) + f'<path d="M{L.slut[0]:.1f} {L.slut[1]:.1f} l-12 -6 v12 z" fill="{INK}"/>'
            + text(L.slut[0] - 4, L.slut[1] + 22, 'båtens kurs', 14, 'end')
            + linje(L.a0, L.c, GRON) + mitt_etikett(L.a0, L.c, '12 km', 1, 16, GRON)
            + linje(L.c, f, INK, 1.6, '6 4') + ratvinkel(f, 90, 180) + text(f[0] + 14, (f[1] + L.c[1]) / 2 + 5, '?', 17, 'start')
            + vinkelbage(L.a0, 40, 0, 30, '30°', 60) + punkt(L.a0, 'A', -10, 20) + punkt(L.c, 'C (fyren)', 0, -12))
    return svg(L.w, L.h, 'En båt går längs en rak kurs från A. Fyren C ligger 12 km från A, och vinkeln mellan kursen och AC '
               'är 30 grader. Det kortaste avståndet från fyren till kursen är markerat med ett frågetecken.', inre)


def fig_passare():
    L = Lage(35, 8, 32, 11)
    inre = (linje(L.a0, L.slut) + linje(L.a0, L.c, BLA) + mitt_etikett(L.a0, L.c, '8,0 cm', 1, 16, BLA)
            + vinkelbage(L.a0, 40, 0, 35, '35°', 60) + punkt(L.a0, 'A', -10, 20) + punkt(L.c, 'C')
            + text(L.c[0] + 16, L.c[1] + 24, 'radie 6,0 cm', 14, 'start', ROD))
    return svg(L.w, L.h, 'Vinkeln A är 35 grader och sträckan AC är 8,0 cm. En cirkelbåge med radien 6,0 cm ska slås från C.', inre)


def fig_mast():
    L = Lage(40, 5, 56, 6.5)
    inre = (linje(L.a0, L.slut, '#8a6d3b', 6) + text(L.slut[0] - 4, L.slut[1] + 24, 'väg', 14, 'end')
            + linje(L.a0, L.c, GRON, 2, '6 4') + mitt_etikett(L.a0, L.c, '5,0 km', 1, 16, GRON)
            + vinkelbage(L.a0, 40, 0, 40, '40°', 60) + punkt(L.a0, 'A', -10, 22)
            + f'<path d="M{L.c[0]:.1f} {L.c[1] + 4:.1f} l-7 18 h14 z" fill="none" stroke="{INK}" stroke-width="2"/>'
            + punkt(L.c, 'C (mast)', 0, -12))
    return svg(L.w, L.h, 'En rak väg går ut från korsningen A. Masten C står 5,0 km från A, och vinkeln mellan vägen och AC är 40 grader.', inre)


def fig_triangel_ett():
    A, b, a = 48, 6.2, 11
    B = asind(b * sind(A) / a)
    C = 180 - A - B
    c = a * sind(C) / sind(A)
    L = Lage(A, b, 24, c + 0.6, ovan=40)
    pb = L.pa_stralen(c)
    inre = (f'<polygon points="{L.a0[0]:.1f},{L.a0[1]:.1f} {pb[0]:.1f},{pb[1]:.1f} {L.c[0]:.1f},{L.c[1]:.1f}" fill="#eef4fc" '
            f'stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
            + vinkelbage(L.a0, 36, 0, A, '48°', 58) + mitt_etikett(L.a0, L.c, 'b = 6,2 cm', 1, 18)
            + mitt_etikett(pb, L.c, 'a = 11 cm', -1, 18) + punkt(L.a0, 'A', -10, 20) + punkt(pb, 'B', 8, 22) + punkt(L.c, 'C'))
    return svg(L.w, L.h, 'Triangeln ABC med vinkeln A 48 grader, sidan b 6,2 cm och sidan a 11 cm.', inre)


def fig_tva_b():
    A, b = 35, 10
    a = b * sind(A) / sind(70)
    L = Lage(A, b, 27, 13)
    x1, x2 = L.skarningar(a)
    p1, p2 = L.pa_stralen(x1), L.pa_stralen(x2)
    inre = (linje(L.a0, L.slut) + linje(L.a0, L.c) + linje(L.c, p1, ROD) + linje(L.c, p2, BLA)
            + vinkelbage(L.a0, 40, 0, 35, '35°', 60) + vinkelbage(p1, 20, 70, 180, '110°', 36, ROD)
            + vinkelbage(p2, 22, 110, 180, '70°', 40, BLA)
            + punkt(L.a0, 'A', -10, 20) + punkt(L.c, 'C') + punkt(p1, 'B₁', 0, 24) + punkt(p2, 'B₂', 0, 24))
    return svg(L.w, L.h, 'Två möjliga lägen för hörnet B. Vid B1 är vinkeln 110 grader och vid B2 är den 70 grader. Vinkeln A är 35 grader.', inre)


def fig_rat():
    L = Lage(42, 9, 30, 11)
    f = L.fot()
    inre = (linje(L.a0, L.slut) + linje(L.a0, L.c, BLA) + mitt_etikett(L.a0, L.c, '9,0 cm', 1, 16, BLA)
            + linje(L.c, f, ROD, 2.5, '7 5') + ratvinkel(f, 90, 180) + text(f[0] + 12, (f[1] + L.c[1]) / 2 + 5, '?', 17, 'start', ROD)
            + vinkelbage(L.a0, 40, 0, 42, '42°', 60) + punkt(L.a0, 'A', -10, 20) + punkt(L.c, 'C') + punkt(f, 'B', 10, 22))
    return svg(L.w, L.h, 'Vinkeln A är 42 grader och AC är 9,0 cm. Sidan BC är vinkelrät mot det vågräta vinkelbenet och är okänd.', inre)


# ------------------------------------------------------------------ kontroller
a1 = 10 * sind(35) / sind(58)
assert nara(180 - 58, 122)
assert nara(12 * sind(30), 6)
h3 = 8 * sind(35)
assert h3 < 6 < 8 and 8 * cosd(35) - (36 - h3 ** 2) ** 0.5 > 0
assert 5 * sind(40) > 3
B5 = asind(6.2 * sind(48) / 11)
assert round(B5, 1) == 24.8 and 48 + (180 - B5) > 180
assert {180 - 35 - 70, 180 - 35 - 110} == {75, 35}
assert round(9 * sind(42), 1) == 6.0
assert 10 * sind(30) < 7 < 10 and 4 < 10 * sind(30)


UPPG = [
    U('vinkel vid B₁ ur den likbenta triangeln', TV,
      '<p>Ett snöre med fast längd ska spännas från punkten \\(C\\) till strålen från \\(A\\). Det kan nå strålen i två '
      'punkter, \\(B_1\\) och \\(B_2\\). Eftersom \\(CB_1=CB_2\\) är triangeln \\(CB_1B_2\\) likbent.</p>{FIG}'
      '<p>Vinkeln \\(AB_2C\\) är \\(58^\\circ\\). Bestäm vinkeln \\(AB_1C\\).</p>',
      Grad(122),
      [S('Basvinklarna i en likbent triangel är lika stora',
         P('Sidorna \\(CB_1\\) och \\(CB_2\\) är lika långa, så vinklarna vid \\(B_1\\) och \\(B_2\\) i triangeln \\(CB_1B_2\\) är lika.'),
         M('\\angle CB_1B_2=\\angle CB_2B_1=58^\\circ')),
       S('Vinklarna vid \\(B_1\\) ligger längs en rät linje: summan är \\(180^\\circ\\)',
         M('\\angle AB_1C=180^\\circ-58^\\circ=122^\\circ'),
         P('Det är samma sak som sinussatsen säger: \\(\\sin122^\\circ=\\sin58^\\circ\\), så båda vinklarna passar.'))],
      '\\(\\angle AB_1C=122^\\circ\\)',
      'Vilka vinklar är lika stora i en likbent triangel? Titta sedan på vinklarna längs strålen vid \\(B_1\\).', 1,
      fig_likbent(), raknare=False, formaga=('begrepp',), kg='Svara i grader.'),
    U('kortaste avståndet från fyren till kursen', ANT,
      '<p>En båt går rakt fram från punkten \\(A\\). Fyren \\(C\\) ligger 12 km från \\(A\\), och vinkeln mellan båtens kurs och '
      'sträckan \\(AC\\) är \\(30^\\circ\\).</p>{FIG}<p>Bestäm det kortaste avståndet mellan båten och fyren under färden.</p>',
      Num(6, 'km'),
      [S('Givet och sökt', P('\\(AC=12\\) km och vinkeln \\(A=30^\\circ\\). Det kortaste avståndet \\(h\\) från fyren till kursen '
                              'mäts vinkelrätt mot kursen.')),
       S('Sinus i den rätvinkliga triangeln: \\(\\sin A=\\dfrac{h}{AC}\\)', M('h=AC\\cdot\\sin A=12\\cdot\\sin30^\\circ')),
       S('Sätt in \\(\\sin30^\\circ=0{,}5\\)', M('h=12\\cdot0{,}5=6'),
         P('Det är samma höjd \\(h=b\\sin A\\) som avgör hur många trianglar sinussatsen ger.'))],
      '6 km', 'Det kortaste avståndet från en punkt till en linje mäts vinkelrätt mot linjen. Vilken trigonometrisk kvot passar?', 1,
      fig_fyr(), raknare=False, formaga=('procedur', 'begrepp')),
    U('antal skärningar för en passarbåge', ANT,
      '<p>Tilda ska konstruera en triangel \\(ABC\\) där \\(A=35^\\circ\\), \\(AC=8{,}0\\) cm och \\(BC=6{,}0\\) cm. Hon ritar '
      'vinkeln och sträckan \\(AC\\). Sedan sätter hon passarspetsen i \\(C\\) och slår en cirkelbåge med radien 6,0 cm.</p>{FIG}'
      '<p>Avgör i hur många punkter cirkelbågen skär det vågräta vinkelbenet.</p>',
      Num(2),
      [S('Kortaste avståndet från \\(C\\) till vinkelbenet: \\(h=AC\\cdot\\sin A\\)', M('h=8{,}0\\cdot\\sin35^\\circ\\approx4{,}6\\ \\text{cm}')),
       S('Jämför radien med \\(h\\) och med \\(AC\\)', M('4{,}6&lt;6{,}0&lt;8{,}0'),
         P('Radien är större än \\(h\\), så bågen når vinkelbenet. Radien är mindre än \\(AC\\), så båda skärningspunkterna '
           'ligger på samma sida om \\(A\\) som vinkelbenet.'))],
      '2 punkter, det vill säga två olika trianglar.',
      'Bestäm det kortaste avståndet från \\(C\\) till vinkelbenet. Jämför det och \\(AC\\) med radien.', 2,
      fig_passare(), formaga=('begrepp', 'procedur'), kg='Svara med ett heltal.'),
    U('mobilmast som inte når vägen', ANT,
      '<p>En mobilmast \\(C\\) står 5,0 km från en vägkorsning \\(A\\). En rak väg går ut från korsningen och bildar vinkeln '
      '\\(40^\\circ\\) med sträckan \\(AC\\). Masten når telefoner som är högst 3,0 km bort.</p>{FIG}'
      '<p>Avgör i hur många punkter längs vägen avståndet till masten är exakt 3,0 km.</p>',
      Num(0),
      [S('Vägens närmaste punkt till masten: \\(h=AC\\cdot\\sin A\\)', M('h=5{,}0\\cdot\\sin40^\\circ\\approx3{,}2\\ \\text{km}')),
       S('Närmaste punkten ligger längre bort än räckvidden \\(3{,}0\\) km', M('3{,}2&gt;3{,}0'),
         P('Vägen kommer aldrig närmare masten än 3,2 km. Ingen punkt på vägen ligger exakt 3,0 km från masten, '
           'och sinussatsen skulle här ge \\(\\sin B&gt;1\\).'))],
      '0 punkter. Cirkelbågen når inte vinkelbenet.', 'Hur nära masten kommer vägen som närmast?', 2,
      fig_mast(), formaga=('begrepp', 'procedur'), kg='Svara med ett heltal.'),
    U('den trubbiga vinkeln fungerar inte', TV,
      '<p>I triangeln \\(ABC\\) är \\(A=48^\\circ\\), \\(a=11\\) cm och \\(b=6{,}2\\) cm.</p>{FIG}<p>Bestäm vinkeln \\(B\\).</p>',
      Grad(24.8, tol=0.1),
      [S('Sinussatsen: \\(\\dfrac{\\sin B}{b}=\\dfrac{\\sin A}{a}\\)', M('\\sin B=\\frac{6{,}2\\cdot\\sin48^\\circ}{11}\\approx0{,}4189')),
       S('Den spetsiga vinkel som har \\(\\sin B\\approx0{,}4189\\)', M('B\\approx24{,}8^\\circ')),
       S('Pröva den trubbiga lösningen \\(180^\\circ-B\\)', M('48^\\circ+155{,}2^\\circ=203{,}2^\\circ&gt;180^\\circ'),
         P('Den trubbiga vinkeln får inte plats i triangeln. Det stämmer med att \\(a&gt;b\\): den längre sidan ligger mitt emot '
           'den större vinkeln, så \\(B\\) måste vara mindre än \\(48^\\circ\\).'))],
      '\\(B\\approx24{,}8^\\circ\\)', 'Ta fram \\(\\sin B\\) med sinussatsen. Får den trubbiga vinkeln plats tillsammans med \\(A\\)?', 2,
      fig_triangel_ett(), formaga=('procedur', 'begrepp'), kg='Svara i grader. Avrunda till en decimal.'),
    U('vinkeln C i båda trianglarna', TV,
      '<p>I triangeln \\(ABC\\) är \\(A=35^\\circ\\). Sinussatsen har gett två möjliga vinklar vid \\(B\\): '
      '\\(B=70^\\circ\\) eller \\(B=110^\\circ\\).</p>{FIG}<p>Bestäm vinkeln \\(C\\) i var och en av de två trianglarna.</p>',
      Mangd([Grad(75), Grad(35)], ['C', 'C']),
      [S('Vinkelsumman i en triangel: \\(A+B+C=180^\\circ\\)', M('C=180^\\circ-A-B')),
       S('Triangeln med \\(B=70^\\circ\\)', M('C=180^\\circ-35^\\circ-70^\\circ=75^\\circ')),
       S('Triangeln med \\(B=110^\\circ\\)', M('C=180^\\circ-35^\\circ-110^\\circ=35^\\circ'))],
      '\\(C=75^\\circ\\) eller \\(C=35^\\circ\\)', 'Använd vinkelsumman i en triangel en gång för varje värde på \\(B\\).', 1,
      fig_tva_b(), raknare=False, formaga=('procedur',), kg='Svara i grader.'),
    U('sidan BC som ger en rätvinklig triangel', ANT,
      '<p>Vinkeln \\(A=42^\\circ\\) och sidan \\(AC=9{,}0\\) cm är givna. Sidan \\(BC\\) ska väljas så att det finns precis en '
      'triangel och vinkeln \\(B\\) blir rät.</p>{FIG}<p>Bestäm längden av \\(BC\\).</p>',
      Num(6.0, 'cm', 0.1),
      [S('När \\(B\\) är rät är \\(BC\\) höjden från \\(C\\): \\(\\sin A=\\dfrac{BC}{AC}\\)', M('BC=9{,}0\\cdot\\sin42^\\circ')),
       S('Slå in \\(9{,}0\\cdot\\sin42^\\circ\\) på räknaren', M('BC\\approx6{,}0\\ \\text{cm}'),
         P('Med en kortare sida når \\(BC\\) inte fram, och med en något längre sida finns det två lägen för \\(B\\).'))],
      '\\(BC\\approx6{,}0\\) cm', 'Sidan \\(BC\\) är då det kortaste avståndet från \\(C\\) till vinkelbenet.', 2,
      fig_rat(), formaga=('begrepp', 'procedur'), kg='Avrunda till en decimal.'),
    U('vilka mått som ger två trianglar', ANT,
      '<p>I fyra uppgifter är vinkeln \\(A\\), sidan \\(b\\) och sidan \\(a\\) mitt emot vinkeln \\(A\\) givna.</p>'
      '<p>Avgör vilket av fallen nedan som ger två olika trianglar.</p>',
      Alt([('\\(A=30^\\circ\\), \\(b=10\\) cm och \\(a=7\\) cm', True,
            'Höjden är \\(10\\sin30^\\circ=5\\) cm, och \\(5&lt;7&lt;10\\). Sidan \\(a\\) når strålen i två punkter.'),
           ('\\(A=30^\\circ\\), \\(b=10\\) cm och \\(a=12\\) cm', False,
            'Här är \\(a&gt;b\\). Den ena skärningspunkten hamnar bakom \\(A\\), så det blir bara en triangel.'),
           ('\\(A=30^\\circ\\), \\(b=10\\) cm och \\(a=4\\) cm', False,
            'Höjden är 5 cm, och \\(a=4\\) cm når inte fram. Det blir ingen triangel.'),
           ('\\(A=100^\\circ\\), \\(b=10\\) cm och \\(a=12\\) cm', False,
            'En triangel kan bara ha en trubbig vinkel, så \\(B\\) måste vara spetsig. Det blir en triangel.')]),
      [S('Höjden \\(h=b\\sin A\\) när \\(A=30^\\circ\\) och \\(b=10\\) cm', M('h=10\\cdot\\sin30^\\circ=5\\ \\text{cm}')),
       S('Två trianglar kräver en spetsig vinkel \\(A\\) och \\(h&lt;a&lt;b\\)',
         P('\\(a=7\\): \\(5&lt;7&lt;10\\), två trianglar. \\(a=12\\): \\(a&gt;b\\), en triangel. \\(a=4\\): \\(a&lt;h\\), ingen triangel.')),
       S('En trubbig vinkel \\(A\\) ger högst en triangel',
         P('Med \\(A=100^\\circ\\) måste \\(B\\) vara spetsig, så den trubbiga lösningen till \\(\\sin B\\) faller bort.'))],
      '\\(A=30^\\circ\\), \\(b=10\\) cm och \\(a=7\\) cm', 'Räkna ut höjden \\(h=b\\sin A\\) och jämför den med \\(a\\) och \\(b\\).', 2,
      raknare=False, formaga=('begrepp',)),
]
