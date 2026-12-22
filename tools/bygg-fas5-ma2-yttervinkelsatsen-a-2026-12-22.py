r"""Kvalitetslyft fas 5, Ma2c: yttervinkelsatsen, första delen 3.02–3.173 (12 uppgifter, 2026-12-22).

Förut:
- Facit saknade rubriker eller hade rubriker utan matematik.
- Ekvationer löstes i ⇒-kedjor på en rad.
- 3.02 slutade vid \(x=23\) och räknade aldrig ut yttervinkeln \(69^\circ\) som frågan gällde.
- Uppgifterna utan figur hade ingen bild av vilka vinklar som är motstående.

Nu:
- Satsen står i rubriken: ”Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)”. Under den följer uppgiftens ekvation och en räkning per
  rad.
- Uppgifterna utan figur får en schematisk figur i facit (`fig_yttervinkel` i `tools/fas5_geo_hjalp.py`). Den visar
  triangeln med \(BC\) förlängd, de två motstående inre vinklarna i blått och yttervinkeln i orange med uppgiftens
  beteckningar.
- Där den tredje inre vinkeln söks står sidovinkelsambandet i en egen rubrik: ”Sidovinklar: \(v=180^\circ-72^\circ\)”.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-yttervinkelsatsen-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_yttervinkel  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'yttervinkelsatsen'
YV = r'Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)'


def u_3_02(g):
    return enkel(
        [li(r'Kalla den första motstående vinkeln \(x\). Yttervinkeln är då \(3x\)',
            fig_yttervinkel('x', '46°', '3x', label='Triangel med de motstående inre vinklarna x och 46 grader och '
                                                    'yttervinkeln 3x')),
         li(YV, mt(r'3x=x+46'), mt(r'2x=46'), mt(r'x=23')),
         li(r'Yttervinkeln är \(3x\)', mt(r'3\cdot23^\circ=69^\circ'))],
        'Yttervinkeln är 69°.')


def u_3_16(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(137^\circ=58^\circ+v\)',
            fig_yttervinkel('58°', 'v', '137°', label='Triangel med yttervinkeln 137 grader och de motstående inre '
                                                      'vinklarna 58 grader och v')),
         li(r'Ta bort \(58^\circ\) från båda leden', mt(r'v=137^\circ-58^\circ'), mt(r'v=79^\circ'))],
        '79°.')


def u_3_32(g):
    return enkel(
        [li(r'Kalla den mindre vinkeln \(x\). Den större är \(x+22^\circ\)',
            fig_yttervinkel('x', 'x + 22°', '128°', label='Triangel med de motstående inre vinklarna x och x plus 22 '
                                                          'grader och yttervinkeln 128 grader')),
         li(YV, mt(r'x+(x+22)=128'), mt(r'2x+22=128'), mt(r'2x=106'), mt(r'x=53')),
         li(r'Den större vinkeln är \(x+22^\circ\)', mt(r'53^\circ+22^\circ=75^\circ'))],
        'Vinklarna är 53° och 75°.')


def u_3_46(g):
    return enkel(
        [li(r'Vinklarna \(36^\circ\) och \(74^\circ\) är motstående till yttervinkeln vid det tredje hörnet',
            fig_yttervinkel('36°', '74°', 'y', label='Triangel med de inre vinklarna 36 och 74 grader och yttervinkeln '
                                                     'y vid det tredje hörnet')),
         li(r'Yttervinkelsatsen: \(y=36^\circ+74^\circ\)', mt(r'y=110^\circ'))],
        '110°.')


def u_3_68(g):
    return enkel(
        [li(r'Kalla den minsta vinkeln \(x\). Den andra motstående är \(x+24^\circ\) och yttervinkeln \(3x\)',
            fig_yttervinkel('x', 'x + 24°', '3x', 'v', label='Triangel med de motstående inre vinklarna x och x plus 24 '
                                                             'grader, yttervinkeln 3x och den inre vinkeln v')),
         li(YV, mt(r'3x=x+(x+24)'), mt(r'3x=2x+24'), mt(r'x=24')),
         li(r'Den andra motstående vinkeln och yttervinkeln', mt(r'x+24^\circ=48^\circ'), mt(r'3x=72^\circ')),
         li(r'Sidovinklar: \(v=180^\circ-72^\circ\)', mt(r'v=108^\circ'))],
        r'Triangelns vinklar är \(24^\circ\), \(48^\circ\) och \(108^\circ\).',
        ledtrad=r'Kalla den minsta vinkeln \(x\) och använd yttervinkelsatsen.')


def u_3_120(g):
    return enkel(
        [li(r'Vinklarna \(48^\circ\) och \(67^\circ\) är motstående till yttervinkeln',
            fig_yttervinkel('48°', '67°', 'y', label='Triangel med de inre vinklarna 48 och 67 grader och yttervinkeln '
                                                     'y vid det tredje hörnet')),
         li(r'Yttervinkelsatsen: \(y=48^\circ+67^\circ\)', mt(r'y=115^\circ'))],
        'Yttervinkeln är 115°.')


def u_3_127(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(128^\circ=\angle A+\angle B\)',
            p(r'Vinklarna vid \(A\) och \(B\) ligger inte intill yttervinkeln vid \(C\).'), mt(r'49^\circ+x=128^\circ')),
         li(r'Lös ut \(x\)', mt(r'x=128^\circ-49^\circ'), mt(r'x=79^\circ'))],
        r'\(x=79^\circ\)')


def u_3_154(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(x=\angle P+\angle Q\)',
            p(r'Vinklarna vid \(P\) och \(Q\) ligger inte intill yttervinkeln vid \(R\).'),
            mt(r'x=52^\circ+43^\circ'), mt(r'x=95^\circ'))],
        r'\(x=95^\circ\)')


def u_3_155(g):
    return enkel(
        [li(r'Kalla den mindre motstående vinkeln \(x\). Den andra är \(x+17^\circ\)',
            fig_yttervinkel('x', 'x + 17°', '128°', 'v', label='Triangel med de motstående inre vinklarna x och x plus 17 '
                                                               'grader, yttervinkeln 128 grader och den inre vinkeln v')),
         li(YV, mt(r'x+(x+17)=128'), mt(r'2x=111'), mt(r'x=55{,}5')),
         li(r'Den andra motstående vinkeln', mt(r'55{,}5^\circ+17^\circ=72{,}5^\circ')),
         li(r'Sidovinklar: \(v=180^\circ-128^\circ\)', mt(r'v=52^\circ'))],
        r'Vinklarna är \(52^\circ\), \(55{,}5^\circ\) och \(72{,}5^\circ\).')


def u_3_156(g):
    return enkel(
        [li(r'Yttervinkeln ligger vid \(M\). Motstående är \(35^\circ\) vid \(K\) och \(48^\circ\) vid \(L\)'),
         li(r'Yttervinkelsatsen: \(x=\angle K+\angle L\)', mt(r'x=35^\circ+48^\circ'), mt(r'x=83^\circ'))],
        r'\(x=83^\circ\)')


def u_3_172(g):
    return enkel(
        [li(r'Kalla den mindre vinkeln \(x\). Den andra är \(x+28^\circ\) och yttervinkeln \(3x\)',
            fig_yttervinkel('x', 'x + 28°', '3x', label='Triangel med de motstående inre vinklarna x och x plus 28 '
                                                        'grader och yttervinkeln 3x')),
         li(YV, mt(r'3x=x+(x+28)'), mt(r'3x=2x+28'), mt(r'x=28')),
         li(r'Den andra vinkeln är \(x+28^\circ\)', mt(r'28^\circ+28^\circ=56^\circ'))],
        'Vinklarna är 28° och 56°.')


def u_3_173(g):
    return enkel(
        [li(r'Kalla den mindre motstående vinkeln \(x\). Den andra är \(x+30^\circ\) och yttervinkeln \(4x\)',
            fig_yttervinkel('x', 'x + 30°', '4x', 'v', label='Triangel med de motstående inre vinklarna x och x plus 30 '
                                                             'grader, yttervinkeln 4x och den inre vinkeln v')),
         li(YV, mt(r'4x=x+(x+30)'), mt(r'4x=2x+30'), mt(r'2x=30'), mt(r'x=15')),
         li(r'Den andra motstående vinkeln och yttervinkeln', mt(r'x+30^\circ=45^\circ'), mt(r'4x=60^\circ')),
         li(r'Sidovinklar: \(v=180^\circ-60^\circ\)', mt(r'v=120^\circ'))],
        r'Triangelns vinklar är \(15^\circ\), \(45^\circ\) och \(120^\circ\).',
        ledtrad=r'Kalla den mindre motstående vinkeln \(x\). Yttervinkeln blir då \(4x\) och den andra motstående '
                r'vinkeln \(x+30^\circ\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
