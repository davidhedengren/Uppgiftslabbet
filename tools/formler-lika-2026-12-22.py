#!/usr/bin/env python3
"""Kvalitetslyftet omgång 39: formler skrivs likadant överallt.
1. Integraler har ett litet mellanrum före dx, dt …
2. Textindex i fysiken skrivs med \\text i stället för \\rm.
3. Formler som stod kvar som vanlig text sätts som formler, och decimaltal i formler får rätt decimalkomma.
python -X utf8 tools/formler-lika-2026-12-22.py [--skriv|--visa]"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

MR = '[ \\u00a0\\u2009\\u202f]'
FBIL = [('F = BIℓ', r'\(F=BI\ell\)')]
FG = [('F_g = mg', r'\(F_g=mg\)')]
KV = [('F = kv²', r'\(F=kv^2\)')]
X2 = [('Lös x² = ett tal.', r'Skriv ekvationen som \(x^2\) lika med ett tal.')]
HAND = {
    'fy1': {
        '2.13': [('v ± Δv', r'\(v\pm\Delta v\)'), ('t ± Δt', r'\(t\pm\Delta t\)'), ('v &gt; Δv ≥ 0', r'\(v\gt\Delta v\ge0\)'), ('t &gt; Δt ≥ 0', r'\(t\gt\Delta t\ge0\)'),
                 ('2vΔt + 2tΔv', r'\(2v\Delta t+2t\Delta v\)'), ('Termerna vt och ΔvΔt', r'Termerna \(vt\) och \(\Delta v\Delta t\)')],
        '2.19': [('E<sub>k</sub> = mv²/2', r'\(E_k=mv^2/2\)'), ('ρ = m/V', r'\(\rho=m/V\)'), ('F = ma', r'\(F=ma\)')],
        '2.47': [('2·(Δr/r) + Δh/h', r'\(2\cdot\dfrac{\Delta r}{r}+\dfrac{\Delta h}{h}\)'), ('u = Δr/r och w = Δh/h', r'\(u=\frac{\Delta r}{r}\) och \(w=\frac{\Delta h}{h}\)'),
                 ('r + Δr = r(1 + u) och h + Δh = h(1 + w)', r'\(r+\Delta r=r(1+u)\) och \(h+\Delta h=h(1+w)\)'), (', uw och u²w är', r', \(uw\) och \(u^2w\) är'),
                 ('Δr/r = ΔC/C = 1,4 %', r'\(\frac{\Delta r}{r}=\frac{\Delta C}{C}=1{,}4\,\%\)')],
        '2.270': [('u = Δm/m och w = Δv/v', r'\(u=\frac{\Delta m}{m}\) och \(w=\frac{\Delta v}{v}\)'), (', uw och uw² försummas', r', \(uw\) och \(uw^2\) försummas')],
        '2.271': [('u = Δd/d', r'\(u=\frac{\Delta d}{d}\)')],
        '2.51': [('ρ = 19,3x + 8,93(1 − x)', r'\(\rho=19{,}3x+8{,}93(1-x)\)')],
        '2.65': [('v = √(2gh) eller v = 2gh', r'\(v=\sqrt{2gh}\) eller \(v=2gh\)')],
        '2.225': KV, '3.42': KV,
        '3.58': [('r + r² + r³ + … = r/(1 − r)', r'\(r+r^2+r^3+\ldots=\dfrac{r}{1-r}\)')],
        '3.122': [('s = at²/2', r'\(s=\frac{at^2}{2}\)')], '4.163': [('s = at²/2', r'\(s=\frac{at^2}{2}\)')],
        '3.250': [('τ sekunder, där τ ≥ 0', r'\(\tau\) sekunder, där \(\tau\ge0\)')],
        '3.254': [('0 ≤ v₀ ≤ v₁', r'\(0\le v_0\le v_1\)')],
        '4.10': [('M = Fl', r'\(M=Fl\)')], '4.50': [('M = Fl', r'\(M=Fl\)')],
        '4.350': FG, '4.23': FG, '4.63': FG, '4.389': [('f = μN', r'\(f=\mu N\)')],
        '4.228': [('F<sub>luft</sub> = kv², där v är', r'\(F_{\text{luft}}=kv^2\), där \(v\) är')],
        '4.229': [('Jämn fart: N = mg.', r'Jämn fart: \(N=mg\).')],
        '4.297': [('M<sub>inst</sub>', r'\(M_{\text{inst}}\)')],
        '4.495': [('a = F/m blir', r'\(a=\frac{F}{m}\) blir')],
        '5.128': [('S = mg skulle ge', r'\(F_s=mg\) skulle ge')],
        '5.609': [('Eₖ = mv²/2', r'\(E_k=\frac{mv^2}{2}\)')],
        '8.625': [('1/R = 1/10 + 1/40 ger R = 8 Ω', r'\(\frac1R=\frac1{10}+\frac1{40}\) ger \(R=8\ \Omega\)')],
        '9.409': [('E = mc²', r'\(E=mc^2\)')],
        '9.480': [('mot f, inte mot f²', r'mot \(f\), inte mot \(f^2\)')],
        '9.589': [('cΔt ≈ 3,00 · 10⁸ · 0,40 · 10⁻⁹ m = 0,12 m', r'\(c\,\Delta t\approx3{,}00\cdot10^8\cdot0{,}40\cdot10^{-9}=0{,}12\) m')],
    },
    'fy2': {
        '1.33': [('tan θ = v²/(rg)', r'\(\tan\theta=\dfrac{v^2}{rg}\)')],
        '2.101': [('8,0/2,0=4', r'\frac{8{,}0}{2{,}0}=4')], '2.104': [('(12/3)^2=16', r'\left(\frac{12}{3}\right)^2=16')],
        '2.105': [(r'\(r+5,0\)', r'\(r+5{,}0\)')],
        '2.130': [('5f<sub>1</sub>, där <em>f</em><sub>1</sub>', r'\(5f_1\), där \(f_1\)')],
        '3.424': [(r'\(C=10\ \mu\)F', r'\(C=10\ \mathrm{\mu F}\)')],
        '3.425': [('X_C är omvänt', r'\(X_C\) är omvänt'), ('mot f, inte mot f²', r'mot \(f\), inte mot \(f^2\)')],
        '3.431': [('mot a, inte mot a²', r'mot \(a\), inte mot \(a^2\)')],
        '3.470': [('B avtar som 1/a, inte 1/a²', r'\(B\) avtar som \(\frac1a\), inte \(\frac1{a^2}\)')],
        '3.571': FBIL + [('0,038 · 3,4 · 0,095 N = 0,012274 N', r'\(0{,}038\cdot3{,}4\cdot0{,}095=0{,}012274\) N')],
        '3.572': [('F = B⊥Iℓ', r'\(F=B_\perp I\ell\)'), ('52 · 10⁻⁶ · sin 71° · 12 · 100 N ≈ 0,059 N', r'\(52\cdot10^{-6}\cdot\sin71^\circ\cdot12\cdot100\approx0{,}059\) N')],
        '3.573': FBIL + [('F = 0,0017 · 2,0 · 0,030 N = 0,000102 N', r'\(F=0{,}0017\cdot2{,}0\cdot0{,}030=0{,}000102\) N')],
        '3.576': [('ΔT = 2F', r'\(\Delta F_s=2F\)')],
        '3.577': FBIL + [('Lutningen är Bℓ. Det ger \\(B=0{,}012/0{,}15\\) \\(T=0{,}080\\) T.', r'Lutningen är \(B\ell\). Det ger \(B=\frac{0{,}012}{0{,}15}=0{,}080\) T.')],
        '3.578': [(r'F = BIℓ \(\sin\alpha\)', r'\(F=BI\ell\sin\alpha\)')],
        '3.579': FBIL + [('0,030 · 3,0 · 0,12 N = 10,8 mN', r'\(0{,}030\cdot3{,}0\cdot0{,}12=0{,}0108\) N, alltså 10,8 mN'), ('0,020 · 3,0 · 0,080 N = 4,8 mN', r'\(0{,}020\cdot3{,}0\cdot0{,}080=0{,}0048\) N, alltså 4,8 mN')],
        '3.581': [('F = BIℓ sin α', r'\(F=BI\ell\sin\alpha\)'), ('α₂ = 180° − α₁', r'\(\alpha_2=180^\circ-\alpha_1\)')],
        '3.91': [('v = mgR/(B²l²)', r'\(v=\dfrac{mgR}{B^2l^2}\)')],
        '4.21': [('E<sub>n</sub>=−13,6/n² eV', r'\(E_n=-\dfrac{13{,}6}{n^2}\) eV')],
        '4.514': [('λ = h/(mv) är', r'\(\lambda=\frac{h}{mv}\) är'), ('mot v: en hyperbel', r'mot \(v\): en hyperbel')],
        '4.517': [('p = mv = 8,6 kg·m/s', r'\(p=mv=8{,}6\) kg·m/s')],
        '5.43': [('R²T⁴/d²', r'\(\frac{R^2T^4}{d^2}\)')],
        '6.31': [('E₀=mc²', r'\(E_0=mc^2\)')], '6.40': [('E=Δmc²', r'\(E=\Delta m\,c^2\)')],
        '6.306': [('v/c = 10⁻⁶ ger γ ≈ 1,0000000000005', r'\(\frac vc=10^{-6}\) ger \(\gamma\approx1{,}0000000000005\)')],
        '6.308': [('√(1 − v²/c²)', r'\(\sqrt{1-\frac{v^2}{c^2}}\)')],
        '6.345': [('formeln mv²/2', r'formeln \(\frac{mv^2}{2}\)')], '6.347': [('energin mc²', r'energin \(mc^2\)')],
    },
    'ma1': {
        '7.32': [('F = mg', r'\(F=mg\)')], '7.50': [('V = lbh', r'\(V=lbh\)')], '7.59': [('V = πr²h', r'\(V=\pi r^2h\)')], '7.61': [('A = πdh', r'\(A=\pi dh\)')],
        '7.63': [(r'c = √(\(a^2+b^2\))', r'\(c=\sqrt{a^2+b^2}\)')], '7.73': [('E = 1,16 · V · ΔT', r'\(E=1{,}16\cdot V\cdot\Delta T\)')],
        '7.83': [('P = UI, lös ut I', r'\(P=UI\), lös ut \(I\)'), ('P = UI.', r'\(P=UI\).')], '7.401': [('V = qt', r'\(V=qt\)')], '7.505': [('V = πr²', r'\(V=\pi r^2\)')],
        '7.507': [('BMI = m/L²', r'\(\text{BMI}=\dfrac{m}{L^2}\)'), (r'\(BMI=\frac{m}{L^2}\)', r'\(\text{BMI}=\dfrac{m}{L^2}\)'), ('och L längden', r'och \(L\) längden')],
        '4.59': [('0,75)\\)', '0{,}75)\\)')],
    },
    'matf1': {
        '2.655': [('120 = 2²·2·3·5 och 210 = 2·3·5·7 har 2·3·5 = 30 gemensamt', r'\(120=2^3\cdot3\cdot5\) och \(210=2\cdot3\cdot5\cdot7\) har \(2\cdot3\cdot5=30\) gemensamt')],
        '2.656': [('14 = 2·7 och 12 = 2²·3 ger MGM = 2²·3·7 = 84', r'\(14=2\cdot7\) och \(12=2^2\cdot3\) ger \(\text{MGM}=2^2\cdot3\cdot7=84\)')],
        '2.662': [('45 = 3²·5, 75 = 3·5² och 81 = 3⁴', r'\(45=3^2\cdot5\), \(75=3\cdot5^2\) och \(81=3^4\)')],
        '3.62': [('dx/x', r'\frac{dx}{x}')],
    },
    'mato1': {u: X2 for u in ('1.1046', '1.1047', '1.1048', '1.1049', '1.1050', '1.1051')},
    'mato2': {
        '1.240': [('cos²x med', r'\(\cos^2x\) med')], '1.553': [(r'\cos(-1,2)', r'\cos(-1{,}2)'), (r'\cos(1,2)', r'\cos(1{,}2)')], '1.704': [('cos x = −½', r'\(\cos x=-\frac12\)')],
        '2.222': [(r'\text{ cm}^2/s', r'\text{ cm}^2/\text{s}')], '2.742': [('12 · 2π/3 = 8π cm', r'\(12\cdot\frac{2\pi}{3}=8\pi\) cm')],
        '3.455': [('μ=20 och σ=4', r'\(\mu=20\) och \(\sigma=4\)')],
        '4.565': [('iz = −1 + 3i:', r'\(iz=-1+3i\):'), ('B är −iz = 1 − 3i:', r'B är \(-iz=1-3i\):')],
        '4.571': [('2π/3 = 120°', r'\(\frac{2\pi}{3}=120^\circ\)'), ('π/3 = 60°,', r'\(\frac{\pi}{3}=60^\circ\),')],
        '4.588': [('Re = 3 > 1 och Im = 1 < 2', r'\(\operatorname{Re}z=3\gt1\) och \(\operatorname{Im}z=1\lt2\)'), ('Re = 0 är', r'\(\operatorname{Re}z=0\) är'), ('Im = 3 är', r'\(\operatorname{Im}z=3\) är'), ('Re = −1 är', r'\(\operatorname{Re}z=-1\) är')],
    },
}
HAND['mato1']['4.739'] = [('och x = AC ligger', r'och \(x=AC\) ligger')]

FORMEL = re.compile(r'\\\((?:.|\n)*?\\\)|\\\[(?:.|\n)*?\\\]')
# en integrand följd av dx utan mellanrum; "\int_0^1 dx" och "\frac{dx}{…}" lämnas
DIFF = re.compile(r'(?<=[)\]}A-Za-z0-9!])(?<!\\)(?<![_^])\s*d([xtuyrz])(?![A-Za-z{])')


def formel(m):
    s = m.group()
    if '\\int' in s:
        s = DIFF.sub(lambda d: d.group() if re.search(r'\\int(?:\\limits)?(?:_(?:\{[^{}]*\}|.))?(?:\^(?:\{[^{}]*\}|.))?\s*$|\\[A-Za-z]+$|\{\s*$|\\(?:text|mathrm)\{[^{}]*$', s[:d.start()]) else r'\,d' + d.group(1), s)
    # decimalkomma i argumentet till sin, cos och tan
    s = re.sub(r'\\(?:sin|cos|tan)(?:\^\{-1\})?\([^()]*\)', lambda t: re.sub(r'(?<=\d),(?=\d)', '{,}', t.group()), s)
    return re.sub(r'\{\\+rm ([^{}]*)\}', r'{\\text{\1}}', s)


def hand(s, a, b):
    rx = ''.join(MR + '?' if c == ' ' and '\\' not in a else re.escape(c) for c in a)
    return re.sub((r'(?<![\\(\w])' if a[0].isalpha() else '') + rx, lambda m: b, s)


def ga(o, par, traff):
    if isinstance(o, dict):
        return {k: (v if k in ('id', 'svarFormat', 'etikett', 'typ') else ga(v, par, traff)) for k, v in o.items()}
    if isinstance(o, list):
        return [ga(v, par, traff) for v in o]
    if not isinstance(o, str):
        return o
    bitar = re.split(r'(<svg[\s\S]*?</svg>|<(?:code|pre)[\s\S]*?</(?:code|pre)>)', o)
    for i in range(0, len(bitar), 2):
        for a, b in par:
            ny = hand(bitar[i], a, b)
            if ny != bitar[i]:
                traff.add(a)
            bitar[i] = ny
        bitar[i] = FORMEL.sub(formel, bitar[i])
    return ''.join(bitar)


def main():
    skriv, visa = '--skriv' in sys.argv, '--visa' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Strangbyte(kurs)
        n = 0
        for uid in list(k.Q):
            q = k.kopia(uid)
            if q.get('historisk'):
                continue
            traff, par = set(), HAND.get(kurs, {}).get(uid, [])
            ny = ga(q, par, traff)
            for a, _ in par:
                if a not in traff:
                    print('  ingen träff', kurs, uid, a)
            if ny != q:
                n += 1
                if visa:
                    a, b = str(q), str(ny)
                    i = next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)
                    print(kurs, uid, a[max(0, i - 30):i + 50], ' => ', b[max(0, i - 5):i + 60])
                k.byt(ny)
        print(kurs, n)
        k.spara(skriv)


if __name__ == '__main__':
    main()
