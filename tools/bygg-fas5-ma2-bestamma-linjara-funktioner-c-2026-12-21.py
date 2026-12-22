r"""Kvalitetslyft fas 5, Ma2c: bestamma_linjara_funktioner, tredje delen 1.1497–1.1528 (32 uppgifter, 29 ändrade,
2026-12-21).

Serien har redan rubriker med formler, kontroller och flerval med kommentarer. Här ändras bara:
- ⇒-kedjor och rader med \qquad delas i en rad per steg;
- mallrubriker (”Tolkning”, ”Skriv funktionen”, ”Lös ut \(k\)”) och ensamma ”Kontroll” säger vad som görs eller
  kontrolleras;
- ledtrådar där formler stod som vanlig text (”Sätt in x = 4 och y = −3 i ekvationen.”) skrivs som matematik.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-bestamma-linjara-funktioner-c-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'bestamma_linjara_funktioner'
MATTE = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
PIL = re.compile(r'\s*(?:\\quad)?\s*\\Rightarrow\s*(?:\\quad)?\s*')

# Rader som får ett mellanled eller delas på ett annat sätt.
DELA = {
    r'\frac{1}{2}\cdot\left(-\frac6k\right)\cdot6=12\quad\Rightarrow\quad -\frac{18}{k}=12\quad\Rightarrow\quad k=-1{,}5':
        [r'\frac{1}{2}\cdot\left(-\frac6k\right)\cdot6=12', r'-\frac{18}{k}=12', r'-18=12k',
         r'k=\frac{-18}{12}=-1{,}5'],
    r'2x+1=-x+7\quad\Rightarrow\quad x=2,\ y=5': [r'2x+1=-x+7', r'3x=6', r'x=2', r'y=2\cdot2+1=5'],
    r'2f(x)+5=12x-10+5=12x-5': [r'2f(x)+5=12x-10+5', r'=12x-5'],
}


def dela_rad(m):
    r"""En ⇒-kedja eller en rad med \qquad blir en formelrad per steg."""
    inre = m[1]
    if inre in DELA:
        return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in DELA[inre])
    if not re.search(r'\\Rightarrow|\\qquad|\\quad', inre):
        return m[0]
    delar = []
    for bit in PIL.split(inre):
        delar += [x.strip() for x in re.split(r',\s*\\qquad\s*|,\s*\\quad\s*', bit)]
    assert all(delar), inre
    return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in delar)


RUBRIK = {
    '1.1502': ('Skriv funktionen', r'Sätt in \(k=40\) och \(m=200\)'),
    '1.1503': ('Tolkning', r'Tolkning av \(k=12\)'),
    '1.1513': ('Tolkning', r'Sätt in \(k=-15\) och \(m=120\)'),
    '1.1514': ('Tolkning', r'Tolkning av \(m=19\)'),
    '1.1517': (r'Lös ut \(k\)', r'Subtrahera 5 från båda leden och dela med 4'),
    '1.1519': (r'Lös ut \(m\)', r'Sätt in \(k=3\) i \(2k+m=1\)'),
    '1.1526': (r'Lös ut \(a\)', r'Multiplicera båda leden med \(a-2\) och samla \(a\)-termerna'),
}

# En ensam rubrik ”Kontroll” säger inte vad som kontrolleras (facitgranskning 2026-10-25).
KONTROLL = {
    '1.1519': r'Kontroll med båda villkoren',
    '1.1523': r'Kontroll: båda taxiresorna kostar 275 kr för 15 km',
    '1.1524': r'Kontroll: triangeln med \(k=-1{,}5\) har arean 12',
    '1.1525': r'Kontroll: båda ljusen är 18 cm efter 4 timmar',
    '1.1526': r'Kontroll: riktningskoefficienten med \(a=3{,}5\)',
    '1.1527': r'Kontroll: båda leden blir \(12x-5\)',
}

# Ledtrådar: (en bit av den gamla texten som skydd, ny text).
LT = {
    '1.1497': ('ut k', r'Räkna först ut \(k\) med de två punkterna. Sätt sedan in en av punkterna för att få \(m\).'),
    '1.1498': ('om m', r'En av punkterna ligger på \(y\)-axeln. Vad säger den om \(m\)?'),
    '1.1499': ('k = −4', r'Sätt in \(k=-4\) och punktens koordinater i \(y=kx+m\).'),
    '1.1500': ('f(0)', r'\(f(0)\) är värdet där grafen skär \(y\)-axeln.'),
    '1.1501': ('y-axeln', r'Läs av var linjen skär \(y\)-axeln. Hur mycket ökar \(y\) när \(x\) ökar med 1?'),
    '1.1504': ('ändringen i y', r'Dela ändringen i \(y\) med ändringen i \(x\). Var noga med tecknen.'),
    '1.1505': ('Vad är m', r'Vad har parallella linjer gemensamt? Vad är \(m\) för en linje genom origo?'),
    '1.1506': ('Vilket m', r'Vilket \(m\) ger punkten på \(y\)-axeln? Är linjen växande eller avtagande?'),
    '1.1507': ('x = 0', r'Vilket \(y\)-värde hör till \(x=0\)? Hur mycket ökar \(y\) för varje steg?'),
    '1.1509': ('Räkna ut k', r'Räkna ut \(k\). Sätt sedan in den punkt som ger enklast räkning.'),
    '1.1510': ('Δy', r'Var noga med minustecknen när du räknar \(\Delta y\).'),
    '1.1511': ('f(−2)', r'\(f(-2)=-1\) betyder att punkten \((-2,\ -1)\) ligger på grafen.'),
    '1.1512': ('−1', r'Produkten av riktningskoefficienterna för två vinkelräta linjer är \(-1\).'),
    '1.1513': ('startvolymen', r'Läs av startvolymen och när tanken är tom.'),
    '1.1517': ('x = 4', r'Sätt in \(x=4\) och \(y=-3\) i ekvationen.'),
    '1.1518': ('ihop med x', r'Vilket tal hör ihop med \(x\), och vilket betalar man även utan sms?'),
    '1.1519': ('f(1), f(3)', r'Skriv \(f(1)\), \(f(3)\) och \(f(5)\) med \(k\) och \(m\). Då får du ett '
                             r'ekvationssystem.'),
    '1.1522': ('ut k', r'Räkna först ut \(k\) för linjen genom origo. Vilket \(k\) har en linje som är vinkelrät '
                       r'mot den?'),
    '1.1524': ('x-axeln', r'Var skär linjen \(x\)-axeln? Uttryck triangelns bas med \(k\).'),
    '1.1526': ('Ställ upp k', r'Ställ upp \(k\) med båda punkterna och sätt uttrycket lika med 3.'),
    '1.1527': ('f(2x)', r'Skriv \(f(2x)\) och \(2f(x)+5\) med \(k\) och \(m\). Vad måste gälla för att de ska vara '
                        r'lika för alla \(x\)?'),
    '1.1528': ('y-axeln', r'Bestäm hörnen. Var på sidan längs \(y\)-axeln ska linjen träffa för att de två delarna '
                          r'ska få samma area?'),
}


def andra(uid):
    def fn(g):
        ut = {}
        s = MATTE.sub(dela_rad, g['s'])
        if uid in RUBRIK:
            gammal, ny = RUBRIK[uid]
            nyckel = f'<p class="facit-rubrik">{gammal}</p>'
            assert s.count(nyckel) == 1, uid
            s = s.replace(nyckel, f'<p class="facit-rubrik">{ny}</p>')
        if uid in KONTROLL:
            nyckel = '<p class="facit-rubrik">Kontroll</p>'
            assert s.count(nyckel) == 1, uid
            s = s.replace(nyckel, f'<p class="facit-rubrik">{KONTROLL[uid]}</p>')
        assert not re.search(r'\\Rightarrow|\\qquad', s), uid
        if s != g['s']:
            ut['s'] = s
        if uid in LT:
            skydd, ny = LT[uid]
            assert skydd in g['ledtrad'] and r'\(' not in g['ledtrad'], (uid, g['ledtrad'])
            ut['ledtrad'] = f'<p>{ny}</p>'
        assert ut, uid
        return ut
    return fn


UTAN = ('1.1508', '1.1515', '1.1516')  # redan bra
ANDRINGAR = {f'1.{n}': andra(f'1.{n}') for n in range(1497, 1529) if f'1.{n}' not in UTAN}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
