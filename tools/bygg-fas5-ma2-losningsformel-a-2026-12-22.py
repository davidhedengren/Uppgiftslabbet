r"""Kvalitetslyft fas 5, Ma2c: losningsformel_andragrad, första delen 2.02–2.766 (29 uppgifter, 2026-12-22).

Tretton facit (2.03, 2.42, 2.43, 2.99, 2.132, 2.136, 2.169, 2.170, 2.257, 2.270, 2.522, 2.524, 2.731 m.fl.) hade
lösa stycken utan rubrik, ofta pq-formeln insatt och förenklad på en enda rad. Andra hade aligned-block, ⇒, \qquad
och \Leftrightarrow, och delkorten i 2.89, 2.130 och 2.171 saknade steg och ledtrådar. Nu har varje facit samma
gång: p och q avläses, pq-formeln står i rubriken, insättningen görs en rad i taget och de två fallen räknas var
för sig. Uppgifter som delar ekvation (2.89 c och 2.169, 2.170 och 2.744) skiljs åt med kontroll eller räkning
i bråk mot decimaltal. Svaren är omräknade och oförändrade; svarsraderna följer rättSvar.

Kör: python3 tools/bygg-fas5-ma2-losningsformel-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'losningsformel_andragrad'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def pq(p_, q_):
    """Avläs p och q, med formeln i rubriken."""
    return li(PQR, p(r'Jämför med \(x^2+px+q=0\). Här är \(p=' + p_ + r'\) och \(q=' + q_ + r'\).'))


def ins(halv, *r):
    """Insättning: rubriken visar uppgiftens egen −p/2."""
    return li(r'Sätt in p och q: \(-\frac{p}{2}=' + halv + r'\)', *rader(*r))


def fall(a, b, x1, x2, r1=None, r2=None):
    """Plusfallet och minusfallet."""
    return li(r'Två fall: \(' + a + r'+' + b + r'\) och \(' + a + r'-' + b + r'\)',
              mt(r1 or f'x={a}+{b}={x1}'), mt(r2 or f'x={a}-{b}={x2}'))


def bytt(t, gammal, ny):
    assert t.count(gammal) == 1, gammal
    return t.replace(gammal, ny)


def dela(k, ny):
    return li(r'Dela båda leden med ' + k + r' så att \(x^2\) får koefficienten 1', mt(ny))


def u_2_02(g):
    return en(
        [dela('2', r'x^2+\frac{5}{2}x-\frac{3}{2}=0'),
         pq(r'\frac{5}{2}', r'-\frac{3}{2}'),
         ins(r'-\frac{5}{4}', r'x=-\frac{5}{4}\pm\sqrt{\frac{25}{16}+\frac{24}{16}}', r'x=-\frac{5}{4}\pm\frac{7}{4}'),
         fall(r'-\frac{5}{4}', r'\frac{7}{4}', '', '', r'x=\frac{-5+7}{4}=\frac{1}{2}', r'x=\frac{-5-7}{4}=-3')],
        r'\(x=\frac12\) eller \(x=-3\).')


def u_2_03(g):
    return en(
        [dela('3', r'x^2-\frac{14}{3}x+\frac{8}{3}=0'),
         pq(r'-\frac{14}{3}', r'\frac{8}{3}'),
         ins(r'\frac{7}{3}', r'x=\frac{7}{3}\pm\sqrt{\frac{49}{9}-\frac{24}{9}}', r'x=\frac{7}{3}\pm\frac{5}{3}'),
         fall(r'\frac{7}{3}', r'\frac{5}{3}', '', '', r'x=\frac{12}{3}=4', r'x=\frac{2}{3}'),
         li(r'Kontroll med \(x=4\) i \(3x^2-14x+8\)', mt(r'3\cdot16-56+8=0'))],
        r'\(x=4\) eller \(x=\frac23\).')


def u_2_09(g):
    return en(
        [li(r'Subtrahera 14 från båda leden så att högerledet blir 0', mt(r'x^2-5x-14=0')),
         pq('-5', '-14'),
         ins(r'2{,}5', r'x=2{,}5\pm\sqrt{2{,}5^2+14}', r'x=2{,}5\pm\sqrt{20{,}25}', r'x=2{,}5\pm4{,}5'),
         fall(r'2{,}5', r'4{,}5', '7', '-2'),
         li(r'Kontroll i \(x^2-5x=14\)', mt(r'7^2-5\cdot7=49-35=14'), mt(r'(-2)^2-5\cdot(-2)=4+10=14'))],
        r'\(x=7\) eller \(x=-2\).')


def u_2_42(g):
    return en(
        [dela('4', r'x^2+x-\frac{3}{4}=0'),
         pq('1', r'-\frac{3}{4}'),
         ins(r'-\frac{1}{2}', r'x=-\frac{1}{2}\pm\sqrt{\frac{1}{4}+\frac{3}{4}}', r'x=-\frac{1}{2}\pm1'),
         fall(r'-\frac{1}{2}', '1', r'\frac{1}{2}', r'-\frac{3}{2}')],
        r'\(x=\frac12\) eller \(x=-\frac32\)')


def u_2_43(g):
    return en(
        [pq('4', '-21'),
         ins('-2', r'x=-2\pm\sqrt{2^2+21}', r'x=-2\pm\sqrt{25}=-2\pm5'),
         fall('-2', '5', '3', '-7')],
        r'\(x=3\) eller \(x=-7\).',
        ledtrad=r'<p>Jämför med \(x^2+px+q=0\). Vilka värden har \(p\) och \(q\), med tecken?</p>')


def u_2_82(g):
    return en(
        [pq('8', '7'),
         ins('-4', r'x=-4\pm\sqrt{16-7}', r'x=-4\pm3'),
         fall('-4', '3', '-1', '-7')],
        r'\(x=-1\) eller \(x=-7\)')


def u_2_89(g):
    return delf(
        g,
        ([pq('2', '-8'), ins('-1', r'x=-1\pm\sqrt{1+8}', r'x=-1\pm3'), fall('-1', '3', '2', '-4')],
         r'\(x=2\) eller \(x=-4\).', r'Jämför med \(x^2+px+q=0\). Vilket tecken har \(q\)?'),
        ([pq('-6', '8'), ins('3', r'x=3\pm\sqrt{9-8}', r'x=3\pm1'),
          fall('3', '1', '4', '2', r'x=3-1=2', r'x=3+1=4')],
         r'\(x=2\) eller \(x=4\).', r'Här är \(p\) negativt. Vad blir då \(-\frac{p}{2}\)?'),
        ([pq('4', '-5'), ins('-2', r'x=-2\pm\sqrt{4+5}', r'x=-2\pm3'), fall('-2', '3', '1', '-5')],
         r'\(x=1\) eller \(x=-5\).', r'Skriv upp \(p\) och \(q\) med tecken innan du sätter in dem i pq-formeln.'))


def u_2_96(g):
    return en(
        [pq('6', '-7'),
         ins('-3', r'x=-3\pm\sqrt{9+7}', r'x=-3\pm4'),
         fall('-3', '4', '1', '-7'),
         li(r'Kontroll med \(x=1\)', mt(r'1+6-7=0'))],
        r'\(x=1\) eller \(x=-7\)')


def u_2_99(g):
    return en(
        [dela('3', r'x^2-\frac{10}{3}x+1=0'),
         pq(r'-\frac{10}{3}', '1'),
         ins(r'\frac{5}{3}', r'x=\frac{5}{3}\pm\sqrt{\frac{25}{9}-\frac{9}{9}}', r'x=\frac{5}{3}\pm\frac{4}{3}'),
         fall(r'\frac{5}{3}', r'\frac{4}{3}', '', '', r'x=\frac{9}{3}=3', r'x=\frac{1}{3}')],
        r'\(x=3\) eller \(x=\frac13\)')


def u_2_121(g):
    return delf(
        g,
        ([pq('-11', '24'), ins(r'5{,}5', r'x=5{,}5\pm\sqrt{30{,}25-24}', r'x=5{,}5\pm\sqrt{6{,}25}', r'x=5{,}5\pm2{,}5'),
          fall(r'5{,}5', r'2{,}5', '', '', r'x=5{,}5-2{,}5=3', r'x=5{,}5+2{,}5=8')],
         r'\(x=3\) eller \(x=8\).', r'Jämför med \(x^2+px+q=0\). Vad blir \(-\frac{p}{2}\) när \(p\) är udda?'),
        ([pq('8', '15'), ins('-4', r'x=-4\pm\sqrt{16-15}', r'x=-4\pm1'), fall('-4', '1', '-3', '-5')],
         r'\(x=-3\) eller \(x=-5\).', r'Både \(p\) och \(q\) är positiva. Vilket tecken får \(-\frac{p}{2}\)?'),
        ([pq('-3', '-18'), ins(r'1{,}5', r'x=1{,}5\pm\sqrt{2{,}25+18}', r'x=1{,}5\pm\sqrt{20{,}25}', r'x=1{,}5\pm4{,}5'),
          fall(r'1{,}5', r'4{,}5', '6', '-3')],
         r'\(x=6\) eller \(x=-3\).', r'\(q\) är negativt, så \(-q\) under rottecknet blir positivt.'))


def u_2_130(g):
    return delf(
        g,
        ([dela('4', r'x^2-3x+\frac{5}{4}=0'), pq('-3', r'\frac{5}{4}'),
          ins(r'\frac{3}{2}', r'x=\frac{3}{2}\pm\sqrt{\frac{9}{4}-\frac{5}{4}}', r'x=\frac{3}{2}\pm1'),
          fall(r'\frac{3}{2}', '1', '', '', r'x=\frac{3}{2}-1=\frac{1}{2}', r'x=\frac{3}{2}+1=\frac{5}{2}')],
         r'\(x=\frac12\) eller \(x=\frac52\).', r'Dela med 4 så att \(x^2\) får koefficienten 1.'),
        ([dela('6', r'x^2+\frac{1}{6}x-\frac{1}{3}=0'), pq(r'\frac{1}{6}', r'-\frac{1}{3}'),
          ins(r'-\frac{1}{12}', r'x=-\frac{1}{12}\pm\sqrt{\frac{1}{144}+\frac{48}{144}}', r'x=-\frac{1}{12}\pm\frac{7}{12}'),
          fall(r'-\frac{1}{12}', r'\frac{7}{12}', '', '', r'x=\frac{6}{12}=\frac{1}{2}', r'x=-\frac{8}{12}=-\frac{2}{3}')],
         r'\(x=\frac12\) eller \(x=-\frac23\).',
         r'Dela med 6. Skriv \(\left(\frac{p}{2}\right)^2\) och \(q\) med samma nämnare.'),
        ([dela('2', r'x^2-\frac{5}{2}x-6=0'), pq(r'-\frac{5}{2}', '-6'),
          ins(r'\frac{5}{4}', r'x=\frac{5}{4}\pm\sqrt{\frac{25}{16}+\frac{96}{16}}', r'x=\frac{5}{4}\pm\frac{11}{4}'),
          fall(r'\frac{5}{4}', r'\frac{11}{4}', '', '', r'x=\frac{16}{4}=4', r'x=-\frac{6}{4}=-\frac{3}{2}')],
         r'\(x=4\) eller \(x=-\frac32\).', r'Dela med 2. Under rottecknet hjälper det att skriva allt i sextondelar.'))


def u_2_132(g):
    return en(
        [li('Multiplicera ut vänsterledet', mt(r'2x^2-6x=5-x')),
         li('Samla alla termer i vänsterledet', mt(r'2x^2-5x-5=0')),
         dela('2', r'x^2-\frac{5}{2}x-\frac{5}{2}=0'),
         pq(r'-\frac{5}{2}', r'-\frac{5}{2}'),
         ins(r'\frac{5}{4}', r'x=\frac{5}{4}\pm\sqrt{\frac{25}{16}+\frac{40}{16}}', r'x=\frac{5}{4}\pm\frac{\sqrt{65}}{4}'),
         li(r'\(\sqrt{65}\) är inget heltal, så svaret skrivs exakt', mt(r'x=\frac{5\pm\sqrt{65}}{4}'))],
        r'\(x=\frac{5+\sqrt{65}}4\) eller \(x=\frac{5-\sqrt{65}}4\).')


def u_2_136(g):
    return en(
        [dela('5', r'x^2-\frac{13}{5}x+\frac{6}{5}=0'),
         pq(r'-\frac{13}{5}', r'\frac{6}{5}'),
         ins(r'\frac{13}{10}', r'x=\frac{13}{10}\pm\sqrt{\frac{169}{100}-\frac{120}{100}}', r'x=\frac{13}{10}\pm\frac{7}{10}'),
         fall(r'\frac{13}{10}', r'\frac{7}{10}', '', '', r'x=\frac{20}{10}=2', r'x=\frac{6}{10}=\frac{3}{5}')],
        r'\(x=2\) eller \(x=\frac35\).')


def u_2_169(g):
    return en(
        [pq('4', '-5'),
         ins('-2', r'x=-2\pm\sqrt{(-2)^2+5}', r'x=-2\pm3'),
         fall('-2', '3', '1', '-5'),
         li(r'Kontroll med \(x=-5\)', mt(r'(-5)^2+4\cdot(-5)-5'), mt(r'=25-20-5=0'))],
        r'\(x=1\) eller \(x=-5\).')


def u_2_170(g):
    return en(
        [dela('2', r'x^2-\frac{3}{2}x-1=0'),
         pq(r'-\frac{3}{2}', '-1'),
         ins(r'\frac{3}{4}', r'x=\frac{3}{4}\pm\sqrt{\frac{9}{16}+\frac{16}{16}}', r'x=\frac{3}{4}\pm\frac{5}{4}'),
         fall(r'\frac{3}{4}', r'\frac{5}{4}', '', '', r'x=\frac{8}{4}=2', r'x=-\frac{2}{4}=-\frac{1}{2}')],
        r'\(x=2\) eller \(x=-\frac12\)')


def u_2_171(g):
    return delf(
        g,
        ([pq('-8', '15'), ins('4', r'x=4\pm\sqrt{16-15}', r'x=4\pm1'),
          fall('4', '1', '', '', r'x=4-1=3', r'x=4+1=5')],
         r'\(x=3\) eller \(x=5\).', r'Jämför med \(x^2+px+q=0\) och sätt in \(p\) och \(q\) i pq-formeln.'),
        ([pq('7', '10'), ins(r'-\frac{7}{2}', r'x=-\frac{7}{2}\pm\sqrt{\frac{49}{4}-\frac{40}{4}}', r'x=-\frac{7}{2}\pm\frac{3}{2}'),
          fall(r'-\frac{7}{2}', r'\frac{3}{2}', '', '', r'x=-\frac{10}{2}=-5', r'x=-\frac{4}{2}=-2')],
         r'\(x=-5\) eller \(x=-2\).', r'\(p\) är udda, så räkna med halvor under rottecknet.'),
        ([pq('-1', '-12'), ins(r'\frac{1}{2}', r'x=\frac{1}{2}\pm\sqrt{\frac{1}{4}+\frac{48}{4}}', r'x=\frac{1}{2}\pm\frac{7}{2}'),
          fall(r'\frac{1}{2}', r'\frac{7}{2}', '', '', r'x=-\frac{6}{2}=-3', r'x=\frac{8}{2}=4')],
         r'\(x=-3\) eller \(x=4\).', r'Koefficienten framför \(x\) är \(-1\). Vad blir \(\left(\frac{p}{2}\right)^2\)?'))


def u_2_257(g):
    return en(
        [pq('-5', '-24'),
         ins(r'\frac{5}{2}', r'x=\frac{5}{2}\pm\sqrt{\frac{25}{4}+\frac{96}{4}}', r'x=\frac{5}{2}\pm\frac{11}{2}'),
         fall(r'\frac{5}{2}', r'\frac{11}{2}', '', '', r'x=\frac{16}{2}=8', r'x=-\frac{6}{2}=-3')],
        r'\(x=8\) eller \(x=-3\).')


def u_2_270(g):
    return en(
        [pq('-3', '-10'),
         ins(r'\frac{3}{2}', r'x=\frac{3}{2}\pm\sqrt{\frac{9}{4}+\frac{40}{4}}', r'x=\frac{3}{2}\pm\frac{7}{2}'),
         fall(r'\frac{3}{2}', r'\frac{7}{2}', '', '', r'x=-\frac{4}{2}=-2', r'x=\frac{10}{2}=5')],
        r'\(x=-2\) eller \(x=5\)')


def u_2_522(g):
    return en(
        [dela('2', r'x^2-\frac{7}{2}x+\frac{3}{2}=0'),
         pq(r'-\frac{7}{2}', r'\frac{3}{2}'),
         ins(r'\frac{7}{4}', r'x=\frac{7}{4}\pm\sqrt{\frac{49}{16}-\frac{24}{16}}', r'x=\frac{7}{4}\pm\frac{5}{4}'),
         fall(r'\frac{7}{4}', r'\frac{5}{4}', '', '', r'x=\frac{2}{4}=\frac{1}{2}', r'x=\frac{12}{4}=3')],
        r'\(x=\frac12\) eller \(x=3\).')


def u_2_523(g):
    return en(
        [pq('-7', '10'),
         ins(r'3{,}5', r'x=3{,}5\pm\sqrt{12{,}25-10}', r'x=3{,}5\pm\sqrt{2{,}25}', r'x=3{,}5\pm1{,}5'),
         fall(r'3{,}5', r'1{,}5', '', '', r'x=3{,}5-1{,}5=2', r'x=3{,}5+1{,}5=5'),
         li('Kontrollera båda rötterna', mt(r'2^2-7\cdot2+10=0'), mt(r'5^2-7\cdot5+10=0'))],
        r'\(x=2\) eller \(x=5\).',
        ledtrad=r'<p>Ekvationen har redan formen \(x^2+px+q=0\). Vilka är \(p\) och \(q\)?</p>')


def u_2_524(g):
    return en(
        [dela('3', r'x^2+\frac{2}{3}x-\frac{8}{3}=0'),
         pq(r'\frac{2}{3}', r'-\frac{8}{3}'),
         ins(r'-\frac{1}{3}', r'x=-\frac{1}{3}\pm\sqrt{\frac{1}{9}+\frac{24}{9}}', r'x=-\frac{1}{3}\pm\frac{5}{3}'),
         fall(r'-\frac{1}{3}', r'\frac{5}{3}', '', '', r'x=-\frac{6}{3}=-2', r'x=\frac{4}{3}')],
        r'\(x=-2\) eller \(x=\frac43\).')


def u_2_730(g):
    return en(
        [li(PQR, p(r'Lös den första ekvationen. Där är \(p=-5\) och \(q=6\).'),
            mt(r'x=2{,}5\pm\sqrt{6{,}25-6}'), mt(r'x=2{,}5\pm0{,}5'), p(r'Lösningarna är \(x=2\) och \(x=3\).')),
         li(r'Om \(x=2\) ska lösa \(x^2+ax-6=0\)', *rader(r'4+2a-6=0', r'2a=2', r'a=1')),
         li(r'Med \(a=1\) är \(x=3\) inte en lösning', mt(r'9+3-6=6\ne0'), p('Då är exakt en lösning gemensam.')),
         li(r'Om \(x=3\) ska lösa \(x^2+ax-6=0\)', *rader(r'9+3a-6=0', r'3a=-3', r'a=-1')),
         li(r'Med \(a=-1\) är \(x=2\) inte en lösning', mt(r'4-2-6=-4\ne0'), p('Även här är exakt en lösning gemensam.'))],
        r'\(a=-1\) eller \(a=1\).',
        t=bytt(g['t'], r'\[x^2-5x+6=0\qquad\text{och}\qquad x^2+ax-6=0\]', r'\[x^2-5x+6=0\]</p><p>och</p><p>\[x^2+ax-6=0\]'))


def u_2_701(g):
    return en(
        [dela('2', r'x^2+0{,}5x-3=0'),
         pq(r'0{,}5', '-3'),
         ins(r'-0{,}25', r'x=-0{,}25\pm\sqrt{0{,}0625+3}', r'x=-0{,}25\pm\sqrt{3{,}0625}', r'x=-0{,}25\pm1{,}75'),
         fall(r'-0{,}25', r'1{,}75', r'1{,}5', '-2')],
        r'\(x=1{,}5\) eller \(x=-2\).')


def u_2_731(g):
    return en(
        [pq(r'-2\sqrt3', '1'),
         li(r'Halva \(p\) i kvadrat: \(\left(\frac{-2\sqrt3}{2}\right)^2=(\sqrt3)^2=3\)', p(r'Formelns första term blir \(-\frac{p}{2}=\sqrt3\).')),
         ins(r'\sqrt3', r'x=\sqrt3\pm\sqrt{3-1}', r'x=\sqrt3\pm\sqrt2')],
        r'\(x=\sqrt3+\sqrt2\) eller \(x=\sqrt3-\sqrt2\)')


def u_2_732(g):
    return en(
        [li(r'Jämför med \(x^2+px+q=0\): \(p=a-1\) och \(q=4\)', p(r'Konstanten \(a\) finns i koefficienten framför \(x\).')),
         li(r'Pq-formeln: \(x=-\frac{a-1}{2}\pm\sqrt{\frac{(a-1)^2}{4}-4}\)',
            p('Det blir en dubbelrot när uttrycket under rottecknet är 0.')),
         li(r'Lös \(\frac{(a-1)^2}{4}=4\)', *rader(r'(a-1)^2=16', r'a-1=\pm4'), p(r'Det ger \(a=5\) eller \(a=-3\).')),
         li(r'Dubbelroten för \(a=5\) är \(x=-\frac{p}{2}\)', mt(r'x^2+4x+4=(x+2)^2=0'), mt(r'x=-2'))],
        r'\(a=-3\) eller \(a=5\). För \(a=5\) är dubbelroten \(x=-2\).')


def u_2_744(g):
    return en(
        [dela('2', r'x^2-1{,}5x-1=0'),
         pq(r'-1{,}5', '-1'),
         ins(r'0{,}75', r'x=0{,}75\pm\sqrt{0{,}5625+1}', r'x=0{,}75\pm\sqrt{1{,}5625}', r'x=0{,}75\pm1{,}25'),
         fall(r'0{,}75', r'1{,}25', '', '', r'x=0{,}75-1{,}25=-0{,}5', r'x=0{,}75+1{,}25=2'),
         li(r'Kontroll i \(2x^2-3x-2\)', mt(r'2\cdot0{,}25+1{,}5-2=0'), mt(r'2\cdot4-6-2=0'))],
        r'\(x=-0{,}5\) eller \(x=2\)')


def u_2_745(g):
    return en(
        [li('Multiplicera ut båda leden', mt(r'x^2-4x=2x+16')),
         li(r'Samla allt i vänsterledet så att det får formen \(x^2+px+q=0\)', mt(r'x^2-6x-16=0')),
         pq('-6', '-16'),
         ins('3', r'x=3\pm\sqrt{9+16}', r'x=3\pm5'),
         fall('3', '5', '', '', r'x=3-5=-2', r'x=3+5=8'),
         li(r'Kontroll i \(x(x-4)=2(x+8)\)', mt(r'(-2)(-6)=12=2\cdot6'), mt(r'8\cdot4=32=2\cdot16'))],
        r'\(x=-2\) eller \(x=8\)')


def u_2_746(g):
    return en(
        [li(r'Kalla långsidan \(x\) dm', p(r'Biten som blir kvar har sidorna 1 och \(x-1\). Nu är 1 den längre sidan.')),
         li('Likformighet: lång sida delat med kort sida är lika', mt(r'\frac{x}{1}=\frac{1}{x-1}'),
            mt(r'x(x-1)=1'), mt(r'x^2-x-1=0')),
         pq('-1', '-1'),
         ins(r'\frac{1}{2}', r'x=\frac{1}{2}\pm\sqrt{\frac{1}{4}+1}', r'x=\frac{1}{2}\pm\frac{\sqrt5}{2}'),
         li('Långsidan måste vara positiv', mt(r'x=\frac{1+\sqrt5}{2}\approx1{,}618'),
            p('Förhållandet kallas det gyllene snittet.'))],
        r'\(\dfrac{1+\sqrt5}{2}\approx1{,}618\) dm')


def u_2_766(g):
    return en(
        [pq('6', '5'),
         ins('-3', r'x=-3\pm\sqrt{9-5}', r'x=-3\pm2'),
         fall('-3', '2', '-1', '-5')],
        r'\(x=-1\) eller \(x=-5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
