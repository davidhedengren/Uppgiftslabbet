r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `pythagoras` (Pythagoras sats, 48 uppgifter).

Brister:
- Mallrubrikerna ”Pythagoras sats: c² = a² + b²” och ”Pythagoras sats för en katet: a = √(c² − b²)”, och många facit
  var en enda löpande rad utan steglista. Nu steglistor där rubriken säger vilken sida som är hypotenusan och visar
  ekvationen med uppgiftens tal (”Stegen är hypotenusan: \(x^2+12^2=15^2\)”).
- Samma triangel i flera uppgifter: 6–8–10 (4.197 = 4.416), 5–12–13 (4.73 = 4.417, 4.404 nästan = 4.201), 8–15–17
  (4.403 = 4.419 i data, 4.199), 9–12–15 (4.120 = 4.75), 18–24–30 (4.408 = 4.176), stegen 10–8–6 (4.79 = 4.407) och
  25–24–7 (4.203 omvänd 4.421). Nu nya tal och flera nya sammanhang (drake, sporthall, parkering, skylt).
- Avrundade eller textade facitvärden (”9”, ”18.4”, ”55.1” …) är nu exakta tal med enhet, så att korrekt avrundade
  svar godtas och för grova svar underkänns.
- Delkorten i 4.77 och 4.183 hade samma ledtråd, som handlade om del c.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-pythagoras-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'pythagoras'
EX = dict(tolerans=1e-9)


def hyp(a, b):
    c = math.hypot(a, b)
    return c


