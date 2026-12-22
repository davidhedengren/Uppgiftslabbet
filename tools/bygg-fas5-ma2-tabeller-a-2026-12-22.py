r"""Kvalitetslyft fas 5, Ma2c: tabeller_diagram, första delen 4.307–4.2011 (29 uppgifter, 2026-12-22).

Mallrubriker som ”Läs av i diagrammet”, ”Addera” och ”Andel” byts mot rubriker som säger vad som läses av eller
räknas, till exempel ”Vecka 37 minus vecka 39: \(50-20\)” eller ”Stapeln för banan”. Rena avläsningar utan räkning
(4.307, 4.308, 4.309, 4.500, 4.502, 4.503, 4.505, 4.510, 4.2007) får rubriker i ord (`utan_formel`).

4.308, 4.312, 4.314, 4.318 och 4.320 saknade steglista och har fått nya facit. I 4.320 står ”cirka 79 %” i stället
för ”ungefär 79 %” i det rätta alternativet och i `rättSvar`. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-tabeller-a-2026-12-22.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, delf, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'tabeller_diagram'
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


def u_4_307(g):
    return ny(g, ('#Läs av i tabellen', 'Raden för 0 husdjur'), utan_formel=True)


def u_4_308(g):
    return ett(g, [li('Stapeln för buss', p('Skalan går i steg om 2 elever, och stapeln för buss når till 18.'))],
               '18 elever.', utan_formel=True)


def u_4_309(g):
    return ny(g, ('#Läs av i diagrammet', 'Den högsta punkten'), utan_formel=True)


def u_4_312(g):
    return flera(
        g,
        ([li('Andelen som cyklar i varje klass', mt(r'\text{A: }\frac{20}{40}=0{,}50=50\ \%'), mt(r'\text{B: }\frac{24}{80}=0{,}30=30\ \%'),
             p('Klass B har fler elever som cyklar, men klass A har större andel.'))],
         'Klass A har störst andel.'),
        ([li('Andelen som cyklar i varje klass', mt(r'\text{A: }\frac{20}{40}=50\ \%'), mt(r'\text{B: }\frac{24}{80}=30\ \%')),
          li(r'Skillnaden i procentenheter: \(50-30\)', mt(r'50-30=20'))],
         '20 procentenheter.'))


def u_4_314(g):
    return ett(g, [
        li('Kortare än 10 minuter: grupperna 0–4 och 5–9', p('Staplarna för de två grupperna visar 6 och 10 väntetider.')),
        li(r'Addera: \(6+10\)', mt(r'6+10=16')),
    ], '16 väntetider.')


def u_4_318(g):
    return ett(g, [
        li('Skalan börjar vid 90, inte vid 0',
           p('Stolparnas synliga höjder kan därför inte jämföras direkt. Läs av värdena: 100 cyklar i april och 120 '
             'cyklar i maj.')),
        li(r'Förändringen i procent: \(\dfrac{120-100}{100}\)', mt(r'\frac{120-100}{100}=\frac{20}{100}'),
           mt(r'0{,}20=20\ \%')),
    ], 'Butiken har fel: försäljningen ökade med 20 %.')


def u_4_320(g):
    ny_txt = 'Nej, B har cirka 79 % klara totalt, medan A har 70 %.'
    d = ett(g, [
        li(r'Grupp A totalt: \(\dfrac{9+12}{10+20}\)', mt(r'\frac{21}{30}=0{,}70=70\ \%')),
        li(r'Grupp B totalt: \(\dfrac{32+1}{40+2}\)', mt(r'\frac{33}{42}\approx0{,}786\approx79\ \%')),
        li('Grupperna har olika många i varje pass',
           p('B har nästan alla deltagare i det korta passet, där fler blir klara. Därför får B större andel totalt, '
             'trots att A är bättre i båda passen.')),
    ], ny_txt)
    assert [a['txt'] for a in d['alternativ'] if a['ratt']] == [ny_txt], g['id']
    d['rättSvar'] = ny_txt
    return d


def u_4_500(g):
    return ny(g, ('#Läs av i diagrammet', 'Stapeln för banan'), utan_formel=True)


def u_4_501(g):
    return ny(g, ('#Läs av staplarna och ta skillnaden', r'Vecka 37 minus vecka 39: \(50-20\)'))


def u_4_502(g):
    return ny(g, ('#Läs av i diagrammet', 'Punkten vid klockan 12'), utan_formel=True)


def u_4_503(g):
    return ny(g, ('#Läs av i diagrammet', 'Linjens högsta punkt'), utan_formel=True)


def u_4_505(g):
    return ny(g, ('#Läs av i diagrammet', 'Den största sektorn'), utan_formel=True)


def u_4_506(g):
    return ny(g, ('#Addera säsongerna', r'Addera de fyra säsongerna: \(11+14+9+16\)'))


def u_4_507(g):
    return ny(g, ('#Addera spelarna med storlek 40 och större', r'Storlek 40, 41 och 42: \(7+4+2\)'))


def u_4_508(g):
    return ny(g, ('#Läs av priserna och ta skillnaden', r'Priset 2024 minus priset 2020: \(18-12\)'))


def u_4_509(g):
    return ny(g, ('#Ta skillnaden mellan orterna', r'Ekhult minus Bergby: \(6\,100-4\,200\)'))


def u_4_510(g):
    return ny(g, ('#Läs av i diagrammet', 'Den lägsta stapeln'), utan_formel=True)


def u_4_2000(g):
    return ny(g, ('#Läs av staplarna', 'Staplarna för april och maj'), ('#Addera', r'Addera: \(180+240\)'))


def u_4_2001(g):
    return ny(g, ('#Räkna ut förändringen i procent', r'Förändringen i procent: \(\dfrac{500-450}{450}\)'),
              (mt(r'\frac{500-450}{450}=\frac{50}{450}\approx0{,}111=11{,}1\ \%'),
               mt(r'\frac{500-450}{450}=\frac{50}{450}') + mt(r'\frac{50}{450}\approx0{,}111=11{,}1\ \%')))


def u_4_2002(g):
    return ny(g, ('#Addera tyska och franska i årskurs 2', r'Tyska och franska i årskurs 2: \(18+6\)'))


def u_4_2003(g):
    return ny(g, ('#Sektorns andel av hela cirkeln', r'Sektorns andel av hela cirkeln: \(\dfrac{72^\circ}{360^\circ}\)'),
              ('#Andel av alla svar', '20 % av de 600 svaren'))


def u_4_2004(g):
    return ny(g, ('#Läs av varje dag', 'Läs av temperaturen dag för dag'),
              ('#Räkna dagar över 10 °C', r'Räkna dagarna med mer än \(10\) °C'))


def u_4_2005(g):
    return ny(g, ('#Beräkna förändringen varje år', r'Förändringsfaktorn: \(\dfrac{\text{nytt värde}}{\text{gammalt värde}}\)'),
              (r'2022:\ ', r'\text{2022: }'), (r'2023:\ ', r'\text{2023: }'), (r'2024:\ ', r'\text{2024: }'))


def u_4_2006(g):
    return ny(g, ('#Antal på varje skola', 'Antalet bussåkare: andelen gånger antalet elever'),
              ('#Skillnad', r'Skola B minus skola A: \(160-120\)'))


def u_4_2007(g):
    return ny(g, ('#Andelar av en helhet', 'Andelar av en helhet visas i ett cirkeldiagram'), utan_formel=True)


def u_4_2008(g):
    return ny(g, ('#Andel av alla som är flickor med gymkort', r'Flickor med gymkort: 60 % av 45 %'),
              ('#Andel av alla som är pojkar med gymkort', r'Pojkar med gymkort: 40 % av 55 %'),
              ('#Addera', r'Addera andelarna: \(0{,}27+0{,}22\)'))


def u_4_2009(g):
    return ny(g, ('#Antal under 170 cm', r'Antal kortare än 170 cm: \(4+10\)'),
              ('#Andel', r'Andel av de 30 eleverna: \(\dfrac{14}{30}\)'))


def u_4_2010(g):
    return ny(g, ('#Staplarna ska vara proportionella mot värdena', r'Skalan: \(4{,}8\) cm för \(2{,}4\) miljoner'),
              ('#Multiplicera det nya värdet med samma skala', r'Stapeln för \(3{,}6\) miljoner'))


def u_4_2011(g):
    return ny(g, ('#Minskningen i procentenheter', r'Minskningen i procentenheter: \(20-15\)'),
              ('#Minskningen i procent av ursprungsvärdet', r'Minskningen i procent av 20 %: \(\dfrac{5}{20}\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
