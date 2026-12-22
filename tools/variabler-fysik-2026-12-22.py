#!/usr/bin/env python3
r"""Kvalitetslyftet omgång 44: variabler i löpande text i Fy1 och Fy2 sätts som matematik.
"massan m" blir "massan \(m\)", "Bestäm k" blir "Bestäm \(k\)" och samband som W = Fs blir \(W=Fs\).
Komponentnamn (R₁, L₂), punkter (P, Q, M), kvarkar, enheter och hänvisningar till deluppgifter lämnas.
python -X utf8 tools/variabler-fysik-2026-12-22.py [--skriv]   Idempotent."""
import json
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

DEL = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<code[\s\S]*?</code>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>)')
S = r'[ \u00a0]'
SUB = '₀₁₂₃₄₅₆₇₈₉'
GREK = {'α': r'\alpha', 'β': r'\beta', 'θ': r'\theta', 'μ': r'\mu', 'ρ': r'\rho', 'λ': r'\lambda', 'φ': r'\varphi', 'ω': r'\omega', 'τ': r'\tau', 'σ': r'\sigma', 'γ': r'\gamma', 'η': r'\eta', 'Δ': r'\Delta '}
V = r'(?:\d{1,2}[mhrRvFQqLM]|\d?[mhrRvFQqLsd]/[2-9]|Δ[a-zA-Z]|[a-hj-zA-IK-Zαβθμρλφωτσγη])[' + SUB + ']?'
SLUT = r"(?![\wåäöÅÄÖ²³°/·:)" + SUB + r"⁻⁺ᵧ\-–'])(?!" + S + r"?(?:\(|=|≈|≥|≤|→|<\s|&lt;|&gt;))"
STORHET = (r'(?:[Mm]ass(?:an|a|orna|or)|[a-zåäö]*[Ff]art(?:en)?|[a-zåäö]*[Hh]astighet(?:en)?|[a-zåäö]*[Ss]träcka(?:n)?|[a-zåäö]*[Hh]öjd(?:en)?|[a-zåäö]*[Rr]adie(?:n)?|[a-zåäö]*[Vv]inkel(?:n)?'
           r'|[a-zåäö]*[Kk]raft(?:en|er|erna)?|[a-zåäö]*[Tt]id(?:en)?|[a-zåäö]*[Ll]ängd(?:en)?|[Aa]vstånd(?:et)?|[a-zåäö]*[Ss]pänning(?:en)?|[Ss]tröm(?:men)?|[Rr]esistans(?:en)?|[Dd]ensitet(?:en|erna)?'
           r'|[a-zåäö]*[Vv]olym(?:en)?|[Ll]addning(?:en|ar|arna)?|[Aa]rea(?:n)?|[a-zåäö]*[Kk]oefficient(?:en)?|[a-zåäö]*[Ff]riktionstal(?:et)?|[a-zåäö]*[Aa]cceleration(?:en)?|[Tt]ryck(?:et)?|[a-zåäö]*[Tt]emperatur(?:en)?'
           r'|[a-zåäö]*[Ee]nergi(?:n)?|[Aa]rbete(?:t)?|[Ee]ffekt(?:en)?|[a-zåäö]*[Kk]onstant(?:en)?|[Ff]aktor(?:n)?|[Vv]ärde(?:t|n)? på|[Bb]redd(?:en)?|[Dd]jup(?:et)?|[Dd]iameter(?:n)?|[Ff]örlängning(?:en)?'
           r'|[Pp]eriod(?:en)?|[Kk]vot(?:en)?|[Ff]ältstyrka(?:n)?|[Vv]åglängd(?:en)?|[Ff]rekvens(?:en)?|[Aa]mplitud(?:en)?|[Ll]utning(?:en)?)')
