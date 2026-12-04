# Miniräknare och GeoGebra i Ma 1–5

Alla 15 866 huvuduppgifter och 5 315 lagrade delkort i Uppgiftslabbets fem matematikbanker ingår. I granskningsgrenen har 354 uppgifter fått en ändring på huvuduppgiften, ett delkort eller båda. Sammanlagt har 574 behörigheter ändrats. Det motsvarar 348 huvuduppgifter och 226 delkort. En rad avser båda verktygstaggarna tillsammans.

[Ladda ner arbetsboken med samtliga uppgifter och delkort](Granskning.xlsx?raw=1) · [Läs de ändrade behörigheterna per ID](beslut.json)

| Kurs | Huvuduppgifter | Delkort | Ändrade | Ytterligare ändringsförslag | Öppna |
|---|---:|---:|---:|---:|---:|
| Ma 1 | 5 123 | 1 508 | 80 | 565 | 138 |
| Ma 2 | 3 366 | 869 | 42 | 576 | 1 247 |
| Ma 3 | 3 423 | 561 | 79 | 1 069 | 767 |
| Ma 4 | 2 251 | 1 772 | 291 | 937 | 999 |
| Ma 5 | 1 703 | 605 | 82 | 409 | 485 |
| **Totalt** | **15 866** | **5 315** | **574** | **3 556** | **3 636** |

## Vad har ändrats?

- **101** huvuduppgifter eller delkort fick vanlig miniräknare. I Ma 1 uppgift 6.451 behöver eleven exempelvis räkna ut vad ett kalkylblad visar efter multiplikationen 12 · 35. I Ma 5 uppgift 1.136 väljer eleven själv hur köordningarna ska räknas. Räknaren får användas för att få fram antalet.
- **36** fick även GeoGebra. I Ma 3 uppgift 3.461 ska eleven beräkna en integral där integranden innehåller exp(−x²). I 3.431 kan eleven välja numerisk integrering för en flödesmodell, precis som i facit.
- **434** fick båda verktygen avstängda. Det gäller till exempel Ma 1 uppgift 1.900 där eleven ska förenkla 3x + 5x. De flesta ändringarna i denna grupp gäller kort med en enda uppmaning att derivera, faktorisera eller förenkla ett uttryck med små koefficienter.
- **3** behöll vanlig miniräknare och fick GeoGebra avstängt.
- Delkorten kan ha olika behörigheter. I Ma 1 uppgift 1.1835 räcker tabellkunskap för 5 · 8 i a, medan b och c innehåller tvåsiffriga produkter. I Ma 3 uppgift 3.466 får eleven först resonera utan verktyg och sedan använda GeoGebra för integralen.

## Jämförelse med frisläppta nationella prov

I Ma 3c VT 2022, del B uppgift 3, uppskattar eleven en derivata ur en given figur utan digitala verktyg. I del D uppgift 19 ska eleven bestämma en derivata med digitalt verktyg. I del D uppgift 27 används en modell för en mopeds bensinförbrukning. Samma problem finns i bankens Ma 3 uppgift 3.729. Där har GeoGebra lagts till för den numeriska lösningen. [Nationellt prov i Ma 3c, VT 2022](https://arkiv.edusci.umu.se/np/np-2-4-prov/Ma3c-vt22.pdf)

I Ma 2b VT 2022, del D uppgift 20, ska eleven göra en linjär regression. I nästa uppgift räcker det att veta att dubbel längdskala ger fyra gånger så stor area. Digitala verktyg tillåts på hela provdelen. I banken får varje uppgift och delkort en egen bedömning utifrån vad eleven faktiskt gör. [Nationellt prov i Ma 2b, VT 2022](https://arkiv.edusci.umu.se/np/np-2-4-prov/Ma2b-vt22.pdf)

## Så läses arbetsboken

Varje kurs har en flik. Sök på uppgifts-ID eller filtrera kolumnen **Bedömning**. Kolumnerna **Verktyg före** och **Verktyg i granskningsgrenen** visar vilka behörigheter som gäller när arv från huvuduppgiften har räknats in.

- **Ändrad** eller **Kontrollerad** betyder att ett beslut har fattats för uppgiften eller dess avgränsade uttryckstyp. 574 rader fick en ändring och 204 behöll sitt värde efter kontroll.
- **Regelstöd för befintligt val** betyder att en maskinell genomgång av uppgiftstext och lösningsled stöder nuvarande taggar. Det gäller 10 695 rader.
- **Tidigare bedömning** gäller 2 516 rader i Ma 1 där ID och behörigheter överensstämmer med oktobergranskningen. Uppgiftstexten kan ha ändrats sedan dess.
- **Förslag** är 3 556 rader där innehållsanalysen pekar mot en annan behörighet. Det föreslagna värdet och motiveringen finns i arbetsboken. **Öppen** är 3 636 rader där underlaget ännu inte räckt för ett beslut. Båda grupperna har kvar sina ursprungliga behörigheter.

## Verifiering

Kontrollen omfattade alla huvuduppgifter och delkort. Endast miniräknar- och GeoGebra-fält skiljer sig i bankinnehållet. På alla 19 220 spelbara kort visade Kunskapsgymmets ordinarie funktioner verktygsknappar som motsvarade kortens behörigheter. GeoGebra är alltid kombinerat med miniräknare. Arbetsbokens första flik anger den inventerade grundversionen.

Det nya regressionstestet läser besluten per ID och kontrollerar även delkort som avviker från huvuduppgiften. Äldre tester har uppdaterats för de moment där decemberbeslutet ersätter en tidigare förväntan, exempelvis flerstegsberäkningar i Ma 1 och köordningar i Ma 5. [Regressionstest](../../tools/ma1-ma5-verktyg-2026-12-04.test.js)

På den inventerade grundversionen kördes 890 befintliga testfall som berör verktyg. Efter ändringen gick 868 av 895 testfall igenom, inklusive de fem nya. Grundversionen hade 28 fallerande testfall, varav 27 kvarstår. Det tidigare testet för Ma 2 uppgift 4.44 och 4.115 förutsatte att eleven skulle läsa av andelarna direkt i figuren. I dagens facit använder eleven GeoGebras sannolikhetskalkylator och räknar sedan ut antalet. Testet kontrollerar nu båda momenten. Bankvalidatorn gav samma anmärkningar före och efter ändringen.
