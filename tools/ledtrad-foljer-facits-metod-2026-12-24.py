r"""Kvalitetslyftet omgång 257: ledtråden leder till samma metod som facit.

Ledtråden "Vilka två tal har produkten −12 och summan −1?" stod på kort där facit söker nollställena med pq-formeln.
Eleven som följde ledtråden kände då inte igen lösningen. I Fy1 frågade två ledtrådar efter energi där facit räknar
med acceleration, och tre om U/I där facit använder formeln för parallellkoppling. Listan med ledtrådar för hela kursen ändras samtidigt.

    python -X utf8 tools/ledtrad-foljer-facits-metod-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

NOLL = r'För vilka \(x\) är uttrycket lika med noll? Vilken faktor ger varje nollställe?'
BRAK = 'Vilka nollställen har täljaren och nämnaren? Vilken faktor får de gemensamt?'
LED = {
    'mato1': {
        **{id_: NOLL for id_ in ('1.1030d', '1.1032d', '1.1034d', '1.1036d', '1.1309')},
        **{f'1.{n}a': BRAK for n in range(1086, 1092)},
        '1.541': r'Vilka två tal har produkten 12 och summan \(-8\)? Vilka nollställen ger de?',
        '1.584': r'Vad är nämnarens minsta värde, uttryckt i \(a\)? När kan nämnaren aldrig bli noll?',
        '1.1318': 'Vad blir kvar när du bryter ut 3? Vilka nollställen har parentesen?',
        '1.1330': 'Vad kan du bryta ut? Vilka nollställen har andragradsuttrycket som blir kvar?',
        '1.1381': 'Vilka nollställen har täljaren? Vilka faktorer ger de?',
        '3.219': r'För vilka \(x\) är derivatan noll när \(a\) är en konstant? Vilka funktionsvärden får du i extrempunkterna?',
        '3.410': 'Var är derivatan noll? Vilket tecken har den på var sida om nollstället i intervallet?',
    },
    'mato2': {'4.458': r'Vad ska \(x\) multipliceras med för att ge \(x^2\)? Vad är sedan kvar att dividera?'},
    'fy1': {
        '4.621': 'Hur stor är accelerationen i backen, och hur stor är den på marken? Var är farten densamma?',
        '4.634': 'Hur stor är accelerationen längs en friktionsfri backe? Hur lång är backen, uttryckt i höjden?',
        '8.16c': 'Strömmen har två vägar. Blir ersättningsresistansen större eller mindre än den minsta resistansen?',
        '8.19d': 'Strömmen har två vägar. Blir ersättningsresistansen större eller mindre än den minsta resistansen?',
        '8.91d': 'Strömmen har två vägar. Blir ersättningsresistansen större eller mindre än den minsta resistansen?',
    },
    'ma1': {'3.55': r'Hur skrivs \(3^{x+2}\) som ett tal gånger \(3^x\)? Kan \(3^x\) bli noll?'},
}


def kallor(kurs, led, skriv):
    """Byt samma rader i listorna med ledtrådar (block "## id", rader "? …" och "?a …")."""
    for namn in sorted(os.listdir(HAR)):
        if not re.match(rf'ledtradar-{kurs}-.*\.txt$', namn):
            continue
        with open(os.path.join(HAR, namn), encoding='utf-8', newline='') as f:
            text = f.read()
        ny = text
        for id_, rad in led.items():
            kort, del_ = re.match(r'(\d+\.\d+)([a-z]?)$', id_).groups()
            ny = re.sub(rf'(?ms)(^## {re.escape(kort)}\b[^\r\n]*\r?\n(?:(?!## ).)*?^\?{del_} )[^\r\n]*', lambda m: m[1] + rad, ny, count=1)
        if ny != text:
            print('  lista:', namn)
            if skriv:
                with open(os.path.join(HAR, namn), 'w', encoding='utf-8', newline='') as f:
                    f.write(ny)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, led in LED.items():
        k = Kortbyte(kurs)
        kort = {}
        for id_, text in led.items():
            kort_id = id_.rstrip('abcdefgh')
            q = kort.setdefault(kort_id, k.kopia(kort_id))
            mal = q if kort_id == id_ else next(d for d in q['spelDelar'] if d['etikett'][0] == id_[-1])
            mal['ledtrad'] = f'<p>{text}</p>'
        if kurs == 'ma1':
            for id_, mening in (('0.570', 'En g/cm³ är 1 000 kg/m³'), ('0.572', 'En g/cm³ är 1 000 gånger större')):
                q = kort[id_] = k.kopia(id_)
                ersatt(q, [(mening, '1 g/cm³ är 1 000 kg/m³')])
        if kurs == 'fy1':
            q = kort['7.261'] = k.kopia('7.261')
            ersatt(q, [('Förångning: ', 'Kondensation: ')])
        for q in kort.values():
            k.byt(q)
        k.spara(skriv)
        kallor(kurs, led, skriv)
