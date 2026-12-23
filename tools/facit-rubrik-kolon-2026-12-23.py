# Omgång 58: rubriker i facit med två kolon delas. Lagen står kvar i rubriken, resten blir en egen rad i steget.
# Punkt sist i fristående formler i facit tas bort, och några kort rättas.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

STEG = re.compile(r'<p class="facit-rubrik">((?:(?!</p>).)*)</p>(.{0,400})', re.S)
MATTE = re.compile(r'\\\(.*?\\\)', re.S)
PUNKT = re.compile(r'(<div class="facit-matte">(?:\s*\\\[(?:(?!\\\]).)*?))(?<!\\right)(?<!\\left)(?<!\\dots)\.(\s*\\\])', re.S)
NAMN = ('Hastighetsformeln', 'Momentjämvikt', 'Smältning', 'Cosinussatsen', 'Sinussatsen', 'Areasatsen')
UNDANTAG = set()
# (kurs, id, gammalt, nytt)
TEXT = [
    ('fy1', '3.145', ', Hastighetsformeln:', ', hastighetsformeln:'),
    ('fy1', '3.66', '(Hastighetsformeln:', '(hastighetsformeln:'),
    ('fy1', '6.503', 'når träbiten?', 'når klossen?'),
    ('fy1', '6.503', 'Kalla höjden i vattnet h.', r'Kalla höjden i vattnet \(h\).'),
    ('fy1', '6.503', 'Arean A finns', r'Arean \(A\) finns'),
    ('fy1', '5.133', 'Vilken massa hör till hela bilen och släpet?', 'Hur stor massa har bilen och släpet tillsammans?'),
    ('mato1', '2.825', r'\[f(2)=2+2=4\].', r'\[f(2)=2+2=4\]'),
    ('mato1', '4.813', 'Den trubbiga vinkeln: Samma sinusvärde:', 'Den trubbiga vinkeln har samma sinusvärde:'),
]
# Rubrikrester som inte var hela meningar
MENING = {
    'Grafens ekvation': 'Formeln ger grafens ekvation:', 'A:s försprång när B startar': 'Beräkna A:s försprång när B startar:',
    'Retardationen': 'Beräkna retardationen:', 'Fjäderkraften': 'Beräkna fjäderkraften:',
    'Stationens längd enligt sonden': 'Beräkna stationens längd enligt sonden:', 'Först egenlängden': 'Beräkna först egenlängden:',
    'När vänder bollen?': 'När vänder bollen?', 'Energin en isbit tar upp': 'Beräkna energin som en isbit tar upp:',
    'Triangeln ABD': 'Använd satsen i triangeln ABD.', r'Vinkeln \(60^\circ\)': r'Använd satsen med vinkeln \(60^\circ\).',
    'Tre sidor och ingen vinkel': 'Tre sidor är kända men ingen vinkel.',
    'Kortare diagonalen ligger mittemot den spetsiga vinkeln': 'Den kortare diagonalen ligger mittemot den spetsiga vinkeln.',
    r'Kedjekraften \(\Delta F_s\)': r'Beräkna kedjekraften \(\Delta F_s\):',
    r'Snörets vinkelräta del \(F_s\sin30^\circ\)': r'Snörets vinkelräta del är \(F_s\sin30^\circ\).',
    'Kortare arm för lasten': 'Lasten har nu en kortare arm.', 'Båda åt höger': 'Båda krafterna är riktade åt höger.',
    'Flytande boll': 'Bollen flyter.', 'Två lika stora handkrafter': 'De två handkrafterna är lika stora.',
    'Konstant fallfart': 'Fallfarten är konstant.', 'Konstant fart och höjd': 'Farten och höjden är konstanta.',
    'Konstant fart på rak väg': 'Farten är konstant på en rak väg.', 'Konstant fart': 'Farten är konstant.',
    'Konstant hastighet': 'Hastigheten är konstant.', r'Samma motstånd plus \(ma\)': r'Motståndet är detsamma, men nu krävs också \(ma\).',
    'Samma kraft på B': 'Kraften på B är lika stor.', 'Samma kraft på pojken': 'Kraften på pojken är lika stor.',
    r'Den spetsiga vinkeln mot \(x\)-axeln': r'Formeln ger den spetsiga vinkeln mot \(x\)-axeln.',
    'Bakåt- och sidokomposanter': 'Beräkna komposanterna bakåt och åt sidan:',
    'Lutningen i Q–t-diagrammet': 'Strömmen är lutningen i Q–t-diagrammet.',
    r'Bromskrafter \(4R+20R=24R\)': r'Bromskrafterna är \(4R+20R=24R\).',
    r'Parallelltrapets \(\dfrac{(a+b)h}{2}\)': r'Parallelltrapetsets area är \(\dfrac{(a+b)h}{2}\).',
    r'\(F=\mu mg\), samma \(mg\)': r'Friktionen är \(f=\mu mg\), och \(mg\) är detsamma.',
    r'\(f=mg\) oavsett handens kraft': r'Friktionen är \(f=mg\) oavsett handens kraft.',
    'Snörkraft, friktion från Y och från bordet': 'På X verkar snörkraften, friktionen från Y och friktionen från bordet.',
    'Tyngdkomposant och friktion bromsar': 'Tyngdkomposanten och friktionen bromsar.',
    'Friktionen uppåt bär boken, \\(f=mg\\)': r'Friktionen är riktad uppåt och bär boken, så \(f=mg\).',
}
UTAN_INSTRUKTION = {('mato2', '4.466'), ('mato2', '4.468')}


