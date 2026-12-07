"""Ma2c (ma2): tolv nya A-uppgifter i de områden som hade minst A-uppgifter, 7 december 2026.

Varje uppgift är handskriven i lärarens stil: kort situation, direkt uppmaning, egna tal och sammanhang.
Inga uppgifter är kopierade från nationella prov. Facit följer agent/FACITMALL.md (pq-formeln, aldrig abc).
Alla svar kontrolleras här med en oberoende metod. Se agent/A_UPPGIFTER_MA2C_2026-12-07.md.

  python tools/bygg-a-uppgifter-ma2c-2026-12-07.py [--skriv] [--varianter fil.json]
"""
import itertools
import json
import math
import statistics as st
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import (m, mt, al, p, li, del_, Plot, svg, tt, linje, polygon, rekt, cirkel,  # noqa: E402
                               BLA, ORA, GRON, GRA, INK, ROD, LJUS)

BANK = 'uppgifterma2.js'
VARIANTER = {}
K2C = ['2b', '2c']
K2ABC = ['2a', '2b', '2c']
# Rutnät som syns vid kopiering (FELMONSTER_OCH_BESLUT 2026-12-01): #A29EA8, bredd 1,2; stödlinjer #BDB9C2.
RUT, STOD = '#A29EA8', '#BDB9C2'


def tabell(huvud, rader, bredd=360):
    th = ''.join(f'<th scope="col">{h}</th>' for h in huvud)
    tr = ''.join('<tr><th scope="row">' + r[0] + '</th>'
                 + ''.join(f'<td style="white-space:nowrap;text-align:right">{c}</td>' for c in r[1:]) + '</tr>'
                 for r in rader)
    return (f'<table class="data" style="width:100%;max-width:{bredd}px"><thead><tr>{th}</tr></thead>'
            f'<tbody>{tr}</tbody></table>')


def flera(q, ratt, etiketter, struktur, kg):
    """Ett kort med flera svarsfält (inga delkort)."""
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt),
             tolerans=[1e-9] * len(ratt), svarsstruktur=struktur, svarEtiketter=list(etiketter))
    if struktur == 'mängd':
        q['antalSvar'] = len(ratt)
    q['kgInstruktion'] = kg
    return q


def sx(v):
    return st.stdev(v)


# ================================================================ T1: körkort och program, omvänd andel (tabeller_diagram)
def t1(uid):
    yrke, korkY, korkH = Fr(40, 100), Fr(75, 100), Fr(30, 100)
    andel = yrke * korkY / (yrke * korkY + (1 - yrke) * korkH)
    assert andel == Fr(5, 8)
    intro = p('På en gymnasieskola går 40 % av eleverna på ett yrkesprogram och resten på ett högskoleförberedande '
              'program. Av eleverna på yrkesprogrammen har 75 % körkort, medan 30 % av de övriga eleverna har körkort.')
    tab = tabell(['', 'Körkort', 'Inte körkort', 'Summa'],
                 [['Yrkesprogram', '300', '100', '400'], ['Högskoleförberedande', '180', '420', '600'],
                  ['Summa', '480', '520', '1 000']], 420)
    steg = [
        li('Räkna med ett tänkt antal elever, till exempel 1 000',
           p('Andelarna gäller oavsett hur många elever skolan har, så ett jämnt antal gör det lätt att räkna.'),
           al(r'\text{Yrkesprogram: }0{,}40\cdot1\,000=400', r'\text{Högskoleförberedande: }1\,000-400=600')),
        li(r'Antal med körkort i varje grupp: \(\text{delen}=\text{andelen}\cdot\text{det hela}\)',
           al(r'0{,}75\cdot400=300', r'0{,}30\cdot600=180')),
        li('Ställ upp en tabell och summera dem som har körkort', tab, mt(r'300+180=480')),
        li(r'Nu är det hela de 480 eleverna med körkort: \(\text{andelen}=\dfrac{\text{delen}}{\text{det hela}}\)',
           mt(r'\frac{300}{480}=0{,}625=62{,}5\ \%')),
        li('Rimlighet', p('Yrkeseleverna är färre än hälften av alla elever, men de är i majoritet bland dem som har '
                          'körkort, eftersom så mycket större andel av dem har körkort.')),
    ]
    d = del_('Hur stor andel av eleverna som har körkort går på ett yrkesprogram?', steg, '62,5 %', '',
             62.5, 'A', 4, (0, 1, 1), tol=0.05, enhet='%', ai=3,
             ratt_txt=['62,5', '62.5', '62,5 %', '63'], fel=['30', '48', '75', '40'])
    return H.bygg(uid, 4, 'tabeller_diagram', 'Procent och jämförelser i tabeller och diagram', intro, [d],
                  ('problemlösning', 'begrepp'), True, False,
                  'Tänk dig att skolan har 1 000 elever. Hur många av dem har körkort, och hur många av dessa går på ett '
                  'yrkesprogram?', VARIANTER, kurs=K2ABC)


