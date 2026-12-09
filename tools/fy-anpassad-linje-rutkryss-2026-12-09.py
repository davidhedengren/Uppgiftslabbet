"""Anpassad linje genom ett rutkryss och spridda mätpunkter (felrapport Fy1 2.8, 2026-12-09).

Läraren: ”Punkterna är för linjära, jag vill att man ska vara tvungen att välja punkter på linjen som INTE
är mätvärden. Gör denna ändring i alla diagram av denna typen.” och ”det är viktigt att rutnätet är så pass
att den anpassade linjen ligger precis på ett kryss så man kan avläsa punkten.”

Gäller alla fysikkort där diagrammet visar mätpunkter och en redan anpassad linje:
Fy1 2.8, 2.39, 2.171, 2.172, 2.173, 2.174 och Fy2 5.464.

Mätpunkterna sprids tydligt runt linjen (residualer cirka 4–8 % av axeln), och linjen är
minstakvadratanpassningen till dem (genom origo, eller med skärning för flaskan i 2.173). Ingen
mätpunkt ligger på en lodrät rutnätslinje eller nära linjen, så en elev som räknar på mätpunkter får ett svar
utanför toleransen.

    python tools/fy-anpassad-linje-rutkryss-2026-12-09.py           # kontroll och förhandsvisning
    python tools/fy-anpassad-linje-rutkryss-2026-12-09.py --skriv   # skriv bankerna
"""
import itertools
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from bankpatch import andra  # noqa: E402

ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def tal(v):
    """Axeltal med svenskt decimalkomma och mellanslag i tusental."""
    if abs(v - round(v)) < 1e-9:
        s = f'{int(round(v)):,}'.replace(',', ' ')
    else:
        s = f'{v:g}'.replace('.', ',')
    return s


def figur(titel, aria, xmax, dx, ymax, dy, xlab, ylab, k, b, pts, p=None):
    X0, X1, Y0, Y1 = 65, 460, 276, 46
    px = lambda x: X0 + (X1 - X0) * x / xmax
    py = lambda y: Y0 - (Y0 - Y1) * y / ymax
    f = lambda v: f'{v:.2f}'.rstrip('0').rstrip('.')
    g = []
    for i in range(round(xmax / dx) + 1):
        x = i * dx
        g.append(f'<line x1="{f(px(x))}" y1="46" x2="{f(px(x))}" y2="276"/><text font-size="16.5" stroke="none" '
                 f'x="{f(px(x))}" y="299" text-anchor="middle">{tal(x)}</text>')
    for i in range(round(ymax / dy) + 1):
        y = i * dy
        g.append(f'<line x1="65" y1="{f(py(y))}" x2="460" y2="{f(py(y))}"/><text font-size="16.5" stroke="none" '
                 f'x="54" y="{f(py(y) + 4)}" text-anchor="end">{tal(y)}</text>')
    # Linjen ritas över hela diagrammet, men inte ovanför det.
    xs = min(xmax, (ymax - b) / k)
    linje = (f'<line x1="65" y1="{f(py(b))}" x2="{f(px(xs))}" y2="{f(py(k * xs + b))}" stroke="#B43123" '
             f'stroke-width="3" stroke-linecap="round"/>')
    pk = ''.join(f'<g><circle cx="{f(px(x))}" cy="{f(py(y))}" r="4" class="matpunkt"/></g>' for x, y in pts)
    if p:
        pk += (f'<g><circle cx="{f(px(p[0]))}" cy="{f(py(p[1]))}" r="5" class="felpunkt"/><text font-size="19.5" '
               f'stroke="none" x="{f(px(p[0]) + 9)}" y="{f(py(p[1]) - 9)}" class="feltext">P</text></g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="340" viewBox="0 0 520 340" '
            f'preserveAspectRatio="xMidYMid meet" role="img" aria-label="{aria}"><title>{titel}</title>\n'
            ' <rect x="65" y="46" width="395" height="230" fill="#fff"/>\n'
            ' <g stroke="#C9D3DC" stroke-width="1" fill="#425466" font-family="DejaVu Sans,sans-serif" font-size="11">'
            + ''.join(g) + '</g>\n'
            ' <g stroke="#293747" stroke-width="1.8"><line x1="65" y1="46" x2="65" y2="276"/>'
            '<line x1="65" y1="276" x2="464" y2="276"/></g>\n'
            f' <text font-size="21" stroke="none" x="65" y="25" font-family="DejaVu Sans,sans-serif" fill="#293747">{ylab}</text>\n'
            f' <text font-size="21" stroke="none" x="460" y="328" text-anchor="end" font-family="DejaVu Sans,sans-serif" '
            f'fill="#293747">{xlab}</text>\n'
            f' {linje}\n'
            f' <g fill="#2A5D9E" stroke="#fff" stroke-width="1.4">{pk}</g>\n'
            ' <style>.felpunkt{fill:#D68A1F}.feltext{fill:#9A5A08;font:700 13px DejaVu Sans,sans-serif}'
            '.matpunkt{fill:#2A5D9E}</style>\n'
            ' <g font-family="DejaVu Sans,sans-serif" font-size="11"><circle cx="232" cy="19" r="4" fill="#2A5D9E"/>'
            '<text font-size="16.5" stroke="none" x="242" y="23" fill="#425466">mätvärde</text>'
            '<line x1="336" y1="19" x2="360" y2="19" stroke="#B43123" stroke-width="3"/>'
            '<text font-size="16.5" stroke="none" x="368" y="23" fill="#425466">anpassad linje</text></g>\n'
            ' </svg>')


