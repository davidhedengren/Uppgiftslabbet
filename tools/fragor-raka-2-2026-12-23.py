# -*- coding: utf-8 -*-
r"""Omgång 126: fler raka frågor, och enheten vid svarsrutan i stället för i instruktionen.

1. fragor-raka-2-2026-12-23.txt: "Bestäm när halten är störst och det största värdet" blir "När är halten som störst,
   och hur stor är den då?". En rad per ändring: id | gammal text | ny text.
2. ENHET: kort där instruktionen sa "Svara i mg/h" visar nu enheten vid svarsrutan. Då godkänns inte heller rätt tal med
   fel enhet. INSTR tar bort meningen ur instruktionen, även där enheten redan stod vid rutan.

Kör:  python -X utf8 tools/fragor-raka-2-2026-12-23.py [--skriv]
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'}


# id: enhet per del (None = ingen enhet), eller en enhet för hela kortet
ENHET = {
    'fy1': {'6.175': 'kPa'},
    'matf1': {'3.193': 'cm³/s'},
    'mato1': {
        '2.780': ['kr', 'kr/år', 'år'], '2.781': [None, 'medlemmar/månad', 'månader'], '2.782': ['°C', '°C/min', '°C'],
        '2.783': ['kr', 'kr/exemplar', 'kr/exemplar'], '2.784': [None, '%', 'fynd/vecka'], '2.786': [None, 'kr/år', '%'],
        '2.787': [None, '°C/min', 'min'], '2.788': [None, 'h', 'mg/h'], '2.789': [None, 'm²', None],
        '2.790': [None, None, 'kWh/år'], '2.791': [None, 'km', None], '2.792': ['ärenden/vecka²', 'veckor', None],
        '2.793': ['år', ['medlemmar/år', 'medlemmar/år'], None], '2.794': ['g/dygn', 'g/dygn', None],
        '2.796': ['min', 'min', None], '2.797': [None, 'min'], '2.799': [None, None, 'h'],
        '2.820': ['individer/år', 'år'], '2.821': ['individer/år', 'individer/år'], '2.1245': ['liter', 'liter'], '3.746': 'm'},
}
ETIKETT = {'mato1': {'2.820': ['a', 'b'], '2.1245': ['Minsta volym', 'Största volym']}}
OMRAKNAT = {'fy1': {'6.175': ('MPa', 1000)}}
INSTR = {  # hela instruktionen på kortet och på varje del, i ordning; None = oförändrad, '' = ingen instruktion
    'mato2': {'2.762': ['']},
    'matf1': {'3.193': [''], '4.521': ['Avrunda tiden till en decimal.']},
    'mato1': {
        '2.780': ['a) Avrunda till närmaste hundratal. b) En minskning skrivs som ett negativt tal. Avrunda till närmaste hundratal. '
                  'c) Avrunda till två decimaler.', 'Avrunda till närmaste hundratal.',
                  'En minskning skrivs som ett negativt tal. Avrunda till närmaste hundratal.', 'Avrunda till två decimaler.'],
        '2.781': ['a) Avrunda till heltal. b) och c) Avrunda till en decimal.', None, 'Avrunda till en decimal.', 'Avrunda till en decimal.'],
        '2.782': [None, None, 'Skriv minskningen som ett positivt tal. Avrunda till en decimal.', ''],
        '2.783': ['a) Avrunda till heltal. b) och c) Avrunda till två decimaler.', 'Avrunda till heltal.', None, 'Avrunda till två decimaler.'],
        '2.784': ['a) Avrunda till fyra decimaler. b) och c) Avrunda till en decimal.', None, None, 'Avrunda till en decimal.'],
        '2.785': ['Avrunda till två decimaler.', None, None, None],
        '2.786': ['a) Avrunda till fyra decimaler. b) En minskning skrivs som ett negativt tal. Avrunda till heltal. c) Avrunda till en decimal.',
                  None, 'En minskning skrivs som ett negativt tal. Avrunda till heltal.', None],
        '2.787': ['a) Avrunda till fyra decimaler. b) Skriv minskningen som ett positivt tal. Avrunda till två decimaler. c) Avrunda till en decimal.',
                  None, 'Skriv minskningen som ett positivt tal. Avrunda till två decimaler.', 'Avrunda till en decimal.'],
        '2.788': ['a) Avrunda till fyra decimaler. b) och c) Avrunda till två decimaler. En minskning skrivs som ett negativt tal.',
                  None, 'Avrunda till två decimaler.', 'En minskning skrivs som ett negativt tal. Avrunda till två decimaler.'],
        '2.789': ['a) Avrunda till fyra decimaler. b) Avrunda till heltal.', None, 'Avrunda till heltal.', None],
        '2.790': ['En minskning skrivs som ett negativt tal. Avrunda till heltal.', None, None,
                  'En minskning skrivs som ett negativt tal. Avrunda till heltal.'],
        '2.791': ['b) Avrunda till två decimaler.', None, 'Avrunda till två decimaler.', None],
        '2.792': ['En minskning skrivs som ett negativt tal. Avrunda till två decimaler.',
                  'En minskning skrivs som ett negativt tal. Avrunda till två decimaler.', 'Avrunda till två decimaler.', None],
        '2.793': ['a) Avrunda till två decimaler. b) Skriv först A och sedan B. Avrunda till en decimal.', 'Avrunda till två decimaler.',
                  'Skriv först A och sedan B. Avrunda till en decimal.', None],
        '2.794': ['Avrunda till en decimal.', 'Avrunda till en decimal.', 'Avrunda till en decimal.', None],
        '2.796': ['Avrunda till två decimaler.', 'Avrunda till två decimaler.', 'Avrunda till två decimaler.', None],
        '2.797': ['a) Avrunda \\(k\\) till fyra decimaler. b) Avrunda till två decimaler.', None, 'Avrunda till två decimaler.'],
        '2.798': ['a) Skriv den nedre gränsen först. Avrunda till två decimaler.', None, None],
        '2.799': ['a) Avrunda \\(k\\) till fyra decimaler. Avrunda övriga svar till två decimaler.', None, None, 'Avrunda till två decimaler.'],
        '2.820': ['Avrunda till en decimal.'], '2.821': [''], '2.1245': [''], '2.1270': [''], '1.1262': [''],
        '2.1243': ['Svara exakt.'], '4.920': ['']},
}


def las():
    ut, kurs = {}, None
    for rad in (Path(__file__).with_suffix('.txt')).read_text(encoding='utf-8').splitlines():
        if rad.startswith('# '):
            kurs = ut.setdefault(rad[2:].strip(), {})
        elif rad.strip():
            uid, gammal, ny = rad.split(' | ')
            kurs.setdefault(uid, []).append((gammal, ny))
    return ut


def byt(x, par, traff):
    if isinstance(x, str):
        for i, (a, b) in enumerate(par):
            m = re.compile(re.escape(a).replace('\\ ', '[ \u00a0]'))
            if m.search(x) and not (a in b and b in x):
                x = m.sub(lambda _: b, x)
                traff.add(i)
        return x
    if isinstance(x, list):
        return [byt(v, par, traff) for v in x]
    if isinstance(x, dict):
        return {n: byt(v, par, traff) if n in FALT else v for n, v in x.items()}
    return x


if __name__ == '__main__':
    texter = las()
    for kurs in dict.fromkeys([*texter, *ENHET, *INSTR]):
        k, saknas, kort = Kortbyte(kurs), [], texter.get(kurs, {})
        for uid, (gammal, f) in OMRAKNAT.get(kurs, {}).items():
            q = k.kopia(uid)
            if q['svarEnhet'] == gammal:
                q['rättSvar'], q['tolerans'] = (float(f'{q[n] * f:.15g}') for n in ('rättSvar', 'tolerans'))
                k.byt(q)
            if q.get('rättSvar273', q['rättSvar']) < q['rättSvar'] / 2:  # svaret med 273 i stället för 273,15
                q = k.kopia(uid)
                q['rättSvar273'] = float(f"{q['rättSvar273'] * f:.15g}")
                k.byt(q)
        for uid, enhet in ENHET.get(kurs, {}).items():
            q = k.kopia(uid)
            q['svarEnhet'] = enhet
            for i, d in enumerate(q.get('spelDelar') or []):
                if d.get('svarEnhet') is not None:
                    d['svarEnhet'] = enhet[i]
            if uid in ETIKETT.get(kurs, {}):
                q['svarEtiketter'] = ETIKETT[kurs][uid]
            k.byt(q)
        for uid, rader in INSTR.get(kurs, {}).items():
            q = k.kopia(uid)
            for x, ny in zip([q, *(q.get('spelDelar') or [])], rader):
                if ny:
                    x['kgInstruktion'] = ny
                elif ny == '':
                    x.pop('kgInstruktion', None)
            k.byt(q)
        for uid, par in kort.items():
            traff, q = set(), k.kopia(uid)
            q = byt(q, par, traff)
            hel = str(q)
            for i, (a, b) in enumerate(par):
                if i not in traff and b.replace('\\', '\\\\') not in hel:
                    saknas.append((uid, a[:70]))
            k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV and not saknas))
        if saknas:
            print('SAKNAS', *saknas, sep='\n  ')
