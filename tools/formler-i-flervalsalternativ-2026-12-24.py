r"""Kvalitetslyftet omgång 252: formler i flervalsalternativ och kommentarer skrivs som matematik, precis som i frågan.

Namn på komponenter (R₁, L₂, M₁) och laddningar (+2e) är inte formler och står kvar.

    python -X utf8 tools/formler-i-flervalsalternativ-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BYT = {
    'fy1': {
        '3.605': [('vid t = 0', r'vid \(t=0\)')],
        '3.872': [('vid t = 0.', r'vid \(t=0\).')],
        '4.762': [('så F/m blir lika.', r'så kvoten \(\dfrac{F}{m}\) blir lika stor.'),
                  ('Tyngdkraften är tre gånger större, men även massan är tre gånger större. Kraft per kilogram blir samma.',
                   'Tyngdkraften är tre gånger så stor, men det är massan också. Kraften per kilogram blir lika stor.')],
        '4.806': [('Tyngdkraften mg ändras', r'Tyngdkraften \(mg\) ändras')],
        '4.838': [('(2r)² = 4r², så kraften', r'Avståndet i kvadrat blir \((2r)^2=4r^2\), så kraften')],
        '8.158d': [('kvoten U/I öka', r'kvoten \(\dfrac{U}{I}\) öka')],
        '8.170c': [('sätta mg lika', r'sätta \(mg\) lika')],
        '8.931': [('kvoten U/I större', r'kvoten \(\dfrac{U}{I}\) större'), ('räknas ut som U/I i', r'räknas ut som \(\dfrac{U}{I}\) i'),
                  ('Kvoten U/I är', r'Kvoten \(\dfrac{U}{I}\) är')],
    },
    'fy2': {
        '3.437': [('som Blv.', r'som \(Blv\).'), ('blir Blv.', r'blir \(Blv\).'), ('bli Blv.', r'bli \(Blv\).')],
        '3.488': [('qvB', r'\(qvB\)')],
        '4.515': [('rörelsemängden mv.', r'rörelsemängden \(mv\).')],
        '4.520': [('rörelsemängden mv,', r'rörelsemängden \(mv\),')],
        '6.326': [('när v = c', r'när \(v=c\)')],
    },
    'mato1': {'1.901': [('ger +5x,', r'ger \(+5x\),')]},
    'ma1': {'4.815': [('AC = BC = 5.', r'\(AC=BC=5\).'), ('AB = 6, inte 5.', r'\(AB=6\), inte 5.'), ('5² + 5² ≠ 6².', r'\(5^2+5^2\ne6^2\).'),
                      ('AC och BC är', r'\(AC\) och \(BC\) är')]},
}

if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            del_ = id_[-1] if id_[-1].isalpha() else ''
            q = k.kopia(id_[:-1] if del_ else id_)
            mal = next(d for d in q['spelDelar'] if d['etikett'] == del_) if del_ else q
            for gammalt, nytt in par:
                traff = 0
                for a in mal['alternativ']:
                    for falt in ('txt', 'kommentar'):
                        v = a.get(falt) or ''
                        if nytt in v:
                            traff += 1
                        elif gammalt in v:
                            a[falt] = v.replace(gammalt, nytt)
                            traff += 1
                            assert not (falt == 'txt' and a.get('ratt') and mal.get('rättSvar') == v), f'{id_}: rättSvar'
                assert traff, f'{id_}: saknar {gammalt}'
            k.byt(q)
        k.spara('--skriv' in sys.argv)
