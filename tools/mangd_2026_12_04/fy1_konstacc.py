"""Fy1, Rörelse med konstant acceleration (konstacc). Tio uppgifter, nio på nivå 1 och en på nivå 2 (2026-12-08).

Området hade 67 kort på nivå 1–2 men bara 5 på nivå 1, det lägsta i Fy1. Nivå 1 är här ett steg med en formel. Facit
följer `agent/FY1_KONSTACC_FACIT_2026-11-04.md`: givet och sökt på egna rader, formeln i en rubrik och en svarsrad.
Sammanhangen är en elsparkcykel som startar, ett pendeltåg, en kula i en ränna, en sten i en brunn, en boll som kastas
uppåt, en hiss, en tabell över en vagns fart, vad som händer med sträckan när tiden fördubblas (flerval), ett
flygplan som landar och en bil som bromsar från 72 km/h. g = 9,82 m/s² som i övriga Fy1.
"""
from .figurer import BLA, INK, svg, text
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'konstacc'
VARDESIFFROR = 2
KONST = 'Konstant acceleration'
STRACKA = 'Sträcka vid konstant acceleration'
FALL = 'Fritt fall och lodrät kast'
BROMS = 'Reaktions- och bromssträcka'
TIDLOS = 'Tidlösa formeln'
G = 9.82

