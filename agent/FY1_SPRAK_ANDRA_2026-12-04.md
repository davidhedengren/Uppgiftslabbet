# Fysik 1, andra språkgenomläsningen (från 2026-12-04)

Användaren 2026-12-04: ”börja med fysik 1”, efter korpusjämförelsen med lärarens filer och frisläppta NP. Målet är
att texterna flyter naturligt och inte känns maskinskrivna (stilguiden i
[SPRAKOMSKRIVNING_INSTRUKTION.md](SPRAKOMSKRIVNING_INSTRUKTION.md), avsnittet ”Korpusjämförelse … (2026-12-04)”).

## Arbetssätt

- Ett område (`omr`) i taget, elläran (kapitel 8) först. Varje uppgift och delkort läses för hand med
  `tools/sprak/dump.py fy1 <område>`.
- Bara det som låter maskinskrivet ändras: samma mallmening i många uppgifter, meningar som börjar med ett tal,
  parentesbeteckningar i stället för ord, stela formuleringar, onödiga förbehåll och ”Hur stor …?” i varje uppgift.
  Uppgifter som redan låter naturliga lämnas.
- Ändringarna står per uppgift i `tools/sprak/omskr/fy1_andra_kap<n>.py` (nyckeln `ers`: exakta delsträngsbyten i
  `t`, `spelIntro` och delkortens text) och förs in med `tools/sprak/apply.py`. Facit, svar, nivåer och ID:n ändras
  inte. Facit kontrolleras när ett sammanhang byts (facit i elläran är allmänt skrivna).
- Skydd: `tools/sprak-2026-11-17.test.js`.

## Läge

