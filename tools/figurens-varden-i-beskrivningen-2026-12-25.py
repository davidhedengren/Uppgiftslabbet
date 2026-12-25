r"""Kvalitetslyftet omgång 276: figurens beskrivning innehåller värdena som eleven behöver.

I ett hundratal kort stod ett värde bara i figuren, till exempel laddningarna i 8.33 eller sidorna i Ma3c 4.270.
Beskrivningen sa då bara "Tre laddningar med vinkelräta avstånd", så den som använder skärmläsare kunde inte lösa
uppgiften. Andra beskrivningar talade om "ett föremål" eller "en låda" när frågan handlade om en sten eller en kälke.
Raderna står i figurbeskrivningar-2-2026-12-24.txt. Det här skriptet låter <title>, som syns när man pekar på figuren,
säga samma sak som beskrivningen, och tar bort tre kvarglömda rester:
  4.102 b räknade 82 − 82 fast kraften är 75 N, ledtråden i 4.475 talade om en låda och den i 4.896 om ett tåg.

    python -X utf8 tools/figurens-varden-i-beskrivningen-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from strangbyte import Strangbyte  # noqa: E402

BYT = {
    '4.102': [('=82-82=0', '=75-75=0')],
    '4.475': [('Lådan är i jämvikt.', 'Blomkrukan är i jämvikt.')],
    '4.896': [('Bestäm först accelerationen för hela tåget.', 'Vilken acceleration får de två pulkorna tillsammans?')],
}
TITEL = re.compile(r'(<svg[^>]*? aria-label="([^"]*)"[^>]*>\s*<title[^>]*>)[^<]*(?=</title>)')


def ga(x):
    if isinstance(x, str):
        return TITEL.sub(lambda m: m[1] + m[2], x) if '<title' in x else x
    if isinstance(x, list):
        return [ga(v) for v in x]
    if isinstance(x, dict):
        return {k: ga(v) for k, v in x.items()}
    return x


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Strangbyte(kurs)
        for uid in k.Q:
            q = ga(k.kopia(uid))
            if kurs == 'fy1' and uid in BYT:
                ersatt(q, BYT[uid])
            if q != k.Q[uid]:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
