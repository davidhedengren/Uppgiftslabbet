# Överlämning · Pedagogisk återkoppling utan AI i elevpasset

Läs först [arbetsplanen och lägestabellen](KVALITETSLYFT_2026-12-16.md#lägestabell). Den styr vilka områden som är lediga. Det här är en arbetsinstruktion för fas 4 och en kontroll av hur kommentarerna fungerar ihop med fas 2. Den startar ingen ny fas.

## Börja här nästa gång

1. Hämta senaste versionen av båda repona och kontrollera pågående arbete enligt [arbetsplanen](KVALITETSLYFT_2026-12-16.md#parallella-sessioner). Vid kontrollen 2026-12-16 arbetade andra sessioner med Ma1a och mobilvyn. Låt dem slutföra sina filer.
2. Läs [aktuella fynd per bank](../granskning/2026-12-16/aterkoppling.md) och [Fy1-loggen](KVALITETSLYFT_FAS4_FY1_2026-12-16.md). De ursprungliga 73 Fy1-korten med ”Pröva sambandet …” är åtgärdade. Fortsätt med första lediga område enligt lägestabellen. Efter Ma1a står Ma3c på tur. Kontrollera spårtillhörigheten i tjänsten eftersom Ma3b och Ma3c delar bankfil.
3. Välj en sammanhängande grupp kort. Läs frågan, samtliga alternativ, ledtråd och lösning i elevvyn. Lös uppgiften först och skriv ned vad som gör varje alternativ rätt eller fel. Skilj på en uppgift som visas ensam och en del som visas efter tidigare frågor.

## Så fungerar det redan för flerval

Skriv i Uppgiftslabbets bank, i `alternativ[].kommentar` på huvuduppgiften eller `spelDelar[].alternativ[].kommentar` på delkortet. Behåll kopplingen till alternativets text. Bokstäver och positioner kan skifta när alternativen blandas.

I Kunskapsgymmets `index.html` bygger `expandGameTask` elevkorten. `altLista` ger den visade ordningen. Vid rättning visar `kollaAlt` kommentarerna för **valda alternativ och alla rätta alternativ**, även rätta alternativ som eleven missat. Ett felval kan alltså ge två förklaringar samtidigt. Det behövs ingen modell, API-nyckel eller överföring av elevsvaret till en AI-tjänst för detta.

- **Fel alternativ** – Utgå från det rimliga i påståendet. Förklara i en eller två meningar var resonemanget brister. Undvik att tillskriva eleven en viss tankegång.
- **Rätt alternativ** – Ge den avgörande principen kort. Kommentaren ska fungera både ensam och tillsammans med ett felsvar. Läs dem i den ordning som syns på skärmen.
- **Facit** – Lägg den fullständiga lösningen här. Låt ledtråden hjälpa eleven innan svaret lämnats. Avslöja inte svaret på nästa del.

### Exempel att pröva på Fy1 8.5c

Den nuvarande förklaringen tar fasta på den kalla luften. Både fel och rätt alternativ förklarar sedan värmen från baksidan och kompressorn. Prova följande kortare texter tillsammans i en kommande redaktionell omgång. De är förslag.

| Alternativ | Kommentar |
|---|---|
| Kylskåpet kyler hela rummet. | Luften vid dörren känns kall. Men värmen som kylskåpet tar från luften kommer ut på baksidan, i samma rum. |
| Rummets energi påverkas inte. | Kylskåpet flyttar värme inom rummet. Dessutom kommer energi in genom elsladden. |
| Kylskåpet tillför värme till rummet. | Elenergin som driver kompressorn blir till värme i rummet. Därför stiger temperaturen. |

Vid nästa språkgranskning av delkortet kan effekt, drifttid och elpris utelämnas när c visas för sig. Behåll uppgifterna där de behövs för beräkningarna. Ange att värmeutbytet med omgivningen försummas. Kontrollera också om den allmänna uppmaningen att hitta ett felaktigt räknesteg passar efter en begreppsfråga.

## Talsvar och fritext

För talsvar är följande ett **förslag till en separat pilot**, inte en befintlig funktion i banken. Pröva bara efter beslut om arbetet. Låt `checkAnswer` och den vanliga rättningen avgöra resultatet först. Visa sedan en förskriven ledtråd för ett känt felsvar på just det kortet. Varken poäng, tolerans, tillåtna enheter eller antalet försök ska påverkas.

Exempel för Ma1a 2.550b med svar i minuter. Rätt svar är 20. Om svaret 1 200 har underkänts kan eleven få ”1 200 stämmer som antal sekunder. Hur många minuter är det?” Om en giltig enhetsangivelse redan har godkänts ska ingen felkommentar visas. Vid andra felsvar kan ledtråden utgå från flödet på en minut. Gissa inte hur eleven har räknat.

För fria motiveringar kan eleven jämföra sin lösning med två eller tre konkreta bedömningspunkter. I Ma1 3.461 behöver eleven jämföra lunchprisets ökning med KPI:s ökning och förklara vad det innebär för Alis påstående. Ett rätt kryss visar inte hur eleven själv skulle formulera motiveringen.

## Kontroll före överlämning

- Prova rätt svar, varje fel för sig och relevanta kombinationer med flera val. Läs den samlade återkopplingen och öppna facit på mobil och dator. Kontrollera att ingen kommentar visas före rättning och att ovalda felalternativ förblir dolda.
- Kontrollera att samma val ger samma resultat före och efter en ren kommentarändring. Bevara bland annat `ratt`, `miss`, svar, ID, nivåer och hjälpmedel. Testa också huvuduppgift och delkort enligt [kvalitetskontrollen](KVALITETSKONTROLL.md).
- Utgå från [Fy1-testet](../tools/kvalitetslyft-fas4-fy1-2026-12-16.test.js) och [webbläsartestet](../tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs) när nästa bank får egna tester. Fy1-testet markerar flera fel tillsammans. Lägg till enskilda felval så att dubbla förklaringar syns.
- Läs 10–15 kort i följd. Skriv upp återkommande formuleringar, ledtrådar som ger bort svaret och villkor som saknas när en del står ensam. För över språkfynd till fas 5.
- Uppdatera underlaget med `node tools/bygg-mallserier.js` från Uppgiftslabbet när banken ändrats. Granska skillnaderna. Följ arbetsplanen för synk, `BANK_VERSION`, tester och leverans. Avsluta med lägestabell, logg, kvarvarande kort och nästa lediga område.
