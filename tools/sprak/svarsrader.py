"""Gemensamma funktioner för svarsrader i facit (FACITMALL), från Ma2-rundan 2026-12-18.

svarsrad, lagg_till (svar sist i facit eller i varje del), ersatt, bygg_om (steglistor in i sin del, falska delmärken),
normalisera (standardform för svarsraden) och delsvar (svar per del ur huvudfacit, för spelDelar).
"""
import re


def svarsrad(text):
    text = text.replace(r'\prime\prime', "''").replace(r'\prime', "'")
    return '<p class="facit-svar"><strong>Svar:</strong> ' + text + '</p>'


def slut_div(s, start):
    """Index för den </div> som stänger <div …> som börjar vid start."""
    djup, i = 0, start
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        djup += 1 if m.group().startswith('<div') else -1
        if djup == 0:
            return start + m.start()
    raise ValueError('obalanserade div')


def lagg_till(s, text):
    """Lägg svarsraden sist i facit. Har facit delar (a, b, c …) får varje del sin egen svarsrad."""
    assert 'class="facit-svar"' not in s
    assert s.startswith('<div class="facit-v2') and s.endswith('</div>'), s[-40:]
    delar = [m.start() for m in re.finditer(r'<div class="facit-arbete">', s)
             if s[:m.start()].endswith('</span>')]
    if isinstance(text, list):
        assert len(delar) == len(text), (len(delar), len(text))
        for start, t in sorted(zip(delar, text), reverse=True):
            slut = slut_div(s, start)
            s = s[:slut] + svarsrad(t) + s[slut:]
        return s
    assert not delar, 'facit med delar kräver en lista med svar'
    return s[:-len('</div>')] + svarsrad(text) + '</div>'


def ersatt(text, gammal, ny):
    assert text.count(gammal) == 1, (gammal, text.count(gammal))
    return text.replace(gammal, ny)


TAG = re.compile(r'<(/?)([a-zA-Z][\w-]*)\b[^>]*?(/?)>')
VOID = {'br', 'img', 'hr', 'input', 'wbr'}


def barn(s):
    """Toppnivåelement i s som (start, slut, tagg, öppningstagg). Text mellan elementen ger fel."""
    ut, djup, start, namn, opp = [], 0, None, None, None
    pos = 0
    for m in TAG.finditer(s):
        stang, tagg, sjalv = m.group(1), m.group(2).lower(), m.group(3)
        if djup == 0:
            assert not s[pos:m.start()].strip(), ('text', s[pos:m.start()][:60])
        if tagg in VOID or sjalv:
            if djup == 0:
                ut.append((m.start(), m.end(), tagg, m.group(0)))
                pos = m.end()
            continue
        if not stang:
            if djup == 0:
                start, namn, opp = m.start(), tagg, m.group(0)
            djup += 1
        else:
            djup -= 1
            if djup == 0:
                assert tagg == namn, (tagg, namn)
                ut.append((start, m.end(), namn, opp))
                pos = m.end()
    assert djup == 0 and not s[pos:].strip()
    return ut


def inre(s, el):
    a, b, tagg, opp = el
    return s[a + len(opp):b - len('</%s>' % tagg)]


def punkter(s):
    """<li>-elementen i en steglista."""
    ut = []
    for el in barn(s):
        assert el[2] == 'li', el[3]
        ut.append(s[el[0]:el[1]])
    return ut


OL = '<ol class="facit-steglista" role="list">'


def tokens(s):
    """Innehållet i en facit-arbete som ('li', html) och ('raw', html)."""
    ut = []
    for el in barn(s):
        if el[3] == OL:
            ut += [('li', x) for x in punkter(inre(s, el))]
        else:
            ut.append(('raw', s[el[0]:el[1]]))
    return ut


def arbete(toks):
    ut, i = '', 0
    while i < len(toks):
        if toks[i][0] == 'raw':
            ut += toks[i][1]
            i += 1
            continue
        j = i
        while j < len(toks) and toks[j][0] == 'li':
            j += 1
        ut += OL + ''.join(t[1] for t in toks[i:j]) + '</ol>'
        i = j
    return ut


