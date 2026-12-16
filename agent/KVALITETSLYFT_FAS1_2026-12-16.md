# Kvalitetslyftet fas 1: variantnyckel och kvalitetskontroll (2026-12-16)

Del av `agent/KVALITETSLYFT_2026-12-16.md`. Fasen ändrar inga uppgifter. Den bygger verktyg som hittar
upprepningar och generisk återkoppling, så att fas 3 (slumpning), 4 (återkoppling), 5 (redaktionell granskning)
och 6 (Uppgiftslabbets arbetsflöde) har ett gemensamt underlag.

## Beslut om format

**Variantnyckeln räknas fram ur texten och sparas inte i bankerna.** Skäl:

- bankerna skrivs om parallellt i andra sessioner (språkomskrivningen), och ett sparat fält skulle bli inaktuellt
  vid varje textändring eller kräva att varje session bygger om det;
- Kunskapsgymmet (fas 3) och Uppgiftslabbet (fas 6) laddar redan bankerna och kan räkna nyckeln när de laddas.
  Det tar bara några millisekunder per kort;
- definitionen finns på ett enda ställe, `tools/variantnyckel.js`, som fungerar både i Node och i webbläsaren
  (`window.Variantnyckel`). Fas 3 kopierar filen till Kunskapsgymmet och laddar den med en `<script>`-tagg.

Nyckeln har tre delar, varav två finns nu:

| Del | Var | Innehåll |
|---|---|---|
| mall | `Variantnyckel.nyckel(html)` | `v1-` + hash av textmallen: figurer som `[figur]`, taggar bort, entiteter avkodade, tal som `#` (även `1 200`, `1\,200`, `1{,}5`), gemener, utjämnade mellanrum |
| metod | `u.familj` i banken | delmomentet (finns redan) |
| sammanhang | – | inte byggt; kan bli en nyckel av sammanhangsord (vara/KPI, lån, påse med kulor) i fas 3 om mallen inte räcker |

Kortnivå: `Variantnyckel.spelkort(u)` ger samma kort som Kunskapsgymmets `expandGameTask` (kort-id `8.5c`, kortets
text och träningsnivå). Det kontrolleras mot Kunskapsgymmets kod för alla 33 480 spelbara kort i
`tools/variantnyckel.test.js` (testet hoppas över om `../kunskapsgymmet` saknas). Ändras `expandGameTask` måste
`spelkort` följa med.

Höj `Variantnyckel.VERSION` om normaliseringen ändras, eftersom elevhistorik i fas 3 kan sparas med nyckeln.

## Mallserielistan

`node tools/bygg-mallserier.js` skriver deterministiskt (ingen tidsstämpel):

- `granskning/2026-12-16/mallserier.md` och `.json`: mallserier per bank och område, upprepade inledningar och
  kortserier (Kunskapsgymmets kort med samma nyckel från minst tre olika uppgifter i ett område);
- `granskning/2026-12-16/aterkoppling.md` och `.json`: spelbara flervalskort med generisk eller saknad kommentar.

`--kontroll` jämför filerna med bankerna utan att skriva. Listan är en ögonblicksbild som byggs om vid behov; inget
test kräver att den är aktuell, så språksessioner stoppas inte av den.

### Jämförelse med användarens granskning

Användarens metod (minst tre uppgifter i samma bank och område, minst 90 tecken, ingen tabell eller SVG, tal som
markör) finns som `Variantnyckel.mallserier(bank, {metod: 'anvandare'})`. På commit e864629 (27 664 huvuduppgifter
i Ma1–Ma5 och Fy1–Fy2) ger den **exakt 61 grupper och 203 uppgifter**, samma som användarens siffror. Dagens banker
(efter språkomgången i Ma3c) ger också 61 och 203.

Variantnyckeln hittar 65 grupper med 219 uppgifter, eftersom `1 200` och `1{,}5` räknas som ett tal. Skillnaden är
Ma1 potensfunktioner (2.362–2.365), genomsnittlig förändring (3.503–3.508), ränta (3.514–3.516, 3.518–3.521,
3.522–3.524), Ma2 potensfunktioner (2.1182 …) och Ma3c geometriska summor (4.223, 4.224, 4.297).

| Bank | Mallserier (nyckel) | uppgifter | Kortserier | kort |
|---|---:|---:|---:|---:|
| Ma1 | 26 | 92 | 107 | 512 |
| Ma2 | 1 | 4 | 47 | 195 |
| Ma3c | 23 | 78 | 87 | 299 |
| Ma4 | 0 | 0 | 26 | 132 |
| Ma5 | 7 | 21 | 28 | 93 |
| Fy1 | 4 | 12 | 7 | 21 |
| Fy2 | 4 | 12 | 10 | 31 |
| AI1 | 0 | 0 | 27 | 149 |

Kortserierna är många eftersom korta drillkort (”Lös ekvationen …”) räknas. De är avsiktlig mängdträning; fas 3 ska
sprida dem i passet, inte ta bort dem.

