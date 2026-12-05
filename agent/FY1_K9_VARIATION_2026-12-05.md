# Fy1 kapitel 9: varierade kort i EM-strålning, sönderfall och fusion (2026-12-05)

Omgång 13 (användaren: ”fortsätt, men skippa mätnoggrannhet också”). Mätnoggrannhet, standardmodellen, medicinska
metoder och strålning–materia fylls inte på.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| em_stralning | 9.700–9.716 | 8 / 5 / 4 | trådlös dörrklocka (våglängd), fjärrkontroll (frekvens), värmekamera (flerval), eV till J, natriumlampa (fotonenergi), frekvens ur energi, solljusets tid till jorden, starkare ljus av samma färg (flerval), fotoner i en joule, radar (avstånd), solcell av kisel (längsta våglängd), radioteleskop 21 cm (MHz), UV-lampans effekt, fotoner från en mobilmast, laserns våglängd ur antalet fotoner, gamma jämfört med ljus, två lampor med samma effekt |
| sonderfall | 9.720–9.734 | 6 / 6 / 3 | natrium-24 och syre-15 (vilket grundämne, flerval), teknetiumfoton i J, kalium-40 → kalcium-40 (vilket sönderfall), massminskning ur energi, två gammafotoner från nickel-60, neutroner efter beta-plus, protoner och neutroner efter beta-minus, elektronens energi vid kol-14, kobolt-60 ur atommassor, två beta-minus i rad, elektroninfångning i kalcium-41, beta-plus i kol-11 med elektronmassor, radon-222 i flera steg, antineutrinons energi vid fosfor-32 |
| fusion | 9.740–9.754 | 5 / 8 / 2 | okänd partikel vid D–D (flerval), massa ur 5,0 MJ, vilken reaktion som är fusion (flerval), heliumkärnans energi vid D–T, solens effekt ur massförlusten, reaktioner som värmer vatten, tritium ur litium, energi ur 1 kg väte, beryllium-7 och kväve-13 i stjärnor, reaktorns massminskning per dygn, tritium per dygn i ett kraftverk, solens väteförbrukning, kraften som måste övervinnas (flerval), energi per nukleon i fission och fusion |

Totalt 47 kort, åtta flerval, inga figurer (situationerna är enkla att föreställa sig utan bild). Konstanter (h, c, e,
u, elektronmassan, 931,5 MeV/u) står inte i frågor eller ledtrådar. Byggskriptet kontrollerar att
h = 6,63·10⁻³⁴ / 6,626·10⁻³⁴, c = 3,00·10⁸ / 2,998·10⁸ och 931,5 / 931,49 MeV/u ger samma avrundade svar vid
kortets värdesiffror. Vattnets specifika värmekapacitet står i `kgInstruktion` (9.745). Svaren lagras oavrundade.
Byggskript `tools/bygg-fy1-k9-variation-2026-12-05.py`, korten också i `agent/FY1_K9_VARIATION_2026-12-05.json`.

## Kontroll

- Fråga, ledtråd, alternativ och facit för alla 47 kort renderade med KaTeX (inga fel) och genomlästa.
- Svaren räknas om oberoende i `fysik1-stralning`, `fysik1-sonderfall` och `fysik1-fusion` (nya fall sist med
  kommentaren ”varierade kort 2026-12-05”). Hela Fy1-testsviten har inga nya fel, och bankvalidatorn har inga
  anmärkningar på de nya korten.

## Språkgenomgång samma dag

Efter användarens påminnelse (”ser du till så alla språkkrav osv stämmer med alla nya uppgifter du gör?”) gicks
alla 47 kort igenom mot `agent/SPRAKOMSKRIVNING_INSTRUKTION.md`, `FORBJUDET` och `agent/FACITMALL.md`. 33 kort
ändrades:

- ”Bestäm” byttes mot varierade frågor (9.700, 9.701, 9.704, 9.711, 9.714, 9.733, 9.749).
- Korta meningar slogs ihop (9.728, 9.743, 9.740), och ”ungefär” togs bort (9.702 ledtråd, 9.754).
- Givet och sökt lades först i facit i alla flerstegsuppgifter (26 kort).

Ändringarna görs i byggskriptet. Korten sattes om i banken med `tools/sprak/objektredigering.py` och har
oförändrade ID:n. Testerna för kapitel 9 är gröna.
