# Omgång 72: rubriker i facit som var två hela meningar. Rubriken har lagen eller det man gör,
# och iakttagelsen står i steget under.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

# A = första meningen är rubrik, B = andra meningen är rubrik. Den andra hamnar i steget.
# (rubrik, text) = egen lydelse. Nyckeln är början av den gamla rubriken.
VAL = {
    'fy1': {
        '4.16': {'Varje del': (r'Parallellkoppling: \(k_p=k_1+k_2\) för \(n\) delar', r'Varje del har fjäderkonstanten \(k_{\text{del}}=nk\).')},
        '4.33': 'B', '4.303': 'B', '3.653': 'B', '3.686': 'B', '3.657': 'B', '3.659': 'B', '3.719': 'B', '4.498': 'B',
        '4.154': {'Lodrät jämvikt': (r'Newtons andra lag vågrätt: \(F_s\cos30^\circ-\mu N=ma\)', r'Lodrät jämvikt ger \(N=mg-F_s\sin30^\circ\). Sätt in \(N\) och lös ut \(F_s\).')},
        '4.675': {'Gör om': (r'Newtons andra lag: \(F_{\text{res}}=ma\)', 'Gör om till kilogram: 25,0 g = 0,0250 kg.')},
        '4.677': {'Gör om': (r'Newtons andra lag, lös ut massan: \(m=\dfrac{F_{\text{res}}}{a}\)', r'Gör om till newton: 6,20 µN = \(6{,}20\cdot10^{-6}\) N.')},
        '4.901': 'B', '8.778': 'B', '8.750': 'B', '8.751': 'B', '8.772': 'B',
        '8.752': {'Första': (r'Parallellkoppling: \(\frac{1}{R}=\frac{1}{R_1}+\frac{1}{R_2}\)', 'Börja med R₁ och R₂.'), 'De två': 'B'},
        '8.756': {'L₁': (r'Seriekoppling: \(R=R_1+R_2\)', 'L₁ och L₂ sitter i samma gren.')},
        '8.758': {'Den tredje': (r'Seriekoppling: \(R=R_1+R_2\)', 'Börja med den tredje grenen, där R₃ och R₄ sitter.')},
        '8.803': {'Lamporna': (r'Parallellkoppling: \(\frac{1}{R}=\frac{1}{R_1}+\frac{1}{R_2}\)', 'Börja med lamporna.'),
                  'De två': (r'Seriekoppling: \(R=R_1+R_2\)', 'De två delarna ligger i serie.')},
        '8.804': {'R₁': (r'Seriekoppling: \(R=R_1+R_2\)', 'R₁ och R₂ sitter i samma gren.')},
        '8.806': {'Grenens': (r'Seriekoppling: \(R=R_1+R_2\)', 'Börja med grenens resistans.')},
        '3.945': {'Bilen': ('Sträcka vid konstant fart och vid konstant acceleration', r'Bilen har \(s=v\cdot t\). För polisbilen gäller')},
    },
    'ma1': {
        '0.18': {'Halvor': ('Skriv bråken som sjättedelar och addera täljarna', '')},
        '0.30': 'B', '0.932': 'B', '0.943': 'B', '0.1207': 'B', '0.1210': 'B', '0.108': 'B',
        '0.84': {'Kalla': (r'Med \(a=1\) blir summan för stor', r'Kalla det mindre talet \(a\).'), 'Alltså': 'B'},
        '1.04': 'A', '1.444': 'A', '1.168': 'A', '1.97': 'A', '1.22': 'B', '1.203': 'B',
        '1.1747': 'B', '1.1770': 'B',
        '1.1773': {'Låt': ('De tre bitarna är tillsammans 260 cm', r'Låt den första biten vara \(x\) cm. Då är den andra \(3x\) och den tredje \(3x-20\).')},
        '1.1774': {'Låt': ('Alla fyra tillsammans har arbetat tre gånger så länge som Bea', r'Låt Ali ha arbetat \(x\) år. Då har Bea \(x+4\), Calle \(2x\) och Dan 2 år.')},
        '1.1780': {'Låt': ('Omkretsen är 120 cm', r'Låt bredden vara \(x\) cm. Då är längden \(x+20\) cm.')},
        '1.1783': 'B', '1.1816': 'A', '1.1829': 'B', '1.1831': 'B', '1.1837': 'A', '1.1885': 'A', '1.1869': 'B',
        '1.1862': {r'\(x': ('Samma nämnare: addera täljarna', r'Nämnaren får inte vara noll, så \(x\neq 0\).')},
        '1.1891': {'Låt': (r'Skriv arbetstiderna med \(x\)', r'Låt Omar ha arbetat \(x\) år nu. Då har Karin arbetat \(x+10\) år.')},
        '2.796': 'A',
    },
    'mato1': {
        **{i: 'B' for i in ('2.1265 4.663 3.1382 3.1387 4.762 4.779 4.789 2.1531 2.1534 4.837 4.838 4.848 4.853 4.854 4.856 '
                            '3.1486 3.1487 3.1493 2.1550 2.1556 4.881 3.1529 3.1530 3.1535 1.1508 1.1518 1.1519 1.1701 1.1702 3.1571').split()},
        **{i: 'A' for i in ('1.990 1.995 1.1284 1.1291 1.1292 1.1303 1.1385 1.1389 1.1391 1.1396 1.1399 4.793 4.798 2.1543 3.1542 '
                            '1.1515 2.1724 2.1751 1.1677').split()},
        '2.1266': {'Derivera': (r'Talet \(\ln0{,}8\) är negativt, så derivatan är negativ', '')},
        '4.847': {'Den tredje': (r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\)', 'Räkna ut den tredje kanten.')},
        '4.858': {'Först': (r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\)', r'Börja med sidan \(BC\).')},
        '4.854': {'Först': (r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\)', r'Börja med sidan \(AC\), som ligger mitt emot \(B\).')},
        '3.1523': {r'\(P': ('Avståndsformeln i kvadrat', r'Punkten på linjen är \(P=(x,\,2x)\).')},
        '4.922': {'Ovanför': (r'Lika långt i höjdled som i sidled: \(60\sin v=-60\cos v\)', r'Spetsen är ovanför leden, så \(\sin v\gt0\). Den är till vänster, så \(\cos v\lt0\).')},
        '2.1760': {'Tangentens': (r"Tangentens lutning är derivatans värde: \(k=f'(a)\)", r'Tangenten går genom punkten \((a,\ a^2)\).')},
        '1.1628': {'Fall 1': ('Fall 1: andragradsfaktorn har en dubbelrot', ''), 'Fall 2': ('Fall 2: andragradsfaktorn har två olika rötter', '')},
    },
    'mato2': {
        '1.289': 'A', '2.760': 'A',
        '2.244': {'Låt': ('Arean 12 m² ger höjden', r'Låt bredden vara \(x\) m.'),
                  'Sätt': ('Kostnaden är pris gånger längd', 'Sätt priset för sidokanterna till 1 per meter. Då kostar över- och underkanten 2 per meter.')},
        '1.721': {'Dra': ('Dra roten ur båda leden: två tecken', '')},
    },
}
SKILJ = re.compile(r'(?<=[a-zåäöA-Z0-9)²])\. (?=[A-ZÅÄÖ\\])')
RUB = re.compile(r'<p class="facit-rubrik">((?:(?!</p>)[\s\S])*)</p>')
P = lambda rub, text: '<p class="facit-rubrik">' + rub + '</p>' + ('<p>' + text + '</p>' if text else '')
MAT = r'((?:\\\((?:(?!\\\))[^<])*\\\)|[^<.\\])*)'
# Samma rubrik i många kort i Ma1.
MA1 = [
    (re.compile(r'Alla termer innehåller ' + MAT + r'\. Den lägsta potensen som finns i alla termer bryts ut'),
     lambda m: P('Bryt ut den lägsta potensen som finns i alla termer', 'Alla termer innehåller ' + m.group(1) + '.')),
    (re.compile(r'Alla termer är negativa\. (Bryt ut [\s\S]*)'), lambda m: P(m.group(1), 'Alla termer är negativa.')),
    (re.compile(r'(Siffran efter \w+ är \d)\. Den är 5 eller större, så avrunda uppåt'),
     lambda m: P(m.group(1) + ': avrunda uppåt', 'Siffrorna 5–9 ger avrundning uppåt.')),
    (re.compile(r'(Siffran efter \w+ är \d)\. Den är mindre än 5, så avrunda nedåt'),
     lambda m: P(m.group(1) + ': avrunda nedåt', 'Siffrorna 0–4 ger avrundning nedåt.')),
]


def dela(r):
    # Punkter inne i \( \) räknas inte som meningsslut.
    for m in SKILJ.finditer(r):
        if r[:m.start()].count(r'\(') == r[:m.start()].count(r'\)'):
            return r[:m.start()], r[m.end():]
    return None


def ny(kurs, val, s):
    def byt(m):
        r = m.group(1)
        if kurs == 'ma1':
            for mon, f in MA1:
                t = mon.fullmatch(r)
                if t:
                    return f(t)
        if not val:
            return m.group(0)
        d = dela(r)
        if not d:
            return m.group(0)
        v = val if isinstance(val, str) else next((x for k, x in val.items() if r.startswith(k)), None)
        if v == 'A':
            return P(d[0], d[1] + '.')
        if v == 'B':
            return P(d[1], d[0] + '.')
        return P(*v) if v else m.group(0)
    return RUB.sub(byt, s)


def main(skriv, ex):
    for kurs in ('fy1', 'ma1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)
            val = VAL[kurs].get(uid)
            for o in [q] + [d for d in q.get('spelDelar') or [] if isinstance(d, dict)]:
                if isinstance(o.get('s'), str):
                    n = ny(kurs, val, o['s'])
                    if ex and val and o is q:
                        for m in RUB.finditer(n):
                            bit = n[m.start():m.end() + 60]
                            if bit not in o['s']:
                                print(kurs, uid, '|', re.sub(r'<[^>]+>', '/', n[m.start():m.end() + 150]))
                    o['s'] = n
            if q != k.Q[uid]:
                k.byt(q)
            elif val and ex:
                print('INGET', kurs, uid)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
