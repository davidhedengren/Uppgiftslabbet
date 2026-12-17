r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `sakerhetsmarginaler` (Säkerhetsmarginaler, 43 uppgifter).
Åttonde området i kapitel 7.

Brister:
- Delkorten 7.21 b och c började mitt i ett ord (”tvidgas ungefär …”, ”rån 10 °C …”), eftersom inledningen var
  avklippt. Delkorten i 7.32 hade mallfacit och mallledtråd (”Metod: Översätt situationen till de matematiska
  storheter …”), och delkorten i 7.72 hade samma ledtråd.
- Mallrubrikerna ”Tillåten last: andel som får användas · maxlast” (tio facit), ”Säkerhetsfaktor: tillåten last =
  brottlast / säkerhetsfaktor” (sex), ”Det som återstår” och ”Andel: delen / det hela” är ersatta med rubriker som
  säger vad som räknas ut med just de talen. 7.21, 7.214, 7.216, 7.525, 7.535, 7.773, 7.777 och 7.780 saknade
  rubriker.
- 7.486–7.499 delade ledtråden ”En säkerhetsmarginal betyder att man bara använder en del …”, också där inget ska
  multipliceras (säkerhetsfaktor, avrundning nedåt, det som återstår). 7.500 och 7.501 delade en ledtråd om
  avrundning. Alla har nu egna ledtrådar.
- ”Svara i kg.”, ”Svara i kg/m².” och ”Svara i kN.” i uppgiftstexten (7.08, 7.488, 7.491, 7.493) är borttagna.
  Procentsvar rättas som tal med enheten %, och 7.32 c lagras exakt (1 625/9,82 kg) utan kgInstruktion.
- Nya tal eller sammanhang där korten liknade varandra:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.214 | 1 000 kg av 1 250 kg (hade samma svar som 7.535) | 20 % |
  | 7.220 | bjälklag 1 120 kg, 20 % kvar (hade samma svar som 7.493) | 1 400 kg |
  | 7.221 | gaffeltruck 2 500 kg, 12 % (var nästan samma som 7.217) | 2 200 kg |
  | 7.489 | cykelkärra (tre hyllor i området) | 72 kg |
  | 7.496 | pickup (var samma som släpvagnen i 7.780) | 675 kg |

- Låsta värden behålls: 7.08 (felrapporter-2026-10-12-0958) och 7.770–7.780 (ma1-omgang-f-2026-10-24, där inget annat
  kort i området får ha samma svar).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-sakerhetsmarginaler-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'sakerhetsmarginaler'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def flera(varden, enheter, **o):
    n = len(varden)
    return dict(rättSvar=varden, tolerans=[1e-9] * n, svarFormat=['numeriskt'] * n, svarEnhet=enheter, **o)


def bt(g, *par):
    t = g['t']
    for gammal, ny in par:
        mon = re.escape(gammal).replace(r'\ ', '[ \u00a0]')
        assert len(re.findall(mon, t)) == 1, (g['id'], gammal)
        t = re.sub(mon, lambda _m: ny, t)
    return t


# --- Använd en andel av maxlasten ----------------------------------------------------------------------------------

def u_7_08(g):
    har(g, 'En hylla är märkt för högst 120 kg.')
    steg = [li('75 % av 120 kg', mt(r'0{,}75\cdot120=90\text{ kg}'))]
    return enkel(steg, '90 kg', t='En hylla är märkt för högst 120 kg. Du vill använda högst 75 % av maxlasten. Hur '
                                  'stor last tillåter du?')


def u_7_89(g):
    har(g, 'En komponent får belastas med högst 800 N.')
    steg = [li('20 % marginal: högst 80 % får användas', mt(r'0{,}80\cdot800=640\text{ N}'))]
    return enkel(steg, '640 N',
                 t='En krok i taket får belastas med högst 800 N. Man vill ha en säkerhetsmarginal på 20 % och '
                   'belastar därför kroken med högst 80 % av maxvärdet. Hur stor får belastningen vara?',
                 **tal(640, 'N'))


