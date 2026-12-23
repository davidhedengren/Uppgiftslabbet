# Omgång 64: alla fristående formler i facit står i <div class="facit-matte">, så att de får samma
# avstånd och kan rullas i sidled på mobilen. Formlerna slutar utan punkt och flerradiga formler
# är vänsterjusterade med &. Delarna a), b) … märks på samma sätt i alla facit: med facit-del
# och facit-mark i stället för ett eget fetstilt stycke.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

REV = re.compile(r'<div data-facit-revision="[^"]*">((?:(?!</?div).)*)</div>', re.S)
DEL = re.compile(r'(<svg.*?</svg>|<div class="facit-matte">.*?</div>|<p\b[^>]*>.*?</p>|\\\[.*?\\\])', re.S)
MARK = re.compile(r'<p>\s*<strong>\s*([a-h]\))\s*</strong>\s*</p>\s*(?=<div)')
FRI = re.compile(r'\\\[.*?\\\]', re.S)


def rad(f):
    """En formel: ingen punkt sist, och & före varje rad i aligned om det saknas."""
    f = re.sub(r'\s*\.\s*(\\end\{aligned\})?\\\]$', lambda m: (m.group(1) or '') + '\\]', f)

    def al(m):
        kropp = m.group(1)
        if '&' in re.sub(r'&(?:lt|gt|amp);', '', kropp):
            return m.group(0)
        return '\\begin{aligned}' + '\\\\'.join('&' + r.strip() for r in kropp.split('\\\\')) + '\\end{aligned}'
    return re.sub(r'\\begin\{aligned\}(.*?)\\end\{aligned\}', al, f, flags=re.S)


def ruta(f):
    return '<div class="facit-matte">' + rad(f) + '</div>'


def facit(s):
    if 'facit-stegvis' not in s and '<div class="facit-matte">' not in s and 'facit-steglista' not in s:
        return s
    s = REV.sub(r'\1', s)
    ut = []
    for d in DEL.split(s):
        if d.startswith('<svg') or d.startswith('<div class="facit-matte">'):
            ut.append(d if d.startswith('<svg') else FRI.sub(lambda m: rad(m.group(0)), d))
        elif d.startswith('\\['):
            ut.append(ruta(d))
        elif d.startswith('<p') and FRI.search(d) and 'facit-rubrik' not in d and 'facit-svar' not in d:
            d = FRI.sub(lambda m: '</p>' + ruta(m.group(0)) + '<p>', d)
            ut.append(re.sub(r'<p>\s*</p>', '', re.sub(r'<p>\s+', '<p>', re.sub(r'\s+</p>', '</p>', d))))
        else:
            ut.append(d)
    return ''.join(ut)


def slut(s, i):
    """Positionen efter den div som börjar på plats i."""
    djup = 0
    for m in re.compile(r'<div\b|</div>').finditer(s, i):
        djup += 1 if m.group(0) != '</div>' else -1
        if djup == 0:
            return m.end()
    raise ValueError('oavslutad div')


def delar(s):
    while True:
        m = MARK.search(s)
        if not m:
            return s
        j = slut(s, m.end())
        s = (s[:m.start()] + '<div class="facit-del"><span class="facit-mark">' + m.group(1)
             + '</span><div class="facit-arbete">' + s[m.end():j] + '</div></div>' + s[j:])


def main(skriv):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        n = 0
        for gammal in list(k.bank):
            if not isinstance(gammal.get('s'), str):
                continue
            q = k.kopia(gammal['id'])
            q['s'] = delar(facit(q['s']))
            for d in q.get('spelDelar') or []:
                if isinstance(d.get('s'), str):
                    d['s'] = facit(d['s'])
            if q != gammal:
                n += 1
                if '--ex' in sys.argv and n % 25 == 1:
                    print(kurs, gammal['id'], q['s'][:900])
                k.byt(q)
        print(kurs, n)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
