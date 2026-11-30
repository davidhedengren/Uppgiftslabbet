"""Ny figur till Fy1 4.760 (felrapport 2026-11-30: kraftmätarna såg ut som vikterna).

Kraftmätarna ritas som fjäderdynamometrar (rör, fjäder, skala, röd visare och avläsning i en ruta), vikterna som
mörka metallvikter. B:s fjäder är mer utdragen. Kör: python tools/fy1-figur-4760-2026-11-30.py --skriv
"""
import sys


def matare(x, langd, avlasning, namn, massa):
    """Fjäderdynamometer i x, fjäderns längd (px) visar hur mycket den dras ut."""
    top, botten = 42, 168
    d = []
    d.append(f'<path d="M{x} 30L{x} {top}" fill="none" stroke="#243447" stroke-width="2"/>')
    d.append(f'<circle cx="{x}" cy="{top + 3}" r="3" fill="none" stroke="#243447" stroke-width="2"/>')
    # rör
    d.append(f'<rect x="{x - 14}" y="{top + 6}" width="28" height="{botten - top - 6}" rx="7" fill="#f4f7fb" stroke="#243447" stroke-width="2"/>')
    # skalstreck
    for i in range(9):
        y = top + 18 + i * 11
        d.append(f'<path d="M{x - 14} {y}L{x - 8} {y}" stroke="#7a8796" stroke-width="1.2"/>')
    # fjäder
    y0, y1 = top + 14, top + 14 + langd
    n = 8
    pts = [f'{x} {y0}']
    for i in range(1, n * 2):
        pts.append(f'{x + (5 if i % 2 else -5)} {y0 + (y1 - y0) * i / (2 * n):.1f}')
    pts.append(f'{x} {y1}')
    d.append(f'<path d="M{" L".join(pts)}" fill="none" stroke="#243447" stroke-width="1.6"/>')
    # visare
    d.append(f'<path d="M{x - 12} {y1}L{x + 12} {y1}" stroke="#c0392b" stroke-width="2.5"/>')
    # stång och krok ned till vikten
    d.append(f'<path d="M{x} {y1}L{x} {botten + 14}" fill="none" stroke="#243447" stroke-width="2"/>')
    d.append(f'<path d="M{x} {botten + 14}q0 7 -6 7" fill="none" stroke="#243447" stroke-width="2"/>')
    # avläsning i en pratbubbla bredvid
    d.append(f'<path d="M{x + 14} {y1}L{x + 30} {y1}" stroke="#243447" stroke-width="1.2"/>')
    d.append(f'<rect x="{x + 30}" y="{y1 - 16}" width="62" height="30" rx="6" fill="#ffffff" stroke="#243447" stroke-width="1.5"/>')
    d.append(f'<text x="{x + 61}" y="{y1 + 6}" font-family="Arial,sans-serif" font-size="20" text-anchor="middle" fill="#243447">{avlasning}</text>')
    # vikt (metall)
    wy = botten + 24
    d.append(f'<path d="M{x - 25} {wy}L{x + 25} {wy}L{x + 36} {wy + 52}L{x - 36} {wy + 52}Z" fill="#4f5966" stroke="#243447" stroke-width="2"/>')
    d.append(f'<text x="{x}" y="{wy + 34}" font-family="Arial,sans-serif" font-size="16" text-anchor="middle" fill="#ffffff">{massa}</text>')
    d.append(f'<text x="{x - 52}" y="{wy + 34}" font-family="Arial,sans-serif" font-size="22" font-weight="bold" text-anchor="middle" fill="#243447">{namn}</text>')
    return ''.join(d)


svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 270" role="img" aria-label="Två kraftmätare hänger i '
       'ett tak. I den vänstra hänger föremål A med massan 2,0 kg, och mätaren visar 15 N. I den högra hänger föremål B '
       'med massan 4,0 kg, och mätarens visning är okänd. Fjädern i den högra mätaren är mer utdragen." '
       'style="width:100%;max-width:480px"><rect width="480" height="270" fill="white"/>'
       '<path d="M35 30L445 30" fill="none" stroke="#243447" stroke-width="3"/>'
       + matare(130, 52, '15 N', 'A', '2,0 kg') + matare(330, 92, '? N', 'B', '4,0 kg') + '</svg>')
if __name__ == '__main__':
    import json, os, re
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
    from sprakverktyg import Bank
    b = Bank('fy1')
    gammal = b.text('4.760')
    figurer = re.findall(r'<svg.*?</svg>', json.loads(gammal)['t'], flags=re.S)
    assert len(figurer) == 1
    ny = gammal
    for f in {json.dumps(figurer[0], ensure_ascii=False)[1:-1]}:
        assert f in ny
        ny = ny.replace(f, json.dumps(svg, ensure_ascii=False)[1:-1])
    json.loads(ny)
    b.byte['4.760'] = ny
    print('4.760:', gammal.count('<svg'), 'figur(er) bytta', '(skrivet)' if '--skriv' in sys.argv else '(torrkörning)')
    if '--skriv' in sys.argv:
        b.spara()
