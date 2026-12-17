# Ma2: gamla testfel genomgångna, och svarsrader utan kolon (2026-12-17)

13 Ma2-tester föll redan före dagens arbete. Varje fel bedömdes som antingen en brist i banken eller ett inaktuellt
testkrav.

## Brister i banken (`tools/ma2-gamla-testfel-2026-12-17.py`)

Ma2-banken blandar kompakta och indenterade objekt och kan inte skrivas med Kortbyte. Skriptet gör exakta strängbyten
inom varje kort och kontrollerar att banken fortfarande går att läsa och har lika många kort.

- **3.2043**: kgInstruktion ”Svara i areaenheter.” sa inget om precision, så Kunskapsgymmet kunde godta 14 för 13,5. Nu
  står ”Svara exakt i areaenheter.”.
- **2.1696**: hade samma svar som 2.603 (10 000). Ljudnivån ökar nu med 30 dB, och svaret är 1 000.
- **3.2075**: facit saknade steglista. Det är omskrivet enligt FACITMALL.
- **4.528 och 4.2209**: var uppmaningar att använda GeoGebra, vilket beslutet 2026-11-06 inte tillåter. Nu är 4.528 en
  fråga (”Vilka värden ska du skriva in …?”), och i 4.2209 för en elev in fördelningen (”Elin för in fördelningen …”).
- **4.343–4.347**: alla fem korten hade rubriken ”Läs av Medel och s”. Nu säger rubriken vilka värden som läses av, till
  exempel skruvlängderna eller maskin A.
- **4.102 och 4.114**: delade rubriken ”Jämför gruppernas läge och spridning”. Nu säger rubriken vad jämförelsen visar.

## Svarsraden ”Svar:” (`tools/svar-kolon-2026-12-17.py`)

100 facit i fem banker skrev `<strong>Svar</strong>` utan kolon: Ma2 14, Ma3c 12, Fy1 13, Matf1 32 och Ma4 29. Alla har
nu ”Svar:” enligt FACITMALL. Ma1 och Fy2 lämnas till sina pass.

## Inaktuella testkrav

- **Precision**: sedan språkpasset står den i kgInstruktion. Det gäller geometri-s2, s5, statistik-s3, pq-runda3 och
  felrapporter-2026-11-06-1000.
- **GeoGebra-flaggan**: följer verktygsbehovet och facit, inte om frågan nämner GeoGebra. Uppmaningarna togs bort
  2026-11-06. Det gäller s5, statistik-s3 och statistik-diagram.
- **”Välj ett alternativ”**: krävdes i statistik-diagram men har varit förbjudet sedan 2026-11-17.
- **3.639** (niva1-geometri): testet räknade skalfaktorn 3, men EF = 3·3 = 9 cm, som i banken.
- **Gemensamma rubriker** (lådagram, standardavvikelse): rubriker med formel, som ”Kvartilavstånd: \(Q_3-Q_1\)”, får
  återkomma enligt FACITMALL.
- **GeoGebra i frågor** (felrapporter-2026-11-06-1000): ”GeoGebra ger …” beskriver vad verktyget visar och är tillåtet.
  Taket är 18 omnämnanden.
- **Versaler**: normalfordelning-flerdelade godtar ”Standardavvikelsen” med stor bokstav.

## Kvar

- `ma2-medelvarden-2026-11-06` anropar `python`, som Node inte hittar på den här datorn. Det är ett miljöproblem, inget
  bankfel.
- `felrapporter-2026-10-22-1541` och `sprak-2026-11-17` faller bara på Fy2 och Ma1.
