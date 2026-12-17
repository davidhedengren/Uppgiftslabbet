r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `vektor_skalar` (Multiplikation av vektor med tal, 48 uppgifter).

Brister:
- Facit var oftast en rad med rubriken ”Multiplikation med ett tal” och ett uttryck, även när uppgiften gällde längd,
  parallellitet eller en vektorekvation. 4.112, 4.146, 4.147, 4.149 och 4.150 hade ”Steg 1:” följt av en löpande
  lösning, och delkorten i 4.114, 4.143 och 4.147 hade ”Metod: På formelbladet finns regeln …” som facit och ledtråd.
  Nu har alla facit steglistor där rubriken visar regeln (\(k(x,y)=(kx,ky)\), \(|k\vec v|=|k|\cdot|\vec v|\) eller
  parallella vektorer \(\vec v=k\vec u\)).
- 4.146 löstes med en andragradsekvation (\(3t^2-8t+4=0\)) efter parametrisering. Nu löses den med delningsförhållandet:
  C mellan A och B (\(\tfrac23\) av vägen) eller bortom B (B är mittpunkt på AC). Ingen andragradsekvation behövs.
- Mallserier: 4.509–4.513 hade samma text (”Beräkna k · (x, y).”) och samma ledtråd, 4.515–4.518 och 4.519–4.521 samma
  text och ledtråd, och 4.522–4.524 samma ledtråd (”Vad gör en skalär med vektorns längd …”), som inte passade 4.522.
  Nu har alla egna frågor och ledtrådar: halvering, motsatt vektor, en humla, en krympande vektor.
- Kloner: 4.563 ställde samma fråga som 4.522 (parallell med \((2,-3)\)) och har nu basvektorn \((-6,4)\) med talet
  \(-1{,}5\). 4.562 hade samma vektorer och samma \(2\vec u+\vec v\) som 4.486 och har nya vektorer. 4.29 hade samma
  vektor som 4.147, och 4.191 samma text som 4.148 och 4.524 (”En vektor har längden …”); 4.191 är nu en sparkcykel.
  4.147 handlar om en leksaksrobot, så att 4.143 och 4.147 inte är samma mall.
- 4.150 c hade svarsformatet uttryck, så att bara exakt form godtogs. Nu godtas också närmevärdet.

Låsta svar: 4.780–4.789 behåller sina värden (tools/ma1-omgang-f-2026-10-24.test.js).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-vektor-skalar-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'vektor_skalar'

ADD = r'Addera komponent för komponent: \((x_1,\ y_1)+(x_2,\ y_2)=(x_1+x_2,\ y_1+y_2)\)'
SUB = r'Subtrahera komponent för komponent: \((x_1,\ y_1)-(x_2,\ y_2)=(x_1-x_2,\ y_1-y_2)\)'
MUL = r'Multiplicera båda komponenterna med talet: \(k(x,\ y)=(kx,\ ky)\)'
LANGD = r'Längden multipliceras med talets belopp: \(|k\vec v|=|k|\cdot|\vec v|\)'
PAR = r'Parallella vektorer: \(\vec v=k\vec u\) för ett tal \(k\)'
ABS = r'Vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)'
MOTSATT = r'Motsatta vektorn: byt tecken på båda komponenterna, \(-(x,\ y)=(-x,\ -y)\)'


def v(x, y):
    return rf'\(({x},\ {y})\)'.replace('-', '−')


def byt_t(g, gammal, ny):
    assert g['t'].count(gammal) == 1, (g['id'], gammal)
    return g['t'].replace(gammal, ny)


def jamfor(k_x, x_rad, y_rad):
    """Bestäm talet ur x-komponenterna och kontrollera med y-komponenterna."""
    return [li('Jämför x-komponenterna', mt(x_rad)), li('Kontrollera med y-komponenterna', mt(y_rad))]


# --- Multiplicera vektor med tal -------------------------------------------------------------------------------

def u_4_09(g):
    har(g, r'Bestäm \(2\vec v\).')
    lika(g['rättSvar'], [6, -4])
    steg = [li(MUL, al(r'2\vec v=2(3,\ -2)', r'=(2\cdot3,\ 2\cdot(-2))', r'=(6,\ -4)')),
            li('Tolka i figuren', p(r'\(2\vec v\) pekar åt samma håll som \(\vec v\) och är dubbelt så lång.'))]
    return enkel(steg, v(6, -4))


def u_4_28(g):
    har(g, r'Bestäm talet \(k\) så att \(\vec w=k\vec u\)')
    lika(g['rättSvar'], [-4, 'motsatt'])
    steg = jamfor(-4, r'k\cdot3=-12\ \Rightarrow\ k=-4', r'-4\cdot(-2)=8') + [
        li(r'Tecknet på \(k\) avgör riktningen',
           p(r'\(k\) är negativt, så \(\vec w\) har motsatt riktning mot \(\vec u\). Den är också fyra gånger så lång.'))]
    return enkel(steg, r'\(k=-4\), och \(\vec w\) har motsatt riktning mot \(\vec u\)')


