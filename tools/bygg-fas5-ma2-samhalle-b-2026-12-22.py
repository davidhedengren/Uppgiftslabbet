r"""Kvalitetslyft fas 5, Ma2b: samhallsvetenskapsprogrammet, andra delen 5.129–5.188 (18 uppgifter, 2026-12-22).

Samma huvud och arbetssätt som `bygg-fas5-ma2-samhalle-a-2026-12-22.py`. Facit med tomma rubriker får steglistor med
rubriker, formeln utskriven och en räkning per rad. Skärningarna i 5.131 löses grafiskt i GeoGebra, och 5.174 löses med
logaritmer och kontrolleras grafiskt. 5.183–5.188 hade rubriker men ingen formel; en rubrik i varje visar nu räkningen.

Alla svar är kontrollräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-samhalle-b-2026-12-22.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, delf, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'samhallsvetenskapsprogrammet'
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


def u_5_129(g):
    return ett(g, [
        li(r'Startvärdet: \(C=P(0)=42\,000\)', p('Befolkningen vid startåret är 42 000.')),
        li(r'Fem år senare: \(42\,000\cdot a^5=46\,400\)', mt(r'a^5=\frac{46\,400}{42\,000}'), mt(r'a^5\approx1{,}1048')),
        li(r'Ta femte roten: \(a=1{,}1048^{1/5}\)', mt(r'a\approx1{,}02013'), mt(r'P(t)=42\,000\cdot1{,}02013^t')),
        li(r'Efter 10 år: \(P(10)\)', mt(r'P(10)=42\,000\cdot1{,}02013^{10}'), mt(r'P(10)\approx51\,261')),
        li(r'Förändringsfaktorn ger ökningen: \(1{,}02013-1\)', mt(r'0{,}02013\approx2{,}0\ \%')),
    ], r'\(P(t)=42\,000\cdot1{,}02013^t\). Efter 10 år ger modellen cirka 51 300 personer, och befolkningen ökar med '
       r'cirka 2,0 % per år.')


def u_5_130(g):
    return ett(g, [
        li(r'Bryt ut \(x\): \(I(x)=x(10-x)\)', p('Båda termerna i −x² + 10x innehåller x.')),
        li(r'Nollproduktmetoden: \(x(10-x)=0\)', mt(r'x=0'), p('eller'), mt(r'10-x=0'), mt(r'x=10')),
    ], r'Modellerna ger samma räckvidd vid \(x=0\) och \(x=10\).')


def u_5_131(g):
    return ett(g, [
        li(r'Lös \(400t^2=1500\cdot1{,}3^t\) grafiskt i GeoGebra',
           p('Skriv f(x) = 400x^2 och g(x) = 1500*1.3^x i inmatningsfältet och använd Skärning.')),
        li('Läs av skärningspunkterna', mt(r't_1\approx2{,}80'), mt(r't_2\approx16{,}19')),
        li('Vilken modell är störst var?',
           p('Före 2,80 timmar och efter 16,19 timmar ligger exponentialmodellen högst. Mellan skärningspunkterna '
             'ligger potensmodellen högst.')),
        li('Jämför bara där modellerna är prövade',
           p('Utanför de timmar som modellerna har jämförts med data vet vi inte hur räckvidden utvecklas. '
             'Exponentialmodellen växer till exempel hur mycket som helst, men antalet möjliga tittare är begränsat.')),
    ], 'Modellerna ger samma värde vid cirka 2,80 h och 16,19 h. Exponentialmodellen är störst före 2,80 h och efter '
       '16,19 h, potensmodellen däremellan. Utanför de prövade timmarna säger jämförelsen inget säkert.',
        t=((r',\qquad ', r'\]\['),))


def u_5_132(g):
    return ny(g, ('#Beräkna modellens förväntade antal', r'Förväntat antal: \(0{,}9545\cdot1000\)'))


def u_5_133(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=420\) och \(0{,}62x+0{,}38y=210\)',
           p('Låt x vara antalet under 30 år och y antalet 30 år eller äldre.')),
        li(r'Substitution: \(y=420-x\)', mt(r'0{,}62x+0{,}38(420-x)=210'), mt(r'0{,}62x+159{,}6-0{,}38x=210'),
           mt(r'0{,}24x=50{,}4'), mt(r'x=210')),
        li(r'Den äldre gruppen: \(y=420-210\)', mt(r'y=210')),
    ], '210 personer i vardera åldersgruppen.')


def u_5_134(g):
    return ett(g, [
        li(r'Sätt modellerna lika: \(30+2t=48-t\)', mt(r'3t=18'), mt(r't=6')),
        li(r'Andelen: \(A(6)\)', mt(r'A(6)=30+2\cdot6=42'), p('Kontroll: B(6) = 48 − 6 = 42.')),
    ], 'Efter 6 tidsenheter, då båda modellerna ger 42 %.')


def u_5_135(g):
    return ett(g, [
        li(r'Skala 1:25 000: 1 cm på kartan är \(25\,000\) cm \(=250\) m', p('En ruta på 1 cm² motsvarar ett område som är '
                                                                          '250 m × 250 m.'),
           mt(r'250\cdot250=62\,500\ \text{m}^2'), mt(r'62\,500\ \text{m}^2=0{,}0625\ \text{km}^2')),
        li(r'Verklig area: \(18\cdot0{,}0625\)', mt(r'18\cdot0{,}0625=1{,}125\ \text{km}^2')),
        li(r'Skala 1:10 000: 1 cm² motsvarar \(100\cdot100\) m²', mt(r'100\cdot100=10\,000\ \text{m}^2'),
           mt(r'10\,000\ \text{m}^2=0{,}01\ \text{km}^2')),
        li(r'Ny kartarea: \(\dfrac{1{,}125}{0{,}01}\)', mt(r'\frac{1{,}125}{0{,}01}=112{,}5\ \text{cm}^2')),
    ], '1,125 km² i verkligheten och 112,5 cm² på kartan i skala 1:10 000.')


def u_5_136(g):
    return ett(g, [
        li('Medianerna', p('Båda områdena har medianen 6, så B har inte högre typiskt resultat.')),
        li(r'Kvartilavstånd: \(Q_3-Q_1\)', mt(r'\text{A: }8-4=4'), mt(r'\text{B: }7-5=2')),
        li('Bedöm påståendet',
           p('De mittersta 50 % av svaren är mer utspridda i A än i B. Båda delarna av Sofias påstående är fel.')),
    ], 'Påståendet stämmer inte. Medianen är 6 i båda områdena, och kvartilavståndet är 4 i A och 2 i B, så spridningen '
       'är störst i A.',
        ledtrad='Jämför först medianerna och sedan kvartilavstånden. Pröva Sofias två påståenden var för sig.')


def u_5_168(g):
    return ny(g)


def u_5_169(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=300\) och \(0{,}50x+0{,}75y=195\)',
           p('Låt x vara antalet i grupp A och y antalet i grupp B. Den andra ekvationen räknar svaren.')),
        li(r'Substitution: \(x=300-y\)', mt(r'0{,}50(300-y)+0{,}75y=195'), mt(r'150+0{,}25y=195'), mt(r'0{,}25y=45'),
           mt(r'y=180')),
        li(r'Grupp A: \(x=300-180\)', mt(r'x=120')),
    ], 'Grupp A hade 120 personer och grupp B 180 personer.')


def u_5_174(g):
    return flera(
        g,
        ([li(r'Lika många invånare: \(24\,000\cdot0{,}985^t=18\,000\cdot1{,}02^t\)',
             p('Dividera båda leden med 18 000 och med 0,985ᵗ.'), mt(r'\left(\frac{1{,}02}{0{,}985}\right)^t=\frac{4}{3}')),
          li(r'Logaritmera: \(t\cdot\lg\dfrac{1{,}02}{0{,}985}=\lg\dfrac43\)',
             mt(r't=\frac{\lg(4/3)}{\lg(1{,}02/0{,}985)}'), mt(r't\approx8{,}2')),
          li('Kontroll i GeoGebra', p('Rita båda funktionerna och läs av skärningspunkten. Den ligger vid x ≈ 8,2.'))],
         'Efter cirka 8,2 år.'),
        ([li(r'Kommun A efter 10 år: \(24\,000\cdot0{,}985^{10}\)', mt(r'24\,000\cdot0{,}985^{10}\approx20\,634')),
          li(r'B:s förändringsfaktor \(a\): \(18\,000\cdot a^{10}=20\,634\)', mt(r'a^{10}=\frac{20\,634}{18\,000}'),
             mt(r'a^{10}\approx1{,}1463')),
          li(r'Ta tionde roten: \(a=1{,}1463^{1/10}\)', mt(r'a\approx1{,}0137'),
             p('B behöver öka med cirka 1,37 % per år. Det är mindre än 2 %, eftersom B nu får 10 år på sig i stället för '
               '8,2.'))],
         'Cirka 1,37 % per år.'))


def u_5_178(g):
    return ett(g, [
        li(r'Hela utbildningen: \(\dfrac{\text{antagna}}{\text{sökande}}\) för varje kön',
           mt(r'\text{Män: }\frac{80+20}{200}=50\ \%'), mt(r'\text{Kvinnor: }\frac{18+54}{200}=36\ \%')),
        li('Inom varje inriktning',
           p('Inriktning A: män 80 % och kvinnor 90 %. Inriktning B: män 20 % och kvinnor 30 %. Kvinnorna har högre '
             'andel i båda inriktningarna men lägre totalt.')),
        li('Förklaringen: olika många söker de olika inriktningarna',
           p('De flesta kvinnor sökte inriktning B, där få antas. De flesta män sökte A, där många antas. Totalandelen '
             'är ett viktat medelvärde, och vikterna skiljer sig mellan könen.')),
    ], 'Män 50 % och kvinnor 36 %. Kvinnorna har högre andel antagna i båda inriktningarna, men de flesta sökte den '
       'inriktning där få antas.')


def u_5_183(g):
    return ny(g, ('#Lägg ihop bidragen', r'Lägg ihop bidragen: \(42+9\)'))


def u_5_184(g):
    return ny(g, ('#Ta hänsyn till provprenumerationerna', r'Första månaden: \(2500\cdot1{,}08-200\)'))


def u_5_185(g):
    return ny(g, ('#Jämför andelarna', r'Jämför andelarna: \(\dfrac{120}{600}\) och \(\dfrac{90}{300}\)'))


def u_5_186(g):
    return ny(g, ('#Bestäm antalet högre belopp', r'Varje högre belopp ger \(3\,000\) kr mer: \(\dfrac{60\,000}{3\,000}\)'))


def u_5_187(g):
    return ny(g, ('#Lös ut utbildningsandelen', r'Lös ut utbildningsandelen: \(52+0{,}4x=68\)'))


def u_5_188(g):
    return ny(g, ('#Lös ekvationen', r'Lös ekvationen: \(12+18p=18\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
