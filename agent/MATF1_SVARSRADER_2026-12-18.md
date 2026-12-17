# Matf1: svarsrad i alla facit (2026-12-18)

FACITMALL kräver en svarsrad, `<p class="facit-svar"><strong>Svar:</strong> …</p>`, sist i varje facit. 390 av
Matf1:s facit saknade den. Det gällde också 41 deluppgifter i spelläget (`spelDelar`). I många facit stod svaret bara i
sista steget, ofta som ett fetstilt tal utan enhet.

Skript: `tools/matf1-svarsrader-2026-12-18.py`. Test: `tools/matf1-svarsrader-2026-12-18.test.js`.

## Svarsraderna

Varje svarsrad är skriven för hand utifrån frågan, område för område:

- Antal får en enhet, till exempel ”128 elever” och ”55 200 koder”.
- Bevis får en kort slutsats med det avgörande steget, till exempel ”\(a+b=2(m+n)\), som är jämnt”. Induktionsbevis
  avslutas med ”Basfallet och induktionssteget gäller, så … för alla \(n\ge1\)”.
- Differentialekvationer får hela lösningen, och modellfrågor får ett avrundat svar med enhet.
- Facit med deluppgifter (a, b, c) får en svarsrad i varje del. Övriga flerdelade facit får en rad med a), b) och c).
- 17 facit där ”Svar:” stod i ett vanligt stycke fick klassen `facit-svar`.

## Struktur

- **Svar i en div**: 15 sannolikhetsfacit hade `<div class="facit-svar"><p>…</p></div>`. De har nu standardraden.
- **Kontroll efter svaret**: i 58 facit stod en kontrollrad efter svarsraden. Den står nu före svaret.
- **Svarsklassen som rubrik**: i 16 facit användes `facit-svar` för en rubrik, som ”Steg:” eller ”Kontroll via bas
  tio:”, eller för ett mellanresultat. Klassen är borttagen och en riktig svarsrad står sist.
- **Delar**: i 4.52 och 4.176 låg a-delens svar och en del av b-delens steg utanför delarna. I 2.156 låg a-delens
  beräkning utanför delen, och b-delen saknade markering. 1.36 saknade svar i b-delen. Alla fyra är lagade.
- Det äldre delformatet `<ol type="a">`, med en svarsrad sist i varje punkt, finns kvar i 96 facit. Testet godtar det.

## Innehållsfel och språk

- **Allmänna mallsteg** som inte passade uppgiften är bytta mot ett konkret steg eller borttagna:
  - Kontrollrader om att ”multiplicera tillbaka faktorerna” i tre kongruens- och siffersummeuppgifter (2.325, 2.335,
    2.345) är nu riktiga kontroller.
  - I tre uppgifter med Euklides algoritm (2.114, 2.158, 2.207) beskrevs primtalsfaktorisering. Nu beskrivs algoritmen.
  - Kontrollrader om Eulersteg i sju facit, flera utan Eulersteg, är borttagna.
  - Allmänna slutsatser i 1.340, 1.346, 2.326, 2.336 och 2.508 är borttagna, och kontrollerna i 3.190, 3.193 och 4.400
    är nu konkreta.
- **2.102 och 2.127**: kvoten kallades \(k\) i stället för \(q\). I 2.127 användes formeln för en ändlig summa vid en
  oändlig serie.
- **4.400**: \(\frac{2}{2}x^2\) är förenklat till \(x^2\).
- **4.39**: punkten skrevs \((0,25,0,75)\), vilket kan läsas som fyra tal. Den skrivs nu \((0{,}25;\ 0{,}75)\).
- **3.309**: ”lodrät vägg” är nu ”vertikal vägg”. Bedömningsanvisningen ”Uppåt längs väggen räknas som positiv
  riktning.” står kvar, eftersom det är det beslutade formatet i kgInstruktion. I facit till 4.479 är ”Med positiv
  riktning nedåt” omskrivet.
- **1.715**: tolkningen stod efter svaret. Den står nu före, och svarsraden har med slutsatsen.
- **Decimalkomma i formler**: i 63 kort stod decimaltal som 0,5 i formler. KaTeX sätter då ett mellanrum efter kommat.
  De skrivs nu \(0{,}5\).

## Kontroller

- Det nya testet: 7 av 7 går igenom.
- Matf1/Ma4-testerna: se lägesraden i `KVALITETSLYFT_2026-12-16.md`.
- KaTeX: 4 325 formler i de 545 ändrade korten och 1 555 formler i spelläget ger 0 fel.
- Självrättning i Kunskapsgymmet: 2 388 kort och 0 fel, både före och efter.

## Kvar

- Det äldre delformatet `<ol type="a">` kan göras om till `facit-del`. Det finns i 96 Matf1-facit, 43 Ma4-facit och
  1 100 Fy1-facit.
- Matf1 har fler formler med koordinater som \((0,1)\). De är inte ändrade.
- I 4.123 står en figur efter svarsraden.
