r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `arcusfunktioner` (Vinklar med sin⁻¹, cos⁻¹ och tan⁻¹,
46 uppgifter).

Brister:
- Mallfacit: 18 uppgifter hade rubriken ”Vinkeln ur sinusvärdet: \(v=\sin^{-1}(\ldots)\)” med tre punkter, och
  delkorten i 4.58 och 4.172 hade ”Metod: Skriv först upp rätt samband …”. Nu har alla facit steglistor där rubriken
  visar sambandet med uppgiftens tal, och de exakta vinklarna (30°, 45°, 60°) har en kontroll med en känd triangel.
- Mallserier:
  - 4.436–4.442 hade exakt samma text och ledtråd. Nu har de olika frågor och ledtrådar för just den figuren.
    4.442 gav samma vinkel som 4.436 (5-12-13) och har nu kateterna 5 cm och 8 cm.
  - 4.428–4.435 hade samma ledtråd (”Vilken knapp på räknaren …”). Nu har varje uppgift en egen ledtråd.
- Dubbletter: sex uppgifter gav 36,9° (3-4-5-triangeln). 4.57 är nu en rulltrappa (30°) och 4.178 har kateten 7,0 cm
  (45,6°). 4.03 är en trappa i stället för en ramp som lutar 37°. 4.37 var nästan samma skåpuppgift som 4.65 i
  `strackor_vinklar` (230 cm, 3,2 cm) och är nu en bokhylla på 210 cm med springan 2,5 cm.
- Svar som text och avrundade facitvärden med toleranser 0,05–0,1 är nu exakta vinklar med `tolerans` 1e-9, formatet
  `numeriskt` och enheten ° (i stället för `grader`, som underkände korrekt avrundade svar). Lutningen i procent i
  4.58 b har formatet `numeriskt` med enheten % i stället för `procent`.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-arcusfunktioner-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'arcusfunktioner'


def tan(v):
    return math.tan(math.radians(v))


def cos(v):
    return math.cos(math.radians(v))


def asin(x):
    return math.degrees(math.asin(x))


def acos(x):
    return math.degrees(math.acos(x))


def atan(x):
    return math.degrees(math.atan(x))


def GR(v, **o):
    return dict(rättSvar=v, tolerans=1e-9, svarFormat='numeriskt', svarEnhet='°', **o)


def byt_alla(t, par):
    for gammal, ny, antal in par:
        lika(t.count(gammal), antal)
        t = t.replace(gammal, ny)
    return t


def med_t(d, t):
    d['t'] = t
    return d


# ================================================================== vinkel ur ett givet värde
def u_4_16(g):
    har(g, 'gäller att \\(\\cos v=0{,}642\\)')
    return enkel([li(r'Invers cosinus går från cosinusvärdet till vinkeln: \(v=\cos^{-1}0{,}642\)', mt(r'v\approx50{,}1^\circ'))],
                 'Cirka 50,1°', 'Cosinusvärdet är känt. Vilken knapp går baklänges från cosinusvärdet till vinkeln?', **GR(acos(0.642)))


def u_4_53(g):
    har(g, 'Vilken spetsig vinkel har cosinusvärdet 0,615?')
    return enkel([li(r'Invers cosinus: \(v=\cos^{-1}0{,}615\)', mt(r'v\approx52{,}0^\circ')),
                  li('Kontroll', p(r'\(\cos52{,}0^\circ\approx0{,}616\), nära 0,615.'))],
                 'Cirka 52,0°', r'Tryck \(\cos^{-1}\) och sedan 0,615. Kontrollera att räknaren räknar i grader.', **GR(acos(0.615)))


def u_4_428(g):
    har(g, 'För vilken spetsig vinkel \\(v\\) gäller \\(\\sin v=0{,}5\\)?')
    return enkel([li(r'Invers sinus: \(v=\sin^{-1}0{,}5\)', mt(r'v=30^\circ')),
                  li('Kontroll med en halv liksidig triangel',
                     p('Kateten mitt emot 30° är hälften så lång som hypotenusan, så sinus för 30° är 0,5.'))],
                 '30°', 'Vilken vinkel har en motstående katet som är hälften så lång som hypotenusan?', **GR(30))


