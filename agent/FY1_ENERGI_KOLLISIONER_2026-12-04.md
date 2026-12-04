# Fy1 kapitel 5: varierade kort i rörelseenergi och kollisioner (2026-12-04)

Omgång 6 samma dag (användaren: ”fortsätt”, efter kapitel 4). rorelseenergi hade 16 kort på nivå 1 och kollisioner 17.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| rorelseenergi | 5.700–5.718 | 8 / 7 / 4 | tennisserve, bil i 90 km/h, löparens fart, kulans massa, dubbel fart och olika massa (flerval), bowlingklot, boll som släpps, skidåkare nedför backe, nettoarbete, vagn på luftspår, pendel, sten rakt upp, värme i bromsarna, energiförlust för pulka, motståndskraft på cyklist, stålkula i sand, berg-och-dalbana, bil som rullar uppför |
| kollisioner | 5.720–5.737 | 8 / 6 / 4 | godsvagnar, pil i måltavla, hund i eka, kanonens rekyl, astronaut som kastar kamera, vad som gäller när vagnar fastnar (flerval), fjäder mellan vagnar, bilkrock, energiförlust i krocken, okänd massa, isdansare åt olika håll, fart före krocken, kulans fart ur rekylen, är stöten elastisk (flerval), ballistisk kloss, den andra vagnens fart, gädda som slukar mört, skridskoåkare som skjuter ifrån |

Totalt 37 kort, fyra flerval. `fysik1-rorelseenergi` läser det sista ”= tal” i facits uträkning och `fysik1-kollisioner`
det första talet efter ”Svar:”, så båda visar svaret med tre värdesiffror. Kollisionskorten svarar med belopp; i 5.730 och
5.736 står ”Höger räknas som positiv riktning.” i `kgInstruktion`. Byggskript
`tools/bygg-fy1-energi-kollisioner-2026-12-04.py`, korten också i `agent/FY1_ENERGI_KOLLISIONER_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-rorelseenergi` (121 uppgifter, 231 facitvärden) och `fysik1-kollisioner`
  (116 uppgifter, 158 svarsrader). `fysik1-facit-svarsrad`, nivå 1-testet för kollisioner och bankvalidatorn är godkända.
