r"""Kvalitetslyft fas 5, Ma2c: sats och bevis, fjärde delen 3.426–3.506 (13 uppgifter, 2026-12-22).

Förut:
- Facit saknade rubriker.
- Räknekedjor med \Longrightarrow och \quad stod på en rad (3.427, 3.432).
- 3.433 hade långa rader med \text{summan av de inre vinklarna}.
- 3.429 kallade Iris ”eleven”.
- Ord som ”alltså” och ”Kontroll:” bar resonemanget.

Nu:
- Stegfacit med satsen i rubriken, till exempel ”Alternatvinklar vid \(l\parallel AB\): \(\angle1=\angle A\)” och
  ”Yttervinkelsatsen: \((x+20)+2x=110\)”.
- Varje räkning står på en egen rad.
- 3.429 pekar ut antagandet och slutsatsen och säger att Iris använder slutsatsen som utgångspunkt.
- Delkorten får egna delfacit. Ett delfacit avslöjar inte en senare dels svar.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-sats-bevis-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'sats_bevis'


def u_3_426(g):
    return enkel(
        [li(r'Satsen har formen \(A\Rightarrow B\). I omvändningen \(B\Rightarrow A\) byter de plats',
            p('Omvändningen: <em>Om en fyrhörnings diagonaler är lika långa, så är den en rektangel.</em>')),
         li('Motexempel: en likbent parallelltrapets',
            p('Den har lika långa diagonaler men inga räta vinklar, så den är ingen rektangel. Ett motexempel räcker för '
              'att omvändningen är falsk.'))],
        'Omvändningen är ”Om en fyrhörnings diagonaler är lika långa, så är den en rektangel”, och den är falsk.')


def u_3_427(g):
    a = [li(r'Arean av triangel 1: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{6\cdot4}{2}'), mt(r'A=12\ \mathrm{cm}^2')),
         li(r'Triangel 2 ska också ha arean \(12\ \mathrm{cm}^2\)', mt(r'\frac{8\cdot h}{2}=12'), mt(r'4h=12'),
            mt(r'h=3'))]
    b = [li(r'Jämför de längsta sidorna med Pythagoras sats: \(c^2=a^2+b^2\)',
            mt(r'c_1=\sqrt{6^2+4^2}=\sqrt{52}\ \text{cm}'), mt(r'c_2=\sqrt{8^2+3^2}=\sqrt{73}\ \text{cm}'),
            p('Hypotenusorna är olika långa, så trianglarna har inte samma form och storlek.')),
         li('Ett motexempel räcker',
            p('Trianglarna har samma area men olika form. Ett enda sådant par visar att Theos påstående är falskt.'))]
    return delf(g, (a, '3 cm.'),
                (b, 'Trianglarna har samma area men olika långa hypotenusor, så de har inte samma form och storlek. Ett '
                    'motexempel räcker.'))


def u_3_428(g):
    return enkel(
        [li(r'Steg 1: alternatvinklar vid \(l\parallel AB\) ger \(\angle1=\angle A\)',
            p(r'\(AC\) skär de parallella linjerna \(l\) och \(AB\). Alternatvinklar vid parallella linjer är lika stora.')),
         li(r'Steg 2: alternatvinklar ger \(\angle2=\angle B\)', p(r'Här är det \(BC\) som skär \(l\) och \(AB\).')),
         li(r'Steg 3: vinklarna längs linjen \(l\) bildar en rak vinkel, \(180^\circ\)',
            p(r'Vinklarna \(1\), \(C\) och \(2\) ligger bredvid varandra vid \(C\).')),
         li(r'Steg 4: byt ut \(\angle1\) och \(\angle2\) i steg 3', mt(r'\angle A+\angle C+\angle B=180^\circ'))],
        r'Steg 1 och 2: alternatvinklar vid parallella linjer. Steg 3: vinklarna längs en rät linje är tillsammans '
        r'\(180^\circ\). Steg 4: insättning av steg 1 och 2 i steg 3.',
        ledtrad=r'Vilken sorts vinklar bildas när två parallella linjer skärs av en tredje linje? Hur stor är en rak '
                r'vinkel?')


def u_3_429(g):
    return enkel(
        [li(r'Satsen har formen \(A\Rightarrow B\)',
            p(r'Antagandet \(A\): två vinklar är lika stora. Slutsatsen \(B\): triangeln är likbent.')),
         li(r'Iris börjar med \(B\), det som ska bevisas',
            p('Hon skriver ”Triangeln är likbent” som första steg. Då utgår hon från slutsatsen.')),
         li(r'Hon använder omvändningen \(B\Rightarrow A\)',
            p('”I en likbent triangel är basvinklarna lika stora” är satsens omvändning. Att omvändningen är sann bevisar '
              'inte satsen. Beviset är ett cirkelresonemang.'))],
        'Iris använder slutsatsen, att triangeln är likbent, som utgångspunkt. Det är ett cirkelresonemang.',
        ledtrad='Vad är antagandet och vad är slutsatsen i satsen? Vad utgår Iris från?')


def u_3_430(g):
    return enkel(
        [li(r'Dra en hjälplinje genom \(P\), parallell med \(l_1\) och \(l_2\)',
            p(r'Hjälplinjen delar \(x\) i en övre och en nedre del.')),
         li(r'Alternatvinklar vid \(l_1\) och hjälplinjen: övre delen är \(48^\circ\)'),
         li(r'Alternatvinklar vid hjälplinjen och \(l_2\): nedre delen är \(67^\circ\)'),
         li(r'Lägg ihop delarna', mt(r'x=48^\circ+67^\circ'), mt(r'x=115^\circ'))],
        r'\(x=115^\circ\)',
        ledtrad=r'Dra en hjälplinje genom \(P\) som är parallell med \(l_1\) och \(l_2\). Vilka vinklar blir då '
                r'alternatvinklar?')


def u_3_431(g):
    return enkel(
        [li(r'Sidovinklar: \(u+v=180^\circ\)'),
         li(r'Bisektriserna halverar vinklarna', mt(r'\angle DOC=\frac{u}{2}'), mt(r'\angle COE=\frac{v}{2}')),
         li(r'\(\angle DOE\) är summan av de två halvorna', mt(r'\angle DOE=\frac{u}{2}+\frac{v}{2}'),
            mt(r'\angle DOE=\frac{u+v}{2}'), mt(r'\angle DOE=\frac{180^\circ}{2}=90^\circ')),
         li(r'Beviset använder bara \(u+v=180^\circ\)', p(r'Därför gäller det för alla storlekar på \(u\) och \(v\).'))],
        r'\(\angle DOE=\dfrac u2+\dfrac v2=\dfrac{180^\circ}{2}=90^\circ\).')


def u_3_432(g):
    a = [li(r'Yttervinkelsatsen: yttervinkeln \(=\angle A+\angle B\)',
            p('Yttervinkeln är lika med summan av de två inre vinklarna som inte ligger intill den.'),
            mt(r'(x+20)+2x=110')),
         li(r'Lös ut \(x\)', mt(r'3x+20=110'), mt(r'3x=90'), mt(r'x=30'))]
    b = [li(r'Sidovinklar vid \(C\): \(\angle C+110^\circ=180^\circ\)', mt(r'\angle C=180^\circ-110^\circ'),
            mt(r'\angle C=70^\circ')),
         li(r'Pröva med \(\angle A=50^\circ\) och \(\angle B=60^\circ\)', mt(r'50^\circ+60^\circ+70^\circ=180^\circ'))]
    return delf(g, (a, r'\(x=30\)'), (b, r'\(70^\circ\)'))


def u_3_433(g):
    a = [li(r'Yttervinkeln vid varje hörn är \(180^\circ\) minus den inre vinkeln',
            p(r'De inre vinklarna är \(A\), \(B\) och \(C\). Kalla summan av yttervinklarna \(S\).'),
            mt(r'S=(180^\circ-A)+(180^\circ-B)'), mt(r'{}+(180^\circ-C)'), mt(r'S=540^\circ-(A+B+C)')),
         li(r'Använd vinkelsumman \(A+B+C=180^\circ\)', mt(r'S=540^\circ-180^\circ'), mt(r'S=360^\circ'))]
    b = [li(r'En \(n\)-hörning har \(n\) hörn och \(n\) yttervinklar',
            p(r'Varje yttervinkel är \(180^\circ\) minus den inre vinkeln. Summan \(S\) av yttervinklarna blir '
              r'\(n\cdot180^\circ\) minus summan av de inre vinklarna.')),
         li(r'Vinkelsumman i en \(n\)-hörning: \((n-2)\cdot180^\circ\)', mt(r'S=n\cdot180^\circ-(n-2)\cdot180^\circ'),
            mt(r'S=n\cdot180^\circ-n\cdot180^\circ+360^\circ'), mt(r'S=360^\circ'),
            p(r'Resultatet beror inte på \(n\). Går man runt månghörningen vänder man totalt ett helt varv.'))]
    return delf(g, (a, r'Summan av yttervinklarna är \(360^\circ\).'),
                (b, r'\(n\cdot180^\circ-(n-2)\cdot180^\circ=360^\circ\), oberoende av \(n\).'))


def u_3_434(g):
    a = [li(r'Från \(A\) går diagonaler till \(C\) och \(D\)',
            p(r'Alla hörn utom \(A\) själv och grannarna \(B\) och \(E\).')),
         li(r'Två diagonaler delar femhörningen i \(5-2\) trianglar', mt(r'5-2=3'))]
    b = [li(r'Diagonalerna från \(A\) delar femhörningen i \(3\) trianglar',
            p('Trianglarnas vinklar bildar tillsammans exakt femhörningens vinklar.')),
         li(r'Varje triangel har vinkelsumman \(180^\circ\)', mt(r'3\cdot180^\circ=540^\circ'),
            p(r'Samma idé ger vinkelsumman \((n-2)\cdot180^\circ\) i en konvex \(n\)-hörning.'))]
    return delf(g, (a, '3 trianglar.'), (b, r'\(540^\circ\)'))


def u_3_435(g):
    return enkel(
        [li(r'Förläng \(AB\) förbi \(B\) och kalla vinkeln mellan förlängningen och \(BC\) för \(t\)'),
         li(r'Likbelägna vinklar vid \(AD\parallel BC\): \(\angle A=t\)',
            p(r'Linjen \(AB\) skär de parallella linjerna \(AD\) och \(BC\). Likbelägna vinklar vid parallella linjer är '
              'lika stora.')),
         li(r'Alternatvinklar vid \(AB\parallel DC\): \(t=\angle C\)',
            p(r'Linjen \(BC\) skär de parallella linjerna \(AB\) och \(DC\). Alternatvinklar är också lika stora.')),
         li(r'Sätt ihop de två likheterna', mt(r'\angle A=t=\angle C'),
            p(r'På samma sätt visar man att \(\angle B=\angle D\).'))],
        r'\(\angle A=t\) och \(t=\angle C\), så \(\angle A=\angle C\).')


def u_3_436(g):
    return enkel(
        [li(r'Vinklarna \(1\) och \(2\) ligger mellan \(l_1\) och \(l_2\), på var sin sida om den tredje linjen',
            p('Sådana vinklar är alternatvinklar, och alternatvinklar vid parallella linjer är lika stora.'))],
        'Alternatvinklar vid parallella linjer är lika stora.')


def u_3_437(g):
    return enkel(
        [li(r'Ett motexempel uppfyller \(a\gt b\) men inte \(a^2\gt b^2\)'),
         li(r'Pröva \(a=-1\) och \(b=-3\)', mt(r'-1\gt-3'), mt(r'(-1)^2=1'), mt(r'(-3)^2=9'), mt(r'1\lt9'),
            p(r'Antagandet gäller men slutsatsen gör det inte. Påståendet stämmer bara när både \(a\) och \(b\) är '
              'positiva.'))],
        r'\(a=-1\) och \(b=-3\).')


def u_3_506(g):
    a = [li(r'Om \(x\gt3\) är \(x\) positivt', mt(r'x^2\gt3^2=9'),
            p('För positiva tal blir kvadraten större när talet blir större.'))]
    b = [li('Motexempel: en parallellogram utan räta vinklar',
            p('Den har två par parallella sidor men är ingen rektangel. En romb som inte är en kvadrat fungerar också.'))]
    c = [li(r'Omvändningen: ”Om \(x^2\gt9\) så är \(x\gt3\)”'),
         li(r'Motexempel: \(x=-4\)', mt(r'(-4)^2=16\gt9'), mt(r'-4\lt3'),
            p('Negativa tal kan också ha stora kvadrater.'))]
    return delf(g, (a, 'Sant.'), (b, 'Falskt. En parallellogram utan räta vinklar är ett motexempel.'),
                (c, r'Nej. Omvändningen är ”Om \(x^2\gt9\) så är \(x\gt3\)”, och \(x=-4\) är ett motexempel.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
