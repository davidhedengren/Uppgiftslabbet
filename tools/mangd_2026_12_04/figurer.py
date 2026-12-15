"""SVG-figurer till mängdträningen 2026-12-04. Alla mått räknas fram ur uppgiftens egna värden."""
import math
import re

FONT = 'font-family="Arial,sans-serif"'
INK = '#172b3a'
BLA = '#2f6fca'
ROD = '#c8372d'
GRON = '#2f7d4a'
FYLL = '#eef4fc'


def svg(w, h, etikett, inre):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{etikett}" '
            f'style="width:100%;max-width:{w:.0f}px"><rect x="1" y="1" width="{w - 2:.0f}" height="{h - 2:.0f}" rx="10" '
            f'fill="#fff" stroke="#dce4ed"/>{inre}</svg>')


def text(x, y, s, size=15, anchor='middle', fill=INK, bold=False):
    b = ' font-weight="bold"' if bold else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" text-anchor="{anchor}" fill="{fill}"{b}>{s}</text>'


def kant(svg_kod, etiketter):
    """Vit kant kring etiketter som en linje eller kurva går igenom (kvalitetsrapporten 2026-12-15, samma kant som
    tools/svg-etikettkant-2026-11-27.py): linjen bryts bakom texten och ingenting flyttas."""
    def byt(m):
        attr, inre = m.group(1), m.group(2)
        if inre not in etiketter or 'paint-order' in attr:
            return m.group(0)
        fs = float(re.search(r'font-size="([\d.]+)', attr).group(1))
        w = max(2.5, round(0.22 * fs, 1))
        return f'<text{attr} stroke="#fff" stroke-width="{w:g}" stroke-linejoin="round" paint-order="stroke">{inre}</text>'
    ny = re.sub(r'<text\b([^>]*)>([^<]*)</text>', byt, svg_kod)
    assert all(f'paint-order="stroke">{e}</text>' in ny for e in etiketter), etiketter
    return ny


def linje(p, q, farg=INK, w=2.5, streck=None):
    d = f' stroke-dasharray="{streck}"' if streck else ''
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{farg}" '
            f'stroke-width="{w}" stroke-linecap="round"{d}/>')


def punkt(p, namn, dx=0, dy=-12, farg=INK):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="3.5" fill="{farg}"/>' + text(p[0] + dx, p[1] + dy, namn, 17, fill=farg, bold=True)


def vinkelbage(c, r, v1, v2, etikett=None, avst=None, farg=INK, size=15):
    """Båge kring c från riktning v1 till v2 (grader, matematisk riktning, y uppåt)."""
    a1, a2 = math.radians(v1), math.radians(v2)
    p1 = (c[0] + r * math.cos(a1), c[1] - r * math.sin(a1))
    p2 = (c[0] + r * math.cos(a2), c[1] - r * math.sin(a2))
    stor = 1 if abs(v2 - v1) > 180 else 0
    svep = 0 if v2 > v1 else 1
    ut = f'<path d="M{p1[0]:.1f} {p1[1]:.1f} A{r} {r} 0 {stor} {svep} {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{farg}" stroke-width="2"/>'
    if etikett:
        m = math.radians((v1 + v2) / 2)
        R = avst or r + 18
        ut += text(c[0] + R * math.cos(m), c[1] - R * math.sin(m) + 5, etikett, size, fill=farg)
    return ut


def ratvinkel(p, v1, v2, s=11):
    a1, a2 = math.radians(v1), math.radians(v2)
    q1 = (p[0] + s * math.cos(a1), p[1] - s * math.sin(a1))
    q2 = (p[0] + s * (math.cos(a1) + math.cos(a2)), p[1] - s * (math.sin(a1) + math.sin(a2)))
    q3 = (p[0] + s * math.cos(a2), p[1] - s * math.sin(a2))
    return (f'<path d="M{q1[0]:.1f} {q1[1]:.1f} L{q2[0]:.1f} {q2[1]:.1f} L{q3[0]:.1f} {q3[1]:.1f}" fill="none" '
            f'stroke="{INK}" stroke-width="1.6"/>')


