"""Fy1, Fasändring (fasandring). Tio uppgifter, sex på träningsnivå 1 och fyra på nivå 2 (2026-12-09).

Området hade 58 kort på nivå 1–2, och de flesta var av typen ”Hur mycket energi behövs för att smälta/förånga …”. Här
finns andra sammanhang och representationer: en stelningskurva för paraffin, ett schema med pilar mellan faserna
(flerval), en bastu, en kylklamp i en kylväska, ånga mot vatten vid 100 °C (flerval), ett okänt ämne som bestäms med en
tabell (flerval), ett diagram över temperaturen mot tillförd energi, isbitar som kyler saft, svett som avdunstar och
kylskåpets kylmedel (flerval). Smältvärme, ångbildningsvärme och specifik värmekapacitet står bara i kgInstruktion.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_fjadrar import morkt, tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 7, None, 'fasandring'
VARDESIFFROR = 2
FAS = 'Fasövergångar och värmekurvor'
LAT = 'Latent värme'
KEDJA = 'Energikedjor och värmebalans med fasövergång'
GRA = '#4a5b6a'
NB = '\u00a0'
SMALT = 'Smältning: \\(E=l_s m\\)'
FORANG = 'Förångning: \\(E=l_å m\\)'
KG_IS = 'Isens smältvärme är 334 kJ/kg.'
KG_ANGA = 'Vattnets ångbildningsvärme är 2260 kJ/kg.'


def pil(p, q, farg=INK, w=2.4, spets=10):
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def rekt(x, y, b, h, fyll, kant=INK, w=1.8, rx=0):
    return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{rx}" fill="{fyll}" stroke="{kant}" stroke-width="{w}"/>'


# ------------------------------------------------------------------ figurer
def fig_paraffin():
    def T(t):
        if t <= 3:
            return 80 - 25 * t / 3
        if t <= 9:
            return 55
        return 55 - 20 * (t - 9) / 3

    def extra(X, Y):
        return text(X(12), Y(20) + 38, 't (min)', 14, 'end') + text(X(0) + 8, Y(90) - 12, 'temperatur (°C)', 14, 'start')
    g = graf(420, 300, 0, 12, 20, 90, [(T, ROD)], [(v, str(v) if v % 2 == 0 else '') for v in range(0, 13)],
             [(v, str(v) if v % 10 == 0 else '') for v in range(20, 91, 5)], xnamn='', ynamn='',
             marg=(50, 24, 34, 46), extra=extra,
             etikett='Diagram över temperaturen hos flytande paraffin som svalnar. Temperaturen sjunker från 80 °C till '
                     '55 °C under de första 3 minuterna, är 55 °C från 3 till 9 minuter och sjunker sedan till 35 °C.')
    return morkt(g)


def fig_faser():
    import math
    rutor = {'fast': (210, 34), 'flytande': (90, 196), 'gas': (330, 196)}
    ut = ''
    for namn, (x, y) in rutor.items():
        ut += rekt(x - 50, y - 18, 100, 36, '#eef4fc', INK, 1.8, 8) + text(x, y + 5, namn, 15, 'middle', INK, True)
    par = [('fast', 'flytande', 1, 2), ('flytande', 'gas', 3, 4), ('fast', 'gas', 5, 6)]
    for a, b, n1, n2 in par:
        (x1, y1), (x2, y2) = rutor[a], rutor[b]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        s0, s1 = 40 if abs(uy) > 0.3 else 58, 40 if abs(uy) > 0.3 else 58
        p1 = (x1 + ux * s0 + nx * 9, y1 + uy * s0 + ny * 9)
        q1 = (x2 - ux * s1 + nx * 9, y2 - uy * s1 + ny * 9)
        p2 = (x2 - ux * s1 - nx * 9, y2 - uy * s1 - ny * 9)
        q2 = (x1 + ux * s0 - nx * 9, y1 + uy * s0 - ny * 9)
        ut += pil(p1, q1, BLA, 2.2) + pil(p2, q2, ROD, 2.2)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ut += text(mx + nx * 26, my + ny * 26 + 5, str(n1), 15, 'middle', BLA, True)
        ut += text(mx - nx * 26, my - ny * 26 + 5, str(n2), 15, 'middle', ROD, True)
    return svg(420, 244, 'Ett schema med tre rutor: fast, flytande och gas. Mellan varje par av rutor går två pilar, en åt '
                         'varje håll. Pil 1 går från fast till flytande och pil 2 tillbaka. Pil 3 går från flytande till gas '
                         'och pil 4 tillbaka. Pil 5 går från fast till gas och pil 6 tillbaka.', ut)


def fig_bastu():
    ut = (rekt(130, 120, 160, 90, '#6e7681', INK, 2, 6)
          + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="11" fill="#8a929c" stroke="{INK}" stroke-width="1.4"/>'
                    for x, y in [(160, 112), (196, 108), (232, 112), (268, 110), (178, 96), (214, 94), (250, 96)])
          + text(210, 176, 'aggregat', 13, 'middle', '#f4f8fc', True)
          + ''.join(f'<path d="M{x} 80 C {x - 12} 64 {x + 12} 52 {x} 36" fill="none" stroke="#9ab8d6" stroke-width="2.4"/>'
                    for x in (180, 210, 240))
          + text(300, 46, 'ånga', 14, 'start', BLA, True)
          + f'<path d="M60 40 L96 40 L92 64 L64 64 Z" fill="#c99a5b" stroke="{INK}" stroke-width="1.6"/>'
          + linje((96, 46), (150, 30), '#8a6a3a', 3) + pil((112, 70), (150, 88), BLA, 2)
          + text(78, 84, 'vatten', 13, 'middle', BLA, True))
    return svg(420, 220, 'Ett bastuaggregat med heta stenar. Vatten slås på stenarna och blir ånga.', ut)


def fig_kylvaska():
    ut = (rekt(70, 60, 280, 150, '#e8f2fb', INK, 2.2, 10) + rekt(60, 44, 300, 22, '#2f6fca', INK, 2, 6)
          + rekt(96, 120, 70, 70, '#f7e6c4', INK, 1.4, 4) + text(131, 160, 'mat', 13, 'middle', GRA, True)
          + rekt(180, 140, 140, 40, '#bfe0f5', INK, 1.6, 6) + text(250, 165, 'kylklamp', 13, 'middle', INK, True))
    return svg(420, 230, 'En kylväska med mat och en kylklamp med is.', ut)


def fig_anga():
    ut = (f'<path d="M80 110 L240 110 L230 200 Q228 210 218 210 L102 210 Q92 210 90 200 Z" fill="#d6dde4" stroke="{INK}" stroke-width="2"/>'
          + f'<rect x="92" y="128" width="136" height="74" fill="#9ec8ee"/>'
          + text(160, 172, 'vatten', 13, 'middle', INK, True)
          + ''.join(f'<path d="M{x} 104 C {x - 12} 88 {x + 12} 76 {x} 58" fill="none" stroke="#9ab8d6" stroke-width="2.4"/>'
                    for x in (130, 160, 190))
          + text(160, 40, 'ånga', 13, 'middle', BLA, True)
          + rekt(280, 60, 100, 140, '#f2c9a5', INK, 1.6, 40) + text(330, 136, 'hud', 13, 'middle', GRA, True))
    return svg(420, 230, 'En kastrull med kokande vatten. Ovanför stiger ånga. Bredvid finns hud.', ut)


def fig_energikurva():
    def T(Q):
        if Q <= 30:
            return 20 + 60 * Q / 30
        if Q <= 70:
            return 80
        return 80 + 30 * (Q - 70) / 20

    def extra(X, Y):
        return text(X(90), Y(0) + 38, 'tillförd energi (kJ)', 14, 'end') + text(X(0) + 8, Y(120) - 12, 'temperatur (°C)', 14, 'start')
    g = graf(420, 300, 0, 90, 0, 120, [(T, ROD)], [(v, str(v)) for v in range(0, 91, 10)],
             [(v, str(v) if v % 20 == 0 else '') for v in range(0, 121, 10)], xnamn='', ynamn='',
             marg=(50, 24, 34, 46), extra=extra,
             etikett='Diagram över temperaturen mot tillförd energi för 0,50 kg av ett ämne. Temperaturen stiger från 20 °C '
                     'till 80 °C när 30 kJ har tillförts, är 80 °C fram till 70 kJ och stiger sedan igen.')
    return morkt(g)


def fig_saft():
    ut = (f'<path d="M150 50 L270 50 L258 210 Q256 220 246 220 L174 220 Q164 220 162 210 Z" fill="#f6e3e8" stroke="{INK}" stroke-width="2"/>'
          + f'<path d="M154 90 L266 90 L258 208 Q256 218 246 218 L174 218 Q164 218 162 208 Z" fill="#e7a0b4"/>'
          + text(210, 180, 'saft', 13, 'middle', INK, True)
          + ''.join(rekt(x, 30, 26, 26, '#e8f6ff', '#7fb0de', 1.6, 4) for x in (300, 334, 368))
          + text(347, 76, 'isbitar', 13, 'middle', BLA, True))
    return svg(420, 230, 'Ett glas med saft. Bredvid ligger isbitar.', ut)


def fig_kylskap():
    ut = (rekt(60, 20, 200, 200, '#f4f8fc', INK, 2.2, 8) + rekt(70, 30, 150, 180, '#e8f2fb', '#9ab8d6', 1.4, 4)
          + text(145, 60, 'inuti', 13, 'middle', GRA, True)
          + f'<path d="M90 90 L200 90 L200 110 L90 110 L90 130 L200 130" fill="none" stroke="{BLA}" stroke-width="3"/>'
          + text(145, 160, 'kylmedlet förångas', 13, 'middle', BLA, True)
          + f'<path d="M240 40 L290 40 L290 60 L240 60 L240 80 L290 80 L290 100 L240 100" fill="none" stroke="{ROD}" stroke-width="3"/>'
          + text(300, 130, 'baksidan:', 13, 'start', ROD, True) + text(300, 148, 'kylmedlet', 13, 'start', ROD, True)
          + text(300, 166, 'kondenserar', 13, 'start', ROD, True))
    return svg(420, 230, 'Ett kylskåp. Inuti går ett rör där kylmedlet förångas. På baksidan går ett rör där kylmedlet '
                         'kondenserar.', ut)



# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('paraffinet som stelnar', FAS,
      '<p>Flytande paraffin i en burk får svalna. Diagrammet visar paraffinets temperatur.</p>{FIG}'
      '<p>Vid vilken temperatur stelnar paraffinet?</p>',
      Num(55, '°C', 0.5),
      [S('Vid stelning avges \\(E=l_s m\\) utan att temperaturen ändras',
         P('Medan paraffinet stelnar avger det energi, men temperaturen står still. I diagrammet syns det som en vågrät '
           'del.')),
       S('Läs av diagrammet', P('Den vågräta delen ligger vid 55 °C, mellan 3 och 9 minuter. Där stelnar paraffinet.'))],
      'Paraffinet stelnar vid 55 °C.', 'Var i diagrammet står temperaturen still?', 1,
      fig_paraffin(), formaga=('begrepp',)),
    U('pilarna mellan faserna', FAS,
      '<p>Schemat visar de tre faserna och pilar för övergångarna mellan dem.</p>{FIG}'
      '<p>Vilken pil visar kondensation?</p>',
      Alt([('Pil 3', False, 'Pil 3 går från flytande till gas. Det är förångning.'),
           ('Pil 4', True, 'Pil 4 går från gas till flytande. Det är kondensation.'),
           ('Pil 2', False, 'Pil 2 går från flytande till fast. Det är stelning.'),
           ('Pil 6', False, 'Pil 6 går från gas direkt till fast form.')]),
      [S('Kondensation', P('Vid kondensation blir en gas till vätska, till exempel när vattenånga blir droppar på en kall '
                           'spegel.')),
       S('Läs av schemat', P('Pilen från gas till flytande är pil 4.'))],
      'Pil 4 visar kondensation.', 'Kondensation sker när en gas blir något annat. Vad?', 1,
      fig_faser(), formaga=('begrepp',)),
    U('vattnet på bastuaggregatet', LAT,
      '<p>I en bastu slår någon 0,30 kg vatten på de heta stenarna, och allt vatten blir ånga. Räkna bara med energin som '
      'behövs när vattnet förångas.</p>{FIG}<p>Hur mycket energi tar vattnet från stenarna?</p>',
      Num(0.30 * 2260, 'kJ', 7),
      [givet('\\(m=0{,}30\\) kg, \\(l_å=2260\\) kJ/kg. Sökt: energin \\(E\\).'),
       S(FORANG, M('E=2260\\ \\text{kJ/kg}\\cdot0{,}30\\ \\text{kg}\\approx680\\ \\text{kJ}'),
         P('Energin tas från stenarna, som därför svalnar lite varje gång man slår på vatten.'))],
      'Vattnet tar ungefär 680 kJ från stenarna.', 'Vilken fasövergång sker? Vilken tabellstorhet hör till den?', 1,
      fig_bastu(), formaga=('procedur',), kg=KG_ANGA),
    U('kylklampen i kylväskan', LAT,
      '<p>En kylklamp innehåller 0,40 kg is med temperaturen 0 °C. Den ligger i en kylväska med mat.</p>{FIG}'
      '<p>Hur mycket energi tar kylklampen upp medan isen smälter?</p>',
      Num(0.40 * 334, 'kJ', 1.4),
      [givet('\\(m=0{,}40\\) kg is vid 0 °C, \\(l_s=334\\) kJ/kg. Sökt: energin \\(E\\).'),
       S(SMALT, M('E=334\\ \\text{kJ/kg}\\cdot0{,}40\\ \\text{kg}\\approx130\\ \\text{kJ}'),
         P('Så länge det finns is kvar håller kylklampen 0 °C. Energin tas från maten och luften i väskan.'))],
      'Kylklampen tar upp ungefär 130 kJ.', 'Isen har redan 0 °C. Vilken fasövergång sker?', 1,
      fig_kylvaska(), formaga=('procedur', 'modellering'), kg=KG_IS),
    U('ånga och vatten vid 100 °C', LAT,
      '<p>Vatten och ånga har båda temperaturen 100 °C.</p>{FIG}'
      '<p>Varför ger lika mycket ånga en mycket svårare brännskada än vattnet?</p>',
      Alt([('Ångan avger också mycket energi när den kondenserar på huden', True,
            'När ånga blir vatten avges ångbildningsvärmet, och sedan avger vattnet ännu mer när det svalnar.'),
           ('Ångan är egentligen varmare än 100 °C', False, 'Båda har temperaturen 100 °C.'),
           ('Ånga har större specifik värmekapacitet än vatten', False,
            'Det är inte uppvärmningen som skiljer, utan energin som avges vid kondensationen.'),
           ('Ångans molekyler rör sig snabbare och träffar huden hårdare', False,
            'Vid samma temperatur har molekylerna samma genomsnittliga rörelseenergi.')]),
      [S('Kondensation: \\(E=l_å m\\) avges',
         P('När ångan når den svalare huden kondenserar den till vatten och avger ångbildningsvärmet. För vatten är det '
           '2260 kJ/kg.')),
       S('Jämför', P('Kokande vatten som svalnar från 100 °C till 37 °C avger ungefär \\(4{,}18\\cdot63\\approx260\\) kJ/kg. '
                     'Ångan avger dessutom 2260 kJ/kg när den kondenserar, alltså nästan tio gånger så mycket energi.'))],
      'Ångan avger ångbildningsvärmet när den kondenserar på huden.', 'Vad händer med ångan när den träffar den svala huden?', 1,
      fig_anga(), formaga=('begrepp', 'resonemang')),
    U('vilket ämne som smälter', LAT,
      '<p>När 40 g av ett ämne smälter vid sin smältpunkt tar det upp 8,2 kJ.</p>'
      '<p>Vilket ämne kan det vara: bly, koppar, is eller aluminium?</p>',
      Alt([('Koppar', True, '\\(8{,}2\\ \\text{kJ}/0{,}040\\ \\text{kg}=205\\) kJ/kg, som för koppar.'),
           ('Is', False, 'Is skulle behöva \\(334\\cdot0{,}040\\approx13\\) kJ.'),
           ('Bly', False, 'Bly skulle bara behöva \\(23\\cdot0{,}040\\approx0{,}92\\) kJ.'),
           ('Aluminium', False, 'Aluminium skulle behöva \\(397\\cdot0{,}040\\approx16\\) kJ.')]),
      [givet('\\(m=40\\ \\text{g}=0{,}040\\) kg, \\(E=8{,}2\\) kJ. Sökt: smältvärmet \\(l_s\\).'),
       S(SMALT + ', lös ut \\(l_s\\)', M('l_s=\\dfrac{E}{m}=\\dfrac{8{,}2\\ \\text{kJ}}{0{,}040\\ \\text{kg}}=205\\ \\text{kJ/kg}')),
       S('Jämför med smältvärmena i formelsamlingen',
         P('Bly 23 kJ/kg, koppar 205 kJ/kg, is 334 kJ/kg och aluminium 397 kJ/kg. Koppar stämmer.'))],
      'Ämnet kan vara koppar.', 'Räkna ut hur mycket energi som behövs per kilogram och jämför med formelsamlingen.', 1,
      None, formaga=('procedur', 'begrepp'),
      kg='Smältvärmet är 23 kJ/kg för bly, 205 kJ/kg för koppar, 334 kJ/kg för is och 397 kJ/kg för aluminium.'),
    U('smältvärmet ur ett diagram', FAS,
      '<p>Ett fast ämne med massan 0,50 kg värms. Diagrammet visar temperaturen mot den energi som ämnet har tagit upp.</p>'
      '{FIG}<p>Hur stort är ämnets smältvärme?</p>',
      Num(40 / 0.50, 'kJ/kg', 0.8),
      [S('Läs av hur mycket energi smältningen tar',
         P('Ämnet smälter där temperaturen står still vid 80 °C, från 30 kJ till 70 kJ.'),
         M('E=70\\ \\text{kJ}-30\\ \\text{kJ}=40\\ \\text{kJ}')),
       S(SMALT + ', lös ut \\(l_s\\)', M('l_s=\\dfrac{E}{m}=\\dfrac{40\\ \\text{kJ}}{0{,}50\\ \\text{kg}}=80\\ \\text{kJ/kg}'))],
      'Ämnets smältvärme är 80 kJ/kg.', 'Var står temperaturen still? Hur mycket energi tillförs under den delen?', 2,
      fig_energikurva(), formaga=('procedur', 'modellering')),
    U('isbitar som kyler saften', KEDJA,
      '<p>Mira vill kyla 0,30 kg saft från 25 °C till 0 °C med isbitar. Varje isbit väger 10 g och har temperaturen 0 °C. '
      'Räkna som om saften vore vatten, och bortse från glaset och omgivningen.</p>{FIG}'
      '<p>Hur många isbitar behövs minst?</p>',
      Antal(10),
      [givet('Saft: \\(m=0{,}30\\) kg, \\(c=4{,}18\\) kJ/(kg·K), \\(\\Delta T=25\\) K. Isbit: 0,010 kg, '
             '\\(l_s=334\\) kJ/kg. Sökt: minsta antal isbitar.'),
       S('Energin saften avger: \\(E=cm\\Delta T\\)', M('E=4{,}18\\cdot0{,}30\\cdot25\\ \\text{kJ}\\approx31{,}4\\ \\text{kJ}')),
       S('Energin en isbit tar upp: ' + SMALT, M('E_1=334\\cdot0{,}010\\ \\text{kJ}=3{,}34\\ \\text{kJ}'),
         P('Isbitarna har redan 0 °C, så de bara smälter.')),
       S('Antal isbitar', M('\\dfrac{31{,}4\\ \\text{kJ}}{3{,}34\\ \\text{kJ}}\\approx9{,}4'),
         P('Nio isbitar räcker inte. Det behövs tio, och då blir lite is kvar när saften har 0 °C.'))],
      'Det behövs minst 10 isbitar.', 'Hur mycket energi måste saften bli av med? Hur mycket tar en isbit upp?', 2,
      fig_saft(), formaga=('problemlösning', 'modellering'),
      kg='Vattnets specifika värmekapacitet är 4,18 kJ/(kg·K). Isens smältvärme är 334 kJ/kg.'),
    U('svetten under ett löppass', KEDJA,
      '<p>Under ett löppass bildar kroppen 500 W värme som måste bort. Anta att all värme förs bort genom att svett '
      'avdunstar från huden.</p><p>Hur mycket svett avdunstar under 30 minuter?</p>',
      Num(500 * 1800 / 2260e3, 'kg', 0.004),
      [givet('\\(P=500\\) W, \\(t=30\\ \\text{min}=1800\\) s, \\(l_å=2260\\) kJ/kg. Sökt: massan svett \\(m\\).'),
       S('Energi: \\(E=Pt\\)', M('E=500\\ \\text{W}\\cdot1800\\ \\text{s}=900\\,000\\ \\text{J}=900\\ \\text{kJ}')),
       S(FORANG + ', lös ut \\(m\\)', M('m=\\dfrac{E}{l_å}=\\dfrac{900\\ \\text{kJ}}{2260\\ \\text{kJ/kg}}\\approx0{,}40\\ \\text{kg}'),
         P('Det är ungefär 4 dl svett. Därför behöver man dricka under långa pass.'))],
      'Ungefär 0,40 kg svett avdunstar.', 'Hur mycket energi bildas på 30 minuter? Hur mycket energi tar varje kilogram svett?', 2,
      None, formaga=('problemlösning', 'modellering'), kg=KG_ANGA),
    U('kylmedlet i kylskåpet', FAS,
      '<p>I ett kylskåp pumpas ett kylmedel runt i rör. Inne i skåpet förångas kylmedlet, och på baksidan kondenserar det.</p>'
      '{FIG}<p>Varför blir det kallt inne i kylskåpet?</p>',
      Alt([('Kylmedlet tar upp energi från skåpet när det förångas', True,
            'Förångning kräver energi. Den tas från luften och maten i skåpet.'),
           ('Kylmedlet avger energi när det förångas', False, 'Vid förångning tas energi upp, den avges inte.'),
           ('Kylmedlet blir kallt när det kondenserar på baksidan', False,
            'Vid kondensationen avges energi. Därför är baksidan varm.'),
           ('Kylan pumpas in i skåpet från baksidan', False, 'Det är energi som flyttas, från insidan till baksidan.')]),
      [S('Förångning tar upp energi: \\(E=l_å m\\)', P('Inne i skåpet förångas kylmedlet. Energin som behövs tas från luften '
                                                       'och maten, som då blir kallare.')),
       S('Kondensation avger energi', P('På baksidan kondenserar kylmedlet och avger samma energi till rummet. Därför är '
                                        'gallret bakom kylskåpet varmt. Kylskåpet flyttar alltså energi inifrån och ut.'))],
      'Kylmedlet tar upp energi från skåpet när det förångas.', 'Tar ett ämne upp eller avger det energi när det förångas?', 2,
      fig_kylskap(), formaga=('begrepp', 'resonemang')),
]
