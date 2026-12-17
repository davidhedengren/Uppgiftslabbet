r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `korrelation` (Korrelation och kausalitet, 85 uppgifter, 78 ändrade).

Brister:
- De flesta facit var en eller två punkter utan rubrik. Sju började med ”Steg 1:”, och tjugo hade samma tre mallrubriker
  (”Positiv korrelation: y ökar när x ökar …”, ”Korrelationskoefficienten r ligger mellan −1 och 1 …” och ”Korrelation
  visar inte orsak; en tredje variabel kan påverka båda”). Nu har varje steg en rubrik som säger vad man gör i just
  den uppgiften: läser riktningen, bedömer spridningen, söker en bakomliggande variabel, prövar omvänd riktning
  eller jämför grupperna i ett experiment.
- Kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.185 och 5.503 | glass och badolyckor i 5.81 | solkräm och grillkol, solglasögon och getingstick |
  | 5.505 | glass och drunkning | vinterjackor och förkylningar |
  | 5.186 och 5.506 | brandstationer och bränder i 5.08 | restauranger med fler anställda, skidorter med fler pistmaskiner |
  | 5.509 | skostorlek och läsförmåga i 5.80 | fönster och elräkning |

- Serierna 5.194–5.196, 5.494–5.502 och 5.503–5.517 hade gemensamma ledtrådar. Nu har alla egna. Ledtrådarna i
  5.503–5.517 handlade om bakomliggande variabler även när frågan gällde kontrollgrupp, omvänd kausalitet eller
  slumpning.
- 5.71, 5.75, 5.77 och 5.166 hade samma text (”Beskriv korrelationen i punktdiagrammet.”, validatorns EXACT_TEXT_DUPLICATE).
  Nu säger texten vad axlarna visar: bussväntan och restid, datorspel och träning, avstånd till skolan och glosförhör,
  arbetstimmar och lön. Figurerna är oförändrade.
- 5.199 hänvisade i rätt alternativ till ett diagram som inte finns. Nu står ”undersökningen”.
- 5.678–5.684 hade redan rubriker och genomtänkta facit och lämnas orörda.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-korrelation-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import lika, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'korrelation'

POS = r'Positiv korrelation: \(y\) tenderar att öka när \(x\) ökar'
NEG = r'Negativ korrelation: \(y\) tenderar att minska när \(x\) ökar'
RINT = r'Korrelationskoefficienten: \(-1\le r\le1\)'
STYRKA = r'Styrkan: ju närmare \(r\) ligger \(1\) eller \(-1\), desto starkare linjärt samband'
BAK = 'Bakomliggande variabel: en tredje variabel som påverkar båda'
OMV = 'Omvänd kausalitet: orsaken kan gå åt andra hållet'
KORR = 'Korrelation är samvariation, inte bevis för orsak'
SLUMP = 'Slumpad indelning gör grupperna lika från början'


def ratt(g):
    r = [a['txt'] for a in g['alternativ'] if a['ratt']]
    assert len(r) == 1, g['id']
    return r[0]


def alt(*rader):
    """(text, kommentar) för fel alternativ, (text, None) för det rätta."""
    ut = []
    for txt, kom in rader:
        ut.append({'txt': txt, 'ratt': True} if kom is None else {'txt': txt, 'ratt': False, 'kommentar': kom})
    assert sum(a['ratt'] for a in ut) == 1
    return ut


def ny_text(g, text):
    """Byter den gemensamma texten ”Beskriv korrelationen i punktdiagrammet.” mot ett eget sammanhang. Figuren står kvar."""
    gammal = '<p>Beskriv korrelationen i punktdiagrammet.</p>'
    assert g['t'].count(gammal) == 1, g['id']
    return g['t'].replace(gammal, '<p>' + text + ' Beskriv korrelationen.</p>')


def val(g, steg, ledtrad=None, **o):
    return enkel(steg, ratt(g) if 'alternativ' not in o else [a['txt'] for a in o['alternativ'] if a['ratt']][0],
                 ledtrad, **o)


# --- Läsa av riktning och styrka ----------------------------------------------------------------------------------

def u_5_07(g):
    har(g, 'Vilket av punktdiagrammen visar den starkaste positiva korrelationen?')
    steg = [li('Båda diagrammen stiger: korrelationen är positiv i båda', p('Frågan gäller alltså vilken som är starkast.')),
            li('A: alla punkter ligger på en stigande rät linje', p('Då är korrelationen perfekt positiv, \\(r=1\\).')),
            li('B: punkterna sprids runt trenden', p('Korrelationen är positiv men svagare än i A.'))]
    return val(g, steg)


def u_5_69(g):
    har(g, 'Två punktdiagram visar båda en fallande trend.')
    steg = [li('Båda trenderna faller: korrelationen är negativ i båda', p('Det som skiljer är styrkan.')),
            li('A: alla punkter på en fallande rät linje ger \\(r=-1\\)', p('Det är den starkaste negativa korrelation som finns.')),
            li('B: punkterna avviker från linjen', p('Korrelationen är negativ men inte perfekt, alltså svagare än i A.'))]
    return val(g, steg)


def u_5_198(g):
    har(g, 'Diagrammen visar två punktmoln.')
    steg = [li('Riktningen: båda punktmolnen faller', p('Båda har negativ korrelation.')),
            li('Styrkan: hur väl följer punkterna en rät linje?', p('I A ligger alla punkter exakt på en fallande linje, så '
                                                                     '\\(r=-1\\). I B sprids punkterna runt trenden.'))]
    return val(g, steg, 'Båda sambanden har samma riktning. Vilket punktmoln följer en rät linje bäst?')


def u_5_25(g):
    har(g, 'korrelationskoefficienten \\(r=-0{,}93\\)')
    steg = [li('Tecknet ger riktningen', p('Minustecknet betyder negativ korrelation: när den ena variabeln ökar tenderar '
                                           'den andra att minska.')),
            li(STYRKA, mt(r'-0{,}93\text{ ligger nära }-1'), p('Sambandet är alltså starkt.'))]
    return val(g, steg)