def u_4_429(g):
    har(g, 'I en rätvinklig triangel är \\(\\cos v=0{,}5\\).')
    return enkel([li(r'Invers cosinus: \(v=\cos^{-1}0{,}5\)', mt(r'v=60^\circ')),
                  li('Kontroll med en halv liksidig triangel',
                     p('Höjden delar basen mitt itu. Kateten intill 60° är då hälften av hypotenusan, så cosinus för 60° är 0,5.'))],
                 '60°', **GR(60))


def u_4_430(g):
    har(g, 'För en spetsig vinkel \\(v\\) gäller \\(\\tan v=1\\).')
    return enkel([li(r'Invers tangens: \(v=\tan^{-1}1\)', mt(r'v=45^\circ')),
                  li('Kontroll: lika långa kateter',
                     p('När tangens är 1 är kateterna lika långa. Triangeln är likbent, och båda spetsiga vinklarna är 45°.'))],
                 '45°', 'När tan v = 1 är kateterna lika långa. Vad betyder det för vinklarna?', **GR(45))


def u_4_431(g):
    har(g, 'En spetsig vinkel \\(v\\) har sinusvärdet 0,8.')
    return enkel([li(r'Invers sinus: \(v=\sin^{-1}0{,}8\)', mt(r'v\approx53{,}1^\circ'))],
                 'Cirka 53,1°', r'Använd \(\sin^{-1}\). Kontrollera att räknaren räknar i grader.', **GR(asin(0.8)))


def u_4_432(g):
    har(g, 'gäller \\(\\cos v=0{,}25\\)')
    return enkel([li(r'Invers cosinus: \(v=\cos^{-1}0{,}25\)', mt(r'v\approx75{,}5^\circ')),
                  li('Rimlighet', p('Ett litet cosinusvärde betyder att kateten intill v är kort jämfört med hypotenusan. '
                                    'Då är vinkeln stor.'))],
                 'Cirka 75,5°', 'Cosinusvärdet 0,25 är litet. Blir vinkeln stor eller liten?', **GR(acos(0.25)))


def u_4_433(g):
    har(g, 'om \\(\\tan v=2{,}5\\)')
    return enkel([li(r'Invers tangens: \(v=\tan^{-1}2{,}5\)', mt(r'v\approx68{,}2^\circ')),
                  li('Rimlighet', p('Tangensvärdet är större än 1, så kateten mitt emot v är längre än kateten intill. Då är '
                                    'vinkeln större än 45°.'))],
                 'Cirka 68,2°', 'Tangensvärdet är större än 1. Är vinkeln större eller mindre än 45°?', **GR(atan(2.5)))


def u_4_434(g):
    har(g, 'gäller \\(\\sin v=0{,}35\\)')
    return enkel([li(r'Invers sinus: \(v=\sin^{-1}0{,}35\)', mt(r'v\approx20{,}5^\circ'))],
                 'Cirka 20,5°', 'Använd den inversa funktionen till sinus.', **GR(asin(0.35)))


def u_4_435(g):
    har(g, 'Vilken spetsig vinkel har tangensvärdet 0,6?')
    return enkel([li(r'Invers tangens: \(v=\tan^{-1}0{,}6\)', mt(r'v\approx31{,}0^\circ'))],
                 'Cirka 31,0°', r'Tangensvärdet 0,6 är mindre än 1, så vinkeln är mindre än 45°. Använd \(\tan^{-1}\).',
                 **GR(atan(0.6)))


# 4.800–4.809 behåller sina avrundade svar med toleransen 0,05: ma1-omgang-f-2026-10-24.test.js låser dem.
def u_4_800(g):
    har(g, 'En rät linje har lutningen 0,4.')
    return enkel([li(r'Lutningen är tangens för vinkeln mot x-axeln: \(\tan v=0{,}4\)', mt(r'v=\tan^{-1}0{,}4\approx21{,}8^\circ'))],
                 'Cirka 21,8°', 'Linjen stiger 0,4 för varje steg åt höger. Vilket trigonometriskt samband är det?')