def bygg_om(s):
    """Steglistor direkt efter en facit-del flyttas in i delen; falska delmärken slås ihop med texten före."""
    m0 = re.match(r'<div class="facit-v2[^"]*">', s)
    assert m0 and s.endswith('</div>')
    opp = m0.group(0)
    kropp = s[len(opp):-len('</div>')]
    fore, delar, vantar = [], [], []  # delar: [märke, tokens, svarsrader]

    def placera(el_html, el):
        if el[3] == OL:
            delar[-1][1].extend(('li', x) for x in punkter(inre(kropp, el)))
        elif el[3] == '<p class="facit-svar">':
            delar[-1][2].append(el_html)
        else:
            delar[-1][1].append(('raw', el_html))

    for el in barn(kropp):
        html = kropp[el[0]:el[1]]
        if el[3] == '<div class="facit-del">':
            for h, e in vantar:
                placera(h, e)
            vantar = []
            d = inre(kropp, el)
            m = re.match(r'<span class="facit-mark">([^<]*)</span>', d)
            assert m, d[:80]
            toks, svar = [], []
            rest = d[m.end():]
            for e2 in barn(rest):
                if e2[3] == '<div class="facit-arbete">':
                    toks += tokens(inre(rest, e2))
                else:
                    assert e2[3] == '<p class="facit-svar">', e2[3]
                    svar.append(rest[e2[0]:e2[1]])
            delar.append([m.group(1), toks, svar])
        elif not delar:
            fore.append(html)
        else:
            vantar.append((html, el))
    # efter sista delen: steglistor direkt efter delen hör till den, resten är svans
    svans = []
    for h, e in vantar:
        if e[3] == OL and not svans and not delar[-1][2]:
            placera(h, e)
        else:
            svans.append(h)
    rena = []
    for mark, toks, svar in delar:
        vant = chr(97 + len(rena)) + ')'
        if mark == vant:
            rena.append([mark, toks, svar])
            continue
        assert rena and not svar and not rena[-1][2], mark
        assert toks and toks[0][0] == 'li' and rena[-1][1][-1][0] == 'li', mark
        forra = rena[-1][1]
        ms = re.fullmatch(r'<li><p>(.*)</p></li>', forra[-1][1], re.S)
        mf = re.fullmatch(r'<li><p>(.*)</p></li>', toks[0][1], re.S)
        assert ms and mf, (forra[-1][1][-80:], toks[0][1][:80])
        if ms.group(1).rstrip().endswith((':', '.')):
            forra.append(('li', '<li><p>I %s %s</p></li>' % (mark, mf.group(1))))
        else:
            forra[-1] = ('li', '<li><p>%s %s %s</p></li>' % (ms.group(1).rstrip(), mark, mf.group(1)))
        forra += toks[1:]
    ut = opp + ''.join(fore)
    for mark, toks, svar in rena:
        assert toks, mark
        ut += ('<div class="facit-del"><span class="facit-mark">%s</span><div class="facit-arbete">%s%s</div></div>'
               % (mark, arbete(toks), ''.join(svar)))
    return ut + ''.join(svans) + '</div>'


def norm_rad(m):
    inne = m.group(1)
    if inne.startswith('<strong>Svar:</strong>'):
        text = inne[len('<strong>Svar:</strong>'):]
    else:
        h = re.fullmatch(r'<strong>(?:Svar:?\s*)?((?:(?!</strong>).)*)</strong>', inne, re.S)
        assert h, inne[:80]
        text = h.group(1)
    # mellanrum mellan delsvaren skrivs som vanligt mellanslag, och formler i svarsraden står i texten
    text = re.sub(r'\s*(?:&nbsp;)+\s*', ' ', text).strip()
    text = re.sub(r'\\\[\s*(.*?)\s*\\\]', lambda f: '\\(' + f.group(1).rstrip('.,') + '\\)' +
                  ('.' if f.group(1).rstrip().endswith('.') else ''), text, flags=re.S)
    return '<p class="facit-svar"><strong>Svar:</strong> ' + text + '</p>'


def normalisera(s):
    return re.sub(r'<p class="facit-svar">(.*?)</p>', norm_rad, s, flags=re.S)