ORD = (r'(?:[Bb]estäm|[Bb]eräkna|[Aa]nge|[Ll]åt|[Ss]ätt|[Ss]kissa|[Tt]a fram|[Ll]ös ut|[Kk]alla|[Vv]ad är|[Hh]ur stor är|[Hh]ur skulle|uttryckt i|uttryckt med|uttryck för|funktion av|mot|av|för|när|där|om|och|eller|som|än|är|med|inte|från|till|[Nn]är|[Uu]r|större|mindre|[Hh]är är)')
RN = re.compile('(' + STORHET + S + ')(' + V + ')' + SLUT)
RO = re.compile(r'((?<![\wåäö])' + ORD + S + ')(' + V + ')' + SLUT)
RL = re.compile(r'(?<![\wåäöÅÄÖ' + SUB + r'/·,.\-–(])(' + V + r')(?=(?:,| och| eller|,? och\u00a0)' + S + r'?$)')   # följt av ett uttryck som redan är matematik
RE = re.compile(r'^((?:,| och| eller| till| uttryckt i| som funktion av|, uttryckt i)' + S + ')(' + V + ')' + SLUT)

BARA_STORHET = set('PQRSTFMWNHKLEBCDAGVUIOXYZ')   # kan också vara punkter, uttag, poler eller enheter
SAMBAND_OK = {  # versaler efter vanliga ord, granskade ett och ett
    'fy1': {'F': {'4.6', '4.116', '4.127', '4.235', '4.439', '4.834', '5.224', '3.644'}, 'V': {'2.46', '2.51', '2.146', '6.108'}, 'T': {'7.34', '2.272', '7.56', '7.82', '7.166', '7.167', '7.184', '7.232', '7.249'}, 'G': {'4.369'}, 'M': {'5.130', '5.103', '4.127'},
            'R': {'4.369', '8.971', '8.13', '2.276', '8.524', '4.381'}, 'N': {'4.387', '4.450', '6.18', '4.617'}, 'L': {'4.272', '4.297', '2.318', '4.454'}, 'I': {'8.10', '8.108', '8.153', '8.221', '8.671'}, 'U': {'8.10', '8.108', '8.153', '8.406', '8.671'}, 'H': {'5.51', '6.44'}},
    'fy2': {'F': {'2.6'}, 'I': {'3.7', '2.172'}, 'B': {'3.7', '3.653'}, 'L': {'2.145', '3.550'}, 'C': {'3.550'}, 'N': {'3.478'}, 'T': {'5.471', '5.473'}, 'M': {'5.471', '5.473'}}}
INTE = {'a': {'2.3', '2.10', '4.121', '4.19', '3.8'}, 's': None, 'm': {'5.883', '2.19', '2.226'}, 'h': {'5.77', '5.79', '5.149', '5.557', '5.873'}, 'b': None, 'c': None, 'd': None, 'e': None, 'u': None}
JA = {'fy1': {'s': {'3.104', '5.144'}, 'b': {'6.44'}, 'd': {'4.385'}, 'u': {'5.250', '5.88', '5.155'}}, 'fy2': {'c': {'6.64', '6.306', '6.308', '6.326', '6.345'}, 'd': {'5.434'}}}
KVAR = {'9.6', '9.39', '9.52', '9.329', '9.856', '9.914', '9.915', '9.916', '9.917', '9.918', '9.919', '9.920', '9.903'}
KOMP = re.compile('^[RLHKVBCAEPQS][' + SUB + ']$')
KOMP_OK = {'4.385', '8.406', '6.186'}


def tex(v):
    m = re.fullmatch(r'(\d*)(Δ?)([a-zA-Zαβθμρλφωτσγη])([' + SUB + r']?)((?:/[2-9])?)', v)
    n, d, b, i, q = m.groups()
    b = GREK.get(b, b)
    i = '_' + str(SUB.index(i)) if i else ''
    if q:
        return r'\tfrac{' + n + b + '}{' + q[1] + '}'
    return n + (r'\Delta ' if d else '') + b + i


