# AI-banken: språkgranskning för en autentisk kurs (2026-12-23, pågår)

Användaren bad om en genomgång av hela AI-banken: ”känns något ai-genererat eller krystat eller känns det professionellt och
pedagogiskt? … Fortsätt att gå igenom om och om igen så du hittar alla konstigheter.” Det här dokumentet är arbetsloggen.
Uppdatera lägestabellen sist i varje session.

## Arbetssätt

- Maskinella sökningar först (upprepade meningar per fält, n-gram, typiska maskinfraser), sedan läsning område för område.
  Hjälpskripten ligger i sessionens arbetsmapp. Klassiska maskinfraser (”Det är viktigt att”, ”Notera att”, ”returnerar”,
  ”baserat på” …) fanns inte längre, eftersom språkgranskningen 2026-12-02 tog bort dem.
- Det som kändes maskinellt var i stället falsk variation, alltså samma mallmening med utbytta substantiv, sammanhang som
  inte passar talen (negativa poäng i ett kortspel) och mallsyntax (”X är MAX och Y är MIN. Först väljer X.”).
- Varje ändring skrivs för hand per uppgift. Inga heuristiska massändringar. Svar, alternativ och id:n ändras inte.
- Tidigare beslut gäller och ändras inte: Manhattan-notisen efter frågan och sist på arbetsbladet (felrapport 2.92 a),
  ”Spelträdet söks igenom med minimax.” som egen mening, ”Motivera.” på ja/nej-frågorna i 3.57 och 3.73–3.75.
- Texter som byggs av byggkedjan (1.109–1.135, 2.189–2.218) ändras i byggskripten. Ledtrådar i
  `tools/ai_egna_ledtradar.py` ändras där, eftersom nivåskriptet skriver dem till delkorten.

## Omgång 1: sammanhangen i minimaxträden (klar)

`tools/sprak/ai_speltrad_sammanhang_2026-12-23.py`, 76 uppgifter: 3.81–3.140 och tillämpningarna 3.216–3.231.

- Före: ett femtontal mallmeningar där bara substantivet byttes (”Två kusiner/grannar/syskon spelar ett kortspel”, ”En dator
  spelar fyra i rad mot en elev/lärare/världsmästare”), ofta utan att det framgick vem som var MAX. I 3.111–3.140 stod ”MAX:s
  poäng” fast löven är negativa. 3.226, 3.228 och 3.231 var samma uppgift med ”sparare”, ”pensionssparare” och ”nybliven
  sparare”, 3.225 och 3.230 med ”butik” och ”skobutik”, och 3.224 och 3.229 var samma robotfotboll. I 3.218 kostade en
  begagnad bil 5 000 kronor.
- Efter: varje uppgift har ett eget sammanhang med namn eller roller, (MAX) och (MIN) efter spelarna, vem som börjar och vad
  talen betyder. Negativa tal förklaras bara där trädet har negativa löv (poäng minus poäng, vinst eller förlust,
  bedömning där negativt är bra för motspelaren). 3.228–3.231 har nya situationer (odlare och väder, tennis på datorn,
  två elbolag, e-sport), och 3.218 räknar i tiotusentals kronor.
- Facitraden ”Vad värdet betyder” säger vad rotens värde betyder i sammanhanget (”Om båda spelar så bra de kan vinner Agnes
  med 6 poäng.”). I tillämpningarna har ledtrådarnas spelare bytts med sammanhanget (”där väljer vädret”).
- Ledtrådarna i 45 delkort slutade med ”och välj sedan som roten”, som nu är ”och låt sedan roten välja”.
- Skriptet kontrollerar rot, tecken och rotvärde mot figuren. Testet `ai-speltrad-nivaer-2026-11-23` låste mallsyntaxen och
  kontrollerar nu innehållet: vem som är MAX och MIN, vem som börjar och vad talen i löven betyder.

## Omgång 2: alfa–beta och kortare bedömningsmeningar (klar)

Samma skript, nu 175 uppgifter: alfa–beta 3.141–3.215 och tillämpningarna 3.232–3.255 har också fått egna sammanhang.
Tillämpningarna var kopior av 3.216–3.231 (lagerrobot, butik, sparare, drönare, Ada och Bo två gånger var) och har nu
egna situationer, till exempel leveransrobot på sjukhus, kafé, räddningsbåt, antivirusprogram, cyklist och trafikljus.
Facitraden om vad rotens värde betyder i 3.232–3.247 följer med. Alfa–beta-facit nämner annars inga spelare.

