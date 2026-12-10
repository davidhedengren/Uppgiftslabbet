# Ma2 normalfördelning med digitala verktyg: påfyllnad 2026-12-10 (omgång 39)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter. `normalfordelning_digitala_verktyg` (Ma2 kapitel 4, `kurs` 2a,
2b och 2c) hade 56 kort och var det tunnaste området efter omgång 38. Omgången lägger till 32 nya kort, 4.2198–4.2229,
med `tillagd` ”ma2 normalfordelning 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har
området 88 kort.

| Delmoment | Nya kort |
|---|---|
| Sannolikhet över, under och i intervall | 20 |
| Bestämma gränsvärde och percentil | 12 |

## Innehåll

- **Nivå 1:** vilken av tre kurvor som har störst standardavvikelse (figur, flerval), var cirka 95 % ligger (flerval),
  andelen över medelvärdet, symmetri (12 % under 24,4 kg ger 12 % över 25,6 kg), 34 % + 34 % + 13,5 % i en figur,
  solrosor över 210 cm, mjölkpaket i ett intervall, väntetid högst 5 min, de 20 % kortaste abborrarna, den 50:e
  percentilen, vilken percentil 70 min är (figur) och vilken knapp man väljer i Sannolikhetskalkylatorn (flerval).
- **Nivå 2:** antal elever under 10 min i ett lopp, kasserade skruvar utanför ett intervall, gräns för de 5 %
  snabbaste simmarna, de mittersta 90 % av längderna, två klasser med olika medelvärde och spridning (flerval),
  antal bananer i lösvikt, hörlurarnas batteritid, andelen under Elins resultat, garantitid för tvättmaskiner och
  andelen mellan två percentiler.
- **Nivå 3:** vilket medelvärde en kaffeautomat ska ställas in på, största standardavvikelse för en buss, rimlighet
  (en normalfördelning för väntetider ger 22,7 % negativa tider, flerval), två maskiner som kasserar paket och
  poänggränser för betyget C mellan två percentiler.
- **Nivå 4:** medelvärde och standardavvikelse ur två andelar (ett ekvationssystem), intervallet där en maskins
  medelvärde kan ligga och färre andrasorterade ostbitar efter en service.
- **Nivå 5:** ett prov där andelarna under 30 och över 80 poäng bestämmer fördelningen, och därefter andelen mellan
  50 och 60 poäng, samt två företag med olika spridning som behöver olika medelvärde (förklara varför).

## Regler

- GeoGebra-stegen följer de äldre korten (4.2086, 4.218): öppna Sannolikhetskalkylatorn (gemensam menybild), ange μ
  och σ, välj knapp och gränser, läs av. Varje körning har en egen skärmbild med inringade siffror 1–5, tagen med
  `GGB_WEBB=1 node tools/geogebra-skarmbilder.js` från specen som byggskriptet skriver med `--geogebra`. Verktyget
  stoppar om GeoGebra visar ett annat värde än byggskriptet räknat ut.
- Där μ eller σ söks (nivå 3–5) bestäms först antalet standardavvikelser med μ = 0 och σ = 1. Kortet förklarar att
  gränsen då är just antalet standardavvikelser från medelvärdet och kallar det \(z\). Ordet ”standardiserad” används
  inte.
- GeoGebra innebär miniräknare. Kort utan GeoGebra (symmetri, 68–95-regeln, percentiler) har ingen miniräknare.
- Alla svar är unika i området (normaliserat), rätt flervalsalternativ står aldrig först och varje fel alternativ har
  en kommentar. Facit följer FACITMALL, inga förbjudna ord, ingen `kgInstruktion`.

## Granskning

- Alla 32 kort lästa i textform (fråga, alternativ, ledtråd och facit). Rättat efter genomläsning: z-korten fick en
  förklaring av vad μ = 0 och σ = 1 ger, andra körningen i ett kort säger vad den gäller (”för klass B”), och 4.2228
  fick ett inledande steg.
- Fyra figurkort och flera GeoGebra-bilder renderade och lästa. `node tools/granska-uppgifter.js`: inga fynd för
  4.2198–4.2229.
- `node tools/granska-svg.js` (körd ensam): etiketten 16 % i 4.2208 korsade kurvan och är flyttad ned i det skuggade
  området. Kvar finns bara fynd där etiketterna 13,5 % i 4.2202 ligger inom kurvans omslutande rektangel men under kurvan.
- Tester: `tools/ma2-normalfordelning-2026-12-10.test.js` och Kunskapsgymmets test går igenom. Äldre tester
  `ma2-felrapporter-2026-11-06-1000`, `ma2-s5-2026-10-25` och `ma2-statistik-s3-2026-10-25` fallerar på samma äldre
  kort (4.528, 4.2065, 4.2086, 4.2115, 3.2099) även före omgången.

## Ny Sannolikhetskalkylator på geogebra.org

geogebra.org har fått en ny Sannolikhetskalkylator (rutorna heter Parameter μ och Parameter σ, knapparna är ikoner
under rubriken Intervall, och i läget Intervall är svaret text och inte en ruta). `tools/geogebra-skarmbilder.js`
(med `GGB_WEBB=1`) är anpassat: knapparna hittas med aria-label, svaret i Intervall läses från
`probabilityResultRow`, kalkylatorn tappar fokus efter varje tangent och får därför ett klick före varje tecken,
den undre gränsen sätts till 0 innan den övre skrivs (annars godtas inte en övre gräns under den undre), menyn
öppnas på nytt om Perspektiv saknas, och siffran 5 står i hörnet på gränsrutan. `tools/geogebra-cdp-playwright.js`
har fått tangenterna Ctrl+A, Ctrl+C, Backspace och End samt rätt att läsa urklippet. Kör med `NVIEW_H=680`.
De äldre korten har bilder från den gamla kalkylatorn och facittext som ”rutan efter μ”; de nya korten skriver
”rutan Parameter μ” och tal med decimalpunkt.

## Filer

- `tools/bygg-ma2-normalfordelning-2026-12-10.py` (`--skriv`, `--geogebra`)
- `tools/ma2-normalfordelning-2026-12-10-geogebra.json` (30 körningar i Sannolikhetskalkylatorn)
- `bilder/geogebra-ma2-nf-*.png` (30 skärmbilder)
- `tools/ma2-normalfordelning-2026-12-10.test.js` (räknar om varje svar och värdet i varje skärmbild)
- Kunskapsgymmet: `tools/ma2-normalfordelning-2026-12-10.test.js` (appens rättning)
