r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `kvadratrotter` (Kvadratrötter, 33 uppgifter).

Brister:
- Mallrubriken ”Kvadratroten: √a är det positiva tal vars kvadrat är a” i 12 uppgifter. Nu rubriker som säger vad
  steget gör.
- Trasigt facit: 4.552 hade ett rått < i formeln, så allt efter ”7^2=49” försvann.
- Facit utan steglista eller rubriker: 4.560, 4.566, 4.581, 4.585, 4.598–4.603 och 4.759. Nu steglistor enligt
  FACITMALL med formeln i rubriken (”Pythagoras sats: …”, ”Cirkelns area: …”).
- Dubbletter: 4.556 var samma ekvation som Ma1 3.438 (x² = 81), 4.555 och 4.761 var båda √(16 · 9), och 4.759 var en
  rabatt till (som 4.585) och är nu en dansbana. 4.553 var en tomt till (som 4.565) och är nu ett schackbräde.
- Avrundade facitvärden (4.557, 4.558, 4.565, 4.600–4.603) är nu exakta, så att korrekt avrundade svar godtas.
- 4.555 hade ”utan räknare” i uppgiftstexten; `miniräknare: false` räcker.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-kvadratrotter-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'kvadratrotter'
KVADRATEN = r'Kvadratens sida är roten ur arean: \(s=\sqrt{A}\)'
PYT = r'Pythagoras sats: \(a^2+b^2=c^2\)'


# ================================================================== kvadratrötter
def u_4_551(g):
    har(g, r'Beräkna \(\sqrt{144}\).')
    return enkel([li(r'Sök det positiva tal som gånger sig självt blir 144', mt(r'12\cdot12=144')),
                  li('Det talet är roten', mt(r'\sqrt{144}=12'))], '12')


def u_4_552(g):
    har(g, r'Mellan vilka två heltal som följer direkt på varandra ligger \(\sqrt{50}\)?')
    return enkel([li('Kvadrattalen närmast 50', mt(r'7^2=49\lt50\lt64=8^2')),
                  li('Roten ligger mellan rötterna ur kvadrattalen', mt(r'7\lt\sqrt{50}\lt8'),
                     p(r'Eftersom 50 ligger mycket nära 49 är \(\sqrt{50}\) bara lite större än 7.'))],
                 'Mellan 7 och 8')


def u_4_553(g):
    har(g, 'En kvadratisk tomt har arean 625 m².')
    return enkel([li(KVADRATEN, mt(r's=\sqrt{625}=25')), li('Kontroll', mt(r'25\cdot25=625'))], '25 cm',
                 'Vilket tal gånger sig självt blir 625? Talet slutar på 5.',
                 'Ett kvadratiskt schackbräde har arean 625 cm². Hur lång är en sida av brädet?', svarEnhet='cm')


def u_4_554(g):
    har(g, r'Beräkna \(\sqrt{0{,}49}\).')
    return enkel([li(r'Börja med heltalen: \(7\cdot7=49\)', p('Med en decimal i varje faktor får produkten två decimaler.'),
                     mt(r'0{,}7\cdot0{,}7=0{,}49')),
                  li('Roten är det positiva talet', mt(r'\sqrt{0{,}49}=0{,}7'))], '0,7')


def u_4_555(g):
    har(g, r'Beräkna \(\sqrt{9\cdot16}\) utan räknare.')
    return enkel([li(r'Roten ur en produkt: \(\sqrt{a\cdot b}=\sqrt a\cdot\sqrt b\)', mt(r'\sqrt{4\cdot81}=\sqrt4\cdot\sqrt{81}=2\cdot9=18')),
                  li('Kontroll: räkna ut produkten först', mt(r'\sqrt{324}=18'), p('eftersom 18 · 18 = 324.'))],
                 '18', 'Ta roten ur varje faktor för sig, eller räkna ut produkten först.',
                 r'Beräkna \(\sqrt{4\cdot81}\).', rättSvar=18)


