r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `potensekvationer` (Potensekvationer, 59 uppgifter).

Brister:
- Mallfacit: ”Potensekvation: x^n = a ger x = a^(1/n) …” som rubrik i 20 uppgifter och ”Metod: Isolera först
  potensen …” som hela facit i delkorten till 3.17, 3.52, 3.56 och 3.172. Delkorten hade också huvuduppgiftens
  ledtråd. Nu rubriker och ledtrådar för varje uppgift och del.
- Mallledtråden ”Isolera potensen först. Använd sedan roten som hör till exponenten.” i 3.426–3.435, och i 3.437
  ”t.ex. 1/5 för femte potensen” på en tredjegradsekvation.
- Kloner av samma ekvation: 3.428 = 3.17 a, 3.427 = 3.56 a, 3.431 = 3.17 c, 3.426 = 3.52 a, 3.176 = 3.17 b och
  3.435 = 3.538. Nu nya tal. 3.415 var samma uppgift som Ma1 3.605 (12 000 → 15 000 invånare på 10 år) och har
  nya tal. 3.414 och 3.546 var ännu fler bilar (nu grävmaskin och elcykel).
- rättSvar avrundat (3.19, 3.179, 3.436, 3.437, 3.537, 3.622, 3.626, 3.631) eller text (”13.4”). Nu exakta värden;
  procentsvar med irrationella värden har talformat och enheten %, så att korrekt avrundade svar godtas.
