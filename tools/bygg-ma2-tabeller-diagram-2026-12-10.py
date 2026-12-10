r"""Påfyllnad Ma2 tabeller och diagram (10 december 2026), omgång 36 i den löpande Ma2-påfyllnaden.

Området hade 53 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
stapeldiagram (enkla, grupperade och staplade), linjediagram med en och två linjer, histogram, cirkeldiagram (en och
två cirklar), tabeller (tidtabell, frekvenstabell, korstabell, avståndstabell, prislista), procent och procentenheter,
andel av en delgrupp, delen och det hela, sektorvinklar, medelvärde ur frekvenstabell och klassmitter, medianens
intervall, kilopris, olyckor per invånare, vilseledande axel, förändringsfaktorer ur ett diagram över procentuella
ändringar, index och en ekvation för en okänd andel. Inga svar upprepar ett annat kort i området.
Logg: agent/MA2_TABELLER_DIAGRAM_2026-12-10.md.

  python tools/bygg-ma2-tabeller-diagram-2026-12-10.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, tt, linje, polygon, cirkel, tal, INK, BLA, ORA, GRON, ROD  # noqa: E402

G = Omgang('tabeller_diagram', 4, K2ABC, 'ma2 tabeller diagram 2026-12-10')
K = G.K
AV, PJ = 'Avläsa tabeller och diagram', 'Procent och jämförelser i tabeller och diagram'
NB = ' '
ANDEL = r'Andel \(=\dfrac{\text{delen}}{\text{det hela}}\)'
DELEN = r'Delen \(=\) andelen \(\cdot\) det hela'
PROC = r'Procentuell ändring \(=\dfrac{\text{ändringen}}{\text{det ursprungliga värdet}}\)'
MEDEL = r'Medelvärde \(=\dfrac{\text{summan av värdena}}{\text{antalet värden}}\)'

GRID, GRID2 = '#c9d5de', '#e9eff3'
LJ = ['#93c5fd', '#fcd34d', '#86efac', '#fca5a5', '#d8b4fe']
MO = [BLA, ORA, GRON, ROD, '#7a4fa0']


# ====================================================================== diagramhjälp
class Ram:
    """Rutnät för diagram med kategorier längs x-axeln. Tal på y-axeln var lsteg, linjer var steg, fina linjer var fin."""

    def __init__(s, y0, y1, steg, lsteg, n, W=420, H=280, ml=50, mr=14, mo=38, mb=34, ytitel='', fin=None, ysuffix=''):
        s.y0, s.y1, s.steg, s.lsteg, s.n, s.W, s.H, s.ml, s.mr, s.mo, s.mb = y0, y1, steg, lsteg, n, W, H, ml, mr, mo, mb
        s.ytitel, s.fin, s.ysuffix = ytitel, fin, ysuffix

    def Y(s, v):
        return s.mo + (s.y1 - v) / (s.y1 - s.y0) * (s.H - s.mo - s.mb)

    def X(s, i):
        return s.ml + (i + 0.5) * (s.W - s.ml - s.mr) / s.n

    def slot(s):
        return (s.W - s.ml - s.mr) / s.n

    def bas(s, kat):
        ut = []
        if s.fin:
            k = 0
            while s.y0 + k * s.fin <= s.y1 + 1e-9:
                ut.append(linje(s.ml, s.Y(s.y0 + k * s.fin), s.W - s.mr, s.Y(s.y0 + k * s.fin), GRID2, 1))
                k += 1
        k = 0
        while s.y0 + k * s.steg <= s.y1 + 1e-9:
            v = round(s.y0 + k * s.steg, 6)
            ut.append(linje(s.ml, s.Y(v), s.W - s.mr, s.Y(v), GRID, 1))
            if abs(v / s.lsteg - round(v / s.lsteg)) < 1e-9:
                ut.append(tt(s.ml - 7, s.Y(v) + 4.5, tal(v) + s.ysuffix, 13, 'end'))
            k += 1
        noll = s.Y(0) if s.y0 <= 0 <= s.y1 else s.Y(s.y0)
        ut.append(linje(s.ml, s.Y(s.y0), s.ml, s.Y(s.y1), INK, 1.6))
        ut.append(linje(s.ml, noll, s.W - s.mr, noll, INK, 1.6))
        for i, k_ in enumerate(kat):
            ut.append(tt(s.X(i), s.Y(s.y0) + 19, k_, 13))
        if s.ytitel:
            ut.append(tt(8, 16, s.ytitel, 13, 'start'))
        return ut


def legend(namn, farger, W, y=16, mr=14):
    bred = [24 + 7.5 * len(n) + 12 for n in namn]
    x = W - mr - sum(bred) + 12
    ut = []
    for n, f, b in zip(namn, farger, bred):
        ut.append(f'<rect x="{x:.1f}" y="{y - 11:.1f}" width="14" height="14" fill="{f}" stroke="{INK}" stroke-width="0.8"/>')
        ut.append(tt(x + 20, y + 1, n, 13, 'start'))
        x += b
    return ut


def stapel(kat, serier, R, label, namn=None, farger=None, visa=False, suffix=''):
    farger = farger or (LJ if len(serier) > 1 else [LJ[0]])
    ut = R.bas(kat)
    g = 0.62 * R.slot()
    b = g / len(serier)
    for j, ser in enumerate(serier):
        for i, v in enumerate(ser):
            x = R.X(i) - g / 2 + j * b
            y_top, y_bot = (R.Y(v), R.Y(0)) if v >= 0 else (R.Y(0), R.Y(v))
            ut.append(f'<rect x="{x:.1f}" y="{y_top:.1f}" width="{b:.1f}" height="{y_bot - y_top:.1f}" fill="{farger[j]}" '
                      f'stroke="{INK}" stroke-width="1"/>')
            if visa:
                ty = y_top - 6 if v >= 0 else y_bot + 16
                ut.append(tt(x + b / 2, ty, tal(v) + suffix, 13, bold=True, halo=True))
    if namn:
        ut += legend(namn, farger, R.W, mr=R.mr)
    return svg(R.W, R.H, ''.join(ut), label)


def staplad(kat, delar, R, label, namn):
    ut = R.bas(kat)
    b = 0.5 * R.slot()
    for i, d in enumerate(delar):
        acc = 0
        for j, v in enumerate(d):
            ut.append(f'<rect x="{R.X(i) - b / 2:.1f}" y="{R.Y(acc + v):.1f}" width="{b:.1f}" height="{R.Y(acc) - R.Y(acc + v):.1f}" '
                      f'fill="{LJ[j]}" stroke="{INK}" stroke-width="1"/>')
            acc += v
    ut += legend(namn, LJ, R.W, mr=R.mr)
    return svg(R.W, R.H, ''.join(ut), label)


def linjed(kat, serier, R, label, namn=None, etiketter=None):
    ut = R.bas(kat)
    for j, ser in enumerate(serier):
        pts = [(R.X(i), R.Y(v)) for i, v in enumerate(ser)]
        ut.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{MO[j]}" stroke-width="2.6"/>')
        for x, y in pts:
            ut.append(cirkel(x, y, 4, MO[j], '#fff', 1.2))
    if namn:
        ut += legend(namn, MO, R.W, mr=R.mr)
    for x, y, s_, f in etiketter or []:
        ut.append(tt(x, y, s_, 13, fill=f, bold=True, halo=True))
    return svg(R.W, R.H, ''.join(ut), label)


def histogram(gr, fr, R, label, xtitel):
    """Staplar mot varandra mellan klassgränserna gr; R.n = antal klasser."""
    # y-axelns 0 tas bort, så att den inte krockar med den första klassgränsen under axeln.
    ut = [e for e in R.bas([''] * R.n) if not e.endswith('>0</text>')]
    w = R.slot()
    for i, f in enumerate(fr):
        x = R.ml + i * w
        ut.append(f'<rect x="{x:.1f}" y="{R.Y(f):.1f}" width="{w:.1f}" height="{R.Y(0) - R.Y(f):.1f}" fill="{LJ[0]}" '
                  f'stroke="{INK}" stroke-width="1.2"/>')
    for i, g in enumerate(gr):
        ut.append(linje(R.ml + i * w, R.Y(0), R.ml + i * w, R.Y(0) + 5, INK, 1.4))
        ut.append(tt(R.ml + i * w, R.Y(0) + 19, g if isinstance(g, str) else tal(g), 13))
    ut.append(tt(R.W - R.mr, R.H - 6, xtitel, 13, 'end'))
    return svg(R.W, R.H, ''.join(ut), label)


def sektorer(cx, cy, r, delar):
    ut, a = [], -90.0
    for j, (_, pr) in enumerate(delar):
        b = a + 3.6 * pr
        n = max(4, int(pr))
        pts = [(cx, cy)] + [(cx + r * math.cos(math.radians(a + (b - a) * k / n)), cy + r * math.sin(math.radians(a + (b - a) * k / n)))
                            for k in range(n + 1)]
        ut.append(polygon(pts, LJ[j], '#fff', 2))
        m = math.radians((a + b) / 2)
        rr = 0.62 * r if pr >= 10 else 0.8 * r
        ut.append(tt(cx + rr * math.cos(m), cy + rr * math.sin(m) + 5, tal(pr) + NB + '%', 13 if pr >= 10 else 12, bold=True))
        a = b
    return ut


def cirkeld(delar, label, W=420, H=230):
    assert abs(sum(pr for _, pr in delar) - 100) < 1e-9
    cy, r = H / 2, 98
    ut = sektorer(122, cy, r, delar)
    y = cy - 17 * len(delar) + 12
    for j, (n, _) in enumerate(delar):
        ut.append(f'<rect x="250" y="{y + 34 * j - 13:.1f}" width="16" height="16" fill="{LJ[j]}" stroke="{INK}" stroke-width="0.8"/>')
        ut.append(tt(274, y + 34 * j + 1, n, 14, 'start'))
    return svg(W, H, ''.join(ut), label)


def tva_cirklar(titlar, delarna, namn, label, W=430, H=270):
    ut = []
    for (t_, delar, cx) in zip(titlar, delarna, (108, 322)):
        assert abs(sum(pr for _, pr in delar) - 100) < 1e-9
        ut.append(tt(cx, 20, t_, 14, bold=True))
        ut += sektorer(cx, 120, 88, delar)
    x = 60
    for j, n in enumerate(namn):
        ut.append(f'<rect x="{x}" y="{H - 30}" width="16" height="16" fill="{LJ[j]}" stroke="{INK}" stroke-width="0.8"/>')
        ut.append(tt(x + 22, H - 17, n, 14, 'start'))
        x += 22 + 7.5 * len(n) + 40
    return svg(W, H, ''.join(ut), label)


def procentstaplar(rader, namn, label, W=430, H=200):
    """Liggande staplar som alla är 100 %: rader = [(etikett, [procent ...])]."""
    ml, mr = 136, 28
    bred = W - ml - mr
    ut = []
    for k in range(0, 101, 10):
        x = ml + bred * k / 100
        ut.append(linje(x, 34, x, 34 + 62 * len(rader), GRID, 1))
        if k % 20 == 0:
            ut.append(tt(x, 52 + 62 * len(rader), f'{k}{NB}%', 12))
    for i, (et, prs) in enumerate(rader):
        y = 44 + 62 * i
        ut.append(tt(ml - 8, y + 23, et, 13, 'end'))
        acc = 0
        for j, pr in enumerate(prs):
            x0 = ml + bred * acc / 100
            ut.append(f'<rect x="{x0:.1f}" y="{y}" width="{bred * pr / 100:.1f}" height="36" fill="{LJ[j]}" stroke="{INK}" stroke-width="1"/>')
            ut.append(tt(x0 + bred * pr / 200, y + 23, f'{pr}{NB}%', 13, bold=True))
            acc += pr
    ut += legend(namn, LJ, W, mr=mr)
    return svg(W, H, ''.join(ut), label)


# ====================================================================== korten
def bygg():
    # ------------------------------------------------------------------ nivå 1
    R = Ram(0, 20, 1, 2, 4, ytitel='antal dagar')
    f = stapel(['maj', 'juni', 'juli', 'augusti'], [[6, 10, 13, 17]], R, 'Antal regndagar: maj 6, juni 10, juli 13, augusti 17')
    K(AV, 1, p('I stapeldiagrammet visas hur många dagar det regnade i en kustort under fyra sommarmånader.') + f
      + p('Bestäm hur många fler regndagar augusti hade än juni.'),
      [li('Läs av staplarna', p('Augusti: 17 dagar. Juni: 10 dagar.')),
       li(r'Skillnaden mellan staplarna: \(17-10\)', mt('17-10=7'))],
      'Augusti hade 7 fler regndagar än juni.', 'Läs av höjden på båda staplarna och räkna ut skillnaden.', 7,
      formaga=('procedur',))

    R = Ram(0, 35, 1, 5, 7, ytitel='snödjup (cm)')
    f = linjed(['mån', 'tis', 'ons', 'tor', 'fre', 'lör', 'sön'], [[12, 18, 26, 31, 27, 19, 15]], R,
               'Snödjup i cm måndag till söndag: 12, 18, 26, 31, 27, 19, 15')
    K(AV, 1, p('Linjediagrammet visar snödjupet i en skidbacke varje morgon under en vecka i januari.') + f
      + p('Ange det största snödjupet under veckan.'),
      [li('Leta upp den högsta punkten', p('Den högsta punkten ligger på torsdagen.')),
       li(r'Läs av mot \(y\)-axeln: \(31\) cm', p('Punkten ligger en ruta ovanför linjen för 30 cm.'))],
      'Det största snödjupet var 31 cm.', 'Vilken punkt ligger högst? Läs av den mot axeln till vänster.', 31,
      enhet='cm', formaga=('procedur',))

    tb = tabell(['Hållplats', 'Avgång'], [['Torget', '07.42'], ['Kyrkan', '07.49'], ['Sjukhuset', '07.57'],
                                          ['Resecentrum', '08.08']], 300)
    K(AV, 1, p('I tabellen visas när buss 14 går från fyra hållplatser på morgonen.') + tb
      + p('Hur många minuter tar resan från Kyrkan till Resecentrum?'),
      [li('Läs av tiderna', p('Bussen går från Kyrkan 07.49 och kommer till Resecentrum 08.08.')),
       li(r'Restid \(=\) ankomst \(-\) avgång. Räkna i två steg över hela timmen',
          al(r'07.49\to08.00:\ 11\ \text{min}', r'08.00\to08.08:\ 8\ \text{min}', r'11+8=19\ \text{min}'))],
      'Resan tar 19 minuter.', 'Räkna först minuterna fram till 08.00 och sedan resten.', 19,
      enhet='min', formaga=('procedur',))

    f = cirkeld([('Skola', 44), ('Omsorg', 31), ('Gator och parker', 10), ('Övrigt', 9), ('Kultur', 6)],
                'Cirkeldiagram över en kommuns budget: skola 44 %, omsorg 31 %, gator och parker 10 %, övrigt 9 %, kultur 6 %')
    K(PJ, 1, p(f'En kommuns budget på 800 miljoner kronor fördelas enligt cirkeldiagrammet.') + f
      + p('Hur många miljoner kronor går till kultur?'),
      [li('Läs av kulturens andel', p('Kultur får 6 % av budgeten.')),
       li(DELEN, mt(r'0{,}06\cdot800=48'))],
      '48 miljoner kronor går till kultur.', 'Räkna ut 6 % av 800 miljoner kronor.', 48, formaga=('procedur',))

    tb = tabell(['Antal syskon', 'Antal elever'], [['0', '4'], ['1', '11'], ['2', '8'], ['3', '3'], ['4', '1']], 300)
    K(AV, 1, p('Eleverna i en klass har räknat sina syskon. I frekvenstabellen visas resultatet.') + tb
      + p('Bestäm hur många elever som har högst ett syskon.'),
      [li(r'Högst ett syskon betyder \(0\) eller \(1\) syskon', p('Läs av de två första raderna.')),
       li('Lägg ihop raderna', mt('4+11=15'))],
      '15 elever har högst ett syskon.', 'Högst ett betyder ett eller färre. Vilka rader ska räknas med?', 15,
      formaga=('procedur', 'begrepp'))

    R = Ram(0, 35, 1, 5, 4, ytitel='antal medlemmar')
    f = stapel(['Fotboll', 'Dans', 'Schack', 'Simning'], [[26, 12, 18, 20], [31, 30, 9, 24]], R,
               'Pojkar och flickor i fyra föreningar: fotboll 26 och 31, dans 12 och 30, schack 18 och 9, simning 20 och 24',
               namn=['pojkar', 'flickor'])
    r = 'Schack'
    K(AV, 1, p('Diagrammet visar hur många pojkar och flickor som är med i fyra föreningar.') + f
      + p('I vilken förening är det fler pojkar än flickor?'),
      [li('Jämför staplarna parvis', p('Den blå stapeln (pojkar) är högre än den gula (flickor) bara för schack.')),
       li(r'Schack: \(18>9\)', p('Det är 18 pojkar och 9 flickor i schackföreningen.'))],
      'Schack.', 'Leta efter föreningen där den blå stapeln är högre än den gula.', r, fmt='text',
      formaga=('procedur', 'begrepp'),
      alt=[('Fotboll', 'Fotbollsföreningen har 26 pojkar men 31 flickor.'),
           ('Dans', 'Dansföreningen har 12 pojkar och 30 flickor.'),
           (r, None),
           ('Simning', 'Simningen har 20 pojkar och 24 flickor.')])

    tb = tabell(['Röst', 'Antal'], [['Ja', '156'], ['Nej', '84']], 260)
    K(PJ, 1, p('Eleverna på en skola röstade om en ny skolgård. I tabellen visas resultatet.') + tb
      + p('Hur många procent av rösterna var ja-röster?'),
      [li('Det hela är alla röster', mt('156+84=240')),
       li(ANDEL, mt(r'\frac{156}{240}=0{,}65=65\ \%'))],
      '65 % av rösterna var ja-röster.', 'Räkna först hur många som röstade. Hur stor del av dem röstade ja?', 65,
      enhet='%', mr=True, formaga=('procedur',))

    R = Ram(0, 22, 1, 2, 6, ytitel='höjd (cm)', H=294, mb=54)
    f = linjed(['0', '2', '4', '6', '8', '10'], [[10, 11.5, 13, 14.5, 16, 17.5], [2, 5.5, 9, 12.5, 16, 19.5]], R,
               'Höjden hos planta A och B vecka 0 till 10. Linjerna skär varandra vid vecka 8 och 16 cm',
               namn=['planta A', 'planta B'])
    f = f.replace('</svg>', tt(R.W - R.mr, R.H - 6, 'tid (veckor)', 13, 'end') + '</svg>')
    K(AV, 1, p('Moa mäter två plantor varannan vecka. Diagrammet visar hur höga plantorna är.') + f
      + p('Efter hur många veckor är plantorna lika höga?'),
      [li('Lika höga där linjerna skär varandra', p('Linjerna möts i samma punkt vid vecka 8.')),
       li(r'Punkten är \((8,\ 16)\)', p('Båda plantorna är 16 cm höga efter 8 veckor.'))],
      'Plantorna är lika höga efter 8 veckor.', 'Var möts de två linjerna? Läs av på den horisontella axeln.', 8,
      formaga=('procedur', 'begrepp'))

    R = Ram(0, 12, 1, 2, 5, ytitel='antal elever', mb=42)
    f = histogram(['2,0', '2,5', '3,0', '3,5', '4,0', '4,5'], [3, 7, 10, 6, 2], R,
                  'Histogram över längdhopp: 2,0–2,5 m: 3, 2,5–3,0 m: 7, 3,0–3,5 m: 10, 3,5–4,0 m: 6, 4,0–4,5 m: 2',
                  'hopplängd (m)')
    K(AV, 1, p('I histogrammet visas hur långt eleverna i en klass hoppade i längdhopp.') + f
      + p('Hur många av eleverna hoppade kortare än 3,0 m?'),
      [li(r'Kortare än \(3{,}0\) m: de två staplarna till vänster', p('Staplarna för 2,0–2,5 m och 2,5–3,0 m.')),
       li('Lägg ihop staplarnas höjder', mt('3+7=10'))],
      '10 elever hoppade kortare än 3,0 m.', 'Vilka staplar ligger till vänster om 3,0 på den horisontella axeln?', 10,
      formaga=('procedur',))

    K(PJ, 1, p(r'I ett cirkeldiagram över hur eleverna på en skola tar sig till skolan har sektorn för cykel vinkeln \(63^\circ\).')
      + p('Hur många procent av eleverna cyklar?'),
      [li(r'Hela cirkeln är \(360^\circ\) och motsvarar \(100\ \%\)', p('Sektorns andel av cirkeln är cyklisternas andel.')),
       li(ANDEL, mt(r'\frac{63}{360}=0{,}175=17{,}5\ \%'))],
      '17,5 % av eleverna cyklar.', 'Hur stor del av ett helt varv är 63°?', 17.5,
      enhet='%', mr=True, formaga=('begrepp', 'procedur'))

    tb = tabell(['', 'Har sett filmen', 'Har inte sett filmen'],
                [['13–19 år', '34', '16'], ['20–39 år', '27', '43'], ['40 år eller äldre', '12', '58']], 420)
    K(AV, 1, p('En biograf frågade 190 personer om de har sett en ny film. I tabellen visas svaren.') + tb
      + p('Bestäm hur många av dem som har sett filmen som är minst 20 år.'),
      [li('Minst 20 år: de två nedersta raderna', p('Raderna 20–39 år och 40 år eller äldre.')),
       li(r'Lägg ihop kolumnen ”Har sett filmen”: \(27+12\)', mt('27+12=39'))],
      '39 av dem som har sett filmen är minst 20 år.', 'Vilka rader gäller personer som är 20 år eller äldre?', 39,
      formaga=('procedur', 'begrepp'))

    R = Ram(0, 100, 10, 20, 5, ytitel='andel (%)')
    f = stapel(['mån', 'tis', 'ons', 'tor', 'fre'], [[78, 81, 74, 85, 62]], R,
               'Andel elever som åt skollunch: måndag 78 %, tisdag 81 %, onsdag 74 %, torsdag 85 %, fredag 62 %',
               visa=True, suffix=NB + '%')
    K(PJ, 1, p('På en skola går 650 elever. Diagrammet visar hur stor andel av eleverna som åt skollunch varje dag under en vecka.')
      + f + p('Hur många elever åt skollunch på fredagen?'),
      [li('Läs av fredagens andel', p('På fredagen åt 62 % av eleverna.')),
       li(DELEN, mt(r'0{,}62\cdot650=403'))],
      '403 elever åt skollunch på fredagen.', 'Räkna ut 62 % av alla elever på skolan.', 403,
      mr=True, formaga=('procedur',))

    # ------------------------------------------------------------------ nivå 2
    R = Ram(400, 700, 10, 50, 5, ytitel='pris (kr)', fin=None)
    f = linjed(['2021', '2022', '2023', '2024', '2025'], [[500, 520, 560, 610, 660]], R,
               'Pris för ett månadskort: 2021 500 kr, 2022 520 kr, 2023 560 kr, 2024 610 kr, 2025 660 kr')
    K(PJ, 2, p('Linjediagrammet visar vad ett månadskort för bussen kostade olika år.') + f
      + p('Beräkna med hur många procent priset steg från 2021 till 2025.'),
      [li('Läs av priserna', p(r'2021: 500 kr. 2025: 660 kr. Lägg märke till att \(y\)-axeln börjar på 400 kr.')),
       li('Prisökningen i kronor', mt(r'660-500=160\ \text{kr}')),
       li(PROC, mt(r'\frac{160}{500}=0{,}32=32\ \%'))],
      'Priset steg med 32 %.', 'Jämför prisökningen i kronor med priset 2021.', 32,
      enhet='%', mr=True, formaga=('procedur', 'begrepp'))

    R = Ram(0, 80, 10, 20, 2, W=360, ytitel='andel som röstade (%)')
    f = stapel(['2022', '2026'], [[60, 69]], R, 'Andel elever som röstade i skolvalet: 2022 60 %, 2026 69 %',
               visa=True, suffix=NB + '%')
    q = K(PJ, 2, p('Diagrammet visar hur stor andel av eleverna som röstade i skolvalet 2022 och 2026.') + f
          + p('Bestäm hur mycket andelen ökade, dels i procentenheter, dels i procent.'),
          [li(r'Ökning i procentenheter: skillnaden mellan andelarna \(69-60\)', mt(r'69-60=9\ \text{procentenheter}')),
           li(PROC, mt(r'\frac{9}{60}=0{,}15=15\ \%')),
           li('Två olika mått', p('Procentenheter är skillnaden mellan två procenttal. Procent jämför ökningen med 60 %.'))],
          'Andelen ökade med 9 procentenheter, vilket är 15 %.',
          'Procentenheter är skillnaden mellan procenttalen. För procent jämför du ökningen med det gamla värdet.',
          [9, 15], mr=True, formaga=('begrepp', 'procedur'))
    ordnad(q, [9, 15], ['ökning i procentenheter', 'ökning i procent'])
    q['svarEnhet'] = ['procentenheter', '%']

    R = Ram(0, 35, 1, 5, 3, ytitel='antal elever')
    f = staplad(['2A', '2B', '2C'], [[14, 8, 6], [10, 7, 14], [16, 5, 9]], R,
                'Staplat diagram över språkval. 2A: spanska 14, tyska 8, franska 6. 2B: spanska 10, tyska 7, franska 14. '
                '2C: spanska 16, tyska 5, franska 9', ['spanska', 'tyska', 'franska'])
    K(AV, 2, p('Diagrammet visar vilket språk eleverna i tre klasser läser. Varje elev läser ett språk.') + f
      + p('Bestäm hur många elever i 2B som läser franska.'),
      [li('Franska är den översta delen av stapeln för 2B', p('Den delen börjar vid 17 och slutar vid 31.')),
       li(r'Delens höjd: \(31-17\)', mt('31-17=14'))],
      '14 elever i 2B läser franska.', 'Läs av var den översta delen börjar och slutar. Höjden är skillnaden.', 14,
      formaga=('procedur', 'begrepp'))

    tb = tabell(['', 'Tränar minst tre gånger i veckan', 'Tränar mindre'], [['År 1', '72', '108'], ['År 3', '98', '42']], 420)
    K(PJ, 2, p('I tabellen visas hur många elever i år 1 och år 3 som tränar minst tre gånger i veckan.') + tb
      + p('Bestäm hur många procent av dem som tränar minst tre gånger i veckan som går i år 1.'),
      [li('Det hela är alla som tränar minst tre gånger i veckan', mt('72+98=170')),
       li(ANDEL, mt(r'\frac{72}{170}\approx0{,}424=42{,}4\ \%'))],
      '42,4 % av dem som tränar minst tre gånger i veckan går i år 1.',
      'Det hela är bara de elever som tränar minst tre gånger i veckan, inte alla elever.', 42.4,
      tol=0.05, enhet='%', mr=True, formaga=('begrepp', 'procedur'))

    tb = tabell(['', 'Jönköping', 'Linköping', 'Norrköping'],
                [['Linköping', '129', '', ''], ['Norrköping', '170', '43', ''], ['Örebro', '199', '117', '120']], 400)
    K(AV, 2, p('I tabellen visas avståndet i kilometer mellan fyra städer.') + tb
      + p('Lisa kör från Örebro till Linköping och sedan vidare till Jönköping. Hur lång är resan?'),
      [li('Läs av de två sträckorna', p('Örebro–Linköping: raden Örebro och kolumnen Linköping, 117 km. '
                                       'Linköping–Jönköping: raden Linköping och kolumnen Jönköping, 129 km.')),
       li(r'Lägg ihop sträckorna: \(117+129\)', mt(r'117+129=246\ \text{km}'))],
      'Resan är 246 km.', 'Varje avstånd står där raden för den ena staden möter kolumnen för den andra.', 246,
      enhet='km', formaga=('procedur',))

    f = cirkeld([('Buss', 36), ('Cykel', 28), ('Går', 22), ('Bil', 14)],
                'Cirkeldiagram: buss 36 %, cykel 28 %, går 22 %, bil 14 %')
    K(PJ, 2, p('Cirkeldiagrammet visar hur eleverna i en årskurs tar sig till skolan. 54 av eleverna åker buss.') + f
      + p('Hur många elever går i årskursen?'),
      [li('Läs av bussens andel', p('36 % av eleverna åker buss, och det är 54 elever.')),
       li(r'Det hela \(=\dfrac{\text{delen}}{\text{andelen}}\)', mt(r'\frac{54}{0{,}36}=150')),
       li('Kontroll', mt(r'0{,}36\cdot150=54'))],
      'Det går 150 elever i årskursen.', '36 % av alla är 54 elever. Hur många är 100 %?', 150,
      mr=True, formaga=('procedur', 'begrepp'))

    tb = tabell(['Antal mål i matchen', 'Antal matcher'], [['0', '3'], ['1', '5'], ['2', '6'], ['3', '4'], ['4', '2']], 320)
    K(AV, 2, p('I tabellen visas hur många mål ett fotbollslag gjorde i sina matcher under en säsong.') + tb
      + p('Beräkna medelvärdet av antalet mål per match.'),
      [li('Antal matcher', mt('3+5+6+4+2=20')),
       li('Antal mål: mål per match gånger antal matcher', mt(r'0\cdot3+1\cdot5+2\cdot6+3\cdot4+4\cdot2=37')),
       li(MEDEL, mt(r'\frac{37}{20}=1{,}85'))],
      'Medelvärdet är 1,85 mål per match.', 'Räkna ut hur många mål laget gjorde totalt och dela med antalet matcher.', 1.85,
      mr=True, formaga=('procedur', 'begrepp'))

    R = Ram(0, 10, 1, 2, 5, ytitel='antal elever', mb=42)
    f = histogram([0, 10, 20, 30, 40, 50], [2, 5, 9, 6, 3], R,
                  'Histogram över provpoäng: 0–10: 2, 10–20: 5, 20–30: 9, 30–40: 6, 40–50: 3', 'poäng')
    r = '20–30 poäng'
    K(AV, 2, p('I histogrammet visas poängen för 25 elever på ett prov.') + f
      + p('I vilket intervall ligger medianen?'),
      [li(r'Medianen är det mittersta värdet: nummer \(13\) av \(25\)', p('Tolv resultat ligger under och tolv över.')),
       li('Räkna elever från vänster', al(r'0\text{–}10:\ 2', r'0\text{–}20:\ 2+5=7', r'0\text{–}30:\ 7+9=16')),
       li(r'Nummer \(13\) finns bland de \(16\) lägsta men inte bland de \(7\) lägsta', p('Medianen ligger i intervallet 20–30 poäng.'))],
      'Medianen ligger i intervallet 20–30 poäng.', 'Vilket nummer har det mittersta av 25 resultat? Räkna staplarna från vänster.',
      r, fmt='text', formaga=('begrepp', 'procedur'),
      alt=[('10–20 poäng', 'Upp till 20 poäng finns bara 2 + 5 = 7 elever. Det 13:e resultatet är högre.'),
           (r, None),
           ('30–40 poäng', 'Det 13:e resultatet nås redan i intervallet 20–30, eftersom 2 + 5 + 9 = 16.'),
           ('40–50 poäng', 'Medianen ligger mitt i ordningen, inte bland de högsta resultaten.')])

    tb = tabell(['Förpackning', 'Pris'], [['500 g', '18,90 kr'], ['750 g', '26,50 kr'], ['1,5 kg', '49,90 kr'], ['2 kg', '69,00 kr']], 300)
    r = '1,5 kg'
    K(PJ, 2, p('I tabellen visas priset för fyra förpackningar med havregryn.') + tb
      + p('Vilken förpackning har lägst kilopris?'),
      [li(r'Kilopris \(=\dfrac{\text{pris}}{\text{vikt i kg}}\)',
          al(r'500\ \text{g}:\ \frac{18{,}90}{0{,}5}=37{,}80\ \text{kr/kg}', r'750\ \text{g}:\ \frac{26{,}50}{0{,}75}\approx35{,}33\ \text{kr/kg}',
             r'1{,}5\ \text{kg}:\ \frac{49{,}90}{1{,}5}\approx33{,}27\ \text{kr/kg}', r'2\ \text{kg}:\ \frac{69{,}00}{2}=34{,}50\ \text{kr/kg}')),
       li('Jämför kilopriserna', p('Lägst är 33,27 kr/kg, för förpackningen på 1,5 kg.'))],
      'Förpackningen på 1,5 kg har lägst kilopris.', 'Räkna ut vad ett kilo kostar i varje förpackning.', r, fmt='text',
      mr=True, formaga=('procedur', 'problemlösning'),
      alt=[('500 g', 'Kilopriset är 18,90 / 0,5 = 37,80 kr, det högsta av de fyra.'),
           ('2 kg', 'Den största förpackningen kostar 34,50 kr/kg. Den är inte billigast per kilo.'),
           (r, None),
           ('750 g', 'Kilopriset är 26,50 / 0,75 ≈ 35,33 kr.')])

    R = Ram(0, 600, 50, 100, 2, W=380, ytitel='sålda per vecka')
    f = stapel(['Smoothie', 'Kaffe'], [[125, 400], [160, 492]], R,
               'Sålda per vecka: smoothie 125 år 2024 och 160 år 2025, kaffe 400 år 2024 och 492 år 2025',
               namn=['2024', '2025'], visa=True)
    K(PJ, 2, p('Ett kafé säljer smoothies och kaffe. Diagrammet visar hur många som såldes per vecka 2024 och 2025.') + f
      + p('Försäljningen ökade för båda varorna. Bestäm med hur många procent försäljningen ökade för den vara som ökade mest i procent.'),
      [li('Ökningen i antal', al(r'\text{Smoothie: }160-125=35', r'\text{Kaffe: }492-400=92')),
       li(PROC, al(r'\text{Smoothie: }\frac{35}{125}=0{,}28=28\ \%', r'\text{Kaffe: }\frac{92}{400}=0{,}23=23\ \%')),
       li('Jämför', p('Kaffet ökade mest i antal, men smoothies ökade mest i procent.'))],
      'Smoothies ökade mest i procent, med 28 %.', 'Räkna ut den procentuella ökningen för varje vara för sig.', 28,
      enhet='%', mr=True, formaga=('procedur', 'begrepp'))

    # ------------------------------------------------------------------ nivå 3
    f = tva_cirklar(['Skola A (300 elever)', 'Skola B (450 elever)'],
                    [[('Cykel', 30), ('Buss', 45), ('Går', 25)], [('Cykel', 40), ('Buss', 35), ('Går', 25)]],
                    ['Cykel', 'Buss', 'Går'],
                    'Två cirkeldiagram. Skola A med 300 elever: cykel 30 %, buss 45 %, går 25 %. Skola B med 450 elever: cykel 40 %, buss 35 %, går 25 %')
    K(PJ, 3, p('Cirkeldiagrammen visar hur eleverna på två skolor tar sig till skolan.') + f
      + p('Hur många procent av alla elever på de två skolorna cyklar?'),
      [li(DELEN + ' för varje skola', al(r'\text{A: }0{,}30\cdot300=90', r'\text{B: }0{,}40\cdot450=180')),
       li('Alla elever och alla som cyklar', al(r'300+450=750', r'90+180=270')),
       li(ANDEL, mt(r'\frac{270}{750}=0{,}36=36\ \%')),
       li('Därför blir det inte 35 %', p('Medelvärdet av 30 % och 40 % gäller bara om skolorna är lika stora. Skola B är större och väger tyngre.'))],
      '36 % av alla elever cyklar.', 'Räkna ut antalet cyklister på varje skola innan du räknar ut andelen.', 36,
      enhet='%', mr=True, formaga=('problemlösning', 'begrepp'))

    tb = tabell(['Dag', 'mån', 'tis', 'ons', 'tor', 'fre'], [['Sålda koppar', '128', '135', '150', '141', '?']], 420)
    K(AV, 3, p('I tabellen visas hur många koppar kaffe ett kafé sålde en vecka. Siffran för fredagen saknas. '
               'Under veckans fem dagar sålde kaféet i medeltal 142 koppar per dag.') + tb
      + p('Hur många koppar sålde kaféet på fredagen?'),
      [li(MEDEL + ' ger summan', mt(r'142\cdot5=710')),
       li('Summan för måndag–torsdag', mt('128+135+150+141=554')),
       li('Det som är kvar är fredagen', mt('710-554=156')),
       li('Kontroll', mt(r'\frac{554+156}{5}=\frac{710}{5}=142'))],
      'Kaféet sålde 156 koppar på fredagen.', 'Hur många koppar såldes totalt under veckan om medelvärdet är 142?', 156,
      mr=True, formaga=('problemlösning', 'procedur'))

    R = Ram(40, 50, 1, 2, 6, ytitel='antal olyckor', ml=44)
    f = linjed(['2020', '2021', '2022', '2023', '2024', '2025'], [[48, 47, 45, 44, 43, 42]], R,
               'Antal olyckor 2020–2025: 48, 47, 45, 44, 43, 42. Axeln börjar på 40')
    r = 'Nej, antalet minskade med 12,5 %.'
    K(PJ, 3, p('En tidning visar diagrammet nedan under rubriken ”Olyckorna har halverats”.') + f
      + p('Stämmer rubriken?'),
      [li(r'Lägg märke till att \(y\)-axeln börjar på \(40\)', p('Linjen ser ut att falla mycket eftersom axeln inte börjar på 0.')),
       li('Läs av', p('2020: 48 olyckor. 2025: 42 olyckor. Minskningen är 6 olyckor.')),
       li(PROC, mt(r'\frac{6}{48}=0{,}125=12{,}5\ \%')),
       li('Slutsats', p('Halverat skulle betyda 24 olyckor. Antalet minskade bara med 12,5 %.'))],
      'Nej. Antalet olyckor minskade från 48 till 42, det vill säga med 12,5 %.',
      'Titta på var y-axeln börjar. Läs av antalet olyckor 2020 och 2025.', r, fmt='text',
      mr=True, formaga=('resonemang', 'begrepp'),
      alt=[('Ja, linjen sjunker till mindre än hälften av sin höjd.', 'Linjen ser ut att halveras bara för att y-axeln börjar på 40 och inte på 0.'),
           ('Nej, antalet minskade med 6 %.', '6 är minskningen i antal olyckor, inte i procent.'),
           (r, None),
           ('Nej, antalet minskade med 14,3 %.', 'Ändringen ska jämföras med värdet 2020, 48, inte med 42.')])

    tb = tabell(['Kommun', 'Cykelstölder', 'Invånare'], [['Ås', '84', '56' + NB + '000'], ['Berga', '42', '24' + NB + '000']], 340)
    K(PJ, 3, p('I tabellen visas antalet anmälda cykelstölder under ett år i två kommuner.') + tb
      + p('Bestäm antalet cykelstölder per 1' + NB + '000 invånare i den kommun där cykelstölder var vanligast.'),
      [li(r'Antal per 1 000 invånare \(=\dfrac{\text{antal stölder}}{\text{antal tusental invånare}}\)',
          al(r'\text{Ås: }\frac{84}{56}=1{,}5', r'\text{Berga: }\frac{42}{24}=1{,}75')),
       li('Jämför', p('Ås har flest stölder, men Berga har flest stölder per invånare.'))],
      'I Berga var det 1,75 cykelstölder per 1' + NB + '000 invånare.',
      'Kommunerna är olika stora. Jämför antalet stölder per 1 000 invånare.', 1.75,
      mr=True, formaga=('problemlösning', 'begrepp'))

    R = Ram(0, 16, 1, 2, 4, ytitel='antal besökare', mb=42)
    f = histogram([10, 20, 30, 40, 50], [6, 14, 12, 8], R,
                  'Histogram över ålder: 10–20 år: 6, 20–30 år: 14, 30–40 år: 12, 40–50 år: 8', 'ålder (år)')
    K(AV, 3, p('I histogrammet visas åldern hos 40 besökare på en konsert.') + f
      + p('Uppskatta medelåldern med hjälp av klassmitterna.'),
      [li('Klassmitterna är mitten av varje intervall', p('15, 25, 35 och 45 år.')),
       li('Summan av åldrarna: klassmitt gånger antal', mt(r'15\cdot6+25\cdot14+35\cdot12+45\cdot8=1\,220')),
       li(MEDEL, mt(r'\frac{1\,220}{40}=30{,}5'))],
      'Medelåldern är 30,5 år.', 'Låt alla i en stapel ha åldern mitt i intervallet.', 30.5,
      mr=True, formaga=('procedur', 'begrepp'))

    # ------------------------------------------------------------------ nivå 4
    f = procentstaplar([('År 1 (240 elever)', [35, 40, 25]), ('År 2 (200 elever)', [45, 30, 25])], ['idrott', 'musik', 'bild'],
                       'Liggande staplar. År 1 med 240 elever: idrott 35 %, musik 40 %, bild 25 %. År 2 med 200 elever: idrott 45 %, musik 30 %, bild 25 %')
    K(PJ, 4, p('Eleverna i år 1 och år 2 har valt idrott, musik eller bild. Diagrammet visar hur valen fördelades i varje årskurs.') + f
      + p('Bestäm hur många procent av alla som valde idrott som går i år 2.'),
      [li(DELEN + ' för varje årskurs', al(r'\text{År 1: }0{,}35\cdot240=84', r'\text{År 2: }0{,}45\cdot200=90')),
       li('Det hela är alla som valde idrott', mt('84+90=174')),
       li(ANDEL, mt(r'\frac{90}{174}\approx0{,}517=51{,}7\ \%'))],
      '51,7 % av dem som valde idrott går i år 2.',
      'Räkna först om procenten till antal elever i varje årskurs. Vilka är det hela?', 51.7,
      tol=0.05, enhet='%', mr=True, formaga=('problemlösning', 'begrepp'))

    R = Ram(-30, 30, 5, 10, 3, W=380, ytitel='ändring (%)', ml=46)
    f = stapel(['2023', '2024', '2025'], [[25, -20, 15]], R,
               'Ändring av antalet medlemmar jämfört med året innan: 2023 plus 25 %, 2024 minus 20 %, 2025 plus 15 %',
               visa=True, suffix=NB + '%')
    K(PJ, 4, p('Diagrammet visar med hur många procent antalet medlemmar i en förening ändrades varje år, jämfört med året innan. '
               'I slutet av 2022 hade föreningen 400 medlemmar.') + f
      + p('Hur många medlemmar hade föreningen i slutet av 2025?'),
      [li(r'Förändringsfaktorer: \(+25\ \%\) ger \(1{,}25\), \(-20\ \%\) ger \(0{,}80\) och \(+15\ \%\) ger \(1{,}15\)',
          p('Varje ändring räknas på antalet året innan.')),
       li('Multiplicera med faktorerna i tur och ordning', mt(r'400\cdot1{,}25\cdot0{,}80\cdot1{,}15=460')),
       li('Därför går det inte att lägga ihop procenten', p('25 − 20 + 15 = 20 % skulle ge 480. Men minskningen 2024 räknas på 500 medlemmar, inte på 400.'))],
      'Föreningen hade 460 medlemmar i slutet av 2025.', 'Gör om varje procentuell ändring till en förändringsfaktor.', 460,
      mr=True, formaga=('problemlösning', 'procedur'))

    f = cirkeld([('Resa', 50), ('Fest', 25), ('Tröjor', 15), ('Övrigt', 10)],
                'Cirkeldiagram över klasskassan: resa 50 %, fest 25 %, tröjor 15 %, övrigt 10 %')
    K(PJ, 4, p('En klass har 12' + NB + '000 kr i klasskassan. Cirkeldiagrammet visar hur pengarna ska användas.') + f
      + p('Året därpå har kassan ökat med 3' + NB + '000 kr, och hela ökningen går till resan. '
          'Hur stor vinkel får sektorn för resan i ett nytt cirkeldiagram?'),
      [li(DELEN, al(r'\text{Resan förut: }0{,}50\cdot12\,000=6\,000\ \text{kr}', r'\text{Resan nu: }6\,000+3\,000=9\,000\ \text{kr}',
                    r'\text{Hela kassan nu: }12\,000+3\,000=15\,000\ \text{kr}')),
       li(ANDEL, mt(r'\frac{9\,000}{15\,000}=0{,}6')),
       li(r'Sektorns vinkel \(=\) andelen \(\cdot\,360^\circ\)', mt(r'0{,}6\cdot360^\circ=216^\circ'))],
      'Sektorn för resan får vinkeln 216°.', 'Räkna ut resans pengar och hela kassan efter ökningen. Hur stor del är resan?', 216,
      enhet='°', mr=True, formaga=('problemlösning', 'begrepp'))

    # ------------------------------------------------------------------ nivå 5
    tb = tabell(['Grupp', 'Andel som har sett filmen'], [['Unga', '25' + NB + '%'], ['Äldre', '55' + NB + '%'], ['Alla tillfrågade', '34' + NB + '%']], 340)
    K(PJ, 5, p('I en undersökning delades de tillfrågade in i unga och äldre. I tabellen visas hur stor andel som hade sett en viss film.') + tb
      + p('Bestäm hur många procent av de tillfrågade som var unga.'),
      [li(r'Låt andelen unga vara \(x\). Då är andelen äldre \(1-x\)', p('Andelen av alla som har sett filmen blir ett vägt medelvärde.')),
       li(r'Ställ upp ekvationen \(0{,}25x+0{,}55(1-x)=0{,}34\)', al(r'0{,}25x+0{,}55-0{,}55x=0{,}34', r'-0{,}30x=-0{,}21', r'x=0{,}7')),
       li('Kontroll med 1 000 tillfrågade', mt(r'0{,}25\cdot700+0{,}55\cdot300=175+165=340') + p('340 av 1 000 är 34 %.'))],
      '70 % av de tillfrågade var unga.', 'Kalla andelen unga för x. Hur stor andel av alla har då sett filmen?', 70,
      enhet='%', mr=True, formaga=('problemlösning', 'resonemang'))

    R = Ram(80, 180, 10, 20, 5, ytitel='index', ml=46)
    f = linjed(['2020', '2021', '2022', '2023', '2024'], [[100, 112, 168, 140, 126]], R,
               'Prisindex för el: 2020 100, 2021 112, 2022 168, 2023 140, 2024 126')
    q = K(PJ, 5, p('Linjediagrammet visar ett prisindex för el, där 2020 har index 100. Familjen Berg betalade 18' + NB + '900 kr för el 2022. '
                   'Från 2022 till 2024 minskade familjen sin elförbrukning med 20 %, och elpriset följde indexet.') + f
          + p('Bestäm vad familjen betalade för el 2024 och hur många procent mindre det var än 2022.'),
          [li('Läs av index', p('2022: 168. 2024: 126.')),
           li(r'Prisets förändringsfaktor \(=\dfrac{\text{nytt index}}{\text{gammalt index}}\)', mt(r'\frac{126}{168}=0{,}75')),
           li(r'Förbrukningen minskade med \(20\ \%\): faktorn \(0{,}80\)', mt(r'18\,900\cdot0{,}75\cdot0{,}80=11\,340\ \text{kr}')),
           li('Total förändringsfaktor', mt(r'0{,}75\cdot0{,}80=0{,}60') + p('Kostnaden är 60 % av kostnaden 2022, det vill säga 40 % mindre.'))],
          'Familjen betalade 11' + NB + '340 kr 2024, vilket är 40 % mindre än 2022.',
          'Både priset och förbrukningen ändrades. Gör om varje ändring till en förändringsfaktor.', [11340, 40],
          mr=True, formaga=('problemlösning', 'modellering'))
    ordnad(q, [11340, 40], ['kostnad 2024', 'minskning i procent'])
    q['svarEnhet'] = ['kr', '%']


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
