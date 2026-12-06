"""Fy1 kapitel 4: ritkort där eleven sätter ut krafter i olika situationer (2026-12-06, omgång 16).

Användaren 2026-12-06: ”fortsätt sedan med kraftkapitlet. i uppgiftslabbet vill jag ha uppgifter som handlar om att
sätta ut krafter i olika situationer, men det går ju inte rita ut i kunskapsgymmet.” Alla kort har spel: false och
visas bara i Uppgiftslabbet. Friläggningarna i facit ritas med tools/fy1_kraftfigur.py. Vid jämvikt kontrolleras
kraft- och momentjämvikt, och vid acceleration att momentet kring tyngdpunkten är noll och att den resulterande
kraften pekar åt rätt håll (FELMONSTER 2026-10-25).
Logg: agent/FY1_KRAFTRITNING_2026-12-06.md.
python tools/bygg-fy1-kraftritning-2026-12-06.py [--skriv]"""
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
KF = _ladda('kf', 'fy1_kraftfigur.py')
NV.NY.clear()
facit, NY = NV.facit, NV.NY
Fig, Plan, los_normalkraft = KF.Fig, VN.Plan, VN.los_normalkraft
BANK = os.path.join(HERE, '..', 'uppgifter.js')
BR = ['begrepp', 'resonemang']
TRA, HUD, SKO = '#c98b4f', '#f1c9a5', '#203746'

N1 = VN.N1
N2 = r'Newtons andra lag: \(\vec F_{\text{res}}=m\vec a\)'
N3 = r'Newtons tredje lag: \(\vec F_{A\ \text{på}\ B}=-\vec F_{B\ \text{på}\ A}\)'
FRI = VN.FRI


def p(s):
    return f'<p>{s}</p>'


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


def dela_normalkraft(fig, plan, Ntot, u1, u2, px, py):
    """Delar normalkraften Ntot på två stödpunkter P(u1) och P(u2) så att momentet kring (px, py) blir noll."""
    def mu(u):
        x, y = plan.P(u)
        dx, dy = plan.V(0, 1)
        return (x - px) * dy - (y - py) * dx
    m0 = fig.moment(px, py)
    a = -(m0 + Ntot * mu(u2)) / (mu(u1) - mu(u2))
    assert 0 < a < Ntot, a
    return a, Ntot - a


def los_x(fig, y, dy, px, py):
    """x-läget för en vertikal kraft (0, dy) i höjden y som gör momentet kring (px, py) noll."""
    return px - fig.moment(px, py) / dy


def hand(f, x, y, rx=15, ry=10):
    f.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{HUD}" stroke="{SKO}" stroke-width="2"/>')


# ======================== Newtons andra lag ========================
RA = 'Rita krafter vid acceleration'


def fig_container(med):
    f = Fig(340, 290)
    f.mark(256)
    f.linje(170, 0, 170, 110, SKO, 2)
    f.lada(100, 110, 140, 90, fyll='#d98c4a')
    for x in range(118, 240, 20):
        f.linje(x, 116, x, 194, '#a8643a', 1.5)
    if not med:
        f.pil(60, 210, 60, 130, KF.MARK, 2.5)
        f.etikett(44, 176, 'v', stl=16, anchor='end')
        return f
    f.kraft('Fg', 170, 155, 0, 75, KF.FG, 182, 246, 'start')
    f.kraft('S', 170, 110, 0, -105, KF.FS, 184, 34, 'start')
    return f


def fig_berg(med):
    pl = Plan(30, 290, 18)
    f = Fig(480, 330)
    f.beskar(70, 260)
    f.poly([pl.P(-40, 0), pl.P(480, 0), (pl.P(480, 0)[0], 330), (pl.P(-40, 0)[0], 330)], fyll='#f3f7fa', farg=KF.MARK, klipp=True)
    f.linje(*pl.P(-40, 0), *pl.P(480, 0), '#7a5230', 4, klipp=True)
    f.poly([pl.P(170, 14), pl.P(280, 14), pl.P(286, 64), pl.P(176, 64)], fyll='#e2574c')
    for u in (190, 260):
        x, y = pl.P(u, 7)
        f.cirkel(x, y, 7, fyll='#5b6773', w=1.5)
    if not med:
        f.pil(*pl.P(190, 110), *pl.P(285, 110), KF.MARK, 2.5)
        x, y = pl.P(237, 128)
        f.etikett(x, y, 'v', stl=16)
        return f
    cx, cy = pl.P(228, 39)
    Fg = 120
    f.kraft('Fg', cx, cy, 0, Fg, KF.FG, cx + 10, cy + Fg - 6, 'start')
    n1, n2 = dela_normalkraft(f, pl, Fg * math.cos(pl.t), 190, 260, cx, cy)
    for u, n, namn, d in ((190, n1, 'N₁', -14), (260, n2, 'N₂', 14)):
        x, y = pl.P(u)
        dx, dy = pl.V(0, n)
        f.kraft(namn, x, y, dx, dy, KF.FN, x + dx + d, y + dy - 4, 'end' if d < 0 else 'start')
    return f


