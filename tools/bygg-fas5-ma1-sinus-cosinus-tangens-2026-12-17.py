r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `sinus_cosinus_tangens` (Sinus, cosinus och tangens i
rätvinkliga trianglar, 58 uppgifter).

Brister:
- Facit var oftast en mening med en formel, ibland med ”Steg 1:” eller ”Metod: Använd sambanden … på formelbladet”
  (4.122). Nu har alla facit steglistor. Rubriken säger vilka sidor som är kända sett från vinkeln och visar
  sambandet med uppgiftens tal, till exempel ”Linan är hypotenusan och höjden ligger mitt emot 45°:
  \(\sin45^\circ=\frac{h}{10}\)”.
- Mallserier:
  - 4.423–4.427 hade exakt samma text (”Hur lång är sidan x?”) och samma ledtråd. Nu har de olika frågor och
    ledtrådar som pekar på just den figuren.
  - 4.221–4.223 var tre abstrakta ”Du känner till …”-frågor. Nu handlar de om en planka till en lastkaj, en väg
    som stiger och en vajer till en mast. 4.171 är en flaggstång och dess skugga.
  - 4.209–4.216 var åtta likadana triangeluppgifter. 4.210 är en drake, 4.212 en klaffbro, 4.213 en husvägg,
    4.216 en tältlina och 4.225 en linbana.
  - 18 av 58 uppgifter började med ”I en rätvinklig triangel”. Flera har nu andra inledningar.
- Kloner: 4.30 hade samma triangel (\(\sqrt5\) och 2) som felsökningsuppgiften 4.42 och har nu kateterna
  \(2\sqrt{10}\) och 3. 4.162 hade samma \(\sin v=\frac{5}{13}\) som 4.49 och har nu \(\frac{20}{29}\).
- Orealistiska sammanhang: rampen i 4.219 lutade 35,7° och är nu ett tak. Rampen i 4.181 (27°) är en trappa.
- 4.13 b räknade 56,3/tan 42° ≈ 62,6, vilket ger 62,5. Facit räknar nu med oavrundat x och visar skillnaden, och
  del c räknar med två decimaler.
- Svar som text och avrundade facitvärden är nu exakta värden med `tolerans` 1e-9 (4.13 och 4.50 behåller sina
  toleranser, eftersom delkortet ger ett avrundat mellanvärde respektive ett äldre test låser värdet). Vinklarna
  har formatet `numeriskt` med enheten °, i stället för `grader` som underkände korrekt avrundade svar.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-sinus-cosinus-tangens-2026-12-17.py [--skriv]
