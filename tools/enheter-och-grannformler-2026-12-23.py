# Omgång 79: enheter som blivit variabler i formler, formler som står direkt efter varandra, dubblerade rader
# och delfrågor som numreras 1, 2 fast facit säger a), b).
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'}
ENHET = re.compile(r'\\\(([^\\()]*(?:\\cdot[^\\()]*)?)\\\) \\\(([NJCVAW])(\^2)?=([^\\()]+)\\\) ([mnpkµμ])\2(²)?')

BYT = {
    'fy1': {
        '5.473': [(r'\(E=E_k+E_p\) \(=m\left(gh+\dfrac{v^2}{2}\right)\)', r'\(E=E_k+E_p=m\left(gh+\dfrac{v^2}{2}\right)\)')],
        '8.484': [(r'och till \(+q\) \(1{,}50-x\) m', r'och till \(+q\) är det \(1{,}50-x\) m')],
        '8.108': [('</span><p>Punkterna ligger på en rät linje genom origo.</p>', '</span>'), ('</p><p>Punkterna ligger på en rät linje genom origo.</p>', '</p>')],
    },
    'ma1': {
        '2.185': [(r'Var skär \(L\) \(x\)-axeln?', r'Var skär linjen \(L\) \(x\)-axeln?')],
        '2.269': [(r'I \(f(-3)=6\) är \(-3\) \(x\)-koordinaten. Vilken är \(y\)-koordinaten?', r'Vilket av talen i \(f(-3)=6\) är punktens \(x\)-koordinat?')],
        '2.351': [(r'och då blir \(x^2\) \(2^2=4\) gånger så stort', r'och då blir kvadraten \(2^2=4\) gånger så stor')],
        '2.360': [(r'Då blir \(x^2\) \(3^2=9\) gånger så stort', r'Då blir kvadraten \(3^2=9\) gånger så stor')],
        '2.457': [(r'I vilken punkt skär \(L\) \(y\)-axeln?', r'I vilken punkt skär linjen \(L\) \(y\)-axeln?')],
        '1.1720': [(r'\(x=\frac{9}{4}\) \((=2{,}25)\)', r'\(x=\frac{9}{4}=2{,}25\)')],
        '1.912': [(r'<div class="facit-matte">\[5=5\cdot 1\]</div><div class="facit-matte">\[5=5\cdot 1\]</div>', r'<div class="facit-matte">\[5=5\cdot 1\]</div>')],
        '1.1049': [(r'<div class="facit-matte">\[9=9\cdot 1\]</div><div class="facit-matte">\[9=9\cdot 1\]</div>', r'<div class="facit-matte">\[9=9\cdot 1\]</div>')],
        '1.1793': [(r'<li><p class="facit-rubrik">Inga termer är av samma sort</p><div class="facit-matte">\[9x^2-3xy-3x^2y+xy^2\]</div></li>',
                    r'<li><p class="facit-rubrik">Inga termer är av samma sort</p><p>Uttrycket går inte att förenkla mer.</p></li>')],
    },
    'matf1': {
        '2.125': [(r'<p>Fyra steg bakåt från \(a_5\) ger</p><div class="facit-matte">\[a_1=18-4\cdot4=2\]</div>', '')],
    },
    'mato1': {
        '1.1152': [(r'I vilken punkt skär grafen till \(f(x)=x^3-2x^2+5x-4\) \(y\)-axeln?', r'Grafen till \(f(x)=x^3-2x^2+5x-4\) skär \(y\)-axeln i en punkt. Vilken?')],
        '2.1133': [(r"\(f'(x)=-0{,}5\) \(f(x)\)", r"\(f'(x)=-0{,}5\,f(x)\)")],
        '2.1137': [(r'\(f^{\prime}(x)=-0{,}5\) \(f(x)\)', r'\(f^{\prime}(x)=-0{,}5\,f(x)\)'), (r'\(|f^{\prime}(x)|=0{,}5\) \(f(x)\)', r'\(|f^{\prime}(x)|=0{,}5\,f(x)\)')],
        '2.1344': [(r'Var skär tangenten i \(P\) \(x\)-axeln?', r'Dra tangenten i \(P\). Var skär den \(x\)-axeln?')],
        '2.1625': [(r'I vilken punkt skär tangenten i \(P\) \(y\)-axeln?', r'Dra tangenten i \(P\). I vilken punkt skär den \(y\)-axeln?')],
    },
    'mato2': {
        '4.508': [(r'vrids \(z\) \(60^\circ\) moturs', r'vrids \(z\) med \(60^\circ\) moturs'), (r'vrids talet \(60^\circ\) moturs', r'vrids \(z\) med \(60^\circ\) moturs')],
        '2.701': [(r'Var skär \(y=\tan x\) \(y\)-axeln?', r'Var skär kurvan \(y=\tan x\) samma axel?')],
        '2.788': [(r'<li><p class="facit-rubrik">Slutsats</p><p>Punkten \((2,\ 5)\) är en maximipunkt.</p></li>', '')],
    },
}
LISTA = {'fy1': None, 'mato1': None}


def enhet(m):
    pre = r'\mu ' if m[5] in 'µμ' else m[5]
    e = m[2] + (m[3] or '')
    return rf'\({m[1]}\ \mathrm{{{e}}}={m[4]}\ \mathrm{{{pre}{e}}}\)'


def rek(o, f):
    if isinstance(o, list):
        return [rek(x, f) for x in o]
    if isinstance(o, dict):
        return {k: f(v) if k in FALT and isinstance(v, str) else rek(v, f) if isinstance(v, (list, dict)) else v for k, v in o.items()}
    return o


for kurs, byten in BYT.items():
    k = Kortbyte(kurs)
    n = 0
    for q in list(k.bank):
        par = byten.get(q['id'], [])
        lista = kurs in LISTA and 'facit-mark">a)' in q.get('s', '')

        def f(s):
            for a, b in par:
                s = s.replace(a, b)
            if kurs == 'fy1':
                s = ENHET.sub(enhet, s)
            if lista:
                s = s.replace('<ol style="display:grid;gap:0.85rem">', '<ol type="a" style="display:grid;gap:0.85rem">').replace('<ol><li>', '<ol type="a"><li>')
            return s
        ny = rek(q, f)
        if ny != q:
            k.byt(ny)
            n += 1
    print(kurs, n, end=' ')
    k.spara('--skriv' in sys.argv)
