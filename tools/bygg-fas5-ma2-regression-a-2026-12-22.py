r"""Kvalitetslyft fas 5, Ma2c: linjar_regression, första delen 4.15–4.182 (18 uppgifter, 2026-12-22).

Många facit i området var äldre: steg utan rubriker, flera räkningar på samma rad och ordet ”extrapolation”
(4.140, 4.144), som inte används i kursen. Facit skrivs därför om för hand med uppgiftsspecifika rubriker, en
räkning per rad och ”cirka”. Delkortens facit byts samtidigt (`flera`), och enstaka steg byts med `steg`.

Nytt i det allmänna steget: rubriken ”Välj Linjär och läs av …” får GeoGebras modell, till exempel
\(y=2{,}5x+4{,}7\), och ”x = 6” eller ”y = 2,5x + 4,7” i en rubrik skrivs som matematik.

4.136: delfacit a) visar bara lutningen, så att b) inte avslöjas. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-regression-a-2026-12-22.py [--skriv]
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


def u_4_15(g):
    return flera(
        g,
        ([li(r'Uppskatta lutning och startvärde: \(y=kx+m\)',
             p('En rimlig linje genom punkterna stiger med cirka 3,4 per steg i \\(x\\) och skär \\(y\\)-axeln vid cirka 20.'),
             mt(r'y\approx3{,}4x+20'))],
         r'En möjlig modell är \(y\approx3{,}4x+20\).'),
        ([li(r'Sätt in \(x=7\) i \(y=3{,}4x+20\)', mt(r'y\approx3{,}4\cdot7+20'), mt(r'y\approx23{,}8+20=43{,}8'))],
         r'\(y\approx44\).'),
        ([li(r'Mätpunkterna finns för \(1\le x\le6\)',
             p('Värdet \\(x=20\\) ligger långt utanför det intervallet, och vi vet inte om sambandet är linjärt så långt.'))],
         r'Mätpunkterna ligger mellan \(x=1\) och \(x=6\), så \(x=20\) är långt utanför mätintervallet.'),
        ledtrad=r'a) Läs av hur mycket linjen stiger per steg i \(x\) och var den skär \(y\)-axeln. '
                r'c) Jämför \(x=20\) med intervallet där mätdata finns.')


def u_4_24(g):
    return ett(g, [
        li(r'Punkten ligger långt till höger och under \(y=2{,}4x+5{,}1\)',
           p('Den drar den högra delen av regressionslinjen nedåt, så lutningen blir mindre än 2,4.')),
        li(r'Sambandet blir svagare och \(|r|\) kan minska',
           p('Punkten avviker från det linjära mönstret som de andra punkterna följer.'),
           p('Exakt hur mycket lutningen och \\(|r|\\) ändras går inte att avgöra utan punktens koordinater.')),
    ], r'Punkten drar ned linjen i höger ände, så lutningen minskar. Sambandet blir svagare och \(|r|\) kan minska.')


REG = ('Skriv \\(x\\)-värdena i kolumn A och \\(y\\)-värdena i kolumn B i GeoGebras kalkylblad, markera dem och välj '
       '<strong>Tvåvariabels regressionsanalys</strong>. Välj <strong>Linjär</strong> som regressionsmodell.')


def u_4_136(g):
    return flera(
        g,
        ([li(r'Linjär regression i GeoGebra: \(y=kx+m\)', p(REG + ' I ekvationen som GeoGebra visar står 1.99 framför x.')),
          li(r'Lutningen \(k\) är talet framför \(x\)', mt(r'k\approx1{,}99'))],
         r'\(k\approx1{,}99\).'),
        ([li(r'Skärningen \(m\) är konstanttermen i \(y=1{,}99x+5{,}09\)',
             p('GeoGebras linjära regression ger y = 1.99x + 5.09. Konstanttermen är där linjen skär \\(y\\)-axeln.'),
             mt(r'm\approx5{,}09'))],
         r'\(m\approx5{,}09\).'),
        ([li(r'Sätt in \(x=6\) i \(y=1{,}99x+5{,}09\)', mt(r'y=1{,}99\cdot6+5{,}09'), mt(r'y=11{,}94+5{,}09\approx17{,}03'))],
         'Cirka 17,03.'))


def u_4_137(g):
    return ny(g, ('#Läs av koefficienten framför x', r'Läs av koefficienten framför \(x\) i \(y=4{,}2x+18\)'),
              ('#Tolka förändringen', r'Öka \(x\) med 1 och jämför'),
              ('#Beräkna modellens värde', r'Multiplicera först: \(4{,}2\cdot5=21\)'),
              (mt(r'4{,}2(x+1)+18-(4{,}2x+18)=4{,}2'),
               mt(r'4{,}2(x+1)+18-(4{,}2x+18)') + mt(r'=4{,}2x+4{,}2+18-4{,}2x-18') + mt(r'=4{,}2')))


def u_4_138(g):
    return ny(g)


def u_4_139(g):
    return ny(g)


def u_4_140(g):
    return flera(
        g,
        ([li(r'Sätt in \(t=20\) i \(h(t)=3{,}2t+14\)', mt(r'h(20)=3{,}2\cdot20+14'), mt(r'h(20)=64+14=78'))], '78 cm.'),
        ([li(r'Mätningarna finns för \(0\le t\le8\)',
             p('Vecka 20 ligger långt utanför mätperioden. Vi vet inte om plantan fortsätter att växa lika snabbt så länge.'))],
         'Nej. Vecka 20 ligger långt utanför mätperioden.'))


def u_4_141(g):
    return steg(g, {
        9: li(r'Punkten \((5,20)\) avviker från mönstret \(y=2x+1\)',
              p('De fyra första punkterna ligger exakt på linjen \\(y=2x+1\\), men punkten \\((5,20)\\) ligger långt ovanför.')),
        10: li('Både lutningen och skärningen ändras tydligt',
               p('Med punkten blir lutningen 3,8 i stället för 2, och skärningen med \\(y\\)-axeln blir −2,6 i stället för 1.')),
    })


def u_4_143(g):
    return flera(
        g,
        ([li(r'1,8 är talet framför \(x\) i \(y=1{,}8x+42\)',
             p('Modellen säger att testresultatet ökar med 1,8 för varje extra träningspass.'))],
         'Resultatet ökar med 1,8 per träningspass.'),
        ([li(r'Sätt in \(x=10\) i \(y=1{,}8x+42\)', mt(r'y=1{,}8\cdot10+42'), mt(r'y=18+42=60'))], '60.'))


def u_4_144(g):
    return flera(
        g,
        ([li(r'Sätt in \(x=40\) i \(y=2{,}4x+31\)', mt(r'y=2{,}4\cdot40+31'), mt(r'y=96+31=127'))], '127.'),
        ([li(r'Jämför med dataintervallet \(5\le x\le18\)',
             p('\\(40&gt;18\\), så \\(x=40\\) ligger utanför dataintervallet. Prognosen bör därför användas försiktigt.'))],
         'Utanför dataintervallet.'))


def u_4_145(g):
    return ett(g, [
        li(r'Påstående 1: modellen når 0 när \(100-1{,}8n=0\)', mt(r'100-1{,}8n=0'), mt(r'1{,}8n=100'), mt(r'n\approx55{,}6'),
           p('Det motsvarar cirka 5 560 laddningscykler, långt utanför det uppmätta intervallet \\(0\\le n\\le10\\). '
             'Modellen behöver inte fortsätta linjärt så långt, så påståendet håller inte.')),
        li(r'Påstående 2: \(r=-0{,}98\) visar ett samband, inte en orsak',
           p('Korrelationskoefficienten visar ett starkt negativt linjärt samband i mätningarna. Den visar inte att '
             'laddningscyklerna ensamma orsakar hela minskningen.')),
    ], 'Inget av påståendena är tillräckligt underbyggt.')


def u_4_146(g):
    return steg(g, {
        5: li(r'Sätt in \(x=8\) i \(y=5{,}7x+42{,}9\)', mt(r'y=5{,}7\cdot8+42{,}9'), mt(r'y=45{,}6+42{,}9=88{,}5')),
        6: li(r'Mätvärdena finns bara för \(1\le x\le5\)',
              p('Värdet vid \\(x=8\\) är en prognos utanför mätintervallet, så vi vet inte om det linjära sambandet '
                'fortsätter så långt.')),
        7: None,
    })


def u_4_147(g):
    return ett(g, [
        li(r'Påstående 1: modellen ger \(3{,}2\cdot30+48=144\)', mt(r'3{,}2\cdot30+48=144'),
           p('Men \\(x=30\\) ligger långt utanför mätområdet \\(2\\le x\\le8\\). Det finns inget stöd för att modellen '
             'gäller så långt.')),
        li(r'Påstående 2: \(r=0{,}96\) visar ett samband, inte en orsak',
           p('Det höga värdet på \\(r\\) visar ett starkt linjärt samband i datamaterialet, men inte att utbildningen '
             'orsakar den högre produktionen. Andra faktorer kan påverka både utbildningstid och produktion.')),
    ], 'Inget av påståendena är tillräckligt motiverat av undersökningen.')


def u_4_148(g):
    return ett(g, [
        li(r'Modellens värde vid \(x=7\)', mt(r'y=4{,}2\cdot7+18'), mt(r'y=29{,}4+18=47{,}4')),
        li(r'Mätvärde minus modellvärde: \(44-47{,}4\)', mt(r'44-47{,}4=-3{,}4')),
        li('Negativ skillnad: mätvärdet ligger under linjen',
           p('Mätvärdet ligger 3,4 enheter under modellens värde, så modellen överskattar det.')),
    ], 'Skillnaden är −3,4. Modellen överskattar mätvärdet med 3,4 enheter.')


def u_4_158(g):
    return flera(
        g,
        ([li(r'Sätt in \(x=15\) i \(y=1{,}8x+24\)', mt(r'y=1{,}8\cdot15+24'), mt(r'y=27+24=51'))], '51.'),
        ([li(r'1,8 är koefficienten framför \(x\)', p('När \\(x\\) ökar med 1 ökar modellens värde med 1,8.'))],
         r'Ökningen per enhet i \(x\) är 1,8.'))


def u_4_159(g):
    return ett(g, [
        li(r'Lös \(24-1{,}6t=-20\)', mt(r'24-1{,}6t=-20'), mt(r'1{,}6t=44'), mt(r't=27{,}5')),
        li(r'Modellen bygger på \(0\le t\le6\)',
           p('27,5 timmar ligger långt utanför intervallet där modellen togs fram. Temperaturen kan påverkas av annat '
             'och behöver inte fortsätta sjunka linjärt så länge.')),
    ], 'Beräkningen är korrekt inom modellen, men slutsatsen om verkligheten är inte säker.')


def u_4_160(g):
    return flera(
        g,
        ([li(r'Sätt in \(x=12\) i \(y=4{,}6x+28\)', mt(r'y=4{,}6\cdot12+28'), mt(r'y=55{,}2+28=83{,}2'))], '83,2.'),
        ([li(r'Konstanten är modellens värde när \(x=0\)', mt(r'y=4{,}6\cdot0+28=28'),
             p('Konstanten 28 är modellens startvärde.'))],
         'Startvärdet i modellen är 28.'))


def u_4_182(g):
    return flera(
        g,
        ([li(r'Riktningskoefficienten 3,8 i \(y=3{,}8x+19{,}5\)',
             p('Modellen förutsäger att testresultatet ökar med cirka 3,8 för varje ytterligare träningsvecka.'))],
         'Testresultatet ökar enligt modellen med cirka 3,8 för varje träningsvecka.'),
        ([li(r'Mätdata finns för \(1\le x\le6\)',
             p('Att använda modellen vid \\(x=30\\) är en prognos långt utanför mätintervallet. Inget i data visar att '
               'ökningen fortsätter linjärt så länge.'))],
         r'Mätvärdena ligger mellan \(x=1\) och \(x=6\), så 30 veckor är långt utanför mätintervallet.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
