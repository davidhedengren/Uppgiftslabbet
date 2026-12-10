# Ma2 exponentialgraf: påfyllnad 2026-12-10 (omgång 23)

Omgång 23 i den löpande Ma2-påfyllnaden; föregående omgång finns i `agent/MA2_KVADRERINGSREGLERNA_2026-12-09.md`. Användaren
bad om att fortsätta (”fortsätt”) och om att vara noga med alla kontroller efteråt, särskilt figurer, språk och format.

Området `exponentialgraf` (Ma2a/2b/2c, kapitel 2) hade 49 kort. Omgången lägger till 32 nya kort, 2.1902–2.1933, med
`tillagd` ”ma2 exponentialgraf 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 81 kort.
27 av korten har en graf.

## Innehåll

- Läsa av värden, startvärde och förändringsfaktor i grafer, även för negativa \(x\).
- Flerval: avtagande funktion, vilken graf som hör till en formel, formel till en graf, tabell som kan vara exponentiell,
  kortast halveringstid och grafen som närmar sig \(x\)-axeln.
- Fördubblingstid och halveringstid ur graf, procentuell förändring ur två punkter, formel ur graf och punkter.
- Tillämpningar: celler, sönderfall, sparande (Leo och Nora), abonnenter, Lisas felaktiga mittpunktsgissning,
  skärningspunkt mellan en växande och en avtagande graf och konstanten \(D\) ur en skärningspunkt.

## Regler som har följts

- Varje facit har formeln utskriven i en rubrik (exponentialfunktionen, förändringsfaktorn eller sambandet mellan faktor och
  procent). Inga FORBJUDET-ord, ingen `kgInstruktion`, inga upprepade svar i området. Validatorn har inga anmärkningar.
- Miniräknare bara där det behövs: 2.1920, 2.1925, 2.1928, 2.1931 och 2.1933.

## Figurgranskning

Alla kort är renderade och lästa (fråga, figur, ledtråd och facit), och figurerna har granskats igen efter varje ändring.
Byggskriptets graffunktion `gr` gör följande:

- talen på axlarna ritas sist med vit kant, så att ingen kurva täcker dem;
- står y-axeln inne i bilden (negativa \(x\)) får varje tal en vit ruta bakom sig, ritad före kurvorna, så att rutnätet inte
  ser ut som ett minustecken framför talet; talet placeras på den sida av axeln där ingen kurva går, och det tal där kurvan
  korsar axeln utelämnas (grannarna visar skalan);
- axeltexterna (x, y, kr, massa (g) …) har vit kant.

Grafer utan negativa \(x\) börjar vid \(x=0\). Kurvetiketterna (A, B, C, f, g, Leo, Nora) och punktetiketterna är flyttade så
att de inte ligger på någon kurva eller något tal. `granska-svg.js` ger bara varningar för text som ligger på de ljusa
rutnätslinjerna (samma slags varningar som grafkorten i tidigare omgångar) och bakgrundsrektangelns kantnotis.

## Filer

- **Byggskript:** `tools/bygg-ma2-exponentialgraf-2026-12-10.py` (med `tools/ma2_omgang_hjalp.py`), som räknar om svaren.
- **Test:** `tools/ma2-exponentialgraf-2026-12-10.test.js` i båda repona. Uppgiftslabbets test kontrollerar metadata,
  miniräknarflaggor, regler, att figurernas texter står inom bilden, unika svar och räknar om varje svar. Kunskapsgymmets test
  kontrollerar med appens rättningsfunktioner talsvar med och utan enhet, decimaler och bråk, formler, ordnade svar och flerval.
