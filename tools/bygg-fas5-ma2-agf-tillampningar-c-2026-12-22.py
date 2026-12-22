r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner_tillampningar, tredje delen 2.517–2.1087 (14 uppgifter, 2026-12-22).

Facit var stycken utan rubriker, med ⇒, ⇔, \iff, \quad, ”alltså”, ”Ungefär”, \(x=-\frac{b}{2a}\) (2.619) och
olikheter där t och d stod utanför matematikläge. De fyra A-uppgifterna 2.614, 2.615, 2.619 och 2.623 hade en lång
löptext per del. Nu har varje del steg med rubriker som säger vad som görs: kvadratkomplettering, symmetrilinje med
nollställen eller \(-\frac{p}{2}\) och ekvationer med pq-formeln, p och q utskrivna. I 6.12, 2.1085 och 2.1087 har
rubrikerna fått formeln. Delkortens texter och ledtrådar i 2.707, 2.708 och 2.710 är orörda. Uppgiftstexterna och
svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-agf-tillampningar-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner_tillampningar'
PQ = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_517(g):
    return en(
        [li(r'Gränspunkterna uppfyller \(h(x)=6\)', mt(r'-0{,}5x^2+4x+1=6'), mt(r'-0{,}5x^2+4x-5=0'),
            p(r'Multiplicera med \(-2\).'), mt(r'x^2-8x+10=0')),
         li(PQ, p(r'Här är \(p=-8\) och \(q=10\).'), mt(r'x=4\pm\sqrt{16-10}'), mt(r'x=4\pm\sqrt6'),
            mt(r'x\approx1{,}55\ \text{eller}\ x\approx6{,}45')),
         li(r'Parabeln är nedåtvänd: banan är högre än nätet mellan gränspunkterna',
            p(r'Vid gränspunkterna är banan exakt 6 m hög, så de ingår inte.'))],
        r'\(4-\sqrt6\lt x\lt4+\sqrt6\), cirka 1,55–6,45 m.')


def u_2_614(g):
    a = [li(r'Kvadratkomplettera: \(x^2-2kx=(x-k)^2-k^2\)', mt(r'f(x)=(x-k)^2-k^2+k+6')),
         li(r'Minsta värdet när \(x=k\): \(m(k)=-k^2+k+6\)', p(r'\(m(k)\) är en nedåtvänd parabel i \(k\). Den har '
                                                               'ett största värde.')),
         li(r'Kvadratkomplettera \(m(k)\)', mt(r'm(k)=-(k^2-k)+6'), mt(r'=-\left((k-0{,}5)^2-0{,}25\right)+6'),
            mt(r'=-(k-0{,}5)^2+6{,}25'), p(r'\(m(k)\) är störst när \(k=0{,}5\).'))]
    b = [li(r'Största minsta värdet \(m(0{,}5)\)', mt(r'm(0{,}5)=6{,}25')),
         li(r'Kontroll med \(k=0{,}5\)', mt(r'f(x)=x^2-x+6{,}5'), mt(r'=(x-0{,}5)^2+6{,}25'))]
    c = [li(r'Inga nollställen när minsta värdet är positivt: \(m(k)\gt0\)',
            p(r'Den uppåtvända parabeln ligger då helt ovanför \(x\)-axeln.'), mt(r'-k^2+k+6\gt0'), mt(r'k^2-k-6\lt0')),
         li(PQ.replace('x=', 'k='), p(r'\(k^2-k-6=0\) har \(p=-1\) och \(q=-6\).'), mt(r'k=0{,}5\pm\sqrt{0{,}25+6}'),
            mt(r'k=0{,}5\pm2{,}5'), mt(r'k=-2\ \text{eller}\ k=3')),
         li(r'\(k^2-k-6\) är negativt mellan nollställena',
            p(r'Gränserna ingår inte: \(k=3\) ger \((x-3)^2\) och \(k=-2\) ger \((x+2)^2\), som båda har ett '
              'nollställe.'))]
    return delf(g, (a, r'\(k=0{,}5\)'), (b, r'\(6{,}25\)'), (c, r'\(-2\lt k\lt3\)'))


