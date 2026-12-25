r"""Kvalitetslyftet omgång 296: fysiksvar ges i en naturlig enhet, "32 g" och inte "0,032 kg, alltså 32 g".

När frågan inte nämner någon enhet byts svarsenhet, rätt svar, tolerans, sista beräkningsraden och svarsraden tillsammans.
Listan över kort finns i textfilen med samma namn.

    python -X utf8 tools/svar-i-naturlig-enhet-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LISTA = os.path.join(HAR, 'svar-i-naturlig-enhet-2026-12-25.txt')
PREFIX = {'k': 1e3, 'M': 1e6, 'm': 1e-3, 'c': 1e-2, 'µ': 1e-6, 'n': 1e-9}
FAKTOR = {('kg', 'g'): 1000, ('kg/m', 'g/m'): 1000, ('h', 'min'): 60, ('s', 'min'): 1 / 60, ('m³', 'liter'): 1000}
ORD = {'min': 'minuter', 'h': 'timmar'}
TEX = {'µV': r'\mathrm{\mu V}', 'liter': r'\text{liter}'}
TAL = r'[−-]?\d[\d,.  ]*(?: ?[·] ?10[⁰-⁹⁻¹²³]+)?'


def faktor(fran, till):
    if (fran, till) in FAKTOR:
        return FAKTOR[fran, till]
    if len(till) > 1 and till[1:] == fran:
        return {'k': 1e-3, 'M': 1e-6, 'm': 1e3, 'c': 100, 'µ': 1e6, 'n': 1e9}[till[0]]
    raise ValueError((fran, till))


def rund(x):
    return float(f'{x:.15g}')


def skala(v, f):
    return [skala(x, f) for x in v] if isinstance(v, list) else rund(v * f)


def tal(s):
    s = s.replace('\\,', '').replace('\u00a0', '').replace(' ', '').replace('{,}', '.').replace(',', '.').replace('−', '-')
    m = re.fullmatch(r'(-?[\d.]+)(?:\\cdot10\^\{?(-?\d+)\}?)?', s)
    return float(m[1]) * 10 ** int(m[2] or 0) if m else None


def tex(s):
    return s.replace(',', '{,}').replace(' ', '\\,')


ENH = {'Pa': 1, 'J': 1, 'kJ': 1e3, 'MJ': 1e6, 'kg': 1, 'g': 1e-3, 'm': 1, 'cm': 1e-2, 'mm': 1e-3, 'A': 1, 'V': 1, 'Ω': 1, 'W': 1, 's': 1, 'h': 3600,
       'T': 1, 'N': 1, 'kN': 1e3, 'MN': 1e6, 'm^3': 1, 'kg/m': 1}


def facit(s, enhet, varde, sist):
    r"""Byter svarsraden och lägger omräkningen sist i sista beräkningen före den."""
    rader = list(re.finditer(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', s, re.S))
    m = rader[sist]
    gammal = m[1]
    ordet = ORD.get(enhet, enhet)
    alt = re.search(r'(?:\\\(([^)]*?)\\\)|(?<![\d,])(' + TAL + r'))\s?(\S+?), alltså (?:cirka )?(' + TAL + r')\s?(\S+?)(?=[.\s]|$)', gammal)
    if alt:
        ett, tva = (alt[2] or alt[1], alt[3]), (alt[4], alt[5])
        nytt = varde or (tva[0] if tva[1].rstrip('.') in (enhet, ordet) else ett[0]).strip()
        rad = gammal[:alt.start()] + f'{nytt} {ordet}' + gammal[alt.end():]
    elif varde:
        nytt = varde
        rad, n = re.subn(r'(?<![\d,])' + TAL + r'\s?(?:' + '|'.join(sorted(ENH, key=len, reverse=True)) + r')(?=[.\s,]|$)', f'{nytt} {ordet}', gammal, count=1)
        assert n == 1, gammal
        rad = re.sub(r', alltså [^.]*', '', rad)
    else:
        return s, None
    rad = rad[0].upper() + rad[1:]
    ut = s[:m.start(1)] + rad + s[m.end(1):]
    # sista formelraden före svaret
    i = ut.rfind('\\]', 0, m.start())
    slut = i
    for miljo in ('\\end{gathered}', '\\end{aligned}'):
        if ut[:i].endswith(miljo):
            slut = i - len(miljo)
    start = ut.rfind('\\[', 0, i)
    del_ = ut[start:slut]
    e = re.search(r'(?:=|\\approx)([^=≈]*?)(?:\\ |\\,)?\\(?:mathrm|text)\s?\{?([^{}\s]+?)\}?$', del_)
    if not e:
        raise ValueError(('ingen enhet sist', del_[-80:]))
    enh_i = e[2]
    if enh_i == enhet:
        return ut, nytt
    a = tal(e[1].split('\\approx')[-1])
    f_i = ENH[enh_i]
    mal = {'kPa': 1e3, 'MPa': 1e6, 'kJ': 1e3, 'MJ': 1e6, 'g': 1e-3, 'cm': 1e-2, 'mm': 1e-3, 'km': 1e3, 'nm': 1e-9, 'mA': 1e-3, 'kA': 1e3, 'mV': 1e-3, 'µV': 1e-6,
           'mΩ': 1e-3, 'kΩ': 1e3, 'kW': 1e3, 'MW': 1e6, 'mW': 1e-3, 'ms': 1e-3, 'min': 60, 'kN': 1e3, 'MN': 1e6, 'mN': 1e-3, 'mJ': 1e-3, 'mT': 1e-3, 'liter': 1e-3, 'g/m': 1e-3}[enhet]
    b = tal(nytt)
    if a < 0 < b:
        nytt, b = '-' + nytt, -b
    tecken = '=' if abs(a * f_i / mal - b) < 1e-9 * abs(b) else r'\approx'
    return ut[:slut] + tecken + tex(nytt) + '\\ ' + TEX.get(enhet, r'\mathrm{%s}' % enhet) + ut[slut:], nytt.lstrip('-')


def rader():
    for r in open(LISTA, encoding='utf-8').read().split('\n'):
        if r.strip() and not r.startswith('#'):
            kurs, enhet, *kort = r.split()
            for x in kort:
                m = re.fullmatch(r'([\d.]+)([a-z]?)(?:=(\S+))?', x)
                yield kurs, enhet, m[1], ('abcdef'.index(m[2]) if m[2] else None), (m[3] or '').replace('_', ' ')


if __name__ == '__main__':
    skriv, visa = '--skriv' in sys.argv, '--visa' in sys.argv
    for kurs in ('fy1', 'fy2'):
        k = Kortbyte(kurs)
        klara = {}
        for ku, enhet, id_, nr, varde in rader():
            if ku != kurs:
                continue
            q = klara.get(id_) or k.kopia(id_)
            nu = q['svarEnhet'] if nr is None else q['svarEnhet'][nr]
            har_alt = ', alltså' in re.findall(r'<p class="facit-svar">(.*?)</p>', q['s'], re.S)[nr or 0]
            if nu == enhet and (not har_alt or varde):
                continue
            if nu != enhet:
                f = faktor(nu, enhet)
                for falt in ('rättSvar', 'tolerans', 'rättSvar273'):
                    if q.get(falt) is None:
                        continue
                    if nr is None:
                        q[falt] = skala(q[falt], f)
                    elif isinstance(q[falt], list):
                        q[falt][nr] = skala(q[falt][nr], f)
                    else:
                        raise ValueError((id_, falt))
                tab = q.get('svarTabell')
                if tab and str(nr or 0) in tab:
                    tab[str(nr or 0)] = skala(tab[str(nr or 0)], f)
                if nr is None:
                    q['svarEnhet'] = enhet
                else:
                    q['svarEnhet'][nr] = enhet
                d = (q.get('spelDelar') or [None] * 9)[nr or 0] if nr is not None else None
                if d:
                    for falt in ('rättSvar', 'tolerans', 'svarEnhet'):
                        if d.get(falt) is not None:
                            d[falt] = enhet if falt == 'svarEnhet' else skala(d[falt], f)
            q['s'], nytt = facit(q['s'], enhet, varde, nr or 0)
            assert nytt, (kurs, id_, 'svarsraden')
            if nr is not None and q.get('spelDelar'):
                q['spelDelar'][nr]['s'], n2 = facit(q['spelDelar'][nr]['s'], enhet, varde, -1)
                assert n2 == nytt, (kurs, id_, n2, nytt)
            klara[id_] = q
            if id_ == '2.535' and kurs == 'fy2':  # energin räknas i ett gemensamt steg före a), inte på b):s egen rad
                rad, mj = r'\approx0{,}004848\ \mathrm{J}', r'\approx4{,}8\ \mathrm{mJ}'
                for o in [q] + q['spelDelar']:
                    o['s'] = o['s'].replace(r'=5{,}5\ \mathrm{cm}' + mj, r'=5{,}5\ \mathrm{cm}').replace(rad + mj, rad).replace(rad, rad + mj)
            if visa:
                ss = q['s'] if nr is None or not q.get('spelDelar') else q['spelDelar'][nr]['s']
                sv = re.findall(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', ss, re.S)
                r_ = q['rättSvar'] if nr is None else q['rättSvar'][nr]
                print(id_, nr, enhet, r_, '|', re.findall(r'\\\[(.*?)\\\]', ss, re.S)[-1][-70:], '|', sv[-1])
        for q in klara.values():
            k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
