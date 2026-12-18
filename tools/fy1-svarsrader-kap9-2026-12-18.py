"""Fy1 kapitel 9: svar i alla facit, och facit i mallens form (kvalitetslyftet fas 5, 2026-12-18).

    python -X utf8 tools/fy1-svarsrader-kap9-2026-12-18.py [--skriv] [--visa id …]

Svaren till huvudfaciten står i fy1-svar-kap9-2026-12-18.txt. De jämförs med kortets rättSvar. Deluppgifterna får
sitt svar ur samma fil när facitet är detsamma, annars ur sitt eget rättSvar. Facit med rubrikerna a), b) … får
facit-del och steglista. Genererade tal som 0,00563000000002 och 36600000000 skrivs läsbart.
"""
import json
import os
import re
import sys
from decimal import Decimal

HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402
from svarsrader import OL, TAG, VOID, delsvar, svarsrad  # noqa: E402

SVAR = re.compile(r'class="facit-svar"')
TIO = r'(\d+(?:[ .,]\d+)*)·10\^(-?\d+)'


# ---------- svarstexter ----------
def nuklid(m):
    a, z, x = m.groups()
    return r'{}^{%s}_{%s}\mathrm{%s}' % (a, z, x)


def formel(t):
    """Textfilens enkla skrivsätt till HTML."""
    ut = []
    for i, bit in enumerate(t.split('$')):
        if i % 2:
            ut.append('\\(' + re.sub(r'\[(\d+),(\d+),(\w+)\]', nuklid, bit) + '\\)')
        else:
            bit = re.sub(TIO, lambda m: r'\(%s\cdot10^{%s}\)' % (m.group(1).replace(',', '{,}'), m.group(2)), bit)
            bit = re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', bit)
            ut.append(re.sub(r'(?<=\d) (?=(?:%|[kMGTµm]?(?:Bq|Gy|Sv|eV|J|W|Hz|m|g|s|u|K|C|h)\b|kg))', '\u00a0', bit))
    return ''.join(ut)


def las():
    ut = {}
    for rad in open(os.path.join(HÄR, 'fy1-svar-kap9-2026-12-18.txt'), encoding='utf-8'):
        rad = rad.strip()
        if rad and not rad.startswith('#'):
            uid, *sv = [x.strip() for x in rad.split(' | ')]
            assert uid not in ut and sv and all(x.endswith('.') for x in sv), rad
            ut[uid] = sv
    return ut


def talen(t):
    """Alla tal i en svarstext eller formel, med tiopotenser."""
    t = t.replace('{,}', ',').replace('\u00a0', ' ').replace(r'\,', '')
    t = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '', t)
    t = re.sub(r'\\c?dot\s*10\^\{?(-?\d+)\}?|·10\^(-?\d+)', lambda m: 'e' + (m.group(1) or m.group(2)), t)
    return [float(x.replace(',', '.')) for x in re.findall(r'(?<![\w,])-?\d+(?:,\d+)?(?:e-?\d+)?', t)]


SKALA = [1, 1e3, 1e6, 1e9, 1e12, 1e-3, 1e-6, 1e-9, 1e-12, 1e-2, 3600, 60, 1 / 60, 1 / 3600]


def stammer(text, ratt, tol=0.011):
    """Finns varje tal i rättSvar i texten? Prefix (k, M, G …) får skilja."""
    ratt = [x for x in (ratt if isinstance(ratt, list) else [ratt]) if isinstance(x, (int, float))]
    tal = talen(text) + [2.45e6] * ('2,45 miljoner' in text)
    ord_ = {'En ': 1, 'Tre ': 3, 'Ingen ': 0}
    tal += [v for o, v in ord_.items() if text.startswith(o)]
    return all(any(abs(y * s - x) <= tol * abs(x) + 1e-40 for y in tal for s in SKALA) for x in ratt)


# ---------- läsbara tal ----------
def tio(m):
    """36600000000 → 3,66·10^{10}."""
    siffror = m.group(0)
    e = len(siffror) - 1
    man = siffror.rstrip('0')
    return man[0] + ('{,}' + man[1:] if len(man) > 1 else '') + r'\cdot10^{%d}' % e


