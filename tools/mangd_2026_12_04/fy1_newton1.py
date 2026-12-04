"""Fy1, Newtons första lag och kraftjämvikt (newton1). Tio uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: dragkamp (resultant längs en linje), hiss med konstant fart (flerval), drönare som svävar (lyftkraft),
godståg (rullmotstånd i kN, farten är onödig), barn på gunga (kraft i varje kedja), klättrare i topprep (kraft på
karbinhaken), två hundar som drar vinkelrätt (hålla emot), regndroppe med konstant fart (luftmotstånd i mN), låda på
ett lastbilsflak (vilka krafter, flerval) och boll i högsta läget (är den i jämvikt, flerval).
g = 9,82 m/s² som i övriga Fy1. Svaren rättas med svarVardesiffror.
"""
import math

from .figurer import BLA, GRON, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, pil
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'newton1'
VARDESIFFROR = 2
RES = 'Kraftresultant och kraftjämvikt'
SNORE = 'Snörkrafter och jämvikt'
RITA = 'Rita krafter vid jämvikt'
G = 9.82

DRONARE = 1.2 * G
GUNGA = 28 * G / 2
KLATTER = 2 * 62 * G
HUNDAR = math.hypot(36, 15)
DROPPE = 0.050e-3 * G * 1000  # mN
nara(HUNDAR, 39)
assert round(DRONARE) == 12 and round(GUNGA, -1) == 140 and round(KLATTER, -2) == 1200 and round(DROPPE, 2) == 0.49

NEWTON1 = 'Newtons första lag: \\(F_{\\text{res}}=0\\)'
FG = 'Tyngdkraft: \\(F_g=mg\\)'


# ------------------------------------------------------------------ figurer
def gubbe(x, y, s=1, farg=INK):
    """Enkel streckgubbe med fötterna i (x, y), lutad bakåt med tecknet s."""
    h = (x - 10 * s, y - 52)
    return (f'<circle cx="{h[0]:.1f}" cy="{h[1] - 9:.1f}" r="8" fill="none" stroke="{farg}" stroke-width="2.2"/>'
            + linje(h, (x - 2 * s, y - 22), farg, 2.2) + linje((x - 2 * s, y - 22), (x - 10 * s, y), farg, 2.2)
            + linje((x - 2 * s, y - 22), (x + 6 * s, y), farg, 2.2) + linje((h[0] + 1 * s, h[1] + 10), (x + 14 * s, y - 36), farg, 2.2))


def fig_dragkamp():
    inre = (linje((40, 150), (380, 150), '#c9d3dc', 2) + linje((40, 112), (380, 112), '#8a6a3a', 4)
            + ''.join(gubbe(x, 150, 1, BLA) for x in (70, 105, 140)) + ''.join(gubbe(x, 150, -1, GRON) for x in (280, 315, 350))
            + linje((210, 100), (210, 124), ROD, 2) + text(210, 92, 'mitten', 13, fill=ROD)
            + pil((180, 60), (60, 60), BLA) + text(120, 48, 'lag A: 1250 N', 15, fill=BLA, bold=True)
            + pil((240, 60), (360, 60), GRON) + text(300, 48, 'lag B: 1180 N', 15, fill=GRON, bold=True))
    return svg(420, 175, 'Dragkamp. Lag A drar åt vänster med 1250 newton och lag B åt höger med 1180 newton.', inre)


def fig_hiss():
    inre = (linje((150, 20), (150, 70), INK, 2.2) + f'<rect x="105" y="70" width="90" height="120" rx="4" fill="#e8edf2" stroke="{INK}" stroke-width="2.2"/>'
            + linje((150, 70), (150, 190), '#c3ccd5', 1.4) + pil((230, 170), (230, 110), ROD) + text(244, 145, 'v konstant', 14, 'start', ROD, True)
            + text(244, 168, 'uppåt', 14, 'start', ROD))
    return svg(360, 210, 'En hisskorg som hänger i en lina och åker uppåt med konstant fart.', inre)


