"""Fy1 kap 4: varierade kort i Newtons tredje lag och normalkraft (2026-12-06, omgång 16).

Användaren 2026-12-06: ”gör VT-diagram och newtons första lag, fortsätt sedan med kraftkapitlet.” Efter ritkorten
(spel: false) kommer här kort som Kunskapsgymmet kan rätta, med figurer, diagram, flerval och deluppgifter i de två
områden som hade minst andel figurer. Logg: agent/FY1_N3_NORMALKRAFT_2026-12-06.md.
python tools/bygg-fy1-n3-normalkraft-2026-12-06.py [--skriv]"""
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


K2 = _ladda('k2', 'bygg-fy1-kraftritning2-2026-12-06.py')
NV = _ladda('nv', 'bygg-fy1-newton-variation-2026-12-04.py')
NV.NY.clear()
VN, KR, KF = K2.VN, K2.KR, K2.KF
diagram = VN.K3.diagram
facit, A, NY = NV.facit, NV.A, NV.NY
Fig, Plan, hand, sluttning = KF.Fig, VN.Plan, KR.hand, K2.sluttning
HUD, SKO = KR.HUD, KR.SKO
BANK = os.path.join(HERE, '..', 'uppgifter.js')
G = 9.82
B, P, PL, BR = ['begrepp'], ['procedur'], ['procedur', 'problemlösning'], ['begrepp', 'resonemang']
BLA = '#216d87'

KM = ('Kraft och motkraft', 'newton3__kraft_och_motkraft')
TR = ('Tredje lagen och rörelse', 'newton3__tredje_lagen_och_rorelse')
VILA = ('Normalkraft vid vila', 'normalkraft__normalkraft_vid_vila')
HISS = ('Normalkraft i hiss', 'normalkraft__normalkraft_i_hiss')

T3 = NV.T3
N2L = NV.N2L
TYN = NV.TYN
N1 = r'Newtons första lag: \(\vec F_{\text{res}}=\vec 0\)'


def gs(*rader):
    return ('Givet och sökt', '$$\\begin{gathered}' + '\\\\'.join(rader) + '\\end{gathered}')


def p(s):
    return f'<p>{s}</p>'


def kort(id_, omr, fam, typ, tn, t, s, h, formaga, svar=None, alt=None, kg=None, delar=None):
    NV.kort(id_, omr, fam[0], fam[1], typ, tn, t, s, h, formaga, svar=svar, alt=alt, kg=kg, delar=delar)
    u = NY[-1]
    u['s'] = re.sub(r'<p>(<div class="fig">.*?</div>)</p>', r'\1', u['s'], flags=re.S)


# ======================== figurer ========================
def dynamometer(f, x0, x1, y, visar):
    """Liggande dynamometer mellan x0 och x1 (krokar i ändarna)."""
    f.linje(x0, y, x0 + 14, y, SKO, 2.5)
    f.add(f'<rect x="{x0 + 14}" y="{y - 15}" width="{x1 - x0 - 34}" height="30" rx="7" fill="#e9eef3" stroke="{SKO}" stroke-width="2"/>')
    for i in range(7):
        xs = x0 + 30 + i * (x1 - x0 - 66) / 6
        f.linje(xs, y - 15, xs, y - 7, SKO, 1.5)
    xv = x0 + 30 + visar * (x1 - x0 - 66)
    f.add(f'<rect x="{xv - 3:.1f}" y="{y - 6}" width="6" height="12" fill="#c0392b"/>')
    f.linje(x1 - 20, y, x1, y, SKO, 2.5)


def fig_dynamometrar():
    f = Fig(440, 120)
    f.beskar(30, 84)
    f.linje(0, 56, 26, 56, HUD, 12)
    hand(f, 34, 56, 14, 11)
    dynamometer(f, 46, 214, 56, 0.5)
    f.cirkel(211, 56, 6, fyll='none', farg=SKO, w=2.5)
    f.cirkel(222, 56, 6, fyll='none', farg=SKO, w=2.5)
    dynamometer(f, 220, 394, 56, 0.5)
    hand(f, 406, 56, 14, 11)
    f.linje(414, 56, 440, 56, HUD, 12)
    f.etikett(40, 100, 'Ellen', stl=15)
    f.etikett(400, 100, 'Omar', stl=15)
    return f


def magnet(f, x, y, vanster, hoger):
    f.add(f'<rect x="{x}" y="{y}" width="40" height="30" fill="{"#c0392b" if vanster == "N" else "#2e6fb0"}" stroke="{SKO}" stroke-width="2"/>'
          f'<rect x="{x + 40}" y="{y}" width="40" height="30" fill="{"#c0392b" if hoger == "N" else "#2e6fb0"}" stroke="{SKO}" stroke-width="2"/>')
    f.add(KF.text(x + 20, y + 21, vanster, '#fff', 15, bakgrund=False))
    f.add(KF.text(x + 60, y + 21, hoger, '#fff', 15, bakgrund=False))


def fig_magneter_drar():
    f = Fig(440, 150)
    f.mark(110)
    magnet(f, 60, 80, 'N', 'S')
    magnet(f, 260, 80, 'N', 'S')
    f.etikett(100, 140, 'A', stl=16)
    f.etikett(300, 140, 'B', stl=16)
    f.pil(260, 60, 200, 60, KF.FX, 3)
    f.etikett(230, 40, '0,6 N', farg=KF.FX, stl=15)
    return f


def bat(f, x, w, y, farg):
    f.poly([(x, y), (x + w, y), (x + w - 22, y + 26), (x + 22, y + 26)], fyll=farg)


