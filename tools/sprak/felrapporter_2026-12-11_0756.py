r"""Felrapporter från Kunskapsgymmet 2026-12-11 07:56.

- Ma4 4.205 a (och samma sak i 32 andra polära svar): läraren skrev rätt svar på Eulers form men fick fel, eftersom
  svaret rättades som ett vanligt uttryck och facit stod på formen r(cos v + i sin v). Kunskapsgymmet har redan
  formaten `polar` och `polar_0_2pi` (polartSvarRatt), som godtar både r(cos v + i sin v) och re^{iv} med samma värde
  men underkänner rektangulär form. Alla polära svar i Ma4 som rättades som `uttryck` får nu `polar`, och de frågor
  som kräver 0 ≤ v < 2π får `polar_0_2pi`. Undantag: 4.206 tränar att flytta argumentet till −π < v ≤ π, och där
  skulle `polar` godta den oförändrade frågan, så kortet står kvar; 4.03 har det allmänna svaret z_k = 2e^{ikπ/3}.
- Ma4 4.107 c: frågan ”Kontrollera att |z||1/z| = 1” innehöll svaret. Nu: ”Bestäm |1/z| och kontrollera att …”,
  svar 1/2, och facit visar absolutbeloppen med formeln.
- Ma2 1.1435, 1.1467 (och 1.1277, 1.1437, 1.1479): rätt svar underkändes, eftersom rättningen av faktoriserade svar
  bara klarade variabeln x. Felet rättas i Kunskapsgymmets index.html (faktoriseratSvarRatt räknar graden i varje
  variabel). 1.1435, 1.1467 och 1.1479 gäller största gemensamma faktor och får formatet `största_faktor`, så att
  till exempel b(10a − 15) inte godtas.
- Ma2 1.1436: eleven skrev (7 + x)(7 − x) = 49 − x², som inte är x² − 49. Facit är rätt; inte ändrad.
- Ma2 3.2146: facit gick direkt från AD:DB = 2:3 till AD:AB = 2:5. Mellansteget skrivs nu ut.
- Ma1 2.600: facit och figur stämmer (y = 0,5 · 5² = 12,5). Rubriken får formeln och en kontroll i grafen.

  python tools/sprak/felrapporter_2026-12-11_0756.py
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from sprakverktyg import Bank  # noqa: E402


def falt(B, id_, nyckel, ny):
    """Byt ett fälts JSON-värde på objektets översta nivå."""
    txt = B.byte.get(id_, B.text(id_))
    traffar = [m for m in re.finditer('(?:' + re.escape(json.dumps(nyckel)) + '|' + re.escape(json.dumps(nyckel, ensure_ascii=False)) + r')\s*:\s*', txt)]
    assert len(traffar) == 1, (id_, nyckel, len(traffar))
    m = traffar[0]
    _, slut = json.JSONDecoder().raw_decode(txt, m.end())
    if '\n' in txt[m.end():slut]:  # behåll indraget format
        ind = txt[txt.rindex('\n', 0, m.start()) + 1:m.start()]
        ut = json.dumps(ny, ensure_ascii=False, indent=2).replace('\n', '\n' + ind)
    else:
        ut = json.dumps(ny, ensure_ascii=False)
    txt = txt[:m.end()] + ut + txt[slut:]
    json.loads(txt)
    B.byte[id_] = txt


def li(r, *d):
    return f'<li><p class="facit-rubrik">{r}</p>{"".join(d)}</li>'


def mt(x):
    return f'<div class="facit-matte">\\[{x}\\]</div>'


# ------------------------------------------------------------------ Ma4: polära svar
B = Bank('mato2')
POLAR = {'4.51': [1], '4.200': [0, 1, 2], '4.201': [0, 1, 2], '4.204': [0, 1, 2, 3], '4.205': [0, 1],
         '4.208': [0, 1, 2], '4.296': [0, 1, 2, 3], '4.430': [0]}
INTERVALL = {'4.87': [0, 1, 2, 3], '4.105': [0], '4.114': [0, 1, 2], '4.301': [0, 1, 2, 3]}
for tabell, fmt in ((POLAR, 'polar'), (INTERVALL, 'polar_0_2pi')):
    for id_, index in tabell.items():
        q = B.obj(id_)
        f = q['svarFormat']
        if isinstance(f, str):
            assert index == [0] and f == 'uttryck', id_
            ny = fmt
        else:
            ny = list(f)
            for i in index:
                assert ny[i] == 'uttryck', (id_, i, ny[i])
                ny[i] = fmt
        falt(B, id_, 'svarFormat', ny)
for id_ in INTERVALL:
    assert re.search(r'0\\le v&lt;2\\pi', B.obj(id_)['t']), id_

# ------------------------------------------------------------------ Ma4 4.107 c
q = B.obj('4.107')
assert q['rättSvar'] == ['16-16\\sqrt3 i', None, 1]
gc = r'c) Kontrollera att absolutbeloppen uppfyller \(|z|\,|1/z|=1\).'
nc = r'c) Bestäm \(|1/z|\) och kontrollera att \(|z|\,|1/z|=1\).'
assert q['t'].count(gc) == 1
gfraga = q['spelDelar'][2]['fraga']
nfraga = '<p>' + nc[3:] + '</p>'
gdel = ('<div class="facit-del"><span class="facit-mark">c)</span><div class="facit-arbete"><ol class="facit-steglista" role="list">'
        '<li><div class="facit-matte">\\[|z|=2\\],</div></li><li><p>\\(|1/z|=1/2\\), produkten är \\(\\boxed{1}\\).</p></li></ol></div></div>')
assert q['s'].count(gdel) == 1
steg_c = ('<ol class="facit-steglista" role="list">'
          + li(r'Absolutbelopp: \(|a+bi|=\sqrt{a^2+b^2}\)', mt(r'|z|=\sqrt{1^2+\left(\sqrt3\right)^2}=\sqrt4=2'))
          + li(r'Använd \(1/z=\dfrac14-\dfrac{\sqrt3}{4}i\) från b)',
               mt(r'\left|\frac1z\right|=\sqrt{\frac{1}{16}+\frac{3}{16}}=\sqrt{\frac14}=\frac12'))
          + li('Kontroll', mt(r'|z|\cdot\left|\frac1z\right|=2\cdot\frac12=1'))
          + '</ol><p class="facit-svar"><strong>Svar:</strong> \\(|1/z|=\\dfrac12\\)</p>')
ndel = '<div class="facit-del"><span class="facit-mark">c)</span><div class="facit-arbete">' + steg_c + '</div></div>'
gdels = q['spelDelar'][2]['s']
gdel_spel = ('<div class="spel-en-del"><ol class="facit-steglista" role="list"><li><div class="facit-matte">\\[|z|=2\\],</div></li>'
             '<li><p>\\(|1/z|=1/2\\), produkten är \\(\\boxed{1}\\).</p></li></ol></div>')
assert gdels.count(gdel_spel) == 1
# Delkortet c visar inte b), så där räknas 1/z ut i ett eget steg.
steg_c_spel = ('<ol class="facit-steglista" role="list">'
               + li(r'Absolutbelopp: \(|a+bi|=\sqrt{a^2+b^2}\)', mt(r'|z|=\sqrt{1^2+\left(\sqrt3\right)^2}=\sqrt4=2'))
               + li(r'Förläng med konjugatet: \(\dfrac1z=\dfrac{\bar z}{z\bar z}\)',
                    mt(r'\frac{1}{1+i\sqrt3}=\frac{1-i\sqrt3}{1+3}=\frac14-\frac{\sqrt3}{4}i'))
               + li(r'Absolutbelopp: \(|a+bi|=\sqrt{a^2+b^2}\)',
                    mt(r'\left|\frac1z\right|=\sqrt{\frac{1}{16}+\frac{3}{16}}=\frac12'))
               + li('Kontroll', mt(r'|z|\cdot\left|\frac1z\right|=2\cdot\frac12=1'))
               + '</ol><p class="facit-svar"><strong>Svar:</strong> \\(|1/z|=\\dfrac12\\)</p>')
B.ersatt('4.107', [(q['t'], q['t'].replace(gc, nc), 't'), (q['s'], q['s'].replace(gdel, ndel), 's'),
                   (gfraga, nfraga, 'fraga'), (gdels, gdels.replace(gdel_spel, '<div class="spel-en-del">' + steg_c_spel + '</div>'), 's')])
falt(B, '4.107', 'rättSvar', ['16-16\\sqrt3 i', None, 0.5])
print('mato2', B.spara(), B.dubbletter)

# ------------------------------------------------------------------ Ma2
B = Bank('ma2')
for id_, facit in (('1.1435', '3a(3a+2)'), ('1.1467', '5b(2a-3)'), ('1.1479', 'xy(x-y)')):
    q = B.obj(id_)
    assert q['svarFormat'] == 'faktoriserat' and q['rättSvar'] == facit, id_
    falt(B, id_, 'svarFormat', 'största_faktor')

q = B.obj('3.2146')
s = q['s']
g1 = (r'<li><p class="facit-rubrik">Längdskala</p><p>\(AD:AB=2:5\), så den lilla triangeln \(ADE\) har längdskalan '
      r'\(\tfrac25\).</p></li>')
g2 = r'<li><p class="facit-rubrik">Topptriangelsatsen</p>'
assert s.count(g1) == 1 and s.count(g2) == 1
n1 = (li(r'Hela sidan: \(AB=AD+DB\)',
         r'<p>\(AD:DB=2:3\) betyder att \(AD\) är 2 delar och \(DB\) är 3 delar. Hela \(AB\) är då \(2+3=5\) delar.</p>',
         mt(r'AD:AB=2:5'))
      + li('Längdskala', r'<p>Den lilla triangeln \(ADE\) och den stora triangeln \(ABC\) har längdskalan \(\tfrac25\).</p>'))
n2 = r'<li><p class="facit-rubrik">Topptriangelsatsen: \(\dfrac{DE}{BC}=\dfrac{AD}{AB}\)</p>'
B.ersatt('3.2146', [(s, s.replace(g1, n1).replace(g2, n2), 's')])
print('ma2', B.spara(), B.dubbletter)

# ------------------------------------------------------------------ Ma1 2.600
B = Bank('ma1')
q = B.obj('2.600')
s = q['s']
g = '<p class="facit-rubrik">Sätt in x-värdet i funktionsuttrycket</p>'
assert s.count(g) == 1 and q['rättSvar'] == 12.5
s2 = s.replace(g, r'<p class="facit-rubrik">Sätt in \(x=5\) i \(y=0{,}5x^2\)</p>')
gs = '<p class="facit-svar">'
assert s2.count(gs) == 1
s2 = s2.replace('</ol>' + gs, li('Kontroll i grafen', '<p>Vid \\(x=5\\) ligger kurvan strax ovanför 12 på y-axeln, mellan 12 och 14.</p>')
                + '</ol>' + gs) if s2.count('</ol>' + gs) == 1 else None
assert s2
B.ersatt('2.600', [(s, s2, 's')])
print('ma1', B.spara(), B.dubbletter)
