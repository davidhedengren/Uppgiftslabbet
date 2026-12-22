r"""Kvalitetslyft fas 5, Ma2b: ekonomiprogrammet, första delen 5.01–5.20 (20 uppgifter, 2026-12-22).

Samma huvud som Ma2c-skripten (`bygg-fas5-ma2-tabeller-a-2026-12-22.py`). Nästan alla facit hade tomma rubriker
(”—”) och en mening per steg. De har fått nya steglistor med rubriker som säger vad som görs, formeln utskriven och en
räkning per rad. Uppgifter med a), b), c) har delade facit. Mallledtrådar som ”Identifiera startvärde och
förändringsfaktor …” och ”Skilj på riktning, styrka och orsak …” är ersatta med ledtrådar för varje uppgift.

Alla svar är kontrollräknade. Svaren är oförändrade, men svarsraderna är avrundade så att de ligger inom toleransen
(5.08 156 600 kr, 5.17 c 13 order).

Kör: python3 tools/bygg-fas5-ma2-ekonomi-a-2026-12-22.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import delad, facit, li, mt, p  # noqa: E402
from fas5_hjalp import andringar, delf, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'ekonomiprogrammet'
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


GG_R = ('Skriv x-värdena i kolumn A och y-värdena i kolumn B i GeoGebras kalkylblad. Markera kolumnerna och välj '
        'Tvåvariabels regressionsanalys. Klicka på Σx; korrelationskoefficienten står på raden r.')


def u_5_01(g):
    return ny(g)


def u_5_02(g):
    return ett(g, [
        li(r'Sätt modellen lika med 230 000: \(180\,000\cdot1{,}05^t=230\,000\)', p('Dividera båda leden med 180 000.'),
           mt(r'1{,}05^t=\frac{230\,000}{180\,000}'), mt(r'1{,}05^t=\frac{23}{18}')),
        li(r'Logaritmera båda leden: \(\lg a^t=t\cdot\lg a\)', mt(r'\lg1{,}05^t=\lg\frac{23}{18}'),
           mt(r't\cdot\lg1{,}05=\lg\frac{23}{18}')),
        li(r'Lös ut \(t\)', mt(r't=\frac{\lg(23/18)}{\lg1{,}05}'), mt(r't\approx5{,}02')),
    ], 'Kapitalet är 230 000 kr efter cirka 5,0 år.',
        ledtrad='Dela båda leden med startkapitalet, så att potensen står ensam. Logaritmera sedan båda leden.')


def u_5_03(g):
    return ett(g, [
        li(r'Gränsen \(g\) har 90 % av ordervärdena under sig: \(P(X\le g)=0{,}90\)',
           p('Bara 10 % ska ligga över gränsen, så 90 % ligger under den.')),
        li('Ställ in GeoGebras sannolikhetskalkylator',
           p('Välj normalfördelning med μ = 4800 och σ = 900. Välj ”Öppet åt vänster” och skriv 0,90 i '
             'sannolikhetsfältet efter likhetstecknet.')),
        li('Läs av gränsen', p('Vid X ≤ visar GeoGebra cirka 5 953 kr.')),
    ], 'Gränsen är cirka 5 950 kr.',
        ledtrad='Om 10 % av ordervärdena ska ligga över gränsen, hur stor andel ligger då under den?')


def u_5_04(g):
    return ett(g, [
        li(r'Riktningskoefficienten \(k=18{,}5\): ökningen i \(y\) när \(x\) ökar med 1',
           p('Båda variablerna mäts i tusen kronor. När reklamkostnaden ökar med 1 000 kr ökar veckoförsäljningen '
             'enligt modellen med 18 500 kr.')),
        li(r'Konstanten \(m=240\): värdet på \(y\) när \(x=0\)',
           p('Utan reklam ger modellen en veckoförsäljning på 240 000 kr.')),
    ], '18,5 betyder att försäljningen enligt modellen ökar med 18 500 kr för varje extra 1 000 kr i reklam. 240 '
       'betyder att modellen ger veckoförsäljningen 240 000 kr när reklamkostnaden är 0 kr.',
        ledtrad='Vad betyder k och m i y = kx + m? Tänk på att båda variablerna mäts i tusen kronor.')


def u_5_05(g):
    return flera(
        g,
        ([li(r'Startvärdet: \(C=O(0)=3{,}20\)', p('Omsättningen år 0 är 3,20 miljoner kr.')),
          li(r'År 4 ger ekvationen \(3{,}20\cdot a^4=4{,}685\)', mt(r'a^4=\frac{4{,}685}{3{,}20}'), mt(r'a^4\approx1{,}4641')),
          li(r'Ta fjärde roten: \(a=1{,}4641^{1/4}\)', mt(r'a\approx1{,}10'))],
         r'\(O(t)=3{,}20\cdot1{,}10^t\), där \(O\) är omsättningen i miljoner kronor.'),
        ([li(r'Sätt in \(t=7\) i \(O(t)=3{,}20\cdot1{,}10^t\)', mt(r'O(7)=3{,}20\cdot1{,}10^7'), mt(r'O(7)\approx6{,}24'))],
         'Cirka 6,24 miljoner kr.'),
        ([li('Modellen bygger bara på åren 0–4',
             p('Den beskriver hur omsättningen växte under de åren. Längre fram kan marknad, priser och efterfrågan '
               'förändras, och då behöver ökningen inte fortsätta med 10 % per år.'))],
         'Modellen bygger bara på åren 0–4. Marknaden kan förändras, så ökningen behöver inte fortsätta med 10 % per år.'),
        ledtrad='Startvärdet ger C direkt. Sätt sedan in t = 4 och lös ut a.')


def u_5_06(g):
    return ny(g)


def u_5_07(g):
    return flera(
        g,
        ([li(r'Korrelationskoefficienten \(r\) för fem kampanjer', p(GG_R), mt(r'r\approx1{,}00'))],
         r'\(r\approx1{,}00\)'),
        ([li(r'Korrelationskoefficienten \(r\) för sex kampanjer', p('Lägg till talparet (18, 150) och läs av r igen.'),
             mt(r'r\approx0{,}62'))],
         r'\(r\approx0{,}62\)'),
        ([li('Den sjätte punkten avviker från mönstret',
             p('De fem första punkterna ligger nästan exakt på en rät linje. Punkten (18, 150) ligger långt under den.')),
          li(r'En enda punkt sänker \(r\) från 1,00 till 0,62',
             p('Med få datapunkter kan en enda avvikande punkt ändra korrelationskoefficienten mycket.'))],
         'En enda punkt som avviker från mönstret kan sänka korrelationskoefficienten kraftigt.'),
        ledtrad='Mata in talparen i GeoGebra och läs av r, först för fem kampanjer och sedan för sex.')


def u_5_08(g):
    return flera(
        g,
        ([li(r'Minskning med 15 %: förändringsfaktorn \(1-0{,}15=0{,}85\)', p('Startvärdet är 300 000 kr.'),
             mt(r'V(t)=300\,000\cdot0{,}85^t'))],
         r'\(V(t)=300\,000\cdot0{,}85^t\)'),
        ([li(r'Sätt in \(t=4\)', mt(r'V(4)=300\,000\cdot0{,}85^4'), mt(r'V(4)\approx156\,600'))],
         'Cirka 156 600 kr.'),
        ledtrad='Vilken förändringsfaktor hör till en minskning med 15 %?')


def u_5_09(g):
    return flera(
        g,
        ([li(r'Två villkor: \(x+y=420\) och \(140x+220y=75\,600\)', p('Låt x vara antalet Bas och y antalet Premium.')),
          li(r'Substitution: \(x=420-y\)', mt(r'140(420-y)+220y=75\,600'), mt(r'58\,800+80y=75\,600'), mt(r'80y=16\,800'),
             mt(r'y=210')),
          li(r'Antalet Bas: \(x=420-210\)', mt(r'x=210'))],
         '210 Bas-abonnemang och 210 Premium-abonnemang.'),
        ([li(r'Andelen Premium: \(\dfrac{210}{420}\)', mt(r'\frac{210}{420}=0{,}50=50\ \%')),
          li('Jämför med målet', p('50 % är mer än 45 %.'))],
         'Ja, 50 % av abonnemangen var Premium, och målet var minst 45 %.'),
        ledtrad='Låt x och y vara antalen. Skriv en ekvation för antalet abonnemang och en för det totala täckningsbidraget.')


def u_5_10(g):
    return ett(g, [
        li(r'Tecknet: \(r\lt0\) ger ett negativt samband', p('När priset är högre säljs det oftast färre enheter.')),
        li(r'Storleken: \(r=-0{,}86\) ligger nära \(-1\)',
           p('Punkterna ligger ganska nära en rät linje, så det linjära sambandet är starkt.')),
        li('Korrelation visar inte orsak',
           p('Värdet visar ett samband i datamaterialet, men inte att priset ensamt styr försäljningen.')),
    ], 'Det finns ett starkt negativt linjärt samband: högre pris hänger ihop med färre sålda enheter.',
        ledtrad='Vad säger tecknet på r? Vad säger det att värdet ligger nära −1?')


def u_5_11(g):
    return flera(
        g,
        ([li(r'Vinst \(=\) intäkt \(-\) rörliga kostnader \(-\) fasta kostnader', mt(r'V=p\cdot q-20q-6\,000'),
             mt(r'V=(p-20)q-6\,000')),
          li(r'Sätt in \(q=1200-15p\): \(V(p)=(p-20)(1200-15p)-6\,000\)', p('Multiplicera först ut parenteserna.'),
             mt(r'(p-20)(1200-15p)'), mt(r'=1200p-15p^2-24\,000+300p'), mt(r'=-15p^2+1500p-24\,000')),
          li(r'Dra av de fasta kostnaderna: \(-24\,000-6\,000=-30\,000\)', mt(r'V(p)=-15p^2+1500p-30\,000'))],
         r'\(V(p)=-15p^2+1500p-30\,000\)'),
        ([li(r'Nollställen till \((p-20)(1200-15p)\): \(p=20\) och \(p=80\)',
             p('Konstanten −6 000 flyttar bara grafen nedåt, så maximipunkten ligger mitt emellan nollställena.')),
          li(r'Symmetrilinjen: \(p=\dfrac{20+80}{2}\)', mt(r'p=50')),
          li(r'Största vinsten: \(V(50)\)', p('Sätt in p = 50 i V(p) = (p − 20)(1200 − 15p) − 6 000.'),
             mt(r'V(50)=30\cdot450-6\,000'), mt(r'=13\,500-6\,000=7\,500'))],
         'Priset 50 kr ger den största vinsten, 7 500 kr per månad.'))


def u_5_12(g):
    return ett(g, [
        li(r'Intervallet är \(\mu\pm\sigma\): \(32\,500\pm4\,500\)',
           p('28 000 kr och 37 000 kr ligger en standardavvikelse under respektive över medelvärdet.')),
        li('Ställ in GeoGebras sannolikhetskalkylator',
           p('Välj normalfördelning med μ = 32500 och σ = 4500. Välj ”Intervall” och ange 28000 och 37000.')),
        li('Läs av sannolikheten', p('GeoGebra visar cirka 0,6827.'), mt(r'0{,}6827\approx68{,}3\ \%')),
    ], 'Cirka 68,3 % av ordervärdena.',
        ledtrad='Hur många standardavvikelser från medelvärdet ligger 28 000 kr och 37 000 kr?')


def u_5_13(g):
    return ett(g, [
        li(r'\(r=0{,}91\): ett starkt positivt linjärt samband', p('Veckor med höga annonskostnader har ofta hög försäljning.')),
        li('Korrelation bevisar inte orsak', p('Både annonskostnaden och försäljningen kan styras av något annat.')),
        li('Två andra faktorer',
           p('Säsong: före jul annonserar företaget mer, och då handlar kunderna mer ändå. Prissänkningar eller andra '
             'kampanjer samma veckor kan också öka försäljningen.')),
    ], 'Påståendet stämmer inte. Data visar ett starkt samband men bevisar inte att annonskostnaden orsakar '
       'försäljningen. Till exempel säsong och prissänkningar kan påverka båda.',
        ledtrad='Finns det något som kan få både annonskostnaden och försäljningen att öka samma veckor?')


def u_5_14(g):
    return ett(g, [
        li('Standardavvikelsen mäter spridningen kring medelvärdet',
           p('Ju större standardavvikelse, desto mer varierar dagsförsäljningen.')),
        li(r'Jämför: \(21\,000\gt8\,000\)', p('Butik B har den större standardavvikelsen.')),
    ], 'Butik B har störst variation.')


def u_5_15(g):
    return flera(
        g,
        ([li(r'Linjär regression: \(y=kx+m\)',
             p('Skriv månad i kolumn A och försäljning i kolumn B i GeoGebras kalkylblad. Välj Tvåvariabels '
               'regressionsanalys och Linjär.'), mt(r'y\approx13{,}6x+64{,}7')),
          li(r'Exponentiell regression: \(y=C\cdot a^x\)', p('Byt regressionsmodell till Exponentiell.'),
             mt(r'y\approx71{,}8\cdot1{,}129^x')),
          li('Jämför med värdena',
             p('Försäljningen ökar med allt större steg: 9, 12, 13, 16 och 18. Det passar en exponentialmodell, och '
               'exponentialkurvan ligger närmare punkterna än den räta linjen.'))],
         r'Linjär modell \(y\approx13{,}6x+64{,}7\), exponentialmodell \(y\approx71{,}8\cdot1{,}129^x\). '
         r'Exponentialmodellen passar bäst.'),
        ([li(r'Sätt in \(x=8\) i exponentialmodellen', mt(r'y(8)\approx71{,}8\cdot1{,}129^8'), mt(r'y(8)\approx190'))],
         'Cirka 190 enheter.'),
        ([li('Prognosen ligger utanför mätperioden',
             p('Modellen bygger bara på de sex första månaderna. Försäljningen av en ny produkt brukar plana ut efter '
               'en tid, så tillväxten behöver inte fortsätta i samma takt.'))],
         'Modellen bygger bara på sex månader, och försäljningen av en ny produkt kan plana ut.'),
        ledtrad='Hur mycket ökar försäljningen från månad till månad? Är ökningen lika stor varje gång?')


def u_5_16(g):
    return ett(g, [
        li(r'Sätt modellen lika med 2 000: \(1200\cdot1{,}08^t=2000\)', mt(r'1{,}08^t=\frac{2000}{1200}'),
           mt(r'1{,}08^t=\frac{5}{3}')),
        li(r'Logaritmera båda leden: \(t\cdot\lg1{,}08=\lg\frac53\)', mt(r't=\frac{\lg(5/3)}{\lg1{,}08}'),
           mt(r't\approx6{,}64')),
    ], 'Efter cirka 6,6 år.',
        ledtrad='Ställ upp ekvationen K(t) = 2 000 och få potensen 1,08^t ensam i ena ledet.')


GG_HOGER = ('Välj normalfördelning med μ = 18 och σ = 4 i GeoGebras sannolikhetskalkylator. Välj ”Öppet åt höger” och '
            'ange 24 vid X ≥.')


def u_5_17(g):
    return flera(
        g,
        ([li(r'Mer än 24 minuter: \(P(X\gt24)\)', p(GG_HOGER)),
          li('Läs av sannolikheten', p('GeoGebra visar cirka 0,0668.'), mt(r'0{,}0668=6{,}68\ \%'))],
         'Cirka 6,68 %.', 'Mer än 24 minuter är den högra svansen av fördelningen.'),
        ([li(r'90:e percentilen \(g\): \(P(X\le g)=0{,}90\)',
             p('Välj normalfördelning med μ = 18 och σ = 4. Välj ”Öppet åt vänster” och skriv 0,90 i '
               'sannolikhetsfältet efter likhetstecknet.')),
          li('Läs av gränsen', p('Vid X ≤ visar GeoGebra cirka 23,1 minuter.'))],
         'Cirka 23,1 minuter.', 'Den 90:e percentilen är den tid som 90 % av ordrarna understiger.'),
        ([li(r'Andelen över 24 minuter: \(P(X\gt24)\)', p(GG_HOGER), p('GeoGebra visar cirka 0,0668.')),
          li(r'Förväntat antal: \(200\cdot0{,}0668\)', mt(r'200\cdot0{,}0668\approx13'))],
         'Cirka 13 order.', 'Hur stor andel av ordrarna tar mer än 24 minuter? Multiplicera andelen med 200.'))


def u_5_18(g):
    return ett(g, [
        li(r'Nollställen till \(I(p)=p(800-10p)\)', mt(r'p=0'), p('eller'), mt(r'800-10p=0'), mt(r'p=80')),
        li(r'Symmetrilinjen mitt emellan: \(p=\dfrac{0+80}{2}\)', mt(r'p=40')),
        li(r'Största intäkten: \(I(40)\)', mt(r'I(40)=40\cdot(800-10\cdot40)'), mt(r'=40\cdot400=16\,000')),
    ], 'Priset 40 kr ger den största intäkten, 16 000 kr.')


def u_5_19(g):
    return flera(
        g,
        ([li(r'Två villkor: \(x+y=21\) och \(4000x+7000y=120\,000\)',
             p('Låt x vara antalet annonser i A och y antalet i B.')),
          li('Dela kostnadsekvationen med 1 000', mt(r'4x+7y=120')),
          li(r'Additionsmetoden: subtrahera \(4x+4y=84\)', p('Multiplicera den första ekvationen med 4.'),
             mt(r'(4x+7y)-(4x+4y)=120-84'), mt(r'3y=36'), mt(r'y=12')),
          li(r'Annonser i A: \(x=21-12\)', mt(r'x=9'))],
         '9 annonser i kanal A och 12 i kanal B.'),
        ([li(r'Kundkontakter: \(9\cdot35+12\cdot50\)', mt(r'9\cdot35+12\cdot50=315+600'), mt(r'=915'))],
         '915 kundkontakter.'))


def u_5_20(g):
    return ett(g, [
        li(r'Ekvationen: \(150\,000\cdot a^8=205\,000\)', mt(r'a^8=\frac{205\,000}{150\,000}'), mt(r'a^8\approx1{,}3667')),
        li(r'Ta åttonde roten: \(a=1{,}3667^{1/8}\)', mt(r'a\approx1{,}0398')),
        li(r'Förändringsfaktorn ger ökningen: \(1{,}0398-1\)', mt(r'1{,}0398-1=0{,}0398=3{,}98\ \%')),
    ], 'Förändringsfaktorn är cirka 1,040, och reserven ökar med cirka 4,0 % per år.',
        ledtrad='Skriv en ekvation där den okända förändringsfaktorn står upphöjd till 8.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
