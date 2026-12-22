r"""Kvalitetslyft fas 5, Ma2c: potensregler, andra delen 2.682–2.691 (10 uppgifter på nivå 4–5, 2026-12-22).

Facit var korta stycken utan rubriker, med ”Alltså”, ”Därmed” och ⇒. Flera slutade mitt i en mening (”och”, ”Därför”)
före svarsraden. Alla tio hade samma allmänna ledtråd (”Försök först skriva om uttrycken …”). Nu skriver varje
facit ut potenslagen i rubriken, tar en lag per steg och visar tricket i rubriken när uppgiften bygger på ett: att
dela eller multiplicera de givna sambanden (2.686, 2.689, 2.691) eller att skriva om med det givna \(x^3\) (2.684).
Ledtrådarna pekar på uppgiftens eget första steg. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensregler-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensregler'
POTPOT = r'Potens av en potens: \((x^a)^b=x^{a\cdot b}\)'
DIV = r'Division med samma bas: \(\frac{x^a}{x^b}=x^{a-b}\)'
MULT = r'Multiplikation med samma bas: \(x^a\cdot x^b=x^{a+b}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_682(g):
    return en(
        [li(POTPOT, mt(r'(x^{a+1})^2=x^{2(a+1)}=x^{2a+2}')),
         li(DIV, mt(r'\frac{x^{2a+2}}{x^{3-a}}=x^{2a+2-(3-a)}'), mt(r'=x^{3a-1}')),
         li(r'Exponenterna ska vara lika: \(3a-1=12\)', mt(r'3a=13'), mt(r'a=\frac{13}{3}'))],
        r'\(a=\frac{13}{3}\)',
        ledtrad=r'Skriv vänsterledet som en enda potens av \(x\). Var noga med minustecknet framför \((3-a)\).')


def u_2_683(g):
    return en(
        [li(r'Kvadrera parentesen: \((ab)^n=a^n\cdot b^n\)', mt(r'(2x^3y^{-2})^2=4x^6y^{-4}')),
         li(r'Täljaren: \(x^a\cdot x^b=x^{a+b}\)', mt(r'4x^6y^{-4}\cdot3x^{-1}y^4=12x^{6-1}y^{-4+4}'),
            mt(r'=12x^5y^0=12x^5')),
         li(DIV, mt(r'\frac{12x^5}{6x^2y^{-1}}=2x^{5-2}y^{0-(-1)}'), mt(r'=2x^3y'))],
        r'\(2x^3y\)',
        ledtrad=r'Förenkla täljaren först. Kom ihåg att \(y^0=1\).')


def u_2_684(g):
    return en(
        [li(r'Skriv \(x^9\) och \(x^6\) med \(x^3\): \((x^a)^b=x^{a\cdot b}\)', mt(r'x^9=(x^3)^3'), mt(r'x^6=(x^3)^2'),
            p(r'Då behöver vi inte bestämma \(x\).')),
         li(r'Sätt in \(x^3=5\)', mt(r'x^9=5^3=125'), mt(r'x^6=5^2=25'), mt(r'x^9+x^6=125+25=150'))],
        r'\(x^9+x^6=150\)',
        ledtrad=r'Skriv \(x^9\) och \(x^6\) som potenser av \(x^3\).')


def u_2_685(g):
    return en(
        [li(r'Upphöj båda leden till \(\frac{2}{3}\): \((x^a)^b=x^{a\cdot b}\)',
            mt(r'\left(x^{3/2}\right)^{2/3}=64^{2/3}'), mt(r'x=64^{2/3}')),
         li(r'\(64^{2/3}=\left(64^{1/3}\right)^2\) och \(4^3=64\)', mt(r'64^{1/3}=4'), mt(r'x=4^2=16'))],
        r'\(x=16\)',
        ledtrad=r'Med vilken exponent ska du upphöja båda leden för att få \(x^1\)?')


def u_2_686(g):
    return en(
        [li(r'Dela det andra sambandet med det första: \(\frac{x^a}{x^b}=x^{a-b}\)',
            mt(r'\frac{x^{a+2}}{x^a}=\frac{72}{8}'), mt(r'x^2=9')),
         li(r'\(x\) är positivt', mt(r'x=3')),
         li(r'Sätt in \(x=3\) i \(x^a=8\)', mt(r'3^a=8'), p('Ekvationen löses med logaritmer.'),
            mt(r'a=\frac{\lg8}{\lg3}'))],
        r'\(x=3\) och \(a=\frac{\lg8}{\lg3}\).',
        ledtrad=r'Dividera \(x^{a+2}=72\) med \(x^a=8\). Vad blir kvar av \(x\)?')


def u_2_687(g):
    return en(
        [li(r'Skriv roten som en potens: \(\sqrt{x}=x^{1/2}\)', mt(r'(x^a)^3\cdot x^{1/2}=x^{3a}\cdot x^{1/2}')),
         li(MULT, mt(r'x^{3a}\cdot x^{1/2}=x^{3a+\frac{1}{2}}')),
         li(r'Exponenterna ska vara lika: \(3a+\frac{1}{2}=\frac{17}{2}\)', mt(r'3a=\frac{16}{2}=8'),
            mt(r'a=\frac{8}{3}'))],
        r'\(a=\frac83\)',
        ledtrad=r'Skriv \(\sqrt{x}\) som en potens av \(x\).')


def u_2_688(g):
    return en(
        [li(r'Kvadratens sida \(s\): \(s^2=16x^{10}\)', p(r'\(4^2=16\) och \((x^5)^2=x^{10}\).'), mt(r's=4x^5')),
         li(r'Kubens volym: \(V=s^3\)', mt(r'V=(4x^5)^3=4^3\cdot x^{5\cdot3}'), mt(r'=64x^{15}'))],
        r'\(64x^{15}\)',
        ledtrad=r'Bestäm först kvadratens sida. Vad blir \(16x^{10}\) om man drar roten ur det?')


def u_2_689(g):
    return en(
        [li(r'Multiplicera de två sambanden: \(x^a\cdot x^b=x^{a+b}\)', mt(r'(a^2b^3)(a^3b^2)=12\cdot18'),
            p(r'Vänsterledet blir \(a^{2+3}b^{3+2}\).')),
         li(r'Räkna ut \(a^5b^5\)', mt(r'a^5b^5=216'), p(r'Vi behöver inte bestämma \(a\) och \(b\) var för sig.'))],
        r'\(216\)',
        ledtrad=r'Vad blir \(a^2b^3\cdot a^3b^2\)? Jämför med det du ska bestämma.')


def u_2_690(g):
    return en(
        [li(r'Upphöj båda leden i \(a^3=b^2\) till \(\frac{1}{2}\)', mt(r'(a^3)^{1/2}=(b^2)^{1/2}'),
            p(r'\(a\) och \(b\) är positiva, så det går bra.')),
         li(POTPOT, mt(r'a^{3/2}=b')),
         li(r'Jämför med \(a^k=b\)', mt(r'k=\frac{3}{2}'))],
        r'\(k=\frac32\)',
        ledtrad=r'Med vilken exponent ska du upphöja båda leden i \(a^3=b^2\) för att få \(b\) ensamt?')


def u_2_691(g):
    return en(
        [li(r'Dela det första sambandet med det andra: \(\frac{x^a}{x^b}=x^{a-b}\)',
            mt(r'\frac{x^2y^3}{x^3y^2}=\frac{108}{72}'), mt(r'\frac{y}{x}=\frac{3}{2}'), mt(r'y=\frac{3}{2}x')),
         li(r'Sätt in \(y=\frac{3}{2}x\) i \(x^3y^2=72\)', mt(r'x^3\cdot\frac{9}{4}x^2=72'), mt(r'x^5=32')),
         li(r'\(2^5=32\)', mt(r'x=2'), mt(r'y=\frac{3}{2}\cdot2=3'))],
        r'\(x=2,\ y=3\)',
        ledtrad='Dividera det ena sambandet med det andra. Då blir bara en kvot kvar.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