# ================================================================ T2: saknat antal i en tabell med medelvärden (tabeller_diagram)
def t2(uid):
    n = 18
    assert Fr(25 * 148 + 30 * 164 + n * 170, 10 * (55 + n)) == 16
    tab = tabell(['Klass', 'Antal elever', 'Medelpoäng'],
                 [['A', '25', '14,8'], ['B', '30', '16,4'], ['C', '?', '17,0']], 340)
    intro = (p('I tabellen visas medelpoängen på ett gemensamt prov för tre klasser. Antalet elever i klass C har '
               'fallit bort ur tabellen.') + tab
             + p('Medelpoängen för alla elever i de tre klasserna tillsammans var 16,0.'))
    steg = [
        li(r'Poängsumman i en klass: \(\text{summa}=\text{medelvärde}\cdot\text{antal}\)',
           al(r'\text{Klass A: }14{,}8\cdot25=370', r'\text{Klass B: }16{,}4\cdot30=492')),
        li(r'Kalla antalet elever i klass C för \(n\)',
           p(r'Klass C har poängsumman \(17{,}0\,n\). Det finns \(25+30+n=55+n\) elever totalt.'),
           mt(r'\text{Total poängsumma: }370+492+17n=862+17n')),
        li(r'Medelpoängen för alla: \(\dfrac{\text{total summa}}{\text{totalt antal}}=16{,}0\)',
           al(r'\frac{862+17n}{55+n}=16', r'862+17n=16(55+n)', r'862+17n=880+16n', r'n=18')),
        li('Kontroll', mt(r'\frac{862+17\cdot18}{55+18}=\frac{1\,168}{73}=16{,}0')),
    ]
    d = del_('Hur många elever går i klass C?', steg, '18 elever', '', 18, 'A', 4, (0, 1, 1), tol=0, ai=3,
             ratt_txt=['18'], fel=['17', '20', '25'])
    return H.bygg(uid, 4, 'tabeller_diagram', 'Avläsa tabeller och diagram', intro, [d], ('problemlösning', 'procedur'),
                  True, False, 'Hur stor är poängsumman i klass A och klass B? Kalla antalet elever i klass C för n och '
                  'ställ upp ett uttryck för medelpoängen för alla elever.', VARIANTER, kurs=K2ABC)


# ================================================================ R1: elbilar och bensinbilar, två regressionslinjer
def r1(uid):
    ar = list(range(2020, 2026))
    el = [12, 19, 25, 33, 38, 46]
    be = [95, 88, 84, 75, 70, 63]
    xs = list(range(6))

    def reg(ys):
        mx, my = Fr(sum(xs), 6), Fr(sum(ys), 6)
        k = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
        return k, my - k * mx

    k1, m1 = reg(el)
    k2, m2 = reg(be)
    assert (round(float(k1), 3), round(float(m1), 2), round(float(k2), 3), round(float(m2), 2)) == (6.714, 12.05, -6.371, 95.10)
    el2028 = float(k1 * 8 + m1)
    xs_ = float((m2 - m1) / (k1 - k2))
    assert round(el2028, 1) == 65.8 and 6.3 < xs_ < 6.4
    assert k1 * 6 + m1 < k2 * 6 + m2 and k1 * 7 + m1 > k2 * 7 + m2   # 2026 fler bensinbilar, 2027 fler elbilar

    def fig(facit):
        x1 = 2028.6 if facit else 2025.6
        P = Plot(2019.4, x1, 0, 100, W=430, H=300, ml=46, mb=40)
        P.axlar(xt=range(2020, int(x1) + 1), yt=range(0, 101, 20), xlabel='år', ylabel='tusental')
        if facit:
            P.kurva(lambda v: float(k1) * (v - 2020) + float(m1), color=BLA, w=2)
            P.kurva(lambda v: float(k2) * (v - 2020) + float(m2), color=ORA, w=2)
            ys_ = float(k1) * xs_ + float(m1)
            P.streck(2020 + xs_, 0, 2020 + xs_, ys_, GRA)
            P.punkt(2020 + xs_, ys_, '', color=INK)
            P.text(2020 + xs_ + 0.12, 9, '≈ 2026,35', INK, 13, 'start', True)
        for a, b, c in zip(ar, el, be):
            P.ut.append(cirkel(P.X(a), P.Y(b), 5, BLA))
            P.ut.append(f'<rect x="{P.X(a) - 5:.1f}" y="{P.Y(c) - 5:.1f}" width="10" height="10" fill="{ORA}" stroke="#fff"/>')
        P.text(2023.3, 90, 'bensinbilar', ORA, 14, 'start', True)
        P.text(2023.2, 18, 'elbilar', BLA, 14, 'start', True)
        lab = ('Diagram över sålda bilar i tusental 2020–2025. Elbilarna (blå cirklar) ökar från 12 till 46 och '
               'bensinbilarna (orange kvadrater) minskar från 95 till 63.')
        if facit:
            lab += ' Regressionslinjerna är utdragna till 2028 och skär varandra vid x ≈ 6,35, alltså en bit in i 2026.'
        return P.svg(lab)

    tab = tabell(['År', 'Elbilar (tusental)', 'Bensinbilar (tusental)'],
                 [[str(a), str(b), str(c)] for a, b, c in zip(ar, el, be)], 380)
    intro = (p('I tabellen visas hur många nya elbilar och bensinbilar som såldes i en region åren 2020–2025.') + tab
             + fig(False))
    gg = li('Linjär regression i GeoGebra',
            p('Öppna Kalkylblad. Skriv x = 0, 1, …, 5 (år efter 2020) i kolumn A och antalet bilar i kolumn B. Markera '
              'kolumnerna, välj Tvåvariabelanalys och sedan Linjär som regressionsmodell.'))
    steg_a = [
        gg,
        li(r'Regressionslinjen för elbilarna: \(y=kx+m\)', mt(r'y\approx6{,}714x+12{,}05'),
           p(r'Här är \(x\) antal år efter 2020 och \(y\) antal elbilar i tusental.')),
        li(r'År 2028 motsvarar \(x=8\)', mt(r'y\approx6{,}714\cdot8+12{,}05\approx65{,}8')),
    ]
    steg_b = [
        gg,
        li('Regressionslinjer för båda bilsorterna', al(r'\text{Elbilar: }y\approx6{,}714x+12{,}05',
                                                        r'\text{Bensinbilar: }y\approx-6{,}371x+95{,}10')),
        li('Sätt uttrycken lika för att hitta när försäljningen är lika stor',
           al(r'6{,}714x+12{,}05=-6{,}371x+95{,}10', r'13{,}085x=83{,}05', r'x\approx6{,}35'), fig(True)),
        li(r'\(x\approx6{,}35\) betyder en bit in i år 2026',
           p('Linjerna skär varandra en bit in i 2026. Kontrollera hela år:'),
           al(r'x=6:\ \ 52{,}3\ \text{elbilar},\ \ 56{,}9\ \text{bensinbilar}',
              r'x=7:\ \ 59{,}0\ \text{elbilar},\ \ 50{,}5\ \text{bensinbilar}')),
        li('Tolka', p('År 2027 är första hela året då modellerna ger fler elbilar än bensinbilar. Prognosen bygger på '
                      'att utvecklingen fortsätter linjärt, vilket är osäkert.')),
    ]
    delar = [
        del_('Hur många tusen elbilar säljs år 2028 enligt en linjär modell som anpassas till värdena?', steg_a,
             'Ungefär 65,8 tusen elbilar', 'Gör linjär regression i GeoGebra med x = antal år efter 2020.',
             round(el2028, 1), 'C', 3, (0, 1, 0), tol=0.05, ai=2, ratt_txt=['65,8', '65.8', '65,76'], fel=['59,0', '72,5', '66']),
        del_('Anta att både elbilarna och bensinbilarna följer var sin linjär modell. Vilket år säljs det för första '
             'gången fler elbilar än bensinbilar?', steg_b, '2027',
             'Gör en linjär regression för varje bilsort och ta reda på när linjerna skär varandra. Tänk på vad '
             'x-värdet betyder i år.', 2027, 'A', 5, (0, 0, 2), tol=0, ai=3, ratt_txt=['2027'], fel=['2026', '2028', '6,35']),
    ]
    q = H.bygg(uid, 4, 'linjar_regression', 'Bestämma och använda regressionsmodellen', intro, delar,
               ('modellering', 'procedur', 'problemlösning'), True, True,
               'Gör linjär regression i GeoGebra för båda bilsorterna, med x = antal år efter 2020.', VARIANTER, kurs=K2C)
    q['spelDelar'][0]['kgInstruktion'] = 'Avrunda till en decimal.'
    return q


