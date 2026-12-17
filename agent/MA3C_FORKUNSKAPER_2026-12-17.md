# Ma3c: bara det som eleverna redan har gått igenom (2026-12-17, Claude Code/Opus 5.5)

Det här är en uppföljning av användarens beslut om gränsvärde samma dag:
- ”vi behöver inte blanda in höger- och vänstergränsvärde alls i detta skede, det kommer inte förrän man pratar om deriverbarhet”
- ”talet e har vi heller inte gått igenom vid detta skede”

Samma princip gäller derivata, som införs i kapitel 2, och naturliga logaritmer. Ordningen följer `strukturmato1.js` och lärarens planering:
- Kapitel 1 slutar med `tangent_sekant`, `gransvarde` och `kontinuitet`.
- Kapitel 2 börjar med `andringskvoter`. Därefter kommer bland annat `derivata_exponential`, `talet_e`, `naturliga_logaritmer` och `derivata_a_x`.
- `deriverbarhet` ligger i kapitel 3.

## Kapitel 1 (klart)

Sökningen gav 36 kort i kapitel 1. Ändringarna är gjorda med `tools/mato1-kap1-forkunskaper-2026-12-17.py`, och alla svar är oförändrade.

- **Kontinuitet, 23 kort.** Lösningarna, ledtrådarna och alternativen skrev \(\lim_{x\to a^-}\), \(\lim_{x\to a^+}\) eller ”vänster- och högergränsvärdet”. Nu säger de som läroboken: i skarven \(x=c\) ska båda uttrycken ge samma värde.
  - Exempel: rubriken i 1.1605 var ”Gränsvärdet finns när \(\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)\)” med \(\lim_{x\to-1^-}(ax-2)=-a-2\). Nu är den ”I skarven \(x=-1\) ska båda uttrycken ge samma värde” med \(a\cdot(-1)-2=-a-2\) och \((-1)^2+6=7\).
  - Ledtrådarna i 1.121 och 1.157 handlade om styckvisa funktioner fast uppgifterna inte gör det. De hjälper nu till med själva uppgiften.
  - Flervalet i 1.484 har alternativ utan vänster- och högergränsvärden. Det rätta alternativet står fortfarande som nummer två.
