# AI: kapitel 2 med Agenter och miljöer (2026-12-01)

Användaren: ”Lägg också till området agenter och miljöer, som handlar lite om definition av algoritm med lite
flervalsuppgifter, men en hel del om miljöbeskrivningar, där man ska klassificera miljöer om de är t.ex.
stokastiska/deterministiska osv. Var kreativ med uppgifter, men här är det lite mängdträning med förståelse som är
viktigt. Kanske någon ’para ihop rätt situation med rätt miljö’ och lite flerval. Detta ska ligga innan Oinformerade
sökningar.” Under arbetet: ”Kapitel 2 är allt detta, agenter, miljöer och sökalgoritmer, kapitel 3 är maskininlärning
sen. Så lägg alla dessa under kapitel 2.” Senare: ”Uppgifter om PEAS eller prestationsmått ska inte vara i detta
kapitel.”

## 1. Ny kapitelindelning

- `strukturai.js`: kapitel 2 ”Agenter, miljöer och sökalgoritmer” med områdena Agenter och miljöer, Köer och stackar,
  BFS, DFS, Prioritetsköer, Heuristik och f-värden, Girig bäst först och A*, Viktade vägar, Minimax och Alfa–beta;
  kapitel 3 Maskininlärning. Tidigare var det fyra kapitel (1 Oinformerad sökning, 2 Informerad sökning,
  3 Spelträd, 4 Maskininlärning).
- Id:na är oförändrade; bara fältet `kap` ändrades (447 uppgifter). Id-prefixet (0.–4.) anger alltså fortfarande det
  gamla kapitlet. `bygg-ai-omgruppering-2026-11-11.py` sätter `kap` efter området och sorterar på kapitel, id-prefix och
  nummer, så ordningen är densamma som förut.
- Byggskript och tester som menade det gamla kapitlet läser nu id-prefixet: `bygg-ai-nivaer` (spelträdsnivåerna och
  maskininlärningens nivåer), `ai_labyrintdidaktik`, `ai_bankredigering`, `sprak/ai_fgh_n.py`, kortningsskripten och
  tolv testfiler. Nivåskriptet behåller byggskriptets nivå för id 0.xx, som för maskininlärningen.
- Kunskapsgymmet sparar elevernas värden per område och delmoment, inte per kapitel, så resultaten följer med. Ett
  kapitelfokus som läraren eller en elev har valt sparas per kapitelnummer och kan behöva väljas om.

## 2. Området Agenter och miljöer (0.01–0.44, 95 delkort)

Byggskript: `tools/bygg-ai-agenter-miljoer-2026-12-01.py` (idempotent, torrkörning utan `--skriv`), därefter
`bygg-ai-omgruppering` och `bygg-ai-nivaer`. Test: `tools/ai-agenter-miljoer-2026-12-01.test.js`.

- **Algoritmer och agenter (0.01–0.10):** vad en algoritm är, om en beskrivning är en algoritm (entydiga steg, tar
  slut), vilka av flera beskrivningar som är algoritmer, indata och utdata för BFS, algoritm och program, vad en agent
  är, sensor och aktuator (robotdammsugare, röstassistent, termostat, lagerrobot) och rationell agent. PEAS och
  prestationsmått är borttagna efter lärarens besked.
- **Miljöns egenskaper (0.11–0.44):** sex egenskapspar (fullt/delvis observerbar, deterministisk/stokastisk,
  episodisk/sekventiell, statisk/dynamisk, diskret/kontinuerlig, en/flera agenter).
  - 16 scenarier med tre egenskaper var (sudoku, självkörande bil, kakkontroll, poker, robotdammsugare, korsord,
    Tetris, memory, Fia, röntgenbilder, drönare, lagerrobotar, skolschema, värmestyrning, robotfotboll, Rubiks kub).
  - 6 listor: ”Vilka av miljöerna A–F är stokastiska?” och en andra egenskap om samma miljöer.
  - 5 ihopparningar: begrepp med förklaring (två) och situation med beskrivning av miljön (tre).
  - 4 jämförelser av två nästan lika miljöer (C): schack med och utan klocka, memory med och utan dolda kort, Fia med
    och utan tärning, rättning och adaptivt prov.
  - 3 resonemang: vilka egenskaper som krävs för att planera allt i förväg (A), varför schack räknas som
    deterministiskt (C) och varför verkliga miljöer är svårare än spel (A).
- Scenarierna frågar bara efter egenskaper som har ett entydigt svar; gränsfallen ligger i jämförelserna och
  resonemangen. Testet kontrollerar att varje miljö klassas lika i scenariot och i listorna.
- Format: flerval (även flera rätta, 0.04 och 0.42), bokstavslistor (`namnmangd`) och ihopparning som ett delkort med
  fyra svarsfält (`flera_delar`, `namnordning`, etiketterna 1–4). Kunskapsgymmets egen rättning (`namnListaRatt`) är
  prövad med versaler, gemener, valfri ordning och ”och”. Uppgiftslabbet har öppna frågor, och klassificeringar har
  ”Motivera.” på papper.
- Nivåer: 85 E, 8 C, 2 A.

## Kontroll

- Alla 24 AI-testfiler och de två felrapporttester som läser AI-banken gröna (168 tester), `granska-uppgifter.js` AI 0/0/0, `node --check`. Byggkedjan ger en byteidentisk bank vid
  omkörning. Alla 44 uppgifter är genomlästa (papperstext, facit, delkort och kommentarer).
- Inte prövat: Kunskapsgymmets riktiga vy med inloggning (webbläsartestet kräver Playwright, som saknas på `Hedav`).