def fig_dronare():
    inre = (f'<rect x="150" y="96" width="90" height="26" rx="8" fill="#dbe4ec" stroke="{INK}" stroke-width="2"/>'
            + linje((110, 92), (280, 92), INK, 2.5) + linje((120, 92), (120, 102), INK, 2) + linje((270, 92), (270, 102), INK, 2)
            + ''.join(f'<ellipse cx="{x}" cy="88" rx="30" ry="4" fill="#9fb3c4"/>' for x in (120, 270))
            + text(195, 150, 'svävar stilla', 14, fill=INK) + text(195, 175, 'm = 1,2 kg', 15, fill=BLA, bold=True))
    return svg(420, 195, 'En drönare med massan 1,2 kilogram som svävar stilla i luften.', inre)


def fig_tag():
    vagn = ''.join(f'<rect x="{x}" y="78" width="80" height="46" rx="3" fill="#e6ddd0" stroke="{INK}" stroke-width="2"/>'
                   + f'<circle cx="{x + 18}" cy="130" r="7" fill="{INK}"/><circle cx="{x + 62}" cy="130" r="7" fill="{INK}"/>'
                   for x in (40, 128))
    lok = (f'<rect x="216" y="66" width="100" height="58" rx="4" fill="#cfe0f2" stroke="{INK}" stroke-width="2"/>'
           + f'<circle cx="236" cy="130" r="7" fill="{INK}"/><circle cx="296" cy="130" r="7" fill="{INK}"/>')
    inre = (linje((20, 138), (400, 138), INK, 2) + vagn + lok + linje((120, 102), (128, 102), INK, 2) + linje((208, 102), (216, 102), INK, 2)
            + pil((212, 50), (300, 50), BLA) + text(256, 38, 'loket drar vagnarna: 48 kN', 14, fill=BLA, bold=True)
            + text(210, 168, 'konstant fart 90 km/h, rak och plan räls', 14, fill=INK))
    return svg(420, 185, 'Ett lok som drar två godsvagnar med kraften 48 kilonewton i konstant fart.', inre)


def fig_gunga():
    inre = (linje((60, 30), (300, 30), '#8a6a3a', 6) + linje((140, 30), (140, 150), INK, 2) + linje((220, 30), (220, 150), INK, 2)
            + f'<rect x="128" y="150" width="104" height="10" rx="3" fill="#8a6a3a"/>'
            + f'<circle cx="180" cy="98" r="11" fill="none" stroke="{BLA}" stroke-width="2.2"/>' + linje((180, 109), (180, 146), BLA, 2.4)
            + linje((180, 120), (146, 112), BLA, 2.2) + linje((180, 120), (214, 112), BLA, 2.2)
            + linje((180, 146), (196, 172), BLA, 2.2) + linje((180, 146), (166, 172), BLA, 2.2)
            + text(250, 92, 'kedja', 14, 'start', INK) + text(250, 160, '28 kg', 15, 'start', BLA, True))
    return svg(340, 195, 'Ett barn med massan 28 kilogram sitter på en gunga som hänger i två vertikala kedjor.', inre)


def fig_klatter():
    inre = (f'<rect x="40" y="14" width="300" height="12" fill="#b9c4ce"/>' + f'<circle cx="190" cy="40" r="9" fill="none" stroke="{ROD}" stroke-width="3"/>'
            + linje((190, 26), (190, 31), ROD, 3) + text(214, 44, 'karbinhake', 14, 'start', ROD, True)
            + linje((181, 40), (181, 120), INK, 2) + linje((199, 40), (199, 182), INK, 2)
            + f'<circle cx="172" cy="134" r="9" fill="none" stroke="{BLA}" stroke-width="2.2"/>' + linje((178, 142), (178, 178), BLA, 2.4)
            + linje((178, 150), (181, 124), BLA, 2.2) + linje((178, 178), (166, 200), BLA, 2.2) + linje((178, 178), (186, 202), BLA, 2.2)
            + text(120, 170, '62 kg', 15, 'end', BLA, True) + linje((40, 214), (340, 214), INK, 2)
            + gubbe(236, 214, -1, GRON) + linje((222, 176), (199, 182), GRON, 2) + text(262, 200, 'säkrar', 14, 'start', GRON))
    return svg(380, 230, 'En klättrare hänger i ett rep som går upp genom en karbinhake i taket och ner till en kompis som säkrar.', inre)