def fig_tva_batar():
    f = Fig(460, 150)
    f.add('<rect x="0" y="100" width="460" height="50" fill="#d6ebf5"/>')
    f.linje(0, 100, 460, 100, '#5d9ab8', 2)
    bat(f, 30, 130, 80, '#e3c79a')
    # Hanna sitter i båt A och drar i repet
    f.add(f'<rect x="70" y="46" width="22" height="36" rx="7" fill="#5b9bd5" stroke="{SKO}" stroke-width="2"/>')
    f.cirkel(81, 34, 11, fyll=HUD)
    f.linje(90, 58, 118, 64, HUD, 6)
    bat(f, 280, 150, 80, '#b9d3a8')
    f.linje(122, 64, 290, 70, '#7a5230', 2.5)
    f.add(f'<rect x="286" y="64" width="10" height="16" fill="#7a5230"/>')
    f.etikett(95, 138, 'A', stl=16)
    f.etikett(355, 138, 'B', stl=16)
    return f


def fig_kopp_bord():
    f = Fig(420, 330)
    f.beskar(52, 278)
    # koppen, ritad en bit ovanför bordet
    f.add(f'<path d="M 170 70 L 176 140 L 234 140 L 240 70 Z" fill="#f3e3c3" stroke="{SKO}" stroke-width="2"/>'
          f'<path d="M 240 84 q 22 4 0 34" fill="none" stroke="{SKO}" stroke-width="3"/>')
    # bordet
    f.add(f'<rect x="80" y="190" width="260" height="16" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')
    for x in (96, 310):
        f.add(f'<rect x="{x}" y="206" width="14" height="110" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')
    f.linje(60, 316, 360, 316, KF.MARK, 2)
    f.kraft('1', 205, 105, 0, 60, KF.FG, 216, 168, 'start')
    f.kraft('2', 190, 140, 0, -60, KF.FN, 180, 88, 'end')
    f.kraft('3', 205, 190, 0, 60, KF.FX, 216, 252, 'start')
    f.kraft('4', 260, 230, 0, 70, KF.FS, 272, 296, 'start')
    return f


def fig_bil_husvagn():
    f = Fig(480, 140)
    f.mark(112)
    f.add(f'<path d="M 20 100 L 20 66 L 60 62 L 82 40 L 150 40 L 172 64 L 196 68 L 196 100 Z" fill="#7fb3d5" stroke="{SKO}" stroke-width="2"/>')
    for x in (52, 164):
        f.cirkel(x, 100, 12, fyll='#3d4a56')
    f.linje(196, 92, 230, 92, SKO, 4)
    f.add(f'<rect x="230" y="34" width="210" height="64" rx="10" fill="#f4f1ea" stroke="{SKO}" stroke-width="2"/>')
    f.add(f'<rect x="262" y="50" width="44" height="24" rx="3" fill="#cfe3ef" stroke="{SKO}" stroke-width="1.5"/>')
    f.cirkel(350, 100, 12, fyll='#3d4a56')
    f.pil(30, 22, 110, 22, KF.MARK, 2.5)
    f.etikett(150, 27, 'ökar farten', stl=14)
    return f


def person(f, x, yfot, h=1.0, armar_upp=False):
    """Enkel stående person med fötterna vid yfot."""
    f.linje(x - 8, yfot, x - 4, yfot - 56 * h, '#34495e', 7)
    f.linje(x + 8, yfot, x + 4, yfot - 56 * h, '#34495e', 7)
    f.add(f'<rect x="{x - 15}" y="{yfot - 120 * h:.1f}" width="30" height="{68 * h:.1f}" rx="9" fill="#5b9bd5" stroke="{SKO}" stroke-width="2"/>')
    f.cirkel(x, yfot - 134 * h, 13, fyll=HUD)
    if armar_upp:
        for s in (-1, 1):
            f.linje(x + s * 12, yfot - 112 * h, x + s * 20, yfot - 164 * h, HUD, 6)


def fig_tak_vag():
    f = Fig(300, 270)
    f.add(f'<rect x="0" y="0" width="300" height="34" fill="#dfe6ec" stroke="{SKO}" stroke-width="2"/>')
    f.mark(250)
    f.add(f'<rect x="100" y="236" width="100" height="14" rx="3" fill="#e9eef3" stroke="{SKO}" stroke-width="2"/>')
    person(f, 150, 236, 1.08)
    for s in (-1, 1):
        f.linje(150 + s * 12, 115, 150 + s * 21, 48, HUD, 6)
        hand(f, 150 + s * 21, 42, 9, 7)
    f.etikett(236, 232, 'våg', stl=14, anchor='start')
    return f


def fig_situationer():
    f = Fig(620, 200)
    for i in range(4):
        f.add(f'<rect x="{6 + 152 * i}" y="6" width="146" height="160" rx="8" fill="none" stroke="#dce4ed" stroke-width="2"/>')
    # A: bok på bord
    f.add(f'<rect x="20" y="120" width="118" height="10" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')
    for x in (28, 120):
        f.add(f'<rect x="{x}" y="130" width="10" height="30" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')
    f.add(f'<rect x="54" y="104" width="50" height="16" rx="2" fill="#2e6fb0" stroke="{SKO}" stroke-width="2"/>')
    # B: boll i luften
    f.cirkel(230, 70, 16, fyll='#f0a04b')
    f.bana('M 176 140 Q 196 80 212 76', farg=KF.MARK, w=1.5)
    f.linje(164, 150, 296, 150, KF.MARK, 2)
    # C: lampa i sladd
    f.linje(316, 12, 450, 12, SKO, 3)
    f.linje(382, 12, 382, 88, SKO, 2)
    f.add(f'<path d="M 360 112 L 368 88 L 396 88 L 404 112 Z" fill="#f5d76e" stroke="{SKO}" stroke-width="2"/>')
    # D: ballong i snöre
    f.add(f'<ellipse cx="534" cy="58" rx="24" ry="30" fill="#e74c3c" stroke="{SKO}" stroke-width="2"/>')
    f.bana('M 534 88 Q 528 112 538 134 Q 546 150 540 160', farg=SKO, w=1.5)
    f.linje(468, 160, 600, 160, KF.MARK, 2)
    for i, b in enumerate('ABCD'):
        f.etikett(79 + 152 * i, 190, b, stl=16)
    return f


