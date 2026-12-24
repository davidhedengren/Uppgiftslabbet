r"""Kvalitetslyftet omgång 215: ledtråden är inte hela uträkningen.

"Vad är 0,95 gånger 0,95?" talar om för eleven vad som ska räknas, så att uppgiften bara blir att trycka på räknaren.
Ledtråden frågar i stället efter det som leder till uträkningen.

    python -X utf8 tools/ledtrad-utan-utrakningen-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

NYA = {
    'ma1': {
        '0.237': (r'Vad är 3,5 delat med 1 000?', r'Vilket tal står \(10^{-3}\) för? Blir svaret större eller mindre än 3,5?'),
        '0.1384a': (r'Vad är 3 gånger 10 000?', r'Vilket tal är \(10^4\)?'),
        '0.1384b': (r'Vad är 5,2 gånger 1 000?', r'Hur många steg flyttas decimaltecknet när exponenten är 3?'),
        '0.1384c': (r'Vad är 7 delat med 100?', r'Vad betyder minustecknet i exponenten? Blir svaret större eller mindre än 7?'),
        '0.1384d': (r'Vad är 4,05 delat med 1 000?', r'Åt vilket håll flyttas decimaltecknet när exponenten är negativ? Hur många steg?'),
        '0.1385a': (r'Vad är 6,1 gånger 100 000?', r'Hur många steg flyttas decimaltecknet när exponenten är 5?'),
        '0.1385b': (r'Vad är 8 delat med 10 000?', r'Vilket bråk är \(10^{-4}\)? Blir svaret större eller mindre än 8?'),
        '1.1823a': (r'Vad är 10 gånger 25?', r'Vilken bokstav i formeln står för 25 m?'),
        '3.189c': (r'Vad är 1,45 gånger \(1{,}0304\)?', r'Vilket pris ska ändras med den totala faktorn? Blir det nya priset högre eller lägre?'),
        '4.189': (r'Vad är \((-18)^2+24^2\)?', r'Hur långt åt vänster och hur långt uppåt pekar vektorn? Vilken sida är den i en rätvinklig triangel?'),
        '4.501': (r'Vad är \((-3)^2+7^2\)?', r'Vilka två sträckor är kateter i triangeln, och vilken sida är båtens väg?'),
        '4.793': (r'Vad är \(4^2+(-7)^2\)?', r'Vektorn är hypotenusa i en rätvinklig triangel. Hur långa är kateterna?'),
        '5.34a': (r'Vad är 1 minus 0,94?', r'Kontrollen hittar felet eller missar det. Vad blir de två sannolikheterna tillsammans?'),
        '5.165': (r'Vad är 0,95 gånger 0,95?', r'Hur stor del av gångerna startar den på första försöket? Hur stor del av dem startar den även på det andra?'),
        '5.426': (r'Vad är 0,2 gånger 0,1?', r'Hur stor del av dagarna regnar det? Hur stor del av de dagarna blir bussen sen?'),
        '5.422': (r'Hur stor är sannolikheten att inte få en sexa? Sexan kan komma i båda kasten.',
                  r'Hur stor är sannolikheten att inte få en sexa? I vilka av kasten kan sexan komma?'),
    },
    'mato1': {
        '1.1313': (r'Vad blir \(-1\) gånger \(-5\)?', r'Vilka två tal ger den konstanta termen när parenteserna multipliceras?'),
        '2.1704': (r'Vad blir 0,5 gånger 2?', r'Vad händer med exponenten och med talet 0,5 när \(0{,}5x^2\) deriveras?'),
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in NYA.items():
        k = Kortbyte(kurs)
        for nyckel, (gammal, ny) in kort.items():
            uid, del_ = re.match(r'([\d.]+)([a-z]?)$', nyckel).groups()
            q = k.kopia(uid)
            x = next(d for d in q['spelDelar'] if d['etikett'].strip(') ') == del_) if del_ else q
            platt = re.sub(r'[\u00a0\u202f]|&nbsp;', ' ', x['ledtrad'])
            if ny in platt:
                continue
            assert gammal in platt, (kurs, nyckel, x['ledtrad'])
            x['ledtrad'] = platt.replace(gammal, ny)
            k.byt(q)
        k.spara(skriv)
        fil = os.path.join(HAR, f'ledtradar-{kurs}-fragor-formel-2026-12-22.txt')
        text = open(fil, encoding='utf-8', newline='').read()
        block = re.split(r'(?m)^(?=## )', text)
        for nyckel, (gammal, ny) in kort.items():
            uid, del_ = re.match(r'([\d.]+)([a-z]?)$', nyckel).groups()
            for i, b in enumerate(block):
                if re.match(r'## ' + re.escape(uid) + r'\s', b):
                    block[i] = b.replace(f'?{del_} {gammal}', f'?{del_} {ny}')
        ut = ''.join(block)
        if ut != text and skriv:
            open(fil, 'w', encoding='utf-8', newline='').write(ut)
        print(os.path.basename(fil), 'ändrad' if ut != text else 'oförändrad')
