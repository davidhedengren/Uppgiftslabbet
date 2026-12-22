r"""Kvalitetslyft fas 5, Ma2c: ladagram, första delen 4.03–4.278 (37 uppgifter, 2026-12-22).

Samma arbetssätt som i kvartiler_percentiler (tools/bygg-fas5-ma2-kvartiler-a-2026-12-22.py):
- Q1 och Q3 i rubrikerna blir \(Q_1\) och \(Q_3\).
- En rubrik per uppgift visar vad som läses av eller räknas ut, till exempel ”Lådan går från \(Q_1=10\) till
  \(Q_3=20\) minuter”, ”Kvartilavståndet \(Q_3-Q_1\) …” och ”Variationsbredden: \(\text{största}-\text{minsta}\)”.
- ”ungefär” blir ”cirka” i facit, ledtrådar och alternativ. Uppgiftstexterna är oförändrade.
- En räkning per rad.

4.194 och 4.209 läser bara av medianstrecket och har inget samband att visa i rubriken.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-ladagram-a-2026-12-22.py [--skriv]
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
        for del1 in re.split(r'\\ \\Rightarrow\\ |\\quad\\Rightarrow\\quad ?', r):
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


def u_4_03(g):
    return ny(g, ('#Lådan går från 10 till 20 minuter', r'Lådan går från \(Q_1=10\) till \(Q_3=20\) minuter'))


def u_4_12(g):
    return ny(g, ('#Lådans kanter är 11 och 19', r'Lådans kanter är \(Q_1=11\) och \(Q_3=19\)'))


def u_4_18(g):
    return ny(g, ('#Lådan går från 16 till 27 °C', r'Lådan går från \(Q_1=16\) till \(Q_3=27\) °C'))


def u_4_34(g):
    return ny(g, ('#Kvartilavståndet skiljer', r'Kvartilavståndet \(Q_3-Q_1\) skiljer'))


def u_4_42(g):
    return ny(g, ('#Lådans bredd på poängskalan', r'Lådans bredd på poängskalan: \(Q_3-Q_1\)'))


def u_4_52(g):
    return ny(g, ('#Kvartilavståndet i A', r'Kvartilavståndet i A: \(Q_3-Q_1\)'),
              ('B har kvartilavståndet 16, alltså störst spridning.', 'B har kvartilavståndet 16 och därmed störst spridning.'))


def u_4_64(g):
    return ny(g, ('#Medianen av den övre halvan', r'\(Q_3\) är medianen av den övre halvan'))


def u_4_67(g):
    return ny(g, ('#Färst 4 och flest 24 armhävningar', r'Variationsbredd \(\text{största}-\text{minsta}\): flest 24 och färst 4'))


def u_4_79(g):
    return ny(g, ('#Åtta tal: medianen är medelvärdet av fjärde och femte', r'Åtta tal: det fjärde och femte talet ska ha summan \(2\cdot11=22\)'),
              ('<p>För att få 11 måste de två mittersta talen ha summan 22.</p>',
               p('Medianen är medelvärdet av de två mittersta talen.')))


def u_4_82(g):
    return ny(g)


def u_4_88(g):
    return ny(g, ('#Lådan går från 7 till 14 timmar', r'Lådan går från \(Q_1=7\) till \(Q_3=14\) timmar'))


def u_4_103(g):
    return ny(g, ('#Klass A:s kvartilavstånd', r'Klass A:s kvartilavstånd: \(Q_3-Q_1\)'))


def u_4_108(g):
    return ny(g)


def u_4_118(g):
    return ny(g)


def u_4_125(g):
    return ny(g, ('#Kvartilerna dubbleras och avståndet med dem', r'Kvartilerna dubbleras och avståndet med dem: \(2Q_3-2Q_1=2(Q_3-Q_1)\)'))


def u_4_165(g):
    return ny(g, ('#Nio värden: det femte är medianen', r'Nio värden: medianen är värde nummer \(\dfrac{9+1}{2}=5\)'))


def u_4_166(g):
    return ny(g, ('#Kvartilavståndet mäter de mittersta 50 %', r'Kvartilavståndet \(Q_3-Q_1\) mäter de mittersta 50 %'))


def u_4_172(g):
    return ny(g, ('#Kvartilavstånden skiljer', r'Kvartilavstånden \(Q_3-Q_1\) skiljer'))


def u_4_194(g):
    return ny(g, utan_formel=True)


def u_4_209(g):
    return ny(g, utan_formel=True)


def u_4_210(g):
    return ny(g, ('#Kvartilavståndet är lådans bredd', r'Kvartilavståndet \(Q_3-Q_1\) är lådans bredd'))


def u_4_246(g):
    return ny(g)


def u_4_247(g):
    return ny(g, ('#Lådans längd är kvartilavståndet', r'Lådans längd är kvartilavståndet \(Q_3-Q_1\)'))


def u_4_265(g):
    return ny(g, ('#Variationsbredden i timmar', r'Variationsbredden: \(\text{största}-\text{minsta}\)'))


def u_4_266(g):
    return ny(g, ('#Lådans bredd i minuter', r'Lådans bredd i minuter: \(Q_3-Q_1\)'))


def u_4_267(g):
    return ny(g)


def u_4_268(g):
    return ny(g, ('#x står först och är därför minsta värdet', r'\(x\) står först och är därför minsta värdet'))


def u_4_269(g):
    return ny(g, ('#Reaktionstiderna i lådan är den mittersta hälften', r'Reaktionstiderna i lådan, mellan \(Q_1\) och \(Q_3\), är den mittersta hälften'),
              ('Det är morrhårens ändar, alltså alla värden.', 'Det är morrhårens ändar, och mellan dem ligger alla värden.'))


def u_4_270(g):
    return ny(g, ('#Mellan kvartilerna ligger hälften av kunderna', r'Mellan \(Q_1\) och \(Q_3\) ligger hälften av kunderna'))


def u_4_271(g):
    return ny(g, ('#14,0 s är nedre kvartilen i A', r'14,0 s är nedre kvartilen \(Q_1\) i A'))


def u_4_272(g):
    return ny(g, ('#Kvartilerna ur halvorna utan medianen', r'\(Q_1\) och \(Q_3\) ur halvorna utan medianen'))


def u_4_273(g):
    return ny(g)


def u_4_274(g):
    return ny(g, ('#Medianen är det åttonde av femton värden', r'Femton värden: medianen är värde nummer \(\dfrac{15+1}{2}=8\)'),
              ('<p>Q1 är det fjärde värdet (6) och Q3 det tolfte (8). Inget av dem ändras.</p>',
               p(r'\(Q_1\) är det fjärde värdet (6) och \(Q_3\) det tolfte (8). Inget av dem ändras.')),
              (mt(r'16-3=13\ \text{ i stället för }\ 13-3=10'),
               p('Variationsbredden blir') + mt(r'16-3=13') + p('i stället för') + mt(r'13-3=10')))


def u_4_275(g):
    return ny(g, ('#Minst hälften av varje undersökning är minst 8', r'Medianerna \(10\) och \(8\): minst hälften av varje undersökning är minst 8'))


def u_4_276(g):
    return ny(g, ('#Variationsbredden för båda klasserna tillsammans', r'Variationsbredden för båda klasserna tillsammans: \(\text{största}-\text{minsta}\)'))


def u_4_277(g):
    return ny(g, ('#Varje del av lådagrammet har cirka 25 % av kunderna', r'Varje del mellan minsta värdet, \(Q_1\), medianen, \(Q_3\) och största värdet har cirka 25 %'))


def u_4_278(g):
    return ny(g)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