def u_5_500(g):
    har(g, 'Två variabler har r = −0,85.')
    steg = [li('Tecknet: minus betyder negativt samband', p('Den ena variabeln tenderar att minska när den andra ökar.')),
            li(STYRKA, p('0,85 ligger nära 1, så det linjära sambandet är starkt.'))]
    return val(g, steg, 'Titta på tecknet och på talet utan tecken för sig.')


def u_5_496(g):
    har(g, 'Vilken korrelationskoefficient visar det starkaste linjära sambandet?')
    steg = [li(STYRKA, p('Tecknet visar bara riktningen. Jämför därför talen utan tecken: 0,75, 0,91, 0,40 och 0,10.')),
            li('Störst belopp ger starkast samband', mt(r'|-0{,}91|=0{,}91\text{ är störst}'))]
    return val(g, steg, 'Strunta i minustecknet en stund. Vilket tal ligger närmast 1?')


def u_5_497(g):
    har(g, 'vara en korrelationskoefficient?')
    steg = [li(RINT, p('Alla värden från \\(-1\\) till \\(1\\) är möjliga, också \\(-1\\), \\(0\\) och \\(1\\).')),
            li('1,3 ligger utanför intervallet', mt(r'1{,}3\gt1'))]
    return val(g, steg, 'Vilket är det största och det minsta värde som \\(r\\) kan ha?')


def u_5_498(g):
    har(g, 'Vilket r-värde passar bäst?')
    steg = [li('Stigande linje: \\(r\\) är positiv', p('Det utesluter −0,95 och −0,30.')),
            li('Tätt längs linjen: \\(r\\) ligger nära 1', p('0,05 skulle betyda nästan inget linjärt samband. 0,95 passar.'))]
    return val(g, steg, 'Vilket tecken ska \\(r\\) ha när punkterna stiger? Ska talet ligga nära 0 eller nära 1?')


def u_5_499(g):
    har(g, 'Vad betyder r = 0 för två variabler?')
    steg = [li('\\(r\\) mäter bara linjära samband', p('\\(r=0\\) betyder att punkterna inte följer någon stigande eller '
                                                       'fallande rät linje.')),
            li('Andra samband kan ändå finnas', p('Punkterna kan till exempel bilda en U-form. Då finns ett samband, men inget '
                                                  'linjärt.'))]
    return val(g, steg, 'Vilken sorts samband mäter korrelationskoefficienten?')


def u_5_201(g):
    har(g, 'Alla punkter ligger exakt på en stigande rät linje.')
    steg = [li('”Exakt på en rät linje” ger det starkaste möjliga sambandet', p('Beloppet av \\(r\\) är 1.')),
            li('”Stigande” ger plustecken', mt(r'r=1'))]
    return val(g, steg)


def u_5_202(g):
    har(g, 'Alla punkter ligger exakt på en fallande rät linje.')
    steg = [li('”Exakt på en rät linje” ger det starkaste möjliga sambandet', p('Beloppet av \\(r\\) är 1.')),
            li('”Fallande” ger minustecken', mt(r'r=-1'))]
    return val(g, steg)


def u_5_71(g):
    har(g, 'Beskriv korrelationen i punktdiagrammet.')
    assert ratt(g) == 'Ingen tydlig korrelation'
    steg = [li('Följ punkterna från vänster till höger', p('Punkterna ligger lika högt och lika lågt över hela diagrammet.')),
            li('Ingen stigande eller fallande trend', p('Då finns ingen tydlig korrelation, varken positiv eller negativ.'))]
    return val(g, steg, t=None) | {'t': ny_text(g, 'Åtta elever har skrivit upp hur många minuter de väntade på bussen en morgon (\\(x\\)) och hur många minuter bussresan tog (\\(y\\)).')}


def u_5_77(g):
    har(g, 'Beskriv korrelationen i punktdiagrammet.')
    assert ratt(g) == 'Ingen tydlig korrelation'
    steg = [li('Pröva att lägga en linje genom punktmolnet', p('En stigande linje passar inte bättre än en fallande. '
                                                               'Punkterna är utspridda över hela diagrammet.')),
            li('Ingen riktning syns', p('Det finns ingen tydlig korrelation.'))]
    return val(g, steg, t=None) | {'t': ny_text(g, 'Sju elever har angett hur många kilometer de bor från skolan (\\(x\\)) och hur många poäng de fick på ett glosförhör (\\(y\\)).')}


def u_5_75(g):
    har(g, 'Beskriv korrelationen i punktdiagrammet.')
    assert ratt(g) == 'Negativ korrelation'
    steg = [li('Följ punkterna åt höger', p('Punkterna ligger lägre ju längre åt höger man kommer.')),
            li(NEG, p('Punkterna faller hela vägen och bildar ingen U-form.'))]
    return val(g, steg, t=None) | {'t': ny_text(g, 'Punktdiagrammet visar hur många timmar åtta elever spelade datorspel en vecka (\\(x\\)) och hur många timmar de tränade samma vecka (\\(y\\)).')}


def u_5_150(g):
    har(g, 'Punktdiagrammet visar två variabler.')
    steg = [li('Följ punktmolnet från vänster till höger', p('Punkterna ligger högre ju längre åt höger man kommer.')),
            li(POS, p('Korrelation beskriver hur alla punkter ligger, inte hur två enstaka punkter förhåller sig till '
                      'varandra.'))]
    return val(g, steg)


def u_5_166(g):
    har(g, 'Beskriv korrelationen i punktdiagrammet.')
    assert ratt(g) == 'Stark positiv korrelation'
    steg = [li('Riktningen: punkterna stiger', p('Korrelationen är positiv.')),
            li('Styrkan: punkterna ligger tätt kring en linje', p('Liten spridning betyder stark korrelation.'))]
    return val(g, steg, t=None) | {'t': ny_text(g, 'Sju elever har sommarjobb i olika butiker. Diagrammet visar hur många timmar de arbetade en dag (\\(x\\)) och hur många hundralappar de tjänade (\\(y\\)).')}


