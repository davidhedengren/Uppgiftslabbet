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

## Öppet: kapitel 2 före talet e

| Område | Kort med e | Kort med ln |
|---|---|---|
| `derivata_exponential` (före `talet_e`) | 41 | 1 |
| `numerisk_derivering` | 9 | 4 |
| `begreppet_derivata` | 1 (2.1254) | 1 (2.1254) |
| `tangenter` | 1 (2.113) | 3, där lösningen skriver \(a^x\ln a\) |
| `talet_e` (före `naturliga_logaritmer`) | – | 8, där lösningen skriver \(D(a^x)=a^x\ln a\) |

`derivata_exponential` är det stora området. Där behöver användaren avgöra om området ska handla om \(a^x\) (som i läroboken, där talet e kommer efteråt) eller om ordningen ska ändras.
