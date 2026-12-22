"""Omgång 32 (kvalitetslyftet fas 5): formler i flervalskort skrivs med matematiktypsnitt.

Omgång 29 lämnade kort med svarsalternativ. Här byts fråga, facit, alternativ och kommentarer samtidigt, så att
samma uttryck ser likadant ut i hela kortet. Samma regler som i formler-i-text-2026-12-22.py.

    python -X utf8 tools/formler-i-alternativ-2026-12-22.py [--skriv] [--visa]
"""
import importlib.util, os, re, sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
spec = importlib.util.spec_from_file_location('fit', os.path.join(HÄR, 'formler-i-text-2026-12-22.py'))
fit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fit)

UPP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ˣʸⁿ', ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '-', '+', 'x', 'y', 'n']))
OP = {'+': '+', '−': '-', '·': '\\cdot ', '/': '/', '=': '=', '<': '\\lt ', '>': '\\gt ', '≤': '\\le ', '≥': '\\ge ',
      '≠': '\\neq ', '≈': '\\approx ', '→': '\\to ', '±': '\\pm '}
PAR = {'xy', 'ab', 'ke', 'xe', 'Ce', 'kx', 'ky', 'kt', 'rv', 'ax', 'bx', 'ay', 'by', 'bc', 'ac', 'uv', 'dx', 'hb', 'bh', 'pq', 'bi', 'Ax', 'Bx', 'xh'}
MR = ' \u00a0'
ORD = 'a-zA-ZåäöÅÄÖ'
TAL = re.compile(r'\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)(?:,\d+)?|\d+(?:,\d+)?')


