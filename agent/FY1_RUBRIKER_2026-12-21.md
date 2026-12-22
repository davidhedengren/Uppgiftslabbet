# Fy1: rubriker och formler i facit (2026-12-21)

Omkring tusen facit i Fy1 kapitel 4–8 hade en räkning i löptext utan rubriker. `agent/FACITMALL.md` vill att varje steg har en
rubrik som säger vad som görs, med formeln i rubriken. Facit skrivs om för hand, område för område.

## Så är det gjort

- Texten står i `tools/fy1-rubriker-<område>-2026-12-21.txt`, ett litet format med `#` för rubrik och `$` för formel.
- `python -X utf8 tools/fy1-rubriker-2026-12-21.py [område] [--skriv]` bygger huvudfacit och delkortens facit av samma text.
- `python -X utf8 tools/fy1-rubriker-rakna-2026-12-21.py` räknar efter alla likheter som bara innehåller tal.
- `tools/fy1-rubriker-2026-12-21.test.js` kräver rubrik i varje steg, formel i någon rubrik och att likheterna stämmer.
- Svaren är desamma om inget annat står nedan. Ledtrådar som bara var ett stickord eller gav bort ett mellanled är nya.
- Rubrikerna använder samma namn överallt: ”Rörelsemängd: p = mv”, ”Impuls: I = FΔt”, ”Impulslagen: FΔt = mv − mv₀”,
  ”Rörelsemängden bevaras: m₁v₁ + m₂v₂ = m₁u₁ + m₂u₂” (v före, u efter).

## Områden

| Område | Kort | Datum |
|---|---:|---|
| Rörelsemängd (`rorelsemangd`) | 72 | 2026-12-21 |
| Kollisioner (`kollisioner`) | 120 | 2026-12-21 |
| Resistans och Ohms lag (`kretsar`) | 71 | 2026-12-21 |
| Potential (`potential`) | 67 | 2026-12-21 |
| Seriekoppling (`seriekoppling`) | 51 | 2026-12-21 |
| Parallellkoppling (`parallellkoppling`) | 69 | 2026-12-21 |
| Ström (`strom`) | 47 | 2026-12-21 |
| Laddning (`laddning`) | 52 | 2026-12-21 |
| Multimeter (`multimeter`) | 50 | 2026-12-21 |
| Elektriska fält (`falt`) | 67 | 2026-12-21 |
| Coulombs lag (`coulomb`) | 71 | 2026-12-21 |
| Tryck (`tryck`) | 97 | 2026-12-21 |
| Vätsketryck (`vatsketryck`) | 104 | 2026-12-21 |
| Arkimedes princip (`arkimedes`) | 128 | 2026-12-21 |
| Värme (`varme`) | 126 | 2026-12-21 |
| Fasändring (`fasandring`) | 100 | 2026-12-21 |
| Gaslagarna (`gaslagen`) | 166 | 2026-12-21 |
| Aktivitet och halveringstid (`aktivitet`) | 82 | 2026-12-21 |
| Radioaktivt sönderfall (`sonderfall`) | 41 | 2026-12-21 |
| Nuklider och bindningsenergi (`nuklider`) | 58 | 2026-12-21 |
| Stråldoser (`straldoser`) | 39 | 2026-12-21 |
| Kärnreaktioner (`karnreaktioner`) | 49 | 2026-12-21 |
| Elektromagnetisk strålning (`em_stralning`) | 38 | 2026-12-21 |
| De fyra krafterna (`fyra_krafterna`) | 25 | 2026-12-21 |
| Fission (`fission`) | 34 | 2026-12-21 |
| Fusion (`fusion`) | 34 | 2026-12-21 |
| Medicinska metoder (`medicinska_metoder`) | 38 | 2026-12-21 |
| Standardmodellen (`standardmodellen`) | 24 | 2026-12-21 |
| Strålning och materia (`stralning_materia`) | 28 | 2026-12-21 |

## Rättningar på vägen

- 5.381 b och 5.397 c ger ett avrundat värde i delkortet. Den som räknar vidare med det oavrundade värdet får nu också rätt
  (`svarTabell`).
- 5.591 b, antal vindkraftverk: bara 2664 godtogs, trots att indata har två värdesiffror. Nu godtas även 2660 och 2700.
- Kunskapsgymmets självkontroll av facit (`kvFacit`) prövade varje del med antalet värdesiffror från del a. Det gav två
  falsklarm i Fy1 (4.30 d och 5.591 b). Elevernas rättning har hela tiden varit rätt. Kontrollen använder nu delens eget antal.
- Kollisioner: 58 ledtrådar som ”Rekyl.” och ”Stöt, sedan energiprincipen.” är utskrivna till hela frågor eller råd.
- 5.41 c: ”väga 900 kg” → ”ha massan 900 kg”.
- Testet för kollisioner på nivå 1 (2026-10-24) förbjöd steglistor. Facitmallen är senare och gäller alla facit, så testet kräver dem nu.
- Potential: 34 ledtrådar gällde en annan sorts uppgift (”använd figurens värden” för en elektron i vakuum), var avhuggna
  eller visade en del av facit (8.31, 8.118, 8.165). Alla är nya.