def u_4_29(g):
    har(g, 'Vilken vektor har samma riktning och dubbla längden?')
    # Samma vektor (5, −2) som 4.147. Ny vektor.
    steg = [li('Samma riktning och dubbla längden', p('Talet ska vara positivt, så att riktningen behålls, och 2, så att '
                                                      'längden fördubblas.')),
            li(MUL, al(r'2\vec v=2(6,\ -1)', r'=(12,\ -2)'))]
    return enkel(steg, v(12, -2), 'Med vilket tal ska du multiplicera för att längden ska fördubblas utan att riktningen '
                                  'ändras?',
                 t=r'\(\vec v=(6,-1)\). Vilken vektor har samma riktning som \(\vec v\) men är dubbelt så lång?',
                 rättSvar=[12, -2])


def u_4_113(g):
    har(g, r'Bestäm \(-3\vec u\).')
    lika(g['rättSvar'], [6, -15])
    steg = [li(MUL, al(r'-3\vec u=-3(-2,\ 5)', r'=(-3\cdot(-2),\ -3\cdot5)', r'=(6,\ -15)')),
            li('Tolka i figuren', p(r'\(-3\vec u\) är tre gånger så lång som \(\vec u\) och pekar åt motsatt håll.'))]
    return enkel(steg, v(6, -15))


def u_4_114(g):
    har(g, r'Bestäm talet \(k\) så att \(k\vec u=(10,-5)\).')
    lika(g['rättSvar'], ['(8,-4)', '(5,5)', 2.5])
    a = [li(MUL, mt(r'2\vec u=2(4,\ -2)=(8,\ -4)'))]
    b = [li(MUL, al(r'2\vec u=(8,\ -4)', r'3\vec v=3(-1,\ 3)=(-3,\ 9)')),
         li(ADD, al(r'2\vec u+3\vec v=(8+(-3),\ -4+9)', r'=(5,\ 5)'))]
    c = jamfor(2.5, r'k\cdot4=10\ \Rightarrow\ k=2{,}5', r'2{,}5\cdot(-2)=-5')
    return flerdel([('', a, v(8, -4), r'Multiplicera både x- och y-komponenten i \(\vec u\) med 2.', ''),
                    ('', b, v(5, 5), r'Beräkna \(3\vec v\) och lägg ihop med \(2\vec u\) komponent för komponent.', ''),
                    ('', c, r'\(k=2{,}5\)', 'Vilket tal gånger 4 ger 10? Stämmer samma tal för y-komponenten?', '')])


def u_4_143(g):
    har(g, r'\(\vec v=(3,-4)\). Skriv svaren i koordinatform.')
    lika(g['rättSvar'], ['(6,-8)', '(-3,4)', '(3/2,-2)'])
    a = [li(MUL, mt(r'2\vec v=2(3,\ -4)=(6,\ -8)'))]
    b = [li(MOTSATT, mt(r'-\vec v=-(3,\ -4)=(-3,\ 4)'))]
    c = [li(MUL, al(r'\tfrac12\vec v=\tfrac12(3,\ -4)', r'=\left(\tfrac32,\ -2\right)'))]
    return flerdel([('', a, v(6, -8), 'Multiplicera båda komponenterna med 2.', ''),
                    ('', b, v(-3, 4), r'\(-\vec v\) är samma sak som \(-1\cdot\vec v\).', ''),
                    ('', c, r'\(\left(\tfrac32,\ -2\right)\), alltså \((1{,}5;\ -2)\)', 'Ta hälften av varje komponent.',
                     '')])


def u_4_145(g):
    har(g, r'Beräkna \(0{,}25\vec a\).')
    lika(g['rättSvar'], [2, 1.5])
    steg = [li(MUL, p('0,25 är en fjärdedel, så ta en fjärdedel av varje komponent.'),
               al(r'0{,}25\vec a=0{,}25(8,\ 6)', r'=(2;\ 1{,}5)'))]
    return enkel(steg, r'\((2;\ 1{,}5)\)')


def u_4_147(g):
    har(g, r'Vektorn är \(\vec v=(5,-2)\).')
    lika(g['rättSvar'], ['(20,-8)', '(-10,4)', '(2.5,-1)'])
    a = [li(MUL, p('Fyra sekunder ger fyra gånger så lång förflyttning åt samma håll.'),
            mt(r'4\vec v=4(5,\ -2)=(20,\ -8)'))]
    b = [li(MUL, p(r'Att backa i 2 sekunder är förflyttningen \(-2\vec v\): dubbelt så lång och åt motsatt håll.'),
            al(r'-2\vec v=-2(5,\ -2)', r'=(-10,\ 4)'))]
    c = [li(MUL, p('En halv sekund ger halva förflyttningen.'), al(r'\tfrac12\vec v=\tfrac12(5,\ -2)', r'=(2{,}5;\ -1)'))]
    return flerdel([('', a, v(20, -8), 'Hur många gånger förflyttningen per sekund blir det på 4 sekunder?', ''),
                    ('', b, v(-10, 4), r'Att backa betyder motsatt riktning. Vilket tal ska \(\vec v\) multipliceras med?',
                     ''),
                    ('', c, r'\((2{,}5;\ -1)\)', 'Ta hälften av varje komponent.', '')],
                   ledtrad=r'Varje sekund flyttar sig roboten \(\vec v\). Att backa betyder motsatt riktning, alltså ett '
                           r'negativt tal.',
                   g=g, byt=[(r'Vektorn är \(\vec v=(5,-2)\).',
                              r'En leksaksrobot på ett rutat golv flyttar sig enligt vektorn \(\vec v=(5,-2)\) varje '
                              r'sekund.'),
                             (r'Bestäm \(4\vec v\).', 'Vilken vektor beskriver robotens förflyttning på 4 sekunder?'),
                             (r'Bestäm \(-2\vec v\).', 'Sedan backar den i 2 sekunder med samma fart längs samma linje. '
                                                       'Vilken vektor beskriver den förflyttningen?'),
                             (r'Bestäm \(\tfrac12\vec v\).', 'Vilken vektor beskriver förflyttningen på en halv sekund?')])


