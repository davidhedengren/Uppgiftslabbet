"""Spännkraften heter F_s i alla fysikuppgifter (användarbeslut 2026-12-21, felrapport Fy1 4.896).

Läraren: ”Ändra alla uppgifter som har med spännkraft att göra, och kalla spännkraften F_s.”
Skriptet byter beteckningen i formler, löptext och figurtexter i de uppgifter som står i
tabellerna nedan. Varje uppgift är vald för hand efter genomläsning:

- S, S_1, S_A, S_x ...           -> F_s, F_{s1}, F_{sA}, F_{sx} ...
- T (bara där T är spännkraft)    -> F_s (T som temperatur, period eller tesla står kvar)
- F_S, F_{\\text{rep}}, F_{\\text{lina}}, F_{\\mathrm{vajer}}, F_{\\mathrm{tråd}}, F_{\\mathrm{snöre}}, F_k -> F_s
- F (bara där F är spännkraften, t.ex. v = sqrt(F/mu) och hisslinor) -> F_s

Utanför: kraftvektorkapitlet (numrerade krafter F_1, F_2 i vektoraddition), arbetsuppgifter med
W = F·s, kopplingar mellan fordon (4.1331, 4.1406) och F som resultant eller fjäderkraft.

Körning: python tools/fy-spannkraft-fs-2026-12-21.py [--skriv]. Utan --skriv visas bara ändringarna.
Skriptet är inte tänkt att köras två gånger på samma fil.
"""
import json
import os
import re
import sys

ROT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# ---------------------------------------------------------------- uppgifter
FY1_S = """4.451 4.52 4.66 4.71 4.86 4.91 4.96 4.97 4.106 4.111 4.126 4.452 4.401 4.135 4.139 4.141 4.405
4.143 4.147 4.149 4.160 4.172 4.173 4.415 4.437 4.439 4.239 4.240 4.241 4.242 4.418 4.258 4.259
4.419 4.260 4.421 4.264 4.284 4.446 4.292 4.293 4.557 4.558 4.559 4.560 4.561 4.566 4.567 4.568
4.569 4.570 4.571 4.572 4.574 4.575 4.596 4.632 4.643 4.648 4.649 4.650 4.651 4.655 4.656 4.657
4.659 4.661 4.667 4.668 4.669 4.715 4.299 4.454 5.128 4.313 4.315 4.316 4.317 4.671 4.672 4.673
4.674 5.573 4.636 4.637 4.638 4.639 4.640 4.641 4.642 4.646 4.625 4.1362 4.1366 4.896 4.1210
4.1148 4.1337 4.980 4.981 4.983 4.984 4.985 4.986 4.987 4.988 4.989 4.990 4.991 4.992 4.993 4.996
4.998 4.999 4.1000 4.1001 4.1004 4.1326 4.1328 6.733 4.1311 4.1323 4.1324""".split()
FY1_T = '4.244 4.500 4.511 4.603 4.629 5.78 8.482'.split()
FY1_NAMN = {
    '4.636': ['F_S'], '4.637': ['F_S'], '4.640': ['F_S'], '6.476': ['F_S'], '6.512': ['F_S'],
    '4.1155': ['F_{\\text{rep}}'], '4.1308': ['F_{\\text{rep}}'], '4.1151': ['F_{\\text{lina}}'],
    '4.1421': ['F_\\text{lina}'], '6.470': ['F_{\\mathrm{vajer}}'], '6.316': ['F_{\\mathrm{tråd}}'],
    '6.324': ['F_{\\mathrm{tråd}}'], '6.478': ['F_{\\mathrm{snöre}}'], '4.1154': ['F_k'],
}
FY1_F = '4.153 4.154 4.155 4.169 4.174 4.1403 4.1112 4.1144'.split()
FY1_SVG_T = ['6.316', '6.324']   # figurtexten ”T = ?”
FY1_HTML_T = ['6.280', '6.283']  # löptext med T=…<sub>

FY2_S = '1.12 2.43 1.103 1.104 1.107'.split()
FY2_T = ['3.532']
FY2_NAMN = {'2.505': ['F_S']}
FY2_F = '2.67 2.134 2.177 2.402 2.403 2.404 2.405 2.406 2.407 2.410 2.414 2.415 2.416 2.417 2.418 2.419 2.420 2.422'.split()

