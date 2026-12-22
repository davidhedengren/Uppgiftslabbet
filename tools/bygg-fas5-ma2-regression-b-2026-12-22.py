r"""Kvalitetslyft fas 5, Ma2c: linjar_regression, andra delen 4.198–4.2261 (45 uppgifter, 2026-12-22).

Samma huvud som `bygg-fas5-ma2-regression-a-2026-12-22.py`. Facit utan rubriker eller med korta mallrubriker
(”Lös”, ”Tolka”, ”Regression”) får uppgiftsspecifika rubriker med modellen eller ekvationen, och rader med ⇒,
\qquad och aligned delas upp så att varje räkning står på en egen rad.

Flerval (4.198, 4.396–4.399, 4.2057, 4.2097, 4.2105, 4.2113, 4.2118): svarsraden är det rätta alternativets text.
I 4.396 heter alternativen ”Diagram A”, ”Diagram B” och ”Diagram C” i stället för en ensam bokstav.

4.401 och 6.17 visar hur korrelationskoefficienten och modellen läses av i GeoGebra. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-regression-b-2026-12-22.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, delf, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'linjar_regression'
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


REG = ('Skriv \\(x\\)-värdena i kolumn A och \\(y\\)-värdena i kolumn B i GeoGebras kalkylblad, markera dem och välj '
       '<strong>Tvåvariabels regressionsanalys</strong>. Välj <strong>Linjär</strong> som regressionsmodell.')


def u_4_198(g):
    return ett(g, [
        li(r'När \(x\) ökar, ökar också \(y\)',
           p('Punkterna ligger nära en stigande rät linje. Ett sådant samband kallas positivt.')),
    ], 'Positivt linjärt samband')


def u_4_230(g):
    return ett(g, [
        li(r'Mätvärde minus modellvärde: \(49-52\)', mt(r'49-52=-3'),
           p('Den negativa skillnaden betyder att mätvärdet ligger 3 enheter under modellens värde.')),
    ], r'\(-3\)')


def u_4_290(g):
    return ett(g, [
        li(r'Regressionslinjen går genom medelpunkten \((\bar x,\bar y)\)',
           p('En linjär regressionslinje går alltid genom punkten där både \\(x\\) och \\(y\\) har sina medelvärden.')),
        li(r'Medelvärdet av \(x\)-värdena', mt(r'\bar x=\frac{2+3+4+6+7+8}{6}'), mt(r'\bar x=\frac{30}{6}=5')),
        li(r'Sätt in \(\bar x=5\) i \(y=1{,}5x+4\)', mt(r'\bar y=1{,}5\cdot5+4=11{,}5')),
        li(r'Summan av alla sex \(y\)-värden är \(6\cdot\bar y\)', mt(r'6\cdot11{,}5=69')),
        li(r'Dra bort de fem kända \(y\)-värdena', mt(r'7+9+10+12+14=52'), mt(r'y=69-52=17')),
        li(r'Kontroll i GeoGebra med punkten \((8,\,17)\)',
           p('Linjär regression med alla sex punkterna ger \\(y=1{,}5x+4\\). Både lutning och konstantterm stämmer.')),
    ], '17')


def u_4_291(g):
    return ett(g, [
        li(r'Ersätt \(x\) med \(\dfrac{F-32}{1{,}8}\) i \(y=2{,}5x+30\)', mt(r'y=2{,}5\cdot\frac{F-32}{1{,}8}+30')),
        li('Dela upp bråket', mt(r'y=\frac{2{,}5}{1{,}8}F-\frac{2{,}5\cdot32}{1{,}8}+30'),
           mt(r'y=\frac{2{,}5}{1{,}8}F-\frac{80}{1{,}8}+30')),
        li(r'Räkna ut \(k\) och \(m\)', mt(r'k=\frac{2{,}5}{1{,}8}\approx1{,}39'), mt(r'm=-\frac{80}{1{,}8}+30\approx-14{,}4')),
        li(r'Kontroll: 20 °C är 68 °F', mt(r'2{,}5\cdot20+30=80'), mt(r'1{,}389\cdot68-14{,}44\approx80'),
           p('Båda formerna ger 80 glassar. En grad Fahrenheit är bara \\(\\frac{1}{1{,}8}\\) grad Celsius, så lutningen '
             'blir mindre.')),
    ], r'\(y\approx1{,}39F-14{,}4\)')


def u_4_396(g):
    alt = [dict(a, txt='Diagram ' + a['txt']) for a in g['alternativ']]
    assert [a['txt'] for a in g['alternativ']] == ['A', 'B', 'C'], g['id']
    return ett(dict(g, alternativ=alt), [
        li(r'\(r\) nära \(-1\): punkterna ligger nära en fallande linje',
           p('Det gäller diagram A, där punkterna faller tätt längs en rät linje.')),
        li(r'B har \(r\) nära \(+1\) och C har \(r\) nära 0',
           p('I B stiger punkterna tätt längs en linje, och i C är punkterna utspridda utan tydlig riktning.')),
    ], 'Diagram A')


def u_4_397(g):
    return ett(g, [
        li(r'\(r=0{,}12\) ligger nära 0',
           p('Punkterna ligger inte samlade kring någon rät linje. Det finns nästan inget linjärt samband mellan sömn '
             'och provresultat.')),
        li(r'Vad \(r\) inte säger',
           p('Talet 0,12 är ingen procentsats och säger inget om orsak och verkan.')),
    ], 'Det finns nästan inget linjärt samband.')


def u_4_398(g):
    return ett(g, [
        li(r'Stark positiv korrelation: \(r\) nära 1',
           p('När glassförsäljningen är hög är också antalet drunkningsolyckor högt.')),
        li('Korrelation visar inte orsak',
           p('Glass orsakar inte drunkning. Båda ökar när det är varmt, eftersom fler då köper glass och fler badar.')),
    ], 'Båda beror troligen på en tredje faktor, till exempel varmt väder.')


def u_4_399(g):
    return ett(g, [
        li(r'Med alla sex punkter: \(k\approx3{,}7\)',
           p('Punkten \\((6,\\,25)\\) ligger långt ovanför de andra och drar upp linjen i höger ände.')),
        li(r'Utan punkten \((6,\,25)\): \(k\approx2{,}0\)',
           p('De övriga fem punkterna följer en flackare linje. Ett enda avvikande värde kan påverka regressionslinjen '
             'kraftigt.')),
    ], 'Lutningen blir mindre.')


def u_4_400(g):
    return ny(g, ('#Riktningskoefficienten k står framför x', r'Riktningskoefficienten \(k\) är talet framför \(x\)'))


def u_4_401(g):
    return ett(g, [
        li('Linjär regression i GeoGebra', p(REG)),
        li(r'Läs av \(r\) i statistiken',
           p('Klicka på Σx uppe till höger. Då visas statistik till vänster, och på raden r står 0.9992.'),
           mt(r'r\approx0{,}999')),
        li(r'\(r\) är mycket nära 1',
           p('Sambandet är starkt och positivt: punkterna ligger nästan exakt på en stigande rät linje.')),
    ], r'\(r\approx0{,}999\).')


def u_6_17(g):
    return ett(g, [
        li(r'Linjär regression i GeoGebra: \(y=2{,}2x+1\)', p(REG + ' Ekvationen blir y = 2.2x + 1.')),
        li(r'Sätt in \(x=5\) i \(y=2{,}2x+1\)', mt(r'y=2{,}2\cdot5+1'), mt(r'y=11+1=12')),
    ], '12.')


def u_4_2056(g):
    return ny(g)


def u_4_2057(g):
    return ny(g, ('#Lutningen är förändringen per enhet', r'2,4 är lutningen i \(y=2{,}4x+15\)'))


def u_4_2058(g):
    return ny(g, ('#Modellens värde', r'Modellens värde efter 12 dagar: \(x=12\)'),
              ('#Avvikelse', 'Uppmätt vikt minus modellens värde'))


def u_4_2059(g):
    return ny(g, ('#Ställ upp ekvationen', r'Sätt \(y=220\) i \(y=-8x+300\)'), ('#Lös', r'Lös ut \(x\)'),
              ('#Rimlighet', r'10 °C ligger i mätområdet \(-10\le x\le15\)'))


def u_4_2060(g):
    return ny(g, ('#Modellens värde', r'Sätt in \(x=40\) i \(y=-8x+300\)'),
              ('#Bedömning', 'Ett negativt antal besökare är omöjligt'))


def u_4_2096(g):
    return ny(g)


def u_4_2097(g):
    return ny(g)


def u_4_2098(g):
    return ny(g, ('#Lutningen är prisökningen per år', r'Lutningen 1,59 i \(y=1{,}59x+24{,}48\) är prisökningen per år'))


def u_4_2099(g):
    return steg(g, {1: li(r'Linjär regression i GeoGebra: \(y=kx+m\)', p(REG), mt(r'y\approx5{,}714x+36{,}33'))})


def u_4_2100(g):
    return ett(g, [
        li(r'Lika höga: sätt \(1{,}5x+20=2{,}3x+8\)', mt(r'1{,}5x+20=2{,}3x+8')),
        li(r'Samla \(x\) i högerledet', mt(r'20-8=2{,}3x-1{,}5x'), mt(r'12=0{,}8x'), mt(r'x=\frac{12}{0{,}8}=15')),
        li(r'Kontroll med \(x=15\)', mt(r'1{,}5\cdot15+20=42{,}5'), mt(r'2{,}3\cdot15+8=42{,}5')),
    ], '15 veckor', t=((r'\qquad', r'\]\['),))


def u_4_2101(g):
    return ett(g, [
        li(r'Sätt \(y=20\) i \(y=-0{,}8x+96\)', mt(r'-0{,}8x+96=20')),
        li(r'Lös ut \(x\)', mt(r'-0{,}8x=20-96'), mt(r'-0{,}8x=-76'), mt(r'x=\frac{-76}{-0{,}8}=95')),
        li(r'95 minuter ligger i mätintervallet \(0\le x\le100\)',
           p('Modellen bygger på mätningar i hela det intervallet, så svaret är rimligt.')),
    ], '95 min')


def u_4_2102(g):
    return ny(g)


def u_4_2103(g):
    return ny(g, ('#Samband mellan enheterna', r'\(t\) timmar är \(60t\) minuter: \(x=60t\)'),
              ('#Sätt in', r'Ersätt \(x\) med \(60t\) i \(y=2{,}5x+10\)'))


def u_4_2104(g):
    return ett(g, [
        li(r'Linjär regression i GeoGebra: \(y=kx+m\)', p(REG), mt(r'y\approx14{,}886x+119{,}95')),
        li(r'Sätt \(y=300\)', mt(r'14{,}886x+119{,}95=300'), mt(r'14{,}886x=180{,}05'),
           mt(r'x=\frac{180{,}05}{14{,}886}\approx12{,}1')),
        li(r'12,1 år ligger långt efter mätningarna \(0\le x\le5\)',
           p('Prognosen förutsätter att klubben fortsätter att växa lika snabbt i sju år till, så den är osäker.')),
    ], 'Efter cirka 12,1 år')


def u_4_2105(g):
    return ny(g, ('#Ovanför linjen', r'Ovanför linjen: mätvärdet \(&gt;\) modellens värde'))


def u_4_2112(g):
    return ny(g, (mt(r'y=6{,}2\cdot8+77=49{,}6+77=126{,}6'), mt(r'y=6{,}2\cdot8+77') + mt(r'y=49{,}6+77=126{,}6')))


def u_4_2113(g):
    return ny(g, ('#Lutningen', r'\(-1{,}5\) är lutningen i \(y=-1{,}5x+80\)'))


def u_4_2114(g):
    return ny(g, ('#Modellvärdet', r'Modellens värde vid \(x=10\)'), ('#Skillnad', r'Mätvärde minus modellvärde: \(41-47\)'),
              ('#Tolka', 'Negativ skillnad: mätvärdet ligger under linjen'))


def u_4_2115(g):
    return ett(g, [
        li(r'Linjär regression i GeoGebra: \(y=kx+m\)', p(REG), mt(r'y\approx-0{,}303x+14{,}49')),
        li(r'Lutningen \(k\approx-0{,}30\) är negativ',
           p('Tiden minskar med cirka 0,30 minuter för varje vecka som löparen tränar.')),
    ], '0,30 min per vecka')


def u_4_2116(g):
    return ny(g, ('#Lutningen', r'Lutningen genom \((2,\ 15)\) och \((10,\ 39)\)'),
              ('#m-värdet', r'Sätt in \((2,\ 15)\) i \(y=3x+m\)'), ('#Prognos', r'Sätt in \(x=14\) i \(y=3x+9\)'))


def u_4_2117(g):
    return ny(g, ('#Ställ upp ekvationen', r'Sätt \(y=10\) i \(y=12{,}6-0{,}045x\)'), ('#Lös', r'Lös ut \(x\)'),
              ('#Tolka', r'\(x\approx57{,}8\) är slutet av år 2007'))


def u_4_2118(g):
    return ny(g, ('#Svagt samband', r'\(r=0{,}35\) visar ett svagt positivt samband'))


def u_4_2119(g):
    return ny(g, ('#Skillnaden mellan modellerna', r'Pojkar minus flickor: \((6{,}1x+78)-(5{,}6x+79)\)'),
              ('#Sätt skillnaden till 3,5', r'Sätt \(0{,}5x-1=3{,}5\)'),
              ('#Rimlighet', '9 år ligger i åldersintervallet 2–12 år'),
              ('9 år ligger inom modellernas åldersintervall.', 'Modellerna bygger på barn i åldern 2–12 år, så svaret är rimligt.'),
              (mt(r'(6{,}1x+78)-(5{,}6x+79)=0{,}5x-1'),
               mt(r'(6{,}1x+78)-(5{,}6x+79)') + mt(r'=6{,}1x+78-5{,}6x-79') + mt(r'=0{,}5x-1')),
              t=((r'\qquad', r'\]\['),))


def u_4_2162(g):
    return ny(g, ('#Tolka', 'År 2027 är det första hela året med fler elbilar'),
              ('Kontrollera hela år:</p>' + mt(r'x=6:\ \ 52{,}3\ \text{elbilar},\ \ 56{,}9\ \text{bensinbilar}')
               + mt(r'x=7:\ \ 59{,}0\ \text{elbilar},\ \ 50{,}5\ \text{bensinbilar}'),
               'Kontrollera hela år.</p>'
               + p(r'För \(x=6\), år 2026, ger modellerna 52,3 tusen elbilar och 56,9 tusen bensinbilar.')
               + p(r'För \(x=7\), år 2027, ger de 59,0 tusen elbilar och 50,5 tusen bensinbilar.')))


def u_4_2245(g):
    return ny(g)


def u_4_2246(g):
    return ny(g, t=((r'\qquad ', r'\]\['),))


def u_4_2248(g):
    return ny(g)


def u_4_2250(g):
    return ny(g)


def u_4_2252(g):
    return ny(g)


def u_4_2253(g):
    return ny(g, t=((r'\qquad ', r'\]\['),))


def u_4_2255(g):
    return ny(g)


def u_4_2256(g):
    return ny(g, ('#Rimlighet', '2030 ligger tio år efter sista mätningen'))


def u_4_2260(g):
    return ny(g)


def u_4_2261(g):
    return ny(g, ('#Kontroll', r'Kontroll: Alvas termometer vid \(x=-15{,}2\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