# ================================================================ S1: minsta standardavvikelse (standardavvikelse)
def s1(uid):
    tre = [3, 7, 9]
    tab = {v: sx(tre + [v]) for v in range(0, 13)}
    best = min(tab, key=tab.get)
    assert best == 6 and st.median(tre) == 7 and abs(st.mean(tre) - 19 / 3) < 1e-12
    assert round(tab[5], 2) == 2.58 and round(tab[6], 2) == 2.50 and round(tab[7], 2) == 2.52
    intro = p('Ali, Bea och Cleo har läst 3, 7 respektive 9 böcker under sommarlovet. Dina har också läst några böcker.')
    steg = [
        li('Standardavvikelsen mäter hur mycket värdena avviker från medelvärdet',
           p('Dinas värde ger minst ny spridning om det ligger så nära de andras medelvärde som möjligt. Ett värde exakt '
             'lika med medelvärdet ändrar inte medelvärdet och avviker inte alls från det.')),
        li(r'Medelvärdet av de tre värdena: \(\bar x=\dfrac{\text{summan}}{\text{antalet}}\)',
           mt(r'\bar x=\frac{3+7+9}{3}=\frac{19}{3}\approx6{,}33')),
        li('Närmaste heltal är 6, inte medianen 7', p('Pröva de närmaste heltalen i GeoGebra (Envariabelanalys, raden s):'),
           al(r'3,\,5,\,7,\,9:\quad s\approx2{,}58', r'3,\,6,\,7,\,9:\quad s=2{,}50', r'3,\,7,\,7,\,9:\quad s\approx2{,}52')),
        li('Slutsats', p('Standardavvikelsen blir minst när Dina har läst 6 böcker. Det är lätt att tro att 7 är bäst, '
                         'eftersom 7 är medianen, men det är avståndet till medelvärdet som avgör.')),
    ]
    d = del_('Hur många böcker ska Dina ha läst för att standardavvikelsen för de fyra värdena ska bli så liten som '
             'möjligt?', steg, '6 böcker', '', 6, 'A', 4, (0, 1, 1), tol=0, ai=3, ratt_txt=['6'], fel=['7', '19/3', '5'])
    return H.bygg(uid, 4, 'standardavvikelse', 'Beräkna och tolka standardavvikelse', intro, [d],
                  ('begrepp', 'problemlösning'), True, True,
                  'Standardavvikelsen mäter avvikelser från medelvärdet. Var ska ett nytt värde ligga för att avvika så '
                  'lite som möjligt?', VARIANTER, kurs=K2ABC)


