# Ma2c rotekvationer: påfyllnad 2026-12-09 (omgång 20)

Det här är omgång 20 i den löpande Ma2-påfyllnaden. Föregående omgång finns i
`agent/MA2_MULTIPLICERA_PARENTESER_2026-12-09.md`. Användaren bad 2026-12-09 att området VVS och fastighet skulle hoppas
över.

Området `rotekvationer` (bara Ma2c, kapitel 2) hade 46 kort. Omgången lägger till 32 nya kort, 2.1838–2.1869, med `tillagd`
”ma2 rotekvationer 2026-12-09”. Nu har området 78 kort.

## Filer

- **Byggskript:** `tools/bygg-ma2-rotekvationer-2026-12-09.py`, som använder `tools/ma2_omgang_hjalp.py`.
  - Varje svar kontrolleras redan i skriptet genom att det sätts in i ekvationen.
  - Ekvationer med flera lösningar har svarsstrukturen mängd.
- **Test:** `tools/ma2-rotekvationer-2026-12-09.test.js` finns i båda repona.
  - Uppgiftslabbets test:
    - sätter in varje svar i sin ekvation;
    - kontrollerar att de falska rötterna −3, 0 och −3 i 2.1860, 2.1861 och 2.1864 inte löser ekvationen;
    - kontrollerar metadata, nivåer, facitregler, flerval och pq-formeln;
    - kontrollerar att inga svar upprepas i området.
  - Kunskapsgymmets test kontrollerar med appens egna rättningsfunktioner att talsvar, svar med enhet, alla lösningar och
    flervalen rättas rätt. Det kontrollerar också att falska rötter som −3 i 2.1860 underkänns.
- **Befintligt beteende i rättningen:** Appen godtar 2 som svar för 1,5 i 2.1869, eftersom avrundning till heltal är tillåten
  (`rimligAvrundningRatt`). Därför använder testet 2,5 som felexempel.

## Korten

| Nivå | Isolera roten och kvadrera (21) | Falska rötter och kontroll (11) |
|---|---|---|
| 1 (12) | \(\sqrt{x+2}=6\), \(\sqrt{3x}=9\), \(\sqrt{x-6}=5\), kvadratroten ur ett tal är 1,5, \(\sqrt{4x-3}=9\), \(\sqrt{1-x}=3\) (negativt svar), fallhöjd \(t=\sqrt{h/5}\), två lika rötter, \(2\sqrt x=14\) | första steget (flerval), vilket alternativ som är lösningen (flerval), antal lösningar till \(\sqrt{x+2}=-3\) (flerval) |
| 2 (10) | \(\sqrt{4x+9}-2=7\), \(4\sqrt{x+3}=20\), \(\sqrt{x^2+7}=4\), \(10-\sqrt{x+1}=4\), \(\sqrt{x/3}=4\), bromsspår \(v=\sqrt{150s}\), \(\sqrt{x+45}=2\sqrt x\), \(\sqrt{x-3}=0{,}5\), kvadratens diagonal, \(2\sqrt{x+4}=\sqrt{x+4}+6\) | – |
| 3 (5) | horisontavstånd (dubbelt så långt) | \(\sqrt{4x+21}=x\) med pq-formeln, \(\sqrt{12x+1}+1=x\), \(\sqrt{x+1}=\sqrt x+1\), bestäm \(a\) |
| 4 (3) | avstånd från \((x,0)\) till \((6,8)\) | \(\sqrt{2x+3}-\sqrt{x+1}=1\) (två giltiga rötter), \(x-5\sqrt x+6=0\) med \(t=\sqrt x\) |
| 5 (2) | – | \(\sqrt{x+13}+\sqrt x=13\), \(\sqrt{x+3}+\sqrt{2x-1}=\sqrt{7x+2}\) |

Inga kort har miniräknare eller `kgInstruktion`. Ma2 löser andragradsekvationer med pq-formeln, utan grafisk huvudlösning
(undantaget i avsnitt 4 i FACITMALL).

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, ledtråd, flervalskommentarer och facit. Ändringar efter genomläsningen:

- **2.1849 och 2.1864:** ”alltså” togs bort ur facit.
- **2.1864:** Steg 3 fick en tydligare rubrik.

Validatorn har inga anmärkningar. Följande tester går igenom:

- `lektionsomraden`
- `ma2-omgang-4`, `ma2-omgang-6` och `ma2-omgang-9`
- `ma2-pq-metod`
