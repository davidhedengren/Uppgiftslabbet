# Fas 3 – variation på övningsblad och mellan elevpass

## Uppgiftslabbet

I **Skapa övningsblad → Varierad träning** väger urvalet in vilka frågemallar som redan finns på bladet, inklusive låsta uppgifter, och vad som nyligen föreslagits för samma kurs i fliken. Även **Byt ut** söker en annan mall inom delmomentet och nivån. När flera varianter behövs försöker urvalet lägga tre andra frågor mellan dem. Låsningar, antal, nivåer och valda förmågor gäller fortfarande. Mängdträning tillåter upprepning. Provflödet är oförändrat.

I Ma1 gjordes 100 par av förslag per område, åtta uppgifter per blad, alla spår och nivåer. Tabellen visar hur ofta det första förslaget innehöll samma mall minst två gånger. Jämförelsen gäller `bladval.js` före och efter e79260a med samma bank och slumpfrön.

| Område | Före | Efter |
|---|---:|---:|
| Index | 0 | 0 |
| Avrundning | 34 | 0 |
| Tiopotenser och grundpotensform | 80 | 0 |
| Bråkräkning | 3 | 0 |
| Linjära ekvationer | 0 | 0 |
| Totalt | 117 | 0 |

I samtliga 500 par gav det nya urvalet 16 olika mallar. Smala filter och små banker kan ge andra resultat. Kontroll med `node --test tools/bladval-variation.test.js`. I Chromium provades även låsning, nytt förslag, byte och att använda bladet med skärmbredd [390](../granskning/2026-12-16/fas3/mobil.png) och [1366](../granskning/2026-12-16/fas3/dator.png) px.

## Kunskapsgymmet

Modulen och testet finns i 1c22f1d. Kopplingen till `chooseTask` prövades lokalt i Chromium medan fas 2 arbetade i `index.html`. Elevvyn anropar ännu inte modulen.

Urvalet använder den befintliga historiken över visade kort. Det tittar på de tre senaste ursprungsuppgifterna, även över en passgräns. Om urvalet är för litet kan en mall återkomma tidigare. Efter två frågor med samma metod prioriteras en annan metod när eleven inte har valt just det delmomentet. Fyra lika inledningsord är en svagare signal om samma sammanhang. Båda tjänsterna använder samma `tools/variantnyckel.js` och skriver inga nycklar i banken. Nyckeln hittar främst likadana texter med olika tal. Den kan missa omformuleringar och gruppera frågor med olika figurer.

### Simulering med Ma1a

100 par av pass med åtta frågor per rad, fast profil och nollställd historik inför varje par. Varje kolumn visar antalet fall före → efter. De två första kolumnerna med resultat gäller första passet. Sista kolumnen räknar par där en mall från slutet av första passet återkommer med färre än tre andra frågor emellan. Inga elevsvar användes.

| Område | Nivå | Samma mall i följd | Färre än tre emellan | För tätt över passgränsen |
|---|---:|---:|---:|---:|
| Index | 2 | 13 → 0 | 31 → 0 | 9 → 0 |
| Index | 1 | 28 → 0 | 59 → 0 | 21 → 0 |
| Avrundning | 1 | 44 → 0 | 75 → 0 | 33 → 0 |
| Tiopotenser och grundpotensform | 2 | 41 → 0 | 75 → 0 | 29 → 0 |

I Index nivå 2 förekom samma mall någon gång i 44 av 100 pass före ändringen och 15 efter. I den äldre banken från 09b2be8 gav användarens ursprungliga mått för KPI-serien 3.459–3.463 resultatet 66 → 40 pass med minst två varianter och 21 → 0 med två i följd. Dessa fem uppgifter har sedan dess skrivits om.

### Aktivering när fas 2 släppt filen

1. Kontrollera lägestabellen, markera fas 3 som pågående och hämta senaste versionerna. Lägg följande före `uppdragsbok.js` i Kunskapsgymmets `index.html`.

```html
<script src="tools/variantnyckel.js?v=1"></script>
<script src="passvariation.js?v=20261216"></script>
```

2. I `chooseTask`, inuti `if(!state.prov)`, precis före kommentaren om en lott per uppgift, lägg in följande.

```js
if(state.course!=="hist" && state.course!=="ai" && globalThis.Passvariation) {
  cands=Passvariation.välj(cands,availableTasks(),sedda,state.focusFamily);
}
```

3. Kör i Kunskapsgymmet med Playwright och Chromium. Före aktivering används `LOKALT_FORSOK=1` för webbläsartesterna så att kopplingen läggs till i minnet. Efter aktivering ska flaggan tas bort och testerna köras på riktiga sidan lokalt.

```sh
node --test tools/variantpass.test.js tools/passvariation-2026-10-21.test.js tools/tva-omradespass-2026-12-04.test.js tools/nivamotor-2026-11-05.test.js tools/pass-historik.test.js
node tools/variantpass.browser.cjs
git show 09b2be8:uppgifterma1.js > ../bank-kpi-fore.js
MA1_BANK=../bank-kpi-fore.js node tools/variantpass.browser.cjs
```

4. Prova två pass, provläge och mobilvy. Kontrollera att båda skripten laddas efter publicering. Uppdatera lägestabellen och loggen.
