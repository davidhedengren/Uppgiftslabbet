# Spännkraften heter F_s (2026-12-21)

Felrapport Fy1 #4.896 (”Bild eller figur saknas”), lärarens kommentar: ”Det ser ut som man drar snett i
figuren. Ändra alla uppgifter som har med spännkraft att göra, och kalla spännkraften F_s.” Läraren förtydligade
att s är ett index: \(F_s\) i formler och F med nedsänkt s i figurer, aldrig ett synligt understreck.

## Beslut

- Spännkraften i snören, rep, linor, vajrar, trådar och kedjor skrivs \(F_s\) i Fy1 och Fy2: i uppgift, facit,
  ledtråd och delkort. Flera spännkrafter skrivs \(F_{s1}\), \(F_{s2}\), \(F_{sA}\) och \(F_{sB}\).
- I figurer: `F<tspan baseline-shift="sub" font-size="…">s</tspan>` (cirka 0,77 av textens storlek).
- I alt-texter (aria-label, title) skrivs ”Fs”, på samma sätt som de redan skriver ”Fg”.
- Komposanter av spännkraften heter fortfarande \(F_x\) och \(F_y\) (regeln från 2026-12-08).
- Ersatta beteckningar: \(S\), \(S_1\), \(S_2\), \(T\), \(T_1\), \(T_2\), \(F_S\), \(F_{\text{rep}}\), \(F_{\text{lina}}\),
  \(F_{\mathrm{vajer}}\), \(F_{\mathrm{tråd}}\), \(F_{\mathrm{snöre}}\), \(F_k\), samt ett ensamt \(F\) där det
  betyder spännkraften (hiss- och kranvajrar, rep vid lutande plan, strängar i vågrörelse).

## Figuren i 4.896

Repet från den främre pulkan till Elsa lutade uppåt, fast texten säger att kraften är vågrät. Repet går nu
vågrätt (y = 100) från pulkans front till Elsas händer, och båda armarna når ned till det.

## Omfattning

Verktyg: `tools/fy-spannkraft-fs-2026-12-21.py` (torrkörning utan flagga, `--visa` visar ändringarna, `--skriv`
skriver). Skriptet ändrar råtexten och bevarar formateringen, och en andra körning ändrar ingenting.
151 uppgifter i Fy1 och 25 i Fy2 har ändrats.

Särfall i skriptet:

- 4.239 och 4.418: svarsraden respektive jämviktsraden var löptext (”S(x) = 30(1 − x/3,0) N”,
  ”F_A − mg − S = 0”). De har skrivits om som formler.
- 4.135: magnetens sydpol S står kvar. Facitfigurens \(F_{\text{snöre}}\) har blivit \(F_s\).
- Fy2 vågor: `\sqrt F` och `\dfrac F\mu` har fått klamrar (\(\sqrt{F_s}\), \(\dfrac{F_s}{\mu}\)).

## Inte ändrat (medvetna avgränsningar)

- Kraftvektorer (3.336, 3.344, 3.632, 3.641, 3.669, 3.709, 3.710, 3.722, 4.950): \(F_1\) och \(F_2\) är där
  allmänna krafter i vektoraddition.
- Arbete \(W=F\cdot s\) (5.19, 5.229, 5.360, 5.526, 5.534, 5.880): \(F_s\cdot s\) skulle blandas ihop med
  sträckan s.
- 5.172 (fjäderkraft), 4.1395 (F är resultanten), 4.1032 (”kraften från sladden på lampan” i N3-notation).
- Kopplingar mellan fordon (dragstång 4.1331, 4.1406).
- Temperatur T (6.198, 6.541), periodtid T (Fy2 2.43, 2.505), enheten tesla (Fy2 3.532).
- Gravitation \(F_S\) (solen, 4.22 och 4.1237).
- 4.1397 hade redan \(F_s\).

## Kontroller

- Båda bankerna är giltig JSON och `node --check` går igenom. `git diff --check` är rent, och inga nya `<p></p>`.
- Alla 2 000 formler i de ändrade uppgifterna har renderats med KaTeX (throwOnError) utan fel.
- Figurtexterna har mätts i Chromium. Inga nya överlapp och inga texter hamnar utanför bilden.
- Följande har renderats och lästs: 4.896, 4.317, 4.135, 4.239, 4.418, 4.1112, 6.316 och Fy2 2.404.
- Regressionstest: `tools/fy-spannkraft-fs-2026-12-21.test.js`.
