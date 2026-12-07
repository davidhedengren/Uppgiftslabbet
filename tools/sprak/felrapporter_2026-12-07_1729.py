"""Felrapporter från Kunskapsgymmet 2026-12-07 17:29. Logg: agent/FELRAPPORTER_2026-12-07_1729.md

- mato1 3.732: figuren ritas om med samma skala på axlarna (lärarens rapport).
- matf1 2.195: nytt facit enligt FACITMALL (elev: "dåligt facit").
- ma2 1.1140: miniräknare tillåten; facit visar divisionen (elev: "kräver räknare").
- matf1 1.717 b: svaret 0,9999872 låg så nära 1 att decimalsvar som 0,99 och 0,999 blev fel. Deluppgiften frågar
  nu efter minst en miss, 1 − 0,8^7 ≈ 0,790, och tränar fortfarande komplementhändelsen.
"""
import importlib.util
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(TOOLS / 'sprak'))
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, facit  # noqa: E402
from bank_ersatt_exakt import ersatt  # noqa: E402

spec = importlib.util.spec_from_file_location('omg1', TOOLS / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)


def hamta(bank, i):
    return next(q for q in bank if q['id'] == i)


def fix_3732(bank):
    q = dict(hamta(bank, '3.732'))
    f = lambda x: math.sqrt(max(0.0, 16 - x * x))
    Pl = Plot(0, 4.6, 0, 4.6, W=320, H=314)
    assert abs((Pl.W - Pl.ml - Pl.mr) - (Pl.H - Pl.mo - Pl.mb)) < 1e-9  # 1:1 mellan x och y
    Pl.axlar(xt=[0, 1, 2, 3, 4], yt=[0, 1, 2, 3, 4], xlabel='x', ylabel='y')
    Pl.fyll(f, lambda x: 0, 0, 4).kurva(f, 0, 4).punkt(0, 4).punkt(4, 0)
    svg = Pl.svg('Kvartscirkel med radien 4 i första kvadranten, från (0, 4) till (4, 0), med området under grafen skuggat')
    gammal = re.search(r'<svg[\s\S]*?</svg>', q['t']).group(0)
    q['t'] = q['t'].replace(gammal, svg)
    return O.rutnat(q)


def fix_2195(bank):
    q = dict(hamta(bank, '2.195'))
    assert 347 == 12 * 28 + 11
    q['s'] = facit([li(r'Största multipeln av 12 som är högst 347', al(r'12\cdot28=336', r'12\cdot29=348')),
                    li(r'Division med rest: \(347=12\cdot28+r\), där \(0\le r<12\)', mt(r'r=347-336=11')),
                    li('Skrivet som kongruens', mt(r'347\equiv11\pmod{12}'))],
                   r'\(11\)')
    q['ledtrad'] = '<p>Hur många hela tolvor ryms i 347? Resten är det som blir kvar.</p>'
    return O.olikheter(q)


def fix_1140(bank):
    q = dict(hamta(bank, '1.1140'))
    gammal = (r'<li><p class="facit-rubrik">Dela med \(-0{,}8\)</p><div class="facit-matte">\[C=-40\]</div></li>')
    assert q['s'].count(gammal) == 1
    q['s'] = q['s'].replace(gammal, li(r'Dela båda leden med \(-0{,}8\)', mt(r'C=\frac{32}{-0{,}8}=-40')))
    q['miniräknare'] = True
    return q


B_FRAGA = 'Hur stor är sannolikheten att hon missar mitten minst en gång?'


def fix_1717(bank):
    q = dict(hamta(bank, '1.717'))
    gammal_fraga = 'Hur stor är sannolikheten att hon träffar mitten minst en gång?'
    assert q['t'].count(gammal_fraga) == 1
    q['t'] = q['t'].replace(gammal_fraga, B_FRAGA)
    assert 78125 - 16384 == 61741 and abs(61741 / 78125 - (1 - 0.8 ** 7)) < 1e-15
    bfacit = facit([li(r'Komplementhändelsen: \(P(\text{minst en miss})=1-P(\text{ingen miss})\)',
                       p('Ingen miss betyder att alla sju pilarna träffar mitten.')),
                    li(r'Sju oberoende träffar har sannolikheten \(0{,}8^7\)',
                       al(r'1-0{,}8^7=1-\frac{16384}{78125}', r'=\frac{61741}{78125}\approx0{,}790'))],
                   r'\(\dfrac{61741}{78125}\approx0{,}790\)')
    q['s'] = re.sub(r'(<span class="facit-mark">b\)</span><div class="facit-arbete">)<div class="facit-v2 facit-stegvis">'
                    r'.*?</div>(</div></div><div class="facit-del"><span class="facit-mark">c\))',
                    lambda mo: mo.group(1) + bfacit + mo.group(2), q['s'], count=1, flags=re.S)
    assert '61741' in q['s'] and '78124' not in q['s'], 'b-facit byttes inte'
    q['rättSvar'] = list(q['rättSvar'])
    q['rättSvar'][1] = '61741/78125'
    delar = [dict(d) for d in q['spelDelar']]
    b = delar[1]
    assert b['etikett'] == 'b'
    b['fraga'] = B_FRAGA
    b['t'] = b['t'].replace(gammal_fraga, B_FRAGA)
    assert B_FRAGA in b['t']
    b['s'] = bfacit
    b['ledtrad'] = '<p>Vad är motsatsen till att missa minst en gång? Räkna ut den sannolikheten först.</p>'
    q['spelDelar'] = delar
    return q


def main():
    skriv = '--skriv' in sys.argv
    jobb = [('uppgiftermato1.js', [fix_3732]), ('uppgiftermatf1.js', [fix_2195, fix_1717]), ('uppgifterma2.js', [fix_1140])]
    for fil, fixar in jobb:
        src, bank = H.las(fil)
        nya = [fx(bank) for fx in fixar]
        for q in nya:
            print(fil, q['id'], 'ändrad')
        if skriv:
            ny = ersatt(src, {q['id']: q for q in nya}, ())
            (H.ROOT / fil).write_text(ny, encoding='utf-8', newline='')
    print('skrivet' if skriv else 'torrkörning')


if __name__ == '__main__':
    main()
