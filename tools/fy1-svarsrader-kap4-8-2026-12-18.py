"""Fy1 kapitel 4–8: svar i alla delar av facit, och facit i mallens form (kvalitetslyftet fas 5, 2026-12-18).

    python -X utf8 tools/fy1-svarsrader-kap4-8-2026-12-18.py [--skriv] [--visa id …] [--diff] [--kalla]

Bygger på kapitel 9-skriptet. Nya svar står i fy1-svar-kap5-8-2026-12-18.txt, där = behåller delens gamla svar.
Facit med rubrikerna a), b) …, gamla delmärken eller omärkta delar får facit-del och steglista. Facit med ett svar
och inga delar rörs inte. Deluppgifterna får svar ur samma fil, ur huvudfacitet eller ur sitt eget rättSvar.
"""
import importlib.util
import json
import os
import re
import sys

HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('kap9', os.path.join(HÄR, 'fy1-svarsrader-kap9-2026-12-18.py'))
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

from strangbyte import Strangbyte  # noqa: E402
from svarsrader import lagg_till, slut_div, svarsrad  # noqa: E402

KAP = (4, 5, 6, 7, 8)
BOKSTAV = 'abcdefgh'
RAD = re.compile(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', re.S)
MED_TEXT = {'8.58', '8.108'}  # delarna börjar med ”a) …” i löptexten
DELSVAR_HAND = {
    '8.73#1': 'Bladen faller ihop.',
    '8.82#1': 'Halvera längden, fördubbla arean eller välj ett material med halva resistiviteten.',
    '8.486#1': 'Ungefär 2,9 gånger.',
    '8.157#1': '29,5.',
}
AVRUNDAT = {'8.479#0', '8.479#1', '8.486 b', '8.486#1'}  # två värdesiffror, som i uppgiften
ERSATT = {'7.35': [(' <strong>Svar:</strong> Järn.</p>', '</p>')],
          '8.157': [('cirka 29 gånger', 'cirka 29,5 gånger')]}


def las():
    ut = {}
    for rad in open(os.path.join(HÄR, 'fy1-svar-kap5-8-2026-12-18.txt'), encoding='utf-8'):
        rad = rad.strip()
        if rad and not rad.startswith('#'):
            uid, *sv = [x.strip() for x in rad.split(' | ')]
            assert uid not in ut and sv and all(x == '=' or x.endswith(('.', '!')) for x in sv), rad
            ut[uid] = [None if x == '=' else K.formel(x) for x in sv]
    return ut


def normal(uid, s):
    """En form för svarsraden och en form för delarnas rubriker."""
    if uid == '8.79':
        s = s.replace(' <strong>Svar:</strong> Cirka 1,47 h.', '')
    for a, b in ERSATT.get(uid, []):
        s = s.replace(a, b)
    if uid == '8.121':  # två krafter, samma inledning två gånger
        s = s.replace('</div><div class="facit-v2"><p>Skriv laddningarna i coulomb och avståndet i meter.</p>', '')
    if s.startswith('<div class="facit-v2') and s.endswith('</div>') and slut_div(s, 0) != len(s) - 6:  # flera facit efter varandra
        s = '<div class="facit-v2">' + s + '</div>'
    s = re.sub(r'<p class="facit-svar">Svar: ', '<p class="facit-svar"><strong>Svar:</strong> ', s)
    s = re.sub(r'<p(?: class="facit-svar")?><strong>Svar:</strong>\s*(.*?)\s*</p>', lambda m: svarsrad(K.punkt(m.group(1))), s, flags=re.S)
    s = re.sub(r'<p(?: class="facit-svar")?><strong>Svar:\s*((?:(?!</strong>).)+?)</strong></p>', lambda m: svarsrad(K.punkt(m.group(1))), s, flags=re.S)
    # ”Svar: 480 J. Rörelseenergin har …” i samma stycke: förklaringen före, svaret sist
    s = re.sub(r'<p><strong>Svar:\s*((?:(?!</strong>).)+?)</strong>\s*((?:(?!</p>).)+)</p>', lambda m: '<p>' + m.group(2) + '</p>' + svarsrad(K.punkt(m.group(1))), s, flags=re.S)
    s = re.sub(r'<div class="facit-del"><strong>([a-h]\))</strong>', r'<div class="facit-del"><p><strong>\1</strong></p>', s)
    if uid in MED_TEXT:
        s = re.sub(r'<p>([a-h]\)) (?=\S)', r'<p><strong>\1</strong></p><p>', s)
    s = re.sub(r'<p><strong>([a-h]\))</strong>\s*(?=[^\s<]|<(?!/p>))', r'<p><strong>\1</strong></p><p>', s)
    return re.sub(r'<div class="facit-berakning">((?:(?!<div).)*?<div class="facit-matte">(?:(?!<div).)*?</div>)\s*</div>', r'\1', s, flags=re.S)


def behover(s):
    return (not RAD.search(s) or re.search(r'facit-mark">[a-h]\)</span><div class="facit-v2', s) or K.GAMLA_MARKEN.search(s) or K.UTAN_MARKE.search(s)
            or re.search(r'<p><strong>[a-h]\)</strong>|(?<!<div class="facit-del">)<span class="facit-mark">', s))


def platt(toks, utan_mark):
    """Grupper med bara en nivå, och delmärken inne i grupper bort om utan_mark."""
    ut = []
    for typ, h in toks:
        if typ == 'grupp':
            ut.append((typ, platt(h, utan_mark)))
        elif typ != 'mark' or not utan_mark:
            ut.append((typ, h))
    return ut


def plocka(toks, gamla):
    """Tokens utan svarsrader, och svaren."""
    ut, sv = [], []
    for typ, h in toks:
        if typ == 'grupp':
            t, s = plocka(h, gamla)
            sv += s
            if t:
                ut.append((typ, t))
        elif typ == 'text' and re.fullmatch('\x01\\d+\x01', h):
            sv.append(gamla[int(h[1:-1])])
        else:
            ut.append((typ, h))
    return ut, sv


def facit(uid, s, nya=None, del_av=False):
    """(facit i mallens form, svaren). nya: svar per del, None där det gamla ska stå kvar."""
    s = K.lasbart(s)
    s, svans = re.fullmatch(r'(.*</div>)(<span class="fig[^"]*">.*</span>)?', s, re.S).groups()  # figur efter facitet
    svans = svans or ''
    if 'facit-steglista' in s:
        if nya is None:
            nya = [None]
        gamla = RAD.findall(s)
        if 'facit-del"' in s:
            if len(gamla) == len(nya):
                nya = [b or a for a, b in zip(gamla, nya)]
            assert all(nya), 'del utan svar'
            return lagg_till(RAD.sub('', s), nya) + svans, nya
        return RAD.sub('', s)[:-6] + svarsrad(nya[0] or gamla[0]) + '</div>' + svans, [nya[0] or gamla[0]]
    gamla = RAD.findall(s)
    n = iter(range(len(gamla)))
    s = RAD.sub(lambda m: '<p>\x01%d\x01</p>' % next(n), s)
    m = re.match(r'<div class="facit-v2[^"]*">', s)
    assert m and s.endswith('</div>'), s[:60]
    toks = K.stycken(s[m.end():-6])
    if del_av:
        toks = [t for t in platt(toks, True)]
    if any(t[0] == 'mark' for t in toks):
        toks = [(a, platt(h, True)) if a == 'grupp' else (a, h) for a, h in toks]
    elif any(t[0] == 'grupp' and t[1] and t[1][0][0] == 'mark' for t in toks):
        toks = [x for t in toks for x in (t[1] if t[0] == 'grupp' else [t])]
        toks = [(a, platt(h, True)) if a == 'grupp' else (a, h) for a, h in toks]
    marken = [i for i, t in enumerate(toks) if t[0] == 'mark']
    assert [toks[i][1] for i in marken] == [BOKSTAV[i] + ')' for i in range(len(marken))], [toks[i][1] for i in marken]
    delar = [toks[i + 1:(marken + [len(toks)])[n + 1]] for n, i in enumerate(marken)] or [toks]
    nya = nya or [None] * len(delar)
    # ett samlat svar sist hör inte till sista delen när alla delar får nya svar
    assert len(nya) == len(delar), ('antal delar', len(delar), 'svar', len(nya))
    ut, svar = '', []
    for n, d in enumerate(delar):
        t, sv = plocka(d, gamla)
        if nya[n] is None:
            assert len(sv) == 1, ('del', BOKSTAV[n], 'har svar', sv)
        svar.append(nya[n] or sv[0])
        inne = K.steg(t) + svarsrad(svar[-1])
        ut += inne if not marken else '<div class="facit-del"><span class="facit-mark">%s)</span><div class="facit-arbete">%s</div></div>' % (BOKSTAV[n], inne)
    if marken and marken[0]:
        t, sv = plocka(toks[:marken[0]], gamla)
        assert not sv, 'svar före delarna'
        ut = K.steg(t) + ut
    return '<div class="facit-v2 facit-stegvis">' + ut + '</div>' + svans, svar


def bitar(uid, s):
    """Varje dels text, för att se om deluppgiften har samma facit."""
    s = RAD.sub('', s)
    d = re.split(r'<p><strong>[a-h]\)</strong></p>|<span class="facit-mark">[a-h]\)</span>', s)
    return [K.ren(x) for x in d[1:]] or [K.ren(s)]


def main():
    k = Strangbyte('fy1')
    svar = las()
    visa = sys.argv[sys.argv.index('--visa') + 1:] if '--visa' in sys.argv else []
    fel, antal = [], {}

    def rakna(x):
        antal[x] = antal.get(x, 0) + 1
    for q0 in list(k.bank):
        uid = q0['id']
        if q0['kap'] not in KAP:
            continue
        q = k.kopia(uid)
        s0 = q.get('s') or ''
        sn = normal(uid, s0)
        delsv = None
        if sn and (uid in svar and any(svar[uid]) or behover(sn)):
            try:
                q['s'], delsv = facit(uid, sn, svar.get(uid))
                if q['s'] != s0:
                    rakna('huvudfacit')
                    if '--andrat' in sys.argv:
                        print('ÄNDRAT', uid, '\n', s0, '\n', q['s'])
            except AssertionError as e:
                fel.append((uid, 'struktur', str(e)[:300]))
        elif sn:
            q['s'] = sn
            delsv = RAD.findall(sn)
            if sn != s0:
                rakna('huvudfacit, bara svarsraden')
        ratt = q.get('rättSvar')
        if delsv and uid in svar and isinstance(ratt, list) and len(ratt) == len(delsv):
            for n, r in enumerate(ratt):
                if svar[uid][n] and not K.stammer(delsv[n], r) and '%s %s' % (uid, BOKSTAV[n]) not in AVRUNDAT:
                    fel.append((uid, BOKSTAV[n], 'stämmer inte med rättSvar', delsv[n], r))
        sd = q.get('spelDelar') or []
        hb = bitar(uid, q.get('s') or '')
        for i, d in enumerate(sd):
            if not d.get('s'):
                continue
            nyckel, d0 = '%s#%d' % (uid, i), d['s']
            dn = normal(uid, d0)
            r, e = d.get('rättSvar'), d.get('svarEnhet')
            gamla = RAD.findall(dn)
            samma = delsv and len(hb) == len(delsv) and len(sd) <= len(hb) and K.ren(RAD.sub('', dn)) == hb[i]
            t, kalla = None, None
            if nyckel in DELSVAR_HAND:
                t, kalla = K.formel(DELSVAR_HAND[nyckel]), 'hand'
            elif samma and uid in svar and (svar[uid] + [None] * 9)[i]:
                t, kalla = delsv[i], 'samma facit'
            elif len(gamla) == 1:
                t, kalla = gamla[0], 'gammalt svar'
            elif gamla:
                fel.append((nyckel, 'flera svar', gamla))
                continue
            elif d.get('svarstyp') == 'alternativ' and isinstance(r, str):
                t, kalla = K.punkt(r), 'alternativ'
            elif samma:
                t, kalla = delsv[i], 'samma facit'
            elif isinstance(r, (int, float)):
                t, kalla = K.ur_formel(dn, r, e), 'formel'
            if not t and delsv and len(delsv) == len(sd) and (r is None or K.stammer(delsv[i], r)):
                t, kalla = delsv[i], 'ur huvudfacit'
            if not t:
                fel.append((nyckel, 'del utan svar', r, e, re.sub(r'<[^>]+>', ' ', d.get('fraga') or d.get('t') or '')[:150], '=>', re.sub(r'<[^>]+>', ' ', dn)[-160:]))
                continue
            if kalla != 'gammalt svar' and isinstance(r, (int, float)) and not K.stammer(t, r) and nyckel not in AVRUNDAT:
                fel.append((nyckel, 'stämmer inte', t, r, e))
            if kalla == 'gammalt svar' and not behover(dn):
                d['s'] = dn
            else:
                try:
                    d['s'] = facit(uid, dn, [t], True)[0]
                except AssertionError as x:
                    fel.append((nyckel, 'struktur', str(x)[:300]))
                    continue
            if d['s'] != d0:
                rakna('del: ' + kalla)
                if '--kalla' in sys.argv and kalla in ('formel', 'ur huvudfacit'):
                    print('KALLA', nyckel, kalla, '|', re.sub(r'<[^>]+>', ' ', d.get('fraga') or '')[:170], '=>', t)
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