# ================================================================ S2: största möjliga standardavvikelse (standardavvikelse)
def s2(uid):
    kand = [c for c in itertools.combinations_with_replacement(range(1, 11), 4) if sum(c) == 20]
    bast = max(kand, key=sx)
    assert bast == (1, 1, 8, 10) and [c for c in kand if abs(sx(c) - sx(bast)) < 1e-12] == [bast]
    assert abs(sx(bast) - math.sqrt(22)) < 1e-12 and round(sx((1, 1, 9, 9)), 2) == 4.62
    intro = p('Fyra elever fick var sitt resultat på ett quiz. Resultaten var hela poäng från 1 till 10, och medelvärdet '
              'blev 5 poäng.')
    steg = [
        li(r'Summan av resultaten: \(\text{summa}=\bar x\cdot n\)', mt(r'5\cdot4=20\ \text{poäng}')),
        li('Spridningen blir störst när resultaten ligger så långt från medelvärdet som möjligt',
           p('Det lägsta resultatet, 1, ligger 4 poäng under medelvärdet. Det högsta, 10, ligger 5 poäng över.')),
        li('Två resultat på 10 går inte', p('Då skulle de två andra resultaten tillsammans vara 0 poäng.')),
        li('Med ett resultat på 10 har de tre andra summan 10',
           p('De ska ligga långt från 5: två resultat på 1 ger att det sista är 8.'), mt(r'1,\ 1,\ 8,\ 10')),
        li('Utan något resultat på 10 är 1, 1, 9, 9 det bästa', p('Alla fyra ligger då 4 poäng från medelvärdet.')),
        li('Jämför i GeoGebra (Envariabelanalys, raden s)', al(r'1,\,1,\,9,\,9:\quad s\approx4{,}62',
                                                              r'1,\,1,\,8,\,10:\quad s=\sqrt{22}\approx4{,}69')),
    ]
    d = del_('Hur stor kan standardavvikelsen för de fyra resultaten högst vara?', steg,
             r'Högst ungefär 4,69 poäng (resultaten 1, 1, 8 och 10)', '', round(math.sqrt(22), 2), 'A', 5, (0, 0, 2),
             tol=0.005, ai=3, ratt_txt=['4,69', '4.69', '4,690'], fel=['4,62', '4,06', '4,5'])
    q = H.bygg(uid, 4, 'standardavvikelse', 'Uppskatta och tolka spridning', intro, [d], ('problemlösning', 'begrepp'),
               True, True, 'Summan av resultaten är 20. Vilka resultat ligger längst från medelvärdet, och hur många av '
               'dem får plats?', VARIANTER, kurs=K2ABC)
    q['kgInstruktion'] = 'Avrunda till två decimaler.'
    return q


# ================================================================ K1: lådagram och medelvärde (kvartiler_percentiler)
def k1(uid):
    los = [v for v in itertools.product(range(5, 10), range(9, 13)) if 3 + 5 + v[0] + 9 + v[1] + 12 + 20 == 70]
    assert los == [(9, 12)]
    data = [3, 5, 9, 9, 12, 12, 20]
    assert st.median(data) == 9 and st.median(data[:3]) == 5 and st.median(data[4:]) == 12 and st.mean(data) == 10

    def fig():
        x0, s = 30, 18
        X = lambda v: x0 + v * s
        b = []
        for v in range(0, 23):
            b.append(linje(X(v), 40, X(v), 140, RUT if v % 2 == 0 else STOD, 1.2))
        b.append(linje(X(0), 140, X(22) + 8, 140, INK, 1.6))
        for v in range(0, 23):
            b.append(linje(X(v), 136, X(v), 144, INK, 1.2))
            if v % 2 == 0:
                b.append(tt(X(v), 162, str(v), 13))
        y0, y1, ym = 62, 112, 87
        b.append(linje(X(3), ym, X(5), ym, INK, 2))
        b.append(linje(X(12), ym, X(20), ym, INK, 2))
        b.append(linje(X(3), ym - 12, X(3), ym + 12, INK, 2))
        b.append(linje(X(20), ym - 12, X(20), ym + 12, INK, 2))
        b.append(rekt(X(5), y0, X(12) - X(5), y1 - y0, '#c9ecfb', BLA, 2, 0))
        b.append(linje(X(9), y0, X(9), y1, BLA, 3))
        b.append(tt(X(11), 184, 'antal mål', 14))
        return svg(X(22) + 30, 196, ''.join(b),
                   'Lådagram på en tallinje från 0 till 22. Minsta värdet är 3, nedre kvartilen 5, medianen 9, övre '
                   'kvartilen 12 och största värdet 20.')

    intro = (p('Lådagrammet beskriver hur många mål sju spelare i ett fotbollslag gjorde under en säsong. Medelvärdet var '
               '10 mål.') + fig())
    steg = [
        li('Med sju värden i storleksordning är medianen det fjärde värdet',
           p('Den nedre halvan är de tre första värdena, och nedre kvartilen är medianen av dem, alltså det andra värdet. '
             'På samma sätt är övre kvartilen det sjätte värdet.')),
        li('Avläs lådagrammet', mt(r'3,\ \ 5,\ \ a,\ \ 9,\ \ b,\ \ 12,\ \ 20'),
           p(r'Det tredje och det femte värdet, \(a\) och \(b\), syns inte i diagrammet.')),
        li(r'Summan av alla mål: \(\text{summa}=\bar x\cdot n\)',
           al(r'10\cdot7=70', r'3+5+a+9+b+12+20=70', r'a+b=21')),
        li('Storleksordningen begränsar a och b',
           p(r'Värdet \(a\) ligger mellan 5 och 9, och \(b\) ligger mellan 9 och 12.'),
           mt(r'a+b\le9+12=21')),
        li(r'Summan blir 21 bara om båda är så stora som möjligt', mt(r'a=9,\quad b=12')),
        li('Kontroll', p('3, 5, 9, 9, 12, 12, 20 har medianen 9, kvartilerna 5 och 12 och summan 70.')),
    ]
    d = del_('Hur många mål gjorde var och en av de sju spelarna?', steg, '3, 5, 9, 9, 12, 12 och 20 mål', '',
             [9, 12], 'A', 5, (0, 1, 2), ai=3, ratt_txt=['9 och 12'], fel=['8 och 13', '10 och 11'])
    q = H.bygg(uid, 4, 'kvartiler_percentiler', 'Median, kvartiler och kvartilavstånd', intro, [d],
               ('problemlösning', 'resonemang'), False, False,
               'Vilka av de sju värdena kan du läsa av i lådagrammet? Hur stor är summan av alla mål?', VARIANTER, kurs=K2ABC)
    return flera(q, [9, 12], ['tredje värdet', 'femte värdet'], 'ordnad',
                 'Skriv det tredje och det femte värdet, räknat från det minsta.')


