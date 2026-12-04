"""Fy2, Vågrörelser. Tio uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: pulser med motsatt tecken som släcker ut varandra (flerval), pulser efter mötet (flerval), utslaget i en
punkt i ett rutnät efter en viss tid, ekot från en kaj (avstånd), vattenvågor in över grunt vatten (flerval), ny
våglängd i en vågtank, ljud som går runt ett hörn men inte ljus (flerval), amplituden ur en figur, publikvågen på en
arena och en longitudinell våg i en slinky. Inga konstanter behövs. Precisionen ligger i svarVardesiffror: 2.
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet, matt, pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 2, None, 'vagrorelser'
VARDESIFFROR = 2
FORM = 'Våghastighet och vågens form'
BRYT = 'Reflektion, brytning och diffraktion'
SUPER = 'Superposition av pulser'

VAGEKV = 'Vågekvationen: \\(v=f\\lambda\\)'
STRACKA = 'Sträcka, hastighet och tid: \\(s=vt\\)'
SUPERF = 'Superpositionsprincipen: \\(y=y_1+y_2\\)'
assert abs(0.25 / (0.40 / 0.080) - 0.050) < 1e-12 and abs(0.25 * 3.0 - 0.75) < 1e-12


# ------------------------------------------------------------------ figurer
def rutnat(x0, y0, nx, ny, d, dy=None):
    dy = dy or d
    ut = ''.join(linje((x0 + i * d, y0), (x0 + i * d, y0 + ny * dy), '#e3e9f0', 1) for i in range(nx + 1))
    ut += ''.join(linje((x0, y0 + j * dy), (x0 + nx * d, y0 + j * dy), '#e3e9f0', 1) for j in range(ny + 1))
    return ut


def triangel(xa, xb, y0, h, farg):
    xm = (xa + xb) / 2
    return f'<path d="M{xa} {y0} L{xm} {y0 - h} L{xb} {y0}" fill="none" stroke="{farg}" stroke-width="3" stroke-linejoin="round"/>'


def fig_motsatta():
    y0 = 110
    inre = (linje((30, y0), (390, y0), INK, 2) + triangel(70, 150, y0, 50, BLA) + triangel(270, 350, y0, -50, ROD)
            + pil((120, 40), (165, 40), BLA) + pil((300, 180), (255, 180), ROD))
    return svg(420, 200, 'Två lika stora triangulära pulser på samma lina, en uppåt och en nedåt, som rör sig mot varandra.', inre)


def fig_efter():
    y0 = 120
    inre = (text(210, 26, 'före mötet', 14, fill=INK, bold=True) + linje((30, y0 - 50), (390, y0 - 50), INK, 2)
            + triangel(70, 130, y0 - 50, 30, BLA) + triangel(280, 340, y0 - 50, 15, ROD)
            + pil((140, y0 - 82), (180, y0 - 82), BLA) + pil((280, y0 - 72), (240, y0 - 72), ROD)
            + text(210, y0 + 18, 'efter mötet?', 14, fill=INK, bold=True) + linje((30, y0 + 60), (390, y0 + 60), INK, 2)
            + text(210, y0 + 50, '?', 26, fill='#9aa9b6', bold=True))
    return svg(420, 200, 'Två uppåtriktade pulser av olika höjd rör sig mot varandra. Den nedre linan visar frågan om hur det ser ut efter mötet.', inre)


def fig_rutnat():
    x0, y0, d, dy = 40, 30, 40, 20
    bas = y0 + 4 * dy
    inre = (rutnat(x0, y0, 8, 6, d, dy) + linje((x0, bas), (x0 + 8 * d, bas), INK, 1.6)
            + f'<path d="M{x0} {bas} V{bas - 3 * dy} H{x0 + 2 * d} V{bas}" fill="none" stroke="{BLA}" stroke-width="3"/>'
            + f'<path d="M{x0 + 6 * d} {bas} V{bas + dy} H{x0 + 8 * d} V{bas}" fill="none" stroke="{ROD}" stroke-width="3"/>'
            + pil((x0 + 2 * d + 8, bas - 2 * dy), (x0 + 3 * d, bas - 2 * dy), BLA) + pil((x0 + 6 * d - 8, bas + dy / 2), (x0 + 5 * d, bas + dy / 2), ROD)
            + f'<circle cx="{x0 + 4 * d}" cy="{bas}" r="5" fill="{INK}"/>' + text(x0 + 4 * d, bas + 2 * dy - 2, 'P', 15, fill=INK, bold=True)
            + text(x0 + 4 * d, y0 + 6 * dy + 22, '1 ruta = 10 cm åt sidan och 1,0 cm i höjd', 13, fill='#4a5b6a'))
    return svg(420, 200, 'Ett rutnät med en rektangulär puls uppåt till vänster och en nedåt till höger. Punkten P ligger mitt emellan.', inre)


def fig_kaj():
    inre = (f'<rect x="330" y="40" width="60" height="120" fill="#c9b79a" stroke="{INK}" stroke-width="2"/>' + text(360, 104, 'kaj', 14)
            + ''.join(f'<path d="M{x} 70 q 8 -10 16 0 q 8 10 16 0" fill="none" stroke="{BLA}" stroke-width="2"/>' for x in range(110, 320, 32))
            + f'<path d="M60 108 L80 108 L76 88 L64 88 Z" fill="{ROD}" stroke="{INK}"/>' + linje((70, 88), (70, 70), INK, 2) + text(70, 132, 'boj', 14)
            + pil((120, 46), (320, 46), BLA) + pil((320, 140), (120, 140), BLA, 1.6) + text(220, 168, 'fram och tillbaka på 5,0 s', 14, fill=BLA, bold=True))
    return svg(420, 185, 'En våg går från en boj till en kaj, reflekteras och kommer tillbaka till bojen.', inre)


def fig_grunt():
    inre = (f'<rect x="20" y="30" width="190" height="140" fill="#cfe5f7"/>' + f'<rect x="210" y="30" width="190" height="140" fill="#e7f2fb"/>'
            + ''.join(linje((x, 34), (x, 166), BLA, 2.2) for x in (50, 100, 150, 200))
            + ''.join(linje((x, 34), (x, 166), BLA, 2.2) for x in (230, 262, 294, 326, 358, 390))
            + text(115, 22, 'djupt', 14, fill=INK, bold=True) + text(305, 22, 'grunt', 14, fill=INK, bold=True) + pil((60, 186), (360, 186), INK, 1.6))
    return svg(420, 200, 'Vågfronter som går från djupt till grunt vatten. I det grunda området ligger vågfronterna tätare.', inre)


def fig_tank():
    inre = (f'<rect x="20" y="30" width="190" height="130" fill="#cfe5f7"/>' + f'<rect x="210" y="30" width="190" height="130" fill="#e7f2fb"/>'
            + ''.join(linje((x, 34), (x, 156), BLA, 2.2) for x in (40, 120, 200))
            + ''.join(linje((x, 34), (x, 156), BLA, 2.2) for x in (250, 300, 350, 400 - 2))
            + matt(40, 120, 178, 'λ = 8,0 cm') + text(115, 22, 'v = 0,40 m/s', 14, fill=INK, bold=True)
            + text(305, 22, 'v = 0,25 m/s', 14, fill=INK, bold=True) + text(325, 182, 'λ = ?', 14, fill=ROD, bold=True))
    return svg(420, 200, 'En vågtank med en djup del där våglängden är 8,0 centimeter och en grund del där våglängden söks.', inre)


def fig_dorr():
    inre = (f'<rect x="20" y="20" width="200" height="170" fill="#f4f6f8" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="216" y="20" width="10" height="70" fill="{INK}"/><rect x="216" y="140" width="10" height="50" fill="{INK}"/>'
            + f'<rect x="60" y="60" width="34" height="50" rx="4" fill="#4a5b6a"/><circle cx="77" cy="85" r="10" fill="#c9d3dc"/>'
            + ''.join(f'<path d="M{226 + 10 * k} {90 - 8 * k} A {40 + 20 * k} {40 + 20 * k} 0 0 1 {226 + 10 * k} {140 + 8 * k}" fill="none" stroke="{GRON}" stroke-width="1.8"/>' for k in range(3))
            + f'<circle cx="340" cy="60" r="9" fill="none" stroke="{INK}" stroke-width="2"/>' + linje((340, 69), (340, 105), INK, 2)
            + linje((340, 105), (330, 130), INK, 2) + linje((340, 105), (350, 130), INK, 2) + linje((340, 80), (325, 92), INK, 2)
            + text(120, 180, 'klassrum', 13, fill='#4a5b6a') + text(330, 175, 'korridor', 13, fill='#4a5b6a'))
    return svg(420, 205, 'Sett uppifrån: en högtalare i ett klassrum, en öppen dörr och en person i korridoren bredvid dörren.', inre)


def fig_amplitud():
    def extra(X, Y):
        return (linje((X(0.45), Y(15)), (X(0.45), Y(-15)), ROD, 1.6) + linje((X(0.40), Y(15)), (X(0.50), Y(15)), ROD, 1.6)
                + linje((X(0.40), Y(-15)), (X(0.50), Y(-15)), ROD, 1.6) + text(X(0.45) - 8, Y(-8), '30 cm', 14, 'end', ROD, True))
    return graf(420, 200, 0, 2.4, -22, 22, [(lambda x: 15 * math.sin(2 * math.pi * (x - 0.15) / 1.2), BLA)],
                [], [], xnamn='', ynamn='', marg=(30, 24, 20, 20),
                etikett='En vattenvåg. Den vertikala skillnaden mellan en vågtopp och nästa vågdal är markerad till 30 centimeter.', extra=extra)


def fig_arena():
    inre = ''
    for i in range(14):
        x = 40 + 25 * i
        upp = 4 <= i <= 6
        y = 86 if upp else 104
        farg = ROD if upp else '#7d8b97'
        inre += f'<circle cx="{x}" cy="{y - 18}" r="7" fill="{farg}"/>' + linje((x, y - 11), (x, y + 10), farg, 3)
        if upp:
            inre += linje((x, y - 6), (x - 6, y - 26), farg, 2.4) + linje((x, y - 6), (x + 6, y - 26), farg, 2.4)
    inre += (f'<rect x="20" y="116" width="380" height="14" fill="#c9d3dc"/>' + pil((200, 40), (290, 40), ROD)
             + text(245, 30, 'vågen', 14, fill=ROD, bold=True) + text(210, 158, '120 m runt läktaren på 6,0 s', 14, fill=INK, bold=True))
    return svg(420, 175, 'Publik på en läktare. Några personer står upp med armarna i luften, och vågen rör sig åt höger.', inre)


def fig_slinky():
    xs = []
    x = 30
    for k in range(40):
        tat = (k // 5) % 2 == 0
        x += 5 if tat else 13
        xs.append(x)
    inre = ''.join(f'<ellipse cx="{x}" cy="90" rx="3" ry="24" fill="none" stroke="{BLA}" stroke-width="1.8"/>' for x in xs if x < 395)
    inre += (matt(xs[2], xs[12], 140, '25 cm') + text(210, 30, 'förtätningar och förtunningar', 14, fill=INK, bold=True)
             + text(210, 172, 'handen: 3,0 svängningar per sekund', 14, fill=ROD))
    return svg(420, 190, 'En slinky med förtätningar och förtunningar. Avståndet mellan två förtätningar är 25 centimeter.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('pulser med motsatt riktning som möts', SUPER,
      '<p>Två lika stora pulser rör sig mot varandra på en lina. Den ena är riktad uppåt och den andra nedåt.</p>{FIG}'
      '<p>Hur ser linan ut i det ögonblick då pulserna ligger exakt över varandra?</p>',
      Alt([('Linan är helt rak.', True, 'Utslagen är lika stora men har motsatt tecken, så de tar ut varandra i varje punkt.'),
           ('Det blir en puls som är dubbelt så hög.', False, 'Det händer när två likadana pulser åt samma håll möts.'),
           ('Pulserna studsar mot varandra och vänder.', False, 'Pulser går rakt igenom varandra. De studsar inte.'),
           ('Den största pulsen tar över, och den andra försvinner.', False, 'Pulserna är lika stora, och ingen av dem försvinner. Båda finns kvar efter mötet.')]),
      [S(SUPERF, P('När pulserna överlappar adderas deras utslag i varje punkt.')),
       S('Lika stora utslag med motsatt tecken: \\(y_1+(-y_1)=0\\)', P('I just det ögonblicket är linan rak. Efter mötet fortsätter pulserna som förut.'))],
      'Linan är helt rak i det ögonblicket.', 'Vad händer när man adderar ett utslag uppåt och ett lika stort utslag nedåt?', 1,
      fig_motsatta(), raknare=False, formaga=('begrepp',)),
    U('pulserna efter mötet', SUPER,
      '<p>Två pulser av olika höjd rör sig mot varandra på en lina och möts.</p>{FIG}<p>Hur ser pulserna ut när de har passerat varandra?</p>',
      Alt([('Som före mötet, och de fortsätter åt samma håll som innan.', True, 'Pulser påverkar inte varandra varaktigt. Efter mötet har de samma form och riktning som förut.'),
           ('Lägre än före mötet, eftersom de har förlorat energi när de möttes.', False, 'Pulserna passerar genom varandra utan att förlora energi.'),
           ('Som före mötet, men de har vänt och rör sig tillbaka.', False, 'Pulserna studsar inte mot varandra. De går rakt igenom varandra.'),
           ('De har slagits ihop till en enda högre puls.', False, 'Utslagen adderas bara medan pulserna överlappar.')]),
      [S(SUPERF + ' bara under mötet', P('Medan pulserna överlappar adderas utslagen.')),
       S('Efter mötet: \\(y=y_1\\) och \\(y=y_2\\) på var sitt ställe igen', P('Pulserna har gått igenom varandra. Den högre pulsen fortsätter åt höger och den lägre åt vänster, med samma form som förut.'))],
      'Pulserna ser ut som före mötet och fortsätter åt samma håll som innan.', 'Påverkar pulserna varandra efter att de har mötts?', 1,
      fig_efter(), raknare=False, formaga=('begrepp',)),
    U('utslaget i en punkt när två pulser möts', SUPER,
      '<p>Figuren visar två pulser på en lina vid tiden \\(t=0\\). Båda pulserna rör sig med farten 10 cm/s mot varandra.</p>{FIG}'
      '<p>Hur stort är linans utslag i punkten P vid tiden \\(t=3{,}0\\) s?</p>',
      Num(2.0, 'cm', 0),
      [givet('Farten 10 cm/s är en ruta per sekund. Den vänstra pulsen är 3,0 cm hög, den högra 1,0 cm djup. Sökt: utslaget i P vid 3,0 s.'),
       S(STRACKA, M('s=10\\ \\text{cm/s}\\cdot3{,}0\\ \\text{s}=30\\ \\text{cm}'),
         P('Varje puls har flyttat sig tre rutor. Den vänstra täcker nu rutorna 3 till 5 och den högra också rutorna 3 till 5. Båda ligger över P.')),
       S(SUPERF, M('y=3{,}0\\ \\text{cm}+(-1{,}0\\ \\text{cm})=2{,}0\\ \\text{cm}'))],
      'Utslaget i P är 2,0 cm uppåt.', 'Hur många rutor har varje puls flyttat sig på 3,0 s? Vilka pulser ligger då över P?', 2,
      fig_rutnat(), raknare=False, formaga=('procedur',)),
    U('avståndet till kajen ur ekot', BRYT,
      '<p>En våg går från en boj mot en kaj, reflekteras och kommer tillbaka till bojen efter 5,0 s. Vågen rör sig med farten 0,60 m/s.</p>{FIG}'
      '<p>Hur långt är det från bojen till kajen?</p>',
      Num(1.5, 'm', 0),
      [givet('\\(v=0{,}60\\) m/s, tiden fram och tillbaka \\(t=5{,}0\\) s. Sökt: avståndet \\(d\\).'),
       S(STRACKA, M('s=0{,}60\\ \\text{m/s}\\cdot5{,}0\\ \\text{s}=3{,}0\\ \\text{m}')),
       S('Vågen går sträckan två gånger: \\(d=\\dfrac s2\\)', M('d=\\frac{3{,}0\\ \\text{m}}{2}=1{,}5\\ \\text{m}'))],
      'Det är 1,5 m från bojen till kajen.', 'Vågen går både fram till kajen och tillbaka. Hur lång blir hela sträckan?', 2,
      fig_kaj(), raknare=False, formaga=('procedur',)),
    U('vattenvågor in över grunt vatten', BRYT,
      '<p>Vattenvågor går från djupt till grunt vatten. På det grunda vattnet går vågorna långsammare.</p>{FIG}'
      '<p>Vad händer med vågornas frekvens och våglängd?</p>',
      Alt([('Frekvensen är densamma och våglängden blir kortare.', True, 'Lika många vågor per sekund måste passera gränsen. Med lägre fart blir då avståndet mellan topparna kortare.'),
           ('Frekvensen blir lägre och våglängden är densamma.', False, 'Frekvensen bestäms av det som skapar vågorna, och den ändras inte vid gränsen.'),
           ('Både frekvensen och våglängden blir mindre.', False, 'Frekvensen ändras inte vid gränsen. Bara våglängden ändras.'),
           ('Frekvensen är densamma och våglängden blir längre.', False, 'Med \\(\\lambda=\\dfrac vf\\) och lägre \\(v\\) blir våglängden kortare, inte längre.')]),
      [S('Frekvensen ändras inte vid en gräns', P('Varje vågtopp som kommer fram till gränsen fortsätter in på det grunda vattnet. Lika många toppar per sekund passerar.')),
       S(VAGEKV + ', alltså \\(\\lambda=\\dfrac vf\\)', P('Samma \\(f\\) och lägre \\(v\\) ger kortare \\(\\lambda\\). Vågfronterna ligger tätare i figuren.'))],
      'Frekvensen är densamma, och våglängden blir kortare.', 'Hur många vågtoppar per sekund kommer fram till gränsen, och hur många går vidare?', 1,
      fig_grunt(), raknare=False, formaga=('begrepp',)),
    U('våglängden på grunt vatten i en vågtank', BRYT,
      '<p>I en vågtank går vattenvågor från en djup del till en grund del. På det djupa vattnet är våglängden 8,0 cm och farten '
      '0,40 m/s. På det grunda vattnet är farten 0,25 m/s.</p>{FIG}<p>Bestäm våglängden på det grunda vattnet.</p>',
      Num(5.0, 'cm', 0),
      [givet('\\(\\lambda_1=0{,}080\\) m, \\(v_1=0{,}40\\) m/s, \\(v_2=0{,}25\\) m/s. Frekvensen är densamma. Sökt: \\(\\lambda_2\\).'),
       S(VAGEKV + ' på det djupa vattnet', M('f=\\frac{v_1}{\\lambda_1}=\\frac{0{,}40\\ \\text{m/s}}{0{,}080\\ \\text{m}}=5{,}0\\ \\text{Hz}')),
       S('Samma frekvens på det grunda vattnet: \\(\\lambda_2=\\dfrac{v_2}{f}\\)', M('\\lambda_2=\\frac{0{,}25\\ \\text{m/s}}{5{,}0\\ \\text{Hz}}=0{,}050\\ \\text{m}=5{,}0\\ \\text{cm}'))],
      'Våglängden på det grunda vattnet är 5,0 cm.', 'Vilken storhet är densamma på båda sidor om gränsen?', 2,
      fig_tank(), formaga=('procedur',), kg='Svara i cm.'),
    U('ljud runt ett hörn men inte ljus', BRYT,
      '<p>Du står i korridoren bredvid en öppen dörr. Inne i klassrummet spelar en högtalare musik. Du hör musiken men kan inte se högtalaren.</p>{FIG}'
      '<p>Varför böjer ljudet av runt dörröppningen men inte ljuset?</p>',
      Alt([('Ljudets våglängd är ungefär lika stor som dörröppningen, men ljusets är mycket mindre.', True, 'Diffraktionen märks när öppningen inte är mycket större än våglängden.'),
           ('Ljud är en longitudinell våg och ljus är en transversell våg.', False, 'Både longitudinella och transversella vågor böjer av. Det som avgör är våglängden.'),
           ('Ljud går mycket långsammare än ljus.', False, 'Farten avgör inte hur mycket en våg böjer av. Det är våglängden jämfört med öppningen som räknas.'),
           ('Ljuset är för svagt för att nå runt hörnet.', False, 'Ljusets styrka avgör inte. Även starkt ljus går nästan rakt genom en dörröppning.')]),
      [S('Diffraktion: stor böjning när öppningen är ungefär \\(\\lambda\\)', P('En våg böjer av kraftigt bakom en öppning som inte är mycket större än våglängden.')),
       S(VAGEKV + ' ger ljudets våglängd', P('Ljud har våglängder från några centimeter till några meter, ungefär som en dörr. Synligt ljus har våglängder under en mikrometer, mycket mindre än dörren.'))],
      'Ljudets våglängd är ungefär lika stor som dörröppningen, men ljusets är mycket mindre.', 'Jämför våglängden för ljud och för ljus med dörrens bredd.', 2,
      fig_dorr(), raknare=False, formaga=('begrepp',)),
    U('amplituden ur en figur', FORM,
      '<p>Figuren visar en vattenvåg. Den vertikala skillnaden mellan en vågtopp och nästa vågdal är 30 cm.</p>{FIG}'
      '<p>Bestäm vågens amplitud.</p>',
      Num(15, 'cm', 0),
      [givet('Topp till dal: 30 cm. Sökt: amplituden \\(A\\).'),
       S('Amplitud: \\(A=\\dfrac{\\text{topp till dal}}{2}\\)', P('Amplituden är största utslaget från jämviktsläget, alltså från mitten till toppen.'),
         M('A=\\frac{30\\ \\text{cm}}{2}=15\\ \\text{cm}'))],
      'Amplituden är 15 cm.', 'Amplituden räknas från jämviktsläget, inte från dalen.', 2,
      fig_amplitud(), raknare=False, formaga=('begrepp',), kg='Svara i cm.'),
    U('publikvågen på en arena', FORM,
      '<p>På en fotbollsarena gör publiken vågen. Vågen går 120 m runt läktaren på 6,0 s.</p>{FIG}<p>Bestäm vågens hastighet.</p>',
      Num(20, 'm/s', 0),
      [givet('\\(s=120\\) m, \\(t=6{,}0\\) s. Sökt: vågens hastighet \\(v\\).'),
       S('Hastighet: \\(v=\\dfrac st\\)', M('v=\\frac{120\\ \\text{m}}{6{,}0\\ \\text{s}}=20\\ \\text{m/s}'),
         P('Ingen person springer runt arenan. Var och en reser sig och sätter sig, men vågen flyttar sig.'))],
      'Vågen har hastigheten 20 m/s.', 'Vågen flyttar sig en viss sträcka på en viss tid.', 1,
      fig_arena(), raknare=False, formaga=('procedur',)),
    U('hastigheten för en våg i en slinky', FORM,
      '<p>En elev för handen fram och tillbaka i ena änden av en slinky 3,0 gånger per sekund. Avståndet mellan två förtätningar '
      'är 25 cm.</p>{FIG}<p>Bestäm vågens hastighet.</p>',
      Num(0.75, 'm/s', 0),
      [givet('\\(f=3{,}0\\) Hz, \\(\\lambda=0{,}25\\) m (avståndet mellan två förtätningar). Sökt: \\(v\\).'),
       S(VAGEKV, M('v=3{,}0\\ \\text{Hz}\\cdot0{,}25\\ \\text{m}=0{,}75\\ \\text{m/s}'),
         P('Vågen är longitudinell: slingorna rör sig fram och tillbaka längs slinkyn.'))],
      'Vågen har hastigheten 0,75 m/s.', 'Vad motsvarar våglängden i en longitudinell våg?', 1,
      fig_slinky(), formaga=('procedur',), kg='Svara i m/s.'),
]
