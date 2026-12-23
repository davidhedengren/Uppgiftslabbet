# Omgång 67: relativitetskapitlet säger "gammafaktorn" både i frågor och facit, och värden på den
# skrivs som matematik. Ordförkortningar i index (fr, Hg, el, FM, AM) är raka. Grafernas namn skrivs
# på ett sätt i fysiken: v-t-graf, s-t-diagram.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'rättSvar')
DELA = re.compile(r'(<svg[\s\S]*?</svg>|<img[^>]*>|<[^>]*>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])')
SARSKILT = [
    ('Dra bort viloenergin genom faktorn gamma minus ett', 'Faktorn för rörelseenergin är \\(\\gamma-1\\)'),
    ('nivån gamma = 2 kurvan', 'linjen \\(\\gamma=2\\) kurvan'),
    ('Läs skärningen med den vågräta nivån gamma = 2', 'Läs av där kurvan skär den vågräta linjen \\(\\gamma=2\\)'),
    ('Med två decimaler är farten 0,87c.', 'Farten är 0,87c.'),
    ('Fartkvot och Lorentzfaktor:', 'Fartkvot och gammafaktor:'),
    ('ger allt större gamma<', 'ger allt större gammafaktor<'),
    ('Protonens gamma vid', 'Protonens gammafaktor vid'),
    ('Elektronens gamma vid', 'Elektronens gammafaktor vid'),
    ('blir det t/gamma.', 'blir det \\(\\frac{t}{\\gamma}\\).'),
    ('Gamma är redan givet till 2,0', 'Gammafaktorn 2,0 är redan given'),
    ('Hur nära 1 blir då gamma?', 'Hur nära 1 blir då gammafaktorn?'),
]
LED = r'(?:\\\(([A-Za-z])\\\)|<(?:em|i)>([A-Za-z])</(?:em|i)>|(?<![\w{])([A-Za-z]))'
GRAF = re.compile(LED + r'[-–]' + LED.replace(r'(?<![\w{])', '') + r'-(?=graf|diagram)')
ALLA = [
    ('Laddningen är arean under I-t-grafen</p><p>Först', 'Laddningen är arean under I-t-grafen: \\(Q=I\\cdot t\\)</p><p>Först'),
    ('beloppet √2 · 10 µT ≈ 14 µT', 'beloppet \\(\\sqrt{2}\\cdot10\\) µT ≈ 14 µT'),
    ('ångbildningsvärmen 2', 'ångbildningsvärmet 2'),
    ('smältvärmen är', 'smältvärmet är'),
    ('smältvärmen 3', 'smältvärmet 3'),
]
INDEX = re.compile(r'_\{(fr|Hg|el|FM|AM)\}')


def tal(m):
    tecken = '=' if m.group(2) == '=' else '\\approx'
    return '\\(\\\x01' + tecken + m.group(3).replace(',', '{,}') + '\\)'


def ny(s, kap6):
    s = INDEX.sub(r'_{\\text{\1}}', s)
    s = GRAF.sub(lambda m: '-'.join(x for x in m.groups() if x) + '-', s)
    for a, b in ALLA:
        s = s.replace(a, b)
    if not kap6:
        return s
    s = re.sub(r'<(i|em|var)>γ</\1>\s*=\s*(\d+,\d+)', lambda m: '\\(\\gamma=' + m.group(2).replace(',', '{,}') + '\\)', s)
    for a, b in SARSKILT:
        s = s.replace(a, b)
    ut = []
    for bit in DELA.split(s):
        if not bit or bit.startswith(('<', '\\(', '\\[')):
            ut.append(bit)
            continue
        bit = re.sub(r'\b([Gg]amma|γ)[  ]*(=|≈|cirka)[  ]*(\d+(?:,\d+)?)', tal, bit)
        bit = re.sub(r'\bLorentzfaktor', 'gammafaktor', bit)
        # Versal i början av rubrik, stycke eller mening.
        if (not ut or (ut[-1] or '').startswith('<')) and bit.startswith('gammafaktor'):
            bit = 'G' + bit[1:]
        bit = re.sub(r'\bGamma\b', 'Gammafaktorn', bit)
        bit = re.sub(r'\bgamma\b', 'gammafaktorn', bit)
        bit = bit.replace('γ', '\\(\\gamma\\)')
        ut.append(bit.replace('\x01', 'gamma'))
    return ''.join(ut)


def ga(o, kap6, visa):
    for f in FALT:
        if isinstance(o.get(f), str):
            n = ny(o[f], kap6)
            if n != o[f]:
                visa(f, o[f], n)
                o[f] = n
    for a in ('alternativ', 'spelDelar'):
        for d in o.get(a) or []:
            if isinstance(d, dict):
                ga(d, kap6, visa)


def main(skriv, ex):
    for kurs in ('fy1', 'fy2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)

            def visa(f, a, b):
                if ex:
                    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
                    print(uid, f, '|', re.sub(r'<[^>]+>', '/', b[max(0, i - 50):i + 80]))
            ga(q, kurs == 'fy2' and uid.startswith('6.'), visa)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
