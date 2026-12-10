# Ma3c deriveringsregler: påfyllnad 2026-12-10 (omgång 30)

Användaren bad 2026-12-10: ”gör likadant med deriveringsregler i ma3c, här behöver mycket mängdträning”. Det betyder två
omgångar efter varandra på området, som för räta linjens ekvation och faktorisering i Ma2. Det här är den första omgången.

Området `deriveringsregler` (mato1, kapitel 2, `kurs` 1b och 1c) hade 79 kort. Omgången lägger till 32 nya kort,
2.1698–2.1729, med `tillagd` ”ma3 deriveringsregler 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2.
Nu har området 111 kort. Korten byggs med samma hjälpmodul som Ma2-omgångarna (`ma2_omgang_hjalp.Omgang` med
`fil='uppgiftermato1.js'`).

## Innehåll

- **Mängdträning:** derivera polynom term för term (\(5x^2\), \(x^4-6x\), \(2x^3+x^2\), \(8-3x+x^2\), \(9-4x\), \(3x^4-2\),
  \(0{,}5x^2+4x\)). Bråkkoefficienter (\(\frac{x^5}{5}\), \(\frac{x^3}{3}-\frac{x^2}{2}+x\)) och variabeln \(t\)
  (\(s(t)=4t^2+3t\)).
- **Potenser med negativa exponenter och bråkexponenter:** \(4\sqrt x\), \(\frac3x\), \(x\sqrt x+\frac{4}{\sqrt x}\), samt
  \(f'(9)\) för \(6\sqrt x\) och \(f'(-1)\) för \(\frac5x\).
- **Skriva om först:** \(x^2(x+3)\), \((x-3)^2\), \(\frac{x^3+2x}{x}\) och \((2x-1)(x+3)\). Produkt- och kedjeregeln hör till
  Ma4 och används inte.
- **Derivatans värde:** \(f'(3)\), \(f'(-2)\), cirkelns area \(A'(4)=8\pi\) och fritt fall \(s'(3)=30\) m/s.
- **Flerval:** derivatan av \(3x^2+7\) och Sams fel när \(\frac{1}{x^2}\) deriveras.
- **Nivå 3–5:** när \(f'(x)=0\), \(a\) ur \(f'(2)=4\), \(a\) och \(b\) ur två derivatavärden, punkten där tangenten har
  lutningen 6, \(x\) där \(f'(x)=\frac{1}{10}\) för \(\sqrt x\), \(a\) och \(b\) när tangenten har lutningen 0 där \(x=2\), och
  \(k\) så att \(y=8x+k\) tangerar \(y=x^2+2x\).

## Regler

- Formeln eller regeln står i en rubrik i varje facit, till exempel deriveringsregeln för potenser, derivera term för term,
  derivatan av en konstant och att skriva roten eller bråket som en potens.
- Miniräknare enligt användarbeslutet 2026-10-06: symbolisk derivering är tillåten med räknare. Derivatans värde i en punkt
  är utan räknare, eftersom räknarens d/dx ger svaret direkt. Undantaget är \(A'(4)=8\pi\), som har räknare och toleransen
  0,06.
- Inga FORBJUDET-ord, ingen `kgInstruktion` och inga upprepade svar i området. Validatorn har inga anmärkningar.

## Granskning

Alla kort är renderade och lästa. Två rubriker skrevs om (”Sams fel” och potensformen av \(x\sqrt x\) och
\(\frac{1}{\sqrt x}\)), och en rubrik med formel lades till i 2.1729. Omgången har inga figurer.

## Filer

- **Byggskript:** `tools/bygg-ma3-deriveringsregler-2026-12-10.py`, som kontrollerar varje derivata numeriskt.
- **Test:** `tools/ma3-deriveringsregler-2026-12-10.test.js` i båda repona. Uppgiftslabbets test jämför varje derivata med en
  numerisk derivata. Kunskapsgymmets test rättar polynomderivator, talsvar, lösningar och flerval med appens funktioner.
  Svar med rötter eller variabeln \(t\) rättas av nerdamer i appen, så där kontrolleras bara formatet.
