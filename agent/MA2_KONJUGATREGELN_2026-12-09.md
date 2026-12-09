# Ma2 konjugatregeln: påfyllnad 2026-12-09 (omgång 17)

Omgång 17 i den löpande Ma2-påfyllnaden (se `agent/MA2_POTENSREGLER_2026-12-09.md`). Området `konjugatregeln` (Ma2a/2b/2c,
kapitel 1) hade 45 kort, och bara 2 av dem låg på nivå 4. Omgången lägger till 32 nya kort, 1.1273–1.1304, med `tillagd`
”ma2 konjugatregeln 2026-12-09”. Nu har området 77 kort.

## Filer

- **Byggskript:** `tools/bygg-ma2-konjugatregeln-2026-12-09.py` (med `tools/ma2_omgang_hjalp.py`).
  - Utvecklade uttryck har formatet `förenklat_polynom` och faktoriseringar formatet `faktoriserat`, som i områdets äldre kort.
  - Ekvationer med två lösningar har svarsstrukturen mängd och talpar har svarsstrukturen ordnad.
- **Test:** `tools/ma2-konjugatregeln-2026-12-09.test.js` finns i båda repona.
  - Uppgiftslabbets test jämför varje uttryckssvar numeriskt med uppgiftens uttryck och räknar om talsvaren. Det kontrollerar också
    svarsformat, flerval, att figurens texter ligger inom bilden och att inga svar upprepas i området.
  - Kunskapsgymmets test kontrollerar med appens egna funktioner att följande rättas rätt:
    - utvecklade uttryck,
    - talsvar,
    - två lösningar,
    - ordnade svar.

    Faktoriseringar rättas med nerdamer, som bara finns i webbläsaren. Därför kontrollerar testet bara deras format, på samma sätt
    som `ma3-faktorisera-polynom-2026-12-08`.
  - Rättningen godtar 100 för \(9{,}8\cdot10{,}2\) eftersom appen godtar grövre avrundning (`rimligAvrundningRatt`). Det är befintligt
    beteende, så felexemplet i testet är 99,6.

## Korten

| Nivå | Utveckla och räkna (18) | Faktorisera och lösa ekvationer (14) |
|---|---|---|
| 1 (12) | \((x+8)(x-8)\), \((3a-1)(3a+1)\), \((6-t)(6+t)\), \(41\cdot39\), \(21\cdot19\), vilket uttryck (flerval), rektangelns area | \(x^2-36\), \(9y^2-16\), \(4x^2-1\), \((x+10)(x-10)=0\), saknat tal 144 |
| 2 (10) | \((x^3+2)(x^3-2)\), \((2x+5)(2x-5)-4x^2\), \(9{,}8\cdot10{,}2\), \(75^2-25^2\), \((a+b)(a-b)+b^2\), \(1\,001^2-999^2\) | \(50-2x^2\) (bryt ut först), \(4x^2-81=0\), \((x-2)(x+2)=60\), vilket uttryck som går att faktorisera (flerval) |
| 3 (5) | \(\left(\sqrt{11}+\sqrt6\right)\left(\sqrt{11}-\sqrt6\right)\), platta med hål (figur) | \((2x+3)^2-(2x-3)^2\), \((3x-1)^2-(x+5)^2=0\), heltal i följd med kvadratskillnaden 45 |
| 4 (3) | kedjan \((a-2)(a+2)(a^2+4)(a^4+16)\), tyg som förstoras | \(x^4-81\) fullständigt |
| 5 (2) | \(\frac{2\,025^2-1}{2\,024}\) | två positiva udda tal med produkten 2 499 |

Inga kort har miniräknare eller `kgInstruktion`.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, figur, ledtråd, flervalskommentarer och facit. Ändringar efter genomläsningen:

- I figuren i 1.1299 klipptes etiketten 3,5 m till vänster, och etiketten 1,5 m korsade den stora kvadratens kant. Figuren flyttades
  åt höger och hålet åt vänster.
- 1.1303 fick ordet ”positiva” i frågan. Paret −51 och −49 har också produkten 2 499.

Validatorn har inga anmärkningar. Följande äldre tester går igenom:

- `lektionsomraden`
- `ma2-omgang-2`, `ma2-omgang-4`, `ma2-omgang-6` och `ma2-omgang-9`
- `ma2-pq-metod`
