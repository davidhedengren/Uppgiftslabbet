"""Fy1, Newtons första lag och kraftjämvikt (newton1), andra omgången. Tio uppgifter, sex på nivå 1 och fyra på nivå 2
(2026-12-08). Första omgången är `fy1_newton1.py`.

Området hade 53 kort på nivå 1–2 men bara 16 på nivå 1. Här finns en heliumballong i ett snöre (figur), en kälke med
fyra krafter (figur), en rymdsond med avstängda motorer, en buss som bromsar, en cyklist med två motståndskrafter, en
tabell över krafter på fyra föremål, en gatlykta i två snedställda vajrar (figur), en låda som dras med ett snett rep
(figur), en varmluftsballong som sjunker och en bil som drar två släpvagnar (figur).
g = 9,82 m/s² som i övriga Fy1.
"""
import math

from .figurer import BLA, GRON, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, pil
from .hjalp import Alt, Flera, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'newton1'
VARDESIFFROR = 2
RES = 'Kraftresultant och kraftjämvikt'
SNORE = 'Snörkrafter och jämvikt'
G = 9.82
GRA = '#4a5b6a'
NB = '\u00a0'

LYKTA = 4.0 * G / (2 * math.cos(math.radians(60)))
FRIKTION = 80 * math.cos(math.radians(30))
LUFT = 950 * G - 9000

JAMVIKT = 'Newtons första lag: jämvikt när \\(F_{\\text{res}}=0\\)'


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ figurer
def fig_ballong():
    ut = (f'<ellipse cx="180" cy="80" rx="42" ry="50" fill="#f6c3cf" stroke="{ROD}" stroke-width="2"/>'
          + f'<path d="M180 130 l-6 10 h12 z" fill="{ROD}"/>'
          + linje((180, 140), (180, 230), GRA, 1.6) + linje((150, 230), (210, 230), INK, 3)
          + pil((250, 90), (250, 30), BLA) + text(262, 60, 'lyftkraft 0,30 N', 14, 'start', BLA, True)
          + pil((250, 110), (250, 150), ROD) + text(262, 136, 'tyngd 0,12 N', 14, 'start', ROD, True)
          + text(166, 190, 'snöre', 13, 'end', GRA))
    return svg(420, 245, 'En heliumballong hålls fast med ett snöre i marken och svävar stilla. Lyftkraften är 0,30 newton '
                         'uppåt och tyngdkraften 0,12 newton nedåt.', ut)


def fig_kalke():
    x, y = 210, 120
    ut = (linje((40, 160), (400, 160), GRA, 2)
          + f'<rect x="{x - 50}" y="{y - 22}" width="100" height="30" rx="6" fill="#d9a441" stroke="{INK}" stroke-width="1.8"/>'
          + f'<path d="M{x - 56} 152 H{x + 50} Q{x + 66} 152 {x + 70} 138" fill="none" stroke="{INK}" stroke-width="3"/>'
          + linje((x - 30, y + 8), (x - 30, 152), INK, 2) + linje((x + 30, y + 8), (x + 30, 152), INK, 2)
          + pil((x + 50, y - 7), (x + 150, y - 7), BLA) + text(x + 100, y - 18, '50 N', 15, 'middle', BLA, True)
          + pil((x - 50, y - 7), (x - 110, y - 7), ROD) + text(x - 80, y - 18, '30 N', 15, 'middle', ROD, True)
          + pil((x, y - 22), (x, y - 92), GRON) + text(x + 10, y - 70, '400 N', 15, 'start', GRON, True)
          + pil((x + 12, 160), (x + 12, 214), INK) + text(x + 22, 206, '400 N', 15, 'start', INK, True))
    return svg(440, 230, 'En kälke på plan snö. Fyra krafter verkar: 50 newton åt höger, 30 newton åt vänster, 400 newton '
                         'uppåt och 400 newton nedåt.', ut)


