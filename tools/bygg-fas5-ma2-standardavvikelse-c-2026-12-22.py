r"""Kvalitetslyft fas 5, Ma2c: standardavvikelse, tredje delen 4.393–4.2164 (26 uppgifter, 2026-12-22).

Samma arbetssätt som i första och andra delen (tools/bygg-fas5-ma2-standardavvikelse-a/b-2026-12-22.py).
Formeln för standardavvikelsen visas inte (Ma2, 2026-11-05). Begreppsuppgifterna får \(s\) och \(\bar x\) i
rubriken, och i 4.2154 står räkningen som matematik (\(2s=1{,}2\)) i stället för i löptext. Den långa listan i 4.455 står på två rader.
I 4.2164 står GeoGebras \(s\approx4{,}69\) i stället för \(\sqrt{22}\), som pekade mot formeln.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-standardavvikelse-c-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'standardavvikelse'
BLOCK = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
SUMMA = r'\(\text{summa}=\text{antal}\cdot\bar x\)'
MEDEL = r'\(\bar x=\dfrac{\text{summa}}{\text{antal}}\)'

GEOGEBRA = (
    (re.compile(r'Läs av medelvärdet för (.*?) på raden Medel'), r'Läs av medelvärdet \\(\\bar x\\) för \1 på raden Medel'),
    (re.compile(r'läs av Medel, s och Median'), r'läs av \\(\\bar x\\), \\(s\\) och medianen'),
    (re.compile(r'Läs av Medel och s för'), r'Läs av \\(\\bar x\\) och \\(s\\) för'),
    (re.compile(r'Läs av raden s \(Sx\) för'), r'Läs av standardavvikelsen \\(s\\) för'),
    (re.compile(r'([Ll])äs av raden s\b(?! \()'), r'\1äs av \\(s\\) på raden s'),
    (re.compile(r'([Ll])äs av raden Medel\b'), r'\1äs av \\(\\bar x\\) på raden Medel'),
    (re.compile(r'([Ll])äs av medelvärdet och s\b'), r'\1äs av medelvärdet \\(\\bar x\\) och \\(s\\)'),
    (re.compile(r'([Ll])äs av Medel och s\b'), r'\1äs av \\(\\bar x\\) och \\(s\\) på raderna Medel och s'),
    (re.compile(r'Jämför raden s\b'), r'Jämför \\(s\\) på raden s'),
    (re.compile(r'Jämför raderna σ och s\b'), r'Jämför raderna \\(\\sigma\\) och \\(s\\)'),
)


def rader(body):
    for env in ('aligned', 'gathered'):
        if body.startswith(r'\begin{%s}' % env):
            assert body.endswith(r'\end{%s}' % env), body
            rows = body[len(r'\begin{%s}' % env):-len(r'\end{%s}' % env)].split(r'\\')
            break
    else:
        rows = [body]
    ut, vl = [], None
    for r in rows:
        r = r.replace('&', '').strip()
        if r.startswith('=') and vl:
            r = vl + r
        for del1 in re.split(r'\\ \\Rightarrow\\ |\\quad\\Rightarrow\\quad ?|\\Rightarrow ?', r):
            for del2 in re.split(r',?\\qquad ?|,\\quad ?|:\\quad ?', del1):
                d = del2.strip().rstrip('.,').strip()
                if not d:
                    continue
                if '=' in d and not d.startswith('='):
                    vl = d.split('=')[0]
                ut.append(d)
    return ut


def dela_matte(s):
    return BLOCK.sub(lambda m: ''.join(mt(r) for r in rader(m.group(1))), s)


RUBRIK = re.compile(r'(<p class="facit-rubrik">)(.*?)(</p>)')


def qp(text):
    """Q1, Q3 och P90 i löptext blir \\(Q_1\\), \\(Q_3\\) och \\(P_{90}\\). Formler lämnas orörda."""
    delar = re.split(r'(\\\(.*?\\\))', text)
    return ''.join(d if d.startswith('\\(') else
                   re.sub(r'\bP(\d+)\b', r'\\(P_{\1}\\)', re.sub(r'\bQ([13])\b', r'\\(Q_\1\\)', d)) for d in delar)


def cirka(text):
    """”ungefär” blir ”cirka”. ”, alltså” blir ”, det vill säga” och ett ensamt ”alltså” blir ”därför”."""
    text = re.sub(r'\bungefär\b', 'cirka', re.sub(r'\bUngefär\b', 'Cirka', text))
    return re.sub(r' alltså\b', ' därför', text.replace(', alltså ', ', det vill säga '))


def fixa(s, par, traff):
    s = cirka(dela_matte(s))
    s = RUBRIK.sub(lambda m: m.group(1) + qp(m.group(2)) + m.group(3), s)
    for rx, ny in GEOGEBRA:
        s = rx.sub(ny, s)
    for i, (o, n) in enumerate(par):
        if o.startswith('#'):
            o, n = f'<p class="facit-rubrik">{o[1:]}</p>', f'<p class="facit-rubrik">{n}</p>'
        k = s.count(o)
        traff[i] += k
        s = s.replace(o, n)
    return s


def ny_alt(alts, par, traff):
    ut = []
    for a in alts:
        a = dict(a)
        for k in ('txt', 'kommentar'):
            if a.get(k):
                a[k] = cirka(a[k])
                for j, (o, n) in enumerate(par):
                    if not o.startswith('#') and o in a[k]:
                        traff[j] += 1
                        a[k] = a[k].replace(o, n)
        ut.append(a)
    return ut


def ny(g, *par, ledtrad=None, utan_formel=False, t=(), svar_ok=False):
    """par: (gammal, ny). En gammal text som börjar med # är en hel rubrik. Övriga par byts i facit, ledtrådar och
    alternativ. Varje par måste träffa minst en gång. ”ungefär” blir ”cirka” överallt utom i uppgiftstexten."""
    traff = [0] * len(par)
    d = dict(s=fixa(g['s'], par, traff))
    d['ledtrad'] = cirka(ledtrad and f'<p>{ledtrad}</p>' or g['ledtrad'])
    if g.get('alternativ'):
        d['alternativ'] = ny_alt(g['alternativ'], par, traff)
    if g.get('spelDelar'):
        d['delar'] = []
        for dl in g['spelDelar']:
            dd = dict(s=fixa(dl['s'], par, traff))
            if dl.get('ledtrad'):
                dd['ledtrad'] = cirka(dl['ledtrad'])
            if dl.get('alternativ'):
                dd['alternativ'] = ny_alt(dl['alternativ'], par, traff)
            d['delar'].append(dd)
    assert all(traff), (g['id'], [p_ for p_, t_ in zip(par, traff) if not t_])
    texter = [d['s'], d['ledtrad']] + [dl['s'] + dl.get('ledtrad', '') for dl in d.get('delar', [])]
    for x in texter:
        assert not re.search(r'\\q?quad|aligned|gathered|\\Rightarrow|[Aa]lltså|[Uu]ngefär|[Dd]essutom', x), \
            (g['id'], re.findall(r'.{60}(?:\\q?quad|aligned|gathered|\\Rightarrow|[Aa]lltså|[Uu]ngefär|[Dd]essutom).{30}', x))
    # Huvudfacit ska ha minst en rubrik med formel. Delfacit med bara ord får sakna den.
    assert utan_formel or re.search(r'facit-rubrik[^>]*>[^<]*\\\(', d['s']), (g['id'], 'rubrik utan formel')
    if t:
        d['t'] = g['t']
        for o, n in t:
            assert d['t'].count(o) == 1, (g['id'], o)
            d['t'] = d['t'].replace(o, n)
        assert not g.get('spelDelar'), g['id']
    return d


def u_4_393(g):
    return ny(g)


def u_4_394(g):
    return ny(g, ('#Sx är ett typiskt avstånd till medelvärdet', r'\(s\) är ett typiskt avstånd till medelvärdet \(\bar x\)'))


def u_4_395(g):
    return ny(g, ('#Vad visar standardavvikelsen?', r'Vad visar standardavvikelsen \(s\)?'))


def u_4_450(g):
    return ny(g)


def u_4_451(g):
    return ny(g)


def u_4_452(g):
    return ny(g)


def u_4_453(g):
    return ny(g)


def u_4_454(g):
    return ny(g)


def u_4_455(g):
    return ny(g, (mt(r'0,\ 0,\ 0,\ 0,\ 1,\ 1,\ 1,\ 1,\ 1,\ 1,\ 2,\ 2,\ 2,\ 3,\ 4'),
                  mt(r'0,\ 0,\ 0,\ 0,\ 1,\ 1,\ 1,\ 1,') + mt(r'1,\ 1,\ 2,\ 2,\ 2,\ 3,\ 4')))


def u_4_456(g):
    return ny(g)


def u_4_457(g):
    return ny(g)


def u_4_458(g):
    return ny(g)


def u_4_459(g):
    return ny(g)


def u_4_460(g):
    return ny(g, ('#Standardavvikelsen bygger på avstånden till medelvärdet', r'\(s\) bygger på avstånden till medelvärdet \(\bar x\)'))


def u_4_461(g):
    return ny(g)


def u_4_462(g):
    return ny(g, ('#Standardavvikelsen använder alla värden', r'Standardavvikelsen \(s\) använder alla värden'))


def u_4_463(g):
    return ny(g)


def u_4_464(g):
    return ny(g, ('#Jämför spridningen med medelvärdet', r'Jämför spridningen \(s=2\) med medelvärdet \(\bar x=20\)'))


def u_4_480(g):
    return ny(g, ('#Standardavvikelsen använder alla avstånd', r'Standardavvikelsen \(s\) använder alla avstånd till \(\bar x\)'))


def u_6_09(g):
    return ny(g)


def u_4_2152(g):
    return ny(g, ('#Alla värden förskjuts lika långt', r'Alla värden förskjuts lika långt, så \(s\) ändras inte'))


def u_4_2153(g):
    return ny(g, ('#Jämför avstånden till 6', r'Jämför avstånden till \(\bar x=6\)'))


def u_4_2154(g):
    return ny(g, ('#Avståndet mellan markeringarna', r'Avståndet mellan markeringarna är \(2s\)'),
              ('<p>15,8 − 14,6 = 1,2 cm.</p>', mt(r'15{,}8-14{,}6=1{,}2')),
              ('#Två standardavvikelser ryms mellan dem', r'Lös ut \(s\) ur \(2s=1{,}2\)'),
              ('<p>Standardavvikelsen är 1,2/2 = 0,6 cm.</p>', mt(r's=\dfrac{1{,}2}{2}=0{,}6')))


def u_4_2155(g):
    return ny(g, ('#Hitta gränsen', r'Hitta när \(s<2{,}0\)'))


def u_4_2163(g):
    return ny(g)


def u_4_2164(g):
    return ny(g, (mt(r's=\sqrt{22}\approx4{,}69'), mt(r's\approx4{,}69')))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
