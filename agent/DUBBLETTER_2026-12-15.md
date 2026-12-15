# Dubbletter och mallar i bankerna (2026-12-15)

Användaren: ”kan vi fixa till de identiska uppgifterna och maskinskrivna mallarna?”

Skript: `tools/dubbletter-2026-12-15.py` (idempotent, `--skriv`). Test: `tools/dubbletter-2026-12-15.test.js`.

## Vad validatorns siffror betyder

`EXACT_TEXT_DUPLICATE` (83) och `VERY_SIMILAR_TEXT` (737) överskattar problemet kraftigt. Validatorns `renText` tar
bort figurer, LaTeX-kommandon och alla tecken utom bokstäver och siffror, även minustecken.

- **”Exakt samma text” är oftast olika uppgifter.**
  - Det kan vara uppgifter som bara skiljer sig i tecken eller funktion, till exempel \(f(x)=5\) och
    \(f(x)=-5\), \(\sin x\) och \(\cos x\), eller \(A\setminus B\) och \(A\cap B\).
  - Det kan också vara uppgifter med samma text men olika figur, till exempel ”Lös ekvationen med hjälp av grafen”
    med olika grafer.
  - Grupperna med samma text och samma svar men olika figur (9 st) är kontrollerade. Figurerna är verkligt olika:
    korrelationsuppgifterna 5.71 och 5.75 har till exempel olika svar.
- **”Mycket lik textmall” är för det mesta vanlig mängdträning.** Ett exempel är 36 uppgifter med ”Bryt ut största
  möjliga faktor ur …”, där uttrycket skiljer sig. En övningsbok ser ut på samma sätt. Sådana uppgifter ska inte
  skrivas om.
- **De mest upprepade meningarna är vanliga provformuleringar.** Exempel är ”Bortse från luftmotståndet.”, ”För
  funktionen f gäller att …” och ”Figuren är inte skalenlig.”.
- **Spår av maskinell hopsättning finns inte i matematik- och fysikbankerna.** Jag sökte efter ”1x”, ”x^1”, ”+ −3”,
  ”+ 0x”, ”1 kulor”, dubbla ord och tomma parenteser. Alla träffar var falsklarm, och språkomskrivningen i november
  har tagit bort sådant. AI-banken åtgärdades separat samma dag (`AI_ML_SPRAK_2026-12-14.md`).

## Åtgärdat: 13 exakta kopior

| Bank | Kopia | Original | Nu |
| --- | --- | --- | --- |
| Ma2 | 1.312 | 1.88 | biobiljetter: 150 st, 120 kr/80 kr, 15 200 kr → 80 och 70 |
| Ma2 | 1.293 | 1.291 | nytt system med tre obekanta → (2, −1, 3) |
| Ma2 | 1.294 | 1.292 | kiosk: glass, läsk och godispåse → 18, 16 och 13 kr |
| Ma2 | 6.01 | 2.128 | \(x^2=169\) |
| Ma2 | 2.603 | 2.186 | \(\lg x=4\) |
| Ma2 | 2.702 | 2.229 | kaniner \(N(t)=80\cdot1{,}25^t\), passerar 500 → 8,2 år |
| Ma2 | 2.695 | 2.235 | \(2(x-3)^2=32\) |
| Ma2 | 2.697 | 2.251 | \(\sqrt{x+7}=x-5\) → 9, med 2 som falsk rot |
| Ma2 | 2.701 | 2.522 | \(2x^2+x-6=0\) |
| Ma2 | 2.1819 | 2.1727 | \(2x^3=90\) |
| Ma2 | 1.1468 | 1.1284 | \(25x^2-9\) |
| Ma1 | 1.1346 | 1.1057 | \(\frac{x}{7}=3\) |
| Fy2 | 2.517 | 2.312 | gitarrsträng: 196 Hz, 3,00 mm mellan vändlägena |

- **Vad som ändrades:** kopian fick nya tal eller ett nytt sammanhang i samma område, familj och nivå, och ett nytt
  facit enligt FACITMALL. Facit har specifika rubriker och formeln i rubriken, och fysikuppgiften inleds med ”Givet och
  sökt”.
