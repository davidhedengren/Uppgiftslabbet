"""Felrapporter Uppgiftslabbet 2026-12-01 08:48 (Ma2).

- 2.315: f(x)=x^2-8x+13 gav nollställena 4±√3 med pq-formeln, trots
  miniräknare: false. Ny funktion x^2-8x+12 (nollställen 2 och 6) och facit
  med pq-formeln, symmetrilinje mitt emellan och f(4). Kvadratkomplettering
  står kvar som alternativ.
- 2.06, 2.83, 2.107: grafavläsning, miniräknare: false.
- Graferna från samma generator som 2.06 (11 st.) och 2.107: mörkare rutnät
  som syns vid kopiering, inga prickar eller punktetiketter (de avslöjade
  nollställen och vertex), kurvan klipps vid rutnätets kant.

Körs från repots rot: python tools/felrapporter-ul-2026-12-01-0848.py
"""
import json
import re

FIL = 'uppgifterma2.js'
src = open(FIL, encoding='utf-8', newline='').read()

GRAF_IDS = ['2.06', '2.47', '2.83', '2.86', '2.105', '2.107', '2.145',
            '2.244', '2.325', '2.331', '2.332', '2.506']
RAKNARE_AV = ['2.06', '2.83', '2.107']
RUTNAT = '#A29EA8'


def hitta(src, uid):
    m = re.search(r'\{\s*"id":\s*"%s"' % re.escape(uid), src)
    assert m, uid
    start = m.start()
    obj, slut = json.JSONDecoder().raw_decode(src, start)
    gammal = src[start:slut]
    kompakt = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    if kompakt == gammal:
        return start, slut, obj, lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    if json.dumps(obj, ensure_ascii=False) == gammal:
        return start, slut, obj, lambda o: json.dumps(o, ensure_ascii=False)
    radstart = src.rfind('\n', 0, start) + 1
    indrag = src[radstart:start]
    assert indrag.strip() == '', (uid, indrag)
    pretty = json.dumps(obj, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)
    assert pretty == gammal, uid + ': okänt format'
    return start, slut, obj, lambda o: json.dumps(o, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)


def fixa_svg(sv, klipp_id):
    farg = 'E7E6EA' if 'stroke="#E7E6EA"' in sv else 'E4E3E6'
    linjer = re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#%s"/>' % farg, sv)
    assert len(linjer) >= 8, klipp_id
    xs = [float(v) for l in linjer for v in (l[0], l[2])]
    ys = [float(v) for l in linjer for v in (l[1], l[3])]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    ny = re.sub(r'(<line [^>]*?)stroke="#%s"/>' % farg,
                r'\1stroke="%s" stroke-width="1.2"/>' % RUTNAT, sv)
    # prickar och deras etiketter
    ny, n_pr = re.subn(r'<circle cx="[\d.]+" cy="[\d.]+" r="4(?:\.3)?" fill="#2A5D9E"/>'
                       r'(?:<text [^>]*font-size="(?:11|13\.75|16\.5)"[^>]*>[^<]*</text>)?', '', ny)
    assert n_pr == 3, (klipp_id, n_pr)
    # 2.107: vertexetiketten T står efter prickarna
    ny, n_t = re.subn(r'<text x="[\d.]+" y="[\d.]+" font-family="IBM Plex Mono,monospace" font-size="13\.26">T</text>', '', ny)
    assert '#2A5D9E' not in ny, klipp_id
    # klipp kurvan vid rutnätet
    defs = ('<defs><clipPath id="%s"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f"/></clipPath></defs>'
            % (klipp_id, x0, y0, x1 - x0, y1 - y0))
    ny = re.sub(r'(<svg [^>]*>)', r'\1' + defs, ny, count=1)
    ny, n_p = re.subn(r'<path (d="[^"]*" fill="none" stroke="#B43123" stroke-width="2.8")/>',
                      r'<path \1 clip-path="url(#%s)"/>' % klipp_id, ny)
    assert n_p == 1, (klipp_id, n_p)
    return ny