class Tolk:
    """Läser det längsta uttrycket från en given plats: y′ = x + y, 2(a + b), x⁴/4, f′(2) = 0, √(x − 1)."""

    def __init__(self, s):
        self.s = s

    def upphojt(self, i):
        j = i
        while j < len(self.s) and self.s[j] in UPP:
            j += 1
        if j > i:
            t = ''.join(UPP[c] for c in self.s[i:j])
            return j, '^' + t if len(t) == 1 else '^{' + t + '}'
        if self.s[i:i + 1] == '^':
            if self.s[i + 1:i + 2] == '(' and (r := self.uttryck(i + 2)) and self.s[r[-1][0]:r[-1][0] + 1] == ')':
                return r[-1][0] + 1, '^{' + r[-1][1] + '}'
            if m := re.match(r'[−-]?(?:\d+|[a-z])', self.s[i + 1:]):
                return i + 1 + m.end(), '^{' + m[0].replace('−', '-') + '}'
        return i, ''

    def grupp(self, i):
        s = self.s
        if s[i:i + 1] != '(':
            return None
        ut, j = '', i + 1
        while True:
            r = self.uttryck(j)
            if not r:
                return None
            j, t = r[-1][:2]
            ut += t
            if s[j:j + 1] == ')':
                return j + 1, '(' + ut + ')'
            m = re.match(r'[;,][ \u00a0]?', s[j:])
            if not m:
                return None
            ut += ',\\,' if m[0][0] == ',' else ';\\,'
            j += m.end()

    def faktor(self, i):
        s = self.s
        if m := TAL.match(s, i):
            t = re.sub('[ \u00a0]', r'\\,', m[0]).replace(',', '{,}').replace('\\{,}', '\\,')
            j, u = self.upphojt(m.end())
            if s[j:j + 1] == '°' and s[j + 1:j + 2] not in 'CF':
                return j + 1, t + u + '^\\circ', False
            return j, t + u, bool(re.search('[a-z]', u))
        if s[i:i + 1] == '|' and (r := self.uttryck(i + 1)) and s[r[-1][0]:r[-1][0] + 1] == '|':
            j, u = self.upphojt(r[-1][0] + 1)
            return j, '|' + r[-1][1] + '|' + u, r[-1][2]
        if s[i:i + 1] == '∞':
            return i + 1, '\\infty', True
        if s[i:i + 1] == '√':
            if g := self.grupp(i + 1):
                return g[0], '\\sqrt{' + g[1][1:-1] + '}', True
            if m := TAL.match(s, i + 1) or re.compile('[a-z]').match(s, i + 1):
                return m.end(), '\\sqrt{' + re.sub('[ \u00a0]', r'\\,', m[0].replace(',', '{,}')) + '}', True
            return None
        if m := re.compile(r'\((−?\d+),(−?\d+)\)').match(s, i):   # punkten (2,7)
            return m.end(), '(' + (m[1] + ',\\,' + m[2]).replace('−', '-') + ')', False
        if g := self.grupp(i):
            j, u = self.upphojt(g[0])
            return j, g[1] + u, bool(re.search('[a-zA-Z]', re.sub(r'\\[a-z]+', '', g[1])))
        if m := re.compile(r'(sin|cos|tan|ln|lg)([²³]?)').match(s, i):
            j, u = m.end(), '^' + UPP[m[2]] if m[2] else ''
            if s[j:j + 1] and s[j:j + 1] in MR:
                j += 1
            elif s[j:j + 1].isalpha():
                return None   # orden tank och sina är inga funktioner
            if g := self.grupp(j):
                return g[0], '\\' + m[1] + u + g[1], True
            t, k = '', j
            while (f := self.faktor(k)) and not s.startswith(('sin', 'cos', 'tan', 'ln', 'lg', '('), k):
                k, t = f[0], t + f[1]
            return (k, '\\' + m[1] + u + (' ' if t[0].isalpha() else '') + t, True) if t else None
        m = re.compile('[' + ORD + ']+').match(s, i)
        if not m:
            return None
        o = m[0]
        if len(o) == 2 and o in PAR:
            if s[m.end():m.end() + 1] == '′':
                return m.end() + 1, o + '^{\\prime}', True
            j, u = self.upphojt(m.end())
            return j, o + u, True
        if len(o) != 1 or o in 'åäöÅÄÖ':
            return None
        j = m.end()
        n = 0
        while s[j:j + 1] and s[j:j + 1] in "′″'’":
            n += 2 if s[j] == '″' else 1
            j += 1
        if s[j:j + 1] and s[j:j + 1] in '₀₁₂₃':
            o += '_' + str('₀₁₂₃'.index(s[j]))
            j += 1
        o += '^{' + '\\prime' * n + '}' if n else ''
        if s[j:j + 1] == '(' and (n or o[0] in 'fghFGPyvsNTVAKHLO') and (g := self.grupp(j)):
            return g[0], o + g[1], True
        j, u = self.upphojt(j)
        return j, o + u, True

    def term(self, i):
        f = self.faktor(i)
        if not f:
            return None
        j, t, v = f
        while True:
            k = j
            if self.s[k:k + 1] and self.s[k] in MR and re.match(r'sin|cos|tan|ln|lg', self.s[k + 1:]) and not t.endswith('°'):
                k += 1
            if k == j and self.s[k:k + 1] and self.s[k].isdigit():
                return j, t, v
            f = self.faktor(k)
            if not f:
                return j, t, v
            if f[1][0].isalpha() and re.search(r'\\[a-z]+$', t):
                t += ' '
            j, t, v = f[0], t + f[1], v or f[2]

    def uttryck(self, i):
        """Alla möjliga slut: (plats, latex, har variabel, antal led)."""
        s, ut, t, v, n = self.s, [], '', False, 0
        if s[i:i + 1] and s[i:i + 1] in '−-':
            t, i = '-', i + 1
        elif s[i:i + 1] == '±':
            t, i = '\\pm ', i + 1
        while True:
            r = self.term(i)
            if not r:
                return ut
            i, t, v, n = r[0], t + r[1], v or r[2], n + 1
            ut.append((i, re.sub(r' (?=[\d(\\)=+-])', '', t), v, n))
            m = re.compile(r'[ \u00a0]?([+−·/=<>≤≥≠≈→±])[ \u00a0]?(−?)').match(s, i)
            if not m:
                return ut
            if (s[m.start()] in MR) != (s[m.start(1) + 1:m.start(1) + 2] in (' ', '\u00a0')):
                return ut   # "i −3" är ett tecken, ingen subtraktion
            t += OP[m[1]] + ('-' if m[2] else '')
            i = m.end()


def fri(s, i):
    f = s[:i]
    if f and re.search(r"[\w)′″'’²³⁴ˣⁿ°\]]$|[\d%][ \u00a0]$|[+−·/=<>≤≥≠≈→±^_|][ \u00a0]?$|[-–,]$", f):
        return False
    return not re.search(r'[a-z' + r'\)\]²³]\($', f)


