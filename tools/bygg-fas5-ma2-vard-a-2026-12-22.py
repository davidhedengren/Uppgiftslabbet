r"""Kvalitetslyft fas 5, Ma2a: vard_omsorgsprogrammet, första delen 5.31–5.52 (2026-12-22).

Samma huvud och arbetssätt som `bygg-fas5-ma2-ekonomi-b-2026-12-22.py`. Facit med tomma rubriker får steglistor med
rubriker, formeln utskriven och en räkning per rad. Exponentialekvationer löses grafiskt i GeoGebra (skärning med en
vågrät linje). Delkort med kopierade ledtrådar får egna ledtrådar. 5.31 och 5.43 har tre delkort men två delar på
papper och får därför ett eget huvudfacit (`eget`).

Alla svar är kontrollräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-vard-a-2026-12-22.py [--skriv]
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


def u_5_31(g):
    a = [li(r'Två villkor: \(x+y=24\) och \(25x+40y=735\)', p('Låt x vara antalet korta besök och y antalet långa.')),
         li(r'Substitution: \(x=24-y\)', mt(r'25(24-y)+40y=735'), mt(r'600+15y=735'), mt(r'15y=135'), mt(r'y=9')),
         li(r'Korta besök: \(x=24-9\)', mt(r'x=15'))]
    b = [li(r'Långa besök: \(24-15\)', mt(r'24-15=9'), p('Kontroll:'), mt(r'25\cdot15+40\cdot9=735'))]
    c = [li(r'Dokumentation: \(24\cdot8\) minuter', mt(r'24\cdot8=192')),
         li(r'Total tid: \(735+192\)', mt(r'735+192=927'))]
    return eget(
        g,
        ((a, '15 korta besök.', 'Låt x och y vara antalen. Skriv en ekvation för antalet besök och en för den totala tiden.'),
         (b, '9 långa besök.', 'Hur många av de 24 besöken är inte korta?'),
         (c, '927 minuter.', 'Dokumentationen gäller alla 24 besök.')),
        ((a, '15 kortare och 9 längre besök.'), (c, '927 minuter.')))


def u_5_32(g):
    return flera(
        g,
        ([li(r'Sätt in \(d=4\)', mt(r'S(4)=\frac{800}{4^2}=\frac{800}{16}'), mt(r'S(4)=50'))], r'\(S(4)=50\)'),
        ([li(r'Lös \(\dfrac{800}{d^2}=32\)', p('Multiplicera båda leden med d² och dela med 32.'), mt(r'd^2=\frac{800}{32}=25'),
             mt(r'd=5'), p('Avståndet är positivt, så d = −5 förkastas.'))], '5 m.'))


def u_5_33(g):
    return ny(g)


def u_5_34(g):
    return ett(g, [
        li(r'Omkretsen: \(2x+2y=30\) ger \(y=15-x\)', p('Låt den ena sidan vara x meter.')),
        li(r'Arean: \(A(x)=x(15-x)\)', p('Nollställena är x = 0 och x = 15.')),
        li(r'Symmetrilinjen: \(x=\dfrac{0+15}{2}\)', mt(r'x=7{,}5'), mt(r'15-7{,}5=7{,}5')),
    ], 'Största arean fås med måtten 7,5 m × 7,5 m, en kvadrat.')


def u_5_35(g):
    return flera(
        g,
        ([li(r'Lös \(100\cdot0{,}90^t=40\) grafiskt', gg_skarning('100*0.90^x', '40')),
          li('Läs av skärningspunkten', mt(r't\approx8{,}7'))], 'Efter cirka 8,7 timmar.'),
        ([li('Modellen bygger på de första 10 timmarna',
             p('30 timmar ligger långt utanför mätningarna. Batteriet kan laddas ur på ett annat sätt när nivån blir '
               'låg, så modellen behöver inte stämma där.'))],
         'Modellen är bara jämförd med mätningar under 10 timmar, så 30 timmar ligger långt utanför mätvärdena.'),
        ledtrad='Rita B(t) och linjen y = 40 i GeoGebra och sök skärningspunkten.')


def u_5_36(g):
    return flera(
        g,
        ([li(r'Riktningskoefficienten \(14\): minuter per ärende', p('Varje extra ärende ökar tiden med 14 minuter.')),
          li(r'Konstanten \(30\): fast tid',
             p('30 minuter går åt oavsett hur många ärenden det är, till exempel för att starta och avsluta '
               'dokumentationen.'))],
         'Varje ärende tar 14 minuter, och 30 minuter går åt oavsett antalet ärenden.'),
        ([li(r'Sätt in \(n=12\)', mt(r'T(12)=14\cdot12+30'), mt(r'=168+30=198'))], '198 minuter.'))


def u_5_37(g):
    return flera(
        g,
        ([li(r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'TF=\sqrt{(10-2)^2+(7-1)^2}'),
             mt(r'=\sqrt{64+36}=10')),
          li('Lodräta och vågräta sträckor',
             p('T och R har samma x-koordinat, så TR = 7 − 1 = 6. R och F har samma y-koordinat, så RF = 10 − 2 = 8.'))],
         'TF = 10 m, TR = 6 m och RF = 8 m.'),
        ([li(r'Rutterna: \(TR+RF\) och \(TF+FR\)', mt(r'6+8=14'), mt(r'10+8=18')),
          li(r'Skillnaden: \(18-14\)', mt(r'18-14=4'))],
         'Rutten T → R → F är kortast, 4 m kortare.'))


def u_5_38(g):
    return ny(g)


def u_5_39(g):
    return flera(
        g,
        ([li(r'Efter 4 timmar: \(100\cdot a^4=64\)', mt(r'a^4=0{,}64')),
          li(r'Ta fjärde roten: \(a=0{,}64^{1/4}\)', mt(r'a\approx0{,}894'))], r'\(a\approx0{,}894\)'),
        ([li(r'Lös \(100\cdot0{,}894^t=30\) grafiskt', gg_skarning('100*0.894^x', '30')),
          li('Läs av skärningspunkten', mt(r't\approx10{,}8'))], 'Efter cirka 10,8 timmar.'),
        ledtrad='Sätt in t = 4 och B = 64 och lös ut a. Rita sedan modellen och linjen y = 30.')


def u_5_40(g):
    return flera(
        g,
        ([li(r'Standardbesök: \(18-x\)', p('Av de 18 besöken är x utökade.')),
          li(r'Total tid: \(T(x)=35x+20(18-x)\)', mt(r'T(x)=35x+360-20x'), mt(r'T(x)=15x+360'))], r'\(T(x)=15x+360\)'),
        ([li(r'Sätt in \(x=6\)', mt(r'T(6)=15\cdot6+360'), mt(r'=90+360=450'))], '450 minuter.'),
        ledtrad='Hur många standardbesök blir det om x besök är utökade?')


def u_5_42(g):
    return ett(g, [
        li(r'Lös \(100\cdot0{,}88^t=50\) grafiskt', gg_skarning('100*0.88^x', '50')),
        li('Läs av skärningspunkten', mt(r't\approx5{,}42')),
    ], 'Efter cirka 5,4 timmar.', ledtrad='Rita modellen och linjen y = 50 i GeoGebra och sök skärningspunkten.')


def u_5_43(g):
    a = [li(r'Två villkor: \(x+y=14\) och \(8x+6y=96\)',
            p('Låt x vara antalet som arbetar 8 timmar och y antalet som arbetar 6 timmar.')),
         li(r'Additionsmetoden: subtrahera \(6x+6y=84\)', p('Multiplicera den första ekvationen med 6.'), mt(r'2x=12'),
            mt(r'x=6'))]
    b = [li(r'6-timmarspass: \(y=14-6\)', mt(r'y=8'), p('Kontroll:'), mt(r'8\cdot6+6\cdot8=96'))]
    c = [li('Kostnad: personer · timmar · timkostnad', mt(r'6\cdot8\cdot190=9\,120'), mt(r'8\cdot6\cdot175=8\,400')),
         li(r'Totalt: \(9\,120+8\,400\)', mt(r'9\,120+8\,400=17\,520'))]
    return eget(
        g,
        ((a, '6 personer.', 'Skriv en ekvation för antalet personer och en för antalet timmar.'),
         (b, '8 personer.', 'Hur många av de 14 arbetar inte 8 timmar?'),
         (c, '17 520 kr.', 'Räkna varje grupp för sig: antal personer · timmar · timkostnad.')),
        ((a + b, '6 personer arbetar 8 timmar och 8 personer arbetar 6 timmar.'), (c, '17 520 kr.')),
        ledtrad='Skriv en ekvation för antalet personer och en för antalet timmar.')


def u_5_44(g):
    return ny(g)


def u_5_45(g):
    return ny(g)


def u_5_46(g):
    return ett(g, [
        li(r'Jämför standardavvikelserna: \(2{,}1\lt4{,}8\)',
           p('Lag A har den mindre standardavvikelsen, så tiderna ligger tätare kring medelvärdet.')),
    ], 'Lag A har jämnare responstider.',
        ledtrad='Vad mäter standardavvikelsen? Betyder ett litet värde jämna eller ojämna tider?')


def u_5_47(g):
    return ett(g, [
        li(r'Övre kvartilen \(Q_3=13\) min', p('Q₃ delar materialet så att cirka 75 % av värdena ligger på eller under den.')),
        li('Bedöm påståendet', p('Tre fjärdedelar är 75 %, så påståendet stämmer.')),
    ], 'Ja, eftersom Q3=13 innebär att cirka 75 % ligger på eller under 13 min.')


def u_5_48(g):
    return ny(g)


def u_5_49(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=18\) och \(8x+5y=123\)',
           p('Låt x vara antalet som arbetar 8 timmar och y antalet som arbetar 5 timmar.')),
        li(r'Additionsmetoden: subtrahera \(5x+5y=90\)', p('Multiplicera den första ekvationen med 5.'), mt(r'3x=33'),
           mt(r'x=11')),
        li(r'5-timmarspass: \(y=18-11\)', mt(r'y=7')),
    ], '11 personer arbetar 8 timmar och 7 personer arbetar 5 timmar.',
        ledtrad='Skriv en ekvation för antalet medarbetare och en för den totala arbetstiden.')


def u_5_50(g):
    return flera(
        g,
        ([li(r'Yttersidorna: \(x\) och \(15-x\)', p('Halva omkretsen är 15 m.')),
          li(r'Passagen tar 1 m på varje sida: \(x-2\) och \(13-x\)', p('Den inre rektangeln är 2 m kortare åt båda hållen.')),
          li(r'Arean: \(U(x)=(x-2)(13-x)\)', mt(r'U(x)=13x-x^2-26+2x'), mt(r'U(x)=-x^2+15x-26'))],
         r'\(U(x)=-x^2+15x-26\)'),
        ([li(r'Nollställen: \(x=2\) och \(x=13\)', p('U(x) = (x − 2)(13 − x) är 0 när x = 2 eller x = 13.')),
          li(r'Symmetrilinjen: \(x=\dfrac{2+13}{2}\)', mt(r'x=7{,}5'), mt(r'15-7{,}5=7{,}5'))],
         'Yttermåtten 7,5 m × 7,5 m.'),
        ([li(r'Inre sidor: \(7{,}5-2=5{,}5\) m', mt(r'U(7{,}5)=5{,}5\cdot5{,}5=30{,}25'))], '30,25 m².'))


def u_5_51(g):
    return ett(g, [
        li(r'Mittpunktsformeln: \(M=\left(\dfrac{x_F+x_T}{2},\dfrac{y_F+y_T}{2}\right)\)',
           p('Varje koordinat i M är medelvärdet av koordinaterna i F och T.')),
        li(r'x-koordinaten: \(\dfrac{2+x_T}{2}=6\)', mt(r'2+x_T=12'), mt(r'x_T=10')),
        li(r'y-koordinaten: \(\dfrac{1+y_T}{2}=4\)', mt(r'1+y_T=8'), mt(r'y_T=7')),
    ], r'\(T=(10,\,7)\)')


def u_5_52(g):
    return ett(g, [
        li(r'Två villkor: \(x+y=34\) och \(x-y=4\)', p('Låt x vara antalet på enhet A och y antalet på enhet B.')),
        li('Additionsmetoden: addera ekvationerna', mt(r'2x=38'), mt(r'x=19')),
        li(r'Enhet B: \(y=34-19\)', mt(r'y=15')),
    ], '19 personer på enhet A och 15 på enhet B.',
        ledtrad='Skriv en ekvation för det totala antalet och en för skillnaden mellan enheterna.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