def u_4_151(g):
    har(g, r'\(\vec v=(2,-3)\). Bestäm \(4\vec v\).')
    lika(g['rättSvar'], [8, -12])
    steg = [li('Samma riktning och fyra gånger så lång', p('Talet är 4, eftersom det är positivt och fyrdubblar '
                                                           'längden.')),
            li(MUL, al(r'4\vec v=4(2,\ -3)', r'=(8,\ -12)'))]
    return enkel(steg, v(8, -12), 'Vilket tal ska du multiplicera vektorn med?',
                 t=None) | dict(t=byt_t(g, r'\(\vec v=(2,-3)\). Bestäm \(4\vec v\).',
                                        r'Figuren visar \(\vec v=(2,-3)\). Vilken vektor har samma riktning som '
                                        r'\(\vec v\) men är fyra gånger så lång?'))


def u_4_164(g):
    har(g, r'Bestäm \(\vec v\) om')
    lika(g['rättSvar'], [0, 2.5])
    steg = [li(MUL, mt(r'3\vec u=3(2,\ 1)=(6,\ 3)')),
            li(r'Flytta termerna så att \(2\vec v\) står ensam', al(r'2\vec v=3\vec u-\vec w', r'=(6-6,\ 3-(-2))',
                                                                     r'=(0,\ 5)')),
            li('Dela båda komponenterna med 2', mt(r'\vec v=(0;\ 2{,}5)')),
            li('Kontroll', al(r'3\vec u-2\vec v=(6,\ 3)-(0,\ 5)', r'=(6,\ -2)=\vec w'))]
    return enkel(steg, r'\(\vec v=(0;\ 2{,}5)\)', r'Beräkna \(3\vec u\) först. Lös sedan ut \(2\vec v\) som i en vanlig '
                                                   r'ekvation.')


def u_4_509(g):
    har(g, r'Beräkna \(3\cdot(2,-1)\).')
    lika(g['rättSvar'], [6, -3])
    steg = [li(MUL, al(r'3\cdot(2,\ -1)=(3\cdot2,\ 3\cdot(-1))', r'=(6,\ -3)'))]
    return enkel(steg, v(6, -3), 'Multiplicera 2 och −1 med 3 var för sig.')


def u_4_510(g):
    har(g, r'Beräkna \(-2\cdot(4,3)\).')
    lika(g['rättSvar'], [-8, -6])
    steg = [li(MUL, al(r'-2\cdot(4,\ 3)=(-2\cdot4,\ -2\cdot3)', r'=(-8,\ -6)'))]
    return enkel(steg, v(-8, -6), 'Båda komponenterna blir negativa när de multipliceras med −2.',
                 t=r'Vilken vektor får du om du multiplicerar \((4,3)\) med \(-2\)?')


def u_4_511(g):
    har(g, r'Beräkna \(0{,}5\cdot(6,-8)\).')
    lika(g['rättSvar'], [3, -4])
    steg = [li(MUL, p('Att halvera betyder att multiplicera med 0,5.'), al(r'0{,}5\cdot(6,\ -8)', r'=(3,\ -4)'))]
    return enkel(steg, v(3, -4), 'Ta hälften av varje komponent.',
                 t=r'Vektorn \((6,-8)\) halveras. Vilken vektor får du?')


def u_4_512(g):
    har(g, r'Beräkna \(-1\cdot(-5,2)\).')
    lika(g['rättSvar'], [5, -2])
    steg = [li(MOTSATT, al(r'-1\cdot(-5,\ 2)', r'=(5,\ -2)'))]
    return enkel(steg, v(5, -2), 'Den motsatta vektorn är lika lång men pekar åt andra hållet.',
                 t=r'Bestäm den motsatta vektorn till \((-5,2)\).')


def u_4_513(g):
    har(g, r'Beräkna \(4\cdot(-1,3)\).')
    lika(g['rättSvar'], [-4, 12])
    steg = [li(MUL, p('Fyra sekunder ger fyra gånger förflyttningen.'), al(r'4\cdot(-1,\ 3)', r'=(-4,\ 12)'))]
    return enkel(steg, v(-4, 12), 'Samma förflyttning upprepas fyra gånger.',
                 t=r'En humla flyger enligt vektorn \((-1,3)\) varje sekund. Vilken vektor beskriver humlans '
                   r'förflyttning på 4 sekunder?')


def u_4_514(g):
    har(g, r'Beräkna vektorn \(-3\cdot(-2,-4)\).')
    lika(g['rättSvar'], [6, 12])
    steg = [li(MUL, al(r'-3\cdot(-2,\ -4)', r'=\bigl((-3)\cdot(-2),\ (-3)\cdot(-4)\bigr)', r'=(6,\ 12)'))]
    return enkel(steg, v(6, 12), 'Minus gånger minus blir plus.')