def fig_bocker():
    f = Fig(360, 230)
    f.beskar(60, 170)
    f.add(f'<rect x="40" y="160" width="280" height="14" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')
    for x in (60, 286):
        f.add(f'<rect x="{x}" y="174" width="14" height="56" fill="#c98b4f" stroke="{SKO}" stroke-width="2"/>')
    for y, b, h, farg, m in ((126, 170, 34, '#2e6fb0', '1,2 kg'), (98, 150, 28, '#c0392b', '0,90 kg'), (74, 126, 24, '#27ae60', '0,60 kg')):
        f.add(f'<rect x="{180 - b / 2}" y="{y}" width="{b}" height="{h}" rx="2" fill="{farg}" stroke="{SKO}" stroke-width="2"/>')
        f.add(KF.text(180, y + h / 2 + 5, m, '#fff', 14, bakgrund=False))
    return f


def fig_trissa_lada():
    f = Fig(380, 300)
    f.add(f'<rect x="0" y="0" width="380" height="24" fill="#dfe6ec" stroke="{SKO}" stroke-width="2"/>')
    f.mark(270)
    f.linje(210, 24, 210, 40, SKO, 3)
    f.cirkel(210, 80, 40, fyll='#c7d3dc')
    f.cirkel(210, 80, 5, fyll=SKO)
    f.linje(170, 80, 170, 190, '#7a5230', 2.5)
    f.linje(250, 80, 250, 170, '#7a5230', 2.5)
    f.lada(110, 190, 120, 80, fyll='#d8b98a')
    f.etikett(170, 240, '20 kg', farg='#203746', stl=15)
    f.lada(232, 170, 36, 46, fyll='#7f8c8d')
    f.add(KF.text(276, 198, '8,0 kg', '#203746', 14, 'start'))
    return f


def vag(f, x, y, visning):
    f.add(f'<rect x="{x}" y="{y}" width="140" height="34" rx="6" fill="#e9eef3" stroke="{SKO}" stroke-width="2"/>'
          f'<rect x="{x + 40}" y="{y + 18}" width="60" height="14" rx="2" fill="#203746"/>')
    f.add(KF.text(x + 70, y + 30, visning, '#7CFC9A', 12, bakgrund=False, vikt='normal'))


def fig_magnet_vag():
    f = Fig(360, 230)
    f.beskar(40, 190)
    f.mark(210)
    vag(f, 110, 176, '120 g')
    f.add(f'<rect x="150" y="150" width="60" height="26" fill="#7f8c8d" stroke="{SKO}" stroke-width="2"/>')
    f.add(f'<rect x="150" y="60" width="60" height="26" fill="#7f8c8d" stroke="{SKO}" stroke-width="2"/>')
    f.linje(210, 72, 266, 60, HUD, 9)
    hand(f, 214, 72, 12, 9)
    f.etikett(60, 78, 'magnet', stl=14)
    f.etikett(60, 168, 'magnet', stl=14)
    return f


def fig_ramp_tryck():
    pl = Plan(40, 280, 30)
    f = Fig(440, 300)
    f.beskar(20, 275)
    f.linje(40, 280, 150, 280, KF.MARK, 1.5, '5 4')
    sluttning(f, pl, -40, 460)
    f.poly([pl.P(170, 0), pl.P(260, 0), pl.P(260, 60), pl.P(170, 60)], fyll='#d8b98a')
    hx, hy = pl.P(215, 60)
    ax, ay = pl.P(215, 150)
    f.linje(ax, ay, *pl.P(215, 72), HUD, 10, klipp=True)
    hand(f, *pl.P(215, 68), 11, 9)
    f.pil(*pl.P(250, 120), *pl.P(250, 66), KF.FX, 3)
    f.etikett(*pl.P(290, 105), '20 N', farg=KF.FX, stl=15)
    f.etikett(*pl.P(215, 26), '5,0 kg', farg='#203746', stl=14)
    f.add(f'<path d="M {pl.P(70, 0)[0]:.1f} {pl.P(70, 0)[1]:.1f} A 70 70 0 0 1 {40 + 70:.1f} 280" fill="none" stroke="{KF.MARK}" stroke-width="1.5"/>')
    f.etikett(126, 272, '30°', stl=14)
    return f


def fig_ramp_horisontell():
    pl = Plan(40, 280, 20)
    f = Fig(460, 300)
    f.beskar(80, 215)
    f.linje(40, 280, 170, 280, KF.MARK, 1.5, '5 4')
    sluttning(f, pl, -40, 480)
    f.poly([pl.P(170, 0), pl.P(270, 0), pl.P(270, 64), pl.P(170, 64)], fyll='#d8b98a')
    hx, hy = pl.P(170, 32)
    f.linje(hx - 120, hy, hx - 14, hy, HUD, 10)
    hand(f, hx - 10, hy, 11, 9)
    f.pil(hx - 110, hy - 26, hx - 40, hy - 26, KF.FX, 3)
    f.etikett(hx - 75, hy - 38, '50 N', farg=KF.FX, stl=15)
    f.etikett(*pl.P(220, 28), '10 kg', farg='#203746', stl=14)
    f.add(f'<path d="M {pl.P(80, 0)[0]:.1f} {pl.P(80, 0)[1]:.1f} A 80 80 0 0 1 {40 + 80:.1f} 280" fill="none" stroke="{KF.MARK}" stroke-width="1.5"/>')
    f.etikett(140, 274, '20°', stl=14)
    return f


def fig_rep_trissa_person():
    f = Fig(400, 320)
    f.add(f'<rect x="0" y="0" width="400" height="24" fill="#dfe6ec" stroke="{SKO}" stroke-width="2"/>')
    f.mark(300)
    f.linje(200, 24, 200, 48, SKO, 3)
    f.cirkel(200, 62, 22, fyll='#c7d3dc')
    f.cirkel(200, 62, 4, fyll=SKO)
    # repet: ned till lådan till höger och ned till Linas händer till vänster
    f.linje(222, 62, 222, 220, '#7a5230', 2.5)
    f.lada(172, 220, 100, 80, fyll='#d8b98a')
    f.etikett(222, 268, '20 kg', farg='#203746', stl=15)
    f.linje(178, 62, 178, 120, '#7a5230', 2.5)
    vag(f, 60, 266, '')
    person(f, 130, 266, 1.0)
    f.linje(140, 156, 174, 130, HUD, 6)
    hand(f, 178, 126, 8, 7)
    f.etikett(70, 120, 'Lina', stl=15)
    return f


