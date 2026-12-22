r"""Kvalitetslyft fas 5, Ma2c: avstandsformeln_mittpunktsformeln, sista delen 3.2176–3.2241 (22 uppgifter, 2026-12-22).

Facit i den här delen hade redan formeln i rubriken men flera räkningar på samma rad: aligned-block,
\qquad och \quad mellan två uträkningar och ⇒ inne i raderna.

Nu:
- `dela_matte` delar varje sådant block i rader, en räkning per rad. En rad som börjar med ”=” får vänsterledet från
  raden ovanför.
- Allmänna rubriker (”Kontroll”, ”Utveckla”, ”Två punkter”) har fått uppgiftens innehåll.
- Text med koordinater och bokstäver utan matematikläge är rättad i facit och ledtrådar, till exempel ”Bara y = −10”
  och ”Kalla punkten (0, p)”.

Svaren och figurerna i facit (3.2176, 3.2177) är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-avstand-c-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p  # noqa: E402
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'avstandsformeln_mittpunktsformeln'
BLOCK = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)


def rader(body):
    body = body.replace(r'\quad\text{eller}\quad', r'\ \text{eller}\ ')
    if body.startswith(r'\begin{aligned}'):
        assert body.endswith(r'\end{aligned}'), body
        rows = body[len(r'\begin{aligned}'):-len(r'\end{aligned}')].split(r'\\')
    else:
        rows = [body]
    ut, vl = [], None
    for r in rows:
        r = r.replace('&', '').strip()
        if r.startswith('=') and vl:
            r = vl + r
        for del1 in re.split(r'\\ \\Rightarrow\\ |\\quad\\Rightarrow\\quad ?', r):
            for del2 in re.split(r',?\\qquad ?|,\\quad ?', del1):
                d = del2.strip().rstrip('.,').strip()
                if not d:
                    continue
                if '=' in d and not d.startswith('='):
                    vl = d.split('=')[0]
                ut.append(d)
    return ut


def dela_matte(s):
    return BLOCK.sub(lambda m: ''.join(mt(r) for r in rader(m.group(1))), s)


def byt(s, *par):
    for o, n in par:
        assert s.count(o) == 1, (o, s.count(o))
        s = s.replace(o, n)
    return s


def rub(gammal, ny):
    return (f'<p class="facit-rubrik">{gammal}</p>', f'<p class="facit-rubrik">{ny}</p>')


def ny(g, *par, ledtrad=None):
    s = byt(dela_matte(g['s']), *par)
    assert not re.search(r'\\q?quad|aligned|\\Rightarrow', s), (g['id'], re.findall(r'.{30}(?:\\q?quad|aligned|\\Rightarrow).{30}', s))
    d = dict(s=s)
    if ledtrad:
        d['ledtrad'] = p(ledtrad)
    return d


def u_3_2176(g):
    return ny(g, (mt(r'(x+2)^2+(x+3-1)^2=(x-4)^2+(x+3+1)^2'),
                  mt(r'AC^2=(x+2)^2+(x+3-1)^2') + mt(r'AC^2=2(x+2)^2') + mt(r'BC^2=(x-4)^2+(x+3+1)^2')
                  + mt(r'BC^2=(x-4)^2+(x+4)^2')),
              (mt(r'AB=\sqrt{(4-(-2))^2+(-1-1)^2}=\sqrt{40}'),
               mt(r'AB=\sqrt{(4-(-2))^2+(-1-1)^2}') + mt(r'AB=\sqrt{36+4}=\sqrt{40}')),
              (mt(r'CM=\sqrt{(3-1)^2+(6-0)^2}=\sqrt{40}'),
               mt(r'CM=\sqrt{(3-1)^2+(6-0)^2}') + mt(r'CM=\sqrt{4+36}=\sqrt{40}')))


def u_3_2177(g):
    return ny(g, (mt(r'P(4,\,0):\ PA=\sqrt{40},\ PB=\sqrt{10},\ \sqrt{40}=2\sqrt{10}'),
                  p(r'För \(P=(4,0)\) är \(PB=\sqrt{10}\) och') + mt(r'PA=\sqrt{40}=2\sqrt{10}=2\cdot PB')),
              (mt(r'P(8,\,0):\ PA=\sqrt{72},\ PB=\sqrt{18},\ \sqrt{72}=2\sqrt{18}'),
               p(r'För \(P=(8,0)\) är \(PB=\sqrt{18}\) och') + mt(r'PA=\sqrt{72}=2\sqrt{18}=2\cdot PB')))


def u_3_2210(g):
    return ny(g, ledtrad=r'Ta medelvärdet av \(x\)-koordinaterna och av \(y\)-koordinaterna.')


def u_3_2215(g):
    return ny(g, ledtrad='Mitt emellan betyder mittpunkten. Ta medelvärdena av koordinaterna.')


def u_3_2219(g):
    return ny(g)


def u_3_2221(g):
    return ny(g, ('<p>Diagonalen går från (0, 0) till (100, 64).</p>',
                  r'<p>Diagonalen går från \((0,0)\) till \((100,64)\).</p>'))


def u_3_2222(g):
    return ny(g)


def u_3_2223(g):
    return ny(g, ledtrad=r'Räkna \(x^2+y^2\) för varje punkt och jämför.')


def u_3_2224(g):
    return ny(g, ledtrad=r'Gå lika långt från \(M\) som från \(A\) till \(M\).')


def u_3_2229(g):
    return ny(g, rub('Sidornas längder', r'Sidornas längder i \(x\)-led och \(y\)-led'))


def u_3_2230(g):
    return ny(g, ledtrad=r'Sätt upp mittpunktsformeln med \(B\) okänd.')


def u_3_2231(g):
    return ny(g, rub('De andra punkterna', r'De andra punkterna ligger inte \(5\) från \((1,2)\)'))


def u_3_2232(g):
    return ny(g, ('<p>Bara y = −10 är negativt.</p>', r'<p>Bara \(y=-10\) är negativt.</p>'),
              ledtrad=r'Ställ upp avståndsformeln med \(y\) okänd och kvadrera.')


def u_3_2233(g):
    return ny(g, ('<p>AC och BD har samma mittpunkt.</p>', r'<p>\(AC\) och \(BD\) har samma mittpunkt.</p>'),
              rub('Kontroll med sidorna', r'Kontroll: \(AD\) är parallell med \(BC\)'),
              ('<p>Från B till C: +3 i x och +5 i y. Från A till D: +3 i x och +5 i y. AD är parallell med BC.</p>',
               r'<p>Från \(B\) till \(C\) ökar \(x\) med \(3\) och \(y\) med \(5\). Från \(A\) till \(D\) är det '
               r'likadant.</p>'))


def u_3_2234(g):
    return ny(g, (mt(r'(4-0)^2+(1-p)^2=(-2-0)^2+(5-p)^2'),
                  mt(r'PA^2=(4-0)^2+(1-p)^2') + mt(r'PB^2=(-2-0)^2+(5-p)^2')),
              (mt(r'16+1-2p+p^2=4+25-10p+p^2'),
               mt(r'PA^2=17-2p+p^2') + mt(r'PB^2=29-10p+p^2') + p(r'\(p^2\) tar ut varandra när avstånden sätts lika:')),
              rub('Kontroll', r'Kontroll: \(PA^2=PB^2\)'),
              ledtrad=r'Kalla punkten \((0,p)\) och sätt avstånden lika. Kvadrera båda leden.')


def u_3_2235(g):
    return ny(g, ('<p>AC är hypotenusa, så vinkeln vid B är rät.</p>',
                  r'<p>\(AC\) är hypotenusa, så vinkeln vid \(B\) är rät.</p>'))


def u_3_2236(g):
    return ny(g, rub('Kontroll', r'Kontroll: \(N\) ligger en fjärdedel av vägen från \(A\) till \(B\)'),
              ('<p>N ligger en fjärdedel av vägen från A till B: −4 + 16/4 = 0 och 8 − 8/4 = 6.</p>',
               r'<p>\(-4+\frac{16}{4}=0\) och \(8-\frac{8}{4}=6\).</p>'),
              ledtrad=r'Bestäm \(M\) först. \(N\) ligger mitt emellan \(A\) och \(M\).')


def u_3_2237(g):
    return ny(g)


def u_3_2238(g):
    return ny(g, (mt(r'(t+1)^2+(2t-3)^2=(t-5)^2+(2t+1)^2'),
                  mt(r'PA^2=(t+1)^2+(2t-3)^2') + mt(r'PB^2=(t-5)^2+(2t+1)^2')),
              (mt(r't^2+2t+1+4t^2-12t+9=t^2-10t+25+4t^2+4t+1'),
               p('Med kvadreringsreglerna blir') + mt(r'PA^2=t^2+2t+1+4t^2-12t+9') + mt(r'PA^2=5t^2-10t+10')
               + mt(r'(t-5)^2=t^2-10t+25') + mt(r'(2t+1)^2=4t^2+4t+1') + mt(r'PB^2=5t^2-6t+26')),
              ('<p>Kontroll: PA² = 9 + 121 = 130 och PB² = 81 + 49 = 130.</p>',
                  r'<p>Kontroll: \(PA^2=9+121=130\) och \(PB^2=81+49=130\).</p>'),
              ledtrad=r'Skriv \(P\) som \((t,2t)\) och sätt de kvadrerade avstånden lika.')


def u_3_2239(g):
    return ny(g, (mt(r'M=\left(\frac{-3+5}{2},\ \frac{-1+(-1)}{2}\right)=(1,\ -1)'),
                  mt(r'x_M=\frac{-3+5}{2}=1') + mt(r'y_M=\frac{-1+(-1)}{2}=-1')))


def u_3_2240(g):
    return ny(g, rub('Kvadrera och lös', r'Kvadrera och lös ut \(x\)'),
              rub('Två punkter', r'Två punkter: \(x=3-8\) eller \(x=3+8\)'),
              ledtrad=r'Kalla punkterna \((x,0)\) och använd avståndsformeln. Det finns två lösningar.')


def u_3_2241(g):
    return ny(g, (mt(r'(2-0)^2+(7-c)^2=(6-0)^2+(3-c)^2'),
                  mt(r'MA^2=(2-0)^2+(7-c)^2') + mt(r'MB^2=(6-0)^2+(3-c)^2')),
              (mt(r'4+49-14c+c^2=36+9-6c+c^2'),
               mt(r'MA^2=53-14c+c^2') + mt(r'MB^2=45-6c+c^2') + p(r'\(c^2\) tar ut varandra när avstånden sätts lika:')),
              rub('Utveckla', 'Utveckla kvadraterna'),
              ('<p>Kontroll: MB = √(36 + 4) = √40.</p>', r'<p>Kontroll: \(MB=\sqrt{36+4}=\sqrt{40}\).</p>'),
              ledtrad=r'Kalla medelpunkten \((0,c)\). Den ligger lika långt från \(A\) och \(B\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
