r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `signifikans` (Signifikans och felkällor, 85 uppgifter, 79 ändrade).

Brister:
- De flesta facit var en eller två meningar utan rubrik, och sex började med ”Steg 1:”. Nu har varje steg en rubrik:
  vilken felkälla det är, åt vilket håll resultatet blir fel, vad signifikansen säger och inte säger, eller hur
  osäkerhetsintervallet räknas.
- Kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.117, 5.175 | 5.531 (en våg som visar för mycket) | en löparklocka som mäter 3 % för kort, ett slitet måttband |
  | 5.530 | 5.176 (ledande fråga om skolmaten) | gymmets öppettider |
  | 5.111 | matsalen i 5.176 | stadsbibliotekets söndagsöppet |
  | 5.174 | skolmaten igen | en lokaltidnings webbenkät om ett bostadsområde |
  | 5.182, 5.63 | kollektivtrafiken i 5.535 | ett nytt badhus, stadsbiblioteket |
  | 5.112 | nätomröstningen i 5.115 | besöksräkning på en julmarknad |
  | 5.180, 5.533 | bortfallet i 5.64 utan sammanhang | idrottsförening, kundundersökning per telefon |
  | 5.61, 5.206 | 20 mot 2 000 deltagare i 5.11 | sömnmedel, bageriets två provveckor |
  | 5.207, 5.212, 5.548 | 5.27 (signifikant är inte stort) | webbshop, tandkräm, frukost och provresultat |
  | 5.282 | 5.553 (halverad felmarginal, 4 gånger) | 400 personer, hur många för ±2,5 (1 600) |
  | 5.550 | 5.549 (34 % ± 2,5) | 62 % ± 4, högsta värdet 66 % |

- Serierna 5.530–5.542, 5.543–5.548 och 5.549–5.555 hade var sin gemensam ledtråd (”Fundera på om felet drar
  resultatet åt ett bestämt håll …”, ”Felmarginalen anger …”, ”Osäkerhetsintervallet är …”). Nu har alla egna.
- 5.211: kommentaren till ”Falskt” beskrev signifikans som ”hur troligt det är att skillnaden bara beror på
  slumpen”, en vanlig feltolkning. Nu: om skillnaden är svår att förklara med enbart slumpvariation.
- Svar i procent och procentenheter har svarEnhet (5.549–5.552, 5.554), och 5.282 har fått toleransfält.
- Låsta värden behålls: 5.90 (nollhypotesen, p-värdet), 5.97 (Falskt, Sant), 5.554 (1,5, ledtråd om roten),
  5.182 och 5.535 (invånarna), 5.531 och 5.539 (flervalskort).
- 5.672–5.677 hade redan rubriker och genomtänkta facit och lämnas orörda.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-signifikans-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'signifikans'

SYS = 'Systematiskt fel: felet går åt samma håll varje gång'
SLUMPF = 'Slumpmässigt fel: felet varierar åt båda hållen'
LED = 'Ledande fråga: formuleringen visar vilket svar som väntas'
BORT = 'Bortfall: utvalda som inte svarar'
SJALV = 'Självurval: deltagarna väljer själva att svara'
URVF = 'Urvalsfel: urvalet liknar inte populationen'
SIGN = 'Statistiskt signifikant: skillnaden är svår att förklara med enbart slumpen'
STOR = 'Signifikant betyder inte stor'
STORT_N = 'Större stickprov: mindre slumpvariation'
FM = 'Osäkerhetsintervall: resultatet ± felmarginalen'
ROT = r'Felmarginalen är ungefär proportionell mot \(\frac{1}{\sqrt n}\)'


def ratt(g):
    r = [a['txt'] for a in g['alternativ'] if a['ratt']]
    assert len(r) == 1, g['id']
    return r[0]


def alt(*rader):
    ut = [{'txt': t, 'ratt': True} if k is None else {'txt': t, 'ratt': False, 'kommentar': k} for t, k in rader]
    assert sum(a['ratt'] for a in ut) == 1
    return ut


def kommentar(g, txt, ny):
    """Byt kommentaren till ett felaktigt alternativ och behåll resten."""
    ut = [dict(a) for a in g['alternativ']]
    hit = [a for a in ut if a['txt'] == txt and not a['ratt']]
    assert len(hit) == 1, (g['id'], txt)
    hit[0]['kommentar'] = ny
    return ut


def val(g, steg, ledtrad=None, **o):
    svar = ratt(dict(g, **{k: v for k, v in o.items() if k == 'alternativ'}))
    return enkel(steg, svar, ledtrad, **o)


# --- Felkällor i undersökningar -----------------------------------------------------------------------------------

def u_5_10(g):
    har(g, 'skickas bara ut via en app som mest används av hälsomedvetna personer')
    a = [li('Bara appens användare kan svara', p('Appen används mest av hälsomedvetna personer, så de blir för många i '
                                                 'urvalet.')),
         li('Kostvanorna ser bättre ut än de är', p('Resultatet gäller inte befolkningen i stort.'))]
    b = [li('Svaret ges muntligt till en sjuksköterska', p('Svaret är inte anonymt, och många vill inte framstå som '
                                                          'storrökare inför vårdpersonal.')),
         li('Social önskvärdhet: man svarar det som anses bra', p('Andelen rökare och antalet cigaretter blir troligen '
                                                                  'för lågt.'))]
    c = [li('Termometern visar 1 grad för mycket varje gång', p('Alla mätvärden förskjuts lika mycket åt samma håll.')),
         li('Systematiskt mätfel (kalibreringsfel)', p('Felet försvinner inte om man mäter fler gånger. Det försvinner '
                                                       'först när termometern kalibreras eller man drar bort 1 grad.'))]
    return dict(s=delad([facit(a, 'Urvalsfel: urvalet är inte representativt.'),
                         facit(b, 'Social önskvärdhet.'),
                         facit(c, 'Systematiskt mätfel.')]))


def u_5_30(g):
    har(g, 'Tycker du inte också att kommunen bör satsa mer pengar på parker?')
    a = [li(LED, p('Frågan säger redan vad frågeställaren tycker.'))]
    b = [li('”Tycker du inte också …” antyder att svaret ska vara ja', p('Den som svarar nej går emot frågeställaren. Fler '
                                                                         'svarar därför ja än vad de egentligen tycker.'))]
    c = [li('En neutral fråga värderar inget svar', p('Ta bort ”inte också” och ge lika många alternativ åt båda '
                                                      'hållen.'))]
    return dict(s=delad([facit(a, 'En ledande fråga.'),
                         facit(b, 'Andelen som svarar ja blir för hög.'),
                         facit(c, '”Anser du att kommunen bör satsa mer, lika mycket eller mindre pengar på parker än i '
                                  'dag?”')]))


def u_5_60(g):
    har(g, 'Ett nytt läkemedel testas mot ett gammalt.')
    a = [li('Andel = antal som blev bättre / antal i gruppen',
            al(r'\text{Nytt: }\frac{45}{60}=0{,}75=75\,\%', r'\text{Gammalt: }\frac{52}{80}=0{,}65=65\,\%'))]
    b = [li('Jämför andelarna, inte antalen', p('52 är fler än 45, men grupperna är olika stora. 75 % är mer än '
                                                '65 %.'))]
    c = [li('Skillnaden kan bero på slumpen', p('Med 60 och 80 patienter kan andelarna variera en hel del från en studie '
                                                'till en annan, även om läkemedlen är lika bra.')),
         li('Det behövs mer än en jämförelse av andelar', p('Man behöver veta om skillnaden på 10 procentenheter är '
                                                            'statistiskt signifikant och att patienterna lottades till '
                                                            'grupperna, så att grupperna liknar varandra.'))]
    return dict(s=delad([facit(a, 'Nytt läkemedel 75 %, gammalt läkemedel 65 %.'),
                         facit(b, 'Gruppen med det nya läkemedlet.'),
                         facit(c, 'Nej, inte säkert. Skillnaden kan bero på slumpen eller på att grupperna skiljer '
                                  'sig åt.')]))


