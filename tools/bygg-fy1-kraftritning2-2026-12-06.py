"""Fy1 kapitel 4: ritkort där eleven sätter ut krafter, del 2: lutande plan, fjädrar och moment (2026-12-06, omgång 16).

Fortsättning på tools/bygg-fy1-kraftritning-2026-12-06.py (samma användarbeslut och samma regler). Alla kort har
spel: false och visas bara i Uppgiftslabbet.
Logg: agent/FY1_KRAFTRITNING_2026-12-06.md.
python tools/bygg-fy1-kraftritning2-2026-12-06.py [--skriv]"""
import importlib.util
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _ladda(namn, fil):
    s = importlib.util.spec_from_file_location(namn, os.path.join(HERE, fil))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


NV = _ladda('nv', 'bygg-fy1-newton-variation-2026-12-04.py')
VN = _ladda('vn', 'bygg-fy1-vt-newton1-2026-12-06.py')
KR = _ladda('kr', 'bygg-fy1-kraftritning-2026-12-06.py')
KF = _ladda('kf', 'fy1_kraftfigur.py')
NV.NY.clear()
facit, NY = NV.facit, NV.NY
Fig, Plan, los_normalkraft = KF.Fig, VN.Plan, VN.los_normalkraft
dela_normalkraft, los_x, hand = KR.dela_normalkraft, KR.los_x, KR.hand
BANK = os.path.join(HERE, '..', 'uppgifter.js')
BR = ['begrepp', 'resonemang']
HUD, SKO = KR.HUD, KR.SKO
FRI = VN.FRI
RITA = KR.RITA
p = KR.p


def ritkort(id_, omr, fam, nyckel, typ, tn, t, s, h, poang, niva='E'):
    """Uppgift för papper (Uppgiftslabbet): eleven ritar. Kunskapsgymmet hoppar över den (spel: false)."""
    NV.kort(id_, omr, fam, nyckel, typ, tn, t, s, h, BR, svar=(0, None, None), niva=niva)
    u = NY[-1]
    u['kap'] = 4
    u['poang'] = poang
    u['s'] = re.sub(r'<p>(<div class="fig">.*?</div>)</p>', r'\1', u['s'], flags=re.S)
    for k in ('svarFormat', 'svarVardesiffror', 'svarEnhet'):
        u.pop(k, None)
    u.update({'svarstyp': 'resonemang', 'rättSvar': None, 'tolerans': None, 'självrättning': False, 'spel': False,
              'manuellKomplettering': True})


def sluttning(f, pl, u0, u1):
    x1, _ = pl.P(u1, 0)
    x0, _ = pl.P(u0, 0)
    f.poly([pl.P(u0, 0), pl.P(u1, 0), (x1, f.y0 + f.h), (x0, f.y0 + f.h)], fyll='#f3f7fa', farg=KF.MARK, klipp=True)


def fjader(f, x1, y1, x2, y2, varv=8, bredd=12, farg='#526777'):
    """Fjäder som sicksacklinje mellan (x1, y1) och (x2, y2), med raka ändar."""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    a, b = 0.1 * L, 0.9 * L
    pts = [(x1, y1), (x1 + ux * a, y1 + uy * a)]
    n = 2 * varv
    for i in range(1, n):
        s = a + (b - a) * i / n
        k = bredd if i % 2 else -bredd
        pts.append((x1 + ux * s + nx * k, y1 + uy * s + ny * k))
    pts += [(x1 + ux * b, y1 + uy * b), (x2, y2)]
    d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    f.bana(d, farg=farg, w=2.5)


def vagg(f, x0, x1, y1):
    f.add(f'<rect x="{x0}" y="{f.y0}" width="{x1 - x0}" height="{y1 - f.y0}" fill="#dfe6ec" stroke="{SKO}" stroke-width="2"/>')


# ======================== Lutande plan ========================
KLP = 'Krafter på lutande plan'