"""
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'sinus_cosinus_tangens'

SIN = r'\sin v=\frac{\text{motstående katet}}{\text{hypotenusan}}'
COS = r'\cos v=\frac{\text{närliggande katet}}{\text{hypotenusan}}'
TAN = r'\tan v=\frac{\text{motstående katet}}{\text{närliggande katet}}'


def sin(v):
    return math.sin(math.radians(v))


def cos(v):
    return math.cos(math.radians(v))


def tan(v):
    return math.tan(math.radians(v))


def asin(x):
    return math.degrees(math.asin(x))


def acos(x):
    return math.degrees(math.acos(x))


def atan(x):
    return math.degrees(math.atan(x))


def EX(v, enhet=None, **o):
    d = dict(rättSvar=v, tolerans=1e-9, svarFormat='numeriskt', **o)
    if enhet:
        d['svarEnhet'] = enhet
    return d


def GR(v, **o):
    return dict(rättSvar=v, tolerans=1e-9, svarFormat='numeriskt', svarEnhet='°', **o)


def byt(g, gammal, ny):
    assert g['t'].count(gammal) == 1, (g['id'], gammal)
    return g['t'].replace(gammal, ny)


def figur(html):
    m = re.findall(r'<span class="fig[^"]*">.*?</span>', html, flags=re.S)
    lika(len(m), 1)
    return m[0]


def med_t(d, t):
    d['t'] = t
    return d


# ================================================================== välja samband
def u_4_32(g):
    har(g, 'Du söker hypotenusan. Vilket trigonometriskt samband passar direkt?')
    return enkel([li('Kända och sökta sidor: närliggande katet och hypotenusa',
                     p('Vinkeln och kateten intill den är kända, och hypotenusan söks.')),
                  li(r'Cosinus innehåller just dessa sidor: \(' + COS + r'\)',
                     p('Sinus och tangens innehåller båda den motstående kateten, som varken är känd eller söks.'))],
                 'Cosinus', t='Du känner till en spetsig vinkel och kateten intill den i en rätvinklig triangel. Du söker '
                 'hypotenusan. Vilket trigonometriskt samband passar direkt?')


def u_4_171(g):
    har(g, 'Vilket trigonometriskt samband kan du använda för att bestämma \\(v\\) direkt?')
    return enkel([li('Flaggstången och skuggan är kateter',
                     p('Flaggstången (4 m) ligger mitt emot v och skuggan (6 m) ligger intill v. Hypotenusan, solstrålen '
                       'från toppen till skuggans spets, är okänd.')),
                  li(r'Tangens innehåller båda kateterna: \(' + TAN + r'\)', mt(r'\tan v=\frac{4}{6}'))],
                 'Tangens', 'Vilka sidor känner du? Är någon av dem hypotenusan?',
                 r'En 4 m hög flaggstång kastar en 6 m lång skugga på plan mark. Vinkeln \(v\) är vinkeln mellan marken och '
                 r'solstrålarna. Vilket trigonometriskt samband ger \(v\) direkt?')


def u_4_221(g):
    har(g, 'Du känner till hypotenusan och den motstående kateten till vinkeln v.')
    return enkel([li('Plankan är hypotenusan och höjden ligger mitt emot vinkeln vid marken',
                     p('Kända sidor: hypotenusan 4,0 m och den motstående kateten 1,2 m.')),
                  li(r'Sinus innehåller båda: \(' + SIN + r'\)', mt(r'\sin v=\frac{1{,}2}{4{,}0}'))],
                 'Sinus', 'Vilken sida i triangeln är plankan? Var ligger höjden sett från vinkeln vid marken?',
                 'En 4,0 m lång planka ligger som ramp upp till en lastkaj som är 1,2 m hög. Vilket trigonometriskt samband '
                 'ger direkt vinkeln mellan plankan och marken?')


def u_4_222(g):
    har(g, 'Du känner till de två kateterna och vill bestämma en spetsig vinkel.')
    return enkel([li('Höjdökningen och den vågräta sträckan är kateter', p('Hypotenusan, vägen själv, är inte känd.')),
                  li(r'Tangens innehåller båda kateterna: \(' + TAN + r'\)', mt(r'\tan v=\frac{6}{100}'))],
                 'Tangens', 'Den vågräta sträckan och höjdökningen möts i en rät vinkel. Vad är de då?',
                 'En väg stiger 6 m på en vågrät sträcka av 100 m. Vilket trigonometriskt samband ger direkt vägens '
                 'lutningsvinkel?')


def u_4_223(g):
    har(g, 'Du känner till hypotenusan och den närliggande kateten till vinkeln v.')
    return enkel([li('Vajern är hypotenusan och avståndet på marken ligger intill vinkeln',
                     p('Kända sidor: hypotenusan 8,0 m och den närliggande kateten 3,0 m.')),
                  li(r'Cosinus innehåller båda: \(' + COS + r'\)', mt(r'\cos v=\frac{3{,}0}{8{,}0}'))],
                 'Cosinus', 'Ligger avståndet på marken mitt emot vinkeln eller intill den?',
                 'En 8,0 m lång vajer går från toppen av en mast ner till marken. Vajern är fäst 3,0 m från mastens fot. '
                 'Vilket trigonometriskt samband ger direkt vinkeln mellan vajern och marken?')


def u_4_228(g):
    har(g, 'Vilket trigonometriskt samband kan du använda för att räkna ut hur högt stegen når?')
    return enkel([li('Stegen är hypotenusan och höjden ligger mitt emot vinkeln vid marken',
                     p('Känd: hypotenusan. Sökt: den motstående kateten.')),
                  li(r'Sinus: \(\sin v=\frac{\text{höjden}}{\text{stegens längd}}\)',
                     mt(r'\text{höjden}=\text{stegens längd}\cdot\sin v'))],
                 'Sinus')


def u_4_229(g):
    har(g, 'Vilket trigonometriskt samband ger tornets höjd?')
    return enkel([li('Höjden ligger mitt emot vinkeln och avståndet på marken intill',
                     p('Känd: den närliggande kateten. Sökt: den motstående kateten.')),
                  li(r'Tangens: \(\tan v=\frac{\text{höjden}}{\text{avståndet}}\)', mt(r'\text{höjden}=\text{avståndet}\cdot\tan v'))],
                 'Tangens')


def u_4_405(g):
    har(g, 'Vilket samband bör hon använda? Motivera ditt svar.')
    return enkel([li('Kända sidor: hypotenusan och kateten mitt emot vinkeln',
                     p('Valet styrs av båda de kända sidorna, inte bara av den ena.')),
                  li(r'Sinus innehåller båda: \(' + SIN + r'\)',
                     p('Tangens innehåller den närliggande kateten, som Mira inte känner. Därför fungerar inte tangens.'))],
                 'Mira bör använda sinus, eftersom sinus innehåller både den motstående kateten och hypotenusan.')


def u_4_410(g):
    har(g, 'Vilket trigonometriskt samband ger längden på den andra kateten direkt?')
    return enkel([li('Kända och sökta sidor: två kateter',
                     p('Den motstående kateten är känd, och kateten intill vinkeln söks.')),
                  li(r'Tangens: \(' + TAN + r'\)', al(r'\text{närliggande katet}', r'=\frac{\text{motstående katet}}{\tan v}'))],
                 'Tangens')


def u_4_411(g):
    har(g, 'Vilket trigonometriskt samband ger längden på kateten mitt emot vinkeln direkt?')
    return enkel([li('Kända och sökta sidor: hypotenusan och den motstående kateten',
                     p('Hypotenusan är känd, och kateten mitt emot vinkeln söks.')),
                  li(r'Sinus: \(' + SIN + r'\)', al(r'\text{motstående katet}', r'=\text{hypotenusan}\cdot\sin v'))],
                 'Sinus')


def u_4_224(g):
    har(g, 'Skriv ett uttryck för den motstående kateten \\(x\\).')
    return enkel([li(r'Sinus: \(' + SIN + r'\)', mt(r'\sin v=\frac{x}{h}')),
                  li(r'Multiplicera båda leden med \(h\)', mt(r'x=h\sin v'))],
                 r'\(x=h\sin v\)', t=r'En rätvinklig triangel har hypotenusan \(h\) och en spetsig vinkel \(v\). Skriv ett uttryck '
                 r'för kateten \(x\) mitt emot \(v\).')


def u_4_226(g):
    har(g, 'Vilket av påståendena stämmer alltid?')
    return enkel([li(r'Cosinus: \(' + COS + r'\)', mt(r'\frac{\text{närliggande katet}}{\text{hypotenusan}}=0{,}80')),
                  li('Tolka kvoten', p('Den närliggande kateten är 0,80 gånger hypotenusan, alltså 80 % av den. Det gäller i '
                                       'alla rätvinkliga trianglar med samma vinkel v.'))],
                 'Närliggande katet är 80 % av hypotenusan.')


def u_4_227(g):
    har(g, 'Hur ska Alex räkna för att få rätt vinkel?')
    return enkel([li('Båda kända sidorna är kateter',
                     p('9 cm ligger mitt emot v och 12 cm intill v. Ingen av dem är hypotenusan, så sinus passar inte.')),
                  li(r'Tangens: \(' + TAN + r'\)', al(r'\tan v=\frac{9}{12}', r'v=\tan^{-1}\frac{9}{12}\approx36{,}9^\circ'))],
                 r'Alex ska räkna \(v=\tan^{-1}\frac{9}{12}\approx36{,}9^\circ\).')


# ================================================================== beräkna sidor
def u_4_02(g):
    har(g, 'Hur långt från väggen står stegens fot?')
    return enkel([li(r'Stegen är hypotenusan och avståndet till väggen ligger intill 41°: \(\cos41^\circ=\frac{x}{11}\)',
                     mt(r'x=11\cos41^\circ\approx8{,}3'))],
                 'Cirka 8,3 m', **EX(11 * cos(41), 'm'))


def u_4_14(g):
    har(g, 'Hur lång är kateten mitt emot vinkeln 40°?')
    return enkel([li(r'Kateten mitt emot 40° och hypotenusan 10 cm: \(\sin40^\circ=\frac{x}{10}\)', mt(r'x=10\sin40^\circ\approx6{,}43'))],
                 'Cirka 6,43 cm', **EX(10 * sin(40), 'cm'))


def u_4_48(g):
    har(g, 'Hur lång är kateten mitt emot vinkeln 35°?')
    t = byt(g, 'I en rätvinklig triangel är hypotenusan 3,0 och en vinkel är 35°.',
            'Figuren visar en rätvinklig triangel med hypotenusan 3,0 och en vinkel på 35°.')
    return med_t(enkel([li(r'Kateten mitt emot 35° och hypotenusan 3,0: \(\sin35^\circ=\frac{a}{3{,}0}\)',
                           mt(r'a=3{,}0\sin35^\circ\approx1{,}72'))],
                       'Cirka 1,72', **EX(3 * sin(35))), t)


def u_4_50(g):
    har(g, 'Hur stor är höjdskillnaden mellan linans ändar?')
    # Ett äldre test (felrapporter-2026-11-01) låser tolerans 0,05 och svaret 4,8.
    return enkel([li(r'Linan är hypotenusan och höjdskillnaden ligger mitt emot 32°: \(\sin32^\circ=\frac{h}{9{,}0}\)',
                     mt(r'h=9{,}0\sin32^\circ\approx4{,}8'))],
                 'Cirka 4,8 m')


def u_4_177(g):
    har(g, 'Hur stor är höjdskillnaden?')
    t = byt(g, 'En ramp lutar 18° mot marken.', 'En skateramp lutar 18° mot marken.')
    return med_t(enkel([li(r'Höjden ligger mitt emot 18° och den vågräta sträckan intill: \(\tan18^\circ=\frac{h}{7{,}5}\)',
                           mt(r'h=7{,}5\tan18^\circ\approx2{,}4'))],
                       'Cirka 2,4 m', **EX(7.5 * tan(18), 'm')), t)


def u_4_209(g):
    har(g, 'Hur lång är kateten mitt emot den vinkeln?')
    return enkel([li(r'Kateten mitt emot 30° och hypotenusan 12 cm: \(\sin30^\circ=\frac{x}{12}\)', mt(r'x=12\sin30^\circ=12\cdot0{,}5=6'))],
                 '6 cm', 'Vilken sida är hypotenusan? Var ligger den sökta kateten sett från 30°?', **EX(6, 'cm'))


def u_4_210(g):
    har(g, 'Hur lång är kateten mitt emot vinkeln 45°?')
    return enkel([li(r'Linan är hypotenusan och höjden ligger mitt emot 45°: \(\sin45^\circ=\frac{h}{10}\)', mt(r'h=10\sin45^\circ\approx7{,}1'))],
                 'Cirka 7,1 m', 'Rita en rätvinklig triangel med linan som hypotenusa. Var ligger höjden sett från vinkeln vid handen?',
                 'En drake flyger i en 10 m lång lina som bildar vinkeln 45° med det vågräta. Hur högt över handen är draken?',
                 **EX(10 * sin(45), 'm'))


def u_4_211(g):
    har(g, 'Hur lång är kateten intill vinkeln 60°?')
    return enkel([li(r'Kateten intill 60° och hypotenusan 14 cm: \(\cos60^\circ=\frac{x}{14}\)', mt(r'x=14\cos60^\circ=14\cdot0{,}5=7'))],
                 '7 cm', 'Ligger den sökta kateten mitt emot 60° eller intill? Vilket samband har den kateten och hypotenusan?',
                 **EX(7, 'cm'))


def u_4_212(g):
    har(g, 'Hur lång är kateten intill den vinkeln?')
    return enkel([li(r'Bron är hypotenusan och det vågräta avståndet ligger intill 35°: \(\cos35^\circ=\frac{x}{18}\)',
                     mt(r'x=18\cos35^\circ\approx14{,}7'))],
                 'Cirka 14,7 m', 'Rita bron som hypotenusa i en rätvinklig triangel. Var ligger det vågräta avståndet?',
                 'En klaffbro är 18 m lång. När den fälls upp bildar den vinkeln 35° med vägbanan. Hur långt ut från fästet når '
                 'brons spets, mätt vågrätt?', **EX(18 * cos(35), 'm'))


def u_4_213(g):
    har(g, 'Hur lång är den andra kateten?')
    return enkel([li(r'Avståndet till väggen ligger intill 40° och höjden mitt emot: \(\tan40^\circ=\frac{h}{9}\)', mt(r'h=9\tan40^\circ\approx7{,}6'))],
                 'Cirka 7,6 m', 'Höjden och avståndet till väggen är kateter. Vilket samband har bara kateter?',
                 'Du står 9 m från en husvägg. Från dina ögon ser du takfoten under vinkeln 40° mot det vågräta. Hur högt över '
                 'dina ögon ligger takfoten?', **EX(9 * tan(40), 'm'))


def u_4_214(g):
    har(g, 'Hur lång är den motstående kateten?')
    return enkel([li(r'Båda kateterna ingår: \(\tan25^\circ=\frac{x}{16}\)', mt(r'x=16\tan25^\circ\approx7{,}5'))],
                 'Cirka 7,5 cm', 'Den kända och den sökta sidan är båda kateter.',
                 r'Vinkeln \(v\) i en rätvinklig triangel är 25°, och kateten intill \(v\) är 16 cm. Hur lång är kateten mitt emot \(v\)?',
                 **EX(16 * tan(25), 'cm'))


def u_4_215(g):
    har(g, 'Hur lång är hypotenusan?')
    return enkel([li(r'Kateten mitt emot 52° är känd och hypotenusan söks: \(\sin52^\circ=\frac{7}{x}\)',
                     al(r'x\sin52^\circ=7', r'x=\frac{7}{\sin52^\circ}\approx8{,}9'))],
                 'Cirka 8,9 cm', 'Hypotenusan hamnar i nämnaren. Multiplicera båda leden med x innan du löser ut den.',
                 **EX(7 / sin(52), 'cm'))


def u_4_216(g):
    har(g, 'Hur lång är hypotenusan?')
    return enkel([li(r'Linan är hypotenusan och avståndet på marken ligger intill 38°: \(\cos38^\circ=\frac{11}{x}\)',
                     al(r'x\cos38^\circ=11', r'x=\frac{11}{\cos38^\circ}\approx14{,}0'))],
                 'Cirka 14,0 dm', 'Linan är den längsta sidan. Ligger avståndet på marken mitt emot 38° eller intill?',
                 'Ett tält hålls uppe av en stödlina. Linan är fäst i marken 11 dm från tältstången och bildar vinkeln 38° med '
                 'marken. Hur lång är linan?', **EX(11 / cos(38), 'dm'))


def u_4_225(g):
    har(g, 'Beräkna hypotenusans längd.')
    return enkel([li(r'Banan är hypotenusan och höjdökningen ligger mitt emot 20°: \(\sin20^\circ=\frac{50}{x}\)',
                     al(r'x\sin20^\circ=50', r'x=\frac{50}{\sin20^\circ}\approx146{,}2'))],
                 'Cirka 146 m', 'Rita banan som hypotenusa. Var ligger höjdökningen sett från vinkeln 20°?',
                 'En linbana lutar 20° mot det vågräta. Under färden stiger korgen 50 m. Hur lång sträcka åker korgen?',
                 kgInstruktion=None, **EX(50 / sin(20), 'm'))


def u_4_422(g):
    har(g, 'Bestäm sidan x i triangeln.')
    return enkel([li(r'Sett från 30° är x motstående katet och 10 cm hypotenusan: \(\sin30^\circ=\frac{x}{10}\)',
                     mt(r'x=10\sin30^\circ=10\cdot0{,}5=5'))],
                 '5 cm', 'Ligger x mitt emot 30° eller intill? Vilken sida är hypotenusan?', **EX(5, 'cm'))


def u_4_423(g):
    har(g, 'Hur lång är sidan x?')
    return enkel([li(r'Sett från 40° ligger x intill vinkeln och 12 cm är hypotenusan: \(\cos40^\circ=\frac{x}{12}\)',
                     mt(r'x=12\cos40^\circ\approx9{,}2'))],
                 'Cirka 9,2 cm', 'Den längsta sidan, mitt emot den räta vinkeln, är hypotenusan. Var ligger x sett från 40°?',
                 **EX(12 * cos(40), 'cm'))


def u_4_424(g):
    t = byt(g, 'Hur lång är sidan x?', 'Beräkna kateten x.')
    return med_t(enkel([li(r'Sett från 35° ligger x mitt emot och 8 cm intill: \(\tan35^\circ=\frac{x}{8}\)',
                           mt(r'x=8\tan35^\circ\approx5{,}6'))],
                       'Cirka 5,6 cm', 'Ingen av de två sidorna är hypotenusan. Vilket samband har bara kateter?',
                       **EX(8 * tan(35), 'cm')), t)


def u_4_425(g):
    t = byt(g, 'Hur lång är sidan x?', 'Bestäm x.')
    return med_t(enkel([li(r'Sett från 25° ligger 7 cm mitt emot och x är hypotenusan: \(\sin25^\circ=\frac{7}{x}\)',
                           al(r'x\sin25^\circ=7', r'x=\frac{7}{\sin25^\circ}\approx16{,}6'))],
                       'Cirka 16,6 cm', 'x hamnar i nämnaren när du ställer upp sambandet. Lös ut x i två steg.',
                       **EX(7 / sin(25), 'cm')), t)


def u_4_426(g):
    t = byt(g, 'Hur lång är sidan x?', 'Vilken längd har sidan x?')
    return med_t(enkel([li(r'Sett från 50° ligger 9 cm intill och x är hypotenusan: \(\cos50^\circ=\frac{9}{x}\)',
                           al(r'x\cos50^\circ=9', r'x=\frac{9}{\cos50^\circ}\approx14{,}0'))],
                       'Cirka 14,0 cm', 'Sidan 9 cm ligger intill 50°. Vilket samband innehåller den och hypotenusan?',
                       **EX(9 / cos(50), 'cm')), t)


def u_4_427(g):
    t = byt(g, 'Hur lång är sidan x?', 'Beräkna längden av x.')
    return med_t(enkel([li(r'Sett från 20° ligger 4 cm mitt emot och x intill: \(\tan20^\circ=\frac{4}{x}\)',
                           al(r'x\tan20^\circ=4', r'x=\frac{4}{\tan20^\circ}\approx11{,}0'))],
                       'Cirka 11,0 cm', 'Den kända kateten ligger mitt emot 20°. Ställ upp tangens och lös ut x.',
                       **EX(4 / tan(20), 'cm')), t)


# ================================================================== beräkna vinklar
def u_4_181(g):
    har(g, 'Vilken vinkel bildar rampen med marken?')
    return enkel([li(r'Höjden och den vågräta sträckan är kateter: \(\tan v=\frac{4{,}1}{8{,}0}\)',
                     mt(r'v=\tan^{-1}\frac{4{,}1}{8{,}0}\approx27{,}1^\circ'))],
                 'Cirka 27,1°', t='En trappa stiger 4,1 m på en vågrät sträcka av 8,0 m. Hur stor vinkel bildar trappan med golvet?',
                 **GR(atan(4.1 / 8)))


def u_4_217(g):
    har(g, 'Hur stor är vinkeln \\(v\\)?')
    return enkel([li(r'Båda kateterna är kända: \(\tan v=\frac{8}{12}\)', mt(r'v=\tan^{-1}\frac{8}{12}\approx33{,}7^\circ'))],
                 'Cirka 33,7°', **GR(atan(8 / 12)))


def u_4_218(g):
    har(g, 'Den andra kateten är 9 cm lång. Hur stor är \\(v\\)?')
    return enkel([li(r'Kateten mitt emot v är 15 och kateten intill är 9: \(\tan v=\frac{15}{9}\)',
                     mt(r'v=\tan^{-1}\frac{15}{9}\approx59{,}0^\circ'))],
                 'Cirka 59,0°', r'Vilken katet ligger mitt emot \(v\)? Sätt den i täljaren.',
                 r'En rätvinklig triangel har kateterna 15 cm och 9 cm. Vinkeln \(v\) ligger mitt emot kateten 15 cm. Hur stor är \(v\)?',
                 **GR(atan(15 / 9)))


def u_4_219(g):
    har(g, 'Vilken vinkel bildar rampen med marken?')
    return enkel([li(r'Takets längd är hypotenusan och höjdskillnaden ligger mitt emot vinkeln: \(\sin v=\frac{7}{12}\)',
                     mt(r'v=\sin^{-1}\frac{7}{12}\approx35{,}7^\circ'))],
                 'Cirka 35,7°', 'Rita en rätvinklig triangel. Vilken sida är hypotenusan?',
                 'Ett tak sluttar från nocken ner till takfoten. Sträckan längs taket är 12 m, och nocken ligger 7 m högre än '
                 'takfoten. Hur stor vinkel bildar taket med det vågräta?', **GR(asin(7 / 12)))


def u_4_220(g):
    har(g, 'Vilken vinkel bildar vajern med marken?')
    return enkel([li(r'Vajern är hypotenusan och 11 m ligger intill vinkeln: \(\cos v=\frac{11}{14}\)',
                     mt(r'v=\cos^{-1}\frac{11}{14}\approx38{,}2^\circ'))],
                 'Cirka 38,2°', **GR(acos(11 / 14)))


def u_4_44(g):
    har(g, 'Den ena kateten är 40 % kortare än hypotenusan.')
    v = acos(0.6)
    return enkel([li('Kateten är 40 % kortare, alltså 60 % av hypotenusan', mt(r'18\cdot0{,}60=10{,}8')),
                  li(r'Kateten och hypotenusan: \(' + COS + r'\)', p('Kalla vinkeln intill kateten 10,8 cm för v.'),
                     al(r'\cos v=\frac{10{,}8}{18}=0{,}60', r'v=\cos^{-1}0{,}60\approx53{,}1^\circ')),
                  li('De spetsiga vinklarna är tillsammans 90°', mt(r'90^\circ-53{,}1^\circ=36{,}9^\circ'))],
                 'Cirka 53,1° och 36,9°', rättSvar=[v, 90 - v], tolerans=[1e-9, 1e-9],
                 svarFormat=['numeriskt', 'numeriskt'], svarEnhet=['°', '°'])


# ================================================================== exakta värden och samband
def u_4_30(g):
    har(g, 'Kateterna i en rätvinklig triangel är \\(\\sqrt5\\) och 2.')
    return enkel([li('Den minsta vinkeln ligger mitt emot den kortaste sidan',
                     p(r'\(2\sqrt{10}=\sqrt{40}\), som är större än \(\sqrt9=3\). Den kortaste kateten är alltså 3.')),
                  li(r'Hypotenusan med Pythagoras sats: \(c^2=a^2+b^2\)', al(r'c=\sqrt{(2\sqrt{10})^2+3^2}', r'=\sqrt{40+9}=7')),
                  li(r'Sinus: \(' + SIN + r'\)', mt(r'\sin v=\frac{3}{7}'))],
                 r'\(\sin v=\frac{3}{7}\)',
                 'Vilken katet är kortast? Den minsta vinkeln ligger mitt emot den. Bestäm sedan hypotenusan med Pythagoras sats.',
                 r'Kateterna i en rätvinklig triangel är \(2\sqrt{10}\) och 3. Låt \(v\) vara triangelns minsta vinkel. Bestäm '
                 r'\(\sin v\) exakt.', rättSvar='3/7')


def u_4_41(g):
    har(g, 'Skriv ett exakt uttryck för \\(\\tan v\\).')
    return enkel([li(r'Tangens använder de två kateterna: \(' + TAN + r'\)',
                     p('Sidan 5 ligger mitt emot v och sidan 12 ligger intill v.'), mt(r'\tan v=\frac{5}{12}'))],
                 r'\(\tan v=\frac{5}{12}\)')


def u_4_42(g):
    har(g, 'Vad är fel i Noors beräkning?')
    return enkel([li('Den minsta vinkeln ligger mitt emot den kortaste sidan',
                     p(r'\(\sqrt5\gt\sqrt4=2\), så den kortaste kateten är 2.')),
                  li(r'Hypotenusan: \(c^2=a^2+b^2\)', mt(r'c=\sqrt{2^2+(\sqrt5)^2}=\sqrt{4+5}=3')),
                  li(r'Rätt kvot: \(\sin v=\frac{2}{3}\)',
                     p(r'Noor har tagit den längre kateten \(\sqrt5\) som motstående katet. Det ger sinus för den andra '
                       r'spetsiga vinkeln, inte för den minsta.'))],
                 r'Noor har valt den längre kateten som motstående. Den minsta vinkeln ligger mitt emot sidan 2, så '
                 r'\(\sin v=\frac23\).')


def u_4_43(g):
    har(g, 'I en rätvinklig triangel är hypotenusan 25 cm.')
    return enkel([li(r'Sinus: \(' + SIN + r'\)', mt(r'\sin v=\frac{7}{25}=0{,}28'))],
                 '0,28', t=r'En rätvinklig triangel har hypotenusan 25 cm. Kateten mitt emot vinkeln \(v\) är 7 cm. Vad är \(\sin v\)?',
                 **EX(0.28))


def u_4_45(g):
    har(g, 'Bestäm \\(\\sin v\\), \\(\\cos v\\) och \\(\\tan v\\) exakt.')
    # Figuren i det gamla facit hade en lös <strong>Steg 1:</strong> inuti SVG-koden.
    FIG = figur(g['s'])
    lika(FIG.count('<strong>Steg 1:</strong> '), 1)
    FIG = FIG.replace('<strong>Steg 1:</strong> ', '')
    return enkel([li(r'Hypotenusan med Pythagoras sats: \(c^2=a^2+b^2\)', FIG, mt(r'c=\sqrt{6^2+8^2}=\sqrt{100}=10')),
                  li('Sidorna sett från v', p('Sidan 6 ligger mitt emot v, sidan 8 ligger intill v och sidan 10 är hypotenusan.')),
                  li('Sätt in i definitionerna av sinus, cosinus och tangens',
                     al(r'\sin v=\frac{6}{10}=\frac35', r'\cos v=\frac{8}{10}=\frac45', r'\tan v=\frac{6}{8}=\frac34'))],
                 r'\(\sin v=\frac35\), \(\cos v=\frac45\) och \(\tan v=\frac34\)')


def u_4_46(g):
    har(g, 'Bestäm sidornas längder exakt.')
    return enkel([li(r'Tangens är kvoten mellan kateterna: \(\tan v=\frac34\)',
                     p(r'Kateterna kan skrivas \(3k\) och \(4k\) för något positivt tal \(k\).')),
                  li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', al(r'\frac{3k\cdot4k}{2}=96', r'6k^2=96', r'k^2=16,\quad k=4')),
                  li('Kateterna och hypotenusan', al(r'3k=12,\quad 4k=16', r'c=\sqrt{12^2+16^2}=\sqrt{400}=20'))],
                 'Sidorna är 12 cm, 16 cm och 20 cm.')


def u_4_47(g):
    har(g, 'Vilket av följande uttryck har samma värde som \\(\\sin 25^\\circ\\)?')
    return enkel([li(r'Komplementvinklar: \(\sin v=\cos(90^\circ-v)\)',
                     p('I en rätvinklig triangel med vinkeln 25° är den andra spetsiga vinkeln 65°. Sidan mitt emot 25° '
                       'ligger intill 65°.'), mt(r'\sin25^\circ=\cos(90^\circ-25^\circ)=\cos65^\circ'))],
                 r'\(\cos65^\circ\)')


def u_4_49(g):
    har(g, 'Bestäm \\(\\tan v\\) exakt om \\(\\sin v=\\frac{5}{13}\\)')
    return enkel([li(r'Tolka \(\sin v=\frac{5}{13}\) som sidor i en triangel',
                     p('Rita en rätvinklig triangel där kateten mitt emot v är 5 och hypotenusan är 13.')),
                  li(r'Den andra kateten med Pythagoras sats: \(b^2=c^2-a^2\)', al(r'b=\sqrt{13^2-5^2}', r'=\sqrt{169-25}=\sqrt{144}=12')),
                  li(r'Tangens: \(' + TAN + r'\)', mt(r'\tan v=\frac{5}{12}'))],
                 r'\(\tan v=\frac{5}{12}\)')


def u_4_121(g):
    har(g, 'Bestäm \\(\\cos60^\\circ\\) exakt med hjälp av den rätvinkliga triangel som bildas.')
    return enkel([li('Höjden delar den liksidiga triangeln i två lika rätvinkliga trianglar',
                     p('Alla vinklar i en liksidig triangel är 60°. Höjden delar basen 6 i två delar på 3.')),
                  li(r'Cosinus för 60°: \(\cos60^\circ=\frac{\text{närliggande katet}}{\text{hypotenusan}}\)',
                     mt(r'\cos60^\circ=\frac{3}{6}=\frac12'))],
                 r'\(\cos60^\circ=\frac12\)')


def u_4_161(g):
    har(g, 'Det gäller att \\(\\sin v=2\\cos v\\).')
    return enkel([li(r'Kvoten \(\frac{\sin v}{\cos v}\) är kvoten mellan kateterna',
                     al(r'\frac{\sin v}{\cos v}=\frac{a/c}{b/c}=\frac{a}{b}=\tan v', r'\tan v=2')),
                  li('Välj kateterna 2 och 1 och bestäm hypotenusan', mt(r'c=\sqrt{2^2+1^2}=\sqrt5')),
                  li(r'Sinus: \(' + SIN + r'\)', mt(r'\sin v=\frac{2}{\sqrt5}=\frac{2\sqrt5}{5}'))],
                 r'\(\sin v=\frac{2}{\sqrt5}=\frac{2\sqrt5}{5}\)')


def u_4_162(g):
    har(g, 'Bestäm \\(\\cos v-\\sin v\\) exakt.')
    lika(29 ** 2 - 20 ** 2, 21 ** 2)
    return enkel([li('Tolka sinus som sidor', p('Kateten mitt emot v är 20 och hypotenusan är 29.')),
                  li(r'Den andra kateten: \(b^2=c^2-a^2\)', al(r'b=\sqrt{29^2-20^2}', r'=\sqrt{841-400}=\sqrt{441}=21')),
                  li(r'Cosinus: \(\cos v=\frac{\text{närliggande katet}}{\text{hypotenusan}}=\frac{21}{29}\)',
                     mt(r'\cos v-\sin v=\frac{21}{29}-\frac{20}{29}=\frac{1}{29}'))],
                 r'\(\cos v-\sin v=\frac{1}{29}\)',
                 'Rita en rätvinklig triangel med kateten 20 mitt emot v och hypotenusan 29. Hur lång är den andra kateten?',
                 r'Vinkeln \(v\) är spetsig och \(\sin v=\frac{20}{29}\). Bestäm \(\cos v-\sin v\) exakt.', rättSvar='1/29')


def u_4_160(g):
    har(g, 'Ange triangelns area \\(A(v)\\) som funktion av \\(v\\).')
    return enkel([li(r'Den motstående kateten med tangens: \(\tan v=\frac{\text{motstående katet}}{5}\)',
                     mt(r'\text{motstående katet}=5\tan v')),
                  li(r'a) Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'A(v)=\frac{5\cdot5\tan v}{2}=12{,}5\tan v')),
                  li('b) v är en spetsig vinkel i en rätvinklig triangel', mt(r'0^\circ\lt v\lt 90^\circ')),
                  li('c) Hur arean ändras',
                     p(r'När v närmar sig 0° går \(\tan v\) mot 0. Triangeln blir platt och arean går mot 0. När v närmar sig '
                       r'90° växer \(\tan v\) utan gräns, så den motstående kateten och arean blir hur stora som helst.'))],
                 r'a) \(A(v)=12{,}5\tan v\) b) \(0^\circ\lt v\lt90^\circ\) c) Arean går mot 0 när v går mot 0° och växer '
                 r'utan gräns när v går mot 90°.')


def u_4_179(g):
    har(g, 'Bestäm ett uttryck för skillnaden mellan trianglarnas omkretsar.')
    return enkel([li(r'Basen och hypotenusan uttryckta med höjden \(h\) och vinkeln \(v\)',
                     al(r'\tan v=\frac{h}{b}\ \Rightarrow\ b=\frac{h}{\tan v}', r'\sin v=\frac{h}{c}\ \Rightarrow\ c=\frac{h}{\sin v}')),
                  li('Omkretsen som funktion av vinkeln', mt(r'O(v)=h+\frac{h}{\tan v}+\frac{h}{\sin v}')),
                  li(r'Skillnaden \(O(A)-O(B)\): höjden \(h\) tar ut varandra',
                     al(r'O(A)-O(B)=\frac{h}{\tan A}+\frac{h}{\sin A}', r'-\frac{h}{\tan B}-\frac{h}{\sin B}')),
                  li('Bryt ut h', al(r'h\left(\frac{1}{\tan A}-\frac{1}{\tan B}\right.', r'\left.+\frac{1}{\sin A}-\frac{1}{\sin B}\right)')),
                  li('Skillnaden är positiv', p('Den mindre vinkeln A ger både längre bas och längre hypotenusa.'))],
                 r'\(O(A)-O(B)=h\left(\frac{1}{\tan A}-\frac{1}{\tan B}+\frac{1}{\sin A}-\frac{1}{\sin B}\right)\)')


def u_4_184(g):
    har(g, 'Visa att \\(\\tan v=\\frac{a}{\\sqrt{b^2-a^2}}\\).')
    return enkel([li(r'Tolka \(\sin v=\frac ab\) som sidor',
                     p(r'Rita en rätvinklig triangel där kateten mitt emot v är \(a\) och hypotenusan är \(b\). Det går '
                       r'eftersom \(0\lt a\lt b\).')),
                  li(r'Den närliggande kateten med Pythagoras sats: \(a^2+x^2=b^2\)', mt(r'x=\sqrt{b^2-a^2}'),
                     p(r'Roten finns och är positiv eftersom \(b^2-a^2\gt0\).')),
                  li(r'Tangens: \(' + TAN + r'\)', mt(r'\tan v=\frac{a}{\sqrt{b^2-a^2}}'))],
                 'Sambandet är visat.')


# ================================================================== uppgifter med deluppgifter
def u_4_13(g):
    har(g, 'Två rätvinkliga trianglar har samma höjd.')
    x = 120 * sin(28)
    y = x / tan(42)
    b = 120 * cos(28)
    c = x / sin(42)
    diff = (120 + x + b) - (x + y + c)
    nara(x, 56.34, 0.005)
    nara(y, 62.57, 0.005)
    nara(b, 105.95, 0.005)
    nara(c, 84.19, 0.005)
    nara(diff, 79.19, 0.005)
    nara(56.3 / tan(42), 62.53, 0.005)
    a_ = [li(r'Höjden ligger mitt emot 28° och 120 cm är hypotenusan: \(\sin28^\circ=\frac{x}{120}\)', mt(r'x=120\sin28^\circ\approx56{,}3'))]
    b_ = [li(r'I den lilla triangeln ligger höjden mitt emot 42° och basen intill: \(\tan42^\circ=\frac{x}{y}\)',
             al(r'y=\frac{x}{\tan42^\circ}', r'=\frac{120\sin28^\circ}{\tan42^\circ}\approx62{,}6')),
          li('Med det avrundade värdet', p(r'Räknar du med \(x=56{,}3\) blir \(y\approx62{,}5\). Spara gärna oavrundade värden i räknaren.'))]
    c_ = [li(r'Stora triangelns bas: \(\cos28^\circ=\frac{b}{120}\)', mt(r'b=120\cos28^\circ\approx105{,}95')),
          li(r'Lilla triangelns hypotenusa: \(\sin42^\circ=\frac{x}{c}\)', mt(r'c=\frac{x}{\sin42^\circ}\approx84{,}19')),
          li('Omkretsarna med två decimaler, så att avrundningen inte påverkar svaret',
             al(r'O_\text{stor}\approx120+56{,}34+105{,}95', r'=282{,}29', r'O_\text{liten}\approx56{,}34+62{,}57+84{,}19', r'=203{,}10')),
          li('Skillnaden', mt(r'282{,}29-203{,}10\approx79{,}2'))]
    return flerdel([('', a_, 'Cirka 56,3 cm', 'Höjden är gemensam för trianglarna. I vilken triangel känner du hypotenusan?', ''),
                    ('', b_, 'Cirka 62,6 cm', 'Höjden x och basen y är kateter i den lilla triangeln. Vilket samband innehåller båda?', ''),
                    ('', c_, 'Cirka 79,2 cm', 'Bestäm de sidor som saknas: den stora triangelns bas och den lilla triangelns hypotenusa.', '')],
                   rättSvar=[x, y, diff])


def u_4_38(g):
    har(g, 'Rita en rätvinklig triangel som stämmer med detta och sätt ut måtten på kateterna.')
    a = [li(r'Tangens är kvoten mellan kateterna: \(\tan v=\frac{\text{motstående katet}}{\text{närliggande katet}}=\frac{8}{15}\)',
            p('Rita en rätvinklig triangel där kateten mitt emot v är 8 och kateten intill v är 15. Alla trianglar med samma '
              'förhållande fungerar, till exempel 16 och 30.'))]
    b = [li(r'Pythagoras sats: \(c^2=a^2+b^2\)', al(r'c^2=8^2+15^2=64+225=289', r'c=\sqrt{289}=17'))]
    c = [li('Triangeln med kateterna 8 och 15', p(r'Hypotenusan är \(\sqrt{8^2+15^2}=17\).')),
         li(r'Sinus: \(' + SIN + r'\)', mt(r'\sin v=\frac{8}{17}')),
         li(r'Cosinus: \(' + COS + r'\)', mt(r'\cos v=\frac{15}{17}')),
         li('Storleken spelar ingen roll', p('Alla rätvinkliga trianglar med samma vinkel v är likformiga, så kvoterna blir desamma.'))]
    return flerdel([('', a, r'En rätvinklig triangel med kateten 8 mitt emot \(v\) och kateten 15 intill \(v\).',
                     'Tangens är en kvot mellan två kateter. Vilken katet ska stå i täljaren?', ''),
                    ('', b, '17', 'Kateterna är 8 och 15. Vilken sats ger hypotenusan?', ''),
                    ('', c, r'\(\sin v=\frac{8}{17}\) och \(\cos v=\frac{15}{17}\)',
                     r'Rita triangeln med kateterna 8 och 15. Sinus och cosinus är kvoter med hypotenusan i nämnaren.', '')])


def u_4_122(g):
    har(g, 'Använd triangeln i figuren och ange följande värden som exakta bråk.')
    a = [li(r'Tangens: \(' + TAN + r'\)', p('Sett från v ligger sidan 6,0 cm mitt emot och sidan 8,0 cm intill.'),
            mt(r'\tan v=\frac{6{,}0}{8{,}0}=\frac34'))]
    b = [li(r'Sinus: \(' + SIN + r'\)', p('Hypotenusan är den längsta sidan, 10,0 cm.'), mt(r'\sin v=\frac{6{,}0}{10{,}0}=\frac35'))]
    c = [li(r'Cosinus: \(\cos u=\frac{\text{närliggande katet}}{\text{hypotenusan}}\)', p('Sett från u ligger sidan 6,0 cm intill vinkeln.'),
            mt(r'\cos u=\frac{6{,}0}{10{,}0}=\frac35')),
         li(r'Samma värde som \(\sin v\)', p(r'u och v är tillsammans 90°. Sidan mitt emot v ligger intill u, så \(\sin v=\cos u\).'))]
    return flerdel([('', a, r'\(\tan v=\frac34\)', 'Vilka två sidor är kateter sett från v? Vilken av dem ligger mitt emot v?', ''),
                    ('', b, r'\(\sin v=\frac35\)', 'Hypotenusan är den längsta sidan, mitt emot den räta vinkeln.', ''),
                    ('', c, r'\(\cos u=\frac35\)', 'Byt perspektiv: vilken katet ligger intill u?', '')])


def u_4_174(g):
    har(g, 'Bestäm \\(\\sin(2v)\\).')
    nara(sin(2 * asin(0.6)), 0.96, 1e-12)
    a = [li(r'\(2\sin v\) betyder två gånger sinusvärdet', mt(r'2\sin v=2\cdot0{,}6=1{,}2'))]
    b = [li(r'Bestäm vinkeln: \(v=\sin^{-1}0{,}6\)', mt(r'v\approx36{,}87^\circ')),
         li('Dubbla vinkeln och ta sinus', al(r'2v\approx73{,}74^\circ', r'\sin(2v)\approx0{,}96')),
         li(r'Jämför med \(2\sin v\)', p(r'\(\sin(2v)\approx0{,}96\) men \(2\sin v=1{,}2\). Att dubbla vinkeln är inte samma sak som '
                                          r'att dubbla sinusvärdet.'))]
    return flerdel([('', a, '1,2', 'Här ska sinusvärdet bara multipliceras med 2.', ''),
                    ('', b, 'Cirka 0,96', 'Bestäm först vinkeln v. Vad blir sinus för den dubbla vinkeln?', '')],
                   rättSvar=[1.2, 0.96], tolerans=[1e-9, 1e-9])


def u_4_186(g):
    har(g, 'Visa att hypotenusan kan vara 13.')
    a = [li(r'Tangens är kvoten mellan kateterna: \(\tan v=\frac{5}{12}\)', p('Den kortaste kateten är 5, så den andra kateten är 12.')),
         li(r'Pythagoras sats: \(c^2=a^2+b^2\)', al(r'c=\sqrt{5^2+12^2}', r'=\sqrt{169}=13'))]
    b = [li('Kvoten bestämmer formen, inte storleken',
            p(r'Kateterna \(5k\) och \(12k\) ger också \(\tan v=\frac{5k}{12k}=\frac{5}{12}\), för varje positivt tal \(k\).')),
         li('Hypotenusan växer i samma takt', mt(r'c=\sqrt{(5k)^2+(12k)^2}=13k'),
            p('Till exempel ger k = 2 kateterna 10 och 24 och hypotenusan 26.'))]
    return flerdel([('', a, '13', 'Om den kortaste kateten är 5, hur lång är då den andra?', ''),
                    ('', b, r'Ja. Alla likformiga trianglar med kateterna \(5k\) och \(12k\) har samma vinkel \(v\) och '
                            r'hypotenusan \(13k\).', 'Ändras vinkeln om du dubblar båda kateterna?', '')])


ANDRINGAR = andringar(globals())
lika(len(ANDRINGAR), 58)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
