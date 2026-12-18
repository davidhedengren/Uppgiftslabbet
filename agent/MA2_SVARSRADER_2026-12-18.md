# Ma2: svarsrad i alla facit (2026-12-18)

FACITMALL kräver en svarsrad, `<p class="facit-svar"><strong>Svar:</strong> …</p>`, sist i varje facit, och en per
del i facit med deluppgifter. I Ma2 saknade 230 facit och 218 deluppgifter i spelläget (`spelDelar`) svarsraden.
Dessutom hade 1088 svarsrader inte ledet ”Svar:”.

Skript: `tools/ma2-svarsrader-2026-12-18.py`. Test: `tools/ma2-svarsrader-2026-12-18.test.js`.

Ma2-banken blandar kompakta och indenterade kort, så `Kortbyte` kan inte skriva den. Det nya verktyget
`tools/sprak/strangbyte.py` byter i stället varje ändrad textsträng exakt, inom kortets eget JSON-objekt. Därefter
kontrolleras att bara de avsedda korten ändrats.

## Svarsraderna

- 230 facit har fått en handskriven svarsrad som svarar på frågan, med enhet där det behövs.
- Facit med deluppgifter (a, b, c) får en svarsrad i varje del. Övriga flerdelade facit får en rad med a), b) och c).
- Sex facit hade svar i bara några delar (1.55, 2.10, 2.16, 2.41, 4.146 och 4.383). Nu har alla delar ett svar.
  - I 4.146 sammanfattade c-delens svar hela uppgiften. Nu svarar den bara på c.
- 15 facit där ”Svar:” stod i ett vanligt stycke fick klassen `facit-svar`.
- **Deluppgifter i spelläget**:
  - 168 av 218 deluppgifter fick svaret från motsvarande del i huvudfacit. När huvudfacit har en gemensam rad,
    ”a) … b) …”, delades den upp.
  - 50 är skrivna för hand.

## Svarsradens form

- **1088 rader utan ledet ”Svar:”**:
  - De flesta var `<strong>…</strong>`. Andra var `<strong>Svar: …</strong>`.
  - Alla har nu standardformen.
  - Mellanrum mellan delsvar skrivna med `&nbsp;` är vanliga mellanslag.
- **”Se beviset”**: nio gemensamma svarsrader hänvisade till lösningen med ”se beviset”, ”se resonemanget ovan” eller
  ”se förklaringen”. Det gäller 3.419, 3.427, 3.440, 3.442, 3.444, 3.448, 3.454, 3.458 och 3.462. Nu anger raden
  slutsatsen och det avgörande steget.
- **1.25**: ”Svaret är alltså fel.” var en svarsrad mitt i facit. Den är nu ett vanligt stycke.

- **Ostängda svarsrader**: åtta svarsrader saknade `</p>` (4.308, 4.312, 4.314, 4.318 och 4.320, även i
  deluppgifterna). De stängs med `tools/ma2-svarsrad-stangning-2026-12-18.py`, och testet kontrollerar det.

## Struktur

- **Steg utanför sin del**: i 85 facit stod en del av stegen efter `</div>` för sin `facit-del`, ofta efter en del med
  tom arbetsyta. Stegen ligger nu i sin del. Ordningen och texten är oförändrade.
- **Falska deluppgifter**: i sex facit hade en hänvisning brutits ut till en egen del, till exempel ”Satsen i a) ger …”
  eller ”rätvinklig enligt a)”. Därför stod delarna i ordningen a, b, a. Det gällde 2.616, 2.621, 2.622, 2.624, 3.448
  och 3.457. Hänvisningen är nu text i steget igen.
- **2.625**: mellanrubriken ”Den sammanlagda ytan.” var märkt som svarsrad, och stegen den inleder låg i a-delen. Stegen
  hör till b) och ligger nu där.
- Fem facit har en inre `facit-v2` i varje del (2.390, 2.395, 2.413, 2.444 och 5.28). De har redan svarsrader och
  lämnas.

## Innehållsfel och språk

- **2.123 och 2.256**: ”\(x=0,5\)” stod för ”\(x=0\) eller \(x=5\)”. Med decimalkomma läses det som 0,5. Fyra sådana
  rader är rättade.
- **Decimalkomma i formler**: tre facit hade komma utan `{,}`:
  - 2.69 (\(0{,}2\))
  - 2.510 (\(\frac{1{,}09}{1{,}05}\))
  - 1.55 (\(-1{,}5\))
- **1.55**: ”\(9,6,3,0\)” för ”\(x=-2,0,2,4\)” är nu utskrivet med ”och”.
- **Bedömningstext**: ”Kommunikation (1 A-poäng). Eleven använder tydliga beteckningar …” stod sist i facit i 3.511
  och 3.446. Den är borttagen.
- **Ordval**:
  - ”lodrät” har ersatts med ”vertikal” i 1.327 och 4.308.
  - ”vågrät” har ersatts med ”horisontell” i 2.787 och 3.413.

## Kontroller

- 1231 kort är ändrade.
- KaTeX: 12 979 formler i de ändrade korten, inklusive deluppgifterna, ger 0 fel.
- Självrättningskontrollen för Kunskapsgymmet ger 5593 kort och 0 fel, både före och efter ändringen.
- Det nya testet går igenom.
- Fem tester i Ma2-testlistan föll redan före ändringen och faller på samma sätt efter den:
  - `felrapporter-2026-10-22-1541`, som gäller ett Fy2-kort.
  - `granska-svg`.
  - `ma2-medelvarden-2026-11-06`.
  - `matematik-kommunikation`.
  - `sprak-2026-11-17`.