def fig_ramp(med):
    pl = Plan(40, 300, 20)
    f = Fig(500, 340)
    top = pl.P(420, 0)
    f.poly([pl.P(-20, 0), top, (top[0], 340), (pl.P(-20, 0)[0], 340)], fyll='#f3f7fa', farg=KF.MARK)
    f.add(f'<rect x="{top[0]:.1f}" y="40" width="{500 - top[0]:.1f}" height="{top[1] - 40:.1f}" fill="#dfe6ec" stroke="{SKO}" stroke-width="2"/>')
    vx, vy = pl.P(452, 25)
    f.linje(*pl.P(260, 25), vx, vy, SKO, 2)
    f.cirkel(vx, vy, 11, fyll='#9aa9b6')
    f.poly([pl.P(180, 0), pl.P(260, 0), pl.P(260, 50), pl.P(180, 50)], fyll='#d8b98a')
    if not med:
        f.pil(*pl.P(185, 100), *pl.P(265, 100), KF.MARK, 2.5)
        x, y = pl.P(225, 120)
        f.etikett(x, y, 'v', stl=16)
        return f
    cx, cy = pl.P(220, 25)
    Fg = 110
    f.kraft('Fg', cx, cy, 0, Fg, KF.FG, cx + 10, cy + Fg - 6, 'start')
    sx, sy = pl.P(260, 25)
    dx, dy = pl.V(80)
    f.kraft('S', sx, sy, dx, dy, KF.FS, sx + dx - 6, sy + dy - 14, 'middle')
    fx, fy = pl.P(205, 0)
    dx, dy = pl.V(-25)
    tx, ty = pl.P(186, -22)
    f.kraft('f', fx, fy, dx, dy, KF.FF, tx, ty, 'middle')
    u, (nx, ny), (ndx, ndy) = los_normalkraft(f, pl, Fg * math.cos(pl.t), cx, cy)
    assert 185 < u < 255, u
    f.kraft('N', nx, ny, ndx, ndy, KF.FN, nx + ndx - 10, ny + ndy - 2, 'end')
    return f


# ======================== Newtons tredje lag ========================
KM = 'Kraft och motkraft'


def fig_apple(med):
    f = Fig(300, 250)
    f.bana('M 0 52 C 80 40, 200 34, 300 22', farg='#7a5230', w=12)
    f.linje(150, 44, 150, 110, '#7a5230', 4)
    f.add('<path d="M 152 70 C 170 56, 192 58, 200 66 C 186 76, 168 78, 152 70 Z" fill="#6aa84f" stroke="#203746" stroke-width="1.5"/>')
    f.cirkel(150, 146, 36, fyll='#d9534f')
    if med:
        f.kraft('Fg', 150, 146, 0, 75, KF.FG, 162, 232, 'start')
        f.kraft('F', 150, 110, 0, -75, KF.FX, 140, 84, 'end')
    return f


def fig_klossar_fraga():
    f = Fig(460, 200)
    f.mark(160)
    f.lada(100, 90, 150, 70, fyll='#cfe3f1')
    f.lada(250, 90, 100, 70, fyll='#f6e7c8')
    f.etikett(175, 131, 'A', farg=SKO, stl=17)
    f.etikett(300, 131, 'B', farg=SKO, stl=17)
    f.linje(10, 104, 80, 122, HUD, 10)
    hand(f, 88, 124, 12, 10)
    f.pil(190, 58, 290, 58, KF.MARK, 2.5)
    f.etikett(240, 44, 'v', stl=16)
    return f


def fig_klossar_facit():
    f = Fig(460, 210)
    f.beskar(70, 140)
    f.mark(170)
    f.lada(40, 100, 150, 70, fyll='#cfe3f1')
    f.lada(270, 100, 100, 70, fyll='#f6e7c8')
    f.etikett(60, 164, 'A', farg=SKO, stl=15)
    f.etikett(350, 164, 'B', farg=SKO, stl=15)
    f.kraft('F', 40, 135, 80, 0, KF.FX, 80, 124, 'middle')
    f.kraft('FB', 190, 135, -40, 0, KF.FN, 170, 124, 'middle')
    f.kraft('FA', 270, 135, 40, 0, KF.FN, 290, 124, 'middle')
    return f


def traktor(f, dx, g):
    """Traktor med bakre drivhjul; g = markens y. Kopplingen sitter i (300 + dx, g - 50)."""
    f.lada(300 + dx, g - 90, 150, 50, fyll='#6aa84f', rx=4)
    f.lada(320 + dx, g - 160, 66, 70, fyll='#dcefd2', rx=4)
    f.cirkel(350 + dx, g - 36, 36, fyll='#5b6773')
    f.cirkel(350 + dx, g - 36, 12, fyll='#cfd6dc', w=1.5)
    f.cirkel(425 + dx, g - 19, 19, fyll='#5b6773')


