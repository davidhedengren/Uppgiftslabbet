# Fy1 kapitel 7: varierade kort i värme och fasändring (2026-12-04)

Omgång 10 samma dag (användaren: ”fortsätt där”, kapitel 6 och 7). varme hade 23 kort på nivå 1 och fasandring 27.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| varme | 7.240–7.257 | 8 / 6 / 4 | vatten i kastrull, kopparkastrull, temperaturökning, vilket ämne blir varmast (flerval), järnspik som svalnar, specifik värmekapacitet ur försök, massa vatten, aluminiumform i ugn, vattenkokarens tid, blanda varmt och kallt, kopparbit i vatten, spisplattans verkningsgrad, akvariets värmare (effekt), okänd vätska med doppvärmare, hur mycket kallt vatten, järnbit i aluminiumbägare, varmvattenberedare (timmar), bromsskivor som värms |
| fasandring | 7.260–7.277 | 8 / 6 / 4 | is som smälter, ånga i ångkokare, is som smälter av 50 kJ, temperaturen under smältning (flerval), smältvärme ur försök, vatten som kokar bort, bly som smälter, kallt efter badet (flerval), is från −10 °C, värma och förånga, vattenkokare som kokar bort vatten, isbit i dryck, ånga som kondenserar och svalnar, is i mikrovågsugn, isens temperatur i en frys, is som kyler läsk, ånga som värmer vatten, från is till ånga |

Totalt 36 kort, tre flerval. Specifik värmekapacitet, smältvärme och ångbildningsvärme står bara i `kgInstruktion`.
`rättSvar` lagras oavrundat, eftersom `fysik1-varme` och `fysik1-fasandring` jämför exakt med oberoende beräkningar.
Facit följer `agent/FACITMALL.md` (steglista); de två testerna förbjöd steglista för äldre kort och undantar nu de nya
ID:na med en kommentar. 7.261 fick en ångkokare, eftersom validatorn såg det som en kopia av 7.89. Byggskript
`tools/bygg-fy1-varme-fasandring-2026-12-04.py`, korten också i `agent/FY1_VARME_FASANDRING_2026-12-04.json`.

## Kontroll

- `fysik1-fasandring`, `fy1-revision-2026-11-27`, `fysik1-facit-svarsrad` och bankvalidatorn är godkända.
- `fysik1-varme` har samma två fel som före omgången (7.144:s avrundning och ett äldre delkortsfacit med steglista).
