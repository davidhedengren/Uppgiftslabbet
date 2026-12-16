# Kvalitetslyftet fas 4: återkoppling i Fy1, tre omgångar (2026-12-16)

Del av `agent/KVALITETSLYFT_2026-12-16.md`. Session: Claude Code (Opus 5.5). Underlag:
`granskning/2026-12-16/aterkoppling.md`.

## Vad som gjordes

De generiska kommentarerna ”Pröva sambandet för de givna villkoren.” (fel svar) och ”Se förklaringen i facit.”
(rätt svar) är ersatta med handskrivna kommentarer i **33 spelbara delkort** (102 kommentarer):

| Område | Kort |
|---|---|
| `kopplingar` (16, flest i listan) | 8.5c, 8.37c, 8.46b, 8.54a, 8.54d, 8.93d, 8.95c, 8.96b, 8.96c, 8.98d, 8.99c, 8.126a, 8.126b, 8.126c, 8.162c, 8.164c |
| `kretsar` (4, samma kapitel) | 8.8d, 8.76b, 8.76c, 8.82c |
| `nuklider` (13) | 9.21c, 9.33a, 9.33b, 9.33c, 9.36b, 9.36c, 9.40a, 9.40c, 9.59b, 9.64a, 9.65c, 9.67b, 9.67c |

- Bygg: `python tools/bygg-fy1-aterkoppling-2026-12-16.py --skriv`. Varje kommentar står utskriven i skriptet
  tillsammans med alternativets text och den gamla kommentaren. Skriptet kontrollerar att bara `kommentar` ändras
  (text, alternativ, `rättSvar`, id:n och alla andra uppgifter är oförändrade) och att varje alternativ i kortet har
  fått en rad.
- Arbetssätt: för varje kort räknades uppgiften (och de andra delarna) först, sedan skrevs en kommentar per
  felsvar: vilket tankefel som ger svaret och vad eleven ska tänka på i stället. Kommentaren på det rätta svaret
  förklarar kort varför det stämmer, utan att upprepa hela facit. Ingen mall, varje text gäller just det svaret.
- Kommentarerna avslöjar inte andra delars svar. Exempel: 8.54a nämner inte I₂ (del b), 8.98d inte ledningens
  resistans (del a), 9.64a inte neutronantalet (del b) och 9.59b inte massan i kg (del a). Testet kontrollerar att
  inget tal ur en annan dels `rättSvar` står i en kommentar om det inte redan står i kortet.
- Frågetexterna är oförändrade. Användarens förslag att ge 8.5c en egen situation (Amir och köket) hör till fas 5.

## Före och efter (exempel)

**Fy1 8.5c** (kylskåpsdörren står öppen), felsvaret ”Kylskåpet kyler hela rummet.”

- Före: ”Pröva sambandet för de givna villkoren.”
- Efter: ”Luften som strömmar ut ur skåpet är kall, men vart tar värmen vägen? Kylskåpet lämnar den genom baksidan,
  alltså i samma rum. Dessutom blir elenergin som kompressorn använder värme. Rummet blir därför varmare.”

**Fy1 8.96b** (säkring 10 A, apparater på 2 800 W), felsvaret ”Nej, totalströmmen är cirka 2,8 A.”

- Före: ”Pröva sambandet för de givna villkoren.”
- Efter: ”2,8 är totaleffekten i kilowatt, inte strömmen i ampere. Strömmen får du ur \(P=UI\): dela totaleffekten
  i watt med spänningen 230 V.”

**Fy1 8.76b** (våt och torr hud), felsvaret ”Inget av fallen.”

- Efter: ”230 mA är mer än dubbelt så mycket som 100 mA. Kontrollera att du jämför i samma enhet: 230 mA är 0,230 A
  och 100 mA är 0,100 A.”

**Fy1 9.65c** (fusion och fission), felsvaret ”Alla reaktioner frigör energi oavsett produkter.”

- Efter: ”Om produkterna har mindre total bindningsenergi måste energi tillföras i stället. Att slå ihop två
  järnkärnor skulle till exempel kräva energi. Det är produkternas bindningsenergi som avgör.”