# ================================================================ G1: rektangel i en triangel (topptriangel_transversal)
def g1(uid):
    s = Fr(96, 20)
    assert s / 12 == (8 - s) / 8 and s == Fr(24, 5)
    A = lambda h: h * (12 - Fr(3, 2) * h)
    assert max(A(Fr(i, 100)) for i in range(801)) == 24 == A(4)

    def fig(h=3.0, matt=False):
        L, R, T, base = (40, 250), (400, 250), (160, 10), 250
        y = base - h * 30
        xl = L[0] + (T[0] - L[0]) * (base - y) / 240
        xr = R[0] - (R[0] - T[0]) * (base - y) / 240
        b = [polygon([(xl, y), (xr, y), (xr, base), (xl, base)], '#c9ecfb', BLA, 2),
             polygon([L, R, T], 'none', INK, 2.4),
             linje(T[0], T[1], T[0], base, GRA, 1.6, '5 4'),
             f'<path d="M{T[0]} {base - 12} h12 v12" fill="none" stroke="{GRA}" stroke-width="1.4"/>',
             tt(220, 276, '12 cm', 15), tt(T[0] + 8, 70, '8 cm', 15, 'start', halo=True)]
        if matt:
            b += [tt((xl + xr) / 2, y + (base - y) / 2 + 5, 'b', 16, italic=True, halo=True),
                  tt(xr + 8, y + (base - y) / 2 + 5, 'h', 16, 'start', italic=True, halo=True)]
        lab = ('Triangel med basen 12 cm och höjden 8 cm. En rektangel står på basen och dess övre hörn ligger på '
               'triangelns två andra sidor.')
        return svg(440, 290, ''.join(b), lab + (' Rektangelns bredd är b och höjd h.' if matt else ''))

    intro = (p('En triangel har basen 12 cm och höjden 8 cm. En rektangel ritas i triangeln så att en sida ligger på '
               'basen och de två övre hörnen ligger på triangelns andra sidor. Se figur.') + fig())
    topp = lambda matt: li('Topptriangelsatsen: triangeln ovanför rektangeln är likformig med hela triangeln',
                           p('Rektangelns översida är parallell med basen. I likformiga trianglar är förhållandet mellan '
                             'bas och höjd detsamma.'), fig(matt=matt))
    steg_a = [
        topp(False),
        li(r'Kvadratens sida \(s\): den lilla triangeln har basen \(s\) och höjden \(8-s\)', mt(r'\frac{s}{12}=\frac{8-s}{8}')),
        li('Multiplicera korsvis och lös ut s', al(r'8s=12(8-s)', r'8s=96-12s', r'20s=96', r's=4{,}8')),
        li('Kontroll', mt(r'\frac{4{,}8}{12}=0{,}4\quad\text{och}\quad\frac{8-4{,}8}{8}=0{,}4')),
    ]
    steg_b = [
        topp(True),
        li(r'Bredden \(b\) uttryckt i höjden \(h\): den lilla triangeln har basen \(b\) och höjden \(8-h\)',
           al(r'\frac{b}{12}=\frac{8-h}{8}', r'b=\frac{12(8-h)}{8}=12-1{,}5h')),
        li(r'Rektangelns area: \(A=b\cdot h\)', mt(r'A(h)=(12-1{,}5h)\,h=12h-1{,}5h^2')),
        li(r'Andragradsfunktionen har sitt största värde mitt emellan nollställena',
           p(r'\(A(h)=h(12-1{,}5h)\) är 0 för \(h=0\) och \(h=8\). Symmetrilinjen ligger mitt emellan.'),
           mt(r'h=\frac{0+8}{2}=4')),
        li('Största arean', al(r'A(4)=12\cdot4-1{,}5\cdot4^2=48-24=24')),
        li('Tolka', p('Rektangeln är då 6 cm bred och 4 cm hög. Den täcker precis halva triangeln, som har arean '
                      '12 · 8 / 2 = 48 cm².')),
    ]
    delar = [
        del_('Rektangeln är en kvadrat. Hur lång är kvadratens sida?', steg_a, '4,8 cm',
             'Den lilla triangeln ovanför kvadraten är likformig med hela triangeln. Vilken bas och vilken höjd har den?',
             4.8, 'C', 4, (0, 1, 0), tol=1e-9, enhet='cm', ai=3, ratt_txt=['4,8', '4.8', '24/5'], fel=['4', '5', '6']),
        del_('Hur stor kan rektangelns area högst vara?', steg_b, '24 cm²',
             'Kalla rektangelns höjd h. Uttryck bredden i h med hjälp av den lilla triangeln, och ställ upp arean som en '
             'funktion av h.', 24, 'A', 5, (0, 0, 2), tol=1e-9, enhet='cm²', ai=3, ratt_txt=['24'], fel=['23,04', '48', '32']),
    ]
    return H.bygg(uid, 3, 'topptriangel_transversal', 'Topptriangelsatsen', intro, delar,
                  ('problemlösning', 'begrepp'), False, False,
                  'Den lilla triangeln ovanför rektangeln är likformig med hela triangeln.', VARIANTER, kurs=K2C)


