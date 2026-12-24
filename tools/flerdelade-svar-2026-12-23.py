r"""Omgång 182: i flerdelade kort säger varje svarsrad vad talet är, och åtta facit läser bättre.

I .txt-filen står "id | svar a ¦ svar b"; "=" betyder att svaret är oförändrat. Alla värden är desamma.

Kör:  python -X utf8 tools/flerdelade-svar-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROT / 'tools' / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
SVAR = re.compile(r'(<p class="facit-svar"><strong>Svar:</strong> )([\s\S]*?)(</p>)')
UNDER = '<p>Rektangeln ligger under \\(x\\)-axeln, så integralen är negativ.</p>'
BYT = {
    'ma1': {'5.658': [('<p>b) Systemet slutar fungera om båda komponenterna är trasiga:</p>',
                       '<p>Systemet slutar fungera bara om båda komponenterna är trasiga.</p>')]},
    'matf1': {'4.545': [('<strong>Svar:</strong> \\(-8{,}9\\) °C',
                         '<strong>Svar:</strong> Enligt modellen är rummet \\(-8{,}9\\) °C')]},
    'mato1': {
        '3.890': [(UNDER, '<p>Rektangeln har bredden 4 och höjden 2.</p>')],
        '3.960': [(UNDER, '<p>Rektangeln har bredden 5 och höjden 3.</p>')],
        '3.1017': [(UNDER, '<p>Rektangeln har bredden 4 och höjden 4.</p>')],
        '2.1309': [('<strong>Svar:</strong> \\(V(3)\\approx5\\,668\\) kr',
                    '<strong>Svar:</strong> Elcykeln är värd cirka 5\u00a0668 kr')],
        '3.415': [('A=2\\cdot8=16\\]</div>',
                   'A=2\\cdot8=16\\]</div><p>Arean är 0 när \\(x=0\\) och när höjden är 0. Därför är 16 det största värdet.</p>')],
    },
    'fy2': {'5.409': [('<strong>Svar:</strong> 100 gånger',
                       '<strong>Svar:</strong> Stjärna P har 100 gånger större luminositet än solen')]},
}


def ren(s):
    return re.sub(r'\\[(),]|[\s\u00a0.{}]', '', re.sub(r'^Cirka ', '', s).replace('−', '-')).lower()


def main():
    kurs, listor = None, {}
    for rad in Path(__file__).with_suffix('.txt').read_text(encoding='utf-8').splitlines():
        if rad.startswith('# '):
            kurs = rad[2:].strip()
        elif rad.strip():
            uid, ny = rad.split(' | ', 1)
            listor.setdefault(kurs, {})[uid] = ny.split(' ¦ ')
    for kurs in ('ma1', 'matf1', 'mato1', 'mato2', 'fy2'):
        k = Kortbyte(kurs)
        for uid, svar in listor.get(kurs, {}).items():
            q = k.kopia(uid)
            gamla = [m[1] for m in SVAR.findall(q['s'])]
            assert len(gamla) == len(svar), (kurs, uid, gamla)
            nya = [g if n == '=' else n for g, n in zip(gamla, svar)]
            if nya == gamla:
                continue
            assert uid in ('3.166', '3.462') or all(ren(g).strip() in ren(n) for g, n in zip(gamla, nya)), (kurs, uid, gamla, nya)
            it = iter(nya)
            q['s'] = SVAR.sub(lambda m: m[1] + next(it) + m[3], q['s'])
            k.byt(q)
        for uid, par in BYT.get(kurs, {}).items():
            q = k.kopia(uid)
            fore = q['s']
            for gammal, ny in par:
                if ny in q['s']:
                    continue
                assert q['s'].count(gammal) == 1, (kurs, uid, gammal)
                q['s'] = q['s'].replace(gammal, ny)
            if q['s'] != fore:
                k.byt(q)
        print(kurs, *k.spara(SKRIV), sep='\n')


if __name__ == '__main__':
    main()
