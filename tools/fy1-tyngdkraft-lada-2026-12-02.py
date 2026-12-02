"""Fy1 3.634, 3.635, 3.673, 3.714, 3.716: tyngdkraften i lådans tyngdpunkt (felrapport Uppgiftslabbet 2026-12-02 08:58,
”tyngdkraften är felplacerad”).

Figurerna har en låda (44 × 34) som roteras kring mitten av sin underkant, som ligger på planet. Generatorn placerade
pilen i x = p_x + 17·sin θ i stället för p_x − 17·sin θ, så pilen började mot uppförsidan av lådan. Här räknas
tyngdpunkten ut från lådans rotation, och pilen, pilspetsen och mg-etiketten flyttas vågrätt till den. Inget annat
ändras. Övriga figurer med lutande plan och tyngdkraft i Fy1/Fy2 är kontrollerade och har pilen rätt placerad.

  python tools/fy1-tyngdkraft-lada-2026-12-02.py [--skriv]
"""
import json
import math
import re
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parent.parent / 'uppgifter.js'
IDS = ['3.634', '3.635', '3.673', '3.714', '3.716']
Q = r'\\?"'
LADA = re.compile(r'<g transform=' + Q + r'rotate\((-?[\d.]+) ([\d.]+) ([\d.]+)\)' + Q + r'><rect x=' + Q + r'([\d.]+)'
                  + Q + r' y=' + Q + r'([\d.]+)' + Q + r' width=' + Q + r'([\d.]+)' + Q + r' height=' + Q + r'([\d.]+)')


def tyngdpunkt(svg):
    a, px, py, x, y, w, h = map(float, LADA.search(svg).groups())
    r = math.radians(a)
    dx, dy = x + w / 2 - px, y + h / 2 - py
    return px + dx * math.cos(r) - dy * math.sin(r), py + dx * math.sin(r) + dy * math.cos(r)


def flytta(svg):
    tx, ty = tyngdpunkt(svg)
    m = re.search(r'<line x1=' + Q + r'([\d.]+)' + Q + r' y1=' + Q + r'([\d.]+)', svg)
    gx, gy = float(m.group(1)), float(m.group(2))
    if abs(gx - tx) < 0.06:
        return svg  # redan rättad
    assert abs(gy - ty) < 0.2 and 3 < gx - tx < 25, (gx, tx, gy, ty)
    d = tx - gx
    fx = lambda v: '%.1f' % (float(v) + d)
    # pilens linje: x1 och x2
    svg = re.sub(r'(<line x1=' + Q + r')([\d.]+)(' + Q + r' y1=' + Q + r'[\d.]+' + Q + r' x2=' + Q + r')([\d.]+)',
                 lambda k: k.group(1) + fx(k.group(2)) + k.group(3) + fx(k.group(4)), svg, count=1)
    # pilspetsen: polygonen direkt efter linjen
    i = svg.index('<polygon', svg.index('<line x1='))
    j = svg.index('>', i)
    spets = re.sub(r'([\d.]+),([\d.]+)', lambda k: fx(k.group(1)) + ',' + k.group(2), svg[i:j])
    svg = svg[:i] + spets + svg[j:]
    # mg-etiketten: vit bakgrundsruta och text
    m = re.search(r'<rect x=' + Q + r'([\d.]+)' + Q + r'(?:(?!<rect).)*?<text x=' + Q + r'([\d.]+)' + Q
                  + r'(?:(?!</text>).)*>mg</text>', svg)
    assert m, 'mg-etikett saknas'
    etikett = svg[m.start():m.end()]
    etikett = etikett.replace(m.group(1), fx(m.group(1)), 1)
    k = etikett.index('<text x=')
    etikett = etikett[:k] + etikett[k:].replace(m.group(2), fx(m.group(2)), 1)
    svg = svg[:m.start()] + etikett + svg[m.end():]
    return svg


def main():
    src = FIL.read_text(encoding='utf-8')
    fore = {q['id']: q for q in json.loads(src[src.index('['):src.rindex(']') + 1])}
    dec, pos, delar, sist = json.JSONDecoder(), src.index('[') + 1, [], 0
    while True:
        while src[pos] in ' \n\r\t,':
            pos += 1
        if src[pos] == ']':
            break
        obj, slut = dec.raw_decode(src, pos)
        if obj['id'] in IDS:
            span = src[pos:slut]
            ny, n = re.subn(r'<svg\b(?:(?!</svg>).)*</svg>', lambda k: flytta(k.group(0)) if LADA.search(k.group(0))
                            else k.group(0), span, flags=re.S)
            delar += [src[sist:pos], ny]
            sist = slut
        pos = slut
    ny_src = ''.join(delar) + src[sist:]
    efter = {q['id']: q for q in json.loads(ny_src[ny_src.index('['):ny_src.rindex(']') + 1])}
    for i in fore:
        if i not in IDS:
            assert fore[i] == efter[i], i
        else:
            assert {k: v for k, v in fore[i].items() if k != 't'} == {k: v for k, v in efter[i].items() if k != 't'}, i
            for sv in re.findall(r'<svg[\s\S]*?</svg>', efter[i]['t']):
                tx, ty = tyngdpunkt(sv)
                lx = float(re.search(r'<line x1="([\d.]+)"', sv).group(1))
                assert abs(lx - tx) < 0.06, (i, lx, tx)
                print(i, 'tyngdpunkt (%.1f, %.1f), pilen börjar i x = %.1f' % (tx, ty, lx))
    if '--skriv' in sys.argv:
        FIL.write_text(ny_src, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