def u_7_72(g):
    har(g, 'Beräkna den tillåtna belastningen.')
    a = [li('80 % av 1 600 N', mt(r'0{,}80\cdot1\,600=1\,280\text{ N}'))]
    b = [li('70 % av 250 kg', mt(r'0{,}70\cdot250=175\text{ kg}'))]
    c = [li('90 % av 40 liter', mt(r'0{,}90\cdot40=36\text{ liter}'))]
    return flerdel([('En lyftögla tål 1 600 N och får belastas till 80 %.', a, '1 280 N',
                     'Räkna ut 80 % av 1 600 N.', ''),
                    ('En lastpall tål 250 kg och får lastas till 70 %.', b, '175 kg',
                     '70 % i decimalform är 0,70.', ''),
                    ('En dunk rymmer 40 liter och får fyllas till 90 %.', c, '36 liter',
                     'Hur mycket är 90 % av 40 liter?', '', {'miniräknare': False})],
                   intro='Hur mycket får man använda?',
                   ledtrad='Multiplicera maxvärdet med den andel som får användas.',
                   **flera([1280, 175, 36], ['N', 'kg', 'liter']))


def u_7_217(g):
    har(g, 'En utrustning är godkänd för högst 500 kg. Minst 15 % ska lämnas som säkerhetsmarginal.')
    steg = [li('15 % marginal: högst 85 % får användas', mt(r'0{,}85\cdot500=425\text{ kg}'))]
    return enkel(steg, '425 kg', t='En personlyft är godkänd för högst 500 kg. Minst 15 % ska lämnas som '
                                   'säkerhetsmarginal. Hur stor belastning får högst användas?', **tal(425, 'kg'))


def u_7_218(g):
    har(g, 'En utrustning är godkänd för högst 1 500 kg och har 30 % av maxkapaciteten kvar')
    steg = [li('30 % kvar betyder att 70 % används', mt(r'0{,}70\cdot1\,500=1\,050\text{ kg}'))]
    return enkel(steg, '1 050 kg',
                 t='En lyftplattform är godkänd för högst 1 500 kg. Just nu finns 30 % av maxkapaciteten kvar som '
                   'säkerhetsmarginal. Hur stor är lasten?', **tal(1050, 'kg'))


def u_7_221(g):
    har(g, 'En utrustning är godkänd för 1500 kg. Minst 15 % av maxkapaciteten')
    steg = [li('12 % marginal: högst 88 % får användas', mt(r'0{,}88\cdot2\,500=2\,200\text{ kg}'))]
    return enkel(steg, '2 200 kg', 'Hur många procent av maxlasten får användas om 12 % ska vara kvar?',
                 t='En gaffeltruck är godkänd för 2 500 kg. Minst 12 % av maxkapaciteten ska lämnas som '
                   'säkerhetsmarginal. Hur tung last får trucken lyfta som mest?', **tal(2200, 'kg'))


def u_7_486(g):
    har(g, 'En lyftanordning klarar 2 000 kg.')
    steg = [li('80 % av 2 000 kg', mt(r'0{,}80\cdot2\,000=1\,600\text{ kg}'))]
    return enkel(steg, '1 600 kg', 'Räkna ut 80 % av 2 000 kg.')


def u_7_487(g):
    har(g, 'En säkring tål 16 A.')
    steg = [li('75 % av 16 A', mt(r'0{,}75\cdot16=12\text{ A}'))]
    return enkel(steg, '12 A', '75 % är tre fjärdedelar.')


def u_7_489(g):
    har(g, 'En hylla tål 90 kg. Du vill lämna 20 % marginal.')
    steg = [li('20 % marginal: högst 80 % får användas', mt(r'0{,}80\cdot90=72\text{ kg}'))]
    return enkel(steg, '72 kg', 'Om 20 % ska vara kvar, hur många procent får du använda?',
                 t='En cykelkärra tål 90 kg. Du vill lämna 20 % marginal. Hur mycket får du lasta i kärran?')


def u_7_771(g):
    har(g, 'En hylla tål 60 kg.')
    steg = [li('80 % av 60 kg', mt(r'0{,}80\cdot60=48\text{ kg}'))]
    return enkel(steg, '48 kg')


