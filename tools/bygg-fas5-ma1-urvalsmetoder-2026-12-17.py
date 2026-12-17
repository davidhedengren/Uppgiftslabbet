r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `urvalsmetoder` (Urval och felkällor, 50 uppgifter, 43 ändrade).

Brister:
- Facit var en eller två punkter utan rubrik, fyra började med ”Steg 1:”, och fem hade bara en rubrik utan förklaring
  (”Urvalet är de som faktiskt väljs ut ur populationen”). Nu har varje steg en rubrik: vilka som kan komma med i
  urvalet, vilken grupp som missas, åt vilket håll resultatet blir fel, eller vilken urvalsmetod beskrivningen passar.
- Kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.521 | 5.222 (var 20:e person i ett register) | var 50:e flaska på ett löpande band |
  | 5.525 | 5.224 (varför stickprov) | ett opinionsinstitut inför ett val |
  | 5.526 | simhallen i 5.107 (motionsvanor på gym) | läsvanor bland biblioteksbesökare |
  | 5.529 | 5.225 (bortfallet i en enkät) | en enkät till bilägare om parkeringen |
  | 5.220 | Instagram och elevregister i 5.66 | biblioteket, en lapp i matsalen och elevregistret |

- Serien 5.518–5.529 hade samma ledtråd (”Populationen är hela gruppen … Stickprovet är de som faktiskt undersöks.”)
  även när frågan gällde urvalsmetod eller bortfall. Nu har alla egna.
- 5.571 hade ”Avrunda till en decimal.” i KG och toleransen 0,05 på svaret 50 %. Båda är borttagna.
- 5.665–5.671 hade redan rubriker och genomtänkta facit och lämnas orörda.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-urvalsmetoder-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'urvalsmetoder'

POP = 'Populationen: hela gruppen man vill uttala sig om'
URV = 'Urvalet (stickprovet): de som faktiskt undersöks'
SLUMP = 'Obundet slumpmässigt urval: alla har samma chans att väljas'
STRAT = 'Stratifierat urval: dela i grupper och lotta inom varje grupp'
SYST = 'Systematiskt urval: var \\(k\\):te i en lista efter en slumpad start'
BEKV = 'Bekvämlighetsurval: de som är lättast att nå'
SJALV = 'Självurval: deltagarna väljer själva att svara'
BORT = 'Bortfall: utvalda som inte svarar'
TOTAL = 'Totalundersökning: hela populationen undersöks'
SNED = 'Vilka kan inte komma med i urvalet?'


def ratt(g):
    r = [a['txt'] for a in g['alternativ'] if a['ratt']]
    assert len(r) == 1, g['id']
    return r[0]


def alt(*rader):
    ut = [{'txt': t, 'ratt': True} if k is None else {'txt': t, 'ratt': False, 'kommentar': k} for t, k in rader]
    assert sum(a['ratt'] for a in ut) == 1
    return ut


def val(g, steg, ledtrad=None, **o):
    svar = ratt(dict(g, **{k: v for k, v in o.items() if k == 'alternativ'}))
    return enkel(steg, svar, ledtrad, **o)


# --- Population, urval och begrepp --------------------------------------------------------------------------------

def u_5_29(g):
    har(g, 'En kommun vill veta vad alla 16–19-åringar tycker om kollektivtrafiken.')
    steg = [li(POP, p('Kommunen vill veta vad alla 16–19-åringar tycker, inte bara de som åker buss eller svarar.'))]
    return val(g, steg)


def u_5_218(g):
    har(g, 'En kommun vill undersöka alla invånare över 18 år.')
    steg = [li('Gruppen som slutsatsen ska gälla för', p('Här är det alla kommuninvånare över 18 år.')),
            li(POP, p('Urvalet är bara de som faktiskt tillfrågas.'))]
    return val(g, steg)


def u_5_219(g):
    har(g, '200 personer väljs från populationen och intervjuas.')
    steg = [li(URV, p('De 200 är den del av populationen som faktiskt intervjuas.'))]
    return val(g, steg)


def u_5_518(g):
    har(g, 'Vad är ett stickprov?')
    steg = [li(URV, p('Ett stickprov är en del av populationen. Hela gruppen kallas population.'))]
    return val(g, steg, 'Ett stickprov är en del av något. En del av vad?')