def godkand(bank, i, v, storhet):
    b = re.sub(r'[\dΔ/' + SUB + ']', '', v)
    if i in KVAR and bank == 'fy1':
        return False
    if KOMP.match(v):
        return i in KOMP_OK or v[0] == 'V' and storhet
    if v[0] == 'M' and v[-1] in SUB:
        return i == '4.385'
    if v[0] == 'N' and v[-1] in SUB:
        return bank == 'fy1' and i in ('4.94', '4.1335')
    if len(v) > 1 and not (v[-1] in SUB):   # 3m, h/2, ΔV
        return True
    if storhet:
        return not (b in 'ABCDPS' and len(v) == 1)
    if b in BARA_STORHET:
        return v[-1] in SUB and v[0] in 'IF' or i in SAMBAND_OK[bank].get(b, ())
    if v[-1] in SUB:
        return True
    if b in INTE:
        return i in JA[bank].get(b, ()) or INTE[b] is not None and i not in INTE[b]
    return True


# Samband och uttryck som stod som vanlig text: (gammalt, nytt)
SAMB = {
    ('fy1', '3.6'): [('a ≈ 3,05g', r'\(a\approx3{,}05g\)')], ('fy1', '3.230'): [('h = L(1 − v_B/v_A)', r'\(h=L\left(1-\dfrac{v_B}{v_A}\right)\)')],
    ('fy1', '3.42'): [('k ≈ 0,260 kg/m', r'\(k\approx0{,}260\) kg/m')], ('fy1', '3.250'): [('τ = 12 s', r'\(\tau=12\) s'), ('τ = 0', r'\(\tau=0\)'), ('R ≥ 1', r'\(R\ge1\)')],
    ('fy1', '3.153'): [('v₀ &gt; 0', r'\(v_0\gt0\)'), ('kastas τ sekunder', r'kastas \(\tau\) sekunder'), ('τ &gt; 0', r'\(\tau\gt0\)')],
    ('fy1', '4.368'): [('g = 9,82(6370/400)²', r'\(g=9{,}82\left(\dfrac{6370}{400}\right)^2\)'), ('g ≈ 8,69 m/s²', r'\(g\approx8{,}69\) m/s²')],
    ('fy1', '4.448'): [('μ &gt; 0', r'\(\mu\gt0\)'), ('a = (F cos θ − μ(mg − F sin θ))/m', r'\(a=\dfrac{F\cos\theta-\mu(mg-F\sin\theta)}{m}\)')],
    ('fy1', '4.172'): [('h → 0', r'\(h\to0\)')], ('fy1', '4.186'): [('g ≈ 8,64 m/s²', r'\(g\approx8{,}64\) m/s²')],
    ('fy1', '4.210'): [('μ = tan α', r'\(\mu=\tan\alpha\)'), ('μ ≈ 0,40', r'\(\mu\approx0{,}40\)')], ('fy1', '4.399'): [('μ = tan α', r'\(\mu=\tan\alpha\)')],
    ('fy1', '4.445'): [('μ = 0', r'\(\mu=0\)')], ('fy1', '4.450'): [('N = mg − 50 sin 40°', r'\(N=mg-50\sin40^\circ\)')], ('fy1', '4.547'): [('f = μN', r'\(f=\mu N\)')],
    ('fy1', '5.16'): [('p = mv', r'\(p=mv\)')], ('fy1', '5.312'): [('p = mv', r'\(p=mv\)')], ('fy1', '5.280'): [('p = mv', r'\(p=mv\)')],
    ('fy1', '5.20'): [('W = Fs', r'\(W=Fs\)')], ('fy1', '5.67'): [('W = Fs', r'\(W=Fs\)')], ('fy1', '5.522'): [('W = Fs', r'\(W=Fs\)')],
    ('fy1', '5.56'): [('Δh = −4,0 m', r'\(\Delta h=-4{,}0\) m')], ('fy1', '5.79'): [('E = Pt', r'\(E=Pt\)')], ('fy1', '5.82'): [('I = Δp', r'\(I=\Delta p\)')],
    ('fy1', '5.144'): [('s₂ = (4v² + 2gh)/(2μg)', r'\(s_2=\dfrac{4v^2+2gh}{2\mu g}\)')], ('fy1', '6.80'): [('x₂ = x₁ρ₁/ρ₂', r'\(x_2=\dfrac{x_1\rho_1}{\rho_2}\)')],
    ('fy1', '8.13'): [('R ≥ 0', r'\(R\ge0\)')], ('fy1', '8.168'): [('E = U/d', r'\(E=\dfrac Ud\)')], ('fy1', '9.148'): [('A = λN', r'\(A=\lambda N\)')],
    ('fy1', '4.345'): [('d = kx₀²/(2μmg)', r'\(d=\dfrac{kx_0^2}{2\mu mg}\)')], ('fy1', '6.147'): [('t=T−273,15', r'\(t=T-273{,}15\)')], ('fy1', '5.374'): [('b = μg', r'\(b=\mu g\)')],
    ('fy1', '3.187'): [('τ &gt; 0', r'\(\tau\gt0\)'), ('τ = 0', r'\(\tau=0\)'), ('τ > 0', r'\(\tau\gt0\)')], ('fy1', '3.189'): [('τ ≥ 0', r'\(\tau\ge0\)'), ('τ = 0', r'\(\tau=0\)')],
    ('fy1', '3.255'): [('v₀ &gt; 0', r'\(v_0\gt0\)'), ('T &gt; v₀/b', r'\(T\gt\dfrac{v_0}{b}\)')], ('fy1', '6.291'): [('F = ΔpA', r'\(F=\Delta pA\)')], ('fy1', '6.210'): [('ΔN = a·10²⁶', r'\(\Delta N=a\cdot10^{26}\)')],
    ('fy1', '6.289'): [('V₂=2,60·(130/180)·(333/293)≈2,13 L', r'\(V_2=2{,}60\cdot\dfrac{130}{180}\cdot\dfrac{333}{293}\approx2{,}13\) liter'), ('V₂=2,60·(180/130)·(333/293)≈4,09 L', r'\(V_2=2{,}60\cdot\dfrac{180}{130}\cdot\dfrac{333}{293}\approx4{,}09\) liter'),
                       ('V₂=2,60·(130/180)·(293/333)≈1,65 L', r'\(V_2=2{,}60\cdot\dfrac{130}{180}\cdot\dfrac{293}{333}\approx1{,}65\) liter'), ('V₂=2,60·(130/180)·(60/20)≈5,63 L', r'\(V_2=2{,}60\cdot\dfrac{130}{180}\cdot\dfrac{60}{20}\approx5{,}63\) liter')],
    ('fy1', '5.250'): [('μ &lt; tan θ', r'\(\mu\lt\tan\theta\)'), ('b → 0 när μ → 0 och b → ∞ när μ → tan θ', r'\(b\to0\) när \(\mu\to0\) och \(b\to\infty\) när \(\mu\to\tan\theta\)')],
    ('fy1', '5.491'): [('ad = gh', r'\(ad=gh\)')], ('fy1', '3.872'): [('t = 0', r'\(t=0\)')], ('fy1', '3.604'): [('a = 0', r'\(a=0\)')], ('fy1', '3.605'): [('t = 0', r'\(t=0\)')], ('fy1', '4.909'): [('h = 0', r'\(h=0\)')],
    ('fy1', '8.735'): [('P = 8', r'\(P=8\)'), ('I = 2,0 A', r'\(I=2{,}0\) A'), ('I = 4,0 A', r'\(I=4{,}0\) A')], ('fy1', '8.814'): [('ΔE = qΔV', r'\(\Delta E=q\Delta V\)')],
    ('fy1', '8.816'): [('ΔE = qΔV', r'\(\Delta E=q\Delta V\)'), ('ΔV = +12 V', r'\(\Delta V=+12\) V'), ('ΔE = −36 nJ', r'\(\Delta E=-36\) nJ')],
    ('fy1', '3.946'): [('när a = 0', r'när \(a=0\)')], ('fy1', '3.947'): [('så a = 0', r'så \(a=0\)'), ('så a är', r'så \(a\) är')],
    ('fy1', '5.199'): [('h/2', r'\(\tfrac h2\)'), ('2m', r'\(2m\)'), ('m/2', r'\(\tfrac m2\)')],
    ('fy1', '2.95'): [('ρΔV', r'\(\rho\,\Delta V\)')], ('fy1', '7.180'): [('T − 10', r'\(T-10\)')], ('fy1', '4.617'): [('μN', r'\(\mu N\)')], ('fy1', '5.542'): [],
    ('fy1', '4.127'): [], ('fy1', '6.186'): [('3V₀', r'\(3V_0\)')],
    ('fy2', '2.28'): [('x = +3,0 cm', r'\(x=+3{,}0\) cm')], ('fy2', '5.25'): [('m = +4,10', r'\(m=+4{,}10\)'), ('M = +1,30', r'\(M=+1{,}30\)')], ('fy2', '5.26'): [('m = +6,80', r'\(m=+6{,}80\)')],
    ('fy2', '5.27'): [('M = +9,20', r'\(M=+9{,}20\)'), ('m = +6,0', r'\(m=+6{,}0\)'), ('m ≈ +7,7', r'\(m\approx+7{,}7\)')],
    ('fy2', '4.313'): [('n = 1', r'\(n=1\)')], ('fy2', '4.529'): [('n = 1', r'\(n=1\)')], ('fy2', '4.514'): [('λ = 0', r'\(\lambda=0\)'), ('men λ är', r'men \(\lambda\) är')], ('fy2', '3.425'): [('I = U/X_C', r'\(I=\dfrac{U}{X_C}\)')],
    ('fy2', '6.308'): [('γ = 2', r'\(\gamma=2\)'), ('0,87c', r'\(0{,}87c\)')], ('fy2', '3.431'): [('E = U/d', r'\(E=\dfrac Ud\)')], ('fy2', '6.326'): [('v = c', r'\(v=c\)')], ('fy2', '5.434'): [('d = 1/p', r'\(d=\dfrac1p\)')],
    ('fy2', '3.574'): [('F = BIℓ', r'\(F=BI\ell\)')], ('fy2', '4.546'): [('λ = c/f', r'\(\lambda=\dfrac cf\)')],
}