Bedömningsmeningen ”Talen i löven är programmets bedömning av ställningen: positiva tal är bra för programmet och negativa
för människan.” är kortad till ”Talen i löven anger hur bra ställningen är för programmet.” (44 träd), så att snittlängden
i kapitlet håller sig under 240 tecken (`ai-speltrad-kortare-2026-12-01`).

## Omgång 3: äldre tillämpningar, avslöjande inledning och ”Varför …? Motivera.” (klar)

- 3.62–3.78 hade samma mallsammanhang efter figuren (”Två spelare turas om i ett enkelt brädspel”, ”MAX:s poäng” med negativa
  löv, ”Ett negativt tal betyder att MAX förlorar” utan negativa löv). Nya sammanhang i samma skript (`NY_FIG`). De 13
  ledtrådar som nämnde de gamla spelarna är ändrade i `tools/ai_egna_ledtradar.py`.
- 3.61 sa i inledningen ”A undersöks först och får värdet 4.” och frågade sedan i a) vilket värde A får. Meningen är borttagen,
  och ledtråden 3.61a pekar nu på A:s löv.
- ”Varför …? Motivera.” säger samma sak två gånger: 0.44, 0.61, 1.114, 1.124, 2.192, 2.199 och 2.201 slutar nu med frågan,
  och 0.43 ”Varför? Motivera.” är ”Förklara varför.”. 1.114, 2.192, 2.199 och 2.201 ändras i `bygg-ai-grafer`, 1.124 i
  `bygg-ai-kostack`, och 0.* med `tools/sprak/omskr/ai_varfor_motivera_2026-12-23.py`. Testet för 2.199–2.205 kräver nu
  högst ett ”Motivera”. 0.63 ”Motivera dina svar.” gäller hela uppgiften och står kvar.
- Några långa sammanhang från omgång 2 är kortade, så att snittet i kapitlet håller sig under 240 tecken.

## Omgång 4: facitrader i alfa–beta, ord i köuppgifterna och pronomen (klar)

- Delkortens och huvudfacits allmänna rad ”Om båda väljer så bra de kan slutar spelet i ett läge som är värt N för MAX.” i
  alfa–beta 3.141–3.190 säger nu vad värdet betyder i uppgiftens sammanhang (`BET_AB2`, 50 uppgifter).
- 1.77–1.82 hade sammanhang med kunder, utskrifter, lådor, meddelanden, webbsidor och ändringar, men stegen och frågorna
  sa ”ta ut en nod” och ”Noden D”. Nu används uppgiftens eget ord överallt, även i alternativ och rättSvar
  (`tools/sprak/ai_ko_sammanhang_2026-12-23.py`). Testet `ai-mangdtraning-2026-11-12` godtar uppgiftens ord.
- Pronomen som gissas från ett namn är borttagna: 1.120 ”Vilken får han?”, 1.130 ”Har hon rätt?” och 2.82 (Lisa).

## Omgång 5: BFS, DFS, prioritetsköer och notation (klar)

- Labyrinter med samma sammanhang som en annan uppgift har fått egna: 1.49 (skolkorridor, inte samma lager som 1.48) och
  1.100–1.103 (majslabyrint, ventilationstrummor, växthus, vrak) i stället för kopior av 1.86–1.89. 1.87 sa ”söker … söker”.
  `tools/sprak/omskr/ai_labyrint_sammanhang_2026-12-23.py`, ledtrådarna i `ai_egna_ledtradar.py`.
- 1.133c ”som mest flest” är ”flest … på en gång” (`bygg-ai-presentation`).
- Prioritetsköerna 2.88–2.91 (tvätteri, tandläkare, laddrobot, vårdcentral) sa ”ta ut en nod” och ”de tre noderna”. De
  har nu uppgiftens eget ord, med samma skript som 1.77–1.82.
