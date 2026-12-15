# Svarsrader på övningsblad, 2026-12-15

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
