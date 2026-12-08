# Ma2 logaritmbegreppet: påfyllnad och språkgranskning 2026-12-09

Detta är omgång 12 i den löpande Ma2-påfyllnaden (se `agent/MA2_ANDRAGRADSFUNKTIONER_2026-12-09.md`). Området
`logaritmbegreppet` (Ma2b och Ma2c) hade 42 kort. Nu finns 32 nya kort, 2.1678–2.1709, med `tillagd` ”ma2
logaritmbegreppet 2026-12-09”. Efter omgången har området 74 kort (nivå 1–5: 31/20/13/3/5 räknat på uppgift och
delkort). Nivå 1 var redan väl fylld, så tyngdpunkten ligger på nivå 2–5 och på sammanhang: pH, decibel och antal siffror.

- Byggskript: `tools/bygg-ma2-logaritmbegreppet-2026-12-09.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-logaritmbegreppet-2026-12-09.test.js` i båda repona. Kunskapsgymmets test rättar exakta talsvar (även
  100 000 med mellanslag, \(10^5\) och 1/10), avrundade svar med räknare, dB som enhet, paret av heltal och
  lösningsmängden med appens egna funktioner.
- Svarsformat: talsvar, ett ordnat par (heltalen runt \(\lg350\)), en lösningsmängd (\(x=0\) och \(x=1\)) och fyra flerval.
  Inga kort har `kgInstruktion`. Svar med räknare rättas med appens avrundningsregel, och 2.1706 (\(\lg72\) ur givna
  närmevärden) har toleransen 0,001.
- Åtta kort har miniräknare: närmevärden av \(\lg\) och \(10^x\), decibel med \(\lg3\), pH-kvoten \(10^{1{,}5}\) och
  antal siffror i \(2^{40}\) och \(5^{100}\).

| Nivå | Bestämma logaritmvärden (15) | Logaritm som invers till exponentialfunktion (17) |
|---|---|---|
| 1 | \(\lg10^8\) skrivet ut, \(\lg0{,}000\,01\), \(\lg1\), \(\lg10^{-2{,}5}\), rätt påstående (flerval), pH för tvål | \(\lg x=5\), \(\lg x=-1\), \(10^x=10^9\), vad \(\lg50=x\) betyder (flerval), \(10^{\lg0{,}4}\), \(10^x=10\) |
| 2 | heltal runt \(\lg350\), \(\lg2000\), \(\lg0{,}25+\lg0{,}04\), närmaste värde för \(\lg0{,}05\) (flerval), \(\lg(0{,}01^3)\) | \(10^x=40\), \(\lg x=1{,}2\), \(10^{2x}=1000\), 40 dB mer, \(\lg(2x)=3\) |
| 3 | siffror i \(2^{40}\), \(\lg a-\lg b=2\) (flerval) | tre maskiner på 70 dB, \(\lg(x^2-44)=2\), pH som sjunker från 6,5 till 5,0 |
| 4 | \(\lg72\) ur \(\lg2\) och \(\lg3\) | \(\lg x+\lg(x-15)=2\) med en falsk rot, antal maskiner för 100 dB |
| 5 | siffror i \(5^{100}\) via \(\lg5=1-\lg2\) | \(10^{2x}-11\cdot10^x+10=0\) |

## Äldre kort i området

- **Uppgiftstexter** (`tools/sprak/omskr/ma2_logaritmbegreppet_2026-12-09.py`): 2.186 och 2.216 slutade med ”Endast svar
  krävs.”, som är borttaget. 2.714 skrev ”alltså hur starkt ljuset är” i uppgiften och båda delkorten. Nu står ”det vill
  säga”. ”Bestäm utan räknare” i 2.183, 2.213, 2.497, 2.1101 och 2.1103 står kvar, eftersom det är en del av uppgiften.
- **Elva ledtrådar** (`tools/sprak/led/ma2_logaritmbegreppet_2026-12-09.py`): 2.280, 2.558, 2.1099, 2.1100 och 2.1106 var
  mycket korta, 2.13, 2.181, 2.184 och 2.499 skrev samma mening och 2.500 och 2.752 gav hela omskrivningen.

## Kontroll

- Varje svar räknas om i byggskriptet, bland annat antalet siffror i \(2^{40}\) och \(5^{100}\) med exakta heltal och den
  falska roten i 2.1705. Hjälpmodulen hittade inga svar som redan fanns i området.
- Regelkontrollen gav först två fynd (rubriken ”Jämför exponenterna” saknade formel). Rubriken lyder nu ”Lika baser ger
  lika exponenter: \(10^a=10^b\Rightarrow a=b\)”.
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Kommentaren till fel alternativ \(10^{50}=x\) i 2.1685
  skrevs om, eftersom den första versionen var otydlig.
- De Ma2-tester som faller gjorde det redan före omgångarna.
