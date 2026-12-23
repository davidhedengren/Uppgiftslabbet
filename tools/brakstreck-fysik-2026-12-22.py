#!/usr/bin/env python3
r"""Kvalitetslyftet omgång 45: snedstreck i fysikfacitens formler blir bråkstreck.
Rubriken \(t=s/v\) blir \(t=\dfrac sv\) och räkneraden \[96/1{,}2\] blir \[\frac{96}{1{,}2}\].
Bråk inne i exponenter och inne i andra bråk behåller snedstrecket. Enheter rörs inte.
python -X utf8 tools/brakstreck-fysik-2026-12-22.py [--skriv|--visa]   Idempotent."""
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

GREK = {'alpha', 'beta', 'gamma', 'delta', 'Delta', 'epsilon', 'varepsilon', 'eta', 'theta', 'lambda', 'Lambda', 'mu', 'nu', 'pi', 'rho', 'sigma', 'tau', 'phi', 'varphi', 'Phi', 'psi', 'omega', 'Omega', 'ell', 'infty', 'circ', 'hbar'}
FUNK = {'sin', 'cos', 'tan', 'ln', 'lg', 'log', 'arcsin', 'arccos', 'arctan', 'sqrt', 'Delta', 'dot', 'hat', 'bar', 'vec', 'mathcal', 'ddot', 'overline'}
ETT = {'mathrm', 'text', 'operatorname', 'textit', 'mathbf', 'boxed', 'phantom', 'mathit'}
TVA = {'frac', 'dfrac', 'tfrac', 'binom'}
UNIK = {}


class Hoppa(Exception):
    pass


def klam(x, i, a='{', b='}'):
    n = 0
    while i < len(x):
        if x[i] == '\\' and x[i + 1:i + 2] in ('{', '}'):
            i += 2
            continue
        if x[i] == a:
            n += 1
        elif x[i] == b:
            n -= 1
            if n == 0:
                return i + 1
        i += 1
    raise Hoppa('klammer')


def arg(x, i):
    while x[i:i + 1] == ' ':
        i += 1
    if x[i:i + 1] == '{':
        return klam(x, i)
    m = re.match(r'\\[a-zA-Z]+|.', x[i:], re.S)
    if not m:
        raise Hoppa('arg')
    j = i + m.end()
    if m[0].startswith('\\') and m[0][1:] in ETT | {'mathcal', 'dot', 'hat', 'bar', 'vec'}:
        return arg(x, j)
    return j


def exponent(x, i):
    while x[i:i + 1] in ('^', '_', "'"):
        i = i + 1 if x[i] == "'" else arg(x, i + 1)
    return i


def atom(x, i, d):
    """(typ, text, nästa) för en atom från x[i]. typ: term, grupp, mul, sned, op."""
    m = re.match(r'(?:\d+(?:\\,\d{3})*)(?:\{,\}\d+|\.\d+)?', x[i:])
    if m:
        j = exponent(x, i + m.end())
        return 'term', x[i:j], j
    c = x[i]
    if c == '/':
        return 'sned', c, i + 1
    if c in '([':
        try:
            j = klam(x, i, c, ')' if c == '(' else ']')
        except Hoppa:
            raise Hoppa('parentes')
        inre = x[i + 1:j - 1]
        k = exponent(x, j)
        ny = konv(inre, d)
        g = c + inre + x[j - 1] if ny == inre else r'\left' + c + ny + r'\right' + x[j - 1]
        return ('grupp' if k == j and c == '(' else 'term'), g + x[j:k], k
    if c == '\\':
        m = re.match(r'\\([a-zA-Z]+)', x[i:])
        if not m:
            return 'op', x[i:i + 2], i + 2
        n = m[1]
        j = i + m.end()
        if n in ('cdot', 'times'):
            return 'mul', m[0], j
        if n == 'left':
            djup, k = 0, i
            while True:
                q = re.search(r'\\(left|right)(?![a-zA-Z])', x[k:])
                if not q:
                    raise Hoppa('left')
                djup += 1 if q[1] == 'left' else -1
                k += q.end()
                if djup == 0:
                    break
            o, s = x[j], x[k]
            if o == '\\' or s == '\\':
                raise Hoppa('left')
            inre = konv(x[j + 1:k - len(r'\right')], d)
            e = exponent(x, k + 1)
            return ('grupp' if e == k + 1 and o == '(' else 'term'), r'\left' + o + inre + r'\right' + s + x[k + 1:e], e
        if n in ('begin', 'end'):
            k = klam(x, j)
            return 'op', x[i:k], k
        if n in ETT:
            k = exponent(x, arg(x, j))
            return ('op' if re.search(r'[ :]\}$', x[i:k]) else 'term'), x[i:k], k
        if n in TVA:
            k = exponent(x, arg(x, arg(x, j)))
            return 'term', x[i:k], k
        if n == 'sqrt':
            if x[j:j + 1] == '[':
                j = klam(x, j, '[', ']')
            k = arg(x, j)
            inre = x[j:k]
            if inre.startswith('{'):
                inre = '{' + konv(inre[1:-1], d) + '}'
            e = exponent(x, k)
            return 'term', x[i:j] + inre + x[k:e], e
        if n in FUNK:
            j = exponent(x, j)
            k = j
            while x[k:k + 1] == ' ':
                k += 1
            if k >= len(x):
                raise Hoppa('funktion')
            t, s, e = atom(x, k, d)
            if t not in ('term', 'grupp'):
                raise Hoppa('funktion ' + s)
            if n not in ('Delta', 'dot', 'hat', 'bar', 'vec', 'mathcal') and t == 'term' and re.match(r'\d', s) and e < len(x) and re.match(r'\\?[a-zA-Z]', x[e:]) and atom(x, e, d)[0] == 'term':
                t2, s2, e = atom(x, e, d)
                s += s2
            return 'term', x[i:j] + (' ' if s[:1].isalpha() else '') + s, exponent(x, e)
        if n in GREK:
            k = exponent(x, j)
            return 'term', x[i:k], k
        return 'op', m[0], j
    if c == '{':
        k = exponent(x, klam(x, i))
        return 'term', x[i:k], k
    if c.isalpha():
        k = exponent(x, i + 1)
        return 'term', c + x[i + 1:k], k
    return 'op', c, i + 1