def u_4_750(g):
    har(g, 'En kvadratisk sandlåda har arean 64 m².')
    return enkel([li(KVADRATEN, mt(r's=\sqrt{64}=8'), p('Kontroll: 8 m · 8 m = 64 m².'))], '8 m')


def u_4_751(g):
    har(g, r'Vilken punkt ligger närmast \(\sqrt{30}\)?')
    return enkel([li('Kvadrattalen närmast 30', mt(r'5^2=25\lt30\lt36=6^2'), p(r'Alltså ligger \(\sqrt{30}\) mellan 5 och 6.')),
                  li('Närmare 5 eller 6?', p(r'30 ligger 5 från 25 och 6 från 36, så roten ligger nära mitten, lite '
                                              r'närmare 5. Räknaren ger \(\sqrt{30}\approx5{,}48\).')),
                  li('Läs av tallinjen', p('Punkten B ligger vid 5,5.'))], 'B')


def u_4_752(g):
    har(g, r'Beräkna \(\sqrt{3\,600}\).')
    return enkel([li(r'Dela upp: \(3\,600=36\cdot100\)', mt(r'\sqrt{3\,600}=\sqrt{36}\cdot\sqrt{100}=6\cdot10=60')),
                  li('Kontroll', mt(r'60\cdot60=3\,600'))], '60')


def u_4_753(g):
    har(g, 'En kvadratisk gräsmatta har arean 200 m².')
    return enkel([li(KVADRATEN, mt(r's=\sqrt{200}\approx14{,}1')),
                  li('Rimlighet', p(r'\(14^2=196\) och \(15^2=225\), så sidan är lite längre än 14 m.'))], 'Cirka 14,1 m', tolerans=1e-9)


def u_4_757(g):
    har(g, 'En kvadratisk duk ska ha arean 2,25 m².')
    return enkel([li(KVADRATEN, mt(r's=\sqrt{2{,}25}=1{,}5')), li('Kontroll', mt(r'1{,}5\cdot1{,}5=2{,}25'))], '1,5 m',
                 'Vilket tal gånger sig självt blir 2,25? Tänk på att 15 · 15 = 225.')


def u_4_760(g):
    har(g, 'Vilket positivt tal blir 196 när du multiplicerar det med sig självt?')
    return enkel([li(r'Ringa in talet: \(13^2=169\) och \(15^2=225\)', p('Talet ligger mellan 13 och 15.')),
                  li('Pröva 14', mt(r'14\cdot14=196'))], '14')


def u_4_761(g):
    har(g, r'Vilket av uttrycken nedan har samma värde som \(\sqrt{16\cdot9}\)?')
    return enkel([li(r'Roten ur en produkt: \(\sqrt{a\cdot b}=\sqrt a\cdot\sqrt b\)',
                     mt(r'\sqrt{16\cdot9}=\sqrt{16}\cdot\sqrt9=4\cdot3=12')),
                  li('Pröva de andra uttrycken', p(r'\(16+9=25\) och \(\sqrt{16}+\sqrt9=7\). '
                                                    r'Roten ur en produkt får delas upp, men inte roten ur en summa.'))],
                 r'\(4\cdot3\)')


def u_4_581(g):
    har(g, r'\(\sqrt{16+9}\)')
    a = [li('Räkna ut summan under rottecknet först', mt(r'\sqrt{16+9}=\sqrt{25}=5'))]
    b = [li('Ta roten ur varje tal och addera', mt(r'\sqrt{16}+\sqrt{9}=4+3=7')),
         li('Jämför med a', p(r'Svaren är olika. Roten ur en summa får inte delas upp: \(\sqrt{a+b}\ne\sqrt a+\sqrt b\).'))]
    return dict(s=delad([facit(a, '5'), facit(b, '7')]),
                ledtrad=p('I a räknar du ut summan under rottecknet först. Jämför sedan svaren.'))