| Datum | Område | Ändrade | Anmärkning |
|---|---|---:|---|
| 2026-12-04 | strom | 9 av 48 | Mallen ”Genom en ledning går den konstanta strömmen …” fick egna sammanhang (dammsugarrobot, cykellampa, mobilladdare, leksaksbil; 8.83, 8.110, 8.197, 8.199), ”Beräkna …” i stället för ännu en ”Hur stor …?” (8.26, 8.466), ”Förklara med ord” bort (8.86), meningar som började med ett tal eller en parentes (8.464 c, 8.471). |
| 2026-12-04 | laddning | 5 av 52 | Mening som började med ett tal (8.174), mallen ”Ett oladdat föremål får … extra elektroner” fick ett sammanhang (kam, 8.298), förbehållet ”Laddning flyttas bara mellan föremålen” bort (8.299), ”dessutom” bort (8.497), ”står på isolerande stativ” i stället för ”är isolerade från omgivningen” (8.518). Övriga uppgifter låter naturliga. |
| 2026-12-04 | multimeter | 11 av 52 | ”Du ska mäta … Hur ska multimetern kopplas?” och ”Vilka två uttag ska sladdarna sitta i?” stod ordagrant i sju uppgifter vardera; sex respektive tre fick andra enkla formuleringar (8.544–8.558). Stela förklaringar i 8.549 och 8.563. Området har redan ”du” och vardagliga laborationssituationer. |
| 2026-12-04 | seriekoppling | 9 av 53 | Sex uppgifter började med en lös beteckning (”R₁ = 1,2 MΩ och R₂ = 4,9 MΩ.”) och fick ”I kretsen i figuren är …” (8.599–8.617). 8.244, 8.246 och 8.248 hade ordagrant samma text; två fick en fråga respektive ”Beräkna …”. Den återkommande följden ersättningsresistans → ström → delspänningar står kvar, eftersom NP och lärarens prov bygger uppgifter så. |
| 2026-12-04 | parallellkoppling | 10 av 72 | 8.249–8.251 var ordagrant lika och började med ”Resistorerna 8 Ω och 12 Ω …”; nu tre olika naturliga meningar. Lösa beteckningar först i meningen (8.608, 8.610, 8.613, 8.708), mallen från seriekopplingen (8.247), ”Härled formeln …” (8.129) och ”Motivera ditt svar.” (8.17). |
| 2026-12-04 | kretsar | 6 av 72 | Fel rättat: delkorten i 8.416 och 8.435 hade dubbla stycketaggar och inledningen även i frågan. ”Jonerna är positiva och enkeljoniserade” blev ”som var och en har laddningen +e” (8.473), onödigt förbehåll bort (8.431), korta meningar ihop (8.580, 8.582). Resistivitetsuppgifterna låter naturliga; Fördjupning-rubrikerna (8.439–8.444) står kvar enligt beslutet 2026-11-27. |
| 2026-12-04 | coulomb | 7 av 71 | Delkortens mellanresultat hade maskinprecision (”0,239733 mN”, ”99,8889 µN och 28,768 µN”, ”0,126561 µC”) och avrundades som en lärare skulle skriva dem; toleranserna (cirka 2,5 %) rymmer det (8.21, 8.22, 8.23, 8.121, 8.479, 8.491). ”En stillastående kula … hänger i en tråd” blev ”hänger stilla” (8.482). |
| 2026-12-04 | falt | 18 av 67 | Ordagranna mallar med nya tal fick egna sammanhang eller annan frågeform: fältet i P av två laddningar (8.353, 8.356, 8.359), elektronens acceleration (elektronrör, 8.352, 8.355, 8.358), ±3 µC kring P (8.351, 8.360), plattorna och fältet åt höger (8.102, 8.333, 8.342). ”Ett homogent elektriskt fält” (8.329), ”Härled … en formel” (8.169). Mellanresultat med maskinprecision avrundade (8.47, 8.59, 8.104, 8.106, 8.115). |
| 2026-12-04 | potential | 8 av 68 | Ordagranna mallar med nya tal: ”En positiv laddning q = 5,0 µC flyttas till en punkt där potentialen är lägre med …” (8.286, 8.289, 8.292), ”En partikel med laddningen −2e förflyttas …” (8.287, 8.293), ”… förlorar … J elektrisk potentiell energi” (8.274). ”Från vila” i stället för ”stillastående” där det låter naturligare (8.143, 8.275). |
| 2026-12-04 | kopplingar | 27 av 256 | Drillserien om ems och inre resistans (8.207–8.241) bestod av samma meningar med nya tal; 15 uppgifter fick vardagliga sammanhang (ficklampa, leksaksbil, värmetråd, radio, kortslutning med en metallbit) eller annan frågeform. Nio serie-parallellkretsar började med en lös beteckning (”R₁ = 4 Ω ligger i serie med …”) och tre med ”R₁ = …, R₂ = … och R₃ = ….” (8.4, 8.43, 8.53, 8.133, 8.252–8.256, 8.614, 8.615, 8.619). Övriga mallar (”Hur stor effekt har lampan?” m.fl.) är korta figurfrågor som får stå. |
| 2026-12-04 | kapitel 5 (rorelsemangd, kollisioner, arbete, rorelseenergi, effekt, blandat_energi) | 8 av 634 | Kapitlet skrevs om grundligt 2026-11-17 och 2026-11-27 och låter naturligt. Kvar var vagnkrockar som började likadant (luftspår, kardborreband, två vagnar mot varandra; 5.49, 5.84, 5.177), samma inledning i de ballistiska pendlarna (5.462, 5.463) och ”Planets lutningsvinkel α uppfyller tan α = …” (5.223, 5.542, 5.550). Korta återkommande frågor som ”Hur stor impuls får bollen?” står kvar; läraren skriver så. Noterat men inte ändrat: 5.217 och 5.538 har samma rep, kraft, sträcka och farter och skiljer sig bara i massan. |
| 2026-12-04 | kapitel 3 (acceleration, at_diagram, konstacc, st_diagram, vektorer, vt_diagram) | 6 av 360 | Drillistorna 3.380–3.384 hade samma inledning (”En partikel rör sig längs en rät linje …”) och 20 delfrågor i telegramstil (”Farten i B är 3,0 m/s 15 s efter A, och AB = 247,5 m.”); de fick ett fordon som passar farterna (bil, tåg, motorcykel) och hela meningar. Talen och svaren är oförändrade; facit nämner inte partikeln. 3.733 hade samma inledning som 3.349. ”Skala: 1 ruta = …” står kvar (lärarens egen formulering). |
| 2026-12-04 | kapitel 7 (varme, fasandring) | 25 av 232 | ”Bortse från eventuella värmeförluster till omgivningen.” stod ordagrant i 39 uppgifter: bort där kärlet redan är välisolerat, en termos eller en isolerad bägare (7.29, 7.115, 7.118, 7.223), annars ibland ”Bortse från värmeförluster.” eller ”Ingen värme går förlorad till omgivningen.”. Meningar som började med ett tal (”2,30 kg bly läggs i …”, ”0,025 kg mjölk … hälls i …”) fick ett subjekt (”En blybit med massan 2,30 kg …”, ”Erik häller …”). 26 tester för kapitlet ger samma resultat före och efter. |
| 2026-12-04 | kapitel 7 del 2 (varme, fasandring) | 89 av 232 | Meningar som började med ett tal (”0,40 kg vatten värms …”) fick subjekt, person eller sammanhang, skrivna för hand. Tal och facit oförändrade. |
| 2026-12-04 | kapitel 2 (densitet, enheter, matnogg, medelhastighet) | 32 av 417 | Talförst-meningar fick subjekt, densitetsomvandlingarna varierades, telegramstilen i 2.291–2.319 skrevs som hela meningar och 2.291:s avbrutna inledning lagades. matnogg utan ändring. |
| 2026-12-04 | kapitel 6 (arkimedes, gaslagen, tryck, vatsketryck) | 57 av 519 | Telegramstil med data i parenteser (6.466–6.512, 6.513–6.548) skrevs som hela meningar, tomma <p></p> och <br> städades. tryck utan ändring. |
| 2026-12-04 | kapitel 9 (alla tolv områden) | 12 av 609 | Sex klonade aktivitetskort fick egna sammanhang, talförst-meningar fick subjekt. Övriga områden utan ändring; viktfaktorn i straldoser står kvar i frågan. |
