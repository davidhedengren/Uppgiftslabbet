# Påfyllnad 2026-12-07: exponentialekvationer (Ma2), sinussatsen med två fall och exp-tillämpningar (Ma3)

Användaren: "Fortsätt fyll på banken där det finns minst antal uppgifter. Det är viktigt att eleverna har stor variation att träna på."
Inventering per synligt kort i Kunskapsgymmet (getCards, levelOf, unika ursprungsuppgifter på nivå 1–2): tunnast var Ma2
exponentialekvationer (15), Ma3 sinussatsen_tva_fall (16), Ma3 exp_tillampningar (17, bara ett kort på nivå 1),
Ma3 derivatan_och_grafen (18) och Ma2 potensekvationer (19).

Byggskript: `tools/bygg-pafyllnad-exp-sinus-2026-12-07.py` (alla svar räknas om med assert i skriptet).

| Område | ID | Nivå 1 / 2 / 3 |
|---|---|---|
| Ma2 exponentialekvationer | 2.1237–2.1249 | 5 / 5 / 3 |
| Ma3 sinussatsen_tva_fall | 4.627–4.634 | 3 / 3 / 2 |
| Ma3 exp_tillampningar | 2.1308–2.1317 | 3 / 4 / 3 |

Variation: graf (läs av lösning, modell ur graf, tangentens lutning), tabell, flerval med kommentar på varje fel alternativ,
mängdsvar, heltalstolkning (filter, pappersvikning, sparkapital), halveringstid, enhetscirkel, figur med två lägen B₁ och B₂,
radarräckvidd, procentuell ökning ur e^k.

Granskning: alla 31 kort renderades med fråga, KG-instruktion, alternativ, ledtråd och facit och lästes. Etiketter som krockade
flyttades, en olikhet i formel skrivs nu med \lt/\gt. Regelkontroll (FORBJUDET, alltså/ungefär/vågrät, rubrik i varje steg,
formel i rubrik, svarsrad, ledtråd, rutnät #A29EA8 bredd 1,2): inga fynd.

Tester: `tools/pafyllnad-exp-sinus-2026-12-07.test.js` (svaren räknas om oberoende) och Kunskapsgymmets
`tools/pafyllnad-exp-sinus-rattning-2026-12-07.test.js` (rättningen, med kgInstruktion i frågan som i appen: 0,5 med
”Svara exakt.” godtas inte som 1). Äldre tester som läser Ma2- och Ma3-bankerna har samma fel som före ändringen.

## Omgång 2: derivatan och grafen (Ma3) och potensekvationer (Ma2)

Byggskript: `tools/bygg-pafyllnad-derivgraf-potens-2026-12-07.py` (återanvänder hjälpfunktionerna i omgång 1).
Test: `tools/pafyllnad-derivgraf-potens-2026-12-07.test.js` och omgång 2-testet i samma rättningstest i Kunskapsgymmet.

| Område | ID | Nivå 1 / 2 / 3 |
|---|---|---|
| Ma3 derivatan_och_grafen | 3.1288–3.1299 | 5 / 5 / 2 |
| Ma2 potensekvationer | 2.1250–2.1261 | 5 / 4 / 3 |

Derivatan och grafen hade bara tre kort på nivå 1. Nya representationer: graf till f (var är f′ > 0), graf till f′ (läs
av lutningen, terrasspunkt där f′ nuddar x-axeln, max eller min), teckentabell, drönarens höjd ur h′(t), dubbelrot i
f′ (en extrempunkt), parameter a ur en extrempunkt, extrempunkter med pq-formeln. Potensekvationer hade nästan bara nakna
ekvationer: nu även kvadrat, kub, kubformad tank i liter, cylinderburk, befolkningsökning per år, graf till y = x³,
antal lösningar till x⁴ = 10 (flerval) och för vilket a x⁴ = a har en lösning.

Alla 24 kort renderades och lästes, etiketter som låg på kurvor flyttades och regelkontrollen gav inga fynd.
Kvar till nästa omgång: Ma2 andragradsfunktioner_tillampningar, Ma2b logaritmlagar, Ma3 derivata_exponential,
andraderivatan och deriverbarhet.