# ======================== Newtons tredje lag ========================
kort('4.1347', 'newton3', KM, 'två dynamometrar som är hakade i varandra', 1,
     p('Ellen och Omar drar i var sin dynamometer. Dynamometrarna är hakade i varandra, och allt står stilla.') +
     fig_dynamometrar().svg('Två liggande dynamometrar hakade i varandra. Ellen håller i den vänstra och Omar i den högra.') +
     p('Ellens dynamometer visar 12 N. Vad visar Omars dynamometer?'),
     facit([(T3, 'Ellens dynamometer drar i Omars med lika stor kraft som Omars drar i Ellens, alltså 12 N.'),
            ('Vad en dynamometer visar', 'En dynamometer visar hur hårt den dras i kroken. Omars dynamometer dras med 12 N av Ellens.')], '12 N.'),
     '<p>Dynamometrarna drar i varandra. Vad säger tredje lagen om de två krafterna?</p>', B, svar=(12, 'N', 2))
kort('4.1348', 'newton3', TR, 'vad som driver en roddbåt framåt', 1,
     p('Leo ror en båt framåt. Årorna trycker vattnet bakåt.') + p('Vilken kraft driver båten framåt?'),
     facit([(T3, 'Årorna trycker vattnet bakåt. Då trycker vattnet årorna framåt med lika stor kraft.'),
            ('Kraften förs vidare till båten', 'Leo håller i årorna, som sitter fast i båten. Vattnets kraft på årorna är därför den kraft som driver båten framåt.')],
           'Vattnets kraft på årorna, framåt.'),
     '<p>Årorna påverkar vattnet. Hur påverkar vattnet årorna?</p>', B,
     alt=[A('Vattnets kraft på årorna, framåt', True, 'Rätt. Den är motkraften till årornas kraft på vattnet.'),
          A('Årornas kraft på vattnet, bakåt', False, 'Den kraften verkar på vattnet, inte på båten. Den kan inte driva båten.'),
          A('Leos kraft på årorna', False, 'Leo och båten hör ihop. Krafter inom samma föremål kan inte flytta det framåt.'),
          A('Tyngdkraften på båten', False, 'Tyngdkraften är riktad nedåt och kan inte driva båten framåt.')])
kort('4.1349', 'newton3', KM, 'helikopter som står still i luften', 2,
     p('En helikopter med massan 1 600 kg står still i luften. Rotorn trycker luften nedåt, och luften trycker rotorn uppåt.') +
     p('Hur stor kraft trycker rotorn luften nedåt med?'),
     facit([gs(r'm=1600\ \mathrm{kg}', r'\text{Helikoptern står still.}', r'\text{Sökt: rotorns kraft på luften}'),
            (TYN, r'$$F_g=1600\cdot9{,}82\ \mathrm N\approx 15\,700\ \mathrm N'),
            (N1 + r': \(F_{\text{luft}}=F_g\)', 'Helikoptern står still, så luftens kraft uppåt på rotorn är lika stor som tyngdkraften.'),
            (T3, 'Rotorn trycker luften nedåt med lika stor kraft.')], r'\(1{,}6\cdot10^4\) N.'),
     '<p>Hur stor måste kraften uppåt på helikoptern vara? Vad säger tredje lagen sedan?</p>', PL, svar=(1600 * G, 'N', 2))
kort('4.1350', 'newton3', TR, 'största accelerationen under en stöt mellan två vagnar', 2,
     p('Två vagnar stöter ihop på ett spår. Grafen visar hur stor kraft vagn A påverkar vagn B med under stöten. Vagn B har massan 0,60 kg och vagn A massan 0,50 kg.') +
     diagram(60, 10, 0, 14, 2, 'F (N)', [([(0, 0), (10, 0), (30, 12), (50, 0), (60, 0)], BLA, False)],
             'Graf över kraften mot tiden: kraften är 0 fram till 10 ms, ökar till 12 N vid 30 ms och minskar till 0 vid 50 ms.', xlab='t (ms)') +
     p('Hur stor är vagn A:s största acceleration under stöten?'),
     facit([gs(r'F_{\max}=12\ \mathrm N\ \text{(avläst)}', r'm_A=0{,}50\ \mathrm{kg}', r'\text{Sökt: }a_{A,\max}'),
            (T3, 'Grafen visar kraften på B. B påverkar A med lika stor kraft åt motsatt håll, alltså högst 12 N.'),
            (N2L + r': \(a=\dfrac{F}{m}\)', r'$$a_{A,\max}=\frac{12}{0{,}50}\ \mathrm{m/s^2}=24\ \mathrm{m/s^2}')], r'24 m/s².'),
     '<p>Grafen gäller kraften på B. Hur stor är då den största kraften på A?</p>', PL, svar=(24, 'm/s²', 2))