def anpassa(xs, ys, origo):
    n = len(xs)
    if origo:
        return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs), 0.0
    mx, my = sum(xs) / n, sum(ys) / n
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return k, my - k * mx


# Kortens data. y = k·x + b + residual; residualerna är valda så att minstakvadratlinjen blir k·x + b.
KORT = {
    '2.8': dict(bank='uppgifter.js', k=8.0, b=0, xmax=20, dx=4, ymax=200, dy=40,
                xs=[5, 9, 11, 15, 18], ys=[31, 63, 98, 108, 155], kryss=(20, 160), tol=0.1),
    '2.39': dict(bank='uppgifter.js', k=2.0, b=0, xmax=30, dx=5, ymax=60, dy=10,
                 xs=[6, 11, 17, 22, 27], ys=[15, 26, 30, 48, 51], kryss=(30, 60), tol=0.03),
    '2.171': dict(bank='uppgifter.js', k=0.4, b=0, xmax=400, dx=100, ymax=200, dy=40,
                  xs=[70, 130, 170, 240, 330, 370], ys=[20, 60, 76, 85, 116, 164], kryss=(400, 160), tol=0.01),
    '2.172': dict(bank='uppgifter.js', k=0.9, b=0, xmax=250, dx=50, ymax=240, dy=30,
                  xs=[40, 90, 130, 170, 220], ys=[45, 66, 131, 165, 185], kryss=(200, 180), tol=0.01),
    '2.173': dict(bank='uppgifter.js', k=140, b=100, xmax=5, dx=1, ymax=900, dy=100,
                  xs=[0.8, 1.7, 2.6, 3.4, 4.3], ys=[175, 390, 430, 620, 670], kryss=(5, 800), tol=0.3,
                  origo=False),
    '2.174': dict(bank='uppgifter.js', k=7.2, b=0, xmax=50, dx=10, ymax=400, dy=40,
                  xs=[9, 17, 23, 38, 46], ys=[47, 98, 182, 249, 356], kryss=(50, 360), tol=0.1, p=(30, 268)),
    '5.464': dict(bank='uppgifter2.js', k=75, b=0, xmax=280, dx=40, ymax=21000, dy=3000,
                  xs=[35, 70, 105, 145, 180, 215, 255], ys=[1850, 6050, 8900, 9850, 14250, 17000, 17900],
                  kryss=(280, 21000), tol=2),
}


