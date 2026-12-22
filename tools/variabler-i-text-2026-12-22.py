"""Omgång 33: variabler och formler som stod ensamma i ett textfält sätts som matematik.

Omgång 29 ändrade bara fält som redan hade en formel. Här får alla fält i ett kort
samma bokstäver som matematik, så att ledtråden och frågan ser likadana ut.
Kör med --skriv för att spara. Går att köra om.
"""
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('alt', os.path.join(HAR, 'formler-i-alternativ-2026-12-22.py'))
alt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(alt)
FALT = ('t', 'spelIntro', 'fraga', 's', 'ledtrad')

# tecken på att bara en del av ett uttryck blev matematik
HALV = re.compile(r'§[²³′″⁴ˣ₁₂˒]|§ ?[=·+−/^<>≤≥≈≠](?! ?[A-ZÅÄÖa-zåäö]{3})|[=·+−/^<>≤≥≈≠] ?§|\(§\)|§ ?§|=[ \u00a0]?\w+ §|\(\w, §|§, \d+\)|\d[a-zA-Z]?\(§')
ENHETER = re.compile(r'Hur många \w+ går|kW och h|[Ii]ntegral\(|\d[  ]by\b|\ben by\b')
kvar = []
# stycken som tolken inte klarar hela: (kurs, kort, gammalt, nytt)
HAND = [
    ('ma1', '7.41', 'A = (a/150)V och B = cV/(c + 12). Här är V en', '\\(A=(a/150)V\\) och \\(B=cV/(c+12)\\). Här är \\(V\\) en'),
    ('ma1', '7.52', 'D = dv/(60n)', '\\(D=dv/(60n)\\)'),
    ('ma1', '1.215', ' 2v km/h', ' \\(2v\\) km/h'),
    ('ma1', '1.215', ' och 2v.', ' och \\(2v\\).'),
    ('ma1', '1.208', 'E = Pt', '\\(E=Pt\\)'),
    ('ma1', '0.568', 'V = pt/1 000', '\\(V=pt/1\\,000\\)'),
    ('ma1', '1.201', 'cx + d', '\\(cx+d\\)'),
    ('ma1', '3.684', ' då 2V.', ' då \\(2V\\).'),
    ('matf1', '1.220', 'a₁ &lt; a₂ &lt; a₃ &lt; a₄', '\\(a_1\\lt a_2\\lt a_3\\lt a_4\\)'),
    ('matf1', '1.220', 'bᵢ = aᵢ − (i − 1)', '\\(b_i=a_i-(i-1)\\)'),
    ('matf1', '1.220', 'olika b-platser', 'olika \\(b\\)-platser'),
    ('matf1', '4.44', 'yₚ=A cos x', '\\(y_p=A\\cos x\\)'),
    ('matf1', '4.44', 'yₚ″=−A cos x', '\\(y_p^{\\prime\\prime}=-A\\cos x\\)'),
    ('matf1', '4.44', 'i yₕ', 'i \\(y_h\\)'),
    ('matf1', '4.50', 'y=12e⁻⁰˒⁵ˣ', '\\(y=12e^{-0{,}5x}\\)'),
    ('matf1', '4.50', 'y′=−6e⁻⁰˒⁵ˣ=−0,5y', '\\(y^{\\prime}=-6e^{-0{,}5x}=-0{,}5y\\)'),
    ('matf1', '3.53', '\\(e\\)⁻ˣ²', '\\(e^{-x^2}\\)'),
    ('matf1', '3.53', 'y=e^{-x2}', 'y=e^{-x^2}'),
    ('matf1', '3.53', 'e⁻ˣ²', '\\(e^{-x^2}\\)'),
    ('ma1', '1.453', 'Vad blir \\(x\\) gånger \\(x\\)?', 'Vad blir \\(2x\\) gånger \\(x\\)? Och \\(2x\\) gånger \\(4\\)?'),
    ('mato1', '1.964', '\\((5\\pm\\sqrt{13})/2\\)', '\\(\\frac52\\pm\\frac{\\sqrt{13}}2\\)'),
    ('matf1', '3.56', '\\(e\\)⁻ˣ', '\\(e^{-x}\\)'),
    ('matf1', '3.281', '\\(e\\)⁻ˣ', '\\(e^{-x}\\)'),
    ('matf1', '3.319', '\\(x\\)⁻²', '\\(x^{-2}\\)'),
    ('matf1', '4.21', 'yₚ=Ae³ˣ', '\\(y_p=Ae^{3x}\\)'),
    ('matf1', '4.145', 'yₚ=ax+b', '\\(y_p=ax+b\\)'),
    ('mato1', '3.198', '\\(f=F\\)′ ≥ 0', '\\(f=F^{\\prime}\\ge0\\)'),
    ('mato1', '3.198', '\\(f=F\\)′ ≤ 0', '\\(f=F^{\\prime}\\le0\\)'),
    ('mato1', '3.198', '\\(f=F^{\\prime}\\) ≥ 0', '\\(f=F^{\\prime}\\ge0\\)'),
    ('mato1', '3.198', '\\(f=F^{\\prime}\\) ≤ 0', '\\(f=F^{\\prime}\\le0\\)'),
    ('mato1', '2.1230', 'f(x) = x⁻¹ᐟ²', '\\(f(x)=x^{-1/2}\\)'),
    ('mato1', '3.1218', 'x¹ᐟ²', '\\(x^{1/2}\\)'),
    ('mato1', '3.1223', 'F(x) = 2x³ᐟ²/3+C', '\\(F(x)=2x^{3/2}/3+C\\)'),
    ('mato1', '3.1223', '9³ᐟ² = 27', '\\(9^{3/2}=27\\)'),
    ('mato1', '3.1223', '1³ᐟ² = 1', '\\(1^{3/2}=1\\)'),
    ('mato1', '3.1229', 'x³ᐟ²', '\\(x^{3/2}\\)'),
    ('mato1', '3.1237', '\\(f^{\\prime}\\)\\(-g\\)′', '\\(f^{\\prime}-g^{\\prime}\\)'),
    ('mato2', '2.730', '\\(h\'(x)=2f\\)′(\\(2x\\))', '\\(h^{\\prime}(x)=2f^{\\prime}(2x)\\)'),
    ('matf1', '4.72', '(\\(y-3\\))′=−5(y−3)', '\\((y-3)^{\\prime}=-5(y-3)\\)'),
    ('matf1', '4.72', 'y−3=Ce⁻⁵ˣ', '\\(y-3=Ce^{-5x}\\)'),
    ('matf1', '4.142', 'y′\\(-2y=0\\)', '\\(y^{\\prime}-2y=0\\)'),
    ('matf1', '4.143', 'u′=0,5u', '\\(u^{\\prime}=0{,}5u\\)'),
    ('matf1', '4.143', 'u=Ce⁰˒⁵ˣ', '\\(u=Ce^{0{,}5x}\\)'),
    ('matf1', '4.574', '(2+a)D=0', '\\((2+a)D=0\\)'),
    ('mato1', '2.1221', 'f′(x) = an xⁿ⁻¹', '\\(f^{\\prime}(x)=anx^{n-1}\\)'),
    ('mato1', '2.1222', '\\(n\\) xⁿ⁻¹', '\\(nx^{n-1}\\)'),
    ('mato1', '2.1254', '8e⁰˒⁰²ᵗ', '\\(8e^{0{,}02t}\\)'),
    ('mato1', '1.964', '(5±√13)/2', '\\((5\\pm\\sqrt{13})/2\\)'),
    ('mato1', '1.964', '(5 ± √13)/2', '\\((5\\pm\\sqrt{13})/2\\)'),
    ('mato1', '2.1225', 'x³ᐟ²', '\\(x^{3/2}\\)'),
    ('mato1', '3.1218', 'x³ᐟ²', '\\(x^{3/2}\\)'),
    ('mato1', '3.1219', 'x³ᐟ²', '\\(x^{3/2}\\)'),
    ('mato2', '4.644', '2a − ai + 2i − i² = (2a + 1) + (2 − a)i', '\\(2a-ai+2i-i^2=(2a+1)+(2-a)i\\)'),
    ('mato2', '4.658', '(3 + ai)(1 + i) = (3 − a) + (3 + a)i', '\\((3+ai)(1+i)=(3-a)+(3+a)i\\)'),
    ('mato2', '2.735', 'i f och f i g', 'i \\(f\\) och \\(f\\) i \\(g\\)'),
    ('mato2', '2.730', 'h′(x)=2f′(2x)', '\\(h^{\\prime}(x)=2f^{\\prime}(2x)\\)'),
]
# f, g, h, a, c efter "i" är funktioner och tal här, inga deluppgifter
EFTER_I = {('mato1', '3.1220'), ('mato1', '3.1243'), ('mato1', '1.953'), ('mato1', '3.194'), ('mato1', '1.1549'),
           ('mato1', '1.1587'), ('mato1', '1.1645'), ('mato1', '1.1688')}


