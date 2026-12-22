r"""Kvalitetslyft fas 5, Ma2c: korrelation_koefficient, första delen 4.126–4.190 (26 uppgifter, 2026-12-22).

Facit i området saknade rubriker. Varje steg får en rubrik om vad \(r\) visar, till exempel ”\(r=-0{,}92\) ligger nära
\(-1\)” eller ”Punkterna faller: \(r\) är negativ”, och orsak och samband får ett eget steg.

Flerval: svarsraden börjar med det rätta alternativets text. I 4.128 heter det rätta alternativet ”Sambanden är lika
starka men har motsatt riktning”, eftersom \(|r|\) är exakt lika. Uppgifter med a) och b) utan delkort får delat
facit. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-korrelation-a-2026-12-22.py [--skriv]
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


def u_4_126(g):
    return ett(g, [
        li(r'\(r=-0{,}92\) ligger nära \(-1\)',
           p('Punkterna ligger nära en fallande rät linje. Det är ett starkt negativt linjärt samband: när den ena '
             'variabeln ökar minskar den andra.')),
        li('Korrelation är inte orsak',
           p('Värdet visar inte att den ena variabeln orsakar förändringen i den andra. Det kan till exempel finnas en '
             'tredje faktor som påverkar båda.')),
    ], 'Ett starkt negativt linjärt samband, men inte ett bevis för orsak')


def u_4_127(g):
    return ett(g, [
        li(r'Punkterna faller: \(r\) är negativ',
           p('När \\(x\\) ökar minskar \\(y\\), så 0,91 är uteslutet.')),
        li(r'Punkterna ligger tätt längs en linje: \(r\) nära \(-1\)',
           p('Ett starkt samband ger ett värde nära \\(-1\\). Värdet −0,34 skulle betyda att punkterna var mycket '
             'utspridda.')),
    ], '−0,94 är rimligast.')


def u_4_128(g):
    return ett(alt(g, ('Sambanden är ungefär lika starka', 'Sambanden är lika starka')), [
        li(r'Samma avstånd till \(\pm1\): \(|r|=0{,}91\) i båda',
           p('Styrkan avgörs av hur nära \\(r\\) ligger \\(1\\) eller \\(-1\\). Båda sambanden är därför lika starka.')),
        li('Tecknet visar riktningen',
           p('\\(r=0{,}91\\) är ett starkt positivt samband: \\(y\\) ökar när \\(x\\) ökar. \\(r=-0{,}91\\) är ett '
             'starkt negativt samband: \\(y\\) minskar när \\(x\\) ökar.')),
    ], 'Sambanden är lika starka men har motsatt riktning')


def u_4_129(g):
    return ett(g, [
        li(r'\(r\) mäter hur tätt punkterna följer en rät linje',
           p('De sju punkterna ligger nästan på en rät linje, men \\(P\\) ligger långt från den.')),
        li(r'Utan \(P\) ligger alla punkter nära linjen',
           p('Då kommer \\(r\\) mycket närmare \\(1\\) eller \\(-1\\). I ett litet material kan en enda punkt därför '
             'ändra \\(r\\) mycket.')),
    ], 'P ligger långt från det övriga linjära mönstret och kan därför påverka r mycket')


def u_4_130(g):
    return ett(g, [
        li(r'\(r\) nära 0: inget tydligt linjärt samband',
           p('Korrelationskoefficienten mäter bara hur väl punkterna följer en rät linje.')),
        li('Ett böjt samband kan ändå finnas',
           p('Punkterna kan till exempel ligga längs en parabel eller en kurva som går upp och ned. Då finns ett tydligt '
             'samband trots att \\(r\\) är nära 0.')),
    ], 'Påståendet är fel: r nära 0 betyder inget tydligt linjärt samband, men ett icke-linjärt samband kan finnas')


def u_4_131(g):
    return flera(
        g,
        ([li(r'Starkast samband: punkterna närmast en rät linje',
             p('I diagram A ligger punkterna tätt längs en rät linje, medan de är mer utspridda i diagram B. Diagram A '
               'har därför \\(r\\) närmast \\(\\pm1\\).'))],
         'Diagram A.'),
        ([li(r'I diagram A ökar \(y\) när \(x\) ökar', p('Punkterna stiger åt höger, så sambandet är positivt.'))],
         'Positivt samband.'))


def u_4_132(g):
    return ett(g, [
        li(r'\(r=-0{,}88\) ligger nära \(-1\)',
           p('Det finns ett starkt negativt linjärt samband: när den ena variabeln ökar minskar den andra.')),
        li('Korrelation är inte orsak',
           p('Värdet visar inte att den ena variabeln orsakar den andra.')),
    ], 'Starkt negativt linjärt samband, men ingen säker slutsats om orsak')


def u_4_133(g):
    return ett(g, [
        li(r'Punkterna stiger: \(r\) är positiv', p('Alla tre värdena är positiva, så styrkan avgör.')),
        li(r'Punkterna ligger tätt längs en linje: \(r\) nära 1',
           p('Värdet 0,05 skulle betyda nästan inget samband och 0,55 ett tydligt utspritt mönster.')),
    ], '0,96 är rimligast.')


def u_4_134(g):
    return ett(g, [
        li(r'\(r\) mäter hur väl punkterna följer en rät linje',
           p('Ett böjt samband följer ingen rät linje, även om det är tydligt.')),
        li(r'Ett starkt böjt samband kan ge \(r\) långt från 1',
           p('Punkterna kan ligga exakt på en kurva och ändå ge ett \\(r\\) som bara är måttligt stort.')),
    ], 'Påståendet behöver inte stämma eftersom r mäter linjärt samband')


def u_4_135(g):
    return ett(g, [
        li(r'Exempel: punkter längs parabeln \(y=x^2\)',
           p('Välj \\(x\\)-värden symmetriskt kring 0, till exempel \\(-3,\\,-2,\\,\\dots,\\,3\\). Då bestäms \\(y\\) '
             'helt av \\(x\\), så sambandet är tydligt.')),
        li(r'Vänster halva faller, höger halva stiger',
           p('När \\(x\\) går från negativa värden mot 0 minskar \\(y\\), och när \\(x\\) går från 0 mot positiva '
             'värden ökar \\(y\\).')),
        li(r'Tendenserna tar ut varandra: \(r\approx0\)',
           p('Ingen rät linje passar punkterna, så den linjära korrelationskoefficienten blir nära 0.')),
    ], r'\(r\approx0\) betyder inget tydligt linjärt samband, inte att samband saknas.')


def u_4_149(g):
    return ett(g, [
        li(r'\(r=0{,}88\) ligger nära 1',
           p('Det finns ett starkt positivt linjärt samband: när den ena variabeln ökar, ökar oftast också den andra.')),
        li('Korrelation är inte orsak',
           p('Andra faktorer kan påverka båda variablerna, så sambandet bevisar inte att den ena orsakar den andra.')),
    ], 'Starkt samband, men inget bevis för orsak.')


def u_4_150(g):
    return ett(g, [
        li(r'Utlånen är tre gånger elevantalet: \(r=1\)',
           mt(r'\frac{600}{200}=\frac{1\,200}{400}=\frac{1\,800}{600}=\frac{2\,400}{800}=3'),
           p('Punkterna ligger exakt på en rät linje, så korrelationen är perfekt positiv.')),
        li('Utlån per elev är lika i alla skolor',
           p('Varje elev lånar i genomsnitt 3 böcker, oavsett skolans storlek. Båda antalen ökar bara för att större '
             'skolor har fler elever.')),
    ], 'Slutsatsen är fel. Den perfekta korrelationen beror på att båda antalen ökar med skolans storlek.')


def u_4_161(g):
    return ett(g, [
        li(r'Positivt samband: \(r&gt;0\)', p('Bara 0,28 och 0,91 är positiva.')),
        li(r'Starkast: närmast 1', p('0,91 ligger närmare 1 än 0,28.')),
    ], r'\(0{,}91\)')


def u_4_162(g):
    return ett(g, [
        li(r'\(y\) minskar med 2 när \(x\) ökar med 1', mt(r'y=-2x+10'),
           p('Kontroll: \\(x=1\\) ger \\(y=8\\) och \\(x=4\\) ger \\(y=2\\). Alla punkter ligger exakt på linjen.')),
        li(r'Exakt på en fallande linje: \(r=-1\)', p('Ett perfekt negativt linjärt samband har \\(r=-1\\).')),
    ], r'\(r=-1\).')


def u_4_167(g):
    return ett(g, [
        li(r'Negativt samband: \(r&lt;0\)', p('Bara −0,12 och −0,85 är negativa.')),
        li(r'Starkast: närmast \(-1\)', p('−0,85 ligger närmare \\(-1\\) än −0,12.')),
    ], r'\(-0{,}85\)')


def u_4_168(g):
    return flera(
        g,
        ([li(r'Punkten försvagar sambandet: \(|r|\) minskar',
             p('En punkt som inte följer mönstret gör att punkterna sammantaget ligger sämre längs en rät linje. '
               'Korrelationskoefficienten kommer därför oftast närmare 0.'))],
         'Korrelationskoefficienten kommer oftast närmare 0.'),
        ([li(r'Linjen \(y=kx+m\) dras mot punkten',
             p('Regressionslinjen anpassas till alla punkter. En punkt långt från mönstret drar linjen mot sig, så både '
               'lutningen \\(k\\) och skärningen \\(m\\) kan ändras.'))],
         r'Linjen dras mot punkten, så både lutningen och skärningen med \(y\)-axeln kan ändras.'))


def u_4_169(g):
    return ett(g, [
        li(r'\(r\) mäter hur tätt alla punkter följer en rät linje',
           p('\\(P\\) ligger långt från linjen som de andra sju punkterna följer.')),
        li(r'En enda punkt kan ändra \(r\) tydligt',
           p('I ett material med bara åtta punkter väger \\(P\\) tungt. Utan \\(P\\) skulle \\(r\\) komma mycket '
             'närmare 1.')),
    ], 'Påståendet är inte korrekt. En enda mycket avvikande punkt kan få stor betydelse i ett litet material.')


def u_4_170(g):
    return ett(g, [
        li(r'Punkterna faller: \(r\) är negativ', p('När \\(x\\) ökar minskar \\(y\\).')),
        li(r'Punkterna ligger tätt längs en linje: \(r\) nära \(-1\)',
           p('Sambandet är starkt negativt, så −0,95 passar bättre än −0,50.')),
    ], '−0,95 ligger närmast.')


def u_4_179(g):
    return flera(
        g,
        ([li(r'\(r\) nära 1: punkterna nära en stigande rät linje',
             p('Material A ligger i huvudsak längs en stigande rät linje. Material B stiger men är tydligt böjt, så '
               'ingen rät linje passar.'))],
         'Material A.'),
        ([li(r'Utan den avvikande punkten ökar \(r\) i A',
             p('Alla kvarvarande punkter ligger nära linjen, så sambandet blir ännu mer linjärt.'))],
         'Korrelationskoefficienten ökar och kommer ännu närmare 1.'))


def u_4_180(g):
    return ett(g, [
        li(r'\(r=0{,}88\) visar att variablerna samvarierar',
           p('Veckor med hög glassförsäljning har ofta många räddningsinsatser. Det visar inte att glassen orsakar '
             'insatserna.')),
        li('En tredje faktor: temperaturen',
           p('Varma dagar ökar både glassförsäljningen och antalet personer som badar, och därmed räddningsinsatserna.')),
    ], 'Nej. Korrelation innebär inte orsakssamband. Värmen kan förklara båda.')


def u_4_185(g):
    return ett(g, [
        li(r'Punkterna stiger: \(r\) är positiv', p('Värdet −0,86 är därför uteslutet.')),
        li(r'Tydlig spridning: \(r\) långt från 1 men inte nära 0',
           p('Punkterna följer en stigande riktning, men ligger inte tätt längs en rät linje.')),
    ], '0,58 är rimligast.')


def u_4_186(g):
    return ett(g, [
        li(r'Punkterna faller: \(r\) är negativ', p('När \\(x\\) ökar minskar \\(y\\) oftast, så 0,09 och 0,88 är '
                                                     'uteslutna.')),
        li(r'Stor spridning: \(r\) långt från \(-1\)', p('Punkterna ligger inte tätt kring en rät linje.')),
    ], '−0,54 är rimligast.')


def u_4_187(g):
    return ett(g, [
        li(r'Punkterna stiger svagt: \(r\) är positiv', p('Det finns ett positivt samband, men spridningen är stor.')),
        li(r'Stor spridning: \(r\) långt från 1',
           p('Värdet 0,95 skulle betyda att punkterna låg tätt längs en rät linje, vilket de inte gör.')),
    ], '0,40 är rimligast.')


def u_4_188(g):
    return ett(g, [
        li(r'Inget tydligt mönster: \(r\) nära 0',
           p('Punkterna är utspridda utan tydlig riktning. Om något finns en mycket svag positiv tendens.')),
        li(r'−0,74 och 0,93 kräver ett tydligt linjärt mönster',
           p('Sådana värden skulle betyda att punkterna låg ganska tätt längs en rät linje.')),
    ], '0,15 är rimligast.')


def u_4_189(g):
    return ett(g, [
        li(r'\(r=0{,}32\) är positiv', p('Det finns ett positivt linjärt samband.')),
        li(r'\(r=0{,}32\) ligger långt från 1', p('Sambandet är svagt, och punkterna sprids mycket kring en rät linje.')),
    ], 'Svagt positivt linjärt samband')


def u_4_190(g):
    return ett(g, [
        li(r'Båda är positiva: \(r&gt;0\)', p('Båda sambanden har positiv riktning, så styrkan avgörs av avståndet till 1.')),
        li(r'\(0{,}71\) ligger närmare 1 än \(0{,}27\)',
           p('Sambandet med \\(r=0{,}71\\) är tydligt starkare. Sambandet med \\(r=0{,}27\\) är svagt.')),
    ], 'Sambandet med r=0,71 är starkare.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
