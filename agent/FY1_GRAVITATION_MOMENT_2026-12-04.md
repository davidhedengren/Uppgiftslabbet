# Fy1 kapitel 4: varierade kort i gravitation och kraftmoment (2026-12-04)

Omgång 4 samma dag (användaren: ”snyggt, fortsätt”), efter Newtons lagar, normalkraft/friktion och fjädrar/lutande plan.
Före omgången hade gravitation bara 9 kort på nivå 1 och moment 21.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| gravitation | 4.1220–4.1239 | 7 / 8 / 5 | två elever, två fartyg, jordens dragning ur gravitationslagen, lastbil och bil, båda massorna fördubblas, vad som ger fyra gånger kraften och halv massa med halvt avstånd (flerval), varför vi inte märker gravitationen (flerval), g 1 000 km upp, satellit 2 000 km upp, g på Mars, avstånd ur kraften, asteroidens massa, tre jordradier, jorden–månen, planet med dubbel massa, höjd där g = 9,00 m/s², jordens mot solens dragning i dig, satellit på 6 000 km höjd, massa för 1 N på 1 m |
| moment | 4.1240–4.1259 | 8 / 8 / 4 | skiftnyckel, dörr, cykelpedal, minsta kraft på en bult, skruvmejselns handtag (flerval), gungbräda (figur), spett, lastkran, nyckel som dras snett, planka på två stöd (figur), okänd vikt på linjal, resulterande moment, barn på vägghängd bänk, skottkärra, ojämn hantel, mobil i taket, katt på planka över vattnet (figur), kylskåp som tippar, stege mot slät vägg, bicepsmuskeln |

Totalt 40 kort, fyra flerval med kommentar till varje fel alternativ, tre figurer (granskade i skärmdump; plankans mått
justerade så att 1,0 m stämmer med lådans mitt). Gravitationskonstanten står inte i frågorna; jordens, månens, solens och
Mars data står i `kgInstruktion`. Talen är valda så att svar med G = 6,67·10⁻¹¹ och 6,674·10⁻¹¹ avrundas lika på två
värdesiffror. I moment visar facits sista uträkning svaret med samma precision och enhet som rättSvar, eftersom
`fysik1-moment` läser det sista ”≈ tal” i facit. 4.1249 frågar bara efter det vänstra stödet. Byggskript
`tools/bygg-fy1-gravitation-moment-2026-12-04.py`, korten också i `agent/FY1_GRAVITATION_MOMENT_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-kapitel4` (gravitationslistan, med G = 6,674·10⁻¹¹) och `fysik1-moment`
  (nu 66 numeriska uppgifter och 101 kontrollerade facitvärden).
- `fysik1-facit-svarsrad`, `felrapporter-ul-2026-12-01-uppfoljning` (rutnät) och bankvalidatorn är godkända.