def fig_puck(med):
    pl = Plan(40, 290, 20)
    f = Fig(480, 320)
    f.beskar(90, 230)
    sluttning(f, pl, -40, 470)
    f.poly([pl.P(200, 0), pl.P(260, 0), pl.P(260, 14), pl.P(200, 14)], fyll='#2b2b2b')
    if not med:
        f.pil(*pl.P(205, 60), *pl.P(295, 60), KF.MARK, 2.5)
        x, y = pl.P(250, 80)
        f.etikett(x, y, 'v', stl=16)
        return f
    cx, cy = pl.P(230, 7)
    Fg = 100
    f.kraft('Fg', cx, cy, 0, Fg, KF.FG, cx + 10, cy + Fg - 6, 'start')
    u, (nx, ny), (ndx, ndy) = los_normalkraft(f, pl, Fg * math.cos(pl.t), cx, cy)
    assert 205 < u < 255, u
    f.kraft('N', nx, ny, ndx, ndy, KF.FN, nx + ndx - 8, ny + ndy - 2, 'end')
    return f


def fig_bil_backe(med):
    pl = Plan(30, 300, 12)
    f = Fig(500, 330)
    f.beskar(110, 220)
    sluttning(f, pl, -40, 480)
    kropp = [(112, 20), (112, 56), (172, 62), (206, 100), (300, 100), (336, 62), (372, 54), (372, 20)]
    f.poly([pl.P(u, w) for u, w in kropp], fyll='#7fb3d5')
    f.poly([pl.P(u, w) for u, w in [(212, 66), (250, 66), (250, 92), (214, 92)]], fyll='#eef6fb', w=1.5)
    f.poly([pl.P(u, w) for u, w in [(258, 66), (320, 66), (296, 92), (258, 92)]], fyll='#eef6fb', w=1.5)
    for u in (150, 330):
        x, y = pl.P(u, 20)
        f.cirkel(x, y, 20, fyll='#5b6773')
        f.cirkel(x, y, 7, fyll='#cfd6dc', w=1.5)
    if med:
        Fg = 120
        cx, cy = pl.P(250, 55)
        f.kraft('Fg', cx, cy, 0, Fg, KF.FG, cx + 10, cy + Fg - 6, 'start')
        fx, fy = pl.P(150, 0)
        dx, dy = pl.V(Fg * math.sin(pl.t))
        tx, ty = pl.P(166, -20)
        f.kraft('f', fx, fy, dx, dy, KF.FF, tx, ty, 'middle')
        n1, n2 = dela_normalkraft(f, pl, Fg * math.cos(pl.t), 150, 330, cx, cy)
        for u, n, namn, d in ((150, n1, 'N₁', -12), (330, n2, 'N₂', 12)):
            x, y = pl.P(u)
            dx, dy = pl.V(0, n)
            f.kraft(namn, x, y, dx, dy, KF.FN, x + dx + d, y + dy - 2, 'end' if d < 0 else 'start')
        f.jamvikt(cx, cy)
    return f


def fig_hor_kraft(med):
    pl = Plan(40, 300, 25)
    f = Fig(480, 330)
    f.beskar(80, 250)
    sluttning(f, pl, -40, 460)
    f.poly([pl.P(150, 0), pl.P(270, 0), pl.P(270, 70), pl.P(150, 70)], fyll='#d8b98a')
    hx, hy = pl.P(150, 35)
    f.linje(hx - 120, hy, hx - 14, hy, HUD, 10)
    hand(f, hx - 10, hy, 11, 9)
    if med:
        Fg = 110
        cx, cy = pl.P(210, 35)
        f.kraft('Fg', cx, cy, 0, Fg, KF.FG, cx + 10, cy + Fg - 6, 'start')
        F = Fg * math.tan(pl.t)
        f.kraft('F', hx, hy, F, 0, KF.FX, hx + 22, hy - 10, 'middle')
        u, (nx, ny), (ndx, ndy) = los_normalkraft(f, pl, Fg / math.cos(pl.t), cx, cy)
        assert 155 < u < 265, u
        f.kraft('N', nx, ny, ndx, ndy, KF.FN, nx + ndx - 8, ny + ndy - 2, 'end')
        f.jamvikt(cx, cy)
    return f


# ======================== Fjädrar ========================
HL = 'Hookes lag och fjäderkonstant'


def fig_kloss_fjader(med):
    f = Fig(300, 290)
    f.beskar(84, 206)
    f.mark(270)
    fjader(f, 150, 270, 150, 190, 6, 16)
    f.lada(100, 120, 100, 70, fyll='#cfe3f1')
    if med:
        f.kraft('Ffjäder', 150, 190, 0, -80, KF.FX, 162, 104, 'start')
        f.kraft('Fg', 150, 155, 0, 80, KF.FG, 174, 238, 'start')
        f.jamvikt(150, 155)
    return f