SAMB.update({
    ('fy1', '2.11'): [('1:n', r'\(1:n\)')],
    ('fy1', '2.19'): [('m massa', r'\(m\) massa'), ('v fart', r'\(v\) fart'), ('F kraft', r'\(F\) kraft'), ('A area', r'\(A\) area'), ('V volym', r'\(V\) volym'), ('W arbete', r'\(W\) arbete'), ('betecknar W i', r'betecknar \(W\) i')],
    ('fy1', '2.46'): [('framför V är', r'framför \(V\) är')], ('fy1', '2.65'): [('g är en', r'\(g\) är en'), ('g mäts', r'\(g\) mäts')],
    ('fy1', '4.228'): [('0,75g', r'\(0{,}75g\)')], ('fy1', '4.272'): [('0,625 L', r'\(0{,}625L\)')], ('fy1', '4.529'): [('F_luft = 0,25v²', r'\(F_{\text{luft}}=0{,}25v^2\)')],
    ('fy1', '8.484'): [('+3q-laddningen', r'\(+3q\)-laddningen')], ('fy1', '4.573'): [('kan m vara', r'kan \(m\) vara')], ('fy1', '6.189'): [('1,60V', r'\(1{,}60V\)'), ('0,100p', r'\(0{,}100p\)')], ('fy1', '6.507'): [('0,93V', r'\(0{,}93V\)')],
    ('fy1', '5.244'): [('N = 42,72 N > 0', r'\(N=42{,}72\ \mathrm N\gt0\)')], ('fy1', '5.550'): [('900 cos α', r'\(900\cos\alpha\)')],
    ('fy1', '4.488'): [('mg·cos α', r'\(mg\cos\alpha\)'), ('cos α', r'\(\cos\alpha\)')], ('fy1', '3.644'): [('F · cos v', r'\(F\cos v\)')],
    ('fy1', '3.946'): [('när a = 0', r'när \(a=0\)'), ('Men a anger', r'Men \(a\) anger')], ('fy1', '3.120'): [('i g, inte', r'i \(g\), inte')],
    ('fy1', '9.329'): [('Låt n vara', r'Låt \(n\) vara')],
    ('fy2', '6.64'): [('0,60c', r'\(0{,}60c\)')], ('fy2', '6.305'): [('0,60c', r'\(0{,}60c\)')], ('fy2', '3.478'): [('N²', r'\(N^2\)')],
})
SAMB[('fy1', '3.250')].insert(0, ('R = (24 + 2τ)/|24 − 2τ|', r'\(R=\dfrac{24+2\tau}{|24-2\tau|}\)'))
SAMB[('fy1', '4.448')].append(('F sin θ ≤ mg', r'\(F\sin\theta\le mg\)'))
SAMB[('fy1', '8.13')].append(('R = 0,60 Ω', r'\(R=0{,}60\) Ω'))
SAMB[('fy1', '8.735')].append(('P(I) = 6I − I²', r'\(P(I)=6I-I^2\)'))
# Kort där bokstaven alltid är variabeln, även ensam i meningen
ENSAM = {
    'fy1': {'3.250': 'R', '3.153': 'τ', '3.255': 'T', '4.50': 'M F₁', '4.67': 'F', '4.369': 'g', '4.108': 'F', '4.127': 'F M l', '4.138': 'F', '4.172': 'h', '4.385': 'M₁', '4.439': 'm₁', '4.228': 'k',
            '4.249': 'F₁ F₂', '4.454': 'P θ', '5.51': 'p q', '5.130': 'M', '5.148': 'P', '5.174': 'μ', '6.18': 'g', '6.80': 'x', '6.108': 'A₁ A₂', '8.10': 'U', '8.32': 'E', '8.153': 'R', '4.317': 'α',
            '4.399': 'μ', '4.320': 'F', '4.322': 'F', '3.227': 't₁ t₂', '5.245': 'd', '5.584': 'P', '6.459': 'h', '4.469': 'g', '4.595': 'F₂', '8.479': '+Q +10Q 10Q Q', '8.484': '+3q +q', '8.514': '+q −3q', '8.529': 'R',
            '4.834': 'F', '4.844': 'g', '4.857': 'k', '4.889': 'g', '8.671': 'U', '4.909': 'h', '4.1340': 'F', '8.942': '+Q −Q q', '8.971': 'R'},
    'fy2': {'2.6': 'F', '6.308': 'c', '6.326': 'c', '6.345': 'c', '3.415': 'B', '4.515': 'λ v', '5.473': 'T'},
}


