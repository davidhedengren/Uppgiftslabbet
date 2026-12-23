# AI kapitel 2: påfyllnad i Köer och stackar (2026-12-23)

Användaren valde ”Fyll på Kö och stack”. Området hade 50 kort på nivå 1–2 och inga A-uppgifter, och de flesta
uppgifterna var samma slags körning (lägg in → ta ut) med en ny bild. Tio nya uppgifter, 30 delkort: 24 E, 4 C och 2 A.
Området har nu 74 kort på nivå 1–2 och 2 A-delar.

Byggskript: `tools/bygg-ai-kostack-2026-12-23.py` (torrkörning utan `--skriv`). Kedjan är nu
`bygg-ai-grafer-2026-12-23.py --skriv` → `bygg-ai-kostack-2026-12-23.py --skriv` → `bygg-ai-omgruppering-2026-11-11.py`
→ `bygg-ai-nivaer-2026-11-11.py`, och den ger en byteidentisk bank vid omkörning. Nivåskriptet behåller byggskriptets
nivå för 1.120–1.129. Test: `tools/ai-kostack-2026-12-23.test.js`.

| Id | Delmoment | Sammanhang och representation | Det som tränas |
|---|---|---|---|
| 1.120 | Steg för steg | Pannkakor på en tallrik, figur | Den översta, två uttag efter en ny pannkaka, vilken som äts sist |
| 1.121 | Teori | Tennisrör, stängt och med spärr nertill, figur | Vilken boll kommer först ur varje rör, vilket rör som är en stack |
| 1.122 | Steg för steg | Telefonkö, bara text | Plats i kön när samtal besvaras och nya ringer, samtal före dig |
| 1.123 | Steg för steg | Ett ord vänds med en stack | ROBOT blir TOBOR, vilket ord som blir samma, samma med en FIFO-kö |
| 1.124 | Teori | Kontroll av parenteser | Överst efter tre tecken, var felet i ( [ ) ] hittas (C), varför en stack behövs (A) |
| 1.125 | Steg för steg | Webbläsarens bakåt- och framåtknapp, två stackar | Bakåtstacken, sidan efter två tryck, framåtstacken töms (C) |
| 1.126 | Teori | Budbil med en dörr | Lastordning, paket som måste flyttas, bil med två dörrar = FIFO-kö |
| 1.127 | Steg för steg | En kö byggd av två stackar | UT efter flytten (C), uttagsordningen (C), att det blir en FIFO-kö (A) |
| 1.128 | Teori | Kön i en BFS och stacken i en DFS, två figurer | Nästa uttag i BFS, kön efter två grannar, nästa uttag i DFS |
| 1.129 | Steg för steg | Kassakö i en tabell | Antal i kön, vilken kund som betjänas en viss minut |

- Uppgiftslabbet har öppna frågor, och flervalen finns bara i Kunskapsgymmets delkort, med en kommentar till varje
  felval. Inget alternativ är en ensam bokstav (”Bollen C”, ”Sidan B”). ”Motivera” står högst en gång per uppgift, och
  alla texter håller sig under 540 tecken (`ai-kap1-kortare`).
- Figurer finns där de hjälper (1.120, 1.121, 1.128) och följer bankens figurer för kö och stack (`ai_figurer.box_queue`
  och `box_stack`). Telefonkön, ordet, parenteserna, webbläsaren, budbilen och de två stackarna är text, eftersom det är
  regeln som ska läsas och följas. Kassakön är en tabell.
- Byggskriptet simulerar varje kö och stack och stoppar om ett handskrivet svar skiljer sig. Testet läser noderna ur
  figurerna och tabellen och simulerar igen.
- Efter granskningen i mobilvy fick röret med spärr en ritad spärr, och tabellrubrikerna i 1.129 kortades så att
  ”Minut” inte bryts.
- Kontroll: alla AI-tester gröna, validatorn 0/0/0 utan likhetsfynd för de nya id:na, inga befintliga uppgifter
  ändrade. Kunskapsgymmets rättning: 40 kort utan fel, med rätta och felaktiga svar provade (till exempel ”E, C” och
  ”EC” godtas, ”C, E” underkänns).
