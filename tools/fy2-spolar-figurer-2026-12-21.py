"""Fy2, området Spolar: spolfigurer där lindningsriktningen syns (användarbeslut 2026-12-21).

Läraren tyckte att spolbilderna var otydliga och pekade ut spole 1 i Fy2 3.97 som förebild:
främre halvvarv mörka och tjocka, bakre halvvarv ljusa och tunna, utan pil ovanpå lindningen.

- 3.476–3.482: varven var lika ellipser utan fram- och baksida. De ritas om som en lindning i
  samma stil som 3.97. I 3.479 ligger järnkärnan mellan bakre och främre halvvarven.
  Pilar på ledningarna visar strömmens riktning (in upptill till vänster, ut nedtill till höger).
- 3.34, 3.63, 3.70, 3.99, 3.102: spolen är redan ritad som i 3.97, men en strömpil låg ovanpå
  mittvarvet. Pilen flyttas till den vänstra ledningen (strömmen går upp mot spolen från
  batteriets pluspol). Lindningen och fysiken är oförändrade: spolens högra ände är nordpol.
- 3.70: facit hade text om rörelsemängd som inte hör till uppgiften och skrivs om enligt
  facitmallen. ”markerad på lindningen” blir ”markerad i ledningen”.

Användning: python tools/fy2-spolar-figurer-2026-12-21.py [--skriv]
"""
import json
import math
import os
import re
import sys

ROT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FIL = os.path.join(ROT, 'uppgifter2.js')

FRAM = '#a95628'   # samma färger och linjebredder som 3.97
BAK = '#cfac91'
ELLIPSER = ['3.476', '3.477', '3.478', '3.479', '3.480', '3.481', '3.482']
PIL_PA_LEDNING = ['3.34', '3.63', '3.70', '3.99', '3.102']


def halvvarv(xa, ya, xb, yb, buk, steg=40):
    """Halvt varv från (xa, ya) till (xb, yb) som buktar buk px åt sidan (som i 3.97)."""
    pts = []
    for k in range(steg + 1):
        th = math.pi * k / steg
        x = xa + (xb - xa) * k / steg + buk * math.sin(th)
        y = (ya + yb) / 2 - (yb - ya) / 2 * math.cos(th)
        pts.append(f'{x:.3f},{y:.3f}')
    return ' '.join(pts)


def lindning(x0, x1, topp, botten, varv):
    """Lindning som börjar upptill vid x0 och slutar nedtill vid x1.
    Främre halvvarv går uppifrån och ned (buktar åt höger), bakre nedifrån och upp (buktar åt vänster),
    precis som i 3.97. Returnerar (bakre, främre) som SVG-text."""
    p = (x1 - x0) / (varv - 0.5)
    buk = 10 / 72 * (botten - topp)
    bak, fram = [], []
    for i in range(varv):
        xa = x0 + i * p
        fram.append(f'<polyline points="{halvvarv(xa, topp, xa + p / 2, botten, buk)}" fill="none" '
                    f'stroke="{FRAM}" stroke-width="3.3"/>')
        if i < varv - 1:
            bak.append(f'<polyline points="{halvvarv(xa + p / 2, botten, xa + p, topp, -buk)}" fill="none" '
                       f'stroke="{BAK}" stroke-width="2.3"/>')
    return ''.join(bak), ''.join(fram)


def ny_ellipsfigur(svg):
    ell = re.findall(r'<ellipse cx="([\d.]+)" cy="([\d.]+)" rx="9" ry="([\d.]+)" fill="none" '
                     r'stroke="#b87333" stroke-width="3.2"/>', svg)
    if not ell and FRAM in svg:
        return svg  # redan omritad
    assert len(ell) == 14, len(ell)
    x0, x1 = float(ell[0][0]), float(ell[-1][0])
    cy, ry = float(ell[0][1]), float(ell[0][2])
    # ledningarna sitter upptill vid första varvet och nedtill vid sista
    assert f'<line x1="{ell[0][0]}" y1="{cy - ry:.1f}"' in svg and f'<line x1="{ell[-1][0]}" y1="{cy + ry:.1f}"' in svg
    bak, fram = lindning(x0, x1, cy - ry, cy + ry, 11)
    forsta = svg.index('<ellipse')
    sista = svg.index('/>', svg.rindex('<ellipse')) + 2
    ny = svg[:forsta] + fram + svg[sista:]
    # bakre halvvarv direkt efter ramen, så att en järnkärna hamnar mellan bak och fram
    ram = re.search(r'<rect x="1" y="1"[^>]*/>', ny)
    return ny[:ram.end()] + bak + ny[ram.end():]


def strompilar(svg):
    """Pilar på båda ledningarna i strömmens riktning: in i spolen upptill till vänster, ut nedtill
    till höger (tillagt 2026-12-21: läraren vill att strömmens riktning syns, inte bara storleken)."""
    if 'data-strompil' in svg:
        return svg
    assert '<line x1="95.0" y1="59.0" x2="40.0" y2="59.0"' in svg
    assert '<line x1="335.5" y1="151.0" x2="400.0" y2="151.0"' in svg
    pilar = ''.join(
        f'<polygon data-strompil="1" points="{x + 7:.1f},{y:.1f} {x - 7:.1f},{y - 6:.1f} {x - 7:.1f},{y + 6:.1f}" '
        f'fill="#b54b42"/>' for x, y in ((70.0, 59.0), (372.0, 151.0)))
    return svg.replace('</svg>', pilar + '</svg>')