def u_5_73(g):
    har(g, 'Beskriv korrelationens riktning och ungefärliga styrka.')
    steg = [li('Riktningen: punkterna faller när \\(x\\) ökar', p('Korrelationen är negativ.')),
            li('Styrkan: punkterna ligger nära en fallande linje', p('Liten spridning betyder stark korrelation.'))]
    return val(g, steg)


def u_5_194(g):
    har(g, 'Punkterna ligger tätt kring en stigande rät linje.')
    steg = [li(POS, p('Linjen stiger, så \\(x\\) och \\(y\\) ökar tillsammans.')),
            li('Den täta samlingen säger något om styrkan, inte om typen', p('Huvudtypen är positiv korrelation.'))]
    return val(g, steg, 'Stiger eller faller linjen?')


def u_5_195(g):
    har(g, 'Punkterna ligger tätt kring en fallande rät linje.')
    steg = [li(NEG, p('Linjen faller, så \\(y\\) blir mindre när \\(x\\) ökar.')),
            li('Den täta samlingen säger något om styrkan, inte om typen', p('Huvudtypen är negativ korrelation.'))]
    return val(g, steg, 'Vad händer med \\(y\\) när du går åt höger längs en fallande linje?')


def u_5_196(g):
    har(g, 'Punkterna ligger mycket utspridda utan tydlig stigande eller fallande tendens.')
    steg = [li('Positiv och negativ korrelation kräver en riktning', p('Punkterna måste tendera att stiga eller falla.')),
            li('Här finns ingen riktning', p('Det finns ingen tydlig korrelation.'))]
    return val(g, steg, 'Vad krävs för att en korrelation ska kallas positiv eller negativ?')


def u_5_205(g):
    har(g, 'I ett punktdiagram ligger y-värdena ungefär på samma nivå')
    steg = [li('\\(y\\) ändras inte systematiskt när \\(x\\) ändras', p('Punkterna ligger i ett vågrätt band.')),
            li('Ingen stigande eller fallande trend', p('Det finns ingen tydlig linjär korrelation.'))]
    return val(g, steg)


def u_5_197(g):
    har(g, 'Ett punktmoln har en tydligt stigande trend')
    steg = [li('Riktningen: trenden stiger', p('Korrelationen är positiv.')),
            li('Spridningen påverkar styrkan', p('Korrelation kan finnas även när punkterna sprids runt trenden. Men sambandet är '
                                                 'inte perfekt linjärt, eftersom alla punkter inte ligger på en rät linje.'))]
    return val(g, steg)


def u_5_200(g):
    har(g, 'Vad händer med korrelationens riktning om man byter plats på variablerna')
    steg = [li('Positiv korrelation: variablerna ökar tillsammans', p('Om \\(y\\) ökar när \\(x\\) ökar, så ökar också \\(x\\) '
                                                                       'när \\(y\\) ökar.')),
            li('Att byta axlar ändrar inte det', p('Punkterna speglas i diagonalen, men de stiger fortfarande. Korrelationen är '
                                                   'fortfarande positiv.'))]
    return val(g, steg)


# --- Icke-linjära mönster och avvikande punkter -------------------------------------------------------------------

def u_5_76(g):
    har(g, 'Leo säger: ”Det finns inget samband eftersom punkterna inte följer en rät linje.”')
    steg = [li('Punkterna bildar en U-form', p('\\(y\\) är stort för små och för stora \\(x\\) men mindre däremellan. Det är '
                                              'ett tydligt mönster.')),
            li('Skilj på ”inget samband” och ”inget linjärt samband”', p('En rät linje beskriver U-formen dåligt, så den '
                                                                         'linjära korrelationen är svag. Men ett samband finns.'))]
    return val(g, steg)


def u_5_203(g):
    har(g, 'Ett punktmoln bildar ett tydligt U-format mönster')
    steg = [li('U-formen både faller och stiger', p('Ingen stigande eller fallande rät linje passar.')),
            li('Ett samband behöver inte vara linjärt', p('Mönstret är tydligt, men en rät linje beskriver det dåligt.'))]
    return val(g, steg)


def u_5_502(g):
    har(g, 'I ett punktdiagram bildar punkterna en tydlig U-form.')
    steg = [li('\\(r\\) nära 0: inget linjärt samband', p('Ingen stigande eller fallande rät linje passar punkterna.')),
            li('U-formen är ändå ett samband', p('Sambandet är tydligt, men det är inte linjärt.'))]
    return val(g, steg, 'Vilken sorts samband mäter \\(r\\)? Är en U-form ett samband?')


def u_5_70(g):
    har(g, 'Punktdiagrammet innehåller en punkt som tydligt avviker från de övriga.')
    steg = [li('De sex första punkterna stiger tydligt', p('Utan den avvikande punkten är korrelationen starkt positiv.')),
            li('Punkten nära \\((9,\\,1)\\) bryter mönstret', p('Med den punkten blir korrelationen svagare, och en anpassad '
                                                                'linje lutar mindre.')),
            li('Ta reda på varför punkten avviker', p('Den kan vara ett mätfel eller ett skrivfel, men också ett verkligt '
                                                      'specialfall. Först när man vet det kan man välja att behålla eller ta '
                                                      'bort den.'))]
    return enkel(steg, 'Den avvikande punkten gör sambandet svagare. Man bör undersöka varför den avviker innan man drar en '
                       'slutsats.')


def u_5_204(g):
    har(g, 'Ett punktdiagram visar en tydlig stigande trend, men en punkt ligger långt från resten.')
    steg = [li('Den stigande trenden finns kvar', p('En enda punkt tar inte bort mönstret hos de andra.')),
            li('Den avvikande punkten ska undersökas', p('Den gör korrelationen svagare. Den kan vara ett fel men också ett '
                                                         'riktigt värde, så den ska inte tas bort utan kontroll.'))]
    return val(g, steg)