def skala(t, s):
    if t != 'grupp':
        return s
    return s[len(r'\left('):-len(r'\right)')] if s.startswith(r'\left') else s[1:-1]


HAND = {
    r'E=k|Q|/r^2': r'E=\dfrac{k|Q|}{r^2}', r'f=|U-U_{\text{ref}}|/U_{\text{ref}}': r'f=\dfrac{|U-U_{\text{ref}}|}{U_{\text{ref}}}',
    'F/mg': r'\dfrac{F}{mg}', 'W/mgh': r'\dfrac{W}{mgh}'}


def ett_brak(s):
    """Innehållet i en parentes som bara består av ett bråk, annars None."""
    m = re.match(r'\\left\((\\d?frac)(?=\{)', s)
    if not m:
        return None
    j = klam(s, klam(s, m.end()))
    return s[m.start(1):j] if s[j:] == r'\right)' else None


def fog(a, b):
    return a + (' ' if re.search(r'\\[a-zA-Z]+$', a) and b[:1].isalpha() else '') + b


def konv(x, d):
    if '/' not in x:
        return x
    A, i = [], 0
    while i < len(x):
        if x[i] == ' ':
            if A and A[-1][0] != 'op':
                A.append(('blank', ' '))
            else:
                A.append(('op', ' '))
            i += 1
            continue
        fore = i
        t, s, i = atom(x, i, d)
        A.append((t, s, x[fore:i]))
    A = [a if len(a) == 3 else (a[0], a[1], a[1]) for a in A]
    ut = []
    k = 0
    while k < len(A):
        t, s, o = A[k]
        if t != 'sned':
            ut.append((t, s, o))
            k += 1
            continue
        num = []
        while ut and ut[-1][0] in ('term', 'grupp', 'mul', 'blank'):
            num.insert(0, ut.pop())
        while num and num[0][0] == 'blank':
            ut.append(num.pop(0))
        k += 1
        while k < len(A) and A[k][0] == 'blank':
            k += 1
        if not [n for n in num if n[0] != 'blank'] or k >= len(A) or A[k][0] not in ('term', 'grupp'):
            raise Hoppa('ofullständigt bråk')
        den = A[k]
        if k + 1 < len(A) and A[k + 1][0] in ('sned', 'term', 'grupp'):
            raise Hoppa('oklar nämnare')
        nn = [n for n in num if n[0] != 'blank']
        if len(nn) > 2 and nn[-1][2] == '1' and nn[-2][0] == 'mul':   # 60·1/3 blir 60·⅓
            ut += nn[:-1]
            nn = num = nn[-1:]
        nt = skala(nn[0][0], nn[0][2]) if len(nn) == 1 else ''
        if len(nn) > 1:
            for n in num:
                nt = fog(nt, n[2])
        nt = d + '{' + nt.strip() + '}{' + skala(den[0], den[2]).strip() + '}'
        ut.append(('term', nt, nt))
        k += 1
    r, forra = '', 'op'
    for t, s, o in ut:
        r = fog(r, (t == 'grupp' and forra != 'term' and ett_brak(s)) or s)   # f(\\pi/2) behåller parentesen
        forra = t
    return r