def u_2_615(g):
    a = [li(r'Minimera \(d^2\) i stället för \(d\)', p(r'\(d\) är aldrig negativt, så \(d\) är minst när \(d^2\) är '
                                                      'minst. Då slipper man kvadratroten.'),
            mt(r'd^2=(x-0)^2+(x^2-2)^2')),
         li(r'Sätt \(t=x^2\), där \(t\ge0\)', mt(r'd^2=t+(t-2)^2'), mt(r'=t^2-3t+4')),
         li(r'Symmetrilinjen \(t=-\frac{p}{2}=1{,}5\) är tillåten', mt(r'd^2=1{,}5^2-3\cdot1{,}5+4=1{,}75'),
            mt(r'd=\sqrt{1{,}75}=\frac{\sqrt7}{2}\approx1{,}32'),
            p(r'De närmaste punkterna har \(x=\pm\sqrt{1{,}5}\approx\pm1{,}22\).'))]
    b = [li(r'\(d^2\) för \(B(0;\ 0{,}4)\) med \(t=x^2\)', mt(r'd^2=t+(t-0{,}4)^2'), mt(r'=t^2+0{,}2t+0{,}16')),
         li(r'Symmetrilinjen \(t=-0{,}1\) är inte tillåten', p(r'\(t=x^2\) kan inte vara negativt. För \(t\ge0\) växer '
                                                                r'\(d^2\), så det är minst när \(t=0\).'),
            mt(r'd^2=0{,}16'), mt(r'd=0{,}4'), p('Den närmaste punkten är origo.'))]
    c = [li(r'\(d^2\) för \((0,\ q)\) med \(t=x^2\)', mt(r'd^2=t+(t-q)^2'), mt(r'=t^2+(1-2q)t+q^2')),
         li(r'Symmetrilinjen \(t=-\frac{p}{2}=\frac{2q-1}{2}\)',
            p(r'Om symmetrilinjen ligger vid \(t\le0\) växer \(d^2\) för alla tillåtna \(t\), och då är origo '
              r'närmast. Om den ligger vid \(t\gt0\) finns närmare punkter, som i a).')),
         li(r'Villkoret \(\frac{2q-1}{2}\le0\)', mt(r'2q-1\le0'), mt(r'q\le0{,}5'))]
    return delf(g, (a, r'\(\frac{\sqrt7}{2}\approx1{,}32\)'), (b, r'\(0{,}4\)'), (c, r'\(q\le0{,}5\)'))


def u_2_619(g):
    a = [li(r'Bredden är \(2x\) och höjden \(9-x^2\)', p(r'Figuren är symmetrisk kring \(y\)-axeln.')),
         li(r'Omkretsen är två bredder plus två höjder', mt(r'P(x)=2\cdot2x+2(9-x^2)'), mt(r'=-2x^2+4x+18'))]
    b = [li(r'Bryt ut \(-2\): symmetrilinjen för \(x^2-2x\) är \(x=1\)', mt(r'P(x)=-2(x^2-2x)+18'),
            p(r'Parabeln är nedåtvänd, så omkretsen är störst där. \(x=1\) ligger i intervallet \(0\lt x\lt3\).')),
         li(r'Största omkretsen \(P(1)\)', mt(r'P(1)=-2+4+18=20'),
            p(r'Rektangeln är då 2 bred och \(9-1=8\) hög: \(2\cdot2+2\cdot8=20\).'))]
    c = [li(r'Omkretsen under \(y=a-x^2\)', mt(r'P(x)=4x+2(a-x^2)'), mt(r'=-2x^2+4x+2a')),
         li(r'\(a\) finns bara i konstanttermen', p(r'Den flyttar grafen uppåt eller nedåt men inte i sidled. '
                                                     r'Symmetrilinjen är fortfarande \(x=1\).')),
         li(r'Bredden 2 och höjden \(a-1\) ska vara lika', mt(r'a-1=2'), mt(r'a=3'),
            p(r'Hörnet ligger ovanför \(x\)-axeln, eftersom \(a-1\gt0\).'))]
    return delf(g, (a, r'\(P(x)=-2x^2+4x+18\)'), (b, '20'), (c, r'\(a=3\)'))