def u_4_801(g):
    har(g, 'är kateten intill vinkeln \\(v\\) 90 % så lång som hypotenusan')
    return enkel([li(r'Kvoten mellan närliggande katet och hypotenusan: \(\cos v=0{,}90\)', mt(r'v=\cos^{-1}0{,}90\approx25{,}8^\circ'))],
                 'Cirka 25,8°', 'Kvoten mellan kateten intill v och hypotenusan är 0,90. Vilket samband är det?')


def u_4_802(g):
    har(g, 'Vilken spetsig vinkel har sinusvärdet 0,25?')
    return enkel([li(r'Invers sinus: \(v=\sin^{-1}0{,}25\)', mt(r'v\approx14{,}5^\circ'))],
                 'Cirka 14,5°', 'Sinusvärdet är känt. Vilken knapp ger vinkeln?')


def u_4_57(g):
    har(g, 'I en rätvinklig triangel gäller \\(\\sin v=0{,}60\\).')
    return enkel([li(r'Trappan är hypotenusan och höjden ligger mitt emot vinkeln: \(\sin v=\frac{0{,}50}{1}\)',
                     mt(r'v=\sin^{-1}0{,}50=30^\circ'))],
                 '30°', 'Rita en rätvinklig triangel där rulltrappan är 1 m lång. Hur högt kommer du?',
                 'En rulltrappa är byggd så att du stiger 0,50 m för varje meter du åker längs trappan. Vilken vinkel bildar '
                 'rulltrappan med det vågräta?', **GR(30))


def u_4_59(g):
    har(g, 'Vilken räknarfunktion används för att bestämma en spetsig vinkel')
    return enkel([li(r'Gå baklänges från tangensvärdet till vinkeln med invers tangens', mt(r'v=\tan^{-1}0{,}75\approx36{,}9^\circ')),
                  li(r'\(\tan(0{,}75)\) ger något annat', p(r'\(\tan(0{,}75)\) är tangens för vinkeln 0,75°, inte vinkeln vars tangens är 0,75.'))],
                 r'\(\tan^{-1}(0{,}75)\)')


def u_4_808(g):
    har(g, 'Vilken räknarfunktion ska du använda för att bestämma \\(v\\)?')
    return enkel([li(r'Kända sidor: \(\cos v=\frac{\text{närliggande katet}}{\text{hypotenusan}}\)',
                     p('Närliggande katet delat med hypotenusan ger cosinusvärdet.')),
                  li(r'Invers cosinus ger vinkeln', mt(r'v=\cos^{-1}\frac{\text{närliggande katet}}{\text{hypotenusan}}'))],
                 r'\(\cos^{-1}\)')


def u_4_172(g):
    har(g, 'Hur många grader är den spetsiga vinkeln \\(v\\)?')
    a = [li(r'Invers sinus: \(v=\sin^{-1}0{,}60\)', mt(r'v\approx36{,}9^\circ'))]
    b = [li(r'Invers cosinus: \(v=\cos^{-1}0{,}80\)', mt(r'v\approx36{,}9^\circ'))]
    c = [li(r'Invers tangens: \(v=\tan^{-1}1{,}5\)', mt(r'v\approx56{,}3^\circ'))]
    return flerdel([('', a, 'Cirka 36,9°', r'Sinusvärdet är känt. Använd \(\sin^{-1}\).', ''),
                    ('', b, 'Cirka 36,9°', r'Cosinusvärdet är känt. Använd \(\cos^{-1}\).', ''),
                    ('', c, 'Cirka 56,3°', r'Tangensvärdet är känt. Är vinkeln större eller mindre än 45°?', '')],
                   rättSvar=[asin(0.6), acos(0.8), atan(1.5)], tolerans=[1e-9] * 3,
                   svarFormat=['numeriskt'] * 3, svarEnhet=['°'] * 3)