def hand(s, kurs, uid):
    if not s:
        return s
    s = re.sub(r'\\\(([a-zA-Z])\\\)(″|′)', lambda m: '\\(' + m[1] + ('^{\\prime\\prime}' if m[2] == '″' else '^{\\prime}') + '\\)', s)
    for _, _, gammal, ny in [h for h in HAND if h[:2] == (kurs, uid)]:
        d = alt.fit.SKYDD.split(s) if '\\(' not in gammal and '^{' not in gammal else [s]
        for i in range(0, len(d), 2):
            d[i] = d[i].replace(gammal, ny)
        s = ''.join(d)
    if (kurs, uid) in EFTER_I:
        d = alt.fit.SKYDD.split(s)
        for i in range(0, len(d), 2):
            d[i] = re.sub(r'\bi ([acfgF])(?=[ ?;<.]|:s|$)', r'i \\(\1\\)', d[i])
        s = ''.join(d)
    return s


def halva(h):
    h = re.sub(r'<svg[\s\S]*?</svg>|<table[\s\S]*?</table>', ' ', h)
    h = re.sub(r'\\\[[\s\S]*?\\\]', '¤', h)
    h = re.sub(r'\\\([\s\S]*?\\\)', '§', h).replace('&lt;', '<').replace('&gt;', '>')
    return len(HALV.findall(re.sub(r'<[a-zA-Z/!][^>]*>', '', h)))


