r"""Rak stil för textindex och grundämnen i formler, mellanrum före dx och fem omformulerade Fy1-kort
(kvalitetslyftet fas 5, omgång 21, 2026-12-22). Idempotent.

  python -X utf8 tools/formeltypografi-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 's', 'ledtrad', 'spelIntro', 'fraga')
INDEX = re.compile(r'_\{(kond|kyl|av|up|tot|sol|öppen|täppt|min|max|Tokyo|Cambridge|yttre|inre)\}')
NUKLID = re.compile(r'((?:\{\})?\^\{\d+\}_\{-?\d+\}\s*)(H|He|Li|Be|B|C|N|O|Na|Kr|Sr|Zr|Te|I|Xe|Cs|Ba|La|Pb|Bi|Po|Rn|Ra|Th|Pa|U|Np|Pu|Am|n|e)(?![A-Za-z{])')

TEXT = {
    '4.515': [('Ett hjul med massan 2,5 kg med radien 34 cm står', 'Ett hjul har massan 2,5 kg och radien 34 cm. Det står')],
    '4.183': [('Åt vilket håll är fjäderkraften riktad i c-fallet?', 'Åt vilket håll är fjäderkraften riktad när fjädern trycks ihop?')],
    '6.536': [('En dykare stiger från 7,50 m djup till ytan utan att andas ut.', 'I en ubåtsövning simmar en sjöman upp till ytan från 7,50 m djup och glömmer att andas ut på vägen.')],
    '9.16': [('En energimängd motsvarar 2 560 liter bensin. Hur långt räcker bensinen?', 'Uranet motsvarar 2 560 liter bensin. Hur långt räcker den bensinmängden?')],
    '9.195': [('I kärnreaktionen ', 'En kärnreaktion kan skrivas ')],
}


def rx(a):
    return re.escape(a).replace(r'\ ', r'\s')


def formel(m):
    s = INDEX.sub(r'_{\\text{\1}}', m[0])
    s = NUKLID.sub(r'\1\\mathrm{\2}', s)
    if r'\int' in s:
        s = re.sub(r'(e\^x|\\sin x|\\cos x)dx', r'\1\\,dx', s)
    return s


def gå(x):
    if isinstance(x, dict):
        return {n: gå(v) if n in FALT or n == 'spelDelar' else v for n, v in x.items()}
    if isinstance(x, list):
        return [gå(v) for v in x]
    if isinstance(x, str):
        return re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', formel, x, flags=re.S)
    return x


def main():
    ut = {}
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = ut[kurs] = Kortbyte(kurs)
        for u in k.bank:
            if u.get('historisk'):
                continue
            q = gå(k.kopia(u['id']))
            if kurs == 'fy1':
                for a, b in TEXT.get(u['id'], []):
                    traffar = 0
                    for d in [q] + (q.get('spelDelar') or []):
                        for n in ('t', 'fraga', 'spelIntro'):
                            if isinstance(d.get(n), str):
                                d[n], c = re.subn(rx(a), lambda m: b, d[n])
                                traffar += c + len(re.findall(rx(b), d[n]))
                    assert traffar, (u['id'], a)
            if q != k.Q[u['id']]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
    return ut


if __name__ == '__main__':
    main()