def u_5_57(g):
    har(g, 'Formulera en försiktig slutsats som diagrammet stödjer')
    steg = [li('Det diagrammet visar: en positiv samvariation', p('Höga värden på mätning 1 förekommer oftast tillsammans med '
                                                                  'höga värden på mätning 2.')),
            li('Det diagrammet inte visar: orsaken', p('Att mätning 1 orsakar mätning 2 kan inte avgöras av ett punktdiagram. Det '
                                                       'kräver till exempel ett experiment.'))]
    return enkel(steg, 'Stöds: värdena samvarierar positivt. Stöds inte: att den ena mätvariabeln orsakar den andra.')


def u_5_74(g):
    har(g, 'Punktdiagrammet visar två grupper som har markerats med olika färg.')
    steg = [li('a) Varje grupp för sig: trenden faller', p('Inom grupp A och inom grupp B minskar \\(y\\) när \\(x\\) ökar.')),
            li('b) Alla punkter tillsammans: trenden ser stigande ut', p('Gruppen med stora \\(x\\) ligger också högre upp. '
                                                                         'Sammanslaget ser det ut som en positiv korrelation.')),
            li('c) Grupptillhörigheten är en bakomliggande variabel', p('Grupperna ligger på olika nivåer. Den som bortser från '
                                                                        'grupperna drar fel slutsats om riktningen.'))]
    return enkel(steg, 'a) negativ trend i båda grupperna, b) positiv korrelation, c) grupperna ligger på olika nivåer och '
                       'måste analyseras var för sig.')


# --- Korrelation och orsak ----------------------------------------------------------------------------------------

def u_5_26(g):
    har(g, 'En studie visar att personer med gymkort i genomsnitt tränar mer')
    steg = [li(KORR, p('Studien visar bara att gymkort och träning hänger ihop.')),
            li(OMV, p('Personer som redan vill träna mycket köper oftare gymkort. Då är det träningen som leder till kortet.'))]
    return enkel(steg, 'Nej')


def u_5_59(g):
    har(g, 'En kommun ser att områden med fler lekplatser också har fler barnfamiljer.')
    steg = [li('a) ' + KORR, p('Att två saker förekommer tillsammans räcker inte för att visa orsak.')),
            li('b) ' + OMV, p('Kommunen bygger kanske lekplatser där det redan bor många barnfamiljer. Det kan också vara '
                              'områdets storlek som påverkar båda.'))]
    return enkel(steg, 'a) Nej. b) Till exempel att lekplatser byggs där barnfamiljerna redan bor.',
                 'Byggs lekplatserna först, eller flyttar barnfamiljerna in först?')


def u_5_08(g):
    har(g, 'kommuner med fler brandstationer också har fler bränder')
    steg = [li(KORR, p('Brandstationer och bränder förekommer tillsammans, men det visar inte att stationerna orsakar bränderna.')),
            li('Bakomliggande variabel som påverkar båda: kommunens storlek', p('En stor kommun har fler invånare och byggnader. Där blir det fler bränder, och '
                                              'det behövs fler stationer för att hinna fram i tid.'))]
    return enkel(steg, 'Nej. Kommunens storlek påverkar både antalet brandstationer och antalet bränder.')


def u_5_191(g):
    har(g, 'Fler poliser och fler brott observeras i större städer.')
    steg = [li(BAK, p('Sök något som gör att det blir både fler poliser och fler brott.')),
            li('Befolkningsstorleken påverkar båda', p('Fler invånare ger fler tillfällen till brott, och staden anställer då fler '
                                                       'poliser.'))]
    return val(g, steg)


def u_5_87(g):
    har(g, 'Ju fler brandmän som skickas till en brand')
    steg = [li('Vad avgör hur många brandmän som skickas?', p('Till en stor brand skickas fler brandmän än till en liten.')),
            li('Bakomliggande variabel som påverkar båda: brandens storlek', p('En allvarlig brand orsakar stora skador och gör att fler brandmän skickas. '
                                             'Brandmännen gör inte skadorna större.'))]
    return val(g, steg)


def u_5_80(g):
    har(g, 'Bland barn finns ett starkt samband mellan skostorlek och läsförmåga.')
    steg = [li('Skostorleken påverkar knappast läsandet', p('Sambandet behöver en annan förklaring.')),
            li('Bakomliggande variabel som påverkar båda: barnets ålder', p('Äldre barn har större fötter och har läst längre i skolan.'))]
    return val(g, steg)


def u_5_509(g):
    har(g, 'Barn med större skostorlek är bättre på att läsa.')
    steg = [li('Fönstren drar knappast el själva', p('Sambandet behöver en annan förklaring.')),
            li('Bakomliggande variabel som påverkar båda: husets storlek', p('Ett stort hus har fler fönster och mer yta att värma upp och lysa. Därför blir '
                                           'elräkningen högre.'))]
    a = alt(('Fönstrens färg', 'Fönstrens färg påverkar varken antalet fönster eller elräkningen.'),
            ('Gatans namn', 'Gatans namn påverkar inte huset.'),
            ('Husets storlek', None),
            ('Antalet grannar', 'Grannarna påverkar inte hur många fönster huset har.'))
    return val(g, steg, 'Vilken egenskap hos huset påverkar både antalet fönster och hur mycket el som går åt?', alternativ=a,
               t='Villor med fler fönster har i genomsnitt högre elräkning. Vilken bakomliggande variabel är rimligast?')


def u_5_81(g):
    har(g, 'På sommaren ökar både glassförsäljning och antal badolyckor.')
    steg = [li('Glassen orsakar inte olyckorna, och olyckorna orsakar inte glassköpen', p('Sambandet behöver en annan förklaring.')),
            li('Bakomliggande variabel som påverkar båda: varmt väder', p('När det är varmt köper fler glass och fler badar. Fler badande ger fler olyckor.'))]
    return val(g, steg)


