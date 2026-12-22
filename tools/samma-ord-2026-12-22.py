r"""Facit och ledtrådar använder samma ord som frågan för föremålet (omgång 25, 2026-12-22). Idempotent.

  python -X utf8 tools/samma-ord-2026-12-22.py [--skriv]

Frågan talar om en backe eller ramp medan facit skrev "längs planet"; en kloss blev en låda, ett rep ett snöre.
Dessutom får sex kärnor i Fy1 heta vid sitt namn i stället för "en kärna" och "en nuklid".
"""
import json
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LUTNING = '3.716 4.104 4.491 4.846 4.851 5.211 4.652 5.496 4.485 4.486 4.490 4.578 4.584 4.585 4.586 4.587 4.590 4.594 4.601 4.609 4.618 4.619 4.623 4.624 4.625 4.629 4.633 4.634 4.635 4.845 4.848 4.850 3.635 3.673 3.674 3.675 3.715 3.718 4.1190 4.1196 4.1198 4.1202 4.1203 4.1204 4.1210 4.1445 4.1446'.split()
LUTORD = [('längs planet', 'längs {0}'), ('vinkelrätt mot planet', 'vinkelrätt mot {0}'), ('Vinkelrätt mot planet', 'Vinkelrätt mot {0}'), ('Normalkraft på planet', 'Normalkraft från {0}'),
          ('Friktionsfritt plan:', 'Friktionsfri {1}:'), ('friktionsfritt plan:', 'friktionsfri {1}:'), ('Friktion på lutande plan:', 'Friktion i {0}:')]
BYT = {
    'fy1': {
        **{i: [('när lådan glider uppför', 'när klossen glider uppför')] for i in ('4.393', '4.319', '4.613')},
        '4.565': [('Vilka lådor skjuts', 'Vilka klossar skjuts')],
        '5.201': [('höjs varje blocks tyngdpunkt', 'höjs tyngdpunkten hos varje kloss'), ('höjs varje block?', 'höjs varje kloss?'), ('Det nedersta blocket', 'Den nedersta klossen'), ('Fler block', 'Fler klossar'),
                  ('Fem block', 'Fem klossar'), ('tio block', 'tio klossar'), ('så många block', 'så många klossar')],
        '5.527': [('sänks varje blocks tyngdpunkt', 'sänks tyngdpunkten hos varje kloss'), ('sänks varje block?', 'sänks varje kloss?'), ('ligger blockens tyngdpunkter', 'ligger klossarnas tyngdpunkter'), ('det nedersta blockets', 'den nedersta klossens'),
                  ('som det nedersta', 'som den nedersta')],
        '5.80': [('bromsar klossen sedan', 'bromsar blocket sedan')],
        '4.111': [('i hela snöret', 'i hela vajern')],
        '4.147': [('Snörkraft uppåt', 'Spännkraft från repet uppåt')],
        '4.671': [('i hela snöret', 'i hela repet')],
        '5.172': [('tyngdkraften och snörkraften', 'tyngdkraften och kraften från repet')],
        **{i: [('Jämntjock balk:', 'Jämntjock planka:')] for i in ('4.243', '4.253', '4.254', '4.875')},
        '8.40': [('Blir det totala motståndet större', 'Blir den totala resistansen större')],
        '8.86': [('all ström genom motståndet', 'all ström genom resistorn')],
        '8.131': [('Hur stort är motståndet i hela kretsen', 'Hur stor är resistansen i hela kretsen')],
        '9.168': [('med vävnadens massa', 'med kroppsdelens massa')],
        '2.87': [('Jämför med behållarens utrymme', 'Jämför med flaskans volym'), ('En fylld, stel och sluten behållare', 'En fylld och stängd glasflaska'), ('spräcka behållaren', 'spräcka flaskan')],
        '4.827': [('får den personen tillbaka', 'får det barnet tillbaka')],
        '5.500': [('Höjdökning längs rampen', 'Höjdökning längs backen')],
        '5.530': [('komposant längs rampen', 'komposant längs backen')],
        '9.232': [('En kärna har 16 nukleoner och bindningsenergin', 'En kärna av syre-16 har bindningsenergin')],
        '9.240': [('En kärna har 235 nukleoner och bindningsenergin', 'En kärna av uran-235 har bindningsenergin')],
        '9.236': [('En kärna har 2 protoner', 'En kärna av helium-4 har 2 protoner')],
        '9.239': [('En kärna har 92 protoner', 'En kärna av uran-238 har 92 protoner')],
        '9.18': [('En nuklid har halveringstiden 5 dygn', 'Vismut-210 har halveringstiden 5,0 dygn'), ('Ett preparat har aktiviteten', 'Ett preparat av ämnet har aktiviteten')],
        '9.85': [('En nuklid har halveringstiden 6,0 timmar', 'Teknetium-99m används inom sjukvården och har halveringstiden 6,0 timmar'), ('Ett preparat har aktiviteten', 'Ett preparat av ämnet har aktiviteten')],
    },
    'ma1': {'0.154': [('andel av tankens totala volym', 'andel av behållarens totala volym')]},
    'mato1': {'3.392': [('Öppen burk: bara', 'Öppen behållare: bara')]},
}

for kurs, kort in BYT.items():
    k = Kortbyte(kurs)
    if kurs == 'fy1':
        for uid in LUTNING:
            text = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', ' ', k.Q[uid]['t'], flags=re.S))
            ord_ = ('rampen', 'ramp') if re.search(r'\bramp', text) else ('backen', 'backe')
            kort.setdefault(uid, []).extend((g, n.format(*ord_)) for g, n in LUTORD)
    for uid, par in kort.items():
        q = k.kopia(uid)
        text = json.dumps(q, ensure_ascii=False)
        for g, n in par:
            hits = [m.group(0) for m in re.finditer(r'\s'.join(map(re.escape, g.split(' '))), text)]
            if not hits and n not in text and uid not in LUTNING:
                print('HITTAR INTE', uid, g)
            for h in set(hits):
                text = text.replace(h, n)
        q = json.loads(text)
        if q != k.Q[uid]:
            k.byt(q)
        rest = re.sub(r'<svg.*?</svg>', '', json.dumps([q['s'], q.get('ledtrad'), q.get('spelDelar')], ensure_ascii=False), flags=re.S)
        if uid in LUTNING and re.search(r'\b(planet|lutande plan|fritt plan)\b', rest):
            print('KVAR', uid, re.search(r'.{30}\b(planet|lutande plan|fritt plan)\b.{20}', rest).group(0))
    k.spara('--skriv' in sys.argv)
