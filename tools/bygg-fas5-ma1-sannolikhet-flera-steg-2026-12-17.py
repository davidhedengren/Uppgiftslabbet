r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `sannolikhet_flera_steg` (Försök i flera steg, 48 uppgifter).

Brister:
- Facit var steglistor utan rubriker. Tio inleddes med samma två mallmeningar (”Dela upp försöket i steg. Multiplicera
  sannolikheter längs samma väg …”), och delkorten i 5.05, 5.157 och 5.163 hade dem både som facit och som ledtråd.
  Nu har varje steg en rubrik för just uppgiften, och regeln står utskriven: multiplicera längs vägen, lägg ihop vägarna,
  komplementet, klassisk sannolikhet eller multiplikationsprincipen för antal.
- Kloner och samma tal:
  - 5.35 c var samma beräkning som 5.21 (0,3 och 0,7, exakt en träff) och har nu träffsannolikheten 0,8.
  - 5.52 var samma som 5.146 i komplementhändelse (\(0{,}8^4\)) och har nu 15 % och tre omgångar.
  - 5.53 hade samma tal som 5.460 (\(0{,}75^3\)) och har nu träffsannolikheten 0,3.
  - 5.171 var nästan samma som 5.618 (25 elever, sex flervalsfrågor) och handlar nu om skraplotter.
  - 5.465 var en restaurangmeny som 5.277 och är nu en glassbar.
  - 5.466 var en sifferkod som 5.467 och är nu ett cykellås.
- Serierna 5.464–5.468, 5.470–5.472, 5.473–5.476 och 5.477–5.478 hade gemensamma ledtrådar. Nu har alla egna.
- 5.05 a räknade inte upp utfallen. Nu visar facit alla 16 summor.
- Svarsformat:
  - Formatet bråk (även på decimalsvaret 0,34 i 5.268) och ”Svara i bråkform.” är ersatta av formatet sannolikhet.
  - 5.163 a, b och d har formatet sannolikhet.
  - ”Avrunda …” i 5.169 och 5.574 och ”Svara i decimalform.” i 5.617 togs bort. 5.169 har det exakta värdet.
  - Toleranser som godtog fel svar (5.52: ±0,5 procentenheter, 5.53 och 5.574: ±0,001) är nu snäva.
- Låsta: träden i 5.21, 5.155 och 5.157, svaren i 5.616 och 5.617 (`tools/ma1-omgang-b-trad-2026-10-24.test.js`) och
  0,60 i facit till 5.20 (`tools/ma1-urval-sannolikhet-2026-11-02.test.js`).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-sannolikhet-flera-steg-2026-12-17.py [--skriv]
