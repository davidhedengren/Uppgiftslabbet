r"""Kvalitetslyft fas 5, Ma2a: vvs_fastighetsprogrammet, första delen 5.69–5.89 (2026-12-22).

Samma huvud och arbetssätt som `bygg-fas5-ma2-vard-b-2026-12-22.py`. Facit med tomma rubriker får steglistor med
rubriker, formeln utskriven och en räkning per rad. Exponentialekvationer löses grafiskt i GeoGebra och
andragradsekvationer med pq-formeln. Uppgifter med flera svarsfält men utan a)/b) i texten får ett sammanhängande
facit. Ordet extrapolation tas bort ur 5.83.

Alla svar är kontrollräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-vvs-a-2026-12-22.py [--skriv]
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


def u_5_69(g):
    return ett(g, [
        li(AVST, mt(r'AV=\sqrt{(4-1)^2+(5-1)^2}'), mt(r'=\sqrt{9+16}=5')),
        li(r'V och B har samma y-koordinat: \(VB=10-4\)', mt(r'VB=6')),
        li(r'Via ventilen: \(AV+VB\)', mt(r'5+6=11')),
        li(r'Direkt: \(AB=\sqrt{(10-1)^2+(5-1)^2}\)', mt(r'AB=\sqrt{81+16}'), mt(r'=\sqrt{97}\approx9{,}85')),
        li(r'Skillnaden: \(11-9{,}85\)', mt(r'11-9{,}85=1{,}15')),
        li(r'Ökning i procent: \(\dfrac{1{,}15}{9{,}85}\)', mt(r'\frac{1{,}15}{9{,}85}\approx0{,}117'),
           p('Det är cirka 11,7 %.')),
    ], '11 m, vilket är cirka 1,15 m eller 11,7 % längre än direktsträckan.')


def u_5_70(g):
    return ny(g)


def u_5_71(g):
    return ny(g)


def u_5_72(g):
    return ett(g, [
        li(r'P ligger i zonen: \(P=(5,\,y)\)', p('Alla punkter på linjen x = 5 har x-koordinaten 5.')),
        li(r'Lika avstånd: \(PA^2=PB^2\)', mt(r'(5-1)^2+(y-2)^2='), mt(r'=(5-9)^2+(y-8)^2'),
           p('Båda leden innehåller 4² = 16, som tar ut varandra.'), mt(r'(y-2)^2=(y-8)^2')),
        li(r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'y^2-4y+4=y^2-16y+64'), mt(r'12y=60'), mt(r'y=5')),
        li(r'Direkt från R: \(RA+RB\)', mt(r'RA=\sqrt{(5-1)^2+(-1-2)^2}=5'), mt(r'RB=\sqrt{(5-9)^2+(-1-8)^2}'),
           mt(r'RB=\sqrt{97}\approx9{,}85'), mt(r'RA+RB\approx14{,}85')),
        li(r'Via P: \(RP+PA+PB\)', p('R och P ligger på samma lodräta linje, så RP = 5 − (−1) = 6.'),
           mt(r'PA=\sqrt{4^2+3^2}=5'), mt(r'6+5+5=16')),
    ], r'\(P=(5,\,5)\). Direktdragningen är kortast, cirka 14,85 m jämfört med 16 m via P.')


def u_5_73(g):
    return ett(g, [
        li(r'Sätt in \(q=120\)', mt(r'\Delta p=0{,}018\cdot120^2'), mt(r'=0{,}018\cdot14\,400=259{,}2')),
        li(r'Lös \(0{,}018q^2=200\)', mt(r'q^2=\frac{200}{0{,}018}'), mt(r'q^2\approx11\,111')),
        li(r'Ta roten: \(q=\sqrt{11\,111}\)', mt(r'q\approx105{,}4'), p('Luftflödet är positivt.')),
    ], '259,2 Pa och cirka 105 L/s.')


def u_5_74(g):
    return ny(g)


def u_5_75(g):
    return ett(g, [
        li(r'Cirkelns area med diameter \(d\): \(A=\dfrac{\pi d^2}{4}\)', mt(r'A=\frac{\pi}{4}\cdot60^2-\frac{\pi}{4}\cdot40^2'),
           mt(r'A=\frac{\pi}{4}(60^2-40^2)')),
        li(r'Konjugatregeln: \(a^2-b^2=(a+b)(a-b)\)', mt(r'60^2-40^2=(60+40)(60-40)'), mt(r'=100\cdot20=2000')),
        li(r'Arean: \(\dfrac{\pi}{4}\cdot2000\)', mt(r'A=500\pi\approx1571\ \text{mm}^2')),
    ], r'Cirka \(1571\ \text{mm}^2\).')


def u_5_76(g):
    return ett(g, [
        li(r'Sätt modellerna lika: \(-0{,}8x+40=-1{,}1x+44{,}5\)', mt(r'0{,}3x=4{,}5'), mt(r'x=15'),
           p('Båda modellerna ger då 28 °C.')),
        li(r'Sätt in \(x=-10\) i båda', mt(r'T_A=-0{,}8\cdot(-10)+40=48'), mt(r'T_B=-1{,}1\cdot(-10)+44{,}5'),
           mt(r'T_B=55{,}5')),
    ], 'Modellerna ger samma värde vid 15 °C. Vid −10 °C ger modell B högst framledningstemperatur, 55,5 °C mot 48 °C.',
        t=((r',\qquad ', r'\]\['),))


def u_5_77(g):
    return ett(g, [
        li(r'Skillnader: \(\Delta x=7-1\) och \(\Delta y=10-2\)', mt(r'\Delta x=6'), mt(r'\Delta y=8')),
        li(r'Pythagoras sats: \(d=\sqrt{\Delta x^2+\Delta y^2}\)', mt(r'd=\sqrt{6^2+8^2}'), mt(r'=\sqrt{100}=10')),
    ], '10 m.')


def u_5_78(g):
    return ett(g, [
        li(r'Lös \(120+18t=120\cdot1{,}12^t\) grafiskt', gg_skarning('120+18x', '120*1.12^x'),
           p('Den ena skärningen är t = 0.'), mt(r't\approx4{,}74')),
        li(r'Efter skärningen: \(L(10)\) och \(E(10)\)', mt(r'L(10)=120+18\cdot10=300'),
           mt(r'E(10)=120\cdot1{,}12^{10}\approx373'), p('Exponentialmodellen ger störst tryckfall.')),
        li(r'Vid \(t=15\): \(L(15)=390\) och \(E(15)\approx657\)',
           p('Mätdata finns bara för de sex första veckorna. Vecka 15 ligger långt utanför mätvärdena, så den stora '
             'skillnaden säger inte vilken modell som stämmer. Det behövs nya mätningar.')),
    ], 'Modellerna ger samma värde igen efter cirka 4,74 veckor. Därefter ger exponentialmodellen störst tryckfall, men '
       'jämförelsen vid 15 veckor är osäker.',
        t=((r',\qquad ', r'\]\['),),
        ledtrad='Rita båda modellerna i GeoGebra och sök den andra skärningspunkten. Jämför sedan modellerna vid till '
                'exempel t = 10.')


def u_5_79(g):
    return ett(g, [
        li(r'Bryt ut \(-0{,}04\) ur x-termerna', mt(r'P(x)=-0{,}04(x^2-8x)+6{,}4')),
        li(r'Kvadratkomplettera: \(x^2-8x=(x-4)^2-16\)', p('Sätt in i P(x):'), mt(r'-0{,}04\big((x-4)^2-16\big)+6{,}4'),
           p('Multiplicera in −0,04, som ger −0,04 · (−16) = 0,64.'),
           mt(r'P(x)=-0{,}04(x-4)^2+7{,}04')),
        li(r'Största värdet när \((x-4)^2=0\)',
           p('Kvadraten är aldrig negativ, så P är störst när x = 4. Då är P(4) = 7,04.')),
        li(r'Sätt \(P(x)=6{,}4\)', mt(r'-0{,}04x^2+0{,}32x=0'), mt(r'x(-0{,}04x+0{,}32)=0')),
        li(r'Nollproduktmetoden: \(x=0\) eller \(-0{,}04x+0{,}32=0\)', mt(r'0{,}04x=0{,}32'), mt(r'x=8')),
    ], r'Störst effekt, 7,04 kW, vid inställningen \(x=4\). Effekten 6,4 kW fås vid \(x=0\) och \(x=8\).')


def u_5_80(g):
    return ett(g, [
        li(r'Lös \(18+42\cdot0{,}82^t=30\) grafiskt', gg_skarning('18+42*0.82^x', '30')),
        li('Läs av skärningspunkten', mt(r't\approx6{,}31')),
    ], 'Efter cirka 6,3 timmar.', ledtrad='Rita T(t) och linjen y = 30 i GeoGebra och sök skärningspunkten.')


def u_5_81(g):
    return ett(g, [
        li(r'Sätt trycken lika: \(420-0{,}012q^2=180+0{,}004q^2\)', mt(r'240=0{,}016q^2'), mt(r'q^2=15\,000')),
        li(r'Ta roten: \(q=\sqrt{15\,000}\)', mt(r'q\approx122{,}5'), p('Luftflödet är positivt.')),
        li(r'Trycket: sätt in \(q^2=15\,000\) i \(p_k\)', mt(r'p_k=180+0{,}004\cdot15\,000'), mt(r'=180+60=240')),
    ], 'Cirka 122 L/s och 240 Pa.')


def u_5_82(g):
    return ett(g, [
        li(r'Arean: \(x(x+0{,}20)=0{,}48\)', mt(r'x^2+0{,}20x-0{,}48=0')),
        li(r'pq-formeln: \(x=-0{,}10\pm\sqrt{0{,}10^2+0{,}48}\)', mt(r'x=-0{,}10\pm\sqrt{0{,}49}'),
           mt(r'x=-0{,}10\pm0{,}70')),
        li('Bara den positiva lösningen', mt(r'x=0{,}60'), p('x = −0,80 är ingen längd.')),
        li(r'Bredden: \(x+0{,}20\)', mt(r'0{,}60+0{,}20=0{,}80')),
    ], '0,60 m × 0,80 m.')


def u_5_83(g):
    return ett(g, [
        li(r'Efter 4 veckor: \(L(4)\) och \(E(4)\)', mt(r'L(4)=95+14\cdot4=151'), mt(r'E(4)=95\cdot1{,}13^4\approx155')),
        li(r'Efter 8 veckor: \(L(8)\) och \(E(8)\)', mt(r'L(8)=95+14\cdot8=207'), mt(r'E(8)=95\cdot1{,}13^8\approx253')),
        li('Långt utanför mätperioden',
           p('Skillnaden mellan modellerna växer snabbt. Ingen av dem är prövad mot mätningar långt utanför mätperioden, '
             'så där kan båda avvika mycket från verkligheten.')),
    ], 'Efter 4 veckor: 151 Pa respektive cirka 155 Pa. Efter 8 veckor: 207 Pa respektive cirka 253 Pa.',
        t=((r',\qquad ', r'\]\['),),
        ledtrad='Beräkna båda modellernas värden vid samma tidpunkter och jämför. Vad vet vi om tryckfallet efter den '
                'period då mätningarna gjordes?')


def u_5_84(g):
    return ny(g, ('#Beräkna modellens andel utanför intervallet', r'Andel utanför: \(100\ \%-95{,}4\ \%\)'),
              ('#Beräkna förväntat antal', r'Förväntat antal: \(0{,}046\cdot80\)'))


def u_5_85(g):
    return ett(g, [
        li(r'Sätt in \(Q=300\): \(300=12d^2\)', mt(r'd^2=\frac{300}{12}=25')),
        li(r'Ta roten: \(d=\sqrt{25}\)', mt(r'd=5'), p('Diametern är positiv.')),
    ], 'Kanalen har diametern 5 dm.')


def u_5_86(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=48\) och \(x=1{,}5y+6\)', p('Låt x vara flödet i gren A och y flödet i gren B.')),
        li(r'Substitution: sätt in \(x=1{,}5y+6\)', mt(r'1{,}5y+6+y=48'), mt(r'2{,}5y=42'), mt(r'y=16{,}8')),
        li(r'Gren A: \(x=48-16{,}8\)', mt(r'x=31{,}2'), p('Kontroll: 1,5 · 16,8 + 6 = 31,2.')),
    ], 'Gren A 31,2 L/min och gren B 16,8 L/min.',
        ledtrad='Låt x vara flödet i gren A och y flödet i gren B. Skriv en ekvation för totalflödet och en för hur A '
                'beror av B.')


def u_5_87(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=960\) och \(x-y=160\)', p('Låt x vara det större flödet och y det mindre.')),
        li('Additionsmetoden: addera ekvationerna', mt(r'2x=1120'), mt(r'x=560')),
        li(r'Det mindre flödet: \(y=960-560\)', mt(r'y=400')),
    ], '560 L/s och 400 L/s.')


def u_5_88(g):
    return ett(g, [
        li(r'Isoleringen: \(A=\pi(r+t)^2-\pi r^2\)', p('Den yttre radien är r + t.')),
        li(r'Kvadreringsregeln: \((r+t)^2=r^2+2rt+t^2\)', mt(r'A=\pi(r^2+2rt+t^2-r^2)'), mt(r'A=\pi(2rt+t^2)')),
        li(r'Sätt in \(r=20\) och \(t=10\)', mt(r'A=\pi(2\cdot20\cdot10+10^2)'), mt(r'=500\pi\approx1571\ \text{mm}^2')),
    ], r'\(A=\pi(2rt+t^2)\), och i exemplet cirka \(1571\ \text{mm}^2\).')


def u_5_89(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=18\) och \(0{,}15x+0{,}25y=3{,}60\)',
           p('Låt x vara antalet 15 cm-delar och y antalet 25 cm-delar. Längderna räknas i meter.')),
        li(r'Substitution: \(x=18-y\)', mt(r'0{,}15(18-y)+0{,}25y=3{,}60'), mt(r'2{,}70+0{,}10y=3{,}60'),
           mt(r'0{,}10y=0{,}90'), mt(r'y=9')),
        li(r'15 cm-delar: \(x=18-9\)', mt(r'x=9'), p('Kontroll: 9 · 0,15 + 9 · 0,25 = 3,60.')),
    ], '9 rördelar av 15 cm och 9 rördelar av 25 cm.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