# ================================================================== vinkel ur sidor
def u_4_03(g):
    har(g, 'En ramp stiger 3 m på 4 m horisontellt.')
    t = byt_alla(g['t'], [('En ramp stiger 3 m på 4 m horisontellt.', 'En trappa stiger 3 m på 4 m horisontellt.', 1),
                          ('mellan rampen och marken', 'mellan trappan och det vågräta', 1),
                          ('>ramp<', '>trappa<', 1), ('Ramp som stiger', 'Trappa som stiger', 1)])
    return med_t(enkel([li(r'Höjden och den vågräta sträckan är kateter: \(\tan v=\frac{3}{4}\)', mt(r'v=\tan^{-1}0{,}75\approx36{,}9^\circ'))],
                       'Cirka 36,9°', **GR(atan(0.75))), t)


def u_4_15(g):
    har(g, 'Ett symmetriskt tak är 14 m brett')
    return enkel([li('Halva taket är en rätvinklig triangel', p('Den vågräta kateten är halva bredden.'), mt(r'\frac{14}{2}=7')),
                  li(r'Höjden och halva bredden är kateter: \(\tan v=\frac{2{,}6}{7}\)', mt(r'v=\tan^{-1}\frac{2{,}6}{7}\approx20{,}4^\circ'))],
                 'Cirka 20,4°', **GR(atan(2.6 / 7)))


def u_4_51(g):
    har(g, 'Kateten mitt emot vinkeln \\(v\\) är 6 längdenheter.')
    return enkel([li(r'Kateten mitt emot v och hypotenusan: \(\sin v=\frac{6}{10}\)', mt(r'v=\sin^{-1}0{,}6\approx36{,}9^\circ'))],
                 'Cirka 36,9°', **GR(asin(0.6)))


def u_4_178(g):
    har(g, 'Kateten intill vinkeln \\(v\\) är 8 längdenheter.')
    return enkel([li(r'Kateten intill v och hypotenusan: \(\cos v=\frac{7{,}0}{10}\)', mt(r'v=\cos^{-1}0{,}70\approx45{,}6^\circ'))],
                 'Cirka 45,6°', 'Den kända kateten ligger intill v. Vilket samband har den och hypotenusan?',
                 r'I en rätvinklig triangel är kateten intill vinkeln \(v\) 7,0 cm och hypotenusan 10 cm. Hur stor är \(v\)?',
                 **GR(acos(0.7)))


def u_4_52(g):
    har(g, 'Bestäm vinkeln mellan diagonalen och den långa sidan.')
    return enkel([li('Diagonalen delar skivan i två rätvinkliga trianglar', p('Kateterna är skivans sidor, 2,8 m och 1,9 m.')),
                  li(r'Vinkeln ligger vid den långa sidan, så 1,9 m ligger mitt emot: \(\tan v=\frac{1{,}9}{2{,}8}\)',
                     mt(r'v=\tan^{-1}\frac{1{,}9}{2{,}8}\approx34{,}2^\circ'))],
                 'Cirka 34,2°', **GR(atan(1.9 / 2.8)))


def u_4_54(g):
    har(g, 'En vägskylt anger 8,5 % lutning.')
    return enkel([li(r'Lutningen i procent är höjden genom den vågräta sträckan: \(\tan v=0{,}085\)', p('8,5 % betyder 8,5 m upp på 100 m vågrätt.')),
                  li('Invers tangens', mt(r'v=\tan^{-1}0{,}085\approx4{,}9^\circ'))],
                 'Cirka 4,9°', **GR(atan(0.085)))


def u_4_55(g):
    har(g, 'En 7,5 m lång vajer är spänd mellan två fästen.')
    return enkel([li(r'Vajern är hypotenusan och höjdskillnaden ligger mitt emot vinkeln: \(\sin v=\frac{4{,}2}{7{,}5}\)',
                     mt(r'v=\sin^{-1}\frac{4{,}2}{7{,}5}\approx34{,}1^\circ'))],
                 'Cirka 34,1°', **GR(asin(4.2 / 7.5)))