def slap(f, dx, g, stang=True):
    f.lada(80 + dx, g - 90, 160, 60, fyll='#d8b98a')
    f.cirkel(160 + dx, g - 16, 16, fyll='#5b6773')
    if stang:
        f.linje(240 + dx, g - 50, 300 + dx, g - 50, SKO, 4)


def fig_traktor_fraga():
    f = Fig(520, 250)
    f.mark(220)
    slap(f, 0, 220)
    traktor(f, 0, 220)
    f.pil(330, 30, 450, 30, KF.MARK, 2.5)
    f.etikett(390, 22, 'v', stl=16)
    return f


def fig_traktor_facit():
    f = Fig(520, 400)
    f.add(f'<rect x="0" y="170" width="520" height="26" fill="#f3f7fa"/><line x1="0" y1="170" x2="520" y2="170" stroke="{KF.MARK}" stroke-width="2"/>')
    f.mark(370, 0, 520)
    traktor(f, 0, 170)
    f.etikett(90, 40, 'traktorn', farg=SKO, stl=15)
    slap(f, 0, 370)
    f.etikett(90, 250, 'släpet', farg=SKO, stl=15)
    f.kraft('f', 350, 170, 100, 0, KF.FF, 400, 194, 'middle')
    f.kraft('S', 300, 120, -60, 0, KF.FS, 270, 108, 'middle')
    f.kraft('S', 300, 320, 60, 0, KF.FS, 330, 308, 'middle')
    f.kraft('Fmot', 160, 370, -35, 0, KF.FF, 110, 362, 'end')
    return f


# ======================== Normalkraft ========================
NVV = 'Normalkraft vid vila'


def bord(f, y):
    f.add(f'<rect x="30" y="{y}" width="300" height="14" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')
    for x in (50, 296):
        f.add(f'<rect x="{x}" y="{y + 14}" width="14" height="{f.h - y - 14}" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')


def fig_bok_hand(med):
    f = Fig(360, 290)
    bord(f, 200)
    f.lada(110, 140, 150, 60, fyll='#5b9bd5')
    f.linje(96, 30, 130, 124, HUD, 10)
    hand(f, 135, 132, 18, 9)
    if med:
        f.kraft('F', 135, 140, 0, 50, KF.FX, 146, 184, 'start')
        f.kraft('Fg', 185, 170, 0, 70, KF.FG, 197, 258, 'start')
        xN = los_x(f, 200, -120, 185, 170)
        assert 115 < xN < 255, xN
        f.kraft('N', xN, 200, 0, -120, KF.FN, xN + 12, 92, 'start')
    return f


def fig_bok_tak(med):
    f = Fig(380, 330)
    f.add(f'<rect x="0" y="0" width="380" height="110" fill="#f3f7fa"/><line x1="0" y1="110" x2="380" y2="110" stroke="{KF.MARK}" stroke-width="2"/>')
    f.lada(120, 110, 140, 40, fyll='#5b9bd5', rx=2)
    f.linje(215, 150, 215, 330, TRA, 8)
    f.add(f'<ellipse cx="215" cy="262" rx="12" ry="18" fill="{HUD}" stroke="{SKO}" stroke-width="2"/>')
    if med:
        f.kraft('F', 215, 150, 0, -95, KF.FX, 203, 76, 'end')
        f.kraft('Fg', 190, 130, 0, 50, KF.FG, 180, 196, 'end')
        xN = los_x(f, 110, 45, 190, 130)
        assert 125 < xN < 258, xN
        f.kraft('N', xN, 110, 0, 45, KF.FN, xN + 12, 176, 'start')
    return f


def fig_bil(med):
    f = Fig(460, 340)
    f.beskar(110, 230)
    f.mark(260)
    f.poly([(60, 236), (60, 186), (130, 178), (172, 132), (292, 132), (340, 176), (420, 188), (420, 236)], fyll='#7fb3d5')
    f.poly([(182, 140), (230, 140), (230, 176), (148, 178)], fyll='#eef6fb', w=1.5)
    f.poly([(240, 140), (286, 140), (324, 176), (240, 176)], fyll='#eef6fb', w=1.5)
    for x in (120, 340):
        f.cirkel(x, 238, 22, fyll='#5b6773')
        f.cirkel(x, 238, 8, fyll='#cfd6dc', w=1.5)
    f.add('<circle cx="270" cy="196" r="5" fill="#203746"/>')
    f.etikett(284, 214, 'T', farg=SKO, stl=16, anchor='start')
    if med:
        Fg = 120
        f.kraft('Fg', 270, 196, 0, Fg, KF.FG, 282, 310, 'start')
        pl = Plan(0, 260, 0)
        n1, n2 = dela_normalkraft(f, pl, Fg, 120, 340, 270, 196)
        f.kraft('N₁', 120, 260, 0, -n1, KF.FN, 104, 252 - n1, 'end')
        f.kraft('N₂', 340, 260, 0, -n2, KF.FN, 354, 264 - n2, 'start')
    return f