def fig_lada_fjader(med):
    f = Fig(460, 280)
    f.beskar(112, 168)
    f.mark(220, 0, 420)
    vagg(f, 420, 460, 280)
    f.lada(120, 140, 120, 80, fyll='#d8b98a')
    fjader(f, 240, 180, 420, 180, 7, 12)
    if med:
        f.kraft('Fg', 180, 180, 0, 80, KF.FG, 192, 270, 'start')
        f.kraft('Ffjäder', 240, 180, 50, 0, KF.FX, 266, 164, 'middle')
        f.kraft('f', 150, 220, -50, 0, KF.FF, 112, 244, 'middle')
        xN = los_x(f, 220, -80, 180, 180)
        assert 185 < xN < 235, xN
        f.kraft('N', xN, 220, 0, -80, KF.FN, xN + 12, 134, 'start')
        f.jamvikt(180, 180)
    return f


def fig_tva_fjadrar(med):
    f = Fig(500, 250)
    f.beskar(92, 158)
    f.mark(190, 30, 470)
    vagg(f, 0, 30, 250)
    vagg(f, 470, 500, 250)
    f.lada(180, 130, 140, 60, fyll='#cfe3f1')
    fjader(f, 30, 160, 180, 160, 5, 12)
    fjader(f, 320, 160, 470, 160, 11, 12)
    if med:
        f.kraft('Fg', 250, 160, 0, 70, KF.FG, 262, 240, 'start')
        f.kraft('N', 250, 190, 0, -70, KF.FN, 262, 112, 'start')
        f.kraft('F₁', 180, 160, -50, 0, KF.FX, 150, 144, 'middle')
        f.kraft('F₂', 320, 160, -35, 0, KF.FX, 304, 144, 'middle')
    return f


# ======================== Moment ========================
MH = 'Momentjämvikt och hävstänger'
TT = 'Tyngdpunkt och tippning'


def barn(f, x, y, s):
    """Ett sittande barn med kroppen ovanför (x, y); s = storlek."""
    f.add(f'<rect x="{x - 14 * s:.1f}" y="{y - 50 * s:.1f}" width="{28 * s:.1f}" height="{50 * s:.1f}" rx="{9 * s:.1f}" fill="#5b9bd5" stroke="{SKO}" stroke-width="2"/>')
    f.cirkel(x, y - 64 * s, 13 * s, fyll=HUD)


def fig_gungbrada(med):
    f = Fig(500, 250)
    f.mark(230)
    f.poly([(250, 180), (226, 230), (274, 230)], fyll='#9aa9b6')
    f.lada(40, 170, 420, 10, fyll='#c98b4f', rx=2)
    if not med:
        barn(f, 110, 170, 1.0)
        barn(f, 355, 170, 1.2)
        f.etikett(110, 72, 'Alva', farg=SKO, stl=15)
        f.etikett(355, 58, 'Bo', farg=SKO, stl=15)
        return f
    f.kraft('FA', 110, 170, 0, 60, KF.FX, 98, 224, 'end')
    f.kraft('FB', 355, 170, 0, 80, KF.FX, 343, 244, 'end')
    f.kraft('N', 250, 180, 0, -140, KF.FN, 262, 50, 'start')
    f.jamvikt(250, 175)
    return f


def fig_skottkarra(med):
    f = Fig(480, 300)
    f.beskar(84, 216)
    f.mark(260)
    f.linje(100, 232, 160, 196, SKO, 4)
    f.linje(150, 205, 420, 176, SKO, 5)
    f.linje(270, 192, 262, 236, SKO, 4)
    f.poly([(120, 146), (300, 146), (282, 206), (140, 206)], fyll='#7fb3d5')
    f.bana('M 128 148 Q 210 112 294 148 Z', fyll='#b9a58a', farg=SKO)
    f.cirkel(100, 232, 28, fyll='#5b6773')
    f.cirkel(100, 232, 8, fyll='#cfd6dc', w=1.5)
    f.linje(426, 172, 470, 100, HUD, 10)
    hand(f, 424, 174, 12, 9)
    if med:
        Fg = 100
        f.kraft('Fg', 210, 170, 0, Fg, KF.FG, 222, 282, 'start')
        F = Fg * (210 - 100) / (420 - 100)
        f.kraft('F', 420, 176, 0, -F, KF.FX, 406, 130, 'end')
        f.kraft('N', 100, 260, 0, -(Fg - F), KF.FN, 78, 196, 'end')
        f.jamvikt(210, 170)
    return f


