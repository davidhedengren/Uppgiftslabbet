"""Omgång 29 (kvalitetslyftet fas 5): formler i löpande text skrivs med matematiktypsnitt.

"Från f(18) = 5" blir "Från \\(f(18)=5\\)" i frågor, ledtrådar och facit i Ma1, Ma3c, Ma4 och Matf1.
Bara hela uttryck som tolkas utan tvekan byts: x = 3, 2x + 3, x², f(0), sin 60°, ln x, x > 0. När ett fält
innehåller ett sådant uttryck, eller redan har matematik, skrivs även ensamma små variabler så
(x, y, z, t, n och k alltid, andra bara när bokstaven redan står i fältets matematik).
Enheter (m², 1 m = 100 cm), kod, tabeller, figurer, kalkylark och svarsalternativ ändras inte.

    python -X utf8 tools/formler-i-text-2026-12-22.py [--skriv] [--visa kurs]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LT, GT = '\ue000', '\ue001'
S = '[ \u00a0]?'
NUM = r'(?:\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)|\d+)(?:,\d+)?'
POT = '[²³⁴⁵⁶⁷⁸⁹ⁿ]'
VAR = r"[a-zA-Zαβθπ](?![\wåäöÅÄÖ])"
LED = r'(?:' + NUM + ')?' + VAR.replace(r'(?![\wåäöÅÄÖ])', '') + r'(?![a-zåäöA-ZÅÄÖ0-9])' + POT + '?'
ARG = r'[−-]?(?:' + LED + '|' + NUM + r')(?:' + S + '[+−-]' + S + '(?:' + LED + '|' + NUM + '))*'
FN = r'[a-zA-Z][′\']{0,2}\(' + ARG + r'\)'
TRIG = r'(?:sin|cos|tan|ln|lg)(?:[²³])?' + r'(?:' + S + r'\(' + ARG + r'\)|[ \u00a0]' + LED + '|' + S + NUM + ')°?'
T = r'(?:' + TRIG + '|' + FN + '|' + LED + '|√' + NUM + '|√' + LED + '|' + NUM + '°?)'
T = '(?:' + NUM + S + TRIG + '|' + LED + '[ \u00a0]' + TRIG + '|' + T[3:]
TERM = T + '(?:' + S + '·' + S + T + '|/' + T + ')*'
SIDA = r'[−-]?' + TERM + '(?:' + S + '[+−]' + S + TERM + ')*'
REL = S + '[=<>≤≥≈≠' + LT + GT + ']' + S
UTTR = re.compile(r'(?<![\wåäöÅÄÖ])' + SIDA + '(?:' + REL + SIDA + ')*')
ENSAM = re.compile(r"(?<![\wåäöÅÄÖ])[a-hj-z](?![\wåäöÅÄÖ])")
ENHET = re.compile(r'^(?:m|s|h|g|l|W|V|A|J|N|K|C)[²³]?(?:/.*)?$')
SKYDD = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<pre[\s\S]*?</pre>|<code[\s\S]*?</code>|<kbd[\s\S]*?</kbd>'
                   r'|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[a-zA-Z/!][^>]*>)')
KLAR = {'²': '^2', '³': '^3', '⁴': '^4', '⁵': '^5', '⁶': '^6', '⁷': '^7', '⁸': '^8', '⁹': '^9', 'ⁿ': '^n',
        '−': '-', '·': '\\cdot ', '≤': '\\le ', '≥': '\\ge ', '≈': '\\approx ', '≠': '\\neq ', '<': '\\lt ',
        '>': '\\gt ', LT: '\\lt ', GT: '\\gt ', '°': '^\\circ', '′': "'", 'α': '\\alpha ', 'β': '\\beta ',
        'θ': '\\theta ', 'π': '\\pi '}
bytta = []


def latex(u):
    u = re.sub(r'(\d)[ \u00a0](?=\d{3}(?!\d))', r'\1\\,', u)
    u = re.sub(r'(\d),(?=\d)', r'\1{,}', u)
    u = re.sub(r'√(' + r'\d+(?:\{,\}\d+)?|[a-zA-Z])', r'\\sqrt{\1}', u)
    u = u.replace(' ', '').replace('\u00a0', '')
    u = re.sub(r'(sin|cos|tan|ln|lg)', r'\\\1 ', u)
    u = ''.join(KLAR.get(c, c) for c in u)
    u = re.sub(r'(\\(?:sin|cos|tan|ln|lg)) (?=[\d(\\^])', r'\1', u)
    return re.sub(r' (?=[\d(\\)=+-]|$)', '', u).strip()


def giltig(u, fore, efter):
    """Uttrycket ska stå fritt i texten och innehålla en variabel och något mer än den."""
    kal = re.sub(r'sin|cos|tan|ln|lg', '', u)
    if not re.search('[a-zA-Zαβθ]', kal) and not re.search(r'(sin|cos|tan|ln|lg)', u):
        return False
    f, e = fore.rstrip(' \u00a0'), efter.lstrip(' \u00a0')
    if f and (f[-1] in '^_/·=+−*÷√×≈<>≤≥±:|\'' + LT + GT and not f.endswith('Svar:')) or fore.endswith(('(', '-', '–')) and not efter.startswith(')'):
        if not f.endswith(':'):
            return False
    if re.search(r'[\d,][ \u00a0]?$', fore) and re.search(r'\d[ \u00a0]?$', fore):
        return False
    if e and e[0] in '^_/·=+−*÷√×≈<>≤≥±²³|°(' + LT + GT and not (e[0] == '(' and efter[0] in ' \u00a0') and not (e[0] == '°' and re.match('°[CF]', e)):
        return False
    if efter[:1] in ('-', '–', '%') and re.match(r'[-–%]\d', efter) or efter[:1] == '(' or efter[:1] == '[':
        return False
    if re.match(r'-[a-zåäö]', efter) and re.search(r'\d$', u) or re.match(r'[.:][a-zåäö]', efter) or fore.endswith('^('):
        return False
    if re.match(r',\d', efter) or fore.endswith('¤') or efter.startswith('¤'):
        return False
    if ENHET.match(u) or 'W·s' in u or re.match(r'^' + NUM + r'[ \u00a0]', u) and re.match(r'^' + NUM + r'[ \u00a0][a-zA-Z]', u):
        return False
    if re.match(r'[\w\u1d2c-\u1d6a\u141f]', efter):
        return False
    if efter[:1] and efter[0] in 'ˣʸⁿ⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉' or fore[-1:] and fore[-1] in 'ˣʸⁿ⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹':
        return False
    if fore.endswith('(') and (re.search(r'[\w)\]]\($', fore) or re.match(r'\)[\w(²³⁴⁵⁶⁷⁸⁹ⁿ^·/]|\)[ \u00a0][·+−=/]', efter) or re.search(r'[·+−=/][ \u00a0]?\($', fore)):
        return False
    if re.fullmatch(r'[a-zA-Zαβθπ]', u):
        return False
    m = re.fullmatch('(' + NUM + ')([a-zA-Z])', u)
    if m and m.group(2) not in 'xytnzik':
        return False
    if re.search(r'^[a-h]\)', u) or re.match(r'^[A-Z]\d', u):
        return False
    return True


def bokstaver(txt):
    matte = re.sub(r'\\[a-zA-Z]+', ' ', ' '.join(x for x in SKYDD.split(txt)[1::2] if x.startswith(('\\(', '\\['))))
    return set(re.findall(r'(?<![a-zA-Z])[a-zA-Z](?![a-zA-Z])', matte))


def segment(txt, alltid, uid, extra=frozenset()):
    if re.search('tangentbordsnotation|I svarsrutan', txt):
        return txt   # visar hur man skriver på tangentbordet
    delar = SKYDD.split(txt)
    har = [False]

    def text(i, s):
        s = s.replace('&lt;', LT).replace('&gt;', GT)
        gr_f = '¤' if i and delar[i - 1].startswith(('\\(', '<sup', '<sub', '</sup', '</sub', '<i', '<em')) else ''
        gr_e = '¤' if i + 1 < len(delar) and delar[i + 1].startswith(('\\(', '<sup', '<sub', '</i', '</em')) else ''
        ut, pos = '', 0
        if re.search(r'GeoGebra|kommando|CAS|[Ss]kriv in ', s):
            return s.replace(LT, '&lt;').replace(GT, '&gt;')
        for m in UTTR.finditer(s):
            u = m.group(0)
            if giltig(u, gr_f + s[:m.start()], s[m.end():] + gr_e):
                bytta.append((uid, u, '\\(' + latex(u) + '\\)', s[max(0, m.start() - 22):m.end() + 18]))
                ut += s[pos:m.start()] + '\\(' + latex(u) + '\\)'
                pos = m.end()
                har[0] = True
        return (ut + s[pos:]).replace(LT, '&lt;').replace(GT, '&gt;')
    nya = [d if i % 2 else text(i, d) for i, d in enumerate(delar)]
    ut = ''.join(nya)
    if har[0] or alltid or '\\(' in ut:
        d2 = SKYDD.split(ut)
        matte = re.sub(r'\\[a-zA-Z]+', ' ', ' '.join(x for x in d2[1::2] if x.startswith(('\\(', '\\['))))
        finns = set(re.findall(r'(?<![a-zA-Z])[a-zA-Z](?![a-zA-Z])', matte)) | set(extra)
        for x, y in re.findall(r'(?<!\bi )\b([a-h]) och ([a-h])\b', re.sub(r'\\[()]|<[^>]+>', '', ut)):
            if x in finns or y in finns:
                finns |= {x, y}
        for i in range(0, len(d2), 2):
            s = d2[i]

            def g(m):
                f, e = s[:m.start()], s[m.end():]
                b = m.group(0)
                if re.search(r'(?:sin|cos|tan|ln|lg|lim)[²³]?[ \u00a0]$', f) or e.startswith('&') or re.match(r'\.[a-z]', e):
                    return b
                if b not in 'xyztnk' and (b not in finns or b in 'mslgh' and re.search(r'^[ \u00a0]?$|till $|från $|Från $', f) or b in 'mslgh' and (e.startswith(' till') or re.search(r'(?<!uttryckt)(?<!ändringen) i $|enheten $', f))
                                          or b in 'abcdefgh' and re.search(r'(?:^|[ \u00a0(])(?:[iI]|[Dd]el|[Uu]ppgift|[Dd]eluppgift|[Aa]lternativ|[Ss]varet|[Ff]råga)[ \u00a0]$', f)):
                    return b
                if b in 'abcdefgh' and re.search(r'\bi [a-h] och $', f):
                    return b
                if re.search(r'GeoGebra|kommando|CAS|[Ss]kriv in ', s):
                    return b
                if not f and i and d2[i - 1].startswith(('\\(', '<sup', '<sub', '<i', '<em')):
                    return m.group(0)
                if not e and i + 1 < len(d2) and d2[i + 1].startswith(('\\(', '<sup', '<sub', '</i', '</em')):
                    return m.group(0)
                if re.search(r'[\d^_/·=+−*÷√×≈≤≥±°(;<>][ \u00a0]?$', f) or f.endswith(('-', '–', '’', "'", ':')):
                    return m.group(0)
                if re.match(r'[ \u00a0]?[<>\^_/·=+−*÷√×≈≤≥±°²³⁴(\[;]|&|\'|′|-(?=\d)|\)', e):
                    return m.group(0)
                return '\\(' + m.group(0) + '\\)'
            d2[i] = ENSAM.sub(g, s)
        ut = ''.join(d2)
    return ut


def main():
    skriv = '--skriv' in sys.argv
    for kurs in ('ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, q in k.Q.items():
            if q.get('historisk') or q.get('omr') in ('programmering', 'kalkylblad') or 'program' in str(q.get('omr')):
                continue
            if re.search(r'kalkyl|cell|print\(|while |GeoGebra-kommando', str(q.get('t')) + str(q.get('s'))):
                continue
            q = k.kopia(uid)
            alt = bool(q.get('alternativ'))
            for o in [q] + (q.get('spelDelar') or []):
                for falt in ('t', 'spelIntro', 'fraga', 's', 'ledtrad'):
                    if not o.get(falt) or alt and falt in ('t', 's'):
                        continue
                    o[falt] = segment(o[falt], False, kurs + ':' + uid + ' ' + falt)
            for hel, del_ in (('s', 's'), ('t', 'fraga'), ('t', 'spelIntro'), ('t', 't')):
                if alt or not q.get(hel):
                    continue   # delen får samma bokstäver som matematik som hela uppgiften
                for o in (q.get('spelDelar') or []) + ([q] if del_ == 'spelIntro' else []):
                    if o.get(del_):
                        o[del_] = segment(o[del_], True, kurs + ':' + uid + ' ' + del_, bokstaver(q[hel]))
            k.byt(q)
        print(kurs, end=': ')
        k.spara(skriv)


if __name__ == '__main__':
    main()
    if '--visa' in sys.argv:
        import collections
        c = collections.Counter(re.sub(r'\d+', '#', b[1]) for b in bytta)
        print(len(bytta), len(c))
        for uid, a, b, runt in bytta:
            print(uid, '|', a, '|', b, '|', runt)
