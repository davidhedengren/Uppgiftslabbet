# Fy1 kapitel 4: varierade kort i fjädrar och lutande plan (2026-12-04)

Omgång 3 samma dag (användaren: ”fortsätt”), efter `FY1_NEWTON_VARIATION_2026-12-04.md` och
`FY1_NORMALKRAFT_FRIKTION_2026-12-04.md`. Före omgången hade fjadrar 20/41/17 kort på nivå 1/2/3 och lutande_plan bara
11 på nivå 1.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| fjadrar | 4.1160–4.1180 | 7 / 9 / 5 | studsmatta, kulspetspenna (k), dörrstängare (x), tredubbel kraft och vilken fjäder sträcks mest (flerval), kraftmätare, k ur två längder, hängande vikt (figur), påsens massa, F-x-diagram (figur), låda på stående fjäder, fjädrar efter varandra och bredvid varandra, längd med last, hemmagjord kraftmätare, bilens fjädrar, fjädervåg på månen, fjäder i accelererande hiss, två olika fjädrar efter varandra, pulka som dras med fjäder |
| lutande_plan | 4.1190–4.1210 | 9 / 8 / 4 | barnvagn på ramp (figur), resväska på rullband, kälke, normalkraftens riktning och vad som håller lådan kvar (flerval), skateboard, hålla en låda, lutning ur längd och höjd, cyklist i uppförsbacke, massa ur komposant, telefon på bok (vilofriktionstal), pulka med friktion, snowboardåkare med konstant fart, låda som skjuts uppför, parkerad bil, glider lådan (flerval), leksaksbil (fart), kloss som skjuts uppför (sträcka), tid att glida ned, brantaste rampen, bil som hålls av vajer |

Totalt 42 kort, fem flerval med kommentar till varje fel alternativ, tre figurer (granskade i skärmdump; F-x-diagrammet
fick k = 25 N/m så att linjen går genom rutnätshörn, bredare ram så att axeltiteln syns och rutnät i #A29EA8 enligt felrapportregeln 2026-12-01). Svarsraden i lutande plan
har tre värdesiffror, eftersom `fysik1-lutande-plan` jämför den med det oavrundade svaret inom toleransen 1 %. Byggskript
`tools/bygg-fy1-fjadrar-lutande-2026-12-04.py`, korten också i `agent/FY1_FJADRAR_LUTANDE_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-kapitel4` (fjäderlistan) och `fysik1-lutande-plan` (nu 97 numeriska uppgifter
  och 139 kontrollerade svarsrader).
- `fysik1-facit-svarsrad`, nivå 1-testerna för fjädrar och lutande plan och bankvalidatorn är godkända.
