# Svarsrader på övningsblad, 2026-12-15

## Svarsrutor på övningsblad, 2026-12-16

Standardvalet för bladet sparas i `settings.answerBoxes`. Äldre dokument behåller svarsrader. Vid automatisk placering ger rutor 1 cm för korta svar och 2,5 cm för förklaringar. Frågor där eleven svarar direkt i en tabell eller figur följer samma undantag som för linjer. Egna val för enskilda frågor har företräde. För `typ: "ruta"` räknar `rader` halva centimeter, precis som för rutnät. PDF har en hel ram och Word har en redigerbar tabellcell med vald minimihöjd.

## Anpassa svarsytan för enskilda frågor

Aktivera **Svarsytor** i bladfoten eller i **Redigera övningsblad**. Välj **Svarsrader** eller **Svarsrutor** som standard för bladet. Klicka på en svarsrad eller välj **Anpassa svar** och markera uppgiften eller deluppgiften i listan. Listan visar även dolda rader och frågor som normalt besvaras i en figur eller tabell.

* **Automatiskt** återställer standardvalet.
* **Kort svar** ger en svarslinje med eventuell enhet. Den placeras intill korta frågor där det finns plats.
* **Svarsruta** ger en tom ram med justerbar höjd från 1 till 8 cm i steg om 0,5 cm. En ruta på 1 cm är avsedd för korta svar och har plats för en enhet. Högre rutor använder hela bredden.
* **Skrivlinjer** ger 1–8 rader för exempelvis en förklaring.
* **Rutnät och svar** ger en 1–8 cm hög yta med 5 mm stora rutor vid utskrift i full skala. Svarslinjen med eventuell enhet ligger nedanför.
* **Ingen svarsyta** tar bort svarsytan för just den frågan.

Läraren kan använda samma val för samtliga delar i en huvuduppgift, även om delarna har grupperats manuellt. Inställningarna lagras i dokumentkopians `_svarsytor` per delfråga i ordningsföljd. När svarsrader stängs av finns inställningarna kvar. Prov och facit använder dem aldrig. PDF använder kantlinjer som fungerar utan bakgrundsgrafik. Word får redigerbara tabellceller för rutnätet.

Kontrollerna i `tools/svarsrader-2026-12-15.browser.cjs` omfattar bland annat gruppering, olika val för a och b, återställning av dolda rader, sparande, enheter och prov. Export av rutnät kontrollerades i PDF och i Word-filens XML.

## Uppdatering 2026-12-16 · Delrubriker och utskrift

I **Redigera övningsblad** kan läraren nu välja **Delrubrik**, ange före vilken uppgift rubriken ska stå och skriva sin text. Det finns också en knapp på varje huvuduppgift. Klicka på en rubrik för att ändra eller ta bort den. En rubrik ger varken uppgiftsnummer eller poäng.

Rubriken sparas som `_delrubrik` på dokumentets kopia av den första uppgiften i avsnittet. Om uppgiften flyttas följer rubriken med. Om den tas bort går rubriken vidare till nästa uppgift om denna saknar egen rubrik. En grupp med deluppgifter har bara en rubrik. PDF, Word och facit visar samma avsnitt. Prov använder fortsatt sina provdelar.

Övningsbladets huvud visar titel och eventuell klass. Kurs, datum och automatiskt antal uppgifter skrivs inte ut. Antalet finns kvar i redigeringsvyn och den valfria totalpoängen kan fortfarande visas. **Svarsrader** kan ändras både där och i bladfoten. Korta delfrågor i egna stycken får en linje bredvid frågan när de ryms. Längre frågor får linjen under texten och förklaringar får två skrivlinjer. I 2.716 ger svarsläget plats att fylla i tabellen direkt. Utan svarsrader är uppgiftens instruktion och frågetecken kvar.

I PDF används A4, diskreta heldragna skiljelinjer och 48 mm svarslinjer i normalläget. Word använder tabblägen och skrivlinjer. Sidbrytningar kan skilja sig mellan programmen. I redigeringsläget uppskattas sidbrytningar för hela uppgifter som ryms på en sida.

Kontrollerna omfattade 40 tester för dokument, grupper, val och export samt webbläsartester för matematik och fysik. I Chromium gav samma prov med facit, med och utan svarsrader, 11 visuellt identiska sidor före och efter ändringen. DOCX kontrollerades genom att läsa rubriker, ordning, tabblägen och facit i den exporterade filen.

## Ursprunglig utformning 2026-12-15

Läraren ville kunna skriva ut traditionella övningsblad där eleven bara fyller i svaret. Bladen är främst
för Ma1a och för svaga elever som inte tycker om matte, men valet ska gå att använda i alla kurser. Eleverna
skriver på papper. Bladet ska vara luftigt och kännas som ett riktigt övningsblad.

