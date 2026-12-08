# Ma2 andragradsfunktioner: påfyllnad och språkgranskning 2026-12-09

Detta är omgång 11 i den löpande Ma2-påfyllnaden (se `agent/MA2_JAMFORA_EXP_POT_2026-12-09.md`). Området
`andragradsfunktioner` (Ma2a, Ma2b och Ma2c) hade 42 kort. Nu finns 32 nya kort, 2.1646–2.1677, med `tillagd` ”ma2
andragradsfunktioner 2026-12-09”. Efter omgången har området 74 kort (nivå 1–5: 20/19/15/4/9 räknat på uppgift och
delkort). Fem av de nya korten har en figur: två grafer att läsa av, en parabel genom tre utsatta punkter, en parabel och
en linje som skär varandra och en parabelformad bro med måttlinjer.

- Byggskript: `tools/bygg-ma2-andragradsfunktioner-2026-12-09.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-andragradsfunktioner-2026-12-09.test.js` i båda repona. Kunskapsgymmets test rättar de förenklade
  polynomen, olikheten \(c\gt16\), talsvaren (även med enhet och avrundning), punkterna i rätt ordning och
  lösningsmängderna med appens egna funktioner.
- Svarsformat: `förenklat_polynom` för två kort där funktionen ska skrivas på formen \(ax^2+bx+c\) (2.1661 och 2.1672),
  `intervall` för \(c\gt16\) (2.1670), tre ordnade par, fem lösningsmängder, fem flerval och resten talsvar.
- Andragradsekvationer löses med pq-formeln enligt Ma2-undantaget i FACITMALL. Rubriken ”pq-formeln:
  \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)” står i de facit där den används, och ”Symmetrilinjen ligger mitt
  mellan nollställena” där extrempunkten bestäms via nollställena. Bara brokortet (2.1674) har miniräknare.

| Nivå | Egenskaper och funktionsvärden (14) | Bestämma andragradsfunktion från nollställen (8) | Parameterfamiljer (10) |
|---|---|---|---|
| 1 | nollställen ur graf, maximipunkt ur graf, största eller minsta värde (flerval), \(f(-2)\), skärning med \(y\)-axeln, symmetrilinje ur nollställen, minsta värde ur tabell, punkt på grafen (flerval) | nollställen till \(3(x+4)(x-1{,}5)\), funktion med givna nollställen (flerval) | \(c\) ur en punkt, vad \(c\) gör med grafen (flerval) |
| 2 | minimipunkt, största värde, \(f(x)=14\), symmetrilinjen \(x=3\) (flerval) | \(ax^2+bx+c\) ur nollställen och en punkt, \(f(5)\) ur nollställen och \(f(0)\), \(a\) ur graf | \(c\) ur ett nollställe, \(k\) ur en punkt, \(b\) ur symmetrilinjen |
| 3 | parabel och linje skär varandra (graf), kastbana | \(a\) och \(f(0)\) ur största värdet, funktion ur symmetrilinje, nollställe och punkt | \(c\gt16\) för inga nollställen |
| 4 | | bro formad som en parabel | exakt ett nollställe för två \(k\), tangent \(y=2x+c\) |
| 5 | | | minsta möjliga minsta värde i en familj, linjen \(y=k\) med avståndet 6 mellan skärningarna |

## Äldre kort i området

- **Uppgiftstexter** (`tools/sprak/omskr/ma2_andragradsfunktioner_2026-12-09.py`): fem kort skrev ”Funktionen \(f\) ges
  av” (2.48 i inledningen, 2.137 i delkort b, 2.297 i text och inledning, 2.564 och 2.567). Nu står ”Funktionen är”.
  Fyra kort skrev ”Dessutom” (2.40, 2.74, 2.629 och 2.631), som är omformulerat.
- **19 ledtrådar** (`tools/sprak/led/ma2_andragradsfunktioner_2026-12-09.py`). Många skrev \(x\), \(f(x)=0\) och
  \(r+s=12\) utan LaTeX. 2.299, 2.564, 2.1161, 2.1162 och 2.1166 var mycket korta, och 2.1169 gav symmetrilinjen.

## Kontroll

- Varje svar räknas om i byggskriptet: nollställen sätts in i funktionen, polynomen jämförs med faktorformen för sex
  \(x\)-värden och parametervärdena kontrolleras. Hjälpmodulen hittade inga svar som redan fanns i området.
- Regelkontrollen gav först ett fynd (2.1652 saknade formel i rubriken), som är rättat.
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Brofiguren fick måttlinjer för 5 m och 40 m och en
  marklinje i stället för axlar, eftersom ”40 m” först stod mitt under bron och såg ut som en position.
- Kunskapsgymmet godtar 20 som avrundat svar på 21,5 (2.1671) och 10 på 10,24 (2.1618 i omgång 10). Det följer appens
  avrundningsregel och har inte ändrats.
- De Ma2-tester som faller gjorde det redan före omgångarna.
