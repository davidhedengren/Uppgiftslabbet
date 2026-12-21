r"""Kvalitetslyft fas 5, Ma1: potensfunktioner, första delen 2.10–2.365 (26 uppgifter, 2026-12-21).

Facit hade ”Nyckelidé:”, ”Steg 1:”, \Rightarrow- och \qquad-kedjor och mallrubriker som ”Sätt in x-värdet i
funktionsuttrycket”, ”Gör samma sak i båda leden”, ”Sätt in punkten” och ”När x multipliceras med t multipliceras
Cxᵃ med tᵃ”. Flera facit saknade svarsrad (2.353, 2.354, 2.360), och i 2.199 stod kontrollen efter svaret.
Delkorten i 2.194 och 2.195 hade samma ledtråd och facit utan rubriker, och 2.350 och 2.352 hade samma ledtråd.
2.356 kallade Tilde ”eleven”. Flervalet 2.40 förklarar nu båda alternativen. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-potensfunktioner-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'potensfunktioner'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
LIKA = re.compile(r'(?<![\w\\-])([xyr]) ?= ?(−?\d+)(?![\d,])')


def mb(t):
    """x = 3 och ensamma bokstäver x och y i löptext blir matematik."""
    def text(b):
        b = LIKA.sub(lambda m: r'\({}={}\)'.format(m[1], m[2].replace('−', '-')), b)
        return ''.join(c if BITAR.fullmatch(c) else re.sub(r'(?<![\w\\-])([xy])(?!\w)', r'\\(\1\\)', c)
                       for c in BITAR.split(b))
    return ''.join(b if BITAR.fullmatch(b) else text(b) for b in BITAR.split(t))


def texter(g, ledtrad=True):
    falt = ('t', 'spelIntro', 'ledtrad') if ledtrad else ('t', 'spelIntro')
    ut = {k: mb(g[k]) for k in falt if g.get(k) and mb(g[k]) != g[k]}
    if g.get('spelDelar'):
        ut['delar'] = [{'t': mb(d['t'])} if mb(d['t']) != d['t'] else {} for d in g['spelDelar']]
    return ut


def en(g, steg, svar, ledtrad=None, **ovr):
    tx = texter(g, ledtrad is None)
    if 't' in ovr:
        tx.pop('t', None)
    return sla_ihop(enkel(steg, svar, ledtrad=ledtrad, **ovr), tx)


def delar(g, *d):
    return sla_ihop(delf(g, *d), texter(g, not g.get('spelDelar')))


# ---------------------------------------------------------------- känna igen en potensfunktion

def u_2_10(g):
    return en(g, [
        li(r'En potensfunktion har formen \(y=C\cdot x^a\)',
           p('Variabeln står i basen, och exponenten är ett bestämt tal.')),
        li(r'Jämför \(A=\pi r^2\) med formen', p(r'Variabeln är \(r\), konstanten är \(C=\pi\) och exponenten är 2.'),
           p('Exponenten ändras inte när radien ändras, så arean är en potensfunktion av radien.')),
    ], r'\(A=\pi r^2\) har formen \(C\cdot r^a\) med \(C=\pi\) och \(a=2\), så det är en potensfunktion av \(r\).')


def u_2_40(g):
    return en(g, [
        li(r'I \(y=4x^2\) står \(x\) i basen', p('Exponenten 2 är ett bestämt tal, så det är en potensfunktion.')),
        li(r'I \(y=4\cdot2^x\) står \(x\) i exponenten', p('Det är en exponentialfunktion.')),
    ], r'\(y=4x^2\)')


def u_2_197(g):
    return en(g, [
        li(r'Jämför med potensfunktionens form \(y=C\cdot x^a\)',
           p(r'I \(y=2{,}5x^3\) står \(x\) i basen, och exponenten 3 är ett bestämt tal. Konstanten är \(C=2{,}5\).')),
        li('Inte linjär och inte exponentiell',
           p(r'En linjär modell har \(x\) bara i första graden, och en exponentiell modell har \(x\) i exponenten.')),
    ], 'Potensmodell')


def u_2_195(g):
    return delar(g, (
        [li(r'\(x\) står i basen och exponenten 4 är ett bestämt tal', p(r'\(y=3x^4\) har formen \(y=C\cdot x^a\).'))],
        'Potensfunktion', r'Står \(x\) i basen eller i exponenten?'), (
        [li(r'\(x\) står i exponenten', p(r'\(y=3\cdot4^x\) har formen \(y=C\cdot a^x\) med startvärdet 3 och '
                                          r'förändringsfaktorn 4.'))],
        'Exponentialfunktion', r'Var står \(x\) i \(3\cdot4^x\)?'), (
        [li(r'\(x\) står bara i första graden', p(r'\(y=4x+3\) har formen \(y=kx+m\) med \(k=4\) och \(m=3\).'))],
        'Linjär funktion', r'Jämför med \(y=kx+m\).'))


# ---------------------------------------------------------------- beräkna värden

def u_2_350(g):
    return en(g, [
        li(r'Sätt in \(x=3\) i \(f(x)=2x^2\)', mt(r'f(3)=2\cdot3^2')),
        li('Kvadrera först, multiplicera sedan', mt(r'2\cdot9=18')),
    ], r'\(f(3)=18\)', r'Räkna ut \(3^2\) innan du multiplicerar med 2.')


def u_2_352(g):
    return en(g, [
        li(r'Sätt in \(x=6\) i \(f(x)=0{,}5x^2\)', mt(r'f(6)=0{,}5\cdot6^2')),
        li(r'\(0{,}5\cdot36\) är hälften av 36', mt(r'0{,}5\cdot36=18')),
    ], r'\(f(6)=18\)', r'Kvadrera 6. Att multiplicera med 0,5 är att ta hälften.')


def u_2_353(g):
    return en(g, [
        li(r'Exponenten 0,5 betyder kvadratrot', mt(r'16^{0{,}5}=\sqrt{16}=4')),
        li(r'Multiplicera med 4', mt(r'f(16)=4\cdot4=16')),
    ], r'\(f(16)=16\)')


def u_2_354(g):
    return en(g, [
        li(r'Exponenten \(-1\) ger det omvända talet', mt(r'8^{-1}=\dfrac{1}{8}')),
        li('Multiplicera med 2', mt(r'f(8)=2\cdot\dfrac{1}{8}=\dfrac{2}{8}=0{,}25')),
    ], r'\(f(8)=0{,}25\)')


def u_2_356(g):
    return en(g, [
        li('Tilde har glömt exponenten 2',
           p(r'I \(1{,}5x^2\) är det bara \(x\) som kvadreras. Tilde har räknat \(1{,}5\cdot4\) i stället för '
             r'\(1{,}5\cdot4^2\).')),
        li('Kvadrera 4 först', mt(r'f(4)=1{,}5\cdot4^2'), mt(r'f(4)=1{,}5\cdot16=24')),
    ], r'\(f(4)=24\)')


def u_2_351(g):
    return en(g, [
        li(r'Räkna ut båda värdena', mt(r'f(4)=3\cdot4^2=48'), mt(r'f(2)=3\cdot2^2=12')),
        li('”Hur många gånger större” är en kvot', mt(r'\dfrac{f(4)}{f(2)}=\dfrac{48}{12}=4')),
        li('Samma sak utan att räkna ut värdena',
           p(r'\(x\) fördubblas från 2 till 4, och då blir \(x^2\) \(2^2=4\) gånger så stort.')),
    ], '4 gånger')


# ---------------------------------------------------------------- lösa ut x eller konstanten

def u_2_355(g):
    return en(g, [
        li(r'Sätt \(5x^3=40\) och dela med 5', mt(r'5x^3=40'), mt(r'x^3=8')),
        li('Vilket tal upphöjt till 3 blir 8?', mt(r'x=\sqrt[3]{8}=2'), mt(r'5\cdot2^3=5\cdot8=40')),
    ], r'\(x=2\)')


def u_2_357(g):
    return en(g, [
        li(r'Skriv \(x^{-1}\) som ett bråk', mt(r'\dfrac{12}{x}=3')),
        li(r'Multiplicera båda leden med \(x\)', mt(r'12=3x'), mt(r'x=4')),
        li('Kontroll', mt(r'\dfrac{12}{4}=3')),
    ], r'\(x=4\)')


def u_2_358(g):
    return en(g, [
        li(r'Punkten \((3,\ 40)\) ger \(x=3\) och \(f(x)=40\)', mt(r'a\cdot3^2=40'), mt(r'9a=40')),
        li('Dela med 9', mt(r'a=\dfrac{40}{9}\approx4{,}44')),
    ], r'\(a\approx4{,}44\)', r'Sätt in \(x=3\) och \(f(x)=40\) i \(f(x)=ax^2\).')


def u_2_359(g):
    return en(g, [
        li(r'Punkten \((2,\ 36)\) ger \(x=2\) och \(f(x)=36\)', mt(r'a\cdot2^3=36'), mt(r'8a=36')),
        li('Dela med 8', mt(r'a=\dfrac{36}{8}=4{,}5')),
    ], r'\(a=4{,}5\)')


def u_2_361(g):
    return en(g, [
        li(r'Punkten \((4,\ 8)\) ger \(x=4\) och \(f(x)=8\)', mt(r'a\cdot4^{0{,}5}=8')),
        li(r'\(4^{0{,}5}=\sqrt{4}=2\)', mt(r'2a=8'), mt(r'a=4')),
    ], r'\(a=4\)')


def u_2_360(g):
    return en(g, [
        li(r'Bestäm \(a\) med \(f(2)=12\)', mt(r'a\cdot2^2=12'), mt(r'a=3')),
        li(r'Sätt in \(x=6\)', mt(r'f(6)=3\cdot6^2=3\cdot36=108')),
        li(r'Alternativ: \(x\) tredubblas från 2 till 6',
           p(r'Då blir \(x^2\) \(3^2=9\) gånger så stort.'), mt(r'12\cdot9=108')),
    ], r'\(f(6)=108\)', r'Bestäm först \(a\), eller tänk på vad som händer med \(x^2\) när \(x\) tredubblas.')


def u_2_199(g):
    return en(g, [
        li(r'Dela de två ekvationerna så att \(C\) försvinner',
           mt(r'\dfrac{C\cdot4^n}{C\cdot2^n}=\dfrac{96}{24}'), mt(r'\left(\dfrac{4}{2}\right)^n=4'), mt(r'2^n=4')),
        li('Vilken exponent ger 4?', mt(r'n=2')),
        li(r'Sätt in \(n=2\) och punkten \((2,\ 24)\)', mt(r'C\cdot2^2=24'), mt(r'C=6')),
        li(r'Kontroll med \((4,\ 96)\)', mt(r'6\cdot4^2=6\cdot16=96')),
    ], r'\(C=6\) och \(n=2\), alltså \(y=6x^2\).')


# ---------------------------------------------------------------- vad händer när x multipliceras

def u_2_196(g):
    return en(g, [
        li(r'Ersätt \(x\) med \(3x\)', mt(r'4\cdot(3x)^2=4\cdot9x^2')),
        li(r'Jämför med \(y=4x^2\)', mt(r'4\cdot9x^2=9\cdot4x^2=9y'),
           p(r'Det gäller för alla \(x\), eftersom faktorn 9 kommer från exponenten och inte från något visst värde.')),
    ], r'\(y\) blir 9 gånger så stort.')


def u_2_198(g):
    return en(g, [
        li(r'Ersätt \(x\) med \(2x\)', mt(r'5\cdot(2x)^{1{,}5}=2^{1{,}5}\cdot5x^{1{,}5}')),
        li(r'Faktorn är \(2^{1{,}5}\)', mt(r'2^{1{,}5}\approx2{,}83')),
    ], 'Cirka 2,83 gånger')


def u_2_362(g):
    return en(g, [
        li(r'Exponenten 2: \(y\) multipliceras med faktorn i kvadrat', mt(r'C\cdot(2x)^2=2^2\cdot Cx^2'),
           mt(r'2^2=4')),
    ], '4')


def u_2_363(g):
    return en(g, [
        li(r'Exponenten 3: \(y\) multipliceras med faktorn upphöjd till 3', mt(r'C\cdot(2x)^3=2^3\cdot Cx^3'),
           mt(r'2^3=8')),
    ], '8', r'Ersätt \(x\) med \(2x\). Vad blir \((2x)^3\)?')


def u_2_364(g):
    return en(g, [
        li(r'Exponenten 0,5: \(y\) multipliceras med kvadratroten ur faktorn',
           mt(r'C\cdot(4x)^{0{,}5}=4^{0{,}5}\cdot Cx^{0{,}5}'), mt(r'4^{0{,}5}=\sqrt{4}=2')),
        li('Rimligt', p(r'\(y\) växer långsammare än \(x\): \(x\) blir 4 gånger så stort, men \(y\) bara 2 gånger.')),
    ], '2', r'Vad är \(4^{0{,}5}\)?')


def u_2_365(g):
    return en(g, [
        li(r'Exponenten 2: kvadrera faktorn 1,5', mt(r'C\cdot(1{,}5x)^2=1{,}5^2\cdot Cx^2'), mt(r'1{,}5^2=2{,}25')),
    ], '2,25')


# ---------------------------------------------------------------- deluppgifter

def u_2_41(g):
    return delar(g, (
        [li(r'Sätt in \(r=5\) i \(A=\pi r^2\)', mt(r'A=\pi\cdot5^2=25\pi'), mt(r'A\approx78{,}5'))],
        'Cirka 78,5 cm²'), (
        [li(r'Sätt \(\pi r^2=200\) och dela med \(\pi\)', mt(r'r^2=\dfrac{200}{\pi}\approx63{,}66')),
         li('Radien är positiv', mt(r'r=\sqrt{63{,}66}\approx7{,}98'))],
        'Cirka 7,98 cm'), (
        [li(r'Ersätt \(r\) med \(2r\)', mt(r'\pi\cdot(2r)^2=\pi\cdot4r^2=4\cdot\pi r^2'),
            p(r'Exponenten 2 gör att faktorn 2 blir \(2^2=4\).'))],
        '4 gånger större'))


def u_2_42(g):
    return delar(g, (
        [li(r'Sätt in \(x=2\)', mt(r'y=2\cdot2^3=2\cdot8=16'))],
        r'\(y=16\)'), (
        [li(r'Sätt in \(x=3\)', mt(r'y=2\cdot3^3=2\cdot27=54'))],
        r'\(y=54\)'), (
        [li(r'Sätt \(2x^3=250\) och dela med 2', mt(r'x^3=125')),
         li('Vilket tal upphöjt till 3 blir 125?', mt(r'x=\sqrt[3]{125}=5'), mt(r'2\cdot5^3=2\cdot125=250'))],
        r'\(x=5\)'))


def u_2_194(g):
    return delar(g, (
        [li(r'Sätt in \(s=4\) i \(V=s^3\)', mt(r'V=4^3=4\cdot4\cdot4=64'))],
        '64 cm³', r'Räkna ut \(4^3\).'), (
        [li('Vilket tal upphöjt till 3 blir 343?', mt(r's^3=343'), mt(r's=\sqrt[3]{343}=7')),
         li('Kontroll', mt(r'7\cdot7\cdot7=343'))],
        '7 cm', 'Pröva heltal: vilket tal gånger sig självt tre gånger blir 343?'), (
        [li(r'Ersätt \(s\) med \(2s\)', mt(r'(2s)^3=2^3\cdot s^3=8s^3'),
            p(r'Kubens kant blir dubbelt så lång åt alla tre håll, så volymen blir \(2\cdot2\cdot2=8\) gånger så stor.'))],
        '8 gånger så stor', r'Jämför \((2s)^3\) med \(s^3\).'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
