r"""Kvalitetslyft fas 5, Ma2a: vvs_fastighetsprogrammet, andra delen 5.90–5.182 (2026-12-22).

Samma huvud och arbetssätt som `bygg-fas5-ma2-vvs-a-2026-12-22.py`. Facit med tomma rubriker får steglistor med
rubriker, formeln utskriven och en räkning per rad. Andragradsekvationer löses med pq-formeln och exponential-
ekvationer grafiskt i GeoGebra. Regressionen i 5.181 görs med RegLin utan summaformler, och ordet extrapolation
tas bort.

Alla svar är kontrollräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-vvs-b-2026-12-22.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, delf, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'vvs_fastighetsprogrammet'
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


LINJAR = re.compile(r'\(2\): y = (−?(?:\d+(?:\.\d+)?)?x(?: [+−] \d+(?:\.\d+)?)?)')


def linjar(s):
    """Rubriken ”Välj Linjär och läs av …” får GeoGebras modell ur steget, med decimalkomma."""
    def byt(m):
        rubrik, kropp = m.group(1), m.group(2)
        if '\\(' in rubrik or not rubrik.startswith('Välj Linjär och läs av'):
            return m.group(0)
        v = LINJAR.search(re.sub(r'<[^>]+>', ' ', kropp))
        if not v:
            return m.group(0)
        ekv = v.group(1).replace('.', '{,}').replace('−', '-').replace(' ', '')
        return m.group(0).replace(f'<p class="facit-rubrik">{rubrik}</p>',
                                  f'<p class="facit-rubrik">{rubrik}: \\(y={ekv}\\)</p>', 1)
    return LI.sub(byt, s)


def rub_ekv(r):
    """”y = 2,5x + 4,7” och ”x = 6” i en rubrik utan matematik skrivs som matematik."""
    if '\\(' in r:
        return r
    r = re.sub(r'\by = (−?[\d,]*x(?: [+−] [\d,]+)?)',
               lambda m: '\\(y=' + m.group(1).replace(',', '{,}').replace('−', '-').replace(' ', '') + '\\)', r)
    return re.sub(r'\b([xt]) = (−?\d[\d,]*)\b(?!\))',
                  lambda m: f'\\({m.group(1)}=' + m.group(2).replace(',', '{,}').replace('−', '-') + '\\)', r)


def ett(g, steg, svar, *par, **kw):
    """Nytt facit utan delar."""
    assert not g.get('spelDelar'), g['id']
    return ny(dict(g, s=facit(steg, svar)), *par, **kw)


def flera(g, *delar, par=(), **kw):
    """Nya facit per del, (steg, svar); delkortens facit byts också."""
    d = delf(g, *delar)
    g2 = json.loads(json.dumps(g))
    g2['s'] = d['s']
    for gd, dd in zip(g2.get('spelDelar', []), d.get('delar', [])):
        gd.update(dd)
    return ny(g2, *par, **kw)


def steg(g, nya, *par, **kw):
    """Byt hela steg (li) nummer n i huvudfacit; None tar bort steget. Samma steg byts i delkortens facit."""
    g2 = json.loads(json.dumps(g))
    gamla = re.findall(r'<li>.*?</li>', g2['s'], re.S)
    for n, nytt in nya.items():
        gammal = gamla[n - 1]
        assert g2['s'].count(gammal) == 1, (g['id'], n)
        g2['s'] = g2['s'].replace(gammal, nytt or '')
        for gd in g2.get('spelDelar', []):
            if gammal in gd['s']:
                gd['s'] = gd['s'].replace(gammal, nytt or '')
    return ny(g2, *par, **kw)


def fixa(s, par, traff):
    s = re.sub(r'\\\]\.(?=</)', r'\\]', s)
    s = cirka(dela_matte(s))
    s = RUBRIK.sub(lambda m: m.group(1) + rub_ekv(rub_mu(qp(m.group(2)))) + m.group(3), s)
    for rx, ny in GEOGEBRA:
        s = rx.sub(ny, s)
    s = kalk(s)
    s = linjar(s)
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


def eget(g, delkort, huvud, t=(), **kw):
    """Nya delfacit för delkorten och ett eget huvudfacit, när huvuduppgiften har andra delar än delkorten."""
    d = delf(g, *delkort)
    g2 = json.loads(json.dumps(g))
    g2['s'] = delad([facit(x[0], x[1]) for x in huvud])
    for gd, dd in zip(g2['spelDelar'], d['delar']):
        gd.update(dd)
    ut = ny(g2, **kw)
    if t:
        ut['t'] = g['t']
        for o, n in t:
            assert ut['t'].count(o) == 1, (g['id'], o)
            ut['t'] = ut['t'].replace(o, n)
    return ut


def gg_skarning(f, y):
    return p(f'Skriv f(x) = {f} och g(x) = {y} i GeoGebras inmatningsfält och använd Skärning.')





AVST = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'



def u_5_90(g):
    return ett(g, [
        li(r'Sätt in \(x=6\) och \(P=64\)', mt(r'64=a(6-2)(6-10)'), mt(r'64=a\cdot4\cdot(-4)=-16a'), mt(r'a=-4')),
        li(r'Nollställena: \(x=2\) och \(x=10\)', p('Faktorformen P(x) = −4(x − 2)(x − 10) visar nollställena direkt.')),
        li(r'Symmetrilinjen: \(x=\dfrac{2+10}{2}\)', mt(r'x=6'),
           p('a är negativt, så parabeln är nedåtvänd och har sin högsta punkt på symmetrilinjen. Där är P(6) = 64.')),
    ], r'\(a=-4\), och största värdet är 64 W vid \(x=6\).')


def u_5_91(g):
    return ett(g, [
        li(r'Nollställen: \(-4x^2+90x-80=0\)', p('Dividera med −4 för att få normalform.'), mt(r'x^2-22{,}5x+20=0')),
        li(r'pq-formeln: \(x=11{,}25\pm\sqrt{11{,}25^2-20}\)', mt(r'x=11{,}25\pm\sqrt{106{,}5625}'),
           mt(r'x_1\approx0{,}93'), mt(r'x_2\approx21{,}57')),
        li(r'Symmetrilinjen: \(x=11{,}25\)', p('Den ligger mitt mellan nollställena. Parabeln är nedåtvänd, så där finns '
                                               'största värdet.'),
           mt(r'N(11{,}25)=-4\cdot11{,}25^2+'), mt(r'+90\cdot11{,}25-80'), mt(r'N(11{,}25)=426{,}25')),
        li(r'Positiv besparing: \(x\gt0{,}93\)',
           p('Mellan nollställena ligger parabeln över x-axeln. Inom 0–20 cm är besparingen positiv från cirka 0,93 cm.')),
        li('Modellens giltighet',
           p('Modellen gäller bara för 0–20 cm. Kostnader och energibesparing behöver inte följa samma samband för '
             'mycket tjock isolering.')),
    ], 'Den största nettobesparingen fås vid 11,25 cm och är cirka 426 kr/år. Nettobesparingen är positiv från cirka '
       '0,93 cm inom modellintervallet.',
        t=((r',\qquad ', r'\]\['),))


def u_5_92(g):
    return ett(g, [
        li(r'Riktningskoefficienten: \(k=\dfrac{\Delta y}{\Delta x}\)', mt(r'k=\frac{35-55}{5-(-15)}'),
           mt(r'k=\frac{-20}{20}=-1')),
        li(r'Sätt in punkten \((-15,\,55)\) i \(T(x)=-x+m\)', mt(r'55=15+m'), mt(r'm=40'), mt(r'T(x)=-x+40')),
        li(r'Sätt in \(x=-7\)', mt(r'T(-7)=-(-7)+40=47')),
    ], r'\(T(x)=-x+40\). När det är \(-7\ ^\circ\mathrm{C}\) ute blir framledningstemperaturen \(47\ ^\circ\mathrm{C}\).')


def u_5_93(g):
    return ny(g)


def u_5_94(g):
    return ny(g)


def u_5_95(g):
    return ett(g, [
        li(r'Lös \(40\cdot1{,}12^t=100\) grafiskt', p('Den okända tiden står i exponenten. Den kan inte lösas ut med '
                                                      'de räknesätt vi använder för linjära ekvationer.'),
           gg_skarning('40*1.12^x', '100')),
        li('Läs av skärningspunkten', mt(r't\approx8{,}09')),
    ], 'Efter cirka 8,1 veckor.', ledtrad='Rita D(t) och linjen y = 100 i GeoGebra och sök skärningspunkten.')


def u_5_96(g):
    return ett(g, [
        li(r'Ökningen: ny area minus gammal, \((x+0{,}20)^2-x^2\)', p('Schaktet är kvadratiskt.')),
        li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'(x+0{,}20)^2=x^2+0{,}40x+0{,}04'),
           p('Dra av den gamla arean:'), mt(r'x^2+0{,}40x+0{,}04-x^2'), mt(r'=0{,}40x+0{,}04')),
    ], r'Arean ökar med \(0{,}40x+0{,}04\) m².')


def u_5_97(g):
    return ett(g, [
        li(r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)',
           mt(r'M=\left(\frac{2+10}{2},\frac{3+9}{2}\right)'), mt(r'M=(6,\,6)')),
        li(r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'MA=\sqrt{(6-2)^2+(6-3)^2}=5'),
           mt(r'MB=\sqrt{(10-6)^2+(9-6)^2}=5')),
    ], r'\(M=(6,\,6)\), som ligger 5 längdenheter från båda givarna.')


def u_5_98(g):
    return ett(g, [
        li(r'Två villkor: \(q_1+q_2=300\) och \(0{,}008q_1^2=0{,}018q_2^2\)',
           p('Flödena ska tillsammans bli 300 L/s, och tryckfallen ska vara lika.')),
        li(r'Dividera med \(0{,}008\): \(q_1^2=2{,}25q_2^2\)', mt(r'q_1=1{,}5q_2'),
           p('Flödena är positiva, och 1,5² = 2,25.')),
        li(r'Substitution: \(1{,}5q_2+q_2=300\)', mt(r'2{,}5q_2=300'), mt(r'q_2=120'), mt(r'q_1=1{,}5\cdot120=180')),
        li(r'Tryckfallet: \(\Delta p=0{,}008\cdot180^2\)', mt(r'\Delta p=259{,}2'),
           p('Kontroll: 0,018 · 120² = 259,2.')),
    ], r'\(q_1=180\) L/s, \(q_2=120\) L/s och gemensamt tryckfall 259,2 Pa.',
        t=((r',\qquad ', r'\]\['),))


def u_5_99(g):
    return ett(g, [
        li(r'Nollställen till \(A(x)=x(1{,}2-x)\)', mt(r'x=0'), mt(r'x=1{,}2')),
        li(r'Symmetrilinjen: \(x=\dfrac{0+1{,}2}{2}\)', mt(r'x=0{,}6'), p('Höjden är 1,2 − 0,6 = 0,6 m.')),
        li(r'Största arean: \(A(0{,}6)\)', mt(r'A(0{,}6)=0{,}6\cdot0{,}6=0{,}36')),
    ], r'Största arean är 0,36 m², med måtten 0,60 m × 0,60 m.')


def u_5_100(g):
    return ett(g, [
        li(r'Sätt in mätningen: \(90=C\cdot150^2\)', mt(r'C=\frac{90}{22\,500}'), mt(r'C=0{,}004')),
        li(r'Lös \(0{,}004q^2=160\)', mt(r'q^2=\frac{160}{0{,}004}=40\,000'), mt(r'q=200'),
           p('Luftflödet är positivt.')),
    ], r'\(C=0{,}004\) och luftflödet 200 L/s.')


def u_5_101(g):
    return ett(g, [
        li(r'Arean: \(A(x)=x(1{,}4-x)\)', p('Sätt A(x) = 0,45 och skriv på normalform.'), mt(r'x^2-1{,}4x+0{,}45=0')),
        li(r'pq-formeln: \(x=0{,}7\pm\sqrt{0{,}7^2-0{,}45}\)', mt(r'x=0{,}7\pm\sqrt{0{,}04}=0{,}7\pm0{,}2'),
           mt(r'x_1=0{,}5'), mt(r'x_2=0{,}9'), p('Höjden blir 0,9 m respektive 0,5 m.')),
        li(r'Symmetrilinjen: \(x=\dfrac{0+1{,}4}{2}=0{,}7\)', mt(r'A(0{,}7)=0{,}7\cdot0{,}7=0{,}49'),
           p('0,50 m² är större än den största möjliga arean 0,49 m².')),
    ], '0,50 m × 0,90 m eller 0,90 m × 0,50 m. Den största arean är 0,49 m², så 0,50 m² är inte möjlig.')


def u_5_102(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=52\) och \(121x+57{,}75y=4268\)',
           p('Låt x vara färdig kopparlängd och y färdig PEX-längd. Med spill köps 1,10x m koppar och 1,05y m PEX.'),
           mt(r'1{,}10\cdot110=121'), mt(r'1{,}05\cdot55=57{,}75')),
        li(r'Substitution: \(y=52-x\)', mt(r'121x+57{,}75(52-x)=4268'), mt(r'121x+3003-57{,}75x=4268'),
           mt(r'63{,}25x=1265'), mt(r'x=20')),
        li(r'PEX: \(y=52-20\)', mt(r'y=32')),
    ], '20 m koppar och 32 m PEX i den färdiga installationen.')


def u_5_161(g):
    return ett(g, [
        li(r'Sätt in \(q=50\)', mt(r'\Delta p=0{,}02\cdot50^2'), mt(r'=0{,}02\cdot2\,500=50')),
    ], '50 Pa.')


def u_5_162(g):
    return ett(g, [
        li(r'Sätt in \(x=-5\)', mt(r'T(-5)=-1{,}2\cdot(-5)+36'), mt(r'=6+36=42')),
    ], '42 °C.')


def u_5_163(g):
    return ny(g)


def u_5_164(g):
    return ett(g, [
        li(r'Arean: \(x(x+0{,}10)=0{,}30\)', mt(r'x^2+0{,}10x-0{,}30=0')),
        li(r'pq-formeln: \(x=-0{,}05\pm\sqrt{0{,}05^2+0{,}30}\)', mt(r'x=-0{,}05\pm\sqrt{0{,}3025}'),
           mt(r'x=-0{,}05\pm0{,}55')),
        li('Bara den positiva lösningen', mt(r'x=0{,}50'), mt(r'x+0{,}10=0{,}60')),
    ], '0,50 m × 0,60 m.')


def u_5_165(g):
    return ny(g)


def u_5_176(g):
    return ny(g)


def u_5_181(g):
    return flera(
        g,
        ([li('Linjär regression i GeoGebra',
             p('Skriv in punkterna i GeoGebras kalkylblad och använd <code>RegLin</code>.'), mt(r'E\approx-111T+2645')),
          li(r'Lutningen \(k=-111\)', p('Varje grad varmare ute minskar energibehovet med cirka 111 kWh i månaden.'))],
         r'Cirka \(-111\) kWh/°C.'),
        ([li(r'Sätt \(E=0\): \(-111T+2645=0\)', mt(r'T=\frac{2645}{111}\approx23{,}8')),
          li('Tolka försiktigt', p('23,8 °C ligger långt utanför de uppmätta temperaturerna, så modellen är osäker där.'))],
         'Cirka 23,8 °C.'),
        ledtrad='Skriv in tabellen i GeoGebras kalkylblad och använd RegLin. Lös sedan E = 0.')


def u_5_182(g):
    return ett(g, [
        li(r'Temperaturskillnaden mot rummet: \(65-20=45\)',
           p('Skillnaden minskar med 3 % per timme, så förändringsfaktorn är 0,97.'), mt(r'T(t)=20+45\cdot0{,}97^t')),
        li(r'Lös \(20+45\cdot0{,}97^t=50\) grafiskt', gg_skarning('20+45*0.97^x', '50'), mt(r't\approx13{,}3')),
    ], 'Cirka 13,3 timmar.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