def u_4_566(g):
    har(g, 'Ett kvadratiskt golv täcks av 400 kvadratiska plattor med sidan 30 cm.')
    nara(400 * (30 / 20) ** 2, 900)
    return enkel([li(r'Plattor längs en sida: \(\sqrt{400}=20\)', p('Golvet är kvadratiskt, så det är lika många plattor '
                                                                      'längs varje sida.'),
                     mt(r'20\cdot0{,}30\text{ m}=6\text{ m}')),
                  li('Små plattor längs en sida', mt(r'\frac{6}{0{,}20}=30')),
                  li('Antal små plattor', mt(r'30\cdot30=900')),
                  li('Kontroll med areaskala', p(r'En liten platta har \(\left(\frac{20}{30}\right)^2=\frac49\) av en stor '
                                                   r'plattas area, så det behövs \(400\cdot\frac94=900\).'))], '900 plattor')


# ================================================================== ekvationen x² = a
def u_4_556(g):
    har(g, r'Vilka lösningar har ekvationen \(x^2=81\)?')
    alt = [dict(txt=r'\(x=11\)', ratt=False, kommentar='(−11)² = 121 också.'),
           dict(txt=r'\(x=-11\) och \(x=11\)', ratt=True),
           dict(txt=r'\(x=60{,}5\)', ratt=False, kommentar='x² betyder x · x, inte 2x.'),
           dict(txt=r'\(x=-121\) och \(x=121\)', ratt=False, kommentar='121² = 14 641, inte 121.')]
    return enkel([li(r'Kvadratrotsmetoden: \(x^2=a\) ger \(x=\pm\sqrt a\)', mt(r'x=\pm\sqrt{121}=\pm11')),
                  li('Kontroll av den negativa lösningen', mt(r'(-11)^2=(-11)\cdot(-11)=121'))],
                 r'\(x=-11\) och \(x=11\)', 'Vad blir (−11)²?', r'Vilka lösningar har ekvationen \(x^2=121\)?',
                 alternativ=alt)


def u_4_557(g):
    har(g, r'Vilken är den positiva lösningen till \(x^2=20\)?')
    return enkel([li(r'Den positiva lösningen är \(\sqrt{20}\)', mt(r'x=\sqrt{20}\approx4{,}47')),
                  li('Rimlighet', p(r'\(4^2=16\) och \(5^2=25\), så x ligger mellan 4 och 5.'))], r'\(x\approx4{,}47\)',
                 rättSvar=math.sqrt(20), tolerans=1e-9, svarFormat='numeriskt')


def u_4_558(g):
    har(g, 'Ett förråd ska få ett kvadratiskt golv med arean 30 m².')
    return enkel([li(r'Golvets area: \(s^2=30\)', mt(r's=\sqrt{30}\approx5{,}48'),
                     p('Sidan är en längd, så bara den positiva roten gäller.'))], 'Cirka 5,48 m',
                 rättSvar=math.sqrt(30), tolerans=1e-9, svarFormat='numeriskt')


def u_4_559(g):
    har(g, r'Vilket positivt värde på \(x\) löser ekvationen \(3x^2=75\)?')
    return enkel([li(r'Isolera \(x^2\): dela båda leden med 3', mt(r'x^2=25')),
                  li('Den positiva roten', mt(r'x=\sqrt{25}=5'))], r'\(x=5\)')


def u_4_560(g):
    har(g, r'Hur många reella lösningar har ekvationen \(x^2=-4\)?')
    return enkel([li('Ett tal i kvadrat är aldrig negativt', mt(r'2^2=4\quad\text{och}\quad(-2)^2=4'),
                     p(r'Både positiva och negativa tal ger en positiv kvadrat, och \(0^2=0\).')),
                  li(r'Därför kan \(x^2\) aldrig bli \(-4\)', p('Ekvationen saknar reella lösningar.'))], 'Ingen')


