r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `amortering` (Amortering, 50 uppgifter).

Brister:
- Mallfacit utan rubriker för uppgiften: ”Rak amortering: lika stor amortering varje gång, räntan räknas på den skuld
  som är kvar” (13 uppgifter, ofta som rubrik till en enda division), ”Ränta: räntan = räntesats · kapital” (6) och
  ”Nyckelidé: Skilj på amortering och ränta …” (3.41, 3.95). 3.125 och 3.204 hade ”Steg 1:”. 3.531–3.534 hade
  enheten skriven inne i formeln (”40 000 k r”), och 3.99 hade decimalkomma i formeln (2\,738,55) och svar utan rubrik.
- Kloner med samma text: 3.527/3.528, 3.529/3.530, 3.531/3.532, 3.533/3.534 och 3.94/3.96. Lån utan sammanhang i
  3.09, 3.42, 3.90, 3.92, 3.185, 3.245, 3.246, 3.249 och 3.666. Nu har de sammanhang (billån, körkort, båtbrygga,
  solceller, kylrum …) med samma tal och svar.
- 3.204: merkostnaden var 12,6 %, och rättningen godtog 10 (korrekt avrundat till en värdesiffra), alltså butikens
  felaktiga påstående. Månadsbeloppet är nu 650 kr i stället för 620 kr, och merkostnaden 17,4 %.
- Delkorten i 3.43 och 3.221 hade huvuduppgiftens ledtråd, som nämner andra delar.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-amortering-2026-12-16.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'amortering'
BET = 'Betalningen är amortering plus ränta'


# ================================================================== amortering och skuld (nivå 1–2)
def u_3_42(g):
    har(g, '72 000 kr amorteras med 3 000 kr per månad.')
    return enkel([li('Varje månad minskar skulden med 3 000 kr', mt(r'\frac{72\,000}{3\,000}=24'))], '24 månader',
                 'Hur många gånger ryms 3 000 kr i 72 000 kr?',
                 'Ett kafé lånar 72 000 kr till en ny espressomaskin. Lånet amorteras med 3 000 kr per månad. Hur många '
                 'amorteringar behövs för att betala av hela lånet?', svarEnhet='månader')


def u_3_92(g):
    har(g, 'Ett lån på 24 000 kr amorteras med 2 000 kr per månad.')
    return enkel([li('Dela skulden med beloppet varje månad', mt(r'\frac{24\,000}{2\,000}=12'),
                     p('Utan ränta är betalningen bara amortering.'))], '12 månader',
                 'Hur många gånger ryms 2 000 kr i 24 000 kr?',
                 'Moa lånar 24 000 kr av sina föräldrar till körkortet. Hon betalar tillbaka 2 000 kr i månaden, och '
                 'föräldrarna tar ingen ränta. Hur många månader tar det innan lånet är betalt?', svarEnhet='månader')


def u_3_661(g):
    har(g, 'Ett lån på 36 000 kr amorteras med 1 200 kr per månad.')
    return enkel([li('Antalet amorteringar', mt(r'\frac{36\,000}{1\,200}=30'),
                     p('Kontroll: 30 · 1 200 = 36 000.'))], '30 månader', 'Hur många gånger ryms 1 200 kr i 36 000 kr?',
                 'Linnea köper en elcykel för 36 000 kr på lån och amorterar 1 200 kr per månad. Hur många månader tar '
                 'det att betala av lånet?')


def u_3_224(g):
    har(g, 'Ett lån på 72 000 kr ska amorteras med samma belopp varje månad under 8 år.')
    return enkel([li('Åtta år i månader', mt(r'8\cdot12=96')),
                  li('Fördela lånet på 96 amorteringar', mt(r'\frac{72\,000}{96}=750'))], '750 kr per månad',
                 'Hur många månader är åtta år?', svarEnhet='kr')


def u_3_527(g):
    har(g, 'Ett lån på 120 000 kr ska betalas tillbaka med lika stora amorteringar varje år i 8 år.')
    return enkel([li('Rak amortering: skulden delas lika på alla år', mt(r'\frac{120\,000}{8}=15\,000'))],
                 '15 000 kr per år', 'Dela lånet på antalet år.',
                 'En bostadsrättsförening lånar 120 000 kr för att byta fönster i trapphusen. Lånet ska betalas tillbaka '
                 'med lika stora amorteringar varje år i 8 år. Hur stor är amorteringen per år?')