def u_5_65(g):
    har(g, 'En forskare vill undersöka medelvikten hos alla 15-åringar i Sverige.')
    steg = [li('a) ' + POP, p('Här är det alla 15-åringar i Sverige.')),
            li('b) ' + URV, p('De 200 som mäts är urvalet.')),
            li('c) Varför man väljer ett urval', p('Att mäta alla 15-åringar i landet tar för lång tid och kostar för mycket. '
                                                   'Ett tillräckligt stort, slumpmässigt urval ger en bra uppskattning till '
                                                   'en bråkdel av kostnaden.'))]
    return enkel(steg, 'a) populationen, b) urvalet (stickprovet), c) det är billigare och går snabbare än att mäta alla.')


def u_5_217(g):
    har(g, 'Alla elever på en skola får svara på en enkät.')
    steg = [li(TOTAL, p('Alla elever svarar, så hela populationen undersöks. Det är inget stickprov och inget bortfall.'))]
    return val(g, steg)


def u_5_522(g):
    har(g, 'Vad kallas det när alla i populationen undersöks?')
    steg = [li(TOTAL, p('En folkräkning där alla invånare räknas är ett exempel.'))]
    return val(g, steg, 'Undersökningen omfattar hela populationen, inte en del av den.')


def u_5_225(g):
    har(g, '300 personer väljs slumpmässigt till en enkät, men bara 180 svarar.')
    steg = [li(BORT, mt(r'300-180=120\text{ personer}'))]
    return val(g, steg)


def u_5_529(g):
    har(g, 'I en enkät till 1 000 personer svarade 620.')
    steg = [li(BORT, mt(r'1\,000-620=380\text{ bilägare}'), p('Bilägarna valdes ut men lämnade inget svar.'))]
    return val(g, steg, 'De 380 valdes ut men svarade inte. Vad kallas det?',
               t='En kommun skickar en enkät om parkeringen till 1 000 bilägare. 620 svarar. Vad kallas de 380 som inte '
                 'svarade?')


def u_5_224(g):
    har(g, 'Varför används ofta stickprov?')
    steg = [li('Att fråga alla tar tid och kostar mycket', p('Ett välgjort stickprov ger användbar information med mycket '
                                                             'mindre arbete.')),
            li('Felkällor finns kvar', p('Bortfall och snedvridna urval kan fortfarande ge fel.'))]
    return val(g, steg)


def u_5_525(g):
    har(g, 'Varför används ofta stickprov i stället för totalundersökningar?')
    steg = [li('Att fråga alla röstberättigade tar för lång tid', p('Det är miljontals personer.')),
            li('Ett bra stickprov räcker', p('2 000 slumpvis valda personer ger en ungefärlig bild till en liten del av '
                                             'kostnaden. Resultatet blir inte exakt detsamma som om alla tillfrågades.'))]
    return val(g, steg, 'Hur många röstberättigade finns i Sverige? Vad skulle det kosta att fråga alla?',
               t='Inför ett val frågar ett opinionsinstitut 2 000 personer vilket parti de tänker rösta på, i stället för att '
                 'fråga alla röstberättigade. Varför gör man så?')


def u_5_527(g):
    har(g, 'Vad betyder det att ett stickprov är representativt?')
    steg = [li('Representativt: stickprovet liknar populationen', p('Fördelningen av till exempel ålder, kön och boendeort '
                                                                    'är ungefär densamma som i hela populationen.')),
            li('Storleken räcker inte', p('Ett stort stickprov kan ändå vara snedvridet om fel personer väljs.'))]
    return val(g, steg, 'Vad ska ett stickprov likna för att resultatet ska gå att överföra till alla?')


# --- Urvalsmetoder ------------------------------------------------------------------------------------------------

def u_5_519(g):
    har(g, 'Vad kännetecknar ett obundet slumpmässigt urval?')
    steg = [li(SLUMP, p('Ingen grupp gynnas, eftersom varje individ har samma sannolikhet att komma med.'))]
    return val(g, steg, 'Vad betyder ordet slumpmässigt för chansen att bli vald?')