def u_4_515(g):
    gammal = r'\(\vec u=(1,2)\) och \(\vec v=(3,-1)\). Beräkna \(2\vec u-3\vec v\).'
    har(g, gammal)
    lika(g['rättSvar'], [-7, 7])
    steg = [li(MUL, al(r'2\vec u=(2,\ 4)', r'3\vec v=(9,\ -3)')),
            li(SUB, al(r'2\vec u-3\vec v=(2-9,\ 4-(-3))', r'=(-7,\ 7)'))]
    d = enkel(steg, v(-7, 7), r'Beräkna \(2\vec u\) och \(3\vec v\) var för sig. Var noga med tecknet när du drar bort '
                              r'\(-3\).')
    d['t'] = byt_t(g, gammal, r'Figuren visar \(\vec u=(1,2)\) och \(\vec v=(3,-1)\). Beräkna \(2\vec u-3\vec v\).')
    return d


def u_4_516(g):
    gammal = r'\(\vec u=(4,0)\) och \(\vec v=(-1,2)\). Beräkna \(-\vec u+2\vec v\).'
    har(g, gammal)
    lika(g['rättSvar'], [-6, 4])
    steg = [li(MUL, al(r'-\vec u=(-4,\ 0)', r'2\vec v=(-2,\ 4)')),
            li(ADD, al(r'-\vec u+2\vec v=(-4+(-2),\ 0+4)', r'=(-6,\ 4)'))]
    d = enkel(steg, v(-6, 4), r'\(-\vec u\) är den motsatta vektorn till \(\vec u\).')
    d['t'] = byt_t(g, gammal, r'Bestäm \(-\vec u+2\vec v\) för vektorerna \(\vec u=(4,0)\) och \(\vec v=(-1,2)\) i '
                              r'figuren.')
    return d


def u_4_517(g):
    gammal = r'\(\vec u=(2,-3)\) och \(\vec v=(1,1)\). Beräkna \(3\vec u+4\vec v\).'
    har(g, gammal)
    lika(g['rättSvar'], [10, -5])
    steg = [li(MUL, al(r'3\vec u=(6,\ -9)', r'4\vec v=(4,\ 4)')),
            li(ADD, al(r'3\vec u+4\vec v=(6+4,\ -9+4)', r'=(10,\ -5)'))]
    d = enkel(steg, v(10, -5), 'Räkna ut de två vektorerna först. Lägg sedan ihop x-komponenterna för sig och '
                               'y-komponenterna för sig.')
    d['t'] = byt_t(g, gammal, r'\(\vec u=(2,-3)\) och \(\vec v=(1,1)\) är ritade i figuren. Vad blir '
                              r'\(3\vec u+4\vec v\)?')
    return d


def u_4_518(g):
    gammal = r'\(\vec u=(-2,1)\) och \(\vec v=(0,5)\). Beräkna \(2\vec u-\vec v\).'
    har(g, gammal)
    lika(g['rättSvar'], [-4, -3])
    steg = [li(MUL, mt(r'2\vec u=(-4,\ 2)')),
            li(SUB, al(r'2\vec u-\vec v=(-4-0,\ 2-5)', r'=(-4,\ -3)'))]
    d = enkel(steg, v(-4, -3), r'\(\vec v\) har x-komponenten 0. Vilken komponent ändras när du drar bort \(\vec v\)?')
    d['t'] = byt_t(g, gammal, r'Vilken vektor är \(2\vec u-\vec v\) om \(\vec u=(-2,1)\) och \(\vec v=(0,5)\)?')
    return d


def u_4_519(g):
    har(g, r'Bestäm talet k så att \(k\cdot(2,3)=(8,12)\).')
    lika(g['rättSvar'], 4)
    steg = jamfor(4, r'k\cdot2=8\ \Rightarrow\ k=4', r'4\cdot3=12')
    return enkel(steg, r'\(k=4\)', 'Vilket tal gånger 2 ger 8? Kontrollera att samma tal fungerar för y-komponenten.')


def u_4_520(g):
    har(g, r'Bestäm talet k så att \(k\cdot(-5,1)=(10,-2)\).')
    lika(g['rättSvar'], -2)
    steg = jamfor(-2, r'k\cdot(-5)=10\ \Rightarrow\ k=-2', r'-2\cdot1=-2')
    return enkel(steg, r'\(k=-2\)', r'Båda komponenterna har bytt tecken. Vad säger det om \(k\)?',
                 t=r'Vektorn \((10,-2)\) är \(k\) gånger vektorn \((-5,1)\). Bestäm \(k\).')


def u_4_521(g):
    har(g, r'Bestäm talet k så att \(k\cdot(6,-4)=(3,-2)\).')
    lika(g['rättSvar'], 0.5)
    steg = jamfor(0.5, r'k\cdot6=3\ \Rightarrow\ k=0{,}5', r'0{,}5\cdot(-4)=-2')
    return enkel(steg, r'\(k=0{,}5\)', 'Vektorn blir kortare men behåller riktningen. Då ligger talet mellan 0 och 1.',
                 t=r'Vektorn \((6,-4)\) krymper till \((3,-2)\) utan att byta riktning. Med vilket tal har den '
                   r'multiplicerats?')


# --- Längd och riktning -------------------------------------------------------------------------------------------

