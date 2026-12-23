# Omgång 56: uträkningar som stod mitt i löptexten i facit står på egen rad, och text som bara upprepar rubriken är borta.
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

KURSER = ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2')
FYSIK = ('fy1', 'fy2')
# formler som blir bredare än 310 px eller läses bättre i sin mening
UNDANTAG = {
    'fy1': ('8.885', '9.824', '2.410'),
    'mato1': ('3.194', '4.577', '4.673', '4.816'),
}
# uppmätta: bredare än 310 px på en rad
BREDA = (r'c\,\Delta t\approx', r'40\cdot120+25', r'1{,}8\cdot160+32', r'130\cdot16+200', r'6(1+0{,}82', r'\int_a^1\ln x', r'(2k+1)^2=', r'G(v)=120v',
         r'5-6a-(2-3a)', r'p(2-h)=', r'f(3+h)=9+6h', r'f(x)-2=(x-1)', r'(x+3)^2-4(x+3)', r'V^{\prime}(t)=3t^2-24t', r'p(x)=x^3-3x^2+2x=', r'(x+8)(x-6)', r'(x+6)(x-7)',
         r'\tan30^\circ=\frac{\sin', r'\cos(90^\circ+x)=\cos90', r'(z-1-i)(z-1+i)=', r'z_3=i(-1+i)+1', r'f(3+h)-f(3)=', r'\frac{f(x)-2}{x-1}=')
# även vänsterledet behöver en egen rad
BREDAST = (r'f(3+h)-f(3)=', r'6(1+0{,}82', r'(x+3)^2-4(x+3)', r'\cos(90^\circ+x)')
ENHET = r'(?:\s(%|°C|°|(?:km|kr|cm²|m²|cm³|m³|cm|mm|dm|m/s²|m/s|km/h|m|ms|min|st|kg|mg|g|kN|mN|N|Nm|MJ|kJ|mJ|MeV|keV|eV|J|kW|W|kV|V|mA|A|mT|T|kHz|Hz|kPa|Pa|rad/s|rad|kWh|Ω|l/min|liter|h|s|år|personer|element|sätt)(?:\s(?:per|i)\s[a-zåäö]+)?))?'
CALC = re.compile(r'\\\(((?:(?!\\\)).)+?)\\\)' + ENHET + r'(\.(?=\s|$)|$)')
OP = re.compile(r'\\cdot|frac|\+|\\sqrt|[\d)}]-|\\int|\^')


def enhet(e, fysik):
    if e == '%':
        return r'\ \%'
    e = e.replace('°C', '^°C').replace('^°C', r'{}^\circ\mathrm{C}') if '°C' in e else e
    if '°' in e:
        return r'^\circ'
    if 'circ' in e:
        return r'\ ' + e
    if e == 'Ω':
        return r'\ \Omega'
    if re.search('[²³]', e):
        return r'\ \mathrm{' + e.replace('²', '^2').replace('³', '^3') + '}'
    return (r'\ \mathrm{%s}' if fysik and re.fullmatch('[A-Za-z/]+', e) else r'\ \text{%s}') % e


def berakning(f):
    if len(re.findall(r'=|\\approx', f)) < 2 or r'\Leftrightarrow' in f:
        return False
    utan = re.sub(r'\\cdot10\^\{?-?\d+\}?', '', f)   # enhetsbyten i "givet" får stå kvar
    return bool(OP.search(utan)) and not re.search(r'\\text\{ms\}=|\\mathrm\{[kMG]Hz\}=', f)


def bryt(f):
    """För breda för mobilen: en rad per likhetstecken."""
    d = re.split(r'(?=(?<![{&])(?:=|\\approx))', f)
    if len(d) < 3 or not BRED(f):
        return f
    if f.startswith(BREDAST):
        return r'\begin{aligned}&' + r'\\&'.join(d) + r'\end{aligned}'
    return r'\begin{aligned}' + d[0] + '&' + (r'\\&'.join(d[1:])) + r'\end{aligned}'


def BRED(f):
    return f.startswith(BREDA)


def stycke(t, fysik):
    """Dela ett stycke (innehållet i <p>) vid en uträkning som avslutar en mening."""
    for m in CALC.finditer(t):
        if not berakning(m[1]):
            continue
        fore, efter = t[:m.start()], t[m.end():].strip()
        mening = re.split(r'(?<=[.!?])\s+(?=[A-ZÅÄÖ\\])', fore)[-1]
        if re.search(r'(?:\boch|\beller|,)\s*$', mening) or re.search(r'\\\((?:(?!\\\)).)*=.*\\\).*\\\)', mening):
            continue
        if fore.count('<strong') != fore.count('</strong') or '<' in m[1]:
            continue
        f = m[1].replace(r'\dfrac', r'\frac').replace(r'\tfrac', r'\frac') + (enhet(m[2], fysik) if m[2] else '')
        ut = (f'<p>{fore.strip()}</p>' if fore.strip() else '') + rf'<div class="facit-matte">\[{bryt(f)}\]</div>'
        return ut + (stycke(efter, fysik) or f'<p>{efter}</p>' if efter else '')
    return None