kort('4.1351', 'newton3', TR, 'båt som drar en annan båt med ett rep', 2,
     p('Hanna sitter i båt A och drar i ett rep som är fäst i båt B. Båtarna ligger stilla från början. Hanna drar med kraften 75 N. Båt A har tillsammans med Hanna massan 150 kg, och båt B har massan 250 kg. Bortse från vattnets motstånd.') +
     fig_tva_batar().svg('Två båtar på vattnet. Hanna sitter i den vänstra båten A och drar i ett rep som är fäst i den högra båten B.') +
     p('Hur stor acceleration får båt A och hur stor får båt B?'),
     facit([gs(r'F=75\ \mathrm N', r'm_A=150\ \mathrm{kg},\quad m_B=250\ \mathrm{kg}', r'\text{Sökt: }a_A\ \text{och}\ a_B'),
            (T3, 'Repet drar båt B mot A med 75 N och drar Hanna och båt A mot B med 75 N.'),
            (N2L + ' för varje båt', r'$$\begin{aligned}&a_A=\frac{75}{150}\ \mathrm{m/s^2}=0{,}50\ \mathrm{m/s^2}\\&a_B=\frac{75}{250}\ \mathrm{m/s^2}=0{,}30\ \mathrm{m/s^2}\end{aligned}')],
           r'Båt A får 0,50 m/s² och båt B 0,30 m/s², mot varandra.'),
     '<p>Båda båtarna påverkas av lika stor kraft. Vilken har minst massa?</p>', P,
     delar=[(0.5, 'm/s²', 2, 'Båt A'), (0.3, 'm/s²', 2, 'Båt B')])
kort('4.1352', 'newton3', KM, 'kraftpar när en kopp står på ett bord', 2,
     p('En kopp står på ett bord. I figuren är koppen ritad en bit ovanför bordet så att krafterna syns. Pilarna 1–4 är tyngdkraften på koppen, normalkraften på koppen, koppens kraft på bordet och tyngdkraften på bordet.') +
     fig_kopp_bord().svg('En kopp ritad ovanför ett bord. Pil 1 nedåt från koppens mitt, pil 2 uppåt från koppens botten, pil 3 nedåt från bordsskivan under koppen och pil 4 nedåt från bordets mitt.', krafter=True) +
     p('Vilka två pilar är ett kraftpar enligt Newtons tredje lag?'),
     facit([(T3, 'Ett kraftpar är två krafter mellan samma två föremål, en på vartdera föremålet.'),
            ('Leta efter två föremål som påverkar varandra', 'Bordet trycker koppen uppåt (pil 2), och koppen trycker bordet nedåt (pil 3). Det är kraftparet.'),
            ('Varför inte pil 1 och 2?', 'Pil 1 och 2 verkar båda på koppen. De är lika stora för att koppen står stilla, inte på grund av tredje lagen. Motkraften till pil 1 är koppens dragning i jorden.')],
           'Pil 2 och pil 3.'),
     '<p>Ett kraftpar verkar på två olika föremål. Vilka pilar hör ihop så?</p>', BR,
     alt=[A('Pil 2 och pil 3', True, 'Rätt. Bordet trycker på koppen och koppen trycker på bordet.'),
          A('Pil 1 och pil 2', False, 'Båda verkar på koppen. De tar ut varandra för att koppen står stilla, men de är inget kraftpar.'),
          A('Pil 1 och pil 3', False, 'Pil 1 kommer från jorden och pil 3 från koppen. Det är olika växelverkningar.'),
          A('Pil 3 och pil 4', False, 'Båda verkar på bordet, så de kan inte vara ett kraftpar.')])
kort('4.1353', 'newton3', KM, 'fotboll som krossar en fönsterruta', 2,
     p('En fotboll träffar en fönsterruta som går sönder. Bollen studsar tillbaka utan att skadas.') +
     p('Vilket påstående om krafterna mellan bollen och rutan stämmer?'),
     facit([(T3, 'Bollen och rutan påverkar varandra med lika stora och motriktade krafter under hela stöten.'),
            ('Varför går bara rutan sönder?', 'Glaset tål mycket mindre kraft än bollen innan det går sönder. Lika stora krafter kan ge helt olika följder för två föremål.')],
           'Krafterna är lika stora. Rutan går sönder för att den tål mindre.'),
     '<p>Tredje lagen gäller oavsett vad föremålen är gjorda av.</p>', BR,
     alt=[A('Krafterna är lika stora, men rutan tål mindre', True, 'Rätt. Tredje lagen ger lika stora krafter, och glas går sönder lättare än en boll.'),
          A('Bollens kraft på rutan är större', False, 'Bollen och rutan påverkar varandra med lika stora krafter. Att rutan går sönder beror på materialet.'),
          A('Rutans kraft på bollen är större, eftersom bollen studsar tillbaka', False, 'Bollen studsar på grund av rutans kraft, men den kraften är lika stor som bollens kraft på rutan.'),
          A('Rutan påverkar inte bollen alls eftersom den går sönder', False, 'Rutan bromsar och vänder bollen. Den påverkar alltså bollen med en kraft.')])
kort('4.1354', 'newton3', TR, 'kraft i dragkroken mellan bil och husvagn', 3,
     p('En bil drar en husvagn med massan 1 100 kg och ökar farten med 0,80 m/s². Luftmotstånd och rullmotstånd bromsar husvagnen med sammanlagt 600 N.') +
     fig_bil_husvagn().svg('En bil drar en husvagn åt höger. En pil visar att de ökar farten.') +
     p('Hur stor kraft drar husvagnen i bilen med?'),
     facit([gs(r'm=1100\ \mathrm{kg},\quad a=0{,}80\ \mathrm{m/s^2}', r'F_{\text{motstånd}}=600\ \mathrm N', r'\text{Sökt: husvagnens kraft på bilen}', r'\text{Färdriktningen räknas positiv.}'),
            (N2L + r' för husvagnen: \(F-F_{\text{motstånd}}=ma\)', r'$$F=1100\cdot0{,}80+600\ \mathrm N=1480\ \mathrm N'),
            (T3, 'Bilen drar husvagnen framåt med 1480 N, så husvagnen drar bilen bakåt med lika stor kraft.')],
           '1 500 N bakåt.'),
     '<p>Frilägg husvagnen. Kraften från bilen ska både övervinna motståndet och ge accelerationen.</p>', PL, svar=(1100 * 0.8 + 600, 'N', 2))
