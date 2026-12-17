r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `vektor_absolutbelopp` (Vektorns längd, 47 uppgifter).

Brister:
- Facit var en rad med ”Vektorns längd: \(|(x,y)|=\sqrt{x^2+y^2}\)” och ett uttryck. Uppgifterna med två villkor hade
  ”Steg 1:” följt av en löpande lösning. Delkorten i 4.135 och 4.156 hade bara en metodmening (”Metod: Vektorns
  absolutbelopp är dess längd. På formelbladet finns …”) och svaret, och delkorten i 4.109, 4.135 och 4.156 hade samma
  allmänna ledtråd. Nu har alla facit steglistor med regeln i rubriken och insättningen i samma steg.
- Andragradsekvationerna i 4.138 och 4.140 löstes med faktorisering. Enligt FACITMALL löses de grafiskt (graf med
  avläst skärning) med pq-formeln som alternativ, och uppgifterna får `geogebra: true`.
- Mallserier:
  - 4.493–4.498 hade exakt samma text och ledtråd. Nu har de olika frågor och ledtrådar som pekar på just den vektorn.
  - 4.499–4.502 hade två textmallar och samma ledtråd. Nu handlar 4.499 om en geting, 4.500 om en vektor i ett rutnät
    och 4.501 om en segelbåt.
  - 4.503–4.505 hade samma text. 4.504 handlar nu om en karta, och 4.505 har nya punkter.
  - 4.506 och 4.507 hade samma text och har nu olika frågor.
- Kloner: samma vektor förekom i flera uppgifter, till exempel (5, 12) i 4.08 och 4.495, (−7, ±24) i 4.141 och 4.505,
  (±9, ±12) i 4.189, 4.195, 4.498 och 4.156 a, (0, −7) i 4.135 c och 4.497, (−8, ±15) i 4.156 b och 4.496 och
  (3, 4) eller (6, 8) i fem uppgifter. 4.08, 4.27, 4.133, 4.137, 4.189, 4.195, 4.505 och delarna i 4.135 och 4.156
  har nya vektorer och i några fall ett sammanhang (robotdammsugare, terrängbil).
- Avrundade svar med toleranser och instruktionen ”Avrunda till två decimaler” är nu exakta värden med `tolerans` 1e-9
  och utan instruktion (4.499–4.502, 4.793, 4.797 och 4.799). Svar som saknade enhet trots sammanhang har fått den.
- Låsta svar: 4.790–4.799 har svar som `ma1-omgang-f-2026-10-24.test.js` låser (värde och unikt svar i området). De
  exakta värdena i 4.793, 4.797 och 4.799 ligger inom testets tolerans 0,005, och inga nya svar krockar med dem.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-vektor-absolutbelopp-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad, Plot, ROD, BLA, INK  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'vektor_absolutbelopp'

ABS = r'Vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)'
AB = r'Vektorn från A till B: \(\overrightarrow{AB}=(x_B-x_A,\ y_B-y_A)\)'
EXAKT = dict(tolerans=1e-9, kgInstruktion=None)


def langd(x, y):
    return math.hypot(x, y)


def byt_t(g, gammal, ny):
    assert g['t'].count(gammal) == 1, (g['id'], gammal)
    return g['t'].replace(gammal, ny)


def u_4_08(g):
    har(g, 'Hur lång är vektorn \\((5,12)\\)?')
    # (5, 12) fanns också i 4.495.
    lika(langd(9, 40), 41)
    steg = [li(ABS, al(r'|(9,\ 40)|=\sqrt{9^2+40^2}', r'=\sqrt{81+1600}=\sqrt{1681}=41'))]
    return enkel(steg, '41', 'Komponenterna 9 och 40 är kateter i en rätvinklig triangel. Vektorn är hypotenusan.',
                 t=r'Hur lång är vektorn \((9,40)\)?', rättSvar='41')


def u_4_26(g):
    har(g, 'har koordinatformen \\((a,4)\\) och längden 5')
    steg = [li(r'Längden 5 ger en ekvation: \(\sqrt{a^2+4^2}=5\)', al(r'a^2+4^2=5^2', r'a^2+16=25', r'a^2=9')),
            li('Två tal har kvadraten 9', mt(r'a=-3\quad\text{eller}\quad a=3')),
            li('Tolka svaret', p(r'Vektorerna \((-3,\ 4)\) och \((3,\ 4)\) är lika långa. De är spegelbilder av varandra i '
                                 r'y-axeln.'))]
    return enkel(steg, r'\(a=-3\) eller \(a=3\)')