def u_5_528(g):
    har(g, 'Vilken metod ger ett obundet slumpmässigt urval av 400 kunder?')
    steg = [li(SLUMP, p('Om en dator slumpar ur hela registret har alla 8 000 kunder samma chans.')),
            li('De andra metoderna gynnar vissa kunder', p('De som ringer först, de senaste och de i en viss stad har större '
                                                           'chans än andra.'))]
    return val(g, steg, 'I vilken metod har alla 8 000 kunder samma chans att komma med?')


def u_5_216(g):
    har(g, 'Eleverna delas först efter program och sedan lottas ett antal elever inom varje program.')
    steg = [li(STRAT, p('Programmen är grupperna (strata). Inom varje program lottas eleverna.'))]
    return val(g, steg)


def u_5_523(g):
    har(g, 'En kommun delar upp invånarna i åldersgrupper')
    steg = [li(STRAT, p('Åldersgrupperna är strata, och urvalet görs inom var och en av dem.')),
            li('Skillnaden mot klusterurval', p('Vid klusterurval lottar man hela grupper och undersöker alla i dem.'))]
    return val(g, steg, 'Först delas invånarna i grupper. Lottas sedan hela grupper, eller lottas personer i varje grupp?')


def u_5_100(g):
    har(g, 'En skola har tre program med mycket olika storlek.')
    steg = [li('Med en gemensam lottning kan ett litet program missas helt', p('Det är just det man vill undvika.')),
            li(STRAT, p('Dela eleverna efter program och lotta ett bestämt antal i varje program. Då kommer alla program med, '
                        'och urvalet bygger ändå på slumpen.'))]
    return val(g, steg)


def u_5_103(g):
    har(g, 'Förklara varför det kan vara bättre att slumpa personer inom varje åldersgrupp')
    steg = [li('En enda slumpning kan ge få personer över 65', p('Gruppen är liten, så av en slump kan bara ett fåtal komma '
                                                                 'med. Då går det inte att säga något säkert om gruppen.')),
            li(STRAT, p('Med en lottning i varje åldersgrupp bestämmer man själv hur många som väljs. Alla grupper kommer med '
                        'och kan jämföras.'))]
    return enkel(steg, 'Med en slumpning inom varje åldersgrupp blir även gruppen 65+ så stor att den kan jämföras med de '
                       'andra.')


def u_5_222(g):
    har(g, 'Ur en lista över alla invånare väljs först ett slumpmässigt startnummer mellan 1 och 20.')
    steg = [li(SYST, p('Startnumret lottas, och sedan väljs var 20:e person på listan.'))]
    return val(g, steg)


def u_5_521(g):
    har(g, 'Man väljer var 20:e person i ett register efter en slumpvis startpunkt.')
    steg = [li(SYST, p('Startflaskan lottas bland de 50 första, och sedan tas var 50:e flaska.'))]
    return val(g, steg, 'Urvalet följer en fast regel efter en lottad start. Vad heter metoden?',
               t='På ett bryggeri tar en kontrollant ut var 50:e flaska från det löpande bandet. Den första flaskan väljs '
                 'slumpvis bland de 50 första. Vilken urvalsmetod är det?')


def u_5_520(g):
    har(g, 'En skola frågar 30 elever som står i matkön om skolmaten.')
    steg = [li(BEKV, p('Man frågar de elever som råkar stå i kön. Ingen lottning görs.')),
            li('Risken', p('Elever som sällan äter i matsalen kommer inte med, så urvalet kan bli skevt.'))]
    return val(g, steg, 'Lottas eleverna, eller frågar man dem som råkar finnas till hands?')


def u_5_223(g):
    har(g, 'En webbenkät där deltagare själva väljer att klicka in och svara')
    steg = [li(SJALV, p('Deltagarna bestämmer själva om de vill svara.')),
            li('Risken', p('De som svarar är ofta mer intresserade eller har starkare åsikter än andra.'))]
    return val(g, steg)