# ---------------------------------------------------------------- hjälp
MATH = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
SVG = re.compile(r'<svg.*?</svg>', re.S)
TXTBLOCK = re.compile(r'\\(?:text|mathrm|operatorname|textbf|rm)\s*\{[^{}]*\}|\\(?:mathrm|text|rm)\s+[A-Za-z]')


def fs_sub(sub):
    """Index efter s: '' -> F_s, '1' -> F_{s1}, '\\text{hiss}' -> F_{s,\\text{hiss}}."""
    if not sub:
        return 'F_s'
    if sub.startswith('\\'):
        return 'F_{s,' + sub + '}'
    return 'F_{s' + sub + '}'


def ersatt_symbol_i_matte(x, bokstav, tillatna=None):
    """Byt bokstav (S, T eller F) med valfritt index mot F_s i ett matteuttryck."""
    blank = TXTBLOCK.sub(lambda m: ' ' * len(m.group(0)), x)
    pat = re.compile(r'(?<!_\{)(?<!\^\{)(?<![A-Za-z\\_^])' + bokstav +
                     r'(?:_\{([^{}]*(?:\{[^{}]*\}[^{}]*)?)\}|_([A-Za-z0-9]))?(?![A-Za-zÀ-ÿ])')
    ut, pos = [], 0
    for m in pat.finditer(blank):
        a, b = m.span()
        orig = x[a:b]
        mm = re.fullmatch(bokstav + r'(?:_\{(.*)\}|_(.))?', orig)
        sub = mm.group(1) or mm.group(2) or ''
        if tillatna is not None and sub not in tillatna:
            continue
        ut.append(x[pos:a])
        ut.append(fs_sub(sub))
        pos = b
    ut.append(x[pos:])
    return ''.join(ut)


def i_matte(s, f):
    def r(m):
        if m.group(1) is not None:
            return '\\(' + f(m.group(1)) + '\\)'
        return '\\[' + f(m.group(2)) + '\\]'
    return MATH.sub(r, s)


SUBSIFFROR = {'₁': '1', '₂': '2', '₃': '3'}


def i_lopande_text(s, bokstav):
    """Byt ensam S (eller S₁) i löptext, utanför formler, figurer och taggar, mot \\(F_s\\)."""
    skydd = []

    def spara(m):
        skydd.append(m.group(0))
        return f'\x00{len(skydd) - 1}\x00'
    t = SVG.sub(spara, s)
    t = MATH.sub(spara, t)
    t = re.sub(r'<[^>]+>', spara, t)
    t = re.sub(r'(?<![A-Za-zÀ-ÿ0-9\x00])' + bokstav + r'([₁₂₃])?(?![A-Za-zÀ-ÿ0-9\x00])',
               lambda m: '\\(' + fs_sub(SUBSIFFROR.get(m.group(1) or '', '')) + '\\)', t)
    return re.sub(r'\x00(\d+)\x00', lambda m: skydd[int(m.group(1))], t)


def i_svg(s, bokstav):
    """Byt figurtexter som S, S₁, S<tspan>1</tspan>, S·sin α och T = ? mot F med index s."""
    def svg(msvg):
        def text(mt):
            attr, inner = mt.group(1), mt.group(2)
            fsz = re.search(r'font-size="([\d.]+)"', attr)
            sub = round(float(fsz.group(1)) * 0.77) if fsz else 10
            # S<tspan ...>1</tspan> (inte för F, där F<tspan>g</tspan> redan är en annan kraft)
            m = re.fullmatch(bokstav + r'(<tspan[^>]*>)([^<]*)(</tspan>)(.*)', inner, re.S)
            if m and bokstav != 'F':
                return f'<text{attr}>F{m.group(1)}s{m.group(2)}{m.group(3)}{m.group(4)}</text>'
            m = re.fullmatch(bokstav + r'([₁₂₃]?)((?:\s*[=·].*)?)', inner, re.S)
            if m:
                idx = SUBSIFFROR.get(m.group(1), '')
                return (f'<text{attr}>F<tspan baseline-shift="sub" font-size="{sub}">s{idx}</tspan>'
                        f'{m.group(2)}</text>')
            return mt.group(0)
        def alt(x):
            # Alt-texten skriver krafterna som Fg och Fmot, så spännkraften blir Fs.
            return re.sub(r'(?<![A-Za-zÀ-ÿ])S([₁₂₃]?)(?![A-Za-zÀ-ÿ])',
                          lambda m: 'Fs' + SUBSIFFROR.get(m.group(1), ''), x)
        ut = re.sub(r'<text([^>]*)>(.*?)</text>', text, msvg.group(0), flags=re.S)
        if bokstav == 'S':
            ut = re.sub(r'(aria-label=")([^"]*)(")', lambda m: m.group(1) + alt(m.group(2)) + m.group(3), ut)
            ut = re.sub(r'(<title>)([^<]*)(</title>)', lambda m: m.group(1) + alt(m.group(2)) + m.group(3), ut)
        return ut
    return SVG.sub(svg, s)


