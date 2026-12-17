r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `samhallsliv` (Matematik i samhälle och historia, 57 uppgifter).

Brister:
- Facit var en till tre rader utan rubrik. 6.05, 6.95, 6.101 och 6.136 hade mallrubriken ”Steg 1:”. Nu har varje steg
  en rubrik med regeln eller formeln: ”Flera förändringar: multiplicera förändringsfaktorerna”, ”Viktat medelvärde”,
  ”Exponentiell modell: \(P(t)=P_0\cdot a^t\)” osv.
- Kloner och nästan-kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 6.99, 6.108 | 6.102 a (energi per hushåll · antal hushåll) | pizzeria: pris +20 %, antal −10 % (+8 %); badhus: pris −12 %, besökare +10 % (−3,2 %) |
  | 6.109 | 6.22 (elanvändning i kWh, procentuell minskning) | vattenförbrukning 250 → 215 m³ (14 %) |
  | 6.98 | 6.101 (pris upp och ned lika många procent) | fond +50 % och −50 % |
  | 6.116 | 6.38 (1,8 % årlig ökning) | 2,5 % per år, 7 år |
  | 6.117 | 6.120 (månadskort och enkelbiljett) | årskort på gym, 4 680 kr och 156 pass (30 kr) |

- Abstrakta sammanhang har fått verkliga: 6.17 (sålt soffa), 6.35 (Elin tänker på ett tal; texten nämnde en figur som
  inte fanns), 6.103 (bil och buss), 6.104 (Lisas resor till jobbet), 6.105 (solpaneler på en villa), 6.107
  (skolrestaurang), 6.114 (vårdcentral), 6.137 (kafé).
- 6.24: texten sa att priset ”ser ut att tredubblas”, men med axeln 98–104 ser det ut som en fördubbling. Uppgiften har
  fått ett stapeldiagram.
- 6.40: två meningslösa alternativ (”procent får bara användas upp till 50 %”, ”92 är inte ett heltal”) är utbytta.
- 6.412 och 6.414: alternativen ”Pythagoras ensam” och ”Pascal och Fermat endast” heter nu ”Pythagoras” och ”Pascal och
  Fermat”. 6.413: ”Venn-diagram” stavas ”Venndiagram”.
- Svar lagras oavrundade med svarEnhet (6.103 = 100/3, 6.106, 6.111, 6.112 b = 42/216). Svar i procent, kronor, kWh,
  m³, minuter, år och antal har svarEnhet.