def u_5_524(g):
    har(g, 'En webbtidning låter läsarna rösta i en omröstning.')
    steg = [li(SJALV, p('Bara läsare som vill rösta deltar.')),
            li('Varför det ger osäkra resultat', p('Den som inte läser tidningen kan inte delta, och den som har starka åsikter '
                                                   'röstar oftare.'))]
    return val(g, steg, 'Vem bestämmer vilka som deltar i omröstningen?')


def u_5_564(g):
    har(g, 'En radiokanal ber lyssnarna ringa in')
    steg = [li(SJALV, p('Lyssnarna väljer själva om de ska ringa.')),
            li('De med starka åsikter ringer oftare', p('Fler samtal hjälper inte, eftersom det är samma slags personer som ringer.'))]
    return val(g, steg)


def u_5_99(g):
    har(g, 'En gymnasieskola har 900 elever')
    lika(g['rättSvar'], [30, 33, 27])
    steg = [li('Hur stor del av skolan ingår i urvalet?', mt(r'\frac{90}{900}=\frac1{10}')),
            li('Samma andel i varje årskurs', al(r'\text{åk 1: }\tfrac1{10}\cdot300=30', r'\text{åk 2: }\tfrac1{10}\cdot330=33',
                                                 r'\text{åk 3: }\tfrac1{10}\cdot270=27')),
            li('Kontrollera summan', mt(r'30+33+27=90'))]
    return enkel(steg, '30, 33 och 27 elever')


def u_5_571(g):
    har(g, 'En skola har 480 elever i åk 1, 420 i åk 2 och 300 i åk 3.')
    lika(g['rättSvar'], [32, 28, 20, 50])
    steg = [li('a) Hur stor del av skolan ingår i urvalet?', mt(r'\frac{80}{480+420+300}=\frac{80}{1\,200}=\frac1{15}')),
            li('a) Samma andel i varje årskurs', al(r'\text{åk 1: }480/15=32', r'\text{åk 2: }420/15=28',
                                                    r'\text{åk 3: }300/15=20')),
            li('b) Antal ja-svar i varje årskurs', al(r'32\cdot0{,}625=20', r'28\cdot0{,}50=14', r'20\cdot0{,}30=6')),
            li('b) Andel ja-svar i hela urvalet', mt(r'\frac{20+14+6}{80}=\frac{40}{80}=50\,\%'),
               p('Urvalet har samma fördelning som skolan, så andelen gäller för hela skolan.')),
            li('Varför man inte tar medelvärdet av procenttalen', p('Medelvärdet av 62,5 %, 50 % och 30 % är 47,5 %. Då får '
                                                                    'den lilla årskurs 3 lika stor vikt som den stora årskurs 1.'))]
    return enkel(steg, 'a) 32, 28 och 20 elever, b) 50 %', kgInstruktion=None, tolerans=[0, 0, 0, 1e-9])


def u_5_105(g):
    har(g, 'En skola har 420 elever på program A, 300 på program B och 180 på program C.')
    steg = [li('Exakt samma programfördelning: 10 % av varje program', mt(r'\frac{90}{900}=10\,\%'),
               al(r'\text{A: }0{,}10\cdot420=42', r'\text{B: }0{,}10\cdot300=30', r'\text{C: }0{,}10\cdot180=18')),
            li('Konflikten: C får bara 18 elever', mt(r'18\lt25'),
               p('Tar man 25 från C blir fördelningen inte längre proportionell. Kraven går inte att uppfylla samtidigt.')),
            li('Ett rimligt sätt att hantera konflikten', p('Välj minst 25 från varje program så att programmen kan jämföras. När '
                                                            'man sammanfattar för hela skolan väger man svaren efter hur stort '
                                                            'varje program är.'))]
    return enkel(steg, 'Nej. Det proportionella urvalet ger bara 18 elever från C. Välj fler från C och väg svaren efter '
                       'programmens storlek.')


# --- Snedvridna urval och felkällor -------------------------------------------------------------------------------

def u_5_09(g):
    har(g, 'Ett företag vill uttala sig om alla dagens kunder')
    steg = [li(SNED, p('Kunder som kommer senare på dagen kan inte bli valda.')),
            li('Morgonkunder kan skilja sig från andra', p('De kan till exempel vara äldre eller handla på väg till jobbet. Då '
                                                           'speglar urvalet inte alla dagens kunder.'))]
    return val(g, steg)


