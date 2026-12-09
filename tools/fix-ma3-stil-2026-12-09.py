"""Stilguide och facitmall i omgång 30–31 (derivata_polynom och deriverbarhet 2026-12-09).

Användaren 2026-12-09: ”det är viktigt att du hela tiden håller dig till riktlinjerna som finns i repot vad gäller
språk, format och liknande.” Enligt agent/SPRAKOMSKRIVNING_INSTRUKTION.md (punkt 3 och 4) skrivs ”Figuren visar …”,
”I tabellen visas …” och ”För funktionen f gäller att …”, och enligt agent/FACITMALL.md ska rubrikerna vara
specifika (inte ”Tolka tecknet” eller ”Läs av i figuren”). Samma ändringar finns i byggskripten, så en ombyggnad ger
samma text.

  python tools/fix-ma3-stil-2026-12-09.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import bankpatch  # noqa: E402

ROT = Path(__file__).parent
FIL = str(ROT.parent / 'uppgiftermato1.js')
BYGG = {
    'ma3 derivata_polynom 2026-12-09': ROT / 'bygg-ma3-derivata-polynom-2026-12-09.py',
    'ma3 deriverbarhet 2026-12-09': ROT / 'bygg-ma3-deriverbarhet-2026-12-09.py',
}
F = r'För funktionen \(f\) gäller att \(f^{\prime}(x)='
# (id, fält, gammal text, ny text)
ANDR = [
    ('2.1572', 't', r'Derivatan till en funktion är \(f^{\prime}(x)=', F),
    ('2.1585', 't', r'Derivatan till en funktion är \(f^{\prime}(x)=', F),
    ('2.1586', 't', r'Derivatan till en funktion är \(f^{\prime}(x)=', F),
    ('2.1572', 's', "Tolka tecknet", r"\(f^{\prime}(1)=-4\lt0\): grafen lutar nedåt där \(x=1\)"),
    ('2.1585', 's', "Tolka med grafen till derivatan", r"Parabeln \(y=x^2-4\) ligger under x-axeln mellan nollställena"),
    ('2.1586', 's', "Tolka tecknet", r"\(f^{\prime}(3)=-4\lt0\) ger avtagande"),
    ('2.1591', 's', "Läs av i figuren", r"Derivatans graf skär x-axeln i \(x=3\)"),
    ('3.1529', 't', r'Grafen till \(f\) består av två räta delar.', r'Figuren visar grafen till \(f\), som består av två räta delar.'),
    ('3.1530', 't', 'Grafen visar avgiften', 'Figuren visar avgiften'),
    ('3.1531', 't', 'Grafen visar höjden', 'Figuren visar höjden'),
    ('3.1535', 't', 'Grafen visar höjden', 'Figuren visar höjden'),
    ('3.1536', 't', 'Tabellen visar differenskvoten', 'I tabellen visas differenskvoten'),
]


def main():
    src = open(FIL, encoding='utf-8').read()
    bank = {q['id']: q for q in json.loads(src[src.index('['):src.rindex(']') + 1])}
    per_id = {}
    for uid, falt, gammal, ny in ANDR:
        q = bank[uid]
        assert q.get('tillagd') in BYGG, uid
        per_id.setdefault(uid, []).append((falt, gammal, ny))
        # byggskriptet
        b = BYGG[q['tillagd']]
        txt = b.read_text(encoding='utf-8')
        if gammal in txt:
            txt = txt.replace(gammal, ny, 1)
            b.write_text(txt, encoding='utf-8', newline='')

    def byt(uid):
        def fn(q):
            for falt, gammal, ny in per_id[uid]:
                if gammal not in q[falt] and ny in q[falt]:
                    continue
                assert q[falt].count(gammal) == 1, (uid, gammal)
                q[falt] = q[falt].replace(gammal, ny)
                if falt == 't' and q.get('spelIntro') and gammal in q['spelIntro']:
                    q['spelIntro'] = q['spelIntro'].replace(gammal, ny)
        return fn

    bankpatch.andra(FIL, {uid: byt(uid) for uid in per_id})
    print('ändrat', sorted(per_id))


if __name__ == '__main__':
    main()
