r"""Kvalitetslyft fas 5, Ma2c: normalfordelning_digitala_verktyg, första delen 4.13–4.528 (36 uppgifter, 2026-12-22).

Samma arbetssätt som i normalfordelat_material (tools/bygg-fas5-ma2-normalfordelat-a/b-2026-12-22.py):
kalkylatorrubrikerna får \(\mu\) och \(\sigma\), ”cirka” i facit, ledtrådar och alternativ och en räkning per rad.

4.288 och 4.295 hade facit utan rubriker och räknade med z-värden ur standardnormalfördelningen, som inte hör till
Ma2. De skrivs om med GeoGebras sannolikhetskalkylator och en jämförelsefördelning med \(\mu=0\) och \(\sigma=1\),
som i resten av området, och får `geogebra: true`. Ledtråden i 4.295 talar inte längre om ”inversen”.
4.528 får rubriker.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-normaldigital-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'normalfordelning_digitala_verktyg'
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


def u_4_13(g):
    return ny(g)


def u_4_26(g):
    return ny(g)


def u_4_27(g):
    return ny(g)


def u_4_45(g):
    return ny(g)


def u_4_53(g):
    return ny(g)


def u_4_57(g):
    return ny(g)


def u_4_58(g):
    return ny(g)


def u_4_70(g):
    return ny(g)


def u_4_81(g):
    return ny(g)


def u_4_87(g):
    return ny(g, ('#Addera andelarna utanför intervallet', r'Addera \(P(X\le47{,}0)\) och \(P(X\ge53{,}0)\)'),
              ('#Bestäm den nedre gränsen', r'Bestäm den nedre gränsen: \(P(X\le x)=0{,}05\)'))


def u_4_89(g):
    return ny(g)


def u_4_95(g):
    return ny(g)


def u_4_100(g):
    return ny(g)


def u_4_104(g):
    return ny(g, ('#Bestäm medelvärdet', r'Gränsen 74 ligger 10,10 poäng över \(\mu\)'))


def u_4_110(g):
    return ny(g)


def u_4_116(g):
    return ny(g)


def u_4_117(g):
    return ny(g)


def u_4_123(g):
    return ny(g)


def u_4_124(g):
    return ny(g)


def u_4_151(g):
    return ny(g)


def u_4_152(g):
    return ny(g)


def u_4_153(g):
    return ny(g, ('#Läs av de två gränserna', r'Läs av gränserna för \(P(X\le x)=0{,}10\) och \(0{,}90\)'))


def u_4_178(g):
    return ny(g)


def u_4_217(g):
    return ny(g)


def u_4_218(g):
    return ny(g)


def u_4_237(g):
    return ny(g)


def u_4_287(g):
    return ny(g, ('#Subtrahera ekvationerna', r'Subtrahera ekvationerna så att \(\mu\) försvinner'),
              (mt(r'\mu\approx240+1{,}6449\cdot5{,}0363\approx248{,}3\ \mathrm g'),
               mt(r'\mu\approx240+1{,}6449\cdot5{,}0363') + mt(r'\mu\approx248{,}3\ \mathrm g')))


def u_4_288(g):
    a = facit([
        li(r'Ställ in GeoGebras sannolikhetskalkylator: \(\mu=25{,}1\), \(\sigma=0{,}2\)',
           p('Välj normalfördelning med μ = 25,1 och σ = 0,2.')),
        li(r'För tunna axlar: \(P(X&lt;24{,}5)\)',
           p('Välj ”Öppet åt vänster” och ange 24,5 vid X ≤. GeoGebra visar cirka 0,00135. '
             'Gränsen ligger tre standardavvikelser under medelvärdet.')),
        li(r'För tjocka axlar: \(P(X&gt;25{,}5)\)',
           p('Välj ”Öppet åt höger” och ange 25,5 vid X ≥. GeoGebra visar cirka 0,02275. '
             'Gränsen ligger två standardavvikelser över medelvärdet.')),
        li('Lägg ihop de två svansarna', mt(r'0{,}00135+0{,}02275=0{,}0241'), mt(r'0{,}0241=2{,}41\,\%'),
           p('Nästan alla felaktiga axlar är för tjocka, eftersom medelvärdet ligger över 25,0 mm.')),
    ], 'Cirka 2,41 %.')
    b = facit([
        li('Högst 0,5 % i varje svans',
           p('Med medelvärdet 25,0 mm mitt i toleransen fördelas de felaktiga axlarna lika: högst 0,5 % under 24,5 mm '
             'och högst 0,5 % över 25,5 mm.')),
        li(r'Jämförelsefördelning med \(\mu=0\) och \(\sigma=1\)',
           p('Välj normalfördelning med μ = 0 och σ = 1, välj ”Öppet åt vänster” och skriv 0,995 i sannolikhetsfältet. '
             'Vid X ≤ visas cirka 2,5758. Den övre gränsen 25,5 mm ska därför ligga minst 2,5758 standardavvikelser '
             'över medelvärdet.')),
        li(r'Lös \(2{,}5758\,\sigma\le0{,}5\)', mt(r'2{,}5758\,\sigma\le0{,}5'),
           mt(r'\sigma\le\dfrac{0{,}5}{2{,}5758}\approx0{,}194')),
    ], 'Högst cirka 0,194 mm.')
    d = ny(dict(g, s=delad([a, b])))
    d.update(geogebra=True, miniräknare=True)
    return d


def u_4_295(g):
    a = facit([
        li(r'Ställ in GeoGebras sannolikhetskalkylator: \(\mu=17{,}0\), \(\sigma=3{,}5\)',
           p('Välj normalfördelning med μ = 17,0 och σ = 3,5. Välj ”Öppet åt höger” och ange 23 vid X ≥. '
             'GeoGebra visar cirka 0,0432.')),
        li(r'Förväntat antal av 180 väskor: \(180\cdot P(X&gt;23)\)', mt(r'180\cdot0{,}0432\approx7{,}8')),
    ], 'Cirka 7,8 väskor.')
    b = facit([
        li(r'Andelen som får väga mer än gränsen: \(\dfrac{2}{180}\)', mt(r'\dfrac{2}{180}\approx0{,}0111')),
        li('Läs av gränsen i GeoGebra',
           p('Behåll μ = 17,0 och σ = 3,5. Välj ”Öppet åt höger” och skriv 0,0111 i sannolikhetsfältet. '
             'Vid X ≥ visas cirka 25,0.')),
        li('Jämför med den gamla gränsen',
           p('Gränsen höjs med cirka 2 kg, och antalet väskor som kostar extra sjunker från cirka 7,8 till 2 per flygning.')),
    ], 'Cirka 25,0 kg.')
    d = ny(dict(g, s=delad([a, b])),
           ledtrad='I b: hur stor andel av de 180 väskorna får väga mer än gränsen? '
                   'Skriv den andelen i GeoGebras sannolikhetskalkylator.')
    d.update(geogebra=True, miniräknare=True)
    return d


def u_4_522(g):
    return ny(g)


def u_4_523(g):
    return ny(g)


def u_4_524(g):
    return ny(g)


def u_4_525(g):
    return ny(g)


def u_4_526(g):
    return ny(g)


def u_4_527(g):
    return ny(g)


def u_4_528(g):
    return ny(med_rub(g, 'Fördelningen bestäms av två tal', r'Läs av \(\mu\) och \(\sigma\) i texten'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
