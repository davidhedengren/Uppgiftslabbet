# Nivåspärr i lärarens träningspass i Kunskapsgymmet (2026-12-16, Claude Opus 5.5)

Användaren 2026-12-16: när ett pass skapas till en hel klass får eleverna uppgifter på alla nivåer, även sådana de
inte har låst upp, så en svag elev kan få nivå 5. Det ska inte ske i klasspass, men läraren ska fortfarande kunna ge
en enskild elev ett pass med nivåer eleven inte har låst upp.

## Orsak

Lärarens pass (`state.prov`) filtrerar bara på lärarens valda betygsnivåer (E, C, A). Nivåmotorn väljer sedan
träningsnivå, men `provNivaKandidater` lyfter eleven till C- eller A-uppgifter när det går bra i passet, och A är
oftast träningsnivå 4–5. I en mätning i Ma1 (sex områden, E, C och A, 60 uppgifter, svag elev som svarar rätt) kom
19 av 60 uppgifter på nivå 4–5 över elevens nivå.

## Ändring (Kunskapsgymmet `index.html`)

- `provInomElevensNivaer(pool)` i `chooseTask`: i ett pass utan `individuell:true` får eleven bara träningsnivåer upp
  till `provNivaTak(område)`, den högsta nivån som är upplåst (`nivaUpplastOmrade`) eller öppen i elevens egen
  träning (`tranarNivaLage`, minst 35 % chans). Det är samma regel som tränaren använder i den vanliga träningen.
  Saknar området uppgifter där tas områdets lägsta nivå, så läget ”Alla” kan göras klart.
- Lärarens formulär förklarar under nivåvalet: ”I en grupp får varje elev bara nivåer som hen har nått i sin egen
  träning, så att ingen får för svåra uppgifter. Elever du väljer individuellt får alla nivåer du valt.”
- `sql/2026-12-16-traningspass-individuell.sql`: `kg_private.prov_json` får fältet `individuell` (eleven står i
  passets `elever`). **Användaren behöver köra filen i Supabase.** Innan den är körd saknas fältet, och då gäller
  spärren för alla elever, även individuellt valda. Står eleven både i en vald grupp och bland de individuellt
  valda gäller det individuella valet.

## Kontroller

- Nytt test `kunskapsgymmet/tools/larpass-nivasparr-2026-12-16.browser.cjs`: svag elev i gruppass bara nivå 1
  (60 av 60); samma elev individuellt 20 av 60 på nivå 4–5; stark elev i gruppass 51 av 60 på nivå 4–5; läget
  ”Alla” når alla 174 uppgifter; formulärets förklaring finns.
- Kunskapsgymmets nod- och webbläsartester jämförda med körningen före ändringen (se loggen i
  `agent/KVALITETSLYFT_2026-12-16.md`).
