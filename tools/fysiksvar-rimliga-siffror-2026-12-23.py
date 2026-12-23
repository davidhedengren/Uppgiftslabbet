r"""Omgång 131: fysiksvar med rimligt många siffror.

I 28 kort hade svarsraden fem till sju siffror ("409,58 N", "54 289,32 km") fast uppgiftens värden har två eller tre.
Svarsraden avrundas nu till tre värdesiffror. Räkningen ovanför visar fortfarande det oavrundade värdet, och rättningen
är oförändrad: både det avrundade och det längre svaret godtas i Kunskapsgymmet.

Kör:  python -X utf8 tools/fysiksvar-rimliga-siffror-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
SVAR = re.compile(r'<p class="facit-svar">.*?</p>', re.S)
BYT = {
    '3.203': [('578,01', '578')], '3.214': [('130,37', '130')], '3.218': [('168,75', '169')], '3.710': [('2 165,1', '2 170')], '3.718': [('1638,9', '1640')],
    '4.4': [('409,58', '410'), ('286,79', '287'), ('479,17', '479')], '4.21': [('117,84', '118'), ('135,84', '136')], '4.24': [('59,88', '59,9'), ('531,12', '531')],
    '4.51': [('157,12', '157'), ('314,24', '314')], '4.72': [('117,84', '118')], '4.94': [('58,92', '58,9'), ('206,22', '206')],
    '4.208': [('1178,4', '1180'), ('194,4', '194')], '4.230': [('692,82', '693')], '4.236': [('881,08', '881'), ('986,85', '987')],
    '4.313': [('146,49', '146')], '4.314': [('49,17', '49,2')], '4.315': [('79,76', '79,8')], '4.378': [('985,44', '985')], '4.379': [('54 289,32', '54 300')],
    '4.671': [('589,2', '589'), ('392,8', '393'), ('1178,4', '1180')], '4.720': [('868,3', '868'), ('943,02', '943')], '5.95': [('3667,2', '3667')],
    '8.95': [('0,9375', '0,938'), ('1,125', '1,13'), ('1,1256', '1,13')], '8.162': [('393,75', '394'), ('7,875', '7,88')],
    '8.254': [('8,1818', '8,18')], '8.255': [('1,3846', '1,38')], '8.256': [('1,3846', '1,38')], '8.456': [('11 718,75', '11 700')],
}


def monster(tal):
    """Samma tal i löpande text och i formel: decimalkomma som , eller {,} och tusentalsmellanrum som blanksteg eller \\,"""
    return re.compile(r'(?<![\d,])' + re.escape(tal).replace(r'\ ', r'(?: |\u00a0|\\,)').replace(',', r'(?:,|\{,\})') + r'(?!\d|\{?,\}?\d)')


def ny_rad(rad, par):
    for a, b in par:
        def byt(m):
            ut = b.replace(' ', '\\,' if '\\,' in m[0] else '\u00a0')
            return ut.replace(',', '{,}') if '{,}' in m[0] and '\\,' not in ut else ut
        rad = monster(a).sub(byt, rad)
    return rad


def main():
    k = Kortbyte('fy1')
    for uid, par in BYT.items():
        q = k.kopia(uid)
        for o in [q, *(q.get('spelDelar') or [])]:
            if isinstance(o.get('s'), str):
                o['s'] = SVAR.sub(lambda m: ny_rad(m[0], par), o['s'])
        if q != k.Q[uid]:
            k.byt(q)
    print(*k.spara(SKRIV))


if __name__ == '__main__':
    main()