def u_5_62(g):
    har(g, 'Deltagare får uppskatta hur många timmar de tränade varje vecka under förra året.')
    steg = [li('Deltagarna ska minnas ett helt år bakåt', p('Få personer minns exakt hur mycket de tränade varje vecka för '
                                                            'så länge sedan. Många gissar eller avrundar.')),
            li('Minnesfel', p('Ett bättre sätt är att låta deltagarna föra träningsdagbok under året.'))]
    return val(g, steg, t='I en undersökning om motionsvanor får deltagarna uppskatta hur många timmar de tränade varje '
                          'vecka under förra året. Vilken felkälla är mest sannolik?')


def u_5_63(g):
    har(g, 'Enkäten delas ut till resenärer på bussar mellan klockan 07 och 09 en vardag.')
    steg = [li('Bara de som besöker biblioteket kan svara',
               p('Invånare som har slutat gå dit, kanske för att de är missnöjda, kommer aldrig med. Resultatet blir '
                 'troligen för positivt.'),
               p('Förbättring: lotta personer ur kommunens invånarregister och skicka enkäten hem till dem.')),
            li('Bara en förmiddag på en vardag',
               p('Då är det mest pensionärer och föräldrar med små barn i biblioteket. Elever och de som arbetar kommer '
                 'inte med.'),
               p('Förbättring: dela ut enkäten vid olika tider och veckodagar, även kvällar och helger.'))]
    return enkel(steg, 'Urvalet består bara av besökare, och bara av dem som är där en vardagsförmiddag. Lotta ur alla '
                       'invånare och sprid tiderna.',
                 'Vilka invånare kan aldrig få enkäten? Vilka brukar besöka biblioteket en tisdagsförmiddag?',
                 t='En kommun vill veta hur nöjda invånarna är med stadsbiblioteket. Enkäten delas ut till besökarna i '
                   'biblioteket mellan klockan 10 och 12 en tisdag. Beskriv två olika felkällor i undersökningen och '
                   'föreslå en förbättring för var och en.')


def u_5_64(g):
    har(g, 'I en enkät om privatekonomi svarar bara 35 % av de tillfrågade.')
    steg = [li(BORT, p('65 % av de utvalda har inte svarat. Det är ett stort bortfall.')),
            li('De som svarar kan skilja sig från dem som inte svarar',
               p('Personer med en ansträngd ekonomi kanske inte vill berätta om den. Då ser ekonomin bättre ut i '
                 'resultatet än den är.'))]
    return val(g, steg)


def u_5_109(g):
    har(g, 'En restaurang vill mäta kundnöjdheten och placerar en QR-kod på kvittot.')
    steg = [li(SJALV, p('Kunder som är mycket nöjda eller mycket missnöjda har störst anledning att skanna koden. Kunder '
                        'med en vanlig upplevelse svarar mer sällan.')),
            li('Utlottningen lockar svar av fel skäl', p('Vissa svarar bara för att vara med i utlottningen och klickar '
                                                         'snabbt i svaren, eller ger snällare svar än de egentligen '
                                                         'tycker.')),
            li('Bara kunder med kvitto når enkäten', p('Den som läste menyn och valde en annan restaurang kommer aldrig '
                                                       'med.'))]
    return enkel(steg, 'Till exempel självurval, och att utlottningen lockar slarviga eller för positiva svar.')


def u_5_110(g):
    har(g, 'Hur mycket uppskattar du vår utmärkta kundservice?')
    steg = [li(LED, p('Ordet ”utmärkta” säger redan att kundservicen är bra.')),
            li('Svaren drar åt det positiva hållet', p('En neutral fråga: ”Hur nöjd är du med vår kundservice?”'))]
    return val(g, steg)


def u_5_111(g):
    har(g, 'fantastiska nya matsal')
    steg = [li(LED, p('Orden ”också” och ”fantastiska” visar vad frågeställaren tycker och vilket svar som väntas.')),
            li('Fler svarar ja än de som egentligen tycker så',
               p('En neutral fråga: ”Vad tycker du om att biblioteket har öppet på söndagar?”'))]
    return val(g, steg, 'Vilka ord i frågan visar vad frågeställaren själv tycker?',
               t='En enkät frågar: ”Tycker du också att stadens fantastiska nya bibliotek ska ha öppet på söndagar?” '
                 'Vilken felkälla finns i frågan?',
               alternativ=kommentar(g, 'Slumpmässigt mätfel', 'Ett slumpmässigt fel varierar åt båda hållen. Här styr '
                                                              'orden ”också” och ”fantastiska” svaren åt ett håll.'))


def u_5_112(g):
    har(g, 'I en nätomröstning kan samma person rösta flera gånger.')
    steg = [li('Varje inpassering räknas, inte varje person', p('En besökare som går in tre gånger räknas tre gånger.')),
            li('Antalet blir systematiskt för högt', p('Föreningen kan i stället ge besökarna en stämpel vid första '
                                                       'besöket och bara räkna dem utan stämpel.'))]
    return val(g, steg, 'Hur många gånger räknas en besökare som går in tre gånger?',
               t='En förening räknar besökarna på en julmarknad. Vid ingången räknas alla som går in, men många går ut '
                 'och in flera gånger under dagen. Föreningen rapporterar summan som antalet besökare. Vilket problem '
                 'skapar det främst?',
               alternativ=alt(('Räknaren visar alltid ett konstant fel', 'Ingen räknare visar fel. Problemet är att '
                                                                         'samma person räknas flera gånger.'),
                              ('Antalet besökare blir för lågt', 'Det blir tvärtom: varje gång samma person går in '
                                                                 'igen räknas personen en gång till.'),
                              ('Samma person kan räknas flera gånger, så antalet besökare blir för högt', None),
                              ('Det blir bortfall eftersom inte alla svarar', 'Ingen enkät används. Besökarna räknas '
                                                                              'när de går in.')))


def u_5_113(g):
    har(g, 'En kommun mäter buller vid en väg under 20 minuter en söndag morgon')
    steg = [li('Söndag morgon är ingen typisk tid', p('Trafiken är då mycket lägre än på vardagar, särskilt vid '
                                                      'rusningstid.')),
            li('Bullret blir underskattat', p('20 minuter en söndagsmorgon ger troligen en lägre nivå än veckans '
                                              'genomsnitt.')),
            li('Bättre plan: mät vid många tider', p('Mät vid olika tider på dygnet och alla veckodagar, gärna under '
                                                     'flera veckor, och beräkna medelvärdet.'))]
    return enkel(steg, 'Mättiden är inte representativ för veckan. Mät vid olika tider och dagar under en längre period.')


def u_5_114(g):
    har(g, 'En QR-kod till en enkät sätts upp på cykelparkeringar vid centrum.')
    steg = [li('Cykelparkeringar når nästan bara cyklister', p('De som går, åker buss eller kör bil till jobbet passerar '
                                                               'sällan cykelparkeringarna.')),
            li('Många svar tar inte bort ett systematiskt fel', p('2 400 svar ger liten slumpvariation, men alla kommer '
                                                                  'från samma snedvridna grupp. 78 % är troligen '
                                                                  'alldeles för högt.')),
            li('Bättre upplägg: lotta ur hela befolkningen', p('Lotta personer ur kommunens invånarregister, kontakta dem '
                                                               'på flera sätt (brev, sms, telefon) och påminn dem som '
                                                               'inte svarar.'))]
    return enkel(steg, 'Urvalet består nästan bara av cyklister, och fler svar rättar inte det. Lotta ur hela befolkningen '
                       'och följ upp bortfallet.')