- Låst värde behålls: 6.38 har miniräknare men inte GeoGebra (tools/ma1-verktyg-2026-10-15.test.js).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-samhallsliv-2026-12-17.py [--skriv]
"""
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad, svg, tt, linje, rekt, INK, BLA  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor, nara  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'samhallsliv'

FORAND = r'Procentuell förändring: \(\dfrac{\text{nytt}-\text{gammalt}}{\text{gammalt}}\)'
MINSK = r'Procentuell minskning: \(\dfrac{\text{minskningen}}{\text{värdet före}}\)'
ANDEL = r'Andel: \(\dfrac{\text{delen}}{\text{det hela}}\)'
DEL = 'Del = andel · det hela'
FLERA = 'Flera förändringar: multiplicera förändringsfaktorerna'
EXP = r'Exponentiell modell: \(y=C\cdot a^t\)'


def ratt(g):
    r = [a['txt'] for a in g['alternativ'] if a['ratt']]
    assert len(r) == 1, g['id']
    return r[0]


def alt(*rader):
    ut = [{'txt': t, 'ratt': True} if k is None else {'txt': t, 'ratt': False, 'kommentar': k} for t, k in rader]
    assert sum(a['ratt'] for a in ut) == 1
    return ut


def byt_alt(g, gammal, ny):
    ut = [dict(a) for a in g['alternativ']]
    hit = [a for a in ut if a['txt'] == gammal]
    assert len(hit) == 1, (g['id'], gammal)
    hit[0]['txt'] = ny
    return ut


def val(g, steg, ledtrad=None, **o):
    svar = ratt(dict(g, **{k: v for k, v in o.items() if k == 'alternativ'}))
    return enkel(steg, svar, ledtrad, **o)


def tal(g, varde, enhet, **o):
    """Numeriskt svar som lagras exakt och rättas med enhet."""
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


# --- Problemlösning i vardagen ------------------------------------------------------------------------------------

def u_6_03(g):
    har(g, r'uppfyller \(\frac{c}{18}=\frac{5}{d}\)')
    a = [li(r'Korsmultiplicera: om \(\dfrac{a}{b}=\dfrac{c}{d}\) är \(ad=bc\)', mt(r'c\cdot d=18\cdot5=90')),
         li('Välj två positiva heltal med produkten 90', p(r'Till exempel är \(9\cdot10=90\). Kontroll:'),
            mt(r'\frac{9}{18}=\frac12=\frac{5}{10}'))]
    b = [li(r'Villkoret är att produkten \(cd\) är 90', p('Varje par av positiva heltal med produkten 90 fungerar, '
                                                           'och inga andra par.')),
         li('Alla faktorpar till 90', al(r'(1,90),\ (2,45),\ (3,30)', r'(5,18),\ (6,15),\ (9,10)'),
            p(r'Varje par fungerar också i omvänd ordning, till exempel \((90,1)\).'))]
    return dict(s=delad([facit(a, r'Till exempel \((c,d)=(9,10)\).'),
                         facit(b, r'Alla par med \(cd=90\), alltså de sex faktorparen ovan och samma par i omvänd '
                                  'ordning (12 par).')]))


def u_6_17(g):
    har(g, 'Anna får dubbelt så mycket som Björn.')
    steg = [li('Inför en variabel för Björns del', p(r'Låt Björn få \(x\) kr. Då får Anna \(2x\) kr och Cecilia '
                                                     r'\(x+500\) kr.')),
            li('Summan av delarna är 4 500 kr', al(r'x+2x+(x+500)=4\,500', r'4x+500=4\,500', r'4x=4\,000',
                                                   r'x=1\,000')),
            li('Räkna ut Annas och Cecilias delar och kontrollera summan',
               al(r'\text{Anna: }2\cdot1\,000=2\,000', r'\text{Cecilia: }1\,000+500=1\,500',
                  r'2\,000+1\,000+1\,500=4\,500'))]
    return enkel(steg, 'Anna får 2 000 kr, Björn 1 000 kr och Cecilia 1 500 kr.',
                 'Låt Björns del vara x kr. Skriv Annas och Cecilias delar med x och använd att summan är 4 500 kr.',
                 t='Anna, Björn och Cecilia har sålt en soffa som de köpte tillsammans och delar på de 4 500 kr de '
                   'fick. Anna får dubbelt så mycket som Björn, och Cecilia får 500 kr mer än Björn. Hur mycket får '
                   'var och en?')


def u_6_18(g):
    har(g, 'En buss har 52 platser.')
    steg = [li('Följ antalet passagerare hållplats för hållplats', al(r'\text{Efter första: }18',
                                                                      r'\text{Efter andra: }18-9+15=24')),
            li('Lediga platser = alla platser − passagerare', mt(r'52-24=28'))]
    return enkel(steg, '28 lediga platser.', **tal(g, 28, 'platser'))


def u_6_35(g):
    har(g, 'Ett tal står i mitten av en figur.')
    steg = [li(r'Låt talet vara \(x\) och skriv båda räknesätten', al(r'3x+4', r'5x-10')),
            li('Resultaten är lika, så uttrycken bildar en ekvation', al(r'3x+4=5x-10', r'14=2x', r'x=7')),
            li('Kontrollera', al(r'3\cdot7+4=25', r'5\cdot7-10=25'))]
    return enkel(steg, 'Elin tänker på talet 7.',
                 r'Låt talet vara \(x\). Vilken ekvation får du när de två räknesätten ska ge samma resultat?',
                 t='Elin tänker på ett tal. Om hon multiplicerar talet med 3 och lägger till 4 får hon samma resultat '
                   'som om hon multiplicerar talet med 5 och drar bort 10. Vilket tal tänker Elin på?')


def u_6_117(g):
    har(g, 'Ett månadskort kostar 720 kr.')
    steg = [li('Antal pass på ett år = pass per vecka · antal veckor', mt(r'3\cdot52=156')),
            li('Pris per pass = årskortets pris / antal pass', mt(r'\frac{4\,680}{156}=30'))]
    return enkel(steg, 'Varje pass kostar 30 kr.', 'Räkna först ut hur många gånger Sara tränar på ett år.',
                 t='Ett årskort på gymmet kostar 4 680 kr. Sara tränar 3 gånger i veckan under årets alla 52 veckor. '
                   'Vad kostar varje träningspass med årskortet?', miniräknare=True, **tal(g, 30, 'kr'))


def u_6_120(g):
    har(g, 'Enkelbiljett kostar 32 kr.')
    steg = [li(r'Kostnad med enkelbiljetter: \(32n\) kr för \(n\) resor'),
            li(r'Månadskortet är billigare när \(32n\gt690\)', mt(r'n\gt\frac{690}{32}\approx21{,}6')),
            li('Antalet resor är ett heltal, så pröva 21 och 22', al(r'21\cdot32=672\lt690', r'22\cdot32=704\gt690'))]
    return enkel(steg, 'Från 22 resor i månaden.',
                 r'Jämför kostnaden \(32n\) kr med 690 kr. Antalet resor är ett heltal, så tänk på åt vilket håll du '
                 'ska avrunda.',
                 t='En enkelbiljett på bussen kostar 32 kr och ett månadskort kostar 690 kr.</p><p>Från hur många '
                   'enkelresor under en månad blir månadskortet billigare?', **tal(g, 22, 'resor'))


def u_6_135(g):
    har(g, 'En förening hyr en lokal för 3 600 kr.')
    steg = [li('Intäkten måste täcka både hyran och överskottet', mt(r'3\,600+1\,200=4\,800')),
            li(r'Intäkten är \(150x\) kr för \(x\) deltagare', al(r'150x\ge4\,800', r'x\ge\frac{4\,800}{150}=32')),
            li('Kontrollera', mt(r'32\cdot150=4\,800'))]
    return enkel(steg, 'Det behövs minst 32 deltagare.', **tal(g, 32, 'deltagare'))


# --- Procent i samhället ------------------------------------------------------------------------------------------

def u_6_21(g):
    har(g, 'En kommunbudget är 240 miljoner kronor.')
    steg = [li(DEL, p('15 % skrivs 0,15.'), mt(r'0{,}15\cdot240=36'))]
    return enkel(steg, '36 miljoner kronor.', '15 % är 0,15 av hela budgeten på 240 miljoner kronor.',
                 t='En kommun har en budget på 240 miljoner kronor. 15 % av budgeten går till fritid och kultur. Hur '
                   'många miljoner kronor är det?', **tal(g, 36, 'Mkr'))


def u_6_22(g):
    har(g, 'Ett hushåll minskar sin elanvändning från 9 600 kWh')
    steg = [li('Minskningen i kWh', mt(r'9\,600-8\,160=1\,440')),
            li(MINSK, mt(r'\frac{1\,440}{9\,600}=0{,}15=15\,\%'))]
    return enkel(steg, 'Elanvändningen har minskat med 15 %.', **tal(g, 15, '%'))


def u_6_109(g):
    har(g, 'Ett hushåll minskar sin elanvändning från 12 500 kWh')
    steg = [li('Minskningen i m³', mt(r'250-215=35')),
            li(MINSK, mt(r'\frac{35}{250}=0{,}14=14\,\%'))]
    return enkel(steg, 'Förbrukningen har minskat med 14 %.', 'Dela minskningen med förbrukningen före.',
                 t='Familjen Berg minskar sin vattenförbrukning från 250 m³ till 215 m³ per år genom att duscha '
                   'kortare. Hur många procent har förbrukningen minskat?', **tal(g, 14, '%'))


def u_6_119(g):
    har(g, 'Antalet invånare ökar från 32 000 till 33 280 på ett år.')
    steg = [li('Ökningen', mt(r'33\,280-32\,000=1\,280')),
            li(FORAND, mt(r'\frac{1\,280}{32\,000}=0{,}04=4\,\%'))]
    return enkel(steg, 'Antalet invånare har ökat med 4 %.', **tal(g, 4, '%'))


def u_6_113(g):
    har(g, 'Hur många invånare motsvarar ökningen ungefär?')
    steg = [li(DEL, p('1,2 % skrivs 0,012.'), mt(r'0{,}012\cdot84\,000=1\,008'))]
    return enkel(steg, 'Kommunen får 1 008 fler invånare.',
                 t='En kommun har 84 000 invånare. Befolkningen ökar med 1,2 % på ett år. Hur många fler invånare har '
                   'kommunen efter ett år?', **tal(g, 1008, 'invånare'))


def u_6_115(g):
    har(g, 'En skola har plats för 900 elever')
    steg = [li(ANDEL, mt(r'\frac{765}{900}=0{,}85=85\,\%'))]
    return enkel(steg, '85 % av platserna är fyllda.', **tal(g, 85, '%'))


def u_6_139(g):
    har(g, 'En biograf har 180 platser.')
    steg = [li('Andelen upptagna platser', mt(r'100\,\%-35\,\%=65\,\%')),
            li(DEL, mt(r'0{,}65\cdot180=117'))]
    return enkel(steg, '117 personer sitter i salongen.', **tal(g, 117, 'personer'))


def u_6_122(g):
    har(g, 'En kommun har 54 000 invånare och en yta på 180 km².')
    steg = [li('Befolkningstäthet = antal invånare / area', mt(r'\frac{54\,000}{180}=300'))]
    return enkel(steg, '300 invånare/km².', **tal(g, 300, 'invånare/km²'))


def u_6_98(g):
    har(g, 'Ett pris höjs med 50 % och sänks sedan med 50 %.')
    steg = [li('Förändringsfaktorer', p('En ökning med 50 % ger faktorn 1,50 och en minskning med 50 % ger 0,50.')),
            li(FLERA, mt(r'1{,}50\cdot0{,}50=0{,}75=75\,\%')),
            li('Kontrollera med ett startvärde på 100 kr', al(r'100\cdot1{,}50=150', r'150\cdot0{,}50=75'),
               p('Minskningen räknas på 150 kr och blir därför större i kronor än ökningen.'))]
    return enkel(steg, 'Fonden är värd 75 % av startvärdet.',
                 'Pröva med att fonden är värd 100 kr från början. Minskningen räknas på det nya, högre värdet.',
                 t='Värdet på en fond ökar med 50 % ett år och minskar med 50 % året efter. Hur stort är fondens '
                   'värde efter de två åren, i procent av värdet från början?', **tal(g, 75, '%'))


def u_6_05(g):
    har(g, 'Priset sänks först 20 % och sedan ytterligare 20 %')
    steg = [li('Den andra sänkningen räknas på det redan sänkta priset', p('Pröva med ett pris på 100 kr.'),
               al(r'100\cdot0{,}80=80\text{ kr}', r'80\cdot0{,}80=64\text{ kr}'),
               p('Den andra sänkningen är bara 16 kr, inte 20 kr.')),
            li(FLERA, mt(r'0{,}80\cdot0{,}80=0{,}64'), p('Priset blir 64 % av det ursprungliga, alltså 36 % lägre.'))]
    return enkel(steg, 'Påståendet är fel eftersom den andra sänkningen räknas på ett lägre pris. Den totala '
                       'sänkningen är 36 %.')


def u_6_101(g):
    har(g, 'En butik höjer först ett pris med 30 % och sänker det sedan med 30 %.')
    steg = [li('Räkna höjningen och sänkningen i tur och ordning', al(r'200\cdot1{,}30=260\text{ kr}',
                                                                     r'260\cdot0{,}70=182\text{ kr}')),
            li('Sänkningen räknas på ett större belopp', p('Höjningen är 30 % av 200 kr, alltså 60 kr. Sänkningen '
                                                            'är 30 % av 260 kr, alltså 78 kr.')),
            li(FLERA, mt(r'1{,}30\cdot0{,}70=0{,}91'), p('Priset blir 91 % av det ursprungliga, alltså 9 % lägre.'))]
    return enkel(steg, 'Priset blir 182 kr, inte 200 kr. Påståendet är fel eftersom sänkningen räknas på det högre '
                       'priset.')


def u_6_99(g):
    har(g, 'Ett områdes genomsnittliga elanvändning per hushåll minskar med 10 %')
    alternativ = alt(('Intäkterna ökar med 10 %.', 'Procentsatser kan inte adderas eller subtraheras. Multiplicera '
                      'förändringsfaktorerna: 1,20 · 0,90 = 1,08.'),
                     ('Intäkterna ökar med 8 %.', None),
                     ('Intäkterna ökar med 20 %.', 'Då har du inte räknat med att pizzerian säljer färre pizzor.'),
                     ('Intäkterna minskar med 8 %.', 'Faktorn 1,20 · 0,90 = 1,08 är större än 1, så intäkterna '
                      'ökar.'))
    steg = [li('Intäkt = pris · antal sålda pizzor'),
            li(FLERA, mt(r'1{,}20\cdot0{,}90=1{,}08'), p('Faktorn 1,08 betyder en ökning med 8 %.')),
            li('Kontrollera med påhittade tal', p('100 pizzor för 100 kr ger 10 000 kr. Efteråt säljs 90 pizzor för '
                                                  '120 kr, alltså 10 800 kr.'))]
    return val(g, steg, 'Intäkten är pris gånger antal. Vilka förändringsfaktorer har priset och antalet?',
               t='En pizzeria höjer priset på sina pizzor med 20 %. Efter höjningen säljer den 10 % färre pizzor. Hur '
                 'förändras pizzerians intäkter från pizzorna?', alternativ=alternativ)


def u_6_108(g):
    har(g, 'Den genomsnittliga elanvändningen per hushåll minskar med 12 %')
    steg = [li('Intäkt = entrépris · antal besökare'),
            li(FLERA, mt(r'0{,}88\cdot1{,}10=0{,}968')),
            li('Faktorn 0,968 är mindre än 1, alltså en minskning', mt(r'1-0{,}968=0{,}032=3{,}2\,\%'))]
    return enkel(steg, 'Intäkterna minskar med 3,2 %.',
                 'Du kan inte räkna −12 % + 10 %. Skriv förändringsfaktorerna för priset och för antalet besökare och '
                 'multiplicera dem.',
                 t='Ett badhus sänker entrépriset med 12 %. Efter sänkningen kommer det 10 % fler besökare. Med hur '
                   'många procent minskar badhusets intäkter från entréerna?', **tal(g, 3.2, '%'))


def u_6_102(g):
    har(g, 'I en kommun minskar den genomsnittliga energianvändningen per hushåll med 15 %')
    a = [li('Total energianvändning = antal hushåll · användning per hushåll'),
         li(FLERA, mt(r'1{,}25\cdot0{,}85=1{,}0625'), p('Faktorn är större än 1, alltså en ökning.'))]
    b = [li(r'Låt \(q\) vara förändringsfaktorn per hushåll', p('Totalt ska faktorn bli 0,90.'),
            mt(r'1{,}25\cdot q=0{,}90')),
         li(r'Lös ut \(q\)', mt(r'q=\frac{0{,}90}{1{,}25}=0{,}72'), p('Faktorn 0,72 betyder en minskning med 28 %.'))]
    c = [li('Ett procenttal måste ha något att räknas på', p('”15 % lägre” kan gälla varje hushåll eller hela '
                                                             'kommunen.')),
         li('Per hushåll och totalt kan gå åt olika håll', p('I a) minskar användningen per hushåll med 15 %, men den '
                                                             'totala användningen ökar eftersom det blir fler '
                                                             'hushåll.'))]
    return dict(s=delad([facit(a, 'Den totala energianvändningen ökar med 6,25 %.'),
                         facit(b, 'Användningen per hushåll måste minska med 28 %.'),
                         facit(c, 'Utan att veta vad procenten räknas på går det inte att säga om den totala '
                                  'användningen har minskat.')]))


def u_6_110(g):
    har(g, 'En verksamhet har 80 ton avfall per år')
    steg = [li('Återvunnen mängd i dag', mt(r'0{,}45\cdot80=36\text{ ton}')),
            li('Både den återvunna och den totala mängden ändras', al(r'\text{Återvunnet: }36\cdot1{,}20=43{,}2',
                                                                      r'\text{Totalt: }80\cdot0{,}90=72')),
            li(ANDEL, mt(r'\frac{43{,}2}{72}=0{,}60=60\,\%'))]
    return enkel(steg, '60 % av avfallet återvinns.',
                 t='Ett företag har 80 ton avfall per år och återvinner 45 % av det. Nästa år minskar den totala '
                   'mängden avfall med 10 %, samtidigt som mängden återvunnet avfall ökar med 20 %.</p><p>Hur stor '
                   'andel av avfallet återvinns då?', **tal(g, 60, '%'))


# --- Kritisk granskning -------------------------------------------------------------------------------------------

def u_6_23(g):
    har(g, 'Diagrammet visar värdena 96 och 100 men y-axeln börjar vid 94.')
    steg = [li('Jämför staplarnas höjd i diagrammet', p('Axeln börjar vid 94. Stapel A är därför 2 enheter hög och '
                                                        'stapel B 6 enheter, så B ser tre gånger så hög ut.')),
            li(FORAND, mt(r'\frac{100-96}{96}\approx0{,}042'), p('I verkligheten är B bara drygt 4 % större än A.'))]
    return val(g, steg)


def _stapel_6_24():
    def y(v):
        return 190 - (v - 98) * 25
    kropp = [tt(12, 22, 'Pris (kr)', 13, 'start')]
    for v in (98, 100, 102, 104):
        kropp += [linje(60, y(v), 320, y(v), '#d7e0e7', 1), tt(52, y(v) + 4.5, str(v), 13, 'end')]
    for x, namn, v in ((100, 'januari', 100), (210, 'juni', 102)):
        kropp += [rekt(x, y(v), 70, 190 - y(v), '#cfe3f0', BLA, 2, 0), tt(x + 35, y(v) - 8, f'{v} kr', 13),
                  tt(x + 35, 210, namn, 13)]
    kropp += [linje(60, 30, 60, 190, INK, 1.6), linje(60, 190, 320, 190, INK, 1.6)]
    return svg(340, 225, ''.join(kropp), 'stapeldiagram över kaffepriset där y-axeln börjar vid 98 kr')


def u_6_24(g):
    har(g, 'Ett diagram över ett pris visar y-axeln från 98 kr till 104 kr.')
    a = [li(FORAND, mt(r'\frac{102-100}{100}=0{,}02=2\,\%'))]
    b = [li('Staplarna börjar vid 98 kr, inte vid 0', p('I diagrammet är stapeln för januari 2 kr hög och stapeln för '
                                                        'juni 4 kr hög. Därför ser juni-stapeln dubbelt så hög ut.'))]
    c = [li('Med y-axeln från 0 blir staplarna 100 och 102 kr höga', mt(r'\frac{102}{100}=1{,}02'),
            p('Juni-stapeln blir bara 2 % högre än januari-stapeln.'))]
    t = (p('En nyhetssajt visar hur priset på ett paket kaffe har ändrats. Priset har gått från 100 kr till 102 kr, '
           'men i diagrammet ser det ut som om priset har fördubblats.') + _stapel_6_24()
         + p('a) Hur många procent har priset ökat?<br>b) Förklara varför diagrammet kan uppfattas som '
             'missvisande.<br>c) Hur skulle diagrammet se ut om y-axeln började vid 0?'))
    return dict(t=t, s=delad([facit(a, 'Priset har ökat med 2 %.'),
                              facit(b, 'Y-axeln börjar vid 98 kr, så en ökning med 2 % ser ut som en fördubbling.'),
                              facit(c, 'Staplarna skulle bli nästan lika höga, vilket stämmer med den verkliga '
                                       'ökningen.')]),
                ledtrad=p('Räkna först ut den verkliga ökningen. Hur höga är staplarna i diagrammet om man räknar från '
                          '98 kr?'))


def u_6_95(g):
    har(g, 'En graf över försäljning börjar y-axeln vid 980')
    fig = re.search(r'<span class="fig">[\s\S]*?</svg></span>', g['s']).group(0)
    steg = [li(FORAND, mt(r'\frac{1\,020-1\,000}{1\,000}=0{,}02=2\,\%')),
            li('Axeln börjar vid 980, inte vid 0', p('I grafen ligger 1 000 två steg över axelns början och 1 020 fyra '
                                                     'steg över. Ökningen ser därför ut som en fördubbling.')),
            li('Med y-axeln från 0 syns hur liten ökningen är', fig)]
    return enkel(steg, 'Ökningen är bara 2 %, men eftersom y-axeln börjar vid 980 ser den ut som en fördubbling.')


def u_6_93(g):
    har(g, '90 % av våra testpersoner rekommenderar produkten.')
    steg = [li(ANDEL, mt(r'\frac{18}{20}=0{,}90=90\,\%'), p('Siffran i annonsen stämmer.')),
            li('Bara 20 testpersoner ger ett osäkert resultat', p('Om en person hade svarat annorlunda hade andelen '
                                                                  'blivit 85 % eller 95 %. Med så få personer kan '
                                                                  'slumpen påverka resultatet mycket.')),
            li('Vi vet inte hur testpersonerna valdes', p('Om företaget valde personer som redan gillade produkten '
                                                          'säger resultatet lite om andra kunder.'))]
    return enkel(steg, 'Andelen 90 % stämmer, men 20 personer är få och vi vet inte hur de valdes. Resultatet går '
                       'därför inte att lita på för alla kunder.')


def u_6_137(g):
    har(g, 'En reklam säger: ”Dubbelt så många väljer produkt A som produkt B.”')
    steg = [li('Kvoten stämmer', mt(r'\frac{8}{4}=2')),
            li('Men bara 12 personer har svarat', p('Om två personer hade valt annorlunda hade det blivit 6 mot 6. Med '
                                                    'så få svar kan slumpen avgöra resultatet.')),
            li('Vi vet inte hur de 12 valdes', p('Om de som provsmakade var stamkunder eller anställda behöver de inte '
                                                 'likna alla kunder.'))]
    return val(g, steg, 'Skilj på om kvoten 8/4 stämmer och hur mycket 12 personer kan säga om alla kunder.',
               t='Ett kafé skriver på sin skylt: ”Dubbelt så många väljer vår nya kanelbulle som den gamla!” I en '
                 'provsmakning valde 8 personer den nya och 4 personer den gamla. Nämn en anledning att vara försiktig '
                 'med påståendet.')


def u_6_40(g):
    har(g, 'En webbsida frågar sina besökare om de gillar sidan.')
    alternativ = alt(('92 % är för högt för att vara ett riktigt resultat.', 'Ett högt resultat kan vara riktigt. '
                      'Problemet är vilka som har svarat.'),
                     ('Besökarna på webbsidan är ett självselekterat urval och behöver inte representera hela '
                      'befolkningen.', None),
                     ('Resultatet är säkert representativt eftersom fler än hälften svarade ja.', 'Att många svarar ja '
                      'gör inte urvalet representativt.'),
                     ('Man måste veta det exakta antalet svar innan andelen går att räkna ut.', 'Andelen 92 % är '
                      'redan uträknad. Även tusentals svar från besökare på sidan säger inget säkert om hela '
                      'befolkningen.'))
    steg = [li('Bara besökare på sidan kan svara', p('De som besöker sidan gillar den troligen mer än andra. Deras '
                                                     'svar behöver inte likna hela befolkningens.')),
            li('Självselekterat urval: de svarande väljer själva att vara med', p('De som tycker mycket, åt ena eller '
                                                                                  'andra hållet, svarar oftare än '
                                                                                  'andra.'))]
    return val(g, steg, alternativ=alternativ)


def u_6_94(g):
    har(g, 'En rubrik säger: ”Ökning med 5 %.”')
    steg = [li('Skillnaden mellan två procentsatser mäts i procentenheter', mt(r'25\,\%-20\,\%=5\text{ procentenheter}')),
            li(r'Relativ förändring: \(\dfrac{\text{förändringen}}{\text{startvärdet}}\)',
               mt(r'\frac{5}{20}=0{,}25=25\,\%'))]
    return val(g, steg, t='Andelen elever som cyklar till skolan ökar från 20 % till 25 %. Skoltidningen skriver: '
                          '”Ökning med 5 %.” Vilken formulering är mest korrekt?')


def u_6_96(g):
    har(g, 'Två skolor jämför andelen godkända elever:')
    a = [li(ANDEL + ' i varje program', p('Program 1: X har 9/10 = 90 % och Y har 85/100 = 85 %.'),
            p('Program 2: X har 80/100 = 80 % och Y har 7/10 = 70 %.'))]
    b = [li('Lägg ihop godkända och elever för varje skola', al(r'\text{X: }\frac{9+80}{10+100}=\frac{89}{110}'
                                                                r'\approx80{,}9\,\%',
                                                                r'\text{Y: }\frac{85+7}{100+10}=\frac{92}{110}'
                                                                r'\approx83{,}6\,\%'))]
    c = [li('Skolorna har olika många elever i programmen', p('X har 100 av sina 110 elever i program 2, där andelen '
                                                              'godkända är lägre på båda skolorna. Y har 100 av sina '
                                                              '110 elever i program 1, där andelen är högre.')),
         li('Totalen är ett vägt medelvärde', p('X:s totala andel hamnar därför nära 80 % och Y:s nära 85 %.'))]
    return dict(s=delad([facit(a, 'X har högre andel godkända i båda programmen.'),
                         facit(b, 'Totalt har Y högre andel godkända.'),
                         facit(c, 'Den totala andelen styrs mest av det program där skolan har flest elever, och '
                                  'programmen har olika höga andelar godkända.')]))


def u_6_97(g):
    har(g, 'Sex elever får först poängen 5, 6, 6, 7, 7, 8.')
    steg = [li('Medelvärde = summan / antalet', al(r'\text{Före: }\frac{39}{6}=6{,}5', r'\text{Efter: }\frac{51}{6}=8{,}5')),
            li('Medianen är medelvärdet av de två mittersta värdena', p('Både före och efter är de mittersta värdena 6 '
                                                                        'och 7, så medianen är 6,5.')),
            li('Bara en elev har fått ett annat resultat', p('Den sjätte eleven gick från 8 till 20 poäng. De andra fem '
                                                             'har samma poäng som förut.'))]
    return enkel(steg, 'Slutsatsen håller inte. Medelvärdet ökar bara på grund av en elev, medan medianen är '
                       'oförändrad 6,5. Det typiska resultatet har inte förbättrats.')


def u_6_100(g):
    har(g, 'Medellönen på ett företag är 42 000 kr.')
    steg = [li('Medelvärde = summan av lönerna / antalet anställda', p('Medelvärdet säger hur stor lönen skulle vara '
                                                                       'om alla fick lika mycket. Det säger inte hur '
                                                                       'lönerna är fördelade.')),
            li('Några höga löner kan dra upp medelvärdet', p('Om tio personer tjänar 30 000 kr och en chef tjänar '
                                                             '162 000 kr blir medellönen 42 000 kr, fast ingen tjänar '
                                                             '42 000 kr.'),
               mt(r'\frac{10\cdot30\,000+162\,000}{11}=42\,000'))]
    return enkel(steg, 'Nej. Medellönen visar inte hur lönerna är fördelade, så de flesta kan tjäna mycket mer eller '
                       'mindre än 42 000 kr.')


# --- Hållbar utveckling -------------------------------------------------------------------------------------------

def u_6_103(g):
    har(g, 'Två resalternativ ger 42 kg respektive 28 kg koldioxidutsläpp.')
    steg = [li('Minskningen i kg', mt(r'42-28=14')),
            li(MINSK, p('Jämförelsevärdet är bilens 42 kg.'), mt(r'\frac{14}{42}=\frac13\approx0{,}333=33{,}3\,\%'))]
    return enkel(steg, 'Utsläppen är cirka 33 % lägre med buss.',
                 'Procentuell minskning räknas med bilens 42 kg som jämförelsevärde.',
                 t='En resa med bil ger 42 kg koldioxidutsläpp. Samma resa med buss ger 28 kg. Hur många procent lägre '
                   'är utsläppen med buss än med bil?', **tal(g, 100 / 3, '%'))


def u_6_104(g):
    har(g, 'En arbetsplats jämför två pendlingsalternativ under 220 arbetsdagar.')
    steg = [li('Utsläpp under året = utsläpp per dag · antal dagar', al(r'\text{A: }2{,}4\cdot220=528\text{ kg}',
                                                                        r'\text{B: }0{,}9\cdot220+180=378\text{ kg}')),
            li('Jämför', mt(r'528-378=150'), p('B ger 150 kg mindre utsläpp det första året, trots cykeln.'))]
    return val(g, steg, t='Lisa ska välja hur hon tar sig till jobbet under årets 220 arbetsdagar.</p><p>A: Hon kör '
                          'bil, vilket ger 2,4 kg koldioxidutsläpp per dag.<br>B: Hon åker buss och cyklar en del av '
                          'vägen. Det ger 0,9 kg per dag, men hon måste köpa en cykel, och tillverkningen av cykeln '
                          'har gett utsläpp på 180 kg.</p><p>Vilket alternativ ger minst utsläpp under det första '
                          'året?')


def u_6_105(g):
    har(g, '12 solpaneler producerar i genomsnitt 340 kWh vardera')
    steg = [li('Total produktion = antal paneler · produktion per panel', mt(r'12\cdot340=4\,080'))]
    return enkel(steg, 'Panelerna producerar 4 080 kWh på ett år.',
                 'Alla 12 paneler producerar lika mycket. Multiplicera antalet paneler med produktionen per panel.',
                 t='En villa har 12 solpaneler på taket. Varje panel producerar i genomsnitt 340 kWh på ett år. Hur '
                   'mycket producerar panelerna tillsammans på ett år?', **tal(g, 4080, 'kWh'))


def u_6_106(g):
    har(g, 'En region vill att de totala utsläppen om 8 år ska vara 25 % lägre än idag.')
    q = 0.75 ** (1 / 8) / 1.015
    nara(q, 0.95042, 1e-5)
    steg = [li('Totala utsläpp = befolkning · utsläpp per person', p(r'Låt \(q\) vara den årliga förändringsfaktorn för '
                                                                     'utsläppen per person. Befolkningen har faktorn '
                                                                     '1,015 per år.'),
               p(r'De totala utsläppen får då faktorn \(1{,}015q\) varje år.')),
            li('Efter 8 år ska utsläppen vara 75 % av dagens', mt(r'(1{,}015q)^8=0{,}75')),
            li('Dra åttonde roten ur båda leden', al(r'1{,}015q=0{,}75^{1/8}\approx0{,}96468',
                                                     r'q\approx\frac{0{,}96468}{1{,}015}\approx0{,}95042'),
               p('Ekvationen kan också lösas grafiskt i GeoGebra.')),
            li('Faktorn 0,95042 betyder en minskning', mt(r'1-0{,}95042=0{,}04958\approx4{,}96\,\%'))]
    return enkel(steg, 'Utsläppen per person måste minska med cirka 4,96 % per år.', **tal(g, (1 - q) * 100, '%'))


def u_6_107(g):
    har(g, 'En verksamhet minskar sitt matsvinn från 250 kg till 190 kg per vecka.')
    steg = [li('Minskningen = värdet före − värdet efter', mt(r'250-190=60'))]
    return enkel(steg, 'Svinnet minskar med 60 kg per vecka.',
                 t='En skolrestaurang minskar sitt matsvinn från 250 kg till 190 kg per vecka. Hur många kilogram '
                   'mindre svinn blir det?', **tal(g, 60, 'kg'))


def u_6_111(g):
    har(g, 'Ungefär hur många kubikmeter blir det på ett år?')
    steg = [li('Liter per år = liter per dag · antal dagar', mt(r'120\cdot365=43\,800\text{ liter}')),
            li(r'Omvandla: \(1\,000\text{ liter}=1\text{ m}^3\)', mt(r'\frac{43\,800}{1\,000}=43{,}8\text{ m}^3'))]
    return enkel(steg, 'Det blir 43,8 m³ på ett år.',
                 t='En person använder i genomsnitt 120 liter vatten per dag. Hur många kubikmeter blir det på ett år? '
                   'Använd 365 dagar.', **tal(g, 43.8, 'm³'))


def u_6_112(g):
    har(g, 'En verksamhets utsläpp är 1 200 ton per år')
    a = [li('Räkna om andelarna till ton', al(r'\text{El: }0{,}50\cdot1\,200=600', r'\text{Transport: }0{,}30\cdot1\,200=360',
                                              r'\text{Värme: }0{,}20\cdot1\,200=240')),
         li('Nytt värde = förändringsfaktor · gammalt värde', al(r'600\cdot0{,}75=450', r'360\cdot0{,}60=216',
                                                                 r'240\cdot0{,}90=216', r'450+216+216=882')),
         li('Målet: 30 % lägre betyder att 70 % får vara kvar', mt(r'0{,}70\cdot1\,200=840'),
            p('882 ton är mer än 840 ton.'))]
    b = [li('Högst 70 % av 1 200 ton får vara kvar', mt(r'0{,}70\cdot1\,200=840')),
         li('Så mycket mer måste bort', mt(r'882-840=42')),
         li(ANDEL + ' av de återstående uppvärmningsutsläppen', mt(r'\frac{42}{216}\approx0{,}194=19{,}4\,\%'))]
    d = flerdel([('', a, 'Nej, utsläppen blir 882 ton, men målet kräver högst 840 ton.',
                  'Räkna ut hur många ton varje del är före och efter åtgärderna. Hur mycket får vara kvar om '
                  'utsläppen ska minska med 30 %?', ''),
                 ('', b, 'Ytterligare 19,4 % av de återstående uppvärmningsutsläppen måste bort.',
                  'Hur många ton får utsläppen vara som mest? Jämför med 882 ton och dela skillnaden med 216 ton.', '')],
                g=g, ledtrad='Räkna om varje procentandel till ton. Jämför sedan summan med 70 % av 1 200 ton.')
    d.update(rättSvar=['nej', 42 / 216 * 100], tolerans=[None, 1e-9], svarEnhet=[None, '%'])
    return d


def u_6_114(g):
    har(g, '120 personer har i genomsnitt 18 minuters restid')
    steg = [li('Total restid för varje grupp = antal · medelvärde', al(r'120\cdot18=2\,160\text{ min}',
                                                                       r'80\cdot32=2\,560\text{ min}')),
            li('Viktat medelvärde = total restid / antal personer', mt(r'\frac{2\,160+2\,560}{200}=\frac{4\,720}{200}'
                                                                       r'=23{,}6')),
            li('Rimlighet', p('Svaret ligger närmare 18 än 32 minuter, eftersom gruppen med 18 minuter är större.'))]
    return enkel(steg, 'Den genomsnittliga restiden är 23,6 minuter.',
                 t='120 personer har i genomsnitt 18 minuters resväg till närmaste vårdcentral. 80 personer har i '
                   'genomsnitt 32 minuter.</p><p>Hur lång är den genomsnittliga restiden för alla 200 personer?',
                 **tal(g, 23.6, 'minuter'))


# --- Befolkningsmodeller ------------------------------------------------------------------------------------------

def u_6_38(g):
    har(g, 'En kommun har 42 000 invånare. Befolkningen växer med 1,8 % per år.')
    nara(42000 * 1.018 ** 5, 45919, 1)
    steg = [li(EXP, p('En ökning med 1,8 % ger förändringsfaktorn 1,018.'), mt(r'P(t)=42\,000\cdot1{,}018^t')),
            li(r'Sätt in \(t=5\)', mt(r'P(5)=42\,000\cdot1{,}018^5\approx45\,919')),
            li('Modellen förutsätter samma procentuella ökning varje år', p('På lång sikt kan inflyttning, födelsetal, '
                                                                            'bostadsbyggande och arbetsmarknad ändras, '
                                                                            'så ökningen behöver inte vara 1,8 % varje '
                                                                            'år.'))]
    return enkel(steg, 'Cirka 45 900 invånare efter 5 år. Modellen bygger på att ökningen är 1,8 % varje år, vilket '
                       'är osäkert på lång sikt.')


def u_6_116(g):
    har(g, 'befolkningen modelleras med 1,8 % årlig ökning')
    nara(30000 * 1.025 ** 6, 34791, 1)
    nara(30000 * 1.025 ** 7, 35661, 1)
    steg = [li(EXP, mt(r'P(t)=30\,000\cdot1{,}025^t')),
            li(r'Lös \(P(t)=35\,000\) grafiskt i GeoGebra', p(r'Rita \(y=30\,000\cdot1{,}025^x\) och \(y=35\,000\). '
                                                              r'Skärningspunkten har \(x\approx6{,}24\).')),
            li('Kontrollera de hela åren runt skärningen', al(r'P(6)=30\,000\cdot1{,}025^6\approx34\,791',
                                                              r'P(7)=30\,000\cdot1{,}025^7\approx35\,661'))]
    return enkel(steg, 'Efter 7 år.', 'Skriv en modell med förändringsfaktorn 1,025. Lös ekvationen digitalt eller '
                                      'pröva olika hela år.',
                 t='En kommun har 30 000 invånare. Befolkningen väntas öka med 2,5 % per år.</p><p>Efter hur många hela '
                   'år har kommunen för första gången mer än 35 000 invånare?', **tal(g, 7, 'år'))


def u_6_118(g):
    har(g, 'En kommun består av två områden med olika tillväxt:')

    def tot(t):
        return 24000 * 1.01 ** t + 16000 * 1.035 ** t
    nara(tot(5), 44227, 1)
    nara(tot(6), 45145, 1)
    steg = [li('Modellera områdena var för sig', al(r'A(t)=24\,000\cdot1{,}01^t', r'B(t)=16\,000\cdot1{,}035^t')),
            li(r'Lös \(A(t)+B(t)=45\,000\) grafiskt', p(r'Rita \(y=A(x)+B(x)\) och \(y=45\,000\) i GeoGebra. '
                                                        r'Skärningen har \(x\approx5{,}84\).')),
            li('Kontrollera de hela åren', al(r'A(5)+B(5)\approx44\,227', r'A(6)+B(6)\approx45\,145')),
            li('En procentsats för hela kommunen fungerar inte', p('Områdena växer olika snabbt. Räknar man 1,0 % på '
                                                                   'alla 40 000 invånare blir ökningen för liten, och '
                                                                   'med 3,5 % blir den för stor.'),
               p('B:s andel av kommunen växer dessutom, så den sammanlagda ökningen i procent ändras från år till '
                 'år.'))]
    return enkel(steg, 'Efter 6 år. Områdena växer olika snabbt, så ingen av procentsatserna gäller för hela '
                       'kommunen.')


def u_6_121(g):
    har(g, 'En kommun har 48 000 invånare. Av dem är 18 % minst 65 år.')

    def andel(t):
        a = 8640 * 1.035 ** t
        return a / (a + 39360 * 1.005 ** t)
    nara(andel(8), 0.2174, 1e-4)
    nara(andel(9), 0.2224, 1e-4)
    steg = [li('Dela upp befolkningen i två grupper', al(r'\text{65+: }0{,}18\cdot48\,000=8\,640',
                                                         r'\text{Övriga: }48\,000-8\,640=39\,360')),
            li('Modellera grupperna var för sig', p(r'\(A(t)\) är antalet som är 65 år eller äldre och \(B(t)\) '
                                                    'antalet övriga.'),
               al(r'A(t)=8\,640\cdot1{,}035^t', r'B(t)=39\,360\cdot1{,}005^t')),
            li(ANDEL, mt(r'\text{andel}=\frac{A(t)}{A(t)+B(t)}')),
            li('Pröva hela år kring gränsen 22 %', al(r't=8:\ \text{andel}\approx21{,}7\,\%',
                                                      r't=9:\ \text{andel}\approx22{,}2\,\%'),
               p('Andelen kan också ritas i GeoGebra tillsammans med linjen y = 0,22.'))]
    return enkel(steg, 'Efter 9 år.', **tal(g, 9, 'år'))


def u_6_39(g):
    har(g, 'Ett hushålls koldioxidutsläpp var 5,2 ton per år.')
    a = [li(MINSK, mt(r'\frac{5{,}2-3{,}9}{5{,}2}=\frac{1{,}3}{5{,}2}=0{,}25=25\,\%'))]
    b = [li('En minskning med 25 % ger förändringsfaktorn 0,75', mt(r'1-0{,}25=0{,}75')),
         li(r'Exponentiell modell: \(U(n)=C\cdot a^n\)', p('Startvärdet är 3,9 ton.'), mt(r'U(n)=3{,}9\cdot0{,}75^n'))]
    c = [li('Räkna ut utsläppen år för år med modellen', al(r'U(2)=3{,}9\cdot0{,}75^2\approx2{,}19',
                                                            r'U(3)=3{,}9\cdot0{,}75^3\approx1{,}65')),
         li('Första hela året under 2 ton', p('Efter 2 år är utsläppen fortfarande över 2 ton, men efter 3 år är de '
                                              'under.'))]
    return flerdel([('', a, 'Utsläppen har minskat med 25 %.',
                     'Jämför minskningen i ton med utsläppen före förändringarna.', ''),
                    ('', b, r'\(U(n)=3{,}9\cdot0{,}75^n\)',
                     'Vilken förändringsfaktor hör till en minskning med 25 %? Startvärdet är 3,9 ton.', ''),
                    ('', c, 'Efter 3 år.', r'Sätt in \(n=1,2,3,\ldots\) i modellen tills värdet är under 2 ton.', '')],
                   g=g, ledtrad='Jämför minskningen med utsläppen före. En minskning med 25 % per år ger samma '
                                'förändringsfaktor varje år.')


# --- Matematikens historia ----------------------------------------------------------------------------------------

def u_6_28(g):
    har(g, 'I ett alternativt tidsystem delas dygnet i 12 nya timmar')
    a = [li('Uttryck klockslaget som en andel av dygnet', mt(r'\frac{6}{12}=\frac12')),
         li('Samma andel av ett vanligt dygn', mt(r'\frac12\cdot24=12'))]
    b = [li('Andel av dygnet som har gått klockan 18.00', mt(r'\frac{18}{24}=\frac34')),
         li('Samma andel av 12 nya timmar', mt(r'\frac34\cdot12=9'))]
    return dict(t=g['t'].replace('I ett alternativt tidsystem delas dygnet i 12 nya timmar, varje ny timme i 80 nya '
                                 'minuter.', 'I ett påhittat tidssystem delas dygnet i 12 nya timmar, och varje ny timme '
                                 'har 80 nya minuter.'),
                s=delad([facit(a, 'Den vanliga klockan visar 12.00.'), facit(b, 'Den nya klockan visar 09.00.')]))


def u_6_29(g):
    har(g, 'Ge ett exempel på hur ett matematiskt verktyg eller begrepp kan förändras')
    steg = [li('Exempel: gemensamma måttenheter', p('Förr hade olika orter egna mått, till exempel olika långa alnar. '
                                                    'Metern och kilogrammet infördes på 1700- och 1800-talet.')),
            li('Förklara vilket behov som förändrades', p('När handel, industri och naturvetenskap växte behövde alla '
                                                          'mena samma sak med en meter eller ett kilogram.')),
            li('Andra godtagbara exempel', p('Positionssystemet med nolla när handeln krävde snabbare räkning, '
                                             'logaritmtabeller när astronomer och sjöfarare behövde göra stora '
                                             'multiplikationer och kalkylprogram när företag fick stora mängder '
                                             'data.'))]
    return enkel(steg, 'Till exempel metern och kilogrammet, som standardiserades när handel och industri krävde att '
                       'alla menade samma sak med ett mått.')


def u_6_42(g):
    har(g, 'Varför har människor historiskt utvecklat och standardiserat sätt att mäta')
    steg = [li('Mått behövs när människor ska jämföra och samarbeta', p('Vid handel måste köpare och säljare mena samma '
                                                                        'sak med en viss mängd. Vid byggen och '
                                                                        'lantmäteri måste längder och areor stämma, och '
                                                                        'jordbruket behövde en kalender för sådd och '
                                                                        'skörd.')),
            li('Därför standardiseras enheterna', p('Om alla använder samma meter, kilogram och sekund kan mått '
                                                    'jämföras mellan orter och länder.'))]
    return val(g, steg)


def u_6_136(g):
    har(g, 'Under lång tid användes romerska siffror i Europa')
    steg = [li('Skäl 1: siffrans plats anger dess värde, och nollan håller platsen', p('I 1984 betyder 9 talet 900 '
                                                                                       'just på grund av sin plats. '
                                                                                       'Romerska siffror saknar nolla '
                                                                                       'och bygger på att symboler '
                                                                                       'adderas och subtraheras.')),
            li('Skäl 2: positionerna gör uppställningar möjliga', p('Varje plats är värd tio gånger mer än platsen till '
                                                                    'höger. Därför kan man addera, subtrahera och '
                                                                    'multiplicera siffra för siffra med minnessiffror. '
                                                                    'MCMLXXXIV · XLVII går inte att räkna på samma '
                                                                    'sätt.')),
            li('Andra godtagbara skäl', p('Stora tal blir korta att skriva, det är lätt att jämföra tals storlek och '
                                          'systemet kan utvidgas med decimaler.'))]
    return enkel(steg, 'Positionssystemet har en nolla och låter platsen ange värdet. Därför kan man räkna med '
                       'uppställningar siffra för siffra, vilket inte går med romerska siffror.')


def u_6_141(g):
    har(g, 'En förenklad kalender har 360 dagar per år.')
    a = [li('Jämför årslängderna', p('På 360 dagar går ett år i den första kalendern. Under samma tid går i den andra '
                                     'kalendern'), mt(r'\frac{360}{330}=\frac{12}{11}\approx1{,}09\text{ år}'))]
    b = [li(r'Linjär modell: \(H=k(M-M_0)\)', p(r'Lutningen är \(k=\tfrac{12}{11}\), och \(H=0\) när \(M=600\).')),
         li('Sätt in', mt(r'H=\frac{12}{11}(M-600)'))]
    c = [li(r'Kalendrarna visar samma årtal när \(H=M\)', al(r'\frac{12}{11}(M-600)=M', r'12(M-600)=11M',
                                                            r'12M-7200=11M', r'M=7200'))]
    return dict(s=delad([facit(a, r'Åren i 330-dagarskalendern är kortare, så dess årtal ökar med '
                                  r'\(\tfrac{12}{11}\) år för varje år i den första kalendern.'),
                         facit(b, r'\(H=\dfrac{12}{11}(M-600)\)'),
                         facit(c, 'Båda kalendrarna visar år 7200.')]))


def u_6_410(g):
    har(g, 'Vilken egenskap är central i det hindu-arabiska decimalsystemet?')
    steg = [li('Siffrans plats avgör dess värde', p('I 507 betyder 5 fem hundratal och 7 sju ental. Nollan visar att det '
                                                    'inte finns några tiotal.'),
               p('Varje plats är värd tio gånger mer än platsen till höger, så basen är 10.'))]
    return val(g, steg)


def u_6_411(g):
    har(g, 'i verket Elementa?')
    steg = [li('Euklides skrev Elementa omkring 300 f.Kr.', p('Där byggs geometrin upp från några få axiom, alltså '
                                                              'grundpåståenden som tas för givna, och allt annat '
                                                              'bevisas från dem.'))]
    return val(g, steg)


def u_6_412(g):
    har(g, 'Vem förknippas med införandet av koordinatgeometri')
    alternativ = byt_alt(g, 'Pythagoras ensam', 'Pythagoras')
    steg = [li('Descartes kopplade ihop algebra och geometri på 1600-talet', p('Med ett koordinatsystem kan en punkt '
                                                                               'beskrivas med två tal och en linje '
                                                                               'eller kurva med en ekvation, till '
                                                                               r'exempel \(y=2x+1\).'))]
    return val(g, steg, alternativ=alternativ)


def u_6_413(g):
    har(g, 'Vilket hjälpmedel utvecklades på 1600-talet')
    alternativ = byt_alt(g, 'Venn-diagram', 'Venndiagram')
    steg = [li('Logaritmtabeller gjorde multiplikation till addition', p('Napier och Briggs gav ut logaritmtabeller i '
                                                                         'början av 1600-talet. Astronomer och '
                                                                         'sjöfarare kunde slå upp två tal, addera och '
                                                                         'slå upp svaret i stället för att multiplicera '
                                                                         'långa tal för hand.'))]
    return val(g, steg, alternativ=alternativ)


def u_6_414(g):
    har(g, 'Vilka två namn förknippas oberoende med utvecklingen av differential- och integralkalkylen')
    alternativ = byt_alt(g, 'Pascal och Fermat endast', 'Pascal och Fermat')
    steg = [li('Newton och Leibniz arbetade oberoende av varandra', p('Newton i England och Leibniz i Tyskland '
                                                                      'utvecklade differential- och integralkalkylen '
                                                                      'under andra halvan av 1600-talet. Leibniz '
                                                                      r'beteckningar, som \(\dfrac{dy}{dx}\) och '
                                                                      r'\(\int\), används fortfarande.'))]
    return val(g, steg, alternativ=alternativ)


def u_6_415(g):
    har(g, 'Vilket påstående om romerska siffror är korrekt')
    steg = [li('I decimalsystemet avgör platsen värdet', p('I 204 betyder 2 två hundratal, och nollan visar att tiotal '
                                                           'saknas.')),
            li('Romerska siffror har fasta värden', p('X betyder alltid 10 var det än står, och det finns ingen nolla. '
                                                      'Därför går det inte att ställa upp talen i kolumner och räkna '
                                                      'siffra för siffra.'))]
    return val(g, steg)


def _procent(v):
    """Hårt mellanslag före % i löptext, så att ”60 %” inte bryts på mobilen. Formler och taggar rörs inte."""
    if isinstance(v, str):
        return ''.join(d if d.startswith(('\\(', '\\[', '<svg')) else re.sub(r'(?<=\d) %', '\u00a0%', d)
                       for d in re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|<svg[\s\S]*?</svg>)', v))
    if isinstance(v, list):
        return [_procent(x) for x in v]
    if isinstance(v, dict):
        return {k: _procent(x) if k in ('t', 's', 'ledtrad', 'txt', 'kommentar', 'delar', 'alternativ') else x
                for k, x in v.items()}
    return v


def _med_procent(fn):
    return lambda g: _procent(fn(g))


ANDRINGAR = {k: _med_procent(v) for k, v in andringar(globals()).items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
