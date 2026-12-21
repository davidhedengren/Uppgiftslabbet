r"""Kvalitetslyft fas 5, Ma1: potensfunktioner, andra delen 2.407–2.611 (27 uppgifter, 2026-12-21).

Facit hade mallrubrikerna ”Sätt in x-värdet i funktionsuttrycket”, ”Gör samma sak i båda leden” och ”När x
multipliceras med t multipliceras Cxᵃ med tᵃ”, \Rightarrow-kedjor och flera saknade svarsrad (2.414, 2.416, 2.455).
2.526–2.530 hade samma ledtråd. I 2.413 och 2.416 var frågan svår att läsa (”När x multipliceras med 1,5 är det
ursprungliga värdet på y 20”); nu står först y-värdet och sedan förändringen, som i 2.415. 2.455 hade decimalkomma
utan {,} i formlerna. Gulliveruppgiften 2.546 har fått en del per fråga. Svaren är oförändrade. 2.600 lämnas orörd: facit
bestämdes vid felrapporten 2026-12-11 (`felrapporter-2026-12-11-0756.test.js`).

Kör: python3 tools/bygg-fas5-ma1-potensfunktioner-b-2026-12-21.py [--skriv]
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


def byt(text, *par):
    for o, n in par:
        assert text.count(o) == 1, o
        text = text.replace(o, n)
    return text


# ---------------------------------------------------------------- beräkna värden

def u_2_526(g):
    return en(g, [
        li(r'Sätt in \(x=3\)', mt(r'f(3)=2\cdot3^3')),
        li('Potensen räknas före multiplikationen', mt(r'3^3=27'), mt(r'2\cdot27=54')),
    ], r'\(f(3)=54\)', r'Räkna ut \(3^3\) först.')


def u_2_527(g):
    return en(g, [
        li(r'Sätt in \(x=4\)', mt(r'f(4)=5\cdot4^2')),
        li('Kvadrera 4 innan du multiplicerar med 5', mt(r'5\cdot16=80')),
    ], r'\(f(4)=80\)', 'Vad är 4 i kvadrat? Multiplicera sedan med 5.')


def u_2_528(g):
    return en(g, [
        li(r'Exponenten 0,5 betyder kvadratrot', mt(r'9^{0{,}5}=\sqrt{9}=3')),
        li('Multiplicera med 3', mt(r'g(9)=3\cdot3=9')),
    ], r'\(g(9)=9\)', r'Hur kan \(9^{0{,}5}\) skrivas med ett rottecken?')


def u_2_529(g):
    return en(g, [
        li(r'Minustecknet står utanför potensen', p(r'I \(-x^4\) är det bara \(x\) som upphöjs till 4.'),
           mt(r'f(-2)=-(-2)^4')),
        li(r'Ett jämnt antal negativa faktorer ger ett positivt tal', mt(r'(-2)^4=16'), mt(r'f(-2)=-16')),
    ], r'\(f(-2)=-16\)', r'Räkna ut \((-2)^4\) först. Minustecknet framför \(x^4\) tas med sist.')


def u_2_530(g):
    return en(g, [
        li(r'Sätt in \(r=5\) i \(A=\pi r^2\)', mt(r'A=\pi\cdot5^2=25\pi')),
        li(r'Räkna ut \(25\pi\)', mt(r'A\approx78{,}5'), p('Avrundat till hela kvadratcentimeter blir det 79 cm².')),
    ], 'Cirka 79 cm²', r'Kvadrera radien och multiplicera med \(\pi\).')


def u_2_607(g):
    return en(g, [
        li(r'Sätt in \(x=5\)', mt(r'f(5)=3\cdot5^2')),
        li('Kvadrera först', mt(r'3\cdot25=75')),
    ], r'\(f(5)=75\)')


def u_2_603(g):
    return en(g, [
        li(r'Exponenten 0,5 betyder kvadratroten ur \(L\)', mt(r'T=2\cdot1{,}44^{0{,}5}=2\cdot\sqrt{1{,}44}')),
        li(r'\(\sqrt{1{,}44}=1{,}2\) eftersom \(1{,}2\cdot1{,}2=1{,}44\)', mt(r'T=2\cdot1{,}2=2{,}4')),
    ], '2,4 s')


def u_2_605(g):
    return en(g, [
        li(r'Sätt in \(v=90\)', mt(r's=0{,}006\cdot90^2')),
        li('Kvadrera farten först', mt(r'90^2=8\,100'), mt(r's=0{,}006\cdot8\,100=48{,}6')),
    ], '48,6 m')


def u_2_610(g):
    return en(g, [
        li(r'Sätt in \(x=8\) slangar', mt(r'f(8)=60\cdot8^{-1}')),
        li(r'Exponenten \(-1\) betyder att man delar', mt(r'f(8)=\dfrac{60}{8}=7{,}5'),
           p('Fler slangar ger kortare tid, precis som en negativ exponent ska ge.')),
    ], '7,5 minuter')


def u_2_611(g):
    return en(g, [
        li(r'Sätt in \(m=16\)', mt(r'P=70\cdot16^{0{,}75}')),
        li(r'Räkna ut \(16^{0{,}75}\)', p(r'Med räknaren, eller så här: \(16^{0{,}75}=16^{0{,}5}\cdot16^{0{,}25}\).'),
           mt(r'16^{0{,}5}\cdot16^{0{,}25}=4\cdot2=8')),
        li('Multiplicera med 70', mt(r'P=70\cdot8=560'), p('Kurvan visar också ungefär 560 kcal vid 16 kg.')),
    ], '560 kcal')


# ---------------------------------------------------------------- bestämma konstanten

def u_2_531(g):
    return en(g, [
        li(r'Sätt in \(x=2\) och \(f(2)=12\)', mt(r'a\cdot2^2=12'), mt(r'4a=12')),
        li('Dela med 4', mt(r'a=3')),
    ], r'\(a=3\)', r'Skriv \(f(2)\) med \(a\). Vad är \(2^2\)?', t=byt(g['t'], ('Bestäm a.', r'Bestäm \(a\).')))


def u_2_602(g):
    return en(g, [
        li(r'Läs av punkten \((2,\ 20)\) på kurvan', mt(r'a\cdot2^2=20'), mt(r'4a=20')),
        li('Dela med 4', mt(r'a=5')),
        li(r'Kontroll vid \(x=3\)', mt(r'5\cdot3^2=45'), p(r'Kurvan slutar vid 45, så det stämmer.')),
    ], r'\(a=5\)')


def u_2_606(g):
    return en(g, [
        li(r'\((1,\ 5)\) ger \(C\) direkt, eftersom \(1^n=1\)', mt(r'C\cdot1^n=5'), mt(r'C=5')),
        li(r'\((2,\ 40)\) ger exponenten', mt(r'5\cdot2^n=40'), mt(r'2^n=8'), mt(r'n=3')),
        li(r'Sätt in \(x=3\) i \(y=5x^3\)', mt(r'y=5\cdot3^3=5\cdot27=135')),
    ], r'\(y=135\)')


def u_2_601(g):
    return en(g, [
        li(r'Pröva punkterna i \(y=2x^3\)', mt(r'2\cdot1^3=2'), mt(r'2\cdot2^3=16'), p('Båda punkterna stämmer.')),
        li('De andra alternativen',
           p(r'\(y=2x^2\) ger 8 när \(x=2\), och \(y=8x\) ger 8 när \(x=1\). \(y=2\cdot4^x\) ger 2 när \(x=0\), så '
             r'den går inte genom origo.')),
    ], r'\(y=2x^3\)')


# ---------------------------------------------------------------- förändring när x multipliceras

def u_2_407(g):
    return en(g, [
        li('Arean följer längdskalan i kvadrat', mt(r'3^2=9'),
           p('En kvadrat med tre gånger så lång sida rymmer 3 · 3 = 9 av de små kvadraterna.')),
    ], '9 gånger')


def u_2_408(g):
    return en(g, [
        li('Volymen följer längdskalan i kubik', mt(r'\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}=0{,}125')),
        li('Skriv andelen i procent', mt(r'0{,}125=12{,}5\ \%')),
    ], r'\(\dfrac{1}{8}\), alltså 12,5 %')


def u_2_454(g):
    return en(g, [
        li('Volymen följer kanten i kubik', mt(r'k^3=27')),
        li('Vilket tal upphöjt till 3 blir 27?', mt(r'3\cdot3\cdot3=27'), mt(r'k=3')),
    ], '3 gånger')


def u_2_604(g):
    return en(g, [
        li('Massan följer volymen, och volymen följer kanten i kubik', mt(r'3^3=27'),
           p('Den stora lådan rymmer 27 små lådor: 3 i längd, 3 i bredd och 3 i höjd.')),
    ], '27 gånger')


def u_2_608(g):
    return en(g, [
        li('Arean följer diametern i kvadrat', mt(r'\left(\dfrac{40}{30}\right)^2=\dfrac{16}{9}\approx1{,}78')),
        li('Kontroll med areaformeln', mt(r'\dfrac{\pi\cdot20^2}{\pi\cdot15^2}=\dfrac{400}{225}\approx1{,}78')),
    ], 'Cirka 1,78 gånger')


def u_2_609(g):
    return en(g, [
        li('Vindhastighetens faktor', mt(r'\dfrac{9}{6}=1{,}5')),
        li('Effekten följer vindhastigheten i kubik', mt(r'1{,}5^3=3{,}375')),
    ], '3,375 gånger')


def u_2_413(g):
    return en(g, [
        li('Exponenten 2: kvadrera faktorn 1,5', mt(r'1{,}5^2=2{,}25')),
        li(r'Multiplicera det gamla \(y\)-värdet', mt(r'20\cdot2{,}25=45')),
    ], r'\(y=45\)', r'Hur många gånger större blir \(y\) när \(x\) multipliceras med 1,5?',
        t=byt(g['t'], (r'När \(x\) multipliceras med 1,5 är det ursprungliga värdet på \(y\) 20.',
                       r'För ett visst \(x\)-värde är \(y=20\). Sedan multipliceras \(x\) med 1,5.')))


def u_2_414(g):
    return en(g, [
        li(r'När \(x\) fördubblas multipliceras \(y\) med \(2^3\)', mt(r'2^3=8')),
        li('Gå baklänges: dela med 8', mt(r'\dfrac{32}{8}=4'), mt(r'4\cdot8=32')),
    ], r'\(y=4\)')


def u_2_415(g):
    return en(g, [
        li(r'Exponenten 0,5: faktorn blir \(4^{0{,}5}\)', mt(r'4^{0{,}5}=\sqrt{4}=2')),
        li(r'Det nya \(y\)-värdet är dubbelt så stort', mt(r'2\cdot9=18')),
    ], r'\(y=18\)')


def u_2_416(g):
    return en(g, [
        li(r'Exponenten \(-1\): faktorn blir \(3^{-1}\)', mt(r'3^{-1}=\dfrac{1}{3}')),
        li(r'Det nya \(y\)-värdet är en tredjedel så stort', mt(r'30\cdot\dfrac{1}{3}=10'),
           p(r'Med en negativ exponent minskar \(y\) när \(x\) ökar.')),
    ], r'\(y=10\)', ledtrad=None,
        t=byt(g['t'], (r'När \(x\) multipliceras med 3 är det ursprungliga värdet på \(y\) 30.',
                       r'För ett visst \(x\)-värde är \(y=30\). Sedan multipliceras \(x\) med 3.')))


def u_2_455(g):
    return en(g, [
        li('Fartens förändringsfaktor', mt(r'\dfrac{105}{70}=1{,}5')),
        li(r'Luftmotståndet följer farten i kvadrat: \(F=k\cdot v^2\)', mt(r'1{,}5^2=2{,}25')),
        li('Jämför med 1', mt(r'2{,}25=1+1{,}25'), p('1,25 = 125 %. Luftmotståndet ökar med 125 %.')),
    ], '125 %')


def u_2_545(g):
    return en(g, [
        li(r'Bromssträckan är \(s=k\cdot v^2\)', p('Vid dubbel bromssträcka gäller'),
           mt(r'k\cdot v^2=2\cdot k\cdot50^2')),
        li(r'Dela med \(k\)', p(r'Konstanten \(k\) försvinner, så bromssträckan 14 m behövs inte.'),
           mt(r'v^2=2\cdot50^2=5\,000')),
        li('Hastigheten är positiv', mt(r'v=\sqrt{5\,000}\approx70{,}7')),
        li('Rimligt',
           p('Farten ökar med ungefär 41 %, och bromssträckan fördubblas. Vid 100 km/h, dubbla farten, blir '
             'bromssträckan fyra gånger så lång.')),
    ], 'Cirka 70,7 km/h')


def u_2_546(g):
    return delar(g, (
        [li('Längdskalan är 12', p('Gulliver är 12 gånger så lång som en lilliputian i alla riktningar.')),
         li('Volymen följer längdskalan i kubik', mt(r'12^3=1\,728'),
            p('I boken får Gulliver just 1 728 portioner.'))],
        '1 728 portioner'), (
        [li('Ytan följer längdskalan i kvadrat', mt(r'12^2=144')),
         li('Modellvalet spelar stor roll',
            p('Svaren skiljer sig mer än tio gånger. Man måste alltså fundera på vad matbehovet egentligen beror '
              'på.'))],
        '144 portioner'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
