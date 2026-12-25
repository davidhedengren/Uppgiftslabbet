r"""Kvalitetslyftet omgång 317: en ledtråd använder bara funktionsnamn som eleven har fått.

Frågor med bara en integral eller en kurva y = … har ingen funktion f eller F. Ledtråden inför därför
namnet ("Vilken funktion \(F\) har derivatan …?") eller frågar om y-värdet i stället.

    python -X utf8 tools/ledtradens-funktion-har-ett-namn-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# Kort där ledtråden börjar "Vilken funktion har derivatan …" och sedan använder F.
MED_F = '''3.11 3.17 3.95 3.101 3.113 3.123 3.315 3.318 3.623 3.624 3.625 3.714 3.715 3.738 3.765 3.766 3.839 3.946
3.966 3.1028'''.split()
NYA = {
    'mato1': {
        '2.60': (r"Vad är \(f(0)\) och \(f'(0)\)?", r"Kalla funktionen \(f(x)\). Vad är \(f(0)\) och \(f'(0)\)?"),
        '3.317': ('Vilken funktion har varje term som derivata?', r'Vilken funktion \(F\) har derivatan \(3x^2-2x+1\)?'),
        '3.149': (r"Vad säger \(A'(r)=0\) om \(V_0\)?", r'Vad blir \(V_0\) när areans derivata är 0?'),
        '3.1065': (r"Vad är arean när \(A'(x)=0\)?", 'Vad är arean när dess derivata är 0?'),
        '1.1220': (r'Räkna ut \(f(-1)\) och \(f(3)\).', r'Räkna ut \(y\) när \(x=-1\) och när \(x=3\).'),
        '1.1229': (r'Vad blir \(f(1+h)-f(1)\) när du utvecklar det?', r'Vad är \(y\) när \(x=1+h\)? Hur mycket har \(y\) ändrats från \(x=1\)?'),
        '1.1548': (r'Vad är \(f(2)\) och \(f(4)\)?', r'Vad är \(y\) när \(x=2\) och när \(x=4\)?'),
        '1.1549': (r'Skriv \(f(3)\) och \(f(1)\) med \(a\) kvar.', r'Skriv \(y\) för \(x=3\) och för \(x=1\) med \(a\) kvar.'),
        '1.1631': (r'Vad är \(f(3)\) och \(f(6)\)?', r'Vad är \(y\) när \(x=3\) och när \(x=6\)?'),
        '1.1635': (r'Räkna ut \(f(1)\) och \(f(2)\).', r'Räkna ut \(y\) när \(x=1\) och när \(x=2\).'),
        '1.1639': (r'Vad blir \(f(6)\)?', r'Vad blir \(y\) när \(x=6\)?'),
    },
    'ma1': {'2.251': (r'Där är \(f(x)=0\).', r'Där är \(y=0\).')},
}
for id_ in MED_F:
    NYA['mato1'][id_] = ('Vilken funktion har derivatan', r'Vilken funktion \(F\) har derivatan')


def byt(ledtrad, gammalt, nytt):
    if nytt in ledtrad:
        return ledtrad
    assert ledtrad.count(gammalt) == 1, (gammalt, ledtrad)
    return ledtrad.replace(gammalt, nytt)


if __name__ == '__main__':
    for kurs, kort in NYA.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ny = byt(q['ledtrad'], *par)
            if ny != q['ledtrad']:
                q['ledtrad'] = ny
                k.byt(q)
        print(kurs, end=' ')
        k.spara('--skriv' in sys.argv)