kort('4.1355', 'newton3', KM, 'våg när någon trycker uppåt mot taket', 3,
     p('Hugo har massan 70 kg och står på en våg som visar kraft i newton. Han trycker med händerna rakt uppåt mot ett lågt tak med kraften 150 N.') +
     fig_tak_vag().svg('Hugo står på en våg under ett lågt tak och trycker med båda händerna uppåt mot taket.') +
     p('Vad visar vågen?'),
     facit([gs(r'm=70\ \mathrm{kg},\quad F_{\text{händer}}=150\ \mathrm N\ \text{uppåt på taket}', r'\text{Sökt: vågens utslag }N'),
            (T3, 'Hugo trycker taket uppåt med 150 N. Då trycker taket Hugo nedåt med 150 N.'),
            (N1 + r': \(N=F_g+F_{\text{tak}}\)', r'$$N=70\cdot9{,}82+150\ \mathrm N\approx 837\ \mathrm N'),
            ('Vågen visar normalkraften', 'Vågen trycker Hugo uppåt lika mycket som han trycker på vågen.')], '840 N.'),
     '<p>Hugo trycker på taket. Åt vilket håll trycker taket på Hugo?</p>', PL, svar=(70 * G + 150, 'N', 2))
kort('4.1356', 'newton3', KM, 'kraft mellan två magneter som drar i varandra', 1,
     p('Två magneter A och B ligger på ett bord och drar i varandra. Pilen visar kraften från A på B.') +
     fig_magneter_drar().svg('Två magneter på ett bord, A till vänster och B till höger. En pil vid B pekar åt vänster mot A och är märkt 0,6 N.') +
     p('Hur stor är kraften från B på A och åt vilket håll verkar den?'),
     facit([(T3, 'B påverkar A med en lika stor kraft som A påverkar B, men åt motsatt håll.'),
            ('Riktningen', 'Kraften på B pekar åt vänster, mot A. Då pekar kraften på A åt höger, mot B.')], '0,6 N åt höger.'),
     '<p>Kraften på A är motkraften till kraften på B.</p>', B,
     alt=[A('0,6 N åt höger', True, 'Rätt. Lika stor kraft åt motsatt håll, alltså mot B.'),
          A('0,6 N åt vänster', False, 'Det är riktningen på kraften på B. Motkraften har motsatt riktning.'),
          A('1,2 N åt höger', False, 'Kraft och motkraft är lika stora. Man ska inte addera dem.'),
          A('Ingen kraft, eftersom bara B rör sig', False, 'A och B påverkar varandra alltid lika mycket, oavsett vilken av dem som rör sig.')])

# ======================== Normalkraft ========================
kort('4.1357', 'normalkraft', VILA, 'i vilken situation verkar en normalkraft', 1,
     p('Figuren visar fyra situationer: A en bok på ett bord, B en boll som flyger genom luften, C en lampa som hänger i en sladd och D en ballong som svävar i ett snöre.') +
     fig_situationer().svg('Fyra rutor. A: en bok ligger på ett bord. B: en boll i luften. C: en lampa hänger i en sladd från taket. D: en ballong i ett snöre som är fäst i marken.') +
     p('I vilken av situationerna verkar en normalkraft på föremålet?'),
     facit([('Normalkraft kräver en yta som trycker', 'En normalkraft verkar där ett föremål ligger an mot en yta. Kraften är vinkelrät mot ytan.'),
            ('Gå igenom situationerna', 'Bara boken ligger på en yta. Bollen rör inget, lampan och ballongen påverkas av sladdens och snörets kraft, som inte är normalkrafter.')],
           'A, boken på bordet.'),
     '<p>Vilket föremål ligger an mot en yta?</p>', B,
     alt=[A('A, boken på bordet', True, 'Rätt. Bordsytan trycker boken uppåt.'),
          A('B, bollen i luften', False, 'Bollen har ingen kontakt med någon yta, så ingen normalkraft verkar på den.'),
          A('C, lampan i sladden', False, 'Sladden drar lampan uppåt. Det är en spännkraft, inte en normalkraft från en yta.'),
          A('D, ballongen i snöret', False, 'På ballongen verkar lyftkraft från luften och snörets kraft, men ingen yta trycker på den.')])
kort('4.1358', 'normalkraft', VILA, 'glas på en bricka som bärs uppför en trappa', 1,
     p('Ett glas med massan 0,35 kg står på en bricka. Alva bär brickan uppför en trappa med konstant fart.') +
     p('Hur stor normalkraft verkar på glaset från brickan?'),
     facit([(TYN, r'$$F_g=0{,}35\cdot9{,}82\ \mathrm N\approx 3{,}44\ \mathrm N'),
            (N1 + r': \(N=F_g\)', 'Farten är konstant, så kraftsumman på glaset är noll. Normalkraften är lika stor som tyngdkraften.')], '3,4 N.'),
     '<p>Glaset rör sig, men farten ändras inte. Vad gäller då för krafterna?</p>', P, svar=(0.35 * G, 'N', 2))
kort('4.1359', 'normalkraft', HISS, 'när accelerationen i en hiss är riktad uppåt', 1,
     p('Elsa står på en våg som visar kraft i newton under en hissresa. Grafen visar vågens utslag.') +
     diagram(14, 2, 0, 800, 100, 'N (N)', [([(0, 500), (2, 500), (2, 400), (4, 400), (4, 500), (10, 500), (10, 600), (12, 600), (12, 500), (14, 500)], BLA, False)],
             'Graf över vågens utslag mot tiden: 500 N mellan 0 och 2 s, 400 N mellan 2 och 4 s, 500 N mellan 4 och 10 s, 600 N mellan 10 och 12 s och 500 N mellan 12 och 14 s.') +
     p('Under vilket tidsintervall är hissens acceleration riktad uppåt?'),
     facit([(N2L + r': \(N-F_g=ma\)', 'Accelerationen är riktad uppåt när normalkraften är större än tyngdkraften.'),
            ('Läs av grafen', 'Utslaget 500 N gäller när hissen står still eller har konstant fart, så tyngdkraften är 500 N. Bara mellan 10 s och 12 s är utslaget större, 600 N.')],
           'Mellan 10 s och 12 s.'),
     '<p>Vilket utslag visar vågen när hissen står still?</p>', B,
     alt=[A('Mellan 10 s och 12 s', True, 'Rätt. Där är normalkraften större än tyngdkraften.'),
          A('Mellan 2 s och 4 s', False, 'Där är utslaget mindre än 500 N, så accelerationen är riktad nedåt.'),
          A('Mellan 4 s och 10 s', False, 'Där är utslaget lika med tyngdkraften. Hissen har konstant fart.'),
          A('Mellan 0 s och 2 s', False, 'Utslaget är 500 N, lika med tyngdkraften. Accelerationen är noll.')])