def u_5_115(g):
    har(g, 'I en nätomröstning kan en person skicka in flera svar.')
    a = [li('En person kan rösta många gånger', p('Den som röstar 20 gånger får 20 gånger så stor vikt som den som '
                                                  'röstar en gång. Resultatet visar då inte vad de flesta tycker.'))]
    b = [li('Gör varje deltagare unik', p('Till exempel inloggning med e-post eller BankID, eller en engångskod per '
                                          'person.'))]
    return dict(s=delad([facit(a, 'Några personer kan få mycket större påverkan än andra.'),
                         facit(b, 'Till exempel inloggning eller engångskoder, så att varje person bara kan rösta en '
                                  'gång.')]))


def u_5_116(g):
    har(g, 'En lärare jämför resultatet på årets prov med förra årets prov.')
    steg = [li('Eleverna är andra', p('Årets elever kan vara starkare eller svagare än förra årets.')),
            li('Frågorna är andra', p('Det ena provet kan vara lättare än det andra.')),
            li('Provformatet är annat', p('Att skriva digitalt kan i sig påverka resultatet.'))]
    return enkel(steg, 'Flera saker har ändrats samtidigt, så skillnaden kan inte kopplas till en enda orsak.')


def u_5_117(g):
    har(g, 'En våg visar alltid 0,8 kg för mycket.')
    steg = [li(SYS, p('Varje sträcka blir 3 % för kort.')),
            li('Felet försvinner inte med fler mätningar', p('Medelvärdet av många löprundor blir också 3 % för kort.'))]
    return val(g, steg, t='En löparklocka mäter alltid sträckan 3 % för kort. Vilken typ av felkälla är det?',
               alternativ=kommentar(g, 'Slumpmässigt mätfel', 'Ett slumpmässigt fel varierar åt båda hållen. Här blir '
                                                              'sträckan för kort varje gång.'))


def u_5_118(g):
    har(g, 'De analyserar bara avslutade supportärenden.')
    steg = [li('De långsamma ärendena saknas', p('Ärenden som tar mer än en vecka är fortfarande öppna och tas inte '
                                                 'med.')),
            li('Urvalet består av de snabbare ärendena', p('Felet är systematiskt: det beror på hur ärendena valdes, inte '
                                                           'på slumpen.')),
            li('Väntetiden blir för kort', p('Den verkliga genomsnittliga väntetiden för alla kunder är troligen längre '
                                             'än den rapporterade.'))]
    return enkel(steg, 'Metoden utesluter de långsammaste ärendena, så den genomsnittliga väntetiden blir sannolikt för '
                       'låg.')


def u_5_174(g):
    har(g, 'En webbenkät om skolmat besvaras främst av elever som är mycket missnöjda.')
    steg = [li(SJALV, p('Läsarna väljer själva om de vill svara.')),
            li('De som är starkt emot har mest anledning att svara', p('De som inte bryr sig eller är positiva svarar '
                                                                       'sällan. Motståndet ser därför större ut än det '
                                                                       'är.'))]
    return val(g, steg, 'Vem bestämmer vilka som svarar?',
               t='En lokaltidning frågar på sin webbplats vad läsarna tycker om ett nytt bostadsområde. Nästan alla som '
                 'svarar är starkt emot bygget. Vilket begrepp beskriver situationen bäst?',
               alternativ=kommentar(g, 'Enhetsfel', 'Enhetsfel betyder att enheter blandas ihop. Här är problemet att de '
                                                    'som är emot bygget svarar mest.'))


def u_5_175(g):
    har(g, 'En våg visar alltid 0,4 kg för mycket.')
    steg = [li(SYS, p('Varje längd blir 1 cm för lång.')),
            li('Felet går att rätta', p('Dra bort 1 cm från varje mätvärde, eller byt måttband.'))]
    return val(g, steg, 'Blir felet olika stort från gång till gång?',
               t='Ett måttband har slitits så att den första centimetern saknas. Varje längd man mäter blir därför 1 cm '
                 'för lång. Vilket begrepp beskriver situationen bäst?',
               alternativ=kommentar(g, 'Slumpmässigt mätfel', 'Ett slumpmässigt fel varierar åt båda hållen. Här blir '
                                                              'varje längd 1 cm för lång.'))


def u_5_176(g):
    har(g, 'Visst borde skolan servera bättre mat?')
    steg = [li(LED, p('Ordet ”visst” visar att frågeställaren väntar sig ja.')),
            li('En neutral fråga', p('”Vad tycker du om skolmaten?” med svarsalternativ från mycket dålig till mycket '
                                     'bra.'))]
    return val(g, steg)


def u_5_177(g):
    har(g, 'Bara elever i skolans idrottsklasser får svara på enkäten.')
    steg = [li('Bara idrottsklasserna får svara', p('Där går elever som valt idrott och troligen tränar mer än andra.')),
            li('Resultatet blir för högt', p('Ett bättre urval: lotta elever ur alla klasser på skolan.'))]
    return val(g, steg)


def u_5_178(g):
    har(g, 'Deltagare ska minnas exakt vad de åt för sex månader sedan.')
    steg = [li('Få minns vad de åt för ett halvår sedan', p('Deltagarna gissar eller skriver vad de brukar äta.')),
            li('Minnesfel', p('Ett bättre sätt är att låta deltagarna skriva ner maten samma dag i en matdagbok.'))]
    return val(g, steg, t='I en undersökning om kostvanor ska deltagarna skriva vad de åt till lunch varje dag för sex '
                          'månader sedan. Vilket begrepp beskriver situationen bäst?')


def u_5_179(g):
    har(g, 'En termometer avläses olika beroende på vem som läser skalan.')
    steg = [li('Samma skala, olika avläsningar', p('En person läser 21,5 °C och en annan 22 °C.')),
            li('Mätosäkerhet', p('Avläsningarna varierar lite åt båda hållen. Medelvärdet av flera avläsningar blir '
                                 'säkrare.'))]
    return val(g, steg)


def u_5_180(g):
    har(g, 'av de utvalda personerna svarar inte på en enkät.')
    steg = [li(BORT, mt(r'\frac{100}{250}=0{,}40=40\,\%'), p('De 100 valdes ut men lämnade inget svar.')),
            li('Bortfallet kan snedvrida resultatet', p('Medlemmar som sällan tränar kanske inte bryr sig om tiderna och '
                                                        'låter bli att svara.'))]
    return val(g, steg, 'De 100 valdes ut. Vad gjorde de inte?',
               t='En idrottsförening skickar en enkät om nya träningstider till 250 slumpvis valda medlemmar. 100 av dem '
                 'svarar aldrig. Vilket begrepp beskriver de 100 som inte svarar?',
               alternativ=kommentar(g, 'Räknefel', 'Ingen räknar fel. Problemet är att 100 av de utvalda inte svarar.'))


def u_5_181(g):
    har(g, 'En mätsticka har markeringar endast varje centimeter')
    steg = [li('Skalan har bara hela centimeter', p('Man kan som bäst läsa av ungefär halva centimetrar.')),
            li('Fyra decimaler är orimlig precision', p('Till exempel 23,4172 cm låtsas vara noggrant på en tiotusendels '
                                                        'centimeter. Rimligt är 23 cm eller möjligen 23,5 cm.'))]
    return val(g, steg)


