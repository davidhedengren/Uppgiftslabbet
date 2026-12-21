r"""Kvalitetslyft fas 5, Ma1: bestamma_linjar_funktion, första delen 2.08–2.175 (30 uppgifter, 2026-12-21).

De flesta facit var löpande text med ”Steg 1:”, ”Nyckelidé:”, ”Metod:” och \Rightarrow-kedjor. Delkorten i 2.50 och
2.130 hade samma metodtext och ledtråd om formelbladet, och svarsraderna i deras b)- och c)-delar var uträkningar.
Nu är alla facit steglistor enligt agent/FACITMALL.md med regeln i rubriken och egna ledtrådar i delkorten.
2.134 och 2.174 leder till andragradsekvationer, som nu löses grafiskt med utbrytning som alternativ (geogebra: true).
2.132 hade `&lt;` och `&gt;` i formlerna. 2.127 har fått ett sammanhang, och 2.170 och 2.173 säger vad x står för.
Villkoren i 2.134, 2.168 och 2.174 står i löptexten i stället för på en bred rad med \qquad. 2.70 (omarbetad
2026-12-18) får bara x och y som matematik. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-bestamma-linjar-funktion-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, Plot  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'bestamma_linjar_funktion'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'
K2P = r'\(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
PUNKT = re.compile(r'\((−?\d+), (−?\d+)\)')
LIKA = re.compile(r'(?<![\w\\-])([kmxy])=(−?\d+)(?![\d,])')
FUNK = re.compile(r'(?<![\w\\])([fhKTV])\(([xt])\)')


def mb(t):
    """Punkter, f(x) och ensamma bokstäver k, m, x och y i löptext blir matematik."""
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


def parabel(f, x0, x1, y0, y1, nollst, bokstav, etiketter):
    pl = Plot(x0, x1, y0, y1, W=380, H=300).axlar(xt=range(x0, x1 + 1), yt=range(y0, y1 + 1), xlabel=bokstav)
    pl.kurva(f)
    for (x, txt, dx, anchor) in etiketter:
        pl.punkt(x, 0, txt, dx=dx, dy=36, anchor=anchor)
    return '<span class="fig">' + pl.svg(nollst) + '</span>'


# ---------------------------------------------------------------- två punkter

def u_2_08(g):
    return en(g, [
        li(r'Punkten \((0,3)\) ligger på \(y\)-axeln', mt(r'm=3')),
        li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{9-3}{2-0}=\dfrac62=3')),
        li(r'Sätt in \(k=3\) och \(m=3\) i \(y=kx+m\)', mt(r'y=3x+3')),
    ], r'\(k=3\) och \(y=3x+3\)')


def u_2_34(g):
    return en(g, [
        li(r'Lutningen: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\dfrac{14-5}{4-1}=\dfrac93=3')),
        li(r'Sätt in punkten \((1,5)\) i \(y=3x+m\)', mt(r'5=3\cdot1+m'), mt(r'm=2')),
        li(r'Kontroll med den andra punkten \((4,14)\)', mt(r'3\cdot4+2=14')),
    ], r'\(y=3x+2\)',
        r'Hur mycket ökar \(y\) när \(x\) ökar från 1 till 4? Använd sedan en av punkterna för att hitta \(m\).')


def u_2_46(g):
    return en(g, [
        li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{8a-3a}{7-2}=\dfrac{5a}{5}=a')),
        li(r'Sätt in \((2,3a)\) i \(y=ax+m\)', mt(r'3a=a\cdot2+m'), mt(r'm=a')),
        li(r'Kontroll med \((7,8a)\)', mt(r'a\cdot7+a=8a')),
    ], r'\(y=ax+a\)')


def u_2_48(g):
    return en(g, [
        li(r'Punkten \((0,2)\) ligger på \(y\)-axeln', mt(r'm=2')),
        li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{2-0}{0-(-1)}=\dfrac21=2')),
    ], r'\(f(x)=2x+2\)')


def u_2_50(g):
    return delar(g, (
        [li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{16-1}{10-4}=\dfrac{15}{6}=2{,}5')),
         li(r'Sätt in \(f(4)=1\) i \(f(x)=2{,}5x+m\)', mt(r'1=2{,}5\cdot4+m'), mt(r'1=10+m'), mt(r'm=-9'))],
        r'\(f(x)=2{,}5x-9\)',
        r'Se \(f(4)=1\) och \(f(10)=16\) som punkterna \((4,1)\) och \((10,16)\).'), (
        [li(r'\(f(x)\) ökar med 2,5 för varje steg åt höger', mt(r'k=\dfrac{16-1}{10-4}=2{,}5')),
         li(r'Gå fyra steg åt vänster från \(x=4\) till \(x=0\)', mt(r'f(0)=f(4)-4\cdot2{,}5'), mt(r'f(0)=1-10=-9'))],
        r'\(f(0)=-9\)',
        r'Hur mycket ändras \(f(x)\) när \(x\) minskar från 4 till 0?'), (
        [li(r'Funktionen genom \((4,1)\) och \((10,16)\)', mt(r'k=\dfrac{15}{6}=2{,}5'), mt(r'f(x)=2{,}5x-9')),
         li(r'I skärningspunkten är \(y\)-värdena lika', mt(r'2{,}5x-9=x+7'), mt(r'1{,}5x=16'),
            mt(r'x=\dfrac{16}{1{,}5}=\dfrac{32}{3}')),
         li(r'Sätt in \(x=\dfrac{32}{3}\) i \(y=x+7\)', mt(r'y=\dfrac{32}{3}+\dfrac{21}{3}=\dfrac{53}{3}'))],
        r'\(\left(\dfrac{32}{3},\dfrac{53}{3}\right)\)',
        r'Sätt \(f(x)\) lika med \(x+7\) och lös ut \(x\).'))


def u_2_126(g):
    return delar(g, (
        [li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{-1-8}{4-(-2)}=\dfrac{-9}{6}=-1{,}5')),
         li(r'Sätt in \((4,-1)\) i \(f(x)=-1{,}5x+m\)', mt(r'-1=-1{,}5\cdot4+m'), mt(r'-1=-6+m'), mt(r'm=5'))],
        r'\(f(x)=-1{,}5x+5\)',
        r'Hur mycket ändras \(y\) när \(x\) går från \(-2\) till 4?'), (
        [li(r'Sätt in \(x=10\) i \(f(x)=-1{,}5x+5\)', mt(r'f(10)=-1{,}5\cdot10+5'), mt(r'f(10)=-15+5=-10'))],
        r'\(f(10)=-10\)',
        r'Byt ut \(x\) mot 10 i funktionen.'))


def u_2_128(g):
    return en(g, [
        li(r'Grafen skär \(y\)-axeln vid \(-5\)', mt(r'm=-5')),
        li(r'Sätt in \((6,19)\) i \(y=kx-5\)', mt(r'19=6k-5'), mt(r'6k=24'), mt(r'k=4')),
        li(r'Punkten \((p,4)\) ligger på grafen till \(f(x)=4x-5\)', mt(r'4=4p-5'), mt(r'4p=9'),
           mt(r'p=\dfrac94=2{,}25')),
    ], r'\(p=2{,}25\) och \(f(x)=4x-5\)',
        r'Vilket värde har \(m\)? Använd sedan punkten \((6,19)\) för att bestämma \(k\), och sist punkten \((p,4)\).')


def u_2_129(g):
    return en(g, [
        li(r'Punkten \((0,-2)\) ligger på \(y\)-axeln', mt(r'm=-2')),
        li(r'Lutningen: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\dfrac{6-(-2)}{4-0}=\dfrac84=2')),
    ], r'\(y=2x-2\)')


def u_2_130(g):
    return delar(g, (
        [li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{-1-7}{5-(-3)}=\dfrac{-8}{8}=-1')),
         li(r'Sätt in \((-3,7)\) i \(y=-x+m\)', mt(r'7=-(-3)+m'), mt(r'7=3+m'), mt(r'm=4'))],
        r'\(y=-x+4\)',
        r'Både \(x\) och \(y\) ändras med 8 mellan punkterna. Vilket tecken får \(k\)?'), (
        [li(r'Linjen genom \((-3,7)\) och \((5,-1)\)', mt(r'k=\dfrac{-8}{8}=-1'), mt(r'y=-x+4')),
         li(r'Nollstället är det \(x\) där \(y=0\)', mt(r'-x+4=0'), mt(r'x=4'))],
        r'Nollstället är \(x=4\).',
        r'Nollstället är det \(x\) där grafen skär \(x\)-axeln.'), (
        [li(r'Linjen genom punkterna är \(y=-x+4\)',
            p(r'Den bestäms med \(k=\dfrac{-1-7}{5-(-3)}=-1\) och punkten \((-3,7)\).')),
         li(r'Sätt \(y\)-uttrycken lika', mt(r'-x+4=2x-5'), mt(r'9=3x'), mt(r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=2x-5\)', mt(r'y=2\cdot3-5=1'))],
        r'\((3,1)\)',
        r'I skärningspunkten har linjerna samma \(y\). Sätt deras uttryck lika.'))


def u_2_169(g):
    return delar(g, (
        [li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{-3-7}{3-(-2)}=\dfrac{-10}{5}=-2')),
         li(r'Sätt in \(f(-2)=7\) i \(f(x)=-2x+m\)', mt(r'7=-2\cdot(-2)+m'), mt(r'7=4+m'), mt(r'm=3'))],
        r'\(f(x)=-2x+3\)',
        r'Se villkoren som punkterna \((-2,7)\) och \((3,-3)\).'), (
        [li(r'Sätt \(-2x+3\) lika med 11', mt(r'-2x+3=11'), mt(r'-2x=8'), mt(r'x=-4')),
         li(r'Kontroll med \(x=-4\)', mt(r'-2\cdot(-4)+3=11'))],
        r'\(x=-4\)',
        r'Vilket \(x\) ger värdet 11? Ställ upp en ekvation.'))


def u_2_172(g):
    return en(g, [
        li(r'Lutningen: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\dfrac{22-7}{6-1}=\dfrac{15}{5}=3')),
        li(r'Sätt in punkten \((1,7)\) i \(y=3x+m\)', mt(r'7=3\cdot1+m'), mt(r'm=4')),
    ], r'\(y=3x+4\)',
        r'Hur mycket ökar \(y\) från den första punkten till den andra? Dela med ökningen i \(x\).')


def u_2_167(g):
    return en(g, [
        li(r'Punkten \((0,-4)\) ger skärningen med \(y\)-axeln', mt(r'm=-4')),
        li(r'Från \((0,-4)\) till \((5,6)\) ökar \(y\) med 10: ' + K2P, mt(r'k=\dfrac{6-(-4)}{5-0}=\dfrac{10}{5}=2')),
    ], r'\(y=2x-4\)')


def u_2_175(g):
    return en(g, [
        li(r'Se villkoren som punkterna \((1,8)\) och \((2,12)\)', p('Riktningskoefficienten: ' + K2P),
           mt(r'k=\dfrac{12-8}{2-1}=4')),
        li(r'Sätt in \((1,8)\) i \(f(x)=4x+m\)', mt(r'8=4\cdot1+m'), mt(r'm=4')),
    ], r'\(f(x)=4x+4\)')


# ---------------------------------------------------------------- tabeller

def u_2_35(g):
    return en(g, [
        li(r'När \(x\) ökar med 2 ökar \(y\) med 6', p('Riktningskoefficienten: ' + KFORMEL), mt(r'k=\dfrac62=3')),
        li(r'I kolumnen \(x=0\) står \(y=5\)', mt(r'm=5')),
        li(r'Kontroll med \(x=4\)', mt(r'3\cdot4+5=17')),
    ], r'\(y=3x+5\)')


def u_2_66(g):
    return en(g, [
        li(r'\(y\) ökar med 6 varje gång \(x\) ökar med 2', mt(r'k=\dfrac62=3')),
        li(r'Vid \(x=0\) är \(y=1\)', mt(r'm=1')),
    ], r'\(f(x)=3x+1\)')


def u_2_68(g):
    return en(g, [
        li(r'I kolumnen \(x=0\) står \(y=8\)', mt(r'm=8')),
        li(r'Från \(x=0\) till \(x=5\) minskar \(y\) från 8 till \(-2\)', mt(r'k=\dfrac{-2-8}{5-0}=\dfrac{-10}{5}=-2'),
           mt(r'y=-2x+8')),
        li(r'Sätt \(y=20\) och lös ekvationen', mt(r'-2x+8=20'), mt(r'-2x=12'), mt(r'x=-6')),
        li(r'Kontroll i formeln med \(x=-6\)', mt(r'-2\cdot(-6)+8=20')),
    ], r'\(y=-2x+8\) och \(x=-6\)')


def u_2_133(g):
    return en(g, [
        li(r'\(f(x)\) ökar med 3 för varje steg i \(x\)', mt(r'k=3')),
        li(r'Gå ett steg bakåt från \(x=1\) till \(x=0\)', mt(r'f(0)=5-3=2'), mt(r'm=2')),
    ], r'\(f(x)=3x+2\)',
        r'Tabellen börjar vid \(x=1\). Vilket värde skulle stå vid \(x=0\)?')


# ---------------------------------------------------------------- villkor och sammanhang

def u_2_55(g):
    return en(g, [
        li(r'\(f(x)\) ökar med 7 när \(x\) ökar med 1', mt(r'k=7')),
        li(r'Sätt in \(f(3)=25\) i \(f(x)=7x+m\)', mt(r'25=7\cdot3+m'), mt(r'25=21+m'), mt(r'm=4')),
    ], r'\(f(x)=7x+4\)')


def u_2_70(g):
    return texter(g)


def u_2_127(g):
    return en(g, [
        li(r'Vid start, \(t=0\), finns 120 följare', p('Det blir konstanttermen i funktionen.')),
        li('Varje dag tillkommer 15 följare', p(r'Efter \(t\) dagar har det tillkommit \(15t\) följare.'),
           mt(r'f(t)=120+15t')),
    ], r'\(f(t)=120+15t\)',
        r'Hur många följare finns vid \(t=0\)? Hur många fler blir de varje dag?',
        t=p(r'Ett nytt konto i sociala medier har 120 följare när det startar. Antalet följare ökar med 15 per dag.')
        + p(r'Skriv en funktion \(f(t)\) för antalet följare efter \(t\) dagar.'))


def u_2_131(g):
    return en(g, [
        li(r'\(f(0)=-2\) är värdet där grafen skär \(y\)-axeln', mt(r'm=-2')),
        li(r'Från \(x=0\) till \(x=1\) ökar \(f(x)\) från \(-2\) till 3', mt(r'k=3-(-2)=5')),
    ], r'\(f(x)=5x-2\)',
        r'Vad säger \(f(0)\) om \(m\)? Hur mycket ökar \(f(x)\) på ett steg åt höger?')


def u_2_132(g):
    s = g['s']
    assert s.count('&lt;') == 2 and s.count('&gt;') == 2, g['id']
    return sla_ihop(dict(s=s.replace('&lt;', r'\lt ').replace('&gt;', r'\gt ')), texter(g))


def u_2_134(g):
    graf = parabel(lambda a: a * a - a, -1, 2, -1, 2, 'Grafen till y = a² − a skär a-axeln där a = 0 och a = 1', 'a',
                   [(0, '(0, 0)', -8, 'end'), (1, '(1, 0)', 8, 'start')])
    return en(g, [
        li(r'\(f(0)=2\) ger konstanttermen 2', mt(r'f(x)=kx+2')),
        li(r'Från \(x=a\) till \(x=a+2\) ökar \(f(x)\) med \(2a\)', mt(r'(3a+2)-(a+2)=2a'),
           mt(r'k=\dfrac{2a}{2}=a'), mt(r'f(x)=ax+2')),
        li(r'Sätt in villkoret \(f(a)=a+2\)', mt(r'a\cdot a+2=a+2'), mt(r'a^2-a=0')),
        li(r'Lös \(a^2-a=0\) grafiskt', graf, p(r'Grafen till \(y=a^2-a\) skär den vågräta axeln där \(a=0\) och \(a=1\).')),
        li(r'Alternativ: bryt ut \(a\)', mt(r'a(a-1)=0'),
           p(r'En produkt är 0 när en faktor är 0, så \(a=0\) eller \(a=1\).')),
        li('Kontrollera båda värdena i alla tre villkoren',
           p(r'\(a=0\): \(f(x)=2\) ger \(f(0)=2\) och \(f(2)=2\), som villkoren kräver.'),
           p(r'\(a=1\): \(f(x)=x+2\) ger \(f(0)=2\), \(f(1)=3\) och \(f(3)=5\).')),
    ], r'\(a=0\) ger \(f(x)=2\), och \(a=1\) ger \(f(x)=x+2\).',
        t=p(r'En linjär funktion \(f\) uppfyller \(f(0)=2\), \(f(a)=a+2\) och \(f(a+2)=3a+2\).')
        + p(r'Bestäm alla möjliga värden på \(a\) och alla motsvarande funktionsuttryck.'), geogebra=True)


def u_2_135(g):
    return en(g, [
        li(r'Vid start, \(t=0\), är temperaturen 22 °C', mt(r'm=22')),
        li('Temperaturen sjunker 8 grader på 4 timmar', mt(r'k=\dfrac{14-22}{4-0}=\dfrac{-8}{4}=-2'),
           p('Temperaturen sjunker alltså 2 grader per timme.')),
        li(r'Skriv \(T(t)\) med starttemperaturen först', mt(r'T(t)=22-2t')),
    ], r'\(T(t)=22-2t\)')


def u_2_166(g):
    return delar(g, (
        [li('Volymen minskar 24 liter på 4 minuter', mt(r'k=\dfrac{60-84}{7-3}=\dfrac{-24}{4}=-6')),
         li(r'Sätt in \((3,84)\) i \(V(t)=-6t+m\)', mt(r'84=-6\cdot3+m'), mt(r'84=-18+m'), mt(r'm=102'))],
        r'\(V(t)=102-6t\)',
        r'Hur många liter försvinner mellan minut 3 och minut 7?'), (
        [li('Riktningskoefficienten är förändringen per minut', mt(r'k=\dfrac{60-84}{7-3}=-6'),
            p('Talet är negativt, så volymen minskar.'))],
        'Volymen minskar med 6 liter per minut.',
        r'Vilken enhet får \(k\) när volymen mäts i liter och tiden i minuter?'), (
        [li(r'Behållaren är tom när \(V(t)=0\)', mt(r'102-6t=0'), mt(r'6t=102'), mt(r't=17')),
         li('Modellen gäller från start tills behållaren är tom',
            p(r'Efter \(t=17\) skulle volymen bli negativ.'), mt(r'0\le t\le17'))],
        r'Efter 17 minuter. Modellen är rimlig för \(0\le t\le17\).',
        r'Lös \(V(t)=0\). Kan volymen bli negativ?'))


def u_2_168(g):
    return en(g, [
        li(r'Fallet \(a=0\): då är \(f(0)=0\)', p(r'Grafen går genom \((0,0)\) och \((2,2)\).'),
           mt(r'k=\dfrac{2-0}{2-0}=1'), mt(r'f(x)=x'), p(r'Villkoret \(f(a)=0\) blir \(f(0)=0\), som stämmer.')),
        li(r'Fallet \(a\ne0\): punkterna \((0,a)\) och \((a,0)\) ger \(k\)', mt(r'k=\dfrac{0-a}{a-0}=-1'),
           mt(r'f(x)=-x+a')),
        li(r'Sätt in villkoret \(f(2)=2\)', mt(r'-2+a=2'), mt(r'a=4'), mt(r'f(x)=-x+4')),
        li(r'Kontroll av \(a=4\)', p(r'\(f(0)=4\), \(f(4)=0\) och \(f(2)=2\).')),
    ], r'\(a=0\) med \(f(x)=x\), och \(a=4\) med \(f(x)=-x+4\).',
        t=p(r'En linjär funktion \(f\) uppfyller \(f(0)=a\), \(f(a)=0\) och \(f(2)=2\).')
        + p(r'Bestäm alla möjliga värden på \(a\) och alla motsvarande funktionsuttryck. Var noga med fallet \(a=0\).'))


def u_2_170(g):
    return en(g, [
        li('Startavgiften är priset för 0 km', mt(r'm=45')),
        li('Resten av priset gäller de 5 kilometerna', mt(r'125-45=80'), mt(r'k=\dfrac{80}{5}=16')),
        li(r'Kilometerpris och startavgift ger \(K(x)\)', mt(r'K(x)=16x+45')),
    ], r'\(K(x)=16x+45\)',
        t=p('En taxiresa kostar 45 kr i startavgift. En resa på 5 km kostar totalt 125 kr. Antag att priset är en '
            'linjär funktion av sträckan.')
        + p(r'Bestäm kostnadsfunktionen \(K(x)\), där \(x\) är sträckan i kilometer.'))


def u_2_171(g):
    return en(g, [
        li(r'\(f(0)=13\) ger konstanttermen', mt(r'm=13')),
        li(r'När \(x\) ökar med 3 minskar \(f(x)\) från 7 till 1', mt(r'k=\dfrac{1-7}{(a+3)-a}=\dfrac{-6}{3}=-2'),
           mt(r'f(x)=-2x+13')),
        li(r'Sätt in villkoret \(f(a)=7\)', mt(r'-2a+13=7'), mt(r'-2a=-6'), mt(r'a=3')),
        li(r'Kontroll: \(f(3)=7\) och \(f(6)=1\)', mt(r'-2\cdot6+13=1')),
    ], r'\(a=3\)')


def u_2_173(g):
    return en(g, [
        li(r'Skriv mätningarna som punkter \((x,h)\)', p(r'\((4,18)\) och \((14,33)\)')),
        li('Plantan växer 15 cm på 10 dagar', mt(r'k=\dfrac{33-18}{14-4}=\dfrac{15}{10}=1{,}5')),
        li(r'Sätt in \((4,18)\) i \(h(x)=1{,}5x+m\)', mt(r'18=1{,}5\cdot4+m'), mt(r'18=6+m'), mt(r'm=12'),
           p(r'Plantan var alltså 12 cm hög när \(x=0\).')),
    ], r'\(h(x)=1{,}5x+12\)',
        t=p('En planta är 18 cm hög efter 4 dagar och 33 cm efter 14 dagar. Antag att den växer linjärt.')
        + p(r'Bestäm en funktion \(h(x)\) för plantans höjd i cm efter \(x\) dagar.'))


def u_2_174(g):
    graf = parabel(lambda q: q * q + q, -2, 1, -1, 2, 'Grafen till y = p² + p skär p-axeln där p = −1 och p = 0', 'p',
                   [(-1, '(−1, 0)', -8, 'end'), (0, '(0, 0)', 8, 'start')])
    return en(g, [
        li(r'\(f(0)=1\) ger konstanttermen 1', mt(r'f(x)=kx+1')),
        li(r'Från \(x=p\) till \(x=p+2\) ökar \(f(x)\) med \(2p+4\)', mt(r'(3p+5)-(p+1)=2p+4'),
           mt(r'k=\dfrac{2p+4}{2}=p+2')),
        li(r'Sätt in villkoret \(f(p)=p+1\)', mt(r'(p+2)\cdot p+1=p+1'), mt(r'p^2+2p=p'), mt(r'p^2+p=0')),
        li(r'Lös \(p^2+p=0\) grafiskt', graf,
           p(r'Grafen till \(y=p^2+p\) skär den vågräta axeln där \(p=-1\) och \(p=0\).')),
        li(r'Alternativ: bryt ut \(p\)', mt(r'p(p+1)=0'), p(r'\(p=0\) eller \(p=-1\).')),
        li(r'Sätt in \(p\) i \(k=p+2\)', p(r'\(p=0\) ger \(k=2\) och \(f(x)=2x+1\).'),
           p(r'\(p=-1\) ger \(k=1\) och \(f(x)=x+1\).')),
        li('Kontrollera båda funktionerna', p(r'\(f(x)=2x+1\): \(f(0)=1\) och \(f(2)=5\).'),
           p(r'\(f(x)=x+1\): \(f(-1)=0\) och \(f(1)=2\).')),
    ], r'\(p=0\) ger \(f(x)=2x+1\), och \(p=-1\) ger \(f(x)=x+1\).',
        t=p(r'En linjär funktion \(f\) uppfyller \(f(0)=1\), \(f(p)=p+1\) och \(f(p+2)=3p+5\).')
        + p(r'Bestäm alla möjliga värden på \(p\) och alla motsvarande funktionsuttryck.'), geogebra=True)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