def fig_hundar():
    o = (130, 140)
    inre = (f'<circle cx="{o[0]}" cy="{o[1]}" r="8" fill="#f3b04a" stroke="{INK}"/>'
            + pil(o, (330, 140), BLA) + text(240, 164, '36 N', 15, fill=BLA, bold=True)
            + pil(o, (130, 57), GRON) + text(118, 100, '15 N', 15, 'end', GRON, True)
            + linje((360, 30), (360, 70), INK, 1.6) + text(360, 24, 'N', 13) + linje((340, 50), (380, 50), INK, 1.6) + text(390, 55, 'Ö', 13)
            + text(210, 196, 'sett uppifrån', 13, fill='#5b6b78'))
    return svg(410, 210, 'Sett uppifrån. Leksaken dras med 36 newton åt öster och 15 newton åt norr.', inre)


def fig_droppe():
    inre = (f'<path d="M180 40 C 166 70 156 86 156 100 A 24 24 0 0 0 204 100 C 204 86 194 70 180 40 Z" fill="#cfe5f7" stroke="{BLA}" stroke-width="2.2"/>'
            + pil((250, 60), (250, 140), ROD) + text(264, 96, 'konstant', 14, 'start', ROD, True) + text(264, 116, 'fart', 14, 'start', ROD, True)
            + text(180, 160, 'm = 0,050 g', 15, fill=BLA, bold=True))
    return svg(360, 180, 'En regndroppe med massan 0,050 gram som faller med konstant fart.', inre)


def fig_flak():
    inre = (linje((20, 160), (400, 160), INK, 2) + f'<rect x="60" y="100" width="210" height="14" fill="#9aa9b6" stroke="{INK}"/>'
            + f'<rect x="272" y="64" width="80" height="62" rx="6" fill="#cfe0f2" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="60" y="114" width="292" height="22" fill="#e8edf2" stroke="{INK}"/>'
            + ''.join(f'<circle cx="{x}" cy="144" r="15" fill="{INK}"/>' for x in (100, 230, 318))
            + f'<rect x="130" y="56" width="60" height="44" fill="#e6c79a" stroke="{INK}" stroke-width="2"/>' + text(160, 84, 'låda', 14)
            + pil((290, 36), (370, 36), ROD) + text(330, 26, 'konstant fart', 14, fill=ROD, bold=True))
    return svg(420, 180, 'En låda står på flaket till en lastbil som kör med konstant fart.', inre)