def u_4_148(g):
    har(g, r'Hur lång är vektorn \(-3\vec v\)?')
    lika(g['rättSvar'], 15)
    steg = [li(LANGD, mt(r'|-3\vec v|=|-3|\cdot|\vec v|=3\cdot5=15')),
            li('Minustecknet påverkar bara riktningen', p(r'\(-3\vec v\) pekar åt motsatt håll mot \(\vec v\), men '
                                                          r'längden blir inte negativ.'))]
    return enkel(steg, '15')


def u_4_152(g):
    har(g, 'Beskriv vad som händer med vektorns')
    steg = [li(LANGD, p(r'Beloppet \(|k|\) avgör längden och tecknet på \(k\) avgör riktningen.')),
            li(r'\(k\gt1\): längre vektor, samma riktning',
               p(r'Till exempel är \(3\vec v\) tre gånger så lång som \(\vec v\).')),
            li(r'\(0\lt k\lt1\): kortare vektor, samma riktning',
               p(r'Till exempel är \(\tfrac12\vec v\) hälften så lång som \(\vec v\).')),
            li(r'\(k\lt0\): motsatt riktning',
               p(r'Längden multipliceras med \(|k|\). Till exempel är \(-2\vec v\) dubbelt så lång som \(\vec v\) och '
                 r'pekar åt motsatt håll.'))]
    return enkel(steg, r'\(k\gt1\) ger en längre och \(0\lt k\lt1\) en kortare vektor med samma riktning. '
                       r'\(k\lt0\) ger motsatt riktning, och längden multipliceras med \(|k|\).')


def u_4_191(g):
    har(g, 'En vektor har längden 7.')
    # Samma text som 4.148 och 4.524 (”En vektor har längden …”). Nytt sammanhang.
    steg = [li(LANGD, mt(r'|4\vec s|=4\cdot|\vec s|=4\cdot7\text{ m}=28\text{ m}')),
            li('Tolka', p(r'Talet 4 är positivt, så \(4\vec s\) har samma riktning och är fyra gånger så lång.'))]
    return enkel(steg, '28 m', 'Talet 4 är positivt. Vad händer då med längden?',
                 t=r'En sparkcykel rullar 7 m enligt förflyttningsvektorn \(\vec s\). Hur lång är förflyttningen '
                   r'\(4\vec s\)?',
                 rättSvar=28, svarEnhet='m', svarFormat='numeriskt')


def u_4_523(g):
    har(g, 'multipliceras med −2.')
    steg = [li(LANGD, mt(r'|-2\vec v|=|-2|\cdot|\vec v|=2|\vec v|')),
            li('Minustecknet vänder riktningen', p(r'\(-2\vec v\) pekar åt motsatt håll mot \(\vec v\).'))]
    return enkel(steg, 'Den blir dubbelt så lång och får motsatt riktning.',
                 'Dela upp −2 i talet 2 och minustecknet. Vad gör var och en av dem?')


def u_4_524(g):
    har(g, r'Hur lång är \(\frac{1}{3}\vec v\)?')
    steg = [li(LANGD, mt(r'\left|\tfrac13\vec v\right|=\tfrac13\cdot6=2'))]
    return enkel(steg, '2', 'Vad händer med längden när du tar en tredjedel av vektorn?')


def u_4_788(g):
    har(g, 'Kraften ändras till')
    lika(g['rättSvar'], 9)
    steg = [li(LANGD, mt(r'|0{,}5\vec F|=0{,}5\cdot18\text{ N}=9\text{ N}'))]
    return enkel(steg, '9 N')


# --- Vektorer på räknesätt med flera steg ------------------------------------------------------------------------

def u_4_562(g):
    har(g, r'Vilken vektor är \(2\vec u+\vec v\)?')
    # Samma vektorer och samma uttryck som 4.486. Nya vektorer.
    u, w = (2, -1), (-3, 4)
    lika((2 * u[0] + w[0], 2 * u[1] + w[1]), (1, 2))
    lika((u[0] + 2 * w[0], u[1] + 2 * w[1]), (-4, 7))
    lika((u[0] + w[0], u[1] + w[1]), (-1, 3))
    steg = [li(MUL, mt(r'2\vec u=2(2,\ -1)=(4,\ -2)')),
            li(ADD, al(r'2\vec u+\vec v=(4+(-3),\ -2+4)', r'=(1,\ 2)'))]
    alt = [{'txt': r'\((-4,7)\)', 'ratt': False,
            'kommentar': r'(−4, 7) är \(\vec u+2\vec v\). Det är \(\vec u\) som ska fördubblas.'},
           {'txt': r'\((-1,3)\)', 'ratt': False, 'kommentar': r'(−1, 3) är \(\vec u+\vec v\). \(\vec u\) ska fördubblas.'},
           {'txt': r'\((1,3)\)', 'ratt': False,
            'kommentar': r'Även y-komponenten i \(\vec u\) ska fördubblas: 2 · (−1) + 4 = 2.'},
           {'txt': r'\((1,2)\)', 'ratt': True}]
    return enkel(steg, v(1, 2), r'Multiplicera \(\vec u\) med 2 först och addera sedan \(\vec v\) komponent för '
                                r'komponent.',
                 t=r'\(\vec u=(2,-1)\) och \(\vec v=(-3,4)\). Vilken vektor är \(2\vec u+\vec v\)?', alternativ=alt)


