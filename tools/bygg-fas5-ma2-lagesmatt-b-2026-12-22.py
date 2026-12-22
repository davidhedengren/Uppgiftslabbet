r"""Kvalitetslyft fas 5, Ma2c: lagesmatt, andra delen 4.239–4.2022 (36 uppgifter, 2026-12-22).

Samma arbetssätt som i första delen (tools/bygg-fas5-ma2-lagesmatt-a-2026-12-22.py):
- `dela_matte` delar rader med \qquad, \Rightarrow, aligned och gathered så att varje rad har en räkning.
- En rubrik per uppgift visar sambandet.
- GeoGebrastegen har \(\bar x\) och \(s\) i rubrikerna.

I 4.279 står talen i löptext i stället för i en formelrad med \quad. I 4.244 och 6.18 skriver
flervalskommentarerna ”cirka” och ”så” i stället för ”ungefär” och ”alltså”.

Uppgifter där GeoGebra bara används för median eller typvärde (4.310, 4.317, 4.2015) har inget samband att visa och
saknar därför formel i rubrikerna. I 4.2018 står \(\bar x\) och medianen på var sin rad. I 4.375 står kontrollsummorna i
matematikläge.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-lagesmatt-b-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p  # noqa: E402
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


def ny(g, *par, ledtrad=None, utan_formel=False, alt=(), t=()):
    """par: (gammal, ny). En gammal text som börjar med # är en hel rubrik. Varje par måste träffa minst en gång i
    huvudfacit eller delfacit."""
    traff = [0] * len(par)
    d = dict(s=fixa(g['s'], par, traff))
    if g.get('spelDelar'):
        d['delar'] = [dict(s=fixa(dl['s'], par, traff)) for dl in g['spelDelar']]
    assert all(traff), (g['id'], [p_ for p_, t in zip(par, traff) if not t])
    for x in [d['s']] + [dl['s'] for dl in d.get('delar', [])]:
        assert not re.search(r'\\q?quad|aligned|gathered|\\Rightarrow|[Aa]lltså|[Uu]ngefär', x), (g['id'], x[:300])
    # Huvudfacit ska ha minst en rubrik med formel. Delfacit med bara ord eller GeoGebrasteg får sakna den.
    assert utan_formel or re.search(r'facit-rubrik[^>]*>[^<]*\\\(', d['s']), (g['id'], 'rubrik utan formel')
    if ledtrad:
        d['ledtrad'] = f'<p>{ledtrad}</p>'
    if alt:
        d['alternativ'] = [dict(a) for a in g['alternativ']]
        for o, n in alt:
            hit = [a for a in d['alternativ'] if o in a['kommentar']]
            assert len(hit) == 1, (g['id'], o)
            hit[0]['kommentar'] = hit[0]['kommentar'].replace(o, n)
    if t:
        d['t'] = g['t']
        for o, n in t:
            assert d['t'].count(o) == 1, (g['id'], o)
            d['t'] = d['t'].replace(o, n)
        assert not g.get('spelDelar'), g['id']
    return d


def u_4_239(g):
    return ny(g, ('#År 1: total tid delad med antalet deltagare',
                  r'År 1: \(\bar x=\dfrac{\text{total tid}}{\text{antal deltagare}}\)'),
              ('min, alltså 100 deltagare.', 'min, totalt 100 deltagare.'),
              (mt(r'\bar x=\frac{20\cdot55+80\cdot15}{100}=\frac{1100+1200}{100}=\frac{2300}{100}=23'),
               mt(r'\bar x=\frac{20\cdot55+80\cdot15}{100}') + mt(r'\bar x=\frac{2300}{100}=23')))


def u_4_240(g):
    return ny(g, ('#Medelvärdet 8 kräver summan 56', 'Medelvärdet 8 kräver summan: ' + SUMMA),
              ('#Det x som medelvärdet skulle kräva', r'Det \(x\) som medelvärdet skulle kräva'),
              ('#Ordningen begränsar x', r'Ordningen begränsar \(x\)'),
              ('#Minsta medelvärdet: x = 5', r'Minsta medelvärdet: \(x=5\)'),
              ('#Största medelvärdet: x = 9', r'Största medelvärdet: \(x=9\)'))


def u_4_242(g):
    return ny(g, ('#Medelvärdet ökar lika mycket', r'Medelvärdet ökar lika mycket: \(\bar x+3\)'))


def u_4_243(g):
    return ny(g, ('#Höj medianlönen med 5 %', r'Höj medianlönen med förändringsfaktorn \(1{,}05\)'))


def u_4_244(g):
    return ny(g, ('#Medelvärdet bygger på alla värden', 'Medelvärdet bygger på alla värden: ' + MEDEL),
              alt=[('så medelvärdet ökar med ungefär 51.', r'så medelvärdet ökar med cirka \(\dfrac{360}{7}\approx51\).')])


def u_4_279(g):
    return ny(g, ('#Medelvärdet uttryckt i x', r'Medelvärdet uttryckt i \(x\)'),
              ('#Fall 1: x ≤ 7 ger medianen 7', r'Fall 1: \(x\le7\) ger medianen 7'),
              ('#Fall 2: 7 ≤ x ≤ 8 ger medianen x', r'Fall 2: \(7\le x\le8\) ger medianen \(x\)'),
              ('#Fall 3: x ≥ 8 ger medianen 8', r'Fall 3: \(x\ge8\) ger medianen 8'),
              t=[(r'<p>Ett datamaterial består av de fem talen</p><p>\[3,\quad 7,\quad 8,\quad 12,\quad x.\]</p>',
                  r'<p>Ett datamaterial består av de fem talen \(3\), \(7\), \(8\), \(12\) och \(x\).</p>')])


def u_4_280(g):
    return ny(g, ('#Räkna ut det största talet', r'Det största talet är det som fattas till summan \(84\)'),
              (mt(r'a_7=84-(1+2+3+10+15+15)=38'), p('De sex andra talen har summan') + mt(r'1+2+3+10+15+15=46') + mt(r'a_7=84-46=38')))


def u_4_310(g):
    return ny(g, utan_formel=True)


def u_4_311(g):
    return ny(g)


def u_4_317(g):
    return ny(g, utan_formel=True)


def u_4_319(g):
    return ny(g, ('#Ställ upp och lös ekvationen', r'Medelvärdet ger ekvationen \(\dfrac{11+x}{8+x}=1{,}2\)'))


def u_4_321(g):
    return ny(g, ('#Antalet väntetider', r'Antalet väntetider: \(n=3+4+3\)'))


def u_4_322(g):
    return ny(g)


def u_4_323(g):
    return ny(g)


def u_4_324(g):
    return ny(g)


def u_4_325(g):
    return ny(g)


def u_4_326(g):
    return ny(g)


def u_4_327(g):
    return ny(g, ('#Blås andel av de 13 rösterna', r'Blås andel av de 13 rösterna: \(\dfrac{6}{13}\)'))


def u_4_367(g):
    return ny(g, ('#Totalvikten i varje stickprov', r'Totalvikten i varje stickprov: \(\text{antal}\cdot\bar x\)'))


def u_4_368(g):
    return ny(g, ('#Medelvärdet ger det totala antalet slag', 'Det totala antalet slag: ' + SUMMA))


def u_4_369(g):
    return ny(g, ('#Fem medlemmars sammanlagda ålder', r'Fem medlemmars sammanlagda ålder: \(5\cdot16\)'))


def u_4_370(g):
    return ny(g, ('#Fem tal med medelvärdet 6 har summan 30', 'Summan av de fem talen: ' + SUMMA))


def u_4_373(g):
    return ny(g)


def u_4_375(g):
    return ny(g, ('#Kontrollera medelvärdet (summan ska vara 30)', r'Medelvärdet 6 kräver summan \(5\cdot6=30\)'),
              ('<p>1+6+7+8+8 = 30, 2+4+7+8+8 = 29, 1+6+6+8+9 = 30, 1+5+7+8+9 = 30.</p>',
               p('Summan för varje lista:') + mt(r'1+6+7+8+8=30') + mt(r'2+4+7+8+8=29') + mt(r'1+6+6+8+9=30')
               + mt(r'1+5+7+8+9=30') + p(r'Listan \(2,\ 4,\ 7,\ 8,\ 8\) faller bort.')))


def u_6_18(g):
    return ny(g, ('#Medelvärdet ökar med en femtedel av 40', r'Medelvärdet ökar med \(\dfrac{40}{5}\)'),
              alt=[('Summan ökar med 40, alltså medelvärdet med 40/5 = 8.',
                    r'Summan ökar med 40, så medelvärdet ökar med \(\dfrac{40}{5}=8\).')])


def u_4_2012(g):
    return ny(g, ('#Summan är medelvärdet gånger antalet', 'Summan: ' + SUMMA))


def u_4_2013(g):
    return ny(g, ('#Summan före och efter', r'Summan före och efter: \(\text{antal}\cdot\bar x\)'))


def u_4_2014(g):
    return ny(g, ('#Summan för varje klass', r'Summan för varje klass: \(\text{antal}\cdot\bar x\)'))


def u_4_2015(g):
    return ny(g, utan_formel=True)


def u_4_2016(g):
    return ny(g)


def u_4_2017(g):
    return ny(g, ('#Medianen är medelvärdet av de två mittersta talen',
                  r'Medianen är medelvärdet av de två mittersta talen: \(\dfrac{7+x}{2}\)'),
              ('#Medelvärdet', r'Medelvärdet av de fyra talen: \(\bar x=\dfrac{\text{summa}}{4}\)'))


def u_4_2018(g):
    return ny(g, ('#Beräkna lägesmåtten', r'Medelvärdet: \(\bar x=\dfrac{\text{lönesumman}}{10}\)'),
              (mt(r'\text{medelvärde}=\frac{9\cdot28\,000+120\,000}{10}=37\,200') + mt(r'\text{median}=28\,000'),
               mt(r'\bar x=\frac{9\cdot28\,000+120\,000}{10}') + mt(r'\bar x=37\,200')
               + p('Medianen är medelvärdet av den femte och sjätte lönen, som båda är 28 000 kr.')
               + mt(r'\text{median}=28\,000')),
              ('#Tolka', 'Jämför medelvärdet med medianen'))


def u_4_2019(g):
    return ny(g, ('#Rätta summan och medelvärdet', r'Rätta summan och medelvärdet: \(\bar x=\dfrac{\text{summa}}{25}\)'))


def u_4_2020(g):
    return ny(g, ('#Det mittersta värdet', r'Det mittersta av fem sorterade värden: \(39\)'))


def u_4_2021(g):
    return ny(g, ('#Summan som behövs', 'Summan som behövs: ' + SUMMA))


def u_4_2022(g):
    return ny(g, ('#Summan av åldrarna före och efter', r'Summan av åldrarna före och efter: \(11\cdot\bar x\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