def u_7_32(g):
    har(g, 'En lyftögla är märkt med brottgränsen 2 500 N.')
    a = [li('65 % av brottgränsen', mt(r'0{,}65\cdot2\,500=1\,625\text{ N}'))]
    b = [li('Tillåten kraft: 65 % av brottgränsen', mt(r'0{,}65\cdot2\,500=1\,625\text{ N}')),
         li('Lastens tyngd: F = mg', mt(r'150\cdot9{,}82=1\,473\text{ N}'),
            p('1 473 N är mindre än 1 625 N, så lasten är tillåten.'))]
    c = [li('Tillåten kraft: 65 % av brottgränsen', mt(r'0{,}65\cdot2\,500=1\,625\text{ N}')),
         li('Massan: m = F/g', mt(r'm=\frac{1\,625}{9{,}82}\approx165{,}5\text{ kg}'),
            p('En last på 165 kg ligger säkert under gränsen.'))]
    d = flerdel([('Hur stor kraft tillåter regeln?', a, '1 625 N', 'Räkna ut 65 % av 2 500 N.', ''),
                 (r'En last väger 150 kg. Tyngdkraften är \(F=mg\), där \(g=9{,}82\) N/kg. Är lasten tillåten?', b,
                  'Ja, 1 473 N är mindre än 1 625 N.', 'Räkna ut lastens tyngd i newton och jämför med gränsen.', ''),
                 ('Hur tung last får lyftas som mest?', c, 'Ungefär 165 kg.',
                  'Vilken massa ger den tillåtna kraften? Dela med g.', '', {'kgInstruktion': None})],
                g=g, byt=(('a) Hur stor last tillåter regeln?', 'a) Hur stor kraft tillåter regeln?'),
                          ('b) En last väger 150 kg. Tyngdkraften beräknas med', 'b) En last väger 150 kg. '
                           'Tyngdkraften är'),
                          ('c) Vilken är den tyngsta last i kilogram som regeln tillåter?',
                           'c) Hur tung last får lyftas som mest?')),
                kgInstruktion=None, rättSvar=[1625, 'ja', 1625 / 9.82], tolerans=[1e-9, None, 1e-9],
                svarFormat=['numeriskt', 'kort_text', 'numeriskt'], svarEnhet=['N', None, 'kg'])
    # Delkortens texter byggs om med figuren kvar.
    fig = re.search(r'<span class="fig">.*?</span>', g['t'], re.S).group(0)
    intro = ('<p>En lyftögla är märkt med brottgränsen 2 500 N. Enligt arbetsplatsens regler får man högst belasta '
             'den till 65 % av brottgränsen.</p>')
    fragor = ['Hur stor kraft tillåter regeln?',
              r'En last väger 150 kg. Tyngdkraften är \(F=mg\), där \(g=9{,}82\) N/kg. Är lasten tillåten?',
              'Hur tung last får lyftas som mest?']
    for dd, fr in zip(d['delar'], fragor):
        dd['t'] = intro + p(fr) + fig
    return d


# --- Marginal i procent och baklänges ------------------------------------------------------------------------------

def u_7_214(g):
    har(g, 'En utrustning är godkänd för högst 1200 kg och belastas med 900 kg.')
    steg = [li('Ledig kapacitet', mt(r'1\,250-1\,000=250\text{ kg}')),
            li('Marginalen i procent av maxkapaciteten', mt(r'\frac{250}{1\,250}=0{,}20=20\,\%'))]
    return enkel(steg, '20 %',
                 t='En lastbrygga är godkänd för högst 1 250 kg och belastas med 1 000 kg. Hur stor är '
                   'säkerhetsmarginalen i procent av maxkapaciteten?', **tal(20, '%'))


def u_7_215(g):
    har(g, 'En last är 600 kg. Kravet är att 25 % av maxkapaciteten')
    steg = [li('25 % kvar: lasten får vara 75 % av maxkapaciteten', mt(r'0{,}75K=600')),
            li('Dela med 0,75', mt(r'K=\frac{600}{0{,}75}=800\text{ kg}'))]
    return enkel(steg, '800 kg', **tal(800, 'kg'))


