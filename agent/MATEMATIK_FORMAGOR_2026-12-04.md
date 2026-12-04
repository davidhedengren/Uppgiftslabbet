# Förmågegranskning i matematik, 4 december 2026: Ma1

En parallell session granskade samma dag Ma2 tillsammans med språket (`agent/SPRAK_FORMAGOR_ANDRA_2026-12-04.md`,
filerna `matematik-formagor-2026-12-04.*`). Denna omgång gäller bara Ma1 och har egna filnamn med `ma1`.

Användaren 2026-12-04: ”gör även en extra kontroll att förmågorna är korrekt taggade i varje uppgift”, med Ma1
först. Fortsättning på [24 november](MATEMATIK_FORMAGOR_2026-11-24.md) och [2 december](MATEMATIK_FORMAGOR_2026-12-02.md),
som granskade problemlösning och modellering.

## Kontroll av hela Ma1 (5 123 uppgifter)

- Alla uppgifter har minst en tagg, och inga taggar ligger utanför de sex förmågorna.
- Kommunikation finns i fyra uppgifter, alla på C- eller A-nivå.
- **Resonemang utan motivering:** 610 uppgifter hade taggen resonemang men frågan bad inte om någon motivering,
  förklaring, bedömning eller granskning. Alla 610 är lästa för sig. 492 har ändrats och 118 behåller taggen.
- **Motivering utan resonemang:** tre uppgifter ber om motivering eller härledning men saknade taggen (1.1838 c,
  7.164 a och 7.219). De har fått resonemang. Ja/nej-frågorna om statistik på E-nivå (”Stämmer påståendet?”)
  är begreppsfrågor och behåller bara begrepp.

## Bedömningsgrunder

**Resonemang står kvar** när eleven granskar en lösning eller ett påstående (”Vilket fel gör hon?”, ”Vilken
förklaring rättar felet?”, ”Bedöm …”, ”Vem har rätt?”), väljer det påstående som alltid gäller i en generell
jämförelse, härleder eller visar ett samband, ger ett motexempel eller drar och värderar en statistisk slutsats
(felkällor, orsakssamband, signifikans).

**Resonemang tas bort** när ett svar räcker:

- flervalsfrågor om ett begrepp (vilket r-värde som är starkast, vad ett stickprov är, vilket villkor som beskriver
  ett intervall) → begrepp;
- överslag, prefix som lästs fel (”hur många gånger för stor”) och jämförelser av andelar → begrepp och procedur;
- kluringar och textproblem på C- och A-nivå utan krav på motivering → procedur och problemlösning;
- rutinberäkningar (förenkla, lös, sannolikhet i flera steg med standardmetod) → procedur.

Tolkning av en parameter i ett sammanhang (”Vad betyder talen 12 och 85?”) och en rimlig definitionsmängd i en
verklig situation fick modellering i stället för resonemang (1.107, 2.247, 2.450).

Problemlösning togs inte bort från någon uppgift som granskningarna 24 november eller 2 december behöll, och
uppgifter som beslutades 2 december har bara fått tillägg. 1.466, 2.200 och 3.221 behåller därför resonemang.

## Verktyg och resultat

Besluten står per uppgift i `tools/fixtures/matematik-formagor-ma1-2026-12-04.json` och verkställs med
`tools/matematik-formagor-ma1-2026-12-04.py ma1 --skriv`. Bara `formaga` ändras. Test:
`tools/matematik-formagor-ma1-2026-12-04.test.js`.

Ma1, antal uppgifter med taggen före → efter: resonemang 938 → 449, begrepp 1 491 → 1 498, procedur 3 635 → 3 895,
modellering 167 → 170, problemlösning 580 → 585.

Ingen fråga, inget facit, ingen nivå, poäng eller självrättning är ändrad. Övriga Ma1-tester fallerar på samma sätt
före och efter ändringen (18 kända fel i äldre tester). Ma2–Ma5 har inte fått denna kontroll än.
