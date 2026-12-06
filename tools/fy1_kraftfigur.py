"""Hjälpmodul för friläggningsfigurer i Fy1 kapitel 4 (2026-12-06).

En Fig samlar en scen (föremål, underlag, snören) och kraftpilar. Varje kraftpil får data-force-origin och
data-force-vector som i de granskade friläggningarna (tools/fy1-forcefigures-2026-10-24.test.js), så att kraft- och
momentjämvikt kan kontrolleras i test. Etiketterna följer bankens stil: Fg, N, f, S, F … i kraftens färg.
Koordinater i SVG-pixlar, y nedåt.
"""
import math

FG, FN, FF, FS, FX = '#b13b19', '#22764a', '#176c91', '#7a4a9e', '#a8590b'
LINJE, FYLL, MARK = '#203746', '#edf4f8', '#526777'


def text(x, y, s, farg='#203746', stl=17, anchor='middle', bakgrund=True, vikt='bold'):
    b = len(s) * stl * 0.58 + 8
    x0 = x - b / 2 if anchor == 'middle' else (x - 4 if anchor == 'start' else x - b + 4)
    r = f'<rect x="{x0:.1f}" y="{y - stl + 1:.1f}" width="{b:.1f}" height="{stl + 5}" fill="#fff" opacity="0.92"/>' if bakgrund else ''
    return (r + f'<text x="{x:.1f}" y="{y:.1f}" fill="{farg}" font-family="Arial,sans-serif" font-size="{stl}" '
            f'text-anchor="{anchor}" font-weight="{vikt}">{s}</text>')


