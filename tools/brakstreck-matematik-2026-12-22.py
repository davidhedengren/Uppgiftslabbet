#!/usr/bin/env python3
r"""Kvalitetslyftet omgång 46: snedstreck i formlerna i Ma1, Matf1, Ma3c och Ma4 blir bråkstreck.
\(\pi/6\) blir \(\dfrac{\pi}{6}\), \(\sin(x-\pi/3)\) blir \(\sin\left(x-\dfrac{\pi}{3}\right)\).
Samma formeltolk som omgång 45. Bråk i exponenter och inne i andra bråk behåller snedstrecket, liksom \(0/0\) och enheter.
Svarsalternativ och rättSvar ändras tillsammans.
python -X utf8 tools/brakstreck-matematik-2026-12-22.py [--skriv|--visa]   Idempotent."""
import importlib.util
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
_s = importlib.util.spec_from_file_location('brak45', HAR / 'brakstreck-fysik-2026-12-22.py')
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
from kortbyte import Kortbyte  # noqa: E402

T.HAND.update({
    'f(3)/f(1)': r'\dfrac{f(3)}{f(1)}', r'|\vec v|/|\vec u|': r'\dfrac{|\vec v|}{|\vec u|}', "P'=rP[1-P/K(t)]": r"P'=rP\left[1-\dfrac{P}{K(t)}\right]",
    "S'(t)=q_i c_i-q_u S(t)/V(t)": r"S'(t)=q_i c_i-q_u\dfrac{S(t)}{V(t)}", 'S(t)/V(t)': r'\dfrac{S(t)}{V(t)}', 'g(x)/f(x)': r'\dfrac{g(x)}{f(x)}',
    "f'(x)/f(x)": r"\dfrac{f'(x)}{f(x)}", r'f^{\prime}(x)/f(x)': r'\dfrac{f^{\prime}(x)}{f(x)}', '7!/5!': r'\dfrac{7!}{5!}', '8!/6!': r'\dfrac{8!}{6!}',
    r'|z|\,|1/z|=1': r'|z|\,\left|\dfrac{1}{z}\right|=1', '0/0': '0/0',
    r'\frac{1-i\sqrt3}{4}=\boxed{1/4-(\sqrt3/4)i}': r'\frac{1-i\sqrt3}{4}=\boxed{\frac14-\frac{\sqrt3}{4}i}'})
# Enheter som är skrivna med bokstäver i formeln, och kort där snedstrecket är själva saken
KVAR = re.compile(r'\((?:m/s|km/h)\)|^(?:m/s|km/h)$|\\text\{[^{}]*\}(?:\^\{?\d\}?)?/\\text')
SKIP = {'id', 'omr', 'kap', 'typ', 'svarEnhet', 'svarFormat', 'svarEtiketter', 'etikett', 'rättSvar', 'kgInstruktion', 'tolerans'}
DEL = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<code[\s\S]*?</code>|<pre[\s\S]*?</pre>)')
MATTE = re.compile(r'\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]')


def formel(x, d):
    if not re.search(r'/|\|\\d?frac', x) or r'\Big' in x or KVAR.search(x):
        return x
    m = re.fullmatch(r"d([A-Za-z])/d([A-Za-z])", x)
    if m:
        return d + '{d' + m[1] + '}{d' + m[2] + '}'
    ny = T.formel(x, d)
    ny = re.sub(r'\}\{\[([^\[\]]*)\]\}', r'}{\1}', ny)
    # beloppsstreck lika höga som bråket
    return re.sub(r'(?<!left)(?<!right)\|(\\d?frac\{[^{}|]*\}\{[^{}|]*\})\|', r'\\left|\1\\right|', ny)


def text(s):
    dl = DEL.split(s)
    for j in range(0, len(dl), 2):
        dl[j] = MATTE.sub(lambda m: r'\(' + formel(m[1], r'\dfrac') + r'\)' if m[1] is not None else r'\[' + formel(m[2], r'\frac') + r'\]', dl[j])
    return ''.join(dl)


def ga(o):
    if isinstance(o, str):
        return text(o)
    if isinstance(o, list):
        return [ga(x) for x in o]
    if isinstance(o, dict):
        ny = {a: (b if a in SKIP or a.startswith('famil') else ga(b)) for a, b in o.items()}
        if o.get('alternativ') and isinstance(o.get('rättSvar'), str) and o['rättSvar'] in [a.get('txt') for a in o['alternativ']]:
            ny['rättSvar'] = text(o['rättSvar'])
        return ny
    return o


def main():
    for bank in ('ma1', 'matf1', 'mato1', 'mato2'):
        T.UNIK.clear()
        k = Kortbyte(bank)
        n = 0
        for i in list(k.Q):
            q = k.kopia(i)
            if q.get('historisk'):
                continue
            ny = ga(q)
            if ny != q:
                k.byt(ny)
                n += 1
        print(bank, n)
        k.spara('--skriv' in sys.argv)
        if '--visa' in sys.argv:
            for a, b in T.UNIK.items():
                u = sorted(set(b))
                print('=====', bank, a, len(b), len(u))
                print('\n'.join(x.replace('\n', ' ') for x in u))


if __name__ == '__main__':
    main()
