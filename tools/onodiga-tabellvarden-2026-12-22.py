r"""Instruktionsrutan upprepar inte frågans egna värden och ger inte tabellvärden som delfrågan inte använder (omgång 23, 2026-12-22). Idempotent.

  python -X utf8 tools/onodiga-tabellvarden-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TABORT = {  # (id, del): början på de meningar som tas bort
    ('2.6', None): ['Mässingens densitet är 8,4', 'Vattnets densitet är 998'], ('2.107', None): ['Aluminiumets densitet'], ('2.108', None): ['Stålets densitet'],
    ('2.111', None): ['Blyets densitet'], ('2.113', None): ['Kopparns densitet'], ('2.116', None): ['Aluminiumets densitet'], ('2.165', None): ['Silvrets densitet'],
    ('2.51', None): ['Guldets densitet', 'Kopparns densitet'], ('2.7', None): ['Blyets densitet', 'Kopparns densitet', 'Aluminiumets densitet'],
    ('2.85', 'a'): ['Vattnets densitet'], ('7.36', 'b'): ['Luftens densitet'], ('9.95', 'c'): ['Viktfaktorn är'],
    ('7.144', 'a'): ['Vattnets specifika'], ('7.224', 'a'): ['Vattnets ångbildningsvärme'], ('6.508', 'b'): ['Luftens densitet'], ('6.508', 'c'): ['Luftens densitet'],
}
k = Kortbyte('fy1')
for (uid, del_), borjan in TABORT.items():
    q = k.nya.get(uid) or k.kopia(uid)
    for o in [next(d for d in q['spelDelar'] if d['etikett'] == del_)] if del_ else [q] + (q.get('spelDelar') or []):
        text = o.get('kgInstruktion')
        if not text:
            continue
        kvar = [m for m in re.split(r'(?<=\.)\s+(?=[A-ZÅÄÖ])', text) if not any(m.replace('\u00a0', ' ').startswith(b) for b in borjan)]
        if ' '.join(kvar) != text and len(kvar) < len(re.split(r'(?<=\.)\s+(?=[A-ZÅÄÖ])', text)):
            print(uid, o.get('etikett') or '-', '|', text, '→', ' '.join(kvar) or '(tom)', '|', re.sub('<[^>]+>', ' ', re.sub('<svg.*?</svg>', '', o.get('t') or '', flags=re.S))[-170:])
            if kvar:
                o['kgInstruktion'] = ' '.join(kvar)
            else:
                del o['kgInstruktion']
    k.byt(q)
k.spara('--skriv' in sys.argv)
