# Ma2 potensregler: påfyllnad 2026-12-09 (omgång 16)

Omgång 16 i den löpande Ma2-påfyllnaden (se `agent/MA2_ANDRAGRADSEKVATIONER_TILLAMPNINGAR_2026-12-09.md`). Området
`potensregler` (Ma2a/2b/2c, kapitel 2) var det tunnaste i Ma2. Det hade 43 kort, och bara 6 av dem låg i delmomentet Negativa och
rationella exponenter. Omgången lägger till 32 nya kort, 2.1774–2.1805, med `tillagd` ”ma2 potensregler 2026-12-09”. Nu har
området 75 kort, och delmomenten har 32, 27 och 16 kort.

## Filer

- **Byggskript:** `tools/bygg-ma2-potensregler-2026-12-09.py` (med `tools/ma2_omgang_hjalp.py`). Uttryckssvaren har formatet
  `uttryck`, till exempel `12*x^7`, `4*a^6/b^2` och `20/3`.
- **Test:** `tools/ma2-potensregler-2026-12-09.test.js` finns i båda repona.
  - Uppgiftslabbets test jämför varje uttryckssvar numeriskt med uppgiftens ursprungliga uttryck och räknar om talsvaren. Det
    kontrollerar också rubriker med formel, flerval och att inga svar upprepas i området.
  - Kunskapsgymmets test kontrollerar med appens egna funktioner att följande rättas rätt:
    - uttryck skrivna med och utan multiplikationstecken (`12x^7`, `12*x^7`), och att fel exponent underkänns,
    - bråk och decimaltal,
    - enheten s.
  - nerdamer laddas från CDN i appen, så testet ersätter `algebraisktLika` med en numerisk jämförelse.

## Korten

| Nivå | Förenkla med potensregler (10) | Negativa och rationella exponenter (10) | Bestämma exponenter och tillämpningar (12) |
|---|---|---|---|
| 1 (12) | \(x^4\cdot x^6\), \(y^{12}/y^3\), \((b^4)^3\), \(3x^2\cdot4x^5\), \((2y)^3\), \(x^3\cdot x^4\) (flerval), \(15a^6/5a^2\) | \(2^{-3}\) (flerval), \(36^{1/2}\), \(10^{-2}\) | \(2^n=1\,024\), bakterier som fördubblas |
| 2 (10) | \((x^2y^3)^4\), \(x^3x^7/(x^2)^3\), \((2a^3/b)^2\) | \(6x^{-2}/2x^3\) utan negativa exponenter, \(27^{2/3}\), \(16^{-1/2}\), \(\sqrt[3]{x}\) som potens (flerval) | \(9^4=3^n\), filmer på en hårddisk, ljusets tid från solen |
| 3 (5) | | \((2x^{-1}y^2)^3/4x^{-5}y\), \((8/27)^{-2/3}\) | \(2^n\cdot4^3/8=2^{10}\), kubens sida ur volymen \(125a^9\), största av \(2^{30}\), \(3^{20}\), \(5^{10}\) (flerval) |
| 4 (3) | | \(\sqrt[3]{x^2}\sqrt{x^3}/x^{1/6}\) | \(25^x=125^{x-1}\), papper som viks |
| 5 (2) | | | \(4^x+2^{x+3}\) när \(2^x=5\), \(\frac{2^{50}+2^{48}}{2^{48}-2^{46}}\) |

Två kort har miniräknare: 2.1792 (\(2^{15}\)) och 2.1803 (pappersvikningen). Inga kort har `kgInstruktion`. Uppgiften ”utan negativa
exponenter” i 2.1788 står kvar i frågan, eftersom svarsformen är det som tränas.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, ledtråd, flervalskommentarer och facit. Ändringar efter genomläsningen:

- Sammansatta rubriker som ”… och Potenslagen: …” skrevs om till en rubrik med båda lagarna (2.1796, 2.1797 och 2.1802) och till
  en rubrik för tiopotenser (2.1794).
- Exponentsumman i 2.1802 visas nu i full storlek.

Validatorn har inga anmärkningar. `ma2-omgang-6` och `ma2-omgang-2` går igenom.