def u_5_185(g):
    har(g, 'Glassförsäljning och antal badolyckor ökar samtidigt på sommaren.')
    steg = [li('Solkräm gör inte att man grillar', p('Och grillning gör inte att man köper solkräm.')),
            li('Bakomliggande variabel som påverkar båda: soligt och varmt väder', p('Fint väder gör att fler är ute i solen och att fler grillar.'))]
    a = alt(('Antalet butiker', 'Antalet butiker är detsamma hela året och förklarar inte varför båda ökar vissa veckor.'),
            ('Priset på grillkol', 'Priset på grillkol påverkar inte hur mycket solkräm som säljs.'),
            ('Soligt och varmt väder', None))
    return val(g, steg, 'Vilka veckor vill folk både sola och grilla?', alternativ=a,
               t='En matbutik säljer mest solkräm under samma veckor som den säljer mest grillkol. Vilken bakomliggande '
                 'faktor är rimligast?')


def u_5_503(g):
    har(g, 'Glassförsäljning och antalet drunkningsolyckor är positivt korrelerade.')
    steg = [li('Solglasögon lockar inte getingar', p('Och getingstick får ingen att köpa solglasögon.')),
            li('Bakomliggande variabel som påverkar båda: varmt sommarväder', p('När det är varmt och soligt köper fler solglasögon, och då är också getingarna '
                                              'som flest.'))]
    a = alt(('Sambandet måste vara slumpmässigt', 'Sambandet återkommer varje sommar och kan förklaras av vädret.'),
            ('Varmt sommarväder påverkar båda', None),
            ('Solglasögon lockar till sig getingar', 'Det finns inget som tyder på det. Båda ökar när det är varmt.'),
            ('Getingstick ökar försäljningen av solglasögon', 'Getingstick får ingen att köpa solglasögon. Båda ökar när det '
                                                              'är varmt.'))
    return val(g, steg, 'Under vilken årstid är både solglasögon och getingar vanliga?', alternativ=a,
               t='Antalet sålda solglasögon och antalet getingstick är positivt korrelerade. Vilken förklaring är rimligast?')


def u_5_505(g):
    har(g, 'Vad kallas en sådan variabel, som påverkar två andra variabler så att de verkar hänga ihop?')
    steg = [li('Årstiden påverkar både jackköpen och förkylningarna', p('Jackorna och förkylningarna hänger ihop utan att den '
                                                                       'ena orsakar den andra.')),
            li('En sådan variabel kallas bakomliggande variabel', p('Den skapar en korrelation utan att det finns ett direkt '
                                                                     'orsakssamband.'))]
    a = alt(('En oberoende variabel', 'En oberoende variabel är den man själv väljer i en undersökning. Här söks en variabel '
                                      'som påverkar båda.'),
            ('En beroende variabel', 'En beroende variabel påverkas av något annat, men här söks en variabel som påverkar båda.'),
            ('En konstant', 'Årstiden varierar, så det är ingen konstant.'),
            ('En bakomliggande variabel', None))
    return val(g, steg, 'Variabeln ligger bakom båda de andra. Vad kan den kallas?', alternativ=a,
               t='På vintern säljs många vinterjackor, och då är också förkylningar vanliga. Jackorna orsakar inte '
                 'förkylningarna. Det är den kalla årstiden som påverkar båda. Vad kallas en sådan variabel, som påverkar '
                 'två andra variabler så att de verkar hänga ihop?')


def u_5_84(g):
    har(g, 'På dagar då många använder paraply är gatorna oftare blöta.')
    steg = [li('Paraplyerna gör inte gatorna blöta', p('Sambandet behöver en annan förklaring.')),
            li('Bakomliggande variabel som påverkar båda: regn', p('Regn gör att fler använder paraply, och regn gör gatorna blöta.'))]
    return val(g, steg)


def u_5_186(g):
    har(g, 'Områden med fler brandbilar har ofta fler bränder.')
    steg = [li('Personalen orsakar knappast klagomålen', p('Sambandet behöver en annan förklaring.')),
            li('Bakomliggande variabel som påverkar båda: antalet gäster', p('En restaurang med många gäster behöver fler anställda. Med fler gäster blir det '
                                           'också fler som klagar.'))]
    a = alt(('Antalet gäster', None),
            ('Färgen på personalens förkläden', 'Förklädenas färg påverkar varken antalet anställda eller klagomålen.'),
            ('Veckodag', 'Veckodagen förklarar inte varför vissa restauranger har fler anställda än andra.'))
    return val(g, steg, 'Vad gör att en restaurang behöver många anställda?', alternativ=a,
               t='Restauranger med fler anställda får ofta fler klagomål per år. Vilken bakomliggande faktor är rimlig?')


def u_5_506(g):
    har(g, 'Städer med fler brandmän har fler bränder.')
    steg = [li('Pistmaskinerna orsakar inte olyckorna', p('De gör backarna jämnare, inte farligare.')),
            li('Bakomliggande variabel som påverkar båda: skidortens storlek', p('En stor skidort har fler backar att preparera och fler besökare. Fler åkare ger '
                                               'fler olyckor.'))]
    a = alt(('Skidortens storlek', None),
            ('Antalet pistmaskiner per backe', 'Det förklarar inte varför det blir fler olyckor.'),
            ('Säsongen', 'Säsongen är densamma för alla skidorter, så den förklarar inte skillnaden mellan dem.'),
            ('Förarnas ålder', 'Pistmaskinförarnas ålder påverkar inte hur många som skadar sig i backarna.'))
    return val(g, steg, 'Vad har en skidort med många pistmaskiner också mycket av?', alternativ=a,
               t='Skidorter med fler pistmaskiner har fler skidolyckor per säsong. Vilken bakomliggande variabel är '
                 'rimligast?')


def u_5_513(g):
    har(g, 'Länder med fler mobiltelefoner per invånare har högre medellivslängd.')
    steg = [li('Mobilerna förlänger knappast livet', p('Och ett långt liv gör inte att man köper fler mobiler.')),
            li('Bakomliggande variabel som påverkar båda: landets ekonomi', p('Rikare länder har både bättre sjukvård och råd med fler mobiler.'))]
    return val(g, steg, 'Vad har ett land med många mobiler per invånare ofta också råd med?')