def fig_lykta():
    A, B, L = (43, 40), (397, 40), (220, round(40 + 177 / math.tan(math.radians(60)), 1))
    ut = (linje((40, 30), (40, 200), GRA, 6) + linje((400, 30), (400, 200), GRA, 6)
          + linje(A, L, INK, 2) + linje(B, L, INK, 2)
          + f'<path d="M{L[0] - 44 * math.sin(math.radians(60)):.1f} {L[1] - 44 * math.cos(math.radians(60)):.1f} A 44 44 0 0 1 {L[0] + 44 * math.sin(math.radians(60)):.1f} {L[1] - 44 * math.cos(math.radians(60)):.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
          + text(L[0], L[1] - 52, '120°', 13, 'middle', INK, True)
          + linje(L, (L[0], L[1] + 10), INK, 2)
          + f'<path d="M{L[0] - 14} {L[1] + 10} h28 l-6 30 h-16 z" fill="#f6d77a" stroke="{INK}" stroke-width="1.8"/>'
          + text(L[0] + 26, L[1] + 32, '4,0 kg', 14, 'start', INK, True))
    return svg(440, 210, 'En gatlykta med massan 4,0 kilogram hänger mitt över en gata i två vajrar fästa i husväggar på '
                         'var sida. Vinkeln mellan vajrarna är 120 grader.', ut)


def fig_snett():
    x, y = 150, 140
    v = math.radians(30)
    q = (x + 50 + 150 * math.cos(v), y - 20 - 150 * math.sin(v))
    ut = (linje((30, y + 20), (420, y + 20), GRA, 2)
          + f'<rect x="{x - 50}" y="{y - 30}" width="100" height="50" fill="#e3d1b0" stroke="{INK}" stroke-width="1.8"/>'
          + pil((x + 50, y - 20), q, BLA) + text(q[0] + 6, q[1] + 18, '80 N', 15, 'start', BLA, True)
          + linje((x + 50, y - 20), (x + 170, y - 20), GRA, 1, '4 4')
          + f'<path d="M{x + 110} {y - 20} A 60 60 0 0 0 {x + 50 + 60 * math.cos(v):.1f} {y - 20 - 60 * math.sin(v):.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
          + text(x + 124, y - 30, '30°', 13, 'start', INK, True)
          + pil((60, 70), (110, 70), ROD) + text(85, 60, 'konstant fart', 13, 'middle', ROD, True))
    return svg(440, 180, 'En låda dras åt höger längs ett plant golv med ett rep. Repet bildar vinkeln 30 grader med golvet '
                         'och dragkraften är 80 newton.', ut)