def dela(r):
    """Dela rubriken vid kolon utanför formler."""
    delar, start, i = [], 0, 0
    while i < len(r):
        if r.startswith('\\(', i):
            i = r.index('\\)', i) + 2
            continue
        if r.startswith(': ', i):
            delar.append(r[start:i])
            start = i = i + 2
            continue
        i += 1
    delar.append(r[start:])
    return delar


def stor(t):
    return t if t.startswith(('a)', 'b)', 'pq-')) else t[0].upper() + t[1:]


def mening(t):
    t = stor(t)
    if re.match(r'Farten (när|vid) ', t):
        return 'Beräkna f' + t[1:] + ':'
    if re.fullmatch(r'\d+° och \d+°', t):
        return f'Vinklarna är {t}.'
    return MENING.get(t, t + '.')


def norm(t):
    return re.sub(r'\\(?:dfrac|tfrac)', r'\\frac', re.sub(r'\\[,;]|\s', '', t))


def rubrik(m, logg):
    r, efter = m[1], m[2]
    d = dela(r)
    if len(d) != 3 or '<' in r or re.match(r'[a-z]\) ', r) and '\\(' not in d[1]:
        return m[0]
    a, b, c = d
    if b in NAMN and c.startswith('\\('):
        ny, rest = f'{b}: {c}', f'<p>{mening(a)}</p>'
    elif b.startswith('\\(') and not re.search(r' och [A-Za-zåäö]+[^\\]*$|formeln$|Parallellkoppling$', b):
        x = re.fullmatch(r'\\\(((?:(?!\\\)).)*)\\\)(, lös ut \\\([^)]*\\\)(?: och \\\([^)]*\\\))?)?', c, re.S)
        if x:
            ny = f'{a}: {b}{x[2] or ""}'
            rest = '' if norm(x[1]) in norm(efter) else rf'<div class="facit-matte">\[{x[1]}\]</div>'
        elif re.search(r'[a-zåäö]{3}', MATTE.sub('', c)):
            ny, rest = f'{a}: {b}', f'<p>{mening(c)}</p>'
        else:
            return m[0]
    else:
        return m[0]
    logg.append((r, ny, rest))
    return f'<p class="facit-rubrik">{ny}</p>{rest}{efter}'


def gor(s, logg):
    # efter-texten behövs bara för jämförelsen, så stegen tas ett i taget
    ut, pos = [], 0
    for m in STEG.finditer(s):
        pass
    bitar = re.split(r'(?=<p class="facit-rubrik">)', s)
    s = ''.join(STEG.sub(lambda m: rubrik(m, logg), b, count=1) for b in bitar)
    return PUNKT.sub(r'\1\2', s)


def main(skriv, visa):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        logg, punkter = [], 0
        for uid, q0 in list(k.Q.items()):
            q = k.kopia(uid)
            egen = []
            if (kurs, uid) not in UNDANTAG:
                for o in [q, *(q.get('spelDelar') or [])]:
                    if isinstance(o.get('s'), str):
                        punkter += len(PUNKT.findall(o['s']))
                        o['s'] = gor(o['s'], egen)
            for ku, u, a, b in TEXT:
                if (ku, u) == (kurs, uid):
                    for o in [q, *(q.get('spelDelar') or [])]:
                        for f in ('t', 's', 'ledtrad', 'fraga', 'spelIntro'):
                            if isinstance(o.get(f), str):
                                o[f] = o[f].replace(a, b)
            if (kurs, uid) in UTAN_INSTRUKTION:
                q.pop('kgInstruktion', None)
            if visa:
                for r in dict.fromkeys(egen):
                    print(kurs, uid, '|', r[0], '\n      =>', r[1], '|', r[2])
            logg += egen
            if q != q0:
                k.byt(q)
        print(kurs, 'rubriker', len(logg), 'punkter', punkter)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
