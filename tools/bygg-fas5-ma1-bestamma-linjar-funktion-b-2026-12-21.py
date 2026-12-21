r"""Kvalitetslyft fas 5, Ma1: bestamma_linjar_funktion, andra delen 2.216–2.491 (40 uppgifter, 2026-12-21).

Som i första delen var de flesta facit löpande text med ”Steg 1:”, ”Nyckelidé:” och \Rightarrow-kedjor. 2.486–2.491
hade samma ledtråd tre och tre, 2.220 en allmän ledtråd om två punkter och 2.488 en svarsrad med hela funktionen
fast frågan gällde k och m. Nu är alla facit steglistor enligt agent/FACITMALL.md med regeln i rubriken och egna
ledtrådar. Flervalen 2.381 och 2.385 förklarar i facit varför de andra alternativen är fel. 2.216 har fått ett
sammanhang (en vattentank), 2.217 har \gt i stället för &gt; och villkoren i 2.220 står i löptexten i stället för
på en bred rad med \qquad. De sex uppgifter som omarbetades 2026-12-18 (2.384, 2.386, 2.387, 2.388, 2.390, 2.433)
får bara x, y, k och m som matematik i text, rubriker och ledtrådar. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-bestamma-linjar-funktion-b-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'bestamma_linjar_funktion'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'
K2P = r'\(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
LUTN = r'Lutningen: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
PUNKT = re.compile(r'\((−?\d+), (−?\d+)\)')
LIKA = re.compile(r'(?<![\w\\-])([kmxy]) ?= ?(−?\d+)(?![\d,])')
FUNK = re.compile(r'(?<![\w\\])([fhKTV])\(([xt])\)')


def mb(t):
    """Punkter, f(x), x = 7 och ensamma bokstäver k, m, x och y i löptext blir matematik."""
    def text(b):
        b = PUNKT.sub(lambda m: r'\(({},{})\)'.format(m[1].replace('−', '-'), m[2].replace('−', '-')), b)
        b = FUNK.sub(r'\\(\1(\2)\\)', b)
        b = LIKA.sub(lambda m: r'\({}={}\)'.format(m[1], m[2].replace('−', '-')), b)
        return ''.join(c if BITAR.fullmatch(c) else re.sub(r'(?<![\w\\-])([kmxy])(?!\w)', r'\\(\1\\)', c)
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


def xy(g):
    """Uppgifter som omarbetades 2026-12-18: bara bokstäver och likheter i löptexten blir matematik, även i facit."""
    assert g.get('ändrad') == '2026-12-18-xy', g['id']
    ut = texter(g)
    if mb(g['s']) != g['s']:
        ut['s'] = mb(g['s'])
    assert ut, g['id']
    return ut


# ---------------------------------------------------------------- två punkter och villkor

def u_2_216(g):
    return en(g, [
        li('Tanken fylls med 24 liter på 6 minuter', mt(r'k=\dfrac{58-34}{8-2}=\dfrac{24}{6}=4'),
           p('Det rinner in 4 liter per minut.')),
        li(r'Sätt in \((2,34)\) i \(y=4x+m\)', mt(r'34=4\cdot2+m'), mt(r'34=8+m'), mt(r'm=26'),
           p('Tanken innehöll alltså 26 liter när slangen sattes på.')),
        li(r'Sätt in \(x=20\) i \(y=4x+26\)', mt(r'y=4\cdot20+26=106')),
    ], r'\(y=4x+26\). Efter 20 minuter innehåller tanken 106 liter.',
        'Hur många liter rinner in per minut mellan minut 2 och minut 8?',
        t=p(r'En vattentank fylls med en slang. Efter 2 minuter innehåller tanken 34 liter och efter 8 minuter 58 liter. '
            r'Antag att vattenmängden \(y\) liter ökar linjärt med tiden \(x\) minuter.')
        + p(r'Bestäm \(y\) som funktion av \(x\) och beräkna hur mycket vatten tanken innehåller efter 20 minuter.'))


def u_2_217(g):
    assert g['t'].count('&gt;') == 1, g['id']
    return en(g, [
        li(r'Sätt in \(f(x)=kx+m\) i \(f\) en gång till', mt(r'f(f(x))=k(kx+m)+m'), mt(r'f(f(x))=k^2x+km+m')),
        li(r'Talen framför \(x\) ska vara lika', mt(r'k^2=4'), p(r'Eftersom \(k\gt0\) är \(k=2\).')),
        li('Konstanttermerna ska vara lika', mt(r'km+m=3'), mt(r'2m+m=3'), mt(r'm=1')),
        li(r'Kontroll med \(f(x)=2x+1\)', mt(r'f(f(x))=2(2x+1)+1=4x+3')),
    ], r'\(f(x)=2x+1\)',
        r'Utveckla \(f(f(x))\) med \(f(x)=kx+m\). Jämför sedan talet framför \(x\) och konstanttermen med \(4x+3\).',
        t=mb(g['t']).replace('&gt;', r'\gt '))


def u_2_218(g):
    return delar(g, (
        [li('Timpriset: kostnadsökningen delad med tidsökningen',
            mt(r'k=\dfrac{3850-1850}{7-3}=\dfrac{2000}{4}=500'), p('Varje timme kostar 500 kr.')),
         li(r'Sätt in \((3,1850)\) i \(K(t)=500t+m\)', mt(r'1850=500\cdot3+m'), mt(r'1850=1500+m'), mt(r'm=350'),
            p('Framkörningsavgiften är 350 kr.'))],
        r'\(K(t)=500t+350\)',
        'Vad kostar de fyra extra timmarna mellan ett arbete på 3 timmar och ett på 7 timmar?'), (
        [li(r'Sätt in \(t=5{,}5\) i \(K(t)=500t+350\)', mt(r'K(5{,}5)=500\cdot5{,}5+350'),
            mt(r'K(5{,}5)=2750+350=3100'))],
        '3 100 kr',
        r'Räkna ut kostnaden för 5,5 timmar och lägg till framkörningsavgiften.'))


def u_2_219(g):
    return en(g, [
        li(r'Punkten \((0,5)\) ger skärningen med \(y\)-axeln', mt(r'm=5')),
        li(r'\(y\) ökar med 6 när \(x\) ökar med 3: ' + KFORMEL, mt(r'k=\dfrac{11-5}{3-0}=\dfrac63=2')),
    ], r'\(f(x)=2x+5\)')


def u_2_220(g):
    return en(g, [
        li(r'\(f(0)=3\) ger konstanttermen', mt(r'f(x)=kx+3')),
        li(r'Fallet \(a=1\): båda villkoren blir \(f(1)=1\)', mt(r'k+3=1'), mt(r'k=-2'), mt(r'f(x)=-2x+3')),
        li(r'Fallet \(a\ne1\): punkterna \((1,a)\) och \((a,1)\) ger \(k\)', mt(r'k=\dfrac{1-a}{a-1}=-1'),
           mt(r'f(x)=-x+3')),
        li(r'Villkoret \(f(1)=a\) bestämmer \(a\)', mt(r'a=-1+3=2'), p(r'Kontroll: \(f(2)=-2+3=1\).')),
    ], r'\(a=1\) ger \(f(x)=-2x+3\), och \(a=2\) ger \(f(x)=-x+3\).',
        r'Om \(a\ne1\) är \((1,a)\) och \((a,1)\) två olika punkter på grafen. Vad blir \(k\) då?',
        t=p(r'En linjär funktion \(f\) uppfyller \(f(1)=a\), \(f(a)=1\) och \(f(0)=3\).')
        + p(r'Bestäm alla möjliga värden på \(a\) och alla motsvarande funktionsuttryck. Behandla fallet \(a=1\) '
            r'separat.'))


def u_2_221(g):
    return en(g, [
        li(r'Punkten \((0,-4)\) ligger på \(y\)-axeln', mt(r'm=-4'),
           p(r'Kevin har skrivit \(m=4\). Med \(x=0\) ger hans ekvation \(y=4\), men punkten har \(y=-4\).')),
        li('Lutningen är rätt: ' + K2P, mt(r'k=\dfrac{6-(-4)}{5-0}=\dfrac{10}{5}=2')),
    ], r'Kevin har fel tecken på \(m\). Rätt ekvation är \(y=2x-4\).',
        r'Pröva Kevins ekvation med punkten som har \(x=0\). Vilket värde måste \(m\) ha?')


def u_2_224(g):
    return en(g, [
        li(r'Riktningskoefficienten 4 står framför \(x\)', mt(r'f(x)=4x+m')),
        li(r'Sätt in \(f(2)=9\)', mt(r'9=4\cdot2+m'), mt(r'9=8+m'), mt(r'm=1')),
    ], r'\(f(x)=4x+1\)')


def u_2_225(g):
    return en(g, [
        li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{2-10}{(p+4)-p}=\dfrac{-8}{4}=-2'), mt(r'y=-2x+m')),
        li(r'Skärningarna med axlarna uttryckta med \(m\)', p(r'Med \(x=0\) fås \(y=m\). Med \(y=0\) fås'),
           mt(r'-2x+m=0'), mt(r'x=\dfrac m2')),
        li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\dfrac12\cdot\dfrac m2\cdot m=\dfrac{m^2}{4}')),
        li('Sätt arean lika med 16', mt(r'\dfrac{m^2}{4}=16'), mt(r'm^2=64'), mt(r'm=\pm8'),
           p(r'Skärningarna ska vara positiva, så \(m=8\).')),
        li(r'Punkten \((p,10)\) ligger på \(y=-2x+8\)', mt(r'10=-2p+8'), mt(r'-2p=2'), mt(r'p=-1')),
        li(r'Kontroll: axlarna skärs i \((0,8)\) och \((4,0)\)', mt(r'A=\dfrac{4\cdot8}{2}=16')),
    ], r'\(p=-1\) och \(y=-2x+8\)')


def u_2_251(g):
    return delar(g, (
        [li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{2-5}{8-2}=\dfrac{-3}{6}=-0{,}5')),
         li(r'Sätt in \((2,5)\) i \(f(x)=-0{,}5x+m\)', mt(r'5=-0{,}5\cdot2+m'), mt(r'5=-1+m'), mt(r'm=6'))],
        r'\(f(x)=-0{,}5x+6\)',
        r'\(y\) minskar med 3 när \(x\) ökar med 6. Vad blir \(k\)?'), (
        [li(r'Nollstället: lös \(f(x)=0\)', mt(r'-0{,}5x+6=0'), mt(r'0{,}5x=6'), mt(r'x=12'))],
        r'Nollstället är \(x=12\).',
        r'Var skär grafen \(x\)-axeln? Där är \(f(x)=0\).'))


def u_2_260(g):
    return en(g, [
        li(r'\((0,-6)\) ligger på \(y\)-axeln', mt(r'm=-6')),
        li(r'\((2,0)\) är nollstället: från \(x=0\) till \(x=2\) ökar \(y\) med 6',
           mt(r'k=\dfrac{0-(-6)}{2-0}=\dfrac62=3')),
    ], r'\(f(x)=3x-6\)')


def u_2_265(g):
    return en(g, [
        li(r'Skillnaden \(f(x+3)-f(x)\) beror bara på \(k\)', mt(r'k(x+3)+m-(kx+m)=3k'), mt(r'3k=6'), mt(r'k=2')),
        li(r'Sätt in \(x=4\) i \(f(x)=2x+m\)', mt(r'f(4)=2\cdot4+m=8+m')),
        li(r'Villkoret \(f(4)=2m\)', mt(r'8+m=2m'), mt(r'm=8')),
        li(r'Kontroll med \(f(x)=2x+8\)', p(r'\(f(4)=16\) och \(2m=16\).')),
    ], r'\(f(x)=2x+8\)')


def u_2_332(g):
    return en(g, [
        li(r'\(y\) ökar med 6 när \(x\) ökar med 2', mt(r'k=\dfrac62=3')),
        li(r'Sätt in \(x=1\) och \(y=5\) i \(y=3x+m\)', mt(r'5=3\cdot1+m'), mt(r'm=2')),
    ], r'\(y=3x+2\)')


def u_2_333(g):
    return en(g, [
        li(r'Värdet vid \(x=0\) är konstanttermen', mt(r'm=7')),
        li(r'\(y\) minskar med 0,5 för varje steg i \(x\)', mt(r'k=-0{,}5')),
    ], r'\(y=7-0{,}5x\)')


def u_2_389(g):
    return en(g, [
        li('Riktningskoefficienten: ' + KFORMEL, mt(r'k=\dfrac{8-(-4)}{6-0}=\dfrac{12}{6}=2')),
        li(r'Vad \(k=2\) betyder', p(r'\(y\) ökar med 2 när \(x\) ökar med 1.')),
    ], r'\(k=2\)',
        r'Räkna ut hur mycket \(y\) ökar och hur mycket \(x\) ökar mellan punkterna.')


def u_2_434(g):
    return en(g, [
        li(r'Punkten \((0,4)\) ligger på \(y\)-axeln', mt(r'm=4')),
        li(LUTN, mt(r'k=\dfrac{19-4}{5-0}=\dfrac{15}{5}=3')),
        li(r'Kontroll med \((5,19)\)', mt(r'3\cdot5+4=19')),
    ], r'\(y=3x+4\)',
        r'Vilken av punkterna ligger på \(y\)-axeln? Den ger \(m\).')


def u_2_435(g):
    return en(g, [
        li(LUTN, mt(r'k=\dfrac{-6-9}{3-(-2)}=\dfrac{-15}{5}=-3')),
        li(r'Sätt in \((3,-6)\) i \(y=-3x+m\)', mt(r'-6=-3\cdot3+m'), mt(r'-6=-9+m'), mt(r'm=3')),
        li(r'Kontroll med \((-2,9)\)', mt(r'-3\cdot(-2)+3=9')),
    ], r'\(y=-3x+3\)')


def u_2_436(g):
    return en(g, [
        li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{(a+10)-a}{5-1}'), mt(r'k=\dfrac{10}{4}=2{,}5')),
        li(r'\(a\) försvinner när \(y\)-värdena subtraheras',
           p(r'Båda punkterna har \(a\) i sitt \(y\)-värde. Ändras \(a\) flyttas båda punkterna lika mycket uppåt '
             r'eller nedåt, så linjen flyttas utan att luta mer eller mindre.')),
    ], r'\(k=2{,}5\). Den beror inte på \(a\), eftersom \(a\) tar ut sig i \((a+10)-a\).')


def u_2_486(g):
    return en(g, [
        li(r'Se villkoren som punkterna \((1,5)\) och \((3,11)\)', p('Riktningskoefficienten: ' + K2P),
           mt(r'k=\dfrac{11-5}{3-1}=\dfrac62=3')),
        li(r'Sätt in \(f(1)=5\) i \(f(x)=3x+m\)', mt(r'5=3\cdot1+m'), mt(r'm=2')),
    ], r'\(k=3\) och \(m=2\)',
        r'Hur mycket ökar \(f(x)\) när \(x\) går från 1 till 3?')


def u_2_487(g):
    return en(g, [
        li(r'\(f(0)=4\) är värdet där grafen skär \(y\)-axeln', mt(r'm=4')),
        li(r'Från \(x=0\) till \(x=2\) minskar \(f(x)\) från 4 till \(-2\)', mt(r'k=\dfrac{-2-4}{2-0}=\dfrac{-6}{2}=-3')),
    ], r'\(k=-3\) och \(m=4\)',
        r'Vad säger \(f(0)\) direkt om \(m\)?')


def u_2_488(g):
    return en(g, [
        li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{3-1}{3-(-1)}=\dfrac24=0{,}5')),
        li(r'Sätt in \(f(-1)=1\) i \(f(x)=0{,}5x+m\)', mt(r'1=0{,}5\cdot(-1)+m'), mt(r'1=-0{,}5+m'), mt(r'm=1{,}5')),
    ], r'\(k=0{,}5\) och \(m=1{,}5\)',
        r'Mellan villkoren ökar \(x\) med 4. Hur mycket ökar \(f(x)\)?')


# ---------------------------------------------------------------- sammanhang

def u_2_223(g):
    return delar(g, (
        [li('Spänningen ökar 1,2 V på 20 grader', mt(r'k=\dfrac{3{,}0-1{,}8}{30-10}=\dfrac{1{,}2}{20}=0{,}06'),
            p('Spänningen ökar 0,06 V per grad.')),
         li(r'Sätt in \(T=10\) och \(U=1{,}8\) i \(U(T)=0{,}06T+m\)', mt(r'1{,}8=0{,}06\cdot10+m'),
            mt(r'1{,}8=0{,}6+m'), mt(r'm=1{,}2'))],
        r'\(U(T)=0{,}06T+1{,}2\)',
        'Hur mycket ökar spänningen per grad mellan 10 °C och 30 °C?'), (
        [li(r'Sätt \(U(T)=2{,}4\)', mt(r'0{,}06T+1{,}2=2{,}4'), mt(r'0{,}06T=1{,}2'), mt(r'T=\dfrac{1{,}2}{0{,}06}=20')),
         li('Rimlighet: 2,4 V ligger mitt emellan 1,8 V och 3,0 V',
            p('Då ska temperaturen ligga mitt emellan 10 °C och 30 °C.'))],
        '20 °C',
        'Ställ upp en ekvation där spänningen är 2,4 V.'))


# ---------------------------------------------------------------- tabeller

def u_2_222(g):
    return en(g, [
        li(r'Tabellen visar \(f(0)=4\)', mt(r'm=4')),
        li(r'Från \(x=0\) till \(x=2\) minskar \(f(x)\) med 6', mt(r'k=\dfrac{-2-4}{2-0}=\dfrac{-6}{2}=-3')),
        li(r'Kontroll med \(x=-1\)', mt(r'-3\cdot(-1)+4=7')),
    ], r'\(f(x)=-3x+4\)')


def u_2_240(g):
    return en(g, [
        li(r'När \(x\) ökar med 3 minskar \(y\) med 6', mt(r'k=\dfrac{7-13}{1-(-2)}=\dfrac{-6}{3}=-2')),
        li(r'Sätt in \((1,7)\) i \(y=-2x+m\)', mt(r'7=-2\cdot1+m'), mt(r'm=9')),
        li(r'Sätt in \(x=12\) i \(f(x)=-2x+9\)', mt(r'f(12)=-2\cdot12+9=-15')),
    ], r'\(f(x)=-2x+9\) och värdet är \(-15\).',
        r'Hur mycket ändras \(y\) per steg i \(x\) mellan \(x=-2\) och \(x=1\)?')


def u_2_336(g):
    return en(g, [
        li(r'I kolumnen \(x=0\) står \(y=1\)', mt(r'm=1')),
        li(r'\(y\) ökar med 2 för varje steg i \(x\)', mt(r'k=2')),
    ], r'\(y=2x+1\)')


def u_2_338(g):
    assert g['t'].count('<table>') == 1, g['id']
    return en(g, [
        li(r'I kolumnen \(x=0\) står \(y=4\)', mt(r'm=4')),
        li(r'Från \(x=0\) till \(x=4\) ökar \(y\) med 6', mt(r'k=\dfrac{10-4}{4-0}=\dfrac64=1{,}5')),
        li(r'Kontroll med \(x=-2\)', mt(r'1{,}5\cdot(-2)+4=1')),
    ], r'\(y=1{,}5x+4\)', t=mb(g['t']).replace('<table>', '<table class="data">'))


def u_2_381(g):
    return en(g, [
        li(r'I kolumnen \(x=0\) står \(y=5\)', mt(r'm=5')),
        li(r'\(y\) ökar med 3 för varje steg i \(x\)', mt(r'k=3')),
        li(r'Bara \(y=3x+5\) har \(k=3\) och \(m=5\)',
           p(r'\(y=5x+3\) har bytt plats på talen, och \(y=3x-5\) har fel tecken framför 5.')),
    ], r'\(y=3x+5\)')


def u_2_382(g):
    return en(g, [
        li(r'När \(x\) ökar med 2 minskar \(y\) med 4', mt(r'k=\dfrac{\Delta y}{\Delta x}=\dfrac{-4}{2}=-2')),
        li('Kontroll med nästa kolumn', p(r'Från \(x=1\) till \(x=3\) minskar \(y\) också med 4.')),
    ], r'\(k=-2\)')


def u_2_383(g):
    return en(g, [
        li(LUTN, mt(r'k=\dfrac{10-1}{5-2}=\dfrac93=3')),
        li(r'Gå två steg åt vänster från \(x=2\) till \(x=0\)', mt(r'm=1-2\cdot3=-5')),
        li(r'Kontroll med \((8,19)\)', mt(r'3\cdot8-5=19')),
    ], r'\(m=-5\)')


def u_2_385(g):
    return en(g, [
        li(r'När \(x\) ökar med 4 minskar \(y\) med 8', mt(r'k=\dfrac{-8}{4}=-2')),
        li(r'Sätt in punkten \((2,1)\) i \(y=-2x+m\)', mt(r'1=-2\cdot2+m'), mt(r'1=-4+m'), mt(r'm=5')),
        li(r'Bara \(y=-2x+5\) har negativt \(k\) och \(m=5\)',
           p(r'\(y=2x+5\) skulle öka, men \(y\) minskar. \(y=-2x-5\) ger \(y=-9\) när \(x=2\).')),
    ], r'\(y=-2x+5\)')


def u_2_432(g):
    return en(g, [
        li(r'Från \(x=0\) till \(x=2\) ökar \(f(x)\) med 6', mt(r'11-5=6')),
        li(r'Lika stora steg i \(x\) ger lika stora ökningar', p(r'Värdet vid \(x=4\) ska vara 6 mer än vid \(x=2\).'),
           mt(r'11+6=17')),
        li(r'Kontroll: från \(x=4\) till \(x=6\)', mt(r'23-17=6'), p('Även det sista steget ökar med 6. Det är 18 som '
                                                                     'är felskrivet.')),
    ], '17')


def u_2_444(g):
    return en(g, [
        li(r'När \(x\) ökar med 3 ökar \(y\) med 9', mt(r'k=\dfrac93=3')),
        li(r'Sätt in \((2,13)\) i \(y=3x+m\)', mt(r'13=3\cdot2+m'), mt(r'13=6+m'), mt(r'm=7')),
        li('Kontroll med sista kolumnen', mt(r'3\cdot11+7=40')),
    ], r'\(y=3x+7\)')


def u_2_489(g):
    return en(g, [
        li(r'I kolumnen \(x=0\) står \(y=3\)', mt(r'm=3')),
        li(r'\(y\) ökar med 4 för varje steg i \(x\)', mt(r'k=4')),
    ], r'\(k=4\) och \(m=3\)',
        r'Vilket värde har \(y\) när \(x=0\)? Hur mycket ökar \(y\) från kolumn till kolumn?')


def u_2_490(g):
    return en(g, [
        li(r'I kolumnen \(x=0\) står \(y=10\)', mt(r'm=10')),
        li(r'\(y\) minskar med 2 för varje steg i \(x\)', mt(r'k=-2'), p(r'När \(y\) minskar blir \(k\) negativt.')),
    ], r'\(k=-2\) och \(m=10\)',
        r'Ökar eller minskar \(y\) när \(x\) ökar? Det avgör tecknet på \(k\).')


def u_2_491(g):
    return en(g, [
        li(r'Linjen går genom origo: \(y=0\) när \(x=0\)', mt(r'm=0')),
        li(r'\(y\) ökar med 3 när \(x\) ökar med 2', mt(r'k=\dfrac32=1{,}5')),
    ], r'\(k=1{,}5\) och \(m=0\)',
        r'Här ökar \(x\) med 2 från kolumn till kolumn. Hur mycket ökar \(y\) när \(x\) ökar med 1?')


# ---------------------------------------------------------------- omarbetade 2026-12-18

u_2_384 = u_2_386 = u_2_387 = u_2_388 = u_2_390 = u_2_433 = xy

ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