def u_3_528(g):
    har(g, 'Ett lån på 45 000 kr ska betalas tillbaka med lika stora amorteringar varje år i 5 år.')
    return enkel([li('Dela lånet lika på fem år', mt(r'\frac{45\,000}{5}=9\,000'))], '9 000 kr per år',
                 'Hur mycket av skulden ska betalas varje år?',
                 'En fotbollsklubb lånar 45 000 kr till nya mål och nät. Klubben betalar tillbaka lånet med lika stora '
                 'amorteringar varje år i 5 år. Hur stor är amorteringen per år?')


def u_3_94(g):
    har(g, 'Ett lån är 60 000 kr och amorteras med 2 500 kr per månad.')
    return enkel([li('Sex amorteringar tillsammans', mt(r'6\cdot2\,500=15\,000')),
                  li('Dra det amorterade från lånet', mt(r'60\,000-15\,000=45\,000'))], '45 000 kr',
                 'Hur mycket har skulden minskat efter sex amorteringar?',
                 'Ali lånar 60 000 kr till en motorcykel och amorterar 2 500 kr per månad. Hur stor är skulden direkt '
                 'efter den sjätte amorteringen?', svarEnhet='kr')


def u_3_96(g):
    har(g, 'Ett lån på 96 000 kr amorteras med 4 000 kr varje månad.')
    return enkel([li('Skulden har minskat med sju amorteringar', al(r'96\,000-7\cdot4\,000', r'=96\,000-28\,000=68\,000'))],
                 '68 000 kr', 'Hur mycket har amorterats på sju månader?',
                 'En familj lånar 96 000 kr till solceller på taket. De amorterar 4 000 kr varje månad. Hur stor är '
                 'skulden direkt efter den sjunde amorteringen?', svarEnhet='kr')


def u_3_669(g):
    har(g, 'Ett lån på 90 000 kr amorteras med 7 500 kr per kvartal.')
    return enkel([li('Ett år har fyra kvartal', mt(r'2\cdot4=8'), p('På två år görs alltså åtta amorteringar.')),
                  li('Dra bort åtta amorteringar', al(r'90\,000-8\cdot7\,500', r'=90\,000-60\,000=30\,000'))], '30 000 kr',
                 'Hur många kvartal är två år?',
                 'En bilverkstad har ett lån på 90 000 kr till en ny lyft. Lånet amorteras med 7 500 kr per kvartal. Hur '
                 'stor är skulden efter två år?')


def u_3_660(g):
    har(g, 'Diagrammet visar skulden på ett lån med rak amortering i slutet av varje år.')
    return enkel([li('Läs av hur mycket skulden minskar på ett år', mt(r'60\,000-48\,000=12\,000'),
                     p('Vid rak amortering minskar skulden lika mycket varje år.'))], '12 000 kr per år',
                 'Hur mycket minskar skulden det första året?')


def u_3_665(g):
    har(g, 'Graferna visar hur skulden förändras med tiden för tre olika lån.')
    return enkel([li('Rak amortering: skulden minskar lika mycket varje gång',
                     p('Då blir grafen en rät linje. I B minskar skulden allt mindre och i C allt mer.'))], 'A',
                 'Vilken form får grafen om skulden minskar lika mycket varje månad?')


# ================================================================== ränta på en skuld (nivå 1–2)
def u_3_529(g):
    har(g, 'En skuld är 90 000 kr och räntan är 4 % per år.')
    return enkel([li('Räntan är 4 % av skulden', mt(r'0{,}04\cdot90\,000=3\,600'))], '3 600 kr',
                 'Skriv 4 % i decimalform.',
                 'Elias har ett lån på 90 000 kr som han inte amorterar på just nu. Räntan är 4 % per år. Hur mycket '
                 'betalar han i ränta på ett år?')


def u_3_530(g):
    har(g, 'En skuld är 250 000 kr och räntan är 3,5 % per år.')
    return enkel([li('3,5 % av skulden', mt(r'0{,}035\cdot250\,000=8\,750'),
                     p('Skulden är densamma hela året, så räntan räknas på 250 000 kr.'))], '8 750 kr',
                 'Vilket decimaltal är 3,5 %?',
                 'En familj har ett bolån på 250 000 kr och har fått göra uppehåll med amorteringen i ett år. Räntan '
                 'är 3,5 % per år. Hur mycket ränta betalar familjen det året?')