def brus(m):
    """Långa decimaler från en uträkning: flyttalsbrus bort, annars fyra gällande siffror."""
    v = float(m.group(0).replace('{,}', '.'))
    for n in range(2, 9):
        if abs(float('%.*g' % (n, v)) - v) < 1e-11 * abs(v):
            t = format(Decimal('%.*g' % (n, v)), 'f')
            if v < 0.01:  # massminskningar anges med sex decimaler
                t = t.ljust(8, '0')
            return t.replace('.', '{,}')
    return format(Decimal('%.4g' % v), 'f').replace('.', '{,}')


def avrundat(m):
    """f=0,333846153846 → f≈0,3338, men 0,00580600000001 → 0,005806 är bara brus."""
    ny = brus(re.match(r'.*', m.group(1)))
    exakt = abs(float(ny.replace('{,}', '.')) - float(m.group(1).replace('{,}', '.'))) < 1e-9
    return ('=' if exakt else r'\approx') + ny


def lasbart(s):
    def matte(m):
        x = m.group(0)
        x = re.sub(r'=(\d+\{,\}\d{9,})(?=\\\])', avrundat, x)
        x = re.sub(r'(?<![\d}])\d+\{,\}\d{9,}', brus, x)
        x = re.sub(r'(?<![\d}])[1-9]\d{0,7}0{4,}(?![\d{])', lambda t: tio(t) if len(t.group(0)) >= 8 else t.group(0), x)
        x = re.sub(r'/(\d+\{,\}\d+\\cdot10\^\{\d+\})(?=\\\])', r'/(\1)', x)
        return x
    s = re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)', matte, s, flags=re.S)
    return s


LED = re.compile(r'\\\[\s*(.+?)\s*(=|\\approx)\s*(.+?)\s*\\\]$', re.S)


def slå_ihop(rader):
    """”X=1235520” följt av ”X≈1240000 s” är samma tal två gånger. Bara raden med enhet behövs."""
    ut = []
    for r in rader:
        m = LED.fullmatch(r)
        f = LED.fullmatch(ut[-1]) if ut else None
        if m and f and m.group(1) == f.group(1) and m.group(2) == r'\approx' and f.group(2) == '=':
            ren = re.sub(r'\{,\}', ',', f.group(3))
            if re.fullmatch(r'\d+(?:,\d+)?(?:\\cdot10\^\{?-?\d+\}?)?', ren):
                a, b = talen(f.group(3)), talen(re.sub(r'\\mathrm.*', '', m.group(3)))
                if len(a) == len(b) == 1 and abs(a[0] - b[0]) < 0.01 * abs(a[0]):
                    tecken = '=' if abs(a[0] - b[0]) < 1e-9 * abs(a[0]) else r'\approx'
                    varde = m.group(3)
                    if tecken == '=':  # behåll hur talet var skrivet, till exempel 6,7·10^{-9}
                        varde = f.group(3) + varde[re.search(r'(?:\\ |\\,)?\\mathrm|$', varde).start():]
                    ut[-1] = r'\[%s%s%s\]' % (m.group(1), tecken, varde)
                    continue
        ut.append(r)
    return ut