Rätt svar, 8.162c (kallstart): ”Den större inre resistansen gör strömmen mindre, \(I=\mathcal E/(R+r)\).
Startmotorns resistans är densamma, så den får mindre effekt, \(P=I^2R\).”

Skärmbilder (felsvar, kommentarer och facit): `granskning/2026-12-16/fas4/` (mobil 8.5c, 8.162c, 9.65c och dator
8.82c, det enda kortet med flera rätta alternativ).

## Kontroller

- `tools/kvalitetslyft-fas4-fy1-2026-12-16.test.js` (4 test): ingen generisk kommentar och minst 60 tecken per
  alternativ, alla kommentarer olika, samma rätta alternativ och `rättSvar`, inga tal från andra delars svar,
  stickprov på tankefelen. Faller på banken före ändringen (2 av 4).
- `tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs`: Kunskapsgymmets flervalsvy med master-banken på mobil
  (390 × 844) och dator (1280 × 900). Alla fel alternativ markeras, Kontrollera och facit; varje kommentar visas
  under sitt alternativ, KaTeX renderas, inga sidfel. Skärmbilder av fyra kort (mobil och dator, med och utan formler) lästa i
  sin helhet; alla 102 kommentarer lästa i byggskriptet.
- `tools/kg-sjalvrattning-kontroll.cjs fy1` på de 23 uppgifterna: 93 kort, 0 fel.
- Validatorn: `GENERIC_FEEDBACK` 147 → 124 uppgifter, ERROR 1 322 och WARNING 133 oförändrade.
- Äldre tester: `fysik1-kopplingar`, `fysik1-kretsar`, `fysik1-nuklider`, `fysik1-*-facit-2026-11-04` (eleffekt,
  ems, blandade kopplingar), `felrapporter-2026-10-26-1531`, `granska-uppgifter`, `variantnyckel` går igenom.
  `saknat-underlag-2026-11-06` (3 fel) och `sprak-2026-11-17` (1 fel) faller lika före och efter.
- JSON, `node --check`, `git diff --check`, inga nya tomma `<p></p>`.
- Återkopplingslistan ombyggd: Fy1 93 → 60 kort med generisk kommentar på fel svar (178 → 111 alternativ). Kort med
  ”Pröva sambandet …”: 73 → 40.

## Andra omgången: kärnfysikens övriga områden (42 kort)

Samma session, efter användarens ”fortsätt”. Bygg: `python tools/bygg-fy1-aterkoppling-karnfysik-2026-12-16.py --skriv`
(använder första skriptets `main`, som nu också klarar fristående uppgifter med egna alternativ, till exempel 9.283).
128 kommentarer i 42 kort:

| Område | Kort |
|---|---|
| `karnreaktioner` (9) | 9.10a, 9.76b, 9.110a, 9.111a, 9.119a, 9.49b, 9.111c, 9.69c, 9.73c |
| `sonderfall` (8) | 9.8a, 9.26b, KG-FY1-BP-04b, 9.72c, 9.47a, 9.47b, 9.47c, 9.47d |
| `aktivitet` (6) | 9.1c, 9.11c, 9.43a, 9.79c, 9.80c, 9.83c |
| `stralning_materia` (5) | 9.2c, 9.7a, 9.7b, 9.7c, 9.283 |
| `straldoser` (4) | 9.15c, 9.89b, 9.91c, 9.95c |
| `fission` (2) | 9.16c, 9.24c |
| `medicinska_metoder` (6) | 9.3c, 9.12c, 9.28c, 9.56b, 9.56c, 9.92c |
| ensamma delkort (2) | 8.2a (`kopplingar`), 9.55a (`aktivitet`) |

- 8.2 och 9.55 har ett enda delkort utan `visaSomDelkort`, så Kunskapsgymmet visar huvuduppgiften (`flera_delar`,
  `rättSvar: [null]`) och delkortets alternativ syns inte. Därför fanns de inte i återkopplingslistan. Kommentarerna
  är ändå omskrivna, så att ingen generisk kommentar finns kvar om delkortet visas senare. Om de ska visas som flerval
  är en fråga för fas 5 (`visaSomDelkort: true`), inte ändrad här.