def u_3_248(g):
    har(g, 'Första betalningen på ett lån med rak amortering är 4 250 kr.')
    return enkel([li(BET, mt(r'4\,250=3\,500+\text{ränta}')),
                  li('Räntan är det som återstår', mt(r'4\,250-3\,500=750'))], '750 kr',
                 'Vilka två delar består betalningen av?', svarEnhet='kr')


def u_3_09(g):
    har(g, 'Ett lån på 120 000 kr har månadsräntan 0,5 % och amorteras med 5 000 kr per månad.')
    return enkel([li('Första månadens ränta räknas på hela lånet', mt(r'0{,}005\cdot120\,000=600')),
                  li(BET, mt(r'5\,000+600=5\,600'))], '5 600 kr',
                 'Hur stor är räntan den första månaden?',
                 'Emir lånar 120 000 kr till en begagnad bil. Månadsräntan är 0,5 %, och han amorterar 5 000 kr per '
                 'månad. Hur stor är den första månadsbetalningen?', svarEnhet='kr')


def u_3_90(g):
    har(g, 'Ett lån är 50 000 kr. Månadsräntan är 1 % och amorteringen är 2 500 kr.')
    return enkel([li('Ränta på hela skulden första månaden', mt(r'0{,}01\cdot50\,000=500')),
                  li(BET, mt(r'2\,500+500=3\,000'))], '3 000 kr', 'Räkna först räntan i kronor.',
                 'Ett lån till ett nytt kök är på 50 000 kr. Månadsräntan är 1 %, och amorteringen är 2 500 kr per '
                 'månad. Hur stor är den första månadsbetalningen?', svarEnhet='kr')


def u_3_245(g):
    har(g, 'Ett lån är 120 000 kr. Rak amortering är 2 000 kr per månad och månadsräntan är 0,5 %.')
    return enkel([li('Räntan första månaden', mt(r'0{,}005\cdot120\,000=600')),
                  li('Lägg till amorteringen', mt(r'2\,000+600=2\,600'),
                     p('I början är räntan stor jämfört med amorteringen, eftersom skulden är stor.'))], '2 600 kr',
                 'På vilken skuld räknas räntan den första månaden?',
                 'En segelbåt köps med ett lån på 120 000 kr. Lånet har rak amortering på 2 000 kr per månad, och '
                 'månadsräntan är 0,5 %. Hur stor är den första betalningen?', svarEnhet='kr')


def u_3_246(g):
    har(g, 'Ett lån har kvarvarande skuld 80 000 kr.')
    return enkel([li('Räntan räknas på skulden som är kvar', mt(r'0{,}004\cdot80\,000=320')),
                  li(BET, mt(r'2\,500+320=2\,820'))], '2 820 kr',
                 'Räkna 0,4 % av skulden som är kvar.',
                 'Efter några år är skulden på ett billån 80 000 kr. Amorteringen är 2 500 kr per månad och '
                 'månadsräntan 0,4 %. Hur stor blir månadens betalning?', svarEnhet='kr')


def u_3_202(g):
    har(g, 'Ett lån på 96 000 kr amorteras med samma belopp varje månad under 4 år.')
    return enkel([li('Fyra år är 48 månader', mt(r'\frac{96\,000}{48}=2\,000'), p('Amorteringen är 2 000 kr.')),
                  li('Ränta på hela lånet första månaden', mt(r'0{,}005\cdot96\,000=480')),
                  li(BET, mt(r'2\,000+480=2\,480'))], '2 480 kr',
                 'Bestäm först amorteringen per månad.', svarEnhet='kr')


def u_3_533(g):
    har(g, 'Ett lån på 80 000 kr amorteras med 8000 kr per år.')
    return enkel([li('Första årets ränta räknas på hela lånet', mt(r'0{,}06\cdot80\,000=4\,800')),
                  li(BET, mt(r'8\,000+4\,800=12\,800'))], '12 800 kr',
                 'Vilka två delar betalar restaurangen det första året?',
                 'En restaurang lånar 80 000 kr till ett nytt kylrum. Lånet amorteras med 8 000 kr per år, och räntan '
                 'är 6 % per år på skulden. Hur mycket betalar restaurangen sammanlagt det första året?')