# Löptext som blandar formel och text skrivs om som formel innan bytet.
SARFALL = {
    '4.239': [('S(x) = 30(1 − x/3,0) N.', '\\(F_s(x)=30(1-x/3{,}0)\\) N.')],
    # Felrapport 4.896: repet till Elsa lutade fast texten säger vågrät kraft.
    # Repet blir vågrätt och Elsas båda armar når ned till det.
    '4.896': [('<line x1="310.0" y1="106.0" x2="370.0" y2="92.0" stroke="#203746" stroke-width="2"/>',
               '<line x1="303.0" y1="100.0" x2="379.0" y2="100.0" stroke="#203746" stroke-width="2"/>'),
              ('<line x1="381.9" y1="91.2" x2="398.1" y2="91.2" stroke="#203746" stroke-width="2.4"/>',
               '<line x1="390.0" y1="89.0" x2="379.0" y2="100.0" stroke="#203746" stroke-width="2.4"/>'
               '<line x1="390.0" y1="89.0" x2="382.0" y2="101.5" stroke="#203746" stroke-width="2.4"/>')],
    # Facitfiguren hade kvar indexet ”snöre”.
    '4.135': [('font-size="9">snöre</tspan>', 'font-size="9">s</tspan>')],
    '4.418': [('Jämvikt ger F_A − mg − S = 0, alltså', 'Jämvikt ger \\(F_A-mg-F_s=0\\), alltså')],
}


# Bokstäver som bytts men inte är spännkrafter, återställs efter bytet.
ATERSTALL = {
    # Magnetens sydpol S (svart text på vit halva) är ingen kraft.
    '4.135': [('fill="#2B2527">F<tspan baseline-shift="sub" font-size="10">s</tspan></text>',
               'fill="#2B2527">S</text>')],
}


def efterputs(x):
    """\\sqrt F och \\dfrac F\\mu utan klamrar tål inte ett index: lägg till klamrar."""
    fs = r'(F_(?:s|\{s[^{}]*\}))'
    x = re.sub(r'\\sqrt ' + fs, r'\\sqrt{\1}', x)
    x = re.sub(r'\\(d?frac) ' + fs + r'(\\[A-Za-z]+|[A-Za-z0-9])', r'\\\1{\2}{\3}', x)
    return x


def ersattningar(uid, cfg):
    """Returnerar en funktion som ändrar en sträng i uppgiften."""
    def f(s):
        n = s
        for gammal, ny in SARFALL.get(uid, []):
            n = n.replace(gammal, ny)
        if 'S' in cfg:
            n = i_matte(n, lambda x: ersatt_symbol_i_matte(x, 'S'))
            n = i_lopande_text(n, 'S')
            n = i_svg(n, 'S')
        if 'T' in cfg:
            n = i_matte(n, lambda x: ersatt_symbol_i_matte(x, 'T'))
        if 'F' in cfg:
            n = i_matte(n, lambda x: ersatt_symbol_i_matte(x, 'F', {'', '1', '2'}))
            n = i_svg(n, 'F')
        if 'SVG_T' in cfg:
            n = i_svg(n, 'T')
        if 'HTML_T' in cfg:
            n = n.replace('ger T=', 'ger F<sub>s</sub>=')
        for namn in cfg.get('NAMN', []):
            n = i_matte(n, lambda x, namn=namn: re.sub(re.escape(namn) + r'(?![A-Za-zÀ-ÿ_{])', 'F_s', x))
        n = efterputs(n)
        for gammal, ny in ATERSTALL.get(uid, []):
            n = n.replace(gammal, ny)
        return n
    return f