# ======================== Friktion ========================
RF = 'Rita krafter med friktion'


def fig_husvagn(med):
    f = Fig(400, 320)
    f.beskar(60, 260)
    f.mark(270)
    f.linje(135, 252, 265, 252, SKO, 4)
    for x in (135, 265):
        f.add(f'<rect x="{x - 11}" y="234" width="22" height="36" rx="5" fill="#5b6773" stroke="{SKO}" stroke-width="2"/>')
    f.lada(110, 80, 180, 160, fyll='#f4f1ea', rx=12)
    f.lada(150, 105, 100, 50, fyll='#dbeefa', rx=4)
    if not med:
        for y in (120, 165, 210):
            f.pil(18, y, 82, y, KF.MARK, 2)
        f.etikett(50, 104, 'vind', stl=14)
        return f
    Fg = 120
    f.kraft('Fg', 200, 160, 0, Fg, KF.FG, 188, 304, 'end')
    f.kraft('Fvind', 110, 160, 30, 0, KF.FX, 146, 186, 'start')
    f.kraft('f', 265, 270, -30, 0, KF.FF, 250, 296, 'middle')
    n1, n2 = dela_normalkraft(f, Plan(0, 270, 0), Fg, 135, 265, 200, 160)
    f.kraft('N₁', 135, 270, 0, -n1, KF.FN, 122, 262 - n1, 'end')
    f.kraft('N₂', 265, 270, 0, -n2, KF.FN, 278, 276 - n2, 'start')
    return f


def fig_kartong(med):
    f = Fig(420, 300)
    f.mark(230)
    f.lada(140, 130, 160, 100, fyll='#d8b98a')
    v = math.radians(30)
    f.linje(140 - 112 * math.cos(v), 128 - 112 * math.sin(v), 132, 124, HUD, 10)
    hand(f, 134, 125, 12, 9)
    if not med:
        f.pil(190, 100, 290, 100, KF.MARK, 2.5)
        f.etikett(240, 88, 'v', stl=16)
        return f
    F, Fg = 60, 90
    Fx, Fy = F * math.cos(v), F * math.sin(v)
    f.kraft('F', 140, 130, Fx, Fy, KF.FX, 196, 172, 'start')
    f.kraft('Fg', 220, 180, 0, Fg, KF.FG, 232, 286, 'start')
    f.kraft('f', 170, 230, -Fx, 0, KF.FF, 140, 254, 'middle')
    xN = los_x(f, 230, -(Fg + Fy), 220, 180)
    assert 225 < xN < 295, xN
    f.kraft('N', xN, 230, 0, -(Fg + Fy), KF.FN, xN + 12, 124, 'start')
    return f


def fig_staplade_fraga():
    f = Fig(460, 260)
    f.beskar(40, 220)
    f.mark(230)
    f.lada(120, 160, 180, 70, fyll='#d8b98a')
    f.lada(140, 110, 100, 50, fyll='#f6e7c8')
    f.linje(300, 170, 420, 170, SKO, 2.5)
    hand(f, 428, 170, 12, 10)
    f.pil(170, 74, 270, 74, KF.MARK, 2.5)
    f.etikett(220, 62, 'v', stl=16)
    return f


def fig_staplade_facit():
    f = Fig(460, 350)
    f.lada(140, 40, 100, 50, fyll='#f6e7c8')
    f.etikett(60, 70, 'övre lådan', farg=SKO, stl=14)
    f.kraft('Fg', 190, 65, 0, 50, KF.FG, 202, 122, 'start')
    f.kraft('N₂', 190, 90, 0, -50, KF.FN, 178, 36, 'end')
    f.mark(270)
    f.lada(120, 200, 180, 70, fyll='#d8b98a')
    f.etikett(60, 196, 'undre lådan', farg=SKO, stl=14)
    f.kraft('Fg', 210, 235, 0, 90, KF.FG, 222, 326, 'start')
    f.kraft('N₂', 190, 200, 0, 50, KF.FN, 178, 250, 'end')
    f.kraft('S', 300, 210, 60, 0, KF.FS, 370, 216, 'start')
    f.kraft('f', 150, 270, -60, 0, KF.FF, 120, 294, 'middle')
    xN = los_x(f, 270, -140, 210, 235)
    assert 222 < xN < 295, xN
    f.kraft('N₁', xN, 270, 0, -140, KF.FN, xN + 12, 146, 'start')
    return f