# ================================================================ G2: transversalsatsen ger en andragradsekvation
def g2(uid):
    rot = [-1 + 5, -1 - 5]
    assert all(x * x + 2 * x - 24 == 0 for x in rot)
    assert Fr(4, 6) == Fr(4, 4 + 2)

    def fig():
        A, B, C = (200, 24), (40, 254), (380, 254)
        D = (A[0] + 0.4 * (B[0] - A[0]), A[1] + 0.4 * (B[1] - A[1]))
        E = (A[0] + 0.4 * (C[0] - A[0]), A[1] + 0.4 * (C[1] - A[1]))
        b = [polygon([A, B, C], LJUS, INK, 2.4), linje(*D, *E, BLA, 2.6)]
        for (x, y) in (D, E):
            b.append(cirkel(x, y, 4, INK))
        b += [tt(A[0], A[1] - 8, 'A', 16, bold=True), tt(B[0] - 10, B[1] + 6, 'B', 16, 'end', bold=True),
              tt(C[0] + 10, C[1] + 6, 'C', 16, 'start', bold=True), tt(D[0] - 10, D[1] + 4, 'D', 16, 'end', bold=True),
              tt(E[0] + 10, E[1] + 4, 'E', 16, 'start', bold=True),
              tt((A[0] + D[0]) / 2 - 10, (A[1] + D[1]) / 2 + 2, 'x', 16, 'end', italic=True, halo=True),
              tt((D[0] + B[0]) / 2 - 10, (D[1] + B[1]) / 2 + 2, '6', 16, 'end', halo=True),
              tt((A[0] + E[0]) / 2 + 10, (A[1] + E[1]) / 2 + 2, '4', 16, 'start', halo=True),
              tt((E[0] + C[0]) / 2 + 10, (E[1] + C[1]) / 2 + 2, 'x + 2', 16, 'start', halo=True)]
        return svg(430, 280, ''.join(b), 'Triangeln ABC med punkten D på sidan AB och punkten E på sidan AC. Sträckan DE '
                   'är parallell med BC. AD = x, DB = 6, AE = 4 och EC = x + 2.')

    intro = (p(r'I triangeln \(ABC\) är sträckan \(DE\) parallell med sidan \(BC\). Sträckornas längder är angivna i cm. '
               'Se figur.') + fig())
    steg = [
        li(r'Transversalsatsen: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\)',
           p(r'\(DE\) är parallell med \(BC\), så den delar sidorna \(AB\) och \(AC\) i samma förhållande.'),
           mt(r'\frac{x}{6}=\frac{4}{x+2}')),
        li('Multiplicera korsvis', al(r'x(x+2)=6\cdot4', r'x^2+2x-24=0')),
        li(r'pq-formeln: \(x=-\tfrac p2\pm\sqrt{\left(\tfrac p2\right)^2-q}\) med \(p=2\) och \(q=-24\)',
           al(r'x=-1\pm\sqrt{1+24}', r'x=-1\pm5', r'x_1=4,\quad x_2=-6')),
        li('En sträcka kan inte ha negativ längd', p(r'Bara \(x=4\) går att använda.')),
        li('Kontroll', mt(r'\frac{AD}{DB}=\frac{4}{6}\quad\text{och}\quad\frac{AE}{EC}=\frac{4}{6}')),
    ]
    d = del_(r'Bestäm \(x\).', steg, m('x=4'), '', 4, 'A', 4, (0, 1, 1), tol=1e-9, ai=3,
             ratt_txt=['4', 'x=4'], fel=['-6', '6', '2'])
    return H.bygg(uid, 3, 'topptriangel_transversal', 'Transversalsatsen och delningsförhållanden', intro, [d],
                  ('procedur', 'problemlösning'), False, False,
                  'Transversalsatsen ger en ekvation med x på båda sidorna av likhetstecknet.', VARIANTER, kurs=K2C)


# ================================================================ D1: likbent triangel med hörn på en linje (avstånd/mittpunkt)
def d1(uid):
    x = Fr(32 - 8, 8)
    C = (x, x + 3)
    assert C == (3, 6) and (3 + 2) ** 2 + (6 - 1) ** 2 == (3 - 4) ** 2 + (6 + 1) ** 2
    AB2, CM2 = 6 ** 2 + 2 ** 2, 2 ** 2 + 6 ** 2
    assert AB2 == CM2 == 40 and abs((-2) * (-1 - 6) + 4 * (6 - 1) + 3 * (1 - (-1))) / 2 == 20   # skofältsformeln

    def fig(facit):
        P = Plot(-4.5, 7.5, -3, 8.5, W=400, H=380, ml=34, mb=34)
        P.axlar(xt=range(-4, 8), yt=range(-2, 9), siffror=True)
        P.kurva(lambda v: v + 3, -4.5, 5.5, GRON, 2.2)
        P.text(3.5, 7.6, 'y = x + 3', GRON, 15, 'end', True)
        if facit:
            P.ut.append(polygon([(P.X(-2), P.Y(1)), (P.X(4), P.Y(-1)), (P.X(3), P.Y(6))], '#c9ecfb', BLA, 2, 0.6))
            P.streck(3, 6, 1, 0, ORA, 2)
            P.punkt(3, 6, 'C', 9, 4, INK).punkt(1, 0, 'M', -4, -10, ORA, 'end')
        else:
            P.streck(-2, 1, 4, -1, BLA, 2.2, None)
        P.punkt(-2, 1, 'A', -8, -8, INK, 'end').punkt(4, -1, 'B', 8, 16, INK)
        lab = 'Koordinatsystem med punkterna A(−2, 1) och B(4, −1) och linjen y = x + 3.'
        if facit:
            lab += ' Triangeln ABC med C(3, 6) och sträckan från C till mittpunkten M(1, 0) på AB.'
        return P.svg(lab)

    intro = (p(r'Punkterna \(A(-2,\,1)\) och \(B(4,\,-1)\) är hörn i triangeln \(ABC\). Hörnet \(C\) ligger på linjen '
               r'\(y=x+3\), och sidorna \(AC\) och \(BC\) är lika långa.') + fig(False))
    steg = [
        li(r'Punkten \(C\) ligger på linjen, så den kan skrivas \(C=(x,\,x+3)\)'),
        li(r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)',
           p(r'\(AC=BC\) ger \(AC^2=BC^2\), vilket slipper rottecknen.'),
           al(r'(x+2)^2+(x+3-1)^2=(x-4)^2+(x+3+1)^2', r'2(x+2)^2=(x-4)^2+(x+4)^2')),
        li(r'Kvadreringsreglerna: \((a\pm b)^2=a^2\pm2ab+b^2\)',
           al(r'2x^2+8x+8=2x^2+32', r'8x=24', r'x=3'), p(r'Hörnet är \(C=(3,\,6)\).')),
        li(r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\,\dfrac{y_1+y_2}{2}\right)\)',
           mt(r'M=\left(\frac{-2+4}{2},\,\frac{1+(-1)}{2}\right)=(1,\,0)'),
           p(r'Triangeln är likbent med basen \(AB\), så sträckan \(CM\) är triangelns höjd mot basen.'), fig(True)),
        li('Basens och höjdens längd med avståndsformeln',
           al(r'AB=\sqrt{(4-(-2))^2+(-1-1)^2}=\sqrt{40}', r'CM=\sqrt{(3-1)^2+(6-0)^2}=\sqrt{40}')),
        li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\frac{\sqrt{40}\cdot\sqrt{40}}{2}=\frac{40}{2}=20')),
    ]
    d = del_('Beräkna triangelns area.', steg, '20 areaenheter', '', 20, 'A', 5, (0, 1, 2), tol=1e-9, ai=3,
             ratt_txt=['20'], fel=['40', '10', '18'])
    return H.bygg(uid, 3, 'avstandsformeln_mittpunktsformeln', 'Avståndsformeln och kombinerade problem', intro, [d],
                  ('problemlösning', 'procedur'), False, False,
                  r'Skriv \(C\) som \((x,\,x+3)\) och använd att \(AC\) och \(BC\) är lika långa. Vilken sträcka är '
                  'höjden i en likbent triangel?', VARIANTER, kurs=K2ABC)