def u_5_79(g):
    har(g, 'Saga läser att länder med fler internetanvändare har längre medellivslängd')
    steg = [li('Problemet: samvariation tas för orsak', p('Det finns inget i uppgifterna som visar att internet förlänger '
                                                         'livet.')),
            li('Bakomliggande variabel som påverkar båda: landets ekonomiska utveckling', p('Rikare länder har bättre sjukvård, renare vatten och bättre mat, vilket '
                                                          'ger längre liv. De har också råd att bygga ut bredband.'))]
    return enkel(steg, 'Slutsatsen tar ett samband för en orsak. Rimligare är att landets ekonomi påverkar både '
                       'internetanvändningen och medellivslängden.')


def u_5_188(g):
    har(g, 'Länder med högre BNP har ofta längre medellivslängd.')
    steg = [li('Det finns ett samband', p('Länder med hög BNP har oftare lång medellivslängd.')),
            li('Men BNP är inte den enda förklaringen', p('Sjukvård, utbildning och rent vatten påverkar också livslängden.'))]
    return val(g, steg)


def u_5_517(g):
    har(g, 'Antalet storkar och antalet födda barn var positivt korrelerade')
    steg = [li('Storkarna kommer inte med barnen', p('Och barnen lockar inte heller storkar.')),
            li('Variabler kan samvariera utan orsakssamband', p('Båda kan till exempel bero på hur stora områden med '
                                                                'landsbygd regionen har.'))]
    return val(g, steg, 'Kan storkar och barn verkligen påverka varandra?')


def u_5_83(g):
    har(g, 'personer som äger fler böcker i genomsnitt har högre skolresultat')
    steg = [li(KORR, p('Undersökningen visar bara att bokägande och resultat hänger ihop.')),
            li('Bakomliggande variabel som påverkar båda, till exempel föräldrarnas utbildning', p('Föräldrar med lång utbildning har ofta många böcker hemma och '
                                                                 'kan hjälpa sina barn med skolarbetet.'))]
    return enkel(steg, 'Nej. Till exempel föräldrarnas utbildning kan påverka både bokägandet och resultaten.')


def u_5_508(g):
    har(g, 'Elever som äter frukost har i genomsnitt högre betyg.')
    steg = [li(KORR, p('Det finns ett samband, men det är inte visat att frukosten ger betygen.')),
            li('Andra förklaringar är möjliga', p('Sömnvanor eller hemförhållanden kan påverka både frukostvanor och betyg.'))]
    return val(g, steg, 'Visar ett samband i genomsnitt vad som orsakar vad?')


def u_5_187(g):
    har(g, 'En studie visar att elever som sover mer i genomsnitt har högre provresultat.')
    steg = [li('Det studien visar: sömn och resultat samvarierar', p('Elever som sover mer har oftare högre resultat.')),
            li('Det studien inte visar: orsaken', p('Andra faktorer kan påverka båda, och orsaken kan gå åt andra hållet.'))]
    return val(g, steg)


def u_5_199(g):
    har(g, 'elever som studerar fler timmar per vecka också att ha högre provresultat')
    gammal = ratt(g)
    ny = gammal.replace('diagrammet ensamt', 'undersökningen ensam')
    assert ny != gammal
    a = [dict(x, txt=ny) if x['ratt'] else x for x in g['alternativ']]
    steg = [li(POS, p('Fler studietimmar hänger ihop med högre resultat.')),
            li(KORR, p('Undersökningen visar inte att det är studietiden som orsakar hela skillnaden.'))]
    return val(g, steg, alternativ=a)


def u_5_190(g):
    har(g, 'En korrelation mellan skärmtid och sömn visar i sig')
    steg = [li(KORR, p('Skärmtid och sömn hänger ihop, men det visar inte vad som orsakar vad.')),
            li('Andra förklaringar finns', p('Den som har svårt att somna kan använda mobilen mer, och stress kan påverka båda.'))]
    return val(g, steg)


def u_5_192(g):
    har(g, 'Vilket påstående om samband och orsak är korrekt?')
    steg = [li('Korrelation och orsak är inte samma sak', p('Korrelation är samvariation. Orsak betyder att en förändring '
                                                            'leder till en annan.')),
            li('Ett kontrollerat experiment kan visa orsak', p('Där hålls allt utom det man undersöker lika i grupperna.'))]
    return val(g, steg)


def u_5_512(g):
    har(g, 'Vilket påstående om korrelation och orsak är sant?')
    steg = [li(KORR, p('Även \\(r=0{,}9\\) visar bara att variablerna hänger ihop starkt.')),
            li('Orsak kan ibland undersökas', p('Ett välplanerat experiment kan visa orsakssamband.'))]
    return val(g, steg, 'Gå igenom påståendena ett i taget. Vilket är det enda som stämmer helt?')


def u_5_504(g):
    har(g, 'Vad betyder kausalitet?')
    steg = [li('Kausalitet betyder orsakssamband', p('En förändring i den ena variabeln leder till en förändring i den andra.')),
            li('Skillnaden mot korrelation', p('Att två variabler samvarierar kallas korrelation.'))]
    return val(g, steg, 'Ordet kommer från latinets causa, som betyder orsak.')


def u_5_78(g):
    har(g, 'Beskriv korrelationen mellan variablerna, utan att uttala dig om orsakssamband.')
    lika(g['rättSvar'], ['positiv korrelation', 'ingen eller mycket svag korrelation', 'negativ korrelation'])
    a = [li(POS, p('Fler lästimmar hänger ihop med högre provresultat.'))]
    b = [li('”Samvarierar knappt alls”: ingen tydlig riktning', p('Ålder och bränsleförbrukning har ingen eller mycket svag '
                                                                  'korrelation.'))]
    c = [li(NEG, p('Ju högre upp lägenheten ligger, desto lägre är hyran per kvadratmeter.'))]
    return flerdel([('', a, 'positiv korrelation', 'Ökar provresultatet eller minskar det när lästiden ökar?', ''),
                    ('', b, 'ingen eller mycket svag korrelation', 'Vad betyder det att två saker knappt samvarierar alls?', ''),
                    ('', c, 'negativ korrelation', 'Vad händer med hyran när våningen blir högre?', '')],
                   ledtrad='Avgör i varje fall om den andra variabeln ökar, minskar eller inte ändras när den första ökar.')


