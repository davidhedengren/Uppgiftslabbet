# Fält som styr hur ett kort visas i Kunskapsgymmet

Översikt, 2026-12-16 (Claude Code, Opus 5.5), efter kvalitetslyftets första dag. Syftet är att man ska kunna förutsäga hur
ett kort ser ut utan att läsa `index.html`. Antal = antal uppgifter (eller delkort) i de åtta bankerna i dag. ”Läses
av” anger var fältet används. Uppgiftslabbet visar bara `t` och `s` på papper; fälten nedan påverkar alltså bara
Kunskapsgymmet, om inget annat står.

Lägg inte till ett nytt specialfält om ett befintligt räcker. Ett nytt fält ska in i den här tabellen, med regel,
antal och var det läses.

## Uppdelning i kort

| Fält | Antal | Vad det gör | Läses av |
|---|---|---|---|
| `spelDelning: "deluppgifter"` + `spelDelar` | 4 324 | Uppgiften blir ett kort per del (a, b, c …), med id:t uppgift + etikett (`5.97a`). | `expandGameTask` |
| `spelIntro` + del `fraga` | 3 349 | Delkortets text, om delen saknar egen `t`: inledning + delens fråga. | `expandGameTask` |
| del `t` | 7 167 | Delkortets hela text. Ersätter `spelIntro` + `fraga`. | `expandGameTask` |
| `spel: false` (uppgift eller del) | – | Visas inte i träningen men finns kvar för läraren och i prov. | `expandGameTask`, urvalet |
| `visaSomDelkort: true` | 196 (AI) | Ett ensamt delkort visas som delkort (med delens alternativ) i stället för som hela uppgiften. | `expandGameTask` |

## Kedjan a → b → c

Delkort i samma uppgift visas som en kedja: den gemensamma början av delarnas `t` (inledning och figur) står en gång
överst, sedan bara det som skiljer. Därför ska alla delkort börja med exakt samma inledning (CLAUDE.md, felrapport
Fy1 2.52).

| Fält | Antal | Vad det gör | Läses av |
|---|---|---|---|
| `kgFristaendeDelar: true` | 36 (AI-banken minimax, Fy1 8.5) | Ingen kedja: varje del är ett eget kort med sin egen `t`. Används när delarna inte bygger på varandra, eller när en del inte behöver inledningens data. | `kedjaSyskon` |
| del `kgFristaende: true` | 0, förberett | En enskild del lyfts ur kedjan; övriga delar är fortfarande en kedja. Delens `t` har bara de data den behöver. Väntar på att fas 2 lämnar `index.html` ([logg](KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md), 23 Fy1-delar). | `kedjaSyskon` (patch) |

## Text som bara Kunskapsgymmet visar

| Fält | Antal | Vad det gör | Läses av |
|---|---|---|---|
| `kgInstruktion` (uppgift och del) | 3 344 + 1 885 | Läggs sist i kortets text som `<p class="kg-instr">`: svarsform, tabellvärden (densitet osv.) och annat som rättningen behöver men papperet inte ska ha. | `kgInstruktionerIn` |
| `alternativ[].kommentar` | 12 251 | Visas efter rättning för valda alternativ och för alla rätta. Den rätta kommentaren ska kunna stå ensam; felkommentaren pekar ut felet ([fas 4](KVALITETSLYFT_FAS4_DUBBLA_2026-12-16.md)). | `kollaAlt` |
| `delfacit` | 15 | Facit per del när huvudfacit `s` gäller hela uppgiften. | lösningsvyn |

## Svar och rättning

| Fält | Antal | Vad det gör |
|---|---|---|
| `svarstyp`, `rättSvar`, `tolerans`, `självrättning` | alla | Grundrättningen. `självrättning: false` = eleven jämför själv med facit. |
| `svarFormat` | 22 201 + 2 681 | Särskilda format (bråk, intervall, talpar, `namnordning` …), som styr både rättning och teckenraden. |
| `svarEnhet` | 9 996 + 2 635 | Enheten visas en gång efter rutan, och svar godtas med och utan enhet. |
| `svarVardesiffror` | 3 373 + 65 | Precision i fysik; ±2 värdesiffror godtas vid korrekt avrundning. |
| `svarEtiketter`, `svarsstruktur`, `antalSvar` | 6 100 / 6 724 / 689 | Flera svarsrutor med egna etiketter, i ordning eller som mängd. |
| `svarTabell`, `rättSvar273` | 58 / 95 | Svar i en tabell, respektive ett andra godtaget svar i gaslagsuppgifter där eleven räknat med 273 i stället för 273,15 vid omvandling till kelvin. |
| `teckentabell` | 56 | Kortet visar en teckentabell att fylla i. |
| `svarVillkor` | 6 | Villkor för format med många rätta svar (”ett bråk i intervallet …”). |
| `manuellKomplettering` | 1 751 + 659 | En del av svaret bedöms av eleven själv efter den automatiska rättningen. |
| `miniräknare`, `geogebra` | nästan alla | Verktygsknappar. GeoGebra innebär alltid miniräknare. |

`visaAlternativ` (1 309 + 1 690) läses av Uppgiftslabbet (bankvyn), inte av Kunskapsgymmet.

## Automatik i koden (inga fält)

Det här händer utan något fält i banken, så det syns inte i uppgiften men påverkar kortet:

- **Graf före tabell** (`grafForeTabell`): står en graf direkt efter en tabell med svarsrutor flyttas den ovanför.
  Stoppas om texten säger ”ovan” eller ”nedan”. Gäller i dag sju Ma1-kort.
- **Svar i tabellens celler** (`kontrolleraTabell`): ”?” i en tabell blir rutor med räknaren ”0 av 5 ifyllda”
  (fas 2). Uppgiftstexten ska därför säga ”fyll i” och inte ”rita av” (Ma1 2.716).
- **Varierat urval** (`passvariation.js`, `tools/variantnyckel.js`): i elevpass, inte prov, undviker urvalet kort
  ur samma mallserie tätt efter varandra (fas 3). Det påverkar ordningen, inte kortet.
- **Flyttade områden** (`migreraFamiljer`, `omrTidigare`/`familjTidigare` och `historisk` i struktur): gamla
  elevresultat följer med när ett område byter namn.

## Tumregler

1. Text för papper står i `t`. Det som bara gäller skärmen hör hemma i `kgInstruktion`, en egen del-`t` eller en
   kommentar, aldrig i `t`.
2. En del som inte behöver inledningens data: `kgFristaende` på delen (när den finns), annars hela uppgiften med
   `kgFristaendeDelar`. Inte för delar vars text visar en annan dels svar.
3. Ett nytt fält kräver kod i Kunskapsgymmet. Det får bara läggas till när ingen annan session arbetar i
   `index.html` (se lägestabellen i [KVALITETSLYFT_2026-12-16.md](KVALITETSLYFT_2026-12-16.md)).
4. Höj `BANK_VERSION` i `index.html` när en synkad bank ändrar hur kort visas. Väntar ändringen på en ledig
   `index.html`, så skriv det i loggen.
