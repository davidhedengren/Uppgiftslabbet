"""Fy1, Blandat – energi och rörelsemängd (blandat_energi), andra omgången. Tio uppgifter, sex på nivå 1 och fyra på
nivå 2 (2026-12-08). Första omgången är `fy1_blandat_energi.py` (5.818–5.827).

Området hade 32 kort på nivå 1–2 och var det tunnaste i Fy1. Här finns stavhopparens energiomvandlingar, storheter och
enheter i en tabell, elcykelns batteri i megajoule, effekten ur ett E–t-diagram, krockkudden, tyngdkraftens arbete på en
bok som faller, arbetet när man bär en väska, bromssträckan vid dubbel fart, en pump och en skidlift (figur).
g = 9,82 m/s² som i övriga Fy1.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 5, None, 'blandat_energi'
VARDESIFFROR = 2
FAM = 'Blandat – energi och rörelsemängd'
OMV = 'Enhetsomvandling'
G = 9.82
GRA = '#4a5b6a'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ figurer
def fig_et():
    def extra(X, Y):
        return text(X(27), Y(0) + 38, 't (s)', 14, 'end') + text(X(0) + 8, Y(800) - 10, 'E (J)', 14, 'start')
    return morkt(graf(420, 280, 0, 27, 0, 800, [(lambda t: 30 * t if t <= 25 else None, BLA)],
                      [(v, str(v)) for v in (5, 10, 15, 20, 25)], [(v, str(v)) for v in (150, 300, 450, 600, 750)],
                      xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Energin som en motor omvandlar som funktion av tiden. Grafen är en rät linje från origo till '
                              '750 J vid 25 s.'))


def fig_skidlift():
    A, B = (40, 200), (380, 70)
    ut = f'<path d="M{A[0]} {A[1]} L{B[0]} {B[1]} L{B[0]} {A[1]} Z" fill="#eef4fc" stroke="{GRA}" stroke-width="1.6"/>'
    ut += f'<circle cx="150" cy="{A[1] - (150 - A[0]) * 130 / 340 - 10:.1f}" r="7" fill="{ROD}"/>'
    ut += text(200, 118, '300 m', 15, 'middle', INK, True)
    ut += (linje((B[0] + 18, B[1]), (B[0] + 18, A[1]), GRA, 1.2) + linje((B[0] + 13, B[1]), (B[0] + 23, B[1]), GRA, 1.2)
           + linje((B[0] + 13, A[1]), (B[0] + 23, A[1]), GRA, 1.2) + text(B[0] + 26, 140, '60 m', 15, 'start', INK, True))
    return svg(450, 220, 'En backe ritad som en triangel. Längs backen är det 300 m, och höjdskillnaden är 60 m. En '
                         'skidåkare dras upp längs backen.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    w_bok = 1.2 * G * 0.80
    p_pump = 120 * G * 8.0 / 60
    p_lift = 75 * G * 60 / 150
    return [
    U('stavhopparens energi', FAM,
      '<p>En stavhoppare springer mot ribban, sätter ned staven och böjer den. Staven rätar sedan ut sig och lyfter '
      'hopparen över ribban.</p><p>Vilken ordning visar hur energin omvandlas?</p>',
      Alt([('rörelseenergi → elastisk energi i staven → lägesenergi', True,
            'Farten från ansatsen böjer staven, och när staven rätar ut sig lyfts hopparen.'),
           ('lägesenergi → elastisk energi i staven → rörelseenergi', False, 'Hopparen börjar på marken med låg lägesenergi.'),
           ('elastisk energi i staven → rörelseenergi → lägesenergi', False, 'Staven har ingen energi innan den böjs.'),
           ('rörelseenergi → lägesenergi → elastisk energi i staven', False,
            'Staven böjs innan hopparen kommer upp. Det är den som lyfter hopparen.')]),
      [S('Ansatsen', P('Hopparen springer och får rörelseenergi.')),
       S('Staven böjs och rätar ut sig', P('När staven böjs blir rörelseenergin elastisk energi i staven. När staven rätar '
         'ut sig blir den elastiska energin lägesenergi, och hopparen kommer högt upp.'))],
      'Rörelseenergi blir elastisk energi i staven och sedan lägesenergi.', 'Vad har hopparen mest av precis före hoppet?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('storheter och enheter', FAM,
      '<p>Tabellen visar fyra storheter och deras enheter. En enhet saknas.</p>'
      + tabell(['Storhet', 'Enhet'], [['arbete', 'J'], ['effekt', 'W'], ['kraft', 'N'], ['rörelsemängd', '?']])
      + '<p>Vilken enhet har rörelsemängd?</p>',
      Alt([('kg·m/s', True, 'Rörelsemängd är massa gånger hastighet.'),
           ('J', False, 'Joule är enheten för energi och arbete.'),
           ('W', False, 'Watt är enheten för effekt, energi per sekund.'),
           ('kg·m/s²', False, 'kg·m/s² är samma sak som newton, alltså enheten för kraft.')]),
      [S('Rörelsemängd: \\(p=mv\\)', P('Enheten blir massans enhet gånger hastighetens enhet.'), M('[p]=\\text{kg}\\cdot\\text{m/s}')),
       S('Samma enhet som impuls', P('Impuls mäts i N·s. Eftersom \\(1\\ \\text{N}=1\\ \\text{kg}\\cdot\\text{m/s}^2\\) är N·s samma '
         'enhet som kg·m/s.'))],
      'Rörelsemängd har enheten kg·m/s.', 'Hur räknar man ut rörelsemängd?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('elcykelns batteri', OMV,
      '<p>Batteriet i en elcykel lagrar 500 Wh när det är fulladdat.</p><p>Hur många megajoule är det?</p>',
      Num(500 * 3600 / 1e6, 'MJ', 0.018),
      [givet('\\(E=500\\) Wh. Sökt: energin i MJ.'),
       S('Omvandling: \\(1\\ \\text{Wh}=3\\,600\\ \\text{J}\\)', P('En wattimme är 1 W under 3 600 s.'),
         M('E=500\\cdot3\\,600\\ \\text{J}=1\\,800\\,000\\ \\text{J}'), M('E=1{,}8\\ \\text{MJ}'))],
      'Batteriet lagrar 1,8 MJ.', 'Hur många sekunder är en timme?', 1,
      None, formaga=('procedur',)),
    U('effekten ur ett E–t-diagram', FAM,
      '<p>Diagrammet visar hur mycket energi en elmotor har omvandlat efter olika lång tid.</p>{FIG}'
      '<p>Hur stor är motorns effekt?</p>',
      Num(30, 'W', 0.3),
      [S('Effekt: \\(P=\\dfrac{E}{t}\\)', P('Effekten är energin per sekund, alltså lutningen på grafen.')),
       S('Läs av en punkt', P('Vid \\(t=25\\) s är \\(E=750\\) J.'),
         M('P=\\dfrac{750\\ \\text{J}}{25\\ \\text{s}}=30\\ \\text{W}'))],
      'Motorns effekt är 30 W.', 'Hur mycket energi omvandlas varje sekund?', 1,
      fig_et(), formaga=('procedur',)),
    U('krockkudden', FAM,
      '<p>Vid en krock bromsas föraren av krockkudden i stället för av ratten. Föraren har samma fart före krocken i båda '
      'fallen och stannar helt.</p><p>Vad blir mindre med krockkudden?</p>',
      Alt([('Kraften på föraren, eftersom inbromsningen tar längre tid', True,
            'Impulsen är densamma, men den fördelas på en längre tid.'),
           ('Förarens ändring av rörelsemängd', False, 'Föraren stannar i båda fallen, så ändringen är densamma.'),
           ('Impulsen på föraren', False, 'Impulsen är lika med ändringen av rörelsemängd och är densamma.'),
           ('Förarens rörelseenergi före krocken', False, 'Farten före krocken är densamma, så rörelseenergin är densamma.')]),
      [S('Impuls: \\(F\\cdot\\Delta t=\\Delta p\\)', P('Föraren stannar i båda fallen, så ändringen av rörelsemängd \\(\\Delta p\\) '
         'är densamma.')),
       S('Längre tid ger mindre kraft', P('Krockkudden trycks ihop och gör att inbromsningen tar längre tid. När \\(\\Delta t\\) '
         'blir större blir \\(F\\) mindre.'))],
      'Kraften på föraren blir mindre, eftersom inbromsningen tar längre tid.', 'Vad är samma i båda fallen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('tyngdkraftens arbete på en bok', FAM,
      '<p>En bok med massan 1,2 kg faller ned från ett bord som är 0,80 m högt.</p>'
      '<p>Hur stort arbete uträttar tyngdkraften på boken?</p>',
      Num(w_bok, 'J', w_bok * 0.01),
      [givet('\\(m=1{,}2\\) kg, \\(h=0{,}80\\) m, \\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: tyngdkraftens arbete \\(W\\).'),
       S('Arbete: \\(W=F\\cdot s\\)', P('Tyngdkraften \\(mg\\) verkar nedåt, och boken rör sig 0,80 m nedåt.'),
         M('W=mg\\cdot h=1{,}2\\cdot9{,}82\\cdot0{,}80\\ \\text{J}'), M('W\\approx9{,}4\\ \\text{J}')),
       S('Vart tar energin vägen?', P('Arbetet blir rörelseenergi. Boken når golvet med rörelseenergin 9,4 J.'))],
      'Tyngdkraften uträttar arbetet 9,4 J.', 'Hur stor är tyngdkraften, och hur långt verkar den?', 1,
      None, formaga=('procedur',)),
    U('arbetet när man bär en väska', FAM,
      '<p>Eva bär en väska med massan 8,0 kg 20 m bort längs en plan korridor. Hon går med jämn fart och håller väskan på '
      'samma höjd hela tiden.</p><p>Hur stort arbete uträttar Eva på väskan?</p>',
      Alt([('0 J', True, 'Kraften från handen är riktad uppåt, men väskan rör sig horisontellt.'),
           ('\\(8{,}0\\cdot9{,}82\\cdot20\\ \\text{J}\\approx1{,}6\\ \\text{kJ}\\)', False,
            'Kraften och rörelsen är vinkelräta mot varandra, så kraften uträttar inget arbete.'),
           ('\\(8{,}0\\cdot20\\ \\text{J}=160\\ \\text{J}\\)', False, 'Massan gånger sträckan är inget arbete.'),
           ('Det går inte att avgöra utan att veta hur lång tid det tar', False,
            'Arbetet beror på kraft och sträcka i kraftens riktning, inte på tiden.')]),
      [S('Arbete: \\(W=F\\cdot s\\) i kraftens riktning', P('Bara den del av rörelsen som är i kraftens riktning räknas.')),
       S('Kraften är vinkelrät mot rörelsen', P('Eva håller upp väskan med en kraft rakt uppåt. Väskan flyttas horisontellt '
         'och varken höjs eller får större fart. Varken lägesenergin eller rörelseenergin ändras, så arbetet är 0 J.'))],
      'Eva uträttar inget arbete på väskan, 0 J.', 'Åt vilket håll är kraften från handen riktad?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('bromssträckan vid dubbel fart', FAM,
      '<p>En bil som kör i 50 km/h har bromssträckan 14 m. Bromskraften är lika stor i båda fallen.</p>'
      '<p>Hur lång blir bromssträckan om bilen kör i 100 km/h?</p>',
      Num(56, 'm', 0.56),
      [S('Bromsarbetet tar bort rörelseenergin', M('F\\cdot s=\\dfrac{mv^2}{2}'),
         P('Med samma bromskraft \\(F\\) är bromssträckan proportionell mot \\(v^2\\).')),
       S('Dubbel fart', P('När farten fördubblas blir \\(v^2\\) fyra gånger så stort, och då blir bromssträckan fyra gånger '
         'så lång.'), M('s=4\\cdot14\\ \\text{m}=56\\ \\text{m}'))],
      'Bromssträckan blir 56 m.', 'Hur ändras rörelseenergin när farten fördubblas?', 2,
      None, formaga=('procedur', 'resonemang')),
    U('pumpen som lyfter vatten', FAM,
      '<p>En pump lyfter 120 kg vatten varje minut från en brunn upp till ett förråd 8,0 m högre upp.</p>'
      '<p>Hur stor effekt behövs för att lyfta vattnet?</p>',
      Num(p_pump, 'W', p_pump * 0.01),
      [givet('\\(m=120\\) kg på \\(t=60\\) s, \\(h=8{,}0\\) m, \\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: effekten \\(P\\).'),
       S('Lägesenergi: \\(E=mgh\\)', M('E=120\\cdot9{,}82\\cdot8{,}0\\ \\text{J}\\approx9\\,430\\ \\text{J}')),
       S('Effekt: \\(P=\\dfrac{E}{t}\\)', M('P=\\dfrac{9\\,430\\ \\text{J}}{60\\ \\text{s}}\\approx157\\ \\text{W}'))],
      'Det behövs ungefär 157 W.', 'Hur mycket lägesenergi får vattnet på en minut?', 2,
      None, formaga=('procedur',)),
    U('skidliften', FAM,
      '<p>En skidlift drar en skidåkare som väger 75 kg uppför backen i figuren. Det tar 2,5 minuter.</p>{FIG}'
      '<p>Hur stor effekt går åt till att öka skidåkarens lägesenergi?</p>',
      Num(p_lift, 'W', p_lift * 0.01),
      [givet('\\(m=75\\) kg, höjdskillnad \\(h=60\\) m, \\(t=2{,}5\\ \\text{min}=150\\) s. Sökt: effekten \\(P\\).'),
       S('Lägesenergi: \\(E=mgh\\)', P('Det är höjdskillnaden som räknas, inte sträckan längs backen.'),
         M('E=75\\cdot9{,}82\\cdot60\\ \\text{J}\\approx44\\,200\\ \\text{J}')),
       S('Effekt: \\(P=\\dfrac{E}{t}\\)', M('P=\\dfrac{44\\,200\\ \\text{J}}{150\\ \\text{s}}\\approx295\\ \\text{W}'))],
      'Det går åt ungefär 295 W.', 'Vilken av sträckorna i figuren avgör lägesenergin?', 2,
      fig_skidlift(), formaga=('procedur',)),
    ]


UPPG = uppgifter()