def u_4_561(g):
    har(g, r'Vilken är den positiva lösningen till \(x^2+11=60\)?')
    return enkel([li(r'Isolera \(x^2\): dra bort 11 i båda leden', mt(r'x^2=49')),
                  li('Den positiva roten', mt(r'x=\sqrt{49}=7'))], r'\(x=7\)')


def u_4_565(g):
    har(g, 'En kvadratisk tomt har arean 1 200 m².')
    return enkel([li(r'Tomtens area: \(x^2=1\,200\)', mt(r'x=\sqrt{1\,200}\approx34{,}6'),
                     p('Sidan är positiv, så bara den positiva roten gäller.')),
                  li('Rimlighet', p(r'\(35^2=1\,225\), så sidan ska vara strax under 35 m.'))], 'Cirka 34,6 m',
                 rättSvar=math.sqrt(1200), tolerans=1e-9)


def u_4_585(g):
    har(g, 'En cirkelformad rabatt ska förstoras så att arean blir dubbelt så stor.')
    return enkel([li(r'Cirkelns area: \(A=\pi r^2\)', p(r'Om radien multipliceras med \(k\) blir arean'),
                     mt(r'\pi(kr)^2=k^2\cdot\pi r^2')),
                  li(r'Dubbel area: \(k^2=2\)', mt(r'k=\sqrt2\approx1{,}414')),
                  li('Förändringsfaktorn 1,414 är en ökning med 41,4 %', p('Radien ska alltså inte fördubblas. Då skulle '
                                                                          'arean bli fyra gånger så stor.'))],
                 'Cirka 41,4 %', tolerans=1e-9)


def u_4_754(g):
    har(g, r'Vilket positivt värde på \(x\) uppfyller \(x^2=1{,}44\)?')
    return enkel([li(r'Börja med heltalen: \(12\cdot12=144\)', mt(r'1{,}2\cdot1{,}2=1{,}44')),
                  li('Den positiva roten', mt(r'x=\sqrt{1{,}44}=1{,}2'))], r'\(x=1{,}2\)')


def u_4_759(g):
    har(g, 'En cirkelformad rabatt ska ha arean 50 m².')
    r = math.sqrt(50 / math.pi)
    nara(r, 3.9894, 1e-4)
    t = g['t']
    for x, y in [('En cirkelformad rabatt ska ha arean 50 m².', 'En rund dansbana ska ha arean 50 m².'),
                 ('Vilken radie ska rabatten ha?', 'Vilken radie ska dansbanan ha?')]:
        assert t.count(x) == 1, x
        t = t.replace(x, y)
    return dict(enkel([li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'\pi r^2=50')),
                       li(r'Lös ut \(r^2\)', mt(r'r^2=\frac{50}{\pi}\approx15{,}92')),
                       li('Radien är den positiva roten', mt(r'r=\sqrt{15{,}92}\approx4{,}0'))], 'Cirka 4,0 m',
                      r'Ställ upp \(\pi r^2=50\) och lös ut \(r^2\).', tolerans=1e-9), t=t)


# ================================================================== Pythagoras och kvadratrötter i arbetslivet
def u_4_598(g):
    har(g, 'En 5,0 m lång stege lutar mot en vertikal vägg.')
    return enkel([li('Stegen är hypotenusan', p('Stegen, väggen och marken bildar en rätvinklig triangel.')),
                  li(PYT, al(r'h^2+1{,}4^2=5{,}0^2', r'h^2=25-1{,}96=23{,}04')),
                  li('Höjden är den positiva roten', mt(r'h=\sqrt{23{,}04}=4{,}8'))], '4,8 m')


def u_4_599(g):
    har(g, 'En snickare mäter från ett hörn')
    return enkel([li('Märkena och hörnet bildar en rätvinklig triangel', p('Avståndet mellan märkena är hypotenusan.')),
                  li(PYT, al(r'c=\sqrt{1{,}2^2+1{,}6^2}', r'=\sqrt{1{,}44+2{,}56}', r'=\sqrt{4}=2{,}0')),
                  li('Samma som 3–4–5-regeln', p('Sidorna 1,2, 1,6 och 2,0 m är 3, 4 och 5 gånger 0,4 m.'))], '2,0 m')