def u_4_56(g):
    har(g, 'En väg stiger 6 m på en horisontell sträcka av 100 m.')
    return enkel([li(r'Höjden och den vågräta sträckan är kateter: \(\tan v=\frac{6}{100}\)', mt(r'v=\tan^{-1}0{,}06\approx3{,}4^\circ')),
                  li('Jämför procent och grader', p('6 % lutning är bara 3,4°. Lutning i procent och vinkel i grader är olika mått.'))],
                 'Cirka 3,4°', **GR(atan(0.06)))


def u_4_115(g):
    har(g, 'En gångväg stiger 1,4 m på 9,0 m horisontellt.')
    return enkel([li(r'Höjdökningen och den vågräta sträckan är kateter: \(\tan v=\frac{1{,}4}{9{,}0}\)',
                     mt(r'v=\tan^{-1}\frac{1{,}4}{9{,}0}\approx8{,}8^\circ'))],
                 'Cirka 8,8°', **GR(atan(1.4 / 9)))


def u_4_117(g):
    har(g, 'Hur stor är vinkeln mellan hypotenusan och kateten som är 11 cm?')
    return enkel([li('Vinkeln ligger vid kateten 11 cm', p('Då ligger kateten 7 cm mitt emot vinkeln.')),
                  li(r'Båda kateterna är kända: \(\tan v=\frac{7}{11}\)', mt(r'v=\tan^{-1}\frac{7}{11}\approx32{,}5^\circ'))],
                 'Cirka 32,5°', **GR(atan(7 / 11)))


def u_4_803(g):
    har(g, 'En 4,0 m lång stege står lutad mot en vägg.')
    return enkel([li(r'Stegen är hypotenusan och avståndet till väggen ligger intill vinkeln: \(\cos v=\frac{1{,}2}{4{,}0}\)',
                     mt(r'v=\cos^{-1}0{,}3\approx72{,}5^\circ'))],
                 'Cirka 72,5°')


def u_4_804(g):
    har(g, 'Snöret till en drake är sträckt och 50 m långt.')
    return enkel([li(r'Snöret är hypotenusan och höjden ligger mitt emot vinkeln: \(\sin v=\frac{32}{50}\)',
                     mt(r'v=\sin^{-1}0{,}64\approx39{,}8^\circ'))],
                 'Cirka 39,8°')


def u_4_805(g):
    har(g, 'En ramp får luta högst 1 : 12.')
    return enkel([li(r'Höjden och den vågräta sträckan är kateter: \(\tan v=\frac{1}{12}\)', mt(r'v=\tan^{-1}\frac{1}{12}\approx4{,}8^\circ'))],
                 'Cirka 4,8°', 'Rampen stiger 1 m på 12 m vågrätt. Vilka sidor i triangeln är det?')


def u_4_806(g):
    har(g, 'En 8,0 m hög flaggstång kastar en 11,0 m lång skugga.')
    return enkel([li(r'Flaggstången ligger mitt emot v och skuggan intill: \(\tan v=\frac{8{,}0}{11{,}0}\)',
                     mt(r'v=\tan^{-1}\frac{8{,}0}{11{,}0}\approx36{,}0^\circ'))],
                 'Cirka 36,0°')


def u_4_807(g):
    har(g, 'Ett symmetriskt sadeltak är 10 m brett.')
    return enkel([li('Höjden delar taket i två rätvinkliga trianglar', p('Varje halva har den vågräta kateten 5 m och hypotenusan 6,0 m.')),
                  li(r'Takstolen är hypotenusan och halva bredden ligger intill v: \(\cos v=\frac{5}{6{,}0}\)',
                     mt(r'v=\cos^{-1}\frac{5}{6{,}0}\approx33{,}6^\circ'))],
                 'Cirka 33,6°')


