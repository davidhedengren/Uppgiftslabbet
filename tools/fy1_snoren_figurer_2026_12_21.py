"""Figurer till Fy1 4.316 och 4.317 (2026-12-21)."""
import math

def tak():
    s = ['<rect width="400" height="220" fill="#fff"/>',
         '<rect x="20.0" y="8.0" width="360.0" height="12.0" rx="0" fill="#c9d0d5" stroke="#203746" stroke-width="1.6"/>']
    x = 26
    while x <= 362:
        s.append(f'<line x1="{x:.1f}" y1="8.0" x2="{x+8:.1f}" y2="0.0" stroke="#526777" stroke-width="1"/>')
        x += 14
    return s

def vinkelbage(cx, cy, theta, hoger, etikett, r=40):
    """Båge mellan taket och linan. hoger=True: taket åt höger från fästet."""
    sgn = 1 if hoger else -1
    pts = []
    for i in range(21):
        a = math.radians(theta) * i / 20
        pts.append(f'{cx + sgn*r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}')
    a = math.radians(theta) / 2
    lx, ly = cx + sgn*(r+17)*math.cos(a), cy + (r+17)*math.sin(a) + 4
    return [f'<polyline points="{" ".join(pts)}" fill="none" stroke="#b25c17" stroke-width="2"/>',
            f'<text x="{lx:.1f}" y="{ly:.1f}" fill="#b25c17" font-family="Arial,sans-serif" font-size="13" '
            f'text-anchor="middle" font-weight="bold" stroke="#fff" stroke-width="4" paint-order="stroke" '
            f'stroke-linejoin="round">{etikett}</text>']

def figur(theta, etikett, foremal, beskrivning):
    hx, hy = 200.0, 130.0
    d = (hy - 20) / math.tan(math.radians(theta))
    xl, xr = hx - d, hx + d
    s = tak()
    s.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{xl:.1f}" y2="20.0" stroke="#203746" stroke-width="2"/>')
    s.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{xr:.1f}" y2="20.0" stroke="#203746" stroke-width="2"/>')
    s += vinkelbage(xl, 20.0, theta, True, etikett)
    s += vinkelbage(xr, 20.0, theta, False, etikett)
    s += foremal
    inner = ''.join(s)
    return (f'<span class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 220" width="400" height="220" '
            f'role="img" aria-label="{beskrivning}" style="max-width:100%;height:auto"><title>{beskrivning}</title>'
            f'{inner}</svg></span>')

ljuskrona = [
    '<circle cx="200.0" cy="130.0" r="3" fill="#203746"/>',
    '<line x1="200.0" y1="130.0" x2="200.0" y2="146.0" stroke="#203746" stroke-width="2"/>',
    '<path d="M160,150 Q200,176 240,150 L232,146 L168,146 Z" fill="#f9c74f" stroke="#203746" stroke-width="1.6" stroke-linejoin="round"/>',
    '<rect x="163" y="136" width="6" height="11" fill="#fff" stroke="#203746" stroke-width="1.2"/>',
    '<rect x="197" y="136" width="6" height="11" fill="#fff" stroke="#203746" stroke-width="1.2"/>',
    '<rect x="231" y="136" width="6" height="11" fill="#fff" stroke="#203746" stroke-width="1.2"/>',
    '<text x="200.0" y="190.0" fill="#203746" font-family="Arial,sans-serif" font-size="13" text-anchor="middle" font-weight="bold">72 kg</text>',
]

sack = [
    '<circle cx="200.0" cy="130.0" r="3" fill="#203746"/>',
    '<line x1="200.0" y1="130.0" x2="200.0" y2="140.0" stroke="#203746" stroke-width="2"/>',
    '<rect x="184" y="140" width="32" height="58" rx="9" fill="#c0392b" stroke="#203746" stroke-width="1.6"/>',
    '<line x1="184" y1="152" x2="216" y2="152" stroke="#203746" stroke-width="1.2"/>',
    '<text x="228.0" y="176.0" fill="#203746" font-family="Arial,sans-serif" font-size="13" text-anchor="start" font-weight="bold">45 kg</text>',
]

FIG_4317 = figur(38, 'α', ljuskrona,
                 'En ljuskrona med massan 72 kg hänger i två linor från taket. Båda linorna bildar vinkeln α med taket.')
FIG_4316 = figur(40, '40°', sack,
                 'En boxningssäck med massan 45 kg hänger i två kedjor från taket. Båda kedjorna bildar 40° med taket.')

def pil(x1, y1, x2, y2, farg, bredd=2.4):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    bx, by = x2 - 11 * ux, y2 - 11 * uy
    px, py = -uy * 5, ux * 5
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{farg}" stroke-width="{bredd}"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{farg}"/>')

def text(x, y, t, farg='#203746', anchor='middle', stil=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{farg}" font-family="Arial,sans-serif" font-size="13" '
            f'text-anchor="{anchor}" font-weight="bold" stroke="#fff" stroke-width="4" paint-order="stroke" '
            f'stroke-linejoin="round"{stil}>{t}</text>')

def kraftfigur():
    th = math.radians(38)
    P = (180.0, 120.0); L = 110
    s = ['<rect width="360" height="215" fill="#fff"/>']
    for sgn in (-1, 1):
        tx, ty = P[0] + sgn * L * math.cos(th), P[1] - L * math.sin(th)
        s.append(f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{tx:.1f}" y2="{P[1]:.1f}" stroke="#526777" stroke-width="1.4" stroke-dasharray="5 4"/>')
        s.append(f'<line x1="{tx:.1f}" y1="{P[1]:.1f}" x2="{P[0]:.1f}" y2="{P[1]:.1f}" stroke="#526777" stroke-width="1.4" stroke-dasharray="5 4"/>')
        s.append(pil(P[0], P[1], tx, ty, '#b25c17'))
        s.append(text((P[0] + tx) / 2 - sgn * 6, (P[1] + ty) / 2 - 8, 'S', '#b25c17'))
        s.append(text(tx + sgn * 6, (P[1] + ty) / 2 + 5, 'S·sin α', '#526777', 'start' if sgn > 0 else 'end'))
    # vinkelbåge vid den högra pilen, mot vågrätt
    pts = ' '.join(f'{P[0] + 34*math.cos(th*i/16):.1f},{P[1] - 34*math.sin(th*i/16):.1f}' for i in range(17))
    s.append(f'<polyline points="{pts}" fill="none" stroke="#b25c17" stroke-width="1.6"/>')
    s.append(text(P[0] + 48, P[1] - 7, 'α', '#b25c17'))
    s.append(pil(P[0], P[1], P[0], 205, '#203746'))
    s.append(text(P[0] + 10, 192, 'F_g = mg', '#203746', 'start').replace('F_g', 'F<tspan baseline-shift="sub" font-size="10">g</tspan>'))
    s.append(f'<circle cx="{P[0]:.1f}" cy="{P[1]:.1f}" r="4" fill="#203746"/>')
    besk = 'Krafterna på ljuskronan: linkraften S i varje lina snett uppåt och tyngdkraften rakt nedåt. Varje S har den lodräta delen S·sin α.'
    return (f'<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 215" width="360" height="215" '
            f'role="img" aria-label="{besk}" style="max-width:100%;height:auto"><title>{besk}</title>{"".join(s)}</svg></div>')

FIG_4317_FACIT = kraftfigur()
