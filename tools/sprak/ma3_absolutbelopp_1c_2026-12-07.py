"""Deriverbarhetskort med absolutbelopp gäller bara Ma3c (användarbeslut 2026-12-07).

Ma3b saknar absolutbelopp enligt ämnesplanen. De åtta äldre korten i deriverbarhet som använder |x| hade kurserna
1b och 1c och får nu bara 1c. Inget annat ändras. Logg: agent/MA3_DERIVERBARHET_2026-12-07.md.
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(TOOLS / 'sprak'))
import a_uppgifter_hjalp as H  # noqa: E402

IDS = ['3.1149', '3.1157', '3.1160', '3.1210', '3.1211', '3.1214', '3.1270', '3.1284']


# Indraget varierar mellan korten: ta bort raden "1b", och behåll resten exakt.
KURS = re.compile(r'("kurs": \[)(\s*)"1b",\s*("1c"\s*\],)')


def main():
    src, bank = H.las('uppgiftermato1.js')
    for i in IDS:
        q = next(x for x in bank if x['id'] == i)
        assert q['omr'] == 'deriverbarhet' and q['kurs'] == ['1b', '1c'], i
        assert '|' in q['t'], i
        start = src.index(f'"id": "{i}",')
        m = KURS.search(src, start)
        assert m and m.start() - start < 200, i
        src = src[:m.start()] + m.group(1) + m.group(2) + m.group(3) + src[m.end():]
    (H.ROOT / 'uppgiftermato1.js').write_text(src, encoding='utf-8', newline='')
    _, bank2 = H.las('uppgiftermato1.js')
    assert all(next(x for x in bank2 if x['id'] == i)['kurs'] == ['1c'] for i in IDS)
    print(len(IDS), 'kort ändrade till 1c')


if __name__ == '__main__':
    main()
