r"""Exakta dubbletter skrivs om (2026-12-15, agent/DUBBLETTER_2026-12-15.md).

Användaren: ”kan vi fixa till de identiska uppgifterna och maskinskrivna mallarna?”. 13 uppgifter hade samma
uppgiftstext som en annan uppgift i samma bank, oftast också samma svar. Kopian (den senare i paret) får nya tal
eller ett nytt sammanhang i samma område, familj och nivå, och ett nytt facit enligt FACITMALL. Id, område,
familj, nivå, poäng och flaggor är oförändrade. Originalet i paret rörs inte.

  python tools/dubbletter-2026-12-15.py          (torrkörning)
  python tools/dubbletter-2026-12-15.py --skriv
"""
import copy
import json
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / 'tools'))
import bankobjekt as BO  # noqa: E402


def li(rubrik, *delar):
    return f'<li><p class="facit-rubrik">{rubrik}</p>{"".join(delar)}</li>'


def mt(x):
    return f'<div class="facit-matte">\\[{x}\\]</div>'


def p(x):
    return f'<p>{x}</p>'


def facit(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


PQ = r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'

# ---------------------------------------------------------------- kontrollräkningar
v, b = 80, 70
assert v + b == 150 and 120 * v + 80 * b == 15200
x, y, z = 2, -1, 3
assert (x + y + z, x - y + 2 * z, 3 * x + y - z) == (4, 9, 2)
assert (2 * x + 3 * z, 4 * x + z) == (13, 11)
x, y, z = 18, 16, 13
assert (x + y + z, 2 * x + y, x + 2 * z) == (47, 52, 44)
t_kanin = math.log10(6.25) / math.log10(1.25)
assert abs(80 * 1.25 ** t_kanin - 500) < 1e-9 and abs(t_kanin - 8.21) < 0.01
for r in (7, -1):
    assert 2 * (r - 3) ** 2 == 32
assert math.sqrt(9 + 7) == 9 - 5 and math.sqrt(2 + 7) != 2 - 5 and 2 * 2 - 11 * 2 + 18 == 0
for r in (1.5, -2):
    assert 2 * r * r + r - 6 == 0
rot45 = 45 ** (1 / 3)
assert abs(2 * rot45 ** 3 - 90) < 1e-9
w = 2 * math.pi * 196
vmax, amax = 1.50e-3 * w, 1.50e-3 * w * w
assert abs(vmax - 1.847) < 1e-3 and abs(amax - 2274.9) < 0.5

NYA = {}

# ---------------------------------------------------------------- Ma2
NYA[('ma2', '1.312')] = dict(
    t=r'<p>På en bio säljs 150 biljetter till en föreställning. En vuxenbiljett kostar 120 kr och en barnbiljett '
      r'80 kr. Biljetterna ger sammanlagt 15 200 kr.</p><p>Hur många vuxenbiljetter och hur många barnbiljetter '
      r'säljs?</p>',
    s=facit([
        li('Inför beteckningar', p(r'Låt \(v\) vara antalet vuxenbiljetter och \(b\) antalet barnbiljetter.')),
        li('En ekvation för antalet biljetter och en för intäkten',
           mt(r'\begin{cases}v+b=150\\120v+80b=15\,200\end{cases}')),
        li(r'Lös ut \(v\) ur den första ekvationen och sätt in i den andra',
           mt(r'\begin{aligned}v&=150-b\\120(150-b)+80b&=15\,200\\18\,000-40b&=15\,200\\-40b&=-2\,800\\b&=70\end{aligned}')),
        li(r'Beräkna \(v\)', mt(r'v=150-70=80')),
        li('Kontrollera intäkten', mt(r'120\cdot80+80\cdot70=9\,600+5\,600=15\,200')),
    ], '80 vuxenbiljetter och 70 barnbiljetter.'),
    ledtrad=r'<p>Låt \(v\) och \(b\) vara antalen biljetter. Skriv en ekvation för antalet biljetter och en för '
            r'intäkten.</p>',
    rättSvar=[80, 70], svarEtiketter=['Vuxenbiljetter', 'Barnbiljetter'])

NYA[('ma2', '1.293')] = dict(
    t=r'<p>Lös ekvationssystemet.</p><p>\[\begin{cases}x+y+z=4\\x-y+2z=9\\3x+y-z=2\end{cases}\]</p>',
    s=facit([
        li(r'Addera den första och den andra ekvationen, så försvinner \(y\)',
           mt(r'(x+y+z)+(x-y+2z)=4+9\quad\Rightarrow\quad 2x+3z=13')),
        li(r'Addera den andra och den tredje ekvationen, så försvinner \(y\) igen',
           mt(r'(x-y+2z)+(3x+y-z)=9+2\quad\Rightarrow\quad 4x+z=11')),
        li(r'Lös systemet med två obekanta: \(z=11-4x\) insatt',
           mt(r'\begin{aligned}2x+3(11-4x)&=13\\2x+33-12x&=13\\-10x&=-20\\x&=2\end{aligned}'),
           mt(r'z=11-4\cdot2=3')),
        li('Sätt in i den första ekvationen', mt(r'2+y+3=4\quad\Rightarrow\quad y=-1')),
    ], r'\((x,y,z)=(2,-1,3)\)'),
    ledtrad=r'<p>Variabeln \(y\) har koefficienterna \(1\), \(-1\) och \(1\). Vilka ekvationer kan du addera för att '
            r'bli av med den?</p>',
    rättSvar=['2', '-1', '3'])

NYA[('ma2', '1.294')] = dict(
    t=r'<p>I en kiosk kostar en glass \(x\) kr, en läsk \(y\) kr och en godispåse \(z\) kr.</p><p>En glass, en läsk '
      r'och en godispåse kostar tillsammans 47 kr. Två glassar och en läsk kostar 52 kr. En glass och två '
      r'godispåsar kostar 44 kr.</p><p>Bestäm priserna.</p>',
    s=facit([
        li('En ekvation för varje köp', mt(r'\begin{cases}x+y+z=47\\2x+y=52\\x+2z=44\end{cases}')),
        li(r'Den andra och den tredje ekvationen ger \(y\) och \(z\) uttryckt i \(x\)',
           mt(r'y=52-2x,\qquad z=\frac{44-x}{2}')),
        li('Sätt in i den första ekvationen och multiplicera båda leden med 2',
           mt(r'\begin{aligned}x+(52-2x)+\frac{44-x}{2}&=47\\2x+104-4x+44-x&=94\\-3x&=-54\\x&=18\end{aligned}')),
        li(r'Beräkna \(y\) och \(z\)', mt(r'y=52-2\cdot18=16,\qquad z=\frac{44-18}{2}=13')),
    ], 'Glass 18 kr, läsk 16 kr och godispåse 13 kr.'),
    ledtrad='<p>Skriv en ekvation för varje köp. Två av ekvationerna har bara två variabler, så börja med att lösa ut '
            'en variabel ur var och en av dem.</p>',
    rättSvar=['18', '16', '13'])

NYA[('ma2', '6.01')] = dict(
    t=r'<p>Lös ekvationen \(x^2=169\).</p>',
    s=('<div class="facit-v2"><p class="facit-rubrik"><strong>Både ett positivt och ett negativt tal kan ge samma '
       'kvadrat.</strong></p><div class="facit-matte">\\[13^2=169\\quad\\text{och}\\quad(-13)^2=169\\]</div>'
       '<p class="facit-svar"><strong>Svar:</strong> \\(x=-13\\) eller \\(x=13\\).</p></div>'),
    ledtrad=r'<p>Dra roten ur båda leden. \(x^2=169\) har en positiv och en negativ lösning.</p>',
    rättSvar=[-13, 13])

NYA[('ma2', '2.603')] = dict(
    t=r'<p>Bestäm \(x\) om \(\lg x=4\).</p>',
    s=facit([li(r'Tiologaritmen: \(\lg a=b\) betyder \(10^b=a\)',
                mt(r'\lg x=4\quad\Rightarrow\quad x=10^4=10\,000'))], r'\(x=10\,000\)'),
    rättSvar=10000)

NYA[('ma2', '2.702')] = dict(
    t=r'<p>Antalet kaniner på en ö beskrivs av modellen \(N(t)=80\cdot1{,}25^t\), där \(t\) är tiden i år.</p>'
      r'<p>Efter hur många år passerar antalet kaniner 500?</p>',
    s=facit([
        li('Sätt modellen lika med 500', mt(r'80\cdot1{,}25^t=500')),
        li('Dela båda leden med 80', mt(r'1{,}25^t=6{,}25')),
        li(r'Logaritmera båda leden: \(\lg a^t=t\cdot\lg a\)', mt(r't\cdot\lg1{,}25=\lg6{,}25')),
        li(r'Lös ut \(t\)', mt(r't=\frac{\lg6{,}25}{\lg1{,}25}\approx8{,}2')),
    ], 'Efter ungefär 8,2 år.'),
    ledtrad=r'<p>Sätt \(80\cdot1{,}25^t=500\). Dela först med 80 och logaritmera sedan båda leden.</p>',
    rättSvar=8.21, svarEnhet='år')

NYA[('ma2', '2.695')] = dict(
    t=r'<p>Lös ekvationen \(2(x-3)^2=32\).</p>',
    s=facit([
        li('Dela båda leden med 2', mt(r'(x-3)^2=16')),
        li('Två tal har kvadraten 16: 4 och −4', mt(r'x-3=4\quad\text{eller}\quad x-3=-4')),
        li('Lös båda ekvationerna', mt(r'x=7\quad\text{eller}\quad x=-1')),
    ], r'\(x=7\) eller \(x=-1\).'),
    ledtrad='<p>Dela med 2 först. Vilka två tal har kvadraten 16?</p>',
    rättSvar=[7, -1])

NYA[('ma2', '2.697')] = dict(
    t=r'<p>Lös ekvationen \(\sqrt{x+7}=x-5\).</p>',
    s=facit([
        li('Kvadratroten kräver ett icke-negativt högerled', mt(r'x-5\ge0\quad\Rightarrow\quad x\ge5')),
        li('Kvadrera båda leden och samla termer',
           p('Kvadrering kan ge extralösningar. De framräknade kandidaterna måste därför prövas.'),
           mt(r'\begin{aligned}x+7&=(x-5)^2\\x+7&=x^2-10x+25\\x^2-11x+18&=0\end{aligned}')),
        li(PQ, p(r'Jämför med \(x^2+px+q=0\). Här är \(p=-11\) och \(q=18\).')),
        li('Sätt in p och q',
           mt(r'\begin{aligned}x&=-\frac{-11}2\pm\sqrt{\left(\frac{-11}2\right)^2-18}\\&=5{,}5\pm\sqrt{30{,}25-18}\\&=5{,}5\pm\sqrt{12{,}25}\\&=5{,}5\pm3{,}5\end{aligned}')),
        li('Beräkna båda rötterna', mt(r'x_1=9,\qquad x_2=2')),
        li('Pröva i ursprungsekvationen',
           p(r'Kandidaten \(2\) uppfyller varken villkoret \(x\ge5\) eller ursprungsekvationen.'),
           mt(r'\begin{aligned}x=9:&\quad\sqrt{9+7}=4=9-5\\x=2:&\quad\sqrt{2+7}=3\ne-3\end{aligned}')),
    ], r'\(x=9\).'),
    rättSvar=9)

NYA[('ma2', '2.701')] = dict(
    t=r'<p>Lös \(2x^2+x-6=0\).</p>',
    s=facit([
        li(r'Dela båda leden med 2 så att koefficienten framför \(x^2\) blir 1', mt(r'x^2+0{,}5x-3=0')),
        li(PQ, p(r'Här är \(p=0{,}5\) och \(q=-3\).')),
        li('Sätt in p och q',
           mt(r'\begin{aligned}x&=-0{,}25\pm\sqrt{0{,}25^2-(-3)}\\&=-0{,}25\pm\sqrt{3{,}0625}\\&=-0{,}25\pm1{,}75\end{aligned}')),
        li('Beräkna båda rötterna', mt(r'x_1=1{,}5,\qquad x_2=-2')),
    ], r'\(x=1{,}5\) eller \(x=-2\).'),
    rättSvar=[1.5, -2])

NYA[('ma2', '2.1819')] = dict(
    t=r'<p>Lös ekvationen \(2x^3=90\).</p>',
    s=facit([
        li('Dela båda leden med 2 så att potensen står ensam', mt(r'x^3=45')),
        li(r'Udda exponent: \(x^n=a\) har en lösning, \(x=\sqrt[n]{a}\)', mt(r'x=\sqrt[3]{45}=45^{1/3}')),
        li('Beräkna med räknare', mt(r'x\approx3{,}56')),
    ], r'\(x\approx3{,}56\)'),
    ledtrad='<p>Dela först med 2. Exponenten är udda, så ekvationen har bara en lösning.</p>',
    rättSvar=rot45)

NYA[('ma2', '1.1468')] = dict(
    t=r'<p>Faktorisera \(25x^2-9\).</p>',
    s=facit([
        li(r'Skriv som en skillnad mellan två kvadrater: \(25x^2=(5x)^2\) och \(9=3^2\)',
           mt(r'25x^2-9=(5x)^2-3^2')),
        li(r'Konjugatregeln baklänges: \(a^2-b^2=(a+b)(a-b)\)', mt(r'(5x)^2-3^2=(5x+3)(5x-3)')),
    ], r'\((5x+3)(5x-3)\)'),
    ledtrad=r'<p>Vilket uttryck har kvadraten \(25x^2\)? Talet 9 är också en kvadrat.</p>',
    rättSvar='(5x-3)(5x+3)')

# ---------------------------------------------------------------- Ma1
NYA[('ma1', '1.1346')] = dict(
    t=r'<p>Lös ekvationen \(\frac{x}{7}=3\).</p>',
    s=facit([li('Multiplicera båda leden med nämnaren', mt(r'x=3\cdot7=21'))], r'\(x=21\)'),
    ledtrad='<p>Multiplicera båda leden med 7.</p>',
    rättSvar=21)

# ---------------------------------------------------------------- Fy2
INTRO = ('<p>Mitten av en gitarrsträng svänger harmoniskt med frekvensen 196 Hz. Avståndet mellan strängens '
         'vändlägen är 3,00 mm.</p>')
FA, FB = 'Bestäm strängens största fart.', 'Bestäm strängens största acceleration.'
def GIVET(sokt):
    return li('Givet och sökt', p(r'\(f=196\) Hz. Amplituden är halva avståndet mellan vändlägena: '
                                  r'\(A=1{,}50\) mm \(=1{,}50\cdot10^{-3}\) m. Sökt: ' + sokt + '.'))
SA = facit([
    GIVET(r'strängens största fart \(v_{\max}\)'),
    li(r'Vinkelfrekvensen: \(\omega=2\pi f\)', mt(r'\omega=2\pi\cdot196\approx1\,231{,}5\ \text{rad/s}')),
    li(r'Största fart: \(v_{\max}=A\omega\)', mt(r'v_{\max}=1{,}50\cdot10^{-3}\cdot1\,231{,}5\approx1{,}85\ \text{m/s}')),
], r'\(1{,}85\) m/s')
SB = facit([
    GIVET(r'strängens största acceleration \(a_{\max}\)'),
    li(r'Största acceleration: \(a_{\max}=A\omega^2\) med \(\omega=2\pi f\)',
       mt(r'a_{\max}=1{,}50\cdot10^{-3}\cdot(2\pi\cdot196)^2\approx2{,}27\cdot10^{3}\ \text{m/s}^2')),
], r'\(2{,}27\cdot10^{3}\) m/s²')


def huvudfacit(sa, sb):
    inre = lambda s: s[len('<div class="facit-v2 facit-stegvis">'):-len('</div>')]
    return f'<div class="facit-v2 facit-stegvis"><ol type="a"><li>{inre(sa)}</li><li>{inre(sb)}</li></ol></div>'


NYA[('fy2', '2.517')] = dict(
    t=INTRO + f'<ol type="a"><li>{FA}</li><li>{FB}</li></ol>',
    s=huvudfacit(SA, SB),
    spelIntro=INTRO,
    rättSvar=[vmax, amax], tolerans=[round(0.015 * vmax, 4), round(0.015 * amax, 1)],
    _delar={'a': dict(fraga=FA, t=INTRO + f'<p>{FA}</p>', s=SA,
                      ledtrad='<p>Amplituden är halva avståndet mellan vändlägena.</p>'),
            'b': dict(fraga=FB, t=INTRO + f'<p>{FB}</p>', s=SB,
                      ledtrad=r'<p>Använd \(a_{\max}=A\omega^2\) med \(\omega=2\pi f\).</p>')})

FIL = {'ma2': 'uppgifterma2.js', 'ma1': 'uppgifterma1.js', 'fy2': 'uppgifter2.js'}
ORIGINAL = {'1.312': '1.88', '1.293': '1.291', '1.294': '1.292', '6.01': '2.128', '2.603': '2.186',
            '2.702': '2.229', '2.695': '2.235', '2.697': '2.251', '2.701': '2.522', '2.1819': '2.1727',
            '1.1468': '1.1284', '1.1346': '1.1057', '2.517': '2.312'}
utan_svg = lambda h: re.sub(r'\s+', ' ', re.sub(r'<svg[\s\S]*?</svg>', '', h or '')).strip()


def ersatt(src, nya):
    """Byter objekttexten för varje id i nya i samma stil som originalet: kompakt (en rad, som i början av
    Ma2-banken) eller indraget med json.dumps(indent=2). Stilen kontrolleras genom att originalobjektet måste
    ge exakt sin egen text tillbaka."""
    dec, i, spann = json.JSONDecoder(), src.index('[') + 1, {}
    while True:
        while src[i] in ' \t\r\n,':
            i += 1
        if src[i] == ']':
            break
        obj, slut = dec.raw_decode(src, i)
        spann[str(obj['id'])] = (i, slut, obj)
        i = slut
    for id_ in sorted(nya, key=lambda k: -spann[k][0]):
        s0, e0, gammal = spann[id_]
        txt = src[s0:e0]
        if '\n' not in txt:
            dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
        else:
            rad = src[src.rindex('\n', 0, s0) + 1:s0]
            dump = lambda o, r=rad: json.dumps(o, ensure_ascii=False, indent=2).replace('\n', '\n' + r)
        assert dump(gammal) == txt, f'{id_}: okänd stil'
        src = src[:s0] + dump(nya[id_]) + src[e0:]
    return src


def main():
    skriv = '--skriv' in sys.argv
    for kod, fil in FIL.items():
        src, bank = BO.las(ROT / fil)
        Q = {u['id']: u for u in bank}
        nya = {}
        for (k, id_), andr in NYA.items():
            if k != kod:
                continue
            u = copy.deepcopy(Q[id_])
            orig = Q[ORIGINAL[id_]]
            if u['t'] != orig['t']:
                print(f'{kod} {id_}: redan omskriven')
                continue
            delar = andr.pop('_delar', {}) if '_delar' in andr else {}
            for f_, v_ in andr.items():
                assert f_ in u or f_ in ('svarEnhet',), (id_, f_)
                u[f_] = v_
            for d in u.get('spelDelar') or []:
                for f_, v_ in delar.get(d.get('etikett'), {}).items():
                    assert f_ in d, (id_, d.get('etikett'), f_)
                    d[f_] = v_
            assert not re.search(r'<p>\s*</p>', json.dumps(u, ensure_ascii=False))
            nya[id_] = u
        # Ingen ny uppgiftstext får finnas någon annanstans i banken.
        texter = {utan_svg(u['t']): u['id'] for u in bank if u['id'] not in nya}
        for id_, u in nya.items():
            assert utan_svg(u['t']) not in texter, (id_, texter.get(utan_svg(u['t'])))
        if nya:
            ny_src = ersatt(src, nya)
            print(f'{fil}: {len(nya)} omskrivna: {" ".join(nya)}')
            if skriv:
                BO.skriv(ROT / fil, ny_src)
    if not skriv:
        print('(torrkörning, lägg till --skriv)')


if __name__ == '__main__':
    main()
