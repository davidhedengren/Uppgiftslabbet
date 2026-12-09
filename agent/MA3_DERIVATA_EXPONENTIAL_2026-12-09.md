# Ma3c derivatan av exponentialfunktioner: påfyllnad (2026-12-09)

Det här är omgång 33 i den löpande Ma3c-påfyllnaden. Uppdraget kom från användaren 2026-12-09: ”Fortsätt bygg ut med fler mängdträningsuppgifter i bankerna.” Användaren påminde också om att riktlinjerna för språk och format alltid gäller (se `agent/MA3_GRANSVARDE_2026-12-09.md`). Korten skrevs därför direkt efter stilguiden i `agent/SPRAKOMSKRIVNING_INSTRUKTION.md` och efter `agent/FACITMALL.md`.

## Läge före

Området `derivata_exponential` hade 62 kort, fördelade på nivå 1–5 som 19/24/14/2/3. Det var det tunnaste området i Ma3c.

## Nya kort 2.1602–2.1633 (32 st)

Korten byggs av `tools/bygg-ma3-derivata-exponential-2026-12-09.py`, med `tillagd: ma3 derivata_exponential 2026-12-09`. De gäller kurs 1b och 1c och ligger i kapitel 2. Åtta kort, de som kräver e eller ln, har räknare tillåten.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 9 | f′ ur f i tre delar, tavlans värdeökning, lutning ur avläst y i figur, vilken funktion har proportionell derivata (flerval), k ur tabell, tecknet på k ur en avtagande graf (flerval), lutning för eˣ, lutningar i A och B i två delar, grafen planar ut (flerval) |
| 2 | 11 | k ur Ce^(kx) i tre delar, skogens virkesmängd, skillnad mellan två lutningar, k ur tangent i figur, radioaktivt ämne, 6/e^(0,8x), f′(2) ur tabell med fördubbling, k, f′ och f i tre delar, punkt med given lutning på avtagande graf, k ur lutning och y, populationens ökningstakt (flerval) |
| 3 | 7 | f(5) ur skärning och lutning, fördubblingstid för bakterier, lutning i B ur två punkter i figur, tangentens skärning med y-axeln, e^(3x) + e^(3x+1) (flerval), basen b i 12·bˣ, dryck som svalnar (tabell) |
| 4 | 5 | C ur punkt och lutning, f(3) ur två lutningar, tid till ny läkemedelsdos, y där lutningen är 5 ur tangent i figur, f′(3) ur f(0) och f(3) |

Fördelning på delmoment: Derivatan är proportionell mot funktionsvärdet 22, och Proportionalitet i grafer och tabeller 10. Efter omgången har området 94 kort, fördelade på nivå 1–5 som 28/35/21/7/3.

Sju kort har figurer, tre kort har tabeller och fem kort är flerval. Fyra kort är mängdträning med deluppgifter (`spelDelning: deluppgifter`): 2.1602, 2.1609, 2.1610 och 2.1618. Delarna har stigande eller lika svårighet. I 2.1618 står k = −0,3 i delkorten b och c, eftersom delen behöver mellanresultatet. Inget delkort hänvisar till en annan del.

Inget talsvar upprepar ett befintligt kort i området.

## Granskning

Alla 32 kort renderades och lästes, även delkorten. Kontrollen följde stilguiden:

- Figurer: ”Figuren visar grafen till …”.
- Tabeller: ”I tabellen visas …”.
- Funktioner: ”För funktionen f gäller att …”.
- Modeller: ”…, där t är tiden i …”.
- Facit: rubriker som är specifika och har en formel.
- Flerval: kommentarer på varje fel alternativ.

Granskningen ledde till följande ändringar:

- Etiketten y = f(x) låg för nära axeln eller kurvan i 2.1610, 2.1614, 2.1624 och 2.1632. Den flyttades.
- Figurbeskrivningarna i 2.1604 och 2.1610 innehöll ordet ”markerat”, som står på listan över förbjudna ord. De skrevs om.
- En kontrollrad i 2.1619 innehöll först ett ord med ”ungefär”. Den skrevs om.

`tools/granska-uppgifter.js` har inga anmärkningar på de nya korten.

## Test

`tools/ma3-derivata-exponential-2026-12-09.test.js` i Uppgiftslabbet kontrollerar följande:

- antal kort, nivåer, delmoment, kurs och räknare;
- förbjudna ord, styrtecken och allmänna rubriker;
- stilguidens inledningar;
- reglerna för facit, ledtrådar och flerval;
- deluppgifterna: gemensam inledning, egna facit, stigande nivå och inga hänvisningar mellan delar;
- att inga talsvar är dubbletter i området;
- att alla svar räknas om.

Kunskapsgymmets test kontrollerar självrättningen av decimaltal och svar med enhet (kr/år, m³, g/år, h, °C/min). Det kontrollerar också exakta uttryck som 3ln(4), 12/ln(3) och e^(0,25), samt deluppgifterna.