def byt_svg_overallt(v, karta):
    if isinstance(v, str):
        for g, n in karta.items():
            v = v.replace(g, n)
        return v
    if isinstance(v, list):
        return [byt_svg_overallt(x, karta) for x in v]
    if isinstance(v, dict):
        return {k: byt_svg_overallt(x, karta) for k, x in v.items()}
    return v


# ---------- 2.315 ----------
def graf_2315():
    # x i [-0.5, 8.5], y i [-5.5, 5.5]
    W, H, L, R, T, B = 320, 230, 30, 310, 12, 212
    def X(x): return L + (x + 0.5) / 9 * (R - L)
    def Y(y): return T + (5.5 - y) / 11 * (B - T)
    d = []
    for i in range(0, 161):
        x = -0.5 + 9 * i / 160
        y = x * x - 8 * x + 12
        d.append(('M' if i == 0 else 'L') + ' %.1f %.1f' % (X(x), Y(y)))
    delar = ['<svg width="%d" height="%d" viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
             'aria-label="Parabeln y = x² − 8x + 12 med nollställena 2 och 6, symmetrilinjen x = 4 och minimipunkten (4, −4)">' % (W, H, W, H),
             '<defs><clipPath id="ma2-2-315-klipp"><rect x="%d" y="%d" width="%d" height="%d"/></clipPath></defs>' % (L, T, R - L, B - T),
             '<rect x="1" y="1" width="%d" height="%d" rx="10" fill="#fff" stroke="#E4E3E6"/>' % (W - 2, H - 2)]
    for x in range(0, 9):
        delar.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1"/>' % (X(x), T, X(x), B, RUTNAT))
    for y in range(-5, 6):
        delar.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1"/>' % (L, Y(y), R, Y(y), RUTNAT))
    delar.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#2B2527" stroke-width="2"/>' % (L, Y(0), R, Y(0)))
    delar.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#2B2527" stroke-width="2"/>' % (X(0), T, X(0), B))
    f = 'font-family="IBM Plex Mono,monospace"'
    for x in (2, 6, 8):
        delar.append('<text x="%.1f" y="%.1f" text-anchor="middle" %s font-size="12" stroke="#fff" stroke-width="3" paint-order="stroke">%d</text>' % (X(x), Y(0) + 15, f, x))
    for y in (-4, 4):
        delar.append('<text x="%.1f" y="%.1f" text-anchor="end" %s font-size="12" stroke="#fff" stroke-width="3" paint-order="stroke">%s</text>' % (X(0) - 5, Y(y) + 4, f, '−4' if y < 0 else '4'))
    delar.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#2A5D9E" stroke-width="2" stroke-dasharray="6 4"/>' % (X(4), T, X(4), B))
    delar.append('<path d="%s" fill="none" stroke="#B43123" stroke-width="2.8" clip-path="url(#ma2-2-315-klipp)"/>' % ' '.join(d))
    for x, y in ((2, 0), (6, 0), (4, -4)):
        delar.append('<circle cx="%.1f" cy="%.1f" r="4" fill="#2B2527"/>' % (X(x), Y(y)))
    delar.append('<text x="%.1f" y="%.1f" %s font-size="13" fill="#2A5D9E" stroke="#fff" stroke-width="3" paint-order="stroke">x = 4</text>' % (X(4) + 6, Y(4.6), f))
    delar.append('<text x="%.1f" y="%.1f" %s font-size="13" stroke="#fff" stroke-width="3" paint-order="stroke">(4, −4)</text>' % (X(4) + 7, Y(-4) + 17, f))
    delar.append('</svg>')
    return ''.join(delar)