def mitt_etikett(p, q, s, sida=1, avst=16, fill=INK, size=15):
    """Etikett vid mitten av pq, förskjuten vinkelrätt (sida=1: till vänster om p→q i bilden)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = dy / L * sida, -dx / L * sida
    # Textrutan (ungefärlig bredd och höjd) ska hamna helt utanför linjen, inte bara dess mittpunkt.
    bredd, hojd = 0.56 * size * len(s), size
    d = avst + abs(nx) * bredd / 2 + abs(ny) * hojd / 2 - 6
    return text(mx + nx * d, my + ny * d + 5, s, size, fill=fill)


class Lage:
    """Vinkeln A vid vänster hörn, strålen vågrätt åt höger, C på det andra vinkelbenet på avståndet b."""

    def __init__(self, A, b, skala, stral, w=440, h=None, marg=40, ovan=34):
        self.A, self.b, self.k = A, b, skala
        hojd = b * math.sin(math.radians(A)) * skala
        self.h = h or hojd + ovan + 70
        self.w = w
        self.a0 = (marg, ovan + hojd + 20)
        self.c = (self.a0[0] + b * math.cos(math.radians(A)) * skala, self.a0[1] - hojd)
        self.slut = (self.a0[0] + stral * skala, self.a0[1])

    def pa_stralen(self, avst):
        return (self.a0[0] + avst * self.k, self.a0[1])

    def skarningar(self, a):
        """Avstånd från A längs strålen där avståndet till C är a (0, 1 eller 2 värden)."""
        A = math.radians(self.A)
        d = a * a - (self.b * math.sin(A)) ** 2
        if d < -1e-12:
            return []
        m = self.b * math.cos(A)
        r = math.sqrt(max(d, 0))
        return sorted({round(m - r, 9), round(m + r, 9)} - {x for x in [m - r] if x <= 0})

    def fot(self):
        return (self.c[0], self.a0[1])


def graf(w, h, x0, x1, y0, y1, kurvor=(), xtick=(), ytick=(), hlinjer=(), punkter=(), xnamn='x', ynamn='y',
         marg=(44, 22, 22, 34), etikett='Graf', extra=''):
    """Koordinatsystem med kurvor [(f, färg)], vågräta linjer [(y, färg, text)] och punkter [(x, y, fylld, färg)]."""
    l, r, t, b = marg
    X = lambda x: l + (x - x0) / (x1 - x0) * (w - l - r)  # noqa: E731
    Y = lambda y: t + (y1 - y) / (y1 - y0) * (h - t - b)  # noqa: E731
    ya = Y(0) if y0 <= 0 <= y1 else Y(y0)
    xa = X(0) if x0 < 0 < x1 else l  # y-axeln vid x = 0 när intervallet går över noll
    ut = []
    for v, s in xtick:
        ut.append(linje((X(v), t), (X(v), h - b), '#e3e9f0', 1))
        ut.append(text(X(v), ya + 18, s, 13, fill='#4a5b6a'))
    for v, s in ytick:
        ut.append(linje((l, Y(v)), (w - r, Y(v)), '#e3e9f0', 1))
        ut.append(text(xa - 6, Y(v) + 4, s, 13, 'end', '#4a5b6a'))
    ut.append(linje((l, ya), (w - r + 8, ya), INK, 1.6) + text(w - r + 4, ya - 8, xnamn, 14, 'end'))
    ut.append(linje((xa, h - b + 4), (xa, t - 8), INK, 1.6) + text(xa + 8, t + 2, ynamn, 14, 'start'))
    for yv, farg, s in hlinjer:
        ut.append(linje((l, Y(yv)), (w - r, Y(yv)), farg, 2, '7 5'))
        if s:
            ut.append(text(w - r - 2, Y(yv) - 7, s, 14, 'end', farg))
    for f, farg in kurvor:
        n = 360
        delar, akt = [], []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            y = f(x)
            if y is None or not math.isfinite(y):
                delar, akt = delar + [akt] if akt else delar, []
                continue
            akt.append(f'{X(x):.1f},{Y(y):.1f}')
        for d in delar + [akt]:
            if len(d) > 1:
                ut.append(f'<polyline points="{" ".join(d)}" fill="none" stroke="{farg}" stroke-width="2.6" stroke-linejoin="round"/>')
    for x, y, fylld, farg in punkter:
        ut.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4.5" fill="{farg if fylld else "#fff"}" stroke="{farg}" stroke-width="2"/>')
    return svg(w, h, etikett, ''.join(ut) + extra(X, Y) if callable(extra) else ''.join(ut) + extra)