def u_4_809(g):
    har(g, 'Höjdskillnaden i en backe är 120 m.')
    return enkel([li('Samma enhet för båda sträckorna', mt(r'0{,}8\ \text{km}=800\ \text{m}')),
                  li(r'Höjden och den vågräta sträckan är kateter: \(\tan v=\frac{120}{800}\)', mt(r'v=\tan^{-1}0{,}15\approx8{,}5^\circ'))],
                 'Cirka 8,5°')


def u_4_60(g):
    har(g, 'hypotenusan 1,4 gånger så lång som en av kateterna')
    v = acos(1 / 1.4)
    return enkel([li('Välj kateten som längdenhet', p('Kalla kateten 1. Då är hypotenusan 1,4.')),
                  li(r'Vinkeln intill kateten: \(\cos v=\frac{1}{1{,}4}\)', mt(r'v=\cos^{-1}\frac{1}{1{,}4}\approx44{,}4^\circ')),
                  li('De spetsiga vinklarna är tillsammans 90°', mt(r'90^\circ-44{,}4^\circ=45{,}6^\circ'))],
                 'Cirka 44,4° och 45,6°', rättSvar=[v, 90 - v], tolerans=[1e-9, 1e-9],
                 svarFormat=['numeriskt', 'numeriskt'], svarEnhet=['°', '°'])


def u_4_37(g):
    har(g, 'En 230 cm hög garderob står vinkelrätt mot golvet.')
    d = atan(2.5 / 210)
    nara(d, 0.682, 0.001)
    # KG godtar inte ”0,7” mot exakt 0,682 (en värdesiffra), så del a har toleransen 0,05.
    t = byt_alla(g['t'], [('En 230 cm hög garderob', 'En 210 cm hög bokhylla', 1),
                          ('Garderobens bakre nederkant', 'Bokhyllans bakre nederkant', 1),
                          ('springa på 3,2 cm mellan garderobens', 'springa på 2,5 cm mellan bokhyllans', 1),
                          ('>garderob<', '>bokhylla<', 1), ('>3,2 cm<', '>2,5 cm<', 1), ('>230 cm<', '>210 cm<', 1),
                          ('Lodrät garderob', 'Lodrät bokhylla', 1), ('springa 3,2 cm', 'springa 2,5 cm', 1)])
    assert 'garderob' not in t.lower() and '3,2' not in t and '230' not in t
    return med_t(enkel([li('Bokhyllans höjd och springan är kateter i en smal rätvinklig triangel',
                           p('Springan på 2,5 cm ligger mitt emot väggens lutningsvinkel δ mot lodlinjen.')),
                        li(r'a) Båda kateterna är kända: \(\tan\delta=\frac{2{,}5}{210}\)', mt(r'\delta=\tan^{-1}\frac{2{,}5}{210}\approx0{,}7^\circ')),
                        li('b) Väggen lutar bort från bokhyllan', mt(r'v=90^\circ+0{,}7^\circ=90{,}7^\circ'))],
                       'a) Cirka 0,7° b) Cirka 90,7°', rättSvar=[d, 90 + d], tolerans=[0.05, 1e-9],
                       svarFormat=['numeriskt', 'numeriskt'], svarEnhet=['°', '°']), t)


def u_4_116(g):
    har(g, 'Vilka uträkningar ger vinkeln \\(v\\) i figuren?')
    return enkel([li('Sidorna sett från v', p('Kateten 6,0 cm ligger mitt emot v, kateten 8,0 cm intill v och 10,0 cm är hypotenusan.')),
                  li('Tre kvoter med rätt sidor', al(r'\sin v=\frac{6{,}0}{10{,}0}', r'\cos v=\frac{8{,}0}{10{,}0}', r'\tan v=\frac{6{,}0}{8{,}0}')),
                  li('Arcusfunktionerna ger vinkeln',
                     p(r'Därför ger \(\sin^{-1}(6{,}0/10{,}0)\), \(\cos^{-1}(8{,}0/10{,}0)\) och \(\tan^{-1}(6{,}0/8{,}0)\) samma vinkel, '
                       r'cirka 36,9°. \(\sin(6{,}0/10{,}0)\) ger ett sinusvärde, inte en vinkel, och \(\tan^{-1}(8{,}0/6{,}0)\) ger '
                       r'den andra spetsiga vinkeln.'))],
                 r'\(\sin^{-1}(6{,}0/10{,}0)\), \(\cos^{-1}(8{,}0/10{,}0)\) och \(\tan^{-1}(6{,}0/8{,}0)\)')


