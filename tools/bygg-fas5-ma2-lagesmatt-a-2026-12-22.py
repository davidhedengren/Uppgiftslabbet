r"""Kvalitetslyft fas 5, Ma2c: lagesmatt, första delen 4.01–4.206 (35 uppgifter, 2026-12-22).

Facit hade redan numrerade steg med uppgiftsnära rubriker, men ingen rubrik visade formeln. Flera rader hade dessutom
två räkningar med \qquad emellan eller \Rightarrow inne i raden.

Nu:
- `dela_matte` delar sådana rader så att varje rad har en räkning. Blocken med aligned och gathered delas också upp.
- En rubrik per uppgift visar sambandet, till exempel \(\text{summa}=\text{antal}\cdot\bar x\).
- I GeoGebrastegen heter raderna \(\bar x\) och \(s\) i rubrikerna, till exempel ”Läs av medelvärdet \(\bar x\) …
  på raden Medel”. Bilderna och instruktionerna är oförändrade.
- ”alltså” är borta, och bokstäver i rubrikerna står i matematikläge.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-lagesmatt-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'lagesmatt'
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


def fixa(s, par, traff):
    s = dela_matte(s)
    for rx, ny in GEOGEBRA:
        s = rx.sub(ny, s)
    for i, (o, n) in enumerate(par):
        if o.startswith('#'):
            o, n = f'<p class="facit-rubrik">{o[1:]}</p>', f'<p class="facit-rubrik">{n}</p>'
        k = s.count(o)
        traff[i] += k
        s = s.replace(o, n)
    return s


def ny(g, *par, ledtrad=None, utan_formel=False):
    """par: (gammal, ny). En gammal text som börjar med # är en hel rubrik. Varje par måste träffa minst en gång i
    huvudfacit eller delfacit."""
    traff = [0] * len(par)
    d = dict(s=fixa(g['s'], par, traff))
    if g.get('spelDelar'):
        d['delar'] = [dict(s=fixa(dl['s'], par, [0] * len(par))) for dl in g['spelDelar']]
    assert all(traff), (g['id'], [p_ for p_, t in zip(par, traff) if not t])
    for x in [d['s']] + [dl['s'] for dl in d.get('delar', [])]:
        assert not re.search(r'\\q?quad|aligned|gathered|\\Rightarrow|[Aa]lltså|[Uu]ngefär', x), (g['id'], x[:300])
        assert utan_formel or re.search(r'facit-rubrik[^>]*>[^<]*\\\(', x), (g['id'], 'rubrik utan formel')
    if ledtrad:
        d['ledtrad'] = f'<p>{ledtrad}</p>'
    return d


def u_4_01(g):
    return ny(g, ('#Varje grupps summa är antal gånger medelvärde', 'Varje grupps summa: ' + SUMMA))


def u_4_10(g):
    return ny(g, ('Sx kan alltså ge olika medianer', 'Sx kan därför ge olika medianer'))


def u_4_11(g):
    return ny(g, utan_formel=True)


def u_4_16(g):
    return ny(g, ('#Grupp B: ett stort värde drar upp medelvärdet till 62',
                  r'Grupp B: ett stort värde, \(200\), drar upp medelvärdet till 62'),
              ('De flesta i grupp B har alltså lägre värden', 'De flesta i grupp B har därmed lägre värden'))


def u_4_17(g):
    return ny(g, ('#Medelvärdet ger summan av de fem värdena', 'Summan av de fem värdena: ' + SUMMA))


def u_4_23(g):
    return ny(g, ('#Medelvärdet 10 ger summan 50', 'Medelvärdet 10 ger summan: ' + SUMMA),
              ('#Välj a och b som passar ordningen', r'Välj \(a\) och \(b\) som passar ordningen'),
              ('har summan 50, alltså medelvärdet 10,', 'har summan 50 och därmed medelvärdet 10,'))


def u_4_25(g):
    return ny(g, ('#Fem dagar med i genomsnitt 12 bullar', r'Fem dagar med i genomsnitt 12 bullar: \(5\cdot12\)'))


def u_4_30(g):
    return ny(g, ('#Medelvärdet 14 kräver poängsumman 70', 'Medelvärdet 14 ger poängsumman: ' + SUMMA))


def u_4_31(g):
    return ny(g, ('#Kilometer per vecka i grupp A och i grupp B',
                  r'Kilometer per vecka i varje grupp: \(\text{antal}\cdot\bar x\)'))


def u_4_32(g):
    return ny(g, ('#Medelvärdet beror på varje lön',
                  r'Medelvärdet beror på varje lön: \(\bar x=\dfrac{\text{lönesumman}}{\text{antal}}\)'))


def u_4_41(g):
    return ny(g, utan_formel=True)


def u_4_46(g):
    return ny(g)


def u_4_47(g):
    return ny(g, ('#Bilda andelen', r'Andel rätt: \(\dfrac{\text{erhållna poäng}}{\text{möjliga poäng}}\)'))


def u_4_54(g):
    return ny(g, ('#Medelvärdet ger summan av a och b', r'Medelvärdet ger summan \(a+b\)'),
              ('#Pröva alla tillåtna a', r'Pröva alla tillåtna \(a\)'),
              ('mellan 18 och 24, alltså större än 12', 'mellan 18 och 24, och det är större än 12'),
              ledtrad=r'Skriv talen som \(4,\ a,\ 12,\ b,\ 25\). Medelvärdet bestämmer \(a+b\), och ordningen '
                      r'begränsar \(a\) och \(b\).')


def u_4_55(g):
    return ny(g, ('#Semesterdagar kvar på avdelning A och på avdelning B',
                  r'Semesterdagar kvar på varje avdelning: \(\text{antal}\cdot\bar x\)'))


def u_4_60(g):
    return ny(g, ('#Temperatursumman för sju dagar', r'Temperatursumman för sju dagar: \(7\cdot18\)'))


def u_4_61(g):
    return ny(g, utan_formel=True)


def u_4_62(g):
    return ny(g, ('#Sätt det tredje talet lika med medianen', r'Det tredje talet \(x\) är medianen'))


def u_4_74(g):
    return ny(g, ('#x är det som fattas till 60', r'\(x\) är det som fattas till 60'))


def u_4_76(g):
    return ny(g, ('#Medelvikten är totalvikten delad med tio ryggsäckar', 'Lös ut summan ur ' + MEDEL),
              (mt(r'\bar x=\frac{\text{summa}}{\text{antal}}'), ''))


def u_4_77(g):
    return ny(g, ('#Poängsumman i 9A och i 9B', r'Poängsumman i varje klass: \(\text{antal}\cdot\bar x\)'))


def u_4_85(g):
    return ny(g, ('#Alla sex vännernas svampar tillsammans', r'Alla sex vännernas svampar tillsammans: \(6\cdot12\)'))


def u_4_91(g):
    return ny(g, ('#Total sträcka är antal resor gånger medellängden', 'Total sträcka: ' + SUMMA))


def u_4_96(g):
    return ny(g, ('#Nio anställdas lönesumma', r'Nio anställdas lönesumma: \(9\cdot34\,000\)'))


def u_4_101(g):
    return ny(g, ('#Fem tal med medelvärdet 12 har summan 60', r'Fem tal med medelvärdet 12: \(5\cdot12\)'))


def u_4_111(g):
    return ny(g, ('#Summan av de sex talen på tavlan', 'Summan av de sex talen på tavlan: ' + SUMMA))


def u_4_112(g):
    return ny(g, ('#Poäng på sju matcher med snittet 16', r'Poäng på sju matcher med snittet 16: \(7\cdot16\)'))


def u_4_119(g):
    return ny(g, ('#Dela med sex matcher', r'Nytt medelvärde efter sex matcher: \(\bar x=\dfrac{114}{6}\)'))


def u_4_191(g):
    return ny(g, ('#Fyra tal: dela summan med 4', 'Medelvärdet: ' + MEDEL))


def u_4_192(g):
    return ny(g, ('#Läs av det mittersta värdet', r'Det mittersta värdet i \(3,\ 4,\ 7,\ 9,\ 12\)'))


def u_4_200(g):
    return ny(g, ('#Lagets poängsumma vid medelvärdet 12', r'Lagets poängsumma vid medelvärdet 12: \(4\cdot12\)'))


def u_4_203(g):
    return ny(g, ('#Fyra paket: dela med 4', 'Medelvikten: ' + MEDEL))


def u_4_204(g):
    return ny(g, ('#Den tredje tiden ligger i mitten', r'Medianen är den tredje tiden, \(6\ \text{s}\)'))


def u_4_205(g):
    return ny(g, ('#Fyra mätningar med medelvärdet 12 cm', r'Fyra mätningar med medelvärdet 12 cm: \(4\cdot12\)'))


def u_4_206(g):
    return ny(g, ('#Poängsumman i lag Röd och i lag Blå', r'Poängsumman i varje lag: \(\text{antal}\cdot\bar x\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