def u_7_220(g):
    har(g, 'En konstruktion belastas med 960 kg.')
    steg = [li('20 % kvar: lasten får vara 80 % av maxkapaciteten', mt(r'0{,}80K=1\,120')),
            li('Dela med 0,80', mt(r'K=\frac{1\,120}{0{,}80}=1\,400\text{ kg}'))]
    return enkel(steg, '1 400 kg', 'Lasten på 1 120 kg motsvarar 80 % av den maxkapacitet som söks.',
                 t='Ett bjälklag ska bära en last på 1 120 kg. Minst 20 % av maxkapaciteten ska vara kvar som '
                   'säkerhetsmarginal. Vilken maxkapacitet måste bjälklaget minst vara godkänt för?',
                 **tal(1400, 'kg'))


def u_7_777(g):
    har(g, 'En last på 1 400 kg ska lyftas.')
    steg = [li('30 % kvar: lasten får vara 70 % av maxkapaciteten', mt(r'0{,}70x=1\,400')),
            li('Dela med 0,70', mt(r'x=\frac{1\,400}{0{,}70}=2\,000\text{ kg}'))]
    return enkel(steg, '2 000 kg')


def u_7_216(g):
    har(g, 'Utrustning A: max 2 500 kg, last 2 000 kg.')
    a = [li('Lyftbord A: ledig kapacitet i procent av max', mt(r'\frac{2\,500-2\,000}{2\,500}=0{,}20=20\,\%')),
         li('Lyftbord B: ledig kapacitet i procent av max', mt(r'\frac{1\,800-1\,350}{1\,800}=0{,}25=25\,\%'))]
    b = [li('Skillnaden mellan marginalerna', mt(r'25-20=5\text{ procentenheter}'))]
    return flerdel([('Vilket lyftbord har störst säkerhetsmarginal i procent av sin maxkapacitet?', a, 'B',
                     'Räkna ut den lediga kapaciteten som andel av varje lyftbords egen maxkapacitet.', ''),
                    ('Hur många procentenheter större är den marginalen?', b, '5 procentenheter',
                     'Procentenheter är skillnaden mellan två procentsatser.',
                     '<p><em>Marginalerna är 20 % för A och 25 % för B.</em></p>')],
                   intro='Lyftbord A är godkänt för 2 500 kg och bär 2 000 kg. Lyftbord B är godkänt för 1 800 kg '
                         'och bär 1 350 kg.', tolerans=[None, 1e-9])


def u_7_219(g):
    har(g, 'En utrustning är godkänd för 3 200 kg och belastas med 2 560 kg.')
    steg = [li('Ledig kapacitet', mt(r'3\,200-2\,560=640\text{ kg}')),
            li('Marginalen jämförs med maxkapaciteten', mt(r'\frac{640}{3\,200}=0{,}20=20\,\%'),
               p('Eleven delade med lasten 2 560 kg i stället för med maxkapaciteten 3 200 kg.'))]
    return enkel(steg, 'Eleven använder fel nämnare; marginalen ska jämföras med maxkapaciteten och är '
                       '640/3 200 = 20 %.')


def u_7_495(g):
    har(g, 'En last på 900 kg lyfts med en utrustning som klarar 1 500 kg.')
    steg = [li('Lasten som andel av maxlasten', mt(r'\frac{900}{1\,500}=0{,}60=60\,\%'))]
    return enkel(steg, '60 %', 'Hur stor del av 1 500 kg är 900 kg?', **tal(60, '%'))


def u_7_775(g):
    har(g, 'En lyftanordning klarar 900 kg och lyfter just nu 720 kg.')
    steg = [li('Lasten som andel av maxlasten', mt(r'\frac{720}{900}=0{,}80=80\,\%'))]
    return enkel(steg, '80 %', **tal(80, '%'))


def u_7_776(g):
    har(g, 'En kran klarar 2 000 kg och lyfter 1 700 kg.')
    steg = [li('Ledig kapacitet', mt(r'2\,000-1\,700=300\text{ kg}')),
            li('Marginalen i procent av maxlasten', mt(r'\frac{300}{2\,000}=0{,}15=15\,\%'))]
    return enkel(steg, '15 %', **tal(15, '%'))


