r"""Kvalitetslyft fas 5, Ma2c: kvartiler_percentiler, andra delen 4.512–4.2165 (30 uppgifter, 2026-12-22).

Samma arbetssätt som i första delen (tools/bygg-fas5-ma2-kvartiler-a-2026-12-22.py): \(Q_1\), \(Q_3\) och \(P_{90}\) i
rubrikerna, ”cirka” i stället för ”ungefär” i facit, ledtrådar och alternativ, och en räkning per rad.

4.2024, 4.2156 och 4.2165 har en räkning per rad, och 4.2156 har uträkningarna i matematikläge. 4.521 (största värdet
läses vid morrhårets ände) har inget samband att visa i rubriken.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-kvartiler-b-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kvartiler_percentiler'
BLOCK = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
SUMMA = r'\(\text{summa}=\text{antal}\cdot\bar x\)'
MEDEL = r'\(\bar x=\dfrac{\text{summa}}{\text{antal}}\)'

GEOGEBRA = (
    (re.compile(r'Läs av medelvärdet för (.*?) på raden Medel'), r'Läs av medelvärdet \\(\\bar x\\) för \1 på raden Medel'),
    (re.compile(r'läs av Medel, s och Median'), r'läs av \\(\\bar x\\), \\(s\\) och medianen'),
    (re.compile(r'Läs av Medel och s för'), r'Läs av \\(\\bar x\\) och \\(s\\) för'),
    (re.compile(r'Läs av raden s \(Sx\) för'), r'Läs av standardavvikelsen \\(s\\) för'),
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
        for del1 in re.split(r'\\ \\Rightarrow\\ |\\quad\\Rightarrow\\quad ?', r):
            for del2 in re.split(r',?\\qquad ?|,\\quad ?', del1):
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
    return re.sub(r'\bungefär\b', 'cirka', re.sub(r'\bUngefär\b', 'Cirka', text))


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


def u_4_512(g):
    return ny(g, ('#Sju värden: det fjärde står i mitten', r'Sju värden: medianen är värde nummer \(\dfrac{7+1}{2}=4\)'))


def u_4_513(g):
    return ny(g, ('#Medelvärdet av 18 och 22 minuter', r'Medianen är medelvärdet av 18 och 22 minuter: \(\dfrac{18+22}{2}\)'))


def u_4_514(g):
    return ny(g, ('#Medianen är strecket inne i lådan', r'Medianen, \(P_{50}\), är strecket inne i lådan'))


def u_4_515(g):
    return ny(g, ('#Kvartilavståndet är lådans bredd', r'Kvartilavståndet \(Q_3-Q_1\) är lådans bredd'))


def u_4_516(g):
    return ny(g, ('#Utanför lådan ligger två fjärdedelar', r'Utanför lådan ligger två fjärdedelar: under \(Q_1\) och över \(Q_3\)'))


def u_4_517(g):
    return ny(g)


def u_4_518(g):
    return ny(g, ('#90:e percentilen: 90 % på eller under Alis resultat', r'Den 90:e percentilen, \(P_{90}\): 90 % på eller under Alis resultat'))


def u_4_519(g):
    return ny(g, ('#Medianen har hälften av värdena under sig', r'Medianen har hälften av värdena under sig: \(P_{50}\)'))


def u_4_520(g):
    return ny(g, ('#Percentilen jämför med andra barn i samma ålder', r'Den 25:e percentilen, \(P_{25}\), jämför med andra barn i samma ålder'))


def u_4_521(g):
    return ny(g, utan_formel=True)


def u_4_2023(g):
    return ny(g, ('#Mittenvärdet bland de fem minsta', r'\(Q_1\) är mittenvärdet bland de fem minsta'))


def u_4_2024(g):
    return ny(g, ('#Kvartilerna multipliceras också med 3,5', r'Kvartilerna multipliceras också med \(3{,}5\)'),
              (mt(r'3{,}5Q_3-3{,}5Q_1=3{,}5(Q_3-Q_1)=3{,}5\cdot8=28'),
               mt(r'3{,}5Q_3-3{,}5Q_1=3{,}5(Q_3-Q_1)') + mt(r'3{,}5\cdot8=28')))


def u_4_2025(g):
    return ny(g, ('#90 % av 250 elever ligger under Sara', r'Den 90:e percentilen, \(P_{90}\): 90 % av 250 elever ligger under Sara'))


def u_4_2026(g):
    return ny(g, ('#Hälften under, hälften över', r'Hälften under, hälften över: \(P_{50}\)'))


def u_4_2027(g):
    return ny(g, ('#Den övre halvans två mittersta platser', r'\(Q_3\) ligger mitt i den övre halvan'))


def u_4_2028(g):
    return ny(g, (r'#\(Q_3\) − \(Q_1\) för vilopulsen', r'Kvartilavståndet \(Q_3-Q_1\) för vilopulsen'))


def u_4_2029(g):
    return ny(g, ('#Kvartilerna beror på värdena i mitten', r'\(Q_1\) och \(Q_3\) beror på värdena i mitten'))


def u_4_2030(g):
    return ny(g, ('#Kvartilerna delar materialet i fyra delar', r'Kvartilerna delar materialet i fyra delar: \(\dfrac34\) ligger under \(Q_3\)'))


def u_4_2031(g):
    return ny(g, ('#Andelen som Adam slog', r'Andelen som Adam slog: \(\dfrac{320}{400}\)'))


def u_4_2074(g):
    return ny(g, ('#Mitt emellan 9 och 11 minuter', r'\(Q_1\) ligger mitt emellan 9 och 11 minuter'))


def u_4_2075(g):
    return ny(g, ('#80 % hoppade lika långt eller kortare', r'Den 80:e percentilen, \(P_{80}\): 80 % hoppade lika långt eller kortare'))


def u_4_2076(g):
    return ny(g, ('#Andelen över den 90:e percentilen', r'Andelen över den 90:e percentilen, \(P_{90}\)'))


def u_4_2077(g):
    return ny(g, ('#Medelvärdet av värde 18 och 19', r'\(Q_3\) är medelvärdet av värde 18 och 19'))


def u_4_2078(g):
    return ny(g, ('#Kvartiler och kvartilavstånd för lag A', r'Kvartiler och kvartilavstånd \(Q_3-Q_1\) för lag A'))


def u_4_2079(g):
    return ny(g, (r'#\(Q_3\) innehåller x', r'\(Q_3\) innehåller \(x\)'),
              ('#Kvartilavståndet 9 ger en ekvation för x', r'Kvartilavståndet 9 ger en ekvation för \(x\)'),
              ('#x = 13 passar i ordningen', r'\(x=13\) passar i ordningen'),
              ledtrad=r'Vilka två värden bestämmer den övre kvartilen? Uttryck den med \(x\).')


def u_4_2156(g):
    return ny(g, ('#Bestäm den undre kvartilen vid pass två', r'Undre kvartilen vid pass två: \(Q_1=Q_3-(Q_3-Q_1)\)'),
              ('<p>Övre kvartilen minus kvartilavståndet ger 5,3 − 0,6 = 4,7 m.</p>',
               p('Övre kvartilen minus kvartilavståndet ger') + mt(r'5{,}3-0{,}6=4{,}7\ \text{m}')),
              ('<p>Skillnaden är 4,7 − 4,2 = 0,5 m, alltså 50 cm.</p>',
               mt(r'4{,}7-4{,}2=0{,}5\ \text{m}') + mt(r'0{,}5\ \text{m}=50\ \text{cm}')))


def u_4_2157(g):
    return ny(g, ('#Bestäm gränsen', r'Minst 90 % av 80 paket: \(0{,}90\cdot80\)'))


def u_4_2158(g):
    return ny(g, ('#Före rättningen', r'Före rättningen: \(Q_1=13\) och \(Q_3=23\)'))


def u_4_2159(g):
    return ny(g, ('#Lägg ihop antalen', r'Lägg ihop antalen: \(18+60\) av 100'),
              ('#Jämför med definitionen', r'Jämför med definitionen av \(P_{80}\)'))


def u_4_2165(g):
    return ny(g, ('medianen av dem, alltså det andra värdet', 'medianen av dem, det vill säga det andra värdet'),
              ('#Storleksordningen begränsar a och b', r'Storleksordningen begränsar \(a\) och \(b\)'),
              ('#Kontroll', 'Kontroll: median, kvartiler och summa'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