def byt_facit(s, fysik):
    def steg(m):
        rubrik = re.match(r'<li>(<p class="facit-rubrik">.*?</p>)?', m[0], re.S)[0]
        return rubrik + re.sub(r'<p>((?:(?!</p>).)*)</p>', lambda p: stycke(p[1].strip(), fysik) or p[0], m[0][len(rubrik):], flags=re.S)
    return re.sub(r'<li>(?:(?!</li>).)*</li>', steg, s, flags=re.S)


R = '<p class="facit-rubrik">'
# (kurs, id, gammalt, nytt)
TEXT = [
    ('ma1', '0.403', '<p>Skriv gränserna som 2,490 och 2,500. Endast det första alternativet ligger mellan dem.</p>', '<p>Endast det första alternativet ligger mellan dem.</p>'),
    ('ma1', '0.722', '<p>12 849 ligger mellan 12 800 och 12 900.</p>', ''),
    ('ma1', '0.723', '<p>4650 ligger mellan 4000 och 5000.</p>', ''),
    ('ma1', '0.724', '<p>38 472 ligger mellan 38 470 och 38 480.</p>', ''),
    ('ma1', '0.725', '<p>995 ligger mellan 990 och 1000.</p>', ''),
    ('ma1', '0.726', '<p>149 999 ligger mellan 149 000 och 150 000.</p>', ''),
    ('ma1', '0.730', '<p>I 28 460 är de två första värdesiffrorna 2 och 8.</p>', ''),
    ('ma1', '0.730', '<p>Nästa siffra är 4, så 28 behålls. Övriga platser fylls med nollor:</p>', '<p>Övriga platser fylls med nollor:</p>'),
    ('ma1', '0.731', '<p>I 0,2081 är de tre första värdesiffrorna 2, 0 och 8. Den inledande', '<p>Den inledande'),
    ('ma1', '0.900', '<p>0,60 kr är mer än en halv krona.</p>', ''),
    ('ma1', '1.1559', '<p>Vid division med ett negativt tal vänds olikhetstecknet:</p>', ''),
    ('ma1', '2.671', R + r'Linjerna möts där \(x=4\) och \(y=8\)</p><p>Linjerna möts vid \(x=4\). Båda har då värdet \(y=8\).</p>', R + r'Vattnet står lika högt där linjerna möts</p><p>Linjerna möts vid \(x=4\) och \(y=8\). Efter 4 sekunder är djupet alltså 8 cm i båda kärlen.</p>'),
    ('ma1', '2.704', R + r'Linjerna möts där \(x=2\) och \(y=5\)</p><p>Linjerna möts vid \(x=2\). Båda har då värdet \(y=5\).</p>', R + r'Hitta punkten där linjerna möts</p><p>Linjerna möts vid \(x=2\). Båda har då värdet \(y=5\).</p>'),
    ('ma1', '2.707', R + r'Linjerna möts där \(x=3\) och \(y=4\)</p><p>Linjerna möts vid \(x=3\). Båda har då värdet \(y=4\).</p>', R + r'Hitta punkten där linjerna möts</p><p>Linjerna möts vid \(x=3\). Båda har då värdet \(y=4\).</p>'),
    ('ma1', '2.736', R + r'Linjerna möts där \(x=-2\) och \(y=-3\)</p><p>Linjerna möts vid \(x=-2\). Båda har då värdet \(y=-3\).</p>', R + r'Hitta punkten där linjerna möts</p><p>Linjerna möts vid \(x=-2\). Båda har då värdet \(y=-3\).</p>'),
    ('ma1', '2.788', R + r'Grafen går genom \((0,\ 0)\) och \((2,\ 4)\)</p><p>Grafen går genom \((0,0)\) och \((2,4)\).</p>', R + r'Grafen går genom \((0,\ 0)\) och \((2,\ 4)\)</p>'),
    ('mato1', '2.740', '<p>Derivatan anger tangentens lutning.</p>', ''),
    ('mato1', '2.1217', r'<p>Gå tillbaka från logaritmer till \(x\).</p>', ''),
    ('mato1', '2.1233', '<p>Beräkna efterfrågan och lutningen vid det gamla priset.</p>', ''),
    ('mato1', '3.1221', r'<p>Dividera termvis med \(x^2\) och integrera.</p>', ''),
    ('mato1', '3.1229', '<p>Integrera de tre potenserna.</p>', ''),
    ('mato1', '4.552', '<p>Ta den positiva kvadratroten.</p>', ''),
    ('mato1', '4.553', '<p>Avståndet är den positiva roten ur 37.</p>', ''),
    ('mato1', '4.559', '<p>Använd sedan cosinussatsen i triangeln ABD.</p>', ''),
    ('mato1', '4.562', '<p>Ta den positiva roten.</p>', ''),
    ('mato1', '3.1235', r'<p>Derivatan är positiv på båda sidor om 2. Funktionen', '<p>Funktionen'),
    ('mato1', '3.1599', r'<p>\(g^\prime(x)=f^\prime(x)-k\). Ett teckenbyte', '<p>Ett teckenbyte'),
    ('mato2', '2.730', r'<p>Kedjeregeln ger \(h^{\prime}(x)=2f^{\prime}(2x)\). Faktorn', '<p>Faktorn'),
    ('mato2', '3.537', '<p>Sätt funktionsvärdet lika med noll.</p>', ''),
    ('mato2', '2.737', '<p>Utveckla och samla termer.</p>', ''),
    # trasig formel, fel bokstav, enhet i kursiv stil och ett alltför kort facit
    ('fy2', '3.578', r'<p>\(F=0{,}35\cdot2{,}6\cdot0{,}12\cdot\sin65^\circ\) \(N\approx0{,}09897\) N.</p>', r'<div class="facit-matte">\[F=0{,}35\cdot2{,}6\cdot0{,}12\cdot\sin65^\circ\]</div><div class="facit-matte">\[F\approx0{,}099\ \mathrm{N}\]</div>'),
    ('fy1', '4.690', r'\[b=\frac{45}{7{,}0}', r'\[a=\frac{45}{7{,}0}'),
    ('matf1', '3.348', r'\((m/s)\cdot s=m\)', r'\(\mathrm{(m/s)\cdot s=m}\)'),
    ('mato1', '3.1092', r'<p>För \(0\le x\le20\) blir överskottet \((800+100x)(80-4x)=64000+4800x-400x^2\).</p>',
     r'<p>Priset är \(900+100x\) kr och städningen 100 kr, så \(800+100x\) kr blir kvar per rum. Antalet bokade rum är \(80-4x\), där \(0\le x\le20\).</p><div class="facit-matte">\[\begin{aligned}V(x)&=(800+100x)(80-4x)\\&=64\,000+4\,800x-400x^2\end{aligned}\]</div>'),
    ('mato1', '3.1092', r'<p>Derivatan \(4800-800x\) byter från positiv till negativ vid \(x=6\). Det ger priset \(900+6\cdot100\).</p>',
     r'<div class="facit-matte">\[V^{\prime}(x)=4\,800-800x=0\ \Rightarrow\ x=6\]</div><p>Derivatan byter där från positiv till negativ, så överskottet är störst.</p></li><li><p class="facit-rubrik">Priset efter sex höjningar</p><div class="facit-matte">\[900+6\cdot100=1\,500\]</div>'),
]