- Svaret gav bara det första av två värden i 8.49 b och c, 8.103 b, 8.117 b, 8.144 c, 8.149 b och c och 8.151 d. Nu står alla.
- 8.147: meningen om att en del ”behöver kontrolleras manuellt” är borttagen, och svaret anger även riktningen.
- 8.31, 8.50, 8.145 och 8.167: ekvationssystemen löses nu med I₃ = I₁ + I₂ och additionsmetoden, med små tal i varje steg.
- Serie- och parallellkoppling: svaret gav bara den första av två eller tre strömmar eller spänningar i 8.16 a, 8.19 b, 8.51 a,
  8.88 a och b, 8.91 a och b, 8.142 a och 8.155 a och b. Nu står alla.
- Ledtrådar som visade lösningen eller var likadana för alla delar är nya (bland annat 8.42, 8.64, 8.85 och 8.124).
- 8.675 och 8.698 hade a) och b) i ett gemensamt svar. Nu har varje del sitt eget.
- Testet för omgång 8 (2026-10-25) förbjöd steglistor. Facitmallen är senare, så förbudet är borta.
- Ledtrådar som hörde till en annan uppgift (bland annat 8.140, 8.197 och 8.199) och allmänna råd som ”Tänk på definitionen” är nya.
- 8.667 och 8.650 har nu ett eget svar för varje del. Delkorten till 8.73 är kopplade till del a och c.
- Svar som ”3,99556 · 10⁵” är avrundade, och 8.312 anger även kraftens riktning.
- Långa facit om influens är uppdelade i korta steg.
- Åtta äldre tester krävde en viss formulering. Där testet skyddade innehåll (10A-uttaget i 8.532, valet av gren i 8.553, den
  mindre laddningen i 8.488 a, 2 h 24 min i 8.636) ändrades facit. Där det bara gällde formen (`=` eller `≈`, steglistor)
  ändrades testet.
- Tryck och vätsketryck: ledtrådar som ”p = ρgh.” och ”Summera skikten.” är nu frågor. 6.1 a avslöjar inte längre b.
  6.63 räknas direkt i mmHg, uppgifter med flera skikt har ett steg per skikt och svar som ”3694,6 N” är avrundade.
- Arkimedes: ”väger därför lika mycket som det vatten” → ”har samma massa som det undanträngda vattnet”, skrivfel i 4.409,
  ”mindre tät” i 6.283, formler som stod som löptext, och ledtrådar i 6.466–6.512 som bara var en formel.
- Svarsraderna i kapitel 2–8 kontrolleras nu i ett svep (`tools/svarstal.js`): talet ska vara det beräknade värdet, rätt
  avrundat till de siffror som visas, med prefix tillåtet. Det ersätter tre äldre tester som styrde antalet siffror.
  Fyra svar var fel avrundade och är rättade: 4.629 b (7 880 N), 5.818 (5,0 m/s), 6.484 (7,43 %) och 8.424 b (0,235 mm).
- 4.135, 4.141, 4.408 och 4.421 har fått jämviktsvillkoren i rubriken.
- Åtta figurer visade index med understreck (”F_luft”). Nu är de nedsänkta: 4.56, 4.87, 4.414, 4.416, 4.418 och 4.422–4.424.
  Lyftkraften heter \(F_L\) även i 4.418 och 4.423.
- Värme och fasändring: energi skrivs \(E=cm\Delta T\), \(E=l_s m\) och \(E=l_å m\) i alla nya facit. Ledtrådarna i 7.55 (”massvägt
  medelvärde”) och 7.133 (avslöjade 66,8 kJ) är utbytta.
- Gaslagarna: ledtrådarna i 6.513–6.548 var bara en formel och är nu frågor. Mellanled som aldrig räknades ut står med,
  och svaren är avrundade. Förklaringar som stod efter svaret (6.38, 6.201, 6.203, 6.362) ligger i lösningen.
- Frågetexter: 6.540 och 6.546 c frågar efter massan, inte vad något väger. 6.86 anger när däckets luft är 5,0 °C, 6.124 vart
  luften leds och 7.159 b frågar efter tiden till kokpunkten.
- Avrundningstesterna för värme, fasändring, gaslagarna och temperatur använder `tools/svarstal.js`.
- Kapitel 9, del 1: 9.141, 9.347 och 9.356 nämner nu nukliden i frågan, så att eleven kan slå upp halveringstiden.
- Delkort som gav ett avrundat värde från en tidigare del har nu en siffra till (9.5 c, 9.19 b, 9.345 d, 9.360 b och c, 9.386 b
  och 9.395 b). Då leder delkortet till samma svar som huvudkortet.
- Kontrollen av svarsraderna (`tools/svarstal-2026-12-21.test.js`) omfattar nu även kapitel 9.
- Kapitel 9, del 2: nu har alla facit i Fy1 rubriker. Ledtråden ”Bevara summan av masstalen …” stod på 40 delar och är utbytt
  mot en fråga om just den reaktionen.
- Tio delkort räknar vidare med en siffra till, så att de ger samma svar som huvudkortet (9.9, 9.46, 9.69, 9.407, 9.408, 9.410,
  9.411 och 9.418). 9.10 a frågar åter efter kärnan som bildas, eftersom alternativen är kärnor.
- 9.101 svarar 0,1035 TJ. 9.42, 9.410 och liknande har alla mellanled uträknade.
- Skriptet behåller svaret på delkort med alternativ, så att det är samma som det rätta alternativet. En rad som börjar med
  `<table` skrivs ut som den står (9.51).