def u_4_784(g):
    har(g, r'Beräkna \(2\vec u+\vec v\).')
    lika(g['rättSvar'], [5, 1])
    steg = [li(MUL, mt(r'2\vec u=2(1,\ -2)=(2,\ -4)')),
            li(ADD, al(r'2\vec u+\vec v=(2+3,\ -4+5)', r'=(5,\ 1)'))]
    return enkel(steg, v(5, 1))


def u_4_785(g):
    har(g, r'Beräkna \(\vec u-2\vec v\).')
    lika(g['rättSvar'], [2, 5])
    steg = [li(MUL, mt(r'2\vec v=2(1,\ -1)=(2,\ -2)')),
            li(SUB, al(r'\vec u-2\vec v=(4-2,\ 3-(-2))', r'=(2,\ 5)'))]
    return enkel(steg, v(2, 5))


def u_4_786(g):
    har(g, r'Bestäm vektorn \(\vec v\) om')
    lika(g['rättSvar'], [4, -4])
    steg = [li(r'Dra \((1,\ 3)\) från båda leden', al(r'2\vec v=(9,\ -5)-(1,\ 3)', r'=(8,\ -8)')),
            li('Dela båda komponenterna med 2', mt(r'\vec v=(4,\ -4)')),
            li('Kontroll', mt(r'2(4,\ -4)+(1,\ 3)=(9,\ -5)'))]
    return enkel(steg, v(4, -4))


def u_4_780(g):
    har(g, r'Bestäm \(3\vec u\).')
    lika(g['rättSvar'], [6, 3])
    steg = [li(MUL, al(r'3\vec u=3(2,\ 1)', r'=(6,\ 3)')),
            li('Tolka i figuren', p(r'\(3\vec u\) pekar åt samma håll som \(\vec u\) och är tre gånger så lång.'))]
    return enkel(steg, v(6, 3))


def u_4_781(g):
    har(g, r'Bestäm \(-\vec u\).')
    lika(g['rättSvar'], [4, -7])
    steg = [li(MOTSATT, mt(r'-\vec u=-(-4,\ 7)=(4,\ -7)'))]
    return enkel(steg, v(4, -7))


def u_4_782(g):
    har(g, 'Varje timme förflyttar sig en båt')
    lika(g['rättSvar'], [18, 6])
    steg = [li(MUL, p('Tre timmar ger tre gånger förflyttningen.'), al(r'3(6,\ 2)', r'=(18,\ 6)'))]
    return enkel(steg, r'\((18,\ 6)\) km')


# --- Parallella vektorer ------------------------------------------------------------------------------------------

def u_4_112(g):
    har(g, 'Vilket värde har \\(a\\), och vilket tal multiplicerar du med?')
    lika(g['rättSvar'], [8, 2])
    nara(math.hypot(8, 6), 10)
    steg = [li(PAR, p(r'\(\vec v\) är \((4,\ 3)\) gånger ett positivt tal \(k\):'), mt(r'(a,\ 6)=k(4,\ 3)=(4k,\ 3k)')),
            li('y-komponenten ger talet', mt(r'3k=6\ \Rightarrow\ k=2')),
            li(r'x-komponenten ger \(a\)', mt(r'a=4k=4\cdot2=8')),
            li(ABS + ' (kontroll)', mt(r'|(8,\ 6)|=\sqrt{8^2+6^2}=\sqrt{100}=10'))]
    return enkel(steg, r'\(a=8\), och talet är 2', r'Skriv \((a,6)=k(4,3)\) och börja med y-komponenten.')


def u_4_144(g):
    har(g, 'ska vara parallell med \\(\\vec u\\) men peka i motsatt riktning mot \\(\\vec v\\)')
    lika(g['rättSvar'], [-4, -10])
    a = jamfor(-4, r'k\cdot3=-12\ \Rightarrow\ k=-4', r'-4\cdot(-5)=20')
    b = [li('Bestäm riktningen', p(r'\(k=-4\lt0\), så \(\vec v\) pekar motsatt mot \(\vec u\). Om \(\vec w\) ska peka '
                                   r'motsatt mot \(\vec v\) har den samma riktning som \(\vec u\), alltså '
                                   r'\(\vec w=t\vec u\) med \(t\gt0\).')),
         li('x-komponenten ger talet', mt(r't\cdot3=6\ \Rightarrow\ t=2')),
         li(r'y-komponenten ger \(a\)', mt(r'a=2\cdot(-5)=-10'))]
    return dict(s=delad([facit(a, r'\(k=-4\)'), facit(b, r'\(a=-10\)')]))


def u_4_522(g):
    har(g, r'Vilken av vektorerna är parallell med \((2,-3)\)?')
    steg = [li(PAR, p(r'Undersök om samma tal \(k\) fungerar för båda komponenterna.')),
            li(r'Pröva \((-4,\ 6)\)', mt(r'(-4,\ 6)=-2\cdot(2,\ -3)')),
            li('De andra alternativen', p(r'För \((4,-5)\) ger x-komponenten \(k=2\), men \(2\cdot(-3)=-6\ne-5\). '
                                          r'\((2,3)\) och \((3,-2)\) går inte heller att skriva som ett tal gånger '
                                          r'\((2,-3)\).'))]
    return enkel(steg, r'\((-4,6)\)', 'Två vektorer är parallella om den ena är ett tal gånger den andra. Samma tal måste '
                                      'fungera för båda komponenterna.')