kort('4.1360', 'normalkraft', HISS, 'massa och acceleration ur en graf över vågens utslag', 2,
     p('Liam står på en våg som visar kraft i newton under en hissresa. Grafen visar vågens utslag. Hissen står still i början.') +
     diagram(14, 2, 0, 800, 100, 'N (N)', [([(0, 600), (2, 600), (2, 700), (4, 700), (4, 600), (10, 600), (10, 500), (12, 500), (12, 600), (14, 600)], BLA, False)],
             'Graf över vågens utslag mot tiden: 600 N mellan 0 och 2 s, 700 N mellan 2 och 4 s, 600 N mellan 4 och 10 s, 500 N mellan 10 och 12 s och 600 N mellan 12 och 14 s.') +
     p('a) Vilken massa har Liam?') + p('b) Hur stor är hissens acceleration mellan 2 s och 4 s?'),
     facit([gs(r'N_0=600\ \mathrm N\ \text{när hissen står still}', r'N=700\ \mathrm N\ \text{mellan 2 och 4 s}', r'\text{Sökt: massan }m\ \text{och accelerationen }a', r'\text{Uppåt räknas positivt.}'),
            (N1 + r' i början: \(N_0=F_g=mg\)', r'$$m=\frac{600}{9{,}82}\ \mathrm{kg}\approx 61\ \mathrm{kg}'),
            (N2L + r': \(N-F_g=ma\)', r'$$a=\frac{700-600}{61{,}1}\ \mathrm{m/s^2}\approx 1{,}6\ \mathrm{m/s^2}')],
           r'a) 61 kg. b) 1,6 m/s² uppåt.'),
     '<p>Använd utslaget när hissen står still för att få tyngdkraften.</p>', PL,
     delar=[(600 / G, 'kg', 2, 'a) Massan'), ((700 - 600) / (600 / G), 'm/s²', 2, 'b) Accelerationen')])
kort('4.1361', 'normalkraft', VILA, 'krafter mellan tre staplade böcker', 2,
     p('Tre böcker ligger staplade på ett bord. Figuren visar böckernas massor.') +
     fig_bocker().svg('Tre böcker staplade på ett bord. Underst 1,2 kg, i mitten 0,90 kg och överst 0,60 kg.') +
     p('a) Hur stor normalkraft verkar på den översta boken?') + p('b) Hur stor kraft trycker den mellersta boken på den understa med?'),
     facit([gs(r'm_{\text{över}}=0{,}60\ \mathrm{kg},\quad m_{\text{mitt}}=0{,}90\ \mathrm{kg}', r'\text{Sökt: krafterna mellan böckerna}'),
            (N1 + r' för den översta boken: \(N=m_{\text{över}}\,g\)', r'$$N=0{,}60\cdot9{,}82\ \mathrm N\approx 5{,}9\ \mathrm N'),
            (N1 + r' för de två översta böckerna: \(N=(m_{\text{över}}+m_{\text{mitt}})\,g\)', r'$$N=1{,}50\cdot9{,}82\ \mathrm N\approx 14{,}7\ \mathrm N'),
            (T3, 'Den understa boken trycker de två övre uppåt med 14,7 N. Den mellersta trycker därför den understa nedåt med lika stor kraft.')],
           'a) 5,9 N. b) 15 N.'),
     '<p>I b) bär den understa boken både den mellersta och den översta.</p>', PL,
     delar=[(0.60 * G, 'N', 2, 'a) Översta boken'), ((0.60 + 0.90) * G, 'N', 2, 'b) Mellersta på understa')])
kort('4.1362', 'normalkraft', VILA, 'låda som delvis lyfts av en vikt över en trissa', 2,
     p('En låda med massan 20 kg står på golvet. Ett rep går från lådan upp över en trissa i taket och ned till en vikt med massan 8,0 kg som hänger fritt. Allt står stilla.') +
     fig_trissa_lada().svg('En låda på golvet. Ett rep går lodrätt upp från lådan över en trissa i taket och ned till en hängande vikt.') +
     p('Hur stor är normalkraften från golvet på lådan?'),
     facit([gs(r'm_{\text{låda}}=20\ \mathrm{kg},\quad m_{\text{vikt}}=8{,}0\ \mathrm{kg}', r'\text{Allt står stilla.}', r'\text{Sökt: normalkraften }N\ \text{på lådan}'),
            (N1 + r' för vikten: \(S=m_{\text{vikt}}\,g\)', r'$$S=8{,}0\cdot9{,}82\ \mathrm N\approx 78{,}6\ \mathrm N'),
            (N1 + r' för lådan: \(N+S=F_g\)', r'$$N=20\cdot9{,}82-78{,}6\ \mathrm N\approx 118\ \mathrm N')], '120 N.'),
     '<p>Hur stor är kraften i repet när vikten hänger stilla?</p>', PL, svar=((20 - 8) * G, 'N', 2))