def fig_skap(med):
    f = Fig(400, 320)
    f.beskar(70, 250)
    f.mark(290)
    f.lada(150, 90, 100, 200, fyll='#e6d3b3')
    f.linje(200, 96, 200, 284, SKO, 1.5)
    for x in (192, 208):
        f.linje(x, 112, x, 142, SKO, 3)
    f.linje(30, 150, 132, 180, HUD, 10)
    hand(f, 138, 180, 12, 9)
    if med:
        Fg = 100
        f.kraft('Fg', 200, 190, 0, Fg, KF.FG, 212, 284, 'start')
        f.kraft('F', 150, 180, 40, 0, KF.FX, 168, 168, 'middle')
        f.kraft('f', 175, 290, -40, 0, KF.FF, 150, 312, 'middle')
        xN = los_x(f, 290, -Fg, 200, 190)
        assert 230 < xN < 250, xN
        f.kraft('N', xN, 290, 0, -Fg, KF.FN, xN + 12, 206, 'start')
        f.jamvikt(200, 190)
    return f


# ======================== korten ========================
ritkort('4.1338', 'lutande_plan', KLP, 'ritakrafter__puck_uppfor_isig_slant', 'krafter på en puck som glider uppför en isig slänt', 1,
        p('En hockeypuck har passats och glider uppför en isig slänt. Bortse från friktion och luftmotstånd.') +
        fig_puck(False).svg('En puck på en slänt som lutar uppåt åt höger. Pucken glider uppför slänten.') +
        p(RITA.format('pucken') + ' Finns det någon kraft som drar pucken uppför slänten?'),
        facit([(FRI, ['Jorden drar pucken nedåt, och isen trycker vinkelrätt mot ytan. Inget föremål drar eller knuffar pucken uppför.',
                      fig_puck(True).svg('Pucken med tyngdkraften Fg nedåt och normalkraften N vinkelrätt ut från slänten.', facit=True)]),
               (r'Newtons andra lag längs slänten: \(F_{\text{res}}=F_g\sin\alpha\)',
                'Den resulterande kraften pekar nedför slänten. Pucken rör sig ändå uppför, eftersom den redan har en fart uppför. Den saktar in.')],
              'Tyngdkraften och normalkraften. Ingen kraft drar pucken uppför.'),
        '<p>Vilka föremål påverkar pucken medan den glider?</p>', '(1/0/0)')
ritkort('4.1339', 'lutande_plan', KLP, 'ritakrafter__bil_med_handbroms_i_backe', 'krafter på en bil som står parkerad i en backe', 2,
        p('En bil står parkerad i en backe med fronten uppför. Handbromsen låser bakhjulen, och framhjulen kan rulla fritt.') +
        fig_bil_backe(False).svg('En bil i en backe som lutar uppåt åt höger, med fronten uppför backen.') +
        p(RITA.format('bilen') + ' Åt vilket håll pekar friktionskraften, och vid vilka hjul verkar den?'),
        facit([(FRI, ['Jorden drar bilen nedåt. Vägen trycker vinkelrätt mot ytan vid båda hjulparen. Bara de låsta bakhjulen får en friktionskraft, eftersom framhjulen rullar fritt.',
                      fig_bil_backe(True).svg('Bilen med tyngdkraften Fg nedåt, normalkrafterna N₁ och N₂ vinkelrätt ut från vägen vid hjulen och friktionen f uppför backen vid bakhjulen.', facit=True)]),
               (r'Newtons första lag längs backen: \(f=F_g\sin\alpha\)', 'Utan friktion skulle bilen rulla nedför. Friktionen pekar därför uppför backen.'),
               (r'Newtons första lag vinkelrätt mot backen: \(N_1+N_2=F_g\cos\alpha\)', 'Normalkrafterna tar ut tyngdkraftens komposant vinkelrätt mot vägen.')],
              'Tyngdkraft, två normalkrafter och friktion. Friktionen pekar uppför backen och verkar vid bakhjulen.'),
        '<p>Vilka hjul kan rulla? Vilka hjul kan vägen bromsa?</p>', '(2/0/0)')