- f- och h-värden skrivs f(n) och h(n): 2.72, alternativkommentarer i 2.43, 2.72, 2.87 och 2.98 (`ai_kvalitetslyft.py`)
  och alternativen i 1.98 (`tools/sprak/ai_notation_fhn_2026-12-23.py`).
- Lämnat: labyrintdrillen i DFS (1.41–1.63, 1.87–1.90) ställer samma fyra frågor i olika labyrinter. Det är avsiktlig
  mängdträning, och sammanhangen skiljer sig.

## Omgång 6: A*-labyrinter med kopierade sammanhang och h(n) i 0.64 (klar)

- 26 A*-uppgifter hade samma inledning som en annan uppgift med en annan karta (”En robotdammsugare ska städa hallen.” tre
  gånger, ”En hund springer genom en hinderbana.” tre gånger …). De senare kopiorna har egna sammanhang (gruvrobot,
  sopbil, matbutik, bibliotek, ambulans, dykare, ekorre, traktor, färja, riddare, räv …), och orden i facit, ledtrådar och
  alternativ följer med (”skattkistan” blir ”vraket”). `tools/sprak/ai_astar_sammanhang_2026-12-23.py`; 25 ledtrådar i
  `ai_egna_ledtradar.py`.
- 0.64 ”om h aldrig överskattar” är ”om h(n) aldrig överskattar” i fråga, facit och ledtråd.
- Lämnat: hinkproblemen 0.45–0.48 har samma regeltext. Reglerna måste stå i varje uppgift, och hinkstorlekarna skiljer sig.

## Omgång 7: fler kopierade labyrintsammanhang, sannolikhet till klass (klar)

- 35 labyrinter till delade första mening med en BFS- eller DFS-uppgift (1.83–1.90, 1.108) eller med en annan
  A*-uppgift (girig bäst först 2.173–2.188). De har fått egna sammanhang i samma skript som omgång 6
  (`tools/sprak/ai_astar_sammanhang_2026-12-23.py`, nu 61 labyrinter). 1.87 och 2.153, som omgång 5 och 6 gjorde för
  lika 1.108 och 1.103, har bytts igen. Ord i ledtrådar (`ai_egna_ledtradar.py`) och alternativkommentarer
  (`ai_kvalitetslyft.py`, 2.97b och 2.99b) följer med. Ingen första mening delas längre mellan två labyrinter.
- Logistisk regression 4.132–4.139 och 4.142–4.149 var byggda på två mallar (”Modellen väljer klass 1 om …”,
  ”Sannolikheter för 3 mejl i ordning: … Facit i samma ordning: …”). Varje uppgift har nu en egen avsändare. Klasserna
  har namn som i lärarens presentation (”spam” (1), annars ”inte spam” (0)), och jämförelsen står i en tabell med en rad
  per mejl eller bild. Facit och ledtrådar är omskrivna, svaren är oförändrade. ”Svara med 1 eller 0.” och ”Svara i
  procent.” står i `kgInstruktion`. Tabellens ”Nr” har `white-space:nowrap`, eftersom Kunskapsgymmet annars bryter ordet
  på mobil. `tools/sprak/ai_sannolikhet_klass_2026-12-23.py`; `ai-scen-2026-12-23.test.js` läser tabellen.
- Granskat utan ändring: agenter och miljöer (scenarierna återkommer med flit i jämförelseuppgifterna 0.27–0.37),
  sökproblem, maskininlärningens grunder, klassificeringsmatris, regression, kNN och k-means, neurala nätverk och
  beslutsträd (”bits” och ”facit” är lärarens ord från presentationen med apkorten).

## Omgång 8: sökning efter maskinfraser och enstaka formuleringar (klar)

- Hela banken söktes efter typiska maskinfraser (”notera”, ”observera”, ”det är viktigt”, ”med andra ord”, ”optimal” …),
  upprepade alternativkommentarer och ledtrådar samt tunna facit. Inget mönster hittades, bara enstaka formuleringar.
- 1.23b: alternativet ”Både A och B” heter ”Både noden A och noden B”, som de andra alternativen (”Noden A”), också i
  delkortets facit och i `bygg-ai-pafyllnad2-2026-11-11.py`.
- 4.81: ”Ett mejl har 3 länkar och 2 ”gratis”” blir ”Ett mejl har 3 länkar, och ordet ”gratis” står 2 gånger”, också
  i `tools/ai_ml_modeller.py`.

