r"""Ma3c: 36 facit med allmänna rubriker (2026-12-17).

tools/facit-rubriker-2026-10-27.test.js förbjuder rubriker som bara säger ”Sätt in”, ”Lös ekvationen”, ”Förenkla”
eller ”Svar” i de färdiga områdena. 36 kort i kapitel 1–2, de flesta tillagda i december, hade sådana rubriker. Varje
rubrik skrivs nu för hand och säger vad steget gör: vilket värde som sätts in var, eller vilken ekvation som löses.

Dessutom förmågor: 3.1091 (given T(t), största värdet) och 3.912 (given P(t), tidpunkt för största värdet) skrevs om i
dubblettpassen och fick modellering. En given modell är procedur (beslutet 2026-12-02), så båda är nu bara procedur.

  python -X utf8 tools/mato1-facitrubriker-2026-12-17.py [--skriv]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

GEN = re.compile(r'^(Steg \d+|Lös ekvationen|Lös|Förenkla|Beräkna|Svar|Derivera|Sätt in|Faktorisera|Multiplicera ut|Kontrollera|Metod)\.?$', re.I)
INSATT = 'Sätt in värdena i förändringskvoten'
MEDEL = 'Sätt in värdena i medelhastigheten'
DIFF = 'Sätt in funktionsvärdena i differenskvoten'
# (kort, steg räknat från 1) -> ny rubrik
NY = {
    ('2.1727', 2): r'Lös ekvationen \(\dfrac{1}{2\sqrt x}=\dfrac{1}{10}\)',
    ('1.1552', 2): r'Förkorta kvoten med \(h\)',
    ('1.1575', 3): r'Sätt in \(x=121\) i det förkortade uttrycket',
    ('1.1582', 3): r'Sätt in \(x=3\) i det förkortade uttrycket',
    ('1.1583', 3): r'Sätt in \(x=0\) i det förkortade uttrycket',
    ('1.1591', 3): r'Sätt in \(x=4\) i det förkortade uttrycket',
    ('1.1600', 2): r'Funktionsvärdet \(f(5)\)',
    ('2.1762', 2): INSATT,
    ('2.1764', 2): r'Sätt in punkterna \((0,\,-1)\) och \((5,\,6)\)',
    ('2.1766', 2): INSATT,
    ('2.1767', 2): INSATT,
    ('2.1769', 2): MEDEL,
    ('2.1777', 2): MEDEL,
    ('2.1779', 2): MEDEL,
    ('2.1780', 2): INSATT,
    ('2.1782', 2): INSATT,
    ('2.1788', 2): r'Lös ekvationen \(h(T)=0\) med \(T\gt0\)',
    ('2.1810', 2): 'Sätt in värdena i uppskattningen',
    ('2.1814', 2): 'Sätt in värdena i uppskattningen',
    ('2.1826', 2): DIFF,
    ('2.1828', 2): DIFF,
    ('2.1830', 2): DIFF,
    ('2.1855', 2): DIFF,
    ('2.1856', 3): r'Förkorta med \(2h\)',
    ('2.1858', 2): r'Lös ekvationen \(8x+2=0\)',
    ('2.1859', 2): r'Lös ekvationen \(3x^2=75\)',
    ('2.1865', 2): r'Sätt in \(x=50\) i derivatan',
    ('2.1866', 2): r'Sätt in \(t=2\) i derivatan',
    ('2.1867', 2): r'Lös ekvationen \(2x+5=0\)',
    ('2.1869', 2): r'Lös ekvationen \(3x^2=6\)',
    ('2.1875', 2): r'Lös ekvationen \(14-10t=0\)',
    ('2.1883', 2): r'Lös ekvationen \(-0{,}04x+12=0\)',
    ('2.1904', 3): r'Tangentens ekvation \(y=kx+m\)',
    ('2.1905', 2): r'Lös ekvationen \(2\sqrt x=20\)',
    ('2.1906', 3): r'Lös ekvationen \(1{,}5\sqrt x=7{,}5\)',
    ('2.1910', 2): r'Lös ekvationen \(x^2=4\)',
}
RUB = re.compile(r'<p class="facit-rubrik">([^<]*)</p>')


def byt_i(s, steg, ny):
    """Byt den allmänna rubriken i steg nr `steg` (1-baserat) i facit s. Returnerar None om steget saknas."""
    li = [m for m in re.finditer(r'<li>([\s\S]*?)</li>', s)]
    if len(li) < steg:
        return None
    m = li[steg - 1]
    r = RUB.search(m.group(1))
    if not r or not GEN.match(r.group(1).strip()):
        return None
    start = m.start(1) + r.start(1)
    return s[:start] + ny + s[m.start(1) + r.end(1):]


def main():
    k = Kortbyte('mato1')
    for (uid, steg), ny in NY.items():
        q = k.kopia(uid)
        gjort = 0
        nytt = byt_i(q['s'], steg, ny)
        if nytt is not None:
            q['s'] = nytt
            gjort += 1
        for d in q.get('spelDelar') or []:
            nytt = byt_i(d.get('s') or '', steg, ny)
            if nytt is not None:
                d['s'] = nytt
                gjort += 1
        assert gjort, uid
        k.byt(q)
    for uid in ('3.1091', '3.912'):
        q = k.kopia(uid)
        assert 'modellering' in q['formaga'], uid
        q['formaga'] = ['procedur']
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