def u_5_104(g):
    har(g, 'En skola vill undersöka alla elevers resvanor men frågar bara elever som cyklar till skolan.')
    steg = [li(SNED, p('Elever som går, åker buss eller blir skjutsade.')),
            li('Urvalet är snedvridet', p('Det kan inte visa hur hela skolan tar sig till skolan.'))]
    return val(g, steg)


def u_5_107(g):
    har(g, 'frågar bara personer som besöker simhallen')
    steg = [li('Simhallsbesökare motionerar redan', p('De liknar inte invånarna i allmänhet just i det som mäts.')),
            li('Resultatet blir för högt', p('Undersökningen överskattar troligen hur mycket invånarna motionerar.'))]
    return val(g, steg)


def u_5_526(g):
    har(g, 'frågar bara besökare på ett gym')
    steg = [li('Biblioteksbesökare läser redan mycket', p('De liknar inte befolkningen i det som undersöks.')),
            li('Urvalet är inte representativt', p('Undersökningen visar troligen att invånarna läser mer än de gör.'))]
    a = alt(('Inget problem finns', 'Biblioteksbesökare läser troligen mer än andra. Det är ett problem.'),
            ('Biblioteksbesökare kan inte svara på enkäter', 'De kan svara på enkäter. Problemet är att de inte liknar alla.'),
            ('Stickprovet är för slumpmässigt', 'Urvalet är inte slumpmässigt alls. Bara biblioteksbesökare kan väljas.'),
            ('Urvalet är inte representativt för hela befolkningen', None))
    # Målgruppen ”invånarna” krävs av stickprov-standardavvikelse.test.js.
    return val(g, steg, 'Läser personer på ett bibliotek lika mycket som andra?', alternativ=a,
               t='En kommun vill veta hur mycket invånarna läser böcker, men frågar bara besökare på kommunens bibliotek. '
                 'Vilket problem finns?')


def u_5_565(g):
    har(g, 'För att undersöka medelinkomsten i en kommun frågar man 200 personer på kommunens golfklubb.')
    steg = [li('Golfklubbens medlemmar tjänar mer än genomsnittet', p('Det står i uppgiften.')),
            li('Resultatet blir för högt', p('Ett urval med för många höginkomsttagare ger en för hög medelinkomst. Att '
                                             'urvalet är stort ändrar inte det.'))]
    return val(g, steg)


def u_5_221(g):
    har(g, 'Man frågar bara personer på ett köpcentrum mitt på dagen.')
    steg = [li(SNED, p('Personer som arbetar eller går i skolan mitt på dagen.')),
            li('Det kallas urvalsfel', p('Felet beror på vilka som tillfrågas, inte på hur svaren räknas.'))]
    return val(g, steg)


def u_5_563(g):
    har(g, 'De frågar de 40 första eleverna i matkön en tisdag.')
    steg = [li(SNED, p('Elever som sällan äter i matsalen eller kommer sent till lunchen.')),
            li('Urvalet är inte slumpmässigt', p('De som står först i kön är ett bekvämlighetsurval.'))]
    return val(g, steg)


def u_5_220(g):
    har(g, 'Vilket urval är mest representativt för hela skolan?')
    steg = [li('Biblioteket och lappen ger skeva urval', p('Biblioteksbesökare läser mer än andra, och de som fyller i lappen '
                                                           'har själva valt att svara.')),
            li(SLUMP, p('Slumpade elever ur elevregistret kan komma från hela skolan.'))]
    a = alt(('De 50 första som kommer till biblioteket', 'Biblioteksbesökare är inte som skolans elever i allmänhet.'),
            ('50 frivilliga som fyller i en lapp i matsalen', 'Frivilliga svar ger självurval.'),
            ('50 slumpade elever från elevregistret', None))
    return val(g, steg, 'Vilket urval låter slumpen bestämma vilka som kommer med?', alternativ=a)


def u_5_66(g):
    har(g, 'En skola vill undersöka skolmaten. Vilket alternativ ger sannolikt ett mer representativt urval?')
    steg = [li('Instagram ger självurval', p('Alla följer inte skolans konto, och de som svarar är ofta de mest engagerade.')),
            li(SLUMP, p('Med lottning ur elevregistret kan alla elever komma med.'))]
    return val(g, steg)


