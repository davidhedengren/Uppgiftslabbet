# Fas 4 i Fysik 2, 16 december 2026

## Vad eleven får hjälp med

I [3.464](../granskning/2026-12-16/fas4/fy2/mobil-3.464.png) gav fem felsvar samma uppmaning att kontrollera högerhandsregeln. Den som väljer ”åt höger” får nu läsa ”Pilen åt höger visar strömmen. Kraften ska vara vinkelrät mot ledaren.” För ”nedåt” förklarar kommentaren hur kryssen ska tolkas. Rätt svar visar hur handen ska hållas. På tolv riktningsfrågor har ledtråden om kraftens storlek ersatts med hjälp att läsa figuren.

I [2.539](../granskning/2026-12-16/fas4/fy2/mobil-2.539.png) får eleven jämföra vilka vågor som möts i P och Q. I [5.24](../granskning/2026-12-16/fas4/fy2/dator-5.24c.png) får varje del en egen ledtråd. Olikhetstecknet i lösningen till 5.24b har rättats.

## Omfattning

39 uppgifter ger 41 spelkort. Av dessa gäller 24 kraft på ledare i magnetfält, 12 interferens, tre magnituder, ett elektrondiffraktion och ett ljusfilter. Texterna ligger i banken och kräver ingen AI vid rättningen.

- 41 kommentarer för rätt svar och 109 för fel svar tillagda eller omskrivna. Av dessa saknades 38 respektive 8. Samtliga 171 alternativ på de 41 korten har nu en egen kommentar.
- 24 ändrade ledtrådar, inklusive huvuduppgiften 5.24. Saknade hjälpmedelsfält har fyllts i enligt fysikbankens regler. Miniräknare tillåts. GeoGebra behövs inte.
- Jämförelse med tidigare bank visar oförändrade frågor, svarsalternativ, rättmarkeringar, poäng, nivåer och figurer.
- [Granskningslistan](../granskning/2026-12-16/aterkoppling.md) har fyra kvarvarande fynd i Fy2. 5.51 och 5.489 gäller kosmologi. 3.587 och 3.600 gäller växelström med spole eller kondensator. De lämnas enligt användarens avgränsning.

## Kontroller

Byggskriptet ger samma fil från föregående bank och noll ytterligare ändringar vid omkörning. 56 tester i berörda testfiler godkända, plus riktningskontrollen för 3.161–3.172. Två andra kontroller i `tools/felrapporter-2026-10-22-1541.test.js` faller även med föregående bank. De väntar sig skrivsättet 34{,}2 i Fy2 6.12 och orden ”under inbromsningen” i Fy1 5.117.

I Kunskapsgymmet provades alla val enskilt och alla felval tillsammans, med poäng, kommentarer och facit vid 390 och 1280 px. I Uppgiftslabbet öppnades uppgift och facit för 2.539, 3.464 och 5.24 vid 390 och 1366 px.

```sh
python tools/bygg-fy2-aterkoppling-2026-12-16.py
node --test tools/kvalitetslyft-fas4-fy2-2026-12-16.test.js
KURS=fy2 BANKFIL=uppgifter2.js KORT=2.90,2.116,2.117,2.118,2.121,2.151,2.152,2.156,2.164,2.165,2.166,3.161,3.162,3.163,3.164,3.165,3.166,3.167,3.168,3.169,3.170,3.171,3.172,5.24a,5.24b,5.24c,2.539,3.464,3.465,3.467,3.568,3.569,3.570,3.572,3.573,3.574,3.579,3.580,3.581,4.544,4.546 \
  node tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs
```

Se webbläsartestets filhuvud för sökvägar till beroenden.
