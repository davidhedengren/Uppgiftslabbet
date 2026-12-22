r"""Kvalitetslyft fas 5, Ma2c: normalfordelat_material, andra delen 4.254–4.2151 (37 uppgifter, 2026-12-22).

Samma arbetssätt som i första delen (tools/bygg-fas5-ma2-normalfordelat-a-2026-12-22.py): kalkylatorrubrikerna
får \(\mu\) och \(\sigma\), ”cirka” i facit, ledtrådar och alternativ och en räkning per rad.

Facit utan rubriker (4.475–4.479) får rubriker med `med_rub`. 6.10 var ett facit utan steglista och skrivs om
med två steg (\(\mu\pm\sigma\) och 68 %-regeln). 4.475, 4.476 och 4.2048 handlar om att känna igen
klockformen och har inget samband att visa i rubriken.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-normalfordelat-b-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'normalfordelat_material'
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


KALK = re.compile(r'Ställ in GeoGebras sannolikhetskalkylator|Öppna (?:GeoGebras )?[Ss]annolikhetskalkylatorn?\b|'
                  r'Ange normalfördelningen i GeoGebra|Öppna sannolikhetskalkylatorn i GeoGebra|'
                  r'Läs av (?:jämförelsegränsen|en jämförelsegräns|gränsen|gränserna) (?:i|med) GeoGebra|'
                  r'Använd en jämförelsefördelning i GeoGebra|Bestäm den tidigare andelen i GeoGebra')
LI = re.compile(r'<li><p class="facit-rubrik">(.*?)</p>(.*?)</li>', re.S)
MU_SIGMA = (re.compile(r'μ\s*=\s*(−?[\d ,]*\d)\s*(?:och|,)\s*(?:en tillfällig\s+)?σ\s*=\s*([\d ,]*\d)'),
            re.compile(r'medelvärdet\s+(−?[\d ,]*\d)\s+och\s+standardavvikelsen\s+([\d ,]*\d)'))


def tal(x):
    return x.replace('−', '-').replace(' ', r'\,').replace(',', '{,}').replace(r'\{,}', r'\,')


def kalk(s):
    """Rubriken där sannolikhetskalkylatorn ställs in får fördelningens μ och σ ur steget."""
    def byt(m):
        rubrik, kropp = m.group(1), m.group(2)
        if '\\(' in rubrik or not KALK.search(rubrik):
            return m.group(0)
        ren = re.sub(r'<[^>]+>', ' ', kropp)
        for rx in MU_SIGMA:
            v = rx.search(ren)
            if v:
                ny_ = f'{rubrik}: \\(\\mu={tal(v.group(1))}\\), \\(\\sigma={tal(v.group(2))}\\)'
                return m.group(0).replace(f'<p class="facit-rubrik">{rubrik}</p>', f'<p class="facit-rubrik">{ny_}</p>', 1)
        return m.group(0)
    return LI.sub(byt, s)


RUB_MU = (
    (re.compile(r'μ = (\d[\d,]*) och σ = (\d[\d,]*)'), lambda m: f'\\(\\mu={tal(m.group(1))}\\) och \\(\\sigma={tal(m.group(2))}\\)'),
    (re.compile(r'μ = (\d[\d,]*)'), lambda m: f'\\(\\mu={tal(m.group(1))}\\)'),
)


def rub_mu(r):
    if '\\(' in r:
        return r
    for rx, f in RUB_MU:
        r = rx.sub(f, r)
    return r


def med_rub(g, *rubriker):
    """Facit utan rubriker: rubrikerna sätts in i stegen i tur och ordning."""
    delar = g['s'].split('<li>')
    assert len(delar) - 1 == len(rubriker), (g['id'], len(delar) - 1)
    return dict(g, s=delar[0] + ''.join(f'<li><p class="facit-rubrik">{r}</p>' + x for r, x in zip(rubriker, delar[1:])))


def fixa(s, par, traff):
    s = cirka(dela_matte(s))
    s = RUBRIK.sub(lambda m: m.group(1) + rub_mu(qp(m.group(2))) + m.group(3), s)
    for rx, ny in GEOGEBRA:
        s = rx.sub(ny, s)
    s = kalk(s)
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


def u_4_254(g):
    return ny(g)


def u_4_255(g):
    return ny(g)


def u_4_256(g):
    return ny(g, ('#Jämför avstånden från medelvärdet', r'Jämför avstånden från \(\mu=64\)'),
              ('#Översätt tillbaka till hastighet', r'Den övre gränsen ligger vid \(\mu+\sigma\)'))


def u_4_257(g):
    return ny(g, ('figurens procenttal är avrundade; resultaten är ungefärliga.', 'figurens procenttal är avrundade, så resultaten är inte exakta.'))


def u_4_258(g):
    return ny(g)


def u_4_259(g):
    return ny(g)


def u_4_260(g):
    return ny(g)


def u_4_261(g):
    return ny(g)


def u_4_262(g):
    return ny(g)


def u_4_263(g):
    return ny(g)


def u_4_264(g):
    return ny(g)


def u_4_285(g):
    return ny(g, (mt(r'20000\cdot(504{,}046-500)\,\text{g}\approx80{,}9\,\text{kg}'),
                  mt(r'20000\cdot(504{,}046-500)=80\,920\,\text{g}') + mt(r'80\,920\,\text{g}\approx80{,}9\,\text{kg}')))


def u_4_286(g):
    return ny(g, ('#Läs av andelen underkända för maskin A', r'Läs av \(P(X\le197)\) för maskin A'),
              ('#Läs av andelen för maskin B', r'Läs av \(P(X\le197)\) för maskin B'),
              (mt(r'\frac{3000\cdot0{,}1587}{3000\cdot0{,}1587+2000\cdot0{,}02275}\approx0{,}913'),
               mt(r'3000\cdot0{,}1587\approx476{,}1') + mt(r'2000\cdot0{,}02275\approx45{,}5')
               + mt(r'\frac{476{,}1}{476{,}1+45{,}5}\approx0{,}913')))


def u_4_298(g):
    return ny(g)


def u_4_301(g):
    return ny(g)


def u_4_304(g):
    return ny(g)


def u_4_306(g):
    return ny(g)


def u_4_475(g):
    return ny(med_rub(g, 'Ett normalfördelat histogram är klockformat', 'Varför A, B och D inte passar'), utan_formel=True)


def u_4_476(g):
    return ny(med_rub(g, 'Längden är klockformad kring medellängden', 'De andra storheterna saknar klockform'), utan_formel=True)


def u_4_477(g):
    return ny(med_rub(g, 'De två mittersta staplarna', r'Andelen av de 200 pojkarna: \(\dfrac{132}{200}\)', 'Histogrammet är klockformat'))


def u_4_478(g):
    return ny(med_rub(g, r'Inom \(\bar x\pm s\): cirka 165–175 cm', r'Inom \(\bar x\pm2s\): cirka 160–180 cm', 'Jämför med 68 % och 95 %'))


def u_4_479(g):
    return ny(med_rub(g, 'Histogrammet är snett', r'Modellen ger \(P(X&lt;0)\approx7\,\%\)'))


def u_6_10(g):
    steg = [li(r'Gränserna ligger vid \(\mu\pm\sigma\)', mt('56=60-4'), mt('64=60+4'),
               p('Intervallet går en standardavvikelse åt vardera hållet från medelvärdet.')),
            li('Cirka 68 % ligger inom en standardavvikelse',
               p('I en normalfördelning ligger cirka 68 % av värdena inom en standardavvikelse från medelvärdet.'))]
    return ny(dict(g, s=facit(steg, 'Cirka 68 %.')))


def u_4_2042(g):
    return ny(g)


def u_4_2043(g):
    return ny(g)


def u_4_2044(g):
    return ny(g)


def u_4_2045(g):
    return ny(g)


def u_4_2046(g):
    return ny(g)


def u_4_2047(g):
    return ny(g, ('#Välj en jämförelsefördelning', r'Med \(\mu=0\) och \(\sigma=1\) blir gränserna −1 och 3'),
              ('#Läs av området mellan gränserna', r'Läs av \(P(-1\le X\le3)\)'))


def u_4_2048(g):
    return ny(g, ('#Kännetecken', 'Kännetecken på ett normalfördelat histogram'), utan_formel=True)


def u_4_2049(g):
    return ny(g)


def u_4_2050(g):
    return ny(g, ('#Jämför hur många standardavvikelser över medelvärdet', r'Antal standardavvikelser över medelvärdet: \(\dfrac{x-\mu}{\sigma}\)'))


def u_4_2051(g):
    return ny(g)


def u_4_2148(g):
    return ny(g)


def u_4_2149(g):
    return ny(g)


def u_4_2150(g):
    return ny(g)


def u_4_2151(g):
    return ny(g)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
