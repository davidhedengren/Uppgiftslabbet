# -*- coding: utf-8 -*-
"""Omgång 103: en storhet har ett namn i hela fysiken.

Fy2 sade både period, periodtid och svängningstid, både egenlängd och vilolängd, och både magnetiskt flöde och magnetflöde.
Fy1 sade hävarm och vridmoment på fyra kort men momentarm och kraftmoment på alla andra.

Kör:  python -X utf8 tools/samma-storhet-samma-namn-2026-12-23.py [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 's', 'ledtrad', 'spelIntro', 'spelDelar', 'alternativ', 'kgInstruktion', 'rättSvar', 'svarEtiketter')
BYT = {
    'fy2': [
        (r'Svängningstid för fjäder: \\\(T=2\\pi\\sqrt\{\\frac mk\}', r'Period i en fjäder: \\(T=2\\pi\\sqrt{\\dfrac{m}{k}}'),
        (r'Svängningstid för pendel: \\\(T=2\\pi\\sqrt\{\\frac lg\}', r'Pendelns period: \\(T=2\\pi\\sqrt{\\dfrac{l}{g}}'),
        (r'större periodtid', 'längre period'), (r'([Pp])eriodtiden', r'\1erioden'), (r'([Pp])eriodtid\b', r'\1eriod'),
        (r'([Vv])ilolängd', lambda m: ('E' if m[1] == 'V' else 'e') + 'genlängd'),
        (r'Magnetflödet', 'Det magnetiska flödet'), (r'magnetflödet', 'det magnetiska flödet'),
    ],
    'fy1': [(r'([Hh])ävarm', lambda m: ('M' if m[1] == 'H' else 'm') + 'omentarm'), (r'vridmoment', 'kraftmoment')],
}


def ga(o, par):
    if isinstance(o, str):
        # bilder som ligger i texten är base64 och lämnas i fred
        return ''.join(x if x.startswith('<img') else _byt(x, par) for x in re.split(r'(<img[^>]*>)', o))
    if isinstance(o, list):
        return [ga(x, par) for x in o]
    return {k: (v if k == 'etikett' else ga(v, par)) for k, v in o.items()} if isinstance(o, dict) else o


def _byt(s, par):
    for a, b in par:
        s = re.sub(a, b, s)
    return s


if __name__ == '__main__':
    for kurs, par in BYT.items():
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = {n: ga(v, par) if n in FALT else v for n, v in k.kopia(uid).items()}
            if q != k.Q[uid]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
