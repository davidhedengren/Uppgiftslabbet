# Kvalitetslyftet fas 4: återkoppling i Fy1, första omgången (2026-12-16)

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

## Nästa steg

Fortsätt i Fy1 med `karnreaktioner` (9 kort), sedan `sonderfall` (8), `aktivitet` (6), `stralning_materia` (5),
`straldoser` (4) och `fission` (2). `medicinska_metoder` (6) sist. Övriga generiska kommentarer i Fy1
(”Kontrollera laddningarnas tecken.”, ”Följ potentialskillnaden …”, ”Det är tvärtom.”, ”Rätt.” på rätt svar) tas
efter ”Pröva sambandet …”. Därefter Ma1a och Ma3c (felaktiga alternativ utan kommentar).