kort('4.1363', 'normalkraft', VILA, 'magnet på en våg som lyfts av en annan magnet', 2,
     p('En magnet ligger på en hushållsvåg, och vågen visar 180 g. Du håller en annan magnet ovanför utan att röra den undre. Då visar vågen 120 g.') +
     fig_magnet_vag().svg('En magnet ligger på en våg som visar 120 g. En hand håller en annan magnet en bit ovanför.') +
     p('Hur stor kraft drar den övre magneten den undre magneten med?'),
     facit([gs(r'\text{Vågen visar }180\ \mathrm g\ \text{utan och }120\ \mathrm g\ \text{med den övre magneten}', r'\text{Sökt: den magnetiska kraften }F'),
            ('Vågen visar normalkraften omräknad till gram', r'Vågen delar normalkraften med \(g\). Utslaget minskar med 60 g, så normalkraften minskar med kraften som motsvarar 0,060 kg.'),
            (N1 + r': \(N+F=F_g\)', r'$$F=F_g-N=0{,}060\cdot9{,}82\ \mathrm N\approx 0{,}59\ \mathrm N')], '0,59 N.'),
     '<p>Vad betyder det att vågen visar 60 g mindre?</p>', PL, svar=(0.060 * G, 'N', 2))
kort('4.1364', 'normalkraft', VILA, 'låda som trycks mot en ramp', 2,
     p('En låda med massan 5,0 kg står stilla på en ramp som lutar 30°. Du trycker lådan rakt in mot rampen med kraften 20 N.') +
     fig_ramp_tryck().svg('En låda på en ramp som lutar 30 grader. En hand trycker lådan vinkelrätt in mot rampen med 20 N.') +
     p('Hur stor är normalkraften från rampen på lådan?'),
     facit([gs(r'm=5{,}0\ \mathrm{kg},\quad\alpha=30^\circ', r'F=20\ \mathrm N\ \text{vinkelrätt mot rampen}', r'\text{Sökt: normalkraften }N'),
            (r'Tyngdkraftens komposant vinkelrätt mot rampen: \(F_{g\perp}=mg\cos\alpha\)', r'$$F_{g\perp}=5{,}0\cdot9{,}82\cdot\cos30^\circ\ \mathrm N\approx 42{,}5\ \mathrm N'),
            (N1 + r' vinkelrätt mot rampen: \(N=F_{g\perp}+F\)', r'$$N=42{,}5+20\ \mathrm N\approx 63\ \mathrm N')], '63 N.'),
     '<p>Två krafter trycker lådan mot rampen. Vilka?</p>', PL, svar=(5.0 * G * math.cos(math.radians(30)) + 20, 'N', 2))
kort('4.1365', 'normalkraft', VILA, 'låda på en ramp som hålls med en horisontell kraft', 3,
     p('En låda med massan 10 kg står stilla på en ramp som lutar 20°. Du trycker på lådan med en horisontell kraft på 50 N, som figuren visar.') +
     fig_ramp_horisontell().svg('En låda på en ramp som lutar 20 grader. En hand trycker lådan vågrätt in mot rampen med 50 N.') +
     p('Hur stor är normalkraften från rampen på lådan?'),
     facit([gs(r'm=10\ \mathrm{kg},\quad\alpha=20^\circ', r'F=50\ \mathrm N\ \text{horisontellt}', r'\text{Sökt: normalkraften }N'),
            (r'Tyngdkraftens komposant vinkelrätt mot rampen: \(F_{g\perp}=mg\cos\alpha\)', r'$$F_{g\perp}=10\cdot9{,}82\cdot\cos20^\circ\ \mathrm N\approx 92{,}3\ \mathrm N'),
            (r'Den horisontella kraftens komposant mot rampen: \(F_\perp=F\sin\alpha\)', ['Den horisontella kraften bildar vinkeln 20° med rampen. Komposanten in mot rampen blir därför', r'$$F_\perp=50\cdot\sin20^\circ\ \mathrm N\approx 17{,}1\ \mathrm N']),
            (N1 + r' vinkelrätt mot rampen: \(N=F_{g\perp}+F_\perp\)', r'$$N=92{,}3+17{,}1\ \mathrm N\approx 109\ \mathrm N')], '110 N.'),
     '<p>Dela upp både tyngdkraften och den horisontella kraften i komposanter vinkelrätt mot rampen.</p>', PL,
     svar=(10 * G * math.cos(math.radians(20)) + 50 * math.sin(math.radians(20)), 'N', 2))
kort('4.1366', 'normalkraft', VILA, 'person som drar i ett rep fäst i en låda', 3,
     p('Lina har massan 55 kg och står på en våg som visar kraft i newton. Hon drar rakt nedåt i ett rep med kraften 120 N. Repet går över en trissa i taket och är fäst i en låda med massan 20 kg som står kvar på golvet.') +
     fig_rep_trissa_person().svg('Lina står på en våg och drar nedåt i ett rep. Repet går upp över en trissa i taket och ned till en låda på golvet.') +
     p('a) Vad visar vågen?') + p('b) Hur stor är normalkraften från golvet på lådan?'),
     facit([gs(r'm_{\text{Lina}}=55\ \mathrm{kg},\quad m_{\text{låda}}=20\ \mathrm{kg}', r'S=120\ \mathrm N\ \text{i repet}', r'\text{Sökt: vågens utslag och normalkraften på lådan}'),
            (T3, 'Lina drar repet nedåt med 120 N, så repet drar Lina uppåt med 120 N. Repet drar också lådan uppåt med 120 N.'),
            (N1 + r' för Lina: \(N+S=F_g\)', r'$$N=55\cdot9{,}82-120\ \mathrm N\approx 420\ \mathrm N'),
            (N1 + r' för lådan: \(N_{\text{låda}}+S=F_{g,\text{låda}}\)', r'$$N_{\text{låda}}=20\cdot9{,}82-120\ \mathrm N\approx 76\ \mathrm N')],
           'a) 420 N. b) 76 N.'),
     '<p>Repet drar uppåt både i Lina och i lådan.</p>', PL,
     delar=[(55 * G - 120, 'N', 2, 'a) Vågen'), (20 * G - 120, 'N', 2, 'b) Lådan')])


# ======================== inläggning ========================
OMR = ('newton3', 'normalkraft')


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
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in OMR},
          'nivå:', {o: [sum(1 for u in NY if u['omr'] == o and u['traningsniva'] == t) for t in (1, 2, 3)] for o in OMR})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_N3_NORMALKRAFT_2026-12-06.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
