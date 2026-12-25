# Fy1: figur i stället för ”vertikalt plan” och inget summatecken i facit (2026-12-21)

## Bakgrund

Användaren tyckte att Fy1 4.317 var svår att tolka: ”En last med massan 72 kg ska hänga stilla i två
likadana lätta snören. Snörena går symmetriskt åt var sin sida i ett vertikalt plan …” Läraren förstod
inte själv hur lasten skulle hänga. Uppgiften behövde en figur i stället för den krångliga texten, och
facit skulle inte använda summatecken. Förklaringarna skulle förenklas i alla uppgifter.

## Beslut

1. En upphängning i två snören beskrivs med en figur och en kort text. Skriv inte ”i samma vertikala
   plan”, ”symmetriskt åt var sin sida” eller ”horisontalplanet”. Vinklarna står i figuren och i texten
   (”Båda kedjorna bildar vinkeln 40° med taket”).
2. Fysikfacit använder inte summatecken (\(\sum\), Σ). Skriv i stället:
   - lodrät jämvikt: \(F_{\text{upp}}=F_{\text{ned}}\)
   - vågrät jämvikt: \(F_{\text{höger}}=F_{\text{vänster}}\)
   - momentjämvikt: \(M_{\text{moturs}}=M_{\text{medurs}}\) (totalt moment åt varje håll)
   - Newtons lagar och kraftresultant: \(F_{\text{res}}=0\), \(F_{\text{res}}=ma\), \(F_{\text{res}}=F_1+F_2+\ldots\)
   - konstant fart på lutande plan: ”Konstant fart, så krafterna längs planet tar ut varandra: …”
   - komposantvis vektoraddition: ”lägg ihop x-komposanterna till \(R_x\) och y-komposanterna till \(R_y\)”
   - båda riktningarna: ”Jämvikt: krafterna tar ut varandra både vågrätt och lodrätt”
   - parallellkoppling: \(\dfrac{1}{R_{ers}}=\dfrac{1}{R_1}+\dfrac{1}{R_2}+\ldots\); medelvärde
     \(\bar t=\dfrac{t_1+t_2+\ldots+t_N}{N}\)
3. Summatecknet i matematikbankerna (binomialsummor i Ma5, kovarians i Ma2) är matematiskt innehåll och
   ändrades inte.

## Ändrade uppgifter

| Uppgift | Ändring |
|---|---|
| 4.317 | Ny text: ljuskrona 72 kg i två linor från taket, lika stora vinklar α med taket, varje lina tål högst 500 N, ”Hur liten får vinkeln α vara?”. Figur i uppgiften och kraftfigur i facit. Nytt facit enligt facitmallen (givet och sökt, \(F_g=mg\), kraftfigur, \(F_{\text{upp}}=F_{\text{ned}}\), \(2S\sin\alpha=F_g\), varför S = 500 N ger minsta vinkeln). Ny ledtråd. `svarVardesiffror` 4 → 2: 44,99° är en artefakt av g = 9,82, och g = 9,81 ger 44,93°; båda avrundas till 45°. `rättSvar` 44,99 är oförändrat. |
| 4.316 | Samma krångliga text (”i samma vertikala plan … mot horisontellt”). Ny text: boxningssäck 45 kg i två kedjor, båda 40° mot taket, med figur. Facit enligt facitmallen, svar oförändrat (343,74 N, ≈ 344 N). Ny ledtråd. |
| 4.236, 4.97 | ”i samma vertikala plan / åt motsatta sidor” bortstruket i `t`, `spelIntro` och båda delkorten; figuren fanns redan. Inledningen är fortfarande identisk i alla delkort. |
| 4.500 | Stycket ”Snörena går åt motsatta sidor i samma vertikala plan. Bortse från deras massa.” bortstruket; ”lätta snören” i första meningen i stället. |
| 229 Fy1-uppgifter | 556 summatecken i facit (`s`, delkortens `s`) och sju ledtrådar ersatta enligt punkt 2. Rubrikerna ändrades med en ordnad lista av exakta ersättningar som först lästes igenom en och en (196 unika rubriker); inga svar ändrades. |

Rubrikerna ”Tippgräns: …, \(\sum M=0\) kring kanten: \(\tan\theta=\ldots\)” (4.312, 4.513) är geometriska
villkor och fick bara ”Tippgräns: tyngdpunkten rakt över kanten: \(\tan\theta=\ldots\)”. De dubblerade
”kring kanten kring bordskanten/högra stödet” (4.255, 4.243) rättades samtidigt.

## Verktyg och kontroller

- `tools/fy1-snoren-summatecken-2026-12-21.py` gjorde ändringarna (råa textersättningar, formateringen
  bevarad; ska inte köras två gånger). Figurerna byggs i `tools/fy1_snoren_figurer_2026_12_21.py`.
- Regressionstest: `node --test tools/fy1-snoren-summatecken-2026-12-21.test.js` (inga summatecken i
  Fy1/Fy2, inget ”vertikalt plan”, 4.316/4.317 med figur och rätt svar, delkortens inledningar).
- `node tools/granska-uppgifter.js`: samma fynd före och efter (0 ERROR).
- `tools/fysik1-kapitel4.test.js` och `tools/fysik1-kap4-figurer-2026-11-19.test.js` går igenom.
- 4.317, 4.316, 4.236, 4.97, 4.500 och stickprov (4.1, 4.2, 4.6, 4.79, 4.107, 4.175, 4.453, 4.594)
  renderades med KaTeX och lästes igenom: uppgift, figur, ledtråd och facit. Inga KaTeX-fel.

## Efterjustering enligt lärarens val (2026-12-21, senare samma dag)

Läraren valde för kraftjämvikt utan ekvation i rubriken formlerna \(F_{\text{upp}}=F_{\text{ned}}\),
\(F_{\text{höger}}=F_{\text{vänster}}\) och \(F_{\text{uppför}}=F_{\text{nedför}}\), inte \(F_{\text{res}}=0\) och
inte bara ord. Därför ändrades 4.97, 4.99, 4.134, 4.236, 4.261, 4.264, 4.500, 4.595 och 5.888 (”krafterna tar ut
varandra både vågrätt och lodrätt”, ”Jämvikt vågrätt och lodrätt”, ”Jämvikt: \(F_{\text{res}}=0\) …” och
”krafterna längs planet tar ut varandra i båda fallen”). 5.73 och 5.91 (fordon med konstant fart) fick
\(F_{\text{framåt}}=F_{\text{bakåt}}\). Rubriker som redan har jämviktsekvationen (”Konstant fart, så krafterna längs
planet tar ut varandra: \(F=mg\sin\alpha\)”) och Newtons första lag med \(F_{\text{res}}=0\) står kvar. Byggskripten för
moment (`bygg-fy1-gravitation-moment-2026-12-04.py`, `mangd_2026_12_04/fy1_moment.py`) skriver nu
\(M_\text{medurs}=M_\text{moturs}\). Skydd: `tools/fy1-jamvikt-upp-ned-2026-12-21.test.js`.