# ================================================================ D2: dubbelt så långt bort, två punkter (avstånd/mittpunkt)
def d2(uid):
    rot = [6 + 2, 6 - 2]
    for x in rot:
        assert (x - 2) ** 2 + 36 == 4 * ((x - 5) ** 2 + 9)
    assert sorted(x for x in range(-50, 51) if (x - 2) ** 2 + 36 == 4 * ((x - 5) ** 2 + 9)) == [4, 8]

    def fig(facit):
        P = Plot(-1, 10, -1, 7.5, W=420, H=310, ml=34, mb=34)
        P.axlar(xt=range(0, 10), yt=range(0, 8), siffror=True)
        if facit:
            for x, c in ((4, ORA), (8, GRON)):
                P.streck(x, 0, 2, 6, c, 1.8).streck(x, 0, 5, 3, c, 1.8)
                P.punkt(x, 0, f'P({x}, 0)', 0, 38, c, 'middle', 13)
        P.punkt(2, 6, 'A(2, 6)', 9, -6, INK).punkt(5, 3, 'B(5, 3)', 9, -6, INK)
        lab = 'Koordinatsystem med punkterna A(2, 6) och B(5, 3).'
        if facit:
            lab += ' Punkterna P(4, 0) och P(8, 0) på x-axeln är förbundna med A och B.'
        return P.svg(lab)

    intro = (p(r'Punkten \(P\) ligger på \(x\)-axeln. Avståndet från \(P\) till \(A(2,\,6)\) är dubbelt så stort som '
               r'avståndet från \(P\) till \(B(5,\,3)\).') + fig(False))
    steg = [
        li(r'En punkt på \(x\)-axeln har \(y\)-koordinaten 0: \(P=(x,\,0)\)'),
        li(r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)',
           al(r'PA^2=(x-2)^2+6^2', r'PB^2=(x-5)^2+3^2')),
        li(r'\(PA=2\cdot PB\) ger \(PA^2=4\cdot PB^2\)', p('När avståndet fördubblas blir kvadraten fyra gånger så stor.'),
           al(r'(x-2)^2+36=4\left((x-5)^2+9\right)', r'x^2-4x+40=4x^2-40x+136', r'0=3x^2-36x+96')),
        li('Dela med 3 för att få normalform', mt(r'x^2-12x+32=0')),
        li(r'pq-formeln: \(x=-\tfrac p2\pm\sqrt{\left(\tfrac p2\right)^2-q}\) med \(p=-12\) och \(q=32\)',
           al(r'x=6\pm\sqrt{36-32}', r'x=6\pm2', r'x_1=4,\quad x_2=8')),
        li('Kontroll av båda punkterna', al(r'P(4,\,0):\ PA=\sqrt{40},\ PB=\sqrt{10},\ \sqrt{40}=2\sqrt{10}',
                                           r'P(8,\,0):\ PA=\sqrt{72},\ PB=\sqrt{18},\ \sqrt{72}=2\sqrt{18}'), fig(True)),
    ]
    d = del_(r'Bestäm koordinaterna för \(P\).', steg, r'\(P(4,\,0)\) eller \(P(8,\,0)\)', '', [4, 8], 'A', 5, (0, 1, 2),
             ai=3, ratt_txt=['4 och 8'], fel=['8 och 4,5', '6'])
    q = H.bygg(uid, 3, 'avstandsformeln_mittpunktsformeln', 'Avståndsformeln och kombinerade problem', intro, [d],
               ('problemlösning', 'procedur'), False, False,
               r'Skriv \(P\) som \((x,\,0)\). Om ett avstånd är dubbelt så stort, hur stor blir då kvadraten av avståndet?',
               VARIANTER, kurs=K2ABC)
    return flera(q, [4, 8], ['x-koordinat', 'x-koordinat'], 'mängd',
                 'Det finns två sådana punkter. Skriv deras x-koordinater, en i varje svarsfält. Ordningen spelar ingen roll.')