- **Derivata före kapitel 2, 12 kort.**
  - Sekantens lutning i 1.261 räknas nu ut som \(\frac{f(1+h)-f(1)}{h}=1+3h+h^2\to1\), i stället för med \(f'(x)=3x^2-2\).
  - Tangentens lutning i 1.865 och 1.981 tas fram med en sekant som krymper.
  - Frågan i 1.866 var ”Bestäm \(f'(2)\)”. Nu är den ”Hur stor är kurvans lutning i P?”.
  - I 1.827 och 1.982 är kontrollen med derivatan borttagen, och i 1.226 och 1.984 står ingen beteckning \(f'\).
  - I 3.33 visas dubbelroten genom faktorisering, \(p(x)=(x-1)^2(x+3)\), i stället för med \(p'(1)=0\).
  - I 1.246 ses extrempunkterna i grafen i stället för med derivatan.
  - Ledtråden i 1.171 handlade om derivata och andraderivata, men uppgiften gäller en parabel i vertexform.
- **e och ln i funktioner, 3 kort.**
  - 1.430 och 1.434 får \(0{,}6^t\) och \(0{,}97^t\), samma modeller som 1.431 och 1.435 i gransvarde.
  - 1.273 löses med lg (från Ma2) i stället för ln, och lösningen har fått rubriker.

## Kontroll

- `tools/mato1-forkunskaper-2026-12-17.test.js` kontrollerar att kapitel 1 inte innehåller e, ln, derivata eller vänster- och högergränsvärden, och att svaren är kvar. Testet underkänner den gamla banken.
- Alla 155 testfiler som läser `uppgiftermato1.js` ger samma resultat som innan, och de nio fel som fanns redan före ändringen gäller inte dessa kort.
- Alla 499 formler i de ändrade korten går att rendera med KaTeX. 1.261, 3.33, 1.484 och 1.1605 är renderade och genomlästa.
- Rättningskontrollen i Kunskapsgymmet gick igenom: 5909 kort, inga fel.

## Kapitel 2 före derivata_exponential (klart)

`tools/mato1-kap2-forkunskaper-2026-12-17.py` hanterar 17 kort.

- **Sex kort flyttas oförändrade** till det område där innehållet gås igenom. Nivåerna är kvar, och `omrTidigare` sparar det gamla området.
  - 2.113 (tangent till \(e^x\)) går till `talet_e`.
  - 2.323 (för vilket \(a\) sammanfaller \(a^x\) med sin derivata, alltså definitionen av e) går till `talet_e`. Lösningen använder nu en glidare i stället för \(\ln a=1\), eftersom `talet_e` kommer före `naturliga_logaritmer`.
  - 2.118, 2.209 och 2.255 (tangenter till \(2^x\), \(3^x\) och \(4^x\) med \(a^x\ln a\)) går till `derivata_a_x`.
  - 2.1254 (två bakterieodlingar med e och ln) går till `exp_tillampningar`.
- **Elva kort i numerisk_derivering skrivs om.** Där deriverar det digitala verktyget, så korten passar i området. Modellerna med \(e^{kx}\) får en bas \(a\), till exempel \(1200\cdot1{,}08^t\) för 8 % tillväxt per år. Lösningarna läser derivatan i verktyget eller kontrollerar med en ändringskvot i stället för med deriveringsregler och ln. Svaren är räknade på nytt med exakta värden:

| Kort | Före | Efter | Svar |
|---|---|---|---|
| 2.321 | \(1200e^{0{,}08t}\) | \(1200\cdot1{,}08^t\) | 5,6 år → 6,3 år |
| 2.333 | \(e^{2x/5}\) | \(1{,}5^x\) | 1,328 → 1,368 |
| 2.363 | \(-x+e^{0{,}35x}\) | \(-x+1{,}4^x\) | största 2,51, minsta −0,27 |
| 2.373 | \(-2x+e^{0{,}25x}\) | \(-2x+1{,}28^x\) | största 4,61, minsta −8,79 (ledtråden handlade om absolutbelopp) |
| 2.713 | \(e^x-2x\) | \(3^x-2x\) | 0,69 → 0,55 |
| 2.1278 | \(e^x-3x\) | \(2^x-3x\) | (1,10; −0,30) → (2,11; −2,01) |
| 2.1306 | \(50e^{-0{,}2t}\) | \(50\cdot0{,}82^t\) | −3,68 (oförändrat) |
| 2.1847 | \(2000e^{0{,}03t}\) | \(2000\cdot1{,}03^t\) | 81 → 79 |
| 2.1850 | \(e^{0{,}25x}\) | \(1{,}5^x\) | −2 → −0,47 |
| 2.332 och 2.346 | \(3^x\) | samma | verktygets utskrift med ln är borttagen |

`mato1-forkunskaper-2026-12-17` kontrollerar nu också kapitel 2 fram till `derivata_exponential`, flyttarna och de nya svaren. Sex äldre tester räknade om e-modellerna eller låste området för 2.1254. De räknar nu med de nya modellerna:
- `felrapporter-2026-10-16-1919` och `felrapporter-2026-10-17`
- `ma3-derivatabegrepp-c-2026-10-25`
- `ma3-niva3-tunna-2026-10-26`
- `ma3-numerisk-derivering-2-2026-12-10`
- `mangdtraning-omraden-2026-12-04`

Alla 156 testfiler ger samma resultat som innan. `ma3-polynomekvationer-2026-12-07` tar två minuter och når sviterns tidsgräns. Körd ensam går den igenom (4 av 4).

Rättningskontrollen gick igenom: 5909 kort, inga fel. 2.363, 2.1278, 2.1850 och 2.321 är renderade och genomlästa.

## Kapitel 2: derivata_exponential och talet_e (klart)

Användaren 2026-12-17: ”a^x, e flyttas”. `derivata_exponential` handlar om \(a^x\) och om att derivatan är proportionell mot funktionsvärdet, som i läroboken. Talet e kommer i `talet_e` och ln i `naturliga_logaritmer`. Skript: `tools/mato1-exponential-ordning-2026-12-17.py` och `tools/bygg-mato1-derivata-exponential-ax-2026-12-17.py`.

| Från | Till | Kort |
|---|---|---|
| `derivata_exponential` | `talet_e` (familjerna Derivera e^kx och Talet e i grafer och modeller) | 33 kort som deriverar eller tolkar \(e^{kx}\) utan ln |
| `derivata_exponential` | `naturliga_logaritmer` | 2.1123, 2.1624, 2.1630 och 2.1633, som löser en e-ekvation med ln |
| `derivata_exponential` | `exp_tillampningar` | 2.820, 2.1122, 2.1623 och 2.1631, modeller som löses med ln |
| `derivata_exponential` | `derivata_a_x` (Skriva a^x med basen e) | 2.1627 |
| `talet_e` | `derivata_a_x` | 2.56, 2.159, 2.169, 2.174, 2.179, 2.224, 2.229, 2.547 och 2.1199, som använder \(D(a^x)=a^x\ln a\) |
| `talet_e` | `naturliga_logaritmer` | 2.541, 2.826, 2.1198, 2.1283, 2.1284, 2.1486, 2.1499 och 2.1504, som löser \(e^{kx}=c\) med ln |

Nivåerna och svaren är oförändrade. `omrTidigare` och `familjTidigare` sparar det gamla området.

Ändrat på plats:
- 2.1605 (flerval, nivå 1): rätt alternativ är nu \(4\cdot0{,}5^x\), och distraktorn \(e^x+1\) är nu \(2^x+1\). Det rätta alternativet är fortfarande tredje.
- 2.1479 och 2.427 (`talet_e`): den onödiga ln-raden i lösningen är borttagen.
- 2.821 (`andringskvoter`): den momentana förändringen beräknas med en ändringskvot över ett litet intervall i stället för med \(a^x\ln a\).
- 2.318 (`numerisk_derivering`): lutningen läses i verktyget, och formeln \(2^x\ln2\) är borttagen.

Efter flytten fanns 52 kort i `derivata_exponential`, med bara 8 på nivå 3 och 1 på nivå 4. Åtta nya kort (2.1922–2.1929) använder \(f'(x)=k\cdot f(x)\) med \(k=f'(0)/f(0)\) från en räknare eller en graf: tre på nivå 3, tre på nivå 4 och två på nivå 5. Ett kort på nivå 5 löser en ekvation med lg (Ma2).

| Område | Kort | Nivå 1–5 |
|---|---|---|
| `derivata_exponential` | 60 | 25 / 18 / 11 / 4 / 2 |
| `talet_e` | 98 | 18 / 51 / 20 / 6 / 3 |
| `naturliga_logaritmer` | 94 | 25 / 29 / 27 / 10 / 3 |
| `derivata_a_x` | 116 | 26 / 45 / 28 / 16 / 1 |
| `exp_tillampningar` | 94 | 16 / 32 / 26 / 12 / 8 |

Kontroll:
- `tools/mato1-forkunskaper-2026-12-17.test.js` har nu 12 tester. Det kontrollerar att `derivata_exponential` saknar e och ln, att `talet_e` saknar ln, att korten ligger i rätt område och att de nya svaren stämmer.
- Sex äldre tester godtar ett flyttat kort via `omrTidigare`.
- Hela mato1-sviten ger bara de kända felen.
- Rättningskontrollen ger 5917 kort och 0 fel. KaTeX ger 0 fel.

## Kapitel 2–3: andraderivata, primitiva funktioner och integraler (klart)

Samma princip i resten av derivata- och integraldelen. Skript: `tools/mato1-kap3-forkunskaper-2026-12-17.py`.

| Innehåll | Från | Till | Kort |
|---|---|---|---|
| \(f''\) | begreppet_derivata, numerisk_derivering, derivata_potens, talet_e | `andraderivatan` | 2.226, 2.344, 2.345, 2.346, 2.1229, 2.1200 |
| f bestäms ur f′ och ett startvärde | extrempunkter | `primitiva_villkor` | 2.378, 3.25, 3.67, 3.340 |
| Area beräknad med integral | extrempunkter, extremvarde_modellering | `integralberakning` | 3.775, 3.234 |
| Förändringen i f som area under f′ | derivatan_och_grafen | `integral_area` | 3.1243 |
| Bestämda integraler och huvudsatsen | primitiva_villkor | `integralberakning` | 3.186, 5.11, 3.1199 |

Ändrat på plats:
- `primitiva` 3.283, 3.618, 3.620 och 3.622 har inget integraltecken. Lösningen använder potensregeln baklänges, ”\(x^n\) ger \(\frac{x^{n+1}}{n+1}\)”. 3.618–3.622 har fått rubriker och en svarsrad.
- `derivatan_och_grafen` 3.31, 3.233 och 3.416 och `derivata_potens` 2.1544 nämner inte längre ordet primitiv. Där står till exempel ”funktioner med samma derivata skiljer sig bara med en konstant”.
- 5.11 hade `omrTidigare` som sträng. Nu är det en lista; KG läser båda formerna via `lista()`.

Kontroll:
- `tools/mato1-forkunskaper-2026-12-17.test.js` har 16 tester. De kontrollerar att ingen andraderivata förekommer före `andraderivatan`, ingen primitiv funktion före `primitiva` och ingen integral före `integral_area`.
- Sex äldre tester godtar ett flyttat kort via `omrTidigare`.
- Rättningskontrollen ger 5917 kort och 0 fel. KaTeX ger 0 fel.
