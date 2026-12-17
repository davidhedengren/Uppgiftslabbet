# Ma3c: svarsrad i alla facit (2026-12-17)

FACITMALL kräver en svarsrad, `<p class="facit-svar"><strong>Svar:</strong> …</p>`, sist i varje facit. 389 av Ma3c:s
facit saknade den. De flesta var resonemangs- och textuppgifter där slutsatsen bara stod i sista steget, ofta bara som
en del av svaret, till exempel bara minimipunkten när frågan också gällde var funktionen är växande.

Skript: `tools/mato1-svarsrader-2026-12-17.py`. Test: `tools/ma3c-svarsrader-2026-12-17.test.js`.

## Svarsraderna

Varje svarsrad är skriven för hand utifrån frågan, område för område, och svarar på hela frågan:

- Frågor om växande och avtagande samt extrempunkter får båda delarna i svarsraden. Intervallen skrivs med \(\le\),
  som i läroboken.
- Visa-uppgifter får en kort slutsats, till exempel ”\(f^{\prime}(a)=f^{\prime}(3a)=2a^3\), så tangenterna är
  parallella”.
- Avläsningar och modeller får ett avrundat svar med enhet.
- Facit med deluppgifter (a, b, c) får en svarsrad i varje del, enligt FACITMALL. Övriga flerdelade facit får en rad med
  a), b) och c).

## Innehållsfel som hittades på vägen

- **2.342**: minsta värdet angavs som \(2-4\sqrt2\). Det rätta är ändpunktsvärdet \(f(-3)=-7\). Facit är omskrivet.
- **2.173**: uppgiften saknade lösning (tangenten skär alltid \(y\)-axeln i \(-1\)), och facit sa att ”det oväntade
  resultatet är en del av uppgiften”. Tangenten ska nu gå genom \((3,\,8)\), vilket ger \(a=1\). Ledtråden blandade ihop
  parametern \(a\) med \(x\)-värdet och är också omskriven.
- **2.235**: premissen var falsk, eftersom lutningen \(-3\) bara finns i en punkt. Nu är lutningen 9, med tangenterna
  \(y=9x\) och \(y=9x-32\).
- **2.315**: facit slutade med ”sätt in dessa x-värden”. Punkterna är nu uträknade.
- **2.352**: steglistan var sönderdelad mitt i meningar, och koordinaterna skrevs ”(-1,970,-18,015)”. Facit är
  omskrivet, med semikolon mellan koordinaterna.
- **2.329–2.331**: derivatans värde är exakt men skrevs med \(\approx\).
- **2.286–2.298** (sju kort): facit sa ”derivera term för term” men visade en faktoriserad derivata. Nu visas
  termerna och den utvecklade derivatan.
- **1.269**: facit räknade med funktionsuttryck som inte stod i uppgiften, och frågan talade om två skärningspunkter
  fast figuren bara visar en. Uttrycken är nu tillagda, och kurvorna i figuren är kontrollerade mot dem.
- **1.270**: facit sa ”den blå modellen” i stället för \(g\).
- **3.164**: ”en bil kör framåt” motsade att bilen byter färdriktning.
- **3.111 c**: ”positiv respektive negativ riktning” är nu ”ökar läget, och när minskar det?”.
- **3.489, 3.494**: \(v_0\) och \(0{,}4t^2\) stod som vanlig text, och 3.494 beräknade inte integralen. Båda är
  omskrivna.
- **4.33, 4.62, 4.133, 3.744**: bedömningsanvisningen ”Kommunikation (1 A-poäng) …” stod i elevens facit. Den är borttagen.
- **4.248**: svaret stod som sista steg i listan. Nu står det i svarsraden.
- **3.51**: ensidiga gränsvärden låg på nivå 2. Kortet har flyttats till nivå 3, enligt beslutet om deriverbarhet.

## Struktur

- I tio flerdelade facit (2.68, 2.69, 2.72, 2.136, 2.156, 3.84, 3.111, 3.231, 3.293, 4.50) låg steg mellan två delar,
  efter en dels avslutning. De är flyttade tillbaka in i delen före.
- 1.79, 1.231, 1.232 och 3.67 hade trasig delstruktur, till exempel en omarkerad a-del eller ”För b) kan vi …” som
  delats mitt i meningen. De är omskrivna med en del per deluppgift.
- I 1.70, 1.204 och 3.282 stod svaret i en lista efter ”Svar:”. Det står nu i raden. I 1.200, 2.39 och 2.43 följde
  tomma noter efter svarsraden. De är borttagna.

## Kontroller

- Det nya testet: alla Ma3c-facit har svarsrad, svarsraden står sist (i facit eller i varje del), inga lösa steg,
  innehållsfelen ovan.
- KaTeX: 4 507 formler i de 400 ändrade korten, 0 fel.
- Ma3c-sviten och Kunskapsgymmets självrättning, se lägesrapporten.

## Kvar

- Ma4 har ett facit där svaret står i en lista efter ”Svar:” (samma mönster som 1.70).
- 1.214 har en omarkerad a-del före b) och c).