# ---------- facitets struktur ----------
def stycken(s):
    """Innehållet som en lista: ('text'|'matte'|'raw'|'mark'|'grupp', html). Nästlade facit-v2 ger grupper."""
    ut, pos = [], 0

    def lost(t):
        for bit in re.split(r'(\\\[.*?\\\])', t, flags=re.S):
            if bit.strip():
                ut.append(('matte' if bit.startswith('\\[') else 'text', bit.strip()))
    while pos < len(s):
        m = TAG.search(s, pos)
        if not m:
            lost(s[pos:])
            break
        # inline-taggar hör till löptexten
        namn = m.group(2).lower()
        if namn not in ('p', 'div', 'ol', 'ul', 'table', 'span'):
            slut = re.compile(r'<(?:p|div|ol|ul|table|span)\b').search(s, m.start())
            e = slut.start() if slut else len(s)
            lost(s[pos:e])
            pos = e
            continue
        lost(s[pos:m.start()])
        if namn in VOID or m.group(3):
            pos = m.end()
            continue
        djup, e = 0, None
        for t in re.compile(r'<(/?)%s\b[^>]*>' % namn).finditer(s, m.start()):
            djup += -1 if t.group(1) else 1
            if djup == 0:
                e = t
                break
        assert e, s[m.start():m.start() + 80]
        inne = s[m.end():e.start()]
        opp = m.group(0)
        if namn == 'p':
            if re.fullmatch(r'\s*<strong>[a-h]\)</strong>\s*', inne):
                ut.append(('mark', re.search(r'[a-h]\)', inne).group(0)))
            elif re.match(r'\s*<(?:div class="facit-v2|table)', inne):
                ut.extend(stycken(inne))
            else:
                lost(inne)
        elif namn == 'div' and ('facit-v2' in opp or 'facit-forklaring' in opp):
            ut.append(('grupp', stycken(inne)))
        elif namn == 'div' and ('facit-stycke' in opp or 'facit-matte' in opp or 'facit-arbete' in opp):
            ut.extend(stycken(inne))
        elif namn == 'div' and 'facit-del' in opp:
            ut.extend(stycken(inne))
        elif namn == 'span' and 'facit-mark' in opp:
            ut.append(('mark', inne[0] + ')'))
        else:
            ut.append(('raw', s[m.start():e.end()]))
        pos = e.end()
    return ut


def steg(toks):
    """Steg i steglistan. Text inleder ett steg och formlerna efter hör till det. Varje uträkning är ett eget steg."""
    ut = []  # [[('text'|'matte', html)]]
    svans = []

    def ta(lista, ny_grupp):
        forsta = ny_grupp
        for typ, h in lista:
            if typ == 'grupp':
                ta(h, True)
                forsta = True
            elif typ == 'raw':
                svans.append(h)
            elif typ == 'text':
                # ”Svaret i fetstil” sist blir vanlig text; svarsraden säger samma sak
                h = re.sub(r'^<strong>(.*)</strong>$', r'\1', h, flags=re.S)
                ut.append([(typ, h)])
                forsta = False
            else:
                if not ut or (forsta and any(t == 'matte' for t, _ in ut[-1])):
                    ut.append([])
                ut[-1].append((typ, h))
                forsta = False
    ta(toks, True)
    li = ''
    for s in ut:
        rader, buf = [], []
        for typ, h in s:
            if typ == 'matte':
                buf.append(h)
            else:
                rader += slå_ihop(buf) + [h]
                buf = []
        rader += slå_ihop(buf)
        li += '<li>' + ''.join('<p>%s</p>' % r for r in rader) + '</li>'
    return (OL + li + '</ol>' if li else '') + ''.join(svans)


def facit(s, svar, del_av=False):
    """Facitet i mallens form med ett svar per del. svar är en lista."""
    m = re.match(r'<div class="facit-v2[^"]*">', s)
    assert m and s.endswith('</div>')
    if 'facit-steglista' in s:  # har redan mallens steg, bara svaret saknas
        assert len(svar) == 1 and 'facit-del"' not in s
        return s[:-len('</div>')] + svarsrad(svar[0]) + '</div>'
    s = re.sub(r'<p class="facit-svar">.*?</p>', '', lasbart(s), flags=re.S)
    toks = stycken(s[m.end():-len('</div>')])
    if any(t[0] == 'grupp' and t[1] and t[1][0][0] == 'mark' for t in toks):  # delarna låg i var sin grupp
        toks = [x for t in toks for x in (t[1] if t[0] == 'grupp' else [t])]
    if del_av:
        toks = [t for t in toks if t[0] != 'mark']
    marken = [i for i, t in enumerate(toks) if t[0] == 'mark']
    if not marken:
        assert len(svar) == 1, 'flera svar men inga delar'
        return '<div class="facit-v2 facit-stegvis">' + steg(toks) + svarsrad(svar[0]) + '</div>'
    assert [toks[i][1] for i in marken] == [chr(97 + i) + ')' for i in range(len(marken))], [toks[i][1] for i in marken]
    assert len(marken) == len(svar), (len(marken), len(svar))
    ut = '<div class="facit-v2 facit-stegvis">' + (steg(toks[:marken[0]]) if marken[0] else '')
    for n, i in enumerate(marken):
        slut = marken[n + 1] if n + 1 < len(marken) else len(toks)
        ut += '<div class="facit-del"><span class="facit-mark">%s)</span><div class="facit-arbete">%s%s</div></div>' % (
            chr(97 + n), steg(toks[i + 1:slut]), svarsrad(svar[n]))
    return ut + '</div>'