ritkort('4.1340', 'lutande_plan', KLP, 'ritakrafter__kloss_halls_med_horisontell_kraft', 'krafter på en kloss som hålls med en horisontell kraft på ett lutande plan', 3,
        p('En kloss hålls stilla på ett lutande plan av en horisontell kraft F från en hand. Bortse från friktionen.') +
        fig_hor_kraft(False).svg('En kloss på ett plan som lutar uppåt åt höger. En hand trycker horisontellt åt höger på klossens nedre sida.') +
        p(RITA.format('klossen') + ' Är normalkraften större eller mindre än tyngdkraftens komposant vinkelrätt mot planet? Motivera.'),
        facit([(FRI, ['Jorden drar klossen nedåt, handen trycker horisontellt och planet trycker vinkelrätt mot ytan.',
                      fig_hor_kraft(True).svg('Klossen med tyngdkraften Fg nedåt, handens horisontella kraft F åt höger och normalkraften N vinkelrätt ut från planet.', facit=True)]),
               (r'Dela upp F längs planet och vinkelrätt mot planet: \(F\cos\alpha\) och \(F\sin\alpha\)',
                'Den horisontella kraften pekar delvis uppför planet och delvis in mot planet.'),
               (r'Newtons första lag vinkelrätt mot planet: \(N=F_g\cos\alpha+F\sin\alpha\)',
                r'Planet måste ta emot både tyngdkraftens komposant och handens komposant in mot planet. Normalkraften blir därför större än \(F_g\cos\alpha\).')],
              r'Tyngdkraft, handens kraft och normalkraft. Normalkraften är större än \(F_g\cos\alpha\).'),
        '<p>Dela upp handens kraft i en komposant längs planet och en vinkelrätt mot planet.</p>', '(0/2/0)', niva='C')

ritkort('4.1341', 'fjadrar', HL, 'ritakrafter__kloss_pa_fjader', 'krafter på en kloss som vilar på en fjäder', 1,
        p('En kloss ligger stilla ovanpå en vertikal fjäder som står på golvet.') +
        fig_kloss_fjader(False).svg('En kloss ovanpå en vertikal fjäder som står på golvet.') +
        p(RITA.format('klossen') + ' Är fjädern hoptryckt eller utdragen?'),
        facit([(FRI, ['Jorden drar klossen nedåt, och fjädern trycker klossen uppåt där de har kontakt.',
                      fig_kloss_fjader(True).svg('Klossen med tyngdkraften Fg nedåt och fjäderkraften uppåt från fjädern.', facit=True)]),
               (r'Newtons första lag: \(F_{\text{fjäder}}=F_g\)', 'Klossen ligger stilla, så fjäderkraften är lika stor som tyngdkraften.'),
               (r'Hookes lag: \(F=k\cdot\Delta l\)', 'En fjäder trycker bara när den är hoptryckt. Fjädern är alltså hoptryckt så mycket att fjäderkraften bär klossen.')],
              'Tyngdkraften och fjäderkraften. Fjädern är hoptryckt.'),
        '<p>Åt vilket håll trycker eller drar fjädern i klossen?</p>', '(1/0/0)')