def u_4_27(g):
    har(g, 'Bestäm absolutbeloppet av \\((3,4)\\).')
    lika(langd(16, -30), 34)
    steg = [li(r'Absolutbeloppet är vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'|\vec p|=\sqrt{16^2+(-30)^2}', r'=\sqrt{256+900}=\sqrt{1156}=34'))]
    return enkel(steg, '34', 'Absolutbeloppet är vektorns längd. Kvadrera båda komponenterna, även den negativa.',
                 t=r'Vektorn från origo till punkten \((16,-30)\) heter \(\vec p\). Bestäm \(|\vec p|\).', rättSvar='34')


def u_4_109(g):
    har(g, 'Skriv \\(\\vec w\\) i koordinatform.')
    a = [li(r'Addera komponent för komponent: \(\vec u+\vec v=(u_x+v_x,\ u_y+v_y)\)',
            mt(r'\vec w=(3+(-1),\ 2+4)=(2,\ 6)'))]
    b = [li(ABS, al(r'|\vec w|=\sqrt{2^2+6^2}=\sqrt{40}', r'=\sqrt{4\cdot10}=2\sqrt{10}\approx6{,}32'))]
    return flerdel([('', a, r'\(\vec w=(2,\ 6)\)', 'Lägg ihop x-komponenterna för sig och y-komponenterna för sig.', ''),
                    ('', b, r'\(|\vec w|=2\sqrt{10}\approx6{,}32\)',
                     r'Komponenterna i \(\vec w\) är kateter i en rätvinklig triangel.', '')])


def u_4_110(g):
    har(g, 'förklara varför minustecknet inte påverkar svaret')
    a = [li(ABS, mt(r'|\vec u|=\sqrt{3^2+4^2}=\sqrt{25}=5'))]
    b = [li('Multiplicera komponenterna med 2', mt(r'2\vec u=(6,\ 8)')),
         li('Bestäm längden', mt(r'|2\vec u|=\sqrt{6^2+8^2}=\sqrt{100}=10'), p('Vektorn blir dubbelt så lång.'))]
    c = [li(r'Multiplicera komponenterna med \(-3\)', mt(r'-3\vec u=(-9,\ -12)')),
         li('Bestäm längden', al(r'|-3\vec u|=\sqrt{(-9)^2+(-12)^2}', r'=\sqrt{225}=15')),
         li('Minustecknet vänder bara riktningen',
            p(r'Komponenterna kvadreras i längdformeln, så tecknen försvinner. Allmänt gäller '
              r'\(|k\vec u|=|k|\cdot|\vec u|\), här \(3\cdot5=15\).'))]
    return flerdel([('', a, '5', 'Komponenterna 3 och 4 är kateter i en rätvinklig triangel.', ''),
                    ('', b, '10', r'Bestäm först \(2\vec u\). Hur förhåller sig längden till längden av \(\vec u\)?', ''),
                    ('', c, '15. Minustecknet ändrar riktningen men inte längden.',
                     'Vad händer med tecknen när komponenterna kvadreras?', '')])


def u_4_111(g):
    har(g, 'har absolutbelopp \\(\\sqrt{41}\\)')
    steg = [li(r'Längden \(\sqrt{41}\) ger \(x^2+4^2=41\)', al(r'x^2=41-16=25', r'x=-5\quad\text{eller}\quad x=5')),
            li(r'Pröva \(x=5\) i det andra villkoret', al(r'\vec v+(2,\ -1)=(7,\ 3)', r'|(7,\ 3)|=\sqrt{49+9}=\sqrt{58}')),
            li(r'Pröva \(x=-5\)', al(r'\vec v+(2,\ -1)=(-3,\ 3)', r'|(-3,\ 3)|=\sqrt{9+9}=\sqrt{18}'))]
    return enkel(steg, r'\(x=-5\) eller \(x=5\). Bara \(x=5\) uppfyller det andra villkoret.')


def u_4_133(g):
    har(g, 'Bestäm absolutbeloppet av vektorn \\((6,8)\\).')
    nara(langd(1.2, 0.5), 1.3)
    steg = [li(r'Förflyttningens längd är vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'\sqrt{1{,}2^2+0{,}5^2}=\sqrt{1{,}44+0{,}25}', r'=\sqrt{1{,}69}=1{,}3'))]
    return enkel(steg, '1,3 m', 'Komponenterna 1,2 m och 0,5 m är kateter i en rätvinklig triangel.',
                 t=r'En robotdammsugare åker rakt fram enligt vektorn \((1{,}2;\ 0{,}5)\) m. Hur lång är förflyttningen?',
                 rättSvar=1.3, tolerans=1e-9, svarFormat='numeriskt', svarEnhet='m')


def u_4_134(g):
    har(g, 'är parallell med \\(x\\)-axeln och pekar åt höger')
    steg = [li(r'\(|\vec u|=5\) ger \(a^2+4^2=5^2\)', al(r'a^2=9', r'a=-3\quad\text{eller}\quad a=3')),
            li('Teckna vektorn', mt(r'\vec u+k\vec v=(a+k,\ 4-2k)')),
            li('Parallell med x-axeln: y-komponenten är 0', mt(r'4-2k=0\quad\Rightarrow\quad k=2')),
            li('Pekar åt höger: x-komponenten är positiv',
               p(r'Med \(k=2\) blir vektorn \((a+2,\ 0)\). \(a=3\) ger \((5,\ 0)\), som pekar åt höger. \(a=-3\) ger '
                 r'\((-1,\ 0)\), som pekar åt vänster.'))]
    return enkel(steg, r'\(a=3\) och \(k=2\)')


def u_4_135(g):
    har(g, 'Beräkna vektorernas absolutbelopp.')
    a = [li(ABS, mt(r'\sqrt{4^2+(-3)^2}=\sqrt{25}=5'))]
    b = [li('Båda komponenterna är negativa, men kvadraterna blir positiva', mt(r'\sqrt{(-6)^2+(-8)^2}=\sqrt{100}=10'))]
    c = [li('x-komponenten är 0, så vektorn är lodrät', mt(r'\sqrt{0^2+9^2}=9'),
            p('Längden är beloppet av y-komponenten.'))]
    return flerdel([('', a, '5', r'Komponenterna är kateter. Vad blir \((-3)^2\)?', ''),
                    ('', b, '10', 'Även negativa komponenter ger positiva kvadrater.', ''),
                    ('', c, '9', 'Vektorn går rakt uppåt. Hur lång är den?', '')],
                   g=g, byt=[(r'\((3,4)\)', r'\((4,-3)\)'), (r'\((-8,6)\)', r'\((-6,-8)\)'), (r'\((0,-7)\)', r'\((0,9)\)')],
                   rättSvar=['5', '10', '9'])


def u_4_136(g):
    har(g, 'Vilket \\(x\\) ger den kortaste nya vektorn?')
    a = [li(r'\(|\vec v|=13\) ger \(x^2+12^2=13^2\)', al(r'x^2=169-144=25', r'x=-5\quad\text{eller}\quad x=5'))]
    b = [li(r'\(x=5\)', al(r'\vec v-(3,\ 4)=(5-3,\ 12-4)', r'=(2,\ 8)', r'|(2,\ 8)|=\sqrt{68}=2\sqrt{17}')),
         li(r'\(x=-5\)', al(r'\vec v-(3,\ 4)=(-5-3,\ 12-4)', r'=(-8,\ 8)', r'|(-8,\ 8)|=\sqrt{128}=8\sqrt2'))]
    c = [li('Jämför längderna', al(r'2\sqrt{17}=\sqrt{68}\approx8{,}25', r'8\sqrt2=\sqrt{128}\approx11{,}31'),
            p('Talet under rottecknet är minst när x = 5.'))]
    return flerdel([('', a, r'\(x=-5\) eller \(x=5\)',
                     'Kvadrera längdvillkoret. Ett tal och dess motsats har samma kvadrat.', ''),
                    ('', b, r'\(2\sqrt{17}\) när \(x=5\) och \(8\sqrt2\) när \(x=-5\)',
                     'Subtrahera komponent för komponent för varje x-värde och bestäm sedan längden.', ''),
                    ('', c, r'\(x=5\)', 'Jämför talen under rottecknet.', '')])


def u_4_137(g):
    har(g, 'Hur stort är absolutbeloppet av vektorn \\((-5,12)\\)?')
    lika(langd(-12, 35), 37)
    steg = [li(ABS, al(r'\sqrt{(-12)^2+35^2}=\sqrt{144+1225}', r'=\sqrt{1369}=37'))]
    return enkel(steg, '37', r'Vad blir \((-12)^2\)? Lägg ihop kvadraterna och dra roten ur.',
                 t=r'Hur stort är absolutbeloppet av vektorn \((-12,35)\)?', rättSvar='37')


def graf_4_138():
    f = lambda a: a ** 2 + (a + 1) ** 2  # noqa: E731
    Pl = Plot(-9, 8, 0, 130, W=380, H=270, ml=50).axlar(xt=(-8, -6, -4, -2, 2, 4, 6), yt=(20, 40, 60, 80, 100, 120),
                                                         xlabel='a')
    Pl.streck(-9, 85, 8, 85, ROD, 1.8, '7 5')
    Pl.kurva(f, -8.5, 7.5)
    Pl.punkt(-7, 85, '(−7, 85)', 8, 22)
    Pl.punkt(6, 85, '(6, 85)', -8, 22, anchor='end')
    Pl.text(-4, 91, 'y = 85', ROD, 14)
    return Pl.svg('Grafen till y = a² + (a + 1)², en uppåtvänd parabel med minsta värdet nära a = −0,5, och den '
                  'vågräta linjen y = 85. De skär varandra där a = −7 och a = 6.')


def u_4_138(g):
    har(g, 'har längden \\(\\sqrt{85}\\)')
    for a in (-7, 6):
        lika(a ** 2 + (a + 1) ** 2, 85)
    steg = [li(r'Längden \(\sqrt{85}\) ger en ekvation', mt(r'a^2+(a+1)^2=85')),
            li('Lös ekvationen grafiskt', p(r'Rita \(y=a^2+(a+1)^2\) och den vågräta linjen \(y=85\).'), graf_4_138(),
               p(r'Graferna skär varandra där \(a=-7\) och \(a=6\).')),
            li('Alternativ: pq-formeln', p(r'Utveckla: \(a^2+a^2+2a+1=85\), alltså \(2a^2+2a-84=0\). Dela med 2:'),
               al(r'a^2+a-42=0', r'a=-\frac12\pm\sqrt{\frac14+42}', r'=-\frac12\pm\frac{13}{2}')),
            li('Kontroll', p(r'\(a=6\) ger \((6,\ 7)\) och \(36+49=85\). \(a=-7\) ger \((-7,\ -6)\) och \(49+36=85\).'))]
    return enkel(steg, r'\(a=-7\) eller \(a=6\)',
                 'Kvadrera längdvillkoret så att rottecknet försvinner. Lös sedan ekvationen grafiskt.',
                 geogebra=True, miniräknare=True)


def u_4_139(g):
    har(g, 'Figuren visar \\(\\vec v=(4,3)\\).')
    steg = [li(ABS, mt(r'|\vec v|=\sqrt{4^2+3^2}=\sqrt{25}=5')),
            li('Jämför med figuren', p('Vektorn är hypotenusa i en rätvinklig triangel med kateterna 4 och 3.'))]
    return enkel(steg, r'\(|\vec v|=5\)')


def graf_4_140():
    f = lambda k: 2 * k ** 2 - 2 * k + 1  # noqa: E731
    h = lambda k: 5 * k ** 2 - 20 * k + 25  # noqa: E731
    Pl = Plot(0, 5.5, 0, 60, W=380, H=270, ml=46).axlar(xt=(1, 2, 3, 4, 5), yt=(10, 20, 30, 40, 50), xlabel='k')
    Pl.kurva(f, 0, 5.5)
    Pl.kurva(h, 0, 2 + math.sqrt(11) - 0.01, color=ROD)
    Pl.punkt(2, 5, '(2, 5)', -8, -12, anchor='end', color=INK)
    Pl.punkt(4, 25, '(4, 25)', 10, 18, color=INK)
    Pl.text(0.15, 55, 'y = |u|² = 5k² − 20k + 25', ROD, 13, 'start')
    Pl.text(0.15, 47, 'y = |v|² = 2k² − 2k + 1', BLA, 13, 'start')
    return Pl.svg('Graferna till y = 2k² − 2k + 1 och y = 5k² − 20k + 25 för k mellan 0 och 5,5. De skär varandra '
                  'i punkterna (2, 5) och (4, 25).')


def u_4_140(g):
    har(g, 'Vilken lösning ger gemensamt absolutbelopp 5?')
    for k in (2, 4):
        lika(k ** 2 + (k - 1) ** 2, (2 * k - 3) ** 2 + (4 - k) ** 2)
    a = [li(r'Lika långa vektorer har lika stora kvadrerade längder: \(|\vec v|^2=|\vec u|^2\)',
            al(r'|\vec v|^2=k^2+(k-1)^2', r'=2k^2-2k+1', r'|\vec u|^2=(2k-3)^2+(4-k)^2', r'=5k^2-20k+25')),
         li('Lös ekvationen grafiskt',
            p(r'Rita \(y=2k^2-2k+1\) och \(y=5k^2-20k+25\).'), graf_4_140(),
            p(r'Graferna skär varandra där \(k=2\) och \(k=4\).')),
         li('Alternativ: pq-formeln', p(r'Samla allt i ett led: \(3k^2-18k+24=0\). Dela med 3:'),
            al(r'k^2-6k+8=0', r'k=3\pm\sqrt{9-8}=3\pm1'))]
    b = [li(r'Sätt in k i \(\vec v=(k,\ k-1)\)', al(r'k=2:\ |(2,\ 1)|=\sqrt{4+1}=\sqrt5', r'k=4:\ |(4,\ 3)|=\sqrt{16+9}=5')),
         li(r'Kontroll med \(\vec u=(2k-3,\ 4-k)\)',
            p(r'\(k=2\) ger \((1,\ 2)\) med längden \(\sqrt5\), och \(k=4\) ger \((5,\ 0)\) med längden 5.'))]
    c = [li('Välj den lösning där längden är 5', p(r'Det gäller \(k=4\), där båda vektorerna har längden 5.'))]
    return dict(s=delad([facit(a, r'\(k=2\) eller \(k=4\)'), facit(b, r'\(\sqrt5\) när \(k=2\) och 5 när \(k=4\)'),
                         facit(c, r'\(k=4\)')]),
                ledtrad=p('Jämför de kvadrerade längderna, så slipper du rottecken. Lös ekvationen grafiskt och beräkna '
                          'sedan längden för varje lösning.'),
                geogebra=True, miniräknare=True)


def u_4_141(g):
    har(g, 'Bestäm absolutbeloppet av \\((-7,-24)\\).')
    steg = [li(ABS, al(r'\sqrt{(-7)^2+(-24)^2}=\sqrt{49+576}', r'=\sqrt{625}=25'))]
    return enkel(steg, '25', 'Båda komponenterna är negativa. Vad händer med tecknen när du kvadrerar?')


def u_4_142(g):
    har(g, 'Bestäm en vektor med samma riktning som \\(\\vec u\\) och absolutbelopp 25.')
    a = [li(r'\(\vec v=k\vec u\) betyder \((9,\ 12)=k\cdot(6,\ 8)\)', mt(r'k=\frac96=\frac{12}{8}=1{,}5')),
         li('Samma kvot för båda komponenterna', p(r'Därför är \(\vec v=1{,}5\vec u\).'))]
    b = [li('Bestäm längderna', al(r'|\vec u|=\sqrt{6^2+8^2}=10', r'|\vec v|=\sqrt{9^2+12^2}=15')),
         li('Kvoten mellan längderna är samma tal som k', mt(r'\frac{|\vec v|}{|\vec u|}=\frac{15}{10}=1{,}5'),
            p('När en vektor multipliceras med ett positivt tal k blir den k gånger så lång.'))]
    c = [li(r'Faktorn som ger längden 25: \(\frac{25}{|\vec u|}\)', mt(r'\frac{25}{10}=2{,}5')),
         li(r'Multiplicera \(\vec u\) med 2,5', mt(r'2{,}5\cdot(6,\ 8)=(15,\ 20)')),
         li('Kontroll', mt(r'\sqrt{15^2+20^2}=\sqrt{625}=25'))]
    return flerdel([('', a, r'\(k=1{,}5\)', 'Dividera motsvarande komponenter. Blir kvoten densamma?', ''),
                    ('', b, r'\(\frac{|\vec v|}{|\vec u|}=k=1{,}5\)', 'Beräkna båda längderna och dividera.', ''),
                    ('', c, r'\((15,\ 20)\)', r'Hur många gånger längre än \(\vec u\) ska vektorn vara?', '')])


def u_4_156(g):
    har(g, 'Bestäm vektorernas absolutbelopp.')
    a = [li(ABS, al(r'\sqrt{(-12)^2+(-9)^2}=\sqrt{144+81}', r'=\sqrt{225}=15'))]
    b = [li(ABS, al(r'\sqrt{15^2+(-8)^2}=\sqrt{225+64}', r'=\sqrt{289}=17'))]
    c = [li('Roten går inte jämnt ut, så svaret står kvar som en rot', mt(r'\sqrt{(-2)^2+1^2}=\sqrt{4+1}=\sqrt5'))]
    return flerdel([('', a, '15', 'Kvadrera komponenterna. Negativa tal ger positiva kvadrater.', ''),
                    ('', b, '17', 'Vilket tal i kvadrat blir summan av kvadraterna?', ''),
                    ('', c, r'\(\sqrt5\)', 'Summan av kvadraterna är inte ett kvadrattal. Låt roten stå kvar.', '')],
                   g=g, byt=[(r'\((9,12)\)', r'\((-12,-9)\)'), (r'\((-8,15)\)', r'\((15,-8)\)')])


def u_4_189(g):
    har(g, 'Bestäm absolutbeloppet av vektorn \\((-9,12)\\).')
    lika(langd(-18, 24), 30)
    steg = [li(ABS, al(r'|\vec a|=\sqrt{(-18)^2+24^2}', r'=\sqrt{324+576}=\sqrt{900}=30'))]
    return enkel(steg, '30', 'Negativa komponenter ger positiva kvadrater.',
                 t=r'Vektorn \(\vec a=(-18,24)\). Beräkna \(|\vec a|\).', rättSvar='30')


def u_4_195(g):
    har(g, 'En förflyttning beskrivs av vektorn \\((9,-12)\\).')
    lika(langd(15, -36), 39)
    steg = [li(r'Sträckan är vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'\sqrt{15^2+(-36)^2}=\sqrt{225+1296}', r'=\sqrt{1521}=39'))]
    return enkel(steg, '39 m', 'Hur långt bilen kör är längden av förflyttningsvektorn.',
                 t=r'En terrängbil kör rakt enligt vektorn \((15,\ -36)\) m. Hur långt kör den?',
                 rättSvar=39, tolerans=0, svarFormat='numeriskt', svarEnhet='m')


FIGUR = {
    '4.493': ((3, 4), 'Hur lång är vektorn \\(\\vec v=(3,4)\\) i figuren?',
              [mt(r'\sqrt{3^2+4^2}=\sqrt{25}=5')], 'Vektorn är hypotenusa i en rätvinklig triangel med kateterna 3 och 4.'),
    '4.494': ((-6, 8), 'Vektorn \\(\\vec v=(-6,8)\\) är ritad i figuren. Bestäm \\(|\\vec v|\\).',
              [mt(r'\sqrt{(-6)^2+8^2}=\sqrt{100}=10')], 'Den negativa komponenten påverkar inte längden. Varför?'),
    '4.495': ((5, 12), 'Bestäm längden av vektorn \\(\\vec v=(5,12)\\), som visas i figuren.',
              [al(r'\sqrt{5^2+12^2}=\sqrt{25+144}', r'=\sqrt{169}=13')],
              'Kvadrera 5 och 12 och lägg ihop. Vilket tal i kvadrat blir summan?'),
    '4.496': ((-8, -15), 'Figuren visar \\(\\vec v=(-8,-15)\\). Beräkna \\(|\\vec v|\\).',
              [al(r'\sqrt{(-8)^2+(-15)^2}=\sqrt{64+225}', r'=\sqrt{289}=17')],
              'Båda komponenterna är negativa, men kvadraterna blir positiva.'),
    '4.497': ((0, -7), 'Vektorn \\(\\vec v=(0,-7)\\) i figuren pekar rakt nedåt. Hur lång är den?',
              [p('x-komponenten är 0, så längden är beloppet av y-komponenten.'), mt(r'\sqrt{0^2+(-7)^2}=\sqrt{49}=7')],
              'En lodrät vektor behöver ingen triangel. Hur många rutor är den?'),
    '4.498': ((9, 12), 'Hur stort är absolutbeloppet av \\(\\vec v=(9,12)\\) i figuren?',
              [al(r'\sqrt{9^2+12^2}=\sqrt{81+144}', r'=\sqrt{225}=15')], 'Absolutbeloppet är vektorns längd. Kateterna är 9 och 12.'),
}


def figuruppgift(uid):
    (x, y), fraga, rader, ledtrad = FIGUR[uid]

    def fn(g):
        gammal = f'Beräkna \\(|\\vec v|\\) då \\(\\vec v=({x},{y})\\).'
        lika(g['rättSvar'], langd(x, y))
        return enkel([li(ABS, *rader)], str(int(langd(x, y))), ledtrad, t=None) | {'t': byt_t(g, gammal, fraga)}
    return fn


for _uid in FIGUR:
    globals()['u_' + _uid.replace('.', '_')] = figuruppgift(_uid)


def u_4_499(g):
    har(g, 'Hur lång är vektorn \\((2,5)\\)?')
    steg = [li(r'Förflyttningens längd är vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               mt(r'\sqrt{2^2+5^2}=\sqrt{29}\approx5{,}39'))]
    return enkel(steg, r'\(\sqrt{29}\approx5{,}39\) dm', 'Hur lång förflyttningen är ges av vektorns längd.',
                 t=r'En geting flyger rakt enligt vektorn \((2,\ 5)\) dm. Hur lång är förflyttningen?',
                 rättSvar=math.sqrt(29), svarEnhet='dm', **EXAKT)


def u_4_500(g):
    har(g, 'Beräkna längden av vektorn \\((1,1)\\).')
    steg = [li('Skriv vektorn i koordinatform', p('En ruta åt höger och en ruta uppåt ger vektorn (1, 1).')),
            li(ABS, mt(r'\sqrt{1^2+1^2}=\sqrt2\approx1{,}41'))]
    return enkel(steg, r'\(\sqrt2\approx1{,}41\)', 'Skriv vektorn i koordinatform först.',
                 t='En vektor går en ruta åt höger och en ruta uppåt. Hur lång är vektorn?',
                 rättSvar=math.sqrt(2), **EXAKT)


def u_4_501(g):
    har(g, 'Hur lång är vektorn \\((-3,7)\\)?')
    steg = [li(r'Sträckan är vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'\sqrt{(-3)^2+7^2}=\sqrt{9+49}', r'=\sqrt{58}\approx7{,}62'))]
    return enkel(steg, r'\(\sqrt{58}\approx7{,}62\) km', 'Sträckan är längden av förflyttningsvektorn.',
                 t=r'En segelbåt seglar rakt enligt vektorn \((-3,\ 7)\) km. Hur långt seglar den?',
                 rättSvar=math.sqrt(58), svarEnhet='km', **EXAKT)


def u_4_502(g):
    har(g, 'Beräkna längden av vektorn \\((4,-9)\\).')
    steg = [li(ABS, al(r'\sqrt{4^2+(-9)^2}=\sqrt{16+81}', r'=\sqrt{97}\approx9{,}85'))]
    return enkel(steg, r'\(\sqrt{97}\approx9{,}85\)', 'Kvadrera komponenterna, lägg ihop och dra roten ur.',
                 rättSvar=math.sqrt(97), **EXAKT)


def u_4_503(g):
    har(g, 'A = (1, 2) och B = (4, 6).')
    steg = [li(AB, mt(r'\overrightarrow{AB}=(4-1,\ 6-2)=(3,\ 4)')),
            li('Avståndet är vektorns längd', mt(r'|\overrightarrow{AB}|=\sqrt{3^2+4^2}=\sqrt{25}=5'))]
    return enkel(steg, '5', t=r'Bestäm avståndet mellan punkterna A = (1, 2) och B = (4, 6) med hjälp av vektorn '
                              r'\(\overrightarrow{AB}\).')


def u_4_504(g):
    har(g, 'A = (−2, 3) och B = (4, −5).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(4-(-2),\ -5-3)', r'=(6,\ -8)')),
            li('Fågelvägen är vektorns längd', mt(r'|\overrightarrow{AB}|=\sqrt{36+64}=\sqrt{100}=10'))]
    return enkel(steg, '10 km', 'Bestäm vektorn från stugan till badplatsen och sedan dess längd.',
                 t='På en karta där en ruta är 1 km ligger stugan i A = (−2, 3) och badplatsen i B = (4, −5). '
                   'Hur långt är det fågelvägen mellan dem?', svarEnhet='km')


def u_4_505(g):
    har(g, 'A = (0, 0) och B = (−7, 24).')
    lika(langd(11, 60), 61)
    steg = [li(AB, al(r'\overrightarrow{AB}=(6-(-5),\ 40-(-20))', r'=(11,\ 60)')),
            li('Bestäm vektorns längd', al(r'|\overrightarrow{AB}|=\sqrt{11^2+60^2}', r'=\sqrt{121+3600}',
                                           r'=\sqrt{3721}=61'))]
    return enkel(steg, '61', r'Bestäm först \(\overrightarrow{AB}\). Var noga med minustecknen.',
                 t=r'Bestäm längden av vektorn från \(A=(-5,\ -20)\) till \(B=(6,\ 40)\).', rättSvar=61)


def u_4_506(g):
    har(g, 'Beräkna \\(|\\vec u+\\vec v|\\).')
    steg = [li('Addera komponent för komponent', mt(r'\vec u+\vec v=(1+2,\ 3+1)=(3,\ 4)')),
            li(ABS, mt(r'|\vec u+\vec v|=\sqrt{3^2+4^2}=5'))]
    d = enkel(steg, '5')
    d['t'] = byt_t(g, '\\(\\vec u=(1,3)\\) och \\(\\vec v=(2,1)\\). Beräkna \\(|\\vec u+\\vec v|\\).',
                   'Figuren visar \\(\\vec u=(1,3)\\) och \\(\\vec v=(2,1)\\). Hur lång är summan \\(\\vec u+\\vec v\\)?')
    return d


def u_4_507(g):
    har(g, 'Beräkna \\(|\\vec u+\\vec v|\\).')
    steg = [li('Addera komponent för komponent', al(r'\vec u+\vec v=(5-2,\ -2-2)', r'=(3,\ -4)')),
            li(ABS, mt(r'|\vec u+\vec v|=\sqrt{3^2+(-4)^2}=5'))]
    d = enkel(steg, '5', 'Bestäm summavektorn. Spelar tecknet på y-komponenten någon roll för längden?')
    d['t'] = byt_t(g, '\\(\\vec u=(5,-2)\\) och \\(\\vec v=(-2,-2)\\). Beräkna \\(|\\vec u+\\vec v|\\).',
                   'Bestäm längden av \\(\\vec u+\\vec v\\) när \\(\\vec u=(5,-2)\\) och \\(\\vec v=(-2,-2)\\).')
    return d


def u_4_508(g):
    har(g, 'Vilken av vektorerna har längden 5?')
    steg = [li('Längden 5 kräver att kvadratsumman är 25',
               al(r'(2,\ 3):\ 4+9=13', r'(5,\ 5):\ 25+25=50', r'(-3,\ -4):\ 9+16=25', r'(1,\ 4):\ 1+16=17')),
            li('Bara en vektor har kvadratsumman 25', p(r'\(|(-3,\ -4)|=\sqrt{25}=5\).'))]
    return enkel(steg, r'\((-3,\ -4)\)')


def u_4_576(g):
    har(g, 'har längden 10')
    steg = [li(ABS, al(r'|\vec u|=\sqrt{(3t)^2+(4t)^2}', r'=\sqrt{25t^2}=5|t|')),
            li('Längden ska vara 10', mt(r'5|t|=10\quad\Rightarrow\quad|t|=2')),
            li('Två värden på t', p(r'\(t=2\) ger \((6,\ 8)\) och \(t=-2\) ger \((-6,\ -8)\). Båda har längden 10 men '
                                    'motsatt riktning.'))]
    return enkel(steg, r'\(t=-2\) eller \(t=2\)')


def u_8_13(g):
    har(g, 'Hur långt är det fågelvägen från robotens startpunkt till slutpunkten?')
    nara(math.sqrt(17) + math.sqrt(29), 9.51, 0.005)
    steg = [li('Lägg ihop förflyttningarna', mt(r'(4,\ -1)+(-2,\ 5)=(2,\ 4)')),
            li(r'Fågelvägen är summans längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'd=\sqrt{2^2+4^2}=\sqrt{20}', r'=2\sqrt5\approx4{,}47')),
            li('Varför man inte lägger ihop längderna',
               p(r'Roboten åker \(\sqrt{17}+\sqrt{29}\approx9{,}5\) m, men vägen svänger. Fågelvägen är kortare.'))]
    return enkel(steg, r'\(2\sqrt5\approx4{,}47\) m')


def u_4_790(g):
    har(g, 'Bestäm längden av vektorn \\((12,\\ 16)\\).')
    steg = [li(ABS, al(r'\sqrt{12^2+16^2}=\sqrt{144+256}', r'=\sqrt{400}=20'))]
    return enkel(steg, '20')


def u_4_791(g):
    har(g, 'En båt driver med strömmen')
    steg = [li('Vektorn pekar rakt söderut', p('x-komponenten är 0, så längden är beloppet av y-komponenten.'),
               mt(r'\sqrt{0^2+(-11)^2}=11'))]
    return enkel(steg, '11 km')


def u_4_792(g):
    har(g, 'Bestäm \\(|(20,\\ 21)|\\).')
    steg = [li(ABS, al(r'\sqrt{20^2+21^2}=\sqrt{400+441}', r'=\sqrt{841}=29'))]
    return enkel(steg, '29', 'Kvadrera komponenterna och lägg ihop. Vilket tal i kvadrat blir summan?')


def u_4_793(g):
    har(g, 'Vilket absolutbelopp har vektorn \\((4,\\ -7)\\)?')
    # ma1-omgang-f låser 8,06 ± 0,005; det exakta värdet ligger inom.
    steg = [li(ABS, al(r'\sqrt{4^2+(-7)^2}=\sqrt{16+49}', r'=\sqrt{65}\approx8{,}06'))]
    return enkel(steg, r'\(\sqrt{65}\approx8{,}06\)', rättSvar=math.sqrt(65), **EXAKT)


def u_4_794(g):
    har(g, 'Punkterna är \\(A=(2,\\ 3)\\) och \\(B=(-22,\\ 13)\\).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(-22-2,\ 13-3)', r'=(-24,\ 10)')),
            li(ABS, al(r'|\overrightarrow{AB}|=\sqrt{576+100}', r'=\sqrt{676}=26'))]
    return enkel(steg, '26')


def u_4_795(g):
    har(g, 'En drönare flyger från en startplats')
    steg = [li(ABS, al(r'\sqrt{300^2+400^2}', r'=\sqrt{90\,000+160\,000}', r'=\sqrt{250\,000}=500')),
            li('Samma form som triangeln 3, 4, 5', p('(300, 400) är 100 gånger (3, 4), så längden är 100 · 5 = 500.'))]
    return enkel(steg, '500 m')


def u_4_796(g):
    har(g, 'har längden 10')
    steg = [li(r'Längden 10 ger \(a^2+8^2=10^2\)', al(r'a^2=100-64=36', r'a=-6\quad\text{eller}\quad a=6')),
            li(r'Villkoret \(a\gt0\)', p('Bara a = 6 är positivt.'))]
    return enkel(steg, r'\(a=6\)')


def u_4_797(g):
    har(g, 'Bestäm \\(|3\\vec u|\\).')
    steg = [li(r'Multiplicera med 3: \(k(x,\ y)=(kx,\ ky)\)', mt(r'3\vec u=(6,\ -3)')),
            li(ABS, al(r'|3\vec u|=\sqrt{36+9}=\sqrt{45}', r'=3\sqrt5\approx6{,}71')),
            li(r'Kontroll: \(|3\vec u|=3|\vec u|\)', mt(r'3\cdot\sqrt{2^2+(-1)^2}=3\sqrt5'))]
    return enkel(steg, r'\(3\sqrt5\approx6{,}71\)', rättSvar=math.sqrt(45), **EXAKT)


def u_4_798(g):
    har(g, 'Vilken av vektorerna är längst?')
    steg = [li('Beräkna längden av varje vektor',
               al(r'|(0,\ -6)|=6', r'|(-4,\ -4)|=\sqrt{32}\approx5{,}66', r'|(3,\ 4)|=5', r'|(5,\ 0)|=5'))]
    return enkel(steg, r'\((0,\ -6)\)')


def u_4_799(g):
    har(g, 'En vandrare går först enligt vektorn')
    steg = [li('Lägg ihop förflyttningarna', mt(r'(3,\ 4)+(5,\ -1)=(8,\ 3)')),
            li(r'Fågelvägen är summans längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'\sqrt{8^2+3^2}=\sqrt{64+9}', r'=\sqrt{73}\approx8{,}54'))]
    return enkel(steg, r'\(\sqrt{73}\approx8{,}54\) km', rättSvar=math.sqrt(73), **EXAKT)


ANDRINGAR = andringar(globals())
lika(len(ANDRINGAR), 47)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
