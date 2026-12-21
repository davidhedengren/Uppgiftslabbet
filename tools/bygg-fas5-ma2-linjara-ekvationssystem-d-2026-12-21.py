r"""Kvalitetslyft fas 5, Ma2c: linjara_ekvationssystem, sista delen 1.1561–1.1592 (32 uppgifter, 31 ändrade,
2026-12-21).

Serien har redan steglistor med metoden i rubriken och flerval med kommentarer. Här ändras bara:
- ⇒-kedjor och rader med \qquad delas i en rad per steg, och några rader får ett mellanled;
- mallrubriken ”Kontroll: sätt in \(x\) och \(y\) i båda ekvationerna” säger vilka värden som prövas och var, och
  ”Slutsats”, ”Lösningen” och ensamma ”Kontroll” säger vad steget visar;
- ledtrådar där variabler och formler stod som vanlig text (”Sätt in x = −1 och y = 4”) skrivs som matematik;
- ”hon” och ”han” i 1.1581 och 1.1588 blir namn.
Svaren är oförändrade. 1.1568 är redan bra.

Kör: python3 tools/bygg-fas5-ma2-linjara-ekvationssystem-d-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'linjara_ekvationssystem'
MATTE = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
PIL = re.compile(r'\s*(?:\\quad)?\s*\\Rightarrow\s*(?:\\quad)?\s*')
MALL = r'<p class="facit-rubrik">Kontroll: sätt in \(x\) och \(y\) i båda ekvationerna</p>'

# Rader som får ett mellanled eller delas på ett annat sätt, per uppgift.
DELA = {
    '1.1565': {r'x=4': [r'2x-1=x+3', r'2x-x=3+1', r'x=4']},
    '1.1569': {r'3x-2=-x+2\quad\Rightarrow\quad x=1,\qquad y=1': [r'3x-2=-x+2', r'4x=4', r'x=1',
                                                                    r'y=3\cdot1-2=1']},
    '1.1572': {r'3y-y=10\quad\Rightarrow\quad y=5,\qquad x=15': [r'3y-y=10', r'2y=10', r'y=5', r'x=3\cdot5=15']},
    '1.1573': {r'5-2y=1\quad\Rightarrow\quad y=2': [r'5-2y=1', r'-2y=-4', r'y=2'],
               r'3\cdot5+2\cdot2=19': [r'3\cdot5+2\cdot2=15+4=19']},
    '1.1575': {r'2\cdot2-3\cdot(-3)=4+9=13': [r'4\cdot2+(-3)=8-3=5', r'2\cdot2-3\cdot(-3)=4+9=13']},
    '1.1576': {r'2(11-y)+5y=40\quad\Rightarrow\quad 22+3y=40\quad\Rightarrow\quad y=6':
               [r'2(11-y)+5y=40', r'22+3y=40', r'3y=18', r'y=6']},
    '1.1579': {r'2v=240\quad\Rightarrow\quad v=120,\qquad b=80': [r'2v=240', r'v=120', r'b=200-120=80']},
    '1.1580': {r'89(15-i)+149i=1\,755\quad\Rightarrow\quad 1\,335+60i=1\,755\quad\Rightarrow\quad i=7':
               [r'89(15-i)+149i=1\,755', r'1\,335+60i=1\,755', r'60i=420', r'i=7']},
    '1.1581': {r'5f+10(18-f)=125\quad\Rightarrow\quad 180-5f=125\quad\Rightarrow\quad f=11':
               [r'5f+10(18-f)=125', r'180-5f=125', r'-5f=-55', r'f=11']},
    '1.1583': {r'2(2b-1)+b=13\quad\Rightarrow\quad 5b=15\quad\Rightarrow\quad b=3':
               [r'2(2b-1)+b=13', r'4b-2+b=13', r'5b=15', r'b=3']},
    '1.1584': {r'0{,}3x+0{,}8(10-x)=5\quad\Rightarrow\quad 8-0{,}5x=5\quad\Rightarrow\quad x=6':
               [r'0{,}3x+0{,}8(10-x)=5', r'0{,}3x+8-0{,}8x=5', r'8-0{,}5x=5', r'-0{,}5x=-3', r'x=6']},
    '1.1587': {r'x+2(2x-2)=16\quad\Rightarrow\quad 5x=20\quad\Rightarrow\quad x=4':
               [r'x+2(2x-2)=16', r'x+4x-4=16', r'5x=20', r'x=4']},
    '1.1589': {r'7(a+3)=5(1+3a)\quad\Rightarrow\quad 7a+21=5+15a\quad\Rightarrow\quad a=2':
               [r'7(a+3)=5(1+3a)', r'7a+21=5+15a', r'16=8a', r'a=2']},
    '1.1590': {r'160(5-p)+240p=1\,080\quad\Rightarrow\quad 800+80p=1\,080\quad\Rightarrow\quad p=3{,}5':
               [r'160(5-p)+240p=1\,080', r'800+80p=1\,080', r'80p=280', r'p=3{,}5']},
    '1.1592': {r'l+30=2l-20\quad\Rightarrow\quad l=50': [r'l+20+10=2(l-10)', r'l+30=2l-20', r'l=50']},
}


def dela_rad(uid):
    def fn(m):
        r"""En ⇒-kedja eller en rad med \qquad blir en formelrad per steg."""
        inre = m[1]
        egna = DELA.get(uid, {})
        if inre in egna:
            return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in egna[inre])
        if not re.search(r'\\Rightarrow|\\qquad|\\quad', inre):
            return m[0]
        delar = []
        for bit in PIL.split(inre):
            delar += [x.strip() for x in re.split(r',\s*\\qquad\s*|,\s*\\quad\s*', bit)]
        assert all(delar), inre
        return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in delar)
    return fn


# Mallrubriken för kontrollen ersätts med de värden som prövas.
KONTROLL = {
    '1.1561': r'Kontroll: \(x=7\) och \(y=3\) i båda ekvationerna',
    '1.1563': r'Kontroll: \(x=3\) och \(y=4\) i båda ekvationerna',
    '1.1564': r'Pröva \((3,\ 2)\) i båda ekvationerna',
    '1.1565': r'Kontroll: \(x=4\) ger \(y=7\) även i \(y=2x-1\)',
    '1.1573': r'Kontroll: \(x=5\) och \(y=2\) i \(3x+2y=19\)',
    '1.1575': r'Kontroll: \(x=2\) och \(y=-3\) i båda ekvationerna',
    '1.1583': r'Kontroll: \(a=5\), \(b=3\), \(x=2\) och \(y=1\) i det givna systemet',
    '1.1587': r'Kontroll: \(x=4\) och \(y=6\) i ekvationen med bråk',
    '1.1589': r'Kontroll: med \(a=2\) ska lösningen ha \(y=3x\)',
}

# Övriga rubriker och textstycken: (gammal text, ny text).
BYT = {
    '1.1564': [('<p>Pröva \\((3,\\ 2)\\):</p>', '')],
    '1.1569': [('<p class="facit-rubrik">Lösningen</p>',
                r'<p class="facit-rubrik">Skärningspunkten: sätt högerleden lika</p>')],
    '1.1570': [(r'<p class="facit-rubrik">Sätt in \(x=-1\) och \(y=4\) i \(2x+y=2\)</p>',
                r'<p class="facit-rubrik">Sätt in punkten i \(2x+y=2\)</p>'),
               (r'<p class="facit-rubrik">Sätt in i \(x-y=-5\)</p>',
                r'<p class="facit-rubrik">Sätt in punkten i \(x-y=-5\)</p>'),
               ('<p class="facit-rubrik">Slutsats</p>',
                '<p class="facit-rubrik">Punkten stämmer i båda ekvationerna</p>'),
               (r'så \((-1,\ 4)\) är lösningen till systemet.',
                r'så \((-1,\ 4)\) ligger på båda linjerna. Den är linjernas skärningspunkt.')],
    '1.1577': [('<p class="facit-rubrik">Kontroll med den andra ekvationen</p>',
                r'<p class="facit-rubrik">Kontroll: \((3,\ 2)\) stämmer också i \(x-y=1\)</p>')],
    '1.1588': [('<p class="facit-rubrik">Kontroll om 12 år</p>',
                '<p class="facit-rubrik">Kontroll: om 12 år är Åsa 48 år och sonen 24 år</p>')],
    '1.1589': [('<p>Med \\(a=2\\) blir \\(5x=5\\), så \\(x=1\\) och \\(y=3\\).</p>',
                r'<p>Med \(a=2\) blir \(5x=5\), så \(x=1\) och \(y=3=3\cdot1\).</p>')],
    '1.1592': [('<p class="facit-rubrik">Kontroll</p>',
                '<p class="facit-rubrik">Kontroll: båda villkoren stämmer för 70 kr och 50 kr</p>'),
               (r'<p class="facit-rubrik">Den första ekvationen ger \(k=l+20\). Sätt in i den andra</p>',
                r'<p class="facit-rubrik">Den första ekvationen ger \(k=l+20\). Sätt in det i den andra</p>')],
}

TEXT = {
    '1.1581': ('har hon?', 'har Lisa?'),
    '1.1588': ('Om 12 år är hon dubbelt så gammal som han.', 'Om 12 år är Åsa dubbelt så gammal som sonen.'),
}

# Ledtrådar: (en bit av den gamla texten som skydd, ny text).
LT = {
    '1.1561': ('med y', r'Vad händer med \(y\)-termerna om du adderar ekvationerna?'),
    '1.1562': ('vad y är', r'Den första ekvationen säger vad \(y\) är. Sätt in det i den andra.'),
    '1.1563': ('−y och +y', r'Termerna \(-y\) och \(+y\) tar ut varandra om du adderar ekvationerna.'),
    '1.1565': ('med y =', r'Båda ekvationerna börjar med \(y=\). Sätt högerleden lika med varandra.'),
    '1.1566': ('k och b', r'Kalla priserna \(k\) och \(b\). Vad säger var och en av de två meningarna?'),
    '1.1569': ('framför x', r'Jämför talen framför \(x\). Vad betyder det för linjerna?'),
    '1.1570': ('x = −1', r'Sätt in \(x=-1\) och \(y=4\) i båda ekvationerna.'),
    '1.1572': ('3y', r'Skriv en ekvation för varje mening. Om det mindre talet är \(y\) är det större \(3y\).'),
    '1.1573': ('y-termerna', r'Titta på \(y\)-termerna. Vad händer om du adderar ekvationerna?'),
    '1.1574': ('y-termerna', r'Ingen variabel försvinner direkt. Multiplicera den andra ekvationen så att '
                             r'\(y\)-termerna blir lika.'),
    '1.1575': ('ut y', r'Lös ut \(y\) ur den första ekvationen. Var noga med minustecknet när du sätter in.'),
    '1.1577': ('där a', r'Sätt in den givna lösningen i ekvationen där \(a\) finns.'),
    '1.1579': ('v och b', r'Kalla priserna \(v\) och \(b\). Pröva att addera och subtrahera ekvationerna.'),
    '1.1582': ('k och m', r'Varje punkt ger en ekvation där \(k\) och \(m\) är de obekanta.'),
    '1.1583': ('a och b', r'Sätt in den givna lösningen. Då får du ett nytt system där \(a\) och \(b\) är de '
                          r'obekanta.'),
    '1.1586': ('x-termerna', r'Multiplicera den första ekvationen så att \(x\)-termerna blir lika.'),
    '1.1589': ('y = 3x', r'Sätt in \(y=3x\) i båda ekvationerna. Då får du två ekvationer med \(x\) och \(a\).'),
    '1.1591': ('3y', r'Vilket tal ska den andra ekvationen delas med för att \(y\)-termen ska bli \(3y\)?'),
}


def andra(uid):
    def fn(g):
        ut = {}
        s = MATTE.sub(dela_rad(uid), g['s'])
        for gammal, ny in BYT.get(uid, []):
            assert s.count(gammal) == 1, (uid, gammal)
            s = s.replace(gammal, ny)
        if uid in KONTROLL:
            assert s.count(MALL) == 1, uid
            s = s.replace(MALL, f'<p class="facit-rubrik">{KONTROLL[uid]}</p>')
        assert MALL not in s, uid
        assert not re.search(r'\\Rightarrow|\\qquad|\\quad', s), uid
        assert '<p class="facit-rubrik">Kontroll</p>' not in s, uid
        if s != g['s']:
            ut['s'] = s
        if uid in TEXT:
            gammal, ny = TEXT[uid]
            assert g['t'].count(gammal) == 1, uid
            ut['t'] = g['t'].replace(gammal, ny)
        if uid in LT:
            skydd, ny = LT[uid]
            assert skydd in g['ledtrad'] and r'\(' not in g['ledtrad'], (uid, g['ledtrad'])
            ut['ledtrad'] = f'<p>{ny}</p>'
        assert ut, uid
        return ut
    return fn


UTAN = ('1.1568',)  # redan bra
ANDRINGAR = {f'1.{n}': andra(f'1.{n}') for n in range(1561, 1593) if f'1.{n}' not in UTAN}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
