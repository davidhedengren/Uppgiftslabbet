r"""Kvalitetslyft fas 5, Ma2c: korrelation_koefficient, andra delen (21 uppgifter, 2026-12-22).

4.221, 4.238, 4.289, 4.292, 4.300 och 4.2052–4.2290. Uppgifterna 4.376–4.383, med stora datamaterial och figurer i
facit, görs i en tredje del.

Samma huvud som `bygg-fas5-ma2-korrelation-a-2026-12-22.py`. Facit med en enda rubrik i ord får steg med rubriker om
vad \(r\) visar. Flervalens svarsrad börjar med det rätta alternativets text.

- 4.289: summatecknet är borta. Facit prövar först \(a\) i GeoGebra och visar sedan villkoret för vågrät linje.
  Uppgiften får `geogebra: true`, eftersom ledtråden redan föreslår ett digitalt verktyg.
- 4.292: kontrollen med formeln för \(r\) är ersatt med GeoGebra (Ma2 använder inte formeln). GeoGebra visar 0.1612.
- 4.300: \(r\) bestäms i GeoGebra i stället för med räknarens LinReg, och uppgiften får `geogebra: true`.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-korrelation-b-2026-12-22.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, delf, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'korrelation_koefficient'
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


def alt(g, *byt):
    """Byt text i alternativens txt före omskrivningen. Varje gammal text måste träffa."""
    ut = json.loads(json.dumps(g['alternativ']))
    for o, n in byt:
        traff = [a for a in ut if o in a['txt']]
        assert traff, (g['id'], o)
        for a in traff:
            a['txt'] = a['txt'].replace(o, n)
    return dict(g, alternativ=ut)


def u_4_221(g):
    return ett(alt(g, ('Sambanden är ungefär lika starka', 'Sambanden är lika starka')), [
        li(r'Samma avstånd till \(\pm1\): \(|r|=0{,}95\) i båda',
           p('Styrkan avgörs av hur nära \\(r\\) ligger 1 eller \\(-1\\), så sambanden är lika starka.')),
        li('Tecknet visar riktningen',
           p('\\(r=0{,}95\\) är ett starkt positivt samband och \\(r=-0{,}95\\) ett starkt negativt samband.')),
    ], 'Sambanden är lika starka men har motsatt riktning')


def u_4_238(g):
    return ett(g, [
        li(r'Punkterna stiger: \(r&gt;0\)', p('Värdet −0,96 är därför uteslutet.')),
        li(r'Punkterna ligger tätt längs en linje: \(r\) nära 1', p('Värdet 0,08 skulle betyda nästan inget samband.')),
    ], '0,96 är rimligast.')


def u_4_289(g):
    return dict(ett(g, [
        li(r'\(r=0\): regressionslinjen är vågrät',
           p('När det inte finns något linjärt samband har regressionslinjen lutningen 0.')),
        li(r'Pröva värden på \(a\) i GeoGebra',
           p('Med \\(a=1\\) blir \\(r\\) negativ och med \\(a=2\\) positiv, så det sökta värdet ligger mellan 1 och 2.')),
        li(r'Medelvärdet av \(x\)-värdena: \(\bar x=2{,}5\)',
           p('Punkternas avstånd i \\(x\\)-led till \\(\\bar x\\) är \\(-1{,}5\\), \\(-0{,}5\\), \\(0{,}5\\) och \\(1{,}5\\).')),
        li(r'Lutningen är 0 när avstånden gånger \(y\) har summan 0',
           p('Produkterna är \\((-1{,}5)\\cdot1\\), \\((-0{,}5)\\cdot3\\), \\(0{,}5\\cdot2\\) och \\(1{,}5a\\).'),
           mt(r'-1{,}5-1{,}5+1+1{,}5a=0'),
           mt(r'-2+1{,}5a=0'), mt(r'a=\frac{2}{1{,}5}=\frac43')),
    ], r'\(a=\tfrac43\approx1{,}33\)'), geogebra=True, miniräknare=True)


def u_4_292(g):
    return ett(g, [
        li(r'Inom varje grupp: \(r=1\)', p('I varje grupp ligger punkterna exakt på en linje med lutningen 1.')),
        li(r'Alla sex punkterna i GeoGebra: \(r\approx0{,}16\)',
           p('Skriv \\(x\\)-värdena 1, 2, 3, 11, 12, 13 i kolumn A och \\(y\\)-värdena 1, 2, 3, 1, 2, 3 i kolumn B. Med '
             '<strong>Tvåvariabels regressionsanalys</strong>, <strong>Linjär</strong> och Σx står 0.1612 på raden r.'),
           mt(r'r\approx0{,}16')),
        li(r'Grupperna ligger 10 steg isär i \(x\)-led',
           p('Grupperna har samma \\(y\\)-värden, så den bästa linjen genom alla sex punkterna blir nästan vågrät. När '
             'man slår ihop grupper kan ett starkt samband nästan försvinna.')),
    ], r'\(r\approx0{,}16\)')


def u_4_300(g):
    d = flera(
        g,
        ([li(r'Linjär regression i GeoGebra: läs av \(r\)',
             p('Skriv åldern i kolumn A och priset i kolumn B i GeoGebras kalkylblad, markera dem och välj '
               '<strong>Tvåvariabels regressionsanalys</strong>. Välj <strong>Linjär</strong> och klicka på Σx. På '
               'raden r står −0.9851.'),
             mt(r'r\approx-0{,}99')),
          li(r'\(r\approx-0{,}99\) ligger mycket nära \(-1\)',
             p('Det är ett mycket starkt negativt linjärt samband: ju äldre bil, desto lägre pris.'))],
         r'\(r\approx-0{,}99\), ett mycket starkt negativt samband.',
         'Skriv ålder och pris i två kolumner i GeoGebra och använd Tvåvariabels regressionsanalys.'),
        ([li(r'Kronor i stället för tkr: alla priser gånger 1 000',
             p('Punkterna i spridningsdiagrammet ligger kvar i samma mönster. Bara skalan på \\(y\\)-axeln ändras, så '
               '\\(r\\) är oförändrat.'))],
         'Nej. Bara skalan ändras.'),
        ledtrad='Använd linjär regression i GeoGebra. Tänk på vad som händer med spridningsdiagrammet om alla priser '
                'multipliceras med samma tal.')
    d.update(geogebra=True, miniräknare=True)
    return d


def u_4_2052(g):
    return ett(g, [
        li(r'Punkterna faller: \(r&lt;0\)', p('Det utesluter 0,95 och 0.')),
        li(r'Tätt längs en linje: \(r\) nära \(-1\)', p('Värdet −0,3 skulle betyda att punkterna var mycket utspridda.')),
    ], 'r ≈ −0,95')


def u_4_2053(g):
    return ett(g, [
        li(r'Stark positiv korrelation: \(r\) nära 1',
           p('Veckor med hög glassförsäljning har ofta många drunkningsolyckor.')),
        li('Korrelation visar inte orsak',
           p('Både glassförsäljning och bad ökar när det är varmt. Värmen är en tredje faktor som påverkar båda.')),
    ], 'Båda påverkas troligen av en tredje faktor, till exempel värme.')


def u_4_2054(g):
    return ett(g, [
        li(r'Positivt samband: \(r&gt;0\)', p('Det utesluter −0,3 och −0,9.')),
        li(r'Svagt samband: \(r\) nära 0', p('0,95 är ett starkt samband, så 0,3 passar.')),
    ], 'r = 0,3')


def u_4_2055(g):
    return ett(g, [
        li(r'\(r=0{,}82\): starkt positivt samband', p('Elever som studerar mer har oftast högre resultat.')),
        li(r'Vad \(r\) inte säger',
           p('Det visar inte att varje elev får bättre resultat av fler timmar, och inte vad som orsakar sambandet. '
             '0,82 är heller ingen procentsats.')),
    ], 'Elever som studerar mer har i allmänhet högre resultat.')


def u_4_2106(g):
    return ett(g, [
        li(r'Punkterna stiger: \(r&gt;0\)', p('Det utesluter −0,7.')),
        li(r'Ganska spridda: \(r\) långt från 1',
           p('Punkterna sprids runt en tänkt linje, så sambandet är måttligt. Värdet 0,7 passar bättre än 1.')),
    ], 'r ≈ 0,7')


def u_4_2107(g):
    return ny(g, ('#Läs av r för skostorlek och längd', r'Läs av \(r\) för skostorlek och längd'),
              ('#Tolka r för skostorlek och längd', r'\(r\approx0{,}86\): starkt positivt men inte perfekt'))


def u_4_2108(g):
    return ett(g, [
        li(r'Längd i meter: alla \(x\)-värden delas med 100',
           p('Bara skalan på axeln ändras. Punkterna ligger lika nära en rät linje som förut.')),
        li(r'\(r\) är fortfarande 0,74', p('Korrelationskoefficienten påverkas inte av en ny skala.')),
    ], 'r är oförändrat.')


def u_4_2109(g):
    return ett(g, [
        li(r'Negativ korrelation: \(r&lt;0\)', p('Den ena variabeln minskar oftast när den andra ökar.')),
        li('Skärmtid och sömn',
           p('Ju mer skärmtid sent på kvällen, desto färre timmars sömn brukar man få. I de andra paren ökar båda '
             'variablerna tillsammans.')),
    ], 'Skärmtid på kvällen och antal timmar sömn')


def u_4_2110(g):
    return ett(g, [
        li(r'\(P\) ligger långt från de andra punkterna',
           p('De nio andra punkterna ligger nästan på en rät linje som lutar uppåt. \\(P\\) drar ned sambandet.')),
        li(r'Utan \(P\) kommer \(r\) nära 1', p('Alla kvarvarande punkter följer linjen tätt.')),
    ], 'r ökar och kommer nära 1.')


def u_4_2111(g):
    return ett(g, [
        li(r'Diagram A: tätt längs en fallande linje, \(r\approx-0{,}99\)',
           p('Punkterna ligger nära en linje som lutar nedåt, så sambandet är starkt negativt.')),
        li(r'Diagram B: utspridda men svagt stigande, \(r\approx0{,}3\)',
           p('Punkterna har en svag tendens uppåt, så sambandet är svagt positivt.')),
    ], 'A: r ≈ −0,99 och B: r ≈ 0,3')


def u_4_2128(g):
    return ett(g, [
        li(r'Punkterna faller: \(r&lt;0\)',
           p('Det utesluter 0,5. Värdet −1,5 är omöjligt, eftersom \\(r\\) alltid ligger mellan −1 och 1.')),
        li(r'Mycket spridda: \(r\) långt från \(-1\)', p('Sambandet är måttligt, så −0,6 passar bättre än −0,97.')),
    ], 'r ≈ −0,6')


def u_4_2129(g):
    return ny(g, ('#Läs av r för pluggtid och poäng', r'Läs av \(r\) för pluggtid och poäng'),
              ('#Tolka r för pluggtid och poäng', r'\(r\approx0{,}95\): starkt positivt samband'))


def u_4_2130(g):
    return ett(g, [
        li(r'Stark korrelation: \(r=0{,}8\)', p('Barn med större skor läser oftast bättre.')),
        li('En tredje variabel: åldern',
           p('Äldre barn har både större fötter och bättre läsförmåga. Sambandet visar inte att fötterna påverkar '
             'läsningen eller tvärtom.')),
    ], 'Åldern påverkar både skostorlek och läsförmåga.')


def u_4_2131(g):
    return ett(g, [
        li(r'Korrelationskoefficienten uppfyller alltid \(-1\le r\le1\)',
           p('Värdet 1,3 är omöjligt, så Wilma har räknat fel.')),
    ], 'Det är omöjligt, eftersom −1 ≤ r ≤ 1.')


def u_4_2132(g):
    return ett(g, [
        li(r'\(y\) byts mot \(-y\): diagrammet speglas i \(x\)-axeln',
           p('Punkterna ligger lika nära en rät linje som förut, men linjen lutar åt andra hållet.')),
        li('Samma styrka, motsatt riktning', mt(r'r=-0{,}72')),
    ], 'r = −0,72')


def u_4_2290(g):
    return ny(g)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
