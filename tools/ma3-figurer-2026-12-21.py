r"""Ma3c: nya grafer i 3.363 och 3.511 (kvalitetslyftet fas 5, 2026-12-21).

3.363: derivatagrafen slutade i nollstället x = 3, så det syntes inte att derivatan blir positiv efteråt.
3.511: den tredje extrempunkten, vid x ≈ 2,2, låg utanför bilden.

  python -X utf8 tools/ma3-figurer-2026-12-21.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

VÄNSTER, HÖGER, ÖVRE, NEDRE = 48, 365, 24, 266


def graf(f, xr, yr, xsteg, ysteg, namn, etikett, etikett_vid, rutor_per_steg=2):
    """Rutnät med hjälplinjer, axlar, siffror och en kurva som klipps vid rutnätets kant."""
    def X(x):
        return VÄNSTER + (x - xr[0]) / (xr[1] - xr[0]) * (HÖGER - VÄNSTER)

    def Y(y):
        return NEDRE - (y - yr[0]) / (yr[1] - yr[0]) * (NEDRE - ÖVRE)

    def siffra(v):
        return str(v).replace('-', '−')
    ut = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 395 300" role="img" aria-label="{namn}" '
          'style="width:100%;max-width:395px;height:auto">'
          '<rect x="1" y="1" width="393" height="298" rx="10" fill="#fff" stroke="#E4E3E6"/>']
    n = round((xr[1] - xr[0]) / xsteg * rutor_per_steg)
    for i in range(n + 1):
        x = xr[0] + i * xsteg / rutor_per_steg
        ut.append(f'<line x1="{X(x):.1f}" y1="{ÖVRE}" x2="{X(x):.1f}" y2="{NEDRE}" stroke="#E4E3E6"/>')
        if i % rutor_per_steg == 0:
            ut.append(f'<text x="{X(x):.1f}" y="{NEDRE + 17}" text-anchor="middle" font-size="12" fill="#6B6670">{siffra(round(x))}</text>')
    for i in range(round((yr[1] - yr[0]) / ysteg) + 1):
        y = yr[0] + i * ysteg
        ut.append(f'<line x1="{VÄNSTER}" y1="{Y(y):.1f}" x2="{HÖGER}" y2="{Y(y):.1f}" stroke="#E4E3E6"/>')
        ut.append(f'<text x="{VÄNSTER - 7}" y="{Y(y) + 4:.1f}" text-anchor="end" font-size="12" fill="#6B6670">{siffra(y)}</text>')
    ut.append(f'<line x1="{VÄNSTER}" y1="{Y(0):.1f}" x2="{HÖGER}" y2="{Y(0):.1f}" stroke="#2B2527" stroke-width="1.5"/>'
              f'<line x1="{X(0):.1f}" y1="{ÖVRE}" x2="{X(0):.1f}" y2="{NEDRE}" stroke="#2B2527" stroke-width="1.5"/>'
              f'<text x="{HÖGER + 8}" y="{Y(0) + 4:.1f}" font-size="13" font-style="italic" fill="#2B2527">x</text>'
              f'<text x="{X(0):.1f}" y="16" text-anchor="middle" font-size="13" font-style="italic" fill="#2B2527">y</text>')
    punkter = [xr[0] + i * (xr[1] - xr[0]) / 400 for i in range(401)]
    d = ' '.join(f'{X(x):.1f} {Y(f(x)):.1f}' for x in punkter if yr[0] <= f(x) <= yr[1])
    ut.append(f'<path d="M {d}" fill="none" stroke="#2D70B3" stroke-width="2.5"/>'
              f'<text x="{X(etikett_vid[0]):.1f}" y="{Y(etikett_vid[1]):.1f}" font-size="13" fill="#2D70B3">{etikett}</text></svg>')
    return ''.join(ut)


NYA = {
    '3.363': graf(lambda x: (x + 1) * (x - 3), (-3, 5), (-6, 10), 1, 2,
                  'Graf till derivatan: en parabel som skär x-axeln vid x = −1 och x = 3 och ligger under axeln mellan dem.',
                  'y = f′(x)', (1.5, 6.4), 1),
    '3.511': graf(lambda x: x ** 2 * (x + 1) * (x - 3), (-2, 4), (-14, 10), 1, 2,
                  'Graf till f med två dalar och en topp mellan dem.', 'y = f(x)', (-1.05, 6.4)),
}


def main():
    k = Strangbyte('mato1')
    for uid, svg in NYA.items():
        q = k.kopia(uid)
        assert len(re.findall(r'<svg', q['t'])) == 1, uid
        q['t'] = re.sub(r'<svg.*?</svg>', lambda _: svg, q['t'], flags=re.S)
        k.byt(q)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