def kontrollera():
    fel = []
    for uid, d in KORT.items():
        xs, ys, k, b = d['xs'], d['ys'], d['k'], d['b']
        origo = d.get('origo', True)
        kf, bf = anpassa(xs, ys, origo)
        if abs(kf - k) > 0.004 * k or abs(bf - b) > 0.01 * d['ymax']:
            fel.append(f'{uid}: anpassningen ger k={kf:.4f}, b={bf:.2f}, inte {k}, {b}')
        kx, ky = d['kryss']
        if abs(k * kx + b - ky) > 1e-9 or kx % d['dx'] or ky % d['dy'] or ky > d['ymax'] or kx > d['xmax']:
            fel.append(f'{uid}: {d["kryss"]} är inget rutkryss på linjen')
        for x, y in zip(xs, ys):
            r = y - (k * x + b)
            if abs(r) < 0.035 * d['ymax']:
                fel.append(f'{uid}: punkten ({x}, {y}) ligger för nära linjen ({r:+.1f})')
            if x % d['dx'] == 0:
                fel.append(f'{uid}: punkten ({x}, {y}) ligger på en lodrät rutnätslinje')
            if not (0 < y < d['ymax'] and 0 < x < d['xmax']):
                fel.append(f'{uid}: punkten ({x}, {y}) utanför diagrammet')
        # En elev som tar origo/skärningen och en mätpunkt, eller två mätpunkter, ska inte få rätt.
        traffar = []
        for (x1, y1), (x2, y2) in itertools.combinations(zip(xs, ys), 2):
            if abs((y2 - y1) / (x2 - x1) - k) <= d['tol']:
                traffar.append(f'({x1},{y1})-({x2},{y2})')
        for x, y in zip(xs, ys):
            if abs((y - b) / x - k) <= d['tol']:
                fel.append(f'{uid}: skärningen och ({x}, {y}) ger rätt lutning')
        print(f'{uid}: k={kf:.4f} b={bf:.2f}  residualer '
              + ' '.join(f'{y - (k * x + b):+.0f}' for x, y in zip(xs, ys))
              + f'  par inom toleransen: {", ".join(traffar) or "inga"}')
    return fel


def fig(uid):
    d = KORT[uid]
    pts = list(zip(d['xs'], d['ys']))
    if uid == '2.8':
        return figur('Massa mot volym för fem metallbitar',
                     'Massa mot volym för fem metallbitar. Spridda mätpunkter och en redan anpassad rät linje.',
                     20, 4, 200, 40, 'V (cm³)', 'm (g)', d['k'], 0, pts)
    if uid == '2.39':
        return figur('Massa mot volym för ett material',
                     'Massa mot volym för ett material. Spridda mätpunkter och en redan anpassad rät linje.',
                     30, 5, 60, 10, 'V (cm³)', 'm (g)', d['k'], 0, pts)
    if uid == '2.171':
        return figur('Massa mot volym för träklossar',
                     'Massa mot volym för sex träklossar. Spridda mätpunkter och en redan anpassad rät linje.',
                     400, 100, 200, 40, 'V (cm³)', 'm (g)', d['k'], 0, pts)
    if uid == '2.172':
        return figur('Massa mot volym för en olja',
                     'Massa mot volym för fem mängder olja. Spridda mätpunkter och en redan anpassad rät linje.',
                     250, 50, 240, 30, 'V (cm³)', 'm (g)', d['k'], 0, pts)
    if uid == '2.173':
        return figur('Flaskans totala massa mot sirapens volym',
                     'Flaskans totala massa mot sirapens volym. Spridda mätpunkter och en redan anpassad rät linje.',
                     5, 1, 900, 100, 'V (dl)', 'total massa (g)', d['k'], d['b'], pts)
    if uid == '2.174':
        return figur('Massa mot volym för bitar av en metall',
                     'Massa mot volym för sex metallbitar. Fem spridda mätpunkter, en redan anpassad rät linje '
                     'och punkten P tydligt ovanför linjen.',
                     50, 10, 400, 40, 'V (cm³)', 'm (g)', d['k'], 0, pts, d['p'])
    if uid == '5.464':
        return figur('Hubblediagram för sju galaxer',
                     'Hubblediagram: fart bort från oss mot avstånd för sju galaxer. Spridda mätpunkter och en rät '
                     'linje genom origo som är anpassad till dem.',
                     280, 40, 21000, 3000, 'avstånd (Mpc)', 'fart (km/s)', d['k'], 0, pts)


SVG = re.compile(r'<svg[\s\S]*?</svg>')


def byt_svg(q, ny):
    n = 0
    for falt in ('t', 'spelIntro'):
        if falt in q:
            q[falt], m = SVG.subn(ny, q[falt])
            n += m
    for d in q.get('spelDelar') or []:
        d['t'], m = SVG.subn(ny, d['t'])
        n += m
    assert n >= 1, q['id']


def ersatt(q, falt, gammalt, nytt, antal=1):
    assert q[falt].count(gammalt) == antal, (q['id'], falt, gammalt, q[falt].count(gammalt))
    q[falt] = q[falt].replace(gammalt, nytt)


