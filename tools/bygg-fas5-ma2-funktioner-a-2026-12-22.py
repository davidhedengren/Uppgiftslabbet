r"""Kvalitetslyft fas 5, Ma2c: funktionsskrivsatt_rep, första delen 2.20–2.209 (14 uppgifter, 2026-12-22).

Facit var löpande stycken utan rubriker (2.60, 2.175, 2.176, 2.180, 2.206, 2.208), eller en enda rad med
⇒-kedjor (2.98, 2.179, 2.207). Flera delkort hade ett facit med bara svarsraden (2.178a, 2.179a, 2.207a). Nu har
varje facit numrerade steg med rubriker för just den uppgiften, en räkning per rad och en kontroll där den
hjälper. Graferna i 2.20 och 2.176 är avlästa i figurerna: \(f(x)=x+1\) och \(g(x)=-x+5\) i 2.20, och i 2.176
går grafen mellan heltalspunkterna \((-4,2)\), \((-2,0)\), \((1,3)\) och \((4,0)\). ”dessutom” i 2.60 och
”alltså” i ledtråden till 2.175 är borta. 2.206 har tre deluppgifter men två delkort (c är en förklaring).
Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-funktioner-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, delad  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'funktionsskrivsatt_rep'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_20(g):
    a = [li(r'Gå upp från \(x=2\) till grafen \(y=f(x)\)', p(r'Grafen till \(f\) går genom punkten \((2,3)\).'),
            mt(r'f(2)=3'))]
    b = [li(r'Gå från \(x=2\) till grafen \(y=g(x)\)', p(r'Grafen till \(g\) går också genom \((2,3)\).'),
            mt(r'g(2)=3'))]
    c = [li(r'\(f(x)=g(x)\) där graferna skär varandra',
            p(r'I skärningspunkten har graferna samma \(y\)-värde. Graferna skär varandra i \((2,3)\).'),
            mt(r'x=2'))]
    return delf(g, (a, '3', r'Leta upp \(x=2\) på \(x\)-axeln och gå lodrätt till grafen till \(f\).'),
                (b, '3', r'Gör som i a), men läs av grafen till \(g\).'),
                (c, r'\(x=2\)', r'Var har graferna samma \(y\)-värde?'))


def u_2_60(g):
    return en(
        [li(r'Sätt in \(f(x)=ax+b\) i sig själv', mt(r'f(f(x))=a(ax+b)+b'), mt(r'=a^2x+ab+b')),
         li(r'Jämför med \(9x+8\): koefficienten för \(x\) ger \(a^2=9\)', p(r'Då är \(a=3\) eller \(a=-3\).')),
         li(r'Konstanttermen: \(ab+b=8\)', mt(r'a=3\colon\ 4b=8,\ b=2'), mt(r'a=-3\colon\ -2b=8,\ b=-4')),
         li(r'Villkoret \(f(0)=b\gt0\)', p(r'Bara \(b=2\) är positivt, så \(a=3\) och \(b=2\).'),
            mt(r'f(f(x))=3(3x+2)+2=9x+8'))],
        r'\(a=3\) och \(b=2\)',
        ledtrad=r'Skriv ut \(f(f(x))=a(ax+b)+b\) och jämför med \(9x+8\). Villkoret \(f(0)\gt0\) avgör tecknet på \(b\).',
        t=r'<p>En linjär funktion har formen \(f(x)=ax+b\). Det gäller att \(f(f(x))=9x+8\) för alla \(x\) och att '
          r'\(f(0)\gt0\).</p><p>Bestäm \(a\) och \(b\).</p>')


def u_2_98(g):
    a = [li(r'Sätt in \(t=3\) i \(f(t)=120-15t\)', mt(r'f(3)=120-15\cdot3'), mt(r'=120-45=75')),
         li(r'Tolka \(f(3)=75\)', p('Efter 3 minuter finns 75 liter vatten kvar i behållaren.'))]
    b = [li(r'Sätt uttrycket lika med 30', mt(r'120-15t=30')),
         li(r'Lös ut \(t\)', mt(r'15t=90'), mt(r't=6')),
         li(r'Tolka svaret', p('Efter 6 minuter finns 30 liter kvar.'))]
    return delf(g, (a, r'\(f(3)=75\). Efter 3 minuter finns 75 liter kvar.'), (b, r'\(t=6\)'))


def u_2_175(g):
    return en(
        [li(r'\(f(2)=7\), så \(f(f(2))=f(7)\)', mt(r'f(7)=22'),
            p(r'Linjen går genom punkterna \((2,7)\) och \((7,22)\).')),
         li(r'Riktningskoefficienten: \(k=\frac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\frac{22-7}{7-2}=\frac{15}{5}=3')),
         li(r'Bestäm \(m\) i \(f(x)=3x+m\) med punkten \((2,7)\)', mt(r'3\cdot2+m=7'), mt(r'm=1')),
         li(r'Kontroll: \(f(7)=3\cdot7+1=22\)', p('Båda villkoren stämmer.'))],
        r'\(f(x)=3x+1\)',
        ledtrad=r'Eftersom \(f(2)=7\) betyder \(f(f(2))\) samma sak som \(f(7)\). Då känner du två punkter på linjen.')


def u_2_176(g):
    return en(
        [li(r'Sätt \(u=f(x)\). Då ska \(f(u)=2\)', p(r'Grafen har höjden 2 vid \(x=-4\), \(x=0\) och \(x=2\).'),
            mt(r'u=-4,\ u=0\ \text{eller}\ u=2')),
         li(r'Lös \(f(x)=-4\)', p('Grafen ligger mellan 0 och 3, så den når aldrig höjden −4.')),
         li(r'Lös \(f(x)=0\)', p(r'Grafen träffar \(x\)-axeln vid \(x=-2\) och \(x=4\).')),
         li(r'Lös \(f(x)=2\)', p(r'Det är samma avläsning som i steg 1: \(x=-4\), \(x=0\) och \(x=2\).')),
         li(r'Kontroll med \(x=4\): \(f(4)=0\) och \(f(0)=2\)', p('Lösningen stämmer.'))],
        r'\(x=-4\), \(x=-2\), \(x=0\), \(x=2\) eller \(x=4\)')


def u_2_177(g):
    return en(
        [li(r'Sätt in \(x=-2\): \(f(-2)=(-2)^2-2\cdot(-2)\)', mt(r'f(-2)=4+4=8')),
         li(r'Sätt in \(x=2\): \(f(2)=2^2-2\cdot2\)', mt(r'f(2)=4-4=0')),
         li(r'Jämför: \(8\gt0\)', p(r'Termen \(-2x\) blir positiv när \(x\) är negativt.'))],
        r'\(f(-2)\gt f(2)\)')


def u_2_178(g):
    a = [li(r'Gå från \(x=3\) till grafen', p(r'Grafen går genom punkten \((3,4)\).'), mt(r'f(3)=4'))]
    b = [li(r'Ekvationen blir \(f(x)=4\)', p(r'Sök alla punkter där grafen har höjden 4.')),
         li(r'Dra linjen \(y=4\) och läs av skärningarna', p(r'Linjen skär grafen vid \(x=-1\) och \(x=3\).')),
         li('Symmetri som kontroll', p(r'Punkterna ligger lika långt från symmetrilinjen \(x=1\).'))]
    return delf(g, (a, '4'), (b, r'\(x=-1\) eller \(x=3\)'))


def u_2_179(g):
    a = [li(r'Sätt in \(x=-2\): \((-2)^2=4\)', mt(r'f(-2)=3\cdot4-2'), mt(r'=10'))]
    b = [li(r'Sätt \(3x^2-2=10\)', mt(r'3x^2=12'), mt(r'x^2=4')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{4}\)', mt(r'x=\pm2'),
            p(r'Både 2 och \(-2\) ger \(3\cdot4-2=10\).'))]
    return delf(g, (a, '10'), (b, r'\(x=-2\) eller \(x=2\)'))


def u_2_180(g):
    return en(
        [li(r'I en funktion ger varje \(x\) bara ett \(y\)', p(r'Värdet \(x=1\) står två gånger i tabellen.')),
         li(r'Samma \(y\) för \(x=1\): \(a+2=7\)', mt(r'a=5')),
         li('Kontroll', p(r'Med \(a=5\) står paret \((1,7)\) två gånger, och tabellen beskriver en funktion.'))],
        r'\(a=5\)')


def u_2_205(g):
    a = [li(r'Sätt in \(x=-3\)', mt(r'g(-3)=(-3)^2+4\cdot(-3)-5'), mt(r'=9-12-5=-8'))]
    b = [li(r'Nollställen: lös \(x^2+4x-5=0\)', p(r'Sök två tal med summan 4 och produkten \(-5\): 5 och \(-1\).'),
            mt(r'(x+5)(x-1)=0')),
         li('Nollproduktmetoden', mt(r'x=-5'), mt(r'x=1'),
            p(r'Kontroll: \(1^2+4\cdot1-5=0\).'))]
    return delf(g, (a, r'\(-8\)'), (b, r'\(x=-5\) eller \(x=1\)'))


def u_2_206(g):
    a = [li(r'Räkna den inre funktionen först: \(g(3)=2\cdot3+4=10\)', mt(r'f(10)=3\cdot10-5=25'))]
    b = [li(r'Nu är \(f\) inre: \(f(3)=3\cdot3-5=4\)', mt(r'g(4)=2\cdot4+4=12'))]
    c = [li('Ordningen avgör vilket tal som sätts in', p(r'I a) sätts 10 in i \(f\), i b) sätts 4 in i \(g\). '
                                                         'Funktionerna gör olika saker med talen, så resultaten blir olika.'))]
    fa, fb = facit(a, '25'), facit(b, '12')
    return dict(s=delad([fa, fb, facit(c, 'Funktionerna används i olika ordning, så mellanvärdena blir olika.')]),
                delar=[dict(s=fa), dict(s=fb)])


def u_2_207(g):
    a = [li(r'Sätt in \(x=2\)', mt(r'f(2)=2\cdot4-3\cdot2+1'), mt(r'=8-6+1=3'))]
    b = [li(r'Sätt \(2x^2-3x+1=3\) och samla allt i ett led', mt(r'2x^2-3x-2=0')),
         li(r'Faktorisera: \((2x+1)(x-2)=2x^2-3x-2\)', mt(r'(2x+1)(x-2)=0')),
         li('Nollproduktmetoden', mt(r'2x+1=0\ \text{ger}\ x=-0{,}5'), mt(r'x-2=0\ \text{ger}\ x=2'),
            p(r'Kontroll: \(f(-0{,}5)=0{,}5+1{,}5+1=3\).'))]
    return delf(g, (a, '3'), (b, r'\(x=-0{,}5\) eller \(x=2\)'))


def u_2_208(g):
    return en(
        [li(r'Sätt in \(f(x)=ax+b\) i sig själv', mt(r'f(f(x))=a(ax+b)+b'), mt(r'=a^2x+ab+b')),
         li(r'Jämför med \(9x-8\): \(a^2=9\)', p(r'Då är \(a=3\) eller \(a=-3\).')),
         li(r'Konstanttermen \(ab+b=-8\) för \(a=3\)', mt(r'4b=-8'), mt(r'b=-2'), p(r'Det ger \(f(x)=3x-2\).')),
         li(r'Konstanttermen för \(a=-3\)', mt(r'-2b=-8'), mt(r'b=4'), p(r'Det ger \(f(x)=-3x+4\).')),
         li(r'Beräkna \(f(2)\) med båda formlerna', mt(r'3\cdot2-2=4'), mt(r'-3\cdot2+4=-2'))],
        r'\(f(x)=3x-2\) eller \(f(x)=-3x+4\), och \(f(2)=4\) eller \(f(2)=-2\)')


def u_2_209(g):
    return en(
        [li(r'Sätt in \(x=-1\): \((-1)^2=1\)', mt(r'g(-1)=3\cdot1-2\cdot(-1)+1')),
         li(r'Minus gånger minus: \(-2\cdot(-1)=2\)', mt(r'g(-1)=3+2+1=6'))],
        r'\(g(-1)=6\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
