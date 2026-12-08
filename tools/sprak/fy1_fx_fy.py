"""Fy1: komposanter längs och vinkelrätt mot ett plan heter F_x och F_y (användarbeslut 2026-12-08).

Tidigare skrevs F_\\parallel (F_{\\parallel}) och F_\\perp, och resultantens komposanter i kraftvektorer
R_\\parallel och R_\\perp. Skriptet byter dem mot F_x, F_y, R_x och R_y i uppgifter.js och i byggskripten,
så att en ombyggnad inte tar tillbaka den gamla beteckningen. Där tyngdkraftens komposant står bredvid en
annan krafts komposant (normalkraft 4.1364 och 4.1365) heter den F_{gy}.

Hastighetskomposanter (v_\\parallel, v_\\perp i Fy1 och Fy2) är inte krafter och ändras inte.

Kör från repots rot: python3 tools/sprak/fy1_fx_fy.py [--skriv]
"""
import json
import re
import sys

BS = '\\'


def byten(bs):
    """Ersättningar med bs = backslash så som den står i filen (två i JSON och vanliga Python-strängar, en i r-strängar)."""
    return [
        (f'F_{{g{bs}perp}}', 'F_{gy}'),
        (f'F_{{{bs}parallel}}', 'F_x'),
        (f'F_{bs}parallel', 'F_x'),
        (f'F_{bs}perp', 'F_y'),
        (f'R_{bs}parallel', 'R_x'),
        (f'R_{bs}perp', 'R_y'),
    ]


FILER = {
    'uppgifter.js': [BS * 2],
    'tools/mangd_2026_12_04/fy1_lutande_plan.py': [BS * 2],
    'tools/bygg-fy1-fjadrar-lutande-2026-12-04.py': [BS * 2],
    'tools/bygg-fy1-n3-normalkraft-2026-12-06.py': [BS],
}


def main():
    skriv = '--skriv' in sys.argv
    for fil, varianter in FILER.items():
        s = open(fil, encoding='utf-8', newline='').read()
        fore = s
        for bs in varianter:
            for a, b in byten(bs):
                n = s.count(a)
                if n:
                    print(f'{fil}: {a} -> {b}: {n}')
                s = s.replace(a, b)
        # Inget F_ eller R_ med \parallel eller \perp får finnas kvar.
        kvar = re.findall(r'[FR]_\{?g?\\+(?:parallel|perp)', s)
        assert not kvar, (fil, kvar[:5])
        if fil.endswith('.js'):
            json.loads(s[s.index('['):s.rindex(']') + 1])
        if skriv and s != fore:
            open(fil, 'w', encoding='utf-8', newline='').write(s)
    print('skrivet' if skriv else 'torrkörning')


if __name__ == '__main__':
    main()
