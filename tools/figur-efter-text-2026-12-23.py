# Omgång 59: figuren står efter den text som beskriver situationen, inte först i uppgiften.
# Samma stavning genom hela banken: pappret, mitt emot, i dag.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'rättSvar')
FIGUR = re.compile(r'\s*(<(span|div|figure)\b[^>]*>\s*<svg.*?</svg>\s*(?:<figcaption>.*?</figcaption>\s*)?</\2>)\s*(<p\b.*?</p>)', re.S)
ORD = [
    (re.compile(r'\b([Pp])apperet'), r'\1appret'),
    (re.compile(r'\bmittemot\b'), 'mitt emot'), (re.compile(r'\bMittemot\b'), 'Mitt emot'),
    (re.compile(r'\bidag\b'), 'i dag'), (re.compile(r'\bIdag\b'), 'I dag'),
]
TEXT = [('mato1', '2.1461', 'Kvoten är 1. Jämför med de andra intervallen, som också är 3 steg långa.',
         'Funktionen går från −3 till 0 på tre steg, så kvoten är 1. I ett annat intervall är den större.')]


def flytta(s):
    m = FIGUR.match(s)
    if not m or '<svg' in m[3] or 'fig-text' in m[3]:  # bildtexter står kvar under figuren
        return s
    text, rest = m[3], s[m.end():]
    if not re.search(r'[.?!:](?:</\w+>)*</p>$', text):
        # meningen fortsätter med en formel: figuren får stå efter den
        f = re.match(r'\s*(?:<div class="facit-matte">.*?</div>|<p>\\\[.*?</p>)', rest, re.S)
        if f:
            text, rest = text + f[0], rest[f.end():]
    return text + m[1] + rest


def ga(o, f, falt=FALT):
    for k in falt:
        if isinstance(o.get(k), str):
            o[k] = f(o[k])
    for lista in ('spelDelar', 'alternativ'):
        for d in o.get(lista) or []:
            ga(d, f, falt)


def ordval(s):
    # inte inne i svg, där textens bredd är anpassad
    bitar = re.split(r'(<svg.*?</svg>)', s, flags=re.S)
    for i in range(0, len(bitar), 2):
        for a, b in ORD:
            bitar[i] = a.sub(b, bitar[i])
    return ''.join(bitar)


def main(skriv, visa):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        nf = no = 0
        for uid, q0 in list(k.Q.items()):
            q = k.kopia(uid)
            ga(q, ordval)
            for ku, u, a, b in TEXT:
                if (ku, u) == (kurs, uid):
                    ga(q, lambda s: s.replace(a, b))
            no += q != q0
            t0 = q['t']
            passar = [d['t'].startswith(q.get('spelIntro') or '') for d in q.get('spelDelar') or [] if isinstance(d.get('t'), str)]
            ga(q, flytta, ('t', 'spelIntro'))
            delar = [d for d in q.get('spelDelar') or [] if isinstance(d.get('t'), str)]
            if passar != [d['t'].startswith(q.get('spelIntro') or '') for d in delar]:
                if visa:
                    print('INTRO', kurs, uid, re.sub(r'<svg.*?</svg>', '[F]', q['spelIntro'], flags=re.S)[:150], '||',
                          [re.sub(r'<svg.*?</svg>', '[F]', d['t'], flags=re.S)[:150] for d in delar][:2])
            if q['t'] != t0:
                nf += 1
                if visa:
                    print(kurs, uid, re.sub(r'<svg.*?</svg>', '[F]', q['t'], flags=re.S)[:260])
            if q != q0:
                k.byt(q)
        print(kurs, 'figur flyttad i', nf, 'ordval i', no)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