def u_3_534(g):
    har(g, 'Ett lån på 150 000 kr amorteras med 15 000 kr per år.')
    return enkel([li('Ränta det första året', mt(r'0{,}04\cdot150\,000=6\,000')),
                  li('Amortering plus ränta', mt(r'15\,000+6\,000=21\,000'))], '21 000 kr',
                 'Hur stor är räntan det första året?',
                 'Familjen Nilsson lånar 150 000 kr till en elbil. Lånet amorteras med 15 000 kr per år, och räntan är '
                 '4 % per år på skulden. Hur mycket betalar familjen sammanlagt det första året?')


# ================================================================== ränta längre fram i lånet (nivå 2)
def u_3_185(g):
    har(g, 'Ett lån på 50 000 kr amorteras med 2 500 kr per månad. Månadsräntan är 0,8 %.')
    return enkel([li('Skulden när andra månaden börjar', mt(r'50\,000-2\,500=47\,500')),
                  li('Andra månadens ränta', mt(r'0{,}008\cdot47\,500=380'),
                     p('Första månaden var räntan 400 kr. Den minskar när skulden minskar.'))], '380 kr',
                 'Hur stor är skulden efter den första amorteringen?',
                 'Ett lån till en ny altan är på 50 000 kr. Det amorteras med 2 500 kr per månad, och månadsräntan är '
                 '0,8 %. Hur stor är räntan den andra månaden?', svarEnhet='kr')


def u_3_249(g):
    har(g, 'Ett lån på 96 000 kr amorteras med 2 000 kr per månad. Månadsräntan är 0,5 %.')
    return enkel([li('Skulden när andra månaden börjar', mt(r'96\,000-2\,000=94\,000')),
                  li('Ränta på den skulden', mt(r'0{,}005\cdot94\,000=470')),
                  li(BET, mt(r'2\,000+470=2\,470'))], '2 470 kr', 'Vilken skuld gäller under den andra månaden?',
                 'En värmepump köps med ett lån på 96 000 kr. Lånet amorteras med 2 000 kr per månad, och '
                 'månadsräntan är 0,5 %. Hur stor blir den andra betalningen?', svarEnhet='kr')


def u_3_531(g):
    har(g, 'Ett lån på 60 000 kr amorteras med 10 000 kr i slutet av varje år.')
    return enkel([li('Skulden när år 3 börjar', p('Två amorteringar har gjorts.'), mt(r'60\,000-2\cdot10\,000=40\,000')),
                  li('Räntan år 3', mt(r'0{,}05\cdot40\,000=2\,000'))], '2 000 kr',
                 'Hur många amorteringar har gjorts när år 3 börjar?',
                 'En båtklubb lånar 60 000 kr till en ny brygga. Lånet amorteras med 10 000 kr i slutet av varje år. '
                 'Räntan är 5 % per år och räknas på skulden när året börjar. Hur stor är räntan år 3?')


def u_3_532(g):
    har(g, 'Ett lån på 200 000 kr amorteras med 25 000 kr i slutet av varje år.')
    return enkel([li('Skulden när år 4 börjar', p('Tre amorteringar har gjorts.'),
                     mt(r'200\,000-3\cdot25\,000=125\,000')),
                  li('Räntan år 4', mt(r'0{,}04\cdot125\,000=5\,000'))], '5 000 kr',
                 'Hur många amorteringar har gjorts när år 4 börjar?',
                 'Ett åkeri lånar 200 000 kr till en ny släpvagn. Lånet amorteras med 25 000 kr i slutet av varje år. '
                 'Räntan är 4 % per år och räknas på skulden när året börjar. Hur stor är räntan år 4?')


def u_3_664(g):
    har(g, 'Ett lån på 200 000 kr amorteras med 20 000 kr i slutet av varje år.')
    return enkel([li('Skulden under år 2', mt(r'200\,000-20\,000=180\,000')),
                  li('Räntan år 2', mt(r'0{,}03\cdot180\,000=5\,400'))], '5 400 kr',
                 'Vilken skuld gäller under det andra året?',
                 'En ridskola lånar 200 000 kr till ett nytt stall. Lånet amorteras med 20 000 kr i slutet av varje år, '
                 'och räntan är 3 % per år. Hur stor är räntan för år 2?')


def u_3_662(g):
    har(g, 'Tabellen är en del av en amorteringsplan.')
    return enkel([li('Läs av skulden före betalningen i månad 2', p('Skulden är 48 000 kr.')),
                  li('Månadsräntan 0,5 % på skulden', mt(r'0{,}005\cdot48\,000=240'),
                     p('Kontroll med månad 1: 0,005 · 50 000 = 250, som i tabellen.'))], '240 kr',
                 'Vilken skuld räknas räntan på i månad 2?')


