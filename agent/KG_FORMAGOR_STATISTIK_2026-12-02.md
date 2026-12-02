# Förmågor i lärarens statistik i Kunskapsgymmet (2026-12-02)

Användaren: ”kan du lägga in så man i statistiken på t.ex. passen på kunskapsgymmet visar vilka förmågor respektive elev
är bra på osv också?” och ”uppgifterna är ju taggade med förmågor (detta gäller matematiken)”.

## Vad läraren ser

- **Träningspassets sammanställning** (matematikkurser): ”Per förmåga” med andel rätt för hela gruppen, en tabell
  elev × förmåga (procent och antal svar per ruta) och i ”Per elev” en rad som ”Starkast i procedur (93 %), svagast i
  problemlösning (20 %)”.
- **Elevsidan** i lärarvyn: under varje matematikkurs en ruta ”Förmågor” med andel rätt per förmåga bland elevens
  senaste svar (högst 300 per kurs, samma underlag som områdena).

Förmågorna är begrepp, procedur, problemlösning, modellering och resonemang. Kommunikation räknas inte, eftersom
självrättade kort inte bedömer den. En uppgift med flera förmågor räknas för var och en, och delkort räknas med
huvuduppgiftens förmågor. Färg (bra/mellan/svag: 75 % och 55 %) visas först vid minst 5 svar. Fysik och AI har
ogranskade taggar och visas inte.

## Teknik

- Klienten räknar förmågorna i passet lokalt (`provLokal(...).formaga`) och skickar dem med
  `kg_prov_rapportera_formagor` efter den vanliga rapporten. Räkningen börjar när den nya koden används; äldre svar i
  ett pass saknar förmågor.
- `sql/2026-12-02-formagor-statistik.sql` (Kunskapsgymmet) lägger till `provresultat.per_formaga`, den nya
  rapportfunktionen, förmågor i `kg_prov_sammanstallning` och `kg_lar_elev_svar` (elevens senaste svar med
  uppgifts-id). Filen måste köras i Supabase SQL Editor. Innan dess visas inga förmågor, och allt annat fungerar som
  förut (404 från databasen ignoreras).
- SQL-filen är provkörd två gånger mot PostgreSQL 16 med en minimal stomme: filtrering av skräp, tak, behörighet
  och sammanställning per grupp och elev.
- Test: `tools/formagor-statistik-2026-12-02.browser.cjs` (Kunskapsgymmet).