T_2315 = '<p>Bestäm symmetrilinje och minsta värde för \\(f(x)=x^2-8x+12\\).</p>'
S_2315 = (
    '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
    '<li><p class="facit-rubrik">Nollställena med pq-formeln: \\(x=-\\frac p2\\pm\\sqrt{\\left(\\frac p2\\right)^2-q}\\)</p>'
    '<p>Lös \\(x^2-8x+12=0\\). Här är \\(p=-8\\) och \\(q=12\\).</p>'
    '<div class="facit-matte">\\[\\begin{aligned}x&amp;=4\\pm\\sqrt{4^2-12}\\\\&amp;=4\\pm\\sqrt4\\\\&amp;=4\\pm2\\end{aligned}\\]</div>'
    '<p>Nollställena är \\(x_1=2\\) och \\(x_2=6\\).</p></li>'
    '<li><p class="facit-rubrik">Symmetrilinjen går mitt emellan nollställena 2 och 6</p>'
    '<div class="facit-matte">\\[x=\\frac{2+6}{2}=4\\]</div></li>'
    '<li><p class="facit-rubrik">Det minsta värdet är \\(f(4)\\), på symmetrilinjen</p>'
    '<p>Koefficienten framför \\(x^2\\) är positiv, så parabeln är uppåtvänd och har sin lägsta punkt på symmetrilinjen.</p>'
    '<div class="facit-matte">\\[\\begin{aligned}f(4)&amp;=4^2-8\\cdot4+12\\\\&amp;=16-32+12\\\\&amp;=-4\\end{aligned}\\]</div>'
    '<span class="fig smal">' + graf_2315() + '</span></li>'
    '<li><p class="facit-rubrik">Alternativ: kvadratkomplettera till \\((x-4)^2-4\\)</p>'
    '<div class="facit-matte">\\[x^2-8x+12=(x-4)^2-16+12=(x-4)^2-4\\]</div>'
    '<p>Kvadraten är som minst 0 när \\(x=4\\), och då är \\(f(4)=-4\\).</p></li>'
    '</ol><p class="facit-svar"><strong>Svar:</strong> Symmetrilinjen är \\(x=4\\) och det minsta värdet är \\(-4\\).</p></div>'
)
LEDTRAD_2315 = ('<p>Bestäm först nollställena. Symmetrilinjen går mitt emellan dem, '
                'och där har funktionen sitt minsta värde.</p>')

andrade = set()
# Bearbeta i fallande position så att index inte förskjuts
poster = []
for uid in set(GRAF_IDS) | set(RAKNARE_AV) | {'2.315'}:
    start, slut, obj, dumpa = hitta(src, uid)
    poster.append((start, slut, uid, obj, dumpa))
poster.sort(reverse=True)

for start, slut, uid, obj, dumpa in poster:
    ny = json.loads(json.dumps(obj))
    if uid in GRAF_IDS:
        svgs = set(re.findall(r'<svg[\s\S]*?</svg>', ny['t']))
        assert len(svgs) == 1, uid
        g = svgs.pop()
        karta = {g: fixa_svg(g, 'ma2-%s-klipp' % uid.replace('.', '-'))}
        ny = byt_svg_overallt(ny, karta)
        assert g not in json.dumps(ny, ensure_ascii=False), uid
    if uid in RAKNARE_AV:
        assert ny['miniräknare'] is True and ny['geogebra'] is False, uid
        ny['miniräknare'] = False
    if uid == '2.315':
        assert ny['t'] == '<p>Bestäm symmetrilinje och minsta värde för \\(f(x)=x^2-8x+13\\).</p>'
        assert ny['rättSvar'] == ['x=4', -3]
        ny['t'] = T_2315
        ny['s'] = S_2315.replace('&amp;', '&')
        ny['rättSvar'] = ['x=4', -4]
        ny['ledtrad'] = LEDTRAD_2315
    for k in ('rättSvar', 'tolerans', 'svarstyp', 'svarFormat'):
        if uid != '2.315':
            assert ny.get(k) == obj.get(k), (uid, k)
    assert ny != obj, uid
    src = src[:start] + dumpa(ny) + src[slut:]
    andrade.add(uid)

b = json.loads(src[src.index('['):src.rindex(']') + 1])
assert '<p></p>' not in src or src.count('<p></p>') == open(FIL, encoding='utf-8').read().count('<p></p>')
open(FIL, 'w', encoding='utf-8', newline='').write(src)
print('Ändrade:', sorted(andrade, key=lambda u: [int(x) for x in u.split('.')]))
