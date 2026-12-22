r"""Kvalitetslyft fas 5, Ma2b: ekonomiprogrammet, andra delen 5.21–5.177 (23 uppgifter, 2026-12-22).

Samma huvud och arbetssätt som `bygg-fas5-ma2-ekonomi-a-2026-12-22.py`. Facit med tomma rubriker får steglistor med
rubriker, formeln utskriven och en räkning per rad. Maximipunkter bestäms med nollställenas symmetri och olikheter med
pq-formeln. Skärningar mellan linjära och exponentiella modeller löses grafiskt i GeoGebra.

5.23 och 5.26 har två delkort men tre delar på papper, och 5.62 har fyra delkort men tre delar. De får ett eget
huvudfacit (`eget`). Mallledtrådar är ersatta. Alla svar är kontrollräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-ekonomi-b-2026-12-22.py [--skriv]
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


def eget(g, delkort, huvud, t=(), **kw):
    """Nya delfacit för delkorten och ett eget huvudfacit, när huvuduppgiften har andra delar än delkorten.
    t byter text i pappersuppgiften; delkorten använder spelIntro och påverkas inte."""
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


def u_5_21(g):
    return ny(g)


def u_5_22(g):
    return flera(
        g,
        ([li(r'Vinst: \(V=(p-25)\cdot q-5\,000\)', p('Varje såld enhet ger p − 25 kr efter den rörliga kostnaden.')),
          li(r'Sätt in \(q=1500-20p\) och multiplicera ut', mt(r'(p-25)(1500-20p)'), mt(r'=1500p-20p^2-37\,500+500p'),
             mt(r'=-20p^2+2000p-37\,500')),
          li(r'Dra av de fasta kostnaderna: \(-37\,500-5\,000=-42\,500\)', mt(r'V(p)=-20p^2+2000p-42\,500'))],
         r'\(V(p)=-20p^2+2000p-42\,500\)'),
        ([li(r'Nollställen till \((p-25)(1500-20p)\): \(p=25\) och \(p=75\)',
             p('De fasta kostnaderna flyttar bara grafen nedåt, så maximipunkten ligger mitt emellan nollställena.')),
          li(r'Symmetrilinjen: \(p=\dfrac{25+75}{2}\)', mt(r'p=50')),
          li(r'Största vinsten: \(V(50)\)', p('Sätt in p = 50 i V(p) = (p − 25)(1500 − 20p) − 5 000.'),
             mt(r'V(50)=25\cdot500-5\,000'), mt(r'=12\,500-5\,000=7\,500'))],
         'Priset 50 kr ger den största vinsten, 7 500 kr.'),
        ([li(r'Kravet \(V(p)\ge7\,000\)', mt(r'-20p^2+2000p-42\,500\ge7\,000'), mt(r'-20p^2+2000p-49\,500\ge0')),
          li(r'Dela med \(-20\) och vänd olikhetstecknet', mt(r'p^2-100p+2475\le0')),
          li(r'Nollställen med pq-formeln: \(50\pm\sqrt{50^2-2475}\)', mt(r'50\pm\sqrt{2500-2475}=50\pm\sqrt{25}'),
             mt(r'=50\pm5'), p('Nollställena är 45 och 55.')),
          li('Parabeln är uppåtvänd, så uttrycket är högst 0 mellan nollställena',
             p('Alla hela priser från 45 kr till 55 kr uppfyller kravet.'))],
         'Alla hela priser från 45 kr till 55 kr.'),
        ledtrad='Vinsten per enhet är p − 25 kr. Multiplicera med antalet sålda enheter och dra av de fasta kostnaderna.')


def u_5_23(g):
    a = ([li(r'Sätt in \(t=8\) i båda modellerna', mt(r'A(8)=100\,000\cdot1{,}045^8'), mt(r'A(8)\approx142\,210'),
             mt(r'B(8)=100\,000+5500\cdot8'), mt(r'B(8)=144\,000')),
          li('Jämför', p('144 000 kr är mer än 142 210 kr, så B har det större värdet.'))],
         'Alternativ B, med 144 000 kr.', 'Räkna ut A(8) och B(8) och jämför.')
    b = ([li(r'Lös \(A(t)=B(t)\) grafiskt i GeoGebra',
             p('Skriv f(x) = 100000*1.045^x och g(x) = 100000 + 5500x i inmatningsfältet och använd Skärning.')),
          li('Läs av den andra skärningspunkten', p('Den första skärningspunkten är x = 0. Den andra har x ≈ 9,77.'))],
         'Efter cirka 9,8 år.', 'Den ena modellen är linjär och den andra exponentiell. Lös ekvationen grafiskt i GeoGebra.')
    c = ([li('Skärningspunkten: lika stort kapital',
             p('Vid t ≈ 9,8 ger modellerna samma belopp. Före den tidpunkten är B störst. Efter den växer A förbi, '
               'eftersom en procentuell ökning ger allt större ökningar i kronor.'))],
         'Där är alternativen värda lika mycket. Före den tidpunkten är B störst och efter den är A störst.')
    return eget(g, (a, b), (a, b, c), ledtrad='Räkna ut A(8) och B(8). Lös sedan A(t) = B(t) grafiskt.',
                t=((r',\qquad ', r'\]\['),))


def u_5_24(g):
    return ett(g, [
        li(r'Sök \(P(X\gt15\,000)\)',
           p('Välj normalfördelning med μ = 12500 och σ = 2400. Välj ”Öppet åt höger” och ange 15000 vid X ≥.')),
        li('Läs av och skriv i procent', p('GeoGebra visar cirka 0,1488.'), mt(r'0{,}1488\approx14{,}9\ \%')),
    ], 'Cirka 14,9 %.',
        ledtrad='Större än 15 000 kr är den högra svansen av fördelningen. Använd sannolikhetskalkylatorn i GeoGebra.')


def u_5_25(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=500\) och \(60x+110y=42\,500\)', p('Låt x vara antalet A och y antalet B.')),
        li(r'Substitution: \(x=500-y\)', mt(r'60(500-y)+110y=42\,500'), mt(r'30\,000+50y=42\,500'), mt(r'50y=12\,500'),
           mt(r'y=250')),
        li(r'Antalet A: \(x=500-250=250\)', p('Typ B är 250 av 500 produkter, exakt hälften.')),
    ], 'Påståendet stämmer inte. Det såldes 250 produkter av varje typ, så typ B var exakt hälften och inte mer.',
        ledtrad='Låt x och y vara antalen. Skriv en ekvation för antalet produkter och en för täckningsbidraget.')


def u_5_26(g):
    a = ([li(r'Lös \(A(t)=B(t)\) grafiskt i GeoGebra',
             p('Skriv f(x) = 80000*1.06^x och g(x) = 105000 + 3000x i inmatningsfältet och använd Skärning.')),
          li('Läs av skärningspunkten', p('Graferna skär varandra vid x ≈ 8,33. Efter den punkten ligger A över B.'))],
         'Efter cirka 8,3 år.', 'Rita A och B i GeoGebra och sök skärningspunkten.')
    b = ([li(r'Byt förändringsfaktor: \(f(x)=80\,000\cdot1{,}055^x\)', p('Ändra 1.06 till 1.055 i GeoGebra.')),
          li('Läs av den nya skärningspunkten', p('Skärningen flyttas till x ≈ 9,61.'))],
         'Efter cirka 9,6 år.', 'Ändra bara förändringsfaktorn i A och läs av den nya skärningspunkten.')
    c = ([li(r'Jämför: \(9{,}61-8{,}33\approx1{,}3\) år',
             p('En halv procentenhet lägre tillväxt flyttar skärningen med drygt ett år.')),
          li('Slutsatsen är känslig', p('När A går om B beror tydligt på vilken tillväxt man antar.'))],
         'Slutsatsen är känslig: en halv procentenhet lägre tillväxt flyttar skärningen med cirka 1,3 år.')
    return eget(g, (a, b), (a, b, c), ledtrad='Lös A(t) = B(t) grafiskt i GeoGebra, först med 1,06 och sedan med 1,055.',
                t=((r',\qquad ', r'\]\['),))


def u_5_27(g):
    return ett(g, [
        li('Prognosen ligger långt utanför mätvärdena',
           p('Den nya budgeten är tre gånger så stor som den största i datamaterialet. Modellen har bara jämförts med '
             'data inom det undersökta intervallet.')),
        li('Effekten kan avta',
           p('Mycket mer annonsering når ofta samma kunder igen, så varje extra krona ger färre nya kunder än tidigare.')),
        li('Fem perioder är lite', p('Med så få mätvärden kan sambandet se linjärt ut av en slump.')),
    ], 'Prognosen ligger långt utanför mätvärdena, och effekten av mer reklam kan avta. Fem perioder är också för lite '
       'underlag för en så stor budget.', utan_formel=True,
        ledtrad='Hur långt utanför de undersökta budgetarna ligger prognosen? Kan reklamen fungera annorlunda när '
                'budgeten blir mycket större?')


def u_5_28(g):
    return ny(g, ledtrad='Rita normalfördelningen och markera det område där lagret inte räcker.')


def u_5_29(g):
    return flera(
        g,
        ([li(r'Vinst: \(V=(p-35)q-8\,000\)', p('Varje enhet ger p − 35 kr efter den rörliga kostnaden.')),
          li(r'Sätt in \(p=95-0{,}05q\)', mt(r'p-35=60-0{,}05q'), mt(r'V(q)=(60-0{,}05q)q-8\,000'),
             mt(r'V(q)=-0{,}05q^2+60q-8\,000'))],
         r'\(V(q)=-0{,}05q^2+60q-8\,000\)'),
        ([li(r'Nollställen till \((60-0{,}05q)q\): \(q=0\) och \(q=1200\)',
             p('60 − 0,05q = 0 ger q = 1 200. De fasta kostnaderna flyttar bara grafen nedåt.')),
          li(r'Symmetrilinjen: \(q=\dfrac{0+1200}{2}\)', mt(r'q=600')),
          li(r'Största vinsten: \(V(600)\)', mt(r'V(600)=(60-30)\cdot600-8\,000'), mt(r'=18\,000-8\,000=10\,000'))],
         '600 enheter ger den största vinsten, 10 000 kr.'))


def u_5_30(g):
    return ett(g, [
        li(r'Sätt modellen lika med gränsen: \(320\,000\cdot0{,}82^t=150\,000\)', mt(r'0{,}82^t=\frac{150\,000}{320\,000}'),
           mt(r'0{,}82^t=0{,}46875')),
        li(r'Logaritmera: \(t=\dfrac{\lg0{,}46875}{\lg0{,}82}\)', mt(r't\approx3{,}82')),
        li(r'Hela år: kontrollera \(V(4)\)',
           p('Efter 3 år är värdet fortfarande över 150 000 kr. Under år 4 passerar det gränsen.'),
           mt(r'V(4)=320\,000\cdot0{,}82^4'), mt(r'V(4)\approx144\,700')),
    ], 'Efter 4 hela år.',
        ledtrad='Ställ upp V(t) = 150 000 och lös ekvationen. Tänk sedan på att svaret ska vara ett helt antal år.')


def u_5_61(g):
    return flera(
        g,
        ([li(r'Potensekvationen: \(200t^2=5000\)', mt(r't^2=25'), mt(r't=5'),
             p('Den negativa lösningen t = −5 saknar mening här.'))],
         r'\(t=5\)'),
        ([li(r'Exponentialekvationen: \(800\cdot1{,}25^t=5000\)', mt(r'1{,}25^t=6{,}25')),
          li(r'Logaritmera: \(t\cdot\lg1{,}25=\lg6{,}25\)', mt(r't=\frac{\lg6{,}25}{\lg1{,}25}'), mt(r't\approx8{,}2'))],
         r'\(t\approx8{,}2\)'),
        ([li('Var står den okända?',
             p('I 200t² = 5 000 är t basen, så man tar kvadratroten. I 800 · 1,25ᵗ = 5 000 står t i exponenten, och då '
               'behövs logaritmer.'))],
         'I potensekvationen är t basen, så man drar roten. I exponentialekvationen står t i exponenten, så man '
         'använder logaritmer.'),
        t=((r',\qquad ', r'\]\['),))


def u_5_62(g):
    a = ([li(r'Vinst: \(V(p)=(p-40)(a-20p)-12\,000\)',
             p('Varje enhet ger p − 40 kr, och efterfrågan är a − 20p enheter.')),
          li(r'Nollställen till \((p-40)(a-20p)\): \(p=40\) och \(p=\dfrac{a}{20}\)',
             p('De fasta kostnaderna flyttar bara grafen nedåt, så maximipunkten ligger mitt emellan nollställena.')),
          li(r'Maximipunkten mitt emellan: \(\dfrac{40+a/20}{2}=70\)', mt(r'40+\frac{a}{20}=140'), mt(r'\frac{a}{20}=100'),
             mt(r'a=2000'))],
         r'\(a=2000\)',
         'Vilka priser ger vinsten 0 om man bortser från de fasta kostnaderna? Maximipunkten ligger mitt emellan dem.')
    b = ([li(r'Sätt in \(a=2000\) och \(p=70\) i \(q=a-20p\)', mt(r'q=2000-20\cdot70'), mt(r'q=600'))],
         '600 enheter.', 'Använd efterfrågemodellen med a = 2 000.')
    c = ([li(r'Största vinsten: \(V(70)=(70-40)\cdot600-12\,000\)', mt(r'V(70)=30\cdot600-12\,000'),
             mt(r'=18\,000-12\,000=6\,000'))],
         '6 000 kr.', 'Varje enhet ger 70 − 40 kr. Glöm inte de fasta kostnaderna.')
    d = ([li(r'Efterfrågan får inte vara negativ: \(2000-20p\ge0\)', mt(r'20p\le2000'), mt(r'p\le100'))],
         '100 kr.', 'När blir efterfrågan q = 2 000 − 20p lika med noll?')
    bc = (b[0] + c[0], '600 enheter. Den största vinsten är 6 000 kr.')
    return eget(g, (a, b, c, d), (a, bc, d))


def u_5_63(g):
    return ett(g, [
        li(r'Kravet \(V(x)\ge1500\)', mt(r'-3x^2+240x-2700\ge1500'), mt(r'-3x^2+240x-4200\ge0')),
        li(r'Dela med \(-3\) och vänd olikhetstecknet', mt(r'x^2-80x+1400\le0')),
        li(r'pq-formeln: \(x=40\pm\sqrt{40^2-1400}\)', mt(r'x=40\pm\sqrt{200}'), mt(r'x_1\approx25{,}9'),
           mt(r'x_2\approx54{,}1')),
        li('Parabeln är uppåtvänd, så uttrycket är högst 0 mellan nollställena',
           p('Hela tiotal mellan 25,9 och 54,1 är 30, 40 och 50.')),
    ], '30, 40 eller 50 enheter.')


def u_5_67(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=240\,000\) och \(1{,}08x+1{,}04y=253\,200\)',
           p('Låt x vara beloppet i A och y beloppet i B. Förändringsfaktorerna är 1,08 och 1,04.')),
        li('Additionsmetoden: multiplicera den första ekvationen med 1,04', mt(r'1{,}04x+1{,}04y=249\,600'),
           p('Subtrahera den från den andra ekvationen.'), mt(r'0{,}04x=3\,600'), mt(r'x=90\,000')),
        li(r'Beloppet i B: \(y=240\,000-90\,000\)', mt(r'y=150\,000')),
        li('Kontroll av värdet efter ett år', mt(r'1{,}08\cdot90\,000+1{,}04\cdot150\,000'),
           mt(r'=97\,200+156\,000=253\,200')),
    ], '90 000 kr i A och 150 000 kr i B.')


def u_5_138(g):
    return ett(g, [
        li(r'Varje enhet bidrar med \(60-35=25\) kr', p('Det är försäljningspriset minus den rörliga kostnaden.')),
        li(r'Vinst: \(V(x)=25x-5\,000\)', p('De fasta kostnaderna 5 000 kr dras av en gång, oavsett hur mycket som säljs.')),
    ], r'\(V(x)=25x-5\,000\)')


def u_5_139(g):
    return ny(g)


def u_5_140(g):
    return ett(g, [
        li(r'En kvadrat är aldrig negativ: \(-8(p-45)^2\le0\)', p('Vinsten kan därför aldrig bli större än 9 200.')),
        li(r'Störst när \(p-45=0\)', mt(r'p=45')),
    ], 'Priset 45 kr.')


def u_5_142(g):
    return ett(g, [
        li(r'Antal: Premium \(y\) och Bas \(30-y\)', p('Det såldes 30 abonnemang totalt.')),
        li(r'Intäkten: \(100(30-y)+150y=3600\)', mt(r'3000-100y+150y=3600'), mt(r'50y=600'), mt(r'y=12')),
        li(r'Kontroll med 18 Bas: \(100\cdot18+150\cdot12\)', mt(r'1800+1800=3600')),
    ], '12 Premium-abonnemang.')


def u_5_150(g):
    return ett(g, [
        li(r'Täckningsbidrag per enhet: \(85-50=35\) kr', p('Så mycket ger varje såld enhet efter den rörliga kostnaden.')),
        li(r'Vinsten: \(35x\) minus de fasta kostnaderna', mt(r'V(x)=35x-7\,000')),
    ], r'\(V(x)=35x-7\,000\)')


def u_5_151(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=80\) och \(120x+75y=7350\)',
           p('Låt x vara antalet premiumbiljetter och y antalet standardbiljetter.')),
        li(r'Substitution: \(y=80-x\)', mt(r'120x+75(80-x)=7350'), mt(r'120x+6000-75x=7350'), mt(r'45x=1350'),
           mt(r'x=30')),
        li(r'Standardbiljetter: \(y=80-30\)', mt(r'y=50')),
    ], '30 premiumbiljetter och 50 standardbiljetter.')


def u_5_152(g):
    return ett(g, [
        li(r'En kvadrat är aldrig negativ: \(-2(x-30)^2\le0\)', p('Termen är 0 när x = 30 och annars negativ.')),
        li(r'Största vinsten: \(V(30)\)', mt(r'V(30)=-2\cdot0^2+1800=1800')),
    ], '1 800 kr.')


def u_5_173(g):
    return ett(g, [
        li(r'Utan kapacitetsgräns: \(V(p)=(p-30)(900-5p)-6\,000\)',
           p('Nollställena för (p − 30)(900 − 5p) är p = 30 och p = 180, så maximipunkten ligger vid p = 105.')),
        li(r'Klarar köket det? \(q=900-5\cdot105\)', mt(r'q=900-525=375'),
           p('Köket kan bara laga 300 matlådor, så p = 105 går inte.')),
        li(r'Priser upp till 120 kr: \(900-5p\ge300\)',
           p('Då vill minst 300 köpa, men köket säljer 300. Vinsten (p − 30) · 300 − 6 000 ökar när priset höjs.')),
        li(r'Priser över 120 kr: vinsten följer \(V(p)\)', p('Där säljs färre än 300, och V(p) minskar eftersom p > 105.')),
        li(r'Bäst vid \(p=120\), där efterfrågan är exakt 300', mt(r'V=(120-30)\cdot300-6\,000'),
           mt(r'=27\,000-6\,000=21\,000')),
    ], 'Priset 120 kr ger den största vinsten, 21 000 kr per dag.')


def u_5_177(g):
    return ett(g, [
        li(r'Medellön före: \(\dfrac{9\cdot30\,000+120\,000}{10}\)', mt(r'\frac{390\,000}{10}=39\,000')),
        li(r'Medellön efter: \(\dfrac{9\cdot30\,900+180\,000}{10}\)', mt(r'\frac{278\,100+180\,000}{10}=45\,810')),
        li(r'Ökning av medellönen: \(\dfrac{45\,810}{39\,000}\)', mt(r'\frac{45\,810}{39\,000}\approx1{,}175'),
           p('Medellönen ökar med cirka 17,5 %.')),
        li(r'Medianen: \(30\,000\) kr blir \(30\,900\) kr',
           p('Nio av tio tjänar lika mycket, så medianen är 30 000 kr före och 30 900 kr efter, en ökning med 3,0 %.')),
        li('Vilket mått beskriver en typisk anställd?',
           p('Medellönen drivs upp av vd:s höjning. Nio av tio fick bara 3 %, så medianen beskriver en typisk anställd '
             'bättre.')),
    ], 'Medellönen ökar med cirka 17,5 % och medianlönen med 3,0 %.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
