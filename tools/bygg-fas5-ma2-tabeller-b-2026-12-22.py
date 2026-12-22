r"""Kvalitetslyft fas 5, Ma2c: tabeller_diagram, andra delen 4.2061–4.2196 (33 uppgifter, 2026-12-22).

Samma huvud som `bygg-fas5-ma2-tabeller-a-2026-12-22.py`. Mallrubriker som ”Läs av”, ”Subtrahera”, ”Andel”,
”Skillnad”, ”Jämför” och ”Kontroll” byts mot rubriker som säger vad som läses av eller räknas. Rader med \qquad,
⇒ och aligned delas upp så att varje räkning står på en egen rad. 4.2064 och 4.2071 får nya facit.

I flervalen 4.2185, 4.2186 och 4.2190 börjar svarsraden med det rätta alternativets text. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-tabeller-b-2026-12-22.py [--skriv]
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


SV = '<strong>Svar:</strong> '


def u_4_2061(g):
    return ny(g, ('#Läs av tabellen', 'Lördag och onsdag i tabellen'), ('#Subtrahera', r'Lördag minus onsdag: \(132-91\)'))


def u_4_2062(g):
    return ny(g, ('#Läs av lördagens stapel', 'Lördagens stapel'), ('#Tomma platser', r'Tomma platser: \(248-210\)'))


def u_4_2063(g):
    return ny(g, ('#Antal elever totalt', r'Alla elever: \(96+144+168+72\)'),
              ('#Andelen som åker buss', r'Andelen som åker buss: \(\dfrac{168}{480}\)'))


def u_4_2064(g):
    return ett(g, [li(r'Två vuxna, en ungdom och två barn: \(2\cdot130+80+2\cdot50\)', mt(r'2\cdot130+80+2\cdot50'),
                      mt(r'=260+80+100=440'))],
               '440 kr')


def u_4_2065(g):
    return ny(g, ('#Alla elever med körkort', r'Alla elever med körkort: \(48+90\)'),
              ('#Andelen av dem som går i årskurs 3', r'Andelen i årskurs 3: \(\dfrac{90}{138}\)'))


def u_4_2066(g):
    return ny(g, ('#Läs av', 'Läs av 2019 och 2023'), ('#Förändringsfaktor', r'Förändringsfaktorn: \(\dfrac{33}{27}\)'),
              ('#Ökning i procent', 'Faktorn 1,222 betyder en ökning med 22,2 %'))


def u_4_2067(g):
    return ny(g, ('#Index 125 betyder 125 % av priset 2020', r'Index 125 betyder 125 % av priset 2020: \(1{,}25\cdot840\)'))


def u_4_2068(g):
    return ny(g, ('#Elever med minst ett av djuren', r'Katt eller hund: \(14+10-5\)'),
              ('#Varken katt eller hund', r'Varken katt eller hund: \(30-19\)'),
              (mt(r'14+10-5=19'), p('De 5 eleverna som har båda djuren räknas annars två gånger.') + mt(r'14+10-5=19')))


def u_4_2069(g):
    return ny(g, ('#Elever med minst 0,4 s', r'Minst 0,4 s: \(9+4\)'),
              ('#Andel', r'Andel av de 30 eleverna: \(\dfrac{13}{30}\)'))


def u_4_2070(g):
    return ny(g, ('#De relativa frekvenserna har summan 1', r'De relativa frekvenserna har summan 1: \(1-0{,}22-0{,}18-0{,}12\)'),
              ('#Antal', '48 % av 300 personer'))


def u_4_2071(g):
    return ett(g, [
        li(r'Bussåkare på varje skola: \(\text{andelen}\cdot\text{antalet}\)', mt(r'\text{A: }0{,}30\cdot400=120'),
           mt(r'\text{B: }0{,}20\cdot600=120')),
        li('Andelen är större på skola A, men antalen är lika',
           p('Skola B har fler elever, så den mindre andelen ger lika många bussåkare.')),
    ], 'Lika många elever åker buss på de två skolorna.')


def u_4_2072(g):
    return ny(g, ('#Förändringsfaktorer', 'Förändringsfaktorerna 1,40 och 1,25'),
              ('#Ställ upp ekvationen', r'År 1 är \(x\): \(x\cdot1{,}40\cdot1{,}25=3\,500\)'), ('#Lös', r'Lös ut \(x\)'))


def u_4_2073(g):
    return steg(g, {3: li(r'Julis andel av januari–juli: \(\dfrac{4\,200}{15\,800+4\,200}\)',
                          mt(r'\frac{4\,200}{15\,800+4\,200}=\frac{4\,200}{20\,000}'), mt(r'=0{,}21=21\ \%'))},
                ('#Besök i juli', r'Juli är 20 % mer än juni: \(1{,}20\cdot3\,500\)'),
                ('#Besök januari–juni', 'Summan för januari–juni'))


def u_4_2133(g):
    return ny(g, ('#Andelen varje månad', r'Andelen försenade: \(\dfrac{\text{försenade}}{\text{avgångar}}\)'),
              ('#Störst andel', 'Februari har störst andel'))


def u_4_2134(g):
    return ny(g, ('#Läs av', 'Högsta och lägsta temperaturen'), ('#Skillnad', r'Skillnaden: \(7-(-5)\)'))


def u_4_2135(g):
    return ny(g, ('#35 % av hela cirkeln', r'35 % av hela cirkeln: \(0{,}35\cdot360^\circ\)'))


def u_4_2136(g):
    return ny(g, ('#Andel 2023', r'Andelen 2023: \(\dfrac{340}{1\,200}\)'), ('#Andel 2024', r'Andelen 2024: \(\dfrac{425}{1\,200}\)'),
              ('#Skillnad', r'Skillnaden i procentenheter: \(35{,}42-28{,}33\)'))


def u_4_2137(g):
    return ny(g, ('#Area och längd', r'Höjd och bredd fördubblas: arean blir \(2\cdot2=4\) gånger så stor'))


def u_4_2138(g):
    return ny(g, ('#Killar totalt', r'Killar totalt: \(200-120\)'), ('#Killar som spelar', r'Killar som spelar: \(90-54\)'),
              ('#Andel', r'Andelen av killarna: \(\dfrac{36}{80}\)'))


def u_4_2160(g):
    return ny(g, ('#Rimlighet', 'Yrkeseleverna är i majoritet bland dem med körkort'),
              (mt(r'\text{Högskoleförberedande: }1\,000-400=600'), p('Högskoleförberedande:') + mt(r'1\,000-400=600')))


def u_4_2161(g):
    return ny(g, ('#Kontroll', r'Kontroll med \(n=18\)'),
              (mt(r'\text{Total poängsumma: }370+492+17n=862+17n'), p('Total poängsumma:') + mt(r'370+492+17n=862+17n')))


def u_4_2168(g):
    return ny(g, ('#Läs av tiderna', 'Avgång från Kyrkan och ankomst till Resecentrum'))


def u_4_2183(g):
    return ny(g, ('#Kontroll', r'Kontroll: \(0{,}36\cdot150\)'))


def u_4_2185(g):
    return ny(g, (SV + 'Medianen ligger i intervallet 20–30 poäng.', SV + '20–30 poäng.'))


def u_4_2186(g):
    return ny(g, ('#Jämför kilopriserna', 'Lägst kilopris: förpackningen på 1,5 kg'),
              (SV + 'Förpackningen på 1,5 kg har lägst kilopris.', SV + '1,5 kg har lägst kilopris.'))


def u_4_2187(g):
    return ny(g, ('#Jämför', 'Kaffet ökade mest i antal, smoothies mest i procent'))


def u_4_2188(g):
    return ny(g)


def u_4_2189(g):
    return ny(g, ('#Kontroll', 'Kontroll: medelvärdet blir 142'))


def u_4_2190(g):
    return ny(g, ('#Läs av', 'Läs av 2020 och 2025'), ('#Slutsats', 'Halverat skulle betyda 24 olyckor'),
              (SV + 'Nej. Antalet olyckor minskade från 48 till 42, det vill säga med 12,5 %.',
               SV + 'Nej, antalet minskade med 12,5 %. Det sjönk från 48 till 42 olyckor.'))


def u_4_2191(g):
    return ny(g, ('#Jämför', 'Berga har flest stölder per invånare'))


def u_4_2193(g):
    return ny(g)


def u_4_2195(g):
    return ny(g, (mt(r'\text{Resan förut: }0{,}50\cdot12\,000=6\,000\ \text{kr}'),
                  p('Resan förut:') + mt(r'0{,}50\cdot12\,000=6\,000\ \text{kr}')),
              (mt(r'\text{Hela kassan nu: }12\,000+3\,000=15\,000\ \text{kr}'),
               p('Hela kassan nu:') + mt(r'12\,000+3\,000=15\,000\ \text{kr}')))


def u_4_2196(g):
    return ny(g, (mt(r'0{,}25\cdot700+0{,}55\cdot300=175+165=340'), mt(r'0{,}25\cdot700+0{,}55\cdot300') + mt(r'=175+165=340')))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