HAST = 'Hastighetsformeln: \\(v=v_0+at\\)'
STR = 'Sträckformeln: \\(s=v_0t+\\dfrac{at^2}{2}\\)'
TIDLOSA = 'Tidlösa formeln: \\(v^2=v_0^2+2as\\)'
MEDEL = 'Sträcka med medelhastighet: \\(s=\\dfrac{v_0+v}{2}\\cdot t\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    s_brunn = G * 1.5 ** 2 / 2
    t_boll = 4.9 / G
    return [
    U('elsparkcykeln som startar', KONST,
      '<p>En elsparkcykel startar från stillastående och accelererar med 1,5 m/s² i 4,0 s.</p>'
      '<p>Vilken fart har den efter 4,0 s?</p>',
      Num(6.0, 'm/s', 0.06),
      [givet(['v_0=0', 'a=1{,}5\\ \\mathrm{m/s^2}', 't=4{,}0\\ \\mathrm s'], 'farten \\(v\\) efter 4,0 s.'),
       S(HAST, P('Starten, accelerationen och tiden är kända. Sträckan behövs inte.'),
         M('v=0+1{,}5\\cdot4{,}0=6{,}0\\ \\mathrm{m/s}'))],
      'Farten är \\(6{,}0\\ \\mathrm{m/s}\\).', 'Hur mycket ökar farten varje sekund?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('pendeltågets acceleration', KONST,
      '<p>Ett pendeltåg lämnar en station. Det ökar farten jämnt från 0 till 12 m/s på 40 s.</p>'
      '<p>Hur stor är tågets acceleration?</p>',
      Num(0.30, 'm/s²', 0.003),
      [givet(['v_0=0', 'v=12\\ \\mathrm{m/s}', 't=40\\ \\mathrm s'], 'accelerationen \\(a\\).'),
       S(HAST, P('Lös ut accelerationen: \\(a=\\dfrac{v-v_0}{t}\\).'),
         M('a=\\dfrac{12-0}{40}=0{,}30\\ \\mathrm{m/s^2}'))],
      'Accelerationen är \\(0{,}30\\ \\mathrm{m/s^2}\\).', 'Hur mycket ökar farten per sekund?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('kulan i rännan', STRACKA,
      '<p>En kula släpps i en lutande ränna och rullar nedåt med accelerationen 0,50 m/s².</p>'
      '<p>Hur långt har kulan rullat efter 4,0 s?</p>',
      Num(4.0, 'm', 0.04),
      [givet(['v_0=0', 'a=0{,}50\\ \\mathrm{m/s^2}', 't=4{,}0\\ \\mathrm s'], 'sträckan \\(s\\).'),
       S(STR, P('Kulan startar från stillastående, så den första termen blir 0.'),
         M('s=0+\\dfrac{0{,}50\\cdot4{,}0^2}{2}=4{,}0\\ \\mathrm m'))],
      'Kulan har rullat \\(4{,}0\\ \\mathrm m\\).', 'Kulan börjar från stillastående. Vilken formel ger sträckan?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('stenen i brunnen', FALL,
      '<p>Ellen släpper en sten ned i en brunn. Stenen når vattnet efter 1,5 s. Bortse från luftmotståndet.</p>'
      '<p>Hur långt ned är det till vattnet?</p>',
      Num(s_brunn, 'm', s_brunn * 0.01),
      [givet(['v_0=0', 'a=g=9{,}82\\ \\mathrm{m/s^2}', 't=1{,}5\\ \\mathrm s'], 'fallsträckan \\(s\\). Nedåt räknas positivt.'),
       S(STR, P('Stenen släpps, så \\(v_0=0\\).'),
         M('s=\\dfrac{9{,}82\\cdot1{,}5^2}{2}\\approx11\\ \\mathrm m'))],
      'Det är ungefär \\(11\\ \\mathrm m\\) ned till vattnet.', 'Stenen faller fritt från stillastående.', 1,
      None, formaga=('procedur',)),
    U('bollen som kastas uppåt', FALL,
      '<p>Moa kastar en boll rakt uppåt med farten 4,9 m/s. Bortse från luftmotståndet.</p>'
      '<p>Hur lång tid tar det innan bollen är i sin högsta punkt?</p>',
      Num(t_boll, 's', t_boll * 0.01),
      [givet(['v_0=4{,}9\\ \\mathrm{m/s}', 'v=0\\ \\text{(högsta punkten)}', 'a=-9{,}82\\ \\mathrm{m/s^2}'],
             'tiden \\(t\\). Uppåt räknas positivt.'),
       S(HAST, P('I högsta punkten är farten 0. Lös ut tiden: \\(t=\\dfrac{v-v_0}{a}\\).'),
         M('t=\\dfrac{0-4{,}9}{-9{,}82}\\approx0{,}50\\ \\mathrm s'))],
      'Det tar ungefär \\(0{,}50\\ \\mathrm s\\).', 'Vilken fart har bollen i den högsta punkten?', 1,
      None, formaga=('procedur',)),
    U('hissen som startar', TIDLOS,
      '<p>En hiss startar från stillastående och accelererar med 0,80 m/s² tills farten är 2,0 m/s.</p>'
      '<p>Hur lång sträcka åker hissen medan den accelererar?</p>',
      Num(2.5, 'm', 0.025),
      [givet(['v_0=0', 'v=2{,}0\\ \\mathrm{m/s}', 'a=0{,}80\\ \\mathrm{m/s^2}'], 'sträckan \\(s\\).'),
       S(TIDLOSA, P('Tiden är inte känd, så den tidlösa formeln passar. Lös ut sträckan: \\(s=\\dfrac{v^2-v_0^2}{2a}\\).'),
         M('s=\\dfrac{2{,}0^2-0}{2\\cdot0{,}80}=2{,}5\\ \\mathrm m'))],
      'Hissen åker \\(2{,}5\\ \\mathrm m\\).', 'Vilken storhet är inte given? Välj formeln utan den.', 1,
      None, formaga=('procedur',)),
    U('vagnens fart i en tabell', KONST,
      '<p>En vagn rullar nedför en ramp. Tabellen visar vagnens fart varje sekund.</p>'
      + tabell(['t (s)', 'v (m/s)'], [['0', '0'], ['1,0', '0,40'], ['2,0', '0,80'], ['3,0', '1,20']])
      + '<p>Hur stor är vagnens acceleration?</p>',
      Num(0.40, 'm/s²', 0.004),
      [givet(['v_0=0\\ \\text{vid}\\ t=0', 'v=1{,}20\\ \\mathrm{m/s}\\ \\text{vid}\\ t=3{,}0\\ \\mathrm s'], 'accelerationen \\(a\\).'),
       S(HAST, P('Farten ökar lika mycket, 0,40 m/s, varje sekund. Lös ut \\(a=\\dfrac{v-v_0}{t}\\).'),
         M('a=\\dfrac{1{,}20-0}{3{,}0}=0{,}40\\ \\mathrm{m/s^2}'))],
      'Accelerationen är \\(0{,}40\\ \\mathrm{m/s^2}\\).', 'Hur mycket ökar farten mellan två rader i tabellen?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('dubbelt så lång tid', STRACKA,
      '<p>En bil startar från stillastående med konstant acceleration. Accelerationen är densamma hela tiden.</p>'
      '<p>Hur lång är sträckan som bilen har kört efter 10 s, jämfört med sträckan efter 5 s?</p>',
      Alt([('Fyra gånger så lång', True, 'Sträckan är proportionell mot tiden i kvadrat.'),
           ('Dubbelt så lång', False, 'Det gäller vid konstant fart. Här ökar farten hela tiden.'),
           ('Lika lång', False, 'Bilen kör vidare, så sträckan blir längre.'),
           ('Åtta gånger så lång', False, 'Sträckan är proportionell mot \\(t^2\\), inte mot \\(t^3\\).')]),
      [S(STR, P('Bilen startar från stillastående, så \\(s=\\dfrac{at^2}{2}\\).')),
       S('Dubbel tid', P('Om tiden fördubblas blir \\(t^2\\) fyra gånger så stort.'),
         M('\\dfrac{a\\cdot10^2}{2}=4\\cdot\\dfrac{a\\cdot5^2}{2}'))],
      'Efter 10 s har bilen kört fyra gånger så långt som efter 5 s.', 'Hur beror sträckan på tiden när bilen startar från stillastående?', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('flygplanet som landar', BROMS,
      '<p>Ett flygplan sätter ned hjulen på landningsbanan med farten 70 m/s. Det bromsar jämnt och står stilla efter 35 s.</p>'
      '<p>Hur lång är bromssträckan?</p>',
      Num(1225, 'm', 12.25),
      [givet(['v_0=70\\ \\mathrm{m/s}', 'v=0', 't=35\\ \\mathrm s'], 'bromssträckan \\(s\\).'),
       S(MEDEL, P('Accelerationen är inte given, men start- och slutfart och tiden är kända.'),
         M('s=\\dfrac{70+0}{2}\\cdot35=1\\,225\\ \\mathrm m'))],
      'Bromssträckan är \\(1\\,225\\ \\mathrm m\\), ungefär 1,2 km.', 'Vilken är medelfarten under inbromsningen?', 1,
      None, formaga=('procedur',)),
    U('bromssträcka från 72 km/h', BROMS,
      '<p>En bil kör i 72 km/h och bromsar till stillastående. Retardationen är 6,0 m/s².</p>'
      '<p>Hur lång är bromssträckan?</p>',
      Num(20 ** 2 / 12, 'm', 20 ** 2 / 12 * 0.01),
      [givet(['v_0=72\\ \\mathrm{km/h}=\\dfrac{72}{3{,}6}\\ \\mathrm{m/s}=20\\ \\mathrm{m/s}', 'v=0',
              'a=-6{,}0\\ \\mathrm{m/s^2}'], 'bromssträckan \\(s\\). Färdriktningen räknas positiv.'),
       S(TIDLOSA, P('Tiden är inte känd. Lös ut sträckan: \\(s=\\dfrac{v^2-v_0^2}{2a}\\).'),
         M('s=\\dfrac{0-20^2}{2\\cdot(-6{,}0)}\\approx33\\ \\mathrm m'))],
      'Bromssträckan är ungefär \\(33\\ \\mathrm m\\).', 'Gör först om farten till m/s.', 2,
      None, formaga=('procedur',)),
    ]


UPPG = uppgifter()