# --- Säkerhetsfaktor -----------------------------------------------------------------------------------------------

def u_7_488(g):
    har(g, 'En byggställning tål 300 kg/m².')
    steg = [li('Dela med säkerhetsfaktorn 1,5', mt(r'\frac{300}{1{,}5}=200\text{ kg/m}^2'))]
    return dict(enkel(steg, '200 kg/m²', 'Dela den last ställningen tål med säkerhetsfaktorn.'),
                t=bt(g, (' Svara i kg/m².', '')))


def u_7_490(g):
    har(g, 'En kran klarar som mest 5 ton. Säkerhetsfaktorn är 2.')
    steg = [li('Dela med säkerhetsfaktorn 2', mt(r'\frac{5}{2}=2{,}5\text{ ton}'))]
    return enkel(steg, '2,5 ton', 'Säkerhetsfaktorn 2 betyder hälften.')


def u_7_491(g):
    har(g, 'Ett rep går sönder vid en kraft på 12 kN.')
    steg = [li('Dela brottkraften med säkerhetsfaktorn 4', mt(r'\frac{12}{4}=3\text{ kN}'))]
    return dict(enkel(steg, '3 kN', 'Hur mycket är en fjärdedel av 12 kN?'), t=bt(g, (' Svara i kN.', '')))


def u_7_493(g):
    har(g, 'En balk ska bära 480 kg. Säkerhetsfaktorn ska vara 2,5.')
    steg = [li('Multiplicera lasten med säkerhetsfaktorn 2,5', mt(r'480\cdot2{,}5=1\,200\text{ kg}'))]
    return dict(enkel(steg, '1 200 kg', 'Här är det balken som ska klara mer än lasten. Ska du multiplicera eller '
                                        'dela?'), t=bt(g, (' Svara i kg.', '')))


def u_7_499(g):
    har(g, 'Ett bord tål 120 kg. Säkerhetsfaktorn är 1,6')
    steg = [li('Dela med säkerhetsfaktorn 1,6', mt(r'\frac{120}{1{,}6}=75\text{ kg}'))]
    return enkel(steg, '75 kg', 'Dela 120 kg med 1,6.')


def u_7_536(g):
    har(g, 'En lyftstropp har brottlasten 3 600 kg.')
    steg = [li('Dela brottlasten med säkerhetsfaktorn 6', mt(r'\frac{3\,600}{6}=600\text{ kg}'))]
    return enkel(steg, '600 kg', 'Säkerhetsfaktorn 6 betyder att stroppen bara får bära en sjättedel av brottlasten.')


def u_7_772(g):
    har(g, 'Ett rep går sönder vid 4 500 N.')
    steg = [li('Dela brottlasten med säkerhetsfaktorn 3', mt(r'\frac{4\,500}{3}=1\,500\text{ N}'))]
    return enkel(steg, '1 500 N')


def u_7_778(g):
    har(g, 'En lyftstropp har brottlasten 9 000 N och får belastas med högst 1 800 N.')
    steg = [li('Säkerhetsfaktor = brottlast / tillåten last', mt(r'\frac{9\,000}{1\,800}=5'))]
    return enkel(steg, '5')


def u_7_525(g):
    har(g, 'Två lyftband har vardera brottlasten 2 400 kg.')
    steg = [li('Det ett band får bära: dela med säkerhetsfaktorn 4', mt(r'\frac{2\,400}{4}=600\text{ kg}')),
            li('Bandet som bär 60 % sätter gränsen', mt(r'0{,}60L\le600'), mt(r'L\le\frac{600}{0{,}60}=1\,000\text{ kg}')),
            li('Jämför med en rak upphängning', p('Om lasten hade hängt jämnt hade varje band burit hälften, och då '
                                                  'hade 1 200 kg varit tillåtet. Den sneda upphängningen minskar den '
                                                  'tillåtna lasten med 200 kg.'))]
    return enkel(steg, 'Högst 1 000 kg.', **tal(1000, 'kg'))


# --- Det som återstår och avrundning nedåt -------------------------------------------------------------------------

