# Ma3c polynomfunktioner: påfyllnad och språkgenomläsning 2026-12-07

Omgång 1 i den löpande Ma3c-påfyllnaden (användaren 2026-12-07: ”Fyll på ma3c ordentligt, kolla språket i alla
befintliga uppgifter … jämför uppgiftstyper, språk och nivå med tidigare NP och mina prov”, och därefter ”fyll på
nivå 3–4 också”). Området var tunnast i Ma3c, med 12 kort på nivå 1–2.

## Underlag

- NP och kursprov i Ma3c (ht12, vt13, ht13, vt14, vt22, kursprov VT2020), uppgiftstext ur
  `Repetition inför NP/Gamla nationella prov` (`tools/sprak/korpusjamforelse/npkorpus.py` och `npuppg.py`,
  korpusen sparad utanför repot i `C:\Users\Hedav\code\korpus_ej_repo`).
- Lärarens prov i Ma3c kap 1 och 1–2 (HT2023, 2016, VT2021–VT2026) i `korpus.json`.

Typiska drag som korten följer: ”Figuren visar grafen till tredjegradspolynomet f. Bestäm f(x) algebraiskt.”,
basketbollens höjd (”Från vilken höjd kastas bollen?”), lådor och rastgårdar mot en vägg, ”För funktionen f gäller
att …”, ”Ange …”, ”Undersök om …” och ”Motivera ditt svar.”. Bara kapitel 1-metoder: nollställen, symmetrilinje och
pq-formeln, ingen derivata.

## Nya kort 1.1145–1.1176 (32)

`tillagd` ”ma3 polynomfunktioner 2026-12-07”, byggskript `tools/bygg-ma3-polynomfunktioner-2026-12-07.py`.

| Nivå | Andragradsfunktioner och extremvärden | Bestämma polynomfunktion från villkor |
|---|---|---|
| 1 (12) | största värde ur graf, symmetrilinje ur graf, basketbollens starthöjd, vilken funktion har maximipunkt (flerval), minsta värde ur tabell, vinst V(5) | nollställen i faktorform, nollställen ur tredjegradsgraf, b ur en punkt, skärning med y-axeln, grafens form långt ut (flerval), undersök nollställe (flerval) |
| 2 (11) | kulstötning, hage mot vägg (figur), c ur minsta värde, symmetrilinje ur f(1) = f(7), lottpris, skärning med y = 3 | f(x) ur parabelgraf, a och b ur nollställen, antal lösningar till f(x) = 2 ur graf, tredje nollstället, funktionsuttryck till graf (flerval) |
| 3 (5) | två hagar mot vägg (figur), f(x) ur symmetrilinje och nollställe, simhopparen över 3,6 m | f(x) ur tredjegradsgraf (lärarens provuppgift), k för exakt ett nollställe |
| 4 (4) | rektangel under en linje (figur), a, b och c ur maximipunkt (A, 0/1/2) | f(x) ur graf med dubbelrot, b och c ur två nollställen |

Nivå 4 har poängen 0/2/0 (C), som de flesta nivå 4-kort i Ma3c, utom 1.1176 som är A-uppgift.

## Språkgenomläsning av områdets äldre kort

Skript `tools/sprak/omskr/ma3c_polynomfunktioner_2026-12-07.py` (med `tools/sprak/byt_falt.py`), 27 kort. Bara
uppgiftstexten ändras; `faltkoll.py` gav 0 avvikelser.
- ”Dessutom är …” i 1.37, 1.42, 1.47, 1.76, 1.81, 1.86, 1.217, 1.219, 1.223, 1.978 och 1.1064–1.1069. Klonerna
  1.37/1.42/1.47 och 1.76/1.81/1.86 fick olika formuleringar (nollställen och f(0), skärning med axlarna, punkt).
- ”Låt f(x) = …” i 1.82 och 1.92 → ”För funktionen f gäller att …” (även i delkorten).
- Samma mening ”Bestäm symmetrilinje, extrempunkt och om extrempunkten är …” i 1.57, 1.62, 1.67 fick tre
  olika, naturligare formuleringar.
- 1.171 ”används endast för”, 1.235 ”är given. En ny funktion definieras av”, 1.486 ”parametern”, 1.197
  ”villkoret om tangering”, 1.553/1.554 likadana meningar, 1.217 ”Bestäm n om …” (nu ”Bestäm p(0).”).
- Mängdträningskorten 1.1056–1.1063 har med flit samma byggnad och står kvar.

## Kontroll

- Alla svar är omräknade i skriptet och i `tools/ma3-polynomfunktioner-2026-12-07.test.js` (båda repona; Kunskapsgymmets
  test rättar svar med och utan enhet, uttryck i faktorform och utvecklad form samt ordnade svar).
- Regelkontrollen gav inga fynd efter två ändringar: ”sammanlagd” i 1.1169 omformulerat, och antalet
  ”Bestäm …” sänkt från 22 till 15 av 32 (”Vilket är …?”, ”Ange …”, ”Beräkna …”, ”Motivera ditt svar.”).
- Renderade och lästa: 1.1145, 1.1146, 1.1149, 1.1150, 1.1158, 1.1159, 1.1162, 1.1166, 1.1168, 1.1169, 1.1173 och
  1.1174 (alla figurer). Axelsiffrorna ritas nu ovanpå kurvan med vit kant, så att de går att läsa där kurvan
  korsar axeln. I 1.1173 flyttades punktens etikett från kurvan.
