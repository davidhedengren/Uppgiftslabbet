r"""Kvalitetslyft fas 5, Ma2c: losningsformel_andragrad, sista delen 2.1870–2.1901 (32 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-09 hade långa rubriker där normalform, p och q och hela pq-formeln stod i samma mening, och
två lösningar räknades ut i samma rad med ⇒. Flera facit hade aligned-block och allmänna rubriker som ”Två lösningar”
och ”Räkna klart”. Nu avläses p och q i ett eget steg, pq-formeln står i rubriken för insättningen, insättningen
görs en rad i taget och de två fallen räknas var för sig. Tre ledtrådar skrev x och x² utan matematikläge.
Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-losningsformel-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'losningsformel_andragrad'
SIN = r'Sätt in i pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def nf(p_, q_, *body):
    return li(r'Normalform \(x^2+px+q=0\) med \(p=' + p_ + r'\) och \(q=' + q_ + r'\)', *body)


def sin(*r):
    return li(SIN, *rader(*r))


def fall(a, b, r1, r2):
    return li(r'Två fall: \(' + a + r'+' + b + r'\) och \(' + a + r'-' + b + r'\)', mt(r1), mt(r2))


def u_2_1870(g):
    return en([nf('3', '-10'),
               sin(r'x=-1{,}5\pm\sqrt{2{,}25+10}', r'x=-1{,}5\pm\sqrt{12{,}25}', r'x=-1{,}5\pm3{,}5'),
               fall(r'-1{,}5', r'3{,}5', r'x=-1{,}5+3{,}5=2', r'x=-1{,}5-3{,}5=-5')],
              r'\(x=2\) eller \(x=-5\)')


def u_2_1871(g):
    return en([nf('-9', '14', p(r'Minustecknet hör till \(p\), så \(-\frac{p}{2}=4{,}5\).')),
               sin(r'x=4{,}5\pm\sqrt{20{,}25-14}', r'x=4{,}5\pm\sqrt{6{,}25}', r'x=4{,}5\pm2{,}5'),
               fall(r'4{,}5', r'2{,}5', r'x=4{,}5+2{,}5=7', r'x=4{,}5-2{,}5=2')],
              r'\(x=7\) eller \(x=2\)')


def u_2_1872(g):
    return en([nf('10', '21'),
               sin(r'x=-5\pm\sqrt{25-21}', r'x=-5\pm\sqrt4=-5\pm2'),
               fall('-5', '2', r'x=-5+2=-3', r'x=-5-2=-7'),
               li(r'Kontroll med \(x=-3\)', mt(r'9-30+21=0'))],
              r'\(x=-3\) eller \(x=-7\)')


def u_2_1873(g):
    return en([nf('-2', '-24', p(r'\(q\) är negativt, så \(-q=+24\) under rottecknet.')),
               sin(r'x=1\pm\sqrt{1+24}', r'x=1\pm5'),
               fall('1', '5', r'x=1+5=6', r'x=1-5=-4')],
              r'\(x=6\) eller \(x=-4\)')


def u_2_1874(g):
    return en([li(r'Subtrahera \(5x\) och 6 från båda leden', mt(r'x^2-5x-6=0')),
               li(r'Jämför med \(x^2+px+q=0\) och läs av med tecken', mt(r'p=-5'), mt(r'q=-6'))],
              r'\(p=-5\) och \(q=-6\)')


def u_2_1875(g):
    return en([nf('-8', '12'),
               sin(r'x=-\frac{-8}{2}\pm\sqrt{\left(\frac{-8}{2}\right)^2-12}', r'x=4\pm\sqrt{16-12}'),
               li(r'Räkna vidare: \(\sqrt{16-12}=\sqrt4=2\)', p(r'Lösningarna är \(x=6\) och \(x=2\).'))],
              r'Rätt insättning är \(x=4\pm\sqrt{16-12}\).')


def u_2_1876(g):
    return en([nf('1', '-30', p(r'Termen \(x\) betyder \(1\cdot x\).')),
               sin(r'x=-0{,}5\pm\sqrt{0{,}25+30}', r'x=-0{,}5\pm\sqrt{30{,}25}', r'x=-0{,}5\pm5{,}5'),
               fall(r'-0{,}5', r'5{,}5', r'x=-0{,}5+5{,}5=5', r'x=-0{,}5-5{,}5=-6')],
              r'\(x=5\) eller \(x=-6\)')


def u_2_1877(g):
    return en([nf('-12', '35'),
               sin(r'x=6\pm\sqrt{36-35}', r'x=6\pm1'),
               fall('6', '1', r'x=6+1=7', r'x=6-1=5'),
               li(r'Kontroll med \(x=5\)', mt(r'25-60+35=0'))],
              r'\(x=7\) eller \(x=5\)')


def u_2_1878(g):
    return en([nf('14', '49'),
               sin(r'x=-7\pm\sqrt{49-49}', r'x=-7\pm0'),
               li('Under rottecknet står 0, så det finns bara en lösning', mt(r'x=-7'),
                  p(r'Vänsterledet är \((x+7)^2\), som bara är 0 när \(x=-7\).'))],
              r'\(x=-7\)')


def u_2_1879(g):
    return en([li(r'Kalla talet \(x\). Det andra talet är \(x+4\)', mt(r'x(x+4)=45'), mt(r'x^2+4x-45=0')),
               nf('4', '-45'),
               sin(r'x=-2\pm\sqrt{4+45}', r'x=-2\pm7'),
               fall('-2', '7', r'x=-2+7=5', r'x=-2-7=-9'),
               li('Båda talen fungerar', mt(r'5\cdot9=45'), mt(r'(-9)\cdot(-5)=45'))],
              r'Talet är 5 eller \(-9\).')


def u_2_1880(g):
    return en([li('Subtrahera 32 från båda leden så att högerledet blir 0', mt(r'x^2+4x-32=0')),
               nf('4', '-32'),
               sin(r'x=-2\pm\sqrt{4+32}', r'x=-2\pm6'),
               fall('-2', '6', r'x=-2+6=4', r'x=-2-6=-8')],
              r'\(x=4\) eller \(x=-8\)')


def u_2_1881(g):
    return en([nf('-6', '10'),
               sin(r'x=3\pm\sqrt{9-10}', r'x=3\pm\sqrt{-1}'),
               li(r'Talet under rottecknet är negativt', p(r'\(\sqrt{-1}\) är inte ett reellt tal, så ekvationen har '
                                                           'inga reella lösningar.'))],
              'Ekvationen har ingen reell lösning.')


def u_2_1882(g):
    return en([li(r'Dela alla termer med 2 så att \(x^2\) står ensamt', mt(r'x^2+x-12=0')),
               nf('1', '-12'),
               sin(r'x=-0{,}5\pm\sqrt{0{,}25+12}', r'x=-0{,}5\pm\sqrt{12{,}25}', r'x=-0{,}5\pm3{,}5'),
               fall(r'-0{,}5', r'3{,}5', r'x=-0{,}5+3{,}5=3', r'x=-0{,}5-3{,}5=-4')],
              r'\(x=3\) eller \(x=-4\)')


def u_2_1883(g):
    return en([li(r'Dela alla termer med 3 så att \(x^2\) står ensamt', mt(r'x^2-2x-15=0')),
               nf('-2', '-15'),
               sin(r'x=1\pm\sqrt{1+15}', r'x=1\pm4'),
               fall('1', '4', r'x=1+4=5', r'x=1-4=-3'),
               li(r'Kontroll med \(x=-3\) i \(3x^2-6x-45\)', mt(r'27+18-45=0'))],
              r'\(x=5\) eller \(x=-3\)',
              ledtrad=r'<p>Dela alla termer med koefficienten framför \(x^2\) först.</p>')


def u_2_1884(g):
    return en([li(r'Dela alla termer med 2 så att \(x^2\) står ensamt', mt(r'x^2-0{,}5x-1{,}5=0')),
               nf(r'-0{,}5', r'-1{,}5'),
               sin(r'x=0{,}25\pm\sqrt{0{,}0625+1{,}5}', r'x=0{,}25\pm\sqrt{1{,}5625}', r'x=0{,}25\pm1{,}25'),
               fall(r'0{,}25', r'1{,}25', r'x=0{,}25+1{,}25=1{,}5', r'x=0{,}25-1{,}25=-1')],
              r'\(x=1{,}5\) eller \(x=-1\)')


def u_2_1885(g):
    return en([li(r'Dela alla termer med 4 så att \(x^2\) står ensamt', mt(r'x^2-2x+0{,}75=0')),
               nf('-2', r'0{,}75'),
               sin(r'x=1\pm\sqrt{1-0{,}75}', r'x=1\pm\sqrt{0{,}25}', r'x=1\pm0{,}5'),
               fall('1', r'0{,}5', r'x=1+0{,}5=1{,}5', r'x=1-0{,}5=0{,}5')],
              r'\(x=1{,}5\) eller \(x=0{,}5\)')


def u_2_1886(g):
    return en([nf('-6', '7'),
               sin(r'x=3\pm\sqrt{9-7}', r'x=3\pm\sqrt2'),
               li(r'\(\sqrt2\) går inte att förenkla, så roten står kvar', mt(r'x=3+\sqrt2'), mt(r'x=3-\sqrt2'))],
              r'\(x=3+\sqrt2\) eller \(x=3-\sqrt2\)')


def u_2_1887(g):
    return en([nf('2', '-4'),
               sin(r'x=-1\pm\sqrt{1+4}', r'x=-1\pm\sqrt5'),
               li(r'5 är ingen kvadrat, så svaret skrivs med \(\sqrt5\)', mt(r'x=-1+\sqrt5'), mt(r'x=-1-\sqrt5'))],
              r'\(x=-1+\sqrt5\) eller \(x=-1-\sqrt5\)')


def u_2_1888(g):
    return en([li(r'Multiplicera in \(x\) och subtrahera 28', mt(r'x^2-3x=28'), mt(r'x^2-3x-28=0')),
               nf('-3', '-28'),
               sin(r'x=1{,}5\pm\sqrt{2{,}25+28}', r'x=1{,}5\pm\sqrt{30{,}25}', r'x=1{,}5\pm5{,}5'),
               fall(r'1{,}5', r'5{,}5', r'x=1{,}5+5{,}5=7', r'x=1{,}5-5{,}5=-4'),
               li(r'Kontroll i \(x(x-3)=28\)', mt(r'7\cdot4=28'), mt(r'(-4)\cdot(-7)=28'))],
              r'\(x=7\) eller \(x=-4\)',
              ledtrad=r'<p>Multiplicera in \(x\) och se till att högerledet blir 0.</p>')


def u_2_1889(g):
    return en([li(r'Subtrahera \(10x\) från båda leden och ordna termerna', mt(r'x^2-10x+9=0')),
               nf('-10', '9'),
               sin(r'x=5\pm\sqrt{25-9}', r'x=5\pm4'),
               fall('5', '4', r'x=5+4=9', r'x=5-4=1')],
              r'\(x=9\) eller \(x=1\)')


def u_2_1890(g):
    return en([nf('5', '2'),
               sin(r'x=-2{,}5\pm\sqrt{6{,}25-2}', r'x=-2{,}5\pm\sqrt{4{,}25}'),
               li(r'Räkna ut roten med räknare: \(\sqrt{4{,}25}\approx2{,}062\)',
                  mt(r'x\approx-2{,}5+2{,}062\approx-0{,}44'), mt(r'x\approx-2{,}5-2{,}062\approx-4{,}56'))],
              r'\(x\approx-0{,}44\) eller \(x\approx-4{,}56\)')


def u_2_1891(g):
    return en([li(r'Kalla den gamla sidan \(x\) m. Nya sidor: \(x+2\) och \(x+3\)', p('Rektangelns area är längd gånger bredd:'),
                  mt(r'(x+2)(x+3)=56')),
               li('Multiplicera ut och subtrahera 56', mt(r'x^2+5x+6=56'), mt(r'x^2+5x-50=0')),
               nf('5', '-50'),
               sin(r'x=-2{,}5\pm\sqrt{6{,}25+50}', r'x=-2{,}5\pm7{,}5'),
               li(r'Två fall: \(x=5\) och \(x=-10\)', p('En sida kan inte vara negativ, så den gamla sidan var 5 m.'),
                  mt(r'7\cdot8=56'))],
              'Sidan var 5 m.',
              ledtrad=r'<p>Kalla den gamla sidan \(x\). Vilka är den nya rektangelns sidor?</p>')


def u_2_1892(g):
    return en([li(r'Kvadreringsregeln: \((x+2)^2=x^2+4x+4\)', mt(r'x^2+4x+4=2x+11')),
               li(r'Samla allt i vänsterledet', mt(r'x^2+2x-7=0')),
               nf('2', '-7'),
               sin(r'x=-1\pm\sqrt{1+7}', r'x=-1\pm\sqrt8'),
               li(r'Förenkla roten: \(\sqrt8=\sqrt{4\cdot2}=2\sqrt2\)', mt(r'x=-1+2\sqrt2'), mt(r'x=-1-2\sqrt2'))],
              r'\(x=-1+2\sqrt2\) eller \(x=-1-2\sqrt2\)')


def u_2_1893(g):
    return en([nf('k', '9'),
               sin(r'x=-\frac{k}{2}\pm\sqrt{\left(\frac{k}{2}\right)^2-9}'),
               li('En enda lösning när talet under rottecknet är 0', mt(r'\left(\frac{k}{2}\right)^2-9=0'),
                  mt(r'\frac{k^2}{4}=9'), mt(r'k^2=36')),
               li(r'Både \(6\) och \(-6\) har kvadraten 36', mt(r'k=-6'), mt(r'k=6'))],
              r'\(k=-6\) eller \(k=6\)')


def u_2_1894(g):
    return en([li(r'I pq-formeln ligger \(-\frac{p}{2}\) mitt emellan lösningarna', mt(r'-\frac{p}{2}=\frac{4+(-6)}{2}'),
                  mt(r'-\frac{p}{2}=-1'), mt(r'p=2')),
               li(r'Sätt in \(x=4\) och \(p=2\) i ekvationen', mt(r'16+8+q=0'), mt(r'q=-24')),
               li(r'Kontroll med \(x=-6\)', mt(r'36-12-24=0'))],
              r'\(p=2\) och \(q=-24\)')


def u_2_1895(g):
    return en([li(r'Sätt \(h(t)=18{,}75\)', mt(r'20t-5t^2=18{,}75'), mt(r'-5t^2+20t-18{,}75=0')),
               li(r'Dela med \(-5\) så att \(t^2\) står ensamt', mt(r't^2-4t+3{,}75=0')),
               li(r'Normalform med \(p=-4\) och \(q=3{,}75\). Sätt in i pq-formeln',
                  mt(r't=2\pm\sqrt{4-3{,}75}'), mt(r't=2\pm0{,}5')),
               li(r'Båda tiderna är positiva: \(t=1{,}5\) och \(t=2{,}5\)',
                  p('Bollen är på höjden 18,75 m på väg upp efter 1,5 s och på väg ned efter 2,5 s.'))],
              'Efter 1,5 s och efter 2,5 s.')


def u_2_1896(g):
    return en([li(r'Multiplicera ihop parenteserna \((x+1)(x-5)\)', mt(r'x^2-5x+x-5=x-9'), mt(r'x^2-4x-5=x-9')),
               li(r'Subtrahera \(x\) och addera 9 i båda leden', mt(r'x^2-5x+4=0')),
               nf('-5', '4'),
               sin(r'x=2{,}5\pm\sqrt{6{,}25-4}', r'x=2{,}5\pm1{,}5'),
               fall(r'2{,}5', r'1{,}5', r'x=2{,}5+1{,}5=4', r'x=2{,}5-1{,}5=1')],
              r'\(x=4\) eller \(x=1\)')


def u_2_1897(g):
    return en([li(r'Kalla talet \(x\)', mt(r'x+x^2=3'), mt(r'x^2+x-3=0')),
               nf('1', '-3'),
               sin(r'x=-\frac{1}{2}\pm\sqrt{\frac{1}{4}+3}', r'x=-\frac{1}{2}\pm\sqrt{\frac{13}{4}}'),
               li(r'Förenkla roten: \(\sqrt{\frac{13}{4}}=\frac{\sqrt{13}}{2}\)', mt(r'x=\frac{-1+\sqrt{13}}{2}'),
                  mt(r'x=\frac{-1-\sqrt{13}}{2}'))],
              r'Talet är \(\frac{-1+\sqrt{13}}{2}\) eller \(\frac{-1-\sqrt{13}}{2}\).')


def u_2_1898(g):
    return en([li(r'Sidorna mot väggen är \(x\), sidan längs väggen \(26-2x\)', p('Rektangelns area är längd gånger bredd:'),
                  mt(r'x(26-2x)=60'), mt(r'26x-2x^2=60')),
               li(r'Dela med \(-2\) och ordna termerna', mt(r'x^2-13x+30=0')),
               nf('-13', '30'),
               sin(r'x=6{,}5\pm\sqrt{42{,}25-30}', r'x=6{,}5\pm3{,}5'),
               li(r'Två fall: \(x=10\) och \(x=3\)', p(r'\(x=10\) ger sidan \(26-20=6\) m längs väggen.'),
                  p(r'\(x=3\) ger sidan \(26-6=20\) m längs väggen.'), mt(r'10\cdot6=3\cdot20=60'))],
              'Sidorna vinkelrätt mot väggen kan vara 10 m eller 3 m.',
              ledtrad=r'<p>Uttryck sidan längs väggen med \(x\). Teckna sedan arean.</p>')


def u_2_1899(g):
    return en([nf('-2a', r'a^2-9', p(r'Konstanten \(a\) behandlas som ett tal.')),
               sin(r'x=a\pm\sqrt{a^2-\left(a^2-9\right)}'),
               li(r'\(a^2\) tar ut varandra under rottecknet', mt(r'x=a\pm\sqrt9'), mt(r'x=a\pm3'))],
              r'\(x=a+3\) eller \(x=a-3\)')


def u_2_1900(g):
    return en([li(r'Heltalslösningar \(a\) och \(b\) ger \(x^2+px+6=(x-a)(x-b)\)',
                  mt(r'(x-a)(x-b)'), mt(r'=x^2-(a+b)x+ab'), p(r'Då är \(ab=6\) och \(p=-(a+b)\).')),
               li('Heltalspar med produkten 6', p(r'\(1\cdot6\) ger \(p=-7\), och \(2\cdot3\) ger \(p=-5\).'),
                  p(r'\((-1)(-6)\) ger \(p=7\), och \((-2)(-3)\) ger \(p=5\).')),
               li(r'Kontroll med pq-formeln för \(p=-5\)', mt(r'x=2{,}5\pm\sqrt{6{,}25-6}'), mt(r'x=2{,}5\pm0{,}5'),
                  p(r'Lösningarna 3 och 2 är heltal.')),
               li(r'Andra heltal \(p\) ger inte heltalslösningar', p(r'Till exempel ger \(p=-6\) lösningarna \(x=3\pm\sqrt3\).'))],
              r'\(p=-7\), \(p=-5\), \(p=5\) eller \(p=7\)')


def u_2_1901(g):
    return en([li(r'Sätt \(u=x^2+x\)', mt(r'u^2-8u+12=0')),
               li(r'Lös för \(u\) med pq-formeln, \(p=-8\) och \(q=12\)', mt(r'u=4\pm\sqrt{16-12}'), mt(r'u=4\pm2'),
                  p(r'Det ger \(u=6\) eller \(u=2\).')),
               li(r'Fallet \(u=6\): \(x^2+x-6=0\)', mt(r'x=-0{,}5\pm\sqrt{0{,}25+6}'), mt(r'x=-0{,}5\pm2{,}5'),
                  p(r'Det ger \(x=2\) eller \(x=-3\).')),
               li(r'Fallet \(u=2\): \(x^2+x-2=0\)', mt(r'x=-0{,}5\pm\sqrt{0{,}25+2}'), mt(r'x=-0{,}5\pm1{,}5'),
                  p(r'Det ger \(x=1\) eller \(x=-2\).'))],
              r'\(x=-3\), \(x=-2\), \(x=1\) eller \(x=2\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