def u_4_600(g):
    har(g, 'En tv-skärm är 121 cm bred och 68 cm hög.')
    return enkel([li('Diagonalen är hypotenusan', p('Bredden och höjden är kateter.')),
                  li(PYT, al(r'd=\sqrt{121^2+68^2}', r'=\sqrt{14\,641+4\,624}', r'=\sqrt{19\,265}\approx139')),
                  li('I tum', p('Med 1 tum = 2,54 cm blir diagonalen ungefär 55 tum.'))], 'Cirka 139 cm',
                 rättSvar=math.sqrt(19265), tolerans=1e-9)


def u_4_601(g):
    har(g, 'Ett tak är 8,0 m brett.')
    return enkel([li('Halva bredden är ena kateten', p('Nocken ligger mitt över huset.'), mt(r'\frac{8{,}0}{2}=4{,}0\text{ m}')),
                  li(PYT, al(r'c=\sqrt{4{,}0^2+1{,}5^2}', r'=\sqrt{18{,}25}\approx4{,}27'))], 'Cirka 4,27 m',
                 rättSvar=math.sqrt(18.25), tolerans=1e-9)


def u_4_602(g):
    har(g, 'En rund bordsskiva ska ha arean 1,13 m².')
    r = math.sqrt(1.13 / math.pi)
    nara(r, 0.5997, 1e-4)
    return enkel([li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'\pi r^2=1{,}13')),
                  li(r'Lös ut \(r^2\)', mt(r'r^2=\frac{1{,}13}{\pi}\approx0{,}360')),
                  li('Radien är den positiva roten', mt(r'r=\sqrt{0{,}360}\approx0{,}60'))], 'Cirka 0,60 m',
                 rättSvar=r, tolerans=1e-9)


def u_4_603(g):
    har(g, 'Diagonalen i ett kvadratiskt golv är 8,5 m.')
    x = 8.5 / math.sqrt(2)
    nara(x, 6.0104, 1e-4)
    return enkel([li('Diagonalen delar golvet i två rätvinkliga trianglar', p('Kateterna är golvets sidor, och de är lika långa.')),
                  li(PYT + ' med \\(a=b=x\\)', al(r'x^2+x^2=8{,}5^2', r'2x^2=72{,}25', r'x^2=36{,}125')),
                  li('Sidan är den positiva roten', mt(r'x=\sqrt{36{,}125}\approx6{,}0'))], 'Cirka 6,0 m',
                 rättSvar=x, tolerans=1e-9)


def u_4_755(g):
    har(g, r'Hur lång är hypotenusan \(x\)?')
    return enkel([li(PYT, mt(r'x^2=12^2+5^2=144+25=169')), li('Hypotenusan är den positiva roten', mt(r'x=\sqrt{169}=13'))],
                 '13 cm')


def u_4_756(g):
    har(g, 'En rak ramp leder upp till en dörr som ligger 1,5 m över marken.')
    return enkel([li('Rampen är hypotenusan', p('Höjden 1,5 m och sträckan 3,6 m längs marken är kateter.')),
                  li(PYT, al(r'x=\sqrt{3{,}6^2+1{,}5^2}', r'=\sqrt{12{,}96+2{,}25}', r'=\sqrt{15{,}21}=3{,}9'))], '3,9 m')


def u_4_758(g):
    har(g, 'En mobilskärm är 7,0 cm bred och 15,0 cm hög.')
    return enkel([li('Diagonalen är hypotenusan', p('Bredden och höjden är kateter i en rätvinklig triangel.')),
                  li(PYT, al(r'd=\sqrt{7{,}0^2+15{,}0^2}', r'=\sqrt{49+225}', r'=\sqrt{274}\approx16{,}6'))], 'Cirka 16,6 cm', tolerans=1e-9)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    lika(len(ANDRINGAR), 33)
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