## Omgång 9: ”tar girig bäst först ut först” (klar)

- Det dubbla ”först” i ”Vilken av rutorna tar girig bäst först ut först?” lät klumpigt. I 2.14, 2.27 och de jämna
  2.174–2.188 frågar båda delarna nu med ”härnäst” (”… tar girig bäst först ut härnäst?”, ”… tar A* ut härnäst?”), som
  2.173–2.187 redan gjorde. `tools/sprak/ai_girig_harnast_2026-12-23.py`; de gamla byggskripten och
  `ai-labyrinter-2026-11-26.test.js` är uppdaterade. Övriga frågemallar i A*-områdena lästes utan anmärkning.

## Omgång 10: allmänna facitrubriker (klar)

- 72 facitsteg hette bara ”Räkna”, ”Jämför”, ”Vägen”, ”Slutsats” eller ”Steg 4”, vilket facitmallen inte tillåter. De har
  fått rubriker för just steget, till exempel ”Stryk återvändsgränderna ur besöksordningen”, ”Följ föräldrarna bakåt
  från målet”, ”Löven som beskärs” och ”Färst broar är inte alltid billigast”. Samma steg byts i huvudfacit och i
  delkortens facit, och stegens text är oförändrad. `tools/sprak/ai_facitrubriker_2026-12-23.py` för de äldre uppgifterna;
  för 1.115–1.135 och 2.195–2.216 står de nya rubrikerna direkt i `bygg-ai-grafer-2026-12-23.py`, som körs i kedjan.

## Omgång 11: fler allmänna rubriker, ledtrådar som ger svaret (klar, 2026-12-24)

- 58 facitsteg till hade rubriker som bara var ett ord eller två utan innehåll (”Resten”, ”Antal”, ”Summera”, ”Lägg ihop”,
  ”Längden”, ”Billigast”, ”Skillnaden”, ”Definitionen”, ”Ordningen”, ”Varför” …). De har fått rubriker för steget, till
  exempel ”Noderna som aldrig tas ut”, ”Rutorna utan lera kostar 1 var” och ”Den billigaste vägen före fällan”.
  `ai_facitrubriker_2026-12-23.py` har nu 130 steg; rubrikerna i 1.127 och 2.196–2.217 står direkt i
  `bygg-ai-grafer-2026-12-23.py` och `bygg-ai-presentation-2026-12-23.py`. 1.91 skrev ”H: 1 noder”, nu ”1 nod” (också
  i `bygg-ai-mangdtraning-2026-11-12.py`).
- Tre ledtrådar gav svaret: 2.87d (”Vilken väg till M ger g(n) = 5?”), 3.58a (”… sämre än 6 när 6 finns?”) och 4.110
  (”Pröva x = 2 och x = 3.”). De pekar nu mot metoden.
- Kontrollerat utan fynd: pappersdelar som avslöjar en tidigare dels svar (bara sammanträffanden med invärden) och
  ledtrådar som innehåller det rätta alternativets text.
- Lämnat med flit: ”Roten” och ”Grenen till A” i spelträdens facit, och ”Räkna stegen” och ”Summera kostnaderna” i
  labyrinterna. Rubrikerna följer trädets eller vägens delar och säger vad steget gör.

## Omgång 12: beslutsträd som figurer, SCEN-uppgifternas återkoppling (klar, 2026-12-25)

- Beslutsträdsområdet hade inga figurer: apträdet i 4.112–4.117 stod som tre numrerade regler och huspristrädet i
  4.118–4.121 som en mening. Båda är nu ritade som träd (frågor i blå rutor, löv i gula, Ja/Nej på grenarna), apträdet
  så som det ser ut i lärarens presentation ”Beslutsträd med apor”. `tools/sprak/ai_beslutstrad_figur_2026-12-25.py`;
  `granska-svg` ger inga fynd för figurerna, och de är kontrollerade i Kunskapsgymmet på mobil. Facitrubrikerna ”Följ
  vägen till fråga 2/3” hänvisade till den gamla numreringen och säger nu vilken fråga det gäller.
- Kommentarerna till rätt svar i 4.112–4.115 var mallmässiga (”Trädet ger det svaret efter 1 fråga.”, ”Du har all
  information fram till och med fråga 1.”) och beskriver nu apans väg.
