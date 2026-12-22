r"""Kvalitetslyft fas 5, Ma2c: standardavvikelse, första delen 4.04–4.241 (35 uppgifter, 2026-12-22).

Samma arbetssätt som i lägesmått, kvartiler och lådagram: \(\bar x\) och \(s\) i GeoGebra-rubrikerna, ”cirka” i facit,
ledtrådar och alternativ och en räkning per rad. Formeln för standardavvikelsen visas inte (Ma2, 2026-11-05).
Rubrikerna använder i stället beteckningarna \(s\) och \(\bar x\) och omvandlingsreglerna \(\bar y=a\bar x+b\) och
\(s_y=\lvert a\rvert\cdot s_x\).

Nytt i det allmänna steget: ”Läs av raden s” och ”Läs av raden Medel” får \(s\) och \(\bar x\) i rubriken,
`rader` delar också vid ”:\quad” och ”, alltså” blir ”, det vill säga” (ett ensamt ”alltså” blir ”därför”).
I 4.97 står \(3\cdot3{,}87298\) i stället för \(3\cdot\sqrt{15}\), som pekar mot formeln.
I 4.109 står medelvärdet som \(\bar x\) i stället för \(\mu\), eftersom det är ett datamaterial.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-standardavvikelse-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'standardavvikelse'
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


def fixa(s, par, traff):
    s = cirka(dela_matte(s))
    s = RUBRIK.sub(lambda m: m.group(1) + qp(m.group(2)) + m.group(3), s)
    for rx, ny in GEOGEBRA:
        s = rx.sub(ny, s)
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


def u_4_04(g):
    return ny(g, ('#Jämför löparnas standardavvikelser', r'Jämför löparnas standardavvikelser \(s\)'))


def u_4_05(g):
    return ny(g)


def u_4_14(g):
    return ny(g)


def u_4_21(g):
    return ny(g, ('#Omvandla medelpoängen: 3 · 12 − 7', r'Omvandla medelpoängen: \(\bar y=3\bar x-7\)'),
              ('#Den nya standardavvikelsen för poängen', r'Den nya standardavvikelsen: \(s_y=3\cdot s_x\)'))


def u_4_28(g):
    return ny(g)


def u_4_35(g):
    return ny(g, ('#Läget: hur nära målvärdet ligger maskinerna', r'Läget: hur nära målvärdet 50,0 mm ligger \(\bar x\)'))


def u_4_36(g):
    return ny(g, ('#Mindre standardavvikelse betyder tätare kring medelvärdet', r'Mindre standardavvikelse \(s\) betyder tätare kring medelvärdet'))


def u_4_43(g):
    return ny(g, ('#Omvandla medelvärdet 20 med 1,5x − 7', r'Omvandla medelvärdet: \(\bar y=1{,}5\bar x-7\)'),
              ('#Den nya standardavvikelsen: 1,5 · 4', r'Den nya standardavvikelsen: \(s_y=1{,}5\cdot s_x\)'))


def u_4_49(g):
    return ny(g, ('#Avstånden till medelvärdet ändras inte', r'Avstånden till medelvärdet ändras inte, så \(s\) är oförändrad'))


def u_4_56(g):
    return ny(g, ('#Omvandla medelvärdet: −4 · 25 + 10', r'Omvandla medelvärdet: \(\bar y=-4\bar x+10\)'),
              ('#Standardavvikelsen kan inte bli negativ: |−4| · 3', r'Standardavvikelsen kan inte bli negativ: \(s_y=\lvert -4\rvert\cdot s_x\)'))


def u_4_65(g):
    return ny(g, ('#Längre utsträckning ger större avvikelser', r'Längre utsträckning ger större \(s\)'))


def u_4_68(g):
    return ny(g, ('#Från centimeter till millimeter: multiplicera med 10', r'Från centimeter till millimeter: \(\bar y=10\bar x\)'),
              ('#Avstånden till medelvärdet blir också tio gånger så långa', r'Avstånden blir tio gånger så långa: \(s_y=10\cdot s_x\)'))


def u_4_75(g):
    return ny(g, ('#Avstånden till medelvärdet är oförändrade', r'Avstånden till medelvärdet \(\bar x\) är oförändrade'))


def u_4_84(g):
    return ny(g, ('#Dela B:s standardavvikelse med A:s', r'Dela B:s standardavvikelse med A:s: \(\dfrac{s_B}{s_A}\)'))


def u_4_86(g):
    return ny(g, ('#Alla avstånd och medelvärdet tredubblas', r'Alla avstånd och medelvärdet tredubblas: \(s_y=3\cdot s_x\)'))


def u_4_90(g):
    return ny(g, ('#Medelpoängen ökar också med 5', r'Medelpoängen ökar också med 5: \(\bar y=\bar x+5\)'))


def u_4_93(g):
    return ny(g, ('#Medelvärdet fördubblas', r'Medelvärdet fördubblas: \(\bar y=2\bar x\)'),
              ('#Avvikelserna fördubblas', r'Avvikelserna fördubblas: \(s_y=2\cdot s_x\)'))


def u_4_97(g):
    return ny(g, ('#Medelvärdet påverkas av både a och b', r'Medelvärdet påverkas av både a och b: \(\bar y=a\bar x+b\)'),
              ('#Avstånden till medelvärdet multipliceras med |a|', r'Avstånden multipliceras med \(\lvert a\rvert\): \(s_y=\lvert a\rvert\cdot s_x\)'),
              (mt(r'S_y=|a|S_x'), mt(r's_y=\lvert a\rvert\cdot s_x')),
              (mt(r'3\cdot\sqrt{15}\approx11{,}62'), mt(r'3\cdot3{,}87298\approx11{,}62')))


def u_4_102(g):
    return ny(g, ('#Samma medelvärde och samma spridning i båda klasserna', r'Samma \(\bar x\) och samma \(s\) i båda klasserna'))


def u_4_109(g):
    return ny(g, ('#Medelvärdet omvandlades som varje värde', r'Medelvärdet omvandlades som varje värde: \(\bar y=2\bar x+7\)'),
              (mt(r'2\mu+7=47'), mt(r'2\bar x+7=47')), (mt(r'2\mu=40'), mt(r'2\bar x=40')), (mt(r'\mu=20'), mt(r'\bar x=20')),
              ('#Bara faktorn 2 påverkar spridningen', r'Bara faktorn 2 påverkar spridningen: \(s_y=2\cdot s_x\)'),
              (mt(r'2\cdot S_x=8'), mt(r'2\cdot s_x=8')), (mt(r'S_x=4'), mt(r's_x=4')))


def u_4_114(g):
    return ny(g, ('#Olika medelvärden gör det sammanslagna materialet mer utspritt', r'Olika \(\bar x\) gör det sammanslagna materialet mer utspritt'))


def u_4_121(g):
    return ny(g, ('#Vad Sx beskriver', r'Vad standardavvikelsen \(s\) beskriver'))


def u_4_156(g):
    return ny(g, ('#Jämför klassernas standardavvikelser', r'Jämför klassernas standardavvikelser \(s\)'))


def u_4_157(g):
    return ny(g)


def u_4_173(g):
    return ny(g, ('#Sx är 0 bara när inget värde avviker', r'\(s=0\) bara när inget värde avviker'))


def u_4_174(g):
    return ny(g)


def u_4_175(g):
    return ny(g)


def u_4_195(g):
    return ny(g, ('#Två standardavvikelser åt varje håll', r'Två standardavvikelser åt varje håll: \(\bar x\pm2s\)'))


def u_4_201(g):
    return ny(g, ('#Alis avstånd i standardavvikelser', r'Alis avstånd i standardavvikelser: \(\dfrac{x-\bar x}{s}\)'))


def u_4_211(g):
    return ny(g, ('#Enhet och nollvärde', r'Enhet och nollvärde: \(s=0\) när alla värden är lika'))


def u_4_212(g):
    return ny(g)


def u_4_213(g):
    return ny(g, ('#Beräkna risken för buss 1 i GeoGebra', r'Beräkna \(P(X>8)\) för buss 1 i GeoGebra'))


def u_4_235(g):
    return ny(g)


def u_4_236(g):
    return ny(g, ('#Antal standardavvikelser', r'Dela avståndet med \(s\)'))


def u_4_241(g):
    return ny(g)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