def u_3_663(g):
    har(g, 'Ett lån på 30 000 kr amorteras med 2 500 kr per månad. Månadsräntan är 1 %.')
    return enkel([li('Skulden före den tredje betalningen', mt(r'30\,000-2\cdot2\,500=25\,000')),
                  li('Ränta i månad 3', mt(r'0{,}01\cdot25\,000=250')),
                  li(BET, mt(r'2\,500+250=2\,750'))], '2 750 kr',
                 'Hur många amorteringar har gjorts före den tredje betalningen?')


def u_3_93(g):
    har(g, 'Ett lån på 90 000 kr amorteras med 7 500 kr per månad. Månadsräntan är 0,6 %.')
    return enkel([li('Skulden före varje betalning', mt(r'90\,000,\quad82\,500,\quad75\,000')),
                  li('Räntan varje månad är 0,6 % av skulden', mt(r'540,\quad495,\quad450')),
                  li('Betalningarna är amortering plus ränta', al(r'8\,040+7\,995+7\,950', r'=23\,985'))], '23 985 kr',
                 'Räkna månad för månad. Vilken skuld gäller den andra månaden?',
                 'Sara lånar 90 000 kr till ett nytt badrum. Hon amorterar 7 500 kr per månad, och månadsräntan är '
                 '0,6 %. Hur mycket betalar hon sammanlagt under de tre första månaderna?', svarEnhet='kr')


# ================================================================== baklänges och resonemang (nivå 1–3)
def u_3_41(g):
    har(g, 'Den första betalningen är 6 960 kr.')
    return enkel([li('Räntan är det som inte är amortering', mt(r'6\,960-6\,000=960')),
                  li('Räntan är 0,8 % av lånet', al(r'0{,}008K=960', r'K=\frac{960}{0{,}008}=120\,000'),
                     p('Kontroll: 0,8 % av 120 000 kr är 960 kr.'))], '120 000 kr',
                 'Hur mycket av den första betalningen är ränta?', svarEnhet='kr')


def u_3_247(g):
    har(g, 'Vid rak amortering är månadens betalning 3 900 kr och amorteringen 3 000 kr.')
    return enkel([li('Räntan i kronor', mt(r'3\,900-3\,000=900')),
                  li('Månadsräntan = ränta / skuld', mt(r'\frac{900}{150\,000}=0{,}006=0{,}6\ \%'))], '0,6 %',
                 'Hur stor del av betalningen är ränta?')


def u_3_668(g):
    har(g, 'Ett utdrag från banken visar en månadsbetalning.')
    return enkel([li('Läs av räntan och skulden före betalningen', p('Räntan är 375 kr och skulden 75 000 kr.')),
                  li('Månadsräntan = ränta / skuld', mt(r'\frac{375}{75\,000}=0{,}005=0{,}5\ \%'),
                     p('Amorteringen behövs inte.'))], '0,5 %', 'Vilka två belopp på avin hör ihop med räntan?')


def u_3_95(g):
    har(g, 'Från och med vilken månad blir räntekostnaden mindre än 200 kr?')
    return enkel([li('Vilken skuld ger räntan 200 kr?', mt(r'\frac{200}{0{,}005}=40\,000'),
                     p('Räntan är mindre än 200 kr när skulden före betalningen är mindre än 40 000 kr.')),
                  li('Skulden före betalningen i månad n', mt(r'80\,000-(n-1)\cdot4\,000'),
                     p('Månad 11: 80 000 − 40 000 = 40 000 kr, ränta exakt 200 kr. Månad 12: 36 000 kr, ränta 180 kr.'))],
                 'Från månad 12', 'Vid vilken skuld blir räntan exakt 200 kr?',
                 'En frisersalong lånar 80 000 kr till nya stolar. Lånet amorteras med 4 000 kr per månad, och '
                 'månadsräntan är 0,5 %. Från och med vilken månad blir räntekostnaden mindre än 200 kr?')


