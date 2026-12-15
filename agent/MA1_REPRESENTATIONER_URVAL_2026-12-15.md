# Ma1: Koordinatsystem, formel, värdetabell och graf – rätt innehåll (2026-12-15)

## Uppdrag

Användaren 2026-12-15, med en bild av lärobokens 3115–3123 (3.1 Grafer och funktioner):

> i ma1 i området funktion formel värdetabel och graf är det just nu många uppgifter som handlar om räta linjens
> ekvation i kunskaposgymmet/uppgiftslabbet. Det stämmer inte riktigt, jämför med dessa uppgifter, och gör liknande:
> Ändra de befintliga, eller flytta dem till rätt område.

> jag vill ha många på nivå 1-2. eleverna har mycket svårt för detta

> kan du byta ut de streckade linjerna mot linjer i en annan färg istället?

Lärobokens uppgifter handlar om att växla mellan formel, värdetabell, graf och ord: sätta in ett värde, lösa ut
\(x\) ur ett givet \(y\), fylla i luckor i en värdetabell, läsa av en graf, para ihop en tabell eller graf med en
av fyra formler, rita två grafer och läsa av skärningspunkten, och räkna ut var en graf skär axlarna. Eleven
bestämmer aldrig själv lutning och m-värde. Ma1a-planeringen (VF26A 2627) har lektionen ”Koordinatsystem +
Funktion – formel, värdetabell och graf” och sedan egna lektioner om linjära funktioner.

Skript: `tools/ma1-representationer-urval-2026-12-15.py` (idempotent, `--skriv` sparar).
Test: `tools/ma1-representationer-urval-2026-12-15.test.js`.

## 1. Flyttade uppgifter (38)

Uppgifter där eleven själv måste bestämma linjens formel ur en tabell, en graf, två punkter eller villkor flyttas.
Id, nivå, text och facit är oförändrade. Ma1a har inget område för räta linjens ekvation, så Ma1a-uppgifterna går
till Bestämma en linjär funktion eller Linjära funktioner.

| Till | Delmoment | Uppgifter |
|---|---|---|
| Bestämma en linjär funktion | Linjär funktion från tabell | 2.665, 2.673, 2.678, 2.684, 2.687, 2.737, 2.742, 2.748, 2.756, 2.757, 2.760, 2.762, 2.753, 2.549 (1a); 2.336, 2.66, 2.68, 2.240, 2.338, 2.444 (1b/1c) |
| Bestämma en linjär funktion | Linjär funktion från villkor | 2.708, 2.744, 2.743, 2.751, 2.758, 2.755, 2.763, 2.70 (1a); 2.332, 2.333 (1b/1c) |
| Bestämma en linjär funktion | Linjär funktion från två punkter | 2.761, 2.746 |
| Linjära funktioner | Linjära funktioner i graf och formel | 2.733 (formel ur graf), 2.754 (parallell linje), 2.764 (förflyttad graf), 2.759 |
| Räta linjens ekvation (1b/1c) | Bestämma räta linjens ekvation | 2.17 |
| Räta linjens ekvation (1b/1c) | Linje genom punkt med givet k-värde | 2.447 |

Inget `omrTidigare`/`familjTidigare` sattes. Kunskapsgymmets `migreraFamiljer()` skulle annars, eftersom fler än
20 % av målområdet kommer från representationer, lyfta elevens värde i Bestämma en linjär funktion till värdet i
representationer, och det är en annan färdighet. Historiken räknas ändå om från banken.

Kvar i området med flit: ord till formel och tabell (2.69, som 3116), om en tabell är linjär (2.445), att fortsätta
en tabell med jämna steg (2.501–2.503), fel värde i en tabell (2.688), flervalsuppgifterna formel ↔ graf/tabell
(som 3120–3121) och axelskärningar ur formeln (2.749, som 3123).

## 2. Nya kort på nivå 1–2 (2.765–2.796)

32 uppgifter (37 kort i Kunskapsgymmet) för 1a, 1b och 1c, utan räknare, i områdets befintliga delmoment:

| Delmoment | Uppgifter | Innehåll |
|---|---|---|
| Från formel till värdetabell | 2.765–2.772 | sätta in \(x\) (äpplen, negativt \(x\)), fylla i tabell, \(y=0\) (kakor), lösa ut \(x\) (elektriker), luckor med \(x\) och \(y\) saknade, punkt på grafen (flerval) |
| Från graf till värdetabell | 2.773–2.778 | läsa av (hink, \(y=2\)), axelskärningar i graf, luckor ur graf, \(y=x^2-1\) med två \(x\) för samma \(y\), taxi |
| Från ord till formel | 2.779–2.783 | ”fyra gånger \(x\)”, ”sju mindre än \(x\)”, bio, sparande, duschtank |
| Från tabell till formel | 2.784–2.787 | välj formel till tabell (flerval, en fälla per uppgift på nivå 2) |
| Växla mellan graf och formel | 2.788–2.790 | välj formel till graf, välj graf till formel (tre grafer) |
| Grafer och skärningspunkter | 2.791–2.794 | skärning med \(y\)-axeln, med \(x\)-axeln, två ljus (graf), skärningspunkt ur värdetabell |
| Växla mellan text, graf och tabell | 2.795–2.796 | kannor, cykling a→b→c |

Kort i Kunskapsgymmet (huvuduppgift eller delkort) i området:

| Kurs | Före (nivå 1/2/3/4/5) | Efter |
|---|---|---|
| Ma1a | 38 / 41 / 27 / 11 / 9 | 59 / 49 / 21 / 1 / 3 |
| Ma1c | 22 / 28 / 14 / 5 / 3 | 42 / 35 / 14 / 1 / 3 |

Ma1a har nu 108 kort på nivå 1–2. Nivå 4–5 blev tunna, eftersom nästan alla svåra kort var uppgifter om räta
linjens ekvation. Bestämma en linjär funktion (1a) gick från 1/0 till 10/4 kort på nivå 4/5.

Granskning: alla 37 kort är renderade med fråga, figur, alternativ, ledtråd och facit (delkort för sig) och lästa.
Rättat efter läsningen: axeltalen låg i rutnätet och krockade med linjerna, och axelnamnet ”Tid (min)” klipptes.
Talen står nu utanför rutnätet och långa axelnamn under axeln. Etiketterna i 2.790 låg på linjerna. ”Ange
\(y\)-värdet” i 2.791–2.792 blev en vanlig fråga, och några \(x\) saknade matematikformat. Facit i 2.796 b–c skriver
ut formeln så att delkorten går att lösa för sig. 2.777 b frågar nu efter ett värde (”För vilket annat värde på
\(x\) än \(x=2\) …”), så att huvuduppgiften har lika många svar som delkort. Svaren räknas om i skriptet och testet.

## 3. Heldragna linjer i stället för streckade

Alla grafer i området och i de flyttade uppgifterna är heldragna (21 uppgifter):

- Ma1a 2.671, 2.699, 2.700, 2.704, 2.705, 2.707, 2.719, 2.735, 2.736, 2.747, 2.761: den andra linjen var redan
  blå mot röd, så bara strecket togs bort (även i teckenförklaringen).
- 6.10, 6.11, 6.77, 6.78, 6.79, 6.81, 6.82: den streckade linjen var mörkblå mot en ljusblå. Den blir röd, och
  etiketten följer med. Den prickade gröna i 6.77 blev heldragen. I 6.74, 6.75 och 6.80 togs ett tomt
  `stroke-dasharray` bort.
- 2.705 talade om ”den heldragna” och ”den streckade” grafen i fråga och facit. Nu står det ”den röda” och ”den blå”.
- De nya figurerna 2.790 och 2.793 ritas också heldragna.

Andra områden har fortfarande streckade linjer (80 i banken). De ändrades inte.

## Kontroller

- `node --check`, `git diff --check`, JSON giltig, ingen `<p></p>`.
- Validatorn: ERROR 1322, WARNING 133, INFO 1447 (före 1448). Inga fynd för de nya id:na.
- 80 tester läser Ma1-banken. 24 misslyckas på samma sätt före och efter, med identiska felmeddelanden.
- `tools/ma1a-graf-tabell-formel.test.js` (förmiddagens arbete) kontrollerade att 2.660–2.764 ligger i
  representationer. Den förväntar sig nu de nya områdena för de flyttade uppgifterna.
- Kunskapsgymmets genomgångar (`typuppgifter-ma1.js`) pekar inte på flyttade uppgifter.
