# Fy1 kapitel 5: varierade kort i blandat_energi och effekt (2026-12-04)

Omgång 7 samma dag (användaren: ”fortsätt”). blandat_energi hade bara 8 kort på nivå 1.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| blandat_energi | 5.740–5.755 | 8 / 5 / 3 | curlingstenens rörelsemängd, cyklistens fart ur rörelsemängd, lyftkranens effekt, impuls när en boll fångas, vilken storhet har riktning (flerval), äpple som faller, vattenkokarens energi, bilens fart ur rörelseenergi, klubbans medelkraft, impuls vid studs, energiförlust vid studs, hissmotorns effekt, andel energi som försvinner i en stöt, kula genom en kloss, kortaste tid med given effekt, elastisk stöt där vagnen studsar tillbaka |
| effekt | 5.760–5.775 | 7 / 6 / 3 | elsparkcykel, LED-lampa (kWh), tid för en motor, dammsugare per vecka, verkningsgrad, bil med konstant fart, vad effekt betyder (flerval), byggkran, tillförd effekt till elmotor, bastuns kostnad, springa uppför trappa, motstånd för cyklist, hissens fart ur motoreffekt, vattenkraftverk, bil uppför backe, pumpens flöde |

Totalt 32 kort, två flerval. `fysik1-blandat-energi` läser det första talet efter ”Svar:” och `fysik1-effekt` det sista
”= tal” i facits uträkning; båda visar svaret med tre värdesiffror. Vattnets densitet står i `kgInstruktion` (5.773,
5.775). 5.740 fick en curlingsten i stället för en boll, eftersom validatorn såg den som en kopia av 5.367. Byggskript
`tools/bygg-fy1-blandat-energi-effekt-2026-12-04.py`, korten också i `agent/FY1_BLANDAT_ENERGI_EFFEKT_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-blandat-energi` och `fysik1-effekt` (antalen ökade med 15 vardera, liksom antalet
  kontrollerade svar). `fysik1-facit-svarsrad` och bankvalidatorn är godkända.
- Kvar sedan tidigare i de två testerna: 2.36, 2.220, 2.209, 2.29 och 2.362 ligger i kapitel 5 men saknas i testernas
  listor, och 5.108 har ändrats bort från ”Vid ett lodrätt skott” av en annan session.