def facit(rader, svar):
    li = ''.join(f'<li><p class="facit-rubrik">{r}</p>{inne}</li>' for r, inne in rader)
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">{li}</ol>'
            f'<p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


RHO = r'Densiteten är lutningen: \(\rho=\Delta m/\Delta V\)'


def k28(q):
    byt_svg(q, fig('2.8'))
    q['s'] = facit([(RHO, '<p>Läs två punkter på den röda linjen, långt från varandra: origo och (20 cm³, 160 g), '
                          'där linjen går genom ett rutkryss. Mätpunkterna sprider sig runt linjen och ska inte '
                          'användas.</p><div class="facit-matte">\\[\\rho=\\frac{160-0}{20-0}=8{,}0\\ '
                          '\\mathrm{g/cm^3}\\]</div>')], '\\(8{,}0\\ \\mathrm{g/cm^3}\\).')
    q['rättSvar'] = 8.0
    q['ledtrad'] = '<p>Leta upp ett ställe långt ut där den röda linjen går exakt genom ett rutkryss.</p>'


def k239(q):
    byt_svg(q, fig('2.39'))
    a = facit([(r'Avläs på linjen vid \(V=20\ \mathrm{cm^3}\)',
                '<p>Gå upp från 20 cm³ till den röda linjen och läs sedan av massaxeln: 40 g. Använd linjen, '
                'inte den närmaste mätpunkten.</p>')], '\\(40\\ \\mathrm g\\).')
    b = facit([(RHO, '<p>Linjen går genom origo och rutkrysset (30 cm³, 60 g).</p><div class="facit-matte">'
                     '\\[\\rho=\\frac{60-0}{30-0}=2{,}0\\ \\mathrm{g/cm^3}\\]</div>')], '\\(2{,}0\\ \\mathrm{g/cm^3}\\).')
    q['s'] = ('<div class="facit-v2 facit-stegvis">'
              + ''.join(f'<div class="facit-del"><span class="facit-mark">{e})</span><div class="facit-arbete">'
                        + re.sub(r'^<div class="facit-v2 facit-stegvis">|</div>$', '', f) + '</div></div>'
                        for e, f in (('a', a), ('b', b))) + '</div>')
    q['spelDelar'][0]['s'], q['spelDelar'][1]['s'] = a, b


def k2171(q):
    byt_svg(q, fig('2.171'))
    q['s'] = facit([(RHO, '<p>Läs två punkter på den röda linjen, till exempel origo och rutkrysset '
                          '(400 cm³, 160 g). Använd inte de spridda mätpunkterna.</p><div class="facit-matte">'
                          '\\[\\rho=\\frac{160-0}{400-0}=0{,}40\\ \\mathrm{g/cm^3}\\]</div>')],
                   '\\(0{,}40\\ \\mathrm{g/cm^3}\\).')


def k2172(q):
    byt_svg(q, fig('2.172'))
    q['s'] = facit([(RHO, '<p>Använd den röda linjen, som sammanfattar hela mätserien. Den går genom origo och '
                          'rutkrysset (200 cm³, 180 g).</p><div class="facit-matte">'
                          '\\[\\rho=\\frac{180-0}{200-0}=0{,}90\\ \\mathrm{g/cm^3}\\]</div>')],
                   '\\(0{,}90\\ \\mathrm{g/cm^3}\\).')


