# Ma3c gränsvärden: påfyllnad (2026-12-09)

Det här är omgång 32 i den löpande Ma3c-påfyllnaden. Uppdraget kom från användaren 2026-12-09: ”Fortsätt bygg ut med fler mängdträningsuppgifter i bankerna.” Under arbetet skrev användaren också: ”det är viktigt att du hela tiden håller dig till riktlinjerna som finns i repot vad gäller språk, format och liknande.” Därför kontrollerades den här omgången och omgång 30–31 mot stilguiden i `agent/SPRAKOMSKRIVNING_INSTRUKTION.md` och mot `agent/FACITMALL.md`. Se avsnittet Granskning.

## Läge före

Området `gransvarde` hade 62 kort.

## Nya kort 1.1496–1.1527 (32 st)

Korten byggs av `tools/bygg-ma3-gransvarde-2026-12-09.py`, med `tillagd: ma3 gransvarde 2026-12-09`. De gäller kurs 1b och 1c och är på kapitel 1. Inget kort kräver miniräknare.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | insättning i tre delar, 12/x − 8 mot oändligheten, vilket gränsvärde är 0 (flerval), graf med hål (f(−1) och gränsvärdet i två delar), värdetabell nära 1, kaffe som svalnar, vänster- och högergränsvärde i två delar, varför 0/0 inte duger (flerval), (2 − 11x)/x, insättning när nämnaren inte blir 0, fallskärmshoppare (figur), a i ax + 3 |
| 2 | 10 | faktorisera och förkorta (två kort), samma täljare med två nämnare i två delar, 3(x − 2) och konjugatregeln, (10x + 1)/(4x − 3), medelkostnad per mugg, Emmas maskinskrivning, k så att gränsvärdet blir ändligt, finns gränsvärdet (flerval), hopp i grafen i två delar |
| 3 | 6 | x²-faktor och faktoriserad nämnare, differenskvot med h, rot delat med x mot oändligheten, a så att gränsvärdet blir 5, konjugatregeln med √x, k som gör två gränsvärden lika |
| 4 | 4 | a och gränsvärdet med polynomdivision, bakterieodling med okänt a, (3 + x)³, kvot med eˣ |

Fördelning på delmoment: Beräkna gränsvärden 17, Gränsvärden när x växer obegränsat och i modeller 10, och Gränsvärden med parameter 5. Efter omgången har området 94 kort, fördelade på nivå 1–5 som 25/40/18/8/3.

Tre kort har figurer, ett kort har en tabell och tre kort är flerval.

Fem kort är mängdträning med deluppgifter (`spelDelning: deluppgifter`). Det gäller 1.1496, 1.1499, 1.1502, 1.1510 och 1.1517. Delarna har stigande eller lika svårighet. Varje del har egen fråga, ledtråd, eget facit och egen träningsnivå. Alla delkort börjar med samma inledning (`spelIntro`), och inget delkort hänvisar till en annan del.

## Granskning

Alla 32 kort renderades och lästes, och delkorten lästes för sig. Granskningen ledde till följande ändringar:

- Kort med a) och b) hade först bara ett gemensamt facit. De byggdes om till deluppgifter med egna delfacit, enligt minnet om mängdträning.
- Rubriker som ”Sätt in”, ”Tolka i sammanhanget”, ”Kvar blir konstanten” och ”Förenkla kvoten” passar på vilken uppgift som helst. De byttes mot rubriker som säger vad som händer, till exempel ”Gränsvärdet 21 °C är rummets temperatur” och ”Konstanterna tar ut varandra. Förkorta med h”.
- Modellerna skrivs nu med stilguidens form: ”Enligt en modell är … där t är tiden i …”. ”Tabellen visar” blev ”I tabellen visas”, och ”Figuren visar grafen till v” står före figuren.
- Frågeverben varieras. Elva av 32 frågor började med ”Bestäm”. Några av dem blev ”Beräkna …” eller ”Vilket värde närmar sig …?”.
- Svaret i 1.1514 är nu ”90 %” med `svarEnhet: %`, i stället för ”90 (procent)”.
- Ledtråden i 1.1510 b) hänvisade till a). Den ändrades så att delkortet klarar sig självt.

### Omgång 30–31 (redan pushade)

Samma kontroll av omgång 30 och 31 gav följande ändringar. De görs med `tools/fix-ma3-stil-2026-12-09.py`, som ändrar både banken och byggskripten.

- 2.1572, 2.1585 och 2.1586: ”Derivatan till en funktion är …” blev ”För funktionen f gäller att f′(x) = …”.
- 2.1572, 2.1585, 2.1586 och 2.1591: rubrikerna ”Tolka tecknet”, ”Tolka med grafen till derivatan” och ”Läs av i figuren” blev specifika.
- 3.1529, 3.1530, 3.1531, 3.1535 och 3.1536: ”Grafen visar …” blev ”Figuren visar …”, och ”Tabellen visar …” blev ”I tabellen visas …”.

## Test

- `tools/ma3-gransvarde-2026-12-09.test.js` i Uppgiftslabbet kontrollerar:
  - antal kort, nivåer, delmoment och kurs;
  - reglerna för facit, ledtrådar och flerval, och att texterna saknar styrtecken;
  - deluppgifterna: att alla delkort har samma inledning, egna facit med rubrik och stigande nivå;
  - att inget talsvar upprepar ett annat kort i området.

  Testet räknar också om alla svar.
- Kunskapsgymmets test kontrollerar självrättningen av heltal, bråk, decimaltal, svar med enhet (°C, m/s, kr och %) och deluppgifter.
- `tools/facit-rubriker-2026-10-27.test.js` och `tools/ma3-niva3-tunna-2026-10-26.test.js` går igenom. Testerna för omgång 30 och 31 går också igenom efter stilrättningen.