def u_4_563(g):
    har(g, r'Vilken av vektorerna är parallell med \(\vec u=(2,-3)\)?')
    # Samma fråga som 4.522. Ny basvektor och ett tal som inte är ett heltal.
    lika((-1.5 * -6, -1.5 * 4), (9, -6))
    steg = [li(PAR, p(r'Dela komponenterna i alternativet med komponenterna i \(\vec u\). Samma kvot båda gångerna '
                      r'betyder parallella vektorer.')),
            li(r'Pröva \((9,\ -6)\)', al(r'\dfrac{9}{-6}=-1{,}5\quad\text{och}\quad\dfrac{-6}{4}=-1{,}5',
                                         r'(9,\ -6)=-1{,}5\cdot(-6,\ 4)')),
            li('De andra ger olika kvoter', p(r'\((-3,-2)\): \(0{,}5\) och \(-0{,}5\). \((6,4)\): \(-1\) och \(1\). '
                                              r'\((4,-6)\): \(-\tfrac23\) och \(-1{,}5\).'))]
    alt = [{'txt': r'\((6,4)\)', 'ratt': False,
            'kommentar': r'Bara x-komponenten har bytt tecken. Kvoterna blir −1 och 1.'},
           {'txt': r'\((9,-6)\)', 'ratt': True},
           {'txt': r'\((-3,-2)\)', 'ratt': False,
            'kommentar': r'−3 = 0,5 · (−6), men −2 är inte 0,5 · 4.'},
           {'txt': r'\((4,-6)\)', 'ratt': False,
            'kommentar': r'Komponenterna har bytt plats. Kvoterna blir \(-\tfrac23\) och −1,5.'}]
    return enkel(steg, r'\((9,-6)\)', r'Dela komponenterna i varje alternativ med komponenterna i \(\vec u\). Får du '
                                      r'samma tal båda gångerna?',
                 t=r'Vilken av vektorerna är parallell med \(\vec u=(-6,4)\)?', alternativ=alt)


def u_4_564(g):
    har(g, r'Vektorn \(\vec u=(4,k)\) är parallell med \(\vec v=(2,5)\).')
    lika(g['rättSvar'], 10)
    steg = [li(PAR, mt(r'(4,\ k)=t(2,\ 5)')),
            li('x-komponenten ger talet', mt(r'2t=4\ \Rightarrow\ t=2')),
            li(r'y-komponenten ger \(k\)', mt(r'k=2\cdot5=10'))]
    return enkel(steg, r'\(k=10\)')


def u_4_783(g):
    har(g, 'Med vilket tal har')
    lika(g['rättSvar'], -4)
    steg = jamfor(-4, r'k\cdot3=-12\ \Rightarrow\ k=-4', r'-4\cdot(-1)=4')
    return enkel(steg, r'\(-4\)')


def u_4_787(g):
    har(g, r'Vilken av vektorerna pekar åt exakt samma håll som \((4,\ 6)\) men är kortare?')
    steg = [li(PAR, p(r'Samma riktning betyder ett positivt tal gånger \((4,\ 6)\). Är talet mindre än 1 blir '
                      r'vektorn kortare.')),
            li(r'Pröva \((2,\ 3)\)', mt(r'(2,\ 3)=0{,}5\cdot(4,\ 6)')),
            li('De andra alternativen', p(r'\((6,\ 4)\) är inte ett tal gånger \((4,\ 6)\). I \((-4,\ 6)\) och '
                                          r'\((4,\ -6)\) har bara en komponent bytt tecken.'))]
    d = enkel(steg, r'\((2,\ 3)\)', r'Samma riktning betyder ett positivt tal gånger \((4,6)\). Kortare betyder att '
                                    r'talet är mindre än 1.')
    d['t'] = byt_t(g, 'pekar åt exakt samma håll', 'pekar åt samma håll')
    return d


def u_4_789(g):
    har(g, r'Bestäm \(m\).')
    lika(g['rättSvar'], -6)
    steg = [li(PAR, mt(r'(m,\ 9)=k(2,\ -3)')),
            li('y-komponenten ger talet', mt(r'-3k=9\ \Rightarrow\ k=-3')),
            li(r'x-komponenten ger \(m\)', mt(r'm=2\cdot(-3)=-6'))]
    return enkel(steg, r'\(m=-6\)')


# --- Punkter och sträckor ------------------------------------------------------------------------------------------

