r"""Kvalitetslyft fas 5, Ma2c: normalfordelat_material, första delen 4.06–4.253 (38 uppgifter, 2026-12-22).

Samma arbetssätt som i lägesmått, kvartiler, lådagram och standardavvikelse: ”cirka” i facit, ledtrådar och
alternativ, en räkning per rad och matematik i rubrikerna.

Nytt i det allmänna steget (`kalk`): rubriken där GeoGebras sannolikhetskalkylator ställs in, eller där en
jämförelsegräns läses av, får fördelningens \(\mu\) och \(\sigma\) ur steget, till exempel ”Ställ in GeoGebras
sannolikhetskalkylator: \(\mu=500\), \(\sigma=12\)”. ”μ = 100 och σ = 12” i en rubrik skrivs som matematik.
Facit utan rubriker (4.226, 4.248, 4.249, 4.253) får rubriker med `med_rub`, ett steg i taget.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-normalfordelat-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p  # noqa: E402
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


def u_4_06(g):
    return ny(g)


def u_4_07(g):
    return ny(g)


def u_4_08(g):
    return ny(g)


def u_4_19(g):
    return ny(g)


def u_4_20(g):
    return ny(g)


def u_4_37(g):
    return ny(g)


def u_4_38(g):
    return ny(g)


def u_4_39(g):
    return ny(g)


def u_4_44(g):
    return ny(g)


def u_4_51(g):
    return ny(g)


def u_4_66(g):
    return ny(g)


def u_4_69(g):
    return ny(g)


def u_4_72(g):
    return ny(g)


def u_4_80(g):
    return ny(g)


def u_4_94(g):
    return ny(g)


def u_4_99(g):
    return ny(g)


def u_4_105(g):
    return ny(g)


def u_4_106(g):
    return ny(g)


def u_4_107(g):
    return ny(g, ('#Liten standardavvikelse ger en smal och hög kurva', r'Liten \(\sigma\) ger en smal och hög kurva'))


def u_4_115(g):
    return ny(g)


def u_4_122(g):
    return ny(g)


def u_4_155(g):
    return ny(g)


def u_4_176(g):
    return ny(g)


def u_4_177(g):
    return ny(g)


def u_4_181(g):
    return ny(g)


def u_4_184(g):
    return ny(g)


def u_4_197(g):
    return ny(g)


def u_4_215(g):
    return ny(g)


def u_4_216(g):
    return ny(g)


def u_4_226(g):
    return ny(med_rub(g, r'Jämför kurvornas bredd kring \(\mu\)', r'Smal kurva ger liten \(\sigma\)'))


def u_4_231(g):
    return ny(g)


def u_4_232(g):
    return ny(g, ('#Välj en jämförelsefördelning', r'Välj en jämförelsefördelning med \(\mu=0\) och \(\sigma=1\)'),
              ('#Läs av högerområdet', r'Läs av högerområdet \(P(X\ge1)\)'))


def u_4_248(g):
    return ny(med_rub(g, r'Området ligger mellan \(\mu+\sigma\) och \(\mu+2\sigma\)', 'Andelen i det bandet'),
              ('Ca ', 'Cirka '))


def u_4_249(g):
    return ny(med_rub(g, r'Området består av tre band, vart och ett \(\sigma\) brett'),
              (mt(r'13{,}59\,\%+34{,}13\,\%+34{,}13\,\%=81{,}85\,\%'),
               mt(r'13{,}59\,\%+34{,}13\,\%+34{,}13\,\%') + mt(r'=81{,}85\,\%')))


def u_4_250(g):
    return ny(g, ('#Det blå området ligger mer än två standardavvikelser under medelvärdet', r'Det blå området ligger under \(\mu-2\sigma\)'))


def u_4_251(g):
    return ny(g)


def u_4_252(g):
    return ny(g)


def u_4_253(g):
    return ny(med_rub(g, r'512 g ligger vid \(\mu+2\sigma\)', r'Andelen över \(\mu+2\sigma\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
