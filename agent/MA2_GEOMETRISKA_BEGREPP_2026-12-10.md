# Ma2 geometriska begrepp och definitioner: påfyllnad 2026-12-10 (omgång 24)

Det här är omgång 24 i den löpande Ma2-påfyllnaden. Föregående omgång finns i `agent/MA2_EXPONENTIALGRAF_2026-12-10.md`.
Användaren bad om att fortsätta (”fortsätt”) och om att vara noga med alla kontroller efteråt (figurer, språk och format).

Området `geometriska_begrepp_definitioner` (Ma2b/2c, kapitel 3) hade 49 kort. Omgången lägger till 32 nya kort, 3.2178–3.2209,
med `tillagd` ”ma2 geometriska begrepp 2026-12-10”. Fördelningen är 12 kort på nivå 1, 10 på nivå 2, 5 på nivå 3, 3 på nivå 4 och
2 på nivå 5. Nu har området 81 kort. 17 av korten har en figur.

## Innehåll

- **Geometriska grundbegrepp:**
  - vinkeltyper;
  - komplement- och supplementvinklar, även i ekvationer;
  - bisektris;
  - romb, rektangelns diagonal och vilken fyrhörning som alltid är en annan;
  - triangeltyp ur två vinklar.
- **Vinkelregler och cirklar:**
  - sidovinklar och vertikalvinklar, även med uttryck i \(x\);
  - likbelägna vinklar och alternatvinklar vid parallella linjer, och vinklar på samma sida om transversalen;
  - bruten linje mellan parallella linjer;
  - linjen genom \(C\) parallell med \(AB\) (vinkelsummans bevis);
  - korda, diameter, radie och tangent;
  - vinkelsumma i triangel, fyrhörning och månghörning, även med okänt antal hörn;
  - regelbundna månghörningar;
  - parallellogram;
  - vinklar i förhållandet 2 : 3 : 4 : 6.
- **Nivå 5:**
  - kedja av likbenta trianglar (\(AB=AC\), \(AD=BD=BC\));
  - bisektriserna i en triangel (\(\angle BIC=130^\circ\)).

## Regler som har följts

- Varje facit är en steglista som har regeln utskriven i en rubrik, till exempel \(u+v=180^\circ\), \(u=v\), \(A+B+C=180^\circ\) eller \((n-2)\cdot180^\circ\).
- Inga FORBJUDET-ord och ingen `kgInstruktion`.
- Inga svar upprepas i området, och inga frågetexter är lika. Validatorn flaggade först två par med samma frågetext (3.2178/3.2187 och 3.2179/3.2190). De är omformulerade, och validatorn har nu inga anmärkningar.
- Inga kort kräver miniräknare. Vinkelsvaren godtas med och utan gradtecken. Antal hörn och \(x\) i 3.2191 saknar enhet.

## Figurgranskning

Alla 32 kort är renderade och lästa: fråga, figur, ledtråd och facit. Figurerna granskades igen efter ändringarna nedan.

Ändringar efter första renderingen:

- **3.2178 och 3.2187:** punkten \(O\) låg på en linje. Den placeras nu i ett tomt vinkelfält.
- **3.2189:** bisektrisens vinkelben gick utanför bilden. Spetsen är flyttad.
- **3.2201:** linjen genom \(C\) och bokstaven \(C\) låg utanför bilden. Triangeln är mindre.
- **3.2204:** \(A\) låg på transversalen och flyttades.

`granska-svg.js` ger fyra slags anmärkningar för de nya korten:

- `ANGLE_ARC_REVIEW` (info);
- vinkelbågsvarningar, där verktyget parar ihop bågar med fel ben, till exempel i den brutna linjen 3.2198 och bisektriskortet 3.2209;
- bakgrundsrektangelns kantnotis.

Samma slags vinkelbågsvarningar finns på cirka 200 ställen i Ma2. Bågarna är kontrollerade i renderingen.

## Filer

- **Byggskript:** `tools/bygg-ma2-geometriska-begrepp-2026-12-10.py` (med `tools/ma2_omgang_hjalp.py`). Det kontrollerar
  figurernas vinklar med `assert`.
- **Test:** `tools/ma2-geometriska-begrepp-2026-12-10.test.js` i båda repona.
  - Uppgiftslabbets test kontrollerar metadata, nivåer, regler, att figurernas texter och linjer ligger inom bilden, unika svar och frågetexter, och det räknar om varje svar.
  - Kunskapsgymmets test använder appens rättningsfunktioner för att kontrollera vinkelsvar med och utan gradtecken, felaktiga svar och flerval.