# ======================== korten ========================
RITA = 'Rita av figuren och sätt ut alla krafter på {} med namn.'

ritkort('4.1326', 'newton2', RA, 'ritakrafter__container_lyfts_med_okande_fart', 'krafter på en container som lyfts med ökande fart', 1,
        p('En byggkran lyfter en container från marken. Containern rör sig uppåt med ökande fart.') +
        fig_container(False).svg('En container hänger i en vertikal vajer från en kran och rör sig uppåt.') +
        p(RITA.format('containern') + ' Vilken av krafterna är störst?'),
        facit([(FRI, ['Jorden drar containern nedåt, och vajern drar den uppåt där vajern är fäst.',
                      fig_container(True).svg('Containern med tyngdkraften Fg nedåt från tyngdpunkten och vajerns kraft S uppåt, längre än Fg.', facit=True)]),
               (r'Newtons andra lag: \(S-F_g=ma\)', 'Farten uppåt ökar, så accelerationen och den resulterande kraften är riktade uppåt. Då är vajerns kraft större än tyngdkraften.')],
              'Tyngdkraften Fg nedåt och vajerns kraft S uppåt. S är störst.'),
        '<p>Åt vilket håll är accelerationen riktad när farten uppåt ökar?</p>', '(1/0/0)')
ritkort('4.1327', 'newton2', RA, 'ritakrafter__berg_och_dalbana_uppfor', 'krafter på en vagn som rullar uppför och saktar in', 2,
        p('En vagn i en berg-och-dalbana rullar uppför en backe utan motor och saktar in. Bortse från friktion och luftmotstånd.') +
        fig_berg(False).svg('En vagn på en bana som lutar uppåt åt höger. Vagnen rullar uppför backen.') +
        p(RITA.format('vagnen') + ' Åt vilket håll pekar den resulterande kraften?'),
        facit([(FRI, ['Jorden drar vagnen nedåt. Banan trycker på båda hjulparen, vinkelrätt mot banan. Ingen kraft drar vagnen uppför.',
                      fig_berg(True).svg('Vagnen med tyngdkraften Fg nedåt och normalkrafterna N₁ och N₂ vinkelrätt ut från banan vid hjulen.', facit=True)]),
               (r'Normalkraften tar ut tyngdkraftens komposant vinkelrätt mot banan: \(N_1+N_2=F_g\cos\alpha\)',
                'Vinkelrätt mot banan är kraftsumman noll, eftersom vagnen följer banan.'),
               (r'Newtons andra lag längs banan: \(F_{\text{res}}=F_g\sin\alpha\)', 'Längs banan finns bara tyngdkraftens komposant kvar. Den pekar nedför backen och bromsar vagnen.')],
              'Tyngdkraften och normalkraften. Den resulterande kraften pekar nedför backen, längs banan.'),
        '<p>Vilka föremål har kontakt med vagnen? Vilken kraft verkar längs banan?</p>', '(2/0/0)')
ritkort('4.1328', 'newton2', RA, 'ritakrafter__lada_dras_uppfor_ramp', 'krafter på en låda som dras uppför en ramp', 3,
        p('En tung låda dras uppför en ramp in i en flyttbil med ett rep från en vinsch. Repet är parallellt med rampen, och lådan glider uppför med ökande fart.') +
        fig_ramp(False).svg('En låda på en ramp som lutar uppåt åt höger mot en flyttbil. Ett rep går från lådan parallellt med rampen till en vinsch i bilen.') +
        p(RITA.format('lådan') + ' Vilken kraft längs rampen är störst? Motivera.'),
        facit([(FRI, ['Jorden drar lådan nedåt. Rampen ger en normalkraft vinkelrätt mot ytan och en friktionskraft nedför rampen, mot rörelsen. Repet drar uppför rampen.',
                      fig_ramp(True).svg('Lådan med tyngdkraften Fg nedåt, normalkraften N vinkelrätt ut från rampen, friktionen f nedför rampen och repets kraft S uppför rampen.', facit=True)]),
               (r'Newtons andra lag längs rampen: \(S-f-F_g\sin\alpha=ma\)',
                'Farten uppför ökar, så den resulterande kraften pekar uppför rampen. Repkraften är alltså större än friktionen och tyngdkraftens komposant längs rampen tillsammans.')],
              'Tyngdkraft, normalkraft, friktion och repkraft. Repets kraft S är störst längs rampen.'),
        '<p>Två krafter verkar nedför rampen. Vad krävs för att farten uppför ska öka?</p>', '(0/2/0)', niva='C')

