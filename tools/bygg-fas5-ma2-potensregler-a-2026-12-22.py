r"""Kvalitetslyft fas 5, Ma2c: potensregler, första delen 2.172–2.680 (15 uppgifter, 2026-12-22).

Facit var korta stycken utan rubriker, ofta med flera regler i en rad, och i 2.174 stod ”Svar: et är”. 2.192 hade
en mallmening i stället för en lösning, och 2.674–2.680 hade samma allmänna ledtråd (”Försök först skriva om
uttrycken så att samma baser kan jämföras …”). 2.679 använde exponenten \(1/3\), som inte är genomgången i
potensreglerna. Nu skriver varje facit ut potenslagen som används i rubriken, tar en lag per steg och avslutar med
en svarsrad. Ledtrådarna i 2.674–2.680 pekar på uppgiftens eget första steg. Uppgiftstexterna och svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensregler-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensregler'
PROD = r'Potens av en produkt: \((ab)^n=a^n\cdot b^n\)'
POTPOT = r'Potens av en potens: \((x^a)^b=x^{a\cdot b}\)'
MULT = r'Multiplikation med samma bas: \(x^a\cdot x^b=x^{a+b}\)'
DIV = r'Division med samma bas: \(\frac{x^a}{x^b}=x^{a-b}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_172(g):
    return en(
        [li(PROD, mt(r'(2x^3)^2=2^2\cdot(x^3)^2')),
         li(POTPOT, mt(r'(x^3)^2=x^{3\cdot2}=x^6'), mt(r'2^2\cdot x^6=4x^6'))],
        r'\(4x^6\)')


def u_2_173(g):
    return en(
        [li(r'Kvadrera täljaren: \((ab)^n=a^n\cdot b^n\)', mt(r'(2x^3y^{-1})^2=2^2\cdot x^{3\cdot2}\cdot y^{-1\cdot2}'),
            mt(r'=4x^6y^{-2}')),
         li(r'Förkorta 4 och använd \(\frac{x^a}{x^b}=x^{a-b}\) för varje bas', mt(r'\frac{4x^6y^{-2}}{4x^2y^{-3}}=x^{6-2}y^{-2-(-3)}'),
            mt(r'=x^4y^1=x^4y'))],
        r'\(x^4y\)')


def u_2_174(g):
    return en(
        [li(r'Kvadrera parentesen: \((ab)^n=a^n\cdot b^n\)', mt(r'(3x^2y)^2=9x^4y^2')),
         li(MULT, mt(r'9x^4y^2\cdot x=9x^5y^2')),
         li(r'Förkorta 9 och använd \(\frac{x^a}{x^b}=x^{a-b}\)', mt(r'\frac{9x^5y^2}{9x^2y}=x^{5-2}y^{2-1}'),
            mt(r'=x^3y'))],
        r'\(x^3y\)')


def u_2_187(g):
    return en(
        [li(POTPOT, mt(r'(x^a)^3=x^{3a}')),
         li(r'Täljaren: \(x^{3a}\cdot x^2=x^{3a+2}\)', p('Exponenterna adderas vid multiplikation.')),
         li(DIV, mt(r'\frac{x^{3a+2}}{x^{a+4}}=x^{3a+2-(a+4)}'), mt(r'=x^{2a-2}')),
         li(r'Exponenterna ska vara lika: \(2a-2=8\)', mt(r'2a=10'), mt(r'a=5'))],
        r'\(a=5\)')


def u_2_189(g):
    return en(
        [li(r'Kubens volym är sidan upphöjd till 3: \((2x^n)^3\)', mt(r'(2x^n)^3=2^3\cdot x^{3n}'), mt(r'=8x^{3n}')),
         li(r'Jämför med \(8x^{12}\): exponenterna ska vara lika', mt(r'3n=12'), mt(r'n=4'))],
        r'\(n=4\)')


def u_2_192(g):
    return en(
        [li(DIV, mt(r'\frac{x^{2n+3}}{x^{n-1}}=x^{(2n+3)-(n-1)}'), mt(r'=x^{2n+3-n+1}'), mt(r'=x^{n+4}')),
         li(r'Exponenterna ska vara lika: \(n+4=10\)', mt(r'n=6'))],
        r'\(n=6\)')


def u_2_224(g):
    return en(
        [li('Dividera koefficienterna', mt(r'\frac{12}{3}=4')),
         li(DIV, mt(r'\frac{b^7}{b^2}=b^{7-2}=b^5'))],
        r'\(4b^5\)')


def u_2_526(g):
    return en(
        [li(MULT, mt(r'x^3\cdot x^5=x^{3+5}=x^8')),
         li(DIV, mt(r'\frac{x^8}{x^2}=x^{8-2}=x^6'))],
        r'\(x^6\)')


def u_2_674(g):
    return en(
        [li(POTPOT, mt(r'(x^a)^3=x^{3a}')),
         li(MULT, mt(r'x^{3a}\cdot x^5=x^{3a+5}')),
         li(DIV, mt(r'\frac{x^{3a+5}}{x^{a+1}}=x^{3a+5-(a+1)}'), mt(r'=x^{2a+4}')),
         li(r'Exponenterna ska vara lika: \(2a+4=16\)', mt(r'2a=12'), mt(r'a=6'))],
        r'\(a=6\)',
        ledtrad=r'Skriv vänsterledet som en enda potens av \(x\). Exponenten ska sedan vara 16.')


def u_2_675(g):
    return en(
        [li(r'Potens av en kvot: \(\left(\frac{a}{b}\right)^n=\frac{a^n}{b^n}\)',
            mt(r'\left(\frac{3x^4}{2y^2}\right)^2=\frac{9x^8}{4y^4}')),
         li('Multiplicera bråken och förkorta 9 och 4', mt(r'\frac{9x^8}{4y^4}\cdot\frac{4y^5}{9x^3}=\frac{x^8y^5}{y^4x^3}')),
         li(DIV, mt(r'x^{8-3}y^{5-4}=x^5y'))],
        r'\(x^5y\)',
        ledtrad=r'Kvadrera parentesen först: både täljaren och nämnaren ska kvadreras.')


def u_2_676(g):
    return en(
        [li(r'Division med samma bas för \(x\) och för \(y\)', mt(r'\frac{x^{-2}}{x^3}=x^{-2-3}=x^{-5}'),
            mt(r'\frac{y^4}{y^{-1}}=y^{4-(-1)}=y^5')),
         li(r'Negativ exponent: \(x^{-n}=\frac{1}{x^n}\)', mt(r'x^{-5}y^5=\frac{y^5}{x^5}'))],
        r'\(\frac{y^5}{x^5}\)',
        ledtrad=r'Subtrahera exponenterna för \(x\) och för \(y\) var för sig. Var noga med minustecknen.')


def u_2_677(g):
    return en(
        [li(r'Upphöj varje faktor till 3: \((x^a)^b=x^{a\cdot b}\)', mt(r'(a^2b^3)^3=a^{2\cdot3}b^{3\cdot3}'),
            mt(r'=a^6b^9')),
         li(DIV, mt(r'\frac{a^6b^9}{a^4b^5}=a^{6-4}b^{9-5}'), mt(r'=a^2b^4')),
         li(r'Dividera med \(ab\)', mt(r'\frac{a^2b^4}{ab}=a^{2-1}b^{4-1}'), mt(r'=ab^3'))],
        r'\(ab^3\)',
        ledtrad=r'Förenkla \((a^2b^3)^3\) först. Dividera sedan med \(a^4b^5\) och med \(ab\).')


def u_2_678(g):
    return en(
        [li(r'Division med samma bas för \(x\)', mt(r'\frac{x^{2a}}{x^{a-2}}=x^{2a-(a-2)}'), mt(r'=x^{a+2}')),
         li(r'Division med samma bas för \(y\)', mt(r'\frac{y^{b+3}}{y^2}=y^{b+3-2}'), mt(r'=y^{b+1}')),
         li(r'Exponenterna ska vara 7 och 5', mt(r'a+2=7'), mt(r'a=5'), mt(r'b+1=5'), mt(r'b=4'))],
        r'\(a=5\) och \(b=4\).',
        ledtrad=r'Förenkla \(x\)-potenserna och \(y\)-potenserna var för sig och jämför exponenterna med högerledet.')


def u_2_679(g):
    return en(
        [li(r'Sidan \(s\) upphöjd till 3 är volymen: \(s^3=27x^{15}\)', p(r'Vi söker ett uttryck som blir '
                                                                           r'\(27x^{15}\) när det upphöjs till 3.')),
         li(r'\(3^3=27\) och \((x^5)^3=x^{15}\)', mt(r's=3x^5')),
         li(r'Kontroll: \((ab)^n=a^n\cdot b^n\)', mt(r'(3x^5)^3=3^3\cdot x^{5\cdot3}'), mt(r'=27x^{15}'))],
        r'\(3x^5\) cm.',
        ledtrad=r'Vilket tal blir 27 upphöjt till 3? Vilken potens av \(x\) blir \(x^{15}\) upphöjd till 3?')


def u_2_680(g):
    return en(
        [li(r'Skriv båda baserna som potenser av 2: \(8=2^3\) och \(4=2^2\)', mt(r'8^{n+1}=(2^3)^{n+1}=2^{3n+3}'),
            mt(r'4^{2n-1}=(2^2)^{2n-1}=2^{4n-2}')),
         li(r'Samma bas: exponenterna ska vara lika', mt(r'3n+3=4n-2'), mt(r'3+2=4n-3n'), mt(r'n=5'))],
        r'\(n=5\)',
        ledtrad=r'Skriv både 8 och 4 som potenser av 2.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