def text(s, cb):
    d = DEL.split(s)
    for i in range(0, len(d), 2):
        d[i] = cb(d[i], d[i - 1] if i else '', d[i + 1] if i + 1 < len(d) else '')
    return ''.join(d)


SKIP = {'id', 'omr', 'kap', 'typ', 'svarEnhet', 'svarFormat', 'svarEtiketter', 'etikett', 'rättSvar', 'txt', 'kgInstruktion', 'tolerans'}


def ga(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [ga(x, f) for x in o]
    if isinstance(o, dict):
        return {a: (b if a in SKIP or a.startswith('famil') else ga(b, f)) for a, b in o.items()}
    return o


def satt(bank, i, s):
    par = SAMB.get((bank, i), ())
    bytt = 0
    for a, b in par:
        r = re.compile(r'(?<![\wåäöÅÄÖ])' + re.escape(a).replace(r'\ ', S) + r'(?![\wåäöÅÄÖ' + SUB + '])')
        s = text(s, lambda t, f, e: r.sub(lambda m: b, t))
    for v in ENSAM[bank].get(i, '').split():
        tk = v[0] if v[0] in '+−' else ''
        r = re.compile(r'(?<![\wåäöÅÄÖ/·\-–−+])(?<!\d[ \u00a0])' + re.escape(v) + r'(?![\wåäöÅÄÖ²' + SUB + r'/·–]|-[a-zåäö]|' + S + '?[=≈<>(])')
        ny = r'\(' + tk.replace('−', '-') + tex(v[len(tk):]) + r'\)'
        s = text(s, lambda t, f, e: r.sub(lambda m: ny, t))
    if (bank, i) == ('fy1', '6.137'):
        s = re.sub(r'(?<!\\)([ρm])<sub>(\w+)</sub>', lambda m: r'\(' + GREK.get(m[1], m[1]) + (r'_{\text{' + m[2] + r'}}\)'), s)
    while True:
        def cb(t, f, e):
            nonlocal bytt
            def nx(storhet):
                def g(m):
                    nonlocal bytt
                    if not godkand(bank, i, m[2], storhet):
                        return m[0]
                    bytt += 1
                    return m[1] + r'\(' + tex(m[2]) + r'\)'
                return g
            t = RN.sub(nx(True), t)
            if not re.search(r'\\\(', t):
                t = RO.sub(nx(False), t)
            if '\\(' in t:
                return t
            if e.startswith(r'\('):
                m = RL.search(t)
                if m and not (f.startswith(r'\(') and not t[:m.start(1)].strip(' \u00a0')) and not re.search(r'\d[ \u00a0]$', t[:m.start(1)]) and godkand(bank, i, m[1], False):
                    bytt += 1
                    t = t[:m.start(1)] + r'\(' + tex(m[1]) + r'\)' + t[m.end(1):]
                    return t
            if f.startswith(r'\('):
                m = RE.search(t)
                if m and godkand(bank, i, m[2], False):
                    bytt += 1
                    t = m[1] + r'\(' + tex(m[2]) + r'\)' + t[m.end():]
            return t
        fore = s
        s = text(s, cb)
        if s == fore:
            return s


# Listor med en enda punkt blir vanlig text
EN = {'fy1': ('5.199', '3.391', '5.232', '5.241', '5.246', '5.247'), 'matf1': ('1.715',)}
# Räkningen går vidare med det värde som facit just har tagit fram
KEDJA = {
    ('fy1', '4.454'): [('S skulle bli', r'\(F_s\) skulle bli'), (r'\(S\) skulle bli', r'\(F_s\) skulle bli')],
    ('fy1', '4.313'): [('Vilken av snörkraftens komponenter balanserar 120 N?', 'Vilken komposant av spännkraften tar ut kraften på 120 N?')],
    ('fy1', '4.583'): [(r'-0{,}11\cos15^\circ)\approx1{,}5', r'-0{,}112\cos15^\circ)\approx1{,}48'), ('Glidfriktionstalet är 0,11. ', 'Glidfriktionstalet är 0,112. ')],
    ('fy2', '4.486'): [(r'</p>Fotonens energi är \(3{,}9\cdot10^{-19}\) J.<p>', r'</p><p>Fotonens energi är \(3{,}93\cdot10^{-19}\) J.</p><p>'), ('energi är 3,9·10⁻¹⁹ J', r'energi är \(3{,}934\cdot10^{-19}\) J'), ('massa är 0,5·10⁻¹⁵ kg', r'massa är \(0{,}5\cdot10^{-15}\) kg'), (r'2\cdot3{,}9\cdot10^{-19}', r'2\cdot3{,}934\cdot10^{-19}')],
    ('fy1', '3.391'): [('Hur långt hinner varje bil? Hur stor ska skillnaden vara när de krockar?', 'Var stannar den främre bilen? Hinner den stanna före krocken?')],
}


def en_punkt(i, s):
    s = re.sub(r'<ol type="a"[^>]*><li>((?:(?!</?li>|</ol>)[\s\S])*)</li></ol>', r'<p>\1</p>', s)
    if i == '3.391':
        s = re.sub(r'<div class="facit-del"><span class="facit-mark">a\)</span><div class="facit-arbete">([\s\S]*)</div></div></div>$', r'\1</div>', s)
    return s


def main():
    skriv = '--skriv' in sys.argv
    for bank in ('fy1', 'fy2', 'matf1'):
        k = Kortbyte(bank)
        n = 0
        for i in list(k.Q):
            q = k.kopia(i)
            if q.get('historisk'):
                continue
            ny = q if bank == 'matf1' else ga(q, lambda s: satt(bank, i, s))
            if i in EN.get(bank, ()):
                ny = ga(ny, lambda s: en_punkt(i, s))
            for a, b in KEDJA.get((bank, i), ()):
                ny = ga(ny, lambda s: s.replace(a, b))
            if ny != q:
                k.byt(ny)
                n += 1
        print(bank, n)
        k.spara(skriv)


if __name__ == '__main__':
    main()