def u_7_492(g):
    har(g, 'En hiss tar högst 630 kg. Varje person räknas som 75 kg.')
    steg = [li('Maxlast delat med vikten per person', mt(r'\frac{630}{75}=8{,}4')),
            li('Avrunda nedåt', p('9 personer skulle väga 675 kg, och det är för mycket.'))]
    return enkel(steg, '8 personer', 'Hur många gånger ryms 75 kg i 630 kg? Kan man avrunda uppåt?',
                 svarEnhet='personer')


def u_7_494(g):
    har(g, 'En elkabel tål 25 A.')
    steg = [li('Apparaterna drar tillsammans', mt(r'9+6+4{,}5=19{,}5\text{ A}')),
            li('Det som återstår av 25 A', mt(r'25-19{,}5=5{,}5\text{ A}'))]
    return enkel(steg, '5,5 A', 'Lägg ihop strömmen för apparaterna och dra bort från 25 A.')


def u_7_496(g):
    har(g, 'En släpvagn har totalvikten 1 300 kg och tjänstevikten 420 kg.')
    steg = [li('Tillåten last = totalvikt − tjänstevikt', mt(r'2\,800-2\,050=750\text{ kg}')),
            li('10 % marginal: lasta högst 90 %', mt(r'0{,}90\cdot750=675\text{ kg}'))]
    return enkel(steg, '675 kg', 'Hur mycket last får bilen ta enligt registreringen? Ta sedan bort 10 %.',
                 t='En pickup har totalvikten 2 800 kg och tjänstevikten 2 050 kg. Du vill ha 10 % marginal på den '
                   'tillåtna lasten. Hur många kg får du lasta?', **tal(675, 'kg'))


def u_7_497(g):
    har(g, 'En lastpall väger 25 kg och får totalt väga högst 800 kg.')
    steg = [li('Det som får läggas på pallen', mt(r'800-25=775\text{ kg}')),
            li('Antal kartonger, avrundat nedåt', mt(r'\frac{775}{18}\approx43{,}1'),
               p('44 kartonger skulle väga 792 kg, och med pallen blir det för mycket.'))]
    return enkel(steg, '43 kartonger', 'Pallen räknas också in i de 800 kg.', svarEnhet='kartonger')


def u_7_498(g):
    har(g, 'En stege är märkt för 150 kg. En hantverkare väger 92 kg.')
    steg = [li('Det som återstår när hantverkaren står på stegen', mt(r'150-92=58\text{ kg}'))]
    return enkel(steg, '58 kg', 'Hur mycket av stegens 150 kg tar hantverkaren själv?')


def u_7_770(g):
    har(g, 'En stege är märkt för högst 125 kg. En målare väger 84 kg.')
    steg = [li('Det som återstår när målaren står på stegen', mt(r'125-84=41\text{ kg}'))]
    return enkel(steg, '41 kg')


def u_7_774(g):
    har(g, 'En säkring tål 10 A.')
    steg = [li('Apparaterna drar tillsammans', mt(r'4{,}5+2{,}3=6{,}8\text{ A}')),
            li('Det som återstår av 10 A', mt(r'10-6{,}8=3{,}2\text{ A}'))]
    return enkel(steg, '3,2 A')


def u_7_773(g):
    har(g, 'En hiss är godkänd för 1 000 kg.')
    steg = [li('85 % av 1 000 kg får användas', mt(r'0{,}85\cdot1\,000=850\text{ kg}')),
            li('Antal personer, avrundat nedåt', mt(r'\frac{850}{80}\approx10{,}6'),
               p('11 personer skulle väga 880 kg, och det är för mycket.'))]
    return enkel(steg, '10 personer')


def u_7_780(g):
    har(g, 'En släpvagn har totalvikten 1 500 kg och tjänstevikten 450 kg.')
    steg = [li('Tillåten last = totalvikt − tjänstevikt', mt(r'1\,500-450=1\,050\text{ kg}')),
            li('10 % marginal: lasta högst 90 %', mt(r'0{,}90\cdot1\,050=945\text{ kg}')),
            li('Antal lådor', mt(r'\frac{945}{35}=27'))]
    return enkel(steg, '27 lådor')