def stycke(x, uid, bok):
    if ENHETER.search(re.sub('<[^>]+>', '', x)):
        return x
    y = alt.rad(x, uid, True, bok)
    if y != x and halva(y) > halva(x):
        kvar.append((uid, x, y))
        return x
    return y


def falt_(x, uid, bok):
    return ''.join(stycke(d, uid, bok) for d in re.split(r'(<p[ >][\s\S]*?</p>)', x) if d)


def main():
    for kurs in ('ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, q in k.Q.items():
            if q.get('historisk') or 'program' in str(q.get('omr')) or q.get('omr') == 'kalkylblad':
                continue
            if re.search(r'kalkyl|cell|print\(|while |GeoGebra-kommando', str(q.get('t')) + str(q.get('s'))):
                continue
            q = k.kopia(uid)
            delar = [q] + (q.get('spelDelar') or [])
            hela = ' '.join(str(o.get(f) or '') for o in delar for f in FALT)
            if re.search('[Pp]refix', hela):
                continue
            bok = alt.fit.bokstaver(hela)
            for o in delar:
                for falt in FALT:
                    if o.get(falt):
                        ny = falt_(hand(alt.hand(o[falt], kurs, uid), kurs, uid), f'{kurs}:{uid} {falt}', bok)
                        if ny != o[falt] and '--visa' in sys.argv:
                            u = lambda h: re.sub(r'<svg[\s\S]*?</svg>', '', h)
                            for m in re.finditer(r'\\\((.*?)\\\)', u(ny)):
                                runt = u(ny)[max(0, m.start() - 28):m.end() + 22]
                                if runt not in u(o[falt]):
                                    print(kurs, uid, falt, '|', m[1], '|', runt.replace('\n', ' '))
                        o[falt] = ny
            if q != k.Q[uid]:
                k.byt(q)
        print(kurs, end=': ')
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
