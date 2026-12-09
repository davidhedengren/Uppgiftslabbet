# Ma2 andragradsekvationer – tillämpningar: påfyllnad 2026-12-09 (omgång 15)

Omgång 15 i den löpande Ma2-påfyllnaden (se `agent/MA2_POTENSFUNKTIONER_2026-12-09.md`). Området
`andragradsekvationer_tillampningar` (Ma2a/2b/2c, kapitel 2) hade 43 kort, och nästan alla handlade om rektanglars area och
omkrets eller ramar. Omgången lägger till 32 nya kort, 2.1742–2.1773, med `tillagd` ”ma2 andragradsekvationer tillampningar
2026-12-09”. Nu har området 75 kort.

## Filer

- **Byggskript:** `tools/bygg-ma2-andragradsekvationer-tillampningar-2026-12-09.py` (med `tools/ma2_omgang_hjalp.py`).
  Skriptet räknar om alla rötter med pq-formeln och stoppar om ett svar upprepar ett annat kort i området.
- **Test:** `tools/ma2-andragradsekvationer-tillampningar-2026-12-09.test.js` finns i båda repona. Uppgiftslabbets test
  kontrollerar metadata, nivåer, rubriker med formel, att inga allmänna rubriker förekommer, flerval, figurer och att varje
  svar stämmer. Kunskapsgymmets test kontrollerar med appens egna funktioner att följande rättas rätt:
  - talsvar med och utan enhet,
  - avrundade svar med räknare,
  - två lösningar,
  - ordnade svar, också när talen står i fel ordning.

## Korten

| Nivå | Andragradsekvationer i geometri (17) | Talproblem och villkor (15) |
|---|---|---|
| 1 (12) | kvadratisk tomt, rund rabatt \(121\pi\), rektangel 3 : 1, kvadratens diagonal, triangel med basen \(2x\), bord 12,25 dm², kvadrat med sidan \(x-1\) | vilken ekvation (flerval), \(x^2=5x\), \(x^2+7=32\), vad Lisa missat (flerval), \((x-3)(x+7)=0\) |
| 2 (10) | altan, kateter med hypotenusan 26, korsande gångar (figur), öppen låda av kartong, parallelltrapets | tal plus kvadrat, udda tal i följd, månghörningens diagonaler, \(1+2+\dots+n\), negativ rot förkastas (flerval) |
| 3 (5) | kateter ur omkrets och hypotenusa, kvadrat som görs om till rektangel | tågresa, biljettpris och intäkt (två svar), tal med kvadratsumman 106 |
| 4 (3) | hage vid mur (figur, villkor väljer roten), stege som glider | två pumpar |
| 5 (2) | rektangel med samma form som resten (figur, gyllene snittet) | rötter där den ena är tre gånger den andra |

Andragradsekvationerna löses med pq-formeln efter normalformen, enligt Ma2-undantaget i `agent/FACITMALL.md` avsnitt 4.
Nollproduktmetoden och kvadratrotsmetoden används där de passar. Fyra kort har miniräknare (2.1748, 2.1759, 2.1763 och
2.1773). Inga kort har `kgInstruktion`.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, figur, ledtråd, flervalskommentarer och facit. Ändringar efter genomläsningen:

- Allmänna rubriker fick formler: ”Längden”, ”Basen”, ”Lösningarna”, ”Bottens mått”, ”Lös”, två ”Kontroll”, ”Dra roten ur”
  och nollproduktrubriken i 2.1751. Rubriken i 2.1749 fick också en formel.
- 2.1752 (\(\sqrt{12{,}25}\)) har inte miniräknare, eftersom det är ett steg som går att göra i huvudet.

Validatorn har inga anmärkningar.

Övriga tester:

- `ma2-omgang-6`, `ma2-omgang-2`, `ma2-pq-metod` och `ma2-pq-runda2` går igenom.
- `sprak-2026-11-17` fallerar på äldre kort i andra områden (2.540, 3.570 och fler). Det felet fanns redan före omgången.
