# Ma2 nollproduktmetoden: påfyllnad och språkgranskning 2026-12-08

Detta är första omgången i den löpande Ma2-påfyllnaden. Användaren bad 2026-12-08 om påfyllnad av Ma2 där det behövs,
på alla nivåer, med push efter varje omgång.

Före omgången hade området 34 kort. Av de 29 med en enda nivå låg 10/7/8/2/2 på nivå 1–5, och de flesta var nakna ekvationer av samma slag. Nu finns
32 nya kort, 2.1326–2.1357, med `tillagd` ”ma2 nollproduktmetoden 2026-12-08”. Efter omgången har området 66 kort.

- Byggskript: `tools/bygg-ma2-nollprodukt-2026-12-08.py`.
- Gemensam hjälpmodul för omgångarna: `tools/ma2_omgang_hjalp.py`. Den sätter nivå 3 till C och 0/1/0, nivå 4 till C och
  0/2/0 och nivå 5 till A och 0/1/2.
- Test: `tools/ma2-nollprodukt-2026-12-08.test.js` i båda repona. Kunskapsgymmets test rättar talsvar med och utan
  enhet, lösningsmängder (även som bråk) och ett ordnat svar.

| Nivå | Nollproduktmetoden i faktoriserad form (15) | Faktorisera och lösa (17) |
|---|---|---|
| 1 | ekvation med givna lösningar (flerval), nollställen ur tabell, \(-2(x+7)(x-1)=0\), \((x+3)^2=0\), sten \(h(t)=5t(3-t)\), vilket tal är en lösning (flerval), \(f(x)=(x-1{,}5)(x+2{,}5)\), tre faktorer, \((10-2x)(x+3)=0\) | \(7x+x^2=0\), talet i kvadrat är 8 gånger talet, \(x^2-49=0\) med konjugatregeln |
| 2 | vilken funktion har grafen (flerval med graf), bestäm \(a\) i \((2x-a)(x+1)=0\) | \(4x^2=20x\), \(x(2x-1)=3x\), \((x+4)(x-1)=6(x+4)\), \(x^3+5x^2=0\), vattenstråle, två rabatter (figur), \((x+2)^2=x+2\), lösningen som försvinner vid division (flerval) |
| 3 | \(k\) så att \((x-2)(x+k)=0\) har en lösning | \(x^4-16x^2=0\), skärning parabel och linje (graf), \(k\) och andra lösningen i \(x^2+kx=0\), \((2x-1)^2=(2x-1)(x+3)\) |
| 4 | \((x-1)(x+2)=(x-1)(x+2)(x-4)\) | \(x^3-ax=0\) med lösningen 5, \(x^2(x-3)=4(x-3)\) |
| 5 | exakt tre lösningar till \((x^2-a)(x-3)=0\) (flerval), \(a\) så att en ekvation har en lösning | |

Inget kort kräver miniräknare. Varje facit har en rubrik med nollproduktmetoden eller en annan formel och en svarsrad.

## Äldre kort i området

- **2.126:** den långa meningen är delad i två: ”En andragradsekvation har lösningarna … Skriv ekvationen i faktoriserad
  form.”
- **2.729:** ”Hur många lösningar finns det egentligen? Ange alla.” är ersatt av ”… får bara lösningen \(x=4\). Vilka
  lösningar har ekvationen?”
- **15 ledtrådar** var korta mallar som ”Sätt varje faktor lika med noll.” eller ”Bryt ut 5t.”, ofta med x utan LaTeX.
  De är omskrivna för varje ekvation, se `tools/sprak/led/ma2_nollprodukt_2026-12-08.py`.
- **2.1148:** felkommentaren ”Det finns ingen sådan regel.” var för kort. Den och två andra kommentarer har fått x i
  LaTeX och en förklaring.

Svaren i de äldre korten är oförändrade.

## Kontroll

- Alla svar räknas om i skriptet med `assert`, och testet söker lösningarna med halvtalssteg.
- `tools/ma2-omgang-6-2026-10-25.test.js` kräver att inget kort delar svar med ett annat kort i området. Fyra av de nya
  korten krockade och fick nya tal: 2.1338, 2.1339, 2.1344 (rabatterna, nu 7 m) och 2.1357. Det nya testet gör samma
  kontroll.
- Regelkontroll och granska-uppgifter gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för 2.1326, 2.1327, 2.1331, 2.1341, 2.1343, 2.1344, 2.1347, 2.1349,
  2.1351, 2.1356 och 2.1357. Efter renderingen flyttades grafetiketterna i 2.1349 bort från kurvorna.
- De övriga Ma2-testerna som faller gjorde det redan före omgången.