PIL_RE = re.compile(r'<line x1="[\d.]+" y1="92\.866" x2="[\d.]+" y2="[\d.]+" stroke="#223047" stroke-width="2\.8"/>'
                    r'<polygon points="[^"]*" fill="#223047"/>'
                    r'<text x="[\d.]+" y="175\.00" font-family="Arial, sans-serif" font-size="17" fill="#223047" '
                    r'text-anchor="middle">I</text>')


def flytta_pil(svg, uid):
    if not PIL_RE.search(svg) and 'text-anchor="end">I' in svg:
        return svg  # redan flyttad
    assert len(PIL_RE.findall(svg)) == 1, uid
    svg = PIL_RE.sub('', svg)
    m = re.search(r'<polyline points="[\d.]+,66\.000 ([\d.]+),66\.000 \1,225\.000 220\.000,225\.000"', svg)
    xl = float(m.group(1))
    etikett = 'I'
    if uid == '3.34':
        gammal = ('<text x="70.00" y="181.00" font-family="Arial, sans-serif" font-size="15" fill="#223047" '
                  'text-anchor="middle">2,0 A</text>')
        assert gammal in svg
        svg = svg.replace(gammal, '')
        etikett = 'I = 2,0 A'
    pil = (f'<polygon points="{xl:.1f},138.0 {xl - 6:.1f},152.0 {xl + 6:.1f},152.0" fill="#223047"/>'
           f'<text x="{xl - 9:.1f}" y="157.00" font-family="Arial, sans-serif" font-size="17" fill="#223047" '
           f'text-anchor="end">{etikett}</text>')
    return svg.replace('</svg>', pil + '</svg>')


FACIT_370 = (
    '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
    '<li><p class="facit-rubrik">Följ strömmen från batteriets pluspol in i spolen</p>'
    '<p>Strömmen går upp i den vänstra ledningen och in i spolens vänstra ände. '
    'På varvens framsida (de mörka trådarna) går strömmen nedåt.</p></li>'
    '<li><p class="facit-rubrik">Högerhandsregeln för en spole: fingrarna följer strömmen, tummen pekar mot nordpolen</p>'
    '<p>Tummen pekar åt höger. Fältet inne i spolen pekar åt höger, så spolens högra ände är en nordpol.</p></li>'
    '<li><p class="facit-rubrik">Olika poler attraherar varandra</p>'
    '<p>Spolens högra ände är en nordpol och vetter mot magnetens vänstra ände, som är en sydpol.</p></li>'
    '</ol><p class="facit-svar"><strong>Svar:</strong> Magneten dras mot spolen.</p></div>')


def objekt_span(raw, uid):
    """Start och slut för uppgiftens objekt i den råa filen (två formateringar förekommer)."""
    nyckel = f'"id": "{uid}",'
    assert raw.count(nyckel) == 1, uid
    p = raw.index(nyckel)
    a2, a0 = raw.rfind('\n  {\n', 0, p), raw.rfind('\n{\n', 0, p)
    if a2 > a0:
        return a2, raw.index('\n  }', p)
    return a0, raw.index('\n}', p)


def esc(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def main():
    skriv = '--skriv' in sys.argv
    raw = open(FIL, encoding='utf-8', newline='').read()
    bank = json.loads(raw[raw.index('['):raw.rindex(']') + 1])
    d = {u['id']: u for u in bank}
    byten = []
    for uid in ELLIPSER + PIL_PA_LEDNING:
        u = d[uid]
        svgs = re.findall(r'<svg.*?</svg>', u['t'], re.S)
        assert len(svgs) == 1 and json.dumps(u, ensure_ascii=False).count('<svg') == 1, uid
        gammal = svgs[0]
        ny = strompilar(ny_ellipsfigur(gammal)) if uid in ELLIPSER else flytta_pil(gammal, uid)
        byten.append((uid, gammal, ny))
    u = d['3.70']
    byten.append(('3.70', 'Strömriktningen är markerad på lindningen.', 'Strömriktningen är markerad i ledningen.'))
    byten.append(('3.70', u['s'], FACIT_370))
    for uid, gammal, ny in byten:
        eg, en = esc(gammal), esc(ny)
        a, b = objekt_span(raw, uid)
        del_ = raw[a:b]
        if eg == en or (eg not in del_ and en in del_):
            continue  # redan bytt
        if del_.count(eg) != 1:
            raise SystemExit(f'{uid}: hittar {del_.count(eg)} förekomster')
        raw = raw[:a] + del_.replace(eg, en) + raw[b:]
        print(f'{uid}: ändrad')
    if skriv:
        open(FIL, 'w', encoding='utf-8', newline='').write(raw)
        print('skrivet')


if __name__ == '__main__':
    main()