def u_2_623(g):
    a = [li(r'Krönen \((5,\ 4)\) och \((15,\ 6)\) ligger på banan', mt(r'25a+5b=4'), mt(r'225a+15b=6')),
         li(r'Multiplicera den första ekvationen med 3 och subtrahera', mt(r'75a+15b=12'), mt(r'150a=-6'),
            mt(r'a=-0{,}04')),
         li(r'Sätt in \(a=-0{,}04\) i den första ekvationen', mt(r'5b=4-25\cdot(-0{,}04)=5'), mt(r'b=1'),
            p(r'Kontroll: \(y(5)=-1+5=4\) och \(y(15)=-9+15=6\).'))]
    b = [li(r'Nollställena: \(x(-0{,}04x+1)=0\)', mt(r'x=0\ \text{eller}\ x=25'), mt(r'x=\frac{0+25}{2}=12{,}5'),
            p('Symmetrilinjen ligger mitt emellan nollställena, och där är bollen högst.')),
         li(r'Största höjden \(y(12{,}5)\)', mt(r'y(12{,}5)=-0{,}04\cdot12{,}5^2+12{,}5'), mt(r'=-6{,}25+12{,}5=6{,}25'))]
    c = [li(r'Bollen är 2 m hög: \(y=2\)', mt(r'-0{,}04x^2+x=2'), p(r'Multiplicera med \(-25\).'),
            mt(r'x^2-25x+50=0')),
         li(PQ, p(r'Här är \(p=-25\) och \(q=50\).'), mt(r'x=12{,}5\pm\sqrt{156{,}25-50}'),
            mt(r'x\approx2{,}19\ \text{eller}\ x\approx22{,}81')),
         li(r'Den tredje muren står vid \(x\gt15\) och högst vid \(x=22{,}81\)', mt(r'22{,}81-15\approx7{,}8'),
            p('Bollen är 6 m hög vid den andra muren och landar 10 m längre bort, så svaret är rimligt.'))]
    return delf(g, (a, r'\(a=-0{,}04\) och \(b=1\)'), (b, '6,25 m'), (c, 'Högst 7,8 m.'))


def u_2_703(g):
    return en(
        [li(r'På marken: \(h(t)=0\)', mt(r'-5t^2+27t=0')),
         li(r'Bryt ut \(t\)', mt(r't(-5t+27)=0'), mt(r't=0\ \text{eller}\ -5t+27=0'), mt(r't=\frac{27}{5}=5{,}4')),
         li(r'\(t=0\) är startögonblicket', p('Den andra lösningen svarar på frågan.'))],
        r'Efter \(5{,}4\) s.')


def u_2_707(g):
    a = [li(r'Med \(n\) sänkningar: pris \(150-10n\) och antal \(40+8n\)', mt(r'R(n)=(150-10n)(40+8n)')),
         li(r'Nollställena \(n=15\) och \(n=-5\) ger symmetrilinjen \(n=5\)', mt(r'n=\frac{15+(-5)}{2}=5'),
            p(r'\(R(n)\) är nedåtvänd och växer fram till \(n=5\).')),
         li(r'Lokalen: \(40+8n\le75\)', mt(r'8n\le35'), mt(r'n\le4{,}375'),
            p(r'Det största tillåtna heltalet är \(n=4\), som ligger närmast symmetrilinjen.')),
         li(r'Intäkten när \(n=4\)', mt(r'150-10\cdot4=110'), mt(r'40+8\cdot4=72'), mt(r'R(4)=110\cdot72=7920'))]
    b = [li(r'Utan platsgränsen är intäkten störst när \(n=5\)', mt(r'R(5)=100\cdot80=8000'),
            p('Priset är 100 kr och 80 besökare väntas.')),
         li('Extra platser', mt(r'80-75=5'))]
    return delf(g, (a, 'Priset 110 kr, med intäkten 7920 kr.'), (b, '5 extra platser.'))