def u_5_182(g):
    har(g, 'frågar bara personer som sitter på bussen')
    steg = [li(URVF, p('Bara de som redan simmar i badhuset kan svara. De är troligen mer positiva till ett nytt badhus än '
                       'övriga invånare.')),
            li('Resultatet blir troligen för positivt', p('Ett bättre urval: lotta personer ur hela kommunens '
                                                          'invånarregister.'))]
    return val(g, steg, 'Vilka invånare kan aldrig bli tillfrågade?',
               t='En kommun vill veta vad invånarna tycker om att bygga ett nytt badhus. Kommunen frågar bara personer som '
                 'simmar i det gamla badhuset. Vilken typ av fel riskerar undersökningen?',
               alternativ=kommentar(g, 'Avrundningsfel', 'Avrundning är inte problemet. De som inte badar kommer inte med '
                                                         'i undersökningen.'))


def u_5_183(g):
    har(g, 'Två grupper får olika instruktioner innan samma test.')
    steg = [li('Grupperna behandlas olika på mer än ett sätt', p('En skillnad i resultat kan bero på instruktionerna, '
                                                                 'inte bara på det man vill jämföra.')),
            li('Påverkande felkälla', p('Ge båda grupperna exakt samma instruktioner, så att bara det man vill jämföra '
                                        'skiljer.'))]
    return val(g, steg)


def u_5_530(g):
    har(g, 'skolmaten borde bli bättre')
    steg = [li(LED, p('”Håller du inte med om …” gör det svårt att svara nej.')),
            li('Fler svarar ja än de som egentligen tycker så', p('En neutral fråga: ”Vad tycker du om gymmets '
                                                                  'öppettider?”'))]
    return val(g, steg, 'Hur lätt är det att svara nej på frågan?',
               t='En enkätfråga till gymmets medlemmar lyder: ”Håller du inte med om att gymmet borde ha längre '
                 'öppettider?” Vilken felkälla finns?')


def u_5_531(g):
    har(g, 'En våg visar alltid 0,2 kg för mycket.')
    steg = [li(SYS, p('Vågen visar 0,2 kg för mycket vid varje vägning.')),
            li('Felet kan rättas', p('Dra bort 0,2 kg från varje värde eller nollställ vågen.'))]
    return val(g, steg, 'Blir felet olika stort varje gång, eller är det alltid lika?')


def u_5_532(g):
    har(g, 'Vid upprepade tidtagningar med stoppur varierar resultaten lite åt båda hållen.')
    steg = [li(SLUMPF, p('Ibland trycker man lite för tidigt och ibland lite för sent.')),
            li('Medelvärdet blir säkrare', p('Gör flera tidtagningar och beräkna medelvärdet.'))]
    return val(g, steg, 'Blir tiderna för långa varje gång, eller ibland för korta och ibland för långa?')


def u_5_533(g):
    har(g, 'Hälften av de tillfrågade svarar inte på en enkät.')
    steg = [li(BORT, mt(r'\frac{500}{2}=250\text{ kunder}'), p('250 kunder valdes ut men svarade inte.')),
            li('Ett stort bortfall kan snedvrida resultatet', p('Kunder som har tid att svara i telefon kan tycka '
                                                                'annorlunda än de som inte svarar.'))]
    return val(g, steg, 'Kunderna valdes ut. Vad hände sedan?',
               t='Ett företag ringer upp 500 slumpvis valda kunder för en kundundersökning, men hälften svarar inte i '
                 'telefon. Vad kallas det?')


def u_5_534(g):
    har(g, 'Vad är ett sätt att minska slumpmässiga fel i en mätning?')
    steg = [li(SLUMPF, p('Vissa mätvärden blir lite för höga och andra lite för låga.')),
            li('I medelvärdet tar felen delvis ut varandra', p('Ju fler mätningar, desto mindre påverkar slumpen '
                                                               'medelvärdet. Ett systematiskt fel försvinner däremot '
                                                               'inte.'))]
    return val(g, steg, 'Ett slumpmässigt fel ger ibland för höga och ibland för låga värden. Vad händer då i ett '
                        'medelvärde?')


def u_5_535(g):
    har(g, 'Enkäten skickas bara ut via en app för resenärer.')
    steg = [li('Enkäten når bara appens användare', p('Det är främst de som reser kollektivt ofta.')),
            li('Övriga invånare kommer aldrig med', p('Invånare som har slutat åka kollektivt, kanske för att de är '
                                                      'missnöjda, kan inte svara. Resultatet blir troligen för '
                                                      'positivt.'))]
    return val(g, steg, 'Vilka invånare har inte appen?')


def u_5_536(g):
    har(g, 'Varför kan ett stort bortfall göra resultatet missvisande?')
    steg = [li('De som svarar är ingen slumpmässig del', p('Det är ofta de som bryr sig mest om ämnet som svarar.')),
            li('Resultatet blir skevt', p('Om missnöjda svarar oftare än nöjda ser missnöjet större ut än det är.'))]
    return val(g, steg, 'Är de som inte svarar en slumpmässig grupp?')


def u_5_537(g):
    har(g, 'I en intervju om alkoholvanor svarar många att de dricker mindre än de gör.')
    steg = [li('Alkoholvanor är ett känsligt ämne', p('I en intervju vill många ge en bra bild av sig själva.')),
            li('Social önskvärdhet', p('Man svarar det som ser bra ut, så alkoholkonsumtionen blir för låg. En anonym '
                                       'enkät minskar problemet.'))]
    return val(g, steg, 'Varför skulle man svara att man dricker mindre än man gör?')


def u_5_538(g):
    har(g, 'En termometer har inte kalibrerats och visar 1,5 °C för lågt.')
    steg = [li(SYS, p('Varje mätning blir 1,5 °C för låg.')),
            li('Medelvärdet blir också 1,5 °C för lågt', p('Om alla värden är 1,5 °C för låga är medelvärdet lika mycket '
                                                            'för lågt. Det hjälper inte att mäta fler gånger.'))]
    return val(g, steg, 'Om alla 20 värden är 1,5 °C för låga, vad händer med medelvärdet?')


def u_5_539(g):
    har(g, 'Vilket av följande är ett exempel på ett avläsningsfel?')
    steg = [li('Avläsningsfel: värdet läses av fel', p('Om man tittar snett på skalan hamnar visaren mot fel streck.')),
            li('De andra alternativen gäller enkäter', p('Bortfall, för litet urval och ledande frågor handlar om vilka '
                                                         'som svarar och hur frågan ställs.'))]
    return val(g, steg, 'Vilket alternativ handlar om att läsa av ett mätinstrument?')


def u_5_540(g):
    har(g, 'En undersökning om skärmtid görs i januari.')
    steg = [li('Januari är ingen typisk månad', p('På vintern är man mer inomhus, och under jullovet kan skärmtiden vara '
                                                  'annorlunda.')),
            li('Tidpunkten är inte representativ för hela året', p('Mät under flera månader och årstider.'))]
    return val(g, steg, 'Är skärmtiden likadan i januari som i juli?')


def u_5_541(g):
    har(g, 'Två frågor i en enkät ger olika svar beroende på i vilken ordning de ställs.')
    steg = [li('Tidigare frågor påverkar senare svar', p('Om man först får frågor om höga matpriser svarar man kanske '
                                                         'annorlunda på frågan om man är nöjd med sin ekonomi.')),
            li('Frågornas ordning är en felkälla', p('Man kan ge frågorna i olika ordning till olika svarare.'))]
    return val(g, steg, 'Kan en fråga få dig att tänka på ett visst sätt när du svarar på nästa?')