def u_3_91(g):
    har(g, 'Förklara varför räntekostnaden brukar minska under lånets gång.')
    return enkel([li('Räntan räknas på skulden som är kvar',
                     p('Varje amortering minskar skulden. Med samma räntesats blir räntan i kronor då mindre för varje '
                       'månad.')),
                  li('Exempel', p('100 000 kr med 0,5 % månadsränta ger 500 kr. Efter amorteringar ned till 80 000 kr '
                                  'är räntan 400 kr.'))],
                 'Skulden minskar, och räntan räknas på den skuld som är kvar.')


def u_3_98(g):
    har(g, 'Vad händer med räntekostnaden från månad till månad vid rak amortering')
    return enkel([li('Skulden minskar med samma belopp varje månad',
                     p('Räntan är en fast procent av skulden, så den blir lägre varje månad.'))], 'Den minskar.',
                 'Vad händer med skulden när man amorterar?')


def u_3_251(g):
    har(g, 'Lån A amorteras på 24 månader och lån B på 48 månader.')
    return enkel([li('Samma skuld fördelas på olika många månader',
                     p('Med 120 000 kr som exempel: A amorterar 5 000 kr per månad och B 2 500 kr.'))], 'Lån A',
                 'Färre månader: blir varje amortering större eller mindre?')


def u_3_252(g):
    har(g, 'Ett lån kan amorteras med 2 000 kr/mån eller 3 000 kr/mån.')
    return enkel([li('Amorterat efter tio månader', al(r'10\cdot2\,000=20\,000', r'10\cdot3\,000=30\,000'),
                     p('Mer amorterat betyder lägre skuld.'))], '3 000 kr/mån',
                 'Hur mycket har betalats av efter tio månader i de två alternativen?')


def u_3_254(g):
    har(g, 'Två lån har samma räntesats och samma startskuld.')
    return enkel([li('Skulden i A minskar snabbare',
                     p('A amorterar mer varje månad, så skulden i A är lägre än i B under hela tiden.')),
                  li('Räntan räknas på skulden som är kvar',
                     p('Lägre skuld varje månad ger lägre ränta varje månad. Därför blir den totala räntan lägre i A.'))],
                 'A ger lägre total ränta, eftersom skulden minskar snabbare.',
                 'Vilket lån har lägst skuld efter några månader?')


# ================================================================== total ränta (nivå 3–5)
def u_3_666(g):
    har(g, 'Ett lån på 24 000 kr amorteras med 4 000 kr per månad. Månadsräntan är 1 %.')
    return enkel([li('Skulden före varje betalning', p('24 000, 20 000, 16 000, 12 000, 8 000 och 4 000 kr.')),
                  li('Summera skulderna och ta 1 %', al(r'24\,000+20\,000+\ldots+4\,000', r'=84\,000',
                                                         r'0{,}01\cdot84\,000=840'))], '840 kr',
                 'Hur många månader tar det att betala av lånet? Vilken skuld gäller varje månad?',
                 'Ett lån till en begagnad moped är på 24 000 kr. Det amorteras med 4 000 kr per månad, och '
                 'månadsräntan är 1 %. Hur mycket betalas i ränta sammanlagt?')


def u_3_670(g):
    har(g, 'Ett lån på 60 000 kr betalas av med rak amortering på 12 månader. Månadsräntan är 1 %.')
    lika(sum(60000 - 5000 * k for k in range(12)), 390000)
    return enkel([li('Amorteringen per månad', mt(r'\frac{60\,000}{12}=5\,000')),
                  li('Summan av skulderna före betalningarna',
                     al(r'60\,000+55\,000+\ldots+5\,000', r'=12\cdot\frac{60\,000+5\,000}{2}=390\,000'),
                     p('Medelskulden 32 500 kr gånger 12 månader.')),
                  li('Räntan är 1 % av summan', mt(r'0{,}01\cdot390\,000=3\,900'))], '3 900 kr',
                 'Räntan varje månad är 1 % av skulden. Kan du lägga ihop skulderna först?')


def u_3_539(g):
    har(g, 'Ett lån på 120 000 kr amorteras med lika stora belopp en gång per år i 10 år.')
    lika(12000 * 55, 660000)
    return enkel([li('Amorteringen per år', mt(r'\frac{120\,000}{10}=12\,000')),
                  li('Skulderna under åren', p('120 000, 108 000, …, 12 000 kr.'),
                     al(r'12\,000\cdot(10+9+\ldots+1)', r'=12\,000\cdot55=660\,000')),
                  li('Räntan är 4 % av summan', mt(r'0{,}04\cdot660\,000=26\,400'),
                     p('Kontroll: första årets ränta är 4 800 kr och sista årets 480 kr. Medelvärdet 2 640 kr gånger '
                       '10 år är 26 400 kr.'))], '26 400 kr',
                 'Gör en tabell med skulden och räntan för några år. Hur ändras räntan från år till år?')