# ---------- deluppgifter ----------
def ren(s):
    s = re.sub(r'<p>\s*<strong>[a-h]\)</strong>\s*</p>|<span class="facit-mark">[^<]*</span>', '', s or '')
    return re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', s))


def bitar(s):
    """Facitets delar som ren text, för att se om en deluppgift har samma facit."""
    s = re.sub(r'<p class="facit-svar">.*?</p>', '', s or '', flags=re.S)
    d = re.split(r'<p><strong>[a-h]\)</strong></p>|<div class="facit-del">', s)
    return [ren(x) for x in d[1:]] or [ren(s)]


ENHET = {'min': 'minuter', 'h': 'timmar', 's⁻¹': 's⁻¹'}


def ur_formel(s, ratt, enhet):
    """Svaret ur den sista formelns värde, som det är avrundat där."""
    for f in reversed(re.findall(r'\\\[(.*?)\\\]', lasbart(s), re.S)):
        v = re.split(r'=|\\approx|\\Rightarrow', f)[-1]
        m = re.match(r'\s*(\d+(?:\{,\}\d+)?(?:\\cdot10\^\{?-?\d+\}?)?)', v)
        if m and abs(talen(m.group(1))[0] - ratt) <= 0.011 * abs(ratt):
            t = m.group(1)
            t = '\\(' + t + '\\)' if 'cdot' in t else t.replace('{,}', ',')
            if re.fullmatch(r'\d{5,}', t):
                t = '{:,}'.format(int(t)).replace(',', '\u00a0')
            elif re.fullmatch(r'\d{4}', t):
                t = t[0] + '\u00a0' + t[1:]
            return t + ('\u00a0' + ENHET.get(enhet, enhet) if enhet else '') + '.'
    return None


LANGA = [('=4{,}8463857792', r'\approx4{,}846'), ('=8{,}969600427', r'\approx8{,}970'),
         (r'\frac{4{,}8463857792', r'\frac{4{,}846'), ('(8{,}969600427', '(8{,}970')]  # 9.368 och 9.373