ritkort('4.1329', 'newton3', KM, 'ritakrafter__apple_i_trad', 'krafter på ett äpple och deras motkrafter', 1,
        p('Ett äpple hänger stilla i ett träd.') + fig_apple(False).svg('Ett äpple som hänger i ett kort skaft under en gren.') +
        p(RITA.format('äpplet') + ' Vilken kraft är motkraft till tyngdkraften på äpplet, och på vilket föremål verkar den?'),
        facit([(FRI, ['Jorden drar äpplet nedåt, och skaftet håller det uppåt.',
                      fig_apple(True).svg('Äpplet med tyngdkraften Fg nedåt från mitten och skaftets kraft F uppåt där skaftet sitter fast.', facit=True)]),
               (r'Newtons första lag: \(F=F_g\)', 'Äpplet hänger stilla, så de två krafterna på äpplet är lika stora. De är inte kraft och motkraft, eftersom båda verkar på äpplet.'),
               (N3, 'Jorden drar äpplet nedåt, så drar äpplet jorden uppåt med lika stor kraft. Motkraften verkar alltså på jorden. På samma sätt drar äpplet skaftet nedåt.')],
              'Tyngdkraften Fg och skaftets kraft F. Motkraften till tyngdkraften är äpplets dragningskraft på jorden, riktad uppåt.'),
        '<p>Tyngdkraften är jordens dragningskraft på äpplet. Vilket föremål drar äpplet i?</p>', '(1/0/0)')
ritkort('4.1330', 'newton3', KM, 'ritakrafter__tva_klossar_skjuts', 'horisontella krafter på två klossar som skjuts tillsammans', 2,
        p('Två likadana klossar A och B ligger an mot varandra på ett horisontellt bord. Klossarna glider utan friktion. En hand skjuter på A så att båda klossarna ökar farten åt höger.') +
        fig_klossar_fraga().svg('Klossen A till vänster och klossen B till höger ligger an mot varandra. En hand trycker på A från vänster.') +
        p('Rita A och B var för sig och sätt ut de horisontella krafterna på varje kloss med namn. Vilka två krafter är kraft och motkraft? Vilken av krafterna på A är störst?'),
        facit([(FRI, ['Rita klossarna isär. Handen trycker på A åt höger. B trycker tillbaka på A åt vänster, och A trycker på B åt höger.',
                      fig_klossar_facit().svg('Klossen A med handens kraft F åt höger och kraften FB från B åt vänster. Klossen B med kraften FA från A åt höger.', facit=True)]),
               (r'Newtons tredje lag: \(F_A=F_B\)', 'Kraften från A på B och kraften från B på A är kraft och motkraft. De är lika stora, motriktade och verkar på olika klossar.'),
               (r'Newtons andra lag för A: \(F-F_B=m_Aa\)', 'A ökar farten åt höger, så handens kraft F är större än FB.')],
              'FA och FB är kraft och motkraft. Handens kraft F är den största kraften på A.'),
        '<p>Vilken kloss trycker på vilken? Rita en kraft för varje kontakt.</p>', '(2/0/0)')
ritkort('4.1331', 'newton3', KM, 'ritakrafter__traktor_och_slap', 'horisontella krafter på en traktor och ett släp', 3,
        p('En traktor drar ett släp på en horisontell väg och ökar farten. Släpets hjul bromsas av rullmotstånd. Bortse från luftmotståndet och från rullmotståndet på traktorn.') +
        fig_traktor_fraga().svg('En traktor till höger drar ett släp till vänster med en dragstång. Båda rör sig åt höger.') +
        p('Rita traktorn och släpet var för sig och sätt ut de horisontella krafterna med namn. Traktorn och släpet drar lika mycket i varandra. Hur kan de ändå öka farten?'),
        facit([(FRI, ['Traktorns drivhjul trycker bakåt mot vägen, så vägen ger traktorn en friktionskraft framåt. Dragstången drar traktorn bakåt och släpet framåt. Vägen bromsar släpets hjul.',
                      fig_traktor_facit().svg('Traktorn med friktionen f framåt vid drivhjulet och dragstångens kraft S bakåt. Släpet med dragstångens kraft S framåt och rullmotståndet Fmot bakåt.', facit=True)]),
               (N3, 'Dragstångens kraft på traktorn och på släpet är kraft och motkraft. De är lika stora men verkar på olika föremål, så de tar inte ut varandra.'),
               (r'Newtons andra lag: \(f-S=m_{\text{traktor}}a\) och \(S-F_{\text{mot}}=m_{\text{släp}}a\)',
                'Traktorn accelererar eftersom friktionen framåt är större än S. Släpet accelererar eftersom S är större än rullmotståndet.')],
              'Kraft och motkraft verkar på olika föremål. Friktionen framåt på traktorn är större än S, och S är större än rullmotståndet på släpet.'),
        '<p>Vilka krafter verkar på traktorn? Jämför dem med krafterna på släpet.</p>', '(0/2/0)', niva='C')

