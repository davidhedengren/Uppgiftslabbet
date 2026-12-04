# Fy1 kapitel 4: varierade kort i normalkraft och friktion (2026-12-04)

Fortsättning på `FY1_NEWTON_VARIATION_2026-12-04.md` (användaren: ”Ja, fortsätt”). Före omgången hade normalkraft
25/29/18 kort på nivå 1/2/3 och friktion bara 18 kort på nivå 1.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| normalkraft | 4.1100–4.1119 | 6 / 9 / 5 | tvättmaskin, akvarium, en bok till ovanpå (flerval), resväskans massa, två kartonger på en hylla (figur), skrapa mot en fönsterruta, hästens hovar, kasse som lyfts utan att lämna golvet, resväska som trycks ihop, hiss uppåt och nedåt, ramp, pulka med snett rep, massa ur vågen i hiss, när normalkraften blir minst (flerval), vågen när hissen bromsar nedåt (kg), vågen ur kabelkraften, största acceleration för ett hissgolv, dammsugare snett nedåt, vågen när en hantel lyfts |
| friktion | 4.1130–4.1149 | 9 / 6 / 5 | bokhylla, friktionstal ur två krafter, friktion när lådan står still (flerval), curlingsten, skåp med konstant fart, vad glidfriktionen beror på (flerval), löparens största friktion, normalkraft ur friktionen, bil med låsta hjul, hund och släde, dynamometer, låda med acceleration (figur), skidåkare, kylskåp som börjar glida, pulka med snett rep (figur), curlingstenens glidsträcka, bok mot vägg, låda på lastbilsflak, två klossar med snöre (figur), bromssträcka |

Totalt 40 kort, sex flerval med kommentar till varje fel alternativ, fyra figurer (granskade i skärmdump; pulkans
markyta justerad). Facit enligt `agent/FACITMALL.md` med formeln i rubriken. g = 9,82 m/s². Byggskript
`tools/bygg-fy1-normalkraft-friktion-2026-12-04.py` (hjälpfunktioner från `bygg-fy1-newton-variation-2026-12-04.py`),
korten också i `agent/FY1_NORMALKRAFT_FRIKTION_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-kapitel4` (normalkraft- och friktionslistorna).
- Svarsraderna stämmer med `rättSvar` (`fysik1-facit-svarsrad`), facitmallen (`fysik1-rorelse-facit`) och nivå 1-testet
  för friktion är oförändrat godkända; bankvalidatorn har inga anmärkningar på de nya korten.
- Övriga Fy1-tester ger samma resultat som före. Kvar sedan tidigare, från andra sessioner: `newton1` 4.1005 i
  `fysik1-kapitel4` och `fysik1-rorelse-facit`, `sprak-2026-11-17` (3.539 och mattebankerna), AI- och SVG-tester.
