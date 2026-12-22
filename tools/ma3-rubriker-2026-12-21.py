r"""Ma3c: rubriker i facit som bara hade löptext (kvalitetslyftet fas 5, 2026-12-21).

Texten står i tools/ma3-rubriker-<område>-2026-12-21.txt, med samma format som tools/fy1-rubriker-2026-12-21.py. Dessutom:

  % + -1 - 3 +            teckentabell för f'(x) med nollställena −1 och 3. Raden för f(x) räknas ut ur tecknen
  % V r: + 2 -            samma sak för V'(r)
  [G 4.253]               figur ur FACIT i tools/ma3-figurer-2026-12-21.py

  python -X utf8 tools/ma3-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import functools
import glob
import importlib.util
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('fyrubriker', os.path.join(HÄR, 'fy1-rubriker-2026-12-21.py'))
fy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fy)
KURS, NYCKEL = 'ma3', 'mato1'  # tools/ma4-rubriker-2026-12-21.py byter till ma4 och mato2
TYP = {'+-': r'\text{max}', '-+': r'\text{min}', '++': r'\text{terrass}', '--': r'\text{terrass}'}


def teckentabell(rad):
    f, x = 'f', 'x'
    if m := re.match(r'(\S+) (\S+): (.*)', rad):
        f, x, rad = m.groups()
    led = rad.split()
    tecken, noll = led[::2], led[1::2]
    assert set(tecken) <= {'+', '-'} and len(tecken) == len(noll) + 1, rad
    namn = f.replace('_', "'_") if '_' in f else f + "'"
    forlopp = []
    for i, t in enumerate(tecken):
        forlopp.append(r'\nearrow' if t == '+' else r'\searrow')
        if i < len(noll):
            forlopp.append(TYP[t + tecken[i + 1]])
    return (r'<div class="facit-matte">\[\begin{array}{c|' + 'c' * len(led) + '}' + x + ' & ' + ' & '.join(' & ' + fy.tex(n) for n in noll)
            + r' & \\ \hline ' + namn + '(' + x + ') & ' + ' & 0 & '.join(tecken) + r'\\ ' + f + '(' + x + ') & '
            + ' & '.join(forlopp) + r'\end{array}\]</div>')


gammal_rad = fy.rad_html


@functools.lru_cache
def figurmodul(kurs):
    s = importlib.util.spec_from_file_location(kurs + 'figurer', os.path.join(HÄR, f'{kurs}-figurer-2026-12-21.py'))
    figurer = importlib.util.module_from_spec(s)
    s.loader.exec_module(figurer)
    return figurer


def rad_html(rad, fig):
    if rad.startswith('% '):
        return teckentabell(rad[2:])
    if m := re.fullmatch(r'\[G (\S+)\]', rad):
        return '<p><span class="fig">' + figurmodul(KURS).FACIT[m[1]] + '</span></p>'
    return gammal_rad(rad, fig)


fy.rad_html = rad_html


def main():
    arg = sys.argv[1:]
    visa = arg[arg.index('--visa') + 1:] if '--visa' in arg else []
    omr = [a for a in (arg[:arg.index('--visa')] if visa else arg) if not a.startswith('--')]
    filer = [os.path.join(HÄR, f'{KURS}-rubriker-{o}-2026-12-21.txt') for o in omr] or sorted(
        glob.glob(os.path.join(HÄR, f'{KURS}-rubriker-*-2026-12-21.txt')))
    k = fy.Strangbyte(NYCKEL)
    for fil in filer:
        kort = fy.las(fil)
        print(os.path.basename(fil), len(kort))
        for uid, v in kort.items():
            q = k.kopia(uid)
            if '[G ' in repr(v):  # figuren från en tidigare körning byts mot den nya
                q['s'] = re.sub(r'<p><span class="fig"><svg.*?</svg></span></p>', '', q['s'], flags=re.S)
            k.byt(fy.bygg(q, v))
            if uid in visa:
                print(k.nya[uid]['s'])
    k.spara('--skriv' in arg)


if __name__ == '__main__':
    main()