def u_3_125(g):
    har(g, 'Du behöver låna 60 000 kr i 12 månader.')
    nara(0.006 * 390000, 2340, 1e-9)
    return enkel([li('Lån A: summan av skulderna före betalningarna', al(r'60\,000+55\,000+\ldots+5\,000', r'=390\,000')),
                  li('Lån A: ränta och total kostnad', al(r'0{,}006\cdot390\,000=2\,340', r'60\,000+2\,340=62\,340')),
                  li('Lån B: tolv lika stora betalningar', mt(r'12\cdot5\,230=62\,760')),
                  li('Jämför', mt(r'62\,760-62\,340=420'))], 'Lån A är billigast, 420 kr billigare.',
                 'Räkna vad varje lån kostar totalt. I A minskar skulden med 5 000 kr i månaden.')


def u_3_43(g):
    har(g, 'Ett billån på 240 000 kr ska betalas av med rak amortering under 48 månader.')
    a = [li('Dela lånet på 48 månader', mt(r'\frac{240\,000}{48}=5\,000'))]
    b = [li('Första månadens ränta på hela lånet', mt(r'0{,}004\cdot240\,000=960'))]
    c = [li('Före den 24:e betalningen har 23 amorteringar gjorts', mt(r'23\cdot5\,000=115\,000')),
         li('Skulden som är kvar', mt(r'240\,000-115\,000=125\,000'))]
    return flerdel([('', a, '5 000 kr', 'Fördela lånet lika på alla månader.', '', {'svarEnhet': 'kr'}),
                    ('', b, '960 kr', 'Räntan räknas på skulden när månaden börjar.', '', {'svarEnhet': 'kr'}),
                    ('', c, '125 000 kr', 'Amorteringen är 5 000 kr per månad. Hur många amorteringar har gjorts '
                                          'före den 24:e betalningen?', '', {'svarEnhet': 'kr'})],
                   ledtrad='Dela lånet på 48 månader. Före den 24:e betalningen har 23 amorteringar gjorts.')


def u_3_221(g):
    har(g, 'Ett lån på 120 000 kr betalas av med rak amortering på 10 000 kr per månad')
    a = [li('Före den första betalningen', p('Skulden är hela lånet, 120 000 kr.')),
         li('Före den tolfte betalningen har elva amorteringar gjorts', mt(r'120\,000-11\cdot10\,000=10\,000'))]
    b = [li('Skulden minskar lika mycket varje månad', p('Då är medelvärdet mitt emellan första och sista skulden.'),
            mt(r'\frac{120\,000+10\,000}{2}=65\,000'))]
    c = [li('Ränta på medelskulden i tolv månader', mt(r'0{,}005\cdot65\,000\cdot12=3\,900'),
            p('Kontroll: första räntan är 600 kr och sista 50 kr. Medelvärdet 325 kr gånger 12 är 3 900 kr.'))]
    return flerdel([('', a, '120 000 kr och 10 000 kr', 'Hur många amorteringar har gjorts före den tolfte betalningen?',
                     ''),
                    ('', b, '65 000 kr', 'Skulden går från 120 000 kr till 10 000 kr i lika stora steg.', ''),
                    ('', c, '3 900 kr', 'Medelskulden är 65 000 kr. Räntan är 0,5 % per månad i tolv månader.', '')],
                   ledtrad='Skulderna före betalningarna är 120 000, 110 000, …, 10 000 kr.')