UTAN_MARKE = re.compile(r'<div class="facit-del"><div')
GAMMALT_SVAR = re.compile(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', re.S)
GAMLA_MARKEN = re.compile(r'<span class="facit-mark">[a-h]</span>')
DEL_E = '</div><p><strong>e)</strong></p><div class="facit-v2"><p>'
EFTER = {  # text som låg efter facitet i stället för i sin del
    '9.34': ('</div></div><p>e) Nej.', DEL_E + 'Nej.'),
    '9.63': ('</div></div><p>e) Skillnaderna', DEL_E + 'Skillnaderna'),
    'GY25-FY1-EM-01': ('<p>Ordningen blir</p></div></div><p class="facit-svar"><strong>radiovågor → synligt ljus → ultraviolett strålning → gammastrålning.</strong></p>',
                       '<p>Ordningen blir radiovågor → synligt ljus → ultraviolett strålning → gammastrålning.</p></div></div>'),
    '9.98': ('</div></div><p>Flygresan', '<p>Flygresan'),
}
AVLAST = {'9.28 a', '9.84 c', '9.98 b'}  # avrundade till det som går att läsa av, kontrollerade för hand
DELSVAR_HAND = {
    '9.84#2': 'Efter ungefär 16 dygn.',
    # satta för hand: deluppgiftens fråga skiljer sig från huvudfrågans
    '9.23#0': 'En positron och en neutrino.', '9.23#1': 'En heliumkärna.',
    '9.23#2': 'En elektron och en antineutrino.', '9.23#3': 'En foton.',
    '9.9#1': '3,12·10^10 klyvningar.',
    '9.16#1': 'Ungefär 4 270 mil.',
    '9.18#2': '1,25·10^9 kärnor.',
    '9.19#0': '1,08·10^22 atomer.',
    '9.19#1': '3,78·10^22 atomer.',
    '9.31#3': '1,112 MeV per nukleon.',
    '9.32#1': '8,77·10^-28 kg.',
    '9.35#1': '7,57 MeV per nukleon.',
    '9.42#2': '1,17 ton.',
    '9.66#2': '2,91·10^13 gånger.',
    '9.71#2': 'Ungefär 4,1 gånger.',
    '9.81#2': '0,526 GBq.',
    '9.85#1': '1,25·10^8 kärnor.',
    '9.110#2': '3,62·10^19 sönderfall.',
    '9.394#1': '5,33 MeV per nukleon.',
    '9.395#1': '7,87 MeV per nukleon.',
    '9.345#3': '8,85·10^6 Bq.',
    '9.385#1': '0,257 J.',
    '9.386#1': '4,96·10^-4 Sv.',
    '9.415#1': '7,0·10^5 m/s.',
    '9.416#1': '1,92·10^22 reaktioner.',
    '9.419#1': '1,06·10^-4 kg.',
    '9.420#1': '7,0·10^-14.',
}


def punkt(t):
    return t if t.endswith(('.', '!', '?')) else t + '.'


def main():
    k = Strangbyte('fy1')
    svar = las()
    visa = sys.argv[sys.argv.index('--visa') + 1:] if '--visa' in sys.argv else []
    fel, antal = [], {'huvudfacit': 0, 'del: samma facit': 0, 'del: formel': 0, 'del: alternativ': 0, 'del: hand': 0, 'del: ur huvudfacit': 0}
    for q0 in list(k.bank):
        uid = q0['id']
        if q0['kap'] != 9:
            continue
        q = k.kopia(uid)
        s0 = q.get('s') or ''
        sv = None
        if uid in svar:
            sv = [formel(x) for x in svar[uid]]
            if uid in EFTER and EFTER[uid][0] in s0:
                assert s0.count(EFTER[uid][0]) == 1, uid
                q['s'] = s0 = s0.replace(*EFTER[uid]) + ('' if uid.startswith('GY') else '</div></div>')
            if uid == '9.111':  # dotterkärnan är uran, inte bly
                assert s0.count('{Pb}') == 4 or 'facit-del' in s0, s0.count('{Pb}')
                q['s'] = s0 = s0.replace('{Pb}', '{\\mathrm U}')
            if not SVAR.search(s0) or GAMLA_MARKEN.search(s0):
                ratt = q.get('rättSvar')
                try:
                    q['s'] = facit(s0, sv)
                    antal['huvudfacit'] += 1
                except AssertionError as e:
                    fel.append((uid, 'struktur', str(e)[:200]))
                    continue
                if isinstance(ratt, list) and len(ratt) == len(sv):
                    for n, r in enumerate(ratt):
                        if not stammer(sv[n], r) and '%s %s' % (uid, 'abcdefgh'[n]) not in AVLAST:
                            fel.append((uid, 'abcdefgh'[n], sv[n], r, (q.get('svarEnhet') or [None] * 9)[n]))
                elif ratt is not None and not isinstance(ratt, str) and not stammer(' '.join(sv), ratt if not isinstance(ratt, list) else [y for x in ratt for y in (x if isinstance(x, list) else [x])]):
                    fel.append((uid, sv, ratt, q.get('svarEnhet')))
        elif not SVAR.search(s0):
            fel.append((uid, 'saknar svar i filen'))
        elif UTAN_MARKE.search(s0):  # facit-del utan märke är bara ett steg
            q['s'] = facit(s0, GAMMALT_SVAR.findall(s0))
            antal['huvudfacit'] += 1
        for gammal, ny in LANGA:
            q['s'] = (q.get('s') or '').replace(gammal, ny)
            for d in q.get('spelDelar') or []:
                d['s'] = (d.get('s') or '').replace(gammal, ny)
        sd = q.get('spelDelar') or []
        delbit = bitar(s0)
        ur_huvud = delsvar(q['s'], len(sd)) if sd and q.get('s') else None
        for i, d in enumerate(sd):
            if d.get('s') and SVAR.search(d['s']) and GAMLA_MARKEN.search(d['s']):
                d['s'] = facit(d['s'], GAMMALT_SVAR.findall(d['s']), True)
            if not d.get('s') or SVAR.search(d['s']):
                continue
            nyckel, t, kalla = '%s#%d' % (uid, i), None, None
            r, e = d.get('rättSvar'), d.get('svarEnhet')
            if nyckel in DELSVAR_HAND:
                t, kalla = formel(DELSVAR_HAND[nyckel]), 'hand'
                if r is not None and nyckel != '9.84#2' and not stammer(t, r):
                    fel.append((nyckel, 'stämmer inte', t, r))
            elif d.get('svarstyp') == 'alternativ' and isinstance(r, str):
                t, kalla = punkt(r), 'alternativ'
            elif sv and len(sd) <= len(delbit) == len(sv) and ren(d['s']) == delbit[i] and (r is None or stammer(sv[i], r)):
                t, kalla = sv[i], 'samma facit'
            elif isinstance(r, (int, float)):
                t, kalla = ur_formel(d['s'], r, e), 'formel'
            if not t and ur_huvud and (r is None or stammer(ur_huvud[i], r)):
                t, kalla = ur_huvud[i], 'ur huvudfacit'
            if not t:
                fel.append((nyckel, 'del utan svar', r, e, re.sub(r'<[^>]+>', ' ', d['s'])[-160:]))
                continue
            try:
                d['s'] = facit(re.sub(r'(<div class="facit-v2[^"]*">)<p><strong>[a-h]\)?</strong>\)?</p>', r'\1', d['s']), [t], True)
            except AssertionError as x:
                fel.append((nyckel, 'struktur', str(x)[:200]))
                continue
            antal['del: ' + kalla] += 1
            if '--kalla' in sys.argv and kalla in ('formel', 'ur huvudfacit', 'hand'):
                print('KALLA', nyckel, kalla, '|', re.sub(r'<[^>]+>', ' ', d.get('fraga') or '')[:150], '=>', t)
        if uid in visa:
            print('#####', uid, '\n', q['s'])
            for i, d in enumerate(sd):
                print('  #%d' % i, d['s'])
        if '--diff' in sys.argv:
            import difflib
            for namn, a, b in [(uid, q0.get('s'), q.get('s'))] + [('%s#%d' % (uid, i), x.get('s'), y.get('s')) for i, (x, y) in enumerate(zip(q0.get('spelDelar') or [], sd))]:
                if a == b:
                    continue
                f = lambda t: re.findall(r'\\\[.*?\\\]|[^\s\\]+|\\\S+', re.sub(r'<[^>]+>', ' ', re.sub(r'<p class="facit-svar">.*?</p>|<span class="facit-mark">[^<]*</span>|<strong>[a-h]\)</strong>', '', t or '', flags=re.S)), re.S)
                for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, f(a), f(b), False).get_opcodes():
                    if op != 'equal':
                        print('DIFF', namn, '|', ' '.join(f(a)[i1:i2]), '=>', ' '.join(f(b)[j1:j2]))
        k.byt(q)
    print(json.dumps(antal, ensure_ascii=False), 'ATT TITTA PÅ:', len(fel))
    for f in fel:
        print('  ', *f, sep=' | ')
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
