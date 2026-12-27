# Instruktioner för alla AI-agenter

För **AI-banken (ARTI1000X)**, läs [arbetsgången för AI](agent/AI_ARBETSGANG.md) och följ dess progressionslogg innan du fortsätter.

Läs `agent/ARBETSINSTRUKTION.md` och dess kompletterande regler före arbete.

Läs också `CLAUDE.md`: dess regler gäller alla AI-agenter i repot, inte bara Claude. Pågående stort arbete: kvalitetslyftet i
`agent/KVALITETSLYFT_2026-12-16.md` (bakgrund, faser, arbetssätt, lägestabell och logg). Läs det innan du arbetar med det.

Vid bankgranskning eller ändring av självrättning:

1. Läs `agent/FELMONSTER_OCH_BESLUT.md`.
2. Sök upp berörda uppgifts-ID:n och feltyper i `agent/` och relevanta tester.
   Läs tidigare motiveringar innan du ändrar text, facit, nivå eller svarstyp.
3. Följ upp varje feltyp med minst fem liknande uppgifter när sådana finns.
4. Kör de regressionstester som skyddar tidigare rättningar, samt relevanta nya kontroller.
5. Dokumentera nya fynd och beslut i granskningsloggen och uppdatera registret.

Återställ inte ett tidigare beslut utifrån hur andra uppgifter råkar se ut.
En ny rättning är tillåten när en självständig granskning visar att den behövs;
dokumentera då varför det tidigare beslutet ersätts och anpassa testerna efter
korrekt beteende. Ta aldrig bort en regressionstest enbart för att få grön körning.

Uppgiftslabbet är master för de gemensamma bankerna. Följ synkroniseringsreglerna.

## Obligatorisk kontroll av verktyg

Vid varje konstruktion, granskning och rättning: kontrollera miniräknare och
GeoGebra för huvuduppgift och delkort enligt masterrepots
`agent/PEDAGOGISKA_REGLER.md`, ”Verktygsval i varje granskning”. Tillåt
miniräknare för beräkningar som inte är snabb huvudräkning, så länge den inte
tar bort det som prövas. GeoGebra tillåts när digitala funktioner behövs.
**GeoGebra tillåtet innebär alltid att miniräknare också är tillåten.**
Motivera pedagogiska undantag och kontrollera de faktiska kortens metadata.
