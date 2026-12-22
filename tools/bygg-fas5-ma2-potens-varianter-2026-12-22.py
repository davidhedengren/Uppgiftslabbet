r"""Kvalitetslyft fas 5, Ma2: den sista mallserien i Ma2 får olika representationer (2026-12-22).

`tools/bygg-mallserier.js` hittade efter fas 5 en enda mallserie kvar i Ma2: fyra uppgifter i `potensfunktioner`
med texten ”En potensfunktion y = axⁿ går genom punkterna … Bestäm a och n.” (2.1182, 2.1729, 2.1732, 2.1738).
Talen och svaren behålls, men uppgifterna visas på olika sätt:

- 2.1729 (nivå 2) behåller texten med två punkter.
- 2.1182 ger värdena i en tabell.
- 2.1732 visar grafen med två markerade punkter.
- 2.1738 ger värdena med funktionsbeteckning: f(4) = 10 och f(9) = 15.

Facit och ledtrådar följer med i den nya representationen. Svar och rättSvar ändras inte.

Kör: python3 tools/bygg-fas5-ma2-potens-varianter-2026-12-22.py [--skriv]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import span  # noqa: E402
from a_uppgifter_hjalp import Plot, BLA, ORA  # noqa: E402

FIL = Path(__file__).parent.parent / 'uppgifterma2.js'

assert 3 * 2 ** 3 == 24 and 3 * 4 ** 3 == 192
assert 2.5 * 2 ** 2 == 10 and 2.5 * 6 ** 2 == 90
assert 5 * 4 ** 0.5 == 10 and 5 * 9 ** 0.5 == 15

TABELL = ('<table><tr><th>\\(x\\)</th><td>2</td><td>4</td></tr>'
          '<tr><th>\\(f(x)\\)</th><td>24</td><td>192</td></tr></table>')

_pl = Plot(-0.8, 7.2, -8, 104, W=340, H=340).axlar(xt=range(1, 8), yt=range(0, 101, 10))
_pl.kurva(lambda x: 2.5 * x ** 2, 0, 6.42, BLA, 2.5)
_pl.punkt(2, 10, '(2, 10)', -10, -8, ORA, 'end').punkt(6, 90, '(6, 90)', -10, -6, ORA, 'end')
# Rutnätet ska vara mörkt nog att läsa av (#A29EA8), inte Plot-klassens ljusa standardfärg.
GRAF = _pl.svg('Grafen till en potensfunktion som går genom de utsatta punkterna (2, 10) och (6, 90)')
assert GRAF.count('#d7e0e7') > 0
GRAF = GRAF.replace('#d7e0e7', '#A29EA8')


def ersatt(text, par, uid):
    for gammal, ny in par:
        assert text.count(gammal) == 1, (uid, gammal)
        text = text.replace(gammal, ny)
    return text


def u_2_1182(q):
    q['t'] = ('<p>Tabellen visar två värden för en potensfunktion \\(f(x)=ax^n\\).</p>' + TABELL +
              '<p>Bestäm \\(a\\) och \\(n\\).</p>')
    q['s'] = ersatt(q['s'], [
        ('Dela de två punkternas ekvationer så att \\(a\\) försvinner',
         'Två ekvationer ur tabellen: dela \\(f(4)\\) med \\(f(2)\\) så att \\(a\\) försvinner'),
        ('Sätt in \\(n=3\\) och punkten \\((2,\\ 24)\\)', 'Sätt in \\(n=3\\) och \\(f(2)=24\\)'),
    ], q['id'])
    q['ledtrad'] = '<p>Varje kolumn i tabellen ger en ekvation. Dela den ena ekvationen med den andra så försvinner \\(a\\).</p>'
    return q


def u_2_1732(q):
    q['t'] = ('<p>Figuren visar grafen till en potensfunktion \\(y=ax^n\\). Grafen går genom de två utsatta '
              'punkterna.</p>' + GRAF + '<p>Bestäm \\(a\\) och \\(n\\).</p>')
    forsta = '<li><p class="facit-rubrik">Dividera ekvationerna så att \\(a\\) försvinner</p>'
    q['s'] = ersatt(q['s'], [
        (forsta,
         '<li><p class="facit-rubrik">Läs av punkterna \\((2,\\ 10)\\) och \\((6,\\ 90)\\)</p>'
         '<p>Varje punkt ger en ekvation: \\(10=a\\cdot2^n\\) och \\(90=a\\cdot6^n\\).</p></li>' + forsta),
    ], q['id'])
    q['ledtrad'] = ('<p>Läs av de utsatta punkterna och skriv en ekvation för varje. Dividera dem med varandra. '
                    'Vad blir \\(\\frac{6^n}{2^n}\\)?</p>')
    return q


def u_2_1738(q):
    q['t'] = ('<p>För potensfunktionen \\(f(x)=a\\cdot x^n\\) gäller \\(f(4)=10\\) och \\(f(9)=15\\). '
              'Bestäm \\(a\\) och \\(n\\).</p>')
    q['s'] = ersatt(q['s'], [
        ('Dividera ekvationerna så att \\(a\\) försvinner', 'Dividera \\(f(9)\\) med \\(f(4)\\) så att \\(a\\) försvinner'),
        ('Sätt in \\((4,\\ 10)\\) i \\(y=ax^{0{,}5}\\)', 'Sätt in \\(f(4)=10\\) i \\(f(x)=ax^{0{,}5}\\)'),
        ('Pröva \\((9,\\ 15)\\) i \\(y=5x^{0{,}5}\\)', 'Pröva \\(f(9)\\) med \\(f(x)=5x^{0{,}5}\\)'),
    ], q['id'])
    q['ledtrad'] = '<p>Skriv \\(f(4)=10\\) och \\(f(9)=15\\) som ekvationer och dividera dem. Hur hänger \\(\\frac94\\) och \\(\\frac{15}{10}\\) ihop?</p>'
    return q


ANDRINGAR = {'2.1182': u_2_1182, '2.1732': u_2_1732, '2.1738': u_2_1738}


def skriv_objekt(src, uid, q):
    """Byt objektet i bankfilen och behåll dess format (samma logik som `kor` i fas5_hjalp)."""
    a, b, kompakt = span(src, uid, med_form=True)
    if kompakt:
        return src[:a] + json.dumps(q, ensure_ascii=False, separators=(',', ':')) + src[b:]
    rad = src[src.rfind('\n', 0, a) + 1:a]
    indrag = rad[:len(rad) - len(rad.lstrip())]
    if '\n' not in src[a:b] and rad.strip():
        return src[:a] + json.dumps(q, ensure_ascii=False) + src[b:]
    return src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]


def main(skriv):
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    for uid, fn in ANDRINGAR.items():
        g = finns[uid]
        assert g['omr'] == 'potensfunktioner', uid
        src = skriv_objekt(src, uid, fn(json.loads(json.dumps(g))))
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in ANDRINGAR:
            assert q0 == q1, q0['id']
        else:
            for k in ('rättSvar', 'svarstyp', 'svarEtiketter', 'tolerans'):
                assert q0.get(k) == q1.get(k), (q0['id'], k)
    print(f'{len(ANDRINGAR)} uppgifter ändrade')
    if skriv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
