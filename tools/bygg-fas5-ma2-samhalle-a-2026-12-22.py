r"""Kvalitetslyft fas 5, Ma2b: samhallsvetenskapsprogrammet, första delen 5.103–5.128 (24 uppgifter, 2026-12-22).

Samma huvud och arbetssätt som `bygg-fas5-ma2-ekonomi-a-2026-12-22.py`. Facit med tomma rubriker får steglistor med
rubriker, formeln utskriven och en räkning per rad. Olikheten i 5.117 löses med pq-formeln, regressionerna i GeoGebra.
Ledtråden i 5.105 hade ordet ”extrapolation” och den i 5.126 formeln −b/(2a); båda är bytta.

Alla svar är kontrollräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-samhalle-a-2026-12-22.py [--skriv]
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


GG_LIN = ('i GeoGebras kalkylblad. Välj Tvåvariabels regressionsanalys och Linjär.')


def u_5_103(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=500\) och \(0{,}60x+0{,}80y=350\)',
           p('Låt x vara antalet yngre och y antalet äldre som fick enkäten. Den andra ekvationen räknar svaren.')),
        li('Multiplicera svarsekvationen med 100', mt(r'60x+80y=35\,000')),
        li(r'Additionsmetoden: subtrahera \(60x+60y=30\,000\)', p('Multiplicera den första ekvationen med 60.'),
           mt(r'20y=5\,000'), mt(r'y=250')),
        li(r'Antalet yngre: \(x=500-250\)', mt(r'x=250')),
    ], 'Enkäten skickades till 250 yngre och 250 äldre personer.')


def u_5_104(g):
    return ett(g, [
        li(r'Sätt in \(t=5\)', mt(r'V(5)=72{,}4+0{,}6\cdot5'), mt(r'V(5)=75{,}4')),
        li(r'Riktningskoefficienten \(0{,}6\)',
           p('Valdeltagandet ökar enligt modellen med 0,6 procentenheter per valperiod. Det är procentenheter, eftersom '
             'V anges i procent.')),
    ], 'V(5) = 75,4 %. Talet 0,6 betyder att valdeltagandet ökar med 0,6 procentenheter per valperiod.')


def u_5_105(g):
    return ett(g, [
        li(r'Sätt \(R(t)=20\,000\): \(12\,000\cdot1{,}09^t=20\,000\)', mt(r'1{,}09^t=\frac{20\,000}{12\,000}'),
           mt(r'1{,}09^t=\frac{5}{3}')),
        li(r'Logaritmera: \(t\cdot\lg1{,}09=\lg\frac53\)', mt(r't=\frac{\lg(5/3)}{\lg1{,}09}'), mt(r't\approx5{,}9')),
        li('Varför försiktighet flera år framåt',
           p('Modellen bygger på den första perioden. En ökning med 9 % i månaden kan inte fortsätta i flera år, '
             'eftersom antalet möjliga läsare är begränsat och vanor och plattformar förändras.')),
    ], 'Efter cirka 5,9 månader. En prognos flera år framåt ligger långt utanför den period som modellen bygger på, '
       'och ökningen kan inte fortsätta i samma takt.',
        ledtrad='Få potensen 1,09^t ensam och logaritmera. Kan räckvidden fortsätta öka med 9 % i månaden i flera år?')


def u_5_106(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=600\) och \(0{,}70x+0{,}90y=468\)',
           p('Låt x vara antalet 18–29 år och y antalet 30 år eller äldre i urvalet.')),
        li('Additionsmetoden: multiplicera den första ekvationen med 0,70', mt(r'0{,}70x+0{,}70y=420'),
           p('Subtrahera från den andra ekvationen.'), mt(r'0{,}20y=48'), mt(r'y=240')),
        li(r'Antalet yngre: \(x=600-240\)', mt(r'x=360')),
        li(r'Svar från varje grupp: \(0{,}70\cdot360\) och \(0{,}90\cdot240\)', mt(r'0{,}70\cdot360=252'),
           mt(r'0{,}90\cdot240=216')),
        li(r'Stöd bland de 468 svaren', mt(r'0{,}50\cdot252+0{,}75\cdot216'), mt(r'=126+162=288'),
           mt(r'\frac{288}{468}\approx0{,}615=61{,}5\ \%')),
        li(r'Med urvalets andelar: \(\dfrac{360}{600}=60\ \%\) och \(\dfrac{240}{600}=40\ \%\)',
           mt(r'0{,}60\cdot0{,}50+0{,}40\cdot0{,}75'), mt(r'=0{,}30+0{,}30=0{,}60=60\ \%')),
        li('Därför skiljer sig andelarna',
           p('De äldre svarar oftare. De står för 216 av 468 svar, cirka 46 %, men bara för 40 % av urvalet. Eftersom de '
             'äldre oftare stödjer förslaget blir stödet högre bland svaren.')),
    ], '360 personer 18–29 år och 240 personer 30 år eller äldre. Stödet är cirka 61,5 % bland svaren och 60 % med '
       'urvalets andelar. Skillnaden beror på att de äldre, som oftare stödjer förslaget, också svarar oftare.')


def u_5_107(g):
    return ny(g)


def u_5_108(g):
    return ett(g, [
        li(r'Linjär regression: \(y=kx+m\)', p('Skriv dagar i kolumn A och poäng i kolumn B ' + GG_LIN),
           mt(r'y\approx4{,}9x+37{,}7')),
        li(r'Riktningskoefficienten \(4{,}9\)',
           p('För varje extra dag per vecka med lokala nyheter är testpoängen enligt modellen cirka 4,9 poäng högre.')),
        li(r'Prognos vid 6 dagar: \(y(6)\)', mt(r'y(6)=4{,}9\cdot6+37{,}7'), mt(r'y(6)=67{,}1')),
    ], r'\(y\approx4{,}9x+37{,}7\). Varje extra dag hänger ihop med cirka 4,9 poäng mer. Vid 6 dagar ger modellen '
       r'cirka 67 poäng.')


def u_5_109(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=320\) och \(2x+6y=960\)', p('Låt x vara antalet webbsvar och y antalet telefonsvar.')),
        li(r'Additionsmetoden: subtrahera \(2x+2y=640\)', p('Multiplicera den första ekvationen med 2.'), mt(r'4y=320'),
           mt(r'y=80')),
        li(r'Webbsvar: \(x=320-80\)', mt(r'x=240')),
    ], '240 webbsvar och 80 telefonsvar.')


def u_5_110(g):
    return ny(g)


def u_5_111(g):
    return ett(g, [
        li(r'Linjär regression: \(P=kt+m\)', p('Skriv t i kolumn A och P i kolumn B ' + GG_LIN),
           mt(r'P\approx1{,}05t+49{,}95')),
        li(r'Exponentiell regression: \(P=C\cdot a^t\)', p('Byt regressionsmodell till Exponentiell.'),
           mt(r'P\approx49{,}99\cdot1{,}020^t')),
        li(r'Prognoser för \(t=20\)', mt(r'1{,}05\cdot20+49{,}95\approx71{,}0'), mt(r'49{,}99\cdot1{,}020^{20}\approx74{,}3')),
        li('Båda modellerna passar mätpunkterna',
           p('Under de sex undersökta åren ligger båda modellerna nära alla fyra punkterna. Skillnaden syns först långt '
             'utanför mätvärdena, och där säger punkterna inget om hur befolkningen utvecklas.')),
    ], 'Linjär modell cirka 71,0 tusen och exponentialmodell cirka 74,3 tusen invånare vid t = 20. Båda modellerna '
       'passar de fyra punkterna, så mätvärdena räcker inte för att välja modell för en prognos så långt fram.',
        ledtrad='Gör både linjär och exponentiell regression i GeoGebra. Jämför hur väl de passar punkterna och vad de '
                'ger vid t = 20.')


def u_5_113(g):
    return ett(g, [
        li(r'\(r=0{,}82\): ett starkt positivt linjärt samband',
           p('De som läser mycket politiska nyheter deltar ofta också mer i samhällsdebatter.')),
        li('Korrelation visar inte orsak',
           p('Ett stort samhällsintresse kan göra att en person både läser mer nyheter och debatterar mer. Det kan också '
             'vara tvärtom: den som debatterar läser nyheter för att förbereda sig.')),
    ], 'Slutsatsen håller inte. Korrelationen visar ett starkt samband, men inte att nyhetsläsningen orsakar '
       'deltagandet. Ett stort samhällsintresse kan till exempel ligga bakom båda.')


def u_5_115(g):
    return ny(g)


def u_5_116(g):
    return ett(g, [
        li(r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)', mt(r'x=\frac{2+10}{2}=6'),
           mt(r'y=\frac{4+8}{2}=6')),
    ], r'Mittpunkten är \((6,\,6)\).')


def u_5_117(g):
    return ett(g, [
        li('Skriv modellen med en kvadrat (kvadratkomplettering)', mt(r'S(x)=-2(x^2-12x)+40'),
           mt(r'=-2\big((x-6)^2-36\big)+40'), mt(r'=-2(x-6)^2+112')),
        li(r'Största värdet: \((x-6)^2\ge0\)', p('Modellen är som störst när x = 6, och då är S(6) = 112.')),
        li(r'Kravet \(S(x)\ge100\)', mt(r'-2x^2+24x+40\ge100'), mt(r'-2x^2+24x-60\ge0'),
           p('Dela med −2 och vänd olikhetstecknet.'), mt(r'x^2-12x+30\le0')),
        li(r'pq-formeln: \(x=6\pm\sqrt{36-30}\)', mt(r'x=6\pm\sqrt6'), mt(r'x_1\approx3{,}55'), mt(r'x_2\approx8{,}45')),
        li('Hela antal påminnelser mellan nollställena',
           p('Uttrycket är högst 0 mellan 3,55 och 8,45. Antalet påminnelser är ett heltal, så 4–8 påminnelser ger '
             'minst 100 svar.')),
    ], 'Största modellvärdet är 112 svar, vid 6 påminnelser. Modellen ger minst 100 svar vid 4–8 påminnelser.')


def u_5_118(g):
    return ett(g, [
        li(r'Punkten ligger på gatan: \(P=(6,\,y)\)', p('Alla punkter på linjen har x-koordinaten 6.')),
        li(r'Lika långt till A och B: \(PA^2=PB^2\)', mt(r'PA^2=(6-1)^2+(y-2)^2'), mt(r'PB^2=(6-9)^2+(y-6)^2'),
           mt(r'25+(y-2)^2=9+(y-6)^2')),
        li('Utveckla kvadraterna', mt(r'y^2-4y+29=y^2-12y+45'), p('y² finns i båda leden och tar ut varandra.'),
           mt(r'29-4y=45-12y'), mt(r'8y=16'), mt(r'y=2')),
        li(r'Avstånden: \(PA=\sqrt{5^2+0^2}\) och \(PB=\sqrt{3^2+4^2}\)', mt(r'PA=5'), mt(r'PB=\sqrt{9+16}=5')),
    ], r'\(P=(6,\,2)\), och avståndet till vart och ett av områdena är 5 längdenheter.')


def u_5_119(g):
    return ett(g, [
        li(r'Riktningskoefficienten \(k=2{,}4\)',
           p('Varje extra informationskontakt hänger enligt modellen ihop med 2,4 poäng högre resultat.')),
        li(r'Konstanten \(m=31\): värdet när \(x=0\)', p('En person utan informationskontakter får enligt modellen 31 poäng.')),
    ], '2,4 är ökningen per extra kontakt och 31 är modellvärdet vid 0 kontakter.')


def u_5_120(g):
    return ett(g, [
        li(r'Sätt modellerna lika: \(68+0{,}4t=72+0{,}4t\)', p('Subtrahera 0,4t från båda leden.'), mt(r'68=72'),
           p('Det stämmer aldrig, så ekvationen saknar lösning.')),
        li(r'Samma riktningskoefficient \(0{,}4\)', p('Linjerna är parallella. B ligger hela tiden 4 procentenheter över A.')),
    ], 'Nej, modellerna är parallella och skiljer alltid 4 procentenheter.')


def u_5_121(g):
    return ett(g, [
        li(r'Sätt \(D(t)=50\,000\)', mt(r'5000\cdot10^{0{,}2t}=50\,000'), mt(r'10^{0{,}2t}=10')),
        li(r'Jämför exponenterna: \(10^{0{,}2t}=10^1\)', mt(r'0{,}2t=1'), mt(r't=5')),
    ], 'Efter 5 månader.')


def u_5_122(g):
    return ett(g, [
        li(r'Linjära modellen: \(L(10)\)', mt(r'L(10)=20\,000+400\cdot10'), mt(r'L(10)=24\,000')),
        li(r'Exponentialmodellen: \(E(10)\)', mt(r'E(10)=20\,000\cdot1{,}02^{10}'), mt(r'E(10)\approx24\,380')),
        li('Skillnaden i antaganden',
           p('L ökar med lika många personer, 400, varje år. E ökar med lika stor andel, 2 %, varje år, så ökningen i '
             'antal blir större för varje år.')),
    ], 'L(10) = 24 000 och E(10) ≈ 24 380, så exponentialmodellen ger störst befolkning. L antar samma ökning i antal '
       'varje år och E samma procentuella ökning.', t=((r',\qquad ', r'\]\['),))


def u_5_123(g):
    return ett(g, [
        li('Medianen är strecket i lådan', p('Strecket står vid 5.')),
        li(r'Kvartilavstånd: \(Q_3-Q_1\)', p('Lådan går från Q₁ = 3 till Q₃ = 7.'), mt(r'Q_3-Q_1=7-3=4')),
    ], 'Medianen är 5 och kvartilavståndet 4.')


def u_5_124(g):
    return ett(g, [
        li(r'Viktat medelvärde med vikterna \(0{,}80\) och \(0{,}20\)', mt(r'0{,}80\cdot7{,}2+0{,}20\cdot6{,}1'),
           mt(r'=5{,}76+1{,}22=6{,}98')),
        li(r'Viktat medelvärde med vikterna \(0{,}60\) och \(0{,}40\)', mt(r'0{,}60\cdot7{,}2+0{,}40\cdot6{,}1'),
           mt(r'=4{,}32+2{,}44=6{,}76')),
        li('Vad skillnaden visar',
           p('Grupp A ger högre värden och står för en större del av svaren än av befolkningen. Därför blir '
             'medelvärdet bland svaren för högt jämfört med hela kommunen.')),
    ], 'Med svarens fördelning 6,98 och med befolkningens 6,76. Grupp A är överrepresenterad bland svaren, så '
       'resultatet blir för högt.')


def u_5_125(g):
    return ett(g, [
        li(r'Biblioteksbesök och serviceärenden: \(r=1\)',
           p('Båda kolumnerna fördubblas, tredubblas och fyrdubblas samtidigt: 30, 60, 90, 120 och 160, 320, 480, 640. '
             'Punkterna ligger exakt på en rät linje.')),
        li('Jämför med invånarantalet',
           p('Biblioteksbesöken är 1,5 per invånare och serviceärendena 8 per 1 000 invånare i alla fyra kommunerna. '
             'Båda växer i takt med kommunens storlek.')),
        li('En tredje variabel förklarar sambandet',
           p('Större kommuner har fler av allt. Korrelationen visar därför inte att biblioteksbesök leder till '
             'serviceärenden.')),
    ], r'\(r=1\), men slutsatsen stöds inte. Kommunstorleken förklarar att båda antalen ökar tillsammans.')


def u_5_126(g):
    return ett(g, [
        li('Kvadratkomplettera', mt(r'D(x)=-4(x^2-12x)+120'), mt(r'=-4\big((x-6)^2-36\big)+120'),
           mt(r'=-4(x-6)^2+264')),
        li(r'Största värdet: \((x-6)^2\ge0\)', p('Modellen är störst när x = 6, och då är D(6) = 264.')),
    ], 'Största modellvärdet är 264 deltagare, vid x = 6.',
        ledtrad='Kvadratkomplettera, så att D(x) skrivs som −4(x − h)² + k. Då kan du läsa av maximipunkten.')


def u_5_127(g):
    return ny(g, ('#Välj en jämförelsefördelning', r'Inom två standardavvikelser: \(\mu-2\sigma\) till \(\mu+2\sigma\)'),
              ledtrad='Vilket intervall motsvarar två standardavvikelser åt vardera hållet i en normalfördelning med '
                      'μ = 0 och σ = 1?')


def u_5_128(g):
    return ett(g, [
        li('75:e percentilen: 75 % av resultaten ligger på eller under värdet',
           p('Personens resultat är lika bra som eller bättre än cirka 75 % av resultaten. Cirka en fjärdedel av '
             'deltagarna har ett högre resultat.')),
    ], 'Cirka 75 % av resultaten ligger på eller under personens resultat.', utan_formel=True)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