def slut_ok(s, j):
    e = s[j:]
    return not re.match(r"[\w(²³⁴⁵⁶⁷⁸⁹⁰⁻ˣⁿ′″'’^_°%\[|]|[-–][" + ORD + r'\d]|[,.:]\d|[:.][a-zåäö]|[ \u00a0]?[+−·/=<>≤≥≠≈→±|]|[ \u00a0][²³]', e)


bytta = []
# det som tolken inte ser: (kurs, kort, gammalt, nytt)
HAND = [
    ('ma1', '1.1187', 'Det finns s² plattor', 'Det finns \\(s^2\\) plattor'),
    ('mato1', '3.1225', '2C kan', '\\(2C\\) kan'),
    ('mato1', '3.1225', ' C² kan', ' \\(C^2\\) kan'),
    ('mato1', '3.1225', 'C² kan', '\\(C^2\\) kan'),
    ('mato1', '1.870', 'πx²', '\\(\\pi x^2\\)'),
    ('mato1', '1.870', ' π', ' \\(\\pi\\)'),
    ('mato1', '1.870', '<p>π', '<p>\\(\\pi\\)'),
    ('mato1', '1.974', 'x = ±2', '\\(x=\\pm2\\)'),
    ('mato1', '1.974', 'x = ±1', '\\(x=\\pm1\\)'),
    ('mato1', '2.1157', 'Ln 5≈1,61', '\\(\\ln5\\approx1{,}61\\)'),
    ('mato1', '2.1157', '\\(Ln 5', '\\(\\ln5'),
    ('mato1', '2.1399', 'e^0,3 ≈ 1,35', '\\(e^{0{,}3}\\approx1{,}35\\)'),
    ('mato1', '2.1673', '<p>aˣ är', '<p>\\(a^x\\) är'),
    ('mato2', '4.576', 'cos(π/2) = 0', '\\(\\cos(\\pi/2)=0\\)'),
    ('mato2', '4.576', 'sin(π/2) = 1', '\\(\\sin(\\pi/2)=1\\)'),
    ('mato2', '4.576', 'e^(iπ) = −1', '\\(e^{i\\pi}=-1\\)'),
    ('mato2', '4.576', 'e^(i3π/2) = −i', '\\(e^{i3\\pi/2}=-i\\)'),
    ('mato2', '4.576', 'som inte är i.', 'som inte är \\(i\\).'),
    ('mato2', '2.645', 'x = ±1', '\\(x=\\pm1\\)'),
    ('mato2', '2.741', 'π/6 + πt/12', '\\(\\pi/6+\\pi t/12\\)'),
    ('mato2', '2.741', 'π/6 rad', '\\(\\pi/6\\) rad'),
    ('mato2', '2.741', 'π/12 rad', '\\(\\pi/12\\) rad'),
    ('mato2', '2.741', '2π/24 rad', '\\(2\\pi/24\\) rad'),
    ('mato2', '2.741', ' 2π rad', ' \\(2\\pi\\) rad'),
    ('mato2', '2.738', '−205π/180 = −41π/36', '\\(-205\\pi/180=-41\\pi/36\\)'),
    ('mato2', '2.738', '−205π/180 rad', '\\(-205\\pi/180\\) rad'),
    ('mato2', '2.743', '40π cm', '\\(40\\pi\\) cm'),
    ('mato2', '2.743', ' 8π cm', ' \\(8\\pi\\) cm'),
    ('mato2', '2.743', '20 · 2π/5 cm', '\\(20\\cdot2\\pi/5\\) cm'),
    ('mato2', '2.743', '72° = 2π/5 rad', '\\(72^\\circ=2\\pi/5\\) rad'),
    ('mato2', '2.743', 'är 2π/5 rad', 'är \\(2\\pi/5\\) rad'),
    ('matf1', '2.705', '7ᵏ − 1', '\\(7^k-1\\)'),
    ('matf1', '2.705', '7ᵏ + 6', '\\(7^k+6\\)'),
    ('matf1', '2.705', '7ᵏ⁺¹ − 1', '\\(7^{k+1}-1\\)'),
    ('matf1', '2.542', '3ᵏ', '\\(3^k\\)'),
    ('matf1', '2.574', '5ᵏ', '\\(5^k\\)'),
    ('matf1', '4.587', 'VL = 2x² men HL = 2x² + 2', 'Vänsterledet är \\(2x^2\\) men högerledet är \\(2x^2+2\\)'),
    ('matf1', '4.644', 'utan b.', 'utan \\(b\\).'),
    ('mato1', '3.617', 'Termen +x ger derivatan +1', 'Termen \\(+x\\) ger derivatan \\(+1\\)'),
    ('mato1', '2.771', 'ingår i f men', 'ingår i \\(f\\) men'),
    ('mato1', '2.1147', 'Ändringen i f delat', 'Ändringen i \\(f\\) delat'),
    ('mato1', '2.1176', 'Förändring i f delat', 'Förändring i \\(f\\) delat'),
    ('mato1', '2.1162', 'g har den större', '\\(g\\) har den större'),
    ('mato1', '2.1163', 'Konstanttermen 4 i f ', 'Konstanttermen 4 i \\(f\\) '),
    ('mato1', '1.951', 'nämnaren i f noll', 'nämnaren i \\(f\\) noll'),
    ('mato1', '3.1251', 'tangentens m-värde', 'tangentens \\(m\\)-värde'),
    ('mato1', '4.593', 'utan sidan c', 'utan sidan \\(c\\)'),
    ('mato1', '1.1185', 'Grafen till h ', 'Grafen till \\(h\\) '),
    ('mato1', '1.1185', 'Grafen till g ', 'Grafen till \\(g\\) '),
    ('ma1', '2.329', 'm är konstanttermen', '\\(m\\) är konstanttermen'),
    ('ma1', '1.98', 's = vt', '\\(s=vt\\)'),
    ('ma1', '1.926', 's = vt', '\\(s=vt\\)'),
    ('ma1', '1.170', 'A = lw', '\\(A=lw\\)'),
    ('ma1', '1.209', 'A = lb', '\\(A=lb\\)'),
    ('ma1', '1.37', 'E = Pt', '\\(E=Pt\\)'),
    ('ma1', '7.33', 'V = qt', '\\(V=qt\\)'),
    ('ma1', '1.98', 'Med v i m/s', 'Med \\(v\\) i m/s'),
    ('ma1', '7.33', 'V/q', '\\(V/q\\)'),
    ('ma1', '5.90', 'p-värdet', '\\(p\\)-värdet'),
    ('matf1', '4.636', 'r = ±3i', '\\(r=\\pm3i\\)'),
]