def u_5_542(g):
    har(g, 'Varför är det viktigt att redovisa felkällor i en undersökning?')
    steg = [li('Ingen undersökning är helt fri från fel', p('Bortfall, urvalsfel och mätfel finns nästan alltid i någon '
                                                            'mån.')),
            li('Läsaren kan bedöma hur säkra slutsatserna är', p('Ett resultat med kända och små felkällor går att lita '
                                                                 'mer på än ett där felkällorna är okända.'))]
    return val(g, steg, 'Vem har nytta av att veta vad som kan ha gått fel i undersökningen?')


# --- Signifikans och statistisk osäkerhet -------------------------------------------------------------------------

def u_5_11(g):
    har(g, 'Två undersökningar jämför andelen som föredrar produkt A framför B.')
    steg = [li('Samma skillnad: 55 % mot 50 %, alltså 5 procentenheter', p('Skillnaden i sig säger inte hur säker den '
                                                                          'är.')),
            li('I studie X är skillnaden bara en person', al(r'0{,}55\cdot20=11', r'0{,}50\cdot20=10'),
               p('Om en enda person hade svarat annorlunda hade skillnaden försvunnit.')),
            li(STORT_N, p('Med 2 000 personer per grupp är skillnaden 100 personer. Den är mycket svårare att förklara '
                          'med slumpen.'))]
    d = enkel(steg, 'Studie Y ger starkare underlag eftersom slumpvariationen är mycket mindre med 2 000 personer per '
                    'grupp än med 20.')
    # Tre kolumner i stället för fyra, så att rubrikerna inte bryts mitt i ord på mobilen.
    gammal = g['t'][g['t'].index('<table'):g['t'].index('</table>') + 8]
    ny = ("<table class='data'><tr><th></th><th>Studie X</th><th>Studie Y</th></tr>"
          "<tr><th>Grupp 1</th><td>55\u00a0%</td><td>55\u00a0%</td></tr>"
          "<tr><th>Grupp 2</th><td>50\u00a0%</td><td>50\u00a0%</td></tr>"
          "<tr><th>Personer per grupp</th><td>20</td><td>2\u00a0000</td></tr></table>")
    d['t'] = g['t'].replace(gammal, ny)
    return d


def u_5_27(g):
    har(g, 'Är en statistiskt signifikant skillnad automatiskt stor eller viktig i praktiken?')
    steg = [li(SIGN, p('Det säger hur säker skillnaden är, inte hur stor den är.')),
            li('I en stor undersökning kan en liten skillnad bli signifikant',
               p('Till exempel 0,5 procentenheter bland 100 000 personer. Skillnaden är säker men kan vara för liten för '
                 'att spela någon roll.'))]
    return enkel(steg, 'Nej. En statistiskt signifikant skillnad kan vara liten och oviktig i praktiken.')


def u_5_61(g):
    har(g, 'Två studier visar samma skillnad mellan två grupper.')
    steg = [li('En deltagare väger tungt i en liten studie', p('Bland 20 personer kan några få som råkar sova bra ge hela '
                                                              'skillnaden.')),
            li(STORT_N, p('Med 2 000 deltagare jämnar slumpen ut sig, så samma skillnad är säkrare.'))]
    return val(g, steg, 'Hur mycket påverkar en enda deltagare resultatet i en liten respektive stor studie?',
               t='Två studier av ett nytt sömnmedel visar samma skillnad i sömntid mellan dem som fick medlet och dem som '
                 'inte fick det. Studie A har 20 deltagare och studie B har 2 000 deltagare. Vilken studie ger, om allt '
                 'annat är lika, bäst möjlighet att skilja en verklig skillnad från slumpvariation?')


def u_5_90(g):
    har(g, 'Vad innebär statistisk signifikans på en vald signifikansnivå?')
    steg = [li('Nollhypotes: anta att det inte finns någon verklig skillnad', p('Man frågar hur ovanligt resultatet vore '
                                                                                'om bara slumpen verkade.')),
            li('p-värdet: sannolikheten för ett minst lika extremt resultat', p('Sannolikheten räknas under antagandet att '
                                                                                'nollhypotesen och testets modell '
                                                                                'stämmer.')),
            li('Signifikant när p-värdet ligger under signifikansnivån', p('Ofta används 5 %. Det säger inte att '
                                                                           'skillnaden är stor eller viktig eller att '
                                                                           'urvalet är representativt.'))]
    return val(g, steg)


def u_5_91(g):
    har(g, 'Ta ställning till påståendena om statistisk signifikans.')
    a = [li(STORT_N, p('Då kan även en liten skillnad vara svår att förklara med slumpen.'))]
    b = [li('Små grupper: stor slumpvariation', p('Med några få personer i varje grupp kan slumpen ge stora skillnader. '
                                                  'Ordet ”alltid” gör påståendet fel.'))]
    c = [li('Fler observationer ger stabilare medelvärden och andelar', p('Enskilda avvikande värden väger lätt när '
                                                                          'gruppen är stor.')),
         li('Mindre slump gör en skillnad lättare att säkerställa', p('Därför kan samma skillnad vara signifikant i stora '
                                                                      'grupper men inte i små.'))]
    return dict(s=delad([facit(a, 'Sant.'), facit(b, 'Falskt.'),
                         facit(c, 'I större grupper varierar resultaten mindre av slumpen, så en skillnad blir lättare '
                                  'att säkerställa.')]))


def u_5_92(g):
    har(g, 'Två grupper får något olika medelvärden i en undersökning.')
    steg = [li('Två stickprov får nästan aldrig exakt samma medelvärde', p('Även om grupperna egentligen är lika varierar '
                                                                           'medelvärdet från stickprov till '
                                                                           'stickprov.')),
            li('En liten skillnad kan därför vara ren slump', p('För att tro på en verklig skillnad behöver den vara stor '
                                                                'i förhållande till slumpvariationen.'))]
    return enkel(steg, 'En liten skillnad kan uppstå av slumpen även om grupperna egentligen inte skiljer sig.')


def u_5_93(g):
    har(g, 'En webbenkät med 25')
    steg = [li('Vad signifikansen säger', p('Med 25 000 svar är slumpvariationen mycket liten. Skillnaden på 2 '
                                            'procentenheter är svår att förklara med slumpen bland just dem som '
                                            'svarade.')),
            li('Vad den inte säger: urvalet är snedvridet', p('Bara forumets användare kunde svara, och de har ett starkt '
                                                              'intresse för ämnet. Det är ett systematiskt urvalsfel, och '
                                                              'det blir inte mindre av fler svar.')),
            li('Slutsatsen gäller inte hela befolkningen', p('Skillnaden kan vara en annan, eller saknas, bland dem som '
                                                             'inte läser forumet. Dessutom kan 2 procentenheter vara lite '
                                                             'i praktiken.'))]
    return enkel(steg, 'Signifikansen visar att skillnaden knappast är slump bland de svarande, men självurvalet gör att '
                       'resultatet inte kan överföras till hela befolkningen.')


def u_5_94(g):
    har(g, 'Vad är problematiskt med rubriken?')
    steg = [li(SIGN, p('I en mycket stor undersökning är slumpvariationen liten, så även 0,4 procentenheter kan bli '
                       'signifikant.')),
            li(STOR, p('0,4 procentenheter är en liten skillnad. Rubriken blandar ihop hur säker skillnaden är med hur '
                       'stor den är.'))]
    return enkel(steg, 'Rubriken gör en säker men liten skillnad till en enorm skillnad. Signifikant betyder inte stor.')


