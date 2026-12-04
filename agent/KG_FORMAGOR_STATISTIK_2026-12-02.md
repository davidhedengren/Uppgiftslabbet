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

- **Gruppens flik ”Förmågor per elev”** (tillagd samma dag på användarens ”Ja, gör det”): välj en matematikkurs och se
  hela gruppens andel rätt per förmåga och en tabell elev × förmåga, räknat på varje elevs senaste svar i kursen
  (upp till 300), alltså all träning och inte bara pass. Klick på ett namn öppnar elevsidan.

- **Elevens egen vy** (2026-12-04, användarens önskan att eleverna ska kunna se själva): i ”Min utveckling” finns
  rutan ”Förmågor” för matematikkurser, med andel rätt per förmåga bland elevens senaste svar i kursen (högst 300),
  starkast/svagast och en kort förklaring av varje förmåga. Räknas i webbläsaren ur elevens egen historik, så ingen
  databasändring behövs och rutan fungerar även utan inloggning.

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
- `sql/2026-12-02-formagor-grupp.sql` lägger till `kg_lar_grupp_svar(p_grupp, p_kurs)` (alla gruppmedlemmars senaste
  svar i kursen; samma behörighet som `kg_lar_grupp_omraden`). Saknas funktionen säger fliken vilken fil som ska köras.
  Provkörd två gånger mot PostgreSQL 16.
- Test: `tools/formagor-statistik-2026-12-02.browser.cjs` (Kunskapsgymmet).