ritkort('4.1332', 'normalkraft', NVV, 'ritakrafter__bok_trycks_mot_bord', 'krafter på en bok som trycks mot ett bord', 1,
        p('Leo trycker med handen nedåt på en bok som ligger på ett bord.') +
        fig_bok_hand(False).svg('En bok på ett bord. En hand trycker nedåt på bokens vänstra del.') +
        p(RITA.format('boken') + ' Är normalkraften större eller mindre än tyngdkraften?'),
        facit([(FRI, ['Jorden drar boken nedåt, handen trycker den nedåt och bordet trycker den uppåt.',
                      fig_bok_hand(True).svg('Boken med handens kraft F nedåt, tyngdkraften Fg nedåt och normalkraften N uppåt från bordet.', facit=True)]),
               (r'Newtons första lag: \(N=F_g+F\)', 'Boken ligger stilla. Bordet måste trycka uppåt lika mycket som tyngdkraften och handen trycker nedåt tillsammans.')],
              'Tyngdkraft, handens kraft och normalkraft. Normalkraften är större än tyngdkraften.'),
        '<p>Hur många krafter trycker eller drar boken nedåt?</p>', '(1/0/0)')
ritkort('4.1333', 'normalkraft', NVV, 'ritakrafter__bok_mot_taket', 'krafter på en bok som trycks mot taket', 2,
        p('Ali trycker upp en bok mot taket med ett kvastskaft. Boken är stilla.') +
        fig_bok_tak(False).svg('En bok tryckt mot taket underifrån av ett vertikalt kvastskaft.') +
        p(RITA.format('boken') + ' Åt vilket håll pekar normalkraften från taket?'),
        facit([(FRI, ['Jorden drar boken nedåt. Kvastskaftet trycker den uppåt, och taket trycker tillbaka nedåt.',
                      fig_bok_tak(True).svg('Boken med kvastskaftets kraft F uppåt, tyngdkraften Fg nedåt och takets normalkraft N nedåt.', facit=True)]),
               ('Normalkraften är vinkelrät mot ytan och pekar bort från den', 'Taket kan bara trycka på boken, inte dra i den. Normalkraften från taket pekar därför nedåt.'),
               (r'Newtons första lag: \(F=F_g+N\)', 'Kvastskaftets kraft är lika stor som tyngdkraften och normalkraften tillsammans.')],
              'Kvastskaftets kraft, tyngdkraft och normalkraft. Normalkraften från taket pekar nedåt.'),
        '<p>Vilka två föremål trycker på boken?</p>', '(2/0/0)')
ritkort('4.1334', 'normalkraft', NVV, 'ritakrafter__parkerad_bil_tyngdpunkt', 'normalkrafter på en parkerad bil med tyngdpunkten framåt', 3,
        p('En bil står parkerad på en horisontell väg. Motorn sitter fram, och tyngdpunkten T ligger närmare framhjulen än bakhjulen.') +
        fig_bil(False).svg('En bil från sidan, med fronten åt höger. Tyngdpunkten T är markerad närmare framhjulen.') +
        p(RITA.format('bilen') + ' Är normalkraften störst på framhjulen eller på bakhjulen? Motivera.'),
        facit([(FRI, ['Jorden drar bilen nedåt från tyngdpunkten. Vägen trycker uppåt på bakhjulen och på framhjulen.',
                      fig_bil(True).svg('Bilen med tyngdkraften Fg nedåt från T, normalkraften N₁ uppåt vid bakhjulen och den större normalkraften N₂ uppåt vid framhjulen.', facit=True)]),
               (r'Newtons första lag: \(N_1+N_2=F_g\)', 'De två normalkrafterna bär tillsammans bilens tyngd.'),
               (r'Momentjämvikt kring tyngdpunkten: \(N_1\cdot l_1=N_2\cdot l_2\)',
                r'Bilen vrids inte. Framhjulen har den kortare momentarmen \(l_2\) till tyngdpunkten, så normalkraften måste vara störst där.')],
              'Tyngdkraften och två normalkrafter. Normalkraften är störst på framhjulen.'),
        '<p>Bilen vrids inte. Vad gäller för momenten kring tyngdpunkten?</p>', '(0/2/0)', niva='C')