# ================================================================== hypotenusan
def u_4_71(g):
    har(g, 'En rätvinklig triangel har kateterna 8 cm och 15 cm. Bestäm hypotenusan.')
    return enkel([li(r'Båda kateterna är kända: \(c^2=8^2+15^2\)', mt(r'c^2=64+225=289')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{289}=17'))], '17 cm',
                 rättSvar=17, svarEnhet='cm', **EX)


def u_4_73(g):
    har(g, 'En rätvinklig triangel har kateterna 5 cm och 12 cm. Bestäm hypotenusan.')
    lika(12 ** 2 + 35 ** 2, 37 ** 2)
    return enkel([li(r'Båda kateterna är kända: \(c^2=12^2+35^2\)', mt(r'c^2=144+1\,225=1\,369')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{1\,369}=37'))], '37 cm',
                 'Båda sidorna är kateter. Kvadrera dem och addera.',
                 'En rätvinklig triangel har kateterna 12 cm och 35 cm. Bestäm hypotenusan.',
                 rättSvar=37, svarEnhet='cm', **EX)


def u_4_75(g):
    har(g, 'En rätvinklig triangel har kateterna 9 cm och 12 cm. Bestäm hypotenusan.')
    return enkel([li(r'Sidorna vid den räta vinkeln är kateter: \(c^2=9^2+12^2\)', mt(r'c^2=81+144=225')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{225}=15'),
                     p('Det är triangeln 3–4–5 förstorad tre gånger.'))], '15 dm',
                 'Sidorna vid den räta vinkeln är kateter. Den sökta sidan står mitt emot den räta vinkeln.',
                 'Ett trekantigt segel har en rät vinkel. Sidorna vid den räta vinkeln är 9 dm och 12 dm. Hur lång är '
                 'seglets tredje sida?', svarEnhet='dm', **EX)


def u_4_197(g):
    har(g, 'En rätvinklig triangel har kateterna 6 cm och 8 cm. Bestäm hypotenusan.')
    return enkel([li(r'Båda kateterna är kända: \(c^2=15^2+20^2\)', mt(r'c^2=225+400=625')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{625}=25'))], '25 cm',
                 '15 cm och 20 cm är kateterna. Sätt in dem i \\(c^2=a^2+b^2\\).',
                 'En rätvinklig triangel har kateterna 15 cm och 20 cm. Bestäm hypotenusan.', rättSvar=25, **EX)


def u_4_198(g):
    har(g, 'En rätvinklig triangel har kateterna 20 cm och 21 cm. Bestäm hypotenusan.')
    return enkel([li(r'Benen är kateter och stöttan hypotenusa: \(c^2=20^2+21^2\)', mt(r'c^2=400+441=841')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{841}=29'),
                     p('Stöttan är längre än båda benen, som den ska vara.'))], '29 cm',
                 'Stöttan går mitt emot den räta vinkeln. Är den en katet eller hypotenusan?',
                 'En hyllkonsol är en rätvinklig triangel. Benet längs väggen är 20 cm och benet under hyllan är 21 cm. '
                 'Hur lång är den sneda stöttan mellan benens ändar?', **EX)


def u_4_416(g):
    har(g, 'En rätvinklig triangel har kateterna 6 cm och 8 cm. Hur lång är hypotenusan?')
    return enkel([li(r'Kateterna i figuren: \(c^2=6^2+8^2\)', mt(r'c^2=36+64=100')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{100}=10'))], '10 cm')


def u_4_417(g):
    har(g, 'En rätvinklig triangel har kateterna 5 cm och 12 cm. Hur lång är hypotenusan?')
    return enkel([li(r'Kateterna i figuren: \(c^2=5^2+12^2\)', mt(r'c^2=25+144=169')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{169}=13'))], '13 cm')


def u_4_418(g):
    har(g, 'I den rätvinkliga triangeln är kateterna 4 cm och 7 cm.')
    return enkel([li(r'Kateterna i figuren: \(c^2=4^2+7^2\)', mt(r'c^2=16+49=65')),
                  li('65 är inget kvadrattal, så roten avrundas', mt(r'c=\sqrt{65}\approx8{,}1'),
                     p(r'Rimlighet: \(8^2=64\), så c är lite större än 8.'))], 'Cirka 8,1 cm',
                 rättSvar=math.sqrt(65), **EX)


def u_4_120(g):
    har(g, 'En rektangel är 9 m lång och 12 m bred. Hur lång är diagonalen?')
    return enkel([li('Diagonalen delar rektangeln i två rätvinkliga trianglar', p('Sidorna är kateter och diagonalen är hypotenusan.')),
                  li(r'Pythagoras sats: \(d^2=20^2+48^2\)', mt(r'd^2=400+2\,304=2\,704')),
                  li('Diagonalen är den positiva roten', mt(r'd=\sqrt{2\,704}=52'))], '52 m',
                 'Hallens bredd och längd är kateter. Vilken sida är hypotenusan?',
                 'En rektangulär sporthall är 20 m bred och 48 m lång. Hur lång är diagonalen från ett hörn till det motsatta '
                 'hörnet?', rättSvar=52, svarEnhet='m', **EX)


def u_4_176(g):
    har(g, 'En rektangulär gräsmatta är 18 m × 24 m.')
    return enkel([li('Diagonalen är hypotenusan', p('Gräsmattans sidor är kateter.')),
                  li(r'Pythagoras sats: \(d^2=18^2+24^2\)', mt(r'd^2=324+576=900')),
                  li('Diagonalen är den positiva roten', mt(r'd=\sqrt{900}=30'))], '30 m',
                 rättSvar=30, svarEnhet='m', **EX)


def u_4_408(g):
    har(g, 'En rektangulär gård är 24 m lång och 18 m bred.')
    return enkel([li('Sträckan snett över gården är hypotenusan', p('Gårdens sidor är kateter.')),
                  li(r'Pythagoras sats: \(d^2=28^2+21^2\)', mt(r'd^2=784+441=1\,225')),
                  li('Sträckan är den positiva roten', mt(r'd=\sqrt{1\,225}=35'))], '35 m',
                 'Gårdens längd och bredd är kateter. Sträckan snett över är hypotenusan.',
                 'En rektangulär skolgård är 28 m lång och 21 m bred. Hur långt är det att gå rakt snett över gården från '
                 'ett hörn till det motsatta hörnet?', rättSvar=35, svarEnhet='m', **EX)


def u_4_409(g):
    har(g, 'En vajer går från marken till toppen av en 12 m hög mast.')
    return enkel([li('Vajern är hypotenusan', p('Masten står lodrätt, så den bildar en rät vinkel med marken.')),
                  li(r'Pythagoras sats: \(L^2=12^2+5^2\)', mt(r'L^2=144+25=169')),
                  li('Längden är den positiva roten', mt(r'L=\sqrt{169}=13'))], '13 m', svarEnhet='m', **EX)


def u_4_206(g):
    har(g, 'En stege lutar mot en vägg och når 3,2 m upp.')
    return enkel([li('Stegen är hypotenusan', p('Avståndet från väggen och höjden är kateter.')),
                  li(r'Pythagoras sats: \(L^2=2{,}4^2+3{,}2^2\)', mt(r'L^2=5{,}76+10{,}24=16')),
                  li('Längden är den positiva roten', mt(r'L=\sqrt{16}=4'))], '4 m', **EX)


def u_4_118(g):
    har(g, 'En skärm är 48 cm bred och 27 cm hög.')
    return enkel([li('Diagonalen är hypotenusan', p('Skärmens bredd och höjd är kateter.')),
                  li(r'Pythagoras sats: \(d^2=48^2+27^2\)', mt(r'd^2=2\,304+729=3\,033')),
                  li('Diagonalen är den positiva roten', mt(r'd=\sqrt{3\,033}\approx55{,}1'))], 'Cirka 55,1 cm',
                 rättSvar=math.sqrt(3033), svarstyp='numeriskt', svarFormat='numeriskt', svarEnhet='cm', **EX)


def u_4_199(g):
    har(g, 'Har en triangel med sidlängderna 8 cm, 15 cm och 17 cm en rät vinkel?')
    lika(16 ** 2 + 30 ** 2, 34 ** 2)
    alt = [dict(txt=r'Ja, eftersom \(16+30\gt34\).', ratt=False,
                kommentar='Det visar bara att sidorna kan bilda en triangel. Pythagoras sats gäller kvadraterna.'),
           dict(txt=r'Ja, eftersom \(16^2+30^2=34^2\).', ratt=True),
           dict(txt='Nej, eftersom alla tre sidor är olika långa.', ratt=False,
                kommentar='En rätvinklig triangel kan ha tre olika långa sidor.'),
           dict(txt=r'Nej, eftersom \(16^2+30^2\gt34^2\).', ratt=False, kommentar='16² + 30² = 256 + 900 = 1 156 = 34².')]
    return enkel([li('Den längsta sidan, 34 cm, testas som hypotenusa', mt(r'16^2+30^2=256+900=1\,156')),
                  li(r'Jämför med \(34^2\)', mt(r'34^2=1\,156')),
                  li(r'Omvändningen av Pythagoras sats: \(a^2+b^2=c^2\) ger en rät vinkel',
                     p('Summan av de korta sidornas kvadrater är lika med den längsta sidans kvadrat.'))],
                 r'Ja, eftersom \(16^2+30^2=34^2\).', 'Testa den längsta sidan som hypotenusa.',
                 'Har en triangel med sidlängderna 16 cm, 30 cm och 34 cm en rät vinkel?', alternativ=alt)


def u_4_402(g):
    har(g, 'Vilket påstående visar att en triangel med sidorna 7 cm, 24 cm och 25 cm är rätvinklig?')
    return enkel([li('Den längsta sidan, 25 cm, testas som hypotenusa', mt(r'7^2+24^2=49+576=625')),
                  li(r'Omvändningen av Pythagoras sats: \(a^2+b^2=c^2\) ger en rät vinkel', mt(r'25^2=625'),
                     p(r'Summan av 7 och 24 eller skillnaden mellan sidorna säger inget om vinkeln.'))],
                 r'\(7^2+24^2=25^2\)')


def u_4_401(g):
    har(g, 'Plåt A är 9 dm bred och 12 dm lång.')
    a = [li(r'Plåt A: \(d_A^2=9^2+12^2\)', mt(r'd_A=\sqrt{81+144}=\sqrt{225}=15')),
         li(r'Plåt B: \(d_B^2=10^2+11^2\)', mt(r'd_B=\sqrt{100+121}=\sqrt{221}\approx14{,}87')),
         li('Jämför', p('15 dm är längre än 14,87 dm.'))]
    bb = [li('Båda diagonalerna med Pythagoras sats', al(r'd_A=\sqrt{9^2+12^2}=15', r'd_B=\sqrt{10^2+11^2}\approx14{,}87')),
          li('Skillnaden', mt(r'15-14{,}87\approx0{,}1'))]
    return flerdel([('', a, 'Plåt A', 'Beräkna båda diagonalerna med Pythagoras sats innan du jämför.', ''),
                    ('', bb, 'Cirka 0,1 dm', 'Beräkna båda diagonalerna och subtrahera.', '')])


# ================================================================== en katet
def u_4_01(g):
    har(g, 'En 15 m lång stege når 12 m upp på en vägg.')
    return enkel([li('Stegen är hypotenusan', p('Väggen och marken bildar en rät vinkel. Höjden 12 m och avståndet x är kateter.')),
                  li(r'Pythagoras sats: \(x^2+12^2=15^2\)', mt(r'x^2=225-144=81')),
                  li('Avståndet är den positiva roten', mt(r'x=\sqrt{81}=9'))], '9 m',
                 rättSvar=9, svarEnhet='m', **EX)


def u_4_11(g):
    har(g, 'En rätvinklig triangel har hypotenusan 13 cm och ena kateten 5 cm.')
    return enkel([li(r'Hypotenusan är känd: \(x^2+5^2=13^2\)', mt(r'x^2=169-25=144')),
                  li('Kateten är den positiva roten', mt(r'x=\sqrt{144}=12'))], '12 cm',
                 rättSvar=12, svarEnhet='cm', **EX)


def u_4_79(g):
    har(g, 'En 10 m lång stege når 8 m upp på en vägg.')
    return enkel([li('Snöret är hypotenusan', p('Höjden och avståndet längs marken är kateter.')),
                  li(r'Pythagoras sats: \(h^2+25^2=65^2\)', mt(r'h^2=4\,225-625=3\,600')),
                  li('Höjden är den positiva roten', mt(r'h=\sqrt{3\,600}=60'))], '60 m',
                 'Det spända snöret är den längsta sidan. Vilka sidor är då kateter?',
                 'En drake flyger i ett spänt snöre som är 65 m långt. Draken är rakt ovanför en punkt på marken 25 m '
                 'från den som håller i snöret. Hur högt flyger draken? Räkna som om snöret hålls vid marken.',
                 rättSvar=60, svarEnhet='m', miniräknare=True, **EX)


def u_4_200(g):
    har(g, 'En rätvinklig triangel har hypotenusan 20 cm och en katet 12 cm.')
    return enkel([li(r'Ribban är hypotenusan: \(x^2+12^2=20^2\)', mt(r'x^2=400-144=256')),
                  li('Bredden är den positiva roten', mt(r'x=\sqrt{256}=16'))], '16 dm',
                 'Den diagonala ribban är hypotenusan, och höjden är en katet.',
                 'En rektangulär grind är 12 dm hög. En diagonal ribba från ett hörn till det motsatta hörnet är 20 dm. '
                 'Hur bred är grinden?', svarEnhet='dm', **EX)


def u_4_203(g):
    har(g, 'En rätvinklig triangel har hypotenusan 25 cm och en katet 7 cm.')
    return enkel([li(r'Hypotenusan är känd: \(x^2+14^2=50^2\)', mt(r'x^2=2\,500-196=2\,304')),
                  li('Kateten är den positiva roten', mt(r'x=\sqrt{2\,304}=48'))], '48 cm',
                 '50 cm är hypotenusan. Börja med \\(x^2+14^2=50^2\\).',
                 'En rätvinklig triangel har hypotenusan 50 cm och en katet 14 cm. Bestäm den andra kateten.',
                 rättSvar=48, **EX)


def u_4_204(g):
    har(g, 'En rätvinklig triangel har hypotenusan 10 cm och en katet 6 cm.')
    return enkel([li(r'Linan är hypotenusan: \(x^2+6^2=10^2\)', mt(r'x^2=100-36=64')),
                  li('Avståndet är den positiva roten', mt(r'x=\sqrt{64}=8'))], '8 m',
                 'Linan är hypotenusan. Stolpen och marken är kateter.',
                 'En 10 m lång lina går från toppen av en 6 m hög lodrät stolpe till ett fäste i marken. Hur långt från '
                 'stolpens fot sitter fästet?', svarEnhet='m', **EX)


def u_4_208(g):
    har(g, 'En rätvinklig triangel har hypotenusan 14 cm och en katet som är 9 cm lång.')
    return enkel([li(r'Hypotenusan är känd: \(x^2+9^2=14^2\)', mt(r'x^2=196-81=115')),
                  li('Kateten är den positiva roten', mt(r'x=\sqrt{115}\approx10{,}7'),
                     p('Rimlighet: kateten är kortare än hypotenusan 14 cm.'))], 'Cirka 10,7 cm',
                 rättSvar=math.sqrt(115), **EX)


def u_4_419(g):
    har(g, 'I en rätvinklig triangel är hypotenusan 17 cm och ena kateten 8 cm.')
    return enkel([li(r'Hypotenusan i figuren är känd: \(x^2+8^2=17^2\)', mt(r'x^2=289-64=225')),
                  li('Kateten är den positiva roten', mt(r'x=\sqrt{225}=15'))], '15 cm')


def u_4_420(g):
    har(g, 'Hypotenusan i den rätvinkliga triangeln är 10 cm.')
    return enkel([li(r'Hypotenusan i figuren är känd: \(x^2+7^2=10^2\)', mt(r'x^2=100-49=51')),
                  li('51 är inget kvadrattal, så roten avrundas', mt(r'x=\sqrt{51}\approx7{,}1'))], 'Cirka 7,1 cm',
                 rättSvar=math.sqrt(51), **EX)


def u_4_421(g):
    har(g, 'I en rätvinklig triangel är hypotenusan 25 cm och ena kateten 24 cm.')
    return enkel([li(r'Hypotenusan i figuren är känd: \(x^2+24^2=25^2\)', mt(r'x^2=625-576=49')),
                  li('Kateten är den positiva roten', mt(r'x=\sqrt{49}=7'),
                     p('En katet kan vara mycket kortare än den andra.'))], '7 cm')


def u_4_404(g):
    har(g, 'Diagonalen i en rektangel är 13 m. En av sidorna är 5 m lång.')
    lika(41 ** 2 - 9 ** 2, 40 ** 2)
    return enkel([li('Diagonalen är hypotenusan', p('Parkeringens sidor är kateter.')),
                  li(r'Pythagoras sats: \(x^2+9^2=41^2\)', mt(r'x^2=1\,681-81=1\,600')),
                  li('Sidan är den positiva roten', mt(r'x=\sqrt{1\,600}=40'))], '40 m',
                 'Diagonalen är hypotenusan, och du känner en av kateterna.',
                 'En rektangulär parkering har diagonalen 41 m. Den kortare sidan är 9 m. Hur lång är den längre sidan?',
                 rättSvar=40, svarEnhet='m', **EX)


def u_4_406(g):
    har(g, 'En rektangulär skärm är 39 cm hög och har diagonalen 65 cm.')
    return enkel([li('Diagonalen är hypotenusan', p('Höjden och bredden är kateter.')),
                  li(r'Pythagoras sats: \(b^2+39^2=65^2\)', mt(r'b^2=4\,225-1\,521=2\,704')),
                  li('Bredden är den positiva roten', mt(r'b=\sqrt{2\,704}=52'))], '52 cm',
                 'Skyltens diagonal är hypotenusan, och höjden är en katet.',
                 'En rektangulär skylt är 39 cm hög och har diagonalen 65 cm. Hur bred är skylten?',
                 rättSvar=52, svarEnhet='cm', **EX)


def u_4_407(g):
    har(g, 'En 10,0 m lång stege lutar mot en vägg och når 8,0 m upp.')
    return enkel([li(r'Stegen är hypotenusan: \(x^2+8{,}0^2=10{,}0^2\)', mt(r'x^2=100-64=36')),
                  li('Avståndet är den positiva roten', mt(r'x=\sqrt{36}=6{,}0')),
                  li('Jämför med säkerhetsregeln', p('6,0 m är mer än 5,0 m, så regeln är inte uppfylld.'))],
                 '6,0 m. Nej, foten står för långt ut.', tolerans=[1e-9, None])


def u_4_202(g):
    har(g, 'Ali vill räkna ut den andra katetens längd')
    return enkel([li(r'Skriv Pythagoras sats med hypotenusan 17 cm ensam: \(x^2+8^2=17^2\)',
                     mt(r'x^2=17^2-8^2=289-64=225')),
                  li('Alis fel', p(r'Ali adderade kvadraterna. Då blir \(x=\sqrt{353}\approx18{,}8\) cm, längre än '
                                   r'hypotenusan, och det går inte. Rätt är \(x=\sqrt{225}=15\) cm.'))],
                 'Den kända katetens kvadrat ska subtraheras från hypotenusans kvadrat.')


def u_4_77(g):
    har(g, 'En rätvinklig triangel har kateterna 7 cm och 24 cm.')
    a = [li(r'Båda kateterna är kända: \(c^2=7^2+24^2\)', mt(r'c=\sqrt{49+576}=\sqrt{625}=25'))]
    b = [li(r'Hypotenusan är känd: \(x^2+10^2=26^2\)', mt(r'x=\sqrt{676-100}=\sqrt{576}=24'))]
    c = [li('Den längsta sidan, 11 cm, måste vara hypotenusan', mt(r'6^2+8^2=36+64=100')),
         li(r'Jämför med \(11^2\)', mt(r'11^2=121\ne100'),
            p('Pythagoras sats gäller inte, så triangeln är inte rätvinklig.'))]
    return flerdel([('', a, '25 cm', 'Båda sidorna är kateter. Kvadrera och addera.', ''),
                    ('', b, '24 cm', 'Vilken sida är hypotenusan? Subtrahera den kända katetens kvadrat.', ''),
                    ('', c, 'Nej', 'Testa den längsta sidan som hypotenusa. Stämmer \\(a^2+b^2=c^2\\)?', '')],
                   ledtrad='Bestäm i varje del vilken sida som är hypotenusan, den längsta sidan.')


# ================================================================== problemlösning
def u_4_10(g):
    har(g, 'En likbent triangel har sidlängderna 13 cm, 13 cm och 10 cm.')
    return enkel([li('Höjden delar basen mitt itu', p('Höjden från toppen delar triangeln i två rätvinkliga trianglar med '
                                                      'hypotenusan 13 cm och kateten 5 cm.')),
                  li(r'Pythagoras sats: \(h^2+5^2=13^2\)', al(r'h^2=169-25=144', r'h=12')),
                  li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{10\cdot12}{2}=60'))], '60 cm²',
                 rättSvar=60, svarEnhet='cm²', **EX)


def u_4_12(g):
    har(g, 'Kim går 30 m österut och sedan 40 m norrut.')
    return enkel([li('Den raka vägen är hypotenusan', p('Österut och norrut bildar en rät vinkel.')),
                  li(r'Pythagoras sats: \(d^2=30^2+40^2\)', al(r'd^2=900+1\,600=2\,500', r'd=50')),
                  li('Jämför med den gångna vägen', mt(r'(30+40)-50=70-50=20'))], 'Den raka vägen är 20 m kortare.',
                 rättSvar=20, svarEnhet='m', **EX)


def u_4_72(g):
    har(g, 'En låda har innermåtten 30 cm × 40 cm × 120 cm.')
    return enkel([li(r'Diagonalen i botten: \(d^2=30^2+40^2\)', al(r'd^2=900+1\,600=2\,500', r'd=50')),
                  li('Bottendiagonalen och höjden är kateter', p('Den längsta staven går från ett bottenhörn till det '
                                                                 'motsatta takhörnet.')),
                  li(r'Pythagoras sats igen: \(D^2=50^2+120^2\)', al(r'D^2=2\,500+14\,400=16\,900', r'D=130'))],
                 '130 cm', svarEnhet='cm', **EX)


def u_4_76(g):
    har(g, 'En rätvinklig triangel har arean 84 cm². Den ena kateten är 12 cm lång.')
    return enkel([li(r'Triangelns area: \(A=\frac{a\cdot b}{2}\)', al(r'84=\frac{12\cdot b}{2}=6b', r'b=14')),
                  li(r'Pythagoras sats: \(c^2=12^2+14^2\)', mt(r'c^2=144+196=340')),
                  li('Hypotenusan är den positiva roten', mt(r'c=\sqrt{340}\approx18{,}4'))], 'Cirka 18,4 cm',
                 rättSvar=math.sqrt(340), svarEnhet='cm', **EX)


def u_4_80(g):
    har(g, 'En rektangulär öppning är 82 cm bred och 46 cm hög.')
    lika(82 ** 2 + 46 ** 2, 8840)
    return enkel([li('Den längsta raka sträckan i öppningen är diagonalen', p('Bredden och höjden är kateter.')),
                  li(r'Pythagoras sats: \(d^2=82^2+46^2\)', al(r'd^2=6\,724+2\,116=8\,840', r'd=\sqrt{8\,840}\approx94{,}0')),
                  li('Jämför med listen', p('93 cm är kortare än 94,0 cm, så listen ryms på snedden.'))],
                 'Ja, eftersom öppningens diagonal är cirka 94 cm, längre än 93 cm.')


def u_4_165(g):
    har(g, 'En garderob är 232 cm hög och 60 cm djup.')
    lika(232 ** 2 + 60 ** 2, 57424)
    return enkel([li('Garderoben vrids runt ett hörn', p('Under uppresningen är det sidostyckets diagonal som når högst.')),
                  li(r'Pythagoras sats: \(d^2=232^2+60^2\)', al(r'd^2=53\,824+3\,600=57\,424', r'd\approx239{,}6')),
                  li('Jämför med takhöjden', p('239,6 cm är mindre än 240 cm, så garderoben går att resa. Marginalen är '
                                               'bara några millimeter.'))],
                 'Diagonalen är cirka 239,6 cm. Ja, garderoben går att resa.',
                 rättSvar=[math.sqrt(57424), 'ja'], tolerans=[1e-9, None])


def u_4_201(g):
    har(g, 'En rektangels diagonal är 13 cm och en av sidorna är 5 cm.')
    return enkel([li(r'Diagonalen är hypotenusan: \(x^2+5^2=13^2\)', al(r'x^2=169-25=144', r'x=12')),
                  li(r'Rektangelns area: \(A=b\cdot h\)', mt(r'A=5\cdot12=60'))], '60 cm²', svarEnhet='cm²', **EX)


def u_4_205(g):
    har(g, 'En rektangels diagonal är 15 cm och en av sidorna är 9 cm.')
    return enkel([li(r'Diagonalen är hypotenusan: \(x^2+9^2=15^2\)', al(r'x^2=225-81=144', r'x=12')),
                  li(r'Rektangelns omkrets: \(O=2b+2h\)', mt(r'O=2\cdot9+2\cdot12=42'))], '42 cm', **EX)


def u_4_207(g):
    har(g, 'En kvadrat har sidan 7 cm. Hur lång är diagonalen?')
    return enkel([li('Diagonalen delar kvadraten i två rätvinkliga trianglar', p('Båda kateterna är 7 cm.')),
                  li(r'Pythagoras sats: \(d^2=7^2+7^2\)', al(r'd^2=98', r'd=\sqrt{98}=7\sqrt2\approx9{,}9'))],
                 'Cirka 9,9 cm', rättSvar=7 * math.sqrt(2), **EX)


def u_4_403(g):
    har(g, 'En rätvinklig triangel har hypotenusan 17 cm och en katet 8 cm. Bestäm triangelns area.')
    lika(61 ** 2 - 11 ** 2, 60 ** 2)
    return enkel([li(r'Den andra kateten: \(x^2+11^2=61^2\)', al(r'x^2=3\,721-121=3\,600', r'x=60')),
                  li(r'Triangelns area: \(A=\frac{a\cdot b}{2}\)', mt(r'A=\frac{11\cdot60}{2}=330'),
                     p('Kateterna står vinkelräta mot varandra, så de är bas och höjd.'))], '330 cm²',
                 'Arean kräver båda kateterna. Bestäm den saknade först.',
                 'En rätvinklig triangel har hypotenusan 61 cm och en katet 11 cm. Bestäm triangelns area.',
                 rättSvar=330, svarEnhet='cm²', **EX)


def u_4_574(g):
    har(g, 'Skärmen på en tv har diagonalen 55 tum.')
    k = 55 * 2.54 / math.sqrt(337)
    nara(16 * k, 121.760, 1e-3)
    return enkel([li('Diagonalen i centimeter', mt(r'55\cdot2{,}54=139{,}7')),
                  li(r'Förhållandet 16 : 9: bredden \(16k\) och höjden \(9k\)', p('Diagonalen är hypotenusan.'),
                     al(r'(16k)^2+(9k)^2=139{,}7^2', r'337k^2=139{,}7^2', r'k=\frac{139{,}7}{\sqrt{337}}\approx7{,}610')),
                  li('Bredd och höjd', al(r'16k\approx121{,}8', r'9k\approx68{,}5')),
                  li('Kontroll', mt(r'\sqrt{121{,}8^2+68{,}5^2}\approx139{,}7'))],
                 'Bredd cirka 121,8 cm och höjd cirka 68,5 cm', rättSvar=[16 * k, 9 * k], tolerans=[1e-9, 1e-9])


def u_4_175(g):
    har(g, r'En kvadrat har diagonalen \(d\).')
    return enkel([li(r'Diagonalen är hypotenusan, kateterna är sidan \(s\)', mt(r'd^2=s^2+s^2=2s^2')),
                  li(r'Lös ut \(s^2\)', mt(r's^2=\frac{d^2}{2}')),
                  li(r'Kvadratens area: \(A=s^2\)', mt(r'A=\frac{d^2}{2}'),
                     p(r'Kontroll med sidan 1: \(d^2=2\), så \(A=\frac22=1\).'))], r'\(A=\frac{d^2}{2}\)')


def u_4_78(g):
    har(g, 'En kub har kantlängden 4 cm. Bestäm kubens rymddiagonal exakt.')
    return enkel([li(r'Diagonalen i bottenytan: \(d^2=4^2+4^2\)', mt(r'd^2=32')),
                  li('Bottendiagonalen och en lodrät kant är kateter', p('Den räta vinkeln sitter där bottendiagonalen '
                                                                          'möter den lodräta kanten.')),
                  li(r'Rymddiagonalen: \(D^2=d^2+4^2\)', al(r'D^2=32+16=48', r'D=\sqrt{48}')),
                  li(r'Förenkla roten: \(\sqrt{48}=\sqrt{16\cdot3}\)', mt(r'D=4\sqrt3\approx6{,}9'))], r'\(4\sqrt3\) cm')


def u_4_183(g):
    har(g, 'En kvadrat har sidan 5 cm. Hur lång är diagonalen?')
    a = [li(r'Diagonalen är hypotenusan: \(d^2=5^2+5^2\)', al(r'd=\sqrt{50}=\sqrt{25\cdot2}=5\sqrt2'))]
    b = [li(r'Båda kateterna är 6 cm: \(c^2=6^2+6^2\)', al(r'c=\sqrt{72}=\sqrt{36\cdot2}=6\sqrt2'))]
    c = [li(r'Kateterna är \(s\) och \(s\): \(d^2=s^2+s^2\)', mt(r'd=\sqrt{2s^2}=\sqrt{s^2}\cdot\sqrt2=s\sqrt2'),
            p(r'\(\sqrt{s^2}=s\) eftersom sidan \(s\) är positiv.'))]
    return flerdel([('', a, r'\(5\sqrt2\) cm', r'Skriv 50 som en kvadrat gånger 2.', ''),
                    ('', b, r'\(6\sqrt2\) cm', r'Båda kateterna är lika långa. Skriv 72 som en kvadrat gånger 2.', ''),
                    ('', c, r'\(d=s\sqrt2\)', r'Gör samma beräkning som i a och b, men med sidan \(s\).', '')],
                   ledtrad='Diagonalen i en kvadrat är hypotenusan i en likbent rätvinklig triangel.')


def u_4_74(g):
    har(g, r'Visa att den stora cirkelns area är dubbelt så stor som den lilla.')
    return enkel([li(r'Triangeln \(mPM\) är rätvinklig med två kateter \(r\)', p(r'Både \(mM\) och \(mP\) är radier i den lilla cirkeln.')),
                  li(r'Pythagoras sats: \(MP^2=r^2+r^2\)', mt(r'MP^2=2r^2'), p(r'\(MP\) är den stora cirkelns radie.')),
                  li(r'Cirkelns area: \(A=\pi\cdot\text{radie}^2\)', al(r'A_{\text{stor}}=\pi\cdot MP^2=2\pi r^2', r'A_{\text{liten}}=\pi r^2'))],
                 'Den stora cirkelns area är \\(2\\pi r^2\\), dubbelt så stor som \\(\\pi r^2\\).')


def u_4_119(g):
    har(g, 'En cirkel med radie \\(r\\) är inskriven i en kvadrat')
    return enkel([li('Den lilla cirkelns diameter är kvadratens sida', mt(r's=2r')),
                  li(r'Kvadratens diagonal: \(D^2=(2r)^2+(2r)^2\)', al(r'D^2=8r^2', r'D=2r\sqrt2'),
                     p(r'Diagonalen är den stora cirkelns diameter, så den stora radien är \(r\sqrt2\).')),
                  li(r'Skillnaden mellan areorna: \(\pi R^2-\pi r^2\)', al(r'\pi(r\sqrt2)^2-\pi r^2', r'=2\pi r^2-\pi r^2', r'=\pi r^2'))],
                 r'\(\pi r^2\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    lika(len(ANDRINGAR), 48)
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
