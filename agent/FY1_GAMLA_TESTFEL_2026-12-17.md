# Fy1: gamla testfel genomgångna (2026-12-17)

Delkortstestet i KG visade att tester som fallit länge kan dölja verkliga fel. Därför gicks de 19 Fy1-tester i UL igenom
som föll redan före dagens arbete. Varje fel bedömdes som antingen en brist i banken eller ett inaktuellt testkrav.

## Brister i banken (rättade med `tools/fy1-facitrubriker-2026-12-17.py`)

- **Elva facit utan formel i rubrikerna** (3.750–3.752, 3.904, 3.906, 4.1211–4.1214, 4.1377, 5.835). Rubrikerna var
  bara ord som ”Medelacceleration” och ”Tiden”, och räkningarna stod i löptext. Nu har varje facit en rubrik med formel,
  räkningarna i formelrader och svarsraden ”Svar:”. Fem facit saknade kolon efter Svar.
- **3.906**: facit sa ”ungefär 640 m” och summan hoppade direkt till 640. Nu står 637,5 m ≈ 640 m och ”cirka”.
- **5.835**: frågan nämnde ”båda fallen” innan det andra fallet var beskrivet. Meningarna har bytt plats.
- **5.117 a/b**: varje delkort gäller ett enda fall men började med ”Jämför två fall.” Meningen står nu bara i helkortet.
- **5.272**: facit avrundar nedåt till 402 kg så att effektgränsen inte överskrids, men rättSvar var 402,2258 med
  tolerans 0. rättSvar är nu 402 med toleransen 0,3, så både 402 och 402,2 godtas.

## Inaktuella testkrav (testerna uppdaterade, med datum och kommentar)

- `fysik1-prosa`: förbjöd steglistor utanför vissa områden. FACITMALL gäller numera alla nya kort, så bara numrerade
  prosamarkeringar är förbjudna.
- `fysik1-varme`: läste inte svarVardesiffror och inte 10^3 utan klamrar. Nu godtas svar med minst det angivna antalet
  värdesiffror.
- `fysik1-kap23-*`: antalet kort och delkort var en ögonblicksbild från 2026-11-04. Nu krävs minst lika många kort, och
  ett kort som har flyttats söks i hela banken.
- `fysik1-niva3-tunna`, `fysik1-effekt`: 2.209, 2.29 och 2.362 ligger numera i effekt. Effekttestet har fått oberoende
  kontrollräkningar för dem. Det var när mängderna stämde igen som felet i 5.272 syntes.
- `fysik1-kopplingsscheman`: 12 mA och 12 V räknades som samma svar. Nu jämförs värde och enhet.
- `multimeter-inkoppling`, `felrapporter-2026-10-22-1541`, `saknat-underlag`: ordalydelser från språkpasset 2026-11-17.
  `saknat-underlag` och `felrapporter-2026-10-23-1408` saknade dessutom `bankBildadresser` från index.html.

## Kvar

- Fy2: 6.12 i `felrapporter-2026-10-22-1541`, och 3.575 och 3.580 (”Använd g = 9,82”) i `fysik-formelsamling`.
  Fy2-banken bearbetas i ett annat pass.
- `fysik1-effektutveckling`, `fysik1-eleffekt-facit`: lokala ändringar som inte ingår här.
- `granska-svg`, `sprak-2026-11-17`, `svg-bredd`, `verktygspolicy`: gäller alla banker.
- 2.29 e (alfasönderfall och MeV) ligger i effekt i kap 5, före kärnfysiken. Den kan behöva flyttas eller bytas ut.

Fy1-sviten: 19 fallerande tester före, 8 efter. KG-rättningen: 9627 kort och 2 kända fel, som före.
