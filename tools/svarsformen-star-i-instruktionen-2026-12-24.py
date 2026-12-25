r"""Kvalitetslyftet omgång 248: hur svaret skrivs står i instruktionen, inte i frågan.

    python -X utf8 tools/svarsformen-star-i-instruktionen-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

ROT = 'Skriv rötter med sqrt, till exempel sqrt(5) för √5.'

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv

    k = Kortbyte('mato2')
    q = k.kopia('1.45')
    q['spelIntro'] = '<p>Utveckla.</p>'
    for x in [q, *q['spelDelar']]:
        x['kgInstruktion'] = ROT
    k.byt(q)
    q = k.kopia('2.164')
    q['spelIntro'] = '<p>Derivera.</p>'
    for x in [q, *q['spelDelar']]:
        x['kgInstruktion'] = 'Skriv potenser med ^ och multiplikation med *.'
    # Delkort c var samma uppgift som 2.40 c, vilket introtexten dolde.
    ersatt(q, [('x^2+4', '3x^2+1'), (r'\frac{2x}{3x^2+1}', r'\frac{6x}{3x^2+1}')])
    q['rättSvar'][2] = r'\frac{6x}{3x^2+1}'
    k.byt(q)
    q = k.kopia('2.109')  # y-värdet efterfrågas redan i instruktionen
    q['spelIntro'] = '<p>Bestäm funktionens lodräta och vågräta asymptoter.</p>'
    k.byt(q)
    k.spara(skriv)

    k = Kortbyte('fy1')  # villkoret stod två gånger i delkort a
    q = k.kopia('5.400')
    ersatt(q, [('Hur långt har vikten fallit? Bortse från luftmotståndet.', 'Hur långt har vikten fallit innan den når madrassen?')])
    k.byt(q)
    k.spara(skriv)

    k = Kortbyte('matf1')
    q = k.kopia('4.520')
    ersatt(q, [(r'Bestäm \(k\) (per minut, fyra decimaler) och hur lång tid det tar för kulturen att bli 1 000 gånger så stor (minuter, en decimal).',
                r'Bestäm \(k\) och hur lång tid det tar för kulturen att bli 1 000 gånger så stor.')])
    q['kgInstruktion'] = r'Avrunda \(k\) till fyra decimaler och tiden till en decimal.'
    k.byt(q)
    k.spara(skriv)

    k = Kortbyte('ma1')
    q = k.kopia('5.142')
    ersatt(q, [('b) Svara på a i procent.', 'b) Ange sannolikheten i procent.')])
    k.byt(q)
    k.spara(skriv)
