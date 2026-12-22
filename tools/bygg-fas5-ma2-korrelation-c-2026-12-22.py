r"""Kvalitetslyft fas 5, Ma2c: korrelation_koefficient, tredje delen 4.376–4.383 (8 uppgifter, 2026-12-22).

De stora datamaterialen med figurer i facit. Facit var löpande text per del utan steglista. Nu har varje del steg med
rubriker, till exempel ”Klass A i GeoGebra: läs av \(r\)”, och GeoGebras värde på raden r (kontrollerat med Python:
0.9734, 0.8715, −0.2514, 0.983, 0.9994, 0.8174, 0.9903, −0.9833, −0.6411, 0.897, 0.8933, 0.9637). Figurerna i facit
flyttas oförändrade in i rätt steg.

Delar med flerval i Kunskapsgymmet får svarsraden lika med det rätta alternativets text. 4.381 prövar heltal i
kalkylbladet i stället för en lista med glidare. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-korrelation-c-2026-12-22.py [--skriv]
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


GG = ('Markera kolumnerna, välj <strong>Tvåvariabels regressionsanalys</strong> och <strong>Linjär</strong> och klicka på '
      'Σx.')


def figs(s):
    return re.findall(r'<div class="fig"><svg.*?</svg></div>', s, re.S)


def rattalt(g, etikett):
    d = next(d for d in g['spelDelar'] if d['etikett'] == etikett)
    ratt = [a['txt'] for a in d['alternativ'] if a['ratt']]
    assert len(ratt) == 1, (g['id'], etikett)
    return ratt[0]


def delfig(g, etikett):
    d = next(d for d in g['spelDelar'] if d['etikett'] == etikett)
    f = figs(d['s'])
    assert f, (g['id'], etikett)
    return f


def u_4_376(g):
    return flera(
        g,
        ([li(r'Klass A i GeoGebra: läs av \(r\)',
             p('Skriv klass A:s tider i kolumn A och poäng i kolumn B. ' + GG + ' På raden r står 0.9734.'),
             mt(r'r\approx0{,}97')),
          li(r'\(r\approx0{,}97\): starkt positivt samband', p('Elever som studerade längre fick oftast fler poäng.'))],
         r'\(r\approx0{,}97\).'),
        ([li(r'Klass B i GeoGebra: läs av \(r\)',
             p('Gör samma sak med klass B:s två kolumner. På raden r står 0.8715.'), mt(r'r\approx0{,}87')),
          li(r'\(r\approx0{,}87\): positivt men svagare än i klass A',
             p('Punkterna sprider sig mer runt en rät linje än i klass A.'))],
         r'\(r\approx0{,}87\).'),
        ([li(r'Alla 16 elever i samma två kolumner',
             p('Lägg klass B:s tider och poäng under klass A:s, så att det blir 16 punkter, och gör regressionsanalysen '
               'igen. På raden r står −0.2514.'), mt(r'r\approx-0{,}25')),
          li(r'\(r\approx-0{,}25\): svagt negativt samband',
             p('Båda klasserna har starka positiva samband, men hela materialet får ett svagt negativt samband.'))],
         r'\(r\approx-0{,}25\).'),
        ([li(r'Inom varje klass är \(r\) positivt', p('I båda klasserna ger mer studietid fler poäng.')),
          li('Klass B:s punkter ligger till höger och längre ned',
             p('Klass B studerade mer men skrev ett svårare prov. En linje genom alla 16 punkter lutar därför nedåt.'),
             *delfig(g, 'd')),
          li(r'Det negativa \(r\) beskriver skillnaden mellan klasserna',
             p('Det visar inte att studier ger sämre resultat. Jämför inom samma grupp, eller med samma prov, innan du '
               'drar slutsatser.'))],
         rattalt(g, 'd')))


def u_4_377(g):
    return flera(
        g,
        ([li(r'Farten som \(x\), bromssträckan som \(y\)',
             p('Skriv farterna i kolumn A och bromssträckorna i kolumn B. ' + GG + ' På raden r står 0.983.'),
             mt(r'r\approx0{,}98'))],
         r'\(r\approx0{,}98\).'),
        ([li(r'En ny kolumn med \(v^2\)',
             p('Skriv =A1^2 i cell C1 och dra ned formeln. Då får du 900, 1600, 2500, …, 12100.')),
          li(r'\(v^2\) som \(x\), bromssträckan som \(y\)',
             p('Kopiera bromssträckorna till kolumn D, markera kolumnerna C och D och gör regressionsanalysen igen. På '
               'raden r står 0.9994.'), mt(r'r\approx1{,}00'))],
         r'\(r\approx1{,}00\).'),
        ([li(r'\(r\approx0{,}98\), men punkterna böjer uppåt',
             p('Mellan de låga farterna ökar sträckan med 4–5 m, men mellan de höga med 9–13 m. En rät linje passar '
               'därför sämre i ändarna och i mitten, trots att \\(r\\) är högt.'), *delfig(g, 'c')),
          li(r'Mot \(v^2\) ligger punkterna nästan på en rät linje',
             p('En modell där bromssträckan är proportionell mot \\(v^2\\) passar bättre. Ett högt \\(r\\) räcker inte '
               'för att en linjär modell ska vara bra.'))],
         rattalt(g, 'c')))


def u_4_378(g):
    return flera(
        g,
        ([li(r'Längden som \(x\), armspannet som \(y\)',
             p('Skriv längderna i kolumn A och armspannen i kolumn B. ' + GG + ' På raden r står 0.8174.'),
             mt(r'r\approx0{,}82'))],
         r'\(r\approx0{,}82\).'),
        ([li('Elev 7 ligger långt under de andra punkterna',
             p('Elev 7 är 177 cm lång men har armspannet 157 cm. För de andra eleverna skiljer sig armspann och längd '
               'högst några centimeter.'), *delfig(g, 'b')),
          li('Troligen har två siffror kastats om', p('Armspannet 175 cm har troligen skrivits som 157 cm.'))],
         rattalt(g, 'b')),
        ([li(r'Ta bort elev 7 och läs av \(r\) igen',
             p('Ta bort raden för elev 7 och gör regressionsanalysen med nio punkter. På raden r står 0.9903.'),
             mt(r'r\approx0{,}99'))],
         r'\(r\approx0{,}99\).'),
        ([li(r'En enda punkt sänker \(r\) från 0,99 till 0,82',
             p('Därför måste man veta om värdet är fel. Kontrollmät eller fråga eleven.')),
          li('Rätta ett skrivfel, men behåll en riktig mätning',
             p('Att ta bort punkter bara för att få ett högre \\(r\\) ger en missvisande bild.'))],
         rattalt(g, 'd')))


def u_4_379(g):
    return flera(
        g,
        ([li(r'Temperaturen som \(x\), elförbrukningen som \(y\)',
             p('Skriv temperaturerna i kolumn A och elförbrukningen i kolumn B. ' + GG + ' På raden r står −0.9833.'),
             mt(r'r\approx-0{,}98')),
          li(r'\(r\approx-0{,}98\): starkt negativt samband', p('Ju kallare månad, desto mer el.'))],
         r'\(r\approx-0{,}98\).'),
        ([li(r'Bara maj–september: läs av \(r\)',
             p('Markera bara de fem raderna för maj–september och gör regressionsanalysen igen. På raden r står '
               '−0.6411.'), mt(r'r\approx-0{,}64'))],
         r'\(r\approx-0{,}64\).'),
        ([li('Sommartemperaturen ligger mellan 11 och 17 °C',
             p('Huset värms knappt. Förbrukningen varierar då mest av andra skäl, till exempel varmvatten och '
               'hushållsel.'), *delfig(g, 'c')),
          li(r'Ett litet temperaturintervall ger ett svagare \(r\)',
             p('När man bara studerar en liten del av temperaturintervallet syns uppvärmningens betydelse sämre. Över '
               'hela året är mönstret tydligt, så temperaturen påverkar ändå förbrukningen.'))],
         rattalt(g, 'c')))


def u_4_380(g):
    return flera(
        g,
        ([li(r'Vattnet som \(x\), höjden som \(y\)',
             p('Skriv vattenmängderna i kolumn A och höjderna i kolumn B. ' + GG + ' På raden r står 0.897.'),
             mt(r'r\approx0{,}90'))],
         r'\(r\approx0{,}90\).'),
        ([li(r'Gödseln som \(x\), skörden som \(y\)',
             p('Skriv gödselmängderna i kolumn A och skördarna i kolumn B. ' + GG + ' På raden r står 0.8933.'),
             mt(r'r\approx0{,}89'))],
         r'\(r\approx0{,}89\).'),
        ([li(r'Nästan samma \(r\), men olika mönster',
             p('I försök 1 sprider sig punkterna runt en rät linje. I försök 2 ökar skörden först snabbt och planar '
               'sedan ut.'), *delfig(g, 'c')),
          li('En rät linje ger fel prognos i försök 2',
             p('Linjen skulle förutsäga att skörden fortsätter att öka med mer gödsel. En linjär modell passar därför '
               'bara i försök 1.'))],
         rattalt(g, 'c')))


def u_4_381(g):
    f = figs(g['s'])
    assert len(f) == 1, g['id']
    return ett(g, [
        li(r'Låt höjden vecka 6 vara \(y\)',
           p('Skriv veckorna i kolumn A och höjderna i kolumn B i GeoGebras kalkylblad. Pröva olika heltal för vecka 6 '
             'och läs av \\(r\\) med <strong>Tvåvariabels regressionsanalys</strong> varje gång.')),
        li(r'Minsta värdet: \(r\) passerar 0,95 mellan 11 och 12', mt(r'y=11\text{ ger }r\approx0{,}939'),
           mt(r'y=12\text{ ger }r\approx0{,}968')),
        li(r'Största värdet: \(r\) passerar 0,95 mellan 18 och 19', mt(r'y=18\text{ ger }r\approx0{,}955'),
           mt(r'y=19\text{ ger }r\approx0{,}943')),
        li(r'Även ett för stort \(y\) sänker \(r\)',
           p('De fem första punkterna följer en linje som stiger cirka 2 cm per vecka. Ett för högt eller för lågt värde '
             'hamnar långt från linjen, och då passar punkterna sämre till en rät linje.'), f[0]),
    ], 'Minst 12 cm och högst 18 cm.')


def u_4_382(g):
    return flera(
        g,
        ([li(r'Elsparkcyklarna som \(x\), hemleveranserna som \(y\)',
             p('Skriv antalet elsparkcyklar i kolumn A och hemleveranserna i kolumn B, inte årtalen. ' + GG
               + ' På raden r står 0.9637.'), mt(r'r\approx0{,}96'))],
         r'\(r\approx0{,}96\).'),
        ([li(r'Högt \(r\): storheterna har följts åt', p('Båda har ökat år för år, av olika skäl.'), *delfig(g, 'b')),
          li('Korrelation visar inte orsak',
             p('Sambandet säger inget om att elsparkcyklarna orsakar hemleveranserna. Att ta bort elsparkcyklarna '
               'behöver inte minska leveranserna.'))],
         rattalt(g, 'b')))


def u_4_383(g):
    gamla = re.findall(r'<li>.*?</li>', g['spelDelar'][0]['s'], re.S)
    assert len(gamla) == 4, g['id']
    o = '<p class="facit-rubrik">Läs av korrelationskoefficienten r för termometrarna</p>'
    assert gamla[3].count(o) == 1, g['id']
    gamla[3] = gamla[3].replace(o, '<p class="facit-rubrik">Läs av korrelationskoefficienten \\(r\\) för termometrarna</p>')
    return flera(
        g,
        (gamla, r'\(r\approx1{,}00\).'),
        ([li(r'Skillnaden \(B-A\) för varje rad', p('2,1; 1,9; 2,1; 1,9; 2,2; 1,9; 2,2 och 1,7 °C.')),
          li('Medelvärdet av de åtta skillnaderna', mt(r'2{,}1+1{,}9+\dots+1{,}7=16{,}0'), mt(r'\frac{16{,}0}{8}=2{,}0'))],
         '2,0 °C.'),
        ([li(r'\(r\) mäter hur nära punkterna ligger en rät linje', p('Det visar inte om värdena är lika.')),
          li(r'Linjen ligger cirka 2 °C ovanför \(y=x\)',
             p('Termometrarna följs åt men visar olika temperatur.'), *delfig(g, 'c'))],
         rattalt(g, 'c')))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