def u_5_173(g):
    har(g, 'Beskriv vilken typ av korrelation som är rimlig i situationerna.')
    lika(g['rättSvar'], ['negativ korrelation', 'positiv korrelation'])
    a = [li(NEG, p('När det blir varmare ute behövs mindre fjärrvärme.'))]
    b = [li(POS, p('Vid fast timlön ger fler arbetade timmar högre inkomst.'))]
    return flerdel([('', a, 'negativ korrelation', 'Behövs mer eller mindre värme när det blir varmare ute?', ''),
                    ('', b, 'positiv korrelation', 'Vad händer med inkomsten när man arbetar fler timmar?', '')])


def u_5_494(g):
    har(g, 'Ju fler timmar elever tränar, desto högre tenderar deras kondition att vara.')
    steg = [li(POS, p('Konditionen tenderar att bli bättre när träningstiden ökar.'))]
    return val(g, steg, 'Ökar eller minskar konditionen när träningstiden ökar?')


def u_5_495(g):
    har(g, 'Ju högre bilens hastighet är, desto kortare tid tar en viss sträcka.')
    steg = [li(NEG, p('Tiden minskar när hastigheten ökar.'))]
    return val(g, steg, 'Ökar eller minskar tiden när bilen kör fortare?')


def u_5_501(g):
    har(g, 'Vilket par variabler har troligen en negativ korrelation?')
    steg = [li('De tre första paren ökar tillsammans', p('Mer glass säljs när det är varmt, längre personer har större fötter '
                                                         'och mer studietid ger ofta bättre resultat.')),
            li(NEG, p('När det blir varmare ute går det åt mindre el till uppvärmning.'))]
    return val(g, steg, 'Leta efter det par där den ena minskar när den andra ökar.')


# --- Omvänd kausalitet ----------------------------------------------------------------------------------------------

def u_5_184(g):
    har(g, 'Personer som äger löparskor springer i genomsnitt mer.')
    steg = [li('Den riktning man först tänker på: skorna gör att man springer', p('Omvänd kausalitet är det motsatta.')),
            li(OMV, p('Personer som redan springer mycket köper löparskor. Då leder löpningen till skorna.'))]
    return val(g, steg)


def u_5_514(g):
    har(g, 'Vad kallas det när orsaken egentligen går åt motsatt håll')
    steg = [li(OMV, p('Det man trodde var verkan är i själva verket orsaken.')),
            li('Ett exempel', p('Sjuka personer tar mer medicin. Medicinen orsakar inte sjukdomen, utan sjukdomen gör att man tar '
                                'medicinen.'))]
    return val(g, steg, 'Orsaken är vänd åt fel håll. Vilket av begreppen beskriver det?')


def u_5_515(g):
    har(g, 'Personer som tränar mycket har färre sjukdagar.')
    steg = [li('Den vanliga tolkningen: träning ger färre sjukdagar', p('Omvänd kausalitet är tvärtom.')),
            li(OMV, p('Den som är frisk orkar träna mer. Då är det hälsan som påverkar träningen.'))]
    return val(g, steg, 'Vänd på pilen: kan antalet sjukdagar påverka hur mycket man tränar?')


def u_5_193(g):
    har(g, 'En app används mer av personer som redan tränar mycket.')
    steg = [li('Grupperna skiljer sig redan innan appen används', p('De som väljer appen tränade mycket redan från början.')),
            li('Därför är sambandet svårt att tolka', p('Appanvändarna tränar mer, men det behöver inte bero på appen.'))]
    return val(g, steg)


def u_5_88(g):
    har(g, 'personer som dricker mycket kaffe också rapporterar mer stress')
    steg = [li('Riktning 1: kaffe → stress', p('Mycket koffein kan göra vissa personer rastlösa och stressade.')),
            li('Riktning 2: stress → kaffe', p('Den som är stressad och sover dåligt kan dricka mer kaffe för att orka.')),
            li('Dessutom: en bakomliggande variabel', p('Hög arbetsbelastning kan ge både mer kaffe och mer stress.'))]
    return enkel(steg, 'Kaffe kan ge stress, men stress kan också göra att man dricker mer kaffe.')


def u_5_85(g):
    har(g, 'elever som sover minst åtta timmar i genomsnitt har högre provresultat')
    steg = [li(BAK, p('Elever med regelbundna studievanor kan både lägga sig i tid och prestera bättre.')),
            li('En annan bakomliggande variabel: hälsa och stress', p('Den som är stressad eller sjuk sover sämre och skriver ofta '
                                                                     'också sämre prov.'))]
    return enkel(steg, 'Till exempel regelbundna studievanor eller stress, som kan påverka både sömnen och resultaten.')


def u_5_72(g):
    har(g, 'En person drar slutsatsen att varje extra träningstimme orsakar exakt samma höjning')
    steg = [li('Problem 1: ”orsakar”', p('Korrelation visar inte orsak. Motivation eller hjälp hemifrån kan påverka både '
                                        'träningstid och resultat.')),
            li('Problem 2: ”exakt samma höjning”', p('Stark korrelation betyder att punkterna ligger nära en linje, inte att varje '
                                                    'timme ger lika mycket. Punkterna sprids runt linjen, och effekten kan '
                                                    'avta efter många timmar.'))]
    return enkel(steg, 'Korrelationen visar inte orsak, och den visar inte att varje timme ger lika stor höjning.')