class Fig:
    def __init__(self, b, h):
        self.b, self.h = b, h
        self.y0 = 0         # viewBox börjar i y0 (beskär tom yta överst)
        self.scen = []
        self.krafter = []   # (namn, x, y, dx, dy, färg, etikett-svg, streckad)

    def beskar(self, y0, h):
        """Visa bara y0 … y0 + h (koordinaterna i figuren ändras inte)."""
        self.y0, self.h = y0, h
        return self

    def add(self, s):
        self.scen.append(s)
        return self

    # ---------------------------------------------------------------- scenelement
    def mark(self, y, x0=0, x1=None):
        x1 = self.b if x1 is None else x1
        return self.add(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{self.y0 + self.h - y}" fill="#f3f7fa"/>'
                        f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{MARK}" stroke-width="2"/>')

    def lada(self, x, y, b, h, fyll=FYLL, rx=3):
        return self.add(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{rx}" fill="{fyll}" stroke="{LINJE}" stroke-width="2"/>')

    def linje(self, x1, y1, x2, y2, farg=LINJE, w=2, streck=None, klipp=False):
        if klipp:
            (x1, y1), (x2, y2) = klipp_linje(x1, y1, x2, y2, *self.ruta())
        d = f' stroke-dasharray="{streck}"' if streck else ''
        return self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{farg}" stroke-width="{w}" stroke-linecap="round"{d}/>')

    def ruta(self):
        return 0, self.y0, self.b, self.y0 + self.h

    def poly(self, pts, fyll=FYLL, farg=LINJE, w=2, klipp=False):
        """Polygon; med klipp=True klipps den mot den synliga ytan (granska-svg varnar annars)."""
        if klipp:
            pts = klipp_polygon(pts, *self.ruta())
        return self.add(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fyll}" stroke="{farg}" stroke-width="{w}" stroke-linejoin="round"/>')

    def cirkel(self, x, y, r, fyll=FYLL, farg=LINJE, w=2):
        return self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fyll}" stroke="{farg}" stroke-width="{w}"/>')

    def bana(self, d, fyll='none', farg=LINJE, w=2):
        return self.add(f'<path d="{d}" fill="{fyll}" stroke="{farg}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')

    def etikett(self, x, y, s, farg=MARK, stl=15, anchor='middle'):
        return self.add(text(x, y, s, farg, stl, anchor, vikt='normal'))

    def pil(self, x1, y1, x2, y2, farg=MARK, w=2):
        """Pil som hör till scenen (till exempel rörelseriktning), inte en kraft."""
        return self.add(pil_svg(x1, y1, x2, y2, farg, w))

    # ---------------------------------------------------------------- krafter
    def kraft(self, namn, x, y, dx, dy, farg, lx=None, ly=None, anchor='middle', streckad=False):
        """Kraft med angreppspunkt (x, y) och vektor (dx, dy) i pixlar. Etiketten hamnar en bit bortom spetsen."""
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        if lx is None:
            lx = x + dx + ux * 16 + (12 if abs(ux) < 0.3 else 0)
            ly = y + dy + uy * 16 + (6 if abs(uy) < 0.3 else (16 if uy > 0 else 0))
            anchor = 'start' if abs(ux) < 0.3 else ('start' if ux > 0 else 'end')
        self.krafter.append((namn, x, y, dx, dy, farg, text(lx, ly, namn, farg, 17, anchor), streckad))
        return self

    def summa(self):
        return (sum(k[3] for k in self.krafter if not k[7]), sum(k[4] for k in self.krafter if not k[7]))

    def moment(self, px, py):
        return sum((k[1] - px) * k[4] - (k[2] - py) * k[3] for k in self.krafter if not k[7])

    def jamvikt(self, px, py, tol=1e-6):
        sx, sy = self.summa()
        m = self.moment(px, py)
        assert abs(sx) < tol and abs(sy) < tol and abs(m) < 1e-4 * max(1, sum(math.hypot(k[3], k[4]) for k in self.krafter)), (sx, sy, m)
        return self

    # ---------------------------------------------------------------- utdata
    def svg(self, alt, krafter=True, facit=False):
        inre = ''.join(self.scen)
        if krafter:
            for namn, x, y, dx, dy, farg, lab, streck in self.krafter:
                inre += (f'<g data-force-origin="{x:g},{y:g}" data-force-vector="{dx:g},{dy:g}">'
                         + pil_svg(x, y, x + dx, y + dy, farg, 3.2, streck) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{farg}"/></g>')
            inre += ''.join(k[6] for k in self.krafter)
        tag = 'div' if facit else 'span'
        return (f'<{tag} class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {self.y0} {self.b} {self.h}" width="{self.b}" height="{self.h}" '
                f'role="img" aria-label="{alt}" style="max-width:100%;height:auto"><title>{alt}</title>'
                f'<rect y="{self.y0}" width="{self.b}" height="{self.h}" fill="#fff"/>{inre}</svg></{tag}>')


def klipp_polygon(pts, xa, ya, xb, yb):
    """Sutherland–Hodgman mot rektangeln [xa, xb] × [ya, yb]."""
    def kant(pts, inne, skarn):
        ut = []
        for i, q in enumerate(pts):
            p = pts[i - 1]
            if inne(q):
                if not inne(p):
                    ut.append(skarn(p, q))
                ut.append(q)
            elif inne(p):
                ut.append(skarn(p, q))
        return ut

    def x_skarn(x):
        return lambda p, q: (x, p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]))

    def y_skarn(y):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]), y)

    for inne, skarn in ((lambda q: q[0] >= xa, x_skarn(xa)), (lambda q: q[0] <= xb, x_skarn(xb)),
                        (lambda q: q[1] >= ya, y_skarn(ya)), (lambda q: q[1] <= yb, y_skarn(yb))):
        pts = kant(pts, inne, skarn)
    return pts


def klipp_linje(x1, y1, x2, y2, xa, ya, xb, yb):
    """Liang–Barsky mot rektangeln [xa, xb] × [ya, yb]."""
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x1 - xa), (dx, xb - x1), (-dy, y1 - ya), (dy, yb - y1)):
        if p == 0:
            assert q >= 0
            continue
        t = q / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
    assert t0 <= t1
    return (x1 + t0 * dx, y1 + t0 * dy), (x1 + t1 * dx, y1 + t1 * dy)


def pil_svg(x1, y1, x2, y2, farg, w=3, streckad=False):
    v = math.atan2(y2 - y1, x2 - x1)
    c, s = math.cos(v), math.sin(v)
    a = (x2 - 12 * c + 5.5 * s, y2 - 12 * s - 5.5 * c)
    b = (x2 - 12 * c - 5.5 * s, y2 - 12 * s + 5.5 * c)
    sx, sy = x2 - 11 * c, y2 - 11 * s
    d = ' stroke-dasharray="6 4"' if streckad else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" stroke="{farg}" stroke-width="{w}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="{farg}"/>')