- Exempel. 9.2c (halveringstjocklek), felsvaret ”Andelen blir exakt noll efter tre skikt.”: ”Tre skikt tar inte bort
  tre tredjedelar. Varje skikt halverar det som är kvar efter de föregående, så det finns alltid en del kvar.” (inte
  12,5 %, som är del a:s svar). 9.26b (elektroninfångning), ”Elektroner har ingen massa.”: ”Elektroner har massa,
  ungefär 0,00055 u, vilket är mer än masskillnaden mellan atomerna här. …” (masskillnaden är 0,000243 u).
  9.47a–d skiljer på kärnorna: kol-11 och syre-15 har protonöverskott, kol-14 och fosfor-32 neutronöverskott, och
  felsvaret räknar ut vad den andra betatypen skulle ge (till exempel 9 protoner och 6 neutroner för syre-15).
- Facit och frågor är oförändrade. Upptäckt men inte ändrat (hör till fas 5 eller en felrapport):
  - 9.10a, 9.76b, 9.110a och 9.111a frågar vilken kärna som bildas, men inledningen säger redan ”… till radon-222”,
    ”… till bly-206”, ”… till uran-234” respektive ”… till uran-235”. Delkortet blir därför en läsuppgift.
  - 9.111c (och 9.49b) har facitformeln \(p_\alpha+p_{Pb}=0\); i 9.111c är dotterkärnan uran, inte bly.
  - 9.72c:s facit har ett oskyddat ”<” i ”Om 0 < Δm < 2me …”. Det visas rätt i webbläsaren men bör skrivas med
    `&lt;` eller LaTeX.

Kontroller för andra omgången: testet utökat till 75 kort och 5 test (nytt: inga ”Pröva sambandet …” eller ”Se
förklaringen i facit.” kvar i Fy1), faller på banken före omgången (3 av 5). Webbläsarkontrollen: 73 spelbara kort
på mobil och dator, skärmbilder av 9.49b och 9.283 lästa och sparade i `granskning/2026-12-16/fas4/`.
`kg-sjalvrattning-kontroll.cjs` på de 35 uppgifterna: 131 kort, 0 fel. Validatorn: `GENERIC_FEEDBACK` 124 → 89,
ERROR och WARNING oförändrade. Berörda äldre tester (aktivitet, fission, kärnreaktioner, sönderfall, stråldoser,
strålning, medicinska metoder, formelsamlingen m.fl.) ger samma resultat före och efter; de som faller
(`fysik-formelsamling`, `fysik1-niva3-tunna-2026-10-25`, `fysik1-prosa`, `sprak-2026-11-17`,
`saknat-underlag-2026-11-06`) föll redan.

Läge efter båda omgångarna: ”Pröva sambandet för de givna villkoren.” och ”Se förklaringen i facit.” finns inte kvar
i Fy1 (155 respektive alla förekomster borta). Återkopplingslistan: Fy1 93 → 20 kort med generisk kommentar på fel
svar (178 → 30 alternativ).

## Tredje omgången: övriga generiska kommentarer (21 kort)

Samma session, efter användarens andra ”fortsätt”. Bygg: `python tools/bygg-fy1-aterkoppling-ovriga-2026-12-16.py
--skriv` (första skriptets `main`, som nu också klarar alternativ som saknar `kommentar`). 59 kommentarer i 21 kort:

| Område | Kort | Tidigare kommentar på fel svar |
|---|---|---|
| `coulomb` (6), `laddning` (1) | 8.21a, 8.23a, 8.24a, 8.57a, 8.74a, 8.159b, 8.67c | ”Kontrollera laddningarnas tecken.” |
| `potential` (5) | 8.144b, 8.150c, 8.151a, 8.151b, 8.814 | ”Följ potentialskillnaden och använd de givna värdena.”; 8.814 saknade kommentarer |
| `varme` (4) | 7.11, 7.125, 7.126, 7.128 | ”Jämför med förklaringen i facit.” (”Detta stämmer.” på rätt svar) |
| övriga (5) | 2.345, 4.469, 4.1052, 5.725, 9.548 | ”Det är tvärtom.” |

