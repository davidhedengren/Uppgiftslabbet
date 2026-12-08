# Ma2 jämföra exponential- och potensfunktioner: påfyllnad och språkgranskning 2026-12-09

Detta är omgång 10 i den löpande Ma2-påfyllnaden (se `agent/MA2_KVADRATKOMPLETTERING_2026-12-09.md`). Området
`jamfora_exponential_potens` (Ma2b och Ma2c) hade 41 kort. Nu finns 32 nya kort, 2.1614–2.1645, med `tillagd` ”ma2
jamfora exp pot 2026-12-09”. Efter omgången har området 73 kort (nivå 1–5: 20/20/18/7/4 räknat på uppgift och
delkort). Tre av de nya korten har en graf och fyra har en tabell i uppgiften.

- Byggskript: `tools/bygg-ma2-jamfora-exp-pot-2026-12-09.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-jamfora-exp-pot-2026-12-09.test.js` i båda repona. Kunskapsgymmets test rättar olikheterna,
  talsvaren (även avrundade), paren i rätt ordning och flervalen med appens egna funktioner.
- Svarsformat: `intervall` för \(1{,}24\lt x\lt16\) (2.1637) och \(0{,}36\lt x\lt9{,}95\) (2.1642) med toleransen
  0,01. Fem kort har två ordnade svar (\(f(3)\) och \(g(3)\), en punkt, \(k\) och \(n\) två gånger, \(f(4)\) och
  \(g(4)\)), elva är flerval och resten är talsvar.
- Tolv kort har miniräknare, sju av dem också GeoGebra. Det gäller kort där man jämför stora potenser, till exempel
  \(2^{59}\) och \(59^{10}\), eller söker skärningspunkter grafiskt.

| Nivå | Klassificera funktionstyp (8) | Jämföra tillväxt och funktionsvärden (15) | Jämföra med grafer och tabeller (9) |
|---|---|---|---|
| 1 | vilken är en potensfunktion, kvadratens area, läkemedel som minskar med 20 %, vilken är en potensekvation, vilken är en exponentialfunktion | \(f(3)\) och \(g(3)\), \(g(10)/f(10)\), plantor efter 3 veckor, \(g(3)-f(3)\) | följare på två konton (tabell), \(x^2\) mot \(2^x\) i tabell, förändringsfaktor ur graf |
| 2 | \(n\) i \(5/x^2\), formel till tabell där \(x\) fördubblas, egenskap hos alla exponentialfunktioner | \(x\) ökar med 4 i \(5\cdot2^x\), \(x\) tredubblas i \(x^3\), första \(x\) med \(2^x\gt x^4\), \(1000x^3\) mot \(1{,}2^x\) (flerval), intäkter som blir lika | skärningspunkt med heltal i graf av \(x^3\) och \(3^x\), \(k\) och \(n\) ur tabell |
| 3 | | två appar, \(x\) ökar med 50 % i \(x^4\), Alis procentresonemang (flerval) | \(2^x\lt x^4\) som olikhet, \(k\) och \(n\) ur \(f(2)\) och \(f(4)\) |
| 4 | | två algoritmer, \(1000n^2\) mot \(2^n\) | \(10x^2\gt2^x\) som olikhet, potens- och exponentialfunktion genom samma två punkter (graf) |
| 5 | | första \(x\) med \(2^x\gt x^{10}\) | största \(n\) med \(2n^3\gt1{,}5^n\) och varför den inte kan gälla igen |

Facit på nivå 3–5 visar en tabell nära skiftet och förklarar med förändringsfaktorer varför exponentialfunktionen
förblir störst efteråt. Inga logaritmer används.

## Äldre kort i området

- **Uppgiftstexter** (`tools/sprak/omskr/ma2_jamfora_exp_pot_2026-12-09.py`): 2.27 och 2.203 skrev ”Bestäm ungefär …”.
  2.203 frågar nu efter det heltal \(n\) där modell B första gången är större, vilket facit redan svarar (\(n=27\)).
- **22 ledtrådar** (`tools/sprak/led/ma2_jamfora_exp_pot_2026-12-09.py`). Många skrev \(x\), \(t\) och \(2x\) utan
  LaTeX. 2.1183, 2.1185 och 2.1186 var mycket korta, 2.800 skrev ”Exponenten x sitter inte i exponenten”, 2.757
  hänvisade till ”ett digitalt verktyg” och 2.204 och 2.456 skrev ”ungefär”.

## Fel som hittades: olikheter i kgInstruktion

Kunskapsgymmet lägger `kgInstruktion` i uppgiftstexten som HTML (`kgInstruktionerIn` i `index.html`). Exemplet ”2<x<5”
tolkades då som början på en HTML-tagg, och resten av instruktionen försvann. Samma fel fanns i 2.1546 från omgång 7
(”-2<k<2”). Alla tre skriver nu `&lt;`, och byggskriptet för omgång 7 är rättat. ”k<2” fungerade redan, eftersom en
siffra efter `<` inte startar en tagg. Testet stoppar nu `<` följt av en bokstav som inte är en känd tagg i alla Ma2-kort.

## Kontroll

- Varje svar räknas om i byggskriptet, till exempel det första heltalet där olikheten gäller och teckenbytet vid
  intervallgränserna. Hjälpmodulen hittade inga svar som redan fanns i området.
- Regelkontrollen gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Kurvetiketterna i 2.1630 och 2.1643 hamnade först
  utanför bilden, eftersom `Plot.text` tar datakoordinater och inte pixlar. Testet kontrollerar nu att texterna ligger
  inne i bilden.
- Kunskapsgymmet godtar 10 som avrundat svar på 10,24 (2.1618), i enlighet med avrundningsbeslutet.
- De Ma2-tester som faller gjorde det redan före omgångarna.
