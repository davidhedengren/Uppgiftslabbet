"""Egna SVG-figurer till repetitionsbladen (ritade efter lärarens figurer, med kontrollerade mått)."""
FONT = 'font-family="Arial,sans-serif"'
INK = '#172b3a'
FYLL = '#e3edf7'


def svg(w, h, etikett, inre):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{etikett}" '
            f'style="width:100%;max-width:{w}px"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" '
            f'fill="#fff" stroke="#dce4ed"/>{inre}</svg>')


def text(x, y, s, size=15, anchor='middle', italic=False, extra=''):
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x}" y="{y}" {FONT} font-size="{size}" fill="{INK}" text-anchor="{anchor}"{st}{extra}>'
            f'{s}</text>')


def matt(x1, x2, y, etikett, italic=False, ty=-6):
    """Vågrät måttpil med ändstreck och etikett ovanför."""
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="1.3" '
            f'marker-start="url(#pil)" marker-end="url(#pil)"/>'
            f'<line x1="{x1}" y1="{y - 6}" x2="{x1}" y2="{y + 6}" stroke="{INK}" stroke-width="1.3"/>'
            f'<line x1="{x2}" y1="{y - 6}" x2="{x2}" y2="{y + 6}" stroke="{INK}" stroke-width="1.3"/>'
            + text((x1 + x2) / 2, y + ty, etikett, italic=italic))