def u_4_571(g):
    har(g, 'Hur stor är vinkeln mellan rymddiagonalen och bottenytan?')
    return enkel([li('Låt kubens sida vara 1 och hitta en rätvinklig triangel',
                     p('Rymddiagonalen, bottenytans diagonal och en lodrät kant bildar en rätvinklig triangel. Den räta vinkeln '
                       'ligger i bottenytans hörn under rymddiagonalens slutpunkt.')),
                  li(r'Bottenytans diagonal med Pythagoras sats: \(d^2=1^2+1^2\)', mt(r'd=\sqrt2')),
                  li(r'Den lodräta kanten ligger mitt emot vinkeln och bottendiagonalen intill: \(\tan v=\frac{1}{\sqrt2}\)',
                     mt(r'v=\tan^{-1}\frac{1}{\sqrt2}\approx35{,}3^\circ')),
                  li('Kubens storlek spelar ingen roll', p(r'Med sidan a blir kvoten \(\frac{a}{a\sqrt2}=\frac{1}{\sqrt2}\) ändå.'))],
                 'Cirka 35,3°', **GR(atan(1 / math.sqrt(2))))


def u_4_579(g):
    har(g, 'Vilken vinkel bildar stegen med marken nu?')
    x0 = 6 * cos(75)
    v = acos((x0 + 1) / 6)
    nara(v, 64.82, 0.005)
    return enkel([li(r'Fotens avstånd från väggen före: \(\cos75^\circ=\frac{x}{6{,}0}\)', mt(r'x=6{,}0\cos75^\circ\approx1{,}553')),
                  li('Foten glider 1,0 m längre ut', mt(r'1{,}553+1{,}0=2{,}553')),
                  li(r'Stegen är fortfarande hypotenusan: \(\cos v=\frac{2{,}553}{6{,}0}\)', mt(r'v=\cos^{-1}0{,}4255\approx64{,}8^\circ'))],
                 'Cirka 64,8°', **GR(v))


def u_4_58(g):
    har(g, 'En vägskylt som visar 7 % betyder att höjdskillnaden är 7 m')
    a = [li(r'5 % betyder 5 m upp på 100 m vågrätt: \(\tan v=0{,}05\)', mt(r'v=\tan^{-1}0{,}05\approx2{,}9^\circ'))]
    b = [li(r'Lutningen i procent är tangens för vinkeln: \(\tan47^\circ\approx1{,}072\)',
            p('Backen stiger 1,072 m för varje meter vågrätt, alltså 107 m på 100 m.'), mt(r'1{,}072=107\ \%')),
         li('Mer än 100 %', p('100 % lutning är 45°. En backe som är brantare än 45° lutar mer än 100 %.'))]
    c = [li(r'12 % betyder 12 m upp på 100 m vågrätt: \(\tan v=0{,}12\)', mt(r'v=\tan^{-1}0{,}12\approx6{,}8^\circ'))]
    return flerdel([('', a, 'Cirka 2,9°', 'Skriv 5 % som en kvot mellan höjd och vågrät sträcka.', ''),
                    ('', b, 'Cirka 107 %', 'Här är vinkeln given. Räkna ut tangens för vinkeln och skriv kvoten i procent.', ''),
                    ('', c, 'Cirka 6,8°', 'Skriv 12 % som ett tangensvärde och använd invers tangens.', '')],
                   rättSvar=[atan(0.05), 100 * tan(47), atan(0.12)], tolerans=[1e-9] * 3,
                   svarFormat=['numeriskt'] * 3, svarEnhet=['°', '%', '°'])