def formel(x, d):
    if '/' not in x:
        return x
    x0 = x
    if re.search(r'\\text\{[^{}]*\}(?:\^\d)?/', x) and re.search(r'/\(?(?:\\text\{(?:mol|C|kg|m|s)\}|\d[\d{},]*\\ \\text)', x):   # enheter
        return x
    x = re.sub(r'(?<![\d{},])(\d[\d{},]*\\cdot10\^\{-?\d+\})/(\d[\d{},]*\\cdot10\^\{-?\d+\})', lambda m: d + '{' + m[1] + '}{' + m[2] + '}', x)
    if x in HAND:
        return HAND[x] if d == r'\dfrac' else HAND[x].replace(r'\dfrac', r'\frac')
    x = x.replace(r'\mathrm{kg}\cdot m/s', r'\mathrm{kg\cdot m/s}').replace(r'\mathrm{kg}\,m/s', r'\mathrm{kg\cdot m/s}').replace(r'\Omega/\text{m}', r'\mathrm{\Omega/m}')
    try:
        ny = konv(x, d)
    except Hoppa as e:
        UNIK.setdefault('HOPPA ' + str(e), []).append(x)
        return x
    if ny.count('frac{') == x.count('frac{') and '/' in x and re.sub(r'\s', '', ny) == re.sub(r'\s', '', x):
        return x
    if ny != x0:
        UNIK.setdefault('BYTT', []).append(x0 + '   =>   ' + ny)
    return ny


def facit(s):
    if not isinstance(s, str) or '/' not in s:
        return s
    dl = re.split(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<code[\s\S]*?</code>)', s)
    for i in range(0, len(dl), 2):
        dl[i] = re.sub(r'\\\[([\s\S]*?)\\\]', lambda m: r'\[' + formel(m[1], r'\frac') + r'\]', dl[i])
        dl[i] = re.sub(r'(<p class="facit-(?:rubrik|svar)">)([\s\S]*?)(</p>)',
                       lambda m: m[1] + re.sub(r'\\\(([\s\S]*?)\\\)', lambda n: r'\(' + formel(n[1], r'\dfrac') + r'\)', m[2]) + m[3], dl[i])
    return ''.join(dl)


ALLA = {'5.199', '5.51', '5.88'}   # här är även ensamma uttryck som 3h/2 och v/2 bråk
SKIP = {'id', 'omr', 'kap', 'typ', 'svarEnhet', 'svarFormat', 'svarEtiketter', 'etikett', 'rättSvar', 'txt', 'kgInstruktion', 'tolerans'}


def lopande(i, s):
    """Samband i löpande text, \\(E_k=mv^2/2\\), får bråkstreck. Kvotnamn som v/c lämnas."""
    if '/' not in s and i not in ALLA:
        return s
    dl = re.split(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<code[\s\S]*?</code>|\\\[[\s\S]*?\\\])', s)
    for j in range(0, len(dl), 2):
        dl[j] = re.sub(r'\\\(([\s\S]*?)\\\)', lambda m: r'\(' + (formel(m[1], r'\dfrac') if i in ALLA or re.search(r'=|\\approx', m[1]) else m[1]).replace(*((r'\dfrac', r'\tfrac') if i == '5.199' else ('', ''))) + r'\)', dl[j])
    return ''.join(dl)


def ga(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [ga(x, f) for x in o]
    if isinstance(o, dict):
        return {a: (b if a in SKIP or a.startswith('famil') else ga(b, f)) for a, b in o.items()}
    return o


def main():
    for bank in ('fy1', 'fy2'):
        k = Kortbyte(bank)
        n = 0
        for i in list(k.Q):
            q = k.kopia(i)
            if q.get('historisk'):
                continue
            ny = dict(q, s=facit(q.get('s')))
            if q.get('spelDelar'):
                ny['spelDelar'] = [dict(d, s=facit(d['s'])) if 's' in d else d for d in q['spelDelar']]
            ny = ga(ny, lambda s: lopande(i, s))
            if ny != q:
                k.byt(ny)
                n += 1
        print(bank, n)
        k.spara('--skriv' in sys.argv)
    if '--visa' in sys.argv:
        for a, b in UNIK.items():
            u = sorted(set(b))
            print('=====', a, len(b), len(u))
            print('\n'.join(x.replace('\n', ' ') for x in u))


if __name__ == '__main__':
    main()
