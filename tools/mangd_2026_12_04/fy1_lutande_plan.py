"""Fy1, lutande plan (lutande_plan). Nio uppgifter, sex på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 20 kort på nivå 1, men 13 av dem låg i ”Krafter på lutande plan”. ”Glidning på lutande plan” hade fyra och
”Vilofriktion och friktionsgräns på lutande plan” tre. Här får de två delmomenten fyra kort var: två barn i en rutschkana
(flerval), en skidåkare med friktion, en vagn som rullar uppför en ramp, en pulka med friktion, en mobil i ett lutande ställ,
en parkerad bil i en backe, en låda som börjar glida när rampen lutas och en flyttkartong på en lastramp. Ett kort om
normalkraften i en rutschkana hör till ”Krafter på lutande plan”.

Facit följer agent/FACITMALL.md och områdets beteckning \\(F_\\parallel=mg\\sin\\alpha\\). g = 9,82 m/s².
Alla figurer ritas med rätt lutningsvinkel.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text, vinkelbage
from .fy1_acceleration import pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'lutande_plan'
VARDESIFFROR = 2
NB = '\u00a0'
G = 9.82
GRA = '#4a5b6a'
GRON = '#2f7d4a'
GLID = 'Glidning på lutande plan'
KRAFT = 'Krafter på lutande plan'
VILO = 'Vilofriktion och friktionsgräns på lutande plan'
PAR = 'Tyngdkraftens komposant längs planet: \\(F_\\parallel=mg\\sin\\alpha\\)'
VINK = 'Tyngdkraftens komposant vinkelrätt mot planet: \\(F_\\perp=mg\\cos\\alpha\\)'
N2 = 'Newtons andra lag: \\(F_\\text{res}=ma\\)'


def sind(v):
    return math.sin(math.radians(v))


def cosd(v):
    return math.cos(math.radians(v))


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def ramp(vinkel, etikett, objekt=None, extra='', w=440, h=230, x0=40, x1=400, fyll='#eef4fc', vinkel_txt=None):
    """Ramp som stiger åt höger från (x0, y0). objekt(fot, riktning, normal) ritar föremålet på rampen."""
    y0 = h - 30
    langd = (x1 - x0) / cosd(vinkel)
    top = (x1, y0 - (x1 - x0) * math.tan(math.radians(vinkel)))
    # Etiketten står innanför planet där det är minst 20 px högt, så att den inte korsar lutningen.
    # Vid små vinklar får den inte plats där; då står den strax under basen, i bågens riktning.
    r = max(40, 20 / math.tan(math.radians(vinkel)) - 6)
    etikett_v = vinkel_txt or f'{vinkel:g}°'.replace('.', ',')
    ut = (f'<polygon points="{x0},{y0} {top[0]:.1f},{top[1]:.1f} {x1},{y0}" fill="{fyll}" stroke="{INK}" stroke-width="2"/>'
          + linje((x0, y0), (x1, y0), INK, 2) + linje((x0, y0), top, INK, 2))
    if r <= 0.36 * min(w, h):
        ut += vinkelbage((x0, y0), round(r), 0, vinkel) + text(x0 + r + 8, y0 - 5, etikett_v, 13, 'start', INK)
    else:
        ut += vinkelbage((x0, y0), 60, 0, vinkel) + text(x0 + 120, y0 + 14, etikett_v, 13, 'middle', INK)
    d = (cosd(vinkel), -sind(vinkel))
    n = (-sind(vinkel), -cosd(vinkel))
    if objekt:
        fot = (x0 + d[0] * langd * 0.55, y0 + d[1] * langd * 0.55)
        ut += objekt(fot, d, n)
    return svg(w, h, etikett, ut + extra)


def lada_pa(fot, d, n, b=56, hh=36, fyll='#c99a63', namn=None):
    p = [(fot[0] - d[0] * b / 2, fot[1] - d[1] * b / 2), (fot[0] + d[0] * b / 2, fot[1] + d[1] * b / 2)]
    p += [(p[1][0] + n[0] * hh, p[1][1] + n[1] * hh), (p[0][0] + n[0] * hh, p[0][1] + n[1] * hh)]
    ut = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{fyll}" stroke="{INK}" stroke-width="1.6"/>'
    if namn:
        c = (fot[0] + n[0] * hh / 2, fot[1] + n[1] * hh / 2 + 5)
        ut += text(c[0], c[1], namn, 12, 'middle', INK, True)
    return ut


def vagn_pa(fot, d, n):
    ut = lada_pa((fot[0] + n[0] * 8, fot[1] + n[1] * 8), d, n, 64, 26, '#7fa7cf')
    for k in (-20, 20):
        c = (fot[0] + d[0] * k + n[0] * 6, fot[1] + d[1] * k + n[1] * 6)
        ut += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="6" fill="{INK}"/>'
    return ut


def pil_langs(fot, d, n, upp, langd, farg, lyft=50, etik=None, sida=1):
    s = 1 if upp else -1
    a = (fot[0] + n[0] * lyft, fot[1] + n[1] * lyft)
    b = (a[0] + s * d[0] * langd, a[1] + s * d[1] * langd)
    ut = pil(a, b, farg, 2.2)
    if etik:
        m = ((a[0] + b[0]) / 2 + n[0] * 22 * sida, (a[1] + b[1]) / 2 + n[1] * 22 * sida + 4)
        ut += text(m[0], m[1], etik, 13, 'middle', farg, True)
    return ut


# ------------------------------------------------------------------ figurer
def fig_rutschkana():
    def barn(fot, d, n):
        def figur(f, skal):
            h = (f[0] + n[0] * 26 * skal, f[1] + n[1] * 26 * skal)
            return (f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="{7 * skal:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                    + linje((f[0] + n[0] * 4, f[1] + n[1] * 4), (h[0] - n[0] * 7 * skal, h[1] - n[1] * 7 * skal), INK, 2.4)
                    + linje((f[0] + n[0] * 4, f[1] + n[1] * 4), (f[0] + d[0] * 18 * skal + n[0] * 4, f[1] + d[1] * 18 * skal + n[1] * 4), INK, 2.4))
        f2 = (fot[0] - d[0] * 120, fot[1] - d[1] * 120)
        return (figur(fot, 1.0) + figur(f2, 1.35) + text(fot[0] + n[0] * 50, fot[1] + n[1] * 50, f'20{NB}kg', 13, 'middle', ROD, True)
                + text(f2[0] + n[0] * 60, f2[1] + n[1] * 60, f'40{NB}kg', 13, 'middle', ROD, True))
    return ramp(30, 'En rutschkana som lutar 30 grader. Två barn sitter på rutschkanan. Det ena har massan 20 kilogram och det andra 40 kilogram.',
                barn, x0=40, x1=400, h=260)


def fig_skidor():
    def obj(fot, d, n):
        return (lada_pa(fot, d, n, 40, 22, '#7fa7cf')
                + pil_langs(fot, d, n, False, 80, ROD, 46, f'120{NB}N', 1) + pil_langs(fot, d, n, True, 40, BLA, 46, f'30{NB}N', 1))
    return ramp(25, 'En skidåkare i en backe. Tyngdkraftens komposant längs backen är 120 newton nedför. Friktionen och luftmotståndet är 30 newton uppför.',
                obj, h=250)


def fig_vagn():
    def obj(fot, d, n):
        return vagn_pa(fot, d, n) + pil_langs(fot, d, n, True, 70, GRON, 50, 'rullar uppför', 1)
    return ramp(10, 'En vagn rullar uppför en ramp som lutar 10 grader.', obj, h=170)


def fig_pulka():
    def obj(fot, d, n):
        return lada_pa(fot, d, n, 60, 30, '#d9534f', f'8,0{NB}kg') + pil_langs(fot, d, n, True, 50, BLA, 50, f'10{NB}N', 1)
    return ramp(20, 'En pulka med massan 8,0 kilogram glider nedför en backe som lutar 20 grader. Friktionen 10 newton verkar uppför backen.', obj, h=220)


def fig_mobil():
    def obj(fot, d, n):
        return lada_pa(fot, d, n, 40, 70, '#2f3b46') + lada_pa((fot[0] + n[0] * 5, fot[1] + n[1] * 5), d, n, 32, 60, '#8fb5d9')
    return ramp(15, 'En mobiltelefon ligger still i ett ställ som lutar 15 grader.', obj, x0=60, x1=380, h=200, fyll='#dfe3e8')


def fig_bil():
    def obj(fot, d, n):
        k = lada_pa((fot[0] + n[0] * 6, fot[1] + n[1] * 6), d, n, 90, 24, '#dfe8f3')
        k += lada_pa((fot[0] + n[0] * 30 - d[0] * 6, fot[1] + n[1] * 30 - d[1] * 6), d, n, 50, 20, '#dfe8f3')
        for kk in (-30, 30):
            c = (fot[0] + d[0] * kk + n[0] * 8, fot[1] + d[1] * kk + n[1] * 8)
            k += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="9" fill="{INK}"/>'
        return k
    return ramp(10, 'En bil står parkerad i en backe som lutar 10 grader.', obj, h=180)


def fig_tippa():
    def obj(fot, d, n):
        return lada_pa(fot, d, n, 60, 40, '#c99a63', 'låda')
    return ramp(30, 'En låda på en ramp. Rampen lutas långsamt mer och mer. När lutningen är 30 grader börjar lådan glida.', obj, h=260,
                vinkel_txt='30°')


def fig_lastramp():
    def obj(fot, d, n):
        return lada_pa(fot, d, n, 60, 50, '#c99a63', f'150{NB}N')
    return ramp(15, 'En flyttkartong med tyngden 150 newton står still på en lastramp som lutar 15 grader.', obj, h=200)


def fig_barn_normal():
    def obj(fot, d, n):
        h = (fot[0] + n[0] * 34, fot[1] + n[1] * 34)
        ut = (f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="9" fill="#fff" stroke="{INK}" stroke-width="2"/>'
              + linje((fot[0] + n[0] * 4, fot[1] + n[1] * 4), (h[0] - n[0] * 9, h[1] - n[1] * 9), INK, 2.6)
              + linje((fot[0] + n[0] * 4, fot[1] + n[1] * 4), (fot[0] + d[0] * 24 + n[0] * 4, fot[1] + d[1] * 24 + n[1] * 4), INK, 2.6))
        return ut + text(h[0] - 34, h[1] - 6, f'250{NB}N', 13, 'middle', ROD, True)
    return ramp(35, 'Ett barn med tyngden 250 newton sitter i en rutschkana som lutar 35 grader.', obj, x0=60, x1=360, h=260)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    a_vagn = G * sind(10)
    a_pulka = (8.0 * G * sind(20) - 10) / 8.0
    f_mobil = 2.0 * sind(15)
    f_bil = 1200 * G * sind(10)
    f_kart = 150 * sind(15)
    n_barn = 250 * cosd(35)
    assert abs(n_barn - 204.8) < 0.05
    for g in (9.81, 9.82):
        assert abs(g * sind(10) - 1.7) < 0.05
        assert abs((8.0 * g * sind(20) - 10) / 8.0 - 2.1) < 0.05
    assert abs(f_mobil - 0.52) < 0.005 and abs(f_kart - 38.8) < 0.05 and abs(math.tan(math.radians(30)) - 0.58) < 0.005
    return [
    U('två barn i samma rutschkana', GLID,
      '<p>Två barn åker i samma rutschkana. Det ena har massan 20 kg och det andra 40 kg. Bortse från friktion och luftmotstånd.</p>{FIG}'
      '<p>Hur stor är det tyngre barnets acceleration jämfört med det lättare barnets?</p>',
      Alt([('Dubbelt så stor', False, 'Tyngdkraftens komposant längs rutschkanan är dubbelt så stor, men massan är också dubbelt så stor.'),
           ('Hälften så stor', False, 'Ett tyngre barn bromsas inte mer när det inte finns någon friktion.'),
           ('Lika stor', True, 'Massan tar ut sig: \\(a=g\\sin\\alpha\\) för båda barnen.'),
           ('Fyra gånger så stor', False, 'Accelerationen beror inte på massan här.')]),
      [S(PAR, P('Det är den enda kraften längs rutschkanan, eftersom friktionen är borta.')),
       S(N2, M('ma=mg\\sin\\alpha\\quad\\Rightarrow\\quad a=g\\sin\\alpha'),
         P('Massan finns på båda sidor och tar ut sig. Båda barnen får \\(a=9{,}82\\cdot\\sin30^\\circ\\approx4{,}9\\ \\text{m/s}^2\\).'))],
      'Accelerationen är lika stor för båda barnen.', 'Skriv Newtons andra lag längs rutschkanan. Vad händer med massan?', 1,
      fig_rutschkana(), raknare=False, formaga=('begrepp',)),
    U('skidåkaren med friktion', GLID,
      '<p>En skidåkare med massan 30 kg glider nedför en backe. Tyngdkraftens komposant längs backen är 120 N, '
      'och friktionen och luftmotståndet är tillsammans 30 N.</p>{FIG}<p>Hur stor är skidåkarens acceleration?</p>',
      Num(3.0, 'm/s²', 1e-9),
      [givet(['m=30\\ \\text{kg}', 'F_\\parallel=120\\ \\text{N}\\ \\text{(nedför)}', 'F_\\text{mot}=30\\ \\text{N}\\ \\text{(uppför)}'],
             'accelerationen \\(a\\).'),
       S('Resulterande kraft längs backen: \\(F_\\text{res}=F_\\parallel-F_\\text{mot}\\)', M('F_\\text{res}=120\\ \\text{N}-30\\ \\text{N}=90\\ \\text{N}')),
       S(N2, M('a=\\dfrac{90\\ \\text{N}}{30\\ \\text{kg}}=3{,}0\\ \\text{m/s}^2'))],
      '3,0 m/s².', 'Vilka krafter verkar längs backen, och åt vilket håll?', 1,
      fig_skidor(), raknare=False, formaga=('procedur',)),
    U('vagnen som rullar uppför en ramp', GLID,
      '<p>En vagn får en knuff och rullar uppför en ramp som lutar 10°. Bortse från friktion och luftmotstånd.</p>{FIG}'
      '<p>Hur stor är vagnens retardation på väg uppför?</p>',
      Num(1.7, 'm/s²', 0.05),
      [givet(['\\alpha=10^\\circ', '\\text{ingen friktion}'], 'retardationen \\(a\\).'),
       S(PAR, P('Komposanten pekar nedför rampen och bromsar vagnen på väg uppför.')),
       S(N2, M('ma=mg\\sin\\alpha\\quad\\Rightarrow\\quad a=g\\sin\\alpha'),
         M('a=9{,}82\\ \\text{m/s}^2\\cdot\\sin10^\\circ\\approx1{,}7\\ \\text{m/s}^2'))],
      'Ungefär 1,7 m/s².', 'Vilken kraft bromsar vagnen? Massan är inte given.', 1,
      fig_vagn(), formaga=('procedur',)),
    U('pulkan med friktion', GLID,
      '<p>En pulka med massan 8,0 kg glider nedför en backe som lutar 20°. Friktionen på pulkan är 10 N.</p>{FIG}'
      '<p>Hur stor är pulkans acceleration?</p>',
      Num(2.1, 'm/s²', 0.05),
      [givet(['m=8{,}0\\ \\text{kg}', '\\alpha=20^\\circ', 'F_f=10\\ \\text{N}\\ \\text{(uppför)}'], 'accelerationen \\(a\\).'),
       S(PAR, M('F_\\parallel=8{,}0\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\cdot\\sin20^\\circ\\approx26{,}9\\ \\text{N}')),
       S('Resulterande kraft längs backen: \\(F_\\text{res}=F_\\parallel-F_f\\)', M('F_\\text{res}\\approx26{,}9\\ \\text{N}-10\\ \\text{N}=16{,}9\\ \\text{N}')),
       S(N2, M('a=\\dfrac{16{,}9\\ \\text{N}}{8{,}0\\ \\text{kg}}\\approx2{,}1\\ \\text{m/s}^2'))],
      'Ungefär 2,1 m/s².', 'Räkna först ut tyngdkraftens komposant längs backen.', 2,
      fig_pulka(), formaga=('procedur',)),
    U('mobilen i ett lutande ställ', VILO,
      '<p>En mobiltelefon med tyngden 2,0 N ligger still i ett ställ som lutar 15°.</p>{FIG}<p>Hur stor är vilofriktionen på mobilen?</p>',
      Num(0.52, 'N', 0.005),
      [givet(['mg=2{,}0\\ \\text{N}', '\\alpha=15^\\circ', '\\text{mobilen ligger still}'], 'vilofriktionen \\(F_f\\).'),
       S('Jämvikt längs stället: \\(F_f=F_\\parallel=mg\\sin\\alpha\\)', P('Mobilen ligger still, så friktionen tar ut tyngdkraftens komposant längs stället.'),
         M('F_f=2{,}0\\ \\text{N}\\cdot\\sin15^\\circ\\approx0{,}52\\ \\text{N}'))],
      'Ungefär 0,52 N.', 'Mobilen ligger still. Vilken kraft tar friktionen ut?', 1,
      fig_mobil(), formaga=('procedur',)),
    U('bilen som står parkerad i en backe', VILO,
      '<p>En bil med massan 1200 kg står parkerad i en backe som lutar 10°.</p>{FIG}'
      '<p>Hur stor friktionskraft från vägen behövs för att bilen ska stå still?</p>',
      Num(2.0, 'kN', 0.05),
      [givet(['m=1200\\ \\text{kg}', '\\alpha=10^\\circ'], 'friktionen \\(F_f\\).'),
       S('Jämvikt längs backen: \\(F_f=F_\\parallel=mg\\sin\\alpha\\)',
         M('F_f=1200\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\cdot\\sin10^\\circ'), M('F_f\\approx2046\\ \\text{N}\\approx2{,}0\\ \\text{kN}'))],
      'Ungefär 2,0 kN.', 'Bilen står still. Friktionen måste ta ut en av tyngdkraftens komposanter. Vilken?', 1,
      fig_bil(), formaga=('procedur',)),
    U('flyttkartongen på lastrampen', VILO,
      '<p>En flyttkartong med tyngden 150 N står still på en lastramp som lutar 15°.</p>{FIG}'
      '<p>Hur stor är vilofriktionen på kartongen?</p>',
      Num(38.8, 'N', 0.05),
      [givet(['mg=150\\ \\text{N}', '\\alpha=15^\\circ'], 'vilofriktionen \\(F_f\\).'),
       S('Jämvikt längs rampen: \\(F_f=F_\\parallel=mg\\sin\\alpha\\)', M('F_f=150\\ \\text{N}\\cdot\\sin15^\\circ\\approx38{,}8\\ \\text{N}'))],
      'Ungefär 38,8 N.', 'Kartongen står still. Vilken komposant av tyngdkraften måste friktionen ta ut?', 1,
      fig_lastramp(), formaga=('procedur',)),
    U('lådan som börjar glida', VILO,
      '<p>En låda ligger på en ramp. Rampen lutas långsamt mer och mer. När lutningen är 30° börjar lådan glida.</p>{FIG}'
      '<p>Hur stort är vilofriktionstalet mellan lådan och rampen?</p>',
      Num(0.58, None, 0.005),
      [givet(['\\alpha=30^\\circ\\ \\text{(lådan börjar glida)}'], 'vilofriktionstalet \\(\\mu_s\\).'),
       S('Precis innan lådan glider är vilofriktionen störst: \\(F_f=\\mu_s\\cdot F_N\\)',
         M('\\mu_s\\cdot mg\\cos\\alpha=mg\\sin\\alpha')),
       S('Lös ut \\(\\mu_s\\): \\(\\mu_s=\\dfrac{\\sin\\alpha}{\\cos\\alpha}=\\tan\\alpha\\)', M('\\mu_s=\\tan30^\\circ\\approx0{,}58'))],
      'Ungefär 0,58.', 'Precis när lådan börjar glida är vilofriktionen så stor den kan bli.', 2,
      fig_tippa(), formaga=('procedur', 'problemlösning')),
    U('normalkraften i rutschkanan', KRAFT,
      '<p>Ett barn med tyngden 250 N åker i en rutschkana som lutar 35°.</p>{FIG}<p>Hur stor är normalkraften från rutschkanan på barnet?</p>',
      Num(204.8, 'N', 0.05),
      [givet(['mg=250\\ \\text{N}', '\\alpha=35^\\circ'], 'normalkraften \\(F_N\\).'),
       S(VINK, P('Barnet rör sig inte in i eller ut från rutschkanan. Normalkraften tar ut komposanten vinkelrätt mot den.'),
         M('F_N=250\\ \\text{N}\\cdot\\cos35^\\circ\\approx204{,}8\\ \\text{N}'))],
      'Ungefär 204,8 N.', 'Vilken komposant av tyngdkraften tar normalkraften ut?', 2,
      fig_barn_normal(), formaga=('procedur',)),
    ]


UPPG = uppgifter()
