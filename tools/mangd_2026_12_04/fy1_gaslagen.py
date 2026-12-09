"""Fy1, Gaslagen (gaslagen). Tio uppgifter, sex på träningsnivå 1 och fyra på nivå 2 (2026-12-09).

Området hade 55 kort på nivå 1–2, och många var formelinsättningar med en instängd gas. Här finns andra sammanhang och
representationer: ett p–T-diagram för en gas i en stel behållare, fyra små p–V-diagram (flerval), fyra temperaturer i
olika enheter (flerval), en PET-flaska som skruvas igen på en fjälltopp, en ballong i frysen (flerval), en tabell för
luften i en cylinder med kolv, en syltburk som svalnar, en väderballong som stiger, ett p–V-diagram med en markerad punkt
och luften i ett klassrum. R slås upp i formelsamlingen och står inte i texten. Talen är valda så att 273 och 273,15 K
samt R = 8,31 och 8,314 ger samma svar med tre värdesiffror.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_densitet import lada
from .fy1_fjadrar import morkt, tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 6, None, 'gaslagen'
VARDESIFFROR = 2
BOYLE = 'Boyles lag'
TVT = 'Tryck, volym och temperatur'
ALLM = 'Allmänna gaslagen'
IDEAL = 'Ideala gaslagen och gasmängd'
KELV = 'Kelvin, tryck- och volymenheter'
GRA = '#4a5b6a'
NB = '\u00a0'
BOYLE_F = 'Boyles lag: \\(p_1V_1=p_2V_2\\)'
KONST_V = 'Konstant volym: \\(\\dfrac{p_1}{T_1}=\\dfrac{p_2}{T_2}\\)'
KONST_P = 'Konstant tryck: \\(\\dfrac{V_1}{T_1}=\\dfrac{V_2}{T_2}\\)'
ALLM_F = 'Allmänna gaslagen: \\(\\dfrac{p_1V_1}{T_1}=\\dfrac{p_2V_2}{T_2}\\)'
IDEAL_F = 'Allmänna gaslagen: \\(pV=nRT\\)'
KELVIN = 'Kelvin: \\(T=t+273\\)'


def rekt(x, y, b, h, fyll, kant=INK, w=1.8, rx=0):
    return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{rx}" fill="{fyll}" stroke="{kant}" stroke-width="{w}"/>'


# ------------------------------------------------------------------ figurer
def fig_pT():
    def extra(X, Y):
        return (linje((X(0), Y(0)), (X(150), Y(60)), ROD, 2.2, '6 5')
                + text(X(500), Y(0) + 38, 'T (K)', 14, 'end') + text(X(0) + 8, Y(220) - 12, 'p (kPa)', 14, 'start'))
    g = graf(420, 300, 0, 500, 0, 220, [(lambda T: 0.4 * T if T >= 150 else None, ROD)],
             [(v, str(v) if v % 100 == 0 else '') for v in range(0, 501, 50)],
             [(v, str(v) if v % 40 == 0 else '') for v in range(0, 221, 20)], xnamn='', ynamn='',
             marg=(50, 24, 34, 46), extra=extra,
             etikett='Diagram över trycket mot temperaturen i kelvin för en gas i en stel behållare. Linjen går rakt och '
                     'skulle gå genom origo om den förlängdes. Vid 500 K är trycket 200 kPa.')
    return morkt(g)


def mini_pV(x0, y0, namn, f, w=150, h=96):
    ut = linje((x0, y0 + h), (x0 + w, y0 + h), INK, 1.4) + linje((x0, y0 + h), (x0, y0), INK, 1.4)
    ut += text(x0 + w, y0 + h + 16, 'V', 13, 'end', INK) + text(x0 + 6, y0 + 4, 'p', 13, 'start', INK)
    p = ' '.join(f'{x0 + 6 + a * (w - 12):.1f},{y0 + h - f(a) * (h - 12):.1f}' for a in [i / 60 for i in range(61)])
    ut += f'<polyline points="{p}" fill="none" stroke="{BLA}" stroke-width="2.6" stroke-linejoin="round"/>'
    return ut + text(x0 - 14, y0 + 10, namn, 16, 'middle', ROD, True)


def fig_fyra_pV():
    ut = (mini_pV(40, 20, 'A', lambda a: min(1.0, 0.12 / (a + 0.08)))
          + mini_pV(260, 20, 'B', lambda a: 0.05 + 0.85 * a)
          + mini_pV(40, 160, 'C', lambda a: 0.9 - 0.85 * a)
          + mini_pV(260, 160, 'D', lambda a: 0.55))
    return svg(440, 290, 'Fyra diagram med trycket p mot volymen V. A: en kurva som är brant vid små volymer och planar ut, '
                         'trycket halveras när volymen fördubblas. B: en rät linje uppåt. C: en rät linje nedåt. '
                         'D: en vågrät linje.', ut)


def flaska(x, y, hoptryckt):
    midja = 10 if hoptryckt else 0
    kropp = (f'<path d="M{x - 26} {y + 40} L{x - 26 + midja} {y + 100} L{x - 26} {y + 160} Q{x - 26} {y + 172} {x - 14} {y + 172} '
             f'L{x + 14} {y + 172} Q{x + 26} {y + 172} {x + 26} {y + 160} L{x + 26 - midja} {y + 100} L{x + 26} {y + 40} '
             f'Q{x + 26} {y + 24} {x + 8} {y + 14} L{x - 8} {y + 14} Q{x - 26} {y + 24} {x - 26} {y + 40} Z" '
             f'fill="#e8f2fb" stroke="{INK}" stroke-width="1.8"/>')
    return kropp + rekt(x - 9, y, 18, 14, ROD, INK, 1.4, 2)


def fig_flaska():
    ut = (flaska(105, 10, False) + text(105, 206, f'fjälltoppen: 72{NB}kPa', 13, 'middle', INK, True)
          + flaska(315, 10, True) + text(315, 206, f'dalen: 100{NB}kPa', 13, 'middle', INK, True)
          + text(105, 226, f'1,5{NB}liter luft', 13, 'middle', BLA, True) + text(315, 226, '? liter luft', 13, 'middle', BLA, True))
    return svg(420, 240, 'Till vänster en stängd PET-flaska på en fjälltopp där lufttrycket är 72 kPa. Den innehåller 1,5 '
                         'liter luft. Till höger samma flaska nere i dalen där lufttrycket är 100 kPa. Flaskan är hoptryckt.', ut)


def fig_frys():
    ut = (f'<ellipse cx="100" cy="90" rx="44" ry="54" fill="#e87ba0" stroke="{INK}" stroke-width="1.8"/>'
          + linje((100, 144), (100, 168), INK, 1.4) + text(100, 196, f'rummet: 20{NB}°C', 13, 'middle', INK, True)
          + rekt(230, 20, 160, 160, '#eef6ff', INK, 2, 8) + rekt(240, 30, 140, 140, '#f8fbff', '#9ab8d6', 1.4, 4)
          + text(310, 110, '?', 40, 'middle', '#9ab8d6', True)
          + text(310, 196, f'frysen: −18{NB}°C', 13, 'middle', INK, True)
          + linje((156, 100), (214, 100), GRA, 2) + '<path d="M222 100 L210 94 L210 106 Z" fill="#4a5b6a"/>')
    return svg(420, 210, 'En uppblåst ballong i ett rum med temperaturen 20 °C läggs i en frys med temperaturen −18 °C.', ut)


def fig_burk():
    ut = (rekt(140, 40, 140, 26, '#c8372d', INK, 1.8, 4)
          + f'<path d="M150 66 L150 210 Q150 226 166 226 L254 226 Q270 226 270 210 L270 66 Z" fill="#f6e3e8" stroke="{INK}" stroke-width="1.8"/>'
          + f'<path d="M152 120 L268 120 L268 210 Q268 224 254 224 L166 224 Q152 224 152 210 Z" fill="#b8324f"/>'
          + text(210, 102, 'luft', 14, 'middle', INK, True) + text(210, 180, 'sylt', 14, 'middle', '#fff', True)
          + text(300, 70, f'stängd vid 90{NB}°C', 13, 'start', INK, True)
          + text(300, 90, f'och 100{NB}kPa', 13, 'start', INK, True)
          + text(300, 200, f'svalnar till 20{NB}°C', 13, 'start', BLA, True))
    return svg(420, 240, 'En syltburk med lock. Ovanför sylten finns luft. Locket skruvades på vid 90 °C och 100 kPa, och '
                         'burken svalnar till 20 °C.', ut)


def fig_vaderballong():
    ut = (f'<rect x="10" y="200" width="400" height="30" fill="#dfe6d8"/>'
          + f'<ellipse cx="100" cy="150" rx="26" ry="32" fill="#f4f4f0" stroke="{INK}" stroke-width="1.8"/>'
          + linje((100, 182), (100, 200), INK, 1.4)
          + text(100, 56, 'marken', 13, 'middle', INK, True)
          + text(100, 74, f'100{NB}kPa, 15{NB}°C', 13, 'middle', INK)
          + text(100, 92, f'4,0{NB}m³', 13, 'middle', BLA, True)
          + f'<ellipse cx="300" cy="80" rx="58" ry="66" fill="#f4f4f0" stroke="{INK}" stroke-width="1.8"/>'
          + linje((300, 146), (300, 170), INK, 1.4) + rekt(292, 170, 16, 12, GRA, INK, 1.2)
          + text(300, 76, 'V = ?', 16, 'middle', BLA, True)
          + text(372, 172, f'26{NB}kPa', 13, 'start', INK) + text(372, 190, f'−50{NB}°C', 13, 'start', INK)
          + linje((160, 160), (230, 110), GRA, 1.6, '5 4'))
    return svg(420, 240, 'En väderballong på marken har volymen 4,0 kubikmeter vid 100 kPa och 15 °C. Högre upp är trycket '
                         '26 kPa och temperaturen −50 °C. Där är ballongen större, och volymen är okänd.', ut)


def fig_pV():
    def extra(X, Y):
        return (linje((X(2.0), Y(0)), (X(2.0), Y(150)), GRA, 1.4, '5 4') + linje((X(0), Y(150)), (X(2.0), Y(150)), GRA, 1.4, '5 4')
                + f'<circle cx="{X(2.0):.1f}" cy="{Y(150):.1f}" r="5" fill="{ROD}"/>'
                + rekt(round(X(2.0) + 7), round(Y(150) - 26), 150, 22, '#fff', '#fff', 0, 3)
                + text(X(2.0) + 10, Y(150) - 10, f'(2,0{NB}liter; 150{NB}kPa)', 13, 'start', ROD, True)
                + text(X(6), Y(0) + 38, 'V (liter)', 14, 'end') + text(X(0) + 8, Y(400) - 12, 'p (kPa)', 14, 'start'))
    g = graf(420, 300, 0, 6, 0, 400, [(lambda V: 300 / V if V >= 0.75 else None, BLA)],
             [(v, str(v)) for v in range(0, 7)], [(v, str(v) if v % 100 == 0 else '') for v in range(0, 401, 50)],
             xnamn='', ynamn='', marg=(50, 24, 34, 46), extra=extra,
             etikett='Diagram över trycket mot volymen för en instängd gas vid konstant temperatur. Kurvan går genom den '
                     'markerade punkten där volymen är 2,0 liter och trycket 150 kPa.')
    return morkt(g)


def fig_klassrum():
    ut = lada(80, 70, 220, 90, 110, '#eef4fc', '#dfeaf7', '#cddff3')
    ut += (text(190, 184, f'8,0{NB}m', 14, 'middle', INK, True) + text(352, 140, f'6,0{NB}m', 14, 'start', INK, True)
           + text(70, 120, f'3,0{NB}m', 14, 'end', INK, True) + text(190, 120, 'klassrummet', 14, 'middle', GRA, True))
    return svg(420, 200, 'Ett klassrum som ett rätblock. Längden är 8,0 m, bredden 6,0 m och höjden 3,0 m.', ut)


TEMPERATURER = tabell(['Kort', 'Temperatur'], [['1', f'300{NB}K'], ['2', f'20{NB}°C'], ['3', f'30{NB}°C'], ['4', f'290{NB}K']])
KOLV = tabell(['Tillfälle', 'Volym', 'Tryck'],
              [['A', f'2,0{NB}liter', f'150{NB}kPa'], ['B', f'3,0{NB}liter', f'100{NB}kPa'], ['C', f'5,0{NB}liter', '?']])

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('p–T-diagrammet för en stel behållare', TVT,
      '<p>Diagrammet visar trycket i en gas i en stel behållare vid olika temperaturer. Den streckade delen visar hur '
      'linjen skulle fortsätta mot lägre temperaturer.</p>{FIG}<p>Vid vilken temperatur är trycket 80 kPa?</p>',
      Num(200, 'K', 2),
      [S('Läs av diagrammet', P('Gå vågrätt från 80 kPa till linjen och sedan lodrätt ned till T-axeln. Där står 200 K.')),
       S('Kontroll med konstant volym: \\(\\dfrac{p}{T}\\) är konstant',
         M('\\dfrac{200\\ \\text{kPa}}{500\\ \\text{K}}=0{,}40\\ \\text{kPa/K}'),
         M('T=\\dfrac{80\\ \\text{kPa}}{0{,}40\\ \\text{kPa/K}}=200\\ \\text{K}'))],
      'Trycket är 80 kPa vid 200 K.', 'Gå vågrätt från 80 på p-axeln till linjen.', 1,
      fig_pT(), formaga=('procedur', 'begrepp')),
    U('vilket p–V-diagram som visar Boyles lag', BOYLE,
      '<p>En instängd gas pressas ihop långsamt, så att temperaturen inte ändras.</p>{FIG}'
      '<p>Vilket diagram visar hur trycket beror på volymen?</p>',
      Alt([('Diagram A', True, 'När volymen fördubblas halveras trycket. Kurvan planar ut men når aldrig noll.'),
           ('Diagram B', False, 'B visar att trycket ökar när volymen ökar. Det är tvärtom för en instängd gas.'),
           ('Diagram C', False, 'Trycket minskar när volymen ökar, men inte längs en rät linje. Då skulle trycket bli noll vid en '
                        'ändlig volym.'),
           ('Diagram D', False, 'Trycket ändras när volymen ändras, så linjen kan inte vara vågrät.')]),
      [S(BOYLE_F, P('Produkten \\(pV\\) är konstant. Om volymen blir dubbelt så stor blir trycket hälften så stort.')),
       S('Jämför diagrammen', P('Bara kurvan A har den formen: brant vid små volymer och allt flackare vid stora. B, C och D '
                                'stämmer inte med att \\(pV\\) är konstant.'))],
      'Diagram A visar Boyles lag.', 'Vad händer med trycket om volymen fördubblas?', 1,
      fig_fyra_pV(), formaga=('begrepp',)),
    U('vilken temperatur som är högst', KELV,
      '<p>Fyra kort visar var sin temperatur.</p>' + TEMPERATURER + '<p>Vilket kort visar den högsta temperaturen?</p>',
      Alt([('Kort 1: 300 K', False, '300 K är 27 °C. Det är lägre än 30 °C.'),
           ('Kort 2: 20 °C', False, '20 °C är 293 K, alltså lägre än både 300 K och 30 °C.'),
           ('Kort 3: 30 °C', True, '30 °C är 303 K, högst av de fyra.'),
           ('Kort 4: 290 K', False, '290 K är bara 17 °C.')]),
      [S(KELVIN, P('Gör om alla temperaturer till kelvin, så att de går att jämföra.'),
         M('20\\ ^\\circ\\text{C}=293\\ \\text{K}\\qquad 30\\ ^\\circ\\text{C}=303\\ \\text{K}')),
       S('Jämför', P('Temperaturerna är 300 K, 293 K, 303 K och 290 K. Kort 3 med 30 °C har den högsta temperaturen.'))],
      'Kort 3 (30 °C) visar den högsta temperaturen.', 'Gör om alla fyra till samma enhet först.', 1,
      None, formaga=('procedur', 'begrepp')),
    U('PET-flaskan från fjälltoppen', BOYLE,
      '<p>Moa dricker ur en PET-flaska på en fjälltopp och skruvar sedan på korken. Lufttrycket där är 72 kPa, och flaskan '
      'innehåller 1,5 liter luft. Nere i dalen är lufttrycket 100 kPa, och flaskan har tryckts ihop. Temperaturen är '
      'densamma.</p>{FIG}<p>Hur stor volym har luften i flaskan nere i dalen?</p>',
      Num(72 * 1.5 / 100, 'liter', 0.011),
      [givet('\\(p_1=72\\) kPa, \\(V_1=1{,}5\\) liter, \\(p_2=100\\) kPa. Temperaturen och luftmängden är oförändrade. '
             'Sökt: \\(V_2\\).'),
       S(BOYLE_F, P('Flaskan är mjuk, så luften inuti får samma tryck som luften utanför.'),
         M('V_2=\\dfrac{p_1V_1}{p_2}=\\dfrac{72\\ \\text{kPa}\\cdot1{,}5\\ \\text{liter}}{100\\ \\text{kPa}}\\approx1{,}1\\ \\text{liter}'))],
      'Luften har volymen ungefär 1,1 liter.', 'Trycket ökar. Blir volymen större eller mindre?', 1,
      fig_flaska(), formaga=('procedur', 'modellering')),
    U('ballongen i frysen', TVT,
      '<p>En uppblåst ballong läggs i frysen en stund.</p>{FIG}<p>Vad händer med ballongen?</p>',
      Alt([('Den krymper, eftersom luften i den blir kallare', True,
            'Trycket i ballongen är ungefär lika stort som utanför. Vid lägre temperatur tar luften då mindre plats.'),
           ('Den växer, eftersom kall luft är tyngre', False, 'Luften blir tätare när den kyls, alltså tar den mindre plats.'),
           ('Den ändras inte, eftersom ingen luft kommer ut', False,
            'Luftmängden är densamma, men volymen beror också på temperaturen.'),
           ('Den spricker, eftersom trycket inuti ökar', False, 'Trycket ökar inte när luften kyls. Molekylerna rör sig '
                                                              'långsammare.')]),
      [S(KONST_P, P('Ballongens gummi är mjukt, så trycket i ballongen är ungefär detsamma hela tiden. Volymen är då '
                    'proportionell mot temperaturen i kelvin.')),
       S('Vad händer i frysen', P('Temperaturen sjunker från 293 K till 255 K. Volymen blir ungefär \\(255/293\\approx0{,}87\\) '
                                  'av den ursprungliga, så ballongen krymper. När den värms igen växer den tillbaka.'))],
      'Ballongen krymper.', 'Trycket i ballongen är ungefär detsamma. Hur beror volymen då på temperaturen?', 1,
      fig_frys(), formaga=('begrepp', 'resonemang')),
    U('cylindern med kolv i en tabell', BOYLE,
      '<p>Luft är instängd i en cylinder med en kolv. Tabellen visar volym och tryck vid tre tillfällen. Temperaturen är '
      'densamma hela tiden.</p>' + KOLV + '<p>Hur stort är trycket vid tillfälle C?</p>',
      Num(2.0 * 150 / 5.0, 'kPa', 0.6),
      [givet('A: \\(V=2{,}0\\) liter och \\(p=150\\) kPa. C: \\(V=5{,}0\\) liter. Sökt: trycket vid C.'),
       S('Boyles lag: \\(pV\\) är konstant', M('pV=2{,}0\\ \\text{liter}\\cdot150\\ \\text{kPa}=300\\ \\text{kPa}\\cdot\\text{liter}'),
         P('Kontroll med B: \\(3{,}0\\cdot100=300\\). Produkten är densamma.')),
       S('Lös ut trycket vid C', M('p_C=\\dfrac{300\\ \\text{kPa}\\cdot\\text{liter}}{5{,}0\\ \\text{liter}}=60\\ \\text{kPa}'))],
      'Trycket vid C är 60 kPa.', 'Multiplicera volym och tryck vid A och vid B. Vad ser du?', 1,
      None, formaga=('procedur',)),
    U('syltburken som svalnar', TVT,
      '<p>Varm sylt hälls i en burk, och locket skruvas på. Luften ovanför sylten har då temperaturen 90 °C och trycket '
      '100 kPa. Burken svalnar sedan till 20 °C.</p>{FIG}<p>Hur stort blir trycket i luften i burken?</p>',
      Num(100 * 293 / 363, 'kPa', 0.8),
      [givet('\\(p_1=100\\) kPa, \\(T_1=90+273=363\\) K, \\(T_2=20+273=293\\) K. Luftens volym ändras inte. Sökt: \\(p_2\\).'),
       S(KONST_V, M('p_2=p_1\\cdot\\dfrac{T_2}{T_1}=100\\ \\text{kPa}\\cdot\\dfrac{293\\ \\text{K}}{363\\ \\text{K}}\\approx81\\ \\text{kPa}')),
       S('Vad det betyder', P('Trycket i burken blir lägre än lufttrycket utanför, och locket sugs fast. Därför kan det vara '
                              'svårt att öppna burken, och locket ger ett plopp när luft kommer in.'))],
      'Trycket blir ungefär 81 kPa.', 'Gör om båda temperaturerna till kelvin.', 2,
      fig_burk(), formaga=('procedur', 'modellering')),
    U('väderballongen som stiger', ALLM,
      '<p>En väderballong har volymen 4,0 m³ på marken, där trycket är 100 kPa och temperaturen 15 °C. Ballongen stiger '
      'till en höjd där trycket är 26 kPa och temperaturen −50 °C. Ingen gas läcker ut.</p>{FIG}'
      '<p>Hur stor volym har ballongen där?</p>',
      Num(4.0 * (100 / 26) * (223.15 / 288.15), 'm³', 0.12),
      [givet('\\(p_1=100\\) kPa, \\(V_1=4{,}0\\ \\text{m}^3\\), \\(T_1=15+273=288\\) K, \\(p_2=26\\) kPa, '
             '\\(T_2=-50+273=223\\) K. Sökt: \\(V_2\\).'),
       S(ALLM_F, P('Både trycket och temperaturen ändras, så alla tre storheterna behövs.'),
         M('V_2=V_1\\cdot\\dfrac{p_1}{p_2}\\cdot\\dfrac{T_2}{T_1}'),
         M('V_2=4{,}0\\ \\text{m}^3\\cdot\\dfrac{100}{26}\\cdot\\dfrac{223}{288}\\approx12\\ \\text{m}^3')),
       S('Rimlighet', P('Det lägre trycket gör ballongen ungefär fyra gånger större, men kylan krymper den lite. Därför blir '
                        'den ungefär tre gånger så stor.'))],
      'Ballongen har volymen ungefär 12 m³.', 'Ändras trycket, volymen och temperaturen? Välj en formel med alla tre.', 2,
      fig_vaderballong(), formaga=('procedur', 'modellering')),
    U('p–V-diagrammet med en markerad punkt', BOYLE,
      '<p>Diagrammet visar trycket i en instängd gas mot volymen. Temperaturen är densamma hela tiden.</p>{FIG}'
      '<p>Hur stor är volymen när trycket är 250 kPa?</p>',
      Num(300 / 250, 'liter', 0.012),
      [givet('Punkten på kurvan: \\(V_1=2{,}0\\) liter och \\(p_1=150\\) kPa. \\(p_2=250\\) kPa. Sökt: \\(V_2\\).'),
       S(BOYLE_F, M('V_2=\\dfrac{p_1V_1}{p_2}=\\dfrac{150\\ \\text{kPa}\\cdot2{,}0\\ \\text{liter}}{250\\ \\text{kPa}}=1{,}2\\ \\text{liter}')),
       S('Kontroll i diagrammet', P('Vid 250 kPa ligger kurvan strax över 1 liter, vilket stämmer med 1,2 liter.'))],
      'Volymen är 1,2 liter.', 'Använd den markerade punkten. Vad gäller för produkten \\(pV\\) längs hela kurvan?', 2,
      fig_pV(), formaga=('procedur', 'begrepp')),
    U('luften i klassrummet', IDEAL,
      '<p>Ett klassrum är 8,0 m långt, 6,0 m brett och 3,0 m högt. Luften har temperaturen 20 °C och trycket 100 kPa.</p>{FIG}'
      '<p>Hur många mol luft finns i klassrummet?</p>',
      Num(100e3 * 144 / (8.314 * 293.15), 'mol', 59),
      [givet('\\(V=8{,}0\\cdot6{,}0\\cdot3{,}0\\ \\text{m}^3=144\\ \\text{m}^3\\), \\(p=100\\ \\text{kPa}=1{,}00\\cdot10^5\\) Pa, '
             '\\(T=20+273=293\\) K, \\(R=8{,}31\\ \\text{J}/(\\text{mol}\\cdot\\text{K})\\) (formelsamlingen). Sökt: substansmängden \\(n\\).'),
       S(IDEAL_F + ' ger \\(n=\\dfrac{pV}{RT}\\)',
         M('n=\\dfrac{1{,}00\\cdot10^5\\ \\text{Pa}\\cdot144\\ \\text{m}^3}{8{,}31\\ \\text{J}/(\\text{mol}\\cdot\\text{K})\\cdot293\\ \\text{K}}'),
         M('n\\approx5{,}9\\cdot10^3\\ \\text{mol}'))],
      'Det finns ungefär 5 900 mol luft i klassrummet.', 'Räkna först ut rummets volym i m³ och temperaturen i kelvin.', 2,
      fig_klassrum(), formaga=('procedur', 'modellering')),
]