ritkort('4.1342', 'fjadrar', HL, 'ritakrafter__lada_i_utdragen_fjader', 'krafter på en låda som hålls av en utdragen fjäder', 2,
        p('En låda står på golvet och är fäst i en vägg med en utdragen fjäder. Lådan står stilla.') +
        fig_lada_fjader(False).svg('En låda på ett golv. En horisontell utdragen fjäder går från lådans högra sida till en vägg.') +
        p(RITA.format('lådan') + ' Vilken kraft håller emot fjäderkraften?'),
        facit([(FRI, ['Jorden drar lådan nedåt och golvet trycker uppåt. Den utdragna fjädern drar lådan mot väggen, och golvet ger en friktionskraft åt motsatt håll.',
                      fig_lada_fjader(True).svg('Lådan med tyngdkraften Fg, normalkraften N, fjäderkraften åt höger mot väggen och friktionen f åt vänster vid golvet.', facit=True)]),
               (r'Newtons första lag horisontellt: \(f=F_{\text{fjäder}}\)', 'Lådan står stilla. Vilofriktionen från golvet är lika stor som fjäderkraften och motriktad.'),
               (r'Newtons första lag vertikalt: \(N=F_g\)', 'De vertikala krafterna tar ut varandra.')],
              'Tyngdkraft, normalkraft, fjäderkraft och friktion. Friktionen håller emot fjäderkraften.'),
        '<p>En utdragen fjäder drar. Vilken kraft från golvet kan verka åt andra hållet?</p>', '(2/0/0)')
ritkort('4.1343', 'fjadrar', HL, 'ritakrafter__kloss_mellan_tva_fjadrar', 'krafter på en kloss mellan två fjädrar när den släpps', 3,
        p('En kloss ligger på ett horisontellt underlag utan friktion mellan två väggar. Den är fäst i två fjädrar, en på varje sida. Klossen hålls så att den vänstra fjädern är utdragen och den högra är hoptryckt. Sedan släpps klossen.') +
        fig_tva_fjadrar(False).svg('En kloss mellan två väggar. En fjäder går från vänster vägg till klossen och en från klossen till höger vägg.') +
        p('Rita av figuren och sätt ut alla krafter på klossen med namn, när klossen just har släppts. Åt vilket håll accelererar klossen? Motivera.'),
        facit([(FRI, ['Jorden drar klossen nedåt och underlaget trycker uppåt. Den utdragna vänstra fjädern drar klossen åt vänster. Den hoptryckta högra fjädern trycker klossen, också åt vänster.',
                      fig_tva_fjadrar(True).svg('Klossen med Fg nedåt, N uppåt och de två fjäderkrafterna F₁ och F₂, båda åt vänster.', facit=True)]),
               (r'Hookes lag: \(F=k\cdot\Delta l\), riktad mot fjäderns ursprungliga längd',
                'En utdragen fjäder drar, och en hoptryckt fjäder trycker. Båda fjädrarna vill alltså flytta klossen åt vänster.'),
               (r'Newtons andra lag: \(F_1+F_2=ma\)', 'De vertikala krafterna tar ut varandra. Den resulterande kraften är summan av fjäderkrafterna och pekar åt vänster.')],
              'Tyngdkraft, normalkraft och två fjäderkrafter åt vänster. Klossen accelererar åt vänster.'),
        '<p>Drar eller trycker den högra fjädern? Åt vilket håll?</p>', '(0/2/0)', niva='C')

ritkort('4.1344', 'moment', MH, 'ritakrafter__gungbrada_i_jamvikt', 'krafter på en gungbräda med två barn', 1,
        p('Alva och Bo sitter stilla på en gungbräda. Gungbrädan är i jämvikt i horisontellt läge. Bortse från gungbrädans massa.') +
        fig_gungbrada(False).svg('En horisontell gungbräda med leden i mitten. Alva sitter långt ut till vänster och Bo närmare leden till höger.') +
        p('Rita gungbrädan för sig och sätt ut alla krafter på den med namn. Vem väger mest? Motivera.'),
        facit([(FRI, ['Barnen trycker brädan nedåt där de sitter, och leden trycker brädan uppåt.',
                      fig_gungbrada(True).svg('Gungbrädan med Alvas kraft FA nedåt till vänster, Bos större kraft FB nedåt till höger och ledens kraft N uppåt i mitten.', facit=True)]),
               (r'Momentjämvikt kring leden: \(F_A\cdot l_A=F_B\cdot l_B\)',
                r'Bo sitter närmare leden än Alva, \(l_B\lt l_A\). Då måste Bos kraft vara större för att momenten ska ta ut varandra.'),
               (r'Kraftjämvikt: \(N=F_A+F_B\)', 'Leden bär båda barnen.')],
              'Barnens krafter nedåt och ledens kraft uppåt. Bo väger mest, eftersom han sitter närmare leden.'),
        '<p>Vem sitter närmast leden?</p>', '(1/1/0)')