- **Vad som är oförändrat:** id, poäng och flaggor. Originalet i varje par är orört.
- **Kontroller:**
  - Alla svar är kontrollräknade i skriptet och testet.
  - Facit är renderade och lästa.
  - Ingen ny text finns någon annanstans i banken.
  - Fyra äldre tester hade de gamla ekvationerna inskrivna och är uppdaterade: `ma1-niva1-ekvationer`,
    `ma2-faktorisering-2`, `ma2-potensekvationer` och `ma2-pq-runda2`.
- **Kvar:** Ma2 2.1173 och 2.1614 har samma fråga, ”Vilken av funktionerna är en potensfunktion?”, men olika
  svarsalternativ. De är inte dubbletter.

## Åtgärdat: samma delkort i flera uppgifter (Ma4)

Användaren: ”ja gör det”. Skript: `tools/ma4-delkortsdubbletter-2026-12-15.py` (idempotent, `--skriv`).

I Ma4 var 65 delkort (56 grupper, 43 uppgifter) identiska med ett delkort i en annan uppgift. Ett delkort räknas som
identiskt när `spelIntro` och frågan är samma. Ett exempel är ”Bestäm exakt: \(\sin 30^\circ\)”, som fanns i fyra
uppgifter.

**Vad som ändrades:**
- Den första förekomsten i banken är orörd.
- I varje kopia byttes vinkeln, koefficienten eller talen, och svarsformen och nivån behölls. Uttrycket ändrades
  på fyra ställen: i uppgiftstexten `t`, i delkortets fråga, i `rättSvar` och i motsvarande rad i huvudfacit.
- Delkortet fick ett nytt facit enligt FACITMALL, med regeln eller formeln i rubriken. Huvudfacit i äldre stil
  behåller sin stil och fick bara den ändrade raden bytt.
- Inga svar blev lika inom en uppgift. Där svaren tidigare var lika, till exempel Ma4 3.213 (2 och 2), skiljer de
  sig nu.
- Nya vinklar valdes bland de standardvärden som inte redan fanns i banken. Några exempel:
  - \(\cos165^\circ\), \(\sin195^\circ\), \(\cos285^\circ\);
  - \(\cos(-120^\circ)\), \(\tan210^\circ\), \(\tan240^\circ\);
  - \(\tan x=-\sqrt3\), \(\tan x=\frac{\sqrt3}{3}\).
- Andra områden: derivator med nya koefficienter, integraler med nya gränser eller faktorer, komplexa tal med nya
  tal och polynomdivisioner med nya kvoter, till exempel \(\frac{x^3-27}{x-3}\) och \(\frac{x^3+8}{x+2}\).
- I 1.140c och 1.95c blev svaret ett rotuttryck (\(\sqrt3\) och \(\frac{\sqrt3}{3}\)), så `svarFormat` ändrades
  från `numeriskt` till `uttryck`, som för de andra exakta värdena.

**Kontroller:**
- Alla 65 delkortsfacit och de 28 ändrade huvudfacit i äldre stil är renderade och lästa.
- Svaren är kontrollräknade i testet `dubbletter-2026-12-15.test.js`, där polynomdivisionerna kontrolleras med
  multiplikation.
- Ingen ny krock finns i banken, och inget gammalt uttryck finns kvar i övriga fält.
- De 54 testerna som läser Ma4-banken har samma resultat och samma felutskrifter som före ändringen. 7 tester
  misslyckades redan innan.

**Kvar:**
- I Ma3 finns 2 identiska delkort och i Fy1 1 (Ma3 2.117a/2.303c och 1.1093b/1.1098b, Fy1 9.2b/9.13b).
- Begreppsdubbletter med olika skrivsätt är kvar. Ett exempel är \(\sin(150^\circ)\) i en uppgift och
  \(\sin 150^\circ\) i en annan. Sådana räknas inte som identiska kort och ändrades inte.

## Validatorn

ERROR 1322 → 1322, WARNING 139 → 133, `EXACT_TEXT_DUPLICATE` 83 → 77 (oförändrat efter Ma4-delkorten). De 77 som är kvar är olika uppgifter, se ovan.