def formler(s):
    if re.search(r'GeoGebra|kommando|CAS|[Ss]kriv in |[Rr]ad \d|HL|VL', s):
        return s
    ut, i, tolk = '', 0, Tolk(s)
    while i < len(s):
        if (s[i] in '(−√|±-' or s[i].isalnum()) and fri(s, i):
            bra = [r for r in tolk.uttryck(i) if r[2] and slut_ok(s, r[0])]
            if bra:
                j, t, _, n = bra[-1]
                u = s[i:j]
                enkel = re.fullmatch(r'[a-zA-Z]', u) or fit.ENHET.match(u) or re.fullmatch(r'\([a-zA-Z]\)', u)
                m = re.fullmatch(r'(' + TAL.pattern + ')([a-zA-Z])', u)
                if not enkel and not (m and m[2] not in 'xytnzikrabpqhs'):
                    ut += '\\(' + t + '\\)'
                    bytta.append((u, t))
                    i = j
                    continue
        ut += s[i]
        i += 1
    return ut


def hand(s, kurs, uid):
    for _, _, gammal, ny in [h for h in HAND if h[:2] == (kurs, uid)]:
        d = fit.SKYDD.split(s) if '<' not in gammal and '\\(' not in gammal else [s]
        for i in range(0, len(d), 2):
            d[i] = d[i].replace(gammal, ny)
        s = ''.join(d)
    # 3 | n (delar) och integraler med gränserna 0 och 1
    d = fit.SKYDD.split(s)
    for i in range(0, len(d), 2):
        d[i] = re.sub(r'(?<!\S)([35]) \| n(?!\S)', r'\\(\1\\mid n\\)', d[i])
    s = ''.join(d)
    return re.sub(r'∫₀¹ (?:\\\((x(?:\^[23])?)\\\)) (?:\\\(dx\\\)|dx)', r'\\(\\int_0^1\1\\,dx\\)', s)