def u_5_566(g):
    har(g, 'Vilket urval ger bäst förutsättningar för en representativ undersökning av gymnasieelevers sömnvanor')
    steg = [li('En klass, vänner och frivilliga ger skeva urval', p('De liknar inte kommunens alla gymnasieelever.')),
            li(SLUMP, p('Elever som lottas från alla skolor och program kan komma från hela populationen.'))]
    return val(g, steg)


def u_5_28(g):
    har(g, 'En undersökare frågar var tionde person som passerar huvudingången mellan 12 och 13.')
    steg = [li('Styrka: en fast regel väljer personerna', p('Undersökaren kan inte själv välja dem som verkar trevliga.')),
            li('Svaghet: bara en ingång och en timme', p('Besökare som kommer på kvällen eller genom en annan ingång kan inte '
                                                         'väljas. De kan tycka annorlunda.'))]
    return enkel(steg, 'Styrka: undersökaren väljer inte själv. Svaghet: bara en ingång och en timme ingår.')


def u_5_106(g):
    har(g, 'En förening skickar en enkät till alla sina 350 medlemmar, men bara 210 svarar.')
    steg = [li('Avsikten var en totalundersökning', p('Alla 350 medlemmar fick enkäten.')),
            li(BORT, mt(r'350-210=140'), p('Om de 140 tycker annorlunda än de som svarade blir resultatet snedvridet.'))]
    return val(g, steg)


def u_5_101(g):
    har(g, 'En enkät skickas till ett slumpmässigt urval av 600 personer.')
    steg = [li('Det lottade urvalet var bra, men bortfallet är ojämnt', p('80 % av de unga svarar men bara 35 % av de äldre.')),
            li('De äldre blir för få bland svaren', p('Om de äldre tycker annorlunda blir resultatet snedvridet.')),
            li('Förbättringar', p('Påminn dem som inte svarat, erbjud fler sätt att svara (telefon, papper) och jämför '
                                  'åldersfördelningen bland svaren med hela urvalet.'))]
    return enkel(steg, 'Nej. Det ojämna bortfallet gör att äldre blir underrepresenterade. Följ upp dem som inte svarat.')


def u_5_102(g):
    har(g, 'Avgör om urvalet är sannolikt representativt för hela populationen som undersöks.')
    lika(g['rättSvar'], ['ja', 'nej', 'ja'])
    a = [li(TOTAL, p('Alla anställda svarar, så det finns inget bortfall.'))]
    b = [li(SNED, p('Elever som inte äter i matsalen just den dagen. De kan tycka annorlunda om maten.'))]
    c = [li(SLUMP, p('Folkbokföringen omfattar alla invånare, så alla har samma chans att väljas.'))]
    return flerdel([('', a, 'Ja', 'Får alla anställda svara, och svarar alla?', ''),
                    ('', b, 'Nej', 'Vilka elever kan inte komma med?', ''),
                    ('', c, 'Ja', 'Vilka invånare finns i folkbokföringsregistret?', '')],
                   ledtrad='Fråga för varje fall om alla i populationen kan komma med och om någon grupp missas.')


def u_5_108(g):
    har(g, 'En skola har 1 200 elever och lottar fram 100 elevnummer ur hela elevregistret.')
    steg = [li(SLUMP, p('Lottningen tar bort systematiska fel, eftersom ingen grupp gynnas.')),
            li('Slumpen kan ändå ge små avvikelser', p('Av en slump kan ett program få några fler elever än sin andel. Det är '
                                                       'slumpvariation.'))]
    return val(g, steg)


def u_5_567(g):
    har(g, 'En undersökning gjordes med ett skevt urval.')
    steg = [li('Fler svar minskar den slumpmässiga osäkerheten', p('Slumpens inverkan jämnas ut när fler tillfrågas.')),
            li('Det systematiska felet finns kvar', p('Om man frågar fler på samma sneda sätt får man fler svar från samma slags '
                                                      'personer.'))]
    return val(g, steg)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
