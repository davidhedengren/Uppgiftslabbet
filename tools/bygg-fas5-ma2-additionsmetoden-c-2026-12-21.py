r"""Kvalitetslyft fas 5, Ma2c: additionsmetoden, sista delen 1.1241–1.1272 (32 uppgifter, 21 ändrade, 2026-12-21).

Serien har redan steglistor där rubriken säger vilka termer som tar ut varandra, ledtrådar med matematik och flerval
med kommentarer. Här ändras bara:
- ⇒-kedjor och rader med \qquad delas i en rad per steg;
- mallrubriker (”Ny ekvation”, ”Kontroll”, ”Ställ upp ett ekvationssystem”, ”Lös ut \(a\)”) säger vad steget gör;
- 1.1268 säger ”Vera” i stället för ”hon”.
Svaren är oförändrade. 1.1245, 1.1248–1.1252, 1.1260, 1.1263, 1.1265, 1.1266 och 1.1271 är redan bra.

Kör: python3 tools/bygg-fas5-ma2-additionsmetoden-c-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'additionsmetoden'
MATTE = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
PIL = re.compile(r'\s*(?:\\quad)?\s*\\Rightarrow\s*(?:\\quad)?\s*')


def dela_rad(m):
    r"""En ⇒-kedja eller en rad med \qquad blir en formelrad per steg."""
    inre = m[1]
    if not re.search(r'\\Rightarrow|\\qquad', inre):
        return m[0]
    delar = []
    for bit in PIL.split(inre):
        delar += [x.strip() for x in re.split(r',\s*\\qquad\s*', bit)]
    assert all(delar), inre
    return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in delar)


def rubrik(gammal, ny):
    return (f'<p class="facit-rubrik">{gammal}</p>', f'<p class="facit-rubrik">{ny}</p>')


UPP = 'Ställ upp ett ekvationssystem'
BYT = {
    '1.1244': [rubrik('Ny ekvation', r'Vänsterled och högerled tillsammans ger den nya ekvationen')],
    '1.1247': [rubrik(UPP, 'En ekvation för summan och en för skillnaden')],
    '1.1256': [rubrik('Kontroll', r'Kontroll: addera \(-6x-4y=-16\) och \(6x-5y=7\)')],
    '1.1258': [rubrik(r'Lös ut \(a\)', 'Subtrahera 4 från båda leden')],
    '1.1259': [rubrik(UPP, 'En ekvation för antalet rum och en för antalet sängar'),
               rubrik('Kontroll', 'Kontroll: 16 enkelrum och 24 dubbelrum ger 64 sängar')],
    '1.1262': [rubrik('Ny ekvation', 'Sätt ihop termerna till den nya ekvationen')],
    '1.1264': [rubrik(UPP, 'En ekvation för varje beställning')],
    '1.1268': [rubrik(UPP, 'En ekvation för volymen och en för mängden salt'),
               ('<strong>Svar:</strong> Hon ska ta', '<strong>Svar:</strong> Vera ska ta')],
    '1.1269': [(r'<div class="facit-matte">\[(6x-4y)+(-6x+4y)=10+(-10)\]</div>',
                r'<div class="facit-matte">\[6x-4y=10\]</div><div class="facit-matte">\[-6x+4y=-10\]</div>')],
    '1.1270': [rubrik(UPP, 'Strömmen hjälper till medströms och bromsar motströms')],
    '1.1272': [rubrik(UPP, 'Siffersumman och skillnaden ger två ekvationer'),
               rubrik('Kontroll', r'Kontroll: siffersumman är \(4+7=11\), och talet växer med 27')],
}

TEXT = {
    '1.1268': [('Hon har en lösning', 'Vera har en lösning'),
               ('Hur många liter av varje lösning ska hon ta?', 'Hur många liter av varje lösning behövs?')],
}


def andra(uid):
    def fn(g):
        ut = {}
        s = MATTE.sub(dela_rad, g['s'])
        for gammal, ny in BYT.get(uid, []):
            assert s.count(gammal) == 1, (uid, gammal)
            s = s.replace(gammal, ny)
        assert not re.search(r'\\Rightarrow|\\qquad', s), uid
        assert not re.search(r'facit-rubrik">(Kontroll|Ny ekvation|Ställ upp ett ekvationssystem)</p>', s), uid
        if s != g['s']:
            ut['s'] = s
        if uid in TEXT:
            t = g['t']
            for gammal, ny in TEXT[uid]:
                assert t.count(gammal) == 1, (uid, gammal)
                t = t.replace(gammal, ny)
            ut['t'] = t
        assert ut, uid
        return ut
    return fn


UTAN = ('1.1245', '1.1248', '1.1249', '1.1250', '1.1251', '1.1252', '1.1260', '1.1263', '1.1265', '1.1266',
        '1.1271')  # redan bra
ANDRINGAR = {f'1.{n}': andra(f'1.{n}') for n in range(1241, 1273) if f'1.{n}' not in UTAN}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
