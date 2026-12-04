# Fy1 kapitel 4: varierade kort i Newtons lagar och tyngdkraft (2026-12-04)

Användaren 2026-12-04: ”fortsätt lägg till flera uppgifter i olika områden för att elever inte ska känna att de får
samma uppgifter hela tiden i kunskapsgymmet. de får gärna vara lika andra uppgifter men försök variera kontext och vad
man ska bestämma i uppgifterna. inga malluppgifter utan de ska vara unika, men ändå bra för mängdträning.”

Områdena följer planeringen Fysik 1 2627: v.49 Newtons andra lag, v.50 tredje lagen, v.51 tyngdkraft. De var också de
tunnaste i kapitel 4: newton3 hade 25/16/12 kort på nivå 1/2/3, tyngdkraft 25/20/10 och newton2 bara 38 på nivå 1.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| newton3 | 4.1020–4.1044 | 6 / 11 / 8 | hammare och spik, vad som driver en bil, simmare vid väggen, satellit, krock bil–lastbil (lastbilens acceleration), bowlingklot (kvot), gevärets rekyl, magnetvagnar, eka, farter efter knuff, kraft mellan lok och vagn, två lådor, astronaut som kastar, häst och vagn, personvåg vid upphopp, jordens acceleration mot ett äpple |
| tyngdkraft | 4.1050–4.1070 | 7 / 9 / 5 | ryggsäck, bilens massa ur tyngden, kraftmätare (figur), hissens maxlast, astronaut på månen, äpplen i en påse (medelmassa), Jupiter (kvot), vattenhink, balansvåg och personvåg, vilken himlakropp, robot på Mars (massa ur tyngdskillnad), okänd himlakropp, antal böcker, samma tyngd på Mars |
| newton2 | 4.1080–4.1094 | 14 / 1 / 0 | kundvagn, hockeypuck, elsparkcykel (massa), tennisserve, lastbil som bromsar, flygplan, dubbel kraft, samma kraft på olika massor, låda med två krafter (figur), heliumballong (figur, nivå 2), cyklist, stötkula, hiss, motorcykel, bil |

Totalt 61 kort, 14 flerval med kommentar till varje fel alternativ, sex figurer (krock, magnetvagnar, två lådor,
kraftmätare, låda med två krafter, ballong). Facit följer `agent/FACITMALL.md` (formeln i rubriken, insättning,
svarsrad som stämmer med `rättSvar`). Tabellvärden står bara i `kgInstruktion`: g på månen och Mars, jordens massa och
vattnets densitet. g = 9,82 m/s². Svaren är oavrundade med `svarVardesiffror`; 4.1068 (antal böcker) rättas exakt.

Byggskript: `tools/bygg-fy1-newton-variation-2026-12-04.py` (korten också i `agent/FY1_NEWTON_VARIATION_2026-12-04.json`).

## Kontroll

- Svaren räknas om oberoende i `fysik1-kapitel4` (newton3 och tyngdkraft) och `fysik1-newton2`; antalet i
  `fysik1-tyngdkraft-variation-2026-10-21` är 67 (65 spelbara) och i `fysik1-newton2` 149.
- 4.1040 fick nya tal (120 N, svar 45 N) eftersom 30 N redan var svaret i 4.896 (`fysik1-omgang-11`).
- Svarsraderna anger samma tal och enhet som `rättSvar` (`fysik1-facit-svarsrad`).
- Bankvalidatorn och SVG-granskaren har inga anmärkningar på de nya korten; figurerna är också granskade i en skärmdump.
- Övriga Fy1-tester ger samma resultat som före. Fel som redan fanns och kommer från andra sessioners påfyllnad samma dag:
  `newton1` 4.1005 saknas i `fysik1-kapitel4` och `fysik1-rorelse-facit`, AI-bankens tester, `saknat-underlag` och `svg-bredd`.
