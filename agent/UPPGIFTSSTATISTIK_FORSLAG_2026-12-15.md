# Förslag: statistik per uppgift i Kunskapsgymmet (2026-12-15)

Mål: hitta dåliga uppgifter i elevernas svar, utan att vänta på att någon felrapporterar. Det gäller fel i facit,
otydliga frågor, rättning som underkänner rätta svar och fel nivå.

Status: steg 1 är inbyggt 2026-12-15 som adminfliken **Elevsvar** och fungerar när SQL-filen är körd i Supabase. Steg 2 och 3 är förslag.

## Vad som finns i dag

- `kg_stat_forsok` skickar bara kurs, rätt/fel, XP och ledtråd. Servern vet inte vilken uppgift det gäller.
- Varje inloggad elevs molnsparning (`kg_private.state.data.courses.<kurs>.history`) innehåller redan elevens
  **senaste 300 försök per kurs**. Varje försök sparas med:
  - `id`, och för delkort också `ursprungsId` och `deluppgift`;
  - `ok` och `hint`;
  - `miss`, alltså de felaktiga alternativ som eleven valde, när alternativet har en sådan tagg.

  Lärarvyn läser redan historiken på samma sätt (`kg_private.elev_forsok`).
- Elevens **skrivna svar sparas inte någonstans.**

## Steg 1: statistik ur det som redan sparas

Steg 1 kräver ingen ny datainsamling och ingen ändring för eleverna.

- **SQL:** `kunskapsgymmet/sql/2026-12-15-uppgiftsstatistik-steg1.sql`, med funktionen
  `kg_admin_uppgiftsstat(kurs, sedan, min_elever)`.
- **Vem får se:** bara admin.
- **Vad som räknas:**
  - Lärarkonton räknas inte.
  - Svaret innehåller bara summor per uppgift och delkort: försök, antal elever, rätt, ledtråd och valda felaktiga
    alternativ.
  - En uppgift visas först när minst 5 olika elever har svarat (aldrig färre än 3).
- **Datumfiltret ”sedan”** används efter en rättelse, så att bara svar på den nya versionen räknas.
- **Visning:** en ny ruta i admins flik **Kvalitet**. Välj kurs, så visas listan nedan. Varje rad kan öppnas i
  bläddringsläget.

| Signal | Regel (förslag) | Trolig orsak |
| --- | --- | --- |
| Nästan alla fel | under 25 % rätt och minst 8 elever | fel i facit, rättning eller otydlig fråga |
| Mycket svårare än nivån | under 45 % rätt på nivå 1–2 | fel nivå eller dold fälla |
| För lätt | minst 95 % rätt utan ledtråd på nivå 4–5 | nivån kan sänkas |
| Samma felaktiga alternativ | ett felval står för mer än hälften av felen | missuppfattning eller tvetydigt alternativ |
| Ledtråden behövs alltid | ledtråd i minst 70 % av försöken | frågan är otydlig |

Nivån och områdets namn hämtas ur banken i webbläsaren. Servern behöver inte känna till dem.

**Begränsning:** historiken bygger bara på inloggade elever och deras senaste 300 försök per kurs. Den räcker för att
hitta uppgifter som sticker ut, men inte för exakt statistik.

## Steg 2: spara felaktiga svar (kräver ditt beslut)

Steg 1 visar *att* en uppgift ger många fel, men inte *vad* eleverna skrev. Det behövs för att hitta rätta svar som
rättningen underkänner, till exempel ”5 min”, ”0,50” eller ”x = 3”.

Förslaget är så sparsamt som möjligt:

- Bara **fel** svar sparas, högst 80 tecken.
- **Ingen användare, ingen tidpunkt och ingen rad per elev.** Tabellen är bara en räknare:
  `(kurs, uppgift, del, svar) → antal, senast`.
- Det går alltså inte att se vem som skrev vad.
- Rader där `senast` är äldre än 12 månader raderas.
- Admin ser de vanligaste felsvaren per uppgift, till exempel ”5 min (14 st), 300 (9 st), 0,083 (3 st)”, och kan
  med ett klick pröva svaret mot rättningen (`delSvarRatt`).
- **Integritet:** eleverna är minderåriga. Fritext kan i värsta fall innehålla ett namn, men den kopplas inte till
  någon. En rad om saken bör ändå stå i integritetstexten. Bedöm det tillsammans med juridiken som du ville reda ut
  för betalväggen.

## Steg 3, senare: lärarvy per grupp

Läraren ser samma lista för sin grupp: ”de här fem uppgifterna gick sämst för 2C i veckan”. Det kräver att minst
5 elever i gruppen har svarat, så att ingen enskild elev kan pekas ut. Det bygger på `grupplarare` och
`gruppmedlem`, som lärarvyn redan använder.

## Att bestämma

1. Ska steg 1 byggas? Du kör SQL-filen i Supabase, och jag bygger rutan i fliken Kvalitet.
2. Ska steg 2 göras, och i så fall med vilken lagringstid?
3. Ska steg 3 göras, och ska det vara bara du eller alla lärare?