Återkoppling: 73 spelbara Fy1-kort har 150 alternativ med ”Pröva sambandet för de givna villkoren.”, samma som
användarens siffror. Med hela listan av generiska kommentarer är det 93 Fy1-kort (178 felalternativ) och 4 Fy2-kort;
146 Fy1-kort har ”Se förklaringen i facit.” eller ”Rätt.” på rätt svar. Matematikbankerna har inga generiska
kommentarer. I spelbara kort saknar 121 felaktiga alternativ kommentar (Ma1 26, Ma2 15, Ma3c 15, Ma4 15, Ma5 30,
Fy1 3, Fy2 17).

## Nya kontroller i `tools/granska-uppgifter.js`

Alla är INFO och ändrar ingenting. ERROR- och WARNING-siffrorna är oförändrade (1 322 ERROR och 133 WARNING, som
redan fanns före fasen).

| Kod | Antal 2026-12-16 | Regel |
|---|---:|---|
| `TEMPLATE_SERIES` | 65 | mallserie enligt ovan, en per grupp |
| `REPEATED_OPENING` | 29 | samma fyra första ord (matematik som §, tal som #) i minst 8 uppgifter och 20 % av området; inledningar som börjar med en vanlig instruktion (`STANDARDINSTRUKTIONER`: Lös, Beräkna, Bestäm …) räknas inte, och inte heller användarens beslutade inledningar i AI-banken (`BESLUTADE_INLEDNINGAR`: ”Spelträdet/Labyrinten söks igenom med …”) |
| `GENERIC_FEEDBACK` | 147 | kommentar som matchar `GENERISKA_KOMMENTARER` (”Pröva sambandet …”, ”Se/Jämför med förklaringen i facit.”, ”Följ potentialskillnaden …”, ”Kontrollera högerhandsregeln igen.”, ”Kontrollera laddningarnas tecken.”, ”Det är tvärtom.”, ”Rätt.” …) |
| `MISSING_FEEDBACK` | 43 | felaktigt alternativ utan kommentar (en per uppgift) |

Exempel på upprepade inledningar: Ma3c derivata_polynom ”för funktionen § gäller …” 60 av 123, deriverbarhet 38 av
91, kontinuitet 33 av 120; Ma2 andragradsfunktion_graf ”figuren visar grafen till …” 28 av 69; Ma1 amortering ”ett
lån på # …” 23 av 50.

**Inte byggt: orimliga storlekar i modeller.** En deterministisk kontroll skulle behöva veta vad modellen beskriver
(enhet, tidsintervall, rimligt värde), och den enda kandidaten (Ma3c 3.877, dammen som stiger 28,8 m på ett dygn)
hittades genom att räkna. Rimlighet läses för hand i fas 5, med serien som underlag. En senare kontroll kan börja
med uppgifter som anger en förändringshastighet och ett tidsintervall i texten.

## Dokument

- `agent/SPRAKOMSKRIVNING_INSTRUKTION.md`, arbetsgången steg 3: läs 10–15 närliggande uppgifter tillsammans och
  bedöm variationen i hela serien.
- `agent/KVALITETSKONTROLL.md`, nytt avsnitt ”Serien och passet”.

## Tester

- `node --test tools/variantnyckel.test.js` (9 test): normalisering, KPI-fallet, skillnaden mot användarens metod,
  spelkort mot `expandGameTask` för alla banker, kortserier, inledningar, mallserielistan.
- `node --test tools/granska-uppgifter.test.js` (22 test, varav 4 nya): mallserie, inledning, generisk och saknad
  återkoppling, och att de nya koderna aldrig blir ERROR eller WARNING.

Äldre tester som kräver att validatorn inte hittar något i AI-banken (`tools/ai-*.test.js`) har samma resultat
före och efter fasen; deras kända fel fanns redan. Samma gäller `sprak-2026-11-17`, `sprak-toppklass-2026-12-16`,
`rena-uppgifter-2026-11-23`, `ma1-geometri-variation-2026-10-24` och `ma4-kurvor-1116-2026-12-07`.

## Nästa steg

- Pilotprovet är klart (KPI-serien Ma1 och dammserien Ma3c), se `agent/KVALITETSLYFT_PILOT_2026-12-16.md` och
  `tools/kvalitetslyft-pilot-2026-12-16.test.js`. Fas 1 är därmed klar.
- Fas 2 pågår i en annan session (öppen fråga 1 besvarad: direkt för alla).
- Fas 3 kopierar `tools/variantnyckel.js` till Kunskapsgymmet och använder `nyckel(kort.t)` och `familj` i
  slumpningen. Gör om användarens simulering (100 pass, åtta uppgifter, Index nivå 2, Ma1a) före och efter.
- Fas 4 utgår från `granskning/2026-12-16/aterkoppling.md` (Fy1: kopplingar 16 kort, nuklider 13, kärnreaktioner 9,
  sönderfall 8 …).
- Fas 5 utgår från `granskning/2026-12-16/mallserier.md` (59 grupper och 193 uppgifter efter pilotprovet) och
  pilotprovets lärdomar.