def svarsformat(k):
    """Svarsrader utan ledet ”Svar:” får standardformen."""
    for q0 in list(k.bank):
        q = k.kopia(q0['id'])
        if q.get('s'):
            q['s'] = normalisera(q['s'])
        for e in q.get('spelDelar') or []:
            if e.get('s'):
                e['s'] = normalisera(e['s'])
        k.byt(q)


def delsvar(s, n):
    """Svarsraderna för facitets n delar, eller None. Kombinerade svar (”a) … b) …”) delas upp."""
    delar = re.findall(r'<div class="facit-del"><span class="facit-mark">[^<]*</span>(.*?)(?=<div class="facit-del">|$)', s, re.S)
    rader = [re.findall(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', d, re.S) for d in delar]
    if delar and len(delar) == n and all(len(r) == 1 for r in rader):
        return [r[0] for r in rader]
    alla = re.findall(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', s, re.S)
    if n == 1 and not delar and len(alla) == 1:
        return alla
    if len(alla) == 1:
        bitar = re.split(r'(?:^|\s)([a-h])\)\s', alla[0])
        if bitar[0].strip() == '' and len(bitar) == 2 * n + 1 and \
                [bitar[i] for i in range(1, len(bitar), 2)] == [chr(97 + i) for i in range(n)]:
            ut = []
            for i in range(2, len(bitar), 2):
                t = bitar[i].strip().rstrip(',;').strip()
                ut.append(t[0].upper() + t[1:] if t[:1].islower() else t)
            return ut
    return None




def alla_li(s):
    """Alla steg (<li>) i facitets steglistor, i dokumentordning, var de än står."""
    ut = []
    for m in re.finditer(re.escape(OL), s):
        start = m.end()
        djup, k = 1, start
        for t in re.finditer(r'<(/?)ol\b', s[start:]):
            djup += -1 if t.group(1) else 1
            if djup == 0:
                k = start + t.start()
                break
        ut += punkter(s[start:k])
    # steglistor inne i andra steglistor räknas bara en gång
    return [x for i, x in enumerate(ut) if not any(x in y and x != y for y in ut)]


def bygg(delar, fore=(), svans=''):
    """Facit med deluppgifter: delar är (märke, [li], svarstext eller None)."""
    ut = '<div class="facit-v2 facit-stegvis">'
    if fore:
        ut += OL + ''.join(fore) + '</ol>'
    for mark, lis, svar in delar:
        ut += ('<div class="facit-del"><span class="facit-mark">%s</span><div class="facit-arbete">%s%s</ol>%s</div></div>'
               % (mark, OL, ''.join(lis), svarsrad(svar) if svar else ''))
    return ut + svans + '</div>'


STEG_SVAR = re.compile(r'<li><p>((?:(?!</p>).)*?)\s*<strong>Svar:</strong>\s*((?:(?!</p>).)*)</p></li></ol>(?=</div>)', re.S)


def svar_ur_steg(s):
    """”<strong>Svar:</strong> …” sist i facitets sista steg blir en egen svarsrad efter steglistan."""
    def byt(m):
        steg = '<li><p>%s</p></li>' % m.group(1) if m.group(1).strip() else ''
        return steg + '</ol>' + svarsrad(m.group(2).strip())
    ny = STEG_SVAR.sub(byt, s)
    return ny.replace(OL + '</ol>', '')


def packa_upp(s):
    """En facit-arbete direkt i facit-v2 som innehåller deluppgifter ersätts av sitt innehåll."""
    m0 = re.match(r'<div class="facit-v2[^"]*">', s)
    if not m0 or not s.endswith('</div>'):
        return s
    kropp = s[m0.end():-len('</div>')]
    try:
        delar = barn(kropp)
    except AssertionError:
        return s
    ut, andrad = '', False
    for el in delar:
        html = kropp[el[0]:el[1]]
        if el[3] == '<div class="facit-arbete">' and 'class="facit-del"' in html:
            ut += inre(kropp, el)
            andrad = True
        else:
            ut += html
    return m0.group(0) + ut + '</div>' if andrad else s
