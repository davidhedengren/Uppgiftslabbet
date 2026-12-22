r"""Kvalitetslyft fas 5, Ma2c: kvartiler_percentiler, första delen 4.02–4.363 (34 uppgifter, 2026-12-22).

Facit hade redan numrerade steg. Det som saknades:
- Formler i rubrikerna. Q1, Q3 och P90 stod i löptext. `qp` skriver dem som \(Q_1\), \(Q_3\) och \(P_{90}\) i
  rubrikerna, och tolkningsuppgifterna har fått percentilens beteckning i rubriken, till exempel ”Den 80:e
  percentilen, \(P_{80}\), är en lönegräns”.
- ”Ungefär” stod i facit, ledtrådar och flervalsalternativ. Det blir ”cirka” överallt utom i uppgiftstexten, och
  svarsraden följer med alternativet. I 4.29 heter rubriken ”Varför svaret är en uppskattning”.
- Rader med \qquad och \Rightarrow delas så att varje rad har en räkning. ”alltså” och ”dessutom” är borta.
- I 4.113 stod olikheterna som ”2 < 4 < …” i löptext. Nu står de i matematikläge.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-kvartiler-a-2026-12-22.py [--skriv]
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


def u_4_02(g):
    return ny(g, ('#92:a percentilen lämnar 8 % ovanför', r'Den 92:a percentilen, \(P_{92}\), lämnar 8 % ovanför'))


def u_4_09(g):
    return ny(g, (r'#Jämför elevens resultat med \(P_{90}\)', r'Jämför Kevins resultat med \(P_{90}\)'),
              ('Eleven ligger över', 'Kevin ligger över'), ('Eleven ligger exakt', 'Kevin ligger exakt'),
              ('Eleven ligger under', 'Kevin ligger under'), ('Eleven måste', 'Kevin måste'),
              ('och eleven har mer', 'och Kevin har mer'),
              ledtrad='Jämför Kevins resultat med gränsvärdet vid den 90:e percentilen. Exakt placering kräver mer '
                      'information.')


def u_4_22(g):
    return ny(g, ('#Percentiltalet är andelen på eller under', r'Den 80:e percentilen, \(P_{80}\): 80 % ligger på eller under'))


def u_4_29(g):
    return ny(g, ('#75:e percentilen lämnar cirka en fjärdedel över', r'\(P_{75}\) lämnar cirka en fjärdedel över'),
              ('#Varför svaret bara är ungefärligt', 'Varför svaret är en uppskattning'),
              ('Percentiler definieras dessutom lite olika', 'Percentiler definieras också lite olika'))


def u_4_33(g):
    return ny(g)


def u_4_40(g):
    return ny(g, ('#Andelen över poänggränsen', r'Andelen över poänggränsen: \(\dfrac{40}{250}\)'))


def u_4_48(g):
    return ny(g)


def u_4_59(g):
    return ny(g, (r'#\(Q_1\) = 4 och \(Q_3\) = 16 kräver par med rätt summa', r'\(Q_1=4\) och \(Q_3=16\) kräver par med rätt summa'),
              ('olika medelvärden, alltså bestämmer lådagrammet inte medelvärdet', 'olika medelvärden, så lådagrammet bestämmer inte medelvärdet'))


def u_4_63(g):
    return ny(g)


def u_4_71(g):
    return ny(g)


def u_4_78(g):
    return ny(g, ('#Den 80:e percentilen är en lönegräns', r'Den 80:e percentilen, \(P_{80}\), är en lönegräns'))


def u_4_92(g):
    return ny(g, ('#87:e percentilen lämnar 13 % ovanför', r'Den 87:e percentilen, \(P_{87}\), lämnar 13 % ovanför'))


def u_4_98(g):
    return ny(g)


def u_4_113(g):
    return ny(g, ('#Åtta värden: varje mått bestäms av ett par', r'Åtta värden: \(Q_1\), medianen och \(Q_3\) bestäms av var sitt par'),
              ('<p>2 < 4 < 6 < 8 < 10 < 13 < 15 < 20, och minsta värdet är 2 och största 20.</p>',
               mt(r'2\lt4\lt6\lt8\lt10') + mt(r'10\lt13\lt15\lt20') + p('Minsta värdet är 2 och största är 20.')))


def u_4_120(g):
    return ny(g, ('#Den 75:e percentilen är en gräns för tre fjärdedelar', r'Den 75:e percentilen, \(P_{75}\), är en gräns för tre fjärdedelar'))


def u_4_163(g):
    return ny(g, ('#Omvandlingen behåller ordningen', r'Omvandlingen \(1{,}5\cdot\text{poäng}-10\) behåller ordningen'))


def u_4_164(g):
    return ny(g)


def u_4_171(g):
    return ny(g, ('#8:e percentilen har 8 % av tiderna under sig', r'Den 8:e percentilen, \(P_{8}\), har 8 % av tiderna under sig'))


def u_4_183(g):
    return ny(g, ('#Andelen med högre resultat än Sara', r'Andelen med högre resultat än Sara: \(\dfrac{32}{320}\)'))


def u_4_193(g):
    return ny(g, ('#Percentilen jämför Elsas tid med klubbens tider', r'Den 25:e percentilen, \(P_{25}\), jämför Elsas tid med klubbens tider'))


def u_4_202(g):
    return ny(g)


def u_4_207(g):
    return ny(g, ('#Percentilen jämför med alla skrivandes resultat', r'Den 90:e percentilen, \(P_{90}\), jämför med alla skrivandes resultat'))


def u_4_208(g):
    return ny(g, ('#Kvartilavståndet är skillnaden mellan kvartilerna', r'Kvartilavståndet: \(Q_3-Q_1\)'))


def u_4_233(g):
    return ny(g, ('#Percentiltalet anger andelen på eller under', r'Den 75:e percentilen, \(P_{75}\), anger andelen på eller under'))


def u_4_234(g):
    return ny(g)


def u_4_281(g):
    return ny(g, ('#Samma tillägg k på båda percentilerna', r'Samma tillägg \(k\) på båda percentilerna'),
              ('#Lös ekvationen för tillägget k', r'Lös ekvationen för tillägget \(k\)'))


def u_4_293(g):
    return ny(g, (r'#x mellan 5 och 8 påverkar \(Q_1\)', r'\(x\) mellan 5 och 8 påverkar \(Q_1\)'),
              (r'#x mellan 12 och 15 påverkar \(Q_3\)', r'\(x\) mellan 12 och 15 påverkar \(Q_3\)'),
              (r'\(Q_1=6{,}5\), alltså 11.', r'\(Q_1=6{,}5\), så kvartilavståndet är 11.'))


def u_4_315(g):
    return ny(g, ('#Börja vid 75 % på den lodräta axeln', r'\(P_{75}\): börja vid 75 % på den lodräta axeln'))


def u_4_352(g):
    return ny(g)


def u_4_353(g):
    return ny(g)


def u_4_354(g):
    return ny(g)


def u_4_355(g):
    return ny(g, ('#Andelen mellan medianen och 18 minuter', r'Andelen mellan medianen och 18 minuter: \(\dfrac{60}{240}\)'))


def u_4_358(g):
    return ny(g)


def u_4_363(g):
    return ny(g, ('#Vad kvartilerna säger', r'Vad medianen och \(Q_3\) säger'), ('#Vad de inte säger', 'Vad kvartilerna inte säger'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
