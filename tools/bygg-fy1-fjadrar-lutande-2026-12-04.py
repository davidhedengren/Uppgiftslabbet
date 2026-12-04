"""Fy1 kapitel 4: nya varierade kort i fjädrar och lutande plan (2026-12-04, omgång 3).

Användaren 2026-12-04: ”fortsätt”. Före omgången hade fjadrar 20/41/17 kort på nivå 1/2/3 och lutande_plan bara 11 på
nivå 1. Facit följer agent/FACITMALL.md; i lutande plan står svarsraden med tre värdesiffror eftersom
fysik1-lutande-plan jämför den med det oavrundade svaret. Hjälpfunktionerna kommer från
bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_FJADRAR_LUTANDE_2026-12-04.md.
python tools/bygg-fy1-fjadrar-lutande-2026-12-04.py [--skriv]"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
kort, facit, A, svg, mark, lada, pil, etikett = NV.kort, NV.facit, NV.A, NV.svg, NV.mark, NV.lada, NV.pil, NV.etikett
G = 9.82
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']
sin = lambda d: math.sin(math.radians(d))  # noqa: E731
cos = lambda d: math.cos(math.radians(d))  # noqa: E731
HK = ('Hookes lag och fjäderkonstant', 'fjadrar__hookes_lag_och_fjaderkonstant')
DI = ('Fjäderdiagram, mätdata och kalibrering', 'fjadrar__fjaderdiagram_matdata_och_kalibrering')
SP = ('Fjädrar i serie och parallellt', 'fjadrar__fjadrar_i_serie_och_parallellt')
KR = ('Krafter på lutande plan', 'lutande_plan__krafter_pa_lutande_plan')
GL = ('Glidning på lutande plan', 'lutande_plan__glidning_pa_lutande_plan')
VF = ('Vilofriktion och friktionsgräns på lutande plan', 'lutande_plan__vilofriktion_och_friktionsgrans_pa_lutande_plan')
HOOKE = 'Hookes lag: \\(F=kx\\)'
PAR = 'Tyngdkraftens komposant längs planet: \\(F_{\\parallel}=mg\\sin\\alpha\\)'
VIN = 'Normalkraft på planet: \\(F_N=mg\\cos\\alpha\\)'
N2L = 'Newtons andra lag: \\(F_{\\text{res}}=ma\\)'


def fig_fx():
    """F-x-diagram: rät linje genom origo och (0,12 m; 4,2 N)."""
    x0, y0, bx, hy = 60, 210, 300, 180  # 0–0,16 m och 0–6 N
    inre = ''
    for i in range(9):
        x = x0 + i * bx / 8
        inre += f'<line x1="{x:.1f}" y1="{y0 - hy}" x2="{x:.1f}" y2="{y0}" stroke="#A29EA8" stroke-width="1.2"/>'
        if i % 2 == 0:
            inre += f'<text x="{x:.1f}" y="{y0 + 18}" font-family="Arial,sans-serif" font-size="12" text-anchor="middle" fill="#203746">{("%.2f" % (i * 0.02)).replace(".", ",")}</text>'
    for j in range(7):
        y = y0 - j * hy / 6
        inre += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + bx}" y2="{y:.1f}" stroke="#A29EA8" stroke-width="1.2"/>'
        inre += f'<text x="{x0 - 8}" y="{y + 4:.1f}" font-family="Arial,sans-serif" font-size="12" text-anchor="end" fill="#203746">{j}</text>'
    inre += f'<line x1="{x0}" y1="{y0}" x2="{x0 + bx + 10}" y2="{y0}" stroke="#203746" stroke-width="1.6"/>'
    inre += f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - hy - 10}" stroke="#203746" stroke-width="1.6"/>'
    xe, ye = x0 + bx, y0 - 0.16 * 25 / 6 * hy
    inre += f'<line x1="{x0}" y1="{y0}" x2="{xe:.1f}" y2="{ye:.1f}" stroke="#b13b19" stroke-width="2.4"/>'
    inre += '<text x="20" y="22" font-family="Arial,sans-serif" font-size="13" fill="#203746">F (N)</text>'
    inre += f'<text x="{x0 + bx + 14}" y="{y0 + 4}" font-family="Arial,sans-serif" font-size="13" fill="#203746">x (m)</text>'
    return svg(440, 240, inre, 'Diagram över fjäderkraften F i newton som funktion av förlängningen x i meter. Linjen går genom origo och punkten (0,16; 4,0).')


def fig_ramp(vinkel, massa, alt, b=420, h=190):
    """Ett lutande plan med en låda och vinkeln utmärkt."""
    xa, ya = 40, h - 30
    lang = b - 90
    xb, yb = xa + lang * cos(vinkel), ya - lang * sin(vinkel)
    inre = f'<polygon points="{xa},{ya} {xb:.1f},{ya} {xb:.1f},{yb:.1f}" fill="#eef3f7" stroke="#203746" stroke-width="1.6"/>'
    mx, my = xa + 0.55 * lang * cos(vinkel), ya - 0.55 * lang * sin(vinkel)
    w, hh = 64, 40
    inre += (f'<g transform="translate({mx:.1f},{my:.1f}) rotate({-vinkel})"><rect x="{-w / 2}" y="{-hh}" width="{w}" height="{hh}" rx="3" '
             f'fill="#5b9bd5" stroke="#203746" stroke-width="1.6"/></g>')
    cx, cy = mx - (hh / 2) * sin(vinkel), my - (hh / 2) * cos(vinkel)
    inre += etikett(cx, cy + 5, massa, stl=12)
    r = 50
    inre += f'<path d="M{xa + r},{ya} Q{xa + r + 2},{ya - r * sin(vinkel) / 2:.1f} {xa + r * cos(vinkel):.1f},{ya - r * sin(vinkel):.1f}" fill="none" stroke="#203746" stroke-width="1.4"/>'
    inre += etikett(xa + r + 24, ya - 6, f'{vinkel}°', stl=12)
    return svg(b, h, inre, alt)


def fig_fjader_vikt():
    inre = '<rect x="110" y="8" width="140" height="10" fill="#8a96a3"/>'
    pts = ['180,18', '180,30']
    for i in range(10):
        pts.append(f'{165 if i % 2 == 0 else 195},{36 + i * 9}')
    pts += ['180,126', '180,138']
    inre += f'<polyline points="{" ".join(pts)}" fill="none" stroke="#203746" stroke-width="2"/>'
    inre += '<rect x="158" y="138" width="44" height="36" rx="4" fill="#8a96a3" stroke="#203746" stroke-width="1.6"/>'
    inre += etikett(180, 161, '0,35 kg', stl=11)
    inre += etikett(262, 80, 'k = 42 N/m', stl=13, anchor='start')
    return svg(400, 190, inre, 'En vikt med massan 0,35 kg hänger i en fjäder med fjäderkonstanten 42 N/m.')


# ======================== Fjädrar ========================
kort('4.1160', 'fjadrar', *HK, 'fjäder i en studsmatta', 1,
     '<p>En av fjädrarna i en studsmatta har fjäderkonstanten 3 200 N/m. Hur stor kraft drar fjädern med när den är utdragen 6,0 cm?</p>',
     facit([(HOOKE, '$$F=3\\,200\\cdot0{,}060=192\\ \\mathrm N')], 'Ungefär 190 N.'),
     '<p>Gör om centimeter till meter innan du sätter in i Hookes lag.</p>', P, svar=(192, 'N', 2))
kort('4.1161', 'fjadrar', *HK, 'fjädern i en kulspetspenna', 1,
     '<p>Fjädern i en kulspetspenna trycks ihop 4,0 mm av kraften 1,2 N. Hur stor är fjäderkonstanten?</p>',
     facit([(HOOKE + ', lös ut \\(k\\)', '$$k=\\frac{1{,}2}{0{,}0040}=300\\ \\mathrm{N/m}')], '300 N/m.'),
     '<p>4,0 mm är 0,0040 m.</p>', P, svar=(300, 'N/m', 2))
kort('4.1162', 'fjadrar', *HK, 'fjädern i en dörrstängare', 1,
     '<p>En dörrstängare har en fjäder med fjäderkonstanten 850 N/m. Hur mycket sträcks fjädern när den drar med kraften 47 N?</p>',
     facit([(HOOKE + ', lös ut \\(x\\)', '$$x=\\frac{47}{850}\\approx0{,}055\\ \\mathrm m')], 'Ungefär 5,5 cm.'),
     '<p>Lös ut förlängningen ur Hookes lag.</p>', P, svar=(47 / 850 * 100, 'cm', 2))
kort('4.1163', 'fjadrar', *HK, 'tredubbel kraft på en fjäder', 1,
     '<p>Kraften som drar i en fjäder tredubblas. Vad händer med fjäderns förlängning, om fjädern inte töjs för mycket?</p>',
     facit([(HOOKE, 'Förlängningen är proportionell mot kraften, så den tredubblas också.')], 'Förlängningen tredubblas.'),
     '<p>Hookes lag säger att kraft och förlängning är proportionella.</p>', B,
     alt=[A('Förlängningen tredubblas', True, 'Rätt.'),
          A('Förlängningen är densamma', False, 'Större kraft ger större förlängning.'),
          A('Förlängningen blir nio gånger så stor', False, 'Förlängningen är proportionell mot kraften, inte mot kraften i kvadrat.'),
          A('Fjäderkonstanten tredubblas', False, 'Fjäderkonstanten är en egenskap hos fjädern och ändras inte.')])
kort('4.1164', 'fjadrar', *HK, 'vilken fjäder sträcks mest', 1,
     '<p>Fjäder A har fjäderkonstanten 200 N/m och fjäder B har 500 N/m. Båda dras med samma kraft. Vad gäller för förlängningarna?</p>',
     facit([(HOOKE + ', lös ut \\(x=\\dfrac{F}{k}\\)', 'Med samma kraft blir förlängningen större för den mjukare fjädern, alltså den med mindre \\(k\\).'),
            ('Jämför', '$$\\frac{x_A}{x_B}=\\frac{500}{200}=2{,}5')], 'A sträcks 2,5 gånger så mycket som B.'),
     '<p>Vilken av fjädrarna är mjukast?</p>', B,
     alt=[A('B sträcks 2,5 gånger så mycket som A', False, 'B är styvare och sträcks mindre.'),
          A('A sträcks 2,5 gånger så mycket som B', True, 'Rätt.'),
          A('Båda sträcks lika mycket', False, 'Förlängningen beror på fjäderkonstanten.'),
          A('A sträcks 300 gånger så mycket som B', False, 'Jämför med en kvot, inte med en skillnad.')])
kort('4.1165', 'fjadrar', *HK, 'kraft ur förlängning i centimeter', 1,
     '<p>En mjuk fjäder har fjäderkonstanten 25 N/m och dras ut 18 cm. Hur stor är fjäderkraften?</p>',
     facit([(HOOKE, '$$F=25\\cdot0{,}18=4{,}5\\ \\mathrm N')], '4,5 N.'),
     '<p>18 cm är 0,18 m.</p>', P, svar=(4.5, 'N', 2))
kort('4.1166', 'fjadrar', *HK, 'vad en kraftmätare visar', 1,
     '<p>Fjädern i en kraftmätare har fjäderkonstanten 120 N/m. Vad visar kraftmätaren när fjädern är utdragen 8,5 cm?</p>',
     facit([(HOOKE, '$$F=120\\cdot0{,}085\\approx10{,}2\\ \\mathrm N')], 'Ungefär 10 N.'),
     '<p>Kraftmätaren visar fjäderkraften.</p>', P, svar=(10.2, 'N', 2))
kort('4.1167', 'fjadrar', *HK, 'fjäderkonstant ur två längder', 2,
     '<p>En fjäder är 12,0 cm lång utan last. När en vikt som drar med 2,4 N hänger i fjädern är den 18,0 cm lång. Hur stor är fjäderkonstanten?</p>',
     facit([('Förlängningen är skillnaden i längd', '$$x=18{,}0-12{,}0=6{,}0\\ \\mathrm{cm}=0{,}060\\ \\mathrm m'),
            (HOOKE + ', lös ut \\(k\\)', '$$k=\\frac{2{,}4}{0{,}060}=40\\ \\mathrm{N/m}')], '40 N/m.'),
     '<p>Det är förlängningen, inte hela längden, som ska in i Hookes lag.</p>', P, svar=(40, 'N/m', 2))
kort('4.1168', 'fjadrar', *HK, 'förlängning av en hängande vikt', 2,
     '<p>En vikt hänger stilla i en fjäder.</p>' + fig_fjader_vikt() + '<p>Hur mycket är fjädern förlängd?</p>',
     facit([('Fjäderkraften bär tyngden: \\(kx=mg\\)', '$$F=0{,}35\\cdot9{,}82\\approx3{,}44\\ \\mathrm N'),
            (HOOKE + ', lös ut \\(x\\)', '$$x=\\frac{3{,}44}{42}\\approx0{,}082\\ \\mathrm m')], 'Ungefär 8,2 cm.'),
     '<p>Vikten hänger stilla. Hur stor är fjäderkraften då?</p>', P, svar=(0.35 * G / 42 * 100, 'cm', 2))
kort('4.1169', 'fjadrar', *HK, 'massan av en påse i en fjäder', 2,
     '<p>En påse hänger stilla i en fjäder med fjäderkonstanten 65 N/m. Fjädern är förlängd 9,0 cm. Vilken massa har påsen?</p>',
     facit([(HOOKE, '$$F=65\\cdot0{,}090=5{,}85\\ \\mathrm N'),
            ('Fjäderkraften bär tyngden: \\(mg=kx\\)', '$$m=\\frac{5{,}85}{9{,}82}\\approx0{,}60\\ \\mathrm{kg}')], '0,60 kg.'),
     '<p>Räkna först ut fjäderkraften.</p>', P, svar=(65 * 0.09 / G, 'kg', 2))
kort('4.1170', 'fjadrar', *DI, 'fjäderkonstant ur ett F-x-diagram', 2,
     '<p>Diagrammet visar fjäderkraften som funktion av förlängningen för en fjäder.</p>' + fig_fx()
     + '<p>Hur stor är fjäderkonstanten?</p>',
     facit([('Fjäderkonstanten är lutningen: \\(k=\\dfrac{\\Delta F}{\\Delta x}\\)', 'Läs av en tydlig punkt på linjen, till exempel (0,16 m; 4,0 N).'),
            ('Sätt in', '$$k=\\frac{4{,}0}{0{,}16}=25\\ \\mathrm{N/m}')], '25 N/m.'),
     '<p>Välj en punkt där linjen går genom ett rutnätshörn.</p>', P, svar=(25, 'N/m', 2))
kort('4.1171', 'fjadrar', *HK, 'låda ovanpå en stående fjäder', 2,
     '<p>En kraftig fjäder med fjäderkonstanten 1 800 N/m står vertikalt på golvet. Du ställer en låda med massan 4,5 kg ovanpå den. Hur mycket trycks fjädern ihop?</p>',
     facit([('Fjäderkraften bär lådan: \\(kx=mg\\)', '$$x=\\frac{4{,}5\\cdot9{,}82}{1\\,800}\\approx0{,}025\\ \\mathrm m')], 'Ungefär 2,5 cm.'),
     '<p>Hur stor kraft måste fjädern ge uppåt?</p>', P, svar=(4.5 * G / 1800 * 100, 'cm', 2))
kort('4.1172', 'fjadrar', *SP, 'två fjädrar efter varandra', 2,
     '<p>Två likadana fjädrar med fjäderkonstanten 80 N/m hängs efter varandra. I den nedre hänger en vikt som drar med 6,0 N. Hur mycket förlängs fjädrarna tillsammans?</p>',
     facit([('Båda fjädrarna drar med 6,0 N', 'Varje fjäder bär hela kraften.'),
            (HOOKE + ' för en fjäder', '$$x=\\frac{6{,}0}{80}=0{,}075\\ \\mathrm m'),
            ('Lägg ihop förlängningarna', '$$2\\cdot0{,}075=0{,}15\\ \\mathrm m')], '15 cm.'),
     '<p>Hur stor kraft påverkar den övre fjädern?</p>', P, svar=(15, 'cm', 2))
kort('4.1173', 'fjadrar', *SP, 'lampa i två fjädrar bredvid varandra', 2,
     '<p>En lampa med massan 1,6 kg hänger i två likadana fjädrar bredvid varandra. Varje fjäder har fjäderkonstanten 150 N/m. Hur mycket förlängs fjädrarna?</p>',
     facit([('Fjädrarna delar på tyngden', '$$F=\\frac{1{,}6\\cdot9{,}82}{2}\\approx7{,}86\\ \\mathrm N\\ \\text{per fjäder}'),
            (HOOKE + ', lös ut \\(x\\)', '$$x=\\frac{7{,}86}{150}\\approx0{,}052\\ \\mathrm m')], 'Ungefär 5,2 cm.'),
     '<p>Varje fjäder bär halva tyngden.</p>', P, svar=(1.6 * G / 300 * 100, 'cm', 2))
kort('4.1174', 'fjadrar', *HK, 'fjäderns längd med last', 2,
     '<p>En fjäder är 15 cm lång utan last och har fjäderkonstanten 30 N/m. Hur lång blir den när en vikt med massan 0,25 kg hänger stilla i den?</p>',
     facit([('Fjäderkraften bär tyngden: \\(kx=mg\\)', '$$x=\\frac{0{,}25\\cdot9{,}82}{30}\\approx0{,}082\\ \\mathrm m=8{,}2\\ \\mathrm{cm}'),
            ('Lägg förlängningen till längden utan last', '$$15+8{,}2\\approx23\\ \\mathrm{cm}')], 'Ungefär 23 cm.'),
     '<p>Räkna först ut förlängningen.</p>', P, svar=(15 + 0.25 * G / 30 * 100, 'cm', 2))
kort('4.1175', 'fjadrar', *DI, 'hemmagjord kraftmätare', 2,
     '<p>Alva bygger en kraftmätare. Fjädern förlängs 2,4 cm för varje newton. Hur långt ska det vara mellan strecken för 0 N och 5 N, och hur stor är fjäderkonstanten?</p>',
     facit([('Förlängningen för 5 N', '$$x=5\\cdot2{,}4=12\\ \\mathrm{cm}'),
            (HOOKE + ', lös ut \\(k\\)', '$$k=\\frac{1}{0{,}024}\\approx42\\ \\mathrm{N/m}')], '12 cm och ungefär 42 N/m.'),
     '<p>1 N ger 2,4 cm. Vad ger 5 N? Hur många newton behövs för 1 m?</p>', P,
     delar=[(12, 'cm', 2, 'Avstånd'), (1 / 0.024, 'N/m', 2, 'Fjäderkonstant')])
kort('4.1176', 'fjadrar', *SP, 'bilens fjädrar sjunker ihop', 3,
     '<p>En bil står på fyra likadana fjädrar. När fyra personer med den totala massan 300 kg sätter sig i bilen sjunker den 3,0 cm. Anta att tyngden fördelas lika på fjädrarna. Hur stor är fjäderkonstanten för en fjäder?</p>',
     facit([('Den extra kraften per fjäder', '$$F=\\frac{300\\cdot9{,}82}{4}\\approx737\\ \\mathrm N'),
            (HOOKE + ', lös ut \\(k\\)', '$$k=\\frac{737}{0{,}030}\\approx2{,}5\\cdot10^4\\ \\mathrm{N/m}')], '\\(2{,}5\\cdot10^{4}\\) N/m.'),
     '<p>Det är bara personernas tyngd som ger den extra hoptryckningen.</p>', PL, svar=(300 * G / 4 / 0.03, 'N/m', 2))
kort('4.1177', 'fjadrar', *HK, 'fjädervåg på månen', 3,
     '<p>När en sten hänger i en fjädervåg på jorden förlängs fjädern 4,8 cm. Hur mycket förlängs samma fjäder av stenen på månen?</p>',
     facit([(HOOKE + ' med \\(F=mg\\)', 'Förlängningen är proportionell mot tyngden, och massan är densamma.'),
            ('Skala med tyngdaccelerationen', '$$x_M=4{,}8\\cdot\\frac{1{,}62}{9{,}82}\\approx0{,}79\\ \\mathrm{cm}')], '0,79 cm.'),
     '<p>Hur många gånger mindre är tyngden på månen?</p>', PL, svar=(4.8 * 1.62 / G, 'cm', 2), kg='Tyngdaccelerationen på månen är 1,62 m/s².')
kort('4.1178', 'fjadrar', *HK, 'fjäder i en accelererande hiss', 3,
     '<p>En vikt med massan 0,50 kg hänger i en fjäder i taket på en hiss. Fjäderkonstanten är 50 N/m. Hur mycket är fjädern förlängd när hissen accelererar uppåt med 2,0 m/s²?</p>',
     facit([('Newtons andra lag, uppåt positivt: \\(kx-mg=ma\\)', '$$kx=0{,}50\\cdot(9{,}82+2{,}0)=5{,}91\\ \\mathrm N'),
            (HOOKE + ', lös ut \\(x\\)', '$$x=\\frac{5{,}91}{50}\\approx0{,}12\\ \\mathrm m')], 'Ungefär 12 cm.'),
     '<p>Fjädern måste både bära vikten och accelerera den uppåt.</p>', PL, svar=(0.5 * (G + 2.0) / 50 * 100, 'cm', 2))
kort('4.1179', 'fjadrar', *SP, 'två olika fjädrar efter varandra', 3,
     '<p>En fjäder med fjäderkonstanten 60 N/m och en med 40 N/m hängs efter varandra. Vilken fjäderkonstant har de tillsammans?</p>',
     facit([('Samma kraft \\(F\\) i båda fjädrarna', '$$x=\\frac{F}{60}+\\frac{F}{40}'),
            ('Fjäderkonstanten för båda: \\(k=\\dfrac{F}{x}\\)', '$$k=\\frac{1}{\\frac{1}{60}+\\frac{1}{40}}=24\\ \\mathrm{N/m}')], '24 N/m.'),
     '<p>Tänk dig en kraft \\(F\\). Hur mycket förlängs varje fjäder?</p>', PL, svar=(24, 'N/m', 2))
kort('4.1180', 'fjadrar', *HK, 'pulka som dras med en fjäder', 3,
     '<p>En pulka med massan 6,0 kg dras över friktionsfri is med en fjäder som har fjäderkonstanten 250 N/m. Pulkan accelererar med 1,5 m/s². Hur mycket är fjädern utdragen?</p>',
     facit([(N2L, '$$F=6{,}0\\cdot1{,}5=9{,}0\\ \\mathrm N'),
            (HOOKE + ', lös ut \\(x\\)', '$$x=\\frac{9{,}0}{250}=0{,}036\\ \\mathrm m')], '3,6 cm.'),
     '<p>Fjäderkraften är den enda kraften i rörelseriktningen.</p>', PL, svar=(3.6, 'cm', 2))

# ======================== Lutande plan ========================
kort('4.1190', 'lutande_plan', *KR, 'barnvagn på en ramp', 1,
     '<p>En barnvagn med massan 14 kg står på en ramp som lutar 8,0°.</p>'
     + fig_ramp(8, '14 kg', 'En barnvagn med massan 14 kg på en ramp som lutar 8,0°.')
     + '<p>Hur stor är tyngdkraftens komposant längs rampen?</p>',
     facit([(PAR, '$$F_{\\parallel}=14\\cdot9{,}82\\cdot\\sin8{,}0^\\circ\\approx19{,}1\\ \\mathrm N')], '19,1 N.'),
     '<p>Längs planet används sinus av lutningsvinkeln.</p>', P, svar=(14 * G * sin(8), 'N', 3))
kort('4.1191', 'lutande_plan', *KR, 'resväska på ett lutande rullband', 1,
     '<p>En resväska med massan 20 kg ligger på ett rullband som lutar 12°. Hur stor är normalkraften från rullbandet?</p>',
     facit([(VIN, '$$F_N=20\\cdot9{,}82\\cdot\\cos12^\\circ\\approx192\\ \\mathrm N')], '192 N.'),
     '<p>Normalkraften tar ut tyngdkraftens komposant vinkelrätt mot bandet.</p>', P, svar=(20 * G * cos(12), 'N', 3))
kort('4.1192', 'lutande_plan', *GL, 'kälke på en isig backe', 1,
     '<p>En kälke glider nedför en isig backe som lutar 18°. Friktionen är försumbar. Hur stor är accelerationen?</p>',
     facit([('Acceleration utan friktion: \\(a=g\\sin\\alpha\\)', '$$a=9{,}82\\cdot\\sin18^\\circ\\approx3{,}03\\ \\mathrm{m/s^2}')], '3,03 m/s².'),
     '<p>Massan behövs inte. Varför?</p>', P, svar=(G * sin(18), 'm/s²', 3))
kort('4.1193', 'lutande_plan', *KR, 'normalkraftens riktning på ett lutande plan', 1,
     '<p>En låda står på ett lutande plan. Åt vilket håll är normalkraften från planet riktad?</p>',
     facit([('Normalkraften är vinkelrät mot ytan', 'Planet trycker ut från sin yta, alltså vinkelrätt mot planet.')], 'Vinkelrätt ut från planet.'),
     '<p>”Normal” betyder vinkelrät.</p>', B,
     alt=[A('Rakt uppåt', False, 'Det gäller bara på ett horisontellt underlag.'),
          A('Längs planet, uppåt', False, 'Det är friktionens riktning när lådan står still.'),
          A('Vinkelrätt ut från planet', True, 'Rätt.'),
          A('Rakt nedåt', False, 'Det är tyngdkraftens riktning.')])
kort('4.1194', 'lutande_plan', *VF, 'vad som håller lådan kvar', 1,
     '<p>En låda står stilla på ett lutande plan. Vilken kraft hindrar den från att glida nedför?</p>',
     facit([('Kraftjämvikt längs planet', 'Tyngdkraftens komposant drar lådan nedför. Vilofriktionen från planet är lika stor och riktad uppför.')],
           'Vilofriktionen från planet.'),
     '<p>Vilken kraft verkar längs planet, riktad uppför?</p>', B,
     alt=[A('Normalkraften', False, 'Normalkraften är vinkelrät mot planet och kan inte hålla emot längs planet.'),
          A('Vilofriktionen från planet', True, 'Rätt.'),
          A('Tyngdkraften', False, 'Tyngdkraften har en komposant som drar lådan nedför.'),
          A('Ingen kraft behövs', False, 'Utan friktion skulle lådan glida nedför.')])
kort('4.1195', 'lutande_plan', *GL, 'skateboard på en ramp', 1,
     '<p>En skateboard rullar nedför en ramp som lutar 6,0°. Rull- och luftmotståndet är försumbart. Hur stor är accelerationen?</p>',
     facit([('Acceleration utan friktion: \\(a=g\\sin\\alpha\\)', '$$a=9{,}82\\cdot\\sin6{,}0^\\circ\\approx1{,}03\\ \\mathrm{m/s^2}')], '1,03 m/s².'),
     '<p>Bara tyngdkraftens komposant längs rampen accelererar skateboarden.</p>', P, svar=(G * sin(6), 'm/s²', 3))
kort('4.1196', 'lutande_plan', *KR, 'hålla en låda på en friktionsfri ramp', 1,
     '<p>Hur stor kraft längs rampen behövs för att hålla en låda med massan 35 kg stilla på en friktionsfri ramp som lutar 20°?</p>',
     facit([(PAR, '$$F_{\\parallel}=35\\cdot9{,}82\\cdot\\sin20^\\circ\\approx118\\ \\mathrm N'),
            ('Kraftjämvikt längs rampen', 'Din kraft ska vara lika stor som komposanten, riktad uppför.')], '118 N.'),
     '<p>Du ska ta ut tyngdkraftens komposant längs rampen.</p>', P, svar=(35 * G * sin(20), 'N', 3))
kort('4.1197', 'lutande_plan', *KR, 'rampens lutning ur längd och höjd', 1,
     '<p>En ramp är 4,0 m lång. Dess övre ände ligger 1,2 m högre än den undre. Hur stor är lutningsvinkeln?</p>',
     facit([('Rampen är hypotenusan: \\(\\sin\\alpha=\\dfrac{h}{L}\\)', '$$\\sin\\alpha=\\frac{1{,}2}{4{,}0}=0{,}30\\quad\\Rightarrow\\quad\\alpha\\approx17{,}5^\\circ')], '17,5°.'),
     '<p>Rita en rätvinklig triangel med rampen som hypotenusa.</p>', P, svar=(math.degrees(math.asin(0.3)), '°', 3))
kort('4.1198', 'lutande_plan', *KR, 'cyklist som står still i en uppförsbacke', 1,
     '<p>En cyklist och cykeln har massan 85 kg tillsammans och står stilla i en uppförsbacke som lutar 5,0°. Hur stor är tyngdkraftens komposant nedför backen?</p>',
     facit([(PAR, '$$F_{\\parallel}=85\\cdot9{,}82\\cdot\\sin5{,}0^\\circ\\approx72{,}7\\ \\mathrm N')], '72,7 N.'),
     '<p>Vilken del av tyngdkraften är riktad längs backen?</p>', P, svar=(85 * G * sin(5), 'N', 3))
kort('4.1199', 'lutande_plan', *KR, 'massa ur komposanten längs planet', 2,
     '<p>Tyngdkraftens komposant längs ett plan som lutar 25° är 30 N för en låda. Vilken massa har lådan?</p>',
     facit([(PAR + ', lös ut \\(m\\)', '$$m=\\frac{30}{9{,}82\\cdot\\sin25^\\circ}\\approx7{,}23\\ \\mathrm{kg}')], '7,23 kg.'),
     '<p>Skriv komposanten som en formel och lös ut massan.</p>', P, svar=(30 / (G * sin(25)), 'kg', 3))
kort('4.1200', 'lutande_plan', *VF, 'telefon som börjar glida på en bok', 2,
     '<p>En mobiltelefon ligger på en bok. Du lutar boken långsamt, och telefonen börjar glida när lutningen är 21°. Hur stort är vilofriktionstalet?</p>',
     facit([('Precis vid glidgränsen: \\(mg\\sin\\alpha=\\mu mg\\cos\\alpha\\)', '$$\\mu=\\tan\\alpha=\\tan21^\\circ\\approx0{,}384')], '0,384.'),
     '<p>Vid glidgränsen är den största vilofriktionen lika stor som komposanten längs planet.</p>', P, svar=(math.tan(math.radians(21)), None, 3))
kort('4.1201', 'lutande_plan', *GL, 'pulka i en backe med friktion', 2,
     '<p>En pulka glider nedför en backe som lutar 12°. Friktionstalet mellan pulkan och snön är 0,080. Hur stor är pulkans acceleration?</p>',
     facit([(N2L + ' längs backen: \\(mg\\sin\\alpha-\\mu mg\\cos\\alpha=ma\\)', '$$a=9{,}82\\cdot(\\sin12^\\circ-0{,}080\\cos12^\\circ)\\approx1{,}27\\ \\mathrm{m/s^2}')],
           '1,27 m/s².'),
     '<p>Massan finns i alla termer och tar ut sig.</p>', P, svar=(G * (sin(12) - 0.08 * cos(12)), 'm/s²', 3))
kort('4.1202', 'lutande_plan', *GL, 'snowboardåkare med konstant fart', 2,
     '<p>En snowboardåkare med massan 68 kg åker nedför en backe som lutar 9,0° med konstant fart. Hur stor är den bromsande kraften från friktion och luftmotstånd tillsammans?</p>',
     facit([('Konstant fart ger kraftjämvikt längs backen', 'De bromsande krafterna är lika stora som tyngdkraftens komposant längs backen.'),
            (PAR, '$$F=68\\cdot9{,}82\\cdot\\sin9{,}0^\\circ\\approx104\\ \\mathrm N')], '104 N.'),
     '<p>Vad säger Newtons första lag när farten är konstant?</p>', P, svar=(68 * G * sin(9), 'N', 3))
kort('4.1203', 'lutande_plan', *GL, 'låda som skjuts uppför en ramp', 2,
     '<p>Du skjuter en låda med massan 25 kg uppför en ramp som lutar 15°. Lådan rör sig med konstant fart och friktionstalet är 0,30. Hur stor kraft parallell med rampen skjuter du med?</p>',
     facit([(PAR, '$$F_{\\parallel}=25\\cdot9{,}82\\cdot\\sin15^\\circ\\approx63{,}5\\ \\mathrm N'),
            ('Friktionskraft: \\(F_f=\\mu mg\\cos\\alpha\\)', '$$F_f=0{,}30\\cdot25\\cdot9{,}82\\cdot\\cos15^\\circ\\approx71{,}1\\ \\mathrm N'),
            ('Kraftjämvikt längs rampen', '$$F=63{,}5+71{,}1\\approx135\\ \\mathrm N')], '135 N.'),
     '<p>Både komposanten och friktionen är riktade nedför rampen.</p>', P, svar=(25 * G * (sin(15) + 0.3 * cos(15)), 'N', 3))
kort('4.1204', 'lutande_plan', *VF, 'parkerad bil i en backe', 2,
     '<p>En bil med massan 1 400 kg står parkerad i en backe som lutar 7,0°. Hur stor friktionskraft verkar från vägen på bilen?</p>',
     facit([('Kraftjämvikt längs backen', 'Vilofriktionen är lika stor som tyngdkraftens komposant längs backen.'),
            (PAR, '$$F_f=1\\,400\\cdot9{,}82\\cdot\\sin7{,}0^\\circ\\approx1\\,675\\ \\mathrm N')], '1 680 N.'),
     '<p>Bilen står still. Vilken kraft tar ut komposanten längs backen?</p>', P, svar=(1400 * G * sin(7), 'N', 3))
kort('4.1205', 'lutande_plan', *VF, 'glider lådan eller inte', 2,
     '<p>En låda med massan 10 kg ligger på ett plan som lutar 25°. Vilofriktionstalet är 0,50. Börjar lådan glida?</p>',
     facit([(PAR, '$$F_{\\parallel}=10\\cdot9{,}82\\cdot\\sin25^\\circ\\approx41{,}5\\ \\mathrm N'),
            ('Största vilofriktion: \\(F_f=\\mu mg\\cos\\alpha\\)', '$$F_f=0{,}50\\cdot10\\cdot9{,}82\\cdot\\cos25^\\circ\\approx44{,}5\\ \\mathrm N'),
            ('Jämför', 'Friktionen kan bli större än komposanten, så lådan ligger kvar.')], 'Nej, lådan ligger kvar.'),
     '<p>Jämför komposanten längs planet med den största vilofriktionen.</p>', ['procedur', 'begrepp'],
     alt=[A('Ja, eftersom planet lutar', False, 'Det räcker inte att planet lutar. Friktionen kan hålla emot.'),
          A('Nej, den största vilofriktionen är större än komposanten längs planet', True, 'Rätt. 44,5 N mot 41,5 N.'),
          A('Ja, eftersom komposanten längs planet är större än friktionen', False, 'Räkna om: komposanten är 41,5 N och friktionen kan bli 44,5 N.'),
          A('Det går inte att avgöra utan lådans storlek', False, 'Storleken behövs inte. Massa, vinkel och friktionstal räcker.')])
kort('4.1206', 'lutande_plan', *GL, 'leksaksbil som rullar nedför en ramp', 2,
     '<p>En leksaksbil släpps från vila och rullar 2,5 m nedför en ramp som lutar 10°. Friktionen är försumbar. Vilken fart har bilen i slutet av rampen?</p>',
     facit([('Acceleration utan friktion: \\(a=g\\sin\\alpha\\)', '$$a=9{,}82\\cdot\\sin10^\\circ\\approx1{,}71\\ \\mathrm{m/s^2}'),
            ('Tidlösa formeln: \\(v^2=v_0^2+2as\\)', '$$v=\\sqrt{2\\cdot1{,}71\\cdot2{,}5}\\approx2{,}92\\ \\mathrm{m/s}')], '2,92 m/s.'),
     '<p>Räkna ut accelerationen och använd sedan en formel utan tid.</p>', P, svar=(math.sqrt(2 * G * sin(10) * 2.5), 'm/s', 3))
kort('4.1207', 'lutande_plan', *GL, 'hur långt en kloss glider uppför', 3,
     '<p>En kloss skjuts uppför ett plan som lutar 20° och lämnar handen med farten 4,0 m/s. Friktionstalet är 0,25. Hur långt uppför planet glider klossen?</p>',
     facit([('Både komposanten och friktionen bromsar: \\(a=g(\\sin\\alpha+\\mu\\cos\\alpha)\\)', '$$a=9{,}82\\cdot(\\sin20^\\circ+0{,}25\\cos20^\\circ)\\approx5{,}67\\ \\mathrm{m/s^2}'),
            ('Tidlösa formeln: \\(v^2=v_0^2+2as\\)', '$$s=\\frac{4{,}0^2}{2\\cdot5{,}67}\\approx1{,}41\\ \\mathrm m')], '1,41 m.'),
     '<p>På väg uppför är friktionen riktad nedför, samma håll som komposanten.</p>', PL, svar=(16 / (2 * G * (sin(20) + 0.25 * cos(20))), 'm', 3))
kort('4.1208', 'lutande_plan', *GL, 'tid för en låda att glida ned', 3,
     '<p>En låda släpps från vila överst på ett 3,0 m långt plan som lutar 30°. Friktionstalet är 0,20. Hur lång tid tar det för lådan att nå botten?</p>',
     facit([(N2L + ' längs planet: \\(a=g(\\sin\\alpha-\\mu\\cos\\alpha)\\)', '$$a=9{,}82\\cdot(\\sin30^\\circ-0{,}20\\cos30^\\circ)\\approx3{,}21\\ \\mathrm{m/s^2}'),
            ('Sträckformeln från vila: \\(s=\\dfrac{at^2}{2}\\)', '$$t=\\sqrt{\\frac{2\\cdot3{,}0}{3{,}21}}\\approx1{,}37\\ \\mathrm s')], '1,37 s.'),
     '<p>Räkna ut accelerationen först. Lådan startar från vila.</p>', PL, svar=(math.sqrt(6 / (G * (sin(30) - 0.2 * cos(30)))), 's', 3))
kort('4.1209', 'lutande_plan', *VF, 'brantaste rampen för en låda', 3,
     '<p>Vilofriktionstalet mellan en låda och en ramp är 0,45. Hur brant får rampen högst vara för att lådan ska stå kvar?</p>',
     facit([('Vid glidgränsen: \\(mg\\sin\\alpha=\\mu mg\\cos\\alpha\\)', '$$\\tan\\alpha=\\mu=0{,}45'),
            ('Lös ut vinkeln', '$$\\alpha=\\tan^{-1}0{,}45\\approx24{,}2^\\circ')], '24,2°.'),
     '<p>Vid den brantaste lutningen är vilofriktionen som störst.</p>', PL, svar=(math.degrees(math.atan(0.45)), '°', 3))
kort('4.1210', 'lutande_plan', *KR, 'bil som hålls med en vajer i en backe', 3,
     '<p>En bil med massan 1 100 kg och lossad handbroms hålls stilla i en backe som lutar 6,0°. En vajer parallell med backen håller bilen. Rullmotståndet hjälper till att hålla bilen med 150 N. Hur stor är kraften i vajern?</p>',
     facit([(PAR, '$$F_{\\parallel}=1\\,100\\cdot9{,}82\\cdot\\sin6{,}0^\\circ\\approx1\\,129\\ \\mathrm N'),
            ('Kraftjämvikt längs backen: \\(S+F_r=F_{\\parallel}\\)', '$$S=1\\,129-150\\approx979\\ \\mathrm N')], '979 N.'),
     '<p>Både vajern och rullmotståndet håller emot komposanten längs backen.</p>', PL, svar=(1100 * G * sin(6) - 150, 'N', 3))

NY = NV.NY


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
    for omr in ('fjadrar', 'lutande_plan'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        start = src.rindex('{', 0, m)
        _, slut = dec.raw_decode(src, start)
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('fjadrar', 'lutande_plan')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_FJADRAR_LUTANDE_2026-12-04.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
