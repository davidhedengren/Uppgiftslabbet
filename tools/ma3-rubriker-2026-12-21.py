r"""Ma3c: rubriker i facit som bara hade löptext (kvalitetslyftet fas 5, 2026-12-21).

Texten står i tools/ma3-rubriker-<område>-2026-12-21.txt, med samma format som tools/fy1-rubriker-2026-12-21.py. Dessutom:

  % + -1 - 3 +            teckentabell för f'(x) med nollställena −1 och 3. Raden för f(x) räknas ut ur tecknen
  % V r: + 2 -            samma sak för V'(r)

  python -X utf8 tools/ma3-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import glob
import importlib.util
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('fyrubriker', os.path.join(HÄR, 'fy1-rubriker-2026-12-21.py'))
fy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fy)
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
fy.rad_html = lambda rad, fig: teckentabell(rad[2:]) if rad.startswith('% ') else gammal_rad(rad, fig)


def main():
    arg = sys.argv[1:]
    visa = arg[arg.index('--visa') + 1:] if '--visa' in arg else []
    omr = [a for a in (arg[:arg.index('--visa')] if visa else arg) if not a.startswith('--')]
    filer = [os.path.join(HÄR, f'ma3-rubriker-{o}-2026-12-21.txt') for o in omr] or sorted(
        glob.glob(os.path.join(HÄR, 'ma3-rubriker-*-2026-12-21.txt')))
    k = fy.Strangbyte('mato1')
    for fil in filer:
        kort = fy.las(fil)
        print(os.path.basename(fil), len(kort))
        for uid, v in kort.items():
            k.byt(fy.bygg(k.kopia(uid), v))
            if uid in visa:
                print(k.nya[uid]['s'])
    k.spara('--skriv' in arg)


if __name__ == '__main__':
    main()