## Så fungerar det

Valet heter **Svarsrader** och ligger i bladfoten bredvid *Hjälpmedelssymbol*. Det sparas med dokumentet
(`answerLines` i `sparInstallningar`). Valet påverkar PDF:en (`bladHTML`), förhandsvisningen under *Redigera* och
Word-exporten. Banken och uppgiftstexterna ändras inte: svarsraderna läggs bara till i utskriften
(`svarsraderHTML(html, x)` i `index.html`). Utan valet blir bladet byte för byte detsamma som tidigare (kontrollerat
med 400 Ma1-uppgifter, övningsblad med facit och prov).

### Var svaret hamnar

| Uppgiftens form | Svar |
|---|---|
| ”Fyll i / Gör klart värdetabellen” | ingen svarslinje; eleven skriver i tabellen, som får större rutor |
| Lista med korta deluppgifter (`div.deluppgifter`, t.ex. Ma1 0.02) | ruta på samma rad som uttrycket, rutorna i en kolumn |
| Långa deluppgifter, eller deluppgift med figur (Ma1 0.105) | ruta under delen, till höger |
| a), b), c) i stycken eller med `<br>` emellan (Ma1 1.02, Ma3c 1.15) | ruta efter varje del, före nästa del |
| Numrerad lista `<ol>` där bokstäverna kommer från stilmallen (Fysik 2.2, 3.4) | ruta under varje del |
| a), b) inne i löptexten (”Bestäm exakt a) cos 120°, b) sin 120°”) | märkta rutor ”a) Svar:”, ”b) Svar:” sist |
| En kort fråga (under 45 tecken) | ruta på samma rad |
| Övriga frågor | ruta under uppgiften, med cirka 14 mm plats att räkna ovanför |
| Förklara, motivera, beskriv, varför (hela ord, så att ”Vilken formel beskriver …” får en ruta), eller hela uppgiften av typen resonemang | två skrivlinjer över hela bredden, den första märkt ”Svar:” (”… med en formel” ger en vanlig svarslinje) |
| ”Sätt ut …”, ”Markera …”, ”Pricka in …” | ingen svarsrad; eleven svarar i figuren |
| ”Rita grafen …”, ”Rita linjen …” utan frågetecken | ingen svarsrad; eleven ritar i rutnätet (2.797–2.804, c i 2.727) |

Enheten skrivs efter rutan när banken anger den för just den delen (`svarEnhet` som sträng för en fråga, som lista
per del, eller `spelDelar[j].svarEnhet`). En enhet som sträng skrivs inte ut när uppgiften har flera delar, eftersom
den då kan gälla bara en av dem.

Svarstypen `figur` styr inte svarsraden, eftersom den även används för ”bestäm” och ”beskriv”.

### Utseende (PDF)

- Större text (12,5 pt) och mer luft mellan uppgifterna.
- Prickade linjer mellan deluppgifterna och streckade linjer mellan uppgifterna.
- Uppgiftsnumret står i fetstil som vanligt (”1.”), utan ring (användarbeslut 2026-12-15).
- Fältet ”Namn: ____” står i bladets huvud. Kursnamn och datum skrivs inte ut (användarbeslut 2026-12-15); klassen står
  kvar om den är ifylld.
- Svaret skrivs på en linje, 46 mm lång, med ”Svar:” i fetstil framför. Linjen ersatte en ruta med rundade hörn
  (användarbeslut 2026-12-15). Ordet ”ruta” i tabellen ovan betyder svarslinjen.
- Allt ritas med ramar och linjer, inte bakgrundsfärg, eftersom webbläsaren normalt inte skriver ut bakgrundsgrafik.

I Word, som inte läser utskriftens CSS, blir svaret en skrivlinje av understreck. Där plattas `<ol>`-listan till
stycken och en tom rad sätts före varje svar, så att varje svar blir ett eget stycke.

## Kontroller

- `svarsraderHTML` på alla uppgifter i de sju kursbankerna (27 542 uppgifter): inga fel.
- Antalet svarsrader är minst lika stort som antalet a), b), c) eller `<li>` i texten, utom i två uppgifter med
  ovanlig uppställning (Fy1 9.51 och Ma5 4.487). De får en rad mindre.
- PDF och Word är renderade och granskade för Ma1 och Fy1. Testerna har kört med deluppgifter som läraren själv
  satt ihop till a), b), c), med flerval och med figurer.
- Regressionstester:
  - `tools/svarsrader-2026-12-15.test.js` (statiskt);
  - `tools/svarsrader-2026-12-15.browser.cjs` (Playwright: Ma1 och Fy1, antal rutor, enheter, inget ändrat utan valet).