def rad(s, uid, alltid=False, extra=frozenset()):
    if not s or re.search('tangentbordsnotation|I svarsrutan', s):
        return s
    d = fit.SKYDD.split(s)
    for i in range(0, len(d), 2):
        x = d[i].replace('&lt;', '<').replace('&gt;', '>')
        # formler intill \(…\) eller <sup> är delar av ett större uttryck och lämnas
        fore = '§' if i and d[i - 1].startswith(('\\(', '<sup', '<sub', '</sup', '</sub', '<i>', '<em')) else ''
        eft = '§' if i + 1 < len(d) and d[i + 1].startswith(('\\(', '<sup', '<sub', '</i>', '</em')) else ''
        y = formler(x) if not re.match(r'[ \u00a0]?[+−·/=<>≤≥≠≈→±(²³]', x) or not fore else x
        if eft and re.search(r'[+−·/=<>≤≥≠≈→±(][ \u00a0]?$', x):
            y = x
        if y != x:
            b = fit.SKYDD.split(y)
            for j in range(0, len(b), 2):
                b[j] = b[j].replace('<', '&lt;').replace('>', '&gt;')
            d[i] = ''.join(b)
    return fit.segment(''.join(d), alltid, uid, extra)


def main():
    for kurs in ('ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, q in k.Q.items():
            if q.get('historisk') or 'program' in str(q.get('omr')) or q.get('omr') == 'kalkylblad':
                continue
            if re.search(r'kalkyl|cell|print\(|while |GeoGebra-kommando', str(q.get('t')) + str(q.get('s'))):
                continue
            delar = q.get('spelDelar') or []
            if not any(o.get('alternativ') for o in [q] + delar):
                continue
            q = k.kopia(uid)
            delar = q.get('spelDelar') or []
            hela = ' '.join(str(o.get(f) or '') for o in [q] + delar for f in ('t', 's', 'fraga'))
            hela += ' '.join(str(a.get(f) or '') for o in [q] + delar for a in o.get('alternativ') or [] if isinstance(a, dict) for f in ('txt', 'kommentar'))
            if re.search('[Pp]refix', hela):
                continue   # m = 10⁻³ är ett prefix, ingen variabel
            bok = fit.bokstaver(hela)
            for o in [q] + delar:
                for p in [o] + [a for a in o.get('alternativ') or [] if isinstance(a, dict)]:
                    for falt in ('t', 'spelIntro', 'fraga', 's', 'ledtrad', 'txt', 'kommentar'):
                        if p.get(falt):
                            p[falt] = hand(p[falt], kurs, uid)
            for o in [q] + delar:
                for falt in ('t', 'spelIntro', 'fraga', 's', 'ledtrad'):
                    if o.get(falt) and (q.get('alternativ') or o.get('alternativ')):
                        o[falt] = rad(o[falt], f'{kurs}:{uid} {falt}', True, bok)
                for a in o.get('alternativ') or []:
                    if not isinstance(a, dict):
                        continue
                    for falt in ('txt', 'kommentar'):
                        if a.get(falt):
                            ny = rad(a[falt], f'{kurs}:{uid} {falt}', True, bok)
                            if falt == 'txt':
                                for r in (o, q):
                                    if r.get('rättSvar') == a['txt']:
                                        r['rättSvar'] = ny
                                    elif isinstance(r.get('rättSvar'), list):
                                        r['rättSvar'] = [ny if v == a['txt'] else v for v in r['rättSvar']]
                            a[falt] = ny
            if q != k.Q[uid]:
                k.byt(q)
        print(kurs, end=': ')
        if '--visa' in sys.argv:
            for uid, q in k.nya.items():
                g = k.Q[uid]
                for o, p in zip([g] + (g.get('spelDelar') or []), [q] + (q.get('spelDelar') or [])):
                    for f in ('t', 'spelIntro', 'fraga', 's'):
                        if o.get(f) != p.get(f):
                            print('\n@', kurs, uid, f, '\n  ', o[f] if len(o[f]) < 300 else '…', '\n  ', p[f][:900], end='')
                    for a, b in zip(o.get('alternativ') or [], p.get('alternativ') or []):
                        if a != b:
                            print('\n@', kurs, uid, '\n  ', a.get('txt'), '{', a.get('kommentar'), '}\n  ', b.get('txt'), '{', b.get('kommentar'), '}', end='')
            print()
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
