r"""Kvalitetslyft fas 5, Ma2a: vard_omsorgsprogrammet, andra delen 5.53–5.180 (2026-12-22).

Samma huvud och arbetssätt som `bygg-fas5-ma2-vard-a-2026-12-22.py`. Facit med tomma rubriker får steglistor med
rubriker, formeln utskriven och en räkning per rad. Exponentialekvationer löses grafiskt i GeoGebra. Andragrads-
ekvationen i 5.56 löses med pq-formeln. 5.56, 5.57 och 5.60 har andra delar på papper än i delkorten och får ett eget
huvudfacit (`eget`), och delkorten får egna ledtrådar.

Alla svar är kontrollräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-vard-b-2026-12-22.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, delf, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'vard_omsorgsprogrammet'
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




def u_5_53(g):
    return ny(g)


def u_5_54(g):
    return flera(
        g,
        ([li(r'Lös \(96\cdot0{,}84^t=30\) grafiskt', gg_skarning('96*0.84^x', '30')),
          li('Läs av skärningspunkten', mt(r't\approx6{,}67'))], 'Efter cirka 6,7 timmar.'),
        ([li(r'Modellens värde: \(B(6)=96\cdot0{,}84^6\)', mt(r'B(6)\approx33{,}7')),
          li(r'Skillnaden: \(39-33{,}7\)', mt(r'39-33{,}7=5{,}3'))],
         'Mätningen är cirka 5,3 procentenheter högre än modellens värde.'),
        ([li('Modellen är en förenkling',
             p('Belastning, batteriets skick och temperatur kan ändras. Mätningen visar att batteriet just nu laddas ur '
               'långsammare än modellen säger.'))],
         'Mätningen visar att batteriet just nu inte följer modellen, så tiden till laddning behöver räknas om.'),
        ledtrad='Rita modellen och linjen y = 30 i GeoGebra. Beräkna sedan B(6) och jämför med 39.')


def u_5_55(g):
    return ett(g, [
        li(r'P ligger i korridoren: \(P=(x,\,4)\)', p('Alla punkter på linjen y = 4 har y-koordinaten 4.')),
        li(r'Lika avstånd: \(PA^2=PB^2\)', mt(r'(x-1)^2+(4-1)^2='), mt(r'=(x-9)^2+(4-7)^2'),
           p('Båda leden innehåller 3² = 9, som tar ut varandra.'), mt(r'(x-1)^2=(x-9)^2')),
        li(r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'x^2-2x+1=x^2-18x+81'), mt(r'16x=80'), mt(r'x=5')),
    ], r'\(P=(5,\,4)\)')


def u_5_56(g):
    a = [li(r'Team B: \(20-x\) personer', p('Låt team A ha x personer.')),
         li(r'Antalet par: \(x(20-x)=96\)', mt(r'20x-x^2=96'), mt(r'x^2-20x+96=0')),
         li(r'pq-formeln: \(x=10\pm\sqrt{10^2-96}\)', mt(r'x=10\pm\sqrt{4}=10\pm2'), mt(r'x_1=8,\ x_2=12')),
         li(r'Kontroll: \(8\cdot12\)', mt(r'8\cdot12=96'))]
    b = [li(r'Det större teamet: \(20-8\)', mt(r'20-8=12'))]
    c = [li(r'Antalet par: \(P(x)=x(20-x)\)', p('Nollställena är x = 0 och x = 20.')),
         li(r'Symmetrilinjen: \(x=\dfrac{0+20}{2}=10\)', mt(r'P(10)=10\cdot10=100'),
            p('Parabeln är nedåtvänd, så 100 är det största värdet.'))]
    return eget(
        g,
        ((a, '8 personer.', 'Om A har x personer har B 20 − x. Antalet par är x(20 − x).'),
         (b, '12 personer.', 'De två teamen har tillsammans 20 personer.'),
         (c, '100 par.', 'Var ligger symmetrilinjen för P(x) = x(20 − x)?')),
        ((a, 'Teamen har 8 och 12 personer.'), (b, '12 personer.'),
         (c, r'\(P(x)=x(20-x)\) har sitt största värde \(P(10)=100\), så det kan bli som mest 100 par.')))


def u_5_57(g):
    a = [li(r'Två villkor: \(x+y=30\) och \(20x+50y=990\)', p('Låt x vara antalet korta besök och y antalet långa.')),
         li(r'Substitution: \(y=30-x\)', mt(r'20x+50(30-x)=990'), mt(r'1500-30x=990'), mt(r'30x=510'), mt(r'x=17'))]
    b = [li(r'Långa besök: \(30-17\)', mt(r'30-17=13'), p('Kontroll:'), mt(r'20\cdot17+50\cdot13=990'))]
    c = [li(r'Dokumentation: \(30\cdot6\) minuter', mt(r'30\cdot6=180')),
         li(r'Total tid: \(990+180\)', mt(r'990+180=1\,170'))]
    return eget(
        g,
        ((a, '17 korta besök.', 'Skriv en ekvation för antalet besök och en för den totala tiden.'),
         (b, '13 långa besök.', 'Hur många av de 30 besöken är inte korta?'),
         (c, '1 170 minuter.', 'Dokumentationen gäller alla 30 besök.')),
        ((a + b, '17 korta och 13 långa besök.'), (c, '1 170 minuter.')),
        ledtrad='Låt x vara antalet korta besök och y antalet långa. Använd både antalet besök och den totala tiden.')


def u_5_58(g):
    return flera(
        g,
        ([li(r'Sätt in \(d=3\)', mt(r'S(3)=\frac{450}{3^2}=\frac{450}{9}'), mt(r'S(3)=50'))], '50.',
         r'Sätt in d = 3 i modellen.'),
        ([li(r'Lös \(\dfrac{450}{d^2}=18\)', mt(r'd^2=\frac{450}{18}=25'), mt(r'd=5'),
             p('Avståndet är positivt, så d = −5 förkastas.'))], '5 m.',
         r'Sätt S(d) = 18 och lös ut d².'))


def u_5_59(g):
    return flera(
        g,
        ([li(r'Villkoret: \(E(t)=L(t)+20\)', mt(r'120\cdot1{,}05^t=140+9t')),
          li('Lös grafiskt i GeoGebra', gg_skarning('120*1.05^x', '140+9x'), mt(r't\approx20{,}2'))],
         'Efter cirka 20,2 månader.'),
        ([li(r'Linjära modellen: \(L(12)=120+9\cdot12\)', mt(r'L(12)=228')),
          li(r'Exponentialmodellen: \(E(12)=120\cdot1{,}05^{12}\)', mt(r'E(12)\approx215{,}5'),
             p('Efter 12 månader ligger den linjära modellen fortfarande högre.'))],
         'Cirka 228 ärenden enligt den linjära modellen och 216 enligt exponentialmodellen.'),
        ([li('Modellerna bygger på antaganden',
             p('Bemanning, arbetssätt och efterfrågan kan förändras. Bara jämförelser med verkliga data kan visa vilken '
               'modell som passar bäst.'))],
         'Modellerna bygger på antaganden, och bemanning, arbetssätt och efterfrågan kan förändras.'))


def u_5_60(g):
    a = [li(r'Dividera ekvationerna: \(\dfrac{S(6)}{S(2)}=\dfrac{C\cdot6^a}{C\cdot2^a}\)', p('C tar ut sig.'),
            mt(r'\frac{20}{180}=3^a'), mt(r'\frac19=3^a')),
         li(r'\(\dfrac19=3^{-2}\)', mt(r'a=-2'))]
    b = [li(r'Sätt in \(S(2)=180\): \(C\cdot2^{-2}=180\)', mt(r'\frac{C}{4}=180'), mt(r'C=720'))]
    c = [li(r'Lös \(\dfrac{720}{d^2}=45\)', mt(r'd^2=\frac{720}{45}=16'), mt(r'd=4'))]
    return eget(
        g,
        ((a, r'\(a=-2\)', 'Dividera S(6) = 20 med S(2) = 180, så att C försvinner.'),
         (b, r'\(C=720\)', 'Sätt in a = −2 och en av mätningarna.'),
         (c, '4 m.', 'Modellen är S(d) = 720/d². Sätt S(d) = 45.')),
        ((a + b, r'\(a=-2\) och \(C=720\)'), (c, '4 m.')),
        ledtrad='Dividera ekvationerna S(6) = 20 och S(2) = 180 för att eliminera C.')


def u_5_64(g):
    return ett(g, [
        li(r'Jämför standardavvikelserna: \(8{,}7\gt3{,}2\)',
           p('Enhet B har den större standardavvikelsen, så väntetiderna varierar mer kring medelvärdet.')),
    ], 'Enhet B')


def u_5_65(g):
    return ny(g)


def u_5_68(g):
    return ett(g, [
        li('Diagonalen är hypotenusa', p('Rummets sidor är kateter i en rätvinklig triangel.')),
        li(r'Pythagoras sats: \(d^2=7{,}0^2+4{,}5^2\)', mt(r'd^2=49+20{,}25'), mt(r'd^2=69{,}25'),
           mt(r'd=\sqrt{69{,}25}\approx8{,}3')),
    ], 'Den raka sträckan är cirka 8,3 m.')


def u_5_144(g):
    return ny(g)


def u_5_146(g):
    return ny(g, ('#Arean som funktion av x', r'Arean: \(A(x)=x(12-x)\)'),
              ('#Symmetrilinjen ligger mitt emellan nollställena', r'Symmetrilinjen mitt mellan nollställena 0 och 12'))


def u_5_147(g):
    return ett(g, [
        li(r'Korta besök: \(20-y\)', p('Låt y vara antalet långa besök.')),
        li(r'Total tid: \(15(20-y)+30y=390\)', mt(r'300+15y=390'), mt(r'15y=90'), mt(r'y=6')),
    ], '6 långa besök.')


def u_5_156(g):
    return ny(g)


def u_5_157(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=24\) och \(30x+45y=870\)', p('Låt x vara antalet korta besök och y antalet långa.')),
        li(r'Substitution: \(x=24-y\)', mt(r'30(24-y)+45y=870'), mt(r'720+15y=870'), mt(r'15y=150'), mt(r'y=10')),
        li(r'Korta besök: \(x=24-10\)', mt(r'x=14')),
    ], '14 korta och 10 långa besök.')


def u_5_158(g):
    return ny(g, ('#Sätt in x-värdet i funktionsuttrycket', r'Sätt in \(d=5\)'))


def u_5_160(g):
    return ett(g, [
        li('Den 90:e percentilen',
           p('Percentilen anger hur stor andel av värdena som ligger på eller under värdet. Vid den 90:e percentilen är '
             'det cirka 90 % av väntetiderna.')),
    ], 'Cirka 90 % ligger på eller under värdet', utan_formel=True)


def u_5_175(g):
    inom = li(r'Inom \(\mu\pm2\sigma\): GeoGebras sannolikhetskalkylator',
              p('Välj normalfördelning med μ = 0 och σ = 1, välj Intervall och ange −2 och 2.'), mt(r'P\approx0{,}9545'))
    return flera(
        g,
        ([inom,
          li(r'Alla tio inom: \(0{,}9545^{10}\)', p('Proverna är oberoende, så sannolikheterna multipliceras.'),
             mt(r'0{,}9545^{10}\approx0{,}628')),
          li(r'Använd komplementhändelsen: \(1-0{,}628\)', mt(r'1-0{,}628\approx0{,}372'), p('Det är cirka 37 %.'))],
         'Cirka 37 %.'),
        ([inom,
          li(r'Villkoret: \(0{,}9545^n\lt0{,}5\)',
             p('Minst ett värde utanför är mer sannolikt än inte när sannolikheten att alla ligger inom är under 0,5.')),
          li('Lös grafiskt i GeoGebra', gg_skarning('0.9545^x', '0.5'), mt(r'n\approx14{,}88'),
             p('n måste vara ett heltal större än 14,88.'))],
         '15 provsorter.'),
        ledtrad=r'Hur stor andel ligger inom \(\mu\pm2\sigma\)? Beräkna sannolikheten att alla värden ligger inom '
                r'intervallen och använd sedan komplementhändelsen.')


def u_5_179(g):
    q = li(r'Faktor på 8 timmar: \(q=0{,}5^{8/6}\)', p('Halveringstiden är 6 timmar.'), mt(r'q\approx0{,}3969'))
    return flera(
        g,
        ([q,
          li(r'Före dos 2: \(400q\)', mt(r'400\cdot0{,}3969\approx158{,}7')),
          li(r'Före dos 3: \((158{,}7+400)\cdot q\)', mt(r'558{,}7\cdot0{,}3969\approx221{,}7')),
          li(r'Före dos 4: \((221{,}7+400)\cdot q\)', mt(r'621{,}7\cdot0{,}3969\approx246{,}7'))],
         'Cirka 246,7 mg.'),
        ([q,
          li(r'Gränsvärdet ändras inte: \(M=(M+400)\cdot q\)', mt(r'M-qM=400q'), mt(r'M=\frac{400q}{1-q}')),
          li(r'Sätt in \(q\approx0{,}3969\)', mt(r'M\approx\frac{158{,}7}{0{,}6031}'), mt(r'M\approx263{,}2'),
             p('Räknar man vidare dos för dos närmar sig värdena 263 mg.'))],
         'Cirka 263,2 mg.'))


def u_5_180(g):
    return ny(g)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