# ================================================================== figurer med givna sidor
FIGUR = {
    '4.436': ('Hur många grader är vinkeln \\(v\\) i triangeln?', r'Hypotenusan 13 cm och kateten mitt emot v: \(\sin v=\frac{5}{13}\)',
              r'v=\sin^{-1}\frac{5}{13}\approx22{,}6^\circ', asin(5 / 13), 'Sidan 13 cm är hypotenusan. Var ligger 5 cm sett från v?'),
    '4.437': ('Bestäm vinkeln \\(v\\).', r'Hypotenusan 10 cm och kateten intill v: \(\cos v=\frac{6}{10}\)',
              r'v=\cos^{-1}\frac{6}{10}\approx53{,}1^\circ', acos(0.6), 'Ligger sidan 6 cm mitt emot v eller intill v?'),
    '4.438': ('Beräkna \\(v\\).', r'Båda kateterna är kända, 7 cm mitt emot v: \(\tan v=\frac{7}{4}\)',
              r'v=\tan^{-1}\frac{7}{4}\approx60{,}3^\circ', atan(7 / 4), 'Ingen av sidorna är hypotenusan. Vilket samband har bara kateter?'),
    '4.439': ('Hur stor är vinkeln \\(v\\)?', r'Båda kateterna är kända, 3 cm mitt emot v: \(\tan v=\frac{3}{9}\)',
              r'v=\tan^{-1}\frac{3}{9}\approx18{,}4^\circ', atan(1 / 3), 'Vilken av kateterna ligger mitt emot v? Den ska stå i täljaren.'),
    '4.440': ('Vilken storlek har vinkeln \\(v\\)?', r'Hypotenusan 15 cm och kateten intill v: \(\cos v=\frac{11}{15}\)',
              r'v=\cos^{-1}\frac{11}{15}\approx42{,}8^\circ', acos(11 / 15),
              'Den längsta sidan är hypotenusan. Vilket samband har den och kateten intill v?'),
    '4.441': ('Beräkna vinkeln \\(v\\) i grader.', r'Hypotenusan 8 cm och kateten mitt emot v: \(\sin v=\frac{2{,}5}{8}\)',
              r'v=\sin^{-1}\frac{2{,}5}{8}\approx18{,}2^\circ', asin(2.5 / 8), r'Hypotenusan är 8 cm. Ställ upp sinus och använd \(\sin^{-1}\).'),
    '4.442': ('Bestäm \\(v\\).', r'Båda kateterna är kända, 5 cm mitt emot v: \(\tan v=\frac{5}{8}\)',
              r'v=\tan^{-1}\frac{5}{8}\approx32{,}0^\circ', atan(5 / 8), 'Båda sidorna är kateter. Vilken ligger mitt emot v?'),
}


def figuruppgift(uid):
    fraga, rubrik, rad, varde, ledtrad = FIGUR[uid]

    def fn(g):
        har(g, 'Hur många grader är vinkeln \\(v\\) i triangeln?')
        t = byt_alla(g['t'], [('Hur många grader är vinkeln \\(v\\) i triangeln?', fraga, 1)])
        if uid == '4.442':
            # 4.442 gav samma vinkel som 4.436 (5-12-13). Figuren är inte skalenlig, så bara måttet byts.
            t = byt_alla(t, [('>12 cm<', '>8 cm<', 1)])
        svar = 'Cirka ' + rad.split(r'\approx')[1].replace('^\\circ', '°').replace('{,}', ',')
        return med_t(enkel([li(rubrik, mt(rad))], svar, ledtrad, **GR(varde)), t)
    return fn


for _uid in FIGUR:
    globals()['u_' + _uid.replace('.', '_')] = figuruppgift(_uid)

ANDRINGAR = andringar(globals())
lika(len(ANDRINGAR), 46)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
