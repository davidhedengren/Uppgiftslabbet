r"""Ma4 (BANKMATO2): svarsrad i facit som saknar den (2026-12-18).

FACITMALL kräver en svarsrad (<p class="facit-svar"><strong>Svar:</strong> …</p>) sist i varje facit och en per del.
1177 facit och 1278 deluppgifter i spelläget saknade den i Ma4. Arbetet görs kapitel för kapitel. Skriptet kan köras
om: varje steg hoppar över det som redan är gjort, så SVAR och SPEL kan fyllas på för nästa kapitel.

Steg:
- Rättelser (ERSATT) och nya facit (FACIT) för enskilda kort.
- Fem facit med felaktiga delmärken byggs om (OMDELA).
- Steglistor utanför sin facit-del flyttas in i delen (svarsrader.bygg_om).
- Svarsrader utan ledet ”Svar:” får standardformen, och ”Svar:” i ett vanligt stycke får klassen facit-svar.
- Handskrivna svar (SVAR), och svar till deluppgifterna i spelläget (SPEL eller motsvarande del i huvudfacit).

  python -X utf8 tools/mato2-svarsrader-2026-12-18.py [--skriv] [--visa]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402
from svarsrader import (alla_li, bygg, bygg_om, delsvar, lagg_till, normalisera, packa_upp, slut_div, svar_ur_steg, svarsrad)  # noqa: E402

SVAR = {
    # kapitel 1: trigonometri
    '1.04': r'\(A=\left(\frac{\sqrt3}{2},\frac12\right)\), \(B=\left(-\frac12,\frac{\sqrt3}{2}\right)\) och \(C=\left(-\frac{\sqrt2}{2},-\frac{\sqrt2}{2}\right)\).',
    '1.445': r'\(\cos(180^\circ-v)=-\cos v\) och \(\sin(180^\circ-v)=\sin v\), så punkterna har samma \(y\)-koordinat och motsatta \(x\)-koordinater.',
    '1.28': r'\(\frac{1-\cos2x}{\sin2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.42': r'\(\frac{1-\cos 2x}{\sin 2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.50': r'Likheten gäller där \(1+\cos x\ne0\) och \(\sin x\ne0\), alltså för \(x\ne 180^\circ n\). För de övriga \(x\) är något av leden odefinierat.',
    '1.87': r'\(\frac{1-\cos 2x}{\sin 2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.120': r'\(\frac{\sin2x}{2\cos x}=\frac{2\sin x\cos x}{2\cos x}=\sin x\) när \(\cos x\ne0\).',
    '1.123': r'\(\frac{\sin x+\tan x}{1+\cos x}=\frac{\sin x(1+\cos x)}{\cos x(1+\cos x)}=\tan x\).',
    '1.510': r'\(\frac{1-\cos2x}{\sin2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.209': r'Alva har inte tagit med att \(\cos x\ne0\). Förenklingen gäller för alla \(x\) utom \(x=90^\circ+180^\circ k\).',
    '1.210': r'Division av \(\sin^2x+\cos^2x=1\) med \(\cos^2x\) ger \(\tan^2x+1=\frac{1}{\cos^2x}\).',
    '1.213': r'\(\frac{\sin2x}{1+\cos2x}=\frac{2\sin x\cos x}{2\cos^2x}=\tan x\).',
    '1.217': r'Termerna \(\cos x\sin y\) tar ut varandra, så summan är \(2\sin x\cos y\).',
    '1.218': r'Termerna \(\cos x\cos y\) tar ut varandra, så skillnaden är \(2\sin x\sin y\).',
    '1.251': r'Uttrycket är inte definierat för \(x=90^\circ+180^\circ k\), eftersom nämnaren \(\cos x\) då är 0.',
    '1.256': r'\(\sin(x+y)+\sin(x-y)=2\sin x\cos y\), och division med 2 ger identiteten.',
    '1.257': r'Termerna \(\sin x\sin y\) tar ut varandra, så summan är \(2\cos x\cos y\).',
    '1.274': r'\(\cos^4x-\sin^4x=(\cos^2x-\sin^2x)\cdot1=\cos2x\).',
    '1.282': r'\(\sin^2x\cos^2y-\cos^2x\sin^2y=\sin^2x-\sin^2y\).',
    '1.293': r'Elias har fel tecken. Rätt formel är \(\sin^2x=\frac{1-\cos2x}{2}\).',
    '1.536': r'Båda leden är definierade för alla \(x\) utom \(x=90^\circ+180^\circ k\), där \(\cos x=0\).',
    '1.542': r'Maja har fel. Likheten gäller för \(x\ne180^\circ k\), där \(\sin x\ne0\).',
    '1.24': r'0 lösningar om \(a\gt\frac{17}{8}\) eller \(a\lt-1\), 2 om \(a=\frac{17}{8}\), 4 om \(1\lt a\lt\frac{17}{8}\), 3 om \(a=1\), 2 om \(-1\lt a\lt1\) och 1 om \(a=-1\).',
    '1.32': r'\(-2\lt a\lt2\).',
    '1.89': r'0 lösningar om \(|B|\lt1\), 2 om \(|B|=1\) och 4 om \(|B|\gt1\).',
    '1.546': r'\(a=-1\) eller \(a=1\).',
    '1.94': r'0 lösningar om \(|B|\lt5\), 2 om \(|B|=5\) och 4 om \(|B|\gt5\).',
    '1.208': r'0 lösningar om \(|a|\lt1\), 1 om \(|a|=1\) och 2 om \(|a|\gt1\).',
    '1.278': r'\(a=-1\) eller \(a=1\).',
    '1.548': r'\(a=-1\) eller \(a=1\).',
    '1.687': r'\(\theta=45^\circ\).',
    '1.688': r'\(x=45^\circ\) eller \(x=225^\circ\).',
    '1.689': r'\(\cos v=0{,}8\).',
    '1.690': r'\(\sin2v=0{,}96\).',
    '1.691': r'4 lösningar.',
    '1.692': r'4 sekunder per varv.',
}

SPEL = {
}

# Rättelser i facit: (id, gammal text, ny text). Hoppas över om de redan är gjorda.
ERSATT = [
    # 1.699: svarsraden var tom och svaret stod som steg efter den
    ('1.699', r'</li></ol><p class="facit-svar"><strong>Svar:</strong></p><ol class="facit-steglista" role="list"><li><p>\[\boxed{x=30^\circ+360^\circ n\quad\text{eller}\quad x=150^\circ+360^\circ n},\]</p></li><li><p>där \(n\) är ett heltal.</p></li></ol></div>',
     r'</li><li><p>Alla lösningar är därför</p></li><li><p>\[x=30^\circ+n\cdot360^\circ\quad\text{eller}\quad x=150^\circ+n\cdot360^\circ,\]</p></li><li><p>där \(n\) är ett heltal.</p></li></ol><p class="facit-svar"><strong>Svar:</strong> \(x=30^\circ+n\cdot360^\circ\) eller \(x=150^\circ+n\cdot360^\circ\), där \(n\) är ett heltal.</p></div>'),
    # 4.05: rötterna mitt i en mening var märkta som svarsrad och bröt meningen
    ('4.05', r'<li><p>Därför måste även</p></li></ol></div></div><p class="facit-svar"><strong>\(1-i\) och \(-2i\)</strong></p><ol class="facit-steglista" role="list"><li><p>vara rötter.</p></li></ol>',
     r'<li><p>Därför måste även \(1-i\) och \(-2i\) vara rötter.</p></li></ol></div></div>'),
    ('4.310', r'<p class="facit-svar">Svaret är <strong>\(2(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3})\)</strong>.</p>',
     r'<p class="facit-svar"><strong>Svar:</strong> \(2\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)\).</p>'),
    ('4.624', r'<strong>Svar: tecken: positiv, integralvärde: \(0{,}692\)</strong>',
     r'<strong>Svar:</strong> Integralen är positiv och har värdet \(0{,}692\).'),
    ('4.626', r'<strong>Svar: tecken: positiv, integralvärde: \(0{,}461\)</strong>',
     r'<strong>Svar:</strong> Integralen är positiv och har värdet \(0{,}461\).'),
]

# Facit som ersätts helt. 1.510 bestod bara av allmänna meningar utan någon omskrivning.
FACIT = {
    '1.510': (
        '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
        r'<li><p>Använd \(1-\cos2x=2\sin^2x\) och \(\sin2x=2\sin x\cos x\):</p></li>'
        r'<li><p>\[\frac{1-\cos2x}{\sin2x}=\frac{2\sin^2x}{2\sin x\cos x}=\frac{\sin x}{\cos x}=\tan x.\]</p></li>'
        r'<li><p>Förkortningen med \(2\sin x\) är tillåten där båda leden är definierade, eftersom \(\sin x\ne0\) där.</p></li>'
        '</ol></div>'),
}


# Facit med delar där bara några delar har en svarsrad: svar för de övriga (index från 0).
DELSVAR = {
    '1.76': {1: r'4 h.', 2: r'\(2\le t\le4\) och \(12\le t\le14\).'},
    '3.120': {0: r'Volymen ökar för \(0\le t\lt1\) och \(5\lt t\le6\) och minskar för \(1\lt t\lt5\).',
              2: r'Volymen minskar totalt med 6 m³.'},
    '4.05': {0: r'\(1-i\) och \(-2i\). Ett polynom med reella koefficienter har icke-reella rötter i konjugerade par.'},
}


def delsvar_i(k):
    for uid, svar in DELSVAR.items():
        q = k.kopia(uid)
        s = q['s']
        starter = [m.start() for m in re.finditer(r'<div class="facit-arbete">', s) if s[:m.start()].endswith('</span>')]
        for i in sorted(svar, reverse=True):
            slut = slut_div(s, starter[i])
            if 'class="facit-svar"' in s[starter[i]:slut]:
                continue
            s = s[:slut] + svarsrad(svar[i]) + s[slut:]
        q['s'] = s
        k.byt(q)


def omdela(q):
    """Sju facit där delarna kommit fel, t.ex. ”För b) löser vi” som blivit en egen del. Delarna byggs om."""
    li = alla_li(q['s'])
    uid = q['id']
    if uid == '1.11':
        assert len(li) == 14
        return bygg([('a)', li[0:8], r'\(h(t)=8+6\sin\left(\frac{\pi t}{6}\right)\).'),
                     ('b)', ['<li><p>Lös olikheten</p></li>'] + li[10:14], 'Under 4 sekunder av varje varv.')])
    if uid == '1.294':
        assert len(li) == 7
        sista = li[6].replace(r'\(\pi t/20=\pi/6\Rightarrow t=\)<strong>\(10/3\) s ≈ 3,33 s</strong>',
                              r'\(\pi t/20=\pi/6\Rightarrow t=10/3\approx3{,}33\) s')
        assert sista != li[6]
        return bygg([('a)', li[0:4], r'\(h(t)=25+20\sin\left(\frac{\pi t}{20}\right)\).'),
                     ('b)', li[4:6] + [sista], r'\(t=\frac{10}{3}\approx3{,}33\) s.')])
    if uid == '2.106':
        assert len(li) == 5
        return bygg([('a)', li[0:3], r'\(f\) är växande för \(-2\lt x\lt1\) och \(x\gt4\).'),
                     ('b)', [r"<li><p>Samma teckenstudie visar var \(f'(x)\lt0\).</p></li>"],
                      r'\(f\) är avtagande för \(x\lt-2\) och \(1\lt x\lt4\).'),
                     ('c)', [re.sub(r'</?strong>', '', x) for x in li[3:5]],
                      r'Minimipunkter vid \(x=-2\) och \(x=4\) och en maximipunkt vid \(x=1\).')])
    if uid == '2.240':
        assert len(li) == 4
        rena = [re.sub(r'</?strong>', '', x) for x in li]
        return bygg([('a)', rena[0:1], r'\(x\lt-1\) och \(x\gt2\).'),
                     ('b)', rena[1:2], r'\(x=-1\) och \(x=2\).'),
                     ('c)', rena[2:4], r'Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=2\).')])
    if uid == '4.195':
        assert len(li) == 4
        return bygg([('a)', [r'<li><p>Realdelarna och imaginärdelarna ger direkt \(a=5\) och \(b=-2\).</p></li>'],
                      r'\(a=5\) och \(b=-2\).'),
                     ('b)', [r'<li><p>\(2a=8\) och \(b-1=3\).</p></li>'], r'\(a=4\) och \(b=4\).'),
                     ('c)', [r'<li><p>\((a+2)+(b-1)i=7+4i\) ger \(a+2=7\) och \(b-1=4\).</p></li>'],
                      r'\(a=5\) och \(b=5\).'),
                     ('d)', li[2:3] + [li[3].replace(r'\(\boxed{a=3,b=2}\)', r'\(a=3\) och \(b=2\)')],
                      r'\(a=3\) och \(b=2\).')], fore=li[0:1])
    if uid == '4.137':
        assert len(li) == 4
        return bygg([('a)', li[0:1], r'\(\overline z=2+3i\).'),
                     ('b)', li[1:2], r'\(|z|=\sqrt{13}\).'),
                     ('c)', li[2:4], r'\(z\) och \(\overline z\) är speglingar av varandra i reella axeln, och speglingen ändrar inte avståndet till origo.')])
    if uid == '4.129':
        assert len(li) == 5
        return bygg([('a)', li[0:2], r'\(p(2)=0\), så \(x-2\) är en faktor.'),
                     ('b)', li[2:5], r'\(p(x)=(x-3)(x-2)(x+2)\).'),
                     ('c)', [r'<li><p>Enligt nollproduktmetoden är rötterna nollställena till faktorerna i b).</p></li>'],
                      r'\(x=-2\), \(x=2\) eller \(x=3\).')])
    raise KeyError(uid)


OMDELA = ['1.11', '1.294', '2.106', '2.240', '4.195', '4.137', '4.129']


def marken_ok(s):
    m = re.findall(r'<span class="facit-mark">([^<]*)</span>', s)
    return m == [chr(97 + i) + ')' for i in range(len(m))]


def rattelser(k):
    for uid, gammal, ny in ERSATT:
        q = k.kopia(uid)
        if gammal not in q['s']:
            GJORDA.append(uid)  # redan rättad vid en tidigare körning
            continue
        assert q['s'].count(gammal) == 1, (uid, gammal)
        q['s'] = q['s'].replace(gammal, ny)
        k.byt(q)
    for uid, html in FACIT.items():
        q = k.kopia(uid)
        if q['s'] != html and 'class="facit-svar"' not in q['s']:
            q['s'] = html
            k.byt(q)
    for uid in OMDELA:
        q = k.kopia(uid)
        if marken_ok(q['s']) and 'class="facit-svar"' in q['s'] and '<strong>Svar:</strong>' in q['s']:
            continue
        q['s'] = omdela(q)
        k.byt(q)


def form(s):
    """Svarsraden i standardform: ”Svar:” i ett vanligt stycke eller sist i ett steg blir en svarsrad."""
    s = s.replace('<p><strong>Svar:', '<p class="facit-svar"><strong>Svar:')
    s = s.replace('<p>Svar: ', '<p class="facit-svar"><strong>Svar:</strong> ')
    return normalisera(svar_ur_steg(s))


def struktur(k):
    for q0 in k.bank:
        q = k.kopia(q0['id'])
        s = q.get('s') or ''
        if 'class="facit-del"' in s:
            ny = bygg_om(packa_upp(s))
            if ny != s:
                q['s'] = ny
        if q.get('s'):
            q['s'] = form(q['s'])
        for e in q.get('spelDelar') or []:
            if e.get('s'):
                e['s'] = form(e['s'])
        k.byt(q)


SAKNAS, HARLEDDA, GJORDA = [], [], []


def svar(k):
    for uid, text in SVAR.items():
        q = k.kopia(uid)
        if 'class="facit-svar"' in q['s']:
            continue
        try:
            q['s'] = lagg_till(q['s'], text)
        except AssertionError as e:
            raise AssertionError((uid, e))
        k.byt(q)
    for q0 in k.bank:
        if not q0.get('spelDelar'):
            continue
        q = k.kopia(q0['id'])
        harled = None
        for i, e in enumerate(q['spelDelar']):
            d = e.get('s') or ''
            if not d or 'class="facit-svar"' in d:
                continue
            nyckel = q['id'] + '#' + str(i)
            if nyckel in SPEL:
                text = SPEL[nyckel]
            else:
                if harled is None:
                    harled = delsvar(q['s'], len(q['spelDelar'])) or []
                if not harled:
                    SAKNAS.append(nyckel)
                    continue
                text = harled[i]
                HARLEDDA.append((nyckel, text))
            assert d.startswith('<div class="facit-v2') and d.endswith('</div>'), nyckel
            e['s'] = d[:-len('</div>')] + svarsrad(text) + '</div>'
        k.byt(q)


def main():
    k = Strangbyte('mato2')
    rattelser(k)
    struktur(k)
    delsvar_i(k)
    svar(k)
    if '--visa' in sys.argv:
        for nyckel, text in HARLEDDA:
            print('H', nyckel, text)
        print('saknas', len(SAKNAS), ' '.join(SAKNAS[:40]))
    k.spara('--skriv' in sys.argv)


main()
