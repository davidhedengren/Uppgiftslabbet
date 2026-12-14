# AI-banken: språkgranskning av maskininlärningen (2026-12-14)

Användaren: ”kika lite mer på AI-kursen i kunskapsgymmet nu, framförallt maskininlärningsdelen. Granska frågorna,
språket och om det är något du tyker låter maskinskrivet eller AI-genererat. ändra så det blir vanligt språk”.

Alla 100 uppgifter i 4.* lästes: uppgiftstext, delkortens frågor, alternativ med kommentarer och ledtrådar. Facit lästes
som stickprov och i sin helhet i 4.96–4.111.

Skript: `tools/ai-ml-sprak-2026-12-14.py` (idempotent, `--skriv`). Test: `tools/ai-ml-sprak-2026-12-14.test.js`.
54 uppgifter är ändrade. Inga svar, nivåer eller ID:n har ändrats, utom texten i det rätta alternativet i 4.13 c.

## Det som lät maskinskrivet

- **Samma mallmeningar i varje matris (4.20–4.29, 4.34):**
  - ”Positiv klass är spam.” heter nu ”Spam räknas som positivt.”
  - Varje uppgift frågade ”Hur stor är träffsäkerheten (accuracy)?”, ”Beräkna precisionen.” och ”Hur stor är recall
    (täckningen)?”. Nu står det ”Beräkna träffsäkerheten/precisionen/recall.” utan parenteserna, som i facit.
- **Ihopsatta kNN-kommentarer (4.60–4.66):** till exempel ”1 av de 1 närmaste är stannar kvar.” och ”Bara 0 av de 3
  närmaste är inte spam.”. De lyder nu ”Den närmaste grannen hör till klassen ”stannar kvar”.” och ”Ingen av de tre
  närmaste grannarna hör till klassen ”inte spam”.”
- **”AI:n använder k närmaste grannar (kNN).”** stod i varje kNN-uppgift. Nu står det ”Den nya frukten klassas med
  k närmaste grannar (kNN).”
- **”En AI …” som subjekt i nästan alla regressionsuppgifter:** till exempel ”Priset på en lägenhet förutsägs …”,
  ”En modell beskriver …” och ”Mätningarna grupperas …”.
- **Inskjutna förklaringar med ”alltså …”** är omskrivna, till exempel ”Beräkna modellens fel den dagen (verkligt minus
  förutsagt värde).” och ”Medelkvadratfelet är medelvärdet av felen i kvadrat. Beräkna det för de fyra dagarna.”
- **Lärobokssatser som inledning** är borttagna:
  - 4.16 ”En modell kan vara överanpassad eller underanpassad.”
  - 4.33 ”Precision och recall är två mått …”
  - 4.47 ”En AI kan använda linjär regression …”
  - 4.35 ”Vilket fel som är värst beror på …”, som avslöjade poängen. 4.35 har i stället en gemensam fråga med
    ”Motivera.” en gång på papper, och ”(positiv)” heter ”Brand räknas som positivt.” osv.
- **Enstaka fel:**
  - 4.89 började med ”En annan vanlig aktiveringsfunktion”, som hänvisar till en annan uppgift.
  - I 4.95 räknade den andra neuronen ”ut = ReLU(…)”, där variabeln hette ”ut”. Neuronen ”skickar ut ReLU(3h − 2)”.
  - I 4.94 stod det ”Ge exempel … ?” på papper. Delkorten behåller sina frågor.
  - 4.04 c frågade om etiketter, men alternativen talade om ”bilden”. Frågan gäller nu bilder av djur.
  - I 4.04 b förklarade kommentaren till förstärkningsinlärning fel situation.
  - I 4.13 c stod ”av alla kön”.

## 4.96–4.111 (påfyllnaden 2026-12-04, `PASSVARIATION_2026-12-04.md`)

De 16 uppgifterna var skrivna i en annan stil. De använde begrepp som togs bort ur AI1 den 2026-11-12: residual,
valideringsdata, derivata, förlustfunktion, gradienten g, steglängden η, utsignal och utvärden. Därför misslyckades
deltestet ”förenklade begrepp” i `ai-maskininlarning-2026-11-12.test.js`. Alternativen saknade kommentarer, facitrubrikerna
var allmänna (”Vilka uppgifter finns för träningen?”), och svarsraden saknade kolon.

Uppgiftstext, ledtråd och facit är omskrivna med bankens ord:
- ”modellens fel (verkligt − förutsagt)”;
- ”testdata”;
- ”felets lutning”;
- w<sub>ny</sub> = w − α · lutning;
- ”skickar ut”.

Varje alternativ har fått en kommentar, som står i facit. 4.98 har kgInstruktion ”Svara med träningens nummer.”, 4.100
”Svara i minuter.” och 4.106 ”Svara i decimalform.”. Alla svar är desamma.

**Kvar, inte åtgärdat:** 4.96–4.111 saknar `spelDelar` och har `svarstyp` som inte är `flera_delar`, till skillnad från resten
av AI-banken. Därför misslyckas sju AI-tester (struktur, nivåer, självrättning m.fl.), och `bygg-ai-nivaer-2026-11-11.py`
kraschar på dem. Det gällde redan före den här ändringen. Kunskapsgymmet visar och rättar uppgifterna (kontrollerat med
`delSvarRatt`).

## Kontroller

- Skriptet är idempotent, och svaren kontrolleras i skriptet.
- Validatorn ger samma antal före och efter (ERROR 1322, WARNING 139, INFO 1448).
- AI-testerna misslyckas i samma nio filer före och efter. I `ai-maskininlarning` går nu ”förenklade begrepp” igenom.
  Matristestet läser recall ur frågan med `/\brecall\b/` i stället för ”recall (täckningen)”.
- Ändrade kort är renderade och lästa: 4.35, 4.61, 4.94, 4.97, 4.98, 4.101, 4.102 och 4.106.
- I Kunskapsgymmet visas kgInstruktion under frågan. Rättningen godkänner 9,5, 5, ”5 minuter”, 2 och 4, och underkänner
  9,4, −5 och 3.
