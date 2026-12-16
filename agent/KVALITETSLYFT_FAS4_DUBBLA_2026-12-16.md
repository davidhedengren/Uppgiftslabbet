# Fas 4 · Dubbla förklaringar i flervalskort, 16 december 2026

Användarens finslipning, punkt 1: ”När eleven svarar fel visas ibland nästan samma förklaring under både det
felaktiga och det rätta alternativet.” Claude Code (Opus 5.5), samtidigt som Codex arbetade med Fy2 i en annan fil.

## Princip

Kunskapsgymmet visar kommentaren till det valda felet och till det rätta alternativet. Den rätta kommentaren visas
också när eleven svarar rätt, så den ska kunna stå ensam och behåller hela resonemanget. Felkommentaren säger bara
vad som är fel i just det alternativet och upprepar inte den rätta förklaringen. Där den rätta kommentaren var för
tunn för att stå ensam byggdes den ut i stället (8.547, 8.623, 8.965, 8.300, 8.301).

## Urval

`node tools/bygg-dubbla-forklaringar-lista.js` jämför varje felkommentar med varje rätt kommentar i samma kort och
skriver `granskning/2026-12-16/dubbla-forklaringar.md`. Ett par tas med när kommentarerna delar en hel mening eller
när minst hälften av innehållsorden i den kortare är gemensamma. Listan är heuristisk: före ändringen 86 Fy1-kort,
5 Ma1 och 3 Ma3c. Alla kort i listan är lästa.

**Ändrade, 23 kort och 41 kommentarer, för hand** (`tools/bygg-dubbla-forklaringar-2026-12-16.py`):

- Identiska kommentarer: Fy1 9.197 (alla tre alternativ hade ”Jämför A och Z i reaktionen.”; nu räknas masstal
  och atomnummer, och felen förklaras med vad protonen respektive alfapartikeln skulle ge), 8.623, Ma1 5.97a och 5.97b.
- Felkommentaren upprepade den rätta förklaringen: Fy1 8.76c, 8.942, 9.283, 5.725, 8.46b, 9.56c, 8.126a, 7.11,
  9.33b, 4.1052, 8.547, 8.892, 8.965, 8.949, 8.891, 8.300, 8.301, Ma1 2.656 och Ma3c 1.164.
- Exempel, 8.126a (lampor i serie och parallellt): felvalet ”Krets A” förklarade samma spänningsdelning som det
  rätta alternativet. Nu säger det att seriekopplingen har större total resistans, så batteriet ger mindre ström.
  Eleven får två olika vägar till samma slutsats. 8.76c använder frågans värden (1,0 kΩ mot 100 kΩ).

**Lämnade:**

- Fy1 4.927d–4.958d, 24 nästan likadana kort om resultantens riktning. Felkommentaren (”Kontrollera
  x-komposanten: F_Rx = 20 N är positiv …”) är halva den rätta (”Rätt. F_Rx … och F_Ry …”). Korten är en mallserie,
  och att skriva om 72 kommentarer i samma mönster vore massändring. Föreslås till fas 5 (redaktionell granskning),
  där serien bör slås ihop eller varieras först.
- Övriga fynd (Fy1 44, Ma1 2.647 och 7.799, Ma3c 3.912 och 1.885) är rimliga par: felet pekas ut med ett eget
  skäl, och det rätta förklaras. Några ord är gemensamma eftersom de handlar om samma storheter.

## Kontroller

- Byggskriptet kontrollerar varje gammal kommentar och att bara kommentarer ändras. En ny körning ger 0 ändringar.
- `kg-sjalvrattning-kontroll.cjs`: Fy1 33 kort, Ma1 4, Ma3c 1, 0 fel.
- `kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs` med `KORT` (och `KURS`/`BANKFIL` för Ma1 och Ma3c): alla 23
  kort på mobil och dator, varje felval för sig. Skärmbilder av alla 23 kort är tagna; 9.197, 8.126a och 5.97a
  på mobil är lästa och sparade i `granskning/2026-12-16/fas4/dubbla/`.
- Nytt test `tools/kvalitetslyft-fas4-dubbla-2026-12-16.test.js` (4 tester): inga identiska kommentarer, ingen
  gemensam mening, mindre än 65 % gemensamma ord, rätt kommentar över 40 tecken, stickprov. På den gamla banken
  faller 3 av 4.
- Stickprovet i Ma1-testet från fas 4 (2.656) är uppdaterat till den nya felkommentaren. Fas 4-testerna för Fy1,
  Ma1 och Ma3c, Codex test för korta kommentarer, `bank-facit-flerval` och validatorn går igenom.
- Bankerna är synkade till Kunskapsgymmet. `BANK_VERSION` är inte höjd, eftersom fas 2 arbetar i `index.html`;
  den höjs tillsammans med de fristående delkorten.