def u_5_95(g):
    har(g, 'Två mycket små grupper får olika medelvärden.')
    steg = [li('I en liten grupp väger varje person tungt', p('En elev med ovanligt många eller få poäng flyttar '
                                                              'medelvärdet för fem elever mycket.')),
            li('Skillnaden kan försvinna med några andra elever', p('Därför är det svårt att veta om skillnaden är '
                                                                    'verklig eller slump.'))]
    return val(g, steg, t='Fem elever i grupp A och fem elever i grupp B gör samma prov. Grupp A får medelvärdet 14 '
                          'poäng och grupp B 11 poäng. Vilken är den viktigaste anledningen att vara försiktig när man '
                          'tolkar skillnaden?')


def u_5_96(g):
    har(g, 'En studie med 24 personer hittar en ganska stor skillnad mellan två grupper')
    steg = [li('Få deltagare: stor slumpvariation', p('Med bara 24 personer, kanske 12 i varje grupp, kan några '
                                                      'ovanliga värden skapa eller dölja en skillnad.')),
            li('Stor spridning inom grupperna', p('Om resultaten varierar mycket inom grupperna är det svårt att skilja '
                                                  'en verklig skillnad från slumpen.')),
            li('”Inte signifikant” betyder ”inte säkerställd”', p('Skillnaden kan mycket väl vara verklig. Undersökningen '
                                                                  'räcker bara inte för att visa det. En större studie kan '
                                                                  'ge besked.'))]
    return enkel(steg, 'Underlaget är för litet: med 24 personer kan även en ganska stor skillnad bero på slumpen, så den '
                       'går inte att säkerställa.')


def u_5_97(g):
    har(g, 'Avgör om påståendena är sanna eller falska.')
    fa = facit([li('”Inte signifikant” betyder att skillnaden inte kunde säkerställas',
                   p('En verklig skillnad kan finnas fast undersökningen är för liten för att visa den.')),
                li('Ordet ”alltid” gör påståendet fel', p('Grupperna behöver inte vara exakt lika.'))], 'Falskt')
    fb = facit([li('Signifikans gäller hur säker skillnaden är, inte hur stor den är',
                   p('I en stor undersökning kan även en mycket liten skillnad säkerställas.'))], 'Sant')
    return dict(s=delad([fa, fb]), delar=[dict(s=fa), dict(s=fb)])


def u_5_98(g):
    har(g, 'Två skolor testar samma nya undervisningsmetod.')
    steg = [li('Skola A: stor ökning men få elever', p('8 poäng är mycket, men med 18 elever kan några få elevers '
                                                       'resultat påverka medelvärdet kraftigt.')),
            li('Skola B: liten ökning men många elever', p('3 poäng är mindre, men med 600 elever är medelvärdet mycket '
                                                           'stabilare.')),
            li('Det som saknas: spridningen och hur jämförelsen gjordes',
               p('Om resultaten i skola A varierar lite kan ökningen vara säker trots få elever. Det går inte att avgöra '
                 'utan spridningen. Dessutom kan annat än metoden ha ändrats, till exempel provet eller lärarna.'))]
    return enkel(steg, 'Nej, ingen av dem kan avgöra det. Både ökningens storlek och antalet elever spelar roll, och '
                       'spridningen saknas.')


def u_5_206(g):
    har(g, 'Två studier visar samma procentuella skillnad.')
    steg = [li('15 kunder: en kund är nästan 7 procentenheter', mt(r'\frac{1}{15}\approx0{,}067=6{,}7\,\%'),
               p('Några få svar åt andra hållet hade ändrat resultatet mycket.')),
            li(STORT_N, p('Bland 600 kunder väger varje svar lätt, så 60 % är en mycket säkrare uppskattning.'))]
    return val(g, steg, 'Hur mycket ändras andelen om en enda kund svarar annorlunda?',
               t='Ett bageri låter kunderna smaka ett nytt bakverk två olika veckor. Första veckan frågar de 15 kunder och '
                 'andra veckan 600 kunder. Båda veckorna tycker 60 % att bakverket är gott. Vilken veckas resultat ger '
                 'säkrast bild av vad bageriets kunder tycker?',
               alternativ=alt(('Första veckans, med 15 kunder', 'Bland 15 kunder motsvarar en kund nästan 7 '
                                                                'procentenheter. Några få svar åt andra hållet hade '
                                                                'ändrat resultatet mycket.'),
                              ('Andra veckans, med 600 kunder', None),
                              ('Båda är lika säkra, eftersom andelen är densamma', 'Andelen är densamma, men med 15 '
                                                                                   'kunder kan slumpen lätt ge 60 % även '
                                                                                   'om den verkliga andelen är en '
                                                                                   'annan.')))


def u_5_207(g):
    har(g, 'En statistiskt signifikant skillnad måste vara stor i praktiken.')
    steg = [li('Många besökare: liten slumpvariation', p('Med 200 000 besökare kan även 0,1 procentenheter vara svår att '
                                                         'förklara med slumpen.')),
            li(STOR, p('0,1 procentenheter är en liten skillnad. Om den är värd något beror på hur mycket försäljningen '
                       'ökar i kronor.'))]
    return val(g, steg, 'Hur stor är skillnaden, och hur många besökare ingår?',
               t='Ett företag testar två versioner av sin webbshop på 200 000 besökare. Med version B handlar 0,1 '
                 'procentenheter fler, och skillnaden är statistiskt signifikant. Stämmer påståendet ”Skillnaden måste '
                 'vara stor i praktiken”?',
               alternativ=alt(('Sant', 'Med 200 000 besökare kan även 0,1 procentenheter bli signifikant. Signifikant '
                                       'betyder inte stor.'),
                              ('Falskt', None)))


def u_5_208(g):
    har(g, 'Ett mycket stort stickprov kan göra även en liten skillnad statistiskt signifikant.')
    steg = [li(STORT_N, p('Med många svar varierar resultatet lite från ett stickprov till ett annat.')),
            li('Då kan även en liten skillnad säkerställas', p('Till exempel 1 procentenhet bland 50 000 personer.'))]
    return val(g, steg)


def u_5_209(g):
    har(g, 'Vad minskar normalt den relativa betydelsen av slumpvariation?')
    steg = [li('Fler maskrosor: ovanliga blommor väger lättare', p('Ett ovanligt långt eller kort exemplar påverkar '
                                                                    'medelvärdet mindre när många blommor ingår.')),
            li(STORT_N, p('Fler decimaler ändrar inte vilka blommor som råkade mätas.'))]
    return val(g, steg, 'Hur mycket flyttar en ovanligt lång maskros medelvärdet om man mäter 5 blommor, och om man mäter '
                        '200?',
               t='Några elever ska uppskatta medellängden hos maskrosorna på skolgården. Vad gör normalt att slumpen '
                 'påverkar medelvärdet mindre?',
               alternativ=alt(('Att mäta färre maskrosor', 'Med färre maskrosor väger varje ovanligt lång eller kort '
                                                           'blomma tyngre, så slumpen påverkar mer.'),
                              ('Att ange längderna med fler decimaler', 'Fler decimaler gör inte medelvärdet säkrare. '
                                                                        'Slumpen i vilka blommor som mäts finns kvar.'),
                              ('Att mäta fler maskrosor', None)))


def u_5_210(g):
    har(g, 'Om två små grupper skiljer sig med 1 procentenhet')
    steg = [li('Små grupper: stor slumpvariation', p('I en grupp med 20 personer motsvarar en enda person 5 '
                                                     'procentenheter.')),
            li('1 procentenhet är mindre än en persons påverkan', p('Skillnaden kan lätt bero på slumpen.'))]
    return val(g, steg)