- 4.142–4.149: rubrikerna ”Svaren med gränsen 50 % (bara högre än 50 % ger ”spam”)” och ”Jämför med den sista kolumnen
  i tabellen” heter ”Bara över 50 % ger ”spam”” och ”Jämför med kolumnen ”Är spam”” (`ai_sannolikhet_klass`).
- Ledtrådar som eleverna ser i Kunskapsgymmet och som var identiska på flera kort (4.112–4.115, 4.118–4.120, 4.134/4.139,
  4.148/4.149) är nu egna för varje kort. Övriga upprepade ledtrådar sitter på huvuduppgifter vars delkort har egna
  ledtrådar, och visas därför inte.
- 0.06 hade två ”Motivera”; b) är nu ”Kan man följa en algoritm utan dator, och i så fall hur?”.
- Test: `tools/ai-scen-2026-12-23.test.js` kräver en figur per beslutsträd och inga hänvisningar till numrerade frågor.

## Omgång 13: facit i kapitel 0, rubriken för beskurna löv (klar, 2026-12-25)

- 17 uppgifter i kapitel 0 utan deluppgifter (0.04, 0.33–0.44, 0.55, 0.56, 0.65, 0.66) hade ändå ett ensamt ”a)” i
  huvudfacit. Ramen är borttagen.
- 0.04: svarsraden citerade Kunskapsgymmets långa alternativtexter (”Instruktionen för att ställa upp …”) i stället för
  orden i pappersfrågan. Nu: ”Uppställd multiplikation, BFS i en labyrint och receptet.”
- 0.33, 0.34, 0.55 och 0.56 har bokstaven i rubriken (”1. Stokastisk: C”), som 0.35–0.37, och 0.55/0.56 har hela
  meningar (”Vägkostnaden är antalet drag.”) i stället för fragment. Samma steglista i huvudfacit och delkort.
  `tools/sprak/ai_kap0_facit_2026-12-25.py`.
- Alfa–beta: rubriken ”Löv som aldrig utvärderas: 2 st” (132 steg) heter ”Två löv utvärderas aldrig”, ”Ett löv …”
  i singular. Antalet i rubriken är kontrollerat mot löven i steget. `tools/sprak/ai_lov_rubrik_2026-12-25.py`, och
  `bygg-ai-speltrad-nivaer-2026-11-23.py` skriver samma rubrik.
- Kontrollerat utan ändring: delkortens frågor (samma frågetyp återkommer i olika uppgifter, som i en lärobok) och
  huvudfacit vars svarsrad är samma mening som det rätta alternativet (öppna frågor, svaret är rimligt på papper).
- Test: `tools/ai-sprak-omgang13-2026-12-25.test.js`.

## Lägestabell

| Område | Läst | Åtgärdat | Kvar |
|---|---|---|---|
| Minimax 3.81–3.140, 3.216–3.231 | papper, facit, ledtrådar | sammanhang, facitrad, ledtrådar | – |
| Alfa–beta 3.141–3.215, 3.232–3.255 | papper, facit | sammanhang, facitrad i tillämpningarna | – |
| Spelträd 3.01–3.80 | papper | 3.61–3.78 | 3.01–3.42 är rena träd utan sammanhang (avsiktligt för grundträning) |
| Agenter och miljöer 0.01–0.44 | papper | 0.43, 0.44 | samma scenariomeningar återkommer i 0.11–0.37 (bedöm) |
| Kö och stack | papper, delkort | 1.77–1.82, 1.120 | – |
| BFS och DFS | papper | 1.49, 1.87, 1.100–1.103, 1.133 | – |
| Prioritetsköer | papper | 2.72, 2.82, 2.88–2.91 | – |
| A* (värden och sökning) | inledningar | 61 kopierade sammanhang (omgång 6–7) | – |
| Viktade vägar | inledningar | 2.100–2.116 | – |
| Maskininlärning | papper och facit | 4.132–4.149 | – |
| Agenter och miljöer | papper | – (granskat) | – |
| Sökproblem | papper | 0.64 | – |
| Övriga områden | maskinell sökning | – | läsa papper, delkort, kommentarer och facit |
