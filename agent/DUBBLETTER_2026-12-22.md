# Dubbletter och sammanhang (2026-12-22)

Del av fas 5 i [kvalitetslyftet](KVALITETSLYFT_2026-12-16.md).

## Omgång 10: dubbletter som bara skilde sig i skrivsättet

Testet från 2026-12-15 jämförde texten tecken för tecken. Uppgifter som skilde sig i ett mellanslag, en radbrytning eller
ordningen på delarna slank igenom. Den senare i varje par har fått nya tal, nytt facit och ny ledtråd:

| Kort | Var samma som | Är nu |
|---|---|---|
| Ma1 1.1767 | 1.1349 | \((4x-2)/3=6\) |
| Ma3c 1.1321 | 1.283 | \(2x^3-18x=0\) |
| Ma3c 3.1103 | 3.05 | \(\int_1^2 4x^3\,dx\) |
| Ma3c 3.286 | 3.11 | \(\int_1^3(2x+3)\,dx\) |
| Ma4 1.38 | 1.29 | sinus och cosinus för 255° och 345° |
| Ma4 1.145 | 1.41 | additionsformlerna baklänges |
| Ma4 1.70 | 1.51 | exakta värden med dubbla vinkeln, nivå 2 |
| Ma4 1.243 | 1.197 | \(\sin2x=\sqrt3\sin x\) |
| Ma4 3.40 och 3.34 | 3.06, 3.29 och 3.190 | nya integraler |

Tjugo uppgifter i Fy2 var samma mening med olika tal, till exempel ”En foton har våglängden 450 nm”. De har fått ett sammanhang.
Tal och svar är oförändrade. Figuren till 4.345 visade ljuset uppifrån fast det går från vatten till luft. Den är vänd, och
vinkeletiketterna i 4.344–4.346 ligger inte längre på strålarna.

`tools/dubbletter-2026-12-22.py` gör ändringarna. `.test.js` jämför uppgifterna utan hänsyn till mellanslag och formelkod.

## Omgång 11: fler sammanhang och skrivsätt

- Sjutton Fy2-uppgifter till har fått ett sammanhang (`tools/fy2-sammanhang-2026-12-22.py`). Tal och svar är oförändrade.
- Figuren till 4.302 är vänd så att den stämmer med texten. Vinkeletiketterna i 4.301, 4.302 och 4.306 ligger inte på strålarna.
- ”Papperet” heter ”pappret” överallt. Långa tal är grupperade med mellanslag i de uppgifter som blandade skrivsätt.
- 44 formler i Ma4 hade intervallet på en egen rad och skrivs nu i samma mening (`tools/skiljetecken-2026-12-22.py`).

Kontrollerat: alla tester som rör bankerna, figurgranskningen och rättningen i Kunskapsgymmet.

## Omgång 12: varierade frågor och alla lösningar

- Ma4 4.223–4.238 hade samma fyra delfrågor sexton gånger. Fyra är kvar som grundträning. Tolv har tre nya uppsättningar:
  kombinationer, konjugat och multiplikation (`tools/ma4-komplexa-variation-2026-12-22.py`).
- Tolv uppgifter i Ma3c och Ma4 frågade efter summan av lösningarna eller den största lösningen, för att svaret skulle bli ett
  enda tal. De frågar nu efter alla lösningar, i ett svarsfält var (`tools/alla-losningar-2026-12-22.py`).
- De sista 239 ledtrådarna i Fy2 som inte ställde någon fråga är omskrivna. Alla ledtrådar i Fy2 är nu frågor.

Kontrollerat: `tools/variation-2026-12-22.test.js` räknar om alla svar, alla tester som rör bankerna och rättningen i
Kunskapsgymmet.