def fig_slap():
    def vagn(x, w, namn, farg):
        return (f'<rect x="{x}" y="70" width="{w}" height="40" rx="5" fill="#f3f6fa" stroke="{farg}" stroke-width="2.2"/>'
                f'<circle cx="{x + 18}" cy="114" r="7" fill="{INK}"/><circle cx="{x + w - 18}" cy="114" r="7" fill="{INK}"/>'
                + text(x + w / 2, 96, namn, 14, 'middle', farg, True))
    ut = (linje((20, 121), (450, 121), GRA, 2) + vagn(30, 90, 'släp 2', GRA) + linje((120, 95), (150, 95), INK, 3)
          + vagn(150, 90, 'släp 1', GRA) + linje((240, 95), (270, 95), INK, 3) + vagn(270, 130, 'bil', BLA)
          + text(135, 84, 'B', 14, 'middle', ROD, True) + text(255, 84, 'A', 14, 'middle', ROD, True)
          + pil((300, 40), (380, 40), BLA) + text(340, 30, 'konstant fart', 13, 'middle', BLA, True)
          + text(75, 146, f'motstånd 300{NB}N', 13, 'middle', INK) + text(195, 146, f'motstånd 400{NB}N', 13, 'middle', INK))
    return svg(470, 160, 'En bil drar två släpvagnar åt höger med konstant fart. Kopplingen A sitter mellan bilen och släp 1 '
                         'och kopplingen B mellan släp 1 och släp 2. Motståndet är 400 newton på släp 1 och 300 newton på '
                         'släp 2.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    return [
    U('heliumballongen i ett snöre', SNORE,
      '<p>En heliumballong är fastknuten i ett snöre och svävar stilla.</p>{FIG}'
      '<p>Hur stor kraft drar snöret i ballongen med?</p>',
      Num(0.18, 'N', 0.0018),
      [givet('Lyftkraft 0,30 N uppåt, tyngdkraft 0,12 N nedåt, ballongen är i vila. Sökt: kraften \\(F_s\\) från snöret.'),
       S(JAMVIKT, P('Snöret kan bara dra, så dess kraft är riktad nedåt mot marken. Krafterna uppåt och nedåt är lika stora.'),
         M('0{,}30\\ \\text{N}=0{,}12\\ \\text{N}+F_s')),
       S('Lös ut snörkraften', M('F_s=0{,}30\\ \\text{N}-0{,}12\\ \\text{N}=0{,}18\\ \\text{N}'))],
      'Snöret drar i ballongen med kraften 0,18 N.', 'Åt vilket håll drar snöret i ballongen?', 1,
      fig_ballong(), raknare=False, formaga=('procedur', 'modellering')),
    U('kälken med fyra krafter', RES,
      '<p>Figuren visar alla krafter som verkar på en kälke.</p>{FIG}<p>Hur stor är den resulterande kraften på kälken?</p>',
      Num(20, 'N', 0.2),
      [S('Lodrätt', P('Krafterna uppåt och nedåt är lika stora, 400 N, och tar ut varandra.')),
       S('Vågrätt, resultant längs en linje: \\(F_{\\text{res}}=F_1-F_2\\)', M('F_{\\text{res}}=50\\ \\text{N}-30\\ \\text{N}=20\\ \\text{N}'),
         P('Resultanten är riktad åt höger, åt samma håll som den största kraften.'))],
      'Den resulterande kraften är 20 N, riktad åt höger.', 'Vilka av krafterna tar ut varandra?', 1,
      fig_kalke(), raknare=False, formaga=('procedur',)),
    U('rymdsonden med avstängda motorer', RES,
      '<p>En rymdsond är så långt ute i rymden att inga krafter verkar på den. Motorerna stängs av när sonden har farten '
      '15 km/s.</p><p>Vad händer med sondens fart efter att motorerna har stängts av?</p>',
      Alt([('Farten är 15 km/s hela tiden', True, 'Utan resulterande kraft ändras inte hastigheten.'),
           ('Farten minskar långsamt tills sonden stannar', False, 'Det finns ingen kraft som bromsar sonden.'),
           ('Sonden stannar direkt', False, 'Motorn behövs bara för att ändra farten, inte för att behålla den.'),
           ('Farten ökar, eftersom inget bromsar', False, 'För att farten ska öka behövs en kraft framåt.')]),
      [S(JAMVIKT, P('Ett föremål som inte påverkas av någon resulterande kraft står still eller rör sig rakt fram med '
         'konstant fart.')),
       S('Sonden behåller sin fart', P('När motorerna stängs av finns ingen kraft alls på sonden. Den fortsätter rakt '
         'fram med farten 15 km/s.'))],
      'Sonden fortsätter rakt fram med farten 15 km/s.', 'Behövs det en kraft för att något ska fortsätta röra sig?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('passageraren när bussen bromsar', RES,
      '<p>Elias står i en buss och håller inte i sig. Bussen bromsar plötsligt, och Elias faller framåt.</p>'
      '<p>Vilken förklaring stämmer?</p>',
      Alt([('Elias fortsätter framåt med samma fart medan bussen saktar in', True,
            'Ingen kraft bromsar Elias lika mycket som bussen, så Elias fortsätter framåt.'),
           ('En kraft framåt trycker Elias mot bussens främre del', False,
            'Ingen kraft drar Elias framåt. Det är bussen som bromsas.'),
           ('Elias tyngdkraft vrids framåt när bussen bromsar', False, 'Tyngdkraften är alltid riktad nedåt.'),
           ('Luften i bussen skjuter Elias framåt', False, 'Luften rör sig med bussen och ger ingen sådan kraft.')]),
      [S(JAMVIKT, P('Ett föremål behåller sin fart och riktning så länge den resulterande kraften på det är noll.')),
       S('Bussen bromsas, men inte Elias', P('Bromskraften verkar på bussen. Friktionen från golvet på fötterna är för '
         'liten för att bromsa Elias lika snabbt, så Elias fortsätter framåt i förhållande till bussen.'))],
      'Elias fortsätter framåt med sin fart medan bussen saktar in.', 'Vilken kraft bromsar Elias?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('cyklisten med två motståndskrafter', RES,
      f'<p>Saga cyklar med konstant fart på en rak och plan väg. Luftmotståndet är 25{NB}N och rullmotståndet är '
      f'8{NB}N.</p><p>Hur stor är den framåtriktade kraften på cykeln?</p>',
      Num(33, 'N', 0.33),
      [givet('Konstant fart på rak väg. Luftmotstånd 25 N och rullmotstånd 8 N, båda bakåt. Sökt: kraften framåt.'),
       S(JAMVIKT, P('Konstant fart betyder att krafterna framåt och bakåt är lika stora.'),
         M('F_{\\text{framåt}}=25\\ \\text{N}+8\\ \\text{N}=33\\ \\text{N}'))],
      'Den framåtriktade kraften är 33 N.', 'Vad betyder konstant fart för krafterna framåt och bakåt?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('vilka föremål är i jämvikt', RES,
      '<p>Tabellen visar alla krafter som verkar på fyra föremål.</p>'
      + tabell(['Föremål', 'Krafter'], [['bil', '2,0 kN framåt, 2,0 kN bakåt, 12 kN uppåt, 12 kN nedåt'],
                                        ['raket', '40 kN uppåt, 30 kN nedåt'],
                                        ['segelbåt', '600 N framåt, 600 N bakåt'],
                                        ['fotboll', '4,4 N nedåt']])
      + '<p>Vilka av föremålen kan röra sig med konstant hastighet?</p>',
      Alt([('Bilen och segelbåten', True, 'Bara för dem tar krafterna ut varandra, så att den resulterande kraften är noll.'),
           ('Bara raketen', False, 'Raketen har en resulterande kraft på 10 kN uppåt, så dess fart ändras.'),
           ('Raketen och fotbollen', False, 'Båda har en resulterande kraft som inte är noll.'),
           ('Alla fyra', False, 'Raketen och fotbollen påverkas av en resulterande kraft och ändrar sin hastighet.')]),
      [S(JAMVIKT, P('Konstant hastighet kräver att krafterna tar ut varandra i alla riktningar.')),
       S('Gå igenom tabellen', P('Bil: 2,0 − 2,0 = 0 framåt och 12 − 12 = 0 uppåt. Raket: 40 − 30 = 10 kN uppåt. '
         'Segelbåt: 600 − 600 = 0. Fotboll: 4,4 N nedåt.'),
         P('Bara bilen och segelbåten har den resulterande kraften noll.'))],
      'Bilen och segelbåten kan röra sig med konstant hastighet.', 'Räkna ut den resulterande kraften för varje föremål.', 1,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('gatlyktan i två vajrar', SNORE,
      '<p>En gatlykta hänger stilla mitt över en gata i två vajrar.</p>{FIG}<p>Hur stor kraft drar varje vajer med?</p>',
      Num(LYKTA, 'N', LYKTA * 0.01),
      [givet('\\(m=4{,}0\\) kg, vinkeln mellan vajrarna är \\(120^\\circ\\), \\(g=9{,}82\\ \\text{m/s}^2\\). '
             'Sökt: kraften \\(F\\) i en vajer.'),
       S('Vinkeln mot lodlinjen', P('Lyktan hänger mitt emellan, så lodlinjen delar vinkeln mellan vajrarna mitt itu. '
         'Varje vajer bildar \\(60^\\circ\\) med lodlinjen.'), M('\\dfrac{120^\\circ}{2}=60^\\circ')),
       S('Tyngdkraft: \\(F_g=mg\\)', M('F_g=4{,}0\\cdot9{,}82\\ \\text{N}\\approx39{,}3\\ \\text{N}')),
       S('Lodrät jämvikt: \\(2F\\cos60^\\circ=mg\\)', P('Vajrarna drar lika mycket. Bara den lodräta delen av varje '
         'vajerkraft bär lyktan, och de vågräta delarna tar ut varandra.'),
         M('F=\\dfrac{mg}{2\\cos60^\\circ}=\\dfrac{39{,}3\\ \\text{N}}{2\\cdot0{,}50}\\approx39\\ \\text{N}')),
       S('Rimligt?', P('Vajrarna lutar mycket, så varje vajer måste dra lika hårt som hela lyktans tyngd.'))],
      'Varje vajer drar med ungefär 39 N.', 'Hur stor del av vajerkraften är riktad uppåt?', 2,
      fig_lykta(), formaga=('procedur', 'modellering')),
    U('lådan som dras med ett snett rep', RES,
      '<p>Noah drar en låda med konstant fart längs ett plant golv. Repet lutar uppåt.</p>{FIG}'
      '<p>Hur stor är friktionskraften på lådan?</p>',
      Num(FRIKTION, 'N', FRIKTION * 0.01),
      [givet('Dragkraft \\(F=80\\) N, vinkeln mot golvet är \\(30^\\circ\\), konstant fart. Sökt: friktionskraften \\(F_f\\).'),
       S('Dela upp dragkraften: \\(F_x=F\\cos30^\\circ\\)', P('Bara den vågräta delen av dragkraften drar lådan framåt.'),
         M('F_x=80\\cdot\\cos30^\\circ\\ \\text{N}\\approx69\\ \\text{N}')),
       S(JAMVIKT, P('Konstant fart betyder att friktionen är lika stor som den vågräta delen av dragkraften.'),
         M('F_f=F_x\\approx69\\ \\text{N}'))],
      'Friktionskraften är ungefär 69 N.', 'Hur stor del av dragkraften är riktad längs golvet?', 2,
      fig_snett(), formaga=('procedur', 'modellering')),
    U('varmluftsballongen som sjunker', RES,
      f'<p>En varmluftsballong med korg och passagerare har massan 950{NB}kg. Lyftkraften från luften är 9,0{NB}kN. '
      'Ballongen sjunker med konstant fart.</p><p>Hur stort är luftmotståndet på ballongen?</p>',
      Num(LUFT, 'N', LUFT * 0.01),
      [givet('\\(m=950\\) kg, lyftkraft 9 000 N uppåt, konstant fart nedåt, \\(g=9{,}82\\ \\text{m/s}^2\\). '
             'Sökt: luftmotståndet \\(F_L\\).'),
       S('Tyngdkraft: \\(F_g=mg\\)', M('F_g=950\\cdot9{,}82\\ \\text{N}\\approx9\\,330\\ \\text{N}')),
       S(JAMVIKT, P('Ballongen rör sig nedåt, så luftmotståndet är riktat uppåt. Krafterna uppåt är lika stora som '
         'tyngdkraften.'), M('9\\,000\\ \\text{N}+F_L=9\\,330\\ \\text{N}'),
         M('F_L\\approx330\\ \\text{N}'))],
      'Luftmotståndet är ungefär 330 N.', 'Åt vilket håll är luftmotståndet riktat när ballongen sjunker?', 2,
      None, formaga=('procedur', 'modellering')),
    U('bilen som drar två släp', SNORE,
      '<p>En bil drar två släpvagnar med konstant fart på en rak och plan väg.</p>{FIG}'
      '<p>Hur stor kraft verkar i kopplingen A och i kopplingen B?</p>',
      Flera([Num(700, 'N', 7), Num(300, 'N', 3)], ['kraften i kopplingen A', 'kraften i kopplingen B']),
      [givet('Motståndet är 400 N på släp 1 och 300 N på släp 2. Konstant fart. Sökt: krafterna i A och B.'),
       S(JAMVIKT + ' för släp 2', P('Bara kopplingen B drar i släp 2, och den måste vara lika stor som motståndet.'),
         M('F_B=300\\ \\text{N}')),
       S('Släp 1 och släp 2 tillsammans', P('Kopplingen A drar båda släpen. Den måste vara lika stor som summan av '
         'motstånden.'), M('F_A=400\\ \\text{N}+300\\ \\text{N}=700\\ \\text{N}'))],
      'Kraften är 700 N i kopplingen A och 300 N i kopplingen B.', 'Vilken koppling drar bara det sista släpet?', 2,
      fig_slap(), raknare=False, formaga=('procedur', 'modellering')),
    ]


UPPG = uppgifter()