"""
import re
import sys
from math import prod
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'sannolikhet_flera_steg'

MULT = r'Multiplicera längs vägen: \(P(A\text{ och }B)=P(A)\cdot P(B)\)'
VAGAR = 'Lägg ihop sannolikheterna för vägarna som ger händelsen'
MINST = r'Minst en: \(P(\text{minst en})=1-P(\text{ingen})\)'
KLASS = r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)'
MPR = r'Multiplikationsprincipen: antal sätt \(=n_1\cdot n_2\cdot\ldots\)'
FORV = r'Förväntat antal: \(\text{sannolikhet}\cdot\text{antal}\)'


def D(a, b):
    return rf'\(\dfrac{{{a}}}{{{b}}}\)'


# --- Multiplicera längs en väg ------------------------------------------------------------------------------------

def u_5_41(g):
    har(g, 'Bestäm sannolikheten att få sexa båda gångerna.')
    steg = [li('Sexa i ett kast', mt(r'P(\text{sexa})=\frac16')),
            li(MULT, mt(r'\frac16\cdot\frac16=\frac1{36}'))]
    return enkel(steg, D(1, 36))


def u_5_161(g):
    har(g, 'Bestäm sannolikheten att få krona alla tre gångerna.')
    steg = [li('Krona i ett kast', mt(r'P(\text{krona})=\frac12')),
            li(MULT, mt(r'\frac12\cdot\frac12\cdot\frac12=\frac18=12{,}5\,\%'))]
    return enkel(steg, D(1, 8))


def u_5_469(g):
    har(g, 'det först blir krona och sedan klave?')
    steg = [li('Ordningen är bestämd: krona i första kastet, klave i andra', p('Det är en enda väg i trädet.')),
            li(MULT, mt(r'\frac12\cdot\frac12=\frac14'))]
    return enkel(steg, D(1, 4), 'Hur stor är sannolikheten för krona i första kastet? Och för klave i det andra?')


def u_5_476(g):
    har(g, 'Ett prov har tre frågor med fyra svarsalternativ var')
    steg = [li('Rätt gissning på en fråga', mt(r'P(\text{rätt})=\frac14')),
            li(MULT, mt(r'\frac14\cdot\frac14\cdot\frac14=\frac1{64}'))]
    return enkel(steg, D(1, 64), 'Gissningarna påverkar inte varandra. Hur stor är chansen att gissa rätt på en fråga?')


def u_5_262(g):
    har(g, 'Hugo ska till en stuga')
    steg = [li('Vägvalet: en av två vägar är rätt', mt(r'P(\text{rätt väg})=\frac12')),
            li('Nyckeln: en av tre nycklar passar', mt(r'P(\text{rätt nyckel})=\frac13')),
            li(MULT, mt(r'\frac12\cdot\frac13=\frac16'))]
    return enkel(steg, D(1, 6))


def u_5_263(g):
    har(g, 'Vilket uttryck ger sannolikheten att laget vinner båda matcherna?')
    steg = [li('Båda matcherna ska vinnas: en enda väg i trädet', p('Vinst i första och vinst i andra matchen.')),
            li(MULT, mt(r'\frac35\cdot\frac23=\frac6{15}=\frac25'))]
    return enkel(steg, r'\(\frac35\cdot\frac23\)')


def u_5_265(g):
    har(g, 'Ella räknar')
    steg = [li('Båda stegen ska ske, ett i taget', p('Detaljen ska först godkännas och sedan klara testet. Det är en väg, '
                                                    'inte två alternativ.')),
            li(MULT, mt(r'\frac25\cdot\frac34=\frac6{20}=\frac3{10}'),
               p(r'Ellas summa \(\frac25+\frac34\) är större än 1 och kan inte vara en sannolikhet.'))]
    return enkel(steg, 'Metoden är fel, eftersom båda stegen måste inträffa längs samma väg och sannolikheterna därför '
                       'multipliceras.')


def u_5_264(g):
    har(g, 'En robot ska utföra två moment')
    steg = [li(MULT, p(r'Kalla sannolikheten att det andra momentet lyckas \(p\).'), mt(r'\frac47\cdot p=\frac27')),
            li(r'Dela båda leden med \(\frac47\)', mt(r'p=\frac27\cdot\frac74=\frac12'))]
    return enkel(steg, D(1, 2))


def u_5_269(g):
    har(g, 'Bara den som klarar det första provet får göra det andra.')
    steg = [li(MULT, p(r'Kalla sannolikheten att klara det andra provet \(p\).'), mt(r'\frac14\cdot p=\frac16')),
            li(r'Dela båda leden med \(\frac14\)', mt(r'p=\frac16\cdot\frac41=\frac46=\frac23'))]
    return enkel(steg, D(2, 3))


# --- Exakt en: två vägar ------------------------------------------------------------------------------------------

def u_5_21(g):
    har(g, 'Bestäm sannolikheten för exakt en träff.')
    steg = [li('Exakt en träff: träff–miss eller miss–träff',
               al(r'P(\text{T, M})=0{,}30\cdot0{,}70=0{,}21', r'P(\text{M, T})=0{,}70\cdot0{,}30=0{,}21')),
            li(VAGAR, mt(r'0{,}21+0{,}21=0{,}42'))]
    return enkel(steg, '0,42')


def u_5_155(g):
    har(g, 'Hur stor är sannolikheten att få rött precis en gång?')
    steg = [li('Rött precis en gång: rött–grönt eller grönt–rött',
               al(r'P(\text{R, G})=0{,}30\cdot0{,}60=0{,}18', r'P(\text{G, R})=0{,}70\cdot0{,}40=0{,}28')),
            li(VAGAR, mt(r'0{,}18+0{,}28=0{,}46'))]
    return enkel(steg, r'\(0{,}46=46\,\%\)')


def u_5_267(g):
    har(g, 'Bestäm sannolikheten att exakt en av händelserna inträffar.')
    steg = [li('Exakt en: A men inte B, eller B men inte A',
               al(r'P(A\text{, inte }B)=\frac38\cdot\frac35=\frac9{40}', r'P(\text{inte }A\text{, }B)=\frac58\cdot\frac25=\frac{10}{40}')),
            li(VAGAR, mt(r'\frac9{40}+\frac{10}{40}=\frac{19}{40}'))]
    return enkel(steg, D(19, 40))


def u_5_268(g):
    har(g, 'En produkt klarar två oberoende tester')
    steg = [li('Exakt ett: klarar första men inte andra, eller tvärtom',
               al(r'P(\text{K, M})=0{,}70\cdot0{,}10=0{,}07', r'P(\text{M, K})=0{,}30\cdot0{,}90=0{,}27')),
            li(VAGAR, mt(r'0{,}07+0{,}27=0{,}34'))]
    return enkel(steg, '0,34', svarFormat='sannolikhet')


def u_5_35(g):
    har(g, 'Rita ett träddiagram som visar de fyra möjliga utfallen med sannolikheter.')
    steg = [li('a) Två grenar i varje steg: träff 0,8 och miss 0,2',
               p('Från varje punkt går en gren för träff och en för miss. Trädet får fyra vägar:'),
               al(r'\text{TT}:\ 0{,}8\cdot0{,}8=0{,}64', r'\text{TM}:\ 0{,}8\cdot0{,}2=0{,}16',
                  r'\text{MT}:\ 0{,}2\cdot0{,}8=0{,}16', r'\text{MM}:\ 0{,}2\cdot0{,}2=0{,}04')),
            li('b) ' + MULT, mt(r'P(\text{båda träffar})=0{,}8\cdot0{,}8=0{,}64')),
            li('c) Exakt en träff: vägarna TM och MT', mt(r'0{,}16+0{,}16=0{,}32'))]
    d = enkel(steg, 'b) 0,64, c) 0,32', 'Varje skott har grenarna träff och miss. Multiplicera längs en väg och lägg ihop '
                                         'vägarna som ger exakt en träff.',
              rättSvar=[None, 0.64, 0.32], tolerans=[None, 1e-9, 1e-9])
    d['t'] = g['t'].replace('sannolikheten 0,7 vid', 'sannolikheten 0,8 vid')
    assert d['t'] != g['t']
    return d


# --- Flera vägar och okänd sannolikhet ----------------------------------------------------------------------------

def u_5_470(g):
    har(g, 'Elin går till skolan med sannolikheten 0,7')
    steg = [li('Väg 1: går och kommer för sent', mt(r'0{,}7\cdot0{,}1=0{,}07')),
            li('Väg 2: cyklar och kommer för sent', mt(r'0{,}3\cdot0{,}05=0{,}015')),
            li(VAGAR, mt(r'0{,}07+0{,}015=0{,}085'))]
    return enkel(steg, '0,085', 'Hon kan komma för sent på två sätt: när hon går eller när hon cyklar. Hur ofta cyklar hon?')


def u_5_471(g):
    har(g, 'En butik får 40 % av sina varor från leverantör A')
    steg = [li('Väg 1: från A och skadad', mt(r'0{,}4\cdot0{,}25=0{,}10')),
            li('Väg 2: från B och skadad', mt(r'0{,}6\cdot0{,}10=0{,}06')),
            li(VAGAR, mt(r'0{,}10+0{,}06=0{,}16'))]
    return enkel(steg, '0,16', 'Rita ett träd med leverantören först och skadad eller hel sedan. Hur stor andel kommer från B?')


def u_5_472(g):
    har(g, 'En fotbollsmatch spelas hemma med sannolikheten 0,5.')
    steg = [li('Väg 1: hemmamatch och vinst', mt(r'0{,}5\cdot0{,}8=0{,}40')),
            li('Väg 2: bortamatch och vinst', mt(r'0{,}5\cdot0{,}3=0{,}15')),
            li(VAGAR, mt(r'0{,}40+0{,}15=0{,}55'))]
    return enkel(steg, '0,55', 'Laget kan vinna både hemma och borta. Räkna varje väg för sig.')


def u_5_574(g):
    har(g, 'Lag A och lag B spelar en serie i bäst av tre matcher.')
    steg = [li('A vinner serien på tre sätt: AA, ABA eller BAA',
               al(r'\text{AA}:\ 0{,}6\cdot0{,}6=0{,}36', r'\text{ABA}:\ 0{,}6\cdot0{,}4\cdot0{,}6=0{,}144',
                  r'\text{BAA}:\ 0{,}4\cdot0{,}6\cdot0{,}6=0{,}144')),
            li(VAGAR, mt(r'0{,}36+0{,}144+0{,}144=0{,}648')),
            li('Jämför med en enda match', p('Ett lag som vinner 60 % av matcherna vinner nästan 65 % av serierna. Det '
                                             'bättre laget gynnas av att man spelar fler matcher.'))]
    return enkel(steg, '0,648', tolerans=1e-9, kgInstruktion=None)


def u_5_617(g):
    har(g, 'Ella, Saga och Nora skjuter var sin straff.')
    steg = [li('Räkna bort de två andra fallen: tre mål och inga mål',
               al(r'P(3\text{ mål})=0{,}9\cdot0{,}5\cdot0{,}2=0{,}09', r'P(0\text{ mål})=0{,}1\cdot0{,}5\cdot0{,}8=0{,}04')),
            li('Alla fall tillsammans har sannolikheten 1', mt(r'1-0{,}09-0{,}04=0{,}87'))]
    return enkel(steg, '0,87', kgInstruktion=None)


def u_5_616(g):
    har(g, 'På en skolfest snurrar 180 elever ett lyckohjul.')
    steg = [li('Andelen som fick pris', mt(r'\frac{27}{180}=0{,}15')),
            li('Två vägar till pris: basket och träff, eller lott och vinst', mt(r'\frac14\cdot x+\frac34\cdot\frac1{10}=0{,}15')),
            li(r'Lös ut \(x\)', al(r'0{,}25x+0{,}075=0{,}15', r'0{,}25x=0{,}075', r'x=0{,}3'))]
    return enkel(steg, r'\(x=0{,}3\), alltså 30 %')


def u_5_37(g):
    har(g, 'Bestäm sannolikheten att en pilkastare träffar högsta poängen.')
    steg = [li('Andelen som träffade högsta poängen eller drog en dam', mt(r'\frac{18}{240}=\frac3{40}')),
            li(r'Två vägar: pil och högsta poäng, eller kort och dam',
               p(r'Kalla sannolikheten att en pilkastare träffar högsta poängen \(x\). 4 av 52 kort är damer.'),
               mt(r'\frac26\cdot x+\frac46\cdot\frac4{52}=\frac3{40}')),
            li(r'Förenkla och lös ut \(x\)', al(r'\frac x3+\frac2{39}=\frac3{40}', r'\frac x3=\frac{117-80}{1\,560}=\frac{37}{1\,560}',
                                                    r'x=\frac{37}{520}\approx0{,}071'))]
    return enkel(steg, r'\(\dfrac{37}{520}\approx7{,}1\,\%\)')


def u_5_53(g):
    har(g, 'Spelet avslutas när spelaren träffar eller efter högst fyra kast.')
    steg = [li('Spelet går till fjärde kastet när de tre första missar', mt(r'P(\text{tre missar})=0{,}7^3=0{,}343')),
            li(r'Vinst: träff senast på tredje kastet, \(P=1-P(\text{tre missar})\)', mt(r'1-0{,}343=0{,}657'))]
    d = enkel(steg, 'vinst 0,657, fjärde kastet 0,343', 'Spelet når fjärde kastet precis när de tre första kasten missar.',
              rättSvar=[0.657, 0.343], tolerans=[1e-9, 1e-9])
    d['t'] = g['t'].replace('träffsannolikheten 0,25 per', 'träffsannolikheten 0,3 per')
    assert d['t'] != g['t']
    return d


# --- Minst en och förväntat antal ---------------------------------------------------------------------------------

def u_5_52(g):
    har(g, 'Hur stor är sannolikheten att vinna minst en gång på fyra omgångar?')
    steg = [li('Ingen vinst: förlust i alla tre omgångarna', al(r'P(\text{tre förluster})', r'=0{,}85^3=0{,}614125')),
            li(MINST, mt(r'1-0{,}614125=0{,}385875\approx38{,}6\,\%'))]
    return enkel(steg, r'Cirka \(38{,}6\,\%\)', 'Räkna först sannolikheten att förlora alla tre omgångarna.',
                 t='En spelare har 15 % chans att vinna varje omgång. Omgångarna är oberoende. Hur stor är sannolikheten '
                   'att vinna minst en gång på tre omgångar?', rättSvar=38.5875, tolerans=0.006)


def u_5_169(g):
    har(g, 'Ett lotteri har 400 lotter numrerade 1–400.')
    v = 1 - prod(range(356, 361)) / prod(range(396, 401))
    nara(v, 0.41116, 1e-5)
    steg = [li('Var tionde lott vinner', p('Numren 7, 17, 27, … 397 vinner: 40 vinstlotter och 360 nitlotter.')),
            li('Ingen vinst: fem nitlotter, antalet minskar för varje lott',
               al(r'P(\text{ingen vinst})', r'=\frac{360}{400}\cdot\frac{359}{399}\cdot\frac{358}{398}\cdot\frac{357}{397}\cdot\frac{356}{396}',
                  r'\approx0{,}5888')),
            li(MINST, mt(r'1-0{,}5888\approx0{,}411=41{,}1\,\%'))]
    return enkel(steg, r'Cirka \(41{,}1\,\%\)', rättSvar=round(v * 100, 4), tolerans=0.006, kgInstruktion='Svara i procent.')


def u_5_171(g):
    har(g, '25 elever svarar slumpmässigt på sex flervalsfrågor.')
    steg = [li('Ingen vinst på en lott: alla tre rutor är nitar', mt(r'P(\text{tre nitar})=0{,}9^3=0{,}729')),
            li(MINST, mt(r'1-0{,}729=0{,}271')),
            li(FORV, mt(r'200\cdot0{,}271=54{,}2'))]
    return enkel(steg, 'Ungefär 54 personer', 'Räkna först sannolikheten att en lott inte ger någon vinst alls.',
                 t='200 personer köper var sin skraplott med tre rutor. Varje ruta ger vinst med sannolikheten 0,1, '
                   'oberoende av de andra rutorna. Ungefär hur många av personerna kan man förvänta sig vinner på minst en '
                   'ruta?', rättSvar='54')


def u_5_266(g):
    har(g, 'Två oberoende kontroller klaras med sannolikheterna')
    lika(g['rättSvar'], ['2/3', '29/30'])
    a = [li(MULT, mt(r'\frac56\cdot\frac45=\frac{20}{30}=\frac23'))]
    b = [li('Ingen klaras: båda misslyckas', mt(r'P(\text{ingen})=\frac16\cdot\frac15=\frac1{30}')),
         li(MINST, mt(r'1-\frac1{30}=\frac{29}{30}'))]
    return flerdel([('', a, D(2, 3), 'Båda kontrollerna ska klaras. Följ den vägen i trädet.', ''),
                    ('', b, D(29, 30), 'Motsatsen till minst en är att ingen kontroll klaras.', '')],
                   svarFormat=['sannolikhet', 'sannolikhet'])


def u_5_157(g):
    har(g, 'Ett mynt singlas två gånger.')
    lika(g['rättSvar'], [0.5, 0.25, 0.75])
    a = [li('Grenarna från samma punkt har summan 1', mt(r'1-0{,}5=0{,}5'),
            p('Det gäller vid varje förgrening, både i första och andra kastet.'))]
    b = [li(MULT, mt(r'P(\text{krona, krona})=0{,}5\cdot0{,}5=0{,}25'))]
    c = [li('Ingen krona: klave båda gångerna', mt(r'P(\text{klave, klave})=0{,}5\cdot0{,}5=0{,}25')),
         li(MINST, mt(r'1-0{,}25=0{,}75'))]
    return flerdel([('', a, '0,5', 'Krona och klave från samma punkt ska tillsammans bli 1.', ''),
                    ('', b, '0,25', 'Följ vägen krona–krona och multiplicera.', ''),
                    ('', c, '0,75', 'Det finns bara en väg utan krona. Vilken?', '')])


def u_5_163(g):
    har(g, 'En spelomgång fortsätter tills första träffen.')
    lika(g['rättSvar'], [0.12, 0.092928, 1, 0.4003])
    a = [li('Träff på första kastet är ett enda steg', mt(r'P(\text{träff})=0{,}12'))]
    b = [li('Miss, miss och sedan träff', mt(r'0{,}88\cdot0{,}88\cdot0{,}12=0{,}092928'))]
    c = [li('Fyra kast kostar 4 poäng, träffen ger 5', mt(r'5-4=1'))]
    d = [li('Vinst om första träffen kommer senast på fjärde kastet', p('Vid femte kastet är kostnaden 5 poäng, lika mycket '
                                                                         'som vinsten.')),
         li(r'Ingen träff på fyra kast: \(P=0{,}88^4\)', mt(r'1-0{,}88^4\approx1-0{,}5997=0{,}4003'))]
    return flerdel([('', a, '0,12', 'Sannolikheten står i uppgiften.', ''),
                    ('', b, '0,092928', 'Den första träffen på tredje kastet betyder två missar först.', ''),
                    ('', c, '1 poäng', 'Hur mycket har fyra kast kostat?', ''),
                    ('', d, r'\(\approx0{,}4003\)', 'Vilket är det sista kast där en träff fortfarande ger vinst? Räkna '
                                                    'motsatsen.', '')],
                   svarFormat=['sannolikhet', 'sannolikhet', 'numeriskt', 'sannolikhet'])


# --- Utfall och tabeller ------------------------------------------------------------------------------------------

def u_5_05(g):
    har(g, 'En symmetrisk fyrsidig tärning har talen 1, 2, 4 och 7.')
    lika(g['rättSvar'], [8, '3/4'])
    a = [li('Skriv upp alla 16 summor, en rad för första tärningen',
            al(r'1:\ 2,\ 3,\ 5,\ 8', r'2:\ 3,\ 4,\ 6,\ 9', r'4:\ 5,\ 6,\ 8,\ 11', r'7:\ 8,\ 9,\ 11,\ 14')),
         li('Räkna hur ofta varje summa förekommer', p('Summan 8 förekommer tre gånger (1 + 7, 4 + 4 och 7 + 1). Ingen '
                                                       'annan summa förekommer mer än två gånger.'))]
    b = [li('Ingen jämn: båda visar 1 eller 7', mt(r'P(\text{båda udda})=\frac24\cdot\frac24=\frac14')),
         li(MINST, mt(r'1-\frac14=\frac34'))]
    return flerdel([('', a, '8', 'Ställ upp alla 16 kombinationer i en tabell och räkna hur ofta varje summa kommer.', ''),
                    ('', b, D(3, 4), 'Bara 2 och 4 är jämna. Räkna motsatsen: att båda visar udda tal.', '')],
                   svarFormat=['numeriskt', 'sannolikhet'])


def u_5_473(g):
    har(g, 'Hur stor är sannolikheten att summan blir 7?')
    steg = [li('Två tärningar ger 6 · 6 = 36 lika sannolika utfall', p('Summan 7 fås med (1, 6), (2, 5), (3, 4), (4, 3), '
                                                                       '(5, 2) och (6, 1).')),
            li(KLASS, mt(r'P=\frac6{36}=\frac16'))]
    return enkel(steg, D(1, 6), 'Hur många av de 36 utfallen har summan 7? Börja med att första tärningen visar 1.')


def u_5_474(g):
    har(g, 'Hur stor är sannolikheten att summan blir 10?')
    steg = [li('Två tärningar ger 36 lika sannolika utfall', p('Exakt i mål betyder summan 10. Den fås med (4, 6), (5, 5) och (6, 4).')),
            li(KLASS, mt(r'P=\frac3{36}=\frac1{12}'))]
    return enkel(steg, D(1, 12), 'Summan 10 kräver stora tal. Vilka par ger 10?',
                 t='I ett brädspel står din pjäs tio rutor från mål. Du kastar två tärningar och flyttar summan. Hur stor '
                   'är sannolikheten att du hamnar exakt i mål på nästa kast?')


def u_5_475(g):
    har(g, 'Hur stor är sannolikheten att produkten blir ett jämnt tal?')
    steg = [li('Produkten är udda bara om båda talen är udda', mt(r'3\cdot3=9\text{ utfall}')),
            li(KLASS, al(r'P(\text{jämn produkt})', r'=\frac{36-9}{36}=\frac{27}{36}=\frac34'))]
    return enkel(steg, D(3, 4), 'När blir en produkt udda? Räkna de utfallen och dra bort dem.')


def u_5_33(g):
    har(g, 'Givet att produkten av talen är jämn')
    lika(g['rättSvar'], '1/3')
    steg = [li('Jämn produkt: inte båda udda', mt(r'36-3\cdot3=27\text{ utfall}')),
            li('Jämn summa: båda jämna eller båda udda', p('Båda udda är redan uteslutna, så bara båda jämna återstår: '
                                                           r'\(3\cdot3=9\) utfall.')),
            li('Andelen av de 27 utfallen', mt(r'\frac9{27}=\frac13'))]
    return enkel(steg, D(1, 3))


def u_5_160(g):
    har(g, 'I en klass med 40 elever har 32 rätt på uppgift 1')
    steg = [li('Rätten kommer i ordning, så grupperna kan räknas ut med subtraktion',
               al(r'\text{exakt ett rätt}:\ 32-20=12', r'\text{exakt två rätt}:\ 20-8=12')),
            li(KLASS, mt(r'P=\frac{12+12}{40}=\frac{24}{40}=60\,\%'))]
    return enkel(steg, r'\(60\,\%\)')


def u_5_20(g):
    har(g, 'Tre oberoende hjul visar heltal.')
    steg = [li('B + C är alltid udda', p('Ett jämnt tal plus ett udda tal blir udda.')),
            li('Totalsumman blir udda om A är jämnt', p('Udda + jämnt = udda, men udda + udda = jämnt.'),
               mt(r'P(\text{A jämnt})=1-0{,}40=0{,}60'))]
    return enkel(steg, '60 %, eftersom B+C alltid är udda och A därför måste vara jämn.')


def u_5_38(g):
    har(g, 'Tre lyckohjul snurras en gång vardera.')
    steg = [li('C ger alltid udda', p('Summan blir udda när A + B är jämn, alltså när A och B har samma paritet.')),
            li('A och B båda udda eller båda jämna', mt(r'\frac12\cdot\frac13+\frac12\cdot\frac23=\frac16+\frac26=\frac12')),
            li('Skriv som procent', mt(r'\frac12=50\,\%'))]
    return enkel(steg, r'\(50\,\%\)')


# --- Antal sätt ---------------------------------------------------------------------------------------------------

def u_5_275(g):
    har(g, 'Du kastar ett mynt och därefter en vanlig sexsidig tärning.')
    steg = [li(MPR, p('Myntet ger 2 utfall, och till vart och ett kan tärningen ge 6.'), mt(r'2\cdot6=12'))]
    return enkel(steg, '12')


def u_5_276(g):
    har(g, 'En kod består av en bokstav vald bland A, B, C')
    steg = [li(MPR, p('3 val för bokstaven och 10 val för vardera siffran.'), mt(r'3\cdot10\cdot10=300'))]
    return enkel(steg, '300')


def u_5_277(g):
    har(g, 'En meny består av 4 huvudrätter, 3 drycker och 2 desserter.')
    steg = [li(MPR, p('En komplett meny har en huvudrätt, en dryck och en dessert.'), mt(r'4\cdot3\cdot2=24'))]
    return enkel(steg, '24')


def u_5_278(g):
    har(g, 'Tre trafikljus kan oberoende visa rött, gult eller grönt.')
    steg = [li(MPR, p('Varje ljus har 3 färger, och ljusen är olika platser i ordningen.'), mt(r'3\cdot3\cdot3=3^3=27'))]
    return enkel(steg, '27')


def u_5_279(g):
    har(g, 'utan att samma siffra får användas två gånger.')
    steg = [li(MPR, p('Första siffran har 5 val. Den får inte upprepas, så andra siffran har 4 val.'), mt(r'5\cdot4=20'))]
    return enkel(steg, '20')


def u_5_464(g):
    har(g, 'Du har 3 tröjor och 4 par byxor.')
    steg = [li(MPR, p('Varje tröja kan kombineras med alla 4 par byxor.'), mt(r'3\cdot4=12'))]
    return enkel(steg, '12', 'Tänk dig att du väljer tröja först. Hur många byxor kan varje tröja paras med?')


def u_5_465(g):
    har(g, 'En restaurang har 3 förrätter, 5 huvudrätter och 2 efterrätter.')
    steg = [li(MPR, p('Du väljer en strut, en smak och en topping.'), mt(r'3\cdot5\cdot2=30'))]
    return enkel(steg, '30', 'Hur många val finns för struten, smaken och toppingen?',
                 t='I en glassbar kan du välja mellan 3 sorters strut, 5 glassmaker och 2 toppingar. Hur många olika glassar '
                   'med en strut, en smak och en topping kan du beställa?')


def u_5_466(g):
    har(g, 'En kod består av tre siffror, 0–9.')
    steg = [li(MPR, p('Vart och ett av de tre hjulen kan stå på 10 siffror.'), mt(r'10\cdot10\cdot10=1\,000'))]
    return enkel(steg, '1 000', 'Hur många lägen har varje hjul? Alla hjul vrids oberoende av varandra.',
                 t='Ett cykellås har tre hjul med siffrorna 0–9. Hur många olika koder kan låset ha?')


def u_5_467(g):
    har(g, 'En PIN-kod har fyra siffror')
    steg = [li(MPR, p('Var och en av de fyra platserna har 10 val.'), mt(r'10\cdot10\cdot10\cdot10=10^4=10\,000'))]
    return enkel(steg, '10 000', 'Fyra platser med tio val på varje. Skriv produkten som en potens.')


def u_5_468(g):
    har(g, 'En registreringsskylt i ett spel består av en bokstav')
    steg = [li(MPR, p('26 val för bokstaven och 10 för siffran.'), mt(r'26\cdot10=260'))]
    return enkel(steg, '260', 'Varje bokstav kan följas av vilken siffra som helst.')


def u_5_477(g):
    har(g, 'På hur många sätt kan fyra personer ställa sig i en kö?')
    steg = [li(MPR, p('Första platsen: 4 val. Den personen är upptagen, så andra platsen har 3 val, sedan 2 och 1.'),
               mt(r'4\cdot3\cdot2\cdot1=24'))]
    return enkel(steg, '24', 'Hur många kan stå först? Hur många är kvar till andra platsen?')


def u_5_478(g):
    har(g, 'Ett lösenord består av två bokstäver från A–Z')
    steg = [li(MPR, p('Bokstäver får upprepas, så båda platserna har 26 val.'), mt(r'26\cdot26=676'))]
    return enkel(steg, '676', 'Får samma bokstav användas två gånger? Hur många val har då andra platsen?')


ANDRINGAR = andringar(globals())


def med_format(fn):
    """Bråksvar får formatet sannolikhet, så att rätt avrundade decimaltal och procent också godtas."""
    def ny(g):
        d = fn(g)
        r = d.get('rättSvar', g.get('rättSvar'))
        if isinstance(r, str) and re.fullmatch(r'\d+/\d+', r):
            d['svarFormat'] = 'sannolikhet'
        if g.get('kgInstruktion') == 'Svara i bråkform.' and 'kgInstruktion' not in d:
            d['kgInstruktion'] = None
        return d
    return ny


ANDRINGAR = {k: med_format(f) for k, f in ANDRINGAR.items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
