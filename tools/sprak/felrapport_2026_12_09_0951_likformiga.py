"""Felrapport Ma2 3.473 (2026-12-09 09:51): ”Svårt att se hur triangeln är vriden …”.

3.473 och 3.474 visar två likformiga trianglar där den högra är vriden och bara vinkeln x är utsatt. Eleven måste
avgöra motsvarande hörn ur formen, och i 3.473 skiljer sig 64° och 78° för lite för att se. Nu får hörnen namn
(ABC och DEF), texten säger vilka hörn som motsvarar varandra (som i 3.692) och facit följer mallen. Svaren 78° och
34° är oförändrade.

Kör: python3 tools/sprak/felrapport_2026_12_09_0951_likformiga.py [--skriv]
"""
import json
import math
import re
import sys

BANK = 'uppgifterma2.js'
ETIKETT = ('<text x="{x:.0f}" y="{y:.0f}" font-family="Arial,sans-serif" font-size="18" font-style="italic" '
           'text-anchor="middle" fill="#172b3a">{n}</text>')
TEXT = ('<p>Trianglarna \\(ABC\\) och \\(DEF\\) är likformiga. Hörnet \\(A\\) motsvarar \\(D\\), \\(B\\) motsvarar '
        '\\(E\\) och \\(C\\) motsvarar \\(F\\).</p>')

# id: (hörnens ordning i polygonerna → namn, hörnet med x, motsvarande hörn, facitsteg, svar)
NYA = {
    '3.473': dict(
        vanster='ABC', hoger='DEF', x='F', mot='C', svar=78,
        steg2=('Vinkelsumman i triangeln \\(ABC\\) är \\(180^\\circ\\)',
               '\\angle C=180^\\circ-38^\\circ-64^\\circ=78^\\circ'),
        ledtrad='<p>Vilket hörn i triangeln \\(ABC\\) motsvarar hörnet \\(F\\), där \\(x\\) sitter? Är vinkeln där utsatt?</p>'),
    '3.474': dict(
        vanster='ABC', hoger='DEF', x='E', mot='B', svar=34, steg2=None,
        ledtrad='<p>Vilket hörn i triangeln \\(ABC\\) motsvarar hörnet \\(E\\), där \\(x\\) sitter?</p>'),
}
# Hörnordningen i den högra polygonen: 3.473 är (D, E, F) direkt. I 3.474 är polygonen (P, Q, R) med vinklarna
# 52°, 34° och 94°, alltså D, E, F i samma ordning.


def etiketter(punkter, namn, avst=17):
    cx = sum(p[0] for p in punkter) / 3
    cy = sum(p[1] for p in punkter) / 3
    ut = ''
    for (x, y), n in zip(punkter, namn):
        dx, dy = x - cx, y - cy
        L = math.hypot(dx, dy)
        ut += ETIKETT.format(x=x + avst * dx / L, y=y + avst * dy / L + 6, n=n)
    return ut


def vinklar(pkt):
    ut = []
    for i in range(3):
        p, q, r = pkt[i], pkt[(i + 1) % 3], pkt[(i + 2) % 3]
        a = (q[0] - p[0], q[1] - p[1])
        b = (r[0] - p[0], r[1] - p[1])
        c = (a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))
        ut.append(round(math.degrees(math.acos(c))))
    return ut


def facit(d):
    rad1 = (f'<li><p class="facit-rubrik">Motsvarande vinklar i likformiga trianglar är lika stora</p>'
            f'<p>Vinkeln \\(x\\) sitter i hörnet \\({d["x"]}\\), som motsvarar \\({d["mot"]}\\). Alltså är '
            f'\\(x=\\angle {d["mot"]}\\).</p></li>')
    if d['steg2']:
        rub, mat = d['steg2']
        rad2 = f'<li><p class="facit-rubrik">{rub}</p><div class="facit-matte">\\[{mat}\\]</div></li>'
    else:
        rad2 = (f'<li><p class="facit-rubrik">Läs av vinkeln \\({d["mot"]}\\) i triangeln \\(ABC\\)</p>'
                f'<p>Vinkeln vid \\({d["mot"]}\\) är utsatt: \\(\\angle {d["mot"]}={d["svar"]}^\\circ\\).</p></li>')
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + rad1 + rad2 +
            f'</ol><p class="facit-svar"><strong>Svar:</strong> \\(x={d["svar"]}^\\circ\\).</p></div>')


def main():
    skriv = '--skriv' in sys.argv
    txt = open(BANK, encoding='utf-8', newline='').read()
    bank = json.loads(txt[txt.index('['):txt.rindex(']') + 1])
    for uid, d in NYA.items():
        u = next(x for x in bank if x['id'] == uid)
        t = u['t']
        polys = re.findall(r'<polygon points="([^"]+)"', t)
        assert len(polys) == 2
        pkt = [[tuple(map(float, p.split(','))) for p in poly.split()] for poly in polys]
        vv, vh = vinklar(pkt[0]), vinklar(pkt[1])
        print(uid, 'vänster', vv, 'höger', vh)
        assert vv == vh, 'hörnen i samma ordning ska ha samma vinklar'
        i = 'DEF'.index(d['x'])
        assert vh[i] == d['svar'] and vv['ABC'.index(d['mot'])] == d['svar']
        ny_t = t.replace('<p>Trianglarna är likformiga. Bestäm vinkeln \\(x\\).</p>',
                         TEXT, 1)
        assert ny_t != t
        ny_t = ny_t.replace('</svg>', etiketter(pkt[0], 'ABC') + etiketter(pkt[1], 'DEF') + '</svg>', 1)
        ny_t = ny_t.replace('aria-label="Två likformiga trianglar med vinklar"',
                            'aria-label="Två likformiga trianglar ABC och DEF. Den högra är vriden. '
                            'Vinkeln x sitter i hörnet ' + d['x'] + '."')
        ny_t += '<p>Bestäm vinkeln \\(x\\).</p>'
        for gam, ny in ((t, ny_t), (u['s'], facit(d)), (u['ledtrad'], d['ledtrad'])):
            g = json.dumps(gam, ensure_ascii=False)
            n = json.dumps(ny, ensure_ascii=False)
            assert txt.count(g) == 1, (uid, txt.count(g))
            txt = txt.replace(g, n)
    json.loads(txt[txt.index('['):txt.rindex(']') + 1])
    if skriv:
        open(BANK, 'w', encoding='utf-8', newline='').write(txt)
        print('skrivet')


if __name__ == '__main__':
    main()