# ================================================================ N1: en känd lösning ger en okänd koefficient (nollprodukt)
def n1(uid):
    pp = Fr(-12, -2)
    assert 4 - 2 * pp + 8 == 0 and pp == 6
    los = sorted(x for x in range(-20, 21) if (x - 3) * (x * x + 6 * x + 8) == 0)
    assert los == [-4, -2, 3]
    intro = p(r'Ekvationen \((x-3)(x^2+px+8)=0\), där \(p\) är en konstant, har lösningen \(x=-2\).')
    steg = [
        li(r'Nollproduktmetoden: en produkt är 0 om någon av faktorerna är 0',
           p(r'För \(x=-2\) är första faktorn \(-2-3=-5\), alltså inte 0. Då måste andra faktorn vara 0.')),
        li(r'Sätt in \(x=-2\) i andra faktorn', al(r'(-2)^2+p\cdot(-2)+8=0', r'12-2p=0', r'p=6')),
        li(r'pq-formeln för \(x^2+6x+8=0\): \(x=-\tfrac p2\pm\sqrt{\left(\tfrac p2\right)^2-q}\)',
           al(r'x=-3\pm\sqrt{9-8}', r'x=-3\pm1', r'x_1=-2,\quad x_2=-4')),
        li(r'Första faktorn: \(x-3=0\)', mt(r'x=3')),
    ]
    d = del_('Lös ekvationen.', steg, r'\(x=3\), \(x=-2\) eller \(x=-4\)', '', [3, -2, -4], 'A', 4, (0, 1, 1), ai=3,
             ratt_txt=['3, -2, -4'], fel=['3, -2', '3, -2, 4'])
    q = H.bygg(uid, 2, 'nollproduktmetoden', 'Nollproduktmetoden i faktoriserad form', intro, [d],
               ('procedur', 'problemlösning'), False, False,
               r'Vilken av de två faktorerna blir 0 när \(x=-2\)? Använd det för att bestämma \(p\).', VARIANTER, kurs=K2ABC)
    return flera(q, [3, -2, -4], ['x', 'x', 'x'], 'mängd', 'Ange alla lösningar, en i varje svarsfält. Ordningen spelar ingen roll.')


# ================================================================ N2: den ena roten är tre gånger den andra (nollprodukt)
def n2(uid):
    a = Fr(8, 4)
    assert 3 * a * a == 12
    assert sorted(x for x in range(-20, 21) if x * x - 8 * x + 12 == 0) == [2, 6]

    def fig():
        P = Plot(-0.8, 8.8, -5, 13, W=380, H=300, ml=36, mb=34)
        P.axlar(xt=range(0, 9), yt=range(-4, 13, 4))
        P.kurva(lambda v: v * v - 8 * v + 12, color=BLA)
        P.punkt(2, 0, 'x = 2', 8, -10, ORA).punkt(6, 0, 'x = 6', -8, -10, ORA, 'end')
        P.text(3.0, 9.5, 'y = x² − 8x + 12', BLA, 14, 'start', True)
        return P.svg('Grafen till y = x² − 8x + 12 skär x-axeln i x = 2 och x = 6.')

    intro = p(r'Ekvationen \(x^2-8x+q=0\) har två lösningar, och den ena lösningen är tre gånger så stor som den andra.')
    steg = [
        li(r'Kalla lösningarna \(a\) och \(3a\): nollproduktmetoden baklänges',
           p(r'En andragradsekvation med lösningarna \(a\) och \(3a\) kan skrivas som en produkt.'),
           mt(r'(x-a)(x-3a)=0')),
        li('Multiplicera ihop parenteserna', mt(r'x^2-3ax-ax+3a^2=x^2-4ax+3a^2')),
        li(r'Jämför med \(x^2-8x+q\): \(x\)-termerna ska vara lika', al(r'-4a=-8', r'a=2')),
        li(r'Konstanttermerna ger \(q\)', mt(r'q=3a^2=3\cdot2^2=12')),
        li(r'Kontroll med pq-formeln: \(x^2-8x+12=0\)', al(r'x=4\pm\sqrt{16-12}=4\pm2', r'x_1=2,\quad x_2=6'),
           p('6 är tre gånger så stort som 2.'), fig()),
    ]
    d = del_(r'Bestäm \(q\).', steg, m('q=12'), '', 12, 'A', 5, (0, 0, 2), tol=1e-9, ai=3,
             ratt_txt=['12', 'q=12'], fel=['16', '6', '-12'])
    return H.bygg(uid, 2, 'nollproduktmetoden', 'Faktorisera och lösa med nollproduktmetoden', intro, [d],
                  ('problemlösning', 'begrepp'), False, False,
                  r'Kalla lösningarna \(a\) och \(3a\). Hur ser ekvationen ut i faktoriserad form?', VARIANTER, kurs=K2ABC)


UPPGIFTER = [(2, n1), (2, n2), (3, g1), (3, g2), (3, d1), (3, d2), (4, t1), (4, t2), (4, r1), (4, s1), (4, s2), (4, k1)]


def main():
    src, bank = H.las(BANK)
    nasta, nya = {}, []
    for kap, funk in UPPGIFTER:
        nasta.setdefault(kap, H.nasta_id(bank, kap))
        nya.append(funk(f'{kap}.{nasta[kap]}'))
        nasta[kap] += 1
    assert not {q['id'] for q in bank} & {q['id'] for q in nya}
    nya = json.loads(json.dumps(nya, ensure_ascii=False).replace('stroke=\\"#d7e0e7\\" stroke-width=\\"1\\"',
                                                                 f'stroke=\\"{RUT}\\" stroke-width=\\"1.2\\"'))
    assert '#d7e0e7' not in json.dumps(nya)
    for q in nya:
        assert any(b['omr'] == q['omr'] and q['familj'] in ([b['familj']] if isinstance(b['familj'], str) else b['familj'])
                   for b in bank), (q['id'], q['omr'], q['familj'])
        assert q['niva'] == 'A' and q['traningsniva'] >= 4, q['id']
    print('uppgifter', len(nya), 'kort', sum(len(q.get('spelDelar') or [1]) for q in nya), [q['id'] for q in nya])
    if '--varianter' in sys.argv:
        Path(sys.argv[sys.argv.index('--varianter') + 1]).write_text(json.dumps(VARIANTER, ensure_ascii=False, indent=1),
                                                                      encoding='utf-8')
    if '--skriv' in sys.argv:
        H.lagg_till(BANK, src, nya)


if __name__ == '__main__':
    main()