def u_5_24(g):
    har(g, 'Fyra skolor jämförs.')
    steg = [li('Tabellen visar skolornas medelvärden', p('Skolor med längre genomsnittlig studietid har högre genomsnittligt '
                                                         'resultat.')),
            li('Medelvärden säger inget om enskilda elever', p('Inom en skola kan de som studerar mest ha samma eller lägre '
                                                               'resultat än andra. Ett samband mellan grupper behöver inte gälla '
                                                               'för individerna.')),
            li('Den information som behövs', p('Studietid och provresultat för varje elev inom skolorna.'))]
    return enkel(steg, 'Slutsatsen håller inte. Det behövs data för enskilda elever inom varje skola.')


# --- Experiment och undersökningar --------------------------------------------------------------------------------

def u_5_58(g):
    har(g, 'Du vill undersöka om en ny typ av växtnäring gör plantor högre.')
    steg = [li(SLUMP, p('Ta många likadana plantor och lotta dem till två grupper.')),
            li('En försöksgrupp och en kontrollgrupp', p('Den ena gruppen får den nya näringen, den andra vanlig näring.')),
            li('Allt annat hålls lika', p('Ljus, vatten, jord och mätdag ska vara desamma för båda grupperna. Då kan en '
                                          'skillnad i höjd tillskrivas näringen.'))]
    return enkel(steg, 'Lotta liknande plantor till en grupp med ny näring och en kontrollgrupp, och håll allt annat lika.')


def u_5_189(g):
    har(g, 'Vilket upplägg ger bäst möjlighet att studera orsak av ett nytt gödningsmedel?')
    steg = [li('Två olika trädgårdar skiljer sig på mycket', p('Jord, sol och vatten kan förklara en skillnad lika bra som '
                                                               'gödningsmedlet.')),
            li(SLUMP, p('Med lottade, liknande plantor är det i stort sett bara gödningsmedlet som skiljer grupperna.'))]
    return val(g, steg)


def u_5_507(g):
    har(g, 'Vilken typ av undersökning ger starkast stöd för ett orsakssamband?')
    steg = [li('Statistik, enkäter och höga \\(r\\)-värden visar samvariation', p('De kan inte skilja orsak från bakomliggande '
                                                                                   'variabler.')),
            li(SLUMP, p('I ett kontrollerat experiment är grupperna i genomsnitt lika i allt utom behandlingen.'))]
    return val(g, steg, 'Vilket upplägg gör grupperna lika i allt utom det man vill undersöka?')


def u_5_516(g):
    har(g, 'Hur kan man i ett experiment minska risken att en bakomliggande variabel påverkar resultatet?')
    steg = [li('Om deltagarna väljer grupp själva blir grupperna olika', p('De kan skilja sig i motivation, hälsa och vanor.')),
            li(SLUMP, p('Med lottning hamnar bakomliggande variabler lika ofta i båda grupperna.'))]
    return val(g, steg, 'Hur kan man göra grupperna så lika som möjligt redan innan experimentet börjar?')


def u_5_511(g):
    har(g, 'I ett experiment får en grupp ett nytt läkemedel och en annan grupp sockerpiller.')
    steg = [li('Gruppen med sockerpiller är jämförelsegruppen', p('Den visar hur det går utan läkemedlet.')),
            li('Den kallas kontrollgrupp', p('Skillnaden mellan grupperna visar läkemedlets effekt.'))]
    return val(g, steg, 'Gruppen får ingen verklig behandling. Vad används den till?')


def u_5_510(g):
    har(g, 'En studie visar att personer som dricker mycket kaffe lever längre.')
    steg = [li('Kaffedrickarna kan skilja sig på andra sätt', p('De kan ha högre inkomst, bättre hälsa eller andra vanor.')),
            li('Det ska undersökas', p('Om andra skillnader förklarar resultatet är kaffet kanske inte orsaken.'))]
    return val(g, steg, 'Kan kaffedrickarna skilja sig från andra på fler sätt än kaffet?')


def u_5_86(g):
    har(g, 'En app för läxhjälp rapporterar att elever som använder appen')
    steg = [li('Skillnaden visar ett samband, inte en effekt', p('Eleverna valde själva hur mycket de använde appen.')),
            li('Flitiga användare kan skilja sig från början', p('De kan vara mer motiverade, få mer hjälp hemma eller ha andra '
                                                                 'studievanor. Det kan förklara en del av de åtta poängen.')),
            li(SLUMP, p('Lotta jämförbara elever till en grupp som använder appen och en kontrollgrupp. Mät båda grupperna på '
                        'samma sätt före och efter.'))]
    return enkel(steg, 'Slutsatsen är för stark. En bättre undersökning lottar eleverna till app och kontrollgrupp.')


def u_5_82(g):
    har(g, 'Efter att fartkameror satts upp vid tio olycksdrabbade korsningar')
    steg = [li('Skäl 1: olyckstalen varierar från år till år', p('Korsningarna valdes efter ett ovanligt dåligt år. Året efter '
                                                                 'blir det ofta färre olyckor även utan åtgärd.')),
            li('Skäl 2: andra förändringar samtidigt', p('Ny skyltning, vägarbeten eller ett milt vinterväder kan också minska '
                                                         'olyckorna.')),
            li('En jämförelse som stärker underlaget', p('Följ liknande korsningar utan kameror under samma år, och helst flera år '
                                                         'före och efter.'))]
    return enkel(steg, 'Olyckorna varierar naturligt och andra förändringar kan ha skett. Jämför med liknande korsningar utan '
                       'kameror.')


def u_8_17(g):
    har(g, 'En enkät visar att elever som cyklar till skolan i genomsnitt sover längre.')
    steg = [li('Enkäten visar ett samband i genomsnitt', p('Cyklister sover i genomsnitt längre.')),
            li('Orsaken är inte visad', p('Den som bor nära skolan kan både cykla och sova längre på morgonen.'))]
    return val(g, steg, 'Visar en enkät vad som orsakar vad, eller bara vad som hänger ihop?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