- 3.627 frågade ”Vilken ekvation …?” men alternativen syntes inte på papper; nu `visaAlternativ`.
- 3.537 b söker exponenten: nu grafisk lösning i GeoGebra (`geogebra: true`).
- 3.194 c räknade med x i stället för kantlängden s.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-potensekvationer-2026-12-17.py [--skriv]
"""
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'potensekvationer'
IRR = dict(svarstyp='numeriskt', svarFormat='numeriskt', svarEnhet='%', tolerans=1e-9)  # avrundade svar godtas


def proc(x):
    return (x - 1) * 100


# ================================================================== en lösning (nivå 1–2)
def u_3_426(g):
    har(g, r'Lös ekvationen \(x^2=49\), där')
    return enkel([li(r'Bara den positiva roten, eftersom \(x\gt0\)', mt(r'x=\sqrt{289}=17'), p('Kontroll: 17 · 17 = 289.'))], r'\(x=17\)',
                 'Vilket positivt tal gånger sig självt blir 289? Talet ligger mellan 10 och 20.',
                 r'Lös ekvationen \(x^2=289\), där \(x\gt0\).', rättSvar=17)


def u_3_427(g):
    har(g, r'Lös ekvationen \(x^3=125\).')
    return enkel([li(r'Udda exponent: \(x^3=a\) ger \(x=\sqrt[3]{a}\)', mt(r'x=\sqrt[3]{216}=6'),
                     p('Kontroll: 6 · 6 · 6 = 216.'))], r'\(x=6\)',
                 'Vilket tal upphöjt till 3 blir 216? Pröva små heltal.', r'Lös ekvationen \(x^3=216\).', rättSvar=6)


def u_3_428(g):
    har(g, r'Lös ekvationen \(x^4=16\), där')
    return enkel([li(r'Lös \(x^4=256\) med den positiva fjärderoten', mt(r'x=\sqrt[4]{256}=4'),
                     p('Kontroll: 4 · 4 · 4 · 4 = 256.'))], r'\(x=4\)',
                 'Pröva små positiva heltal: 2, 3, 4 …', r'Vilket positivt tal \(x\) uppfyller \(x^4=256\)?', rättSvar=4)


def u_3_429(g):
    har(g, r'Lös ekvationen \(x^3=1000\).')
    return enkel([li('Tredje roten', mt(r'x=\sqrt[3]{1\,000}=10'), p('Kontroll: 10 · 10 · 10 = 1 000.'))], r'\(x=10\)',
                 'Vilket tal upphöjt till 3 blir 1 000?')


def u_3_430(g):
    har(g, r'Lös ekvationen \(2x^3=54\).')
    return enkel([li(r'Isolera \(x^3\)', mt(r'x^3=\frac{54}{2}=27')), li('Tredje roten', mt(r'x=\sqrt[3]{27}=3'))],
                 r'\(x=3\)', 'Dela först båda leden med 2.')


def u_3_431(g):
    har(g, r'Lös ekvationen \(x^5=32\).')
    return enkel([li('Udda exponent: en lösning', mt(r'x=\sqrt[5]{3\,125}=5'),
                     p('Kontroll: 5 · 5 · 5 · 5 · 5 = 3 125.'))], r'\(x=5\)',
                 'Vilket tal upphöjt till 5 blir 3 125? Pröva små heltal.', r'Lös ekvationen \(x^5=3\,125\).',
                 rättSvar=5)


def u_3_432(g):
    har(g, r'Lös ekvationen \(x^2=0{,}36\)')
    return enkel([li(r'Bara den positiva roten, eftersom \(x\gt0\)', mt(r'x=\sqrt{0{,}36}=0{,}6'),
                     p('Kontroll: 0,6 · 0,6 = 0,36.'))], r'\(x=0{,}6\)',
                 'Vilket tal gånger sig självt blir 0,36? Tänk på att 6 · 6 = 36.')


def u_3_433(g):
    har(g, r'Lös ekvationen \(x^3=-8\).')
    return enkel([li('Udda exponent: lösningen kan vara negativ', mt(r'x=\sqrt[3]{-8}=-2'),
                     p(r'Kontroll: \((-2)^3=-8\).'))], r'\(x=-2\)',
                 'Vilket tal upphöjt till 3 blir −8? Kan det vara negativt?')


def u_3_434(g):
    har(g, r'Lös ekvationen \(x^2+7=32\)')
    return enkel([li(r'Isolera \(x^2\)', mt(r'x^2=32-7=25')),
                  li(r'Bara den positiva roten, eftersom \(x\gt0\)', mt(r'x=\sqrt{25}=5'))], r'\(x=5\)',
                 'Dra först bort 7 från båda leden.')


def u_3_435(g):
    har(g, r'Lös ekvationen \(3x^4=243\), där')
    return enkel([li(r'Isolera \(x^4\)', mt(r'x^4=\frac{32}{2}=16')),
                  li(r'Den positiva fjärderoten, eftersom \(x\gt0\)', mt(r'x=\sqrt[4]{16}=2'))], r'\(x=2\)',
                 'Dela först båda leden med 2.', r'Lös ekvationen \(2x^4=32\), där \(x\gt0\).', rättSvar=2)


def u_3_176(g):
    har(g, r'Lös exakt: \(x^4=81\)')
    return enkel([li(r'Ekvationen \(x^4=10\,000\) med \(x\gt0\)', mt(r'x=\sqrt[4]{10\,000}=10'),
                     p(r'Kontroll: \(10^4=10\,000\).'))], r'\(x=10\)',
                 'Hur många nollor har 10 000? Vilket tal upphöjt till 4 ger det?',
                 r'Ett positivt tal upphöjt till 4 blir 10 000. Vilket är talet?', rättSvar=10)


def u_3_621(g):
    har(g, r'Lös ekvationen \(x^3=1\,331\).')
    return enkel([li('Tredje roten', mt(r'x=\sqrt[3]{1\,331}=11'), p('Kontroll: 11 · 11 · 11 = 1 331.'))], r'\(x=11\)')


def u_3_623(g):
    har(g, r'Lös ekvationen \(x^4=4\,096\)')
    return enkel([li(r'Den positiva fjärderoten, eftersom \(x\gt0\)', mt(r'x=\sqrt[4]{4\,096}=8'),
                     p('Kontroll: 8 · 8 · 8 · 8 = 4 096.'))], r'\(x=8\)')


def u_3_624(g):
    har(g, r'Lös ekvationen \(0{,}5x^3=2\,048\).')
    return enkel([li(r'Isolera \(x^3\): dela med 0,5', mt(r'x^3=\frac{2\,048}{0{,}5}=4\,096')),
                  li('Tredje roten', mt(r'x=\sqrt[3]{4\,096}=16'))], r'\(x=16\)')


def u_3_209(g):
    har(g, r'Lös ekvationen \(x^{1/2}=5\)')
    return enkel([li(r'\(x^{1/2}\) är kvadratroten ur x', mt(r'\sqrt{x}=5')),
                  li('Kvadrera båda leden', mt(r'x=5^2=25'))], r'\(x=25\)')


def u_3_629(g):
    har(g, r'Lös ekvationen \(x^{1/3}=4\).')
    return enkel([li(r'\(x^{1/3}\) är tredje roten ur x', mt(r'\sqrt[3]{x}=4')),
                  li('Upphöj båda leden till 3', mt(r'x=4^3=64'))], r'\(x=64\)')


def u_3_213(g):
    har(g, r'Lös ekvationen \(x^3+1=\frac{35}{8}\).')
    return enkel([li(r'Isolera \(x^3\)', mt(r'x^3=\frac{35}{8}-1=\frac{27}{8}')),
                  li('Tredje roten ur täljare och nämnare', mt(r'x=\sqrt[3]{\frac{27}{8}}=\frac32'))], r'\(x=\frac32\)')


def u_3_436(g):
    har(g, r'Lös ekvationen \(x^5=200\).')
    nara(2.885 ** 5, 199.86, 0.01)
    return enkel([li(r'Upphöj båda leden till \(\frac15\)', mt(r'x=200^{1/5}\approx2{,}89'),
                     p(r'Kontroll: \(2{,}885^5\approx200\).'))], r'\(x\approx2{,}89\)',
                 r'Upphöj båda leden till \(\frac15\), eller använd femte roten på räknaren.',
                 rättSvar=200 ** 0.2, tolerans=1e-9)


def u_3_437(g):
    har(g, r'Lös ekvationen \(x^3=50\).')
    nara(3.684 ** 3, 49.998, 0.001)
    return enkel([li(r'Upphöj båda leden till \(\frac13\)', mt(r'x=50^{1/3}\approx3{,}68'),
                     p(r'Kontroll: \(3{,}684^3\approx50\).'))], r'\(x\approx3{,}68\)',
                 r'Upphöj båda leden till \(\frac13\), eller använd tredje roten på räknaren.',
                 rättSvar=50 ** (1 / 3), tolerans=1e-9)


def u_3_630(g):
    har(g, r'Lös ekvationen \((x-4)^4=625\)')
    return enkel([li(r'Positiv fjärderot, eftersom \(x\gt4\)', p(r'Då är \(x-4\gt0\).'), mt(r'x-4=\sqrt[4]{625}=5')),
                  li('Lös ut x', mt(r'x=5+4=9'))], r'\(x=9\)')


# ================================================================== två lösningar och inga lösningar
def u_3_438(g):
    har(g, r'Lös ekvationen \(x^2=81\).')
    return enkel([li(r'Jämn exponent: \(x^2=a\) ger \(x=\pm\sqrt{a}\)', mt(r'x=\pm\sqrt{81}=\pm9'))],
                 r'\(x=-9\) eller \(x=9\)', 'Både ett positivt och ett negativt tal har kvadraten 81. Vilka?')


def u_3_439(g):
    har(g, r'Lös ekvationen \(5x^2=80\).')
    return enkel([li(r'Isolera \(x^2\)', mt(r'x^2=\frac{80}{5}=16')), li('Två lösningar', mt(r'x=\pm\sqrt{16}=\pm4'))],
                 r'\(x=-4\) eller \(x=4\)', 'Dela först båda leden med 5. Hur många tal har kvadraten 16?')


def u_3_538(g):
    har(g, r'Lös ekvationen \(3x^4=243\). Ange alla reella lösningar.')
    return enkel([li(r'Isolera \(x^4\)', mt(r'x^4=\frac{243}{3}=81')),
                  li('Jämn exponent: två lösningar', mt(r'x=\pm\sqrt[4]{81}=\pm3'),
                     p(r'Kontroll: \(3^4=81\) och \((-3)^4=81\).'))], r'\(x=-3\) eller \(x=3\)')


def u_3_123(g):
    har(g, r'Adam löser \(x^2=144\)')
    return enkel([li(r'Pröva \(-12\)', mt(r'(-12)^2=144')),
                  li(r'Jämn exponent: \(x^2=a\) ger \(x=\pm\sqrt{a}\)', mt(r'x=\pm\sqrt{144}=\pm12'))],
                 'Nej. Lösningarna är x = −12 och x = 12.')


def u_3_16(g):
    har(g, r'Lös ekvationen \((2x-3)^4=625\).')
    return enkel([li('Vilka tal har fjärdepotensen 625?', mt(r'5^4=625\quad\text{och}\quad(-5)^4=625')),
                  li('Två ekvationer', al(r'2x-3=5\ \Rightarrow\ x=4', r'2x-3=-5\ \Rightarrow\ x=-1'))],
                 r'\(x=-1\) eller \(x=4\)')


def u_3_178(g):
    har(g, r'Lös ekvationen \((4x+1)^6=15625\).')
    lika(5 ** 6, 15625)
    return enkel([li('Vilka tal har sjättepotensen 15 625?', mt(r'5^6=15\,625\quad\text{och}\quad(-5)^6=15\,625')),
                  li('Två ekvationer', al(r'4x+1=5\ \Rightarrow\ x=1', r'4x+1=-5\ \Rightarrow\ x=-\frac32'))],
                 r'\(x=-\frac32\) eller \(x=1\)')


def u_3_54(g):
    har(g, r'x^{4}=81x^2')
    return enkel([li('Flytta allt till ett led', mt(r'x^4-81x^2=0')),
                  li(r'Bryt ut \(x^2\)', mt(r'x^2(x^2-81)=0')),
                  li('Nollproduktmetoden', al(r'x^2=0\ \Rightarrow\ x=0', r'x^2=81\ \Rightarrow\ x=\pm9')),
                  li(r'Varför inte dela med \(x^2\)?', p(r'Om man delar med \(x^2\) försvinner lösningen \(x=0\).'))],
                 r'\(x=-9\), \(x=0\) eller \(x=9\)')


def u_3_17(g):
    har(g, r'a) \(x^4=16\)')
    a = [li(r'Jämn exponent: \(x^4=a\) ger \(x=\pm\sqrt[4]{a}\)', mt(r'x=\pm\sqrt[4]{16}=\pm2'),
            p(r'Kontroll: \(2^4=16\) och \((-2)^4=16\).'))]
    b = [li('Både 3 och −3 har fjärdepotensen 81', mt(r'x=\pm\sqrt[4]{81}=\pm3'))]
    c = [li('Udda exponent: bara en reell lösning', mt(r'x=\sqrt[5]{32}=2'), p(r'\((-2)^5=-32\), så −2 är ingen lösning.'))]
    d = flerdel([('', a, r'\(x=-2\) eller \(x=2\)', 'Vilka tal upphöjda till 4 blir 16? Glöm inte de negativa.', ''),
                 ('', b, r'\(x=-3\) eller \(x=3\)', 'Pröva både 3 och −3.', ''),
                 ('', c, r'\(x=2\)', 'Kan ett negativt tal upphöjt till 5 bli 32?', '')])
    return d


def u_3_52(g):
    har(g, r'a) \(x^2=49\)')
    a = [li('Jämn exponent: två lösningar', mt(r'x=\pm\sqrt{49}=\pm7'))]
    b = [li('Både 10 och −10 har kvadraten 100', mt(r'x=\pm\sqrt{100}=\pm10'))]
    c = [li('Kvadratroten ur ett bråk', mt(r'x=\pm\sqrt{\frac14}=\pm\frac12'), p(r'Kontroll: \(\frac12\cdot\frac12=\frac14\).'))]
    d = flerdel([('', a, r'\(x=-7\) eller \(x=7\)', 'Vilka två tal har kvadraten 49?', ''),
                 ('', b, r'\(x=-10\) eller \(x=10\)', 'Vilka två tal har kvadraten 100?', ''),
                 ('', c, r'\(x=-\frac12\) eller \(x=\frac12\)', 'Vilket bråk gånger sig självt blir en fjärdedel?', '')])
    return d


def u_3_56(g):
    har(g, r'a) \(x^3=125\)')
    a = [li(r'Udda exponent: \(x^3=a\) ger \(x=\sqrt[3]{a}\)', mt(r'x=\sqrt[3]{125}=5'))]
    b = [li('Vilket tal upphöjt till 3 blir 8?', mt(r'x=\sqrt[3]{8}=2'))]
    c = [li('En kub kan vara negativ', mt(r'x=\sqrt[3]{-27}=-3'), p(r'Kontroll: \((-3)^3=-27\).'))]
    d = flerdel([('', a, r'\(x=5\)', 'Vilket tal upphöjt till 3 blir 125?', ''),
                 ('', b, r'\(x=2\)', 'Vilket tal upphöjt till 3 blir 8?', ''),
                 ('', c, r'\(x=-3\)', 'En udda potens kan vara negativ. Vilket tal upphöjt till 3 blir −27?', '')])
    return d


def u_3_170(g):
    har(g, r'a) \(x^5=243\)')
    a = [li('Skriv 243 som en femtepotens', mt(r'243=3^5\ \Rightarrow\ x=3'))]
    b = [li(r'Skriv \(\frac18\) som en tredjepotens', mt(r'\frac18=\left(\frac12\right)^3\ \Rightarrow\ x=\frac12'))]
    c = [li('Udda exponent: lösningen kan vara negativ', mt(r'-32=(-2)^5\ \Rightarrow\ x=-2'))]
    d = flerdel([('', a, r'\(x=3\)', 'Vilket heltal upphöjt till 5 blir 243?', ''),
                 ('', b, r'\(x=\frac12\)', r'Skriv \(\frac18\) som en tredjepotens.', ''),
                 ('', c, r'\(x=-2\)', 'En udda potens kan vara negativ. Vilket heltal upphöjt till 5 blir −32?', '')])
    return d


def u_3_172(g):
    har(g, r'a) \(x^{-1}=5\)')
    a = [li(r'Negativ exponent: \(x^{-1}=\frac1x\)', al(r'\frac1x=5', r'x=\frac15'))]
    b = [li(r'\(x^{-2}=\frac{1}{x^2}\)', al(r'\frac{1}{x^2}=16', r'x^2=\frac{1}{16}', r'x=\pm\frac14'),
            p('Jämn exponent: två lösningar.'))]
    c = [li(r'\(x^{-3}=\frac{1}{x^3}\)', al(r'\frac{1}{x^3}=\frac{1}{27}', r'x^3=27', r'x=3'))]
    d = flerdel([('', a, r'\(x=\frac15\)', r'Skriv \(x^{-1}\) som ett bråk.', ''),
                 ('', b, r'\(x=-\frac14\) eller \(x=\frac14\)',
                  r'Skriv \(x^{-2}\) som ett bråk. Hur många lösningar har \(x^2=\frac{1}{16}\)?', ''),
                 ('', c, r'\(x=3\)', r'Skriv \(x^{-3}\) som ett bråk och vänd på båda leden.', '')])
    return d


# ================================================================== okänd exponent
def u_3_02(g):
    har(g, r'Lös ekvationen \(3\cdot 9^x=27^{x-1}\).')
    lika(3 * 9 ** 4, 27 ** 3)
    return enkel([li('Skriv 9 och 27 som potenser av 3', al(r'3\cdot9^x=3^1\cdot(3^2)^x=3^{1+2x}',
                                                           r'27^{x-1}=(3^3)^{x-1}=3^{3x-3}')),
                  li('Samma bas: exponenterna måste vara lika', al(r'1+2x=3x-3', r'x=4')),
                  li('Kontroll', p(r'\(3\cdot9^4=19\,683\) och \(27^3=19\,683\).'))], r'\(x=4\)')


def u_3_211(g):
    har(g, r'4^{x+1}=8^{x-1}')
    lika(4 ** 6, 8 ** 4)
    return enkel([li('Skriv båda leden med basen 2', al(r'4^{x+1}=(2^2)^{x+1}=2^{2x+2}', r'8^{x-1}=(2^3)^{x-1}=2^{3x-3}')),
                  li('Samma bas: exponenterna lika', al(r'2x+2=3x-3', r'x=5'), p(r'Kontroll: \(4^6=4\,096\) och \(8^4=4\,096\).'))],
                 r'\(x=5\)')


def u_3_183(g):
    har(g, r'Bestäm \(n\) om \(2^5\cdot8^3=4^n\).')
    return enkel([li('Skriv 8 och 4 som potenser av 2', al(r'2^5\cdot8^3=2^5\cdot2^9=2^{14}', r'4^n=(2^2)^n=2^{2n}')),
                  li('Jämför exponenterna', al(r'2n=14', r'n=7'))], r'\(n=7\)')


def u_3_53(g):
    har(g, r'Lös \(2\cdot5^{2x}=50\cdot5^x\).')
    return enkel([li(r'Dela båda leden med \(2\cdot5^x\)', p(r'\(5^x\) är aldrig noll, så divisionen är tillåten.'),
                     al(r'\frac{5^{2x}}{5^x}=25', r'5^{2x-x}=5^x=25')),
                  li('Skriv 25 som en potens av 5', mt(r'5^x=5^2\ \Rightarrow\ x=2'))], r'\(x=2\)')


def u_3_55(g):
    har(g, r'Lös ekvationen \(5\cdot3^x=\dfrac{3^{x+2}}{5}\).')
    return enkel([li(r'Skriv \(3^{x+2}\) som \(9\cdot3^x\)', mt(r'3^{x+2}=3^2\cdot3^x=9\cdot3^x')),
                  li('Multiplicera båda leden med 5', al(r'25\cdot3^x=9\cdot3^x', r'16\cdot3^x=0')),
                  li(r'\(3^x\) är alltid positiv', p('En positiv potens kan aldrig bli 0, så inget x uppfyller ekvationen.'))],
                 'Ekvationen saknar lösning.')


def u_3_18(g):
    har(g, r'Bestäm \(a\) så att')
    return enkel([li('Förenkla vänsterledet', mt(r'\frac{(x^2)^5}{x^{2a}}=\frac{x^{10}}{x^{2a}}=x^{10-2a}')),
                  li('Lika för alla positiva x: exponenterna lika', al(r'10-2a=\frac14', r'2a=\frac{39}{4}', r'a=\frac{39}{8}'))],
                 r'\(a=\frac{39}{8}\)')


def u_3_124(g):
    har(g, r'b) \(3^x+3^x+3^x=3^{10}\)')
    a = [li('Samla exponenterna i båda leden', al(r'a^{\frac14}\cdot a^{\frac34}=a^{\frac14+\frac34}=a^1', r'a^2\cdot a^x=a^{2+x}')),
         li(r'Samma bas \(a\ne1\): exponenterna lika', al(r'1=2+x', r'x=-1'))]
    b = [li('Tre lika termer', mt(r'3\cdot3^x=3^1\cdot3^x=3^{x+1}')), li('Jämför exponenterna', al(r'x+1=10', r'x=9'))]
    return flerdel([('', a, r'\(x=-1\)', r'Samla exponenterna i varje led. Varför behövs villkoret \(a\ne1\)?', ''),
                    ('', b, r'\(x=9\)', r'Hur kan tre termer \(3^x\) skrivas som en enda potens av 3?', '')])


def u_3_546(g):
    har(g, 'En bil tappar 15 % av sitt värde varje år.')
    nara(0.85 ** 6, 0.37715, 1e-5)
    nara(0.85 ** 7, 0.32058, 1e-5)
    return enkel([li('Andelen av värdet som finns kvar efter n år', mt(r'0{,}85^n')),
                  li('Mer än två tredjedelar förlorat', p('Då är mindre än en tredjedel kvar.'),
                     mt(r'0{,}85^n\lt\frac13\approx0{,}333')),
                  li('Pröva hela år', al(r'0{,}85^6\approx0{,}377', r'0{,}85^7\approx0{,}321'))], '7 år',
                 t='En elcykel tappar 15 % av sitt värde varje år. Efter hur många hela år har elcykeln förlorat mer än två '
                   'tredjedelar av sitt ursprungliga värde?')


# ================================================================== tillämpningar
def u_3_19(g):
    har(g, 'En cylindrisk vattentank ska rymma 500 liter')
    return enkel([li(r'Cylinderns volym: \(V=\pi r^2h\)', p('500 liter är 500 dm³.'), mt(r'\pi r^2\cdot10=500')),
                  li(r'Lös ut \(r^2\)', mt(r'r^2=\frac{500}{10\pi}=\frac{50}{\pi}')),
                  li('Radien är positiv', mt(r'r=\sqrt{\frac{50}{\pi}}\approx3{,}99'))], 'Cirka 3,99 dm',
                 rättSvar=math.sqrt(50 / math.pi), tolerans=1e-9, svarstyp='numeriskt', svarEnhet='dm')


def u_3_179(g):
    har(g, 'a) En kvadrat har arean 180 cm².')
    a = [li(r'Kvadratens area: \(s^2=180\)', mt(r's=\sqrt{180}\approx13{,}4'),
            p('Sidan är en längd, så bara den positiva roten gäller.'))]
    b = [li(r'Kvadratens area: \(s^2=250\)', mt(r's=\sqrt{250}\approx15{,}8'))]
    c = [li(r'Kubens volym: \(s^3=64\)', mt(r's=\sqrt[3]{64}=4'), p('Kontroll: 4 · 4 · 4 = 64.'))]
    return flerdel([('', a, 'Cirka 13,4 cm', r'Sidan \(s\) uppfyller \(s^2=180\). Vilken rot är en längd?', ''),
                    ('', b, 'Cirka 15,8 cm', r'Ställ upp \(s^2=250\) och välj den positiva roten.', ''),
                    ('', c, '4 cm', r'Kubens volym är \(s^3\).', '')],
                   rättSvar=[math.sqrt(180), math.sqrt(250), 4], svarFormat=['numeriskt'] * 3, tolerans=[1e-9] * 3,
                   svarEnhet=['cm'] * 3)


def u_3_194(g):
    har(g, 'En kubformad förpackning har volymen 512 cm³.')
    a = [li('Kubens volym är kantlängden i tredje potens', mt(r's\cdot s\cdot s=512\quad\Rightarrow\quad s^3=512')),
         li('Ta tredje roten för att få kantlängden', mt(r's=\sqrt[3]{512}=8'), p(r'Kontroll: \(8\cdot8\cdot8=512\).'))]
    b = [li('Bestäm sidan i varje kvadratisk sidoyta', mt(r's=\sqrt[3]{512}=8\text{ cm}')),
         li('Lägg ihop kubens sex sidoytor', mt(r'A=6\cdot8^2=6\cdot64=384\text{ cm}^2'))]
    c = [li('Alla tre längder i volymen fördubblas', mt(r'V_{\text{ny}}=(2s)^3=2^3s^3=8s^3'),
            p(r'Den ursprungliga volymen är \(s^3\), så volymen blir 8 gånger så stor.'))]
    return flerdel([('', a, r'\(s^3=512\) och kantlängden är 8 cm.',
                     'Hur beräknar du volymen av en kub om du känner till kantlängden?', ''),
                    ('', b, '384 cm²', 'Börja med att bestämma kanten ur volymen. Varje sidoyta är en kvadrat.', ''),
                    ('', c, 'Volymen blir 8 gånger så stor.',
                     'Jämför volymen före och efter att längd, bredd och höjd fördubblas.', '')])


def u_3_412(g):
    har(g, 'En kub har volymen 343 cm³.')
    return enkel([li(r'Kubens volym: \(s^3=343\)', mt(r's=\sqrt[3]{343}=7'), p('Kontroll: 7 · 7 · 7 = 343.'))], '7 cm',
                 'Vilket tal upphöjt till 3 blir 343?',
                 'En kubformad kartong till en laddare har volymen 343 cm³. Hur lång är kartongens kant?')


def u_3_413(g):
    har(g, 'En kvadratisk gräsmatta har arean 169 m².')
    return enkel([li(r'Kvadratens area: \(s^2=169\)', mt(r's=\sqrt{169}=13'),
                     p('En sida är positiv, så −13 räknas inte.'))], '13 m')


def u_3_620(g):
    har(g, 'En kubformad låda har volymen 2 744 cm³.')
    return enkel([li(r'Kubens volym: \(s^3=2\,744\)', mt(r's=\sqrt[3]{2\,744}=14'),
                     p('Kontroll: 14 · 14 · 14 = 2 744.'))], '14 cm')


def u_3_628(g):
    har(g, 'Ett kubformat akvarium ska rymma 125 liter.')
    return enkel([li('En liter är en kubikdecimeter', mt(r'125\ \text{liter}=125\ \mathrm{dm^3}')),
                  li(r'Kubens volym: \(s^3=125\)', mt(r's=\sqrt[3]{125}=5\ \mathrm{dm}')),
                  li('Från dm till cm', mt(r'5\ \mathrm{dm}=50\ \mathrm{cm}'))], '50 cm')


def u_3_416(g):
    har(g, 'Kub B har 8 gånger så stor volym som kub A.')
    return enkel([li(r'Sidan förlängs \(k\) gånger', mt(r'V_B=(k\cdot s)^3=k^3\cdot s^3')),
                  li('Volymen är 8 gånger så stor', al(r'k^3=8', r'k=2'))], '2 gånger')


def u_3_417(g):
    har(g, 'En kvadrat har egenskapen att arean')
    return enkel([li('Arean och omkretsen uttryckt i s', mt(r's^2=3\cdot4s=12s')),
                  li(r'Dela med \(s\gt0\)', mt(r's=12'), p('Kontroll: arean är 144 cm² och omkretsen 48 cm, och 3 · 48 = 144.'))],
                 '12 cm')


def u_3_418(g):
    har(g, 'En kub och ett rätblock har samma volym.')
    return enkel([li('Lika volymer', mt(r's^3=4\cdot9\cdot s=36s')), li(r'Dela med \(s\gt0\)', al(r's^2=36', r's=6'))],
                 '6 cm')


def u_3_419(g):
    har(g, r'Ett klot har volymen \(36\pi\) cm³.')
    return enkel([li('Sätt in volymen', mt(r'\frac{4\pi r^3}{3}=36\pi')),
                  li(r'Lös ut \(r^3\)', al(r'4\pi r^3=108\pi', r'r^3=27')), li('Tredje roten', mt(r'r=\sqrt[3]{27}=3'))],
                 '3 cm')


# ================================================================== förändringsfaktorer
def u_3_414(g):
    har(g, 'En bils värde minskade från 250 000 kr till 128 000 kr på tre år.')
    nara(250000 * 0.8 ** 3, 128000)
    return enkel([li(r'Ekvation med förändringsfaktorn \(x\)', mt(r'250\,000\cdot x^3=128\,000')),
                  li(r'Lös ut \(x^3\) och ta tredje roten', al(r'x^3=0{,}512', r'x=\sqrt[3]{0{,}512}=0{,}8')),
                  li('Faktorn 0,8 är en minskning med 20 %', mt(r'1-0{,}8=0{,}2'))], '20 % per år',
                 t='En grävmaskin köptes för 250 000 kr. Tre år senare var den värd 128 000 kr. Värdet minskade med lika '
                   'många procent varje år. Med hur många procent per år minskade värdet?')


def u_3_415(g):
    har(g, 'En stads befolkning ökade från 12 000 till 15 000 invånare på 10 år')
    nara(1.15 ** 0.125, 1.017624, 1e-6)
    return enkel([li(r'Ekvation med förändringsfaktorn \(x\)', mt(r'40\,000\cdot x^8=46\,000')),
                  li(r'Lös ut \(x^8\)', mt(r'x^8=\frac{46\,000}{40\,000}=1{,}15')),
                  li('Åttonde roten', mt(r'x=1{,}15^{1/8}\approx1{,}0176'), p('Ökningen är cirka 1,8 % per år.'))],
                 'Cirka 1,8 % per år', r'Dela först bort startvärdet. Hur löser du \(x^8=a\)?',
                 'Antalet invånare i en kommun ökade från 40 000 till 46 000 på åtta år, med lika många procent varje år. '
                 'Hur stor var den årliga ökningen i procent?', rättSvar=proc(1.15 ** 0.125), **IRR)


def u_3_622(g):
    har(g, 'Värdet på en tavla fördubblades på 5 år.')
    return enkel([li('Fördubbling ger faktorn 2 på fem år', mt(r'x^5=2')),
                  li('Femte roten', mt(r'x=2^{1/5}\approx1{,}149')),
                  li('Ökningen per år', mt(r'1{,}149-1\approx14{,}9\ \%'))], 'Cirka 14,9 % per år',
                 rättSvar=proc(2 ** 0.2), **IRR)


def u_3_625(g):
    har(g, 'En maskin köptes för 400 000 kr.')
    nara(400000 * 0.85 ** 3, 245650)
    return enkel([li(r'Ekvation med förändringsfaktorn \(x\)', mt(r'400\,000\cdot x^3=245\,650')),
                  li('Tredje roten', al(r'x^3=0{,}614125', r'x=\sqrt[3]{0{,}614125}=0{,}85')),
                  li('Minskningen per år', mt(r'1-0{,}85=0{,}15=15\ \%'))], '15 % per år')


def u_3_626(g):
    har(g, 'Mängden av ett läkemedel i kroppen halveras på 4 timmar.')
    return enkel([li('Halvering ger faktorn 0,5 på fyra timmar', mt(r'x^4=0{,}5')),
                  li('Fjärde roten', mt(r'x=0{,}5^{1/4}\approx0{,}8409')),
                  li('Minskningen per timme', mt(r'1-0{,}8409\approx15{,}9\ \%'))], 'Cirka 15,9 % per timme',
                 rättSvar=-proc(0.5 ** 0.25), **IRR)


def u_3_631(g):
    har(g, 'Ett sparkonto växte från 20 000 kr till 25 000 kr på 4 år')
    return enkel([li(r'Ekvation med förändringsfaktorn \(x\)', mt(r'20\,000\cdot x^4=25\,000')),
                  li('Fjärde roten', al(r'x^4=1{,}25', r'x=1{,}25^{1/4}\approx1{,}0574')),
                  li('Räntesatsen', mt(r'1{,}0574-1\approx5{,}7\ \%'))], 'Cirka 5,7 % per år',
                 rättSvar=proc(1.25 ** 0.25), **IRR)


def u_3_627(g):
    har(g, 'En fond ökade totalt med 33,1 % på tre år')
    return enkel([li('En ökning med 33,1 % ger den totala faktorn 1,331', mt(r'1+0{,}331=1{,}331'),
                     p('Talet 33,1 är procentsatsen, inte faktorn.')),
                  li('Den årliga faktorn multipliceras tre gånger', mt(r'x\cdot x\cdot x=x^3=1{,}331'),
                     p(r'Därför är \(3x\) och \(x+3\) fel: faktorn multipliceras med sig själv, inte med 3, '
                       r'och faktorer adderas inte.')),
                  li('Kontroll', p(r'\(1{,}1^3=1{,}331\), så fonden ökade 10 % per år.'))], r'\(x^3=1{,}331\)',
                 'Vilken faktor motsvarar en ökning med 33,1 %? Hur många gånger används den årliga faktorn?',
                 visaAlternativ=True)


def u_3_537(g):
    har(g, 'Mängden av ett radioaktivt ämne i ett prov har minskat till 30 %')
    q = 0.3 ** 0.05
    nara(q, 0.94158, 1e-5)
    t = math.log(0.5) / math.log(q)
    nara(t, 11.514, 1e-3)
    a = [li(r'Ekvation för förändringsfaktorn \(x\)', mt(r'x^{20}=0{,}30')),
         li('Tjugonde roten', mt(r'x=0{,}30^{1/20}\approx0{,}94158')),
         li('Minskningen per år', mt(r'1-0{,}94158\approx0{,}0584=5{,}84\ \%'))]
    b = [li(r'Hälften kvar: \(0{,}94158^t=0{,}5\)',
            p(r'Nu söks exponenten. Rita \(y=0{,}94158^x\) och \(y=0{,}5\) i GeoGebra och läs av skärningspunkten.'),
            mt(r't\approx11{,}5')),
         li('Rimlighet', p('Efter 20 år är 30 % kvar, alltså mindre än hälften. Halveringen sker därför före 20 år.'))]
    return dict(s=delad([facit(a, 'Cirka 5,84 % per år'), facit(b, 'Cirka 11,5 år')]),
                rättSvar=[(1 - q) * 100, t], tolerans=[1e-9, 1e-9], svarFormat=['numeriskt', 'numeriskt'],
                svarEnhet=['%', None], geogebra=True)


def hart_procent(v):
    """”10 %” får inte brytas mellan talet och procenttecknet (mobilvisning)."""
    if isinstance(v, str):
        return re.sub(r'(?<=\d) %', '\u00a0%', v)
    if isinstance(v, list):
        return [hart_procent(x) for x in v]
    if isinstance(v, dict):
        return {k: hart_procent(x) for k, x in v.items()}
    return v


def med_procent(fn):
    return lambda g: hart_procent(fn(g))


ANDRINGAR = {k: med_procent(fn) for k, fn in andringar(globals()).items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