ritkort('4.1335', 'friktion', RF, 'ritakrafter__husvagn_i_sidvind', 'krafter på en parkerad husvagn i sidvind', 2,
        p('En husvagn står parkerad med bromsade hjul på en horisontell parkeringsplats. Det blåser kraftigt från vänster, men husvagnen står kvar. Figuren visar husvagnen bakifrån.') +
        fig_husvagn(False).svg('En husvagn sedd bakifrån med ett hjul på varje sida. Vinden blåser från vänster.') +
        p(RITA.format('husvagnen') + ' Vilken kraft hindrar husvagnen från att glida åt sidan?'),
        facit([(FRI, ['Jorden drar husvagnen nedåt och vinden trycker den åt höger. Marken trycker uppåt på båda hjulen och ger en friktionskraft åt vänster.',
                      fig_husvagn(True).svg('Husvagnen med tyngdkraften Fg, vindens kraft åt höger, friktionen f åt vänster vid marken och normalkrafterna N₁ och N₂ uppåt vid hjulen. N₂ är större än N₁.', facit=True)]),
               (r'Newtons första lag: \(f=F_{\text{vind}}\) och \(N_1+N_2=F_g\)', 'Husvagnen står still, så friktionen från marken är lika stor som vindens kraft.'),
               ('Vinden vill tippa husvagnen åt höger', 'Därför trycker det högra hjulet hårdare mot marken, och N₂ blir större än N₁.')],
              'Tyngdkraft, vindens kraft, friktion och normalkrafter. Friktionen från marken hindrar husvagnen från att glida.'),
        '<p>Vilken kraft från marken kan verka åt sidan?</p>', '(2/0/0)')
ritkort('4.1336', 'friktion', RF, 'ritakrafter__kartong_skjuts_snett_nedat', 'krafter på en kartong som skjuts snett nedåt', 2,
        p('Ett barn skjuter en tung kartong över golvet med konstant fart. Handen trycker snett nedåt på kartongens övre kant.') +
        fig_kartong(False).svg('En kartong på ett golv. En hand trycker snett nedåt åt höger på kartongens vänstra övre hörn. Kartongen rör sig åt höger.') +
        p(RITA.format('kartongen') + ' Är normalkraften större eller mindre än tyngdkraften?'),
        facit([(FRI, ['Jorden drar kartongen nedåt och handen trycker snett nedåt framåt. Golvet trycker uppåt och ger en friktionskraft bakåt, mot rörelsen.',
                      fig_kartong(True).svg('Kartongen med handens kraft F snett nedåt åt höger, tyngdkraften Fg nedåt, normalkraften N uppåt och friktionen f åt vänster.', facit=True)]),
               (r'Newtons första lag vertikalt: \(N=F_g+F_y\)', 'Handens kraft har en komposant nedåt. Golvet måste bära både tyngden och den komposanten, så normalkraften är större än tyngdkraften.'),
               (r'Newtons första lag horisontellt: \(f=F_x\)', 'Farten är konstant, så friktionen är lika stor som handens horisontella komposant.')],
              'Handens kraft, tyngdkraft, normalkraft och friktion. Normalkraften är större än tyngdkraften.'),
        '<p>Dela upp handens kraft i en horisontell och en vertikal komposant.</p>', '(2/0/0)')
ritkort('4.1337', 'friktion', RF, 'ritakrafter__staplade_lador_dras', 'krafter på två staplade lådor som dras med konstant fart', 3,
        p('Två lådor står staplade på ett golv. Ett rep är fäst i den undre lådan, och någon drar i repet så att båda lådorna glider åt höger med konstant fart. Den övre lådan ligger still på den undre.') +
        fig_staplade_fraga().svg('En liten låda ovanpå en större låda på ett golv. Ett horisontellt rep åt höger är fäst i den undre lådan.') +
        p('Rita den övre och den undre lådan var för sig och sätt ut alla krafter med namn. Verkar det någon friktionskraft på den övre lådan? Motivera.'),
        facit([(FRI, ['Den övre lådan påverkas av jorden och av den undre lådan. Den undre lådan påverkas av jorden, den övre lådan, golvet och repet.',
                      fig_staplade_facit().svg('Övre lådan med Fg nedåt och normalkraften N₂ uppåt. Undre lådan med Fg nedåt, N₂ nedåt från den övre lådan, normalkraften N₁ uppåt från golvet, repets kraft S åt höger och friktionen f åt vänster.', facit=True)]),
               (r'Newtons första lag för den övre lådan: \(\vec F_{\text{res}}=\vec 0\)',
                'Den övre lådan har konstant hastighet. Ingen annan horisontell kraft verkar på den, så friktionen från den undre lådan måste vara noll.'),
               (N3, 'Den övre lådan trycker på den undre med lika stor kraft som den undre trycker uppåt på den övre. Båda är märkta N₂.'),
               (r'Newtons första lag för den undre lådan: \(S=f\) och \(N_1=F_g+N_2\)', 'Golvets normalkraft bär båda lådorna.')],
              'Nej. Den övre lådan har konstant hastighet och ingen annan horisontell kraft, så friktionen på den är noll.'),
        '<p>Den övre lådan har konstant hastighet. Vilken horisontell kraft skulle en friktionskraft behöva tas ut av?</p>', '(0/2/0)', niva='C')


# ======================== inläggning ========================
OMR = ('newton2', 'newton3', 'normalkraft', 'friktion')
LOGG = 'FY1_KRAFTRITNING_2026-12-06.json'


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
        if not nya:
            continue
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