- Coulomb- och laddningskorten hade ordagrant samma tre kommentarer. Alla tre är omskrivna per kort, med kortets egna
  laddningar och avstånd och olika tankefel: att den större laddningen drar till sig den mindre (8.74a), att lika
  stora laddningar med olika tecken tar ut varandra (8.23a), att kraften försvinner på avstånd (8.24a, 8.57a) och att
  kontakten gör kulorna oladdade (8.67c). I 8.67c undviker kommentaren ordet ”försvunnit”, eftersom del b frågar om
  någon laddning har försvunnit.
- Potentialkorten förklarar varifrån felsvaren kommer: 20 mA i 8.144b är 7,5 − 2,5 = 5,0 V utan minustecknet; 48 mA
  och 28 mA i 8.150c är 12 V respektive 7,0 V (potentialer mot jord) delade med 250 Ω i stället för skillnaden; i
  8.814 ger +2 V och −2 V samma belopp men skillnaden 4 V. Riktningsfelen förklaras med att strömmen går från hög
  till låg potential.
- Värmekorten: 7.125 använder ΔT = E/(cm) (minst c ger störst temperaturökning); 7.128 förklarar varför ledning och
  strömmande luft kräver ett ämne.
- I ”Det är tvärtom”-korten byttes bara den generiska kommentaren och ”Rätt.” (4.1052, 5.725, 9.548). De andra
  kommentarerna var redan skrivna för just det svaret (”Förflyttningen är noll efter ett helt varv.”) och står kvar.
- Räknat: 8.144b 10 V / 250 Ω = 40 mA; 8.150c 5,0 V / 250 Ω = 20 mA, 12/250 = 48 mA, 7,0/250 = 28 mA; 8.814 B och D
  (båda −2 V). Facit och rättning är oförändrade.

Kontroller för tredje omgången: testet utökat till 91 + 5 kort och 6 test (nytt: alla felaktiga alternativ i Fy1 har
en kommentar, och ”Det är tvärtom”-korten prövas för sig); det faller på banken före omgången (4 av 6).
Webbläsarkontrollen: 94 spelbara kort på mobil och dator. Skärmbilder lästa av 8.144b, 8.814, 4.1052 och 8.67c
(mobil och dator); 8.144b och 8.814 sparade i `granskning/2026-12-16/fas4/`. `kg-sjalvrattning-kontroll.cjs` på de 20
uppgifterna: 50 kort, 0 fel. Validatorn: `GENERIC_FEEDBACK` 89 → 70, `MISSING_FEEDBACK` 43 → 42, ERROR och WARNING
oförändrade. Berörda äldre tester (coulomb, värme, medelhastighet, strålning, felrapporter 2026-10-21, 11-01 och
11-16, `granska-uppgifter`, `variantnyckel`) ger samma resultat före och efter; `fysik1-varme` (2) och
`saknat-underlag-2026-11-06` (3) föll redan.

Läge efter tre omgångar: Fy1 har inga generiska kommentarer på fel svar och inga felaktiga alternativ utan kommentar
(återkopplingslistan: Fy1 0 | 0 | 66 | 0). Totalt 96 kort och 289 kommentarer.

## Nästa steg

1. Ma1a (`uppgifterma1.js`): 26 felaktiga alternativ utan kommentar i återkopplingslistan, i områden som
   `bestamma_linjar_funktion` och `definitionsmangd_vardemangd`.
2. Därefter Ma3c (`uppgiftermato1.js`, 15 alternativ utan kommentar).
3. Sist, med lägre prioritet: 66 Fy1-kort har ”Rätt.” på det rätta svaret. Kommentaren syns alltid efter svaret och
   bör förklara kort varför svaret stämmer. Fy2 har 4 kort med generisk kommentar och 17 alternativ utan kommentar.