ritkort('4.1345', 'moment', MH, 'ritakrafter__skottkarra_med_grus', 'krafter på en skottkärra som hålls i handtagen', 2,
        p('Lisa håller en skottkärra med grus stilla. Hon har lyft handtagen, så att skottkärran bara står på hjulet.') +
        fig_skottkarra(False).svg('En skottkärra med grus. Hjulet står på marken till vänster, och en hand håller handtagen uppe till höger.') +
        p(RITA.format('skottkärran med gruset') + ' Är kraften från Lisas händer större eller mindre än tyngdkraften? Motivera.'),
        facit([(FRI, ['Jorden drar skottkärran och gruset nedåt från tyngdpunkten. Marken trycker uppåt på hjulet, och Lisa håller handtagen uppåt.',
                      fig_skottkarra(True).svg('Skottkärran med tyngdkraften Fg nedåt, normalkraften N uppåt vid hjulet och handens kraft F uppåt vid handtagen.', facit=True)]),
               (r'Momentjämvikt kring hjulets kontaktpunkt: \(F\cdot l_F=F_g\cdot l_g\)',
                r'Handtagen är längre från hjulet än tyngdpunkten, \(l_F\gt l_g\). Därför räcker en kraft som är mindre än tyngdkraften.'),
               (r'Kraftjämvikt: \(N+F=F_g\)', 'Hjulet bär resten av tyngden.')],
              'Tyngdkraft, normalkraft och handens kraft. Handens kraft är mindre än tyngdkraften.'),
        '<p>Använd hjulets kontaktpunkt som vridningspunkt. Vilken kraft har längst momentarm?</p>', '(1/1/0)')
ritkort('4.1346', 'moment', TT, 'ritakrafter__skap_skjuts_hogt_upp', 'krafter på ett skåp som skjuts med konstant fart', 3,
        p('Ett högt skåp skjuts med konstant fart över golvet. Handen trycker horisontellt mot skåpets sida, en bit ovanför tyngdpunkten.') +
        fig_skap(False).svg('Ett högt skåp på ett golv. En hand trycker horisontellt åt höger på skåpets vänstra sida, en bit ovanför mitten.') +
        p(RITA.format('skåpet') + ' Var på golvet verkar normalkraften? Varför kan skåpet tippa om man trycker högt upp?'),
        facit([(FRI, ['Jorden drar skåpet nedåt från tyngdpunkten. Handen trycker åt höger. Golvet ger en friktionskraft åt vänster och en normalkraft uppåt.',
                      fig_skap(True).svg('Skåpet med tyngdkraften Fg nedåt från mitten, handens kraft F åt höger, friktionen f åt vänster vid golvet och normalkraften N uppåt nära skåpets högra kant.', facit=True)]),
               (r'Newtons första lag: \(f=F\) och \(N=F_g\)', 'Farten är konstant, så krafterna tar ut varandra både horisontellt och vertikalt.'),
               (r'Momentjämvikt: \(F\cdot h=F_g\cdot x\)',
                r'Handens kraft och friktionen vill vrida skåpet framåt. Normalkraften flyttas därför framåt, sträckan \(x\) från punkten rakt under tyngdpunkten, så att momenten tar ut varandra. Här är \(h\) handens höjd över golvet.'),
               ('När tippar skåpet?', r'Ju högre upp handen trycker, desto större blir \(x\). Normalkraften kan inte hamna längre fram än skåpets främre kant. Då tippar skåpet kring den kanten.')],
              'Tyngdkraft, handens kraft, friktion och normalkraft. Normalkraften verkar nära skåpets främre kant. Trycker man högre upp skulle den behöva hamna utanför skåpet, och då tippar skåpet.'),
        '<p>Handens kraft och friktionen vill vrida skåpet. Vilken kraft kan flyttas för att hindra det?</p>', '(0/2/0)', niva='C')


# ======================== inläggning ========================
OMR = ('lutande_plan', 'fjadrar', 'moment')
LOGG = 'FY1_KRAFTRITNING2_2026-12-06.json'


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    arr = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    sist = {}
    for u in arr:
        sist[u['omr']] = u['id']
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    dec = json.JSONDecoder()
    for omr in OMR:
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya ritkort:', {o: sum(1 for u in NY if u['omr'] == o) for o in OMR})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', LOGG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
