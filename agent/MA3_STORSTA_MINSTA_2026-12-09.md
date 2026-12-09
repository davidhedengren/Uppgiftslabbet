# Ma3c storsta_minsta – påfyllnad 2026-12-09 (omgång 35)

Den här omgången är nummer 35 i den löpande Ma3c-påfyllnaden. Användaren bad om mängdträning på alla nivåer.

Före omgången hade området 66 kort, fördelade 14/30/13/7/2 på nivå 1–5. Nästan alla kort på nivå 1 var parabler på vertexform. Nu har 32 nya kort lagts till: 3.1561–3.1592, märkta `ma3 storsta_minsta 2026-12-09`. Byggskriptet är `tools/bygg-ma3-storsta-minsta-2026-12-09.py`.

| nivå | antal | innehåll |
|---|---|---|
| 1 | 10 | deluppgifter med monotona funktioner, största och minsta värde ur en graf, teckentabell, värdetabell med ändpunkter och derivatans nollställe, värdemängd ur en graf (flerval), vattentank (graf), given derivata, ändpunkt som minimum i en graf, påståenden om x² (flerval), vinst |
| 2 | 9 | deluppgifter med x³ − 12x i tre intervall, minsta värde till en parabel, minimum i en ändpunkt hos 12 − x², kylrum, tredjegradsfunktion med fyra kandidater, värdemängd, solpanelpark, Elsas fel (flerval), teckentabell på ett intervall |
| 3 | 8 | x⁴ − 4x³ med terrasspunkt, derivatans graf (bassäng), rektangel under en parabel med figur, eˣ − 2x, avtagande funktion (flerval), värdemängd med negativ ledande koefficient, växthus där max nås två gånger, parametern b i x² + bx + 50 |
| 4 | 5 | största b så att maxvärdet är 0, konstanten k ur ett inre minimum, två båtar (minsta avstånd via d²), konstanten c ur ett givet maxvärde, e^(2x) − 4eˣ |

Korten fördelar sig så här på delmomenten:
- *Största och minsta värde på ett intervall*: 21 kort
- *Extremvärden och värdemängd*: 11 kort

Alla kort hör till kurs 1b och 1c, kapitel 3.

## Regler som följts

**Svarsformat**
- Inget svar upprepar ett befintligt svar i området. Skriptet stoppar om något gör det.
- När frågan gäller både största och minsta värde är svaren ordnade, med etiketterna ”största värde” och ”minsta värde”. Värdemängder anges som ”minsta” och ”största”.
- Räknare används bara för eˣ och för växthuset.
- 3.1583 har `kgInstruktion` ”Svara med två decimaler.”. Instruktionen står inte i uppgiftstexten.

**Språk och facit**
- Stilguiden följs. Formuleringar som ”Figuren visar grafen till …”, ”I tabellen visas …” och ”För funktionen f gäller att …” används, med varierade verb.
- Inga FORBJUDET-ord förekommer. ”alltså” i en flervalskommentar byttes mot ”det vill säga”.
- Facit följer facitmallen. Varje steg har en specifik rubrik, och minst en rubrik i varje facit innehåller en formel.
- Andragradsekvationer i facit löses med pq-formeln.

**Deluppgifter och flerval**
- Två kort har deluppgifter: 3.1561 och 3.1571.
  - Alla delar har samma inledning, och nivån stiger.
  - Ingen del hänvisar till en annan del.
- Varje felaktigt flervalsalternativ har en kommentar, och rätt svar står aldrig först.

## Granskning

Alla 32 kort renderades och lästes igenom, med fråga, ledtråd, facit och delkort. Efter genomläsningen ändrades följande:
- Primtecknet i \(V'(x)\) och \(f'(x)\) blev en accent i tre kort, eftersom citattecknet var undantaget. Det skrivs nu \(V^{\prime}(x)\).
- 3.1581: rutnätet glesades ut så att tidsaxelns siffror syns.
- 3.1582: måttet x flyttades upp i rektangeln och parabelns etikett flyttades.
- 3.1590: norrpilen fick en pilspets.
- 3.1586: en rubrik fick ekvationen utskriven.

Tester och validator:
- `tools/ma3-storsta-minsta-2026-12-09.test.js` har 6 tester. Det kontrollerar metadata, nivåer, miniräknare, stil, primtecken, deluppgifter, unika svar och flerval. Alla svar räknas om numeriskt med en fin indelning av intervallet.
- `tools/ma3-storsta-minsta-2026-12-09.test.js` i Kunskapsgymmet kontrollerar rättningen. Rätta svar ska godtas med och utan enhet och i rätt fält, och fel svar ska nekas.
- `facit-rubriker`, `ma3-niva3-tunna` och `maxmin-2026-12-07` går också igenom.
- Validatorn har inga anmärkningar på de nya korten.

Efter omgången har området 98 kort: 24/39/21/12/2 på nivå 1–5.