def u_3_99(g):
    har(g, 'Två lån har samma startbelopp 84 000 kr')
    lika(Fr(84000 + 1750, 2) * Fr(2, 100) * 48, 41160)
    nara(2738.55 * 48 - 84000, 47450.4, 1e-6)
    a = [li('Rak amortering: amorteringen per månad', mt(r'\frac{84\,000}{48}=1\,750')),
         li('Skulderna före betalningarna minskar lika mycket', p('84 000, 82 250, …, 1 750 kr. Medelskulden är'),
            mt(r'\frac{84\,000+1\,750}{2}=42\,875')),
         li('Ränta på medelskulden i 48 månader', mt(r'0{,}02\cdot42\,875\cdot48=41\,160'))]
    b = [li('Alla betalningar för lån B', mt(r'48\cdot2\,738{,}55=131\,450{,}40')),
         li('Räntan är det som betalas utöver lånet', mt(r'131\,450{,}40-84\,000=47\,450{,}40'))]
    c = [li('Skulden i lån B minskar långsamt i början',
            p('I ett annuitetslån är betalningen i början mest ränta, så amorteringen är liten. Skulden är därför '
              'högre än i lån A under nästan hela tiden.')),
         li('Högre skuld ger mer ränta', p('Räntan räknas på skulden som är kvar, så lån B får högre total ränta.'))]
    return dict(s=delad([facit(a, '41 160 kr'), facit(b, '47 450,40 kr'),
                         facit(c, 'Skulden i lån B är högre under längre tid, så räntan blir större.')]))


# ================================================================== jämföra lån och avbetalning
def u_3_97(g):
    har(g, 'En dator kostar 7 200 kr kontant.')
    return enkel([li('Varje månad betalas 229 kr plus 35 kr i avgift', mt(r'36\cdot(229+35)=36\cdot264=9\,504')),
                  li('Lägg till startavgiften', mt(r'9\,504+450=9\,954')),
                  li('Jämför med kontantpriset', mt(r'9\,954-7\,200=2\,754'))], '2 754 kr',
                 'Vilka tre slags kostnader finns vid avbetalningen?',
                 'En mobiltelefon kostar 7 200 kr kontant. Vid avbetalning betalar man 229 kr i månaden i 36 månader, '
                 'en månadsavgift på 35 kr och en startavgift på 450 kr. Hur mycket dyrare blir avbetalningen än att '
                 'betala kontant?', svarEnhet='kr')


def u_3_667(g):
    har(g, 'En tv kan köpas på två sätt.')
    return enkel([li('Avbetalningen totalt', mt(r'12\cdot820=9\,840')),
                  li('Jämför med kontantpriset', mt(r'9\,840-8\,990=850'))], '850 kr',
                 'Hur mycket betalar man sammanlagt med avbetalning?')


def u_3_204(g):
    har(g, 'B: 1 900 kr direkt och därefter 620 kr per månad i 24 månader.')
    # Med 620 kr blev merkostnaden 12,6 %, och då godtog rättningen 10 (korrekt avrundat till en värdesiffra), alltså
    # butikens felaktiga påstående. Med 650 kr är merkostnaden 17,4 %, och 10 är inte längre en avrundning av svaret.
    lika(1900 + 24 * 650, 17500)
    nara(2600 / 14900, 0.174497, 1e-6)
    d = enkel([li('Hela kostnaden för alternativ B', al(r'1\,900+24\cdot650', r'=1\,900+15\,600=17\,500')),
              li('Merkostnaden i kronor', mt(r'17\,500-14\,900=2\,600')),
              li('Merkostnaden i procent av kontantpriset', mt(r'\frac{2\,600}{14\,900}\approx0{,}174=17{,}4\ \%'),
                 p('Avbetalningen kostar alltså betydligt mer än 10 % extra. Påståendet stämmer inte.'))],
              'Cirka 17,4 % mer, så påståendet är fel.', rättSvar=2600 / 149)
    d['t'] = g['t'].replace('620 kr per månad', '650 kr per månad')
    return d


def u_3_250(g):
    har(g, 'Lån A har 4 % årsränta och ingen avgift.')
    return enkel([li('Kostnaden för lån A', mt(r'0{,}04\cdot20\,000=800')),
                  li('Kostnaden för lån B', al(r'0{,}036\cdot20\,000+600', r'=720+600=1\,320'),
                     p('Den lägre räntan sparar bara 80 kr, men avgiften är 600 kr.'))], 'Lån A',
                 'Räkna båda kostnaderna i kronor. Glöm inte avgiften.')


def u_3_253(g):
    har(g, 'Lån A: 100 000 kr med 5 % årsränta.')
    return enkel([li('Första årets kostnad för A', mt(r'0{,}05\cdot100\,000=5\,000')),
                  li('Första årets kostnad för B', al(r'0{,}045\cdot100\,000+700', r'=4\,500+700=5\,200'))],
                 'Lån A är 200 kr billigare.', 'Räkna räntan för båda lånen. Lägg till avgiften för B.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
