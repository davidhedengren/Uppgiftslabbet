# Mängdträning i tunna områden, 4 december 2026

Användaren ville ha fler uppgifter så att eleverna inte får samma uppgifter om och om igen i Kunskapsgymmet. Uppgifterna får likna andra uppgifter, men sammanhanget och det som ska bestämmas ska variera, och inga uppgifter ska vara malluppgifter. Programinriktade områden ingår inte.

Urvalet utgår från de områden (`omr`, ett kort i Kunskapsgymmet) som har minst antal huvuduppgifter på träningsnivå 1–3. De parallella påfyllnaderna samma dag gick per delmoment ([sju delmoment](MANGDTRANING_SJU_DELMOMENT_2026-12-04.md), [fem delmoment](MANGDTRANING_FEM_DELMOMENT_2026-12-04.md)) eller till 20 spelbara uppgifter ([passvariation](PASSVARIATION_2026-12-04.md)). Den här omgången rör andra områden.

Uppgifterna skrivs för hand i `tools/mangd_2026_12_04/<modul>.py`, med egna facitsteg, ledtrådar och figurer, och byggs in med `tools/bygg-mangdtraning-2026-12-04.py <modul> --skriv`. Varje ny uppgift har `tillagd: "mängdträning 2026-12-04"`. Svaren räknas om oberoende i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 3c, När ger sinussatsen två fall? (`sinussatsen_tva_fall`, 32 → 40)

| Id | Sammanhang och vad som söks | Nivå | Svar | Räknare |
|---|---|---:|---|---|
| 4.611 | Ett snöre som spänns från \(C\) når strålen i \(B_1\) och \(B_2\). Bestäm vinkeln vid \(B_1\) ur basvinkeln i den likbenta triangeln. | 1 | 122° | nej |
| 4.612 | Fyren 12 km bort i 30° mot båtens kurs. Bestäm det kortaste avståndet till kursen. | 1 | 6 km | nej |
| 4.613 | Tilda konstruerar med passare. Avgör hur många punkter bågen skär vinkelbenet i. | 2 | 2 | ja |
| 4.614 | En mobilmast med räckvidden 3 km nära en rak väg. Avgör hur många punkter på vägen som ligger precis på gränsen. | 2 | 0 | ja |
| 4.615 | Bestäm \(B\) när den trubbiga lösningen inte får plats (\(a&gt;b\)). | 2 | 24,8° | ja |
| 4.616 | Båda trianglarna är givna (\(B=70^\circ\) eller \(110^\circ\)). Bestäm \(C\) i båda. | 1 | 75° och 35° | nej |
| 4.617 | Välj \(BC\) så att \(B\) blir rät och det finns precis en triangel. | 2 | 6,0 cm | ja |
| 4.618 | Flerval: vilka givna data ger två trianglar? Varje fel alternativ har en kommentar. | 2 | \(A=30^\circ\), \(b=10\), \(a=7\) | nej |

Delmomenten fick 26 respektive 14 uppgifter (”Sinussatsen med två fall”, ”Antal möjliga trianglar”). Alla uppgifter utom flervalet har en SVG-figur som byggs ur uppgiftens egna värden. Svar i grader har `svarFormat: "grader"`. 4.616 har `svarsstruktur: "mängd"`, så vinklarna godtas i valfri ordning. Avrundning och svarsform står i `kgInstruktion`.

Kontroll: KaTeX gav 0 fel i 484 uttryck i området. Fråga, ledtråd och facit renderades i 390 px och lästes igenom, och figurernas etiketter hamnar utanför linjerna. Den första renderingen visade att `h<a<b` i facit tolkades som en HTML-tagg. Därför skrivs `<` och `>` i matematik som `&lt;` och `&gt;`, och testet stoppar råa tecken. Två allmänna rubriker (”Beräkna” och ”Den spetsiga lösningen”) skrevs om så att de beskriver steget.