def k2173(q):
    byt_svg(q, fig('2.173'))
    a = [(r'Volymenhet: \(1\ \mathrm{dl}=100\ \mathrm{cm^3}\)',
          '<p>Den röda linjen går genom rutkryssen (0 dl, 100 g) och (5 dl, 800 g). Massan ökar alltså med '
          '700 g när volymen ökar med 5 dl.</p><div class="facit-matte">\\[\\Delta V=5\\ \\mathrm{dl}=500\\ '
          '\\mathrm{cm^3}\\]</div>'),
         (RHO, '<p>Masskillnaden räknar enbart den tillsatta sirapen. Flaskans massa är oförändrad.</p>'
               '<div class="facit-matte">\\[\\rho=700/500=1{,}40\\ \\mathrm{g/cm^3}\\]</div>')]
    b = [(r'Tom flaska: \(m_{\mathrm{flaska}}=m(0)\)',
          '<p>Vid noll sirapsvolym finns bara flaskan på vågen. Läs den röda linjens skärning med massaxeln.</p>'
          '<div class="facit-matte">\\[m_{\\mathrm{flaska}}=100\\ \\mathrm g\\]</div>')]
    fa, fb = facit(a, '\\(1{,}40\\ \\mathrm{g/cm^3}\\).'), facit(b, '\\(100\\ \\mathrm g\\).')
    q['s'] = ('<div class="facit-v2 facit-stegvis">'
              + ''.join(f'<div class="facit-del"><span class="facit-mark">{e})</span><div class="facit-arbete">'
                        + re.sub(r'^<div class="facit-v2 facit-stegvis">|</div>$', '', f) + '</div></div>'
                        for e, f in (('a', fa), ('b', fb))) + '</div>')
    q['spelDelar'][0]['s'], q['spelDelar'][1]['s'] = fa, fb
    q['rättSvar'] = [1.4, 100]


def k2174(q):
    byt_svg(q, fig('2.174'))
    ersatt(q, 's', 'Vid 30 cm³ visar linjen cirka 234 g. P visar ungefär 270 g,',
           'Vid 30 cm³ visar linjen cirka 216 g. P visar ungefär 268 g,')
    ersatt(q, 's', '<p>Använd två punkter på den röda linjen. Den sammanfattar de fem mätningar som följer sambandet.'
                   '</p><div class="facit-matte">\\[\\rho=\\frac{390-0}{50-0}=7{,}8\\ \\mathrm{g/cm^3}\\]</div>',
           '<p>Använd två punkter på den röda linjen, till exempel origo och rutkrysset (50 cm³, 360 g). Linjen '
           'sammanfattar de fem mätningar som följer sambandet.</p><div class="facit-matte">'
           '\\[\\rho=\\frac{360-0}{50-0}=7{,}2\\ \\mathrm{g/cm^3}\\]</div>')
    ersatt(q, 's', '\\(7{,}8\\ \\mathrm{g/cm^3}\\).', '\\(7{,}2\\ \\mathrm{g/cm^3}\\).')


def k5464(q):
    byt_svg(q, fig('5.464'))
    ersatt(q, 't', ' Den markerade punkten P på linjen har koordinaterna (250 Mpc, 17 000 km/s).', '')
    q['s'] = facit([(r'Hubbles lag: \(v=H_0d\)',
                     '<p>\\(H_0\\) är lutningen hos den anpassade linjen. Använd en punkt långt ut på linjen, inte '
                     'en enskild galax. Linjen går genom rutkrysset (280 Mpc, 21 000 km/s).</p>'),
                    (r'Lös ut \(H_0=v/d\) och sätt in',
                     '<div class="facit-matte">\\[H_0=\\frac{21\\,000\\ \\mathrm{km/s}}{280\\ \\mathrm{Mpc}}'
                     '=75\\ \\mathrm{km/(s\\cdot Mpc)}\\]</div>')],
                   'Ungefär \\(75\\ \\mathrm{km/(s\\cdot Mpc)}\\).')
    q['rättSvar'] = 75.0
    q['ledtrad'] = ('<p>Hubblekonstanten är lutningen hos linjen \\(v=H_0d\\). Leta upp ett ställe långt ut där '
                    'linjen går exakt genom ett rutkryss.</p>')


ANDRA = {'2.8': k28, '2.39': k239, '2.171': k2171, '2.172': k2172, '2.173': k2173, '2.174': k2174, '5.464': k5464}


if __name__ == '__main__':
    fel = kontrollera()
    if fel:
        print('\n'.join(fel))
        sys.exit(1)
    if '--skriv' in sys.argv:
        for bank in ('uppgifter.js', 'uppgifter2.js'):
            andra(os.path.join(ROT, bank), {u: f for u, f in ANDRA.items() if KORT[u]['bank'] == bank})
        print('skrivet')
    else:
        ut = os.path.join(os.environ.get('TEMP', '.'), 'anpassad-linje.html')
        with open(ut, 'w', encoding='utf-8') as fh:
            fh.write('<meta charset="utf-8"><body style="display:flex;flex-wrap:wrap">'
                     + ''.join(f'<div style="width:480px"><b>{u}</b>{fig(u)}</div>' for u in KORT))
        print(ut)
