r"""Kvalitetslyft fas 5, Ma2c: losningsformel_andragrad, andra delen 2.1012–2.1023 och 2.1217–2.1222 (18 uppgifter,
2026-12-22).

Sju facit (2.1013, 2.1015, 2.1016, 2.1020–2.1023) var formelrader utan rubriker, och 2.1012, 2.1014 och 2.1017 hade
bara ett steg eller ⇒. 2.1217, 2.1220 och 2.1222 hade gathered-block. Fem ledtrådar var samma rad, bara pq-formeln,
och 2.1014 skrev x² utan matematikläge. Nu följer facit samma gång som i första delen: p och q under pq-formelns
rubrik, insättning med uppgiftens egen −p/2 och de två fallen var för sig. Ledtrådarna är skrivna för varje uppgift.
Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-losningsformel-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'losningsformel_andragrad'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def pq(p_, q_):
    return li(PQR, p(r'Jämför med \(x^2+px+q=0\). Här är \(p=' + p_ + r'\) och \(q=' + q_ + r'\).'))


def ins(halv, *r):
    return li(r'Sätt in p och q: \(-\frac{p}{2}=' + halv + r'\)', *rader(*r))


def fall(a, b, r1, r2):
    return li(r'Två fall: \(' + a + r'+' + b + r'\) och \(' + a + r'-' + b + r'\)', mt(r1), mt(r2))


def bytt(t, gammal, ny):
    assert t.count(gammal) == 1, gammal
    return t.replace(gammal, ny)


def u_2_1012(g):
    return en(
        [li(r'Pq-formeln används på formen \(x^2+px+q=0\)', p(r'Skriv minustecknet som en del av koefficienten:'),
            mt(r'x^2+(-6)x+5=0')),
         li(r'Tecknet hör till talet: \(-6x\) ger \(p=-6\)', p(r'Konstanttermen är \(+5\), så \(q=5\).'))],
        r'\(p=-6\) och \(q=5\)')


def u_2_1013(g):
    return en(
        [pq('-8', '7'),
         li(r'Första termen: \(-\frac{p}{2}=-\frac{-8}{2}\)', mt(r'-\frac{p}{2}=4')),
         li(r'Under rottecknet: \(\left(\frac{p}{2}\right)^2-q=(-4)^2-7\)', mt(r'\left(\frac{p}{2}\right)^2-q=16-7=9'),
            p(r'Lösningarna blir alltså \(x=4\pm3\).'))],
        r'\(-\frac{p}{2}=4\) och \(\left(\frac{p}{2}\right)^2-q=9\)',
        ledtrad=r'<p>Läs av \(p\) och \(q\) med tecken. Halva \(p\) i kvadrat, minus \(q\), står under rottecknet.</p>')


def u_2_1014(g):
    return en(
        [li(r'Pq-formeln kräver att koefficienten framför \(x^2\) är 1', p(r'Här är koefficienten 2.')),
         li(r'Dela alla tre termerna med 2', mt(r'\frac{2x^2}{2}+\frac{8x}{2}-\frac{10}{2}=0'), mt(r'x^2+4x-5=0'))],
        r'\(x^2+4x-5=0\)',
        ledtrad=r'<p>Pq-formeln kräver att koefficienten framför \(x^2\) är 1.</p>')


def u_2_1015(g):
    return en(
        [pq('2', '-15'),
         ins('-1', r'x=-1\pm\sqrt{1+15}', r'x=-1\pm4'),
         fall('-1', '4', r'x=-1+4=3', r'x=-1-4=-5')],
        r'\(x=3\) eller \(x=-5\)',
        ledtrad=r'<p>Jämför med \(x^2+px+q=0\). Eftersom \(q\) är negativt blir talet under rottecknet större än '
                r'\(\left(\frac{p}{2}\right)^2\).</p>')


def u_2_1016(g):
    return en(
        [pq('-10', '16'),
         ins('5', r'x=5\pm\sqrt{25-16}', r'x=5\pm3'),
         fall('5', '3', r'x=5-3=2', r'x=5+3=8'),
         li(r'Kontroll med \(x=2\)', mt(r'4-20+16=0'))],
        r'\(x=2\) eller \(x=8\)',
        ledtrad=r'<p>Vilket tecken får \(-\frac{p}{2}\) när koefficienten framför \(x\) är negativ?</p>')


def u_2_1017(g):
    return en(
        [pq('6', '9'),
         ins('-3', r'x=-3\pm\sqrt{9-9}', r'x=-3\pm0'),
         li(r'Under rottecknet står 0, så plus och minus ger samma tal', mt(r'x=-3'),
            p(r'Kontroll: \(x^2+6x+9=(x+3)^2\), som bara är 0 när \(x=-3\).'))],
        r'\(x=-3\)')


def u_2_1018(g):
    return en(
        [li(r'Pq-formeln gav \(\sqrt{-4}\) under rottecknet', p('Talet under rottecknet är negativt.')),
         li('Inget reellt tal i kvadrat blir negativt', p(r'\(\sqrt{-4}\) finns inte bland de reella talen, så ekvationen '
                                                          r'har inga reella lösningar.'))],
        'Inga reella lösningar')


def u_2_1019(g):
    return en(
        [pq('-4', '-1'),
         ins('2', r'x=2\pm\sqrt{4+1}', r'x=2\pm\sqrt5'),
         li(r'\(\sqrt5\) är inget heltal, så roten står kvar', mt(r'x=2+\sqrt5'), mt(r'x=2-\sqrt5'))],
        r'\(x=2+\sqrt5\) eller \(x=2-\sqrt5\)',
        ledtrad=r'<p>Talet under rottecknet blir inte en kvadrat. Låt roten stå kvar i svaret.</p>')


def u_2_1020(g):
    return en(
        [pq('3', '-2'),
         ins(r'-1{,}5', r'x=-1{,}5\pm\sqrt{2{,}25+2}', r'x=-1{,}5\pm\sqrt{4{,}25}'),
         li(r'Räkna ut med räknare: \(\sqrt{4{,}25}\approx2{,}062\)', mt(r'x\approx-1{,}5+2{,}062\approx0{,}56'),
            mt(r'x\approx-1{,}5-2{,}062\approx-3{,}56'))],
        r'\(x\approx0{,}56\) eller \(x\approx-3{,}56\)',
        ledtrad=r'<p>Halva \(p\) blir ett decimaltal. Samla allt under rottecknet innan du tar roten med räknare.</p>')


def u_2_1021(g):
    return en(
        [li(r'Dela alla termer med 3 så att \(x^2\) får koefficienten 1', mt(r'x^2-4x+3=0')),
         pq('-4', '3'),
         ins('2', r'x=2\pm\sqrt{4-3}', r'x=2\pm1'),
         fall('2', '1', r'x=2-1=1', r'x=2+1=3')],
        r'\(x=1\) eller \(x=3\)')


def u_2_1022(g):
    return en(
        [li(r'Subtrahera \(4x+12\) från båda leden', mt(r'x^2-4x-12=0')),
         pq('-4', '-12'),
         ins('2', r'x=2\pm\sqrt{4+12}', r'x=2\pm4'),
         fall('2', '4', r'x=2+4=6', r'x=2-4=-2'),
         li(r'Kontroll i \(x^2=4x+12\) med \(x=-2\)', mt(r'(-2)^2=4'), mt(r'4\cdot(-2)+12=4'))],
        r'\(x=6\) eller \(x=-2\)')


def u_2_1023(g):
    return en(
        [li(r'Här är \(p=6\), så \(-\frac{p}{2}=-3\)', p(r'Ella har glömt minustecknet framför \(\frac{p}{2}\).')),
         li('Rätt insättning', mt(r'x=-3\pm\sqrt{9+16}'), mt(r'x=-3\pm5')),
         li(r'Två fall: \(-3+5\) och \(-3-5\)', p(r'Lösningarna är \(x=2\) och \(x=-8\).'),
            mt(r'2^2+6\cdot2-16=0'))],
        r'Det ska stå \(-3\) framför ±.')


def u_2_1217(g):
    return en(
        [li(r'Kalla bredden \(x\) cm. Längden är \(x+3\) cm', p('Arean är bredd gånger längd:'), mt(r'x(x+3)=40')),
         li(r'Skriv ekvationen på formen \(x^2+px+q=0\)', mt(r'x^2+3x-40=0')),
         pq('3', '-40'),
         ins(r'-\frac{3}{2}', r'x=-\frac{3}{2}\pm\sqrt{\frac{9}{4}+\frac{160}{4}}', r'x=-\frac{3}{2}\pm\frac{13}{2}'),
         li(r'Två fall: \(x=5\) och \(x=-8\)', p(r'En sida kan inte vara negativ, så bredden är 5 cm och längden '
                                                  r'\(5+3=8\) cm.'), mt(r'5\cdot8=40'))],
        'Bredden är 5 cm och längden 8 cm.')


def u_2_1218(g):
    return en(
        [li('Högerledet är 4, inte 0, så multiplicera först ut', mt(r'x^2-4x+3=4')),
         li('Subtrahera 4 från båda leden', mt(r'x^2-4x-1=0')),
         pq('-4', '-1'),
         ins('2', r'x=2\pm\sqrt{4+1}', r'x=2\pm\sqrt5')],
        r'\(x=2+\sqrt5\) eller \(x=2-\sqrt5\)')


def u_2_1219(g):
    return en(
        [pq('6', 'c'),
         ins('-3', r'x=-3\pm\sqrt{9-c}'),
         li('En enda lösning när talet under rottecknet är 0', p('Då ger plus och minus samma värde.'),
            mt(r'9-c=0'), mt(r'c=9')),
         li(r'Lösningen är \(-\frac{p}{2}\)', mt(r'x=-3\pm\sqrt0=-3'),
            p(r'Kontroll: \(x^2+6x+9=(x+3)^2\), som bara är 0 när \(x=-3\).'))],
        r'\(c=9\) och \(x=-3\)')


def u_2_1220(g):
    return en(
        [li(r'\(x=2\) gör vänsterledet lika med 0', *rader(r'2^2+2b-14=0', r'2b=10', r'b=5')),
         pq('5', '-14'),
         ins(r'-\frac{5}{2}', r'x=-\frac{5}{2}\pm\sqrt{\frac{25}{4}+\frac{56}{4}}', r'x=-\frac{5}{2}\pm\frac{9}{2}'),
         li(r'Plustecknet ger den kända lösningen \(x=2\)', p(r'Minustecknet ger den andra:'),
            mt(r'x=-\frac{5}{2}-\frac{9}{2}=-7'), mt(r'(-7)^2+5\cdot(-7)-14=0'))],
        r'\(b=5\), och den andra lösningen är \(x=-7\).')


def u_2_1221(g):
    return en(
        [li(r'Pq-formeln kräver att koefficienten framför \(x^2\) är 1',
            p(r'Ekvationen har 2 framför \(x^2\). Oscar läste av \(p\) och \(q\) utan att dela med 2 först.')),
         li('Dela båda leden med 2', mt(r'x^2-4x+3=0')),
         pq('-4', '3'),
         ins('2', r'x=2\pm\sqrt{4-3}', r'x=2\pm1'),
         li(r'Två fall: \(x=1\) och \(x=3\)', mt(r'2\cdot1^2-8\cdot1+6=0'))],
        r'Oscar har inte delat med 2 först. Rätt lösning är \(x=1\) eller \(x=3\).',
        t=bytt(g['t'], r'\[p=-8,\ q=6:\quad x=4\pm\sqrt{16-6}=4\pm\sqrt{10}\]',
               r'\[p=-8,\ q=6\]</p><p>\[x=4\pm\sqrt{16-6}=4\pm\sqrt{10}\]'))


def u_2_1222(g):
    return en(
        [li('Multiplicera ut högerledet och samla alla termer i vänsterledet', mt(r'3x^2=2x+8'), mt(r'3x^2-2x-8=0')),
         li(r'Dela med 3 så att \(x^2\) får koefficienten 1', mt(r'x^2-\frac{2}{3}x-\frac{8}{3}=0')),
         pq(r'-\frac{2}{3}', r'-\frac{8}{3}'),
         ins(r'\frac{1}{3}', r'x=\frac{1}{3}\pm\sqrt{\frac{1}{9}+\frac{24}{9}}', r'x=\frac{1}{3}\pm\frac{5}{3}'),
         fall(r'\frac{1}{3}', r'\frac{5}{3}', r'x=\frac{6}{3}=2', r'x=-\frac{4}{3}'),
         li(r'Kontroll med \(x=2\) i \(3x^2=2(x+4)\)', mt(r'3\cdot2^2=12'), mt(r'2(2+4)=12'))],
        r'\(x=2\) eller \(x=-\frac43\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
