r"""Kvalitetslyft fas 5, Ma2c: exponentialekvationer, sista delen 2.699–2.715, 6.05 och 2.1238–2.1249 (18 uppgifter, 2026-12-22).

2.699–2.715 och 6.05 skrivs om:
- Facit var stycken med ”ungefär”, ⇒ och decimaltal utanför matematikläge. ”Eleven” stod i 2.712.
- 2.713 b löser \(u^2+4u-48=0\) med pq-formeln. Ledtrådarna i 2.713 har \(u=2^t\) i matematikläge.
- 2.705 visar hur \(0{,}72^t\) bryts ut ur summan av de två doserna.

Påfyllnaden 2.1238–2.1249 från 2026-12-07 hade redan goda facit med figurer. Den rättas bara riktat:
- aligned-, ⇒- och quad-rader delas upp till en räkning per rad
- den allmänna rubriken ”Kontroll” blir ”Pröva …” med det värde som prövas

Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialekvationer-d-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialekvationer'
DIV = '<div class="facit-matte">'
SPLIT = r'\]</div>' + DIV + r'\['


def rad_for_rad(s):
    """Dela aligned-block, ⇒ och quad mellan likheter till en räkning per facit-matte-rad."""
    def al(m):
        rader = [r.lstrip('&') for r in m.group(1).split(r'\\')]
        return ''.join(DIV + r'\[' + r + r'\]</div>' for r in rader)
    s = re.sub(re.escape(DIV) + r'\\\[\\begin\{aligned\}(.*?)\\end\{aligned\}\\\]</div>', al, s)
    for mellan in (r'\quad\Rightarrow\quad', r'\quad\text{och}\quad'):
        s = s.replace(mellan, SPLIT)
    return s


def rattning(g, rubriker=(), byt=()):
    s = g['s']
    for gammal, ny in byt:
        assert s.count(gammal) == 1, (g['id'], gammal)
        s = s.replace(gammal, ny)
    s = rad_for_rad(s)
    for gammal, ny in rubriker:
        a = f'<p class="facit-rubrik">{gammal}</p>'
        assert s.count(a) == 1, (g['id'], gammal)
        s = s.replace(a, f'<p class="facit-rubrik">{ny}</p>')
    assert not re.search(r'aligned|\\quad|\\Rightarrow|facit-rubrik">Kontroll<', s), g['id']
    return dict(s=s)


def u_2_699(g):
    return enkel(
        [li('Dela båda leden med 7', mt(r'1{,}3^x=\frac{20}{7}')),
         li(r'Logaritmera: \(\lg1{,}3^x=x\lg1{,}3\)', mt(r'x=\frac{\lg(20/7)}{\lg1{,}3}'), mt(r'x\approx4{,}0014')),
         li('Samma lösning i GeoGebra', p(r'Skriv <code>NLös(7*1.3^x=20)</code> i CAS-fönstret.'))],
        r'\(x\approx4{,}00\).')


def u_2_702(g):
    return enkel(
        [li(r'Sätt \(N(t)=500\) och dela med 80', mt(r'80\cdot1{,}25^t=500'), mt(r'1{,}25^t=6{,}25')),
         li(r'Logaritmera: \(\lg1{,}25^t=t\lg1{,}25\)', mt(r't\lg1{,}25=\lg6{,}25'),
            mt(r't=\frac{\lg6{,}25}{\lg1{,}25}'), mt(r't\approx8{,}2')),
         li(r'Rimligt: \(1{,}25^8\approx5{,}96\) och \(1{,}25^9\approx7{,}45\)',
            p(r'Värdet 6,25 ligger mellan, nära 8.'))],
        'Efter cirka 8,2 år.')


def u_2_705(g):
    return enkel(
        [li(r'Förändringsfaktorn per timme: \(18a^2=9{,}33\)', mt(r'a^2=\frac{9{,}33}{18}'), mt(r'a\approx0{,}72')),
         li(r'Före och direkt efter den andra dosen (\(t=4\))', mt(r'18\cdot0{,}72^4\approx4{,}8'),
            mt(r'4{,}8+12=16{,}8'), p('Koncentrationen är under 8 mg/L före dosen och över 8 mg/L efter den.')),
         li(r'Båda dosernas bidrag för \(t\ge4\)', mt(r'C(t)=18\cdot0{,}72^t+12\cdot0{,}72^{t-4}')),
         li(r'Bryt ut \(0{,}72^t\): \(0{,}72^{t-4}=\frac{0{,}72^t}{0{,}72^4}\)',
            mt(r'C(t)=0{,}72^t\left(18+\frac{12}{0{,}72^4}\right)'), mt(r'\approx62{,}65\cdot0{,}72^t')),
         li(r'Sätt \(C(t)=8\) och logaritmera', mt(r'0{,}72^t=\frac{8}{62{,}65}'),
            mt(r't=\frac{\lg(8/62{,}65)}{\lg0{,}72}'), mt(r't\approx6{,}27'))],
        'Cirka 6,27 timmar efter den första dosen.')


def u_2_712(g):
    a = [li(r'Längdfaktorn 0,9 i båda riktningarna: areafaktorn \(0{,}9^2\)', mt(r'0{,}9^2=0{,}81')),
         li(r'Högst halva arean: \(0{,}81^n\le0{,}5\)', mt(r'n\lg0{,}81\le\lg0{,}5'),
            p(r'\(\lg0{,}81\) är negativt, så olikhetstecknet vänds när vi delar med det.'),
            mt(r'n\ge\frac{\lg0{,}5}{\lg0{,}81}'), mt(r'n\ge3{,}29')),
         li(r'Pröva \(n=3\) och \(n=4\)', mt(r'0{,}81^3\approx0{,}531'), mt(r'0{,}81^4\approx0{,}430'),
            p('Tre körningar lämnar 53 % av arean, fyra lämnar 43 %.'))]
    b = [li(r'Med areafaktorn 0,9 i stället: \(0{,}9^n\le0{,}5\)', mt(r'n\ge\frac{\lg0{,}5}{\lg0{,}9}'),
            mt(r'n\ge6{,}58'), p('Det ger 7 körningar.')),
         li(r'Areafaktorn är \(0{,}81\), inte \(0{,}9\)',
            p(r'När både bredd och höjd minskar med 10 % minskar arean med 19 %. Med faktorn \(0{,}9\) minskar '
              'arean för långsamt, och därför blir antalet körningar för stort.'))]
    return delf(g, (a, '4 körningar.'), (b, '7 körningar. Arean minskar med 19 % per körning, inte 10 %.'))


def u_2_713(g):
    a = [li(r'Lika många: \(200\cdot2^t=50\cdot4^t\)', p(r'Sätt \(u=2^t\). Då är \(4^t=(2^t)^2=u^2\).'),
            mt(r'200u=50u^2'), mt(r'4u=u^2')),
         li(r'\(u=2^t\) är positivt, så vi får dela med \(u\)', mt(r'u=4'), mt(r'2^t=2^2'), mt(r't=2'),
            p('Båda modellerna ger då 800 registreringar.'))]
    b = [li(r'Summan med \(u=2^t\): \(200u+50u^2=2400\)', mt(r'50u^2+200u-2400=0'), mt(r'u^2+4u-48=0')),
         li(r'pq-formeln med \(p=4\) och \(q=-48\)', mt(r'u=-2\pm\sqrt{4+48}'), mt(r'=-2\pm2\sqrt{13}'),
            p(r'Bara \(u=-2+2\sqrt{13}\approx5{,}21\) är positivt.')),
         li(r'Tillbaka till \(t\): \(2^t\approx5{,}21\)', mt(r't=\frac{\lg5{,}21}{\lg2}'), mt(r't\approx2{,}38')),
         li(r'Jämför: \(\frac{B}{A}=\frac{50u^2}{200u}=\frac{u}{4}\)',
            p(r'\(u\approx5{,}21\gt4\), så kvoten är större än 1 och B har flest. Tiden ligger inom \(0\le t\le4\).'))]
    return delf(g, (a, 'Efter 2 veckor.', r'Skriv \(4^t\) som \((2^t)^2\). Kom ihåg att en exponentialfunktion alltid '
                    'är positiv.'),
                (b, 'Efter cirka 2,38 veckor. Då har kampanj B flest registreringar.',
                 r'Inför \(u=2^t\), så blir summans ekvation en andragradsekvation. Välj den positiva lösningen och '
                 'jämför med tidpunkten då A och B är lika.'))


def u_2_715(g):
    a = [li(r'Faktorn för en tvåmånadersperiod: \(1{,}2\cdot0{,}8\)', mt(r'1{,}2\cdot0{,}8=0{,}96')),
         li(r'Högst hälften: \(0{,}96^n\le0{,}5\)', mt(r'n\ge\frac{\lg0{,}5}{\lg0{,}96}'), mt(r'n\ge16{,}98')),
         li(r'Pröva \(n=16\) och \(n=17\)', mt(r'0{,}96^{16}\approx0{,}520'), mt(r'0{,}96^{17}\approx0{,}4996'),
            p(r'17 perioder är \(17\cdot2=34\) månader.'))]
    b = [li(r'Faktorerna ska ge produkten 1: \((1+p)\cdot0{,}8=1\)', mt(r'1+p=\frac{1}{0{,}8}'), mt(r'1+p=1{,}25'),
            mt(r'p=0{,}25')),
         li(r'Varför \(1{,}2\cdot0{,}8\) inte blir 1',
            p(r'Minskningen räknas på det förhöjda antalet. \(1{,}2\cdot0{,}8=0{,}96\), så det fattas 4 %.'))]
    return delf(g, (a, 'Efter 17 perioder, det vill säga 34 månader.'),
                (b, '25 %. Minskningen räknas på det förhöjda antalet.'))


def u_6_05(g):
    return enkel(
        [li(r'Halva startvärdet: \(\frac{18\,000}{2}=9\,000\)', mt(r'18\,000\cdot0{,}92^t=9\,000'), mt(r'0{,}92^t=0{,}5')),
         li(r'Logaritmera: \(t\lg0{,}92=\lg0{,}5\)', mt(r't=\frac{\lg0{,}5}{\lg0{,}92}'), mt(r't\approx8{,}31'),
            p(r'I GeoGebra ger <code>NLös(0.92^t=0.5)</code> samma värde.'))],
        'Cirka 8,31 år.')


def u_2_1238(g):
    return rattning(g, [('Kontroll', r'Pröva \(x=4\)')])


def u_2_1239(g):
    return rattning(g, [('Kontroll', r'Pröva \(x=2\) i ekvationen')])


def u_2_1240(g):
    return rattning(g)


def u_2_1242(g):
    return rattning(g, [('Kontroll', r'Pröva \(x=3\) i båda leden')])


def u_2_1243(g):
    return rattning(g, [('Kontroll', r'Pröva \(x=\frac{1}{2}\)')])


def u_2_1244(g):
    return rattning(g)


def u_2_1245(g):
    return rattning(g)


def u_2_1246(g):
    return rattning(g)


def u_2_1247(g):
    return rattning(g)


def u_2_1248(g):
    return rattning(g, [('Kontroll', r'Pröva \(x=1\) i båda leden')])


def u_2_1249(g):
    return rattning(g, [('Kontroll', r'Pröva \(f(5)\)')],
                    byt=[(r'&a=2\quad(a\gt 0)\end{aligned}\]</div>',
                          r'&a=2\end{aligned}\]</div><p>En förändringsfaktor är positiv, så \(a=-2\) duger inte.</p>')])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