def fig_boll():
    inre = (linje((30, 192), (340, 192), INK, 2) + linje((150, 180), (150, 58), '#9aa9b6', 2, '5 5')
            + pil((120, 170), (120, 80), '#9aa9b6') + text(110, 130, 'upp', 13, 'end', '#5b6b78')
            + f'<circle cx="150" cy="40" r="12" fill="#f3b04a" stroke="{INK}" stroke-width="2"/>' + text(172, 36, 'högsta läget', 14, 'start', INK, True)
            + text(172, 56, 'v = 0 ett ögonblick', 14, 'start', ROD))
    return svg(380, 210, 'En boll som kastats rakt uppåt och står stilla ett ögonblick i sitt högsta läge.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('dragkamp med två lag', RES,
      '<p>I en dragkamp drar lag A åt vänster med kraften 1250 N och lag B åt höger med kraften 1180 N.</p>{FIG}'
      '<p>Bestäm kraftresultanten på repet.</p>',
      Num(70, 'N', 0),
      [givet('Lag A drar 1250 N åt vänster och lag B 1180 N åt höger. Välj vänster som positiv riktning. Sökt: \\(F_{\\text{res}}\\).'),
       S('Krafter längs samma linje: \\(F_{\\text{res}}=F_A-F_B\\)', M('F_{\\text{res}}=1250\\ \\text{N}-1180\\ \\text{N}=70\\ \\text{N}'),
         P('Resultanten är positiv, alltså riktad åt vänster. Repet och lagen börjar röra sig åt lag A:s håll.'))],
      'Kraftresultanten är 70 N åt vänster.', 'Krafterna är motriktade. Hur slår man ihop två krafter som drar åt var sitt håll?', 1,
      fig_dragkamp(), formaga=('procedur',), kg='Ange kraftresultantens storlek.'),
    U('hisslinan när hissen åker uppåt', SNORE,
      '<p>En hiss åker uppåt med konstant fart. Bortse från luftmotstånd och friktion.</p>{FIG}'
      '<p>Hur stor är kraften från hisslinan jämfört med tyngdkraften på hissen?</p>',
      Alt([('Lika stor som tyngdkraften.', True, 'Konstant fart betyder att kraftresultanten är noll, så linans kraft uppåt tar ut tyngdkraften.'),
           ('Större än tyngdkraften, eftersom hissen rör sig uppåt.', False, 'Det behövs ingen resulterande kraft för att hålla en fart. Bara när farten ökar är linans kraft större.'),
           ('Mindre än tyngdkraften, eftersom linan bara behöver hjälpa till.', False, 'Då skulle kraftresultanten vara riktad nedåt och hissen bromsa in.'),
           ('Noll, eftersom farten inte ändras.', False, 'Utan kraft från linan verkar bara tyngdkraften, och då ändras farten.')]),
      [S(NEWTON1, P('Hissen har konstant fart i en rak linje. Enligt Newtons första lag är kraftresultanten då noll.')),
       S('Två krafter verkar: \\(F_{\\text{lina}}-F_g=0\\)', M('F_{\\text{lina}}=F_g'),
         P('Att hissen rör sig uppåt spelar ingen roll. Det är ändringen av farten som kräver en resulterande kraft.'))],
      'Kraften från linan är lika stor som tyngdkraften.', 'Vad säger Newtons första lag om krafterna när farten är konstant?', 1,
      fig_hiss(), raknare=False, formaga=('begrepp',)),
    U('lyftkraften på en drönare som svävar', RES,
      '<p>En drönare med massan 1,2 kg svävar stilla i luften.</p>{FIG}<p>Hur stor lyftkraft ger rotorerna?</p>',
      Num(DRONARE, 'N', 0.01),
      [givet('\\(m=1{,}2\\) kg, drönaren är i vila. Sökt: lyftkraften \\(F_{\\text{lyft}}\\).'),
       S(NEWTON1 + ', så \\(F_{\\text{lyft}}=F_g\\)', P('Drönaren svävar stilla. Lyftkraften uppåt tar ut tyngdkraften nedåt.')),
       S(FG, M('F_{\\text{lyft}}=1{,}2\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\approx12\\ \\text{N}'))],
      'Rotorerna ger lyftkraften 12 N.', 'Vad gäller för krafterna på något som svävar helt stilla?', 1,
      fig_dronare(), formaga=('procedur', 'begrepp')),
    U('rullmotståndet på ett godståg', RES,
      '<p>Ett lok drar två godsvagnar med kraften 48 kN. Tåget kör med den konstanta farten 90 km/h på rak och plan räls. '
      'Luftmotståndet på vagnarna är 30 kN, och resten av motståndet är rullmotstånd.</p>{FIG}'
      '<p>Hur stort är rullmotståndet på vagnarna?</p>',
      Num(18, 'kN', 0),
      [givet('Dragkraft framåt 48 kN, luftmotstånd bakåt 30 kN, konstant fart. Sökt: rullmotståndet \\(F_{\\text{rull}}\\). '
             'Farten 90 km/h behövs inte.'),
       S(NEWTON1 + ' längs rälsen', M('F_{\\text{drag}}=F_{\\text{luft}}+F_{\\text{rull}}')),
       S('Lös ut \\(F_{\\text{rull}}=F_{\\text{drag}}-F_{\\text{luft}}\\)', M('F_{\\text{rull}}=48\\ \\text{kN}-30\\ \\text{kN}=18\\ \\text{kN}'))],
      'Rullmotståndet är 18 kN.', 'Farten är konstant. Vilka krafter bakåt måste tillsammans vara lika stora som kraften framåt?', 2,
      fig_tag(), raknare=False, formaga=('procedur', 'begrepp'), kg='Svara i kN.'),
    U('kraften i gungans kedjor', SNORE,
      '<p>Ett barn med massan 28 kg sitter stilla på en gunga. Gungan hänger i två vertikala kedjor. Bortse från gungans egen massa.</p>{FIG}'
      '<p>Hur stor kraft verkar i varje kedja?</p>',
      Num(GUNGA, 'N', 0.01),
      [givet('\\(m=28\\) kg, två vertikala kedjor som drar lika mycket. Sökt: kraften \\(F_k\\) i en kedja.'),
       S(FG, M('F_g=28\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\approx275\\ \\text{N}')),
       S('Jämvikt i vertikal led, kedjorna bär tyngden: \\(2F_k=F_g\\)', M('F_k=\\frac{275\\ \\text{N}}{2}\\approx1{,}4\\cdot10^2\\ \\text{N}'),
         P('Kedjorna är vertikala, så hela deras kraft verkar uppåt och bär barnet tillsammans.'))],
      'Kraften i varje kedja är ungefär 140 N.', 'Två kedjor delar på att bära barnets tyngd.', 2,
      fig_gunga(), formaga=('procedur',)),
    U('kraften på karbinhaken vid topprepsklättring', SNORE,
      '<p>En klättrare med massan 62 kg hänger stilla i ett rep. Repet går upp genom en karbinhake i taket och ner till en kompis '
      'som säkrar. Båda repdelarna är vertikala. Bortse från friktionen i karbinhaken.</p>{FIG}'
      '<p>Hur stor kraft verkar på karbinhaken från repet?</p>',
      Num(KLATTER, 'N', 0.05),
      [givet('\\(m=62\\) kg, klättraren hänger stilla, två vertikala repdelar. Sökt: kraften \\(F\\) från repet på karbinhaken.'),
       S('Klättraren hänger stilla, så repet bär tyngden: \\(F_{\\text{rep}}=mg\\)', M('F_{\\text{rep}}=62\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\approx609\\ \\text{N}'),
         P('Utan friktion är kraften lika stor i hela repet, även i delen ner till kompisen.')),
       S('Båda repdelarna drar karbinhaken nedåt: \\(F=2F_{\\text{rep}}\\)', M('F=2\\cdot609\\ \\text{N}\\approx1{,}2\\cdot10^3\\ \\text{N}'))],
      'Kraften på karbinhaken är ungefär 1,2 kN.', 'Hur många repdelar drar i karbinhaken, och hur hårt drar var och en?', 2,
      fig_klatter(), formaga=('procedur', 'modellering')),
    U('hålla emot när två hundar drar', RES,
      '<p>Två hundar drar i samma leksak. Den ena drar med 36 N åt öster och den andra med 15 N åt norr.</p>{FIG}'
      '<p>Hur stor kraft måste du hålla i leksaken med för att den ska vara stilla?</p>',
      Num(HUNDAR, 'N', 0.01),
      [givet('\\(F_1=36\\) N åt öster, \\(F_2=15\\) N åt norr, vinkelräta. Sökt: din kraft \\(F\\).'),
       S('Resultant till vinkelräta krafter: \\(F_{\\text{res}}=\\sqrt{F_1^2+F_2^2}\\)', M('F_{\\text{res}}=\\sqrt{36^2+15^2}\\ \\text{N}=\\sqrt{1521}\\ \\text{N}=39\\ \\text{N}')),
       S(NEWTON1 + ', så din kraft tar ut hundarnas resultant', P('Du måste dra lika hårt som resultanten, men åt motsatt håll, ungefär åt sydväst.'))],
      'Du måste hålla med kraften 39 N.', 'Slå först ihop hundarnas krafter. De är vinkelräta mot varandra.', 2,
      fig_hundar(), formaga=('procedur',)),
    U('luftmotståndet på en regndroppe', RES,
      '<p>En regndroppe med massan 0,050 g faller med konstant fart den sista biten ner mot marken.</p>{FIG}'
      '<p>Hur stort är luftmotståndet på droppen?</p>',
      Num(DROPPE, 'mN', 0.001),
      [givet('\\(m=0{,}050\\) g \\(=5{,}0\\cdot10^{-5}\\) kg, konstant fart. Sökt: luftmotståndet \\(F_{\\text{luft}}\\).'),
       S(NEWTON1 + ', så \\(F_{\\text{luft}}=F_g\\)', P('Farten ändras inte, så luftmotståndet uppåt är lika stort som tyngdkraften nedåt.')),
       S(FG, M('F_{\\text{luft}}=5{,}0\\cdot10^{-5}\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2'), M('F_{\\text{luft}}\\approx4{,}9\\cdot10^{-4}\\ \\text{N}'),
         M('F_{\\text{luft}}\\approx0{,}49\\ \\text{mN}'))],
      'Luftmotståndet är ungefär 0,49 mN.', 'Vad betyder konstant fart för krafterna på droppen? Tänk på att massan står i gram.', 2,
      fig_droppe(), formaga=('procedur', 'begrepp'), kg='Svara i mN.'),
    U('krafterna på en låda på ett lastbilsflak', RITA,
      '<p>En låda står på flaket till en lastbil. Lastbilen kör med konstant fart på en rak och plan väg, och lådan glider inte. '
      'Bortse från luftmotstånd.</p>{FIG}<p>Vilka krafter verkar på lådan?</p>',
      Alt([('Tyngdkraft och normalkraft.', True, 'Lådan har konstant fart. Två vertikala krafter som tar ut varandra räcker.'),
           ('Tyngdkraft, normalkraft och en friktionskraft framåt.', False, 'En friktionskraft framåt skulle ge en resultant framåt, och då skulle lådans fart öka.'),
           ('Tyngdkraft, normalkraft och en kraft framåt från rörelsen.', False, 'Det finns ingen kraft från rörelsen. En kraft kommer alltid från något annat föremål.'),
           ('Bara tyngdkraften.', False, 'Flaket trycker upp på lådan med en normalkraft, annars skulle lådan falla.')]),
      [S(NEWTON1, P('Lådan rör sig med konstant fart i en rak linje, så kraftresultanten är noll.')),
       S('Vertikalt: \\(F_N=F_g\\)', P('Jorden drar lådan nedåt och flaket trycker den uppåt lika mycket.')),
       S('Horisontellt: ingen kraft behövs', P('Inget försöker ändra lådans fart. Friktion uppstår först när lastbilen bromsar eller ökar farten.'))],
      'Bara tyngdkraften och normalkraften verkar på lådan.', 'Behövs det en kraft framåt för att lådan ska fortsätta med samma fart?', 1,
      fig_flak(), raknare=False, formaga=('begrepp',)),
    U('bollen i sitt högsta läge', RES,
      '<p>En boll kastas rakt uppåt. I sitt högsta läge står bollen stilla ett ögonblick. Bortse från luftmotstånd.</p>{FIG}'
      '<p>Är bollen i kraftjämvikt i det högsta läget?</p>',
      Alt([('Nej, bara tyngdkraften verkar, så kraftresultanten är inte noll.', True, 'Tyngdkraften verkar hela tiden och ändrar bollens fart, även i det högsta läget.'),
           ('Ja, farten är noll, så kraftresultanten är noll.', False, 'Farten är noll bara ett ögonblick. Kraftjämvikt kräver att farten inte ändras, och den ändras hela tiden.'),
           ('Ja, kastkraften och tyngdkraften är lika stora där.', False, 'Kastkraften verkar bara medan bollen är i handen. Efter kastet finns den inte.'),
           ('Nej, kastkraften är fortfarande större än tyngdkraften.', False, 'Efter kastet verkar ingen kastkraft. Då skulle bollen fortsätta uppåt.')]),
      [S(NEWTON1 + ' gäller bara om farten är konstant', P('I det högsta läget vänder bollen. Farten ändras från uppåt till nedåt.')),
       S('Krafterna på bollen: \\(F_{\\text{res}}=F_g\\neq0\\)', P('När bollen har lämnat handen verkar bara tyngdkraften. Inget tar ut den.'))],
      'Nej. Bara tyngdkraften verkar, så bollen är inte i kraftjämvikt.', 'Vilka krafter verkar på bollen när den har lämnat handen?', 2,
      fig_boll(), raknare=False, formaga=('begrepp',)),
]