def konfig(s_ids, t_ids, namn, f_ids, svg_t=(), html_t=()):
    cfg = {}
    for i in s_ids:
        cfg.setdefault(i, {})['S'] = True
    for i in t_ids:
        cfg.setdefault(i, {})['T'] = True
    for i, ns in namn.items():
        cfg.setdefault(i, {})['NAMN'] = ns
    for i in f_ids:
        cfg.setdefault(i, {})['F'] = True
    for i in svg_t:
        cfg.setdefault(i, {})['SVG_T'] = True
    for i in html_t:
        cfg.setdefault(i, {})['HTML_T'] = True
    return cfg


def esc(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def objekt_span(raw, uid):
    """Start och slut för uppgiftens objekt i den råa filen (två formateringar förekommer)."""
    nyckel = f'"id": "{uid}",'
    if raw.count(nyckel) != 1:
        raise SystemExit(f'{uid}: id förekommer {raw.count(nyckel)} gånger')
    p = raw.index(nyckel)
    a2, a0 = raw.rfind('\n  {\n', 0, p), raw.rfind('\n{\n', 0, p)
    if a2 > a0:
        return a2, raw.index('\n  }', p)
    return a0, raw.index('\n}', p)


def behandla(fil, cfg, skriv, rapport):
    path = os.path.join(ROT, fil)
    raw = open(path, encoding='utf-8', newline='').read()
    bank = json.loads(raw[raw.index('['):raw.rindex(']') + 1])
    finns = {u['id'] for u in bank}
    saknas = set(cfg) - finns
    if saknas:
        raise SystemExit(f'{fil}: okända id {sorted(saknas)}')
    andrade = 0
    for u in bank:
        if u['id'] not in cfg:
            continue
        f = ersattningar(u['id'], cfg[u['id']])
        a, b = objekt_span(raw, u['id'])
        del_ = raw[a:b]
        ny = del_
        antal = 0

        def walk(o):
            nonlocal ny, antal
            if isinstance(o, dict):
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
            elif isinstance(o, str):
                n = f(o)
                if n != o:
                    eo, en = esc(o), esc(n)
                    k = ny.count(eo)
                    if k == 0:
                        if en in ny:
                            return  # identisk sträng redan bytt (t.ex. spelIntro = delkort)
                        raise SystemExit(f'{u["id"]}: hittar inte strängen')
                    ny = ny.replace(eo, en)
                    antal += k
                    rapport.append((fil, u['id'], o, n))
        walk(u)
        if antal == 0:
            rapport.append((fil, u['id'], None, None))
        raw = raw[:a] + ny + raw[b:]
        andrade += 1
    if skriv:
        open(path, 'w', encoding='utf-8', newline='').write(raw)
    return andrade


def main():
    skriv = '--skriv' in sys.argv
    rapport = []
    fy1 = konfig(FY1_S, FY1_T, FY1_NAMN, FY1_F, FY1_SVG_T, FY1_HTML_T)
    fy2 = konfig(FY2_S, FY2_T, FY2_NAMN, FY2_F)
    n1 = behandla('uppgifter.js', fy1, skriv, rapport)
    n2 = behandla('uppgifter2.js', fy2, skriv, rapport)
    print(f'Fy1: {n1} uppgifter, Fy2: {n2} uppgifter', '(skrivet)' if skriv else '(torrkörning)')
    if '--visa' in sys.argv:
        import difflib
        for fil, uid, o, n in rapport:
            if o is None:
                print(f'== {fil} {uid}: INGEN ÄNDRING')
                continue
            o2, n2_ = SVG.sub('', o), SVG.sub('', n)
            sm = difflib.SequenceMatcher(None, o2, n2_, autojunk=False)
            bitar = []
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op != 'equal':
                    bitar.append(f'{o2[max(0, i1 - 25):i2 + 10]!r} -> {n2_[max(0, j1 - 25):j2 + 10]!r}')
            sv_o = re.findall(r'<text[^>]*>(.*?)</text>', ''.join(SVG.findall(o)))
            sv_n = re.findall(r'<text[^>]*>(.*?)</text>', ''.join(SVG.findall(n)))
            sv = [f'{a} => {b}' for a, b in zip(sv_o, sv_n) if a != b]
            print(f'== {fil} {uid}: ' + ' | '.join(bitar[:6]) + (' | SVG: ' + '; '.join(sv) if sv else ''))


if __name__ == '__main__':
    main()
