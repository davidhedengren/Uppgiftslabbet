r"""Kvalitetslyft fas 5, Ma2c: ladagram, andra delen 4.282–4.2147 (37 uppgifter, 2026-12-22).

Samma arbetssätt som i första delen (tools/bygg-fas5-ma2-ladagram-a-2026-12-22.py): \(Q_1\), \(Q_3\),
\(Q_3-Q_1\) och variationsbredden i rubrikerna, ”cirka” i facit, ledtrådar och alternativ och en räkning per rad.
`rader` delar nu också \Rightarrow utan mellanslag (4.360).

4.297 (para ihop histogram och lådagram), 4.2032, 4.2085, 4.2144 och 4.2147 är rena tolkningar eller avläsningar och har
inget samband att visa i rubriken.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-ladagram-b-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'ladagram'
BLOCK = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
SUMMA = r'\(\text{summa}=\text{antal}\cdot\bar x\)'
MEDEL = r'\(\bar x=\dfrac{\text{summa}}{\text{antal}}\)'

GEOGEBRA = (
    (re.compile(r'Läs av medelvärdet för (.*?) på raden Medel'), r'Läs av medelvärdet \\(\\bar x\\) för \1 på raden Medel'),
    (re.compile(r'läs av Medel, s och Median'), r'läs av \\(\\bar x\\), \\(s\\) och medianen'),
    (re.compile(r'Läs av Medel och s för'), r'Läs av \\(\\bar x\\) och \\(s\\) för'),
    (re.compile(r'Läs av raden s \(Sx\) för'), r'Läs av standardavvikelsen \\(s\\) för'),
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
            for del2 in re.split(r',?\\qquad ?|,\\quad ?', del1):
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
    return re.sub(r'\bungefär\b', 'cirka', re.sub(r'\bUngefär\b', 'Cirka', text))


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


def u_4_282(g):
    return ny(g, ('#Låsta värden', r'Låsta värden: \(v_1\), \(v_{11}\), \(v_{21}\) och kvartilernas par'),
              (mt(r'2+3\cdot5+2\cdot5+4\cdot9+9+4\cdot14+2\cdot14+3\cdot20+20=236'),
               mt(r'2+3\cdot5+2\cdot5+4\cdot9+9=72') + mt(r'4\cdot14+2\cdot14+3\cdot20+20=164') + mt(r'72+164=236')),
              (mt(r'2+3\cdot2+2\cdot5+4\cdot5+9+4\cdot9+2\cdot14+3\cdot14+20=173'),
               mt(r'2+3\cdot2+2\cdot5+4\cdot5+9=47') + mt(r'4\cdot9+2\cdot14+3\cdot14+20=126') + mt(r'47+126=173')))


def u_4_294(g):
    return ny(g, ('#Nedre kvartilen i B ligger mellan värde 10 och 11', r'\(Q_1\) i B ligger mellan värde 10 och 11'))


def u_4_296(g):
    return ny(g, (mt(r'6,\ 7,\ 8,\ 9,\ 9,\ \mathbf{10},\ \mathbf{11},\ 12,\ 12,\ 13,\ 14,\ 15'),
                  mt(r'6,\ 7,\ 8,\ 9,\ 9,\ \mathbf{10},') + mt(r'\mathbf{11},\ 12,\ 12,\ 13,\ 14,\ 15')),
              (mt(r'6,\ 7,\ 8,\ 9,\ 9,\ 10:\quad Q_1=\frac{8+9}{2}=8{,}5'),
                  mt(r'6,\ 7,\ 8,\ 9,\ 9,\ 10') + mt(r'Q_1=\frac{8+9}{2}=8{,}5')),
              (mt(r'11,\ 12,\ 12,\ 13,\ 14,\ 15:\quad Q_3=\frac{12+13}{2}=12{,}5'),
               mt(r'11,\ 12,\ 12,\ 13,\ 14,\ 15') + mt(r'Q_3=\frac{12+13}{2}=12{,}5')))


def u_4_297(g):
    return ny(g, utan_formel=True)


def u_4_305(g):
    return ny(g, ('Det nya talet hamnar alltså mellan', 'Det nya talet hamnar därför mellan'))


def u_4_316(g):
    return ny(g, ('#Bredden på A:s och B:s lådor', r'Kvartilavstånden \(Q_3-Q_1\): bredden på A:s och B:s lådor'))


def u_4_356(g):
    return ny(g, ('#Föreningarnas lådor är lika breda', r'Kvartilavstånden \(Q_3-Q_1\) är lika stora'),
              ('#Morrhårens ändar', r'Variationsbredden: \(\text{största}-\text{minsta}\)'))


def u_4_357(g):
    return ny(g, ('#Företagens lådor: 30–50 och 20–60 minuter', r'Kvartilavstånden \(Q_3-Q_1\): lådorna 30–50 och 20–60 minuter'))


def u_4_359(g):
    return ny(g, ('#Största värdet ur variationsbredden', r'Största värdet ur variationsbredden: \(\text{minsta}+40\)'),
              ('#Övre kvartilen ur kvartilavståndet', r'Övre kvartilen ur kvartilavståndet: \(Q_3=Q_1+15\)'))


def u_4_360(g):
    return ny(g)


def u_4_361(g):
    return ny(g, ('#Material A: läs av raden Medel', r'Material A: läs av \(\bar x\) på raden Medel'))


def u_4_362(g):
    return ny(g, ('#Undersök nedre kvartilen', r'Undersök nedre kvartilen \(Q_1\)'))


def u_6_11(g):
    return ny(g, ('#Lådans bredd i dagar', r'Kvartilavståndet \(Q_3-Q_1\): lådans bredd i dagar'))


def u_4_2032(g):
    return ny(g, utan_formel=True)


def u_4_2033(g):
    return ny(g, ('#Lådan innehåller den mittersta hälften', r'Lådan, från \(Q_1\) till \(Q_3\), innehåller den mittersta hälften'))


def u_4_2034(g):
    return ny(g, ('#Kvartilavstånd = lådans bredd', r'Lådornas bredd är kvartilavståndet \(Q_3-Q_1\)'))


def u_4_2035(g):
    return ny(g, ('#Median, variationsbredd och kvartilavstånd för båda skolorna', r'Median, variationsbredd och kvartilavstånd \(Q_3-Q_1\) för båda skolorna'))


def u_4_2036(g):
    return ny(g, ('#x är det minsta värdet', r'\(x\) är det minsta värdet'), ('#y ur medianen', r'\(y\) ur medianen'))


def u_4_2037(g):
    return ny(g)


def u_4_2038(g):
    return ny(g, ('#Kvartilerna ur halvorna med sex hopp', r'\(Q_1\) och \(Q_3\) ur halvorna med sex hopp'))


def u_4_2039(g):
    return ny(g, ('#Mellan medianen och övre kvartilen ligger en fjärdedel', r'Mellan medianen och \(Q_3\) ligger en fjärdedel'))


def u_4_2040(g):
    return ny(g, ('#Kontrollera medianen och kvartilerna', r'Kontrollera medianen, \(Q_1\) och \(Q_3\)'))


def u_4_2041(g):
    return ny(g, ('#Dyraste minus billigaste priset', r'Variationsbredd \(\text{största}-\text{minsta}\): dyraste minus billigaste priset'))


def u_4_2080(g):
    return ny(g, ('#Längsta minus kortaste gäddan', r'Variationsbredd \(\text{största}-\text{minsta}\): längsta minus kortaste gäddan'))


def u_4_2081(g):
    return ny(g, ('#33 poäng är lådans högra kant', r'33 poäng är lådans högra kant, \(Q_3\)'))


def u_4_2082(g):
    return ny(g)


def u_4_2083(g):
    return ny(g, ('#Kvartilerna ur två halvor med sex värden', r'\(Q_1\) och \(Q_3\) ur två halvor med sex värden'))


def u_4_2085(g):
    return ny(g, utan_formel=True)


def u_4_2139(g):
    return ny(g, ('#Lådans vänstra kant', r'Lådans vänstra kant är \(Q_1\)'))


def u_4_2140(g):
    return ny(g, ('#Lådans bredd i slag per minut', r'Kvartilavståndet \(Q_3-Q_1\) i slag per minut'))


def u_4_2141(g):
    return ny(g)


def u_4_2142(g):
    return ny(g, ('#Mittenvärdet bland de fem längsta', r'\(Q_3\) är mittenvärdet bland de fem längsta'))


def u_4_2143(g):
    return ny(g)


def u_4_2144(g):
    return ny(g, utan_formel=True)


def u_4_2145(g):
    return ny(g)


def u_4_2146(g):
    return ny(g, ('#36 poäng i A', r'36 poäng är \(Q_3\) i A'))


def u_4_2147(g):
    return ny(g, utan_formel=True)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
