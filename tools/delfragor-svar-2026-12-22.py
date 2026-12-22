r"""En delfråga som rättades mot fel svar och en dold dubblett (kvalitetslyftet fas 5, omgång 21, 2026-12-22). Idempotent.

Fy1 9.98 a frågar efter dosen på en vecka men delfrågan rättades mot dygnsdosen.
Ma4 3.190 b var samma integral som 3.75 a.

  python -X utf8 tools/delfragor-svar-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def main():
    f = Kortbyte('fy1')
    q = f.kopia('9.98')
    a = q['spelDelar'][0]
    assert a['fraga'] == 'Vilken dos blir det på en vecka?'
    a['s'] = re.sub(r'(<strong>Svar:</strong>\s)6,58(?=\s)', r'\g<1>46,0', a['s'])
    assert re.search(r'<strong>Svar:</strong>\s46,0\s', a['s'])
    a['rättSvar'] = q['rättSvar'][0]
    a['tolerans'] = 7 * 0.1643835616438356
    if a != f.Q['9.98']['spelDelar'][0]:
        f.byt(q)
    f.spara('--skriv' in sys.argv)

    m = Kortbyte('mato2')
    q = m.kopia('3.190')
    par = [(r'\int_0^\pi\sin x\,dx', r'\int_{\pi/6}^{\pi/2}\cos x\,dx'), (r'\int_0^2x^2dx', r'\int_0^2x^2\,dx'), (r'\frac{1}{x} dx', r'\frac{1}{x}\,dx'),
           (r'En primitiv funktion till \(\sin x\) är \(-\cos x\)', r'En primitiv funktion till \(\cos x\) är \(\sin x\)'),
           (r'\Big[-\cos x\Big]_0^\pi=1+1=2', r'\Big[\sin x\Big]_{\pi/6}^{\pi/2}=1-\frac12=\frac12'), (' b) 2 c)', r' b) \(\frac12\) c)')]
    b = q['spelDelar'][1]
    for a, n in par:
        for d in [q] + q['spelDelar']:
            for falt in ('t', 's', 'fraga'):
                if isinstance(d.get(falt), str):
                    d[falt] = d[falt].replace(a, n)
    b['s'] = b['s'].replace('<strong>Svar:</strong> 2</p>', r'<strong>Svar:</strong> \(\frac12\)</p>')
    q['rättSvar'][1] = 0.5
    q['ledtrad'] = '<p>Vilken funktion har integranden som derivata? Vad blir den vid den övre och den undre gränsen?</p>'
    if q != m.Q['3.190']:
        m.byt(q)
    m.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
