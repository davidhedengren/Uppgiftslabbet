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

## Öppet

| Område | Kort med e | Kort med ln |
|---|---|---|
| `derivata_exponential` (före `talet_e`) | 41 | 1 |
| `talet_e` (före `naturliga_logaritmer`) | – | 8, där lösningen skriver \(D(a^x)=a^x\ln a\). Formeln hör till `derivata_a_x`, som kommer efter `naturliga_logaritmer`. |

Användaren behöver avgöra om `derivata_exponential` ska handla om \(a^x\), som i läroboken där talet e kommer efteråt, eller om ordningen ska ändras.