def u_5_211(g):
    har(g, 'Statistisk signifikans handlar främst om')
    steg = [li('Signifikans handlar om slumpvariation', p('Frågan är om skillnaden är svår att förklara med enbart '
                                                          'slumpen, om det egentligen inte finns någon skillnad.')),
            li('Nollhypotes', p('Antagandet att det inte finns någon verklig skillnad kallas nollhypotes.'))]
    return val(g, steg, alternativ=kommentar(g, 'Falskt', 'Påståendet stämmer. Signifikans handlar om huruvida skillnaden '
                                                          'är svår att förklara med enbart slumpvariation.'))


def u_5_212(g):
    har(g, 'Vilket påstående om statistisk signifikans och praktisk betydelse är bäst?')
    steg = [li('80 000 personer: liten slumpvariation', p('Därför kan även en mycket liten skillnad bli signifikant.')),
            li(STOR, p('0,02 hål per person och år är ett hål på 50 personer och år. Det är en mycket liten '
                       'förbättring.'))]
    return val(g, steg, 'Hur stor är skillnaden för en enskild person?',
               t='En studie med 80 000 personer visar att en ny tandkräm i genomsnitt ger 0,02 färre hål i tänderna per '
                 'person och år. Skillnaden är statistiskt signifikant. Vilket påstående stämmer bäst?',
               alternativ=alt(('Skillnaden är säkerställd, men den kan ändå vara liten i praktiken', None),
                              ('Eftersom skillnaden är signifikant måste tandkrämen vara mycket bättre',
                               'Signifikant betyder att skillnaden knappast är slump. 0,02 hål per person och år är ändå '
                               'en mycket liten skillnad.'),
                              ('Skillnaden är så liten att den måste bero på slumpen',
                               'Med 80 000 personer är slumpvariationen liten. Att skillnaden är signifikant betyder att '
                               'den knappast är slump.')))


def u_5_213(g):
    har(g, 'Två lika stora grupper har mycket varierande resultat.')
    steg = [li('Stor spridning inom grupperna', p('Resultaten skiljer sig mycket redan mellan personer i samma grupp.')),
            li('En liten skillnad mellan grupperna drunknar i variationen', p('Det blir svårt att avgöra om skillnaden är '
                                                                             'verklig eller slump.'))]
    return val(g, steg)


def u_5_214(g):
    har(g, 'Ett större stickprov gör automatiskt en dåligt vald urvalsmetod representativ.')
    steg = [li(STORT_N, p('Slumpfelet blir mindre med fler svar.')),
            li('Ett snedvridet urval förblir snedvridet', p('Om metoden bara når en viss sorts personer, når ett större '
                                                            'stickprov bara fler av samma sort.'))]
    return val(g, steg)


def u_5_215(g):
    har(g, 'I ett slumpmässigt urval på 40 personer föredrar 21 alternativ A och 19 alternativ B.')
    steg = [li('Stickprovet: 21 mot 19', al(r'\frac{21}{40}=52{,}5\,\%', r'\frac{19}{40}=47{,}5\,\%'),
               p('A leder med 2 personer, alltså 5 procentenheter.')),
            li('Två personer kan lätt bero på slumpen', p('Om en enda person hade valt B i stället för A hade det blivit '
                                                          '20 mot 20.'))]
    return val(g, steg)


def u_5_280(g):
    har(g, 'Två slumpmässiga stickprov från samma population ger 48 % respektive 54 %')
    steg = [li('Olika stickprov innehåller olika personer', p('Därför blir andelarna nästan aldrig exakt lika.')),
            li('Skillnaden på 6 procentenheter kan vara slump', p('Ju mindre stickproven är, desto större skillnader kan '
                                                                  'slumpen ge.'))]
    return val(g, steg)


def u_5_281(g):
    har(g, 'En frivillig webbenkät är snedvriden eftersom personer med starka åsikter svarar oftare.')
    steg = [li('Fler svar minskar slumpvariationen', p('2 000 svar ger stabilare andelar än 100.')),
            li('Självurvalet finns kvar', p('De som har starka åsikter svarar fortfarande oftare, så felet är lika '
                                            'systematiskt med 2 000 svar.'))]
    return val(g, steg)


def u_5_282(g):
    har(g, 'En undersökning vill halvera den slumpmässiga osäkerheten.')
    steg = [li(ROT, p(r'Felmarginalen ska halveras från 5 till 2,5. Då måste \(\sqrt n\) bli dubbelt så stort.')),
            li(r'\(\sqrt n\) dubbelt så stort betyder \(n\) fyra gånger så stort', mt(r'4\cdot400=1\,600')),
            li('Kontroll', al(r'\sqrt{400}=20', r'\sqrt{1\,600}=40=2\cdot20'))]
    return enkel(steg, '1 600 personer',
                 r'Felmarginalen ska halveras. Hur mycket måste då \(\sqrt n\) öka, och hur mycket måste \(n\) öka?',
                 t=r'En undersökning med 400 personer har felmarginalen ±5 procentenheter. Felmarginalen är ungefär '
                   r'proportionell mot \(\frac{1}{\sqrt n}\), där \(n\) är antalet personer. Ungefär hur många personer '
                   r'behövs för att felmarginalen ska bli ±2,5 procentenheter?',
                 rättSvar=1600, tolerans=1e-9, svarEnhet='personer')


def u_5_283(g):
    har(g, 'En enkät har 50 svar och en annan 5')
    steg = [li('Antalet svar påverkar slumpvariationen', p('Enkät B har mindre slumpvariation än enkät A.')),
            li('Hur deltagarna valdes avgör om urvalet är representativt',
               p('Enkät B når bara butikens följare, som redan gillar butiken. Enkät A är liten men slumpvis vald.'))]
    return val(g, steg, 'Vilka kan svara på enkät B?',
               t='En klädbutik vill veta vad stadens unga tycker om ett nytt märke. Enkät A har 50 svar från slumpvis '
                 'valda unga i staden. Enkät B har 5 000 svar från butikens följare på Instagram. Kan man enbart av '
                 'antalet svar avgöra att enkät B är mer representativ?',
               alternativ=kommentar(g, 'Ja', 'Enkät B har många fler svar, men bara butikens följare kan svara. Det '
                                             'systematiska urvalsfelet försvinner inte med fler svar.'))


def u_5_284(g):
    har(g, 'Vilken förändring minskar normalt den slumpmässiga osäkerheten mest?')
    steg = [li('Fyra gånger så många svar', al(r'\frac{1}{\sqrt{100}}=\frac{1}{10}', r'\frac{1}{\sqrt{400}}=\frac{1}{20}'),
               p('Osäkerheten halveras ungefär.')),
            li('Rubrik och decimaler ger ingen ny information', p('Bara fler svar minskar slumpvariationen.'))]
    return val(g, steg, t='En elevkår gör en enkät om bibliotekets öppettider och får 100 svar från slumpvis valda '
                          'elever. Vilken förändring minskar normalt den slumpmässiga osäkerheten mest?')


def u_5_543(g):
    har(g, 'Vad händer normalt med felmarginalen om stickprovet görs större?')
    steg = [li(STORT_N, p('Med fler svar varierar resultatet mindre från ett urval till ett annat.')),
            li('Felmarginalen blir mindre men försvinner inte', p('Så länge bara ett urval undersöks finns en viss '
                                                                  'osäkerhet kvar.'))]
    return val(g, steg, 'Felmarginalen beror på slumpen i urvalet. Hur påverkas den av fler svar?')


def u_5_544(g):
    har(g, 'Två oberoende opinionsundersökningar med slumpmässiga urval visar 5,2 % respektive 4,8 %')
    steg = [li('Skillnaden är 0,4 procentenheter', mt(r'5{,}2-4{,}8=0{,}4')),
            li(FM, al(r'5{,}2\pm1:\;4{,}2\text{ till }6{,}2\,\%', r'4{,}8\pm1:\;3{,}8\text{ till }5{,}8\,\%'),
               p('Intervallen överlappar nästan helt. Skillnaden är mycket mindre än felmarginalen.'))]
    return val(g, steg, 'Hur stor är förändringen jämfört med felmarginalen?')