def alla_s(q):
    return [o for o in [q, *(q.get('spelDelar') or [])] if isinstance(o.get('s'), str)]


def main(skriv, visa):
    for kurs in KURSER:
        k = Kortbyte(kurs)
        egna = {}
        for ku, uid, a, b in TEXT:
            if ku == kurs:
                egna.setdefault(uid, []).append((a, b))
        n = 0
        for uid, q0 in list(k.Q.items()):
            q = k.kopia(uid)
            for a, b in egna.get(uid, []):
                traff = 0
                for o in alla_s(q):
                    monster = re.compile(re.escape(a).replace(r'\ ', '[ \xa0]'))   # hårda mellanslag i talen
                    if monster.search(o['s']) and not (b and b in o['s'] and a in b):
                        o['s'] = monster.sub(lambda m: b, o['s'])
                        traff += 1
                if not traff and (b or R) not in q['s']:
                    print('SAKNAS', kurs, uid, a[:70])
            if uid not in UNDANTAG.get(kurs, ()) and not q.get('historisk'):
                for o in alla_s(q):
                    ny = byt_facit(o['s'], kurs in FYSIK)
                    if ny != o['s'] and visa and o is q:
                        for m in re.finditer(r'(?:<p>[^<]*</p>)?<div class="facit-matte">[^<]*</div>', ny):
                            if m[0] not in o['s']:
                                print(kurs, uid, re.sub('</?p>', '|', re.sub('</?div[^>]*>', '', m[0]))[:260])
                    o['s'] = ny
            if q != q0:
                n += 1
                k.byt(q)
        print(kurs, n)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