def u_2_708(g):
    a = [li(r'Takets hörn ligger vid \(x=\pm2\)', p('Valvet är lägst ovanför fordonet vid hörnen, eftersom '
                                                     'valvhöjden minskar utåt.'),
            mt(r'h(2)=4-\frac{4}{9}=\frac{32}{9}')),
         li('Marginalen till taket', mt(r'\frac{32}{9}-3{,}5=\frac{1}{18}\approx0{,}056'),
            p('Fordonet får plats. Att bara kontrollera höjden i mitten hade inte räckt.'))]
    b = [li(r'Flytta mitten \(d\) m: det yttre hörnet ligger vid \(d+2\)', p(r'Valvhöjden där måste vara minst 3,5 m.'),
            mt(r'4-\frac{(d+2)^2}{9}\ge3{,}5')),
         li(r'Lös ut \(d\)', mt(r'\frac{(d+2)^2}{9}\le0{,}5'), mt(r'(d+2)^2\le4{,}5'), mt(r'd+2\le\sqrt{4{,}5}'),
            mt(r'd\le\sqrt{4{,}5}-2\approx0{,}121'))]
    return delf(g, (a, 'Cirka 0,056 m.'), (b, 'Cirka 0,121 m.'))


def u_2_710(g):
    a = [li(r'Avbrott när \(M(t)\lt0\)', mt(r'(t-3)^2-1\lt0'), mt(r'(t-3)^2\lt1')),
         li(r'Kvadraten är mindre än 1 när \(t\) ligger närmare 3 än 1', mt(r'2\lt t\lt4'), mt(r'4-2=2'))]
    b = [li(r'Avbrott när \((t-3)^2\lt1-d\)', p(r'För \(0\le d\lt1\) är gränserna \(t=3\pm\sqrt{1-d}\).'),
            mt(r'\text{längd}=2\sqrt{1-d}')),
         li(r'Längden högst 1 minut', mt(r'2\sqrt{1-d}\le1'), mt(r'\sqrt{1-d}\le0{,}5'), mt(r'1-d\le0{,}25'),
            mt(r'd\ge0{,}75')),
         li(r'Kontroll med \(d=0{,}75\)', p(r'Avbrottet varar då när \(2{,}5\lt t\lt3{,}5\), en minut. Ett mindre '
                                           r'\(d\) ger ett längre avbrott.'))]
    return delf(g, (a, '2 minuter.'), (b, r'\(d=0{,}75\)'))


def u_6_12(g):
    return en(
        [li(r'Sidorna har summan 18 cm: \(A(x)=x(18-x)\)', p('Halva omkretsen är 18 cm.')),
         li(r'Nollställena 0 och 18 ger symmetrilinjen \(x=9\)', mt(r'x=\frac{0+18}{2}=9'),
            p('Parabeln är nedåtvänd, så arean är störst där.'))],
        '9 cm.')


def u_2_1085(g):
    return en([li(r'Sätt in \(t=2\) i \(h(t)\)', mt(r'h(2)=-5\cdot2^2+25\cdot2'), mt(r'=-20+50=30'))], '30 m')


def u_2_1087(g):
    return en(
        [li(r'Grafens högsta punkt är \((3,\ 45)\)',
            p(r'\(t\)-koordinaten är tiden och \(h\)-koordinaten är höjden.'))],
        'Efter 3 s är bollen som högst, 45 m.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