def u_5_545(g):
    har(g, 'Vad betyder det att en skillnad är statistiskt signifikant?')
    steg = [li('Utgå från att grupperna egentligen inte skiljer sig', p('Även då ger två urval nästan aldrig exakt samma '
                                                                        'resultat.')),
            li(SIGN, p('Gränsen bestäms av den valda signifikansnivån, ofta 5 %.')),
            li(STOR, p('En signifikant skillnad kan vara liten och oviktig i praktiken.'))]
    return val(g, steg, 'Tänk dig att grupperna egentligen är lika. Vilka skillnader kan slumpen då ge?')


def u_5_546(g):
    har(g, 'En undersökning anger en felmarginal. Vad beskriver den främst?')
    steg = [li('Felmarginalen gäller slumpen i urvalet', p('Ett annat slumpvis urval hade gett ett något annat '
                                                           'resultat.')),
            li('Andra fel ingår inte', p('Ledande frågor, bortfall och snedvridna urval syns inte i felmarginalen.'))]
    return val(g, steg, 'Vilken osäkerhet uppstår bara för att man inte frågar alla?')


def u_5_547(g):
    har(g, 'visar 42 % respektive 49 % stöd för ett förslag')
    steg = [li(FM, al(r'42\pm2:\;40\text{ till }44\,\%', r'49\pm2:\;47\text{ till }51\,\%')),
            li('Intervallen överlappar inte', p('Skillnaden på 7 procentenheter är mycket större än felmarginalerna.')),
            li('Troligen verklig, men inte garanterat', p('Felmarginalen tar inte med bortfall eller ledande frågor.'))]
    return val(g, steg, 'Skriv upp osäkerhetsintervallet för varje undersökning. Överlappar de?')


def u_5_548(g):
    har(g, 'Varför kan en statistiskt signifikant skillnad ändå vara oviktig i praktiken?')
    steg = [li('40 000 elever: liten slumpvariation', p('Därför kan även en mycket liten skillnad bli signifikant.')),
            li(STOR, p('0,3 poäng på ett prov med 100 poäng är en mycket liten skillnad. Den ändrar sällan ett '
                       'betyg.'))]
    return val(g, steg, 'Hur stor är skillnaden, och vad betyder 0,3 poäng på ett prov?',
               t='En undersökning med 40 000 elever visar att de som äter frukost i genomsnitt får 0,3 poäng mer på ett '
                 'prov med 100 poäng. Skillnaden är statistiskt signifikant. Varför kan den ändå vara oviktig i '
                 'praktiken?')


def u_5_549(g):
    har(g, 'En opinionsundersökning ger ett parti 34 % med felmarginalen ±2,5 procentenheter.')
    steg = [li('Lägsta värdet: resultatet minus felmarginalen', mt(r'34-2{,}5=31{,}5')),
            li('Partiets stöd ligger troligen inom intervallet', p('Det lägsta rimliga värdet är 31,5 %.'))]
    return enkel(steg, '31,5 %', 'Felmarginalen ±2,5 procentenheter betyder att det verkliga värdet troligen ligger högst '
                                 '2,5 procentenheter från resultatet. Åt vilket håll ligger det lägsta värdet?',
                 svarEnhet='%')


def u_5_550(g):
    har(g, 'Vilket är det högsta värdet i osäkerhetsintervallet?')
    steg = [li('Högsta värdet: resultatet plus felmarginalen', mt(r'62+4=66')),
            li('Hela intervallet', p('Andelen ligger troligen mellan 58 % och 66 %.'))]
    return enkel(steg, '66 %', 'Ska felmarginalen läggas till eller dras ifrån för att få det högsta värdet?',
                 t='I en undersökning svarar 62 % av eleverna att de äter frukost varje dag. Felmarginalen är ±4 '
                   'procentenheter. Vilket är det högsta värdet i osäkerhetsintervallet?',
                 rättSvar=66, svarEnhet='%')


def u_5_551(g):
    har(g, 'I en undersökning svarar 58 % ja, med felmarginalen ±3 procentenheter.')
    steg = [li(FM, al(r'58-3=55', r'58+3=61')),
            li('Bredden: högsta minus lägsta värdet', mt(r'61-55=6'),
               p('Bredden är alltid två gånger felmarginalen.'))]
    return enkel(steg, '6 procentenheter', 'Bestäm först intervallets lägsta och högsta värde.',
                 svarEnhet='procentenheter')


def u_5_552(g):
    har(g, 'Ett resultat är 12 % med ett osäkerhetsintervall från 10,4 % till 13,6 %.')
    steg = [li('Felmarginalen: avståndet från resultatet till en gräns', al(r'13{,}6-12=1{,}6', r'12-10{,}4=1{,}6'),
               p('Avståndet är lika stort åt båda hållen.'))]
    return enkel(steg, '1,6 procentenheter', 'Hur långt är det från 12 % upp till 13,6 %?',
                 svarEnhet='procentenheter')


def u_5_553(g):
    har(g, 'Hur många gånger större måste stickprovet bli för att felmarginalen ska halveras?')
    steg = [li(ROT, p(r'För att felmarginalen ska halveras måste \(\sqrt n\) bli dubbelt så stort.')),
            li(r'\(\sqrt n\) fördubblas när \(n\) blir fyra gånger så stort', mt(r'\sqrt{4n}=\sqrt4\cdot\sqrt n=2\sqrt n'))]
    return enkel(steg, '4 gånger', r'Vad måste hända med \(\sqrt n\) för att \(\frac{1}{\sqrt n}\) ska halveras?',
                 svarEnhet='gånger')


def u_5_554(g):
    har(g, 'En undersökning med 1')
    steg = [li('Stickprovet blir fyra gånger så stort', mt(r'\frac{4\,000}{1\,000}=4')),
            li(ROT, p(r'\(\sqrt n\) blir \(\sqrt4=2\) gånger så stort, så felmarginalen halveras.')),
            li('Halva felmarginalen', mt(r'\frac{3}{2}=1{,}5'))]
    return enkel(steg, '1,5 procentenheter', svarEnhet='procentenheter')


def u_5_555(g):
    har(g, 'En undersökning visar 47 % med felmarginalen ±4 procentenheter.')
    steg = [li(FM, al(r'47-4=43', r'47+4=51')),
            li('Intervallet innehåller 50 %', p('Andelen kan alltså vara något över hälften. Det är inte säkert att '
                                                'mindre än hälften stöder förslaget.'))]
    return enkel(steg, 'Nej', 'Bestäm osäkerhetsintervallet. Ligger hela intervallet under 50 %?')


def _procent(v):
    """Hårt mellanslag före % i löptext, så att ”60 %” inte bryts på mobilen. Formler rörs inte."""
    if isinstance(v, str):
        return ''.join(d if d.startswith(('\\(', '\\[')) else re.sub(r'(?<=\d) %', '\u00a0%', d)
                       for d in re.split(r'(\\\(.*?\\\)|\\\[.*?\\\])', v))
    if isinstance(v, list):
        return [_procent(x) for x in v]
    if isinstance(v, dict):
        return {k: _procent(x) if k in ('t', 's', 'ledtrad', 'txt', 'kommentar', 'delar') else x for k, x in v.items()}
    return v


def _med_procent(fn):
    return lambda g: _procent(fn(g))


ANDRINGAR = {k: _med_procent(v) for k, v in andringar(globals()).items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