PIL = (f'<defs><marker id="pil" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
       f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>')


def ror_abc():
    """Röret AC (12 m) med punkten B och BC = x."""
    inre = (PIL + f'<rect x="30" y="42" width="300" height="16" fill="{FYLL}" stroke="{INK}" stroke-width="1.5"/>'
            f'<line x1="250" y1="36" x2="250" y2="64" stroke="{INK}" stroke-width="1.5"/>'
            + text(30, 32, 'A') + text(250, 30, 'B') + text(330, 32, 'C')
            + matt(250, 330, 80, 'x', italic=True) + matt(30, 330, 108, '12 m'))
    return svg(360, 124, 'Ett rör AC som är 12 meter långt. Punkten B ligger på röret och sträckan BC är x meter.', inre)


def galler():
    """Rektangulärt ventilationsgaller med sidorna a och a + 5."""
    linjer = ''.join(f'<line x1="96" y1="{y}" x2="244" y2="{y}" stroke="#9fb6cc" stroke-width="1.2"/>'
                     for y in (38, 52, 66, 80, 94))
    inre = (f'<rect x="80" y="22" width="180" height="90" fill="#fff" stroke="{INK}" stroke-width="2"/>' + linjer
            + text(278, 72, 'a', italic=True, anchor='start') + text(170, 136, '<tspan font-style="italic">a</tspan> + 5'))
    return svg(340, 150, 'Ett rektangulärt ventilationsgaller med sidorna a centimeter och a plus 5 centimeter.', inre)


def rektangel(bredd, langd, etikett, w=360, h=170):
    """Rektangulär plåt med bredden (lodrät sida) och längden (vågrät sida) utskrivna."""
    inre = (f'<rect x="70" y="24" width="220" height="100" fill="{FYLL}" stroke="{INK}" stroke-width="2"/>'
            + text(300, 79, bredd, anchor='start') + text(180, 150, langd))
    return svg(w, h, etikett, inre)


def ratvinkel(x, y, dx, dy, s=10):
    """Liten rät-vinkel-markering i hörnet (x, y) med benen åt dx, dy (±1)."""
    return (f'<path d="M{x + dx * s},{y} L{x + dx * s},{y + dy * s} L{x},{y + dy * s}" fill="none" '
            f'stroke="{INK}" stroke-width="1.2"/>')


def trapets():
    """Plåtdetalj: parallelltrapets med överkant 4, sned sida 10, lodrät sida x och underkant 2x (cm).
    Ritad i skala för x = 6: underkant 12, höjd 6 och sned sida sqrt(8² + 6²) = 10."""
    k = 15
    x0, y0 = 40, 130
    inre = (f'<polygon points="{x0},{y0} {x0 + 12 * k},{y0} {x0 + 12 * k},{y0 - 6 * k} {x0 + 8 * k},{y0 - 6 * k}" '
            f'fill="{FYLL}" stroke="{INK}" stroke-width="2"/>'
            + ratvinkel(x0 + 12 * k, y0, -1, -1) + ratvinkel(x0 + 12 * k, y0 - 6 * k, -1, 1)
            + text(x0 + 10 * k, y0 - 6 * k - 8, '4') + text(x0 + 12 * k + 10, y0 - 3 * k + 5, 'x', italic=True, anchor='start')
            + text(x0 + 6 * k, y0 + 22, '2<tspan font-style="italic">x</tspan>')
            + text(x0 + 4 * k - 14, y0 - 3 * k - 4, '10', anchor='end') + text(300, 30, '(cm)', size=13))
    return svg(330, 165, 'En plåtdetalj formad som ett parallelltrapets. Överkanten är 4 cm, den sneda sidan 10 cm, '
                         'den lodräta sidan x cm och underkanten 2x cm.', inre)


def triangel_abc(va=40, vb=80, ab=180):
    """Triangel med vinklarna A = va°, B = vb° (ritad i rätt proportioner, vinklarna utan värden)."""
    import math
    vc = 180 - va - vb
    ax, ay = 40, 170
    ac = ab * math.sin(math.radians(vb)) / math.sin(math.radians(vc))
    cx, cy = ax + ac * math.cos(math.radians(va)), ay - ac * math.sin(math.radians(va))
    inre = (f'<polygon points="{ax},{ay} {ax + ab},{ay} {cx:.1f},{cy:.1f}" fill="{FYLL}" stroke="{INK}" '
            f'stroke-width="2"/>' + text(ax - 12, ay + 14, 'A') + text(ax + ab + 12, ay + 14, 'B')
            + text(round(cx, 1), round(cy - 10, 1), 'C'))
    return svg(260, 200, 'En triangulär plåt med hörnen A, B och C.', inre)


def rorstall(figurer=((1, 4), (2, 5), (3, 6)), etikett=None):
    """Rör i ett rörställ sedda från änden: (rader, rör per rad) för figur 1, 2, 3."""
    inre, x0 = '', 24
    hojd = max(r for r, _ in figurer) * 16
    for n, (rader, per) in enumerate(figurer, 1):
        b = per * 16
        for r in range(rader):
            for k in range(per):
                inre += f'<circle cx="{x0 + 8 + 16 * k}" cy="{hojd + 14 - 16 * r}" r="6.5" fill="#2f6fa8"/>'
        inre += text(x0 + b / 2, hojd + 44, f'Figur {n}', size=13)
        x0 += b + 30
    etikett = etikett or ('Rör i ett rörställ. ' + ', '.join(f'figur {n} har {r} rader med {p} rör'
                                                            for n, (r, p) in enumerate(figurer, 1)) + '.')
    return svg(x0, hojd + 58, etikett, inre)


def upphangning():
    """Rörlängder med upphängningar: 1 längd 3, 2 längder 5, 3 längder 7 upphängningar."""
    inre = ''
    for i, n in enumerate((1, 2, 3)):
        y, L = 30 + 42 * i, 64
        inre += f'<rect x="24" y="{y}" width="{n * L}" height="12" fill="{FYLL}" stroke="{INK}" stroke-width="1.2"/>'
        for k in range(1, n):
            inre += f'<line x1="{24 + k * L}" y1="{y}" x2="{24 + k * L}" y2="{y + 12}" stroke="{INK}" stroke-width="1.2"/>'
        for k in range(2 * n + 1):
            xk = 24 + k * L / 2
            inre += f'<path d="M{xk - 6},{y - 12} L{xk + 6},{y - 12} L{xk},{y - 2} z" fill="#2f6fa8"/>'
        inre += text(24 + n * L + 12, y + 11, f'{n} rörlängd' + ('er' if n > 1 else ''), size=13, anchor='start')
    return svg(330, 150, 'Rörlängder med upphängningar. En rörlängd har 3 upphängningar, två rörlängder 5 och tre '
                         'rörlängder 7.', inre)


def plat_urklipp():
    """Rektangulär plåt (x + 5) gånger (x + 3) där en rektangel 5 cm gånger 3 cm klipps bort i ett hörn.
    Ritad i skala 14 px/cm för x = 7 (12 cm gånger 10 cm)."""
    inre = (f'<polygon points="80,24 178,24 178,66 248,66 248,164 80,164" fill="{FYLL}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="178" y="24" width="70" height="42" fill="#fff" stroke="{INK}" stroke-width="1.4" '
            f'stroke-dasharray="5 4"/>'
            + text(164, 186, '<tspan font-style="italic">x</tspan> + 5') + text(72, 99, '<tspan font-style="italic">x</tspan> + 3', anchor='end')
            + text(213, 17, '5 cm', size=13) + text(256, 50, '3 cm', size=13, anchor='start'))
    return svg(320, 200, 'En rektangulär plåt med sidorna x plus 5 och x plus 3 centimeter. I ett hörn klipps en '
                         'rektangel som är 5 centimeter gånger 3 centimeter bort.', inre)