def u_7_535(g):
    har(g, 'En kran får enligt tillverkaren lyfta högst 5,0 ton.')
    steg = [li('80 % av 5 000 kg får användas', mt(r'0{,}80\cdot5\,000=4\,000\text{ kg}')),
            li('Dra bort lyftoket', mt(r'4\,000-120=3\,880\text{ kg}')),
            li('Antal block, avrundat nedåt', mt(r'\frac{3\,880}{155}\approx25{,}03'),
               p('26 block skulle väga 4 030 kg, och med oket blir det 4 150 kg.'))]
    return enkel(steg, '25 block', **tal(25, 'block'))


def u_7_21(g):
    har(g, 'Vatten utvidgas ungefär 2 % när det värms från 10 °C till 80 °C.')
    a = [li('2 % av 240 liter', mt(r'0{,}02\cdot240=4{,}8\text{ liter}'))]
    b = [li('Volymökningen', mt(r'0{,}02\cdot240=4{,}8\text{ liter}')),
         li('Kärlet ska rymma 1,5 gånger ökningen', mt(r'1{,}5\cdot4{,}8=7{,}2\text{ liter}'))]
    c = [li('20 % reserv utöver minimivolymen', mt(r'7{,}2\cdot1{,}20=8{,}64\text{ liter}')),
         li('Välj det minsta kärl som räcker', p('8 liter är för litet. Det minsta kärlet som räcker är 12 liter.'))]
    intro = ('Vatten utvidgas ungefär 2 % när det värms från 10 °C till 80 °C. Ett värmesystem innehåller 240 liter '
             'vatten. Ett expansionskärl tar hand om vattnet som blir över.')
    return flerdel([('Hur mycket ökar vattnets volym?', a, '4,8 liter', 'Räkna ut 2 % av 240 liter.', ''),
                    ('Enligt en branschregel ska expansionskärlet rymma minst 1,5 gånger volymökningen. Hur stort '
                     'måste kärlet minst vara?', b, '7,2 liter', 'Multiplicera volymökningen med 1,5.',
                     '<p><em>Volymökningen är 4,8 liter.</em></p>'),
                    ('Företaget vill ha 20 % extra reserv utöver branschregelns minimivolym. Kärl finns på 8, 12 och '
                     '18 liter. Vilket är det minsta kärl som räcker?', c, '12 liter',
                     'Lägg till 20 % på minimivolymen och jämför med kärlen.',
                     '<p><em>Branschregelns minimivolym är 7,2 liter.</em></p>')],
                   intro=intro, ledtrad='Skilj på volymökningen, branschregelns faktor 1,5 och företagets extra 20 %.',
                   **flera([4.8, 7.2, 12], ['liter', 'liter', 'liter']))


# --- Begrepp -------------------------------------------------------------------------------------------------------

def u_7_500(g):
    har(g, 'En hiss får ta 8,4 personer enligt beräkningen.')
    steg = [li('En säkerhetsgräns får inte överskridas', p('Med 9 personer blir lasten större än hissens maxlast. '
                                                           'Därför avrundar man nedåt till 8.'))]
    return enkel(steg, 'Nedåt till 8, eftersom maxlasten inte får överskridas.',
                 'Vad händer om 9 personer går in i hissen?')


def u_7_501(g):
    har(g, 'Varför används säkerhetsfaktorer i byggnadskonstruktion?')
    steg = [li('Allt går inte att förutse exakt', p('Virke och stål kan vara svagare än väntat, lasten kan bli '
                                                    'större, och beräkningarna bygger på förenklingar. '
                                                    'Säkerhetsfaktorn ger marginal för det.'))]
    return enkel(steg, 'För att ta hänsyn till osäkerheter i material, laster och beräkningar.',
                 'Vad kan bli annorlunda i verkligheten än i beräkningen?')


def u_7_779(g):
    har(g, 'En beräkning visar att 23,6 kartonger ryms på en pall')
    steg = [li('Avrunda nedåt när en gräns inte får passeras', p('Med 24 kartonger överskrids maxlasten, och man '
                                                                 'kan inte lasta en del av en kartong.'))]
    return enkel(steg, '23')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