def u_4_146(g):
    har(g, 'Bestäm alla möjliga koordinater för C och förklara varför två lösningar finns.')
    steg = [li('Vektorn från A till B', mt(r'\overrightarrow{AB}=(7-1,\ 5-2)=(6,\ 3)')),
            li(r'Fall 1: C ligger mellan A och B',
               p(r'Då är \(|AC|+|BC|=|AB|\). Med \(|AC|=2|BC|\) delas \(AB\) i tre lika delar, och '
                 r'\(|AC|=\tfrac23|AB|\).'),
               al(r'C=A+\tfrac23\overrightarrow{AB}', r'=(1,\ 2)+(4,\ 2)=(5,\ 4)')),
            li(r'Fall 2: C ligger bortom B',
               p(r'Då är \(|AC|=|AB|+|BC|\). Med \(|AC|=2|BC|\) blir \(|BC|=|AB|\), så B är mittpunkt på \(AC\).'),
               al(r'C=A+2\overrightarrow{AB}', r'=(1,\ 2)+(12,\ 6)=(13,\ 8)')),
            li('C kan inte ligga bortom A', p(r'Där är C närmare A än B, alltså \(|AC|\lt|BC|\).')),
            li('Kontroll', al(r'C=(5,\ 4):\ \overrightarrow{AC}=(4,\ 2),', r'\overrightarrow{CB}=(2,\ 1)',
                              r'C=(13,\ 8):\ \overrightarrow{AC}=(12,\ 6),', r'\overrightarrow{BC}=(6,\ 3)'),
               p('I båda fallen är AC dubbelt så lång som BC.'))]
    return enkel(steg, r'\(C=(5,\ 4)\) eller \(C=(13,\ 8)\), eftersom C kan ligga både mellan A och B och bortom B',
                 'Rita linjen genom A och B. Var kan en punkt ligga som är dubbelt så långt från A som från B? Pröva '
                 'ett läge mellan punkterna och ett läge utanför.')


def u_4_149(g):
    har(g, r'Motivera varför två fall måste undersökas.')
    for k in (0.5, 2):
        nara(1 + k, 3 * abs(1 - k))
    steg = [li(r'Skriv båda vektorerna som tal gånger \(\vec u\)',
               al(r'\vec u+\vec v=\vec u+k\vec u=(1+k)\vec u', r'\vec u-\vec v=(1-k)\vec u')),
            li(LANGD, al(r'|\vec u+\vec v|=(1+k)|\vec u|', r'|\vec u-\vec v|=|1-k|\cdot|\vec u|'),
               p(r'\(1+k\gt0\) eftersom \(k\gt0\), men \(1-k\) kan vara både positivt och negativt.')),
            li(r'Dela med \(|\vec u|\), som inte är 0', mt(r'1+k=3|1-k|')),
            li(r'Fall 1: \(0\lt k\lt1\), då är \(|1-k|=1-k\)', al(r'1+k=3-3k', r'4k=2\ \Rightarrow\ k=\tfrac12')),
            li(r'Fall 2: \(k\ge1\), då är \(|1-k|=k-1\)', al(r'1+k=3k-3', r'2k=4\ \Rightarrow\ k=2')),
            li('Varför två fall?', p(r'\(|1-k|\) skrivs olika beroende på om \(\vec v\) är kortare eller längre än '
                                     r'\(\vec u\). Båda lägena ger en lösning, och varje lösning ligger i sitt fall.'))]
    d = enkel(steg, r'\(k=\tfrac12\) eller \(k=2\)')
    d['t'] = byt_t(g, r'\(\vec u\neq0\)', r'\(\vec u\neq\vec 0\)')
    return d


def u_4_150(g):
    har(g, r'Du startar i \(A=(5,1)\) och går i motsatt riktning mot \(\vec u\).')
    lika(g['rättSvar'], ['(-6,9)', '(-1,10)', '3*sqrt(13)'])
    nara(math.hypot(-6, 9), 3 * math.sqrt(13))
    a = [li(r'Motsatt riktning och tre gånger så lång ger talet \(-3\)', al(r'-3\vec u=-3(2,\ -3)', r'=(-6,\ 9)'))]
    b = [li('Slutpunkten är startpunkten plus förflyttningen', al(r'B=(5,\ 1)+(-6,\ 9)', r'=(-1,\ 10)'))]
    c = [li(ABS, al(r'AB=|(-6,\ 9)|=\sqrt{(-6)^2+9^2}', r'=\sqrt{117}=3\sqrt{13}\approx10{,}8'))]
    return flerdel([('', a, v(-6, 9), r'Ska talet framför \(\vec u\) vara positivt eller negativt? Hur stort ska det '
                                      r'vara?', ''),
                    ('', b, r'\(B=(-1,\ 10)\)', 'Lägg förflyttningen till startpunkten A.', ''),
                    ('', c, r'\(AB=3\sqrt{13}\approx10{,}8\)', 'Avståndet AB är längden av förflyttningsvektorn.', '')],
                   ledtrad='Motsatt riktning betyder ett negativt tal. Slutpunkten får du genom att lägga '
                           'förflyttningen till A.',
                   svarFormat=['vektor', 'punkt', 'numeriskt'])


def u_4_578(g):
    har(g, r'Bestäm koordinaterna för \(P\).')
    lika(g['rättSvar'], [8, 7])
    steg = [li('Vektorn från A till B', mt(r'\overrightarrow{AB}=(10-2,\ 9-1)=(8,\ 8)')),
            li(MUL, mt(r'\overrightarrow{AP}=\tfrac34(8,\ 8)=(6,\ 6)')),
            li('Gå från A', mt(r'P=(2+6,\ 1+6)=(8,\ 7)')),
            li('Kontroll', p(r'\(\overrightarrow{PB}=(2,\ 2)\), alltså en fjärdedel av \(\overrightarrow{AB}\).'))]
    return enkel(steg, r'\(P=(8,\ 7)\)')


ANDRINGAR = andringar(globals())
lika(len(ANDRINGAR), 48)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
