# Register över felmönster och tidigare beslut

Detta är ingången för framtida granskning. Läs den före bankändringar och sök
sedan upp uppgifts-ID:t i `agent/` och i testerna. Granskningsloggarna innehåller
matematisk kontroll, exakta ändringar, utfall och kommentarsförslag. Git visar
diffen och historiken. Registret är ett urval av återkommande mönster, inte en
förteckning över varje fel som någonsin rättats.

## Arbetsgång för nästa agent

1. Sök ID och feltyp, exempelvis `rg -n '1\.234|begreppssvar' agent tools`.
2. Läs aktuell uppgift, dess delkort och den tidigare motiveringen.
3. Lös matematiken självständigt och testa det faktiska elevflödet.
4. Undersök minst fem liknande uppgifter per feltyp när det finns relevanta fall.
5. Skriv en ny logg: granskade ID:n, ändrade ID:n, **Granskad – inget fel**,
   osäkra/ofullständiga kontroller och färdiga kommentarsförslag.
6. Lägg till nya felmönster eller uppdatera relevanta poster här. Länka testerna.

Ett tidigare beslut får ändras om det visar sig felaktigt, men det ska ske med
ny matematisk/pedagogisk motivering och verifiering. Befintliga mönster i banken
är inte facit. Ett test får inte tas bort eller försvagas för att dölja en återgång.

## FP-01: Frågan och rättningssvaret mäter olika saker

**Sök efter:** ”Vad betyder”, ”förklara”, ”ange skärningen”, flera namngivna storheter
med svar som bara består av ett belopp eller en punktsträng.

**Beslut:** antal svarsfält, etiketter, ordning och rättning ska motsvara frågan.
Begreppsfrågor får inte rättas genom att eleven måste gissa en exakt fras.
Använd granskade förklaringsalternativ eller manuell bedömning när det behövs.

**Exempel:** ma2 1.234 b frågade vad 45 betydde men lagrade ”45 kr”. Nu prövas
förståelsen av fast avgift genom förklaringsalternativ på spelkortet. 1.29 har
x/y-fält; 1.299 har fält för T-shirts och hoodies. 2.12 b frågar efter faktorn.

**Skydd:** Kunskapsgymmet `tools/modellgranskning-ma2-2026-10-09.browser.py`,
`tools/felrapporter-2026-10-09-2049.browser.py`.

**Underlag:** [modellgranskning](MODELLGRANSKNING_MA2_2026-10-09.md),
[rapporter 20:49](FELRAPPORTER_2026-10-09_2049.md).

## FP-02: Delkort saknar tidigare information eller visar andra delars facit

**Uppföljning 2026-10-14 13:25:** Mato1 #2.82 och tretton analoger visar
en funktion på varje kort. Där används singular och giltig HTML;
huvudbladets plural och matematik behålls. Ma2 #3.201 a får
egna x/y-etiketter, medan b-facit beräknar dubbla MB från sina synliga data
i stället för att börja med A:s osynliga koordinater. Se
[granskning 13:25](FELRAPPORTER_2026-10-14_1325.md).

**Sök efter:** `spelDelning`, saknat `spelDelar[i].s`, ”använd”, ”samma”, ”modellen”,
”mer än så”, facit som börjar med ett mellanresultat utan att det ges på kortet.

**Beslut:** varje kort ska innehålla sina givna värden, formel/figur, eget facit
och relevant ledtråd. Om ett tidigare resultat behövs för den avsedda nivån,
ge det direkt. Kalibrera kortets nivå efter den information som faktiskt visas.
Huvuduppgiftens och spelkortens delar ska ha entydig koppling till svaren.

**Tillägg 2026-10-11:** 3.311 hade sin vektorfigur i huvuduppgiften men inte i
c-kortet. Egna korttexter ersätter `spelIntro`; kontrollera därför den faktiskt
renderade frågan. Alla delar får riktningarna i egen SVG, medan c behåller
enbart sina behövliga tal 50 s och 0,9 m/s. ”Överfarten” ersätts med resan
till andra stranden, även i jämförelsen 3.131. Se
[rapporter 11:31](FELRAPPORTER_2026-10-11_1131.md) och
`tools/felrapporter-2026-10-11-1131.test.js`; konsumentens browsertest har samma datum.

**Exempel:** ma2 1.271 b får kilometerpriset och c hela taximodellen. 2.11 b får
förändringsfaktorn. 2.361, 2.363 och 2.365 har egna delfacit. 2.195 b får
kvadratkompletterad form i sitt kort och en förklaring till minsta värdet.

**Skydd:** `tools/delkort.test.js`, `tools/foljdgranskning-ma2-2026-10-09.browser.py`,
`tools/modellgranskning-ma2-2026-10-09.browser.py`,
`tools/kvadratkomplettering-2026-10-09.browser.py` (Kunskapsgymmet).

**Underlag:** [följdgranskning](FOLJDGRANSKNING_MA2_2026-10-09.md),
[modellgranskning](MODELLGRANSKNING_MA2_2026-10-09.md),
[kvadratkomplettering](KVADRATKOMPLETTERING_2026-10-09.md).

## FP-03: Algebraisk likhet räcker inte när en särskild form efterfrågas

**Sök efter:** ”faktorisera”, ”kvadratkomplettera”, ”förenkla”, ”decimalform”
kombinerat med generiskt `svarFormat:"uttryck"` eller saknat format.

**Beslut:** kontrollera både matematiskt värde och efterfrågad form. Generiska
likhetsgenvägar får inte godkänna ursprungsuttrycket i en omskrivningsuppgift.
Använd ett uttryckligt svarsformat; ändra inte vanlig uttrycksrättning globalt.

**Exempel:** ma2 2.19, 2.71, 2.88 a, 2.190, 2.194 och 2.195 a använder
`kvadratkompletterat`. `(x-3)^2+4` och `4+(3-x)^2` godtas; `x^2-6x+13` är
matematiskt lika men besvarar inte kvadratkompletteringsfrågan.

**Avgränsning:** den nya kontrollen gäller x-polynom på formen `A*(x+h)^2+k`,
med en uttrycklig kvadrat och x-koefficient ±1 inne i parentesen. Den ska inte
sättas på godtyckliga andra uppgiftstyper utan separat granskning och tester.

**Skydd:** `tools/kvadratkomplettering-2026-10-09.browser.py` i Kunskapsgymmet.
**Underlag:** [kvadratkomplettering](KVADRATKOMPLETTERING_2026-10-09.md).

## FP-04: Modellvillkor och svarsenheter saknas eller blandas ihop

**Sök efter:** olika storheter i samma ekvation, saknad `svarEnhet`, avrundat
facit med för snäv tolerans, rörelsemodeller utan nödvändigt fartvillkor.

**Beslut:** behåll bara villkor som behövs och skriv dem enkelt. Kontrollera
fråga, beräkning, visad enhet och accepterade elevsvar tillsammans.

**Exempel:** ma2 1.37 använder kg kryddblandning och kg salt, inte odefinierad
salthalt i liter. 1.326 anger lika paddlingsfart relativt vattnet. 1.325 får kg
i svarsfältet. Se också fysikrapporten om tre värdesiffror.

**Skydd:** `tools/modellgranskning-ma2-2026-10-09.browser.py`,
`tools/felrapport-6-422.browser.py` i Kunskapsgymmet.
**Underlag:** [modellgranskning](MODELLGRANSKNING_MA2_2026-10-09.md),
[fy1 6.422](FELRAPPORT_6_422_2026-10-09.md).

## FP-05: Nivå eller variation följer en mall i stället för elevens arbete

**Sök efter:** identiska grafsvar, nivå 1 med modellering och flera beroende steg,
eller delkort som är lika högt graderade trots givna mellanresultat.

**Beslut:** nivå 1 är de allra enklaste uppgifterna. Bedöm träningsnivå, E/C/A
samt arbetsinsats separat. Höj eller sänk individuellt. Variationsproblem kräver
inte att varje liknande uppgift ändras.

**Exempel:** ma2 1.296–1.302 ligger på nivå 2; grafuppgifter har varierade
skärningspunkter. 3.529 a ligger på 4 medan 3.523 sänktes till 2. Taxikorten
1.271 har nivåerna 3/2/1 efter vad som ges på varje kort.

**Skydd och underlag:** [rapporter 20:49](FELRAPPORTER_2026-10-09_2049.md),
[följdgranskning](FOLJDGRANSKNING_MA2_2026-10-09.md),
[modellgranskning](MODELLGRANSKNING_MA2_2026-10-09.md) och deras webbläsartester.

## FP-06: Facit räknar rätt men förklarar inte beräkningen

**Sök efter:** ”Lös systemet” följt av enbart svar, uppdelade meningar i flera
numrerade steg, långa formler som kräver sidscrollning, fel variabelnamn.

**Beslut:** visa den avgörande substitutionen/eliminationen och nödvändiga
mellanled i korta, begripliga rader. I fysik används inte numrerade steg enligt
användarens instruktion. Kontrollera facit på mobil och dator.

**Exempel:** ma2 1.296–1.302 hade ingen uträkning mellan system och svar.
1.223 fick en kortare elimination; 1.30:s förklaring jämförde felaktigt
”x-koefficienterna” trots att det var y-koefficienterna.

**Skydd och underlag:** [följdgranskning](FOLJDGRANSKNING_MA2_2026-10-09.md),
[modellgranskning](MODELLGRANSKNING_MA2_2026-10-09.md), motsvarande webbläsartester.

## Att hitta äldre historik

Övriga granskningar finns i `agent/FELRAPPORT*.md`, `agent/FYSIK*.md` och
andra ämnesspecifika loggar. Sök alltid även där. Detta register ersätter inte
historiken eller ämnesreglerna. Rapportstatus i appen är skild från Git-historik;
en push innebär inte att rapporter har markerats som avslutade.

## FP-07: Elektronöverskott, influens och Coulombs lag

**Sök efter:** ”hur många elektroner har avlägsnats” utan känt utgångsläge,
`rättSvar:null` på numeriska elektronfrågor, saknade elektron-enheter,
slutrader som bara anger elementarladdningen, långa enhetsomvandlingar,
A/C-märkta direkta halveringar och ord som ”repellerande” på enkla kort.

**Beslut:** skilj tidigare överföring från aktuellt elektronunderskott.
Visa tecken, nödvändiga enhetsomvandlingar och mellanled utan nummersteg.
En direkt halvering är normalt E/nivå 1; Q/e med enhetsomvandling normalt E/2.
Rutinuppgifter blir inte C bara för att de innehåller två kontakter.
Numeriska kort kräver inte manuell komplettering om ingen motivering efterfrågas.

**Influens:** omfördelning inom ett isolerat föremål ändrar inte nettoladdningen.
Håll isär laddningsförskjutning i papper och rörliga elektroner i metall.

**Tillägg 2026-10-11:** i 8.503 prövas också missuppfattningen att elektroner
sitter fast i metallkulan. Alternativet är felaktigt och får egen återkoppling:
en del av metallens elektroner kan röra sig genom metallen. Lägg inte samma
förklaring om fri elektronrörelse på pappers-/isolatoruppgifter.
Se [rapporter 11:31](FELRAPPORTER_2026-10-11_1131.md).
Vid jordning/separation ska ordningen framgå. Attraktion ensam bevisar inte
motsatt nettoladdning. Lika stora krafter tar bara ut varandra vid motsatt riktning.

8.73 kräver att elektroskopet är oladdat från början. Ange detta utgångsläge
utan att överförklara i frågan. Om ett korts facit avslöjar nästa svar kan
delarna förenas på spelkortet, samtidigt som lärarbladets delar bevaras.
Utelämnade spelkort kräver entydig bokstavsmappning till originalets metadata.
8.306–309 varierar Coulombgruppen med avstånd, Newtons tredje lag och
förändringsfaktorer i stället för fyra nästan identiska uträkningar.

8.71 b hade 0 i rättningsmetadata men ett felaktigt kortslutsvar 84,3 µN:
det senare gällde bara en granne. Visa kraftsumman, 0 N, och förklara
symmetrin. 8.68/74 visar att storlek och riktning måste prövas var för sig
när båda efterfrågas. 8.21:s lärar-d bevaras men utelämnas i spelet eftersom
c:s facit redan förklarar sambandet. Se
[Coulomb- och fältgranskning 2026-10-10](COULOMB_OCH_FALT_FYSIK1_2026-10-10.md).

**Enheter:** N/C och V/m är likvärdiga. Kunskapsgymmets dimensionsjämförelse
utvecklar C = A·s och V = J/C. Bevara prefix och avvisa fel dimension.
`tools/elektriska-enheter.test.js` och det faktiska elevflödet i
`tools/coulomb-falt-fy1-2026-10-10.browser.py` skyddar detta.
Ledtrådar om ΣF = ma ska inte återinföras i rena E = F/q- eller U = Ed-frågor.

**Miniräknare:** användarbeslut 2026-10-09: alltid tillåten i fysik, även på
begreppskort. Återställ inte `miniräknare:false` med hänvisning till låg nivå.

**Exempel och skydd:** [fullständig logg](LADDNING_FYSIK1_2026-10-09.md).
8.35 b saknade självrättning; 8.56 hade missvisande kortslutsvar;
8.182/8.315 låg för högt; 8.475 behöver mellanledet 3−(−2)=5 µC.
Kunskapsgymmets `tools/laddning-fy1-2026-10-09.browser.py` prövar berörda
kort, alternativ, korrekta avrundningar, felaktiga tecken och mobila facit.


## FP-08: Flera fysikstorheter på samma delkort

**Sök efter:** ”varje resistor”, ”båda polerna”, ”potentialerna” eller flera
namngivna effekter, där `rättSvar` är null, en ensam storhet eller kortets
slutrad bara innehåller det sista värdet. Sök även efter beroenden som
”den energin” eller ”samma punkt” utan egna data på spelkortet.

**Beslut:** ordnade storheter får delens `svarsstruktur: "ordnad"` och egna
`svarEtiketter`. Kunskapsgymmet bevarar dessa vid `expandGameTask`; rotmängder
utan uttrycklig ordning fortsätter vara mängder. Fria motiveringar måste
bedömas manuellt eller ersättas på spelkortet av genomtänkta alternativ med
förklaringar. Läraruppgiftens fria resonemang får finnas kvar.

**Exempel:** 8.49, 8.103, 8.117, 8.144, 8.149, 8.150, 8.40, 8.55,
8.131, 8.132 och 8.135. Se [granskningslogg](ELEKTRICITET_FYSIK1_2026-10-09.md).
Samma mönster är rättat i parallelluppgifterna 8.16, 8.19, 8.91, 8.136,
8.142 och 8.155. 8.141 visar att en storhet given bara i a måste flyttas till
gemensam information när även b/c behöver den. Facitets blockelement ska
vara syskon till delrubrikernas stycken, aldrig en div inuti ett p-element.
`tools/delkort.test.js` och `tools/elektricitet-fy1-svar.browser.py` i
Kunskapsgymmet skyddar fältordning, enheter och rättning. Fysikmodeller finns
i masterrepots `tools/fysik1-elektricitet.test.js`.

**Figurer:** kontrollera faktisk förbindelse till batteripolerna. En ledning
får varken sluta med ett glapp eller fortsätta genom batteriets två plattor.
8.49 visar varför polaritet också måste kontrolleras mot jordpunkt och facit.
Geometrikontroll räcker inte för elektrisk korrekthet.

## FP-09: Sant alternativ som inte definierar begreppet

En envalsfråga får inte använda ett också sant påstående som tydligt fel
utan att avgränsa vad frågan efterfrågar. I 5.364 var sammanlagd
rörelseenergi rätt definition av elastisk stöt, men rörelsemängdens
bevarande var också sant under det givna antagandet. Ersättningen skiljer
varje bolls rörelsemängd från deras summa. Fysikfacit om elastisk stöt
ska inte ändras. Se [rapport och sex jämförelser](FELRAPPORT_5364_2026-10-09.md).

## FP-10: Fält, kraft och vardagligt riktningstänkande

Ett spelkort ska fråga efter samma storhet som lärarfrågan. 8.106 frågade
fältstyrka i huvuduppgiften men kraft på en ny testladdning i spelkortet; de två
numeriska korten och N/C-enheterna är nu samstämmiga. Jämför med 8.65, 8.321,
8.326, 8.328 och 8.336. Kraftens storlek använder laddningens belopp; en
uttryckligen efterfrågad kraftkomponent behåller sitt tecken.

Kraftens riktning avgör inte ensam rörelsens riktning utan startvillkor.
8.11, 8.60 och 8.105 frågar därför kraftens riktning. En negativ laddning
påverkas motsatt fältet; en positiv i fältets riktning. 8.47 har däremot
uttryckliga horisontella och lodräta startvillkor, och dess avvikelse är
beräkningsbar. 8.69 skiljer svävande jämvikt från fallet när fältet stängs av.

Punktladdning: dubbelt avstånd ger en fjärdedel (8.59, 8.106, 8.115).
Parallella plattor vid oförändrad spänning: dubbelt avstånd ger hälften
(8.168). Återanvänd inte en generell avståndsledtråd mellan dessa modeller.

Rutinberäkning med omvandling är E/nivå 2; den blir inte C/A av stora
exponenter eller en kvadratrot. 8.337, 8.341, 8.343, 8.345 och 8.347 är
exempel. Givna vinkelräta fält som summeras med Pythagoras är också E/2 i
8.350, 8.353, 8.356 och 8.359. Sammanhängande strategi/härledning bedöms
separat, liksom nivån på ett fristående kort med givna mellanresultat.

Se [fullständig fältlogg](FALT_HELA_FYSIK1_2026-10-10.md),
`tools/fysik1-falt-hela.test.js` och Kunskapsgymmets
`tools/falt-hela-fy1-2026-10-10.browser.py`. Två värdesiffror godtas bland
annat för 8.47 c och 8.115 d. Geometrivarningar för minus inuti
laddningssymboler måste bedömas visuellt; en verklig text–fältlinjekollision
som 8.60:s laddningsetikett behöver däremot rättas.

## FP-11: Coulombkort med dold föregående beräkning eller ofullständigt slutsvar

Kontrollera om kortet använder en redan beräknad laddning, kraft eller
fältkomponent som inte visas. Ge mellanresultatet på just det kortet och
beräkna dess target och facit från det givna värdet, även när värdet är
avrundat. 8.58 c/d, 8.119 b, 8.121 c, 8.33 c, 8.160 c, 8.161 c,
8.479 b, 8.485 b, 8.486 b, 8.488 b och 8.493 b är jämförelser.
Lärarens huvuduppgift får behålla sin sammanhängande beräkning.

8.121 b frågar efter två krafter; 8.33/8.160 c efter storlek och riktning.
Alla efterfrågade svar ska ha egna namngivna ordnade fält. Storlek och
vinkel behöver olika enheter. Att bara lägga sista värdet i facitets
slutrad tappar en del av frågan. Jämför FP-08:s 8.49, 8.103, 8.117,
8.40 och 8.131. 8.488 a ska visa endast den större roten; nästa korts
mindre laddning får inte stå i a-facit.

Lika laddningsfördelning vid kontakt kräver likadana metallkulor; 8.119
saknade det villkoret. Nollpunktens svar måste ange vilken källaddning
avståndet räknas från. Nollpunktsalgebra kräver en förklaring av varför
de motriktade fälten sätts lika, följd av kvadratroten och lösningen.
32/34/314/320/484 i kapitel 8 visar modellen. Enkel symmetri är däremot
E/nivå 2 i 8.313, inte A.

SVG-avstånd för små laddade kulor ska gå mellan mittpunkterna. I 8.160
låg det gamla måttstrecket mellan cirkelkanterna; den nya figuren har
mått till mittpunkterna. Kontrollera att hjälplinjer slutar före kulorna
eller ligger bakom deras bakgrund, och att laddningsetiketter har plats
även nära lodräta linjer. 8.33, 8.160, 8.316, 8.317, 8.319 och 8.489
är visuellt granskade jämförelser.

Se [fullständig logg och återkopplingslista](COULOMB_RESTERANDE_FYSIK1_2026-10-10.md),
`tools/fysik1-coulomb-hela.test.js` och Kunskapsgymmets
`tools/coulomb-hela-fy1-2026-10-10.browser.py`. Granskningsstatus med
ID:n och loggproveniens finns i `agent/ELEKTRICITET_GRANSKNINGSSTATUS.json`.
Det registret säger uttryckligen att hela banken och hela andra manuella
rundan ännu inte är klara.

## FP-12 – resistansgeometri, fristående kort och temperaturändring

2026-10-10: 68 manuella kretsgranskningar finns i
[KRETSAR_FYSIK1_2026-10-10.md](KRETSAR_FYSIK1_2026-10-10.md).

Kvadrera hela radien efter omvandling till meter. Skriv exempelvis
`A=π(2,0·10⁻⁴)²`, aldrig `π·0,20·10^{-3\,2}`. 8.410, 8.412,
8.413, 8.425, 8.427, 8.428 och 8.436 hade den senare feltypen.
Det numeriska svaret kunde ändå vara rätt. Visa area och relevanta
mellanresultat i facit; dela långa ekvationskedjor över rader för mobil.

Ett fristående spelkort med givna avrundade mellanresultat ska använda
sina egna `rättSvar`, `tolerans`, `svarEnhet`, `svarFormat`,
`självrättning` och `manuellKomplettering`. Uttryckliga delvärden har
företräde i `expandGameTask`; när delvärden saknas används huvuduppgiftens
metadata och originaletikett som tidigare. Flerfältslayout bestäms efter
prioriteringen. Kontrolljämförelser: 8.8, 8.28, 8.61, 8.157, 8.424
 och 8.436. Ursprungligt lärarfacit får fortfarande använda full precision.

Förväxla inte en lampas märkström med strömmen när kabelresistans ingår
(8.84), och skriv inget maximivillkor om frågan egentligen söker exakt
önskad lampspänning (8.438). 3:1 innebär fyra delar, inte fem (8.416).
Kopparresistivitet behöver anges när den krävs; 8.196, 8.198 och 8.200
saknade den. Två av tre kloner blev inversa area-/längdfrågor.

`svarFormat:"temperaturandring"` är ett uttryckligt opt-in för en
**temperaturdifferens**. Samma tal i K och °C godtas, utan 273-offset.
Detta får inte användas för absolut temperatur. Jämför 8.440 med
8.439 och 8.441–8.444. Regressioner prövar både rätt tal i båda enheterna,
fel enhet, fel 273-omvandling och oförändrad absolut temperaturrättning.

Grafritning och fri linjeanpassning ska fortsatt kunna vara läraruppgifter
(8.81, 8.108). Metodjämförelsen i 8.158 c bevaras hos läraren men ska inte
bli ett andra spelkort som redan fått samma slutsvar från b.
Se `tools/fysik1-kretsar.test.js`, Kunskapsgymmets
`tools/temperaturandring.test.js`, `tools/delkort.test.js` och
`tools/kretsar-fy1-2026-10-10.browser.py`. Alla granskade ID:n och
återstående uppgifter registreras i `ELEKTRICITET_GRANSKNINGSSTATUS.json`.

## FP13 – efterfrågad storhet, fristående batterikort och omöjliga energimodeller (2026-10-10)

135 kopplingsuppgifter är genomlästa och omräknade, med ID-för-ID-kommentarer i [KOPPLINGAR_FYSIK1_2026-10-10.md](KOPPLINGAR_FYSIK1_2026-10-10.md) och maskinläsbart ändringsunderlag i motsvarande JSON. Se särskilt 8.39, 8.112, 8.97, 8.164, 8.99, 8.13 och 8.402: ett korrekt mellanled gör inte ett gammalt motstridigt slutsvar korrekt. Facit och rättning måste svara på den storhet frågan faktiskt efterfrågar. En fråga om kopplingstyp ska inte rättas som effekt i W.

Delkort med avrundade givna mellanvärden ska ha egna numeriska mål: exempelvis 8.43, 8.94, 8.162, 8.402, 8.403, 8.407 och 8.409. Föräldralösningen kan samtidigt använda full precision. Bevara denna avsiktliga skillnad och förklaring; återställ inte gamla föräldravärden i barnkort. Två efterfrågade strömmar/spänningar ska ha två namngivna fält och ordnad rättning: 8.18, 8.87, 8.90, 8.98, 8.162, 8.164. Numeriska kort ska inte blockeras av gammal manuellKomplettering, som i 8.154.

Ett värmeproblem behöver veta vart energin går, kort och tydligt: 8.451, 8.455, 8.457, 8.458, 8.459, 8.460 och 8.462. Temperaturökning, exempelvis 8.452b, använder temperaturandring så att samma tal i K och °C godtas utan 273-omvandling. Energi som fås tillbaka vid batteriurladdning är inte automatiskt all kemiskt lagrad energi. 8.98 använder för låg spänning för en extrapolering där förlusten överstiger tillförseln; detta granskas som orimlig modell, inte som ett möjligt driftfall. En säkrings märkström är inte en exakt utlösningstid (8.96). Högre inre resistans kan göra bilstart svårare, men utan startgräns kan man inte säkert säga att bilen inte startar (8.162).

Rutinuppgifter klassas efter fysikvalet, inte antalet multiplikationer eller ursprungliga A-markeringen: 8.202, 8.205, 8.203, 8.206, 8.235, 8.238, 8.241 och 8.447. Direkt formel nivå 1; vanliga omvandlingar/bekanta samband nivå 2. Fri grafritning 8.10 och generellt symboliskt resonemang 8.153 bevaras hos läraren. För optimering 8.13 behövs en verklig motivering till R = r; numeriskt optimalvärde ensamt ersätter inte lärarens resonemang.

Kretsfigurer har kontrollerad topologi och större Arial-etiketter med marginaler. Ändra inte polaritet, amperemeterns seriekoppling eller voltmeterns parallellkoppling när figurer förbättras. A/V ligger avsiktligt inne i instrumentcirklar. De äldre små/överlappande etiketterna i bland annat 8.52, 8.95, 8.123, 8.130, 8.134 och 8.154 ska inte återinföras.

## FP14 – nuklidantal, massjämförelse och energi per nukleon (2026-10-10)

Alla 78 nukliduppgifter är manuellt genomlästa. ID-för-ID-beslut och kommentar finns i [NUKLIDER_FYSIK1_2026-10-10.md](NUKLIDER_FYSIK1_2026-10-10.md) och motsvarande JSON. Aktuell kapitelstatus finns i KARNFYSIK_GRANSKNINGSSTATUS.json; övriga kärnfysikområden är ännu inte färdiggranskade.

Exakta partikelantal rättas med tolerans 0 (9.202, 9.203, 9.207, 9.214, 9.231, 9.241). Enkla subtraktioner och direkta energiomvandlingar är nivå 1, inte automatiskt C eller A (9.218, 9.220, 9.221, 9.224, 9.228, 9.230). Omvänd massdefekt med mycket små masskillnader behöver uttrycklig precision: 9.235 fem decimaler, 9.389a och 9.392 fyra, 9.397 tre. En tvåprocentstolerans på själva atommassan skulle gömma hela massdefekten och får inte ersätta dessa snäva toleranser.

Skilj kärnmassa från atommassa. Jämför med proton/neutron för kärnmassa; med väteatom/neutron för atommassa så att elektronbidragen balanserar (9.20, 9.31, 9.35, 9.61, 9.62, 9.68, 9.398). Insatta massor i facit ska behålla givna decimaler. Irrelevant elektronmassa ska inte läggas tillbaka i dessa kort. Facit visar masskillnad och energiomvandling före slutsvar.

Optin-formatet energi_per_nukleon godtar MeV och MeV/nukleon samt korrekt omräknade eV/keV/GeV/J. Det får inte godta energi per sekund eller fel dimension. Använd bara för energi per nukleon, inte total energi (9.219 och 9.223 söker nu total energi). Granskade analoger är 9.218, 9.220, 9.227, 9.230, 9.236, 9.394, 9.395. Regressioner: tools/fysik1-nuklider.test.js i master och tools/energi-per-nukleon.test.js samt tools/nuklider-fy1-2026-10-10.browser.py i konsumenten.

Alla efterfrågade antal/storheter får namngivna fält: 9.22, 9.34, 9.36, 9.61, 9.66. Kort med eget avrundat mellanvärde använder detta värde, medan lärarens sammanhängande lösning får räkna med full precision (9.19b, 9.31d, 9.32b, 9.66b/c, 9.393b, 9.394b, 9.395b). Lärarens fria motiveringar bevaras och rättas manuellt; de ska inte skapa beroende spelkort som redan fått sitt svar. Plusmärken i protoncirklarna i 9.36 är avsiktliga och korrekt placerade. Radien i 9.66 går från centrum till kanten.

## FP15 – radioaktivitet: sökt storhet, halveringsmodeller och inversa tidsenheter (2026-10-10)

Samtliga 101 uppgifter i aktivitet är manuellt granskade med ID-för-ID-beslut och kommentarsförslag i [AKTIVITET_FYSIK1_2026-10-10.md](AKTIVITET_FYSIK1_2026-10-10.md) och motsvarande JSON. Kärnfysikstatus omfattar nu 179 av 450 uppgifter, inte hela Fysik 1 eller dess andra granskningsvarv.

Ett gammalt slutsvar kan vara fel även när beräkningen före det är korrekt: 9.27a/b ska ge 4,5/2,25 µg, 9.43a betyder 15 sönderfall/s, 9.58b söker 60 minuter och inte 500 Bq, 9.80a söker två halveringstider och inte 2⁻², 9.81b/c och 9.82b hade motstridiga gamla slutsvar, 9.88b söker fyra halveringstider och inte 50 Bq. Varje kort ska använda egna givna mellanvärden (9.5c, 9.18c, 9.30b, 9.81b/c, 9.85b, 9.345c/d, 9.359b/c, 9.360b/c) och ha bara relevanta data.

Direkt halvering, igenkänd halvminskning och enkel division är nivå 1: 9.123, 9.134, 9.135, 9.136, 9.146. Vanliga enhetsomvandlingar och direkt användning av halveringsformel är nivå 2: 9.57, 9.139, 9.142, 9.143, 9.335, 9.338. Att lösa en exponentialekvation med logaritmer är nivå 3. Två olika isotopers ändrade kvot eller förorenat kol kräver egna modellval och ligger högre (9.151, 9.348, 9.352, 9.357, 9.427). Facit visar logaritmsteget innan tiden löses ut, utan numrerade steg.

Sönderfall minskar mängden ursprunglig radioaktiv isotop, inte nödvändigtvis hela provets massa (9.27). Trämassa är inte kolmassa: 9.426c måste ange 200 g kol för att kunna använda Bq per gram kol. Andelar i blandningar avser tydligt kolmassan eller antalet kärnor (9.151, 9.342, 9.357). En isotops egen aktivitet ska inte utan vidare kallas total aktivitet inklusive radioaktiva dotterämnen (9.5, 9.341, 9.355, 9.358, 9.359). Rymdkällan 9.360 söker värmeeffekt och använder given energi per sönderfall, inte en alfapartikels energi som om den säkert var all energi eller elektrisk effekt.

9.84:s skärning är cirka 15,6 dygn, inte 26, när X börjar på 600 Bq med T = 20 dygn och Y på 400 Bq med T = 80 dygn. Raka segment gav även fel skärning. 9.11, 9.37 och 9.84 har nu exponentiella SVG-kurvor med kontrollerade skalor och tydligt placerade axel-/kurvnamn. Avläsningstoleranser får inte bytas mot exakt algebraisk rättning. 9.346 anger att den extremt lilla aktiviteten är ett medelvärde från en matematisk modell, inte en bråkdel av en verklig kvarvarande kärna. 9.427:s antagna startkvot är en modell, inte en säker bestämning av solsystemets ålder.

Kunskapsgymmets enhetstolkning behandlar upphöjda exponenter och vanlig notation lika: år⁻¹, år^-1, 1/år samt s⁻¹, s^-1, 1/s. I ett svar som "0,12 1/s" tillhör ettan enheten; den får inte bli en extra decimal i talet. Kontrollerade analoger: 9.83a, 9.143, 9.335a, 9.85a, 9.81a och 9.345a. Se tools/fysik1-aktivitet.test.js, konsumentens tools/radioaktiva-enheter.test.js och tools/aktivitet-fy1-2026-10-10.browser.py. Tidigare kärn- och kretskontroller passerar också.

## FP16 – stråldoser: bestrålad vävnad, dosenheter och pedagogiska energiintermediater (2026-10-10)

Alla 77 uppgifter har granskats manuellt. ID, ändrade fält och kommentarsförslag finns i [STRALDOSER_FYSIK1_2026-10-10.md](STRALDOSER_FYSIK1_2026-10-10.md) och motsvarande JSON. Kapitelstatus är nu 256 av 450; hela Fysik 1 och andra granskningsvarvet är inte färdiga.

Ekvivalenta doser får summeras för samma vävnad, inte för olika organ och sedan kallas kroppens ekvivalenta dos (9.15, 9.89, 9.178, 9.186, 9.189). Lungdos får inte beräknas med helkroppsmassa: 9.367/9.384 anger nu den bestrålade vävnadens massa och en uttrycklig isotopmodell. Bara egna sönderfall ingår och konstant radonmängd anges. Energi per sönderfall kan vara ett givet medelvärde; hävda inte att beta alltid har en enda energi eller att en förenklad koboltmodell är hela sönderfallsschemat (9.368, 9.369, 9.373, 9.378, 9.386, 9.387).

Direkt dos-/energi-/tidssamband är nivå 1, inte automatiskt C eller A: 9.153, 9.154, 9.168, 9.170, 9.176, 9.179, 9.259. Omvända viktfaktorer, skärmningstid och genomsläppt procent ger variation (9.174, 9.176, 9.180, 9.182, 9.188, 9.194). 9.178 var identisk med 9.159 och använder nu två undersökningar i samma vävnad.

Visa energi per partikel, total energi och dos i rätt enheter innan ekvivalent dos: 9.365, 9.366, 9.368, 9.369, 9.371, 9.375, 9.378, 9.379, 9.387. Delkort med egna avrundade givna värden måste ha motsvarande eget mål (9.94, 9.97, 9.98, 9.373, 9.380, 9.385, 9.386); föräldern får använda full precision. 9.370 kräver summerat antal sönderfall när aktiviteten avtar, inte konstant startdosrat. 9.372 söker 25 µSv per undersökning; Sv och mSv ska fungera efter korrekt omräkning. Temperaturökning 9.363/9.365b använder temperaturandring utan 273-offset.

9.96 har en jämnt graderad avståndsskala; gamla bågar hade inte strålkällan som centrum. Bakgrundsrektangeln vid viewBox-kanten är avsiktlig. 9.378b och 9.381 har kortare formler för mobil. Skyddande tester: tools/fysik1-straldoser.test.js och konsumentens tools/straldoser-fy1-2026-10-10.browser.py.

## FP17 – halveringstjocklek, entydiga alternativ och fotonenergi (2026-10-10)

38 uppgifter manuellt granskade i [STRALNING_FYSIK1_2026-10-10.md](STRALNING_FYSIK1_2026-10-10.md) och motsvarande JSON. 9.13c söker cirka 7,97 cm och hade inget numeriskt rättningsmål; detta är nu självrättande. Halveringstjocklek ska finnas på varje eget kort. Facit visar antal skikt, kvarvarande andel och vid behov logaritmen (9.2, 9.13, 9.93, 9.184, 9.187, 9.190, 9.193, 9.284, 9.286). De tidigare nivå 4-klonerna är rutinfrågor på nivå 2 och söker nu olika storheter. 9.190 söker exakt fem plattor; tolerans 0 på antal.

9.256 hade synligt ljus som felalternativ till strålning som stoppas av papper. Papper kan även stoppa synligt ljus; alternativet är nu beta. Begränsa materialjämförelser till givna alternativ (9.282). En alfastrålare ska inte beskrivas som ovillkorligt ofarlig utanför kroppen (9.7, 9.283). En elektromagnetisk jämförelse av fotonernas kemiska verkan är inte ett påstående att radiovågor aldrig kan avge energi eller skada genom värme (9.313). Korrekt fotonmodell och prefix kontrolleras också i 9.310, 9.311, 9.323, 9.324, 9.325 och 9.327.

E=hf och E=hc/λ med rutinomvandlingar är nivå 2, inte automatiskt C/3. Använd full numerisk precision för rättningsmål men korta beräkningsrader i facit. 9.305/9.324 innehöll trasig text i matteblock; denna är borttagen. Långa halveringskedjor delas för mobil. SVG 9.7 har större etiketter utan betakrock och visar att gamma dämpas gradvis. Tester: tools/fysik1-stralning.test.js samt konsumentens tools/stralning-fy1-2026-10-10.browser.py.

## FP18 – medicinska kortmodeller och enkla partikelbegrepp (2026-10-10)

41 manuellt granskade uppgifter finns med ID, ändrade fält och kommentar i [PARTIKLAR_MEDICIN_FYSIK1_2026-10-10.md](PARTIKLAR_MEDICIN_FYSIK1_2026-10-10.md) och motsvarande JSON. Kapitelstatus: 335 av 450. Hela Fysik 1 och andra varvet pågår.

9.3 hade omkastade a/b i lärarfacit; aktivitet 50 MBq hör till a och tre halveringstider till b. Varje kort ska bara visa relevanta data (9.3, 9.12, 9.28, 9.56, 9.92, 9.329). Lärarens härledning i 9.28a är fortsatt manuell; spelet får formeln och rättar numeriskt. 9.28b använder kortets 7,27 dygn. Skilj patientens biologiska utsöndring från en modell med bara radioaktivt sönderfall (9.3, 9.28, 9.296, 9.302). 20 GBq i 9.56 är ett produktionsparti, inte en given patientdos. Undvik absolut måste produceras nära och bestämd tidpunkt när bestrålning slutar (9.56, 9.299).

Gammastrålning väljs för att en del kan registreras utanför kroppen, inte för att varje sönderfall ovillkorligt ger lägre dos (9.297). Doser adderas i all bestrålad vävnad; tre riktningar kan koncentrera hög sammanlagd dos i tumören (9.301 med ny SVG). 9.92 anger värmekapacitet och att energin blir värme; temperaturandring används för K och °C. 9.298 har korrekt summa 1022 keV och godtar normal avrundning.

Direkt partikelklassificering och kvarkladdning är nivå 1 (9.261–9.263, 9.268, 9.269, 9.273, 9.275, 9.279). Antikvarkars teckenbyte nivå 2. Omvänt kvarkantal 9.329 får två fristående kort på C/3 med exakt heltalsrättning; samma svar får inte godtas med decimalavvikelse. 9.326/9.328 visar att 1/r² förkortas bort och har delade beräkningsrader för mobil. Tester: tools/fysik1-partiklar-medicin.test.js och konsumentens tools/partiklar-medicin-fy1-2026-10-10.browser.py.

## FP19 – beta-/elektroninfångningsenergi och alla efterfrågade svar (2026-10-10)

Alla 23 uppgifter i sönderfall granskade manuellt; se [SONDERFALL_FYSIK1_2026-10-10.md](SONDERFALL_FYSIK1_2026-10-10.md) och motsvarande JSON. Kapitelstatus 358 av 450; hela banken och andra varvet pågår.

Med neutrala atommassor: beta-minus och elektroninfångning använder masskillnaden direkt, beta-plus drar bort två elektronmassor. Positronens massa och skillnaden i de neutrala atomernas elektronantal måste båda förklaras (9.26, 9.45, 9.72, KG-FY1-BP-04). Den sistnämnda frågan krävde förklaringen men facit hade tidigare bara beräkningen. 9.72b söker både beta-plus och elektroninfångning och får två namngivna svarsfält i den ordningen. Fri lärarmotivering får inte bli numeriskt självrättande. 9.8c använder sitt eget givna 2,62 MeV; föräldern använder full energi från massdefekten. Den givna massdefekten kopplas inte längre till ett ogrundat specifikt aluminium-26-sönderfall.

En ändring av atomnummer är nivå 1 (9.248, 9.314, 9.315, 9.317, 9.318, 9.319). Dotterkärnans neutronantal kräver också A−Z och är nivå 2 (9.316). Reaktionsformler och fria förklaringar kan behållas som läraruppgifter utan spelkort (9.74, 9.77, KG-FY1-BM-02/03/04, KG-FY1-BP-02/03). Ledtråden ska gälla aktuell betatyp, inte alfa, friktion eller ett allmänt stegupplägg.

Tester: tools/fysik1-sonderfall.test.js och konsumentens tools/sonderfall-fy1-2026-10-10.browser.py. Ett felaktigt escape i beta-kommandot fångades av både kontrollteckenregression och faktisk KaTeX-visning, och rättades före leverans.

## FP20 – fission: enheter, massprecision och självständiga energikedjor (2026-10-10)

Alla 26 uppgifter manuellt granskade: [FISSION_FYSIK1_2026-10-10.md](FISSION_FYSIK1_2026-10-10.md) och JSON med alla ID, ändrade fält och kommentarer. Kapitelstatus 384 av 450; hela banken och andra varvet pågår.

9.16b visade km fast rättningen väntade mil. 9.412 söker massflöde och rättas i kg/s. Skilj massan som klyvs från massan som omvandlas till energi (9.104, 9.199, 9.200, 9.407, 9.409). Behåll atommassornas decimaler fram till massdefekten; allmän procenttolerans får inte dölja det sökta resultatet (9.401–9.403). 9.402 får märkta fält för både neutronantal och energi; antalet är exakt. 9.403 visar 232,79 u och tolerans 0,005 u. Hela kollisioner/markytor avrundas uppåt och rättas exakt (9.404, 9.406b).

Fristående kort räknar med sina egna givna mellanvärden (9.9, 9.16, 9.42, 9.407, 9.408, 9.410, 9.411), inte förälderns osynliga fullprecision. Varje kort har bara nödvändiga data. El och värmeeffekt skiljs åt. Formelrader delas för mobil utan att nödvändiga beräkningar hoppas över. SVG 9.70:s axel anger bindningsenergi per nukleon, inte total energi. Tester: tools/fysik1-fission.test.js samt konsumentens tools/fission-fy1-2026-10-10.browser.py.

## FP21 – fusion: bränsleblandning, medelenergi och kortdata (2026-10-10)

Alla 19 uppgifter manuellt granskade: [FUSION_FYSIK1_2026-10-10.md](FUSION_FYSIK1_2026-10-10.md) och motsvarande JSON. Kapitelstatus 403 av 450.

Påstå inte att all fusion kräver över hundra miljoner kelvin: solens fusion sker vid lägre temperatur. 9.288 gäller hög temperatur i en D–T-reaktor och den ökade chansen att kärnorna kommer nära. 9.295 skiljer tillgången på deuterium i vatten från tritium som behöver framställas; ingen generell avfallsgaranti. 9.415 avser fria protoner, inte neutrala atomer i solens inre. Farten som motsvarar genomsnittlig rörelseenergi är inte medelfarten.

9.71 anger lika antal D och T och fullständig reaktion; ett kilo bränsle utan blandning är otydligt. Två märkta fält rättar massminskning och energi. Figurens nukleoner bevaras: två protoner och tre neutroner. Frigjord energi får inte jämställas med el utan verkningsgrad (9.416–9.418); massflöde anges i kg/s. Kort räknar med egna givna mellanvärden (9.46, 9.71, 9.415–9.420). Råa LaTeX-komman får inte ligga i vanlig text; procenttecken måste escape:as i matte.

Lösningar visar massor före/efter, massminskning, energi per reaktion, antal och förbrukad massa där sambanden behövs (9.53, 9.71, 9.414, 9.416–9.419). Undvik tidig massavrundning. 9.290 kräver sex decimaler och har toleransen 0,0000005 u. Tester: tools/fysik1-fusion.test.js och konsumentens tools/fusion-fy1-2026-10-10.browser.py.

## FP22 – kärnreaktioner: rekyl, precisa massor och alla sökta svar (2026-10-10)

Alla 47 uppgifter manuellt granskade: [KARNREAKTIONER_FYSIK1_2026-10-10.md](KARNREAKTIONER_FYSIK1_2026-10-10.md) och JSON med alla ID, bedömningar och kommentarer. Kapitel 9:s första manuella pass är klart: 450 av 450. Hela banken och andra varvet är inte slutmarkerade.

Atommassetolerans får inte dölja massdefekten: 9.10b rättas till sex decimaler med 0,0000005 u; 9.116/117 till fem decimaler med 0,000005 u. Liknande redan kontrollerat i 9.290 och 9.403. Neutron-/sönderfallsantal är exakta heltal (9.195, 9.196, 9.114, 9.73, KG-FY1-ALFA-04, 9.320–9.322). 9.100/101 får fulla mål 0,072 respektive 0,1035 TJ och given c.

Alfapartikelns energi är inte hela reaktionsenergin. Dotterkärnan får rekylenergi. 9.119:s uppmätta alfaenergier 4,785/4,602 MeV ger cirka 4,87 MeV totalenergi och 0,186 MeV gamma i den givna massmodellen. Gammaformeln ges där den behövs. 9.49/111 härleder lika stora motriktade rörelsemängder och Eₖ = p²/(2m), fördelar energin och räknar båda farterna i kg/J. Två efterfrågade svar får två märkta fält, fri lärarhärledning förblir manuell. Kontrollerade energikedjor: 9.10, 9.49, 9.69, 9.76, 9.109–9.111, 9.115, 9.118/119.

Eget avrundat mellanvärde styr kortets mål (9.10, 9.49, 9.69, 9.73, 9.110, 9.111, 9.119). Reaktionsformeluppgifter ska inte innehålla ovidkommande energiberäkning (9.105–9.108, 9.112/113). 9.108:s orealistiska B-8 till Li-4 genom direkt alfa ersatt av Po-216 till Pb-212. 9.78 anger sönderfallstyper och nödvändiga grundämnen. 9.51:s figur visar exakta ΔN/ΔZ, tabellen använder HTML för mobil läsbarhet. 9.119:s figur skiljer alfaenergi och energinivåer och är uttryckligen schematisk. Tester: tools/fysik1-karnreaktioner.test.js och konsumentens tools/karnreaktioner-fy1-2026-10-10.browser.py.

## FP23 – enheter: avrundningsintervall och bara kortets egna data (2026-10-10)

Alla 59 uppgifter i enheter är manuellt genomlästa igen. Se [ENHETER_FYSIK1_2026-10-10.md](ENHETER_FYSIK1_2026-10-10.md) och JSON med samtliga ID, bedömningar och kommentarer.

Exakt matchning av ett avrundat facittal avvisar korrekt extra precision. Använd halva avrundningssteget som tolerans när frågan anger en viss precision (2.11, 2.12, 2.29, 2.35, 2.59, 2.68, 2.214, 2.219, 2.221, 2.222). Nästa felaktiga avrundade svar ska avvisas; använd inte ett generellt procentintervall för dessa precisa frågor. Exakta prefixomvandlingar behåller sin rättning.

2.12b anger egna 19,8 bildpunkter/mm och rättar 50,5 µm; lärarens kedja rättar 50,6 µm från de fullständiga skärmdata. 2.11, 2.29, 2.35 och 2.36 visar bara relevanta givna data per kort. 2.66 ska inte kalla volt/ohm SI-grundenheter. 2.226/227 ger märkta fält för samtliga exponenter/faktor och förklarar jämförelsen med meter/sekundexponenter. Fri lärarjämförelse av bilarnas tillförda energi bevaras i 2.36; ovidkommande klimat/kostnadsförbehåll behövs inte.

Långa likhetskedjor delas för mobil med alla mellanled kvar (2.205, 2.210, 2.29, 2.218, 2.63, 2.219, 2.67, 2.72, 2.75, 2.76). Modellpelaren i 2.63 har begripligare språk men behåller massa ∝ längd³, maxkraft ∝ area och kvoten maxkraft/tyngd. Tester: tools/fysik1-enheter-avrundning.test.js och konsumentens tools/enheter-fy1-2026-10-10.browser.py. Helbankens tekniska kontroll finns nu i konsumentens tools/fysik1-hela-banken.browser.py; den ersätter inte manuell fysikgranskning.

## FP24 – funktionsvänsterled, relativa ordsvar och LaTeX i rätt-svar-raden (2026-10-10)

Nio rapporter och fem analoger per rapport är granskade: [FELRAPPORTER_2026-10-10_1542.md](FELRAPPORTER_2026-10-10_1542.md) och motsvarande JSON listar samtliga 54 ID, 12 åtgärdade och 42 utan fel samt kommentarsförslag. Detta avslutar inte hela bankens manuella andra varv.

Pröva faktiskt elevens naturliga svar i `checkAnswer`, inte bara bankens eget facit genom parsern. #5.564 b godtar redan 11 200 W/11,2 kW och #6.241 godtar 48,0 kg; toleransen ska inte vidgas utan belägg. #6.65 a hade rätt facit men frågan förtydligar nu att lufttrycket ingår. Granskade tryckanalogier omfattar #6.66–70 och #6.240/#6.242–245.

#2.378 använder fullprecisionsmålet lg(20/3)/lg(1,4), numeriskt format och tolerans 0,005. `5,64`, `x=5,64`, `x≈5,64` och logaritmuttrycket godtas, 5,65 avvisas. LaTeX `\approx` och `{,}` normaliseras även i facit. #2.137 b och #2.141 c får uttrycksformat så funktionsvänsterled godtas; a:s faktorisering jämför högerleden innan produktformen kontrolleras. Självständigt b-kort i #2.137 får faktorformen direkt och visar multiplikation/samling i facit. Analoger: #2.139/#2.141/#2.143–145 och #2.375/#2.377/#2.379/#2.381/#2.382.

#2.731:s matematik och rotparser var korrekta. Den oordnade svarsvägen visade däremot rå LaTeX efter ett felaktigt försök. Även denna väg måste använda `facitText`/`visatSvar` och `renderMath`; oordnade rötter får inte passera som dubblerade svar. Fem kontrollerade analoger: #2.32/#2.132/#2.193/#2.198/#2.242. Lägg inte nya specialskrivkrav i uppgiftstexten för att dölja ett presentationsfel.

`multipel` är ett uttryckligt format för storleksförhållanden (#6.553/#6.534/#6.552), där exempelvis "dubbelt" och "dubbelt så stort" betyder 2. Det ska inte aktiveras för antal, kraft, tryck eller andra mått med enheter. Ordigenkänningen är förankrad till hela svaret och avvisar negationer/motsägelser. Även #6.42/#6.94/#6.95 kontrollerade utan ändrat matematiskt svar.

Delmängdsfrågor på ingångsnivå ska tydliggöra att tomma och hela mängden ingår. #1.565–567 (matf1) får konkreta mängder, ledtråd om med/inte med och konsekvent nivå 2. Ändra inte till propera eller icke-tomma delmängder av misstag. Analoger #1.169/#1.614/#1.784 är räknade med sina villkor.

Regressioner: master `tools/felrapporter-2026-10-10.test.js`; konsument `tools/multipel.test.js` och `tools/felrapporter-2026-10-10.browser.py`. De faktiska fälten, ordningsoberoende rötter och LaTeX-korrigeringen kontrolleras utan XP/databasskrivningar. Ingen elevkontakt eller Supabase-statusändring ingår.

### Uppföljning: fy1 #5.385 (2026-10-10 16:56)

[Granskningslista och kommentarsförslag](FELRAPPORT_5_385_2026-10-10.md), med motsvarande JSON: #5.385 samt fem analoger #5.381/#5.382/#5.383/#5.384/#5.393 är granskade utan fel. Bollen vänder, så Δv är 50 − (−40) = 90 m/s och medelkraftens storlek 180 N. Behåll omvandlingarna 60 g → 0,060 kg och 30 ms → 0,030 s. Blanda inte ihop kraftens storlek med en tecknad komponent eller beräkna 50 − 40 vid riktningsbyte. Självrättningen godtar 180, 180 N, 180,0 N, 0,180 kN och 1.80e2 N; fel storlek/tecken avvisas. Inga innehålls- eller rättningsändringar behövs. Rörelsemängdstester 3/3 och faktiska svarsfält 26/26, 18 mobil-/datorvisningar utan KaTeX-fel; reproducerbar kontroll i konsumentens `tools/felrapport-5-385.browser.py`. Ingen elevinmatning finns i rapporten, så orsaken till den tidigare rapporteringen är okänd.

## FP25 – enhetssuffix får inte sluka prefix före numerisk rättning (2026-10-10)

[Felrapport #6.438 och fem analoger](FELRAPPORT_6_438_2026-10-10.md), med JSON som innehåller verifierade inmatningar. Facit ρgh = 1,20 · 9,82 · 35,0 = 412,44 Pa → 412 Pa var korrekt. Rättaren godkände felaktigt 412 kPa: målenheten Pa togs bort, sedan slängdes kvarvarande k bort i en genväg för tal utan enhet. Därmed blev ett tusen gånger för stort svar till det korrekta talet 412.

För format `numeriskt` med numeriskt facit och målenhet ska ett svar med känd utskriven enhet få en auktoritativ skal-/dimensionsjämförelse före borttagning av enhet. Korrekt omräkning till ett annat prefix måste fortfarande fungera. Undvik att denna väg kringgår representationkrav i exempelvis heltals- eller decimalformat, eller bestämmer numeriska värden av algebraiska facit genom att läsa första talet. Nakna talsvar och formatens övriga regler behålls.

Granskade/åtgärdade genom samma rättarfix: #6.438/#6.436/#6.437/#6.444/#6.445/#6.464. Alla sex har korrekta fysikfacit; inga bankobjekt ändras. Fem analoger lösta med egna givna data. #6.445 b använder kortets 17,2 kPa, inte förälderns fullprecisionsvärde. Tidigare rättare återskapar 15 prefixfel i dessa kort. Efter rättning: 68 verkliga fältkontroller och 30 mobil-/datorvisningar utan fel. Konsumenttester: `tools/numeriska-enhetsprefix.test.js` (Pa/N/J/W/C/m och fel dimension) och `tools/felrapport-6-438.browser.py`. Mastertester `tools/fysik1-vatsketryck.test.js` passerar. Elevens exakta inmatning är okänd; påstå inte att detta säkert orsakade rapporten.


## FP26 – fakultetssvar, formelbladets musdragning och tabellkonstanters precision (2026-10-11)

[Samtliga 14 granskade ID, åtgärder och kommentarer](FELRAPPORTER_2026-10-11_1009.md) och motsvarande JSON. Matf1 #1.510 ska godta 6! = 720: den rena talvägen måste tillåta ! och sedan använda den strikta numeriska parserns fakultet. Kvoter som 8!/5! och 9!/(2!*7!) ska jämföras numeriskt. Acceptera inte fel värde, variabler, ofullständig syntax, negativa/icke-heltalsfakulteter eller omtolka !! som upprepad vanlig fakultet. Fem analoger #1.509/#1.511–514 samt #1.528 är självständigt räknade. Uppgiftstexter och nivåer ändras inte för att dölja parserfelet. Skydd: konsumentens tools/exakta-talsvar.test.js och tools/felrapporter-2026-10-11.browser.py.

#1.528 rapporterar en gränssnittsfunktion, inte fel i facit 36. Alla fem riktiga PDF-formelblad har testats med musdragning i två riktningar, avslut, hjulrullning och zoom. Vänster musknapp får panorera vid zoom över 100 %. Rätta inte bankinnehåll på grund av ett allmänt gränssnittsönskemål.

FY1 #4.346: givet G = 6,674·10⁻¹¹ gav korrekt facit 118,6489 nN men för snävt tvådecimalskrav; G = 6,67·10⁻¹¹ gav 118,5778 nN. Kräv nu tre värdesiffror (119 nN) och lagra fullständigt numeriskt mål med halva avrundningsstegets tolerans. #4.9/#4.364/#4.367/#4.372 får rimligare precision med både tabellvärdena verifierade. #4.363/#4.375 avvisade inte dessa svar före ändring; den förstnämnda har ändå harmoniserad precision och fullständigt numeriskt mål. Blanda inte konstantskillnad med felaktiga kraftenheter, tecken eller fysikmodeller. #4.367:s typtext måste avse planetradie. #4.9:s egna delar ska bevara alla planetdata och fullständiga uträkningar; #4.372 visar insättning i densitetsformeln. Skydd: master tools/gravitationskonstant-precision.test.js och befintliga tools/fysik1-kapitel4.test.js samt konsumentens riktade webbläsartest.

## FP27 – statistikfigurer, lodräta tabeller och namngivna delkort (2026-10-11)

[Alla 40 granskade kontrollfall, åtgärder och kommentarsförslag](FELRAPPORTER_2026-10-11_1618.md) samt motsvarande JSON. Sju rapporter, minst fem analogier per bekräftat mönster. Detta är en riktad omgång; helbankens granskning slutmarkeras inte.

Normalfördelningens frågetecken får inte ha samma koordinater som μ+σ eller μ+2σ (#4.50/#4.196/#4.214). Kontrollera verklig textstorlek i mobilen. Breda datatabeller vänds med samtliga datapars koppling bevarad (#4.300 och nio analogier). Parvisa Alva/Bea-tider behåller loppordningen. Underliggande matematik ändras inte för att lösa ett layoutfel.

FP-02/FP-08 gäller även matematikkort: #4.95 c behöver sina egna 10 %-områden, #4.26 b sin egen andel, #4.72 b/#4.87 c intervallets beskrivning. Fristående namngivna storheter kräver delens egna `svarsstruktur:"ordnad"` och `svarEtiketter`; förälderns ordning räcker inte när `expandGameTask` skapar en mängd som standard. #2.711 och nio analogier rättade. Ändra inte denna standard generellt: rötter ska fortsatt vara oordnade. #2.407/#2.436 får lokala facit utan läckor.

#4.299:s bortstrukna sämsta tid ger σ = 0,554977… → 0,55 s. #4.302:s ”alltid minskar” gäller inte redan noll spridning. #4.300:s r = −0,985079881… rättas från full precision med 0,005; #4.95:s percentilgränser får 0,05 för en decimal. Fysik #5.99 a är rätt kurs och #6.300 har korrekt 7 856 Pa med angivet g/heltalskrav. Vid rapport utan elevinmatning ska okänd tidigare orsak redovisas; vidga inte toleransen utan belägg.

Skydd: master `tools/felrapporter-2026-10-11-1618.test.js`, konsument `tools/delkort.test.js` och `tools/felrapporter-2026-10-11-1618.browser.py`. Browserkontrollen måste verkligen ladda KaTeX innan rå LaTeX/överbredd bedöms.

## FP28 – precisionsvisning för heltal, modelldefinitioner och explicit Sx/σx (2026-10-11)

[Alla 20 granskade ID, 18 åtgärdade/förtydligade och 2 utan fel samt kommentarsförslag](FELRAPPORTER_2026-10-11_1749.md) och motsvarande JSON. Fyra rapporter, sex analoger för precisionsvisning och fem vardera för modelldefinitioner och standardavvikelse. 11 bankobjekt ändras; sju ytterligare fysikuppgifter får förbättrad kortfacitvisning genom samma kodfix. Detta är en riktad omgång.

Kortfacit måste tillämpa precision innan det returnerar heltal. Betydelsefulla nollor får inte försvinna genom Number(...). 30 N med tre värdesiffror visas som 30,0 N; 17 676 J visas som 1,77·10⁴ J. Kontrollera exponentbyte efter avrundning, exempelvis 999,9 → 1,00·10³. Självrättningen behåller fullprecisionsmål och accepterar både rätt avrundning och extra precision. #5.575 a:s fysik och #5.497 b:s fulla lösning var redan korrekta. Ingen elevinmatning fanns i rapporterna; beskriv det demonstrerade visningsfelet utan att påstå att det säkert orsakade elevens tidigare rapport.

Ett funktionstecken förklarar inte storheten: definiera x/t, T/P/D och enheter i frågan (#5.162/#5.92/#5.90/#5.121). #5.79/#5.91 hade redan definitioner. Behåll matematiknivån och låt svarsenheten följa den definierade storheten. Nödvändiga insättningar och mellanled ska finnas kvar när formelrader delas för mobil.

Att datamaterialet kommer från mätningar avgör inte ensamt om frågan söker Sx eller σx. σx beskriver spridningen i alla angivna värden; Sx används här för uppskattning från ett stickprov. Ange målet uttryckligen. #5.94:s temperaturstickprov använder n−1 och ger 0,32 °C. #5.71:s tidigare s-beteckningar stämde inte med division med n; nu ges konsekvent Sx, 0,71/1,41 °C. #5.66/#5.110/#4.299 beskriver uttryckligen σx i de visade värdena, utan förändrade rättningsmål. #5.66:s tabell vänds med dataparen bevarade.

**Precisering av FP27/#4.306:** golfstickprovet får nu Sx som uttrycklig huvudmetod: 3,15 slag och intervallet 275,44–281,73. Andelen är fortfarande 75 %. Den tidigare beskrivande σx-metoden var inte felräknad; uppgiftens statistiska mål preciseras nu. Återställ inte metoden utan att samtidigt ändra fråga, facit och regressionstest.

Skydd: master `tools/felrapporter-2026-10-11-1749.test.js`, konsument `tools/prov-talformat.test.js` och `tools/felrapporter-2026-10-11-1749.browser.py`. Browserkontrollen laddar riktig KaTeX och testar verkliga svarsfält, kortfacit, prefixenheter och mobilformler. Ingen Supabase-status eller elevkommentar ändras genom push.

## FP29 – genomgång av stickprov, urval och spridningsmått (2026-10-11)

[Alla 177 granskade uppgifter, 41 åtgärdade/förtydligade och 136 utan ändring, med kommentarsförslag](STICKPROV_STANDARDAVVIKELSE_2026-10-11.md) och motsvarande JSON. Samtliga sju banker söktes; alla 54 ursprungliga uttryckliga stickprovsträffar finns i listan. Hela ma1-områdena urvalsmetoder/signifikans och hela ma2-standardavvikelse ingår, med relaterade frågor. Detta slutmarkerar inte andra bankdelar.

**Precisering av FP28/#4.299:** tvådecimalsfrågan om σx hade toleranser som även godkände de andra Sx-värdena. Den nya självständiga beräkningen och verkliga fältkontrollen visar felet. Fullprecisionsmål och 0,005 används nu; 0,23/0,65 godkänns, 0,25/0,71 avvisas. #4.299 d:s σ = 0,55 s bevaras. Ange uttryckligen σx vid beskrivning av hela den givna värdelistan och Sx när stickprovet ska uppskatta populationens spridning. Mätvärden i sig kräver inte Sx. Givna normalfördelningsparametrar ska inte räknas om med n−1. Analoger #4.05/#4.10/#4.28/#4.46/#4.97/#4.157/#4.306/#5.66/#5.71/#5.94/#5.110.

Exakta procentandelar av personer måste ge hela personer. Ma1 #5.571:s tidigare 60 % av 32 och 45 % av 28 var omöjliga exakta antal. Nu används 62,5 % av 32, 50 % av 28 och 30 % av 20: 20 + 14 + 6 = 40 av 80, alltså 50,0 %. Förklara viktningen med personantal; ett ovägt procentmedelvärde 47,5 % är fel. Kontrollanalogier #5.11/#5.60/#5.99/#5.105/#6.93. Uppgiften kalibreras från A/nivå 4 till C/nivå 3.

Nämn målgruppen när urvalets representativitet bedöms (#5.182/#5.221/#5.526/#5.535). Att bjuda in alla garanterar inte att alla svarar; #5.102 a anger faktisk total svarstäckning. Bortfall är uteblivna svar, medan bortfallsfel kräver att bortfallet snedvrider resultatet. Självurval är en separat urvalsmekanism (#5.174/#5.180). Signifikans ger ingen sannolikhet för att en hypotes är sann och betyder inte stor eller praktiskt viktig skillnad (#5.91/#5.545). Stratifiering med ospecificerat antal per grupp lovar inte samma inklusionssannolikhet (#5.566). Minst fem analoger per mönster finns i granskningsloggen.

Förälderns ordning räcker inte efter delning: skrivarnas egna #4.241-kort får namngivna ordnade fält. Facit visar varför kvadratsummorna är 8 och 16, och del a slipper en formel som bara behövs i b. Ledtrådar ska inte avslöja andra delars svar (#5.97). Konkreta begreppsfrågor behöver egna förklaringar (#5.175/#5.179/#5.181/#5.183). Breda formler delas med mellanleden kvar (#4.283/#4.284). #4.302:s nollspridningsundantag och #4.306:s Sx-metod bevaras.

Skydd: master `tools/stickprov-standardavvikelse.test.js` med oberoende beräkningsmodeller och konsument `tools/stickprov-standardavvikelse.browser.py` med 50 oberoende svarskontroller, 149 facitbaserade parser-/fältkontrakt och 388 mobil-/datorvisningar. Ett facitbaserat kontrakt bevisar inte att facit är matematiskt rätt. Tidigare 16:18/17:49-regressioner körs också; inga Supabase-statusar eller elevkommentarer ändras.

## FP30 – mellanprecision och rätt avrundningsgranne vid exakt halvsteg (2026-10-11)

[Rapporterna 19:02: alla 43 granskade uppgifter/delkort, 33 åtgärdade och 10 utan fel, med kommentarer](FELRAPPORTER_2026-10-11_1902.md) och motsvarande JSON. Granskningen omfattar fyra rapporter, minst fem analoger per mönster och samtliga 16 identifierade exakta halvsteg med tre värdesiffror i kapitel 5–6. Andra delar av delvis granskade uppgifter slutmarkeras inte.

Fy1 #5.224: gamla 3,47 m var korrekt med det angivna 1,45 N. Elevens 3,48 m följer den oavrundade bromskraften från a. Föräldern använder nu samma F utan mellanavrundning; eget b-kort ger 1,4457 N och får eget fullprecisionsmål. Båda ger 3,48 m med två decimaler. Toleransen 0,005 vidgas inte. Detta preciserar energigranskningen 2026-10-09. Återställ inte andra kort till osynliga föräldravärden: #5.485/#5.508/#5.514/#5.537/#5.543 har sina uttryckliga givna scenarier, som räknas självständigt.

**Undantag till fullprecisionscentrum vid verifierat exakt halvsteg:** 4805 ± 5 N godkände både rätt avrundning 4810 och fel 4800. Rättningen centreras nu på den rätt avrundade grannen 4810, med samma tolerans 5. Fullvärdet 4805 godtas fortfarande och finns kvar i lösningen. Detta tillämpas endast på de 16 självständigt verifierade fallen i loggen; ingen generell procenttolerans införs. Båda grannavrundningarna och fullvärdet ska testas i verkliga fält. Negativa halvsteg avrundas bort från noll: −2,835 → −2,84. Binära talfel nära exakt decimalhalva får inte göra att kortfacit visar fel granne (#5.270/#5.381).

Halvsteg: #5.72 a/#5.270/#5.160 d/#5.370 a/#5.375/#5.381 a/#5.209 c/#5.578 a/#5.505 c/#5.509 b/#5.514 d/#6.457 b/#5.529 b/#5.533 a/#5.418 b/#5.440 c. De redan korrekta fysiklösningarna behåller sina fulla mellanvärden. Tidigare regressioner kontrollerar både oberoende fullvärde och uttryckligt avrundat rättningscentrum för berörda fält; alla andra exakta mål skyddas som tidigare.

Ma1 #0.992 anger nu en decimal och tom startpool: 3,125 h → 3,1 h, fullprecision godtas, 3,0/3,2 avvisas. #0.991 anger två decimaler. Grundläggande proportionalitetsrutiner #0.987–993 är E/nivå 2; #0.994:s två symboliska proportioner är C/nivå 3, inte A/5. Fy1 #6.105 behöver bara tryckökningen från vattenytan; fem djupanalogier är kontrollerade. #6.261:s subtraktion och formelinsättning är E/2. #5.55 a var redan korrekt och tydligt efter den tidigare granskningen: 25 g = 0,025 kg. Ingen elevinmatning finns i rapporten, så dess tidigare orsak är okänd.

Åtta breda mobilformler delas med alla nödvändiga mellanled kvar (#5.543 b/#6.264/#5.52 c/#5.474 c/#5.492 b/#5.494/#5.160 d och ma1 #0.987). Skydd: master `tools/felrapporter-2026-10-11-1902.test.js`, berörda äldre fysiktester och konsument `tools/felrapporter-2026-10-11-1902.browser.py`: 118 svarskontroller, 16 kortfacitvisningar och 118 mobil-/datorvisningar. Ingen Supabase-status eller elevkommentar ändras.

## FP31 – alternativa kelvinsvar ska följa rätt del även i heluppgiften (2026-10-11)

[Rapport 19:39: alla granskade ID, åtgärder och kommentarsförslag](FELRAPPORT_2026-10-11_1939.md) och motsvarande JSON. #6.21 a är korrekt: både 273 och 273,15 ger 170,5 bar och godkänns. Elevens exakta svar saknas, så den rapporterade underkänningen i a har inte återskapats.

När hela uppgiften rättades kunde b:s lokala svarindex läsa a:s `rättSvar273`. Det underkände giltiga alternativa svar i #6.21 b (13,7 %), #6.22 b (92,2 °C), #6.201 b (oavrundat 131,285714… °C) och #6.213 b (7,40 %). Fristående kort fungerade redan. `svarsPlan` måste bära alternativ per del och per svar; `checkAnswer` ska använda delens metadata. Ändra inte facit eller vidga toleransen för att dölja ett indexfel.

Följdgranskade heluppgifter #6.4/#6.54/#6.513 godkände redan kontrollfallen genom sin ordinarie tolerans. Enkla analoger #6.19/#6.20/#6.50/#6.84/#6.214/#6.221 är också kontrollerade med båda omvandlingarna. Uppgiftstexten får fortsatt inte föreskriva 273 eller 273,15; facit kan räkna med 273,15. En faktiskt given kelvintemperatur ska behållas.

Skydd: konsumentens `tools/delkort.test.js` och `tools/felrapport-2026-10-11-1939.browser.py` testar riktiga svarsfält, heluppgifter, oavrundade/avrundade värden, enheter och nästlade metadata. Mastertester och tidigare temperatur-/gaslagskontroller behålls. Inga bankobjekt ändras i denna runda.

## FP32 – x/X i numerisk grundpotensform och hela enhetsprefixet (2026-10-11)

[Rapport 21:46: alla sex granskade ID, åtgärder och kommentarsförslag](FELRAPPORT_2026-10-11_2146.md) samt motsvarande JSON. Fy1 #6.445 a har korrekt facit: 17 175,18 Pa → 17 200 Pa. Vanlig avrundning godkändes redan, men `1,72x10^4` underkändes. Elevens exakta inmatning saknas; påstå inte att den bekräftade parserbristen säkert orsakade just rapporten.

Bokstaven x/X får beteckna gånger endast mellan en numerisk koefficient och en tiopotens. Normalisera före både strikt talrättning och tal-/enhetsdelning: annars kan prefix försvinna när målenheten tas bort. Tal-/enhetsfunktionerna ska läsa hela exponenten även med +. Ändra inte generell symbolisk multiplikation, toleranser eller svarsenheter. Fel dimension, tusen gånger fel svar och ofullständig syntax ska fortfarande avvisas. Originalkedjan godkände redan *-skrivna positiva exponenter genom en annan rättningsväg; dess lägre parserbrist är inte samma sak som att alla sådana svar underkändes.

Fem analoger #6.436/#6.437/#6.438/#6.444/#6.464 är självständigt räknade. Alla sex fysikfacit är korrekta. Åtta jämförelsekorts breda formelrader delas med alla mellanled bevarade, även i huvudfacit. #6.445 b behåller sina egna 17,2 kPa och 0,94 cm²: 1,6168 N → 1,6 N. Det är fortfarande nivå 2, a nivå 1.

Skydd: konsumentens `tools/numeriska-enhetsprefix.test.js` och `tools/felrapport-6-445.browser.py` (202 fältkontroller, 30 mobil-/datorvisningar och kortfacit), samt master `tools/fysik1-vatsketryck.test.js`. Gamla tester och rättningsmål behålls. Ingen rapportstatus eller elevkommentar sparas genom en Git-push.

## FP33 – Ma1-enheter, räntekort, avgiftsordning och hela kronor (2026-10-12)

[Alla 42 granskade uppgifter, 34 åtgärdade/förtydligade, 8 utan ändring och kommentarer](FELRAPPORTER_2026-10-12_0958.md) samt motsvarande JSON. Åtta rapporter: sju åtgärdade; fy1 #6.470 c har korrekt facit och rättning, 687,4 N → 690 N. Elevens exakta inmatning saknas och den tidigare underkänningen kan inte återskapas. Riktad kontroll, inte en slutmarkering av hela banken. #3.86 avser endast avgiftsmodell/saldoformler, inte olikhetsparsern.

Saknad `svarEnhet` kan få den generella rättningen att godkänna samma tal med helt fel dimension (#7.01/#3.39 och analoger). Lägg rätt enhet och strikt numeriskt format på bankobjektet; ändra inte den generella rättaren för alla matematiska uttryck. Tal utan enhet och rätt utskriven enhet ska godtas. #7.03:s uttryckliga enhetsomvandlingar använder `decimalform` och målenheten; en likvärdig storhet i ursprungsenheten besvarar inte den begärda omvandlingen. Procentfrågor får %-metadata och uttrycklig procentsats/precision (#3.08/#3.126 och fem analoger). Befintlig regel för andel utan %-tecken bevaras, medan exempelvis 0,03 % inte är 3 %.

Fristående #3.40 c måste ange startbeloppet 12 000 kr. #3.28 c måste ange att 1 875 kr är priset med moms. Andra kort får sina egna jämförelsebelopp och precisionskrav (#3.25/#3.26/#3.38/#3.88). Behåll huvuduppgiftens sammanhang och undvik facitläckor mellan egna kort. Avgiftens tidpunkt påverkar modellen: #3.258/#3.256 drar årsavgiften efter räntan; #3.84 gjorde redan det. #3.86:s omedelbara startavgift ligger före alla ränteår och får inte flyttas till slutet.

#3.223 anger nu hela kronor: 7 772 kr och fullvärdet 7 772,43 kr godkänns. Analoger #3.203/#3.217/#3.518–520 använder fullprecisionsmål med 0,5 kr; angränsande felavrundade heltal avvisas. Två decimaler ger 0,005 och en decimal 0,05. Detta ändrar inte FP30:s särskilda beslut vid exakt halvsteg. #3.88:s gamla 1 kr-tolerans var för bred för två decimaler. Nivå kalibreras på kortet: direkta faktor/summakort nivå 1, #3.127:s rutiner E/2, sammansatta räntor #3.80/#3.82 nivå 3. Ändra inte nivå enbart på grund av ett enhetsfel.

Skydd: master `tools/felrapporter-2026-10-12-0958.test.js`, tidigare Arkimedes-/Ma1-provtester och konsument `tools/felrapporter-2026-10-12-0958.browser.py`: 399 verkliga svarskontroller, 12 heluppgifter och 124 mobil-/datorvisningar. #3.07/#3.88/#6.473 får radbrutna formler med alla mellanled kvar. Fysik #6.470 c:s rättningsmål, två värdesiffror och nivå 1 bevaras. Inga rapportstatusar eller elevkommentarer skrivs genom push.

## ST01 – separata geometriska områdeskort i ma2c (2026-10-12)

[Beslut, genomförande och tester](MA2C_GEOMETRI_OMRADEN_2026-10-12.md) samt JSON-lista över 118 berörda huvuduppgifts-ID:n. Ma2c ska ha separata kort för ”Randvinklar och medelpunktsvinklar” och ”Kordasatsen och bisektrissatsen”. Ma2b behåller ”Cirkelgeometri”. `GRUPPMA2` kan begränsa en grupp med `kurs:[...]`; `getCards()` måste välja en grupp för aktuellt spår och behålla vanlig gruppering när kurslistan saknas.

Behåll OMR-nycklarna `randvinkel_medelpunkt` och `kordasatsen_biskarningssatsen` trots den senare nyckelns gamla stavning. Alla bankobjekt och sparade resultat använder fortfarande samma nycklar. Ingen resultatmigrering behövs för en ändring av visningsgrupper. Befintliga genomgångar kopplas genom OMR. Detta beslut gäller indelningen, inte uppgifternas facit eller nivåer. Skydd i konsumenten: `tools/ma2c-geometri-omraden.test.js` och `tools/ma2c-geometri-omraden.browser.py`.

## UI01 – mottagna dokument ska visas i Mina prov (2026-10-12)

[Orsak, rättning och verifiering](DELADE_DOKUMENT_2026-10-12.md). Uppgiftslabbets `ul_mina`-lista får inte filtreras till `roll==='agare'` i Mina-vyn: det gömmer dokument som mottagaren redan har accepterat. Visa den befintliga RPC-listan och behåll ägarkontroller för rollberoende åtgärder. Personliga delningar och skolans gemensamma bank har separata listor. Efter lyckad acceptans ska Mina-vyn öppnas och uppdateras; avböjning stannar i förfrågningsvyn och fel återaktiverar knappen. Inga databasbehörigheter eller medlemskap ändras av denna rättning. Skydd: `tools/delade-dokument.test.js`, `tools/delade-dokument.browser.py` och befintliga `tools/sparskydd.test.js` i master.

## UI02 – kursfilter och sortering av prov/övningsblad (2026-10-12)

[Genomförande och verifiering](DOKUMENT_FILTER_SORTERING_2026-10-12.md). Mina-vyn och Gemensamma banken ska erbjuda kurs/spår-filter och sortering på datum, kurs eller namn. Sökning kombinerar flera ord över namn, kurs, områden och kollega. Bygg kursval från aktuell ofiltrerad lista, behåll UI01:s mottagna dokument och ändra aldrig källistan vid sortering. Uppdatering behåller val; ny öppning och lyckad acceptans återställer filter så delade dokument syns. Skydd: `tools/delade-dokument.test.js`, `tools/delade-dokument.browser.py` och `tools/sparskydd.test.js`.

## FYM01 – momentanhastighet, momentanacceleration och tangenter (2026-10-12)

[15 nya uppgifter, nivåmotivering, facitkontroll och kommentarer](FYSIK1_MOMENTAN_2026-10-12.md), med maskinläsbar JSON-lista. Fysik 1 #3.410–3.424 ligger i befintliga s-t-/v-t-områden. En färdig tangent ska finnas i spelbara diagram där eleven ska bestämma en momentan lutning. Uppgifter som kräver egen tangentritning (#3.421–3.424) har `spel:false` och manuell bedömning; ändra inte detta bara för att facit också innehåller ett numeriskt värde. Bankkopiorna ska ändå vara identiska.

Hastigheten fås från lägeskurvans tangent och accelerationen från hastighetskurvans tangent. Två avlästa tangentpunkter behöver inte ligga på själva kurvan. Skilj grafens höjd från lutningen, fart från tecknad hastighet och medelvärde från momentanvärde. Handritade tangenter ger rimliga uppskattningar och ska inte rättas med en snäv numerisk tolerans. Nivå 1 gäller enkla begrepp, avläsning/koordinatskillnader och enhetsomvandling är normalt nivå 2; fler rutinberäkningar gör inte automatiskt en uppgift till C.

I Uppgiftslabbet kräver `altVisas()` att huvudtexten uttryckligen efterfrågar alternativ, exempelvis ”Välj ett alternativ”, för att alternativen ska följa med i lärarvyn. Nya #3.415/#3.420 kontrolleras i båda apparna. Skydd: `tools/fysik1-momentan.test.js`, `tools/fysik1-momentan.browser.py` och den utökade fullständiga inventeringen i `tools/fysik1-kapitel3.test.js`. Miniräknare tillåts i samtliga fysikuppgifter.

## FYM02 – egna tangenter, rutnät och grafiska uppskattningar (2026-10-12)

[15 ytterligare uppgifter med granskning och kommentarer](FYSIK1_EGNA_TANGENTER_2026-10-12.md), även som JSON. #3.425–3.439 har tydliga rutnät men inga färdiga tangenter i frågorna. De ska behålla manuell bedömning och `spel:false`. Lösningsfigurerna har korrekta tangenter med två avläsningspunkter. Frågan får inte kräva den exakta modellens decimaler från en handritad tangent.

Kontrollera fysisk lutning med båda axlarnas skalor, särskilt ms/s, min/s och cm/m. Samma ritade vinkel behöver inte betyda samma hastighet. Noll hastighet innebär inte alltid vändning (#3.429), noll acceleration innebär inte stillastående (#3.433), och låg medelfart utesluter inte en hög momentanfart (#3.437). Två lika hastigheter bevisar inte ensamma nollacceleration vid intervallets mittpunkt (#3.439); formulera det som en uppskattning. Nivå 4–5 ska kräva mer tanke, inte bara fler likadana beräkningar. Skydd: `tools/fysik1-egna-tangenter.test.js` och `tools/fysik1-egna-tangenter.browser.py`.

## FP34 – standardkonstanter och formelval hör till elevens arbete (2026-10-12)

**Uppföljning 2026-10-14:** Fy1 #4.364 saknade en uttrycklig fråga redan i
precisionstexten från 11 oktober; borttagandet av formeluppmaningen gjorde
bristen ännu tydligare. Skriv ”Bestäm planetens massa” utan att återinföra
standardkonstanten eller färdig formel i frågan. Gamla maskinsvar/toleranser
behålls. Ledtrådar får inte hänvisa till en ”given formel” som inte längre visas.
Se [granskning 13:25](FELRAPPORTER_2026-10-14_1325.md).

[Helbankens avgränsade granskning, alla ID, åtgärder och kommentarer](FYSIK_FORMELSAMLING_2026-10-12.md), med maskinläsbar JSON-logg. Användarbeslut: ge inte g, G, Coulombs konstant, e, h, c eller andra standardkonstanter/omvandlingar i frågan. Skriv inte ”Använd F = ma” eller liknande färdiga formelledningar. Regeln gäller också `spelIntro` och delkortens `t`/`fraga`. Facit ska fortsatt förklara formelval och insättning. Ledtrådar bakom separat knapp ingår inte i frågetexten.

Behåll nödvändiga situations- och experimentdata, materialvärden, fjäderkonstanter, modellplaneters g, lokala jämförelsevärden, riktning och fysikaliska villkor. En formel som eleven ska kritisera eller härleda är själva uppgiften och ska inte raderas. Granska träffar i sammanhanget; radera inte efter en bred regex på ”konstant”, ”=” eller ”använd”. Nivåer höjs inte automatiskt för att eleven söker en formel.

Åtta fy1-uppgifter har särskilt beräknade `svarTabell` per fält. Samma enhet, format och tolerans används för varje mål; inga generella toleranser vidgas. Vid uppdelning följer varianten rätt etikett. Ett delkort med egna `rättSvar`/mellanresultat måste ange egna varianter. `svarsPlan` måste koppla heluppgiftens tabellvariant till aktuell del. FP26 kompletteras eftersom givet G tas bort: 4.74/4.740/4.742 måste godta de två vanliga G-värdenas avrundningar. Kontrollera också olika cal-/hk-omvandlingar och partikelkonstanter. Skydd: master `tools/fysik-formelsamling.test.js` och konsumentens `tools/tabellkonstanter.test.js`/`tools/fysik-formelsamling.browser.py`.

## FP35 – LaTeX-lg och korrekt avrundade sannolikheter (2026-10-13)

[19 rapporter, alla 107 granskade ID, ändrade fält och kommentarsförslag](FELRAPPORTER_2026-10-13.md), även i JSON. `latexToPlain` ska normalisera `\lg` precis som ln/log även när argumentet följer direkt: ma2 #2.219 och fem analoger. Ändra inte rätt facit för att kringgå parserfelet.

Vid sannolikhetsformatet godtas exakta uttryck och korrekt avrundade decimaler/procent med minst två värdesiffror. Ett symmetriskt halvt avrundningsintervall godkände tidigare båda grannvärdena vid exakt mittpunkt: 1/16 ska bli 0,063, inte 0,062. Jämför med det faktiskt avrundade målet och en relativ flyttalsmarginal; en absolut epsilon får inte godkänna noll för små sannolikheter. Bevara explicit tolerans. Numeriska decimalsträngar ska visas lika avrundat som numeriska facit; exakta bråk ska behålla bråkformen. Ändra inte alla exakta bråk till decimaltal. Rapporterna saknar elevens exakta inmatning, så ett bekräftat parserfynd bevisar inte alltid orsaken till just elevens historiska fel.

## FP36 – primtalsfaktorisering kräver primtal men potenser är valfria (2026-10-13)

Matf1 #2.79/#2.157/#2.209 använder `primtalsfaktorisering`. Upprepade faktorer, ändrad faktorordning och positiva heltalspotenser är likvärdiga. Enbart ursprungstalet eller sammansatta faktorer är fel form, även om uttryckets numeriska värde stämmer. Formatet ska fånga svaret före generell uttrycksekvivalens och läsa hela inmatningen. Noll/negativa exponenter, addition och division ska inte smita igenom. SGD/MGM behåller numeriskt svar: att en metod använder primtalsfaktorisering innebär inte att slutsvaret måste ha denna form. Kompletterar FP03, ingen tidigare rättning tas bort.

## FP37 – fasvinklar, namngivna fält och fullständiga delkort (2026-10-13)

Mato2 #1.131/#1.81/#1.149 anger grader och avrundning när fasvinkeln inte är en standardvinkel. Bestäm R och v i tydliga fält; kontrollera R cos v och R sin v mot originalkoefficienterna. Bevara exakta radianer när uppgiften uttryckligen tränar dem. Flytta inte slentrianmässigt alla vinkeluppgifter till grader. #1.81 ligger nu i asinx_bcosx och ska inte flyttas tillbaka till radianernas kurvområde enbart på grund av äldre metadata.

En del med `svarsstruktur:"ordnad"` måste rätta sina inre fält i ordning också i heluppgiften; parentens a/b-etiketter bestämmer inte automatiskt ordningen på en nästlad lösningsmängd. R/v och max/min är ordnade; två ekvationsrötter och asymptoter kan vara oordnade. Använd konsumentens etablerade `svarsstruktur:"mängd"` för fria rötter, inte den okända strängen ”oordnad”. Fragment som ”medellinje och” ska bli kompletta frågor i både huvudtext och kort. Varje delfacit ska förklara just den delen utan att blanda in andra svar.

## FP38 – verklig variation och balanserad repetition (2026-10-13)

Mato1 #1.99 hade korrekt facit men flera andra ID:n innehöll samma kontinuitetsproblem. ID-spärrar räcker inte mot innehållskopior. Fem funktioner har varierats med självständigt verifierade gränsvärden, inklusive faktor2 i nämnaren och tredjegrad (C/nivå3).

Urvalet ska använda hela `passHistory`, inte enbart de senaste60 `lastIds`. Så länge ett tillgängligt kort inte visats ska det prioriteras före repetition. När hela poolen visats väljs bland korten med minst antal visningar i passet; undvik också direkt återkomst om alternativ finns. Felsvarskön får fortfarande repetera av pedagogiska skäl. Bakåtträning ska fortsatt ge0XP och får inte logga nya resultat. Ändra inte facit eller alla nivåer för att dölja ett urvalsproblem. Historiska elevpass kan inte förklaras säkert utan deras faktiska urval och svar.

## FP39 – båda linjevillkoren och begripliga nybörjarbegrepp (2026-10-13)

Ma2 #1.54/#1.347 är korrekta: vinkelrätheten bestämmer lutningen och den angivna punkten bestämmer m=9 respektive−1. Godkänn inte godtyckligt m när punkten är ett villkor. Föreslå **Granskad – inget fel** även om texten förtydligas. Matf1 #1.164:s union36 var rätt; konferensens ”föredrag” i #1.77 var också korrekt och betyder presentation, inte företag.

Säkerhetsfaktor måste definieras i Ma1:s enkla tillämpningsuppgifter. Tillåten last beräknas med division, nödvändig kapacitet med multiplikation. ”Frakt295kr. Total?” blir hela meningar och en tydlig fråga om kostnaden inklusive frakt. En enkel introduktionsuppgift får vara nivå1, men en ledning som uttryckligen ger hela svaret ska tas bort.

Skydd för FP35–39: master `tools/felrapporter-2026-10-13.test.js`, konsument `tools/felrapporter-2026-10-13.test.js` och `tools/felrapporter-2026-10-13.browser.py`, samt tidigare delkort-, exakt-tal-, kelvin-/tabellvariant- och passhistoriktester. Inga rapportstatusar eller elevkommentarer sparas genom Git-pushen.

## FP40 – diskreta ordningsantal och hela fakultetskedjor (2026-10-13)

[Rapport09:32, samtliga sex granskade ID, före/efter och kommentarer](FELRAPPORT_2026-10-13_0932.md), även i JSON. Matf1 #1.136:s facit720 var korrekt. `720` och `6!` fungerade redan genom FP26, medan `6!=720` och `6! sätt` underkändes. Dessutom godtog en numerisk standardtolerans720,01, som inte är ett antal ordningar. Fem analoger #1.509/#1.510/#1.511/#1.70/#1.72 är självständigt räknade; deras korrekta likhetskedjor underkändes också före ändring. Elevens exakta svar saknas, så den reproducerade bristen bevisar inte den historiska inmatningen.

Använd `svarFormat:"antal_satt"` och `tolerans:0` för de granskade dimensionlösa heltalsantalen. Potens, produkt, fakultet, numeriskt svar och en fullständig likhetskedja med samma korrekta antal ska godtas. Varje led kontrolleras; kasta aldrig bara bort vänsterledet i `5!=720`. Valfri ”sätt”/”ordningar” godtas, även efter ett uttryck. Okända suffix, bråkiga antal, `!!`, öppna uttryck och variabler underkänns. Vanliga svarsetiketter får vara frivilliga, men funktionsnamn som `sin(0)` får inte behandlas som en etikett och dölja ett felaktigt led.

Detta format använder säkert representerbara icke-negativa heltal. Applicera inte slentrianmässigt på mätetal, sannolikheter, primtalsfaktorisering eller stora heltal utanför det säkra området. Bevara FP26:s generella fakultetsparser och alla fysiktoleranser. `svarEnhet` ska vara tomt för dessa antal; en teknisk SI-enhetsväg får inte blockera tidigare giltiga fakulteter i äldre öppna flikar. Kompatibilitet med gamla klienten och nya banken är verifierad för tal/fakultet i samtliga sex uppgifter. Nivåer/frågor bevaras. #1.136:s facit och ledtråd förklarar antalet val per plats.

Skydd: master `tools/felrapport-1-136.test.js`, konsument `tools/antal-satt.test.js` och `tools/antal-satt.browser.py`; tidigare `tools/exakta-talsvar.test.js` och FP35–39-testen kvarstår. Ingen rapportstatus eller elevkommentar sparas genom Git-pushen.

## MA2S01 – varierad avläsning och tolkning av statistik (2026-10-13)

[Alla 15 nya uppgifter, facitkontroller, nivåmotiveringar och önskemålskommentar](MA2_STATISTIK_DIAGRAM_2026-10-13.md), även som JSON. Ma2 #4.307–4.321 gäller 2a/2b/2c och ger 18 fristående spelkort. Åtta huvuduppgifter ligger i det nya området `tabeller_diagram`; övriga ligger i befintliga områden för lägesmått, percentiler och lådagram. Tidigare 2121 bankobjekt är oförändrade. Nivå 1 är ren avläsning, nivå 2 rutinmässig bearbetning och nivå 3 kritisk tolkning/modellbygge. #4.316 a är nivå 1 trots parentens nivå 2.

Variationen ska omfatta representation och tankeoperation, inte bara utbytta tal. Tabeller hålls lodräta enligt FP27. Varje delkort behåller egen tabell/figur och sammanhang. Delfaciten får inte avslöja andra delars svar. Behåll FP28–29 om ordning och stickprov; de nya uppgifterna ändrar inte standardavvikelsereglerna.

Skalorna måste kunna avläsas utan textkollisioner även på mobil. #4.308 behöver tillräcklig höjd mellan markeringarna. I #4.312 anges antalen inne i de staplade segmenten, eftersom exempelvis 24 annars inte går att avläsa exakt. Jämför andelar med varje klass eget antal; skillnad i procentenheter är inte relativ förändring i procent. #4.318:s brutna skala är avsiktlig och ska behållas som kritisk tolkningsuppgift, med korrekta avlästa värden.

Histogrammens hela minuter gör intervallen 0–4, 5–9 osv. entydiga. #4.321:s extremvärden 5 och 9 är uppnåeliga genom minsta/största heltalsvärde i varje intervall. Ta inte bort heltalsvillkoret utan att ompröva maxsvaret. Minsta/största medelvärde har namngivna ordnade fält enligt FP37. #4.315 avläser percentilen i en kumulativ kurva; inför inte en annan indexregel från en lista över enskilda observationer. #4.320 väger samman antal deltagare, inte ett oviktat medelvärde av två procentsatser.

Alternativfrågor ska säga ”Välj ett alternativ” så att Uppgiftslabbet tar med alternativen i lärarvy/export. En SVG-heuristik om vinkelbågar på cirkeldiagram är en INFO att granska; #4.313:s fyra sektorer är kontrollerade mot 25/40/20/15 procent och saknar ingen nödvändig vinkelmarkering. Skydd: `tools/ma2-statistik-diagram.test.js` och `tools/ma2-statistik-diagram.browser.py` testar självständiga beräkningar, faktisk SVG-geometri, verklig svarsinmatning, alternativ och mobil-/datorvyer i båda apparna. Ingen önskemålsstatus sparas genom Git-pushen.

## MA2S02 – flera läges- och spridningsmått från samma data (2026-10-13)

[30 nya uppgifter, alla deluppgifter, svar, nivåer och kontroller](MA2_STATISTIK_MATT_2026-10-13.md), även som JSON. #4.322–4.351 har alla tabell eller diagram och tre till fem delar. De ger 111 fristående kort och 141 svarsfält för Ma2a/b/c. Nio uppgifter har SVG-diagram och 21 har tabeller. Tidigare bankobjekt är oförändrade.

När medelvärdet behövs i standardavvikelsens beräkning kan båda måtten efterfrågas på samma delkort, i två namngivna ordnade fält. Då kan lösningen visa hela sambandet utan att hänvisa till en annan del. Andra mått får separata kort med fullständig tabell/figur. Två typvärden (#4.345/#4.347) använder däremot `svarsstruktur:"mängd"` på själva delen, så båda ordningarna godtas. Förväxla inte ett typvärde med dess frekvens eller tabellens största tal.

FP28–29 gäller fortsatt: beskrivande standardavvikelse för angivna värden använder σx; de uttryckliga stickproven #4.332/#4.335/#4.340/#4.343 använder Sx med n−1. Facit visar medelvärdet, kvadrerade avvikelser med frekvens, summan, nämnaren och kvadratroten. Fler standardberäkningar gör inte en uppgift till C. Fallet med bara lika värden (#4.344) får en kort begreppsförklaring på nivå 1: inga avvikelser, ingen spridning.

Rättningsmålen behåller full precision; två decimaler använder tolerans 0,005 och de exakta måtten tolerans 0. Alla nya tvådecimalsfall är kontrollerade mot båda grannhundradelarna. Binära representationseffekter får inte underkänna exempelvis 12,6 eller 0,6. Ingen generell tolerans ändras. #4.327:s procentfråga har uttryckligen en decimal och tolerans 0,05.

Kvartilfallen använder jämnt antal värden och medianerna i två lika stora halvor av den ordnade listan; lösningen visar hur. Förskjutning ändrar lägesmåtten men inte spridningen, fördubbling fördubblar standardavvikelsen och samma variationsbredd innebär inte samma standardavvikelse. Frekvenstabeller ska viktas med antalet observationer, inte med antalet rader. Skydd: `tools/ma2-statistik-matt.test.js`, data i `tools/fixtures/ma2-statistik-matt.json` och `tools/ma2-statistik-matt.browser.py`. Alla kort provas med riktiga rätta/felaktiga svar, omkastade fält och mobil-/datorvisning. Ingen rapportstatus eller kommentar sparas genom Git-pushen.

## MA2S03 – varierade kvartiler, percentiler och statistiskt resonemang (2026-10-13)

[Alla 35 granskade uppgifter, ändringar, nivåer och kommentarsförslag](MA2_STATISTIK_REFERENSER_2026-10-13.md), även som JSON. #4.352–4.375 är nya. #4.40/#4.48/#4.63/#4.71/#4.78/#4.92/#4.98/#4.171/#4.183/#4.202/#4.208 är varierade; gamla facit var inte generellt felräknade. Nio egna SVG-figurer, 60 spelbara kort och en manuell rituppgift ingår. Samtliga huvuduppgifter har tabell eller figur.

Nivå 1 ska vara enkel avläsning eller en direkt grundoperation. Sex analoga flerstegsrutiner #4.48/#4.63/#4.71/#4.92/#4.171/#4.183 höjs till nivå 2. Skapa variation med olika representationer och tankeoperationer: omvänd fråga, undre/övre svans, central andel, saknat värde, jämförelse, konstruktion och begränsningar i underlaget. Återinför inte identiska definitioner och procentmallar med enbart andra tal.

Percentilgränser ger ungefärliga andelar/antal, särskilt när observationer kan vara lika. #4.358:s ytterstreck är P10/P90, inte min/max. #4.363 skyddar mot obefogad linjär interpolation av andelar inom ett kvartilintervall. Vanliga lådagram bestämmer inte medelvärdet, men #4.360 gör det med fem observationer och uttrycklig kvartilkonvention. #4.361/#4.362 utelämnar mittvärdet vid udda antal. #4.362:s svar 4 och 5 är en oordnad mängd och båda ordningarna måste fungera.

#4.365/#4.366 anger intervallmittpunkter som modell för histogram. Medelvärde och standardavvikelse är uppskattningar: fullprecisionsmål och en decimal med tolerans 0,05. Värden inne i varje intervall är okända. Följ fortsatt FP28–29 om beskrivande σx respektive skattande Sx; mätningar i sig kräver inte n−1. Frekvensviktade summor ska framgå och medianer kan förklaras via kumulativa antal utan långa upprepade listor.

#4.359 kräver en ritad figur och ska därför förbli `spel:false`/manuell i Uppgiftslabbet tills ett riktigt ritverktyg kan bedöma svaret. Ingen osynlig deluppgift får behövas för de övriga korten. Flervalsfrågor måste få med alternativen även i lärarvy/export. #4.374 har tre rätta alternativ; delvis rätt och extra felval provas via verkliga alternativknappar.

Skydd: `tools/ma2-statistik-referenser.test.js` gör oberoende beräkningar, uttömmande kontroller och SVG-geometrikontroller. `tools/ma2-statistik-referenser.browser.py` provar 263 svarskombinationer och 190 mobil-/datorvyer, med Supabase/XP-skrivning blockerad. Data finns i `tools/fixtures/ma2-statistik-referenser.json`. Ingen rapportstatus eller elevkommentar sparas genom Git-pushen.

## FP41 – avrundningsledningar hör inte hemma i frågetexten (2026-10-13)

[Granskade ID:n, åtgärder och kommentarsförslag](MA1_AVRUNDNINGSLEDNINGAR_2026-10-13.md), även som JSON. Användarrapport Ma1 #0.189: behåll ”Avrunda 2,675 till två decimaler”, ta bort påminnelsen om hur femman avrundas. Samma redaktionella ändring görs i #0.193/#0.566/#0.587/#0.592. Bara `t` ändras; facit, separat ledtråd, nivå, svar och rättningsmetadata bevaras. #0.189 är fortsatt nivå 1 och har svaret 2,68.

Vanlig skolavrundning av positiva tal används fortsatt, även vid intervallgränser. Återinför inte regelpåminnelser i frågorna; förklaringar finns i facit. Efterfrågad precision ska stå kvar. #0.186/#0.203/#7.500 är granskade utan fel: avrundningsmetoderna finns där som innehåll att bedöma, inte som extra hjälptext. Ta inte bort deras alternativ. Ändra inte heller givna situationsvillkor om uppåt-/nedåtavrundning.

Kontroll: endast de fem `t`-fälten skiljer sig från föreversionen; 29 befintliga regressionstester, 12 verkliga svarsinmatningar och 24 elev-/lärarvyer passerar. Exakta decimalberäkningar verifierar 2,675→2,68 och manuella intervallfacit. Dubbelavrundningen i #0.592 kontrolleras också på 10 000 decimalvärden, utöver gränsargumentet. Ingen generell tolerans ändras och inga rapportstatusar sparas i appen.

## KG01 – fristående önskemål och allmänna appproblem (2026-10-13)

[Genomförande, tester, aktivering och kommentarsförslag](KUNSKAPSGYMMET_ONSKEMAL_2026-10-13.md). Funktionsönskemål inkom via matf1 #1.622; det är ingen matematisk felrapport. ”Skicka in önskemål” finns i Kunskapsgymmets kontomeny utan krav på aktuell uppgift. Alla inloggade användare kan skicka, även elever och vanliga lärare. Admin får en separat lista med status, valfri inlinekommentar, filtrering och kopierbar logg. Användaren kan läsa sina egna inskick och återkoppling.

Databasen använder `kg_private.onskemal` och serverbehöriga RPC:er. Behåll avgränsningen: endast admin får läsa/granska hela listan, användare får endast egna rader. Kontobyte rensar listor, utkast och modalvyer. Behåll dubblettskydd vid nätverksförsök och fungerande tom kommentar. Inga inskick ska kopplas till ett godtyckligt uppgifts-ID eller ge XP/felrapportsbonus. Visa bekräftelse bara efter ett lyckat serversvar.

Aktivering kräver `kunskapsgymmet/sql/2026-10-13-onskemal.sql` i Supabase. SQL är lokalt testad men inte körd i produktion av agenten. Skydd: konsumentens `tools/onskemal.test.js`, `tools/onskemal.integration.js` och `tools/onskemal.browser.py`. Ingen bankändring, rapportstatus eller elevkommentar har sparats genom arbetet.

## FP42 – begripliga bevisbegrepp, konstanta lösningar och mängdskiljetecken (2026-10-13)

[Fem rapporter, alla 27 granskade uppgifter och kommentarsförslag](FELRAPPORTER_2026-10-13_2127.md), även som JSON. Matf1 #4.326 frågar nu efter en konstant lösning; ytterligare sju frågor förtydligas. Matf1 #2.305/#2.541 använder indirekt bevis och facit förklarar kontraposition; fem analoga bevisfrågor följs upp. Kontraposition är en variant av indirekt bevis och ska inte felaktigt likställas med samma metod som motsägelsebevis. #2.305 hör till indirekta bevis, inte induktionsbevis. Matematiska slutsvar är oförändrade.

Fy1 #4.64:s a/b/c är självständiga fjäderfrågor utan en onödig hänvisning till tre andra fjädrar; egna förklaringar och enheter följer med. c ger 28/350=0,08 m och har nivå 1 som direkt beräkning. Bevara tidigare FP34: inga allmänna fysikkonstanter eller färdiga formelledningar återinförs i frågan.

Matf1 #1.478 och fem andra mängdfrågor får tolerant hantering av ett avslutande komma/semikolon i explicit mängdformat, t.ex. {3,4}, eller 3,4,. Rätt element krävs fortfarande; saknade/extra element avvisas. Avgränsa ändringen till mängd-/lösningsmängdsformatet och ändra inte generellt tal, koordinater eller numeriska toleranser. {3,4,} godtogs redan. Tre för långa mobilformler i #4.123/#2.144/#2.148 delas med alla mellanled kvar.

Skydd: master `tools/felrapporter-2026-10-13-2127.test.js` och konsument `tools/felrapporter-2026-10-13-2127.browser.py`; 30 riktade mastertester, 150 konsumenttester, 125 svarskombinationer och 128 vyer. Ingen rapportstatus eller elevkommentar har sparats genom Git-pushen.

## FYEL01 – varierad fördjupning om laddning och elektriska kretsar (2026-10-13)

[Alla tolv uppgifter, nivåmotiveringar, svar och kontroller](FYSIK1_ELEKTRICITET_FORDJUPNING_2026-10-13.md), även som JSON. #8.518–8.529 har egna SVG-figurer och är fristående kort. Fem är nivå 3, sex nivå 4 och en nivå 5. Ingen tidigare bankuppgift ändras i denna konstruktionsomgång. Miniräknare är alltid tillåten. Förmågor bedöms per uppgift, inte som samma generiska lista.

Användarens figurprincip är införd i båda CLAUDE.md: vid nya/omarbetade uppgifter ska man alltid sträva efter en figur om möjligt och kontrollera beteckningar, längder, vinklar, pilar, enheter och faktisk mobilvisning. Figurer ska följa med de kort som behöver dem.

Bevara fysikmodellerna: #8.519 har endast en fysisk nollkraftspunkt till vänster om den mindre laddningen; den algebraiska punkten mellan motsatta laddningar är ogiltig. #8.520:s två positiva kraftkomponenter följer rätt attraktion/repulsion. #8.521 skiljer på ordningen i jordningsförlopp; #8.522 skiljer på inducerad fördelning och bevarad nettoladdning efter isolering. #8.524 har konstant källspänning i båda brytarlägen. #8.525 skiljer ems från polspänning. #8.526:s givna voltmeterresistans måste räknas med. #8.527 är omvänd dimensionering från minsta värmareffekt och har två ledningsresistanser. #8.528 kräver sitt uttryckliga villkor om konstant lampresistans. #8.529 använder nollström och lika mittpunktspotential, inte en färdig bryggformel i frågan.

FP30 gäller #8.523:s exakta halvsteg: 9/16=0,5625 avrundas till 0,563. Rättningscentrum 0,563 och tolerans 0,0005 godtar fullvärdet men avvisar 0,562. Återställ inte ett symmetriskt fullprecisionscentrum i detta fall. FP34 gäller fortsatt: inga standardkonstanter/färdiga formler återinförs i frågorna. Skydd: master `tools/fysik1-elektricitet-fordjupning.test.js`, beräkningsdata i `tools/fixtures/fysik1-elektricitet-fordjupning.json` och `tools/fysik1-elektricitet-fordjupning.browser.py`. Ingen rapportstatus eller kommentar har sparats genom Git-pushen.

## FP43 – lösningsmängder, ∅ och varierad approximation (2026-10-14)

[Alla granskade ID:n, åtgärder, oförändrade uppgifter och kommentarer](FELRAPPORTER_2026-10-14_0756.md), även som JSON. Mato1 #1.451:s två rötter är en oordnad lösningsmängd; explicit `svarsstruktur:"mängd"` styr det. UI godtar hela numeriska lösningsmängden i ett fält eller ett tal per fält. Begränsa stöd till numeriska, enhetslösa mängder; ordnade koordinater och namngivna svar ska aldrig omtolkas. Samtliga rötter krävs och multiplicitet kontrolleras. ∅-knappen ska infoga i aktivt fält med bibehållet fokus/markering; tom mängd är inte samma sak som {0}.

Matf1 #1.20:s metodval får klickbara alternativ. Ange ”Välj ett alternativ” så att lärarvisning/export tar med alternativen. Facit ska nämna uttrycket, inte placeringen A, eftersom alternativen blandas. #1.21/24/25/26/27:s exakta antal skyddas med FP40:s `antal_satt`, tolerans 0. Generell numerisk mättolerans kunde felaktigt godta svar som var en enhet fel. Kombinationsval och fyra produktval i #1.21/25 är nivå 2.

#3.99:s 5,04 var rätt. Nya ID:n ensamt garanterar inte variation: #3.277/278/280/281 upprepade redan använda tal och funktioner. Dessa får andra förändringsriktningar, avtagande funktioner eller given tangent, och nivå 1 har nu givna värden. Sex nya #3.324–329 ger signal, temperatur, relativ areaökning, omvänd användning, kvadrattangent och en horisontell tangent med begränsad relativ noggrannhet. #3.26/116:s gamla klippta/schematiska figurer ersätts av matematiskt beräknade kurvor och tangenter. Bevara FP38:s balanserade urval. Snäva filter och avsiktlig felrepetition är inte samma fel som för tidig normal repetition.

Skydd: master `tools/felrapporter-2026-10-14.test.js`, konsument `tools/felrapporter-2026-10-14.browser.py`; tidigare FP38/40/42-tester kvarstår. Rapporterna #4.326, #2.305, #2.541, Fy1 #4.64 c och #1.478 är tidigare rättade och kontrollerade, inte nya facitändringar.

## FP44 – enhetlig Sx-standard efter extra kontroll (2026-10-14)

[Alla 207 granskade statistik-ID:n, de 42 anpassningarna och kommentarsförslag](STATISTIK_SX_2026-10-14.md), även som JSON. Användaren begär nu Sx genomgående i beräkningarna. Detta ersätter FP28–29 och MA2S02–03:s pedagogiska val av σx vid beskrivning av givna observationer. Det tidigare måttet var matematiskt korrekt men ska inte återinföras. Sx = √(kvadratsumma/(n−1)), med alla frekvenser som observationer. Givna normalfördelningsparametrar σ, summatecken och fysikens σ ändras inte.

42 Ma2-uppgifter anpassas i fråga, facit, delkort/ledtråd och relevanta maskinsvar/toleranser. 42 explicita datamodeller verifierar beräkningarna; tidigare korrekta Sx-uppgifter för temperatur, skruvar m.m. bevaras. #4.299:s simmarvärden blir Sx ≈ 0,25/0,71 s; Bea utan 32,0 s får ≈0,62 s och är fortfarande inte lika jämn som Alva. #4.344:s nollspridning förblir noll.

Ändra inte enbart nämnarsymbolen i specialproblem. #4.283:s två grupper har nu givna Sx-värden: deras inre kvadratsummor är 19·25 och 29·25. Lägg till skillnaderna från gemensamma medelvärdet 66: total kvadratsumma 2400, Sx = √(2400/49). #4.284:s oförändrade Sx kräver v = 50 ± √(72/7), cirka 46,79 och 53,21; de gamla 47/53 bevarar σx men inte Sx. Både exakta uttryck och angiven avrundning godtas.

Skydd: `tools/statistik-sx-2026-10-14.test.js`, `tools/fixtures/statistik-sx-2026-10-14.json` och konsument `tools/statistik-sx-2026-10-14.browser.py`. Befintliga stickprovs-, statistikmåtts-, referens- och 17:49-regressioner har nya oberoende Sx-mål; skydd för ordning, frekvenser, nollspridning, histogramuppskattningar och felavrundning behålls. Ett σx-värde kan avrundas till samma tal som Sx; avvisa det andra måttet när skillnaden faktiskt överstiger den angivna toleransen, inte när avrundade svar sammanfaller.

## FP45 – GeoGebra för statistik och verktyg per delkort (2026-10-14)

[Alla 45 berörda uppgifter, verktygsregler och licensbeslut](STATISTIK_GEOGEBRA_2026-10-14.md). Samtliga 42 datamodeller från FP44 samt #4.283/284/306 tillåter GeoGebra. Den inbyggda miniräknaren spärras för standardavvikelseberäkningar; övriga delar behåller sin tidigare miniräknare. `expandGameTask` ska beakta uttryckliga `geogebra`/`miniräknare` från varje del, även false. Ändra inte fysikens generella miniräknartillstånd.

Kunskapsgymmet visar en GeoGebra-länk till officiella Classic i ny flik, med noopener/noreferrer. Ingen app, kod, språkfil eller iframe bäddas in. Användaren bekräftade att tjänsten är kostnadsfri nu men överväger kommersiell uppskalning. GeoGebras officiella licens kräver särskilt avtal för kommersiell användning; extern länk är inte ett generellt undantag från deras användarvillkor vid framtida kommersiell användning. Aktivera inte en inbäddning utifrån enbart att webbplatsen är gratis.

Skydd: `tools/statistik-geogebra-2026-10-14.test.js`, dess fixture och konsument `tools/statistik-geogebra-2026-10-14.browser.py`. Facit, maskinsvar, toleranser och figurer är oförändrade från FP44. Hänvisningar till ”Sx på räknaren” uppdateras till GeoGebra.

## FP46 – verktyg efter uppgiftens syfte; GeoGebra ger alltid miniräknare (2026-10-14)

**Fullständig Ma1-runda 2026-10-15:** [3 968 huvuduppgifter och 954 delkort,
146 ändrade uppgifter](MA1_VERKTYG_2026-10-15.md); per-ID-beslut och
verktygstillstånd finns i motsvarande JSON. Vanlig insättning och n:te rötter
behöver normalt miniräknare men inte GeoGebra. Faktiska digitala
undersökningar måste däremot tillåtas. Blandade delar bedöms separat:
6.69 c ska fortsatt kontrolleras utan digitalt verktyg, medan a/b får båda.
Överslag som följs av ett efterfrågat faktiskt värde behöver räknare till
kontrollen; rena överslagsfrågor kan behålla spärren. Verktygsbedömningen
får ompröva en provförlagas delindelning: 0.1126 och 0.1130–1132 får räknare
enligt senaste policyn, med källa, frågor och svar bevarade. Skydd:
`tools/ma1-verktyg-2026-10-15.test.js` i båda repona och den uppdaterade
masterkontrollen `tools/ma1-prov-varianter.test.js`.

[Grundregler, bankinventering, alla granskade/åtgärdade ID:n och nästa granskningssteg](VERKTYGSPOLICY_2026-10-14.md), även som JSON. Senaste användarbeslutet ersätter FP45:s miniräknarspärr för statistik: GeoGebra tillåtet innebär alltid miniräknare tillåten. Fysikens generella miniräknartillstånd består. Sx-facit och den externa GeoGebra-knappen bevaras.

Alla uppgiftsanalyser, rättningar och konstruktioner ska kontrollera miniräknare och GeoGebra, också per delkort. Tillåt miniräknare för beräkningar som inte är snabb huvudräkning, inklusive stora produkter och numerisk trigonometri. Nekande ska motiveras av att verktyget tar bort det som prövas; huvudräkning och aritmetiska handalgoritmer är normalt inte målet. GeoGebra tillåts för digital grafundersökning, grafritning, statistik, regression och avancerade beräkningar där digitalt verktyg behövs. Läs hela frågan, inte bara nyckelordet: givna resultat från ett digitalt verktyg innebär inte att eleven själv behöver verktyget; ”utan digitalt verktyg” kan skydda metodförståelse.

Första rundan: metadata inventerade i alla 17 599 huvuduppgifter/sju banker. 63 uppgifter ändras: 45 statistikuppgifter får tillbaka miniräknare; 16 uttryckligen digitala undersökningar/integraler/regressions-/ekvationsberäkningar får GeoGebra; Ma2 #4.44/115 får miniräknare för procent × antal men behåller figuravläsning utan behov av GeoGebra. Åtta kandidater lämnas oförändrade efter verktygsbedömning. Mato1 #3.466 har olika metodvillkor i a/b och kvarstår för separat delbedömning. Ingen fullständig pedagogisk genomgång av hela banken påstås.

Skydd: validatorns ERROR `GEOGEBRA_REQUIRES_CALCULATOR` granskar parent och delkort med arv/explicit override. Konsumentens `raknareTillaten` tillåter alltid miniräknare med GeoGebra även med äldre cachemetadata. `tools/verktygspolicy-2026-10-14.test.js`, validatorregressionerna och konsumentens motsvarande test skyddar regeln; FP45:s tester har uppdaterats till det nya beslutet. Historiska granskningsloggar ska inte användas för att återinföra statistikspärren.

## KG02 – lärarstart, egna klasser och elevval (2026-10-14)

[Lärarflöde, behörigheter, datamodell, SQL-aktivering och verifiering](LARARKLASSER_2026-10-14.md). Lärarens startsida har **Skapa träningspass till eleverna** och **Mina klasser**. Undervisningsgrupper återanvänds som klasser, med klass-/elevstatistik och sökbar krysslista för elever på lärarens skola eller i egna grupper. Servern kontrollerar samma begränsning vid varje skrivning, inte bara i UI. Lärare får inte global adminstatistik.

Standardtillägg behåller andra undervisningsgrupper. En flytt måste ha en uttryckligt vald, behörig källklass, och alla valda elever måste finnas där. Validera hela mängden före första ändringen; behåll övriga grupper, träningshistorik och XP. Topplisteklass är en separat modell; befintlig trigger gäller nya gruppmedlemskap i kopplade klasser. Elevvalet informerar om detta. Val ska bevaras genom sökning och sparfel, och kontroller spärras under sparande.

Skydd: konsumentens `tools/larare-elevval.integration.js` (lokal PostgreSQL, rättigheter/atomisk flytt och verklig toppliste-trigger) och `tools/larare-elevval.browser.py` (roller, direkt start, klassskapande, statistik, val/flytt och mobil). `sql/2026-10-14-larare-elevval.sql` måste köras separat i Supabase; push aktiverar inte databasen.

## KG03 – undervisningsgrupper, klassimport och återkommande elevklassval (2026-10-14)

[Åtgärder, klassimportens omfattning, SQL och verifiering](GRUPPER_KLASSIMPORT_2026-10-14.md). Ersätter KG02:s benämning **Mina klasser** med **Mina grupper**. Klass och undervisningsgrupp är skilda: samma elev kan ha olika ämnesgrupper/lärare. Klassimport markerar nya, behöriga elever från en eller flera valda klasser och behåller övriga grupper; inget sparas före lärarens knapptryck. Klassalternativ byggs från den behöriga elevlistan, inte globala elevuppgifter.

Befintliga gruppmedlemmar ska vara ibockade, utan texten ”Redan i gruppen”. Befintliga kryss är låsta i tilläggsvyn; bara nya elever räknas/skickas. Klassimport återställer flyttläget så att en tidigare vald källa inte oavsiktligt används. Okopplade grupper bevarar elevens klass; en tidigare uttrycklig grupp–topplistekoppling har kvar sin dokumenterade trigger och ska inte skapas automatiskt.

Elever utan klass får den obligatoriska klassrutan vid varje inloggning/sidstart, oberoende av nyhetsflaggor. Verifiera rollen, undanta lärare/admin och bind väntande uppmaning till inloggat användar-ID. Klassvalet ska inte visa lärarklassen. Konsumentens klassintegration-/webbläsartester skyddar detta. Aktivera med `sql/2026-10-14-grupper-klassimport.sql`, även när föregående elevval-SQL har körts. Ingen ny SQL behövs för den befintliga klassvalsmodellens inloggningsruta.

## KG04 – separat undervisning/egen träning och samlad gruppvy (2026-10-14)

[Godkänd design, implementation, SQL och tester](LARARFLÖDE_IMPLEMENTATION_2026-10-14.md). Lärarens standardstart är **Min undervisning**; **Träna själv** öppnar ordinarie träning. Läget är kontobundet och återställs med historiken. Första besökets knappar ska vara **Skapa min första grupp** och **Träna själv**, utan den borttagna hjälpsentensen om att växla högst upp. Återinför inte KG02:s dubbla lärar- och träningsstart.

Gruppen samlar översikt, pass, elever, områdesstatistik och hopfällda inställningar. Kurs sparas via `sql/2026-10-14-gruppkurs.sql` och förväljs för pass/statistik; gammal SQL erbjuder bara namn tills kursstöd finns. Behåll tidigare grupp/klassmodeller och behörigheter; gör ingen massflytt av medlemskap. Pass dedupliceras på ID, skapande spärrar dubbelklick, sena svar får inte skriva över ett annat konto/formulär. Elev utan pass går direkt till egen kursväljare. Gruppöversiktens veckoaktivitet gäller alla kurser och måste vara tydligt märkt.

Skydd: konsumentens `tools/gruppkurs.integration.js`, `tools/larare-arbetsflode.browser.py` och uppdaterade `tools/larare-elevval.browser.py`, samt befintligt klassimporttest. Prototyp och produktionskod är olika saker: prototypens exempelsiffror får aldrig användas i den riktiga vyn. Pushmedgivande lämnades efter användarens prototypgranskning.

## KG05 – Dagens uppdrag som kompakt utfällbar rad (2026-10-14)

Användaren vill minska plottrighet och godkände en kompakt rad med pergamentikon, **Dagens uppdrag**, verkligt antal klara uppdrag och pil. Den tidigare stora, alltid synliga pergamentrullen ersätts i konsumentens `index.html` av native `details/summary`, hopfälld som standard. Innehållet rullas ut på klick och visar samma uppdrag, framsteg, XP och startknappar. Använd inte ett hårdkodat totalt antal; det kommer från dagens uppdragslista. Den lilla tränarvyns uppdragsindikator går också att klicka för att öppna hela uppdragslistan.

Visningsval sparas lokalt per konto (gäst separat) och används även vid kursbyte/omritning. Det ligger utanför träningsprofilen och får inte påverka XP, uppdragsräknare, synk eller SQL. Spara med det renderade kortets ägare så att ett sent toggle-event från en gammal vy inte ändrar nästa kontos val. Minnesreserv gäller om lokal lagring inte är tillgänglig. Respektera minskad rörelse och behåll tangentbordsåtkomst. Tränarens textbubbla får `max-width:100%` så att dess tillfälliga skrivanimationsbredd inte sticker ut när skärmen blir smalare.

Kontrollerat i riktiga appen med Chromium: 12 öppna/stängda lägen vid 320/390/1440 px i ljust/mörkt tema, höjd under 55 px hopfälld, mus/tangentbord, omritning, omladdning, kursbyte, korrekt räknare/startknapp, liten tränarvy, separata konton, minskad rörelse och oförändrad XP/uppdragsdata vid öppning/stängning. JavaScript-syntax och diffkontroll godkända. Engångsverifieringen ligger i molnmiljöns `/tmp/check-compact-quests.py`; inga nya bank-/belöningsregler eller testpaket införs för denna presentationsändring. Den tidigare versionens områdesverktygstips ger redan 328 px dokumentbredd vid 320 px fönster; jämförelsen verifierade att ändringen inte ökar den avvikelsen och att själva uppdragsraden/tränarkortet ryms.

## KG06 – pergament med egen scroll och veckobok; halv XP för äldre uppdrag (2026-10-14)

**Senare presentation samma dag:** Konsumentens `docs/UPPDRAGSBOK.md` beskriver
det aktuella lilla bokomslaget uppe till höger, dialogen och sidornas uppvikta
bläddringshörn. En räknare på omslaget visar dagens antal klara/antal uppdrag,
exempelvis 0/4. Den hämtar dagens verkliga lista för vald kurs, även om boken
visar en äldre dag. Kursgränsens `{tak:true}` får ingen falsk 0/4-indikator.
Ingen XP-, historik- eller SQL-regel ändras av räknaren. Kontrollerna i
`tools/uppdragsbok-vy.browser.js` omfattar nu riktig måluppdatering och båda
tränarkortens räknare.

[Implementation, slutligt XP-beslut, historikens gränser, SQL och verifiering](UPPDRAGSBOK_2026-10-14.md). Ersätter KG05:s stora utfällda höjd: öppning får inte öka tränarkortet. Pergament/rullar återinförs; dagbläddring visar senaste sju dagarna och äldre uppdrag kan slutföras. Skapa inte påhittad historik för tidigare osparade dagar.

Användarens senaste korrigering är **halva original-XP** för äldre uppdrag, inklusive hela-dagen-bonus: 25/50/50 XP, totalt 175 för en gammal fyrgrupp. Dagens 350 XP består. Historisk träning gäller vald dag/ägare/kurs och följer med återupptagning/fortsättning. Normalstart och noXp-repetition ska inte ge gamla bonusar. Kvitterade äldre uppdrag får inte betalas igen; gamla redan klara mål migreras som redan betalda.

Aktivera med konsumentens `sql/2026-10-14-uppdragsbok.sql`. Privat unik betalningsbok och serverns kontroll av kända, oförändrade uppdrag skyddar varje halvbelöning. Profilens revisions-/kredit-/bonusregler kvarstår. Inloggad klient väntar på `uppdragsbok:true` innan historisk träning tillåts, så nya XP inte skickas till äldre SQL. Lägg inte en generell extra XP-marginal i profilen eller topplistans spärr utan verifierade betalningar. Undvik tvetydiga SQL-variabelnamn (t.ex. `v_dag` mot kolumnen `dag`).

Skydd: konsumentens `tools/uppdragsbok.test.js`, `tools/uppdragsbok.integration.js` och `tools/uppdragsbok.browser.py`. Dessa ersätter inte tidigare passhistorik-, konto- eller adminskydd. Bankerna är oförändrade.

## FP47 – stora bokstäver i förenklade polynom och tydliga grupperingar (2026-10-14)

[Nio rapporter, följdgranskade ID:n och kommentarer](FELRAPPORTER_2026-10-14_1325.md).
Ma1 #1.09 a hade korrekt facit men dess särskilda `förenklat_polynom`-parser
avvisade `10X+3`. Den normaliserar nu bokstäver som övrig uttrycksrättning.
Detta gäller det avgränsade formatet, inte fysikens enheter eller allmän
symbolisk multiplikation. Kraven på samlade termer och förkortade bråk består:
`7X+5+3X-2`, `X+x` och `3X/9` ska fortfarande avvisas som ofärdiga svar.

De numeriska uttrycken #0.265/#0.266/#0.282 var matematiskt entydiga.
Explicit multiplikation och yttre hakparenteser gör dem lättare att läsa;
faciten visar den inre beräkningen först. Ändra inte värdena på grund av
typografiska synpunkter. Koordinatfält i ma2 #3.134/#3.341 får tydliga x/y-
etiketter och ordnad struktur. Mato2 #1.611:s ledtråd ska täcka alla tre
egenskaper, inte bara amplituden.

Skydd: master `tools/felrapporter-2026-10-14-1325.test.js`; konsument
`tools/brakuttryck.test.js` och `tools/felrapporter-2026-10-14-1325.browser.js`.
Matf1 #1.680 a har rätt facit 25/81; mato1 #2.250 har korrekt derivata och
testade ekvivalenta skrivsätt. Historiska underkännanden kan inte förklaras
säkert utan elevens faktiska inmatning. Lagra dem inte som bevisade facitfel.


## ST02 – lektionsområden och historiska uppdragskort (2026-10-14)

[Beslut och verifiering](LEKTIONSOMRADEN_MA2_2026-10-14.md). Ma2:s breda
GRUPPMA2-samlingskort är historiska; nya kort följer befintliga OMR-moment.
Konjugatregeln och kvadreringsreglerna är ett gemensamt område. I 2a samlas
andragradsfördjupning med tillämpningarna. ST01:s geometriavgränsning bevaras.
Gamla g:-nycklar måste fungera för sparade dagsuppdrag och arkiverade uppdrag
utan att återkomma i nya rekommendationer. Ändra inte OMR eller familjer för
en ren visningsuppdelning. Uppgiftslabbet ska behålla ordningen och filtrera
historiska/spårbegränsade grupper. Tester: lektionsomraden.test.js i båda
repona och lektionsomraden.browser.js i Kunskapsgymmet.

## FP48 – flerdelsformulering på fristående kort och avslöjande grafände (2026-10-14)

[Rapporter och jämförelser](FELRAPPORTER_2026-10-14_1634.md). Fy1 3.192,
3.197 och 3.386 visar hur pluralinledning, ”vart och ett av slutvärdena”
och byte från partikel till bil följer med trots att kortets siffror är
kompletta. Granska också referensord och vilket föremål en mening avser.
Fy1 3.143:s a–t-graf ska fortsätta streckad förbi 13 s; grafens slutpunkt
ska inte sammanfalla med det efterfrågade stoppet. Stopptiden beräknas från
arean, inte från accelerationens grafände. Tidigare numeriska rättningar
bevaras. Regression: tools/felrapporter-2026-10-14-1634.test.js i master och
motsvarande browser.js i Kunskapsgymmet.

## FP49 – modellbygge på delkort och rutinuppgifter felmärkta A (2026-10-14)

[Nivåbeslut och jämförelser](NIVAKALIBRERING_2026-10-14_1645.md), även som JSON.
Fy1 4.536 b och 4.533 är nivå 3 när retardationen ska härledas innan ett okänt
friktionstal bestäms. 4.669 b är nivå 4: tre krafter på B, rätt accelerationstecken;
att a-kortet är enklare ska inte styra b:s nivå. Givna mellanresultat ska fortfarande
vägas in. Ma2 3.487/488/489/491/492/497/498 har inte A-krav: poäng och E/C/A måste
ändras tillsammans med träningsnivån. Gör inte en rutinuppgift till A enbart
för att den har flera beräkningssteg. Ma2 3.531:s mått står vid AC i figuren.
Test: tools/nivakalibrering-2026-10-14-1645.browser.js i Kunskapsgymmet.

## KG07 – π och exakta uttryck utan algebrabibliotek (2026-10-14)

[Reproduktion, rättning och sex granskade uppgifter](FELRAPPORT_PI_2026-10-14_1905.md).
Mato2 #1.37 fick en textfallback när algebraisktLika avbröt vid saknat nerdamer.
Då godtogs pi/3 men inte π/3. Rena taluttryck ska normaliseras och jämföras
med den befintliga strikta talparsern även utan bibliotek; symboliska uttryck
behåller tidigare bibliotek/fallback. Ändra inte ett korrekt bankfacit för
att kringgå det. Testa själva π-knappen i rätt svarsfält och sätt biblioteket
uttryckligen undefined när frånvaro simuleras (delete kan misslyckas).
Tester: exakta-talsvar.test.js och pi-symbolrad-2026-10-14.browser.js i konsumenten.

## KG08 / FP50 – polär form, mobilinmatning och ordnade kvartilfält (2026-10-15)

[Rapporter, alla jämförelser och tester](FELRAPPORTER_2026-10-15_0945.md), även
som JSON med 16 ändrade bankposter. Mato2 4.117 b kräver stöd för både
trigonometrisk och Eulerform; det använda biblioteket gav fel tecken på
imaginärdelen vid en reproducerad negativ Eulerexponent. Formaten `polar` och
`polar_0_2pi` använder en avgränsad konstant komplexparser, oberoende av
biblioteket. Bevara positiva belopp och uttryckliga argumentintervall.
Mato2 4.09 c:s reella facit får inte ge numeriskt mobiltangentbord när ett
symboliskt svar begärs. Symbolraden ska finnas
även för manuella textområden. Ma2 4.296 b ska ha tydliga Q₁/Q₃-fält och
ritjämförelse först efter båda kvartilerna. Talet 8,5 i facit var korrekt.

Mato2 4.10:s cirkel måste vara ofylld även i spelIntro, vars SVG-attribut kan
ha annan ordning än i huvudtexten. Ändra semantiskt, inte bara genom en
ordningsberoende strängersättning. Små punktmarkörer behåller fyllning.
Fy1 3.298 visar båten som rektangel med pilarna fem respektive två rutor.
Tester: felrapporter-2026-10-15.test.js, polara-svar.test.js och motsvarande browserkontroll.


## FP51 – ofyllda cirkellinjer i samtliga banker (2026-10-15)

[Cirkelfigurer, inventering och exakt ändringslista](CIRKLAR_2026-10-15.md).
Följ upp KG08/FP50 även på enhetscirklar och liknande figurer. Ofylld
cirkellinje ska inte markera hela cirkelskivan. Äkta ytor får ha transparent
skuggning, medan små punktmarkörer, Venndiagram och fysiska föremål behåller
avsiktliga fyllningar. Kontrollera rekursivt huvudfråga, spelIntro, delkort
och facit, oberoende av SVG-attributens ordning. Tio ytterligare Mato2-poster
rättade; alla sju bankerna inventerade. Metadata, matematik och geometri
bevarade. Riktad SVG- och mobil/datorverifiering gav inga nya fynd.


## FP52 – lösningsgång försvinner på separata delkort (2026-10-15)

[Ma2 2.130 b och 80 jämförelser](MA2_LOSNINGSGANG_2026-10-15.md).
Ett fylligt huvudfacit garanterar inte ett pedagogiskt delkort: expandGameTask
väljer del.s före förälderns s. Ett explicit kortfacit med enbart rötter
ska kompletteras med metod och relevanta mellanled, inte bara få en
facit-stegvis-klass. Saknat del.s kan i stället visa hela huvudfacit och
avslöja andra delar (2.521). Varje kort ska ha sin egen fullständiga lösning.
Kontrollera s och samtliga spelDelar[i].s separat, inklusive faktisk
webbläsarvisning. 12 uppgifter rättade, 68 utan motsvarande brist;
matematiska svar och rättningsmetadata bevarade. 2.134 b:s missvisande
kommalista ersatt med entydiga separata rötter.


### FP52, fortsättning: andragradsfunktioner (2026-10-15)

[90 funktionsuppgifter granskade, 24 åtgärdade och 66 oförändrade](MA2_FUNKTIONSLOSNINGAR_2026-10-15.md).
27 saknade delkortsfacit ersatta med egna lösningar. Visa hur grafens
y-skärning bestämmer a (2.141 c/2.144/2.305), hur extremvärdet följer av
kvadraten och hur avläsning skiljer mellan x-koordinat, y-koordinat och
hela punkten. 2.238 ska bestämma tecknet på a innan punkten kallas minimum.
Bevara 2.146 b:s tidigare verifierade ekvationsformat och ordnade koordinater
i 2.141/2.146. Kontrollera formelns faktiska kanter på mobil; en klippt
KaTeX-bas behöver inte öka förälderns scrollWidth.


## ST03 – balanserade lektionsområden i Ma2c (2026-10-14)

[Beslut och verifiering](LEKTIONSOMRADEN_MA2C_2026-10-14.md). Användaren tyckte
att ST02 gav för många kort i 2c (57), att de gamla samlingskorten var för få
(22) och att en första version med 39 kort hade för få uppgifter per område.
Ma2c har nu 27 kort, ett per avsnitt i planeringen. Närliggande lektioner är
samlade, så de flesta kort har 55–130 träningskort och 4–8 delmoment.

Gruppernas inställningar:
- Nya grupper har `kurs:["2c"]`.
- `konjugat_kvadrering` gäller 2a/2b.
- 2c-gruppen `randvinkel_medelpunkt` är historisk.

ST01 i ny form: Randvinklar ligger med Yttervinkelsatsen, men aldrig i samma
kort som Kordasatsen. 2a/2b är oförändrade.

`hittaTraningskort()` måste hitta ensamma OMR-nycklar och grupper för andra
spår, så att äldre uppdrag fungerar. Ändra inte OMR eller familjer för
visningsgrupper.

Tester:
- lektionsomraden.test.js i båda repona,
- ma2c-geometri-omraden.test.js och lektionsomraden.browser.js i Kunskapsgymmet.

## FP53 – begärd uttrycksform, likhetstecken och namngivna delfält (2026-10-16)

[Alla 13 rapporter, 81 granskade uppgifter och kommentarsförslag](FELRAPPORTER_2026-10-16_0809.md),
även som JSON. 58 bankposter ändrade, 23 granskade utan motsvarande fel.

Ma2 2.241 ska uttryckligen begära **en enda logaritm**: ”förenkla” anger inte
varför 2lg3 skulle vara sämre än lg9. Formatet `en_logaritm` prövar både
ekvivalens och form, före generella numeriska genvägar. Bevara FP35:s
lg-/LaTeX-normalisering. I 2.572 och fem jämförelser används `faktoriserat`:
f(x)=, y= och enbart produkten godtas; utvecklat polynom ersätter inte den
begärda faktoriseringen. Rensa LaTeX-avgränsare **före** vänsterledet,
även när facit inte innehåller andra LaTeX-kommandon.

2.14 och fyra jämförelser får numeriska facit; = och ≈ får inte skilja
mellan rätt/fel på samma avrundade tal. Frågans precision styr toleransen.
3.202 a och andra koordinat-/storhetskort ska ha ordning och underetiketter
på delen själv, även när heluppgiften har a/b/c. Helvyn visar delens
fältetiketter. Neutrala ”Sidlängd”-fält passar oordnade sidlängder (2.73);
uttryckligt kortast→längst i 2.709 kräver däremot ordnad a-del.

Följ upp FP52 även när numerisk självrättning kompletteras med resonemang:
på ett fristående ordnat flersvarskort visar en ensam
`manuellKomplettering:true` hela kortfacit efter **första** rätta fältet.
Använd fältvis `[false, ..., true]` så att nästa tal inte avslöjas.
Verifierat i 3.412 c, 3.413 b, 3.515 b och 2.709 a.

Nivåbeslut: 2.32 är 5; 2.505 är 4. 2.620 c behålls på 5 men får given
linjeform och egen lösning. Omvandling av given standardavvikelse är
begreppsresonemang: 4.21/4.43/4.56 b är 4, enklare spridningsomvandlingar
är 3. Detta ändrar tidigare låg nivåbedömning, inte FP44:s korrekta
Sx-resultat. 2.484:s **reella** ska behållas. 4.107/4.226:s bokstäver
kopplas till kurvor med peklinjer, färg och linjetyp; deras tätheter har
samma totalarea. De tidigare korrekta svaren C respektive A bevaras.

Mät också `.katex-display .base` mot formelbehållaren: intern klippning
behöver inte öka sidans scrollWidth. 19 granskade lösningar fick kortare
rader efter en sådan reproduktion. Bevara den tidigare verifierade matematiken.

Tester: master `tools/felrapporter-2026-10-16.test.js`; konsument
`tools/felrapporter-2026-10-16.browser.py` (riktiga svarsfält och mobil/dator).

## FP54 – nästlade √-uttryck, exakt mobilsvar och rotmängder i Mato1 (2026-10-16)

[Rapporter kl. 19:19, 28 granskade ID:n och kommentarsförslag](FELRAPPORTER_2026-10-16_1919.md).
21 bankposter ändrade; ytterligare fyra rotuppgifter omfattas av parserfixen.
Tre jämförelser har inget motsvarande fel. JSON-loggen anger alla fält och verktyg.

Mato1 2.530:s två rötter ska vara en `mängd`, inte underförstått ordnade
`flera_delar`. Samma fel fanns i 2.531/2.416/2.576. Namngivna storheter
som x-värde/minimivärde i 2.826 behåller däremot ordning (FP53).
Tidsvariabeln måste stå i den självständiga frågan: minuter i 2.571/2.537,
timmar i 3.655, år i 2.321/3.656. 2.321 hade dessutom fel `rättSvar=6`:
ln(150/96)/0,08≈5,57859 ger **5,6 år** enligt frågans decimalprecision.

Ett numeriskt lagrat facit kan fortfarande tillåta ln2, √3 eller 11/3.
`sifferlage` ska därför få frågetexten, inte enbart facittypen. Exakt svar
kräver fullständigt mobiltangentbord. Bevara numerisk tolerans när både
exakt och avrundat svar tillåts. För tre decimaler används 0,0005 i de
granskade uppgifterna, så fel närliggande avrundning inte godtas. Enbart
exakt svar i 2.816 lagras däremot som ln2/ln3, inte avrundade rottal.

√x och √(x) fungerade redan i 2.212; det tidigare korrekta facit får inte
ändras därför att eleven skriver att roten ur generellt inte fungerar.
Den reproducerade bristen är √((x)): den gamla regexen tillät inga inre
parenteser. Normalisera √ framför en öppningsparentes till sqrt och låt
uttrycksparsern hantera den nästlade gruppen. Avvisa fortfarande ogiltig
syntax. Testa den **verkliga √-knappen**. Den rapporterade elevens exakta
historiska inmatning är okänd; ange denna begränsning i kommentaren.

Nivåer efter självständig analys: 2.530 C/3, 2.826 C/4; poäng uppdateras
tillsammans med nivå. 2.826/4.474 tillåter miniräknare eftersom frågan även
tillåter numeriska svar. Digital grafanalys i 2.321 kräver GeoGebra tillåtet.
De fem visuellt bekräftat klippta lösningarna får kortare rader, med
tidigare korrekt matematik och FP52:s förklaringar bevarade.

Tester: master `tools/felrapporter-2026-10-16-1919.test.js`; konsument
`tools/mato1-inmatning-2026-10-16.test.js` och
`tools/felrapporter-2026-10-16-1919.browser.py`.

## FP55 – uppgiftstrogna figurer, samtidig optimering och svarsprecision i Mato1 (2026-10-17)

[Rapporter kl. 19:17 och 71 manuellt granskade uppgifter](FELRAPPORTER_2026-10-17_1917.md).
62 bankposter ändras, med 47 omritade figurer. Av 27 rapporter ändras 26;
2.321 är redan rättad enligt FP54 och lämnas exakt oförändrad.

Återanvänd inte en generisk triangel eller tangentkurva till andra givna tal.
Konstruera figuren från sidlängder/vinklar respektive funktion och derivata.
Vinkeltext ska ligga inne vid rätt hörn; längder utanför rätt sida. Separera
figurens fyllningsopacitet från dess tydliga kontur. Studsbågar ska nå marken
mellan hoppen och följa den givna höjdkvoten. Kontrollera även färgen i den
riktiga appen: ärvd ljus currentColor på dess vita figuryta gör linjer osynliga.
De 47 nya figurerna har därför en egen mörk grundfärg.

4.257/4.260:s ursprungliga minimering är korrekt: alla olikheter gäller
samtidigt och origo bryter mot de positiva undre gränserna. Förtydliga
villkoren och skugga rätt område; ändra inte ≥ till > eller minimum till 0.
Minimivärdena är fortfarande 35,4 respektive 204. I 4.260 tillåts uttryckligen
bråkdelar av portioner, i enlighet med den ursprungliga kontinuerliga modellen.

2.317 hade däremot ett verkligt facitfel: frågan gäller x², men lösningen
använde x²+1. Tangenter genom (0, −4) ger a²=4 och tangentpunkterna
(−2, 4)/(2, 4). Digitalt ritande och tangentanalys i 2.316/2.317/2.318/2.349
ska tillåta GeoGebra och miniräknare. Generiska tidströskelledtrådar passar
inte parameterbeviset i 2.323.

En ensam svarsruta i 2.318 efterfrågar nu endast tangentekvationen, med
koefficienter till tre decimaler. 2.346 ska avrundas till 10,9; 10,8 är
avkortning och ska inte godkännas. Lagra fullprecisionsvärdet med tolerans
anpassad till den efterfrågade avrundningen, inte ett grovt mellanresultat.
Samma kontroll omfattar närliggande tids-, längd-, area- och vinkeluppgifter;
ange tidsenhet i den självständiga frågan och rätt enhet vid svarsfältet.

Fyra areaövningar får mellanvinklarna 50°/120°/40°/150° och 4.463 får 60°
för att minska upprepningen av 90°-fall. Fråga, figur, lösning, numeriskt mål,
miniräknare och nivå 2 samordnas; E-bedömning och poäng bevaras.
17 lösningar får kortare formelrader efter reproducerad intern KaTeX-klippning
på mobil, med matematik och pedagogiska förklaringar bevarade.

Tester: master `tools/felrapporter-2026-10-17.test.js`; konsument
`tools/felrapporter-2026-10-17.browser.cjs`. Webbläsaren provar riktiga
svarsfält och elev-/lärarvisning på mobil och dator, inklusive SVG-kontrast
och intern formelklippning. Tidigare FP53/FP54-regressioner ska fortsatt passera.

## FP56 – tre namngivna obekanta ska ha egna svarsfält (2026-10-18)

[Ma2 1.168 och 27 jämförelser](MA2_TRE_OBEKANTA_2026-10-18.md).
Tolv ekvationssystem hade ett uttrycksfält med facit som `(x,y,z)=(4,3,2)`.
Använd tre ordnade fält med etiketter x/y/z och exakt uttrycksrättning.
Eleven ska inte behöva gissa en sammansatt koordinatnotation. Facitens värden
är verifierade mot alla ekvationer och bevaras, även bråken i 1.65.
1.165/1.269 får också uttrycklig ordning för sina redan namngivna kategorier.
Nivå och verktygsval bevaras efter individuell kontroll.

Tester: master `tools/ma2-tre-obekanta-2026-10-18.test.js`; konsument
`tools/ma2-tre-obekanta-2026-10-18.browser.cjs` kontrollerar alla 14 kort
med korrekta och omkastade svar i riktig mobil-/datorvy (56 kontroller).

## FP57 – Mato1: fullständiga svar, definitionsvillkor och uppgiftstrogna figurer (2026-10-18)

[Mato1, första delomgången](MATO1_GRANSKNING_2026-10-18.md) ändrar 66 uppgifter.
Förkortning ger inte originaluttrycket ett värde i en förbjuden punkt (1.539).
När frågan begär både uttryck och definitionsvillkor ska båda få svarsfält
(1.43/48/53). En mängd förbjudna värden är oordnad även när huvudfältens
etiketter kräver ordning. Olikheter kräver hela lösningsmängden, inte en
trasig textrest (1.45). Kontinuitet behövs för slutsatsen att en värdemängd
fyller hela intervallet mellan minsta och största värdet (1.187).

Studsfigurer ska nå marken mellan varje båge och ha rätt höjdkvot.
En optimeringsfigur ska motsvara just frågans tillåtna område; en återanvänd
fyrhörning får inte illustrera en triangel eller en ren insättningsuppgift.
Öppna intervalls ändpunkter får inte behandlas som tillåtna extrempunkter.
Tids- och storhetsenheter måste finnas även när modellen ger ett rent tal.
Miniräknare tillåts när aritmetiken annars skymmer den avsedda metoden;
blandade delkort kan fortfarande ha skilda behörigheter (4.158 a/b).

Tester: `tools/mato1-granskning-2026-10-18.test.js` och konsumentens
`tools/mato1-granskning-2026-10-18.browser.cjs`. Hela banken är ännu inte
färdiggranskad; JSON-loggen skiljer lästa områden från ändrade uppgifter.

## FP58 – derivatafacit ska förklara regeln, inte bara återge svaret (2026-10-18)

[Mato1 derivata, delomgång 2](MATO1_DERIVATA_2026-10-18.md): 24 huvuduppgifter,
36 delkort med egna förklaringar. Ledtrådar om skalning av potensmodeller hör
inte hemma vid termvis derivering. Numeriska logaritmsvar kräver uttalad
precision, fullprecisionsmål och rätt tolerans. Avrundade mellanled får inte
skrivas som exakta likheter. En efterfrågad tolkning eller motivering måste
bedömas även om talet självrättas. Sekantpunkter måste ligga på den ritade
kurvan i samma koordinatsystem. 3.1079 varierar en exakt dubblett av 2.753.

Tester: `tools/mato1-derivata-2026-10-18.test.js` och konsumentens motsvarande
`.browser.cjs`. Tidigare korrekta svar och verktygsbeslut från FP54 bevaras.

## FP59 – enhet, precision och antal efterfrågade svar (2026-10-18)

[Fellogg 21:50](FELRAPPORTER_2026-10-18_2150.md): hastigheter behöver explicit
målenhet och precision. cm/min kan omvandlas till m/min; cm/s är något annat.
Exakta taluttryck och begärda närmevärden ska båda fungera. Två asymptoter
behöver två svarsfält även i fristående delkort. De Moivre-frågor anger
uttryckligen svarsform. Ma2 1.168 och 1.272 var redan korrekta i master.
Tester: `tools/felrapporter-2026-10-18-2150.test.js` och konsumentens browser-test.

## FP60 – grafavläsning ska bygga på elevens information (2026-10-18)

[Mato1 andraderivatan](MATO1_ANDRADERIVATA_2026-10-18.md): 37 uppgifter
granskade, 12 ändrade. Ett dolt funktionsuttryck får inte vara den enda
förklaringen till en grafavläsning. Ange konkreta intervall när frågan
efterfrågar dem, begränsa slutsatserna till synligt område och markera
avlästa gränser som ungefärliga. Ledtrådar ska stödja metoden utan att
avslöja antal eller färdig teckentabell. Dubbletten 3.241 varierar nu
resonemanget från maximum till minimum med positiv andraderivata.

Tester: `tools/mato1-andraderivata-2026-10-18.test.js` och konsumentens
motsvarande `.browser.cjs`. Numeriska svar och verktygsbeslut bevarade.

## FP61 – villkor för primitiva funktioner ska vara matematiskt möjliga (2026-10-19)

[Mato1 primitiva med villkor](MATO1_PRIMITIVA_VILLKOR_2026-10-19.md):
49 uppgifter i området och två följdfynd granskade, 19 ändrade. En kubik
på hela reella axeln har inget globalt minimum; 3.313 måste ange lokalt
minimum. Bilens avstånd från en linje kräver känd färdriktning, inte
bara fart och initialt avstånd (3.898/3.1014/3.1100).

Begärt exakt svar ska inte rättas med tolerans för avrundade decimaler
(3.1147). Begärda två decimaler använder fullprecisionsmål med halv
hundradels tolerans (3.1011). Integration med givet funktionsvärde behåller
uttrycksrättning: en felaktig integrationskonstant får inte godtas.
3.944 varierar framåträkning med bestämning av startvolymen.

Tester: `tools/mato1-primitiva-villkor-2026-10-19.test.js` och konsumentens
motsvarande `.browser.cjs`. Tidigare korrekta uttryck och verktygsval bevaras.

## FP62 – primitivkontrollen får inte tappa exponentialuttryckets variabel (2026-10-19)

[Mato1 primitiva, del 1](MATO1_PRIMITIVA_DEL1_2026-10-19.md): 25 uppgifter
granskade, 13 ändrade. Sex delkort får lösningar utöver slutsvaret.
Potensregel-ledtrådar ska inte användas för exponentialfunktioner.

Nerdamers simplify efter expand kunde felaktigt göra en x-beroende
exponentialdifferens konstant. Använd expand utan denna förenkling i
primitiv/primitiva. 3.16 b ska avvisa 3e^(2x)+K och godta 3e^(2x)/2+K.
Fri konstant krävs fortfarande när alla primitiva funktioner efterfrågas.
Kontrollera flera baser, negativa exponenter och blandade uttryck.

Skydd: konsumentens `tools/mato1-primitiva-del1-2026-10-19.browser.cjs`.

## FP63 – kontrolluppgifter ska ge en konkret fråga i träningskortet (2026-10-19)

[Fellogg 08:07](FELRAPPORTER_2026-10-19_0807.md): Mato2 4.179 a/b visade
redan det vänsterled som svarsrutan väntade sig. Läraruppgiftens kontroll av
likheten bevaras; träningskortet frågar efter utveckling av högerledet.
Använd förenklat_polynom så att den ursprungliga produkten inte kan kopieras
som ett godkänt svar. Lösning och ledtråd ska förklara multiplikationen.

Matematikens symbolrad kompletteras med i och e (rapport 4.144 a).
Testa klick i aktiv svarsruta och båda rotfälten, inte bara knappens HTML.
Bankens korrekta rotpar och tidigare polär-/π-rättning bevaras.

Skydd: konsumentens `tools/felrapporter-2026-10-19-0807.browser.cjs`.

## FP64 – radianenheter, uttalad precision och uppgiftsspecifik grafanalys (2026-10-19)

[Fellogg 20:44, 23 granskade uppgifter och alla kommentarsförslag](FELRAPPORTER_2026-10-19_2044.md).
Mato2 1.166:s matematiska facit π/6 var korrekt och vanliga π-skrivsätt
fungerade. Det reproducerade felet gällde utskriven radianenhet. Använd
`svarEnhet:"rad"` på rätt fält; normalisera radian/radianer till rad med
den befintliga enhetsrättningen. Ta inte bort enhetssuffix globalt och
godta inte grader, längdenheter eller rad/s i en radianomvandling.
Fem analoger rättas. Elevens historiska exakta inmatning är fortfarande okänd.

2.187:s precision är redan rättad i FP59 och ska bevaras. Sex jämförelser
får uttalad precision, fullprecisionsmål och relevanta enheter. Ett grovt
avrundat maskinfacit får inte underkänna mer noggranna eller exakta svar.
2.188 b ska själv härleda radiens ökning innan areans ökning beräknas.
2.237 får kortare formelrader efter reproducerad mobilklippning, med FP59:s
matematik och svarskontrakt bevarade.

2.420/421 frågar om x-koordinaten, inte en otydlig ”x-skärning”. Lösningen
ska använda f(x)=0 och rätt ekvation, inte asymptoternas generiska mall.
Rita grafer från faktiska funktioner. 2.407/408 förklarar sina egna
gränsbeteenden; orelaterad polynomdivision ska inte återinföras.
2.420/421 är E/nivå 2, 2.182 C/nivå 3. GeoGebra innebär fortsatt räknare;
1.27:s enkla exakta delar och numeriska d-del har olika verktygsbehov.

Skydd: master `tools/felrapporter-2026-10-19-2044.test.js`; konsumentens
motsvarande `.browser.cjs` provar faktiska svarsfält, π-knapp, mobil/dator
och båda apparnas figur- och formelvisning.

## FP65 – deriveringen måste visas; ingen dold avrundningsprecision (2026-10-19)

[Mato2 derivatavärden](MATO2_DERIVATAVARDEN_2026-10-19.md): sex granskade och
rättade uppgifter 2.417–419 och 2.423–425. En metodfras är inte en lösning:
visa den konkreta derivatan och insättningen. Beräkna med frågans verkliga
indata, inte ett tänkt exakt värde nära dess decimal. Skriv exponenter med
LaTeX-klamrar. Tangentfrågor ska namnge variabeln och dess värde.

Användarbeslut: utan angiven precision godtas korrekt avrundade numeriska
svar på elevens valda precision. Räkna avrundningen, vidga inte bara en
relativ tolerans. Bevara enhetskontroll, exakta heltal, formkrav och uttalad
precision. CLAUDE.md anger regeln. Noll ersätter inte ett litet icke-nollvärde.
Skydd: `tools/mato2-derivatavarden-2026-10-19.test.js` samt konsumentens
motsvarande `.browser.cjs` med positiva och negativa rättningsfall.

## FP66 – fristående förändringskort och facits egna avrundningar (2026-10-19)

[Mato2 hastigheter](MATO2_HASTIGHETER_2026-10-19.md): 2.125, 2.184 och 2.212
rättade; fem analoger kontrollerade utan ytterligare fel. Testa alltid det
avrundade svar som lösningen själv visar (28,1 s mot 28,125 s). Ett rent
numeriskt värde får inte kräva uttrycksformat när frågan inte begär exakt svar.

När b-kortet redan får volymökningen ska det inte också ärva a-kortets radie
och radiehastighet. Använd delens egen t och en figur med rätt radie. Bedöm
nivån för den faktiskt visade frågan. Härled mellanled i delens eget facit.
Dela upp enhetsmetadata per del; dA/ds har enheten längd, ds/dt längd/tid.
Kontrollera att radiepilar verkligen når kanten och etiketter inte ligger på
pil/ellips. Skydd: tools/mato2-hastigheter-2026-10-19.test.js samt konsumentens
motsvarande browserkontroll.

## FP67 – minimipunkt är ordnad, skärningsrötter är en mängd (2026-10-19)

[Mato2 extremvärden](MATO2_EXTREMVARDEN_2026-10-19.md): fem ändrade och en
oförändrad. 2.266:s minimipunkt använder märkta x/y-fält och ordnad struktur;
2.265/266/268:s skärningsrötter tillåter valfri ordning. Säg x-koordinater när
bara x söks. Lagra fullprecisionsvärden, även vid numerisk rotlösning, och
kontrollera originalekvationen. En stationär punkt behöver ett teckenargument
för att vara minimum. Visa metod för numeriska skärningar, inte bara svaren.

2.571/582 erbjuder decimalsvar och måste därför tillåta räknare. C/nivå 3
ersätter överdriven A/nivå 4. Grafer i lösningarna förklarar skärningar utan
att avslöja andra delars svar i frågan. Skydd: tools/mato2-extremvarden-2026-10-19.test.js
samt motsvarande browserkontroll i konsumentrepot.

## FP68 – numeriska extrempunkter ska inte lämnas utan självrättning (2026-10-19)

[Mato2 asymptoter](MATO2_ASYMPTOTER_2026-10-19.md): sex förbättrade uppgifter.
2.264/267 använder märkta ordnade fält för maximi- och minimipunktens x/y.
Lagra oavrundade koordinater; testa rotuttryck, tre decimaler och omkastade
punkter. Asymptotfält kan fråga efter a och g(x) i x=a och y=g(x), så eleven
inte måste gissa ett särskilt ekvationsformat. Förklara varför punkten är
maximum/minimum med teckenbyte. Fristående b-facit ska visa sin egen
funktionsomskrivning. Skiss/resonemang i 2.14/103 förblir lärarbedömt.
Ledtrådar om polynomdivision passar inte ln x eller produktregeln.
Skydd: tools/mato2-asymptoter-2026-10-19.test.js och konsumentens browserkontroll.

## FP69 – variation, sannolikhetsavrundning och energienheter (2026-10-20)

[Fellogg 07:03](FELRAPPORTER_2026-10-20_0703.md): sju rapporter åtgärdade
samt fem energianaloger. Variera faktiskt funktion/intervall när separata
ID:n visar samma matematiska fråga. Synka huvudtext, delkort, figur och mål.
3.116 a ger nu 26π/3; 3.77 använder en avtagande parabeltäthet.
3.450/508 normaliserar nya funktioner på intervall med undre gräns 1.

Energi från kW och timmar kräver kWh även i svarEnhet. Lagra full precision,
inte facits avrundade visning. Fri korrekt avrundning enligt FP65 gäller
också sannolikhetsformatet, inklusive andel/procent. Fel närliggande
avrundning och fel dimension ska avvisas. 3.132 a godtar 0,71 och 71 %.
Ma2 2.88 b har egen räknarspärr för att begreppet i den givna
kvadratkompletterade formen ska prövas. Kontrollera det faktiska kortet.

Skydd: master `tools/felrapporter-2026-10-20-0703.test.js` och konsumentens
motsvarande `.browser.cjs`.

## FP70 – en integral per delkort och synligt exaktkrav (2026-10-20)

[Fellogg 09:44](FELRAPPORTER_2026-10-20_0944.md): Matf1 3.322/323 ska tala
om en integral på varje fristående kort, även när hela läraruppgiften har
flera. Kontrollera både spelIntro och delens egen t, som ersätter introt.
3.322:s uttryckliga exaktkrav samordnas med uttrycksrättning utan gammal
numerisk tolerans: 1/3 ska fungera, 0,3333 ska underkännas.

Mato2 3.220 hade korrekt facit och redan ett exaktkrav. Flytta den viktiga
instruktionen före den stora figuren och ange exakt uttryck med π.
Behåll det korrekta värdet 128π/15. Fri avrundning utan precisionskrav
ska inte ta bort ett uttryckligt exaktkrav. Ersätt orelaterad malltext med
konkreta radier, tvärsnittsarea och integrationssteg.

Skydd: konsumentens `tools/felrapporter-2026-10-20-0944.browser.cjs`.

## FP71 – avrundat maskinfacit och klippt figurtext (2026-10-20)

[Fellogg 12:48](FELRAPPORTER_2026-10-20_1248.md): Matf1 3.44 lagrade 15,1
med tolerans 0,01 och underkände därför 15,08. Lagra 4,8π i full precision;
bevara FP65:s jämförelse på elevens valda precision. Samma fel rättas i
3.20 och 3.45. Ange rätt storhetsenhet i svarEnhet, inte bara i facit.

3.79:s etikett vid x=237 gick utanför SVG:ns högra kant. Flytta texten,
inte bara viewBox, och mät textens faktiska bounding box i appen.
Förtydliga om frågan söker negativ förändringshastighet eller positivt
minskningsbelopp; facit och rättningsmål måste följa samma tolkning.

Skydd: `tools/felrapporter-2026-10-20-1248.test.js` och konsumentens
motsvarande `.browser.cjs`, inklusive reproduktion från föregående bank.

## FP72 – primtecknet ska vara ett upphöjt matematiskt tecken (2026-10-20)

[Fellogg 13:05](FELRAPPORTER_2026-10-20_1305.md): Matf1 3.277 och sju
analoger använder f^{\prime} respektive A^{\prime} i stället för f\prime
på baslinjen. Kontrollera renderad KaTeX, inte bara att LaTeX saknar syntaxfel.
Endast formateringen ändras; tidigare matematik, variation och behörigheter
bevaras. Skydd: konsumentens `tools/felrapporter-2026-10-20-1305.browser.cjs`
samt befintliga `tools/felrapporter-2026-10-14.test.js` i master.


## FP73 – fria konstanter, enhetskontrakt och verklig variation i Matf1 (2026-10-21)

[23 rapporter, alla beslut och jämförelser](FELRAPPORTER_2026-10-21_0910.md),
med ändrade ID:n/fält i motsvarande JSON. Matf1 4.04/4.53/4.27 och 21
analoger använder `diffekv_losning`: samma affina lösningsfamilj, inte samma
namn eller ordning på två fria konstanter. C/D, A/B och C₁/C₂ stöds. Kontrollera
hela spannet i båda riktningar och den partikulära lösningen symboliskt;
fel exponent, beroende konstanter och fel partikulärterm får inte godtas.
4.102 är villkorsbestämd och ska fortsatt ha uttrycksformat med
e^(−2x)(2cos3x+4sin3x/3), aldrig två fria konstanter.

`diffekvation` används för 4.160/4.72/4.76/4.78 och jämför ekvationernas
residualer upp till en konstant icke-noll faktor. Flyttade termer godtas;
variabla faktorer kan lägga till lösningar och ska inte godtas. Den generella
uttrycksrättningen ändras inte. 3.03 och sex analoga obestämda integraler
använder `primitiva` och kräver en fri integrationskonstant oberoende av namn.

Användarbeslut: 4.106 och 4.386 behålls som markerad fördjupning i
Uppgiftslabbet men har spel:false och nivå 5. Återaktivera dem inte genom
heuristisk nivå- eller svarstypsrensning. 3.275 ger den primitiva funktionen
och standardgränsvärdet; inga sådana förkunskaper krävs längre i smyg.
4.134/4.172:s delkort är singular; 3.284 frågar konkret efter tangentens c.
3.60 har explicit konvergensval och 4.46 säger ja/nej. Mängdklamrar finns i
symbolraden och Venn-etiketter ligger inne i cirklarna.

Svarsenheter förtydligade i Matf1 och Mato2:s förändringshastigheter.
Fullprecisionsmål plus FP64:s precisionsjämförelse används i berörda
Matf1-kort utan angivet avrundningskrav. Återinför inte avrundade facitmål
eller breda toleranser. Explicit precision/exakthet i andra kort kvarstår.

FP38:s urvalsprincip kompletteras: karensen är nu ett helt varv av det
aktuella urvalet (fortsatt tak 250), så att kort inte blir färska för tidigt
mellan två pass. Felsvarskö och balanserad repetition när området är uttömt
bevaras. Nya 3.330–339 och 4.569–576 ger 16 spelbara kort i vardera av de två
rapporterade områdena. 3.212/3.227:s uppgift/facit är oförändrade och korrekta.
3.277 är oförändrad efter FP72.

Skydd: master tools/felrapporter-2026-10-21-0910.test.js; konsument
tools/passvariation-2026-10-21.test.js och
tools/felrapporter-2026-10-21-0910.browser.cjs. Tidigare tester kvarstår.

## FP74 – verifiera versalrapporter före extra normalisering (2026-10-21)

[Ma1 1.902 och fem jämförelser](FELRAPPORTER_2026-10-21_1113.md): 6X+4 godtas
redan som 6x+4 i förenklat_polynom. Samma gäller 1.11/18/26/27/70.
Ändra inte facit eller parser utifrån en kommentar om stort X utan att
reproducera felet. Testa faktisk inmatning och bevara kravet på förenklad form.
Elevens historiska fullständiga inmatning är okänd. Sex granskade, inga
innehållsändringar. Skydd: konsumentens tools/felrapporter-2026-10-21-1113.browser.cjs.

## FP75 – fysikens svarsinstruktioner, mätarscheman och beständiga enheter

2026-10-21: Se `GRANSKNING_2026-10-21_1300.md` och fullständig före/efter-lista
`FYSIK_SVARSINSTRUKTIONER_2026-10-21.json`. Svarsinstruktioner ska stå i
parentes efter frågan, även på egna delkort. Bevara fysikens nödvändiga
förutsättningar. Kopplingsfrågorna fy1 8.382/8.383 har nu schemaalternativ
A–C. Återställ inte till enbart textalternativ. Matf1 3.303/3.308 behöver
explicit mörka färger och vit bakgrund för kontrast även i mörkt läge.
Enhet ska synas ovanför svarsfältet, inte enbart i en platshållare som
försvinner när eleven skriver. Fullprecision i maskinfacit ska hållas skild
från det avrundade elevfacit. Regression: `tools/felrapporter-2026-10-21-1300.test.js`
och konsumentens motsvarande browsertest.

## FP76 – variation i densitet utan fler likadana insättningsuppgifter

2026-10-21: `FYSIK1_DENSITET_2026-10-21.md` dokumenterar nya fy1 2.327–2.334
och jämförelsegranskning av 2.284/285/287/190/194. Skilj på materialets densitet,
hela föremålets medeldensitet och uppmätt densitet vid luftbubblor. Mätglasets
nivåökning räknar undanträngd volym; vågens massa kan inkludera behållaren.
Lägg inte till rena talvarianter när området redan har många rutinuppgifter.
Samband mellan massa, hålrum, kompression och mätfel ger mer varierad träning.
Skydd: `tools/fysik1-densitet-2026-10-21.test.js` och motsvarande browsertest.

I samma omgång rättades fullprecision/tolerans i fy1 2.176–2.179, 2.190
och 2.194. 2.190 reproducerade underkännande av ett korrekt oavrundat
beräkningsuttryck. Behåll fullvärdet i maskinfacit och frågans noggrannhet
i toleransen; huvudfacit ska inte använda avrundade mellanled som exakta.

## FP77 – positionsändring, total sträcka och total tid

2026-10-21: `FYSIK1_MEDELHASTIGHET_2026-10-21.md` dokumenterar nya fy1
2.335–2.342 samt granskning av 3.102/126/259/260/262. En position skild från
noll är inte en färdad sträcka. Medelhastighet använder förflyttning;
medelfart använder hela tillryggalagda sträckan. Pauser ingår i hela tiden.
I 2.338 begärs en decimal uttryckligen för att särskilja korrekt svar 1,6
från 2 m/s, vilket annars både är en tillåten grov avrundning och resultatet
av att glömma pausen. Behåll fri avrundning i frågor utan precisionskrav.
Mätnoggrannhet hoppas över i denna utbyggnad enligt användarens beslut.
Skydd: `tools/fysik1-medelhastighet-2026-10-21.test.js` och konsumentens
motsvarande browsertest.

## FP78 – accelerationens tecken, graflutning och ikappkörning

2026-10-21: Nya fy1 3.440–3.448, med kontroll av 3.190/191/194/270/279,
dokumenteras i `FYSIK1_ACCELERATION_2026-10-21.md`. Positiv acceleration kan
minska farten när hastigheten är negativ. Högre hastighet i ett v-t-diagram
innebär inte större lutning. Vid ikappkörning ska positioner jämföras;
hastighetslikhet räcker inte. Ange vald positiv riktning när tecken behövs.
Förklara skillnaden mellan acceleration och retardationens storlek utan att
likställa negativa svar med fel när frågan faktiskt gäller acceleration.
Skydd: `tools/fysik1-acceleration-2026-10-21.test.js` och konsumentens
motsvarande browsertest.

## FP79 – position, sträcka och tangent i läge–tid-diagram

2026-10-21: Nya fy1 3.449–3.454 dokumenteras i
`FYSIK1_ST_DIAGRAM_2026-10-21.md`. Skilj position från körd sträcka.
Position noll betyder inte stillastående och negativ position betyder inte
negativ hastighet. Summera delsträckornas positiva längder vid vändning.
Momentanhastighet avläses från tangentens lutning, inte sekanten från start.
Utritad tangent och tydliga rutnät gör uppgiften självständig i Kunskapsgymmet.
Skydd: `tools/fysik1-st-diagram-2026-10-21.test.js` och motsvarande browsertest.

## FP80 – arean under accelerationsgrafen är en hastighetsändring

2026-10-21: Nya fy1 3.455–3.460 dokumenteras i
`FYSIK1_AT_DIAGRAM_2026-10-21.md`. Lägg till starthastigheten när arean
under a-t-grafen har beräknats. Noll acceleration betyder konstant hastighet,
inte nödvändigtvis vila. Riktningsbyte sker när hastigheten passerar noll.
Vid sträckberäkning i flera intervall ska föregående sluthastighet bli nästa
starthastighet; visa även delsträckorna i lösningen. Testa teckenfel och
förväxling mellan acceleration, hastighetsändring och sträcka.
Skydd: `tools/fysik1-at-diagram-2026-10-21.test.js` och motsvarande browsertest.

## FP81 – vektorskillnad och kompenserad ström

2026-10-21: Nya fy1 3.461–3.464 dokumenteras i
`FYSIK1_VEKTORER_2026-10-21.md`. Hastighetsändring är skillnaden mellan
hastighetsvektorer, inte alltid skillnaden mellan farter. Vid relativ rörelse
ska referensen anges tydligt: golv, band respektive vatten. En båts fart
relativt vattnet är inte farten tvärs över ån när strömmen kompenseras.
Visa riktningar med tydliga pilar och låt komponentförhållanden stämma i figuren.
Skydd: `tools/fysik1-vektorer-2026-10-21.test.js` och motsvarande browsertest.

## FP82 – mäta med multimeter

2026-10-21: Det nya området `multimeter` i kap 8 och fy1 8.530–8.549
dokumenteras i `FYSIK1_MULTIMETER_2026-10-21.md`. Mätaren följer Mollic MS8201:
COM alltid, µA mA V Ω Hz högst 400 mA och 10A för större strömmar, med områdena
4000 µA, 400 mA och 10 A. När frågan ber om den noggrannaste mätningen är det
minsta område som räcker rätt, och ett större område som fungerar är fel.
Vredet får inte visa svaret i uttags- eller lägesfrågor.
Amperemetern kopplas i serie och voltmetern parallellt. Resistans mäts utan
spänningskälla.
Skydd: `tools/fysik1-multimeter-2026-10-21.test.js`.

## FP83 – figurer utan bredd blir för stora

2026-10-21: Användaren påpekade att flera äldre figurer, till exempel fy1 8.383,
var väldigt stora. Orsaken var inbäddade SVG utan width-attribut och utan
width/max-width i style. De fyller hela uppgiftens bredd, cirka 880 px på dator,
och tre scheman i samma uppgift blev mycket höga.

Åtgärden är deterministisk. Varje sådan SVG fick
`style="width:100%;max-width:<viewBox-bredd>px"`, och inget annat ändrades.
Det gällde 59 figurer i 52 uppgifter i fy1 (bland annat 8.382, 8.383, 2.321–2.342,
3.440–3.452, 9.7, 9.96 och 9.301), 1 i matf1 (3.308) och 14 i mato2
(2.14, 2.125, 2.184 och 2.264–2.268).

fy2 2.12 och 2.13 hade en uttrycklig storlek på 380×801 respektive 380×886 px. De
krymptes till 260 px bredd, med höjden i samma proportion, så att skalan
fortfarande är läsbar.

Breda diagram med avsiktlig maxbredd på 640–700 px och rimlig höjd lämnades orörda.
Nya figurer ska alltid ha en bredd eller maxbredd.
Skydd: `tools/svg-bredd-2026-10-21.test.js`.

### FP82, fortsättning: begrepp och sladdfärg (2026-10-21)

Området Mäta med multimeter (8.530–8.565) har gemensamma regler. Alla uppgifter
utgår från samma strömtyp, så DC/AC, likström, likspänning, växelström och
växelspänning används inte i elevinnehållet eller i multimeterfiguren.
Sladdfärg får inte avgöra rätt eller fel; beskriv uttagen. Den gamla 8.541 om
växelspänning är ersatt av en uppgift om att byta från strömmätning till
spänningsmätning. Skydd: sista testet i `tools/fysik1-multimeter-2026-10-21.test.js`.

## FP84 – synlig alternativordning, metodledningar och kraftmodeller

2026-10-21 17:41: se `FELRAPPORTER_2026-10-21_1741.md` och JSON-listan
med samtliga granskade, ändrade och oförändrade ID:n samt kommentarsförslag.

- Skilj råbankens ordning från elevens visade ordning. Kunskapsgymmets
  `altOrdna` blandar redan klickbara alternativ och `altLista` håller ordningen
  stabil under kortet. Uppgiftslabbet använder grundordningen i export.
  Variera även denna vid konstruktion. Rätt/fel och kommentarer måste följa
  hela alternativobjektet. Ändra aldrig A/B-beteckningar i en figur enbart
  genom att flytta bokstäver i facit. Fy1 8.559 har nu även 4000 µA som val.
- Figurer ska visa uppgiftens situation, inte ge bort metoden. Matf1
  1.137/1.40/1.73 visar bokstäverna utan upprepningsantal. 1.152 visar
  likvärdiga platser utan fixerad person. Förklaringen hör hemma i facit.
- En negativ laddning ger inte ensam en kraftriktning; fältets riktning behövs.
  Fy2 3.346 visar fält nedåt och räknar med elektrisk kraft uppåt minus tyngd.
  Återinför inte den gamla modellen med outtalat försumbar tyngdkraft.
- Kopiera inte "bortse från tyngdkraften på elektroner och protoner" till en
  svävande oljedroppe. Fy2 3.353/3.354 behöver droppens tyngd i kraftbalansen.
  Ett fristående kort med ett nytt avrundat mellanresultat måste räknas från
  just detta värde (FP13), eller ges fullständiga ursprungsdata som nu i
  3.354 b. En bred tolerans får inte dölja två olika fysikaliska mål.
- Vanliga tabellkonstanter verifieras med separata beräknade `svarTabell`,
  inte generell extra tolerans (FP34/FP64). Både fullprecisionssvar och
  rimliga avrundningar testas genom den faktiska konsumenten.
- Matf1 4.30/4.153 följer tidigare avgränsning i FP73: extra fördjupning,
  nivå 5 och `spel:false`. Markera även närliggande resonansuppgifter tydligt.
  Ämnesplanen omfattar enklare linjära differentialekvationer av första och
  andra ordningen; kalla inte hela området högskoleinnehåll. Fysikens
  kondensatorfråga 3.121 har korrekt facit; avsaknad av uttryckligt omnämnande
  i ämnesplanen räcker inte för att massradera tillämpningsuppgifter.

Skydd: master `tools/felrapporter-2026-10-21-1741.test.js`, tidigare
multimetertester och konsumentens motsvarande `.browser.cjs`.

### FP82/FP84, fortsättning: rimliga felkopplingar (2026-10-21 18:13)

Alla 36 multimeterkort granskade; se
`MULTIMETER_INKOPPLING_2026-10-21_1813.md` och JSON-listan. Nya beslut:

- Frågan om **hur** mätaren ska kopplas ska inte redan säga att kretsen måste
  brytas. Blanda serie/parallellt och rätt/fel komponent eller gren i alternativen.
  Låt även rätt uttag och rätt område förekomma med fel inkoppling, exempelvis
  i 8.548/8.564. Felalternativ får inte alltid ha flera uppenbara fel samtidigt.
- Hela strömmen kan mätas efter att grenarna gått ihop, inte bara före
  förgreningen. 8.553 visar detta. En mätning över en annan parallellgren kan
  ge samma spänning och får inte automatiskt märkas fel.
- Variera själva schemat: lampornas placering, gemensamt motstånd före grenar,
  antal grenar och mätpunkt på återledningen. Flytta med etiketter, alternativ
  och facit. Ingen etikett ska ligga på en ledning. 8.543 behåller sitt innehåll.
- 8.554 har fyra bilder (A/V i serie/parallellt), med Bild B fortsatt rätt.
  Bildbokstaven ska följa bilden även när knappordningen blandas.
- 8.542/8.550 är nu nivå 2 efter omarbetning; 8.539 sänks till 2 och 8.548
  till 3. Flera raka val är inte automatiskt nivå 4.
- 10 A kan fungera för mindre strömmar med sämre upplösning; undvik absoluta
  påståenden att det endast går över 400 mA. OL på 4000 µA ger bara en undre
  gräns. 8.540 anger därför även ström under 100 mA när 400 mA ska väljas.

Skydd: `tools/multimeter-inkoppling-2026-10-21.test.js`, uppdaterade
`tools/fysik1-multimeter-2026-10-21.test.js` och konsumentens motsvarande
browsertest (alla kort och varje felalternativ på mobil/dator).

### FP82/FP84, fortsättning: ”det spelar ingen roll” och likvärdiga mätpunkter (2026-10-21 18:36)

Se `MULTIMETER_VARIATION_2026-10-21_1836.md` och JSON-listan med samtliga
18 manuellt granskade/konstruerade ID:n, ändringar och kommentarsförslag.

- I 8.542/8.545/8.552/8.553 finns det preciserade felalternativet ”Det spelar
  ingen roll: bryt vid P, Q eller R.” P/Q/R mäter inte alla samma ström i dessa
  förgrenade kretsar. Beskriv vad punkterna mäter; påstå inte att två
  parallellgrenars strömmar alltid måste vara olika.
- Använd inte formuleringen som ett automatiskt felalternativ. I nya 8.566
  är P/Q/R likvärdiga i en seriekrets. I 8.568 ger de tre angivna
  spänningsparen samma mätning över parallellgrenarna. ”Vilka punkter som
  helst” vore ett annat och felaktigt påstående.
- Åtta nya kort 8.566–8.573: serie med motor, motorgren, likvärdiga
  spänningspar, tre seriemotstånd, totalström före/efter grenar, fyra
  bildalternativ, öppen motorgren och två samtidiga mätare. Varje kort har
  egen figur, självständig text, förklarande facit och alternativa kopplingar.
- 8.570: P och S mäter totalström. 8.572: med öppen motorgren mäter P och Q
  lampström medan R ger noll. Bedöm aktuell topologi och brytarläge.
- 8.571: Bild C är rätt spänningsmätning över R2. Rätt knapp måste följa
  bilden när alternativordningen blandas. 8.573 kräver både amperemeter i
  serie och voltmeter över rätt del av kretsen.

Skydd: det utökade `tools/multimeter-inkoppling-2026-10-21.test.js` och
konsumentens motsvarande browsertest (44 kort, 334 svarskontroller, 88 vyer).

## FP85 – medicinska bilder, pulsantal och motsatta tidskrav

2026-10-21: åtta nya fy1 9.436–9.443 i `medicinska_metoder`, se
`FYSIK1_MEDICINSKA_METODER_2026-10-21.md` med fullständig ID-lista och
kommentarsförslag. 13 → 21 huvuduppgifter, figurer 1 → 9.

Skilj yttre röntgenkälla från spårämne i kroppen; minskad detektorsignal från
kvarvarande andel; absorberad energi från dos per kilogram; registrerade
pulser från aktivitet. Bakgrund dras från samma mättid. En lämplig
halveringstid måste kunna uppfylla både tidigt och sent aktivitetskrav.
Pröva båda, som i 9.443. 9.438 anger dosbidrag i tumören utan att påstå att
annan vävnad slipper strålning. Pulsantalet i 9.441 är diskret och exakt
beräknat från de givna värdena (`antal_satt`). Nivå 1 innehåller raka
avläsningar och ett direkt samband; de två tidskraven i 9.443 är nivå 3.

Skydd: `tools/fysik1-medicinska-metoder-2026-10-21.test.js`, utökat äldre
partiklar/medicin-test och konsumentens `fysik1-kompletteringar-2026-10-21.browser.cjs medicin`.

## FP86 – neutral är inte samma sak som elementär eller sin egen antipartikel

2026-10-21: Standardmodellen 16 → 24 uppgifter, 0 → 8 figurer.
Se `FYSIK1_STANDARDMODELLEN_2026-10-21.md` och JSON för alla 16 granskade,
7 reviderade och 8 nya ID:n samt kommentarsförslag.

Neutronen är neutral men består av kvarkar; antineutronen är också neutral
men består av antikvarkar. Summera varje laddning, inklusive avgivna
leptoner vid betaomvandling. Beta-plus med proton till neutron ska gälla
proton i en kärna, inte fri proton. Atommodellers markeringar måste skilja
elektron, proton, kärna och hel atom. Räkna inte elektroner som kvarkar.

Standardladdningarna hos u/d och deras antikvarkar hör till formelsamling
och facit, inte till frågetext. Ekvationen i ett facit måste ändå förklaras:
ange vad termerna står för (9.329), inte bara algebra utan fysikalisk koppling.
Skydd: `fysik1-standardmodellen-2026-10-21.test.js`, partiklar/medicin-testet
och konsumentens kompletteringsprov med argument `standard`.

## FP87 – rutinvariation är mer än nya tal eller nya maskinnamn

2026-10-21: användaren ber att lämna återstående kärn-/partikeldelar och
komplettera andra rutinområden med variation. Effekt 110 → 116 uppgifter,
2 → 8 figurer. Nya 5.623–5.628, se fullständig ID-/kommentarslista i
`FYSIK1_RUTINVARIATION_EFFEKT_2026-10-21.md` och JSON.

Variera representation (diagram, tabell, energiflöde, instrumentavläsning),
frågans riktning (effekt/kraft/energi) och faktisk tankegång, inte bara siffror.
Enkla nivåer får fortfarande ha figur. Fler textkloner behövs inte bara för
att en familj har många uppgifter. I facit: visa kJ→J och min→h när det behövs,
varje tidsdel och skillnaden mellan två mätarställningar.

Pilspetsen i en SVG avgör riktningen, inte banans start-/slutordning.
Vid positiv effekt från en vinsch längs rörelsen ska kraft och fart peka
åt samma håll (5.627). Kontrollera visuellt och håll regression för spetsen.
Skydd: effektvariationstestet, utökat äldre effekttest och konsumentens
kompletteringsprov med argument `effekt`.

## FP87 – rutinvariation är mer än nya tal eller nya maskinnamn

2026-10-21: användaren ber att lämna återstående kärn-/partikeldelar och
komplettera andra rutinområden med variation. Effekt 110 → 116 uppgifter,
2 → 8 figurer. Nya 5.623–5.628, se fullständig ID-/kommentarslista i
`FYSIK1_RUTINVARIATION_EFFEKT_2026-10-21.md` och JSON.

Variera representation (diagram, tabell, energiflöde, instrumentavläsning),
frågans riktning (effekt/kraft/energi) och faktisk tankegång, inte bara siffror.
Enkla nivåer får fortfarande ha figur. Fler textkloner behövs inte bara för
att en familj har många uppgifter. I facit: visa kJ→J och min→h när det behövs,
varje tidsdel och skillnaden mellan två mätarställningar.

Pilspetsen i en SVG avgör riktningen, inte banans start-/slutordning.
Vid positiv effekt från en vinsch längs rörelsen ska kraft och fart peka
åt samma håll (5.627). Kontrollera visuellt och håll regression för spetsen.
Skydd: effektvariationstestet, utökat äldre effekttest och konsumentens
kompletteringsprov med argument `effekt`.


### FP87, komplettering – ström, tabellintervall och korta signaler

Sex nya 8.574–8.579: ström 31 → 37 uppgifter, 4 → 10 figurer.
Se `FYSIK1_RUTINVARIATION_STROM_2026-10-21.md`/JSON för alla nya,
alla sex granskade jämförelse-ID:n och färdiga kommentarsförslag.

För sammanlagd laddning ska ett valt intervall använda skillnader i både
laddning och tid (8.575). Vid korta signaler kräver medelström hela
periodens tid, även den strömlösa delen (8.578). Vid förgrening måste
pilar och beräkning ha samma in-/utströmmar. Diagram för konstant ström
ska särskilja rak Q-t-linje från böjda eller knäckta grafer (8.579).
Axlar och skala måste räcka för den avläsning som efterfrågas.
Skydd: strömvariationstestet och konsumentens kompletteringsprov `strom`.

## FP84 – påfyllnad i Ma2 inom ämnesplanen

2026-10-21: Ma2 1.675–1.683 (grafisk lösning) och 4.384–4.395 (standardavvikelse)
dokumenteras i `MA2_PAFYLLNAD_2026-10-21.md`.

Innan en uppgift läggs till ska innehållet stämmas av mot Gy25-ämnesplanens
centrala innehåll för nivån, och nya uppgifter ska bara läggas i befintliga
områden. Tabeller och diagram som eget innehåll finns inte på nivå 2, så det
området byggs inte ut.

Standardavvikelse:

- Räkna aldrig Sx för hand. Datauppgifter har GeoGebra påslaget, och lösningen
  hänvisar till Sx i statistikverktyget, aldrig till SD(), som ger σ.
- Teori- och diagramuppgifter får sakna GeoGebra.
- Välj data så att antal-inom-intervall-svar inte hamnar nära en intervallgräns.

Skydd: `tools/ma2-pafyllnad-2026-10-21.test.js`.

### FP84, fortsättning: ombyggda upprepningar (2026-10-21)

Ma2 4.14, 4.65, 4.102, 4.114, 4.173, 4.174, 4.195, 4.201, 4.211, 4.212,
4.213, 4.235 och 4.236 är ombyggda på plats, med bevarade ID:n, `kurs` och
`familjTidigare`. De gamla versionerna finns i
`MA2_SX_OMBYGGDA_GAMLA_VERSIONER_2026-10-21.json`.

Bygg inte tillbaka fler omvandlingsuppgifter av typen "alla värden ökas med a".
Det finns tillräckligt med representanter för den typen.

En flervalsfråga om att välja det värde som ger störst eller minst Sx måste ha
en tydlig marginal mellan alternativen. Kontrollera alla alternativ numeriskt.

## FP85 – tangensgrafer och deriverbarhet med figurer

2026-10-21: Ma4 2.605–2.612 (tan_kurvan) och Ma3c 3.1157–3.1164 (deriverbarhet)
dokumenteras i `MA3_MA4_FIGURER_2026-10-21.md`.

Tangensgrafer:

- Bryt kurvan vid asymptoterna, aldrig med en lodrät förbindelselinje, och streckmarkera asymptoterna.
- Gradetiketter på x-axeln.

Deriverbarhet:

- Hopp ritas med ofylld och ifylld ändpunkt.
- Pröva både värde och lutning i skarven.
- Kontinuitet räcker inte för deriverbarhet (|x|), och en lodrät tangent ger ingen derivata (∛x).

13 äldre uppgifter i området deriverbarhet handlar om extrempunkter. Flytta dem
inte utan användarens beslut, eftersom elevresultaten följer området.

Skydd: `tools/ma3-ma4-figurer-2026-10-21.test.js`.

## FP88 – golvimpulsens nivå och elektriska punkters verkliga anslutning

2026-10-21, rapport 21:14: se `FELRAPPORTER_FY1_2026-10-21_2114.md`/JSON
för alla 12 granskade ID:n, två åtgärdade uppgifter, tio jämförelser utan fel
och färdiga kommentarsförslag.

5.386a behåller den fullständiga modellen (normalkraft och tyngdkraft), men
flyttas uttryckligen enligt användarens beslut till träningsnivå 5. B stannar
på 2. Ändra inte den tidigare riktiga golvimpulsen 9,00 Ns till nettoimpulsen
8,76 Ns utan att uttryckligen ändra modellen. Fristående b använder sina egna
9,00 Ns och ger 450 N. Kraftskiss och mellanled förklarar skillnaden; figurens
riktningar respektive skalning måste framgå. Befintliga tyngdkraftsregressioner
ska bevaras. Träningsnivå är separat från E/C/A-poäng.

8.150:s C var en lös punkt i figuren. Ny sluten krets förbinder B med C genom
ett motstånd och C med batteriets minuspol. Rita inte en ideal sladd mellan
punkter med olika givna potentialer. Att välja A som ny nollnivå ändrar
referensen i hela kretsen, inte ström eller spänningar. Varje elkort ska ha
figuren och egna namngivna, ordnade svarsfält vid flera potentialer.
Skydd: riktat rapporttest, äldre rörelsemängds-/elektricitetstest, konsumentens
delkortstest och webbläsartest med rapportens tidsstämpel 2114.


## FP89 – värmeöverföring genom flera representationer

2026-10-21: nya 7.225–7.230 kompletterar familjen Värmeledning och strålning
från 6 till 12. Se `FYSIK1_VARIATION_VARMEOVERFORING_2026-10-21.md`/JSON
för nya/granskade ID:n och kommentarsförslag. Inga äldre bankobjekt ändras.

Variera experiment, strömmande vatten, tomrum, avkylningsdiagram, reflekterad
energi och lika temperatur vid olika massa. I temperaturjämförelser ska
**ändringarna**, inte sluttemperaturerna, jämföras. Lika temperatur betyder
inte lika inre energi. Vakuum hindrar inte värmestrålning. Visa materialens
faktiska placering: stavar får inte se ut att gå genom kärlväggen.
Giltiga vardagsord som "dubbelt" ska godtas via `multipel` när en faktor söks.
Skydd: värmeöverföringstestet, äldre värmetestet och konsumentens
`fysik1-kompletteringar-2026-10-21.browser.cjs varme`.


## FP90 – variation i tyngdkraft utan att blanda kraft och hastighet

2026-10-21: nya 4.758–4.763 ger 25 spelbara tyngdkraftsfrågor (tidigare 19),
27 huvuduppgifter totalt och sju med figur. Fullständiga ID-/kommentarslistor
finns i `FYSIK1_VARIATION_TYNGDKRAFT_2026-10-21.md`/JSON. Listan över områden
under 25 är uppdaterad; samma spelräknemetod måste användas där.

Variera kraftbilder, diagram, mätningar och jämförelser. Gör inte bara fler
texter med given massa/g. Standardkonstanter hör till formelsamlingen, men
nödvändiga experimentvärden på modellplaneter får finnas i diagram.

Kraftpilar och hastighetspilar måste skiljas åt i frågan. Noll hastighet
innebär inte noll tyngdkraft. Större tyngdkraft på en större massa innebär
inte automatiskt större fallacceleration. När pilar kvantitativt jämför
krafter ska längdförhållandet stämma (4.762: 3:1).
Skydd: tyngdkraftsvariationstestet, utökat kapitel 4-test och konsumentens
`fysik1-kompletteringar-2026-10-21.browser.cjs tyngd`.

## FP91 – importerade kopplingsblad: lös om facit och namnge komponenterna

2026-10-22: användarens två blad med enkla kopplingar ger 24 importerade
frågor och 16 varianter, **8.580–8.619**. Se
[FYSIK1_ENKLA_KOPPLINGAR_2026-10-22.md](FYSIK1_ENKLA_KOPPLINGAR_2026-10-22.md)
och motsvarande JSON för alla ID:n, källmappning, rättningar och
kommentarsförslag. Inga äldre bankobjekt ändras.

- Originalfacit är inte en verifierad beräkning: I 3b ger 30,0 W, I 5a
  ger 13,38 mW och II 6a ger 7,5 Ω när lampan har effekten 10 W.
  Bevara dessa omräknade svar; återinför inte 30,3 W, 1,33 mW eller 22,5 Ω.
- ”En av komponenterna” med känd effekt/spänning kan ge olika svar beroende
  på vilken komponent som avses. Här får komponenten ett tydligt namn och
  det andra fallet en egen fråga (8.604–8.607). Byt aldrig plats på U₁/U₂
  när den kända resistansen byter komponent.
- En serieresistor använder samma ström som lampan men **sin egen**
  spänning/effekt. En lampas märkeffekt gäller när den får märkspänningen.
  Visa den kopplingen i lösningen utan att ge färdiga formler i frågan.
- Voltmetergrenen ansluts över rätt komponent(er). Totalamperemetern ska
  ligga före förgreningen; ledningen måste avbrytas vid mätarsymbolen.
  Ingen genomgående ledning får kortsluta mätare, resistor eller batteri.
- Använd två namngivna, ordnade fält när två komponentstorheter efterfrågas.
  Pröva även omkastade svar. Bevara tillräcklig precision i mellanled och
  följ den avrundning som faktiskt står i slutet av frågan.

Skydd: master `tools/fysik1-enkla-kopplingar-2026-10-22.test.js` med
oberoende svarsberäkningar och ström-/effektbalans; konsumentens likadaterade
`.browser.cjs` prövar samtliga 40 kort och enheter på mobil/dator.

## FP92 – delkortens nivå, sammanhang och enhetsvisning

2026-10-22 12:24: `FELRAPPORTER_2026-10-22_1224.md` innehåller samtliga tio
rapportbeslut, följdgranskningar och färdiga kommentarer. Ma2 4.117 får
sammanhängande text; fy1 5.117, 5.97, 5.382 och 9.415 får tydligare frågor.
9.415 gäller fortfarande protoner, inte neutrala atomer i solens inre.
5.123a är nivå 4, 5.225a och 5.396 nivå 5; jämförelsen 5.395b nivå 4.
Detta är träningsnivåer, inte automatisk omräkning av E/C/A-poäng.
5.95a:s decimalregel togs bort särskilt efter rapporten i remote 6d9dcb3.
Kortet får två rekommenderade värdesiffror med den nya ±2-regeln.
Oavrundat facit 9427,2 J bevaras; 9,4·10³ J är rätt avrundning.

Enhetsförhandsvisningen ska skilja tal från enhetsbråk, skriva enhetsbokstäver
upprätt och visa multiplikation i kg·m/s. Algebra får inte bli enheter (1,5x).
Skydd: master `tools/felrapporter-2026-10-22.test.js`, befintliga fysiktester
och konsumentens `tools/felrapporter-2026-10-22.browser.cjs`.

## FP93 – värdesiffror med ±2, uttryckliga precisionskrav går före

Användarbeslut 2026-10-22, förtydligat i chatten: behåll äldre uttryckliga
decimal-/värdesifferkrav. Utan sådant krav rekommenderas minsta relevanta
mätprecision och korrekt avrundade svar med ±2 värdesiffror godtas, minst en.
Godta inte felavrundade värden genom att bara öka toleransen.

Granskad metadata `svarVardesiffror` och oavrundat maskinfacit krävs. Den nya
kontrollen ligger före den generella rättningen, även för enhetsalternativ
och separata delkort. Nya regeln får inte kringgås av en äldre bred tolerans.
Exakta antal, konstanter, figursiffror och andra delars uppgifter får inte
automatiskt styra precisionen. Skilj dessutom subtraktion av nära massor från
vanlig multiplikation av mätvärden. Heltalsnollor är tvetydiga; grundpotensform
och decimalnollor ger entydig precision.

Första införandet omfattar elva kort: fy1 2.2ab, 5.95a, 9.415ab samt fy2 1.2,
1.3ab, 1.4ab, 1.6. Övriga äldre fysikkort är **inte** färdigkalibrerade.
Alla beslut, ändrade mål och begränsningar finns i samma rapport som FP92.
Skydd: `tools/fysik-vardesiffror-2026-10-22.test.js` i Kunskapsgymmet,
masterrapportens test samt gemensamt browserprov. Äldre matematikrättning
och fysikkort med uttrycklig precision ska vara oförändrade.

Uppföljning 2026-10-22: se `FYSIK1_DENSITET_2026-10-22.md`. Fem äldre
avrundade maskinfacit rättas (2.18, 2.27, 2.274, 2.52, 2.54), med
bevarade uttryckliga precisionskrav. Ytterligare fem kort kalibreras för
±2: 2.26acd och 2.38ab. Skilj ren enhetsomvandling från mätberäkning.
Skydd: `tools/fysik1-densitet-2026-10-22.test.js` och konsumentens
likadaterade browserprov. Fyra jämförelseuppgifter lämnas oförändrade.

## Ma3-påfyllnad 2026-10-22 – grundbegrepp med flera representationer

Se `MA3_PAFYLLNAD_2026-10-22.md`: 1.862–1.873 och 2.1144–2.1149.
Skyddas av `tools/ma3-tangenter-2026-10-22.test.js`,
`tools/ma3-definition-2026-10-22.test.js`, `tools/ma3-polynom-2026-10-22.test.js`
och motsvarande browserprov i konsumenten.

- En tangent kan korsa kurvan: x³/4 har vågrät tangent i origo (1.865).
- Negativt h är tillåtet; h är en förändring, inte en x-koordinat.
- En differenskvot kan vara odefinierad vid h=0 men ha ett gränsvärde (2.1149).
- Ändligt många tabellvärden ger en uppskattning, inte ett bevis för derivatan.
- Gradtal bedöms efter förenkling; π är en tillåten polynomkoefficient.
- Konstanttermen är värdet vid x=0, även när den läses ur en tabell eller graf.
- Nya kort har miniräknare men behöver inte GeoGebra. Flera tankeled ligger
  på nivå 2 eller 3 även om slutberäkningen är enkel. De nya uppgifterna
  ersätter inga tidigare ID:n eller redaktionella beslut.

### Ma3-logaritmer: fortsättning 2026-10-22

Se `MA3_LOGARITMER_2026-10-22.md`, nya 2.1150–2.1157 och granskade
2.124, 2.129, 2.134, 2.413, 2.414, 2.816. I ln x=3 finns ingen exponentialterm
att först isolera; ledtråden ska koppla ln till potenser med basen e.
De fem förbättrade äldre faciten behåller rätt svar och visar sina egna
algebraiska övergångar. 2.816 behålls. När en enda logaritm uttryckligen
efterfrågas används `en_logaritm`, även för ln. Se FP53. Skydd:
`tools/ma3-logaritmer-2026-10-22.test.js` och konsumentens browserprov.

### Ma3-faktorisering: fortsättning 2026-10-22

Se `MA3_FAKTORISERING_2026-10-22.md`, nya 1.874–1.879. Areabilder ska
stämma med det algebraiska uttrycket och ha läsbara längdmarkeringar.
Faktorform kräver `faktoriserat`: omordnade faktorer och likvärdiga
teckenbyten godtas, medan en utvecklad summa inte uppfyller ett uttryckligt
krav på faktorform. Skydd: `tools/ma3-faktorisering-2026-10-22.test.js`
och konsumentens motsvarande browserprov. Äldre uppgifter är oförändrade.

### Ma3c – cosinussatsen och jämförbara figurer, 2026-10-23

Se `MA3_COSINUSSATSEN_2026-10-23.md`, nya 4.520–4.525. Figurer som
jämför sidlängder ska använda samma skala. Vid trubbig vinkel är cosinus
negativt; minustecknet i cosinussatsen ger då en positiv term.
Parallellogrammens två cosinussamband har motsatta cosinustermer och kan
adderas för att bestämma en okänd sida. Skydd: `tools/ma3-cosinussatsen-2026-10-23.test.js`
mäter också vinkelbågar, gemensam skala och diagonaler; konsumentens
browserprov kontrollerar svar, grader, avrundning och enbart spår 1c.

### Ma3c – sinussatsens vinkelpar och sammansatta problem, 2026-10-23

Se `MA3_SINUSSATSEN_2026-10-23.md`, nya 4.526–4.531. Varje sida ska
paras ihop med motstående vinkel, inte med en vinkel vid sidans ändpunkt.
Sidornas förhållande är förhållandet mellan sinusvärdena, inte mellan
vinklarna. En vinkelfördubbling ger därför inte automatiskt dubbla sidan.
Höjdproblem kan kräva sinussatsen följd av rätvinklig trigonometri; facit
ska visa båda sambanden och inte avrunda mellanresultatet. Skydd:
`tools/ma3-sinussatsen-2026-10-23.test.js` samt konsumentens browserprov.

### Ma3 – förändringskvoter med olika representationer, 2026-10-23

Se `MA3_ANDRINGSKVOTER_2026-10-23.md`, nya 2.1176–2.1184. Jämför
ändring per tidsenhet när mätperioderna är olika långa. Ett vanligt
medelvärde av två hastigheter gäller inte för olika långa perioder.
Negativ förändring ska ge negativ kvot; ett okänt slutvärde är inte samma
sak som själva ökningen. Förkortning med b−1 kräver b≠1; bevara villkoret
b>1 i 2.1184. Skydd: `tools/ma3-andringskvoter-2026-10-23.test.js` och
konsumentens motsvarande browserprov. Äldre uppgifter är oförändrade.

### Ma3 – skilj andraderivatans tecken från förstaderivatans, 2026-10-23

Se `MA3_ANDRADERIVATA_2026-10-23.md`, nya 3.1201–3.1206. En negativ
förstaderivata kan öka och då är andraderivatan positiv. f″>0 betyder
inte att f är växande. En vågrät f′-graf ger f″=0 även när grafens höjd
är negativ. Märk varje diagram med rätt funktion: f, f′ eller f″.
Skydd: `tools/ma3-andraderivata-2026-10-23.test.js` och konsumentens
motsvarande browserprov. Ingen äldre uppgift eller kalibrering ändrades.

### Rationella uttryck och svarsetiketter före förenklade polynom, 2026-10-22

Se `MA3_RATIONELLA_2026-10-22.md`: nya Mato1 1.880–1.887 samt fem
Ma1-jämförelser (1.08, 1.11, 1.18, 1.26, 1.67). `förenklat_polynom`
använder nu befintliga `hogerled` före sin strikta formkontroll, så att
y=3x och f(x)=3x godtas liksom 3x. Detta tar inte bort kravet på ett
färdigförenklat svar. Samlade termer, reducerade bråk och rätt variabel
krävs fortfarande. Skydd: konsumentens `tools/brakuttryck.test.js` och
`tools/ma3-rationella-2026-10-22.browser.cjs`, mastertest med samma datum.

### Ma3: exponentialfunktionens värde och derivata, 2026-10-22

Se `MA3_EXPONENTIAL_2026-10-22.md`, nya 2.1158–2.1164. Tabellen i 2.1158
visar punktvärden, inte jämnt fördelade x-värden. Diagrammet i 2.1164
visar f′ mot f och ska ha just dessa axelbeteckningar. En tillagd konstant
försvinner vid derivering: 4+3e²ˣ har f′=2(f−4), inte 2f. Behåll nivå 3
på detta mer krävande begreppskort. Skydd: `tools/ma3-exponential-2026-10-22.test.js`
och konsumentens motsvarande browserprov.

### Ma3c-areasatsen: påfyllnad 2026-10-22

Se `MA3_AREASATSEN_2026-10-22.md`, nya 4.512–4.519. Uppgifterna hör till
1c, inte 1b. Samma sidprodukt och supplementvinklar ger lika stor area;
större mellanliggande vinkel betyder inte alltid större area. Kontrollera
att en utritad trubbig vinkel och sidförhållandena följer uppgiftens givna
data. Skydd: `tools/ma3-areasatsen-2026-10-22.test.js` mäter polygonerna,
och konsumentens browserprov kontrollerar både svar och rätt kursspår.

### Ma3-deriveringsregler och signerade funktionsargument, 2026-10-22

Se `MA3_DERIVERINGSREGLER_2026-10-22.md`: nya 2.1165–2.1175 samt fem
äldre jämförelser 2.30, 2.34, 2.38, 2.142 och 2.177. Svarsetiketten
`f'(-2)=` ska fungera precis som `f'(2)=`; negativa argument får inte göra
ett korrekt tal fel. `hogerled` känner nu igen signerade numeriska
funktionsargument utan att godta godtyckliga ekvationsvänsterled.
Skydd: konsumentens `tools/funktionsvansterled-2026-10-22.test.js`,
`tools/brakuttryck.test.js` och derivataomgångens browserprov.
Samtliga fem äldre facit är oförändrade och kontrollerade; miniräknare
tillåts eftersom deriveringsmetoden fortfarande måste utföras av eleven.
Vid lika hastigheter ska sträckfunktionernas derivator jämföras, inte
deras värden. Dela inte bort en variabel innan dess möjliga nollvärde
kontrollerats. Nivå 3 ska kräva samband eller metodval, inte bara fler siffror.

### Fy2-astronomi: magnitudspråk och långa delkort, 2026-10-22

Se `FY2_ASTRONOMI_FELRAPPORTER_2026-10-22.md`: rapporterade 5.30, 5.35,
5.41, 5.42, 5.48 och jämförelser 5.31–5.34, 5.39. Skriv att magnituderna
gäller total strålning i stället för att kräva ordet ”bolometrisk”. Ta inte
bort detta fysikaliska villkor när magnitud används för total effekt.
Fotonantal per sekund följer mottagen effekt dividerad med fotonenergi;
det är ingen separat ”enfärgsformel”. Fristående delkort behöver hela
lösningen från sina egna givna data. 5.42 f och de långa kedjorna ligger
på nivå 5, men enkla delar a/c ska inte ärva heluppgiftens höga nivå.
5.41 och 5.48 är nu begreppsfrågor enligt lärarens kursanpassning. Detta
är inte ett generellt förbud mot magnitudberäkningar i resten av banken.
Skydd: `tools/fy2-astronomi-2026-10-22.test.js`, formelsamlingstestet och
konsumentens motsvarande browserprov.

### Ma3 – primitiva funktioner med olika slags villkor, 2026-10-22

Se `MA3_PRIMITIVA_VILLKOR_2026-10-22.md`, nya 3.1195–3.1200. Skilj
värdet på funktionen från värdet på dess derivata. Ett skillnadsvillkor
kan vara uppfyllt för alla integrationskonstanter och ger då inget
bestämt startvärde. Om en integral gäller F får den inte beräknas genom
att integrera F′ i stället. Figurer av en okänd funktion ska inte
avslöja den konstant som eleven ska bestämma; visa då givna punkter
eller en känd derivatagraf. Skydd: `tools/ma3-primitiva-villkor-2026-10-22.test.js`
och konsumentens motsvarande browserprov. Äldre uppgifter är oförändrade.

### Fy2 – situationsriktiga figurer och kompassperspektiv, 2026-10-23

Se `FY2_FIGURER_2026-10-23.md`: sex rapporter, 34 granskade uppgifter,
22 ändrade. En generisk stav-på-skenor-figur får inte återanvändas som ett
flygplan (3.501); hastighetsfilter måste visa både E och B med kraftbalans
(3.490). En kompass ska vara placerad uttryckligen och perspektivet förklarat
(3.230–3.240). Nål/partikelbana får inte ge bort det efterfrågade riktningvalet.
Polfärger ska följa N/S konsekvent. Försök inte visa en ”lodrät” magnet med
vanlig kompass utan att förklara att det är en vy ovanifrån.
Vinkeltext måste ligga vid rätt vinkel även när själva triangeln är skalenlig
(3.508, 3.509, 3.511). Resistor i text måste finnas i motsvarande slutna krets
(3.503); rita inte en oavsiktlig sluten krets kring en fri stav (3.502).
Kontrollera roterade SVG-texters transformerade hörn, inte bara lokal getBBox.
Långa fysikinsättningar ska delas på mobil utan att beräkningsled försvinner
(3.484, 3.485, 3.493). Facitvärdena var korrekta och behålls.
Skydd: `tools/fy2-figurer-2026-10-23.test.js`, befintligt magnetismtest och
konsumentens motsvarande browserprov. Den tidigare generella bildbedömningen
i `FY2_NIVA1_2026-10-22.md` ersätts för de figurer som denna logg specificerar.

### Fy2 – variation i induktion och nödvändiga riktningar, 2026-10-23

Se `FY2_INDUKTIONSVARIATION_2026-10-23.md`: inventering av kapitel 3,
16 nya 3.516–3.531 och användarbeställd omarbetning av sex repetitiva
Lenzkort 3.197–3.202. Bevara variationen i sökt storhet, mätdata, graf,
öppen krets, verksam längd, två rörliga stavar och energi-/tidsresonemang.
Återställ inte dem till samma fråga om medurs/moturs med endast nya tal.
För e = Blv måste staven, hastigheten och fältet vara parvis vinkelräta.
Att v är vinkelrät mot två andra riktningar bestämmer inte deras inbördes
vinkel. Vid sned rörelse måste även stavens läge bestämmas (3.421, 3.438).
Vid borttagning av formelledningar (3.435–3.440) ska nödvändiga riktningar
bevaras som vanlig text. Två rörliga stavar kan ha motverkande emk; använd
fartskillnaden. En sluten slinga helt inne i homogent konstant fält kan ha
noll inducerad emk trots rörelse. Lenz lag motverkar flödesändringen och
inte alltid det yttre fältet. Varvtal rättas som heltal; mätvärdesprecision
ska inte användas som generell tolerans för antal.
Skydd: `tools/fy2-induktionsvariation-2026-10-23.test.js` och konsumentens
motsvarande browserprov. Tidigare figurrättningar 2026-10-23 behålls.

### Fy2 – kombinerade samband på nivå 4–5, 2026-10-23

Se `FY2_FORDJUPNING_2026-10-23.md`, nya 3.532–3.537. Bevara självständiga
modellval: båda kropparnas acceleration i generatorförsöket; rörelsemängd
men inte rörelseenergi bevaras för två fria stavar; detektoravståndet är
diameter; generatorns toppvärde skiljs från RMS; resistiva kablar kräver
effekt; inducerad spänning kan ladda ett batteri. Vid växande area och
minskande B avgör produkten BA strömriktningen. Lösningen får använda
andragradsfunktionens maximum och ska inte kräva differentialekvationer.
Skydd: `tools/fy2-fordjupning-2026-10-23.test.js` och konsumentens browserprov.

### Mato1 – variation i kursens två första områden, 2026-10-23

Se `MATO1_STARTVARIATION_2026-10-23.md`, nya 1.888–1.899. Ett bortklippt
rektangulärt hörn behöver inte minska omkretsen: nya kanter ersätter gamla.
Kostnadsökningen för en extra del är K(n+1)−K(n), inte K(1). Ett gradvillkor
kräver både att högre koefficienter försvinner och att den avsedda finns kvar.
Tre tabellvärden bestämmer inte ett polynom när graden är okänd (1.898);
med angiven andragrad räcker tre olika x-värden (1.899). Bevara skillnaden.
Förenklade polynom rättas med `förenklat_polynom`, inklusive naturliga
prefix och omordnade termer. Skydd: `tools/ma3-startvariation-2026-10-23.test.js`
och konsumentens browserprov. Befintliga matematikkort ändrades inte.

### Fy2-astronomi: formelsamling, AU och ”bolometrisk”, 2026-10-23

Se `FY2_STJARNOR_STADNING_2026-10-23.md`.
- **Inga formelsamlingsvärden i frågan:** solens magnitud, temperatur, luminositet och radie, σ, Wiens konstant, solmassa, jordradie och Jupiters massa ska inte stå i frågan. Läraren ändrade beslutet från 2026-10-12 om att ange M☉ = 4,74. Hubblekonstanten 70 står kvar som modellvärde.
- **Tolerans:** svar som beror på solens värden ska godtas med alla vanliga formelsamlingsvärden, M☉ 4,74/4,83 och T☉ 5 772–5 800 K.
- **Begrepp och enhet:** begreppet ”bolometrisk” används inte. Skriv ”Magnituderna gäller all strålning från stjärnan.” Enheten för astronomisk enhet heter AU, aldrig AE.
- **Dubbletter:** skapa inte nya kort som upprepar samma stjärna och samma data som ett befintligt kort.

Skydd: `tools/fy2-stjarnor-stadning-2026-10-23.test.js`.

### Mato1 – faktorformer, olika rötter och fysisk definitionsmängd, 2026-10-23

Se `MATO1_FAKTORISERING_EKVATIONER_2026-10-23.md`, nya 1.900–1.912.
Bevara kopplingen mellan beröring av x-axeln och dubbelrot (1.904), samt
skillnaden mellan antalet faktorer och antalet olika rötter (1.912).
Division med x kan tappa nollroten (1.908). En lådmodell kan ge algebraiska
rötter som inte motsvarar möjliga längder (1.911); båda giltiga längderna
ska godtas i valfri ordning. Uttrycklig faktorform ska rättas som sådan,
medan omordnade faktorer och ekvivalenta teckenpar godtas.
Använd inte råa mindre-än-tecken i HTML-prosa: `0<x<8` kan göra att
webbläsaren döljer resten av stycket. Koda tecknen eller använd säker LaTeX
och kontrollera faktiskt synlig text, inte bara frånvaro av KaTeX-fel.
Skydd: `tools/ma3-faktorisering-ekvationer-2026-10-23.test.js` och
konsumentens browserprov med kontroll av hela definitionsvillkoret.

### Ma1 – svårare ekvationer med parenteser, 2026-10-23

Se `MA1_PARENTESER_2026-10-23.md`, nya 1.1386–1.1400. Bevara variationen
mellan nästlade parenteser, olika nämnare, decimaler, subtraktion av en hel
produkt och parameterresonemang. När nämnare tas bort måste även fristående
termer multipliceras (1.1391). Minus framför en produkt gäller alla termer
när produkten utvecklats (1.1394). Likhet för alla x kräver både samma
x-koefficient och samma konstantterm (1.1398). I 1.1399 måste samma a ge
samma x i båda ekvationerna; en lösning till bara en av dem räcker inte.
Exakta bråkkrav anges uttryckligen; annars följs tidigare avrundningsbeslut.
Långa ekvationer ska radbrytas matematiskt begripligt, inte klippas eller
krympas till oläsbar text. Kontrollera både frågan och facit på mobil.
Skydd: `tools/ma1-parenteser-2026-10-23.test.js` och konsumentens browserprov.

### Procentfacit, öppna talpar och stjärnors delkort, 2026-10-23 kl. 13:45

Se `FELRAPPORTER_2026-10-23_1345.md`, 20 granskade och 15 ändrade objekt.
Ma1 #3.114 avvisade 27 men godtog felavrundade 27,2: facit var den
avrundade strängen 27.3 med bred tolerans och saknat numeriskt format.
Behåll full precision, sätt `svarFormat:"numeriskt"` och `svarEnhet:"%"`,
och använd den befintliga regeln för fria korrekta avrundningar när frågan
saknar precisionskrav. Lägg inte nya avrundningsledningar i frågan.
Samma felmönster rättades i #3.23/#3.65/#3.70/#3.71/#3.105.
Konsumenten måste tolka hela procentuttryck som `300/11 %`, inte kalla
bråkets nämnare en enhet. Bevara skillnaden mellan explicit procenttal och
andel utan procenttecken; felaktiga enheter och nollnämnare avvisas.

Ma1 #0.1121 tillåter alla negativa talpar med a−b=6. Inget fel kunde
återskapas, men rapporten innehåller inte elevens inmatning: påstå inte
att eleven säkert räknat fel. Ma1 #1.116 är användarens uttryckliga
facitreferens, nu inskriven i CLAUDE.md. Behåll tydliga matematiska steg och
slutsvar, radbryt långa formler och tillåt miniräknare när algebraarbetet
fortfarande prövas.

Fy2 #5.360/#5.361/#5.362/#5.365 har självständiga delkort. Rensa även
irrelevanta data från de enskilda korten: exempelvis behöver magnituddelen
luminositeten men inte radie och temperatur. Ta inte bort data som behövs
för att lösa kortet fristående. #5.314/#5.324:s HR-diagram och #5.323:s
nivå 3 var redan rättade i tidigare stjärngranskning; bevara dessa beslut.
Fy2 #2.498b frågar uttryckligen efter pendellängden. #3.426 är positiv
återkoppling, ingen anledning att ändra den fysikaliska frågan.

Skydd: `tools/felrapporter-2026-10-23-1345.test.js`, befintligt stjärntest
samt konsumentens `tools/procent-enheter.test.js` och
`tools/felrapporter-2026-10-23-1345.browser.cjs`.

### Försvunna påståenden och avrundning till hela tiotal, 2026-10-23 kl. 14:08

Se `FELRAPPORTER_2026-10-23_1408.md`. Ma1 #3.72 och #3.27 hade påståenden
men `svarstyp:"val"`, medan Kunskapsgymmets alternativvy kräver
`"alternativ"`. Använd alternativens `ratt`-flaggor och ta bort gamla
motstridiga bokstavsfacit. Testa alla kombinationer när flera svar är rätt.
Frågan måste också göra alternativen synliga i Uppgiftslabbets exportunderlag.
Ändra inte alla objekt som har ett alternativfält: Ma1 #3.408 är korrekt
numerisk och #5.50 är en öppen resonemangsfråga.

Ma1 #3.175 och fem analoger #3.35/#3.108/#3.134/#3.138/#3.168 har samma
procentmetadatafel som #3.114 i föregående omgång. Fullprecisionsmål,
numeriskt format, procentenhet och korrekt avrundning ersätter avrundade
strängmål med vida toleranser. Fråga uttryckligen efter minskningens storlek
när ett positivt procenttal ska anges (#3.35/#3.108).

Heltal som slutar på nollor har tvetydig precision: utan uttryckligt krav
ska 190 godtas som tvåsiffrig avrundning av 1300/7. Pröva även de grövre
steg som nollorna kan representera. Explicit precision i 190,0 eller
1,90·10² får inte tappas bort. Bevara exakta format, uttryckliga krav,
heltalsfacit, enhetskontroll och fysikens separata värdesifferregel.

Fy1 #3.84a:s 2,5 godtas redan med och utan m/s². Rapporten saknar elevens
inmatning; inget historiskt fel kan bekräftas. Retardationens storlek är
positiv, till skillnad från den teckenbestämda accelerationen i #3.34b.
Fem jämförelser av enhetskontraktet dokumenteras i loggen.

Skydd: `tools/felrapporter-2026-10-23-1408.test.js`, konsumentens
motsvarande browserprov och `tools/fri-avrundning-heltal.test.js`.

## Repetition inför nationella prov – egna uppgifter, 2026-10-23

**Ersatt placeringsbeslut 2026-10-24:** Alla 80 uppgifter ska ligga i vanliga
ämnesområden och befintliga delmoment. Repetitionsområdet och knappen tas bort.
Bevara publicerade ID:n även när ID-prefixet inte längre motsvarar `kap`.
Se [hela omplaceringen](nationella-prov/OMPLACERING_2026-10-24.md).
Nedanstående beskrivning gäller den ursprungliga leveransen.

Användaren har valt egna repetitionsuppgifter i ett sista område,
`np_repetition`, i ma1, ma2, mato1 och mato2. Ma5/matf1 ska vänta.
Tematiska källhänvisningar i `repetition.underlag` får inte tolkas som att
frågorna är original eller att ett helt historiskt prov har granskats.

Första omgången: ma1 #8.01–8.20, ma2 #6.01–6.20, mato1 #5.01–5.20,
mato2 #6.01–6.20. För icke ordnade rotmängder används `svarsstruktur:"mängd"`;
`"oordnad"` är inte den fungerande metadataformen. Ordnade fält används när
värden tillhör namngivna storheter. Vinkel- och punktetiketter ska kontrolleras
mot verkliga SVG-koordinater, inte bara figurens viewBox eller en kontaktkarta.

Se [källor och avgränsning](nationella-prov/README.md),
[fullständig granskning och kommentarer](nationella-prov/REPETITION_2026-10-23.md)
och [uppgiftsvis metadata](nationella-prov/REPETITION_2026-10-23.json).
Skydd: `tools/np-repetition-2026-10-23.test.py` samt browser-testet med samma
datum i respektive repo. Författarkällan ska hållas i synk med bankerna.


## Ma3 rationella uttryck – 2026-10-24

Tolv nya uppgifter #1.913–1.924 i ordinarie områden. #1.73 och #1.78 anger
nu variablernas betydelse och enheter i varje delkort (delnivåer 2/1/3).
#1.854 anger att repdelningen går jämnt upp; återställ inte den oavgränsade
versionen där antalet bitar kan bli ett bråktal. #1.920 kräver uttryckligen
exakt svar: 1,5 och 3/2 godtas, avrundningen 2 gör det inte.

Se [alla granskade ID:n, beräkningar och kommentarer](MA3_RATIONELLA_2026-10-24.md).
Skydd: `tools/ma3-rationella-2026-10-24.test.js` och browserharnessen med samma
datum i respektive repo. Allmän avrundningspolicy är oförändrad.

## Ma3 kontinuitet – 2026-10-24

Nya #1.925–1.932 varierar grafer, tabeller, modeller och parameterfrågor.
Viktigt: ändrad lutning är inte ett hopp; ett hopp går inte att laga genom
att bara ändra ett punktvärde. #1.927 anger verkliga gränsvärden i tabellen,
inte ett fåtal provvärden som påstås bevisa gränsvärden. #1.930 skiljer hål
från asymptot och använder ordnade, namngivna fält för x och f(x).
Se [alla ID:n och granskningskommentarer](MA3_KONTINUITET_2026-10-24.md).
Skydd: `tools/ma3-kontinuitet-2026-10-24.test.js` och browserharnessen
`ma3-kontinuitet-deriverbarhet-2026-10-24.browser.cjs` i båda repona.

## Ma3: ändligt många kvoter bevisar inte en derivata – 2026-10-24

#3.1191 angav tidigare fyra provvärden men drog en säker slutsats om två
olika gränsvärden. Tabellen anger nu verkliga ensidiga gränsvärden. Återställ
inte den gamla tabellen utan att också ändra slutsatsen till en uppskattning.
Ett explicit polynom som motsäger det gamla beviset finns i
[granskningsloggen](MA3_DERIVERBARHET_2026-10-24.md), med fem jämförelser.
Nya #3.1207–3.1214 varierar kontinuitet, hörn, absolutbelopp, villkor och
missvisande symmetriska kvoter. Skydd: `tools/ma3-deriverbarhet-2026-10-24.test.js`
och båda apparnas `ma3-kontinuitet-deriverbarhet-2026-10-24.browser.cjs`.

## Ma3 rationella ekvationer – 2026-10-24

Nya #1.933–1.940 varierar avläsning, kostnadsfördelning, felsökning, pumpar,
geometri och parameterresonemang. #1.939 har en lösningsmängd: 4 och 6 cm ska
godtas i båda ordningarna. #1.940 måste behålla villkoret x ≠ 2 även när a = 4.
Se [alla granskade ID:n och kommentarer](MA3_RATIONELLA_EKVATIONER_2026-10-24.md).
Skydd: `tools/ma3-rationella-ekvationer-2026-10-24.test.js` och browserharnessen
med samma datum i båda repona. Inga äldre objekt ändrades i denna omgång.

## Ma3 gränsvärden och okänd målenhet – 2026-10-24

#1.103/1.106/1.109/1.112/1.115 hade felaktig 0/0-mall trots kontinuerliga
linjära uttryck. Kontrollera faktisk insättning innan en förkortningsmetod
anges. Nya #1.941–1.948 och nivåkalibrering dokumenteras i
[granskningsloggen med samtliga ID:n](MA3_GRANSVARDEN_2026-10-24.md).

Kunskapsgymmets `enhetsJamforelse` får inte släppa igenom en känd fysisk
enhet när målenheten är ett okänt ord, exempelvis ”miljarder” eller ”kr”.
Annars kan den efterföljande rena taljämförelsen felaktigt godta ”11 kg”.
Skydd: `okand-malenhet-fysisk-enhet.test.js`; fem ytterligare faktiska kort
kontrollerade enligt loggen. Befintliga ord-/svarsformat och riktiga
enhetsomvandlingar ska fortsatt fungera.

## Ma1 språk och Ma4 trigonometrisk variation – 2026-10-24

Se [felloggen 11:13 med samtliga ID:n och kommentarer](FELRAPPORTER_2026-10-24_1113.md).
Ma1 #0.607–0.612 efterfrågar ett vanligt tal utan potenser; det är en
exakt omskrivning, inte avrundning. #0.906 frågar vilket av alternativen
som avrundas till 6,0 och har nu klickbara, blandade alternativ. Skriv inte
en fast alternativbokstav i facit. #0.629 använder en konkret tillverkare
och tablettkarta i stället för ”lager”. #3.34 a skiljer procent från faktor;
#3.80 är kalibrerad till nivå 5. #3.32 har kontextvillkoret 0 < p < 100.

Ma4 #1.693–1.698 kompletterar #1.34/#1.61 med förskjutna vinklar och
omvända kvoter. Behåll de enkla originalen. #1.676 är uppskattad träning
utan miniräknare och ska inte ändras till numerisk vinkellösning.
Regression: `felrapporter-2026-10-24-1113.test.js` och browserfallen.

## Ma3 talet e – 2026-10-24

Nya #2.1193–2.1200 varierar grafer, modeller och parametrar. #2.20 är nu
två självständiga kort på nivå 2. #2.771 skiljer mellan en exponentialdel
och en konstant basnivå: f′ är inte k·f om f även har en konstantterm.
Återställ inte den gamla nästan identiska versionen av #2.752.

Tangentfacit #2.06/2.07/2.11/2.15/2.19/2.20 hade ovidkommande malltext om
olikheter. Ta endast bort sådana noter efter kontroll mot den faktiska
metoden. De två mobilfynden #3.896/#3.917 från gränsvärdesloggen är också
åtgärdade. Se [alla ID:n och kommentarer](MA3_TALET_E_2026-10-24.md).
Skydd: `ma3-talet-e-2026-10-24.test.js` och faktisk browserrättning.

## Ma4 areabilder och verklig innehållsvariation – 2026-10-24

#3.91 hade dekorativa kurvor som inte följde sin/cos. Rita från funktionerna,
kontrollera axelskärningar och skärningspunkter och skugga endast det
angivna intervallet. Facit √2−1 var korrekt och ska bevaras.
#3.57/3.63/3.157/3.177/3.417 frågade tidigare efter samma grundarea som
#3.18. De varierar nu tecknad integral/geometrisk area, absolutbelopp,
exponentialfunktion, omvänd areafråga och två parabler. Återställ inte
innehållsdubbletterna. Detta är separat från appens deluppgiftshantering.
Ma1 #8.02 har en tydligare tankbild; modell och svar var redan korrekta.
Se [felloggen 17:12](FELRAPPORTER_2026-10-24_1712.md) för alla granskade
ID:n, tidigare åtgärder och oförändrade uppgifter. Skydd:
`felrapporter-2026-10-24-1712.test.js` och faktiska browserfall.

## Ma4 kap 2.1 – nivå 1 och grafer i trigonometriska kurvor, 2026-10-24

Nya #2.656–2.718 (63 kort, 36 på nivå 1, 28 grafer) i sinus-/cosinuskurvor,
förskjutna kurvor, sinusformad kurva, tan x och a sin x + b cos x. Se
[MA4_KAP2_1_KURVOR_2026-10-24.md](MA4_KAP2_1_KURVOR_2026-10-24.md).
Avläsningskort får miniräknare; exakta värden (#2.706, #2.718) prövas utan.
Graftexter ritas ovanpå kurvan med vit kant och tangenskurvor bryts vid
asymptoterna (FP85). Validatorns `EXACT_TEXT_DUPLICATE` ignorerar formler:
”Bestäm c” för sin x + c och tan x + c blev dubbletter och har omformulerats.
SVG-granskarens vinkelfynd i #2.699 är en falsk träff (axelhörnet väljs som
vinkelben). Skydd: `ma4-kurvor-2026-10-24.test.js` och browserrättning av
alla 63 kort.

## Ma5 kap 4 – nivå 1 och lösningskurvor i differentialekvationer, 2026-10-24

Nya #4.605–4.665 (61 kort, 34 på nivå 1, 13 figurer) i y′ = ky, inhomogena
av första ordningen, homogena och inhomogena av andra ordningen samt logistisk
tillväxt. Se [MA5_DIFFEKV_2026-10-24.md](MA5_DIFFEKV_2026-10-24.md).
Allmänna lösningar använder `diffekv_losning` även med en konstant; villkors-
bestämda lösningar `ekvation`/`uttryck`. Resonansansatser läggs inte till
(FP73/FP84). Avsvalning och blandning hör till Förändringsmodeller. GeoGebra
nekas eftersom CAS löser ekvationerna. Skydd: `ma5-diffekv-2026-10-24.test.js`
och browserrättning av alla 61 kort.

## Fy1: kraftpilarnas angreppspunkter och momentjämvikt – 2026-10-25

Se [bildgranskningen av hela kapitel 4](FY1_FIGURER_2026-10-24.md), med alla
ID:n och 84 bildändringar. Tyngdkraftens resultant utgår från tyngdpunkten;
kontaktkrafter från rätt kontaktyta på rätt kropp. Kraft–motkraft verkar på
olika kroppar. Flytta inte pilar åt sidan bara för att skilja dem visuellt:
lika stora motriktade krafter på olika verkningslinjer ger ett kraftpar.
Vid friktion kan normalkraftens resultant behöva vara förskjuten för att
momentet ska stämma. Kontrollera både kraftsumma och moment kring tyngdpunkten.

Tyngdkomponenter i 4.846/847/851/852 är streckade och förklarade. 4.111 har
två lodräta bärande vajerdelar för sin 2:1-modell. 4.110 visar loket framför
vagnarna i färdriktningen. 4.244 är däremot uttryckligen ej skalenlig och
framåtriktningen är vänster; återinför inte ett felaktigt högerkrav där.
Skydd: `fy1-forcefigures-2026-10-24.test.js` och faktisk browserkontroll.

## Ma2 kap 4 statistik S1 – problemlösning, 2026-10-25

Nya #4.2000–4.2060 (61 kort, nivå 1/2/3 = 19/31/11, 15 figurer). Se
[MA2_STATISTIK_S1_2026-10-25.md](MA2_STATISTIK_S1_2026-10-25.md). Samordning:
serien S tar Ma2 kap 3–4 med ID 3.2000+/4.2000+, medan omgång 1–6 tar kap 1–2.
Appen godtar ett korrekt avrundat svar när frågan saknar precision; ange därför
precisionen i frågan när facit är ett exakt decimaltal (annars godtas 2 för 1,85).
Normalfördelningens andelar följer 34,1/13,6/2,1/0,1; räkna andelar under en gräns
direkt (50 + 34,1 + 13,6 = 97,7) i stället för 100 minus svansen. Kvartiler med
jämnt antal värden. NP används bara tematiskt, utan omskrivna provtexter.
Skydd: `ma2-statistik-s1-2026-10-25.test.js` och browserrättning av alla kort.

## Ma2 kap 3 geometri S2 – problemlösning, 2026-10-25

Nya #3.2000–3.2052 (53 kort, nivå 1/2/3 = 14/21/18, 29 figurer). Se
[MA2_GEOMETRI_S2_2026-10-25.md](MA2_GEOMETRI_S2_2026-10-25.md). Nästa lediga ID i
serien S: 3.2053 och 4.2061. Området `geometri_problemlosning` avviker från Ma2:s
steglista: där skrivs facit löpande och varje kort har figur (skyddas av
`ma2-problemlosning.test.js`, som också räknar korten i området). Kordfigurer ska
ha jämna delningar så att skärningspunkten inte hamnar vid randen. Exakta
decimalfacit kräver ”(Svara exakt.)” i frågan.
Skydd: `ma2-geometri-s2-2026-10-25.test.js` och browserrättning av alla kort.

## Ma2 kap 4 statistik S3 – textuppgifter, 2026-10-25

Nya #4.2061–4.2111 (51 kort, nivå 1/2/3 = 17/23/11, 17 figurer). Se
[MA2_STATISTIK_S3_2026-10-25.md](MA2_STATISTIK_S3_2026-10-25.md). Nästa lediga ID i
serien S: 3.2053 och 4.2112. GeoGebra sätts per kort: tillåtet när frågan ber om
sannolikhetskalkylator, regression eller r ur data, annars nekat (testet kräver att
`geogebra` följer ordet GeoGebra i frågan). Små heltalssvar krockar lätt med äldre
kort i samma område; kontrollera krockar mot hela området innan talen låses.
Skydd: `ma2-statistik-s3-2026-10-25.test.js` och browserrättning av alla kort.


## Småtal, delkedjor och spårens faktiska urval – 2026-10-25

Se `FELRAPPORTER_2026-10-25_0758.md` och `_1332.md`. Miniräknaren får
inte nollställa alla tal under en absolut storleksgräns: Ma1 0.1073 och
flera fysikstorheter är mycket mindre än 10⁻¹³. Endast exakta trigonometriska
nollställen korrigeras, inte små vinklar eller små beräknade storheter.
0.1073 kräver grundpotensform; noll får aldrig accepteras som det lilla svaret.

Delkedjor startar med första delen och visar original-ID och delräknare.
Svårare delar förblir frivilliga även först i kedjan. Ett hopp över en svårare
mellandel får inte kasta bort senare lättare delar. Hopp är inte felsvar/XP.
Prov/adminblad behåller oberoende kort. Ma4 3.22/3.51 har förbättrade lösningar.

Räkna variation via `availableTasks()` per spår, inte bara råbanken. Ma1c hade
endast 8.18 i Proportionalitet, trots fler kort på 1a/1b. Åtta nya 0.1253–1260
ger nio möjliga nivå-3-kort för 1c. Inga falska dubblett-ID:n eller slumpade
talvarianter används. Nya kort ändrar inte elevens historik för 8.18.

Abstrakt kedjeregel med punktvis givna värden för okända funktioner ligger på
nivå 4 i Ma4 2.263/225/193. Konkreta rutinuttryck höjs inte automatiskt.
Skydd: `felrapporter-2026-10-25.test.js`, konsumentens browser/cases och
`passvariation-2026-10-21.test.js`. Rapportstatus i databasen har inte ändrats.


## Bankinventering: elevområde, spår och svårighetsnivå – 2026-10-25

Fullständig mängdinventering i `NIVAINVENTERING_2026-10-25.md/.json`: 566
elevsynliga område/spår-vyer, 411 skilda urval efter sammanslagning av identiska
ID-pooler. Räkna via konsumentens availableTasks/getCards och beakta spel:false,
deluppgifter och spår. Det finns 54 urval med färre än 20 kort på nivå 1–2,
och 149 med färre än 8 på nivå 3. Målet 50–100 gäller nivå 1–2 tillsammans.
Gränsen 16 på nivå 3 är ett arbetsförslag, inte ett fast användarkrav.

Fyll inte automatiskt spåröar som skapats av återplacerade repetitionskort
(t.ex. Ma3b trigonometri). Kontrollera kursplanering först. Antalet delkort
får inte förväxlas med skilda situationer: Ma3 exponentialtillämpningar har
35 nivå-3-kort från 13 huvuduppgifter. Nivåer ska kalibreras före påfyllnad;
Ma4 2.576/4.520 och placeringen av Ma5 4.358 är granskningskandidater, inte
redan konstaterade och rättade fel. Inga bankändringar gjordes i inventeringen.
Prioritera Ma3 naturliga logaritmer (0 på nivå 3), derivatabegrepp och graf,
Ma1 statistiska resonemang samt Fy1 tredje lagen, s-t-diagram och laddning.

## Ma3 nivå 3: naturliga logaritmer och exp-svar – 2026-10-25

20 nya självständiga C-kort #2.1201–2.1220 fyller den tidigare tomma
nivå 3-poolen, utan att höja äldre uppgifter. Bevara definitionsvillkor,
ordnade a/b-fält och mängdformatet för de två rötterna i #2.1217.

`exp(...)` är en tillåten matematisk funktion i normaliseringen och måste
också kunna värderas av räknarparsern. Saknad exp-token gav tidigare NaN
för korrekta svar. Den läggs före konstanten e och beräknas med Math.exp.
Fem äldre kort har följdkontrollerats i riktiga svarsfält. Se
[uppgiftslista, C-motiv och verifiering](MA3_LN_C_2026-10-25.md).
Skydd: `ma3-ln-c-2026-10-25.test.js`, `exp-svar-2026-10-25.test.js`
och browserharnessen `ma3-c-2026-10-25.browser.cjs` med omgångens fallfil.


## Ma3 potensderivata: mängdträning och mobilfacit – 2026-10-25

Användaren vill uttryckligen behålla mängdträning, även olika funktioner att derivera. Bedöm nivån individuellt: rutin är inte automatiskt E-nivå. #2.212 och #2.250 behåller C3; enbart den kortare #2.217 sänks till nivå 2. 20 nya varierade C-kort #2.1221–2.1240 kompletterar dem.

Långa mellanrader med alla multiplikationer kan bli bredare än mobilens facit trots att slutsvaret ryms. I #2.02 står de enskilda termernas derivator nu i brytbar löptext. Bevara matematiken och kontrollera minst fem liknande fall i faktisk mobilvy. Se [alla granskade ID:n, ändringar och kommentarer](MA3_POTENS_C_2026-10-25.md). Skydd: `ma3-potens-c-2026-10-25.test.js` och omgångens browserfall.


## Ma3 primitiva: algebraisk träning och olika familjer – 2026-10-25

18 nya C-kort #3.1215–3.1232 ger 20 spelbara uppgifter i `primitiva`.
Behåll mängdträningen i #3.236/#3.284. Alla primitiva funktioner kräver
fri konstant; vanlig uttrycksrättning är fel för dessa familjer. Konstanten
kan döljas av parentesutveckling eller heta K/2K. På skilda intervall kan
konstanterna vara olika (#3.1226); vid grafiska frågor måste det framgå
om grafen visar f eller F. De nya figurerna visar f.

Två äldre mobilfacit #3.16 c och #3.284 har delats i kortare rader utan
att ändra svar, format eller tidigare pedagogiska förklaringar. Fem
liknande äldre uppgifter har följdkontrollerats. Se [alla granskade ID:n,
kommentarer och verifiering](MA3_PRIMITIVA_C_2026-10-25.md). Skydd:
`ma3-primitiva-c-2026-10-25.test.js` och motsvarande browserfall.


## Ma3 derivatabegrepp: skilj hastigheter och enhetsskalor – 2026-10-25

18 nya C-kort #2.1241–2.1258 ger 20 i området. Håll isär funktionsvärde,
derivata och förändring över ett intervall; en derivata per kilometer
är inte en förbrukning per minut. Pröva enhetsskalorna på båda axlarna.
En symmetrisk kvot kan vara noll i ett hörn utan att derivatan finns
(#2.1248). Derivatan noll räcker inte för ett extremställe (#2.1258).

Figurer ska ange om linjen är en tangent eller en annan modell. Punkter
på tangenten markeras i dess färg. Tätare yticks kan krocka trots att
hela SVG:n ryms; #2.1252 fick glesare axelmarkeringar före publicering.
Se [alla granskade uppgifter och kommentarer](MA3_DERIVATABEGREPP_C_2026-10-25.md).
Skydd: `ma3-derivatabegrepp-c-2026-10-25.test.js` och browserfallfilen.

## Ma2 kap 3 geometri S4 – yttervinklar, begrepp och likformighetsbevis, 2026-10-25

Nya #3.2053–3.2095 (43 kort, nivå 1/2/3 = 12/24/7, 26 figurer). Se
[MA2_GEOMETRI_S4_2026-10-25.md](MA2_GEOMETRI_S4_2026-10-25.md). Nästa lediga ID i
serien S: 3.2096 och 4.2112. Vinkelbågar i nya figurer mäts ur SVG-koordinaterna
i regressionstestet. Gradetiketter placeras på bågens bisektris och ska därför inte
användas när en ritad bisektris går genom samma riktning (3.2079). En sträcketikett
får inte stå på en sida som delas av en punkt (3.2086). En skiss som inte är
skalenlig märks så, men dess linjer ska ändå vara geometriskt korrekta (3.2087).
Skydd: `ma2-geometri-s4-2026-10-25.test.js` och browserrättning av alla kort.

## Ma3 funktioner: återanvänd innehåll med tydliga svarsfält – 2026-10-25

#1.183, #1.233 och #1.274 hade användbart C-innehåll men saknade rättning.
De har nu märkta koordinat-/parameterfält och fullständiga facit. Båda
parametervärdena i #1.274 är en mängd; koordinaterna i #1.183 är ordnade
med uttryckligt mindre/större x. 16 nya #1.949–1.964 kompletterar dem.

Bedöm det eleven faktiskt ska göra: en logistisk formel gör inte en
ren startvärdesinsättning till C-nivå. #1.430 blir nivå 2; inga uppgifter
tas bort. Dess breda likhetskedja bryts för mobil. Fem jämförelseuppgifter
kontrollerade. Se [samtliga ID:n, ändringar och kommentarer](MA3_FUNKTIONER_C_2026-10-25.md).
Skydd: `ma3-funktioner-c-2026-10-25.test.js` och omgångens browserfall.

## Ma2 kap 3–4 S5 – tunnaste områdena, 2026-10-25

Nya #3.2096–3.2121 och #4.2112–4.2138 (53 kort, nivå 1/2/3 = 15/29/9, 27 figurer). Se
[MA2_S5_2026-10-25.md](MA2_S5_2026-10-25.md). Nästa lediga ID i serien S: 3.2122 och 4.2139.
Felmönster: en triangel som anges med tre sidor måste uppfylla triangelolikheten,
även när den är räknad baklänges från bisektrissatsen (3.2117, 3.2120 rättades före
publicering). Koordinatfigurer med lika axlar ska få höjden ur y-intervallet, annars
hamnar punkter utanför viewBox. LaTeX-ändringar görs med exakta ersättningar i Node,
inte sed, och den färdiga texten läses efteråt.
Skydd: `ma2-s5-2026-10-25.test.js` (även triangelolikhet och viewBox) och browserrättning.
## Ma3c sinussatsen: två möjliga trianglar och gränsfall – 2026-10-25

17 nya C-uppgifter #4.532–4.548 samt självrättning i #4.52. En exempelfigur får inte tyst utesluta den andra sinuslösningen. Kontrollera både supplementvinkel och positiv återstående vinkel; använd mängdsvar när båda efterfrågas. Vid minsta/största sidlängd måste gränsvinkeln också ge en verklig triangel. Markera observationsvinkel som yttervinkel om den inte är triangelns inre vinkel. Sidproportioner och vinklar testas från SVG-koordinater.

Se [alla ID:n, ändringar och kommentarer](MA3_SINUS_C_2026-10-25.md). Skydd: `ma3-sinus-c-2026-10-25.test.js`, browserfall och befintligt sinussatstest.

## Ma2 kap 3–4 S6 – sats och bevis, randvinklar, lådagram med flera, 2026-10-25

Nya #3.2122–3.2161 och #4.2139–4.2147 (49 kort, nivå 1/2/3 = 14/25/10, 43 figurer efter revisionen). Se
[MA2_S6_2026-10-25.md](MA2_S6_2026-10-25.md). Nästa lediga ID i serien S: 3.2162 och 4.2148.
Felmönster: en vinkeletikett kan vara rätt i texten men fel i figuren när punkterna
placeras på cirkeln för hand (3.2131 visade 60° men var märkt 34°). Mät därför
vinkelbågarna ur SVG-koordinaterna. Delningspunkter i topptriangelfigurer ska följa
de angivna måtten. Commita lokalt före rebase; använd inte pull med autostash.
Skydd: `ma2-s6-2026-10-25.test.js` (även vinkelbågar) och browserrättning.
## Ma3c cosinussatsen: C-rutiner, samband och läsbara figurer – 2026-10-25

18 nya #4.549–4.566 ger 20 C-kort. Blanda algebraisk mängdträning med tillämpningar. Kontrollera svängvinkel kontra triangelvinkel, timvisarens verkliga läge och att procentförändring gäller längder, inte deras kvadrater. Gemensam skala krävs i sammansatta figurer. Placera långa sidoetiketter efter deras bredd, inte med ett konstant litet avstånd. Basens hela längd ska ligga på en egen rad när H/M/D delar basen.

[Alla ID:n och kommentarer](MA3_COSINUS_C_2026-10-25.md). [Sammanställning av alla sju Ma3-rundor](MA3_NIVA3_2026-10-25.md). Skydd: oberoende matematik-/geometritester samt faktisk browserrättning på mobil och dator.

## Sats och bevis ska också ha figurer – lärarbeslut 2026-10-25

Ersätter S6-loggens första motivering (”logikkort behöver ingen figur”). Även kort om
implikation, motexempel och bevis får en figur när den stödjer resonemanget: Venndiagram
för påståenden och omvändningar, prickbilder för bevis om heltal, satsens figur (inte
motexemplet) och talmönster. Figuren får inte peka ut rätt alternativ. Bara ren algebra,
som felet i beviset för 2 = 1, är ett dokumenterat undantag. Skydd: `ma2-s6-2026-10-25.test.js`.
Efter revisionen har 31 av 76 kort i `sats_bevis` figur. De 44 äldre korten utan figur är inte genomgångna här.

## Sats och bevis: figurer till äldre kort – 2026-10-25

Lärarbeslut: ”alltid hellre figur än utan om det är möjligt och tillför något.” 37 äldre
kort i `sats_bevis` fick figur, så att 68 av 76 nu har figur. Se
[MA2_SATSBEVIS_FIGURER_2026-10-25.md](MA2_SATSBEVIS_FIGURER_2026-10-25.md). Principen är att figuren
stödjer resonemanget utan att peka ut svaret. För omvändningar ritas satsens figur, inte
motexemplet. Undantag: symbolers betydelse, vad ett bevis är, direkta insättningar och
ren algebra. Äldre kompakta bankkort ändras bara i det enskilda textfältet, och hela
banken jämförs efteråt. Skydd: `ma2-satsbevis-figurer-2026-10-25.test.js`.

## Sats och bevis: figurer bara där uppgiften bär dem – lärarbeslut 2026-10-25 (ersätter de två föregående posterna)

Läraren granskade figurerna i `sats_bevis` och tyckte att de var tvingade. Venndiagram, rutor
med ✓, ✗ och ?, om-så-scheman, prickbilder, talremsor, tallinjer och former bredvid ja/nej-frågor togs bort
igen (41 kort, exakt återställda). Kvar är 3.236 och 3.352 (tredje vinkeln i en triangel),
3.433 (yttervinklarnas summa) och 3.2128 (sexhörningen som texten delar i trianglar), så att 27 av 76
kort har figur. Regel: logik-, begrepps- och bevisstrukturkort får ingen figur. Figur används när
uppgiften handlar om en konkret figur eller beräkning. ”Hellre figur än utan” betyder inte att en figur
ska konstrueras när texten redan är tydlig. Visa några exempel för läraren innan en hel områdesrevision
genomförs. Skydd: `ma2-satsbevis-figurer-2026-10-25.test.js` och `ma2-s6-2026-10-25.test.js`.

## Ma3: primtecken, nivåer, konstantskillnader och mobilfacit – 2026-10-25

[69 granskade uppgifter med status och kommentarer](MA3_KVALITET_2026-10-25.md).
Typografiska primtecken ska fungera i funktionsvänsterled även när argumentet är en variabel; ändra inte RHS eller vinkelenheter. Jämför full precision vid angiven avrundning. Växande funktion kan ha derivatan noll i enstaka punkter. Slutsatsen F−G=konstant kräver ett sammanhängande intervall. Delad formelrad på mobil får inte tappa mellanled. Rutinträning behålls; sex dubbletter fick andra frågeidéer. Nivåbeslut och jämförelseuppgifter står i loggen. Skydd: `ma3-kvalitet-2026-10-25.test.py`, svarsfältens cases-fil och `derivataprimtecken-2026-10-25.test.js` i Kunskapsgymmet.

## Ma2 kap 3: figurer ska följa måtten, ingen skisstext, varierade texter – lärarbeslut 2026-10-25

Texten ”Skiss. Mät inte i figuren.” används inte på någon uppgift. Mallfigurer som ser likadana ut
oavsett mått ersätts med skalenliga figurer per kort: givna mått och den okända sträckan utsatta,
måttlinjer för hela sidor, parallellitet med pilar och varierad form och vridning. Nästan identiska
kort (samma textmall och samma tal) formuleras om eller får nya tal. Nya uppgifter byggs efter
lärarens exempel (se NP_EXEMPEL_ANALYS_2026-10-25.md): poängen följer antalet tankesteg och figuren
bär strukturen. Mät alltid vinkelbågarna ur SVG-koordinaterna; 3.2165 hade först fel vinklar.
Se MA2_KAP3_REVISION_2026-10-25.md. Skydd: `ma2-kap3-revision-2026-10-25.test.js`.

## Matf1: öppna fakultets-, kongruens- och integralsvar – 2026-10-25

[18 nya uppgifter och fem äldre jämförelser](MATF1_REFERENS_2026-10-25.md).
Fakultetskvoter kan bli 3471,9999999999995 i flyttalsaritmetik. Diskreta antal ska beräknas exakt som bråk när uttrycket tillåter det, inte godtas med en ökad tolerans. Bevara kontroll av varje led i likhetskedjor, syntax, fria konstanter och exakta heltal. Parserändringen gäller endast `antal_satt`; rotuttryck och övriga numeriska format behåller sin tidigare väg. Skydd: `antal-satt.test.js`, `exakta-talsvar.test.js` och browserfallen för 18 nya/fem äldre uppgifter. Partiell integration har korta men kompletta mellanled; använd mobila formelradbrytningar när produkterna blir långa.

## Ma3 grafisk derivata, nivå 3 – 2026-10-25

13 nya kort 3.1233–3.1245, se N3_DERIVATAGRAF_2026-10-25.md. Skilj f från f′ och från derivatan av en transformerad funktion. Maxvärdets höjd kan inte bestämmas ur enbart f′. Vid läsning av 4,5 efterfrågas en decimal så att det avrundade heltalet 5 inte ersätter det avsedda läget. Alla nya facit följer Ma1 1.116 med konkreta rubriker, förklaringar och mellanled. Skydd: n3-derivatagraf-2026-10-25.test.js och faktiska browserfall. Äldre uppgifter oförändrade.

## Ma2: facit enligt grundinställningen, 2026-10-25

Användaren påminde om att facit ska följa grundinställningen i CLAUDE.md, med Ma1 #1.116
som förebild. Varje steg ska ha en rubrik som säger vad man gör, mellanleden ska visas
och ett tydligt svar ska stå sist. Granskningen av seriens 327 kort (3.2000–3.2173,
4.2000–4.2147) och etapp 1:s omskrivna facit gav tre fynd:

- 24 kort i `geometri_problemlosning` hade löpande facit utan rubriker.
- 5 omskrivna likformighetsfacit (3.48, 3.77, 3.297, 3.311 och 3.313) saknade rubriker.
- 5 kort (3.2001, 3.2032, 3.2042, 4.2010 och 4.2043) saknade rubrik på andra steget.

Alla 34 facit är omskrivna. Problemlösningsområdet behåller löpande facit
(`facit-stycke`, ingen steglista) men har samma rubriker.

Gäller från och med nu: varje nytt eller omskrivet facit har en rubrik per steg eller
stycke, och varje delkort har egen ledtråd och eget svar.
Skydd: `tools/ma2-facit-rubriker-2026-10-25.test.js`.

## Ma2 kap 3 etapp 2: randvinklar, 2026-10-25

**Figurer:**
- Randvinkelfigurer ritas med verkliga gradlägen på cirkeln, och varje markerad vinkel mäts mot sitt värde.
- Etiketter som måste flyttas långt från spetsen blir tvetydiga och kan se ut att höra till grannhörnet. Välj då ett annat läge, eller ge uttrycket i texten och markera vinkeln med bara en båge.
- En korda genom sektorn vid medelpunkten, och en radie inne i en distraktorvinkel, gör figuren svårläst.

**Delkort:** delkort ska vara oberoende. b får inte behöva a:s svar, eftersom b-facit då visar a:s svar (3.42).

**Kontroll:** jämför nya svar med andra kort i området. 3.331 krockade först med 3.2032.

Se MA2_KAP3_REVISION_2026-10-25.md, etapp 2.
Skydd: `ma2-kap3-randvinklar-2026-10-25.test.js`.

## Ma2 kap 3 etapp 3: yttervinkelsatsen och tappade LaTeX-avgränsare, 2026-10-26

**Felmönster: tappade avgränsare.** ”Bestäm (x).” betyder att `\(x\)` har tappat sina backslash. Felet fanns:

- i 22 yttervinkelkort i Ma2;
- i 12 ledtrådar i Ma2 kap 1–2;
- i ledtrådar i 19 Matf1-kort, som inte är rättade än.

Sök efter `(x)` som inte föregås av backslash innan en bank anses ren.

**Mallfigurer:** en mallfigur med fasta bågar (44°, 86°, 129°) stämmer aldrig med värdena. Mät bågarna i figuren.

**Etiketter:** långa uttryck i spetsiga vinklar placeras utanför hörnet.

**Delkort (rättat i etapp 4):** ett givet mellanresultat i ett delkorts fråga, som ”Det är givet att x = 30”, är tillåtet och gör kortet fristående. Det som inte får förekomma är att ett delkorts facit visar ett annat delkorts svar. 3.181:s delning togs bort av misstag i etapp 3 och är återställd.

Skydd: `ma2-kap3-yttervinkel-2026-10-26.test.js`.

## Ma3 facitstruktur – återkontroll 2026-10-25/26

158 uppgifter har fått manuella uppgiftsspecifika `facit-rubrik`, mellanled vid behov och individuella alternativkommentarer. Ändra även `spelDelar[].s` när huvudfacitet ändras. I 3.198 gäller icke-negativ derivata för växande funktion, inte strikt positiv i varje punkt; ledtråden ska vara konsekvent med facitet. Äldre byggare får inte återställa korta facit. Kör `tools/revidera-ma3-facitstruktur-2026-10-25.py` sist och skyddstestet `tools/ma3-facitstruktur-2026-10-25.test.py`. Alla ID och kommentarsförslag: [MA3_FACITSTRUKTUR_2026-10-25.md](MA3_FACITSTRUKTUR_2026-10-25.md).


## Facit och delkort, bred genomgång 2026-10-26

107 Ma2-delkort ärvde huvudfacitet. De har nu egna manuella lösningar och ledtrådar; återställ inte tomma `s`. Huvuduppgiftens extra resonemang ska finnas kvar. I 2.261 används oavrundade parametrar: a = 1,39247665… avrundas till 1,392. I 2.428c prövas funktionsnotation och vänsterledet måste behållas. Vanliga funktionsfrågor ska fortfarande tillåta uttryck med eller utan f(x)=. 2.636/2.637 behåller manuell bedömning men har explicit metadata. Lista och kommentarer: [FACIT_DELKORT_2026-10-26.md](FACIT_DELKORT_2026-10-26.md). Fortsatt genomgång: [FACIT_INVENTERING_2026-10-26.md](FACIT_INVENTERING_2026-10-26.md). Skydd: `tools/facit-delkort-2026-10-26.test.cjs` och browserfallen.

## Matf1: fullständiga integrationsfacit och fri konstant – 2026-10-26

[36 huvuduppgifter / 44 kort granskade](MATF1_PARTIELL_FACIT_2026-10-26.md), 33 förbättrade och tre utan fel. Visa vilka faktorer som deriveras/integreras, hela andra omgången, tecken vid insättning samt båda gränsvärdena. 3.15 behöver bara en partiell integration; använd inte en generell ledtråd som säger motsatsen. Alla primitiva funktioner kräver `primitiva`, medan en primitiv funktion använder `primitiv`; ett punktvillkor kräver `uttryck`. T i 3.318c är integrationsvariabel, inte en fri konstant. Konsumentens två primitivformat stöder nu x/t från facit och avvisar fel variabelberoende termer. Tolv andra obestämda integraler har fått `primitiva`. Ingen rättSvar ändrad. Bevara de individuella nivå- och verktygsbesluten i loggen. Skydd: `matf1-partiell-facit-2026-10-26.test.py`, browserfallen och `primitiv-variabel-2026-10-26.browser.cjs`. Kör den manuella revisionen efter äldre byggskript.

## Matf1: tangentmetod, precision och egna delkort – 2026-10-26

[39 huvuduppgifter / 48 kort](MATF1_LINJAR_FACIT_2026-10-26.md) manuellt granskade och förbättrade. Facit ska visa värdet vid tangentpunkten, derivatan och den faktiska ändringen i x innan slutsvaret. Undvik generiska råd om enheter eller logaritmlagar när de inte hör till uppgiften. Referensen ska vara den efterfrågade linjära approximationen, inte det ursprungliga funktionsvärdet. Behåll full precision och använd fri avrundning via konsumenten; en bred tolerans får inte acceptera en annan metods svar (3.315/326/328). 3.192/196 kräver fyra decimaler och grannavrundningarna är testade. 3.78 efterfrågar en funktion: uttrycksformat, även L(x)=1. 3.283 kräver inte bråkform och accepterar korrekta decimalavrundningar av 1/6. Bevara befintlig procentandelspolicy. 3.316b har egna givna värden och eget facit; huvudfacitet använder modellen utan mellanavrundning. Numerisk del i 3.08 är automatisk, resonemanget manuellt. Alla 12 figurer och tidigare variation är bevarade. Nivå/verktyg beslutas per kort enligt loggen. Skydd: `tools/matf1-linjar-facit-2026-10-26.test.py` samt konsumentens cases-fil och browserharness. Kör revisionsskriptet efter äldre byggare.

## Matf1: derivatrepetition, rotmängder och optimering – 2026-10-26

[27 uppgifter manuellt granskade och förbättrade](MATF1_DERIVATOR_FACIT_2026-10-26.md). Visa kedje-/produkt-/kvotregelns faktorer före insättning. Ett nollställe till derivatan räcker inte som motivering för globalt maximum: kontrollera definitionsmängd och tecken (3.52/83/332/334/336/339). 3.29 ska inte ha en ledtråd om absolutbelopp; skilj positiv derivata från växande intervall som får innehålla ändpunkter med derivata noll. Rektangelfiguren i 3.83 får inte åter visa den optimala bredden 4 och höjden 8. Oordnade rötter i 3.207/212/333 och 3.287 ska inte blandas med ordnade produkt/kvot-svar i 3.346. Frågor utan exakthetskrav (3.207/52) accepterar exakta uttryck och korrekt fri avrundning; 3.333 kräver exakt svar. Tresiffrig decimalprecision i 3.209/287 använder halvt sista decimalsteg; 3.341 lagrar fulla 3e. Bevara de individuella nivå-/verktygsbesluten i loggen, särskilt att 3.287 fortsatt tillåter GeoGebra. Skydd: `matf1-derivator-facit-2026-10-26.test.py` och browserfallen.

## Matf1: verifiering, fria parametrar och omvänd arbetsriktning – 2026-10-26

[Alla 29 uppgifter i verifiering](MATF1_VERIFIERING_FACIT_2026-10-26.md) har manuella facit och ledtrådar. Visa derivator och insättning före slutsats. Om familjen är given och ekvationen söks (4.76/78), ska ledtråden börja med familjens struktur, inte med en ännu okänd ekvation. Likhet i en enda punkt är inte en lösning på ett intervall (4.587). Fria C/D innebär att villkoren ska fungera för oberoende val, även noll (4.574). Bevara FP73: endast konstanta icke-nollmultiplar av ekvationer är säkert ekvivalenta i rättningen. Bevara manuella verifieringar, nivåerna i loggen och ordnade parameterfält jämfört med oordnade rötter (4.590). Miniräknare tillåts; digital lösare krävs inte. Skydd: `matf1-verifiering-facit-2026-10-26.test.py` och konsumentens browserfall. Kör revisionsskriptet efter äldre byggare.

## Fy1: fristående delkort utan svarsinstruktioner – 2026-10-26

[Felloggen 2026-10-26 15:31](FELRAPPORTER_2026-10-26_1531.md). Läraren vill att Fy1-deluppgifter hör ihop i deluppgiftskedjan: alla delkort börjar med exakt samma inledning och figur och har sedan bara delens fråga (rättat samma dag; den första omgången gav felaktigt delkorten egna inledningar). Enhet och avrundning skrivs inte ut när de är underförstådda; `svarVardesiffror` med oavrundat `rättSvar` sköter precisionen. Inget "likformig", "fart" i stället för "fartbelopp". Kap 3: 3.89–3.93, 3.119, 3.121, 3.124, 3.146, 3.155, 3.156 och 8.158 är omgjorda. Ma1-generatorn som ritade axlar i rutnätets kant (2.620, 2.626, 2.628) är ersatt med axlar genom origo.

## Matf1: första ordningens familjer och konkreta startvillkor – 2026-10-26

[68 uppgifter granskade, 51 åtgärdade, 17 utan fel](MATF1_FORSTA_FACIT_2026-10-26.md). FP73:s `diffekv_losning` gäller även äldre familjer med en konstant (4.03/358/67/362/09/21/51/94/142/143/145). Byt inte tillbaka till `uttryck`; omvänt ska villkorsbestämda lösningar behålla `uttryck`. I y′=a−by är avvikelsen från jämvikten proportionell, inte y. Negativ exponent betyder inte avtagande y för negativa C (4.67). Efter division med y måste nollösningen kontrolleras (4.358). Korta facit ska visa startvillkor och faktisk insättning; flera rutinled ger inte automatiskt C/A. 4.399 är numeriskt självrättande i två märkta fält. Fullprecision och halvt avrundningssteg ersätter avrundade mål/breda toleranser enligt loggen; fria avrundningar i 4.69/120/396/397 bevaras. 4.554b får modellen i sin egen fråga; delfacit får inte läcka senare svar. Skydd: `matf1-forsta-facit-2026-10-26.test.py`, tidigare `ma5-diffekv-2026-10-24.test.js` och konsumentens cases-fil.

## Matf1: grundbegrepp och teckenanalys – 2026-10-26

[28 uppgifter manuellt granskade och förbättrade](MATF1_DIFFINTRO_FACIT_2026-10-26.md). Råa olikheter i LaTeX/HTML kan dölja frågetext; använd LaTeX-kommandon. Logistiska ekvationer får inte beskrivas med den linjära modellens exponentiella avvikelse. 4.123:s teckenlinje hör hemma i facit eftersom den annars avslöjar hela analysen. 4.329/158 rättas som oordnade jämviktsmängder; 4.518 har tre ordnade märkta fält. Manuella motiveringar finns kvar i Uppgiftslabbet med spel:false; 4.46 har egna delkort. Bevara nivå- och verktygsbesluten i loggen. Skydd: matf1-diffintro-facit-2026-10-26.test.py och konsumentens browserfall.

## Matf1: integralarea, medelvärden och svarsprecision – 2026-10-26

[29 uppgifter manuellt granskade och förbättrade](MATF1_AREA_FACIT_2026-10-26.md). Visa primitiv funktion, båda gränsvärdena och eventuell division med intervallängd. Geometrisk area kräver teckenanalys; 3.80 måste dela vid båda nollställena. 3.49/51/103/84b saknar exakthetskrav och får fullprecisionsmål med fria korrekta avrundningar. 3.288 kräver uttryckligen exakt svar och får bråkformat, inte decimaltolerans. 3.350 lagrar 20+8/π, inte 22,5. 3.84 har två egna delkort: oordnade skärningspunkter och separat area. Båda behåller samma inledning och figur; etiketten som gav bort koordinaterna är borttagen. 3.50/102/103 kan självrättas. Sju nya figurer har kontrollerade koordinater. Bevara individuella nivå-/verktygsbeslut i loggen. Skydd: matf1-area-facit-2026-10-26.test.py och browserfallen.

## Matf1: tappade LaTeX-avgränsare i ledtrådar, 2026-10-26

Ledtrådarna till 19 Matf1-kort hade samma fel som Ma2: ”(x)” och ”(k)” i stället för \(x\) och \(k\), och i 2.28 också ”aequiv bpmod n” i stället för \(a\equiv b\pmod n\). De berörda korten är:

- 1.127 och 1.184, om exponenten av \(x\);
- 16 kombinatorikkort (1.35, 1.102–1.105, 1.109, 1.128, 1.159, 1.197–1.201, 1.203, 1.226 och 1.444), med samma ledtråd om exakt \(k\);
- 2.28.

Ledtrådarna är rättade, och renderingen av \(\pmod\) är kontrollerad i Kunskapsgymmet.

Unicode-matematik i facittext, som A′(x) i 3.83 och y(0) i 4.522, är inte trasig och lämnas orörd.

**Skalfel i tester:** en heredoc i Bash halverar backslash i regexar. Kontrollen i `ma2-kap3-yttervinkel-2026-10-26.test.js` hade därför tyst blivit verkningslös. Testfiler med LaTeX-regexar skrivs med filverktyget, inte med en heredoc.

Skydd: `tools/latex-avgransare-2026-10-26.test.js`, som söker igenom hela Ma2 och Matf1.

## Fellogg 26 oktober: ekvationer, mängder och sparade delkedjor

[Kompletterande slutgranskning av 25 rapporter](FELRAPPORTER_2026-10-26_1400_KOMPLETTERING.md).
Två ekvationer ska jämföras i sin helhet, aldrig bara genom samma högerled.
Ma1 3.194 använder s: ett ensamt 512 eller s²=512 ersätter inte s³=512;
likvärdigt omflyttade led och konstanta multiplar ska godtas. Mängder i 2.22
ignorerar exakt upprepade element, men saknade/extra olika värden är fel.
3.55 behåller flerval. 2.180c är manuell och har ett eget facit.

Delkedjor ska överleva omladdning: spara svar som text, återbygg frågor från
aktuell bank och HTML-escapa den lagrade texten. Återupptagning får inte
dubblera aktuell del eller ge ny XP. Äldre sparningar ska ge tidigare frågor
som sammanhang utan påhittade rätt/fel-markeringar. Testat på 3.93 och fem
följdkedjor. I Fy1 3.121b måste det givna mellanresultatet 1,37 m/s² finnas
även i den korta kedjefrågan. 8.158 behåller huvudfacitets c men varje spelkort
har bara sin egen lösning. Långa formler radbryts utan ändrad matematik.

Skydd: konsumentens `felrapporter-2026-10-26-flow.browser.cjs`,
`felrapporter-2026-10-26.cases.json` och båda apparnas motsvarande browserharness.
Den tidigare 15:31-rättningens figurer, flerval och fysikprecision ska bevaras.

## Ma4: felaktig generell facittext i komplexa tal

Ma4 4.322 hade råd om förändringsfaktor och tid noll trots att uppgiften
handlar om avstånd mellan komplexa tal. Facit är omskrivet och träningsnivån
höjd till 5. Se [felloggen 27 oktober 17:15](FELRAPPORTER_2026-10-27_1715.md)
för kontrollen och sju liknande uppgifter som ännu behöver granskas. Dra inte
slutsatsen att deras matematiska svar är fel bara utifrån standardtexten.

Uppföljning: [Ma4-facit 27 oktober](MA4_FACIT_KOMPLEXA_TAL_2026-10-27.md)
redovisar de sju och fem ytterligare uppgifter. Polära svaren i 4.197 och
4.198 behöver både `polar` och en svarsträng som parsern kan läsa; de
tidigare LaTeX-strängarna kunde underkänna lagrade korrekta svar. Behåll
polär form som formkrav och de befintliga reglerna för reella slutsvar.

## Ma2 kap 3: överlappskontroll av alla figurer, 2026-10-27

Granskarens breda regler (`tools/granska-svg.js`) ger för många träffar för att
användas rakt av, bland annat rutnätslinjer och vinkelheuristik. Filtrera bort
ljusa linjer (luminans över 0,8) och räkna bara mörka linjer genom textens kärna.
Granska alltid träffarna visuellt. En bounding box för en linje är inget bevis
för att linjen korsar texten. Axeltal flyttas inte från sitt skalstreck. De får
i stället vit kant (paint-order="stroke") och ritas sist. Se
[kap 3-loggen](MA2_KAP3_REVISION_2026-10-25.md) och
`tools/ma2-kap3-overlapp-2026-10-27.test.js`.

## Ma4: geometrimall i integrallösningar

I [granskningen av integralfacit 27 oktober](MA4_INTEGRALFACIT_2026-10-27.md)
har sex uppgifter granskats. Generella råd om vinklar och längdenheter hörde
inte till deras lösningar. Ma4 3.11 hade även en ledtråd om asymptoter och
saknade beräkning i delkorten. Den ändrade formuleringen skiljer integralens
tecknade värde från den geometriska arean. Kontrollera liknande fall ett i
taget: att rita en figur kan vara relevant när geometrisk area efterfrågas.

## Ma4: kontrollera svarsenheter vid förändringshastighet

I [sju granskade facit](MA4_FORANDRINGSHASTIGHET_FACIT_2026-10-27.md)
var metoden och de matematiska värdena korrekta. 2.179 angav däremot m²/år
trots att frågan bad om cm²/år. Lösningen använder nu 2700π cm²/år.
Enheter ska kontrolleras mot den faktiska frågan, även när facitets tal är
ekvivalent efter omräkning. Generiska råd om vinklar har tagits bort.

## Ma4: area som ensamt svar när skärningspunkter används som metod

[Granskning av sex areauppgifter](MA4_AREAFACIT_2026-10-27.md): 3.71 bad
om både skärningspunkter och area men hade bara fält för arean. Frågan ber
nu om arean och säger att eleven börjar med punkterna. Facit visar båda
koordinaterna och beräkningen. Acceptera avrundade svar när inget exaktkrav
anges och bevara tidigare bild- och urvalsbeslut för 3.64 och 3.71.

Uppföljning med figurer: [skuggade areor](MA4_SKUGGADE_AREOR_2026-10-27.md).
3.31 visar varför en negativ integral måste byta tecken för geometrisk area;
3.212 visar differensen mellan den övre och undre grafen. De befintliga
figurerna stämmer med lösningarna och har bevarats.

## Ma4: enheter och avrundning i cirkelsektorer

[Cirkelsektorgranskningen](MA4_SEKTORFACIT_2026-10-27.md) visar metod och
resultat för 1.64, 1.167 och 1.172. 1.64 b begär en decimal och har noll
tolerans kring det avrundade målvärdet 11,1. 1.167 och 1.172 anger cm/cm²
i svarsmetadata så att uttryck med rätt enhet kan godtas. Fri avrundning
behålls där uppgiften inte anger någon precision.

## Ma4: avstånd och geometriska mängder

[Sju granskade facit](MA4_KOMPLEXA_MANGDER_2026-10-27.md) tolkar
absolutbelopp som avstånd och anger centrum, radie eller mittpunktsnormal.
Vid delkort ska eventuella beräkningar stå på egna ben. Cirklarna i 4.10,
4.18 och 4.97 stämmer med de granskade lösningarna; tidigare beslut om
genomskinliga cirklar gäller fortsatt. 4.10 och 4.18 är snarlika.

Uppföljning: [sju fler geometriska villkor](MA4_KOMPLEXA_VILLKOR_2026-10-27.md).
Faciten visar avståndsekvationer, kvadratkomplettering eller skärning mellan
kurvor. För maximum i 4.306 visas både övre gräns och ett värde som når den.

## Ma4: rotationsvolym och radier

I [sex rotationsvolymer](MA4_ROTATIONSVOLYM_2026-10-27.md) har standardtext
om potens- och logaritmlagar ersatts med förklaringar av ytter- och
innerradie, integrationsgränser och primitiv funktion. Kontrollera radierna
mot rotationsaxeln och bevara skillnaden mellan exaktkrav och fri avrundning.

Uppföljning: [trianglar och avbildning](MA4_KOMPLEXA_TRIANGULAR_2026-10-27.md).
4.113 visar avstånd och area i respektive del; 4.294 visar hur differensen
mellan två bilder förändras, vilket motiverar längdfaktorn \(\sqrt2\).

## Ma4: flöde som volymändring

I [sex granskade flödesuppgifter](MA4_FLODESFACIT_2026-10-27.md) visar
faciten hur grafens delareor eller integralen ger volym. Vid maximering av
nettovolym ska både stationära punkter och intervallets ändpunkter jämföras;
3.248 redovisar nu alla kandidater. 3.106 har fullprecision på det numeriska
rättningsmålet, och korrekt avrundning och svar med enhet är testade.

Uppföljning: [flödesuppgifter med delar](MA4_FLODE_DELAR_2026-10-27.md).
3.209 a får inte glömma startvolymen; 3.209 b och 3.225 b använder
medelvärde över respektive intervall. Fullprecision lagras för 3.209 a.
Utan uttryckligt precisionskrav gäller appens fria avrundning.

## Ma4: motivera maximum och minimum

Se [sex optimeringsfacit](MA4_OPTIMERINGSFACIT_2026-10-27.md). En stationär
punkt är inte i sig ett bevis för ett extremvärde: kontrollera derivatans
tecken, andra derivatan eller hela det tillåtna intervallet. I 2.205 används
den beräknade roten som numeriskt rättningsmål. 2.131 och 2.205 har samma
lådkontext, och 2.131 är avstängd från ordinarie spelträning. Bevara ID:n.

## Ma2 kap 4: statistikfacit får steglista med rubriker, 2026-10-27

Testerna från 2026-10-13 (`ma2-statistik-matt`, `ma2-statistik-referenser`)
förbjöd steglista i statistikfacit. Det kravet är ersatt av grundinställningen
Ma1 #1.116 och användarens begäran att kapitel 4 ska revideras med facit med
rubriker. Testerna kräver nu en rubrik per steg och en svarsrad när facit har
steglista. Ett bygghjälpmedel får bygga beräkningar gemensamt, men rubrikerna
skrivs per kort. Testet för etappen underkänner rubriker som återanvänds. Se
[kap 4-loggen](MA2_KAP4_REVISION_2026-10-27.md).

## Fy1 kap 4: balansvågar och självrättning nära felsvaret, 2026-10-27

[Åtta balansvågskort](BALANSVAGAR_FYSIK1_2026-10-27.md) (4.902–4.909) prövar
vridmoment genom Alberts och Isaacs vågar. Om ett felsvar ligger nära det rätta
svaret (100 g mot 107 g) kan appens regel med n − 2 värdesiffror godkänna
felsvaret. Välj då `svarVardesiffror` så att felsvaret underkänns, och pröva
felsvaret i webbläsaren.

Kör alltid hela `tools/*.test.js` före push, inte bara ämnets tester. Etapp 4b i
Ma2 kap 4 bröt fyra äldre krav från felrapporter, och de syntes bara i hela sviten.

## Fellogg 28 oktober: automatiskt procentresultat och figurer

[Granskningen](FELRAPPORTER_2026-10-28_1923.md) behåller de generella
resonemangen i Ma1 3.06, 3.58 och 3.190. Ett numeriskt procentresultat
kontrolleras först; därefter jämför eleven sin motivering med facit. Att
öppna lösningen före svar ger ingen XP. Detta kontrollerar inte att den fria
motiveringen är korrekt. 3.544 visar inte längre den härledbara rätvinkeln
vid C; höjdens markering vid H behövs fortsatt. 3.669 visar inte kvadrantnamn
i figuren. Ma4 4.322 var redan nivå 5.

## Fellogg 2026-11-01 18:10: definitionsmängd och facit per del

Se [rapporten med alla bedömningar och kommentarsförslag](FELRAPPORTER_2026-11-01_1810.md).
Ma3 1.93 och 1.98 frågar efter definitionsmängden och rättar därför `x≠2`
respektive `x≠3`, inte talet som utesluts. 1.135 och 1.211 frågar i stället
uttryckligen efter de otillåtna värden som deras fält rättar. Intervall för
funktionsvärden som `−9≤g(7)≤6` jämförs även med `[-9,6]`.

När Kunskapsgymmet visar flera delar tillsammans ska jämförelse av en del
välja motsvarande `spelDelar[i].s`, inte hela huvudfacit; Ma4 2.106:s
delfacit a/b innehåller inte de övriga delarnas svar. Inmatning av uttryck
med ofullständiga parenteser ska varnas före rättning och förhandsvisningen
får inte tyst låtsas att en saknad parentes har skrivits. Enhetscirklarna
4.429, 4.434, 4.442, 4.465, 4.466 och 4.469–4.472 använder synlig mörk
kontrast på vit bakgrund. Tidigare riktade kontroller bevaras.

## Delkedjor och facit per del 2026-11-01

[Granskning och testade uppgifter](DELKEDJOR_OCH_FACIT_2026-11-01.md).
En kort `fraga` får inte ersätta en egen deltext som innehåller särskilda
givna värden, villkor eller figurer. Kedjans synliga delar numreras a/b/c
utan att ändra de ursprungliga ID:n som används för historik och rapporter.
Om delfacit saknas får inte hela huvudfacit användas i stället. Se de
individuella ändringarna och de naturliga beroenden som kvarstår i rapporten.

## Delkortstabell och namngivna svarsfält 2026-11-01

[Fortsatt granskning](DELKORT_TABELL_2026-11-01.md). Ma2 2.436:s tre
delkort använder åter originalets tabell och behåller ordnade x/y-svar. Ma4
3.116 har en figur som endast avser a, och detta sägs vid figuren. Flera
svarsfält i samma delkort visas som svarssteg, inte som nya deluppgifter.

## Heluppgifter med flera svar och manuell komplettering 2026-11-02

[Granskning av åtta uppgifter](HELUPPGIFT_DELFACIT_2026-11-02.md). Även
uppgifter utan `spelDelar` kan ha stegvis rättade fält: använd deras egna
`delfacit` och fall inte tillbaka på huvudlösningen när fler ordnade svar
återstår. För oordnade svarsmängder ska samtliga svar rättas tillsammans;
en föreskriven manuell motivering bedöms därefter, inte hoppas över. Bevara
pågående kontroll när eleven bläddrar i passet och låt inte upprepade klick
registrera resultat i förtid. Vissa värden återkommer oundvikligen i olika
svar, som i Ma1 4.22 och Matf1 4.138; skilj det från att visa nästa lösning.

## Vektorers delfacit 2026-11-02

[Fy1 3.301–3.308](FY1_VEKTORER_DELFACIT_2026-11-02.md): beräkningen av en
resultants x-komposant behöver inte skriva ut krafternas y-komposanter inför
nästa del. Behåll däremot nödvändiga mellanled och ändra inte siffror bara
för att två delresultat naturligt råkar vara lika.

## Ledtrådar för deluppgifter 2026-11-02

[Granskning av ärvda ledtrådar](DELLEDTRADAR_2026-11-02.md): den gemensamma
ledtråden kan avslöja koefficienter eller förklara ett begrepp som efterfrågas
i en senare del, eller vara irrelevant för den aktuella delen. Ge vid behov
varje del en egen `ledtrad`; ändra inte huvudledtråden för hela läraruppgiften.
Kontrollera ledtråden i verklig visning även efter att eleven går vidare.

## Exakta trigonometriska värden 2026-11-02

[Granskning av Ma4 1.20, 1.38, 1.41 och 1.145](MA4_TRIG_EXAKT_FACIT_2026-11-02.md):
exakta trigonometriska värden är inte ekvationer. Facit ska visa den aktuella
additions- eller subtraktionsformeln och insatta standardvärden, utan generell
text om olikheter, ekvationssystem eller periodicitet. Bryt långa matematiska
uttryck på ett sätt som fungerar i mobilvisning. Sammanfallande delsvar kan
bero på ett riktigt trigonometriskt samband.

## Trigonometriska ekvationer 2026-11-02

[Ma4 1.16, 1.68, 1.69, 1.132 och 1.299](MA4_TRIG_EKVATION_FACIT_2026-11-02.md):
förklara grundvinkel, tecken och period i stället för att endast lista svar.
Varje fristående allmänt delfacit måste ange att \(n\) är ett heltal. Vid kvadrerade uttryck måste både positiva och negativa rötter beaktas.

## Fördröjt fokus i svarsrutor 2026-11-02

[Återskapande och rättning](SVARSFOKUS_2026-11-02.md): en fördröjd
fokusflytt får inte ta fokus från en ruta eller knapp som eleven själv har
valt, och en timer från en gammal uppgift får inte påverka en ny. Samma sak
gäller när nästa svarssteg öppnas och när tangentbordsläge byts.

## Fellogg 2026-11-02: koordinataxlar, precision och kontobonus

[Genomgång](FELRAPPORTER_2026-11-02_0837.md). Ma3 3.1201–3.1205 hade en
mörk diagramkant som kunde misstas för x-axeln; etiketter och delstreck ska
följa den faktiska nollaxeln och kurvornas koordinater bevaras. Ma3 4.104,
4.102, 4.114 och 4.118 lagrar beräkningsvärdet och numeriskt format så att
korrekt fri avrundning och längdenheter fungerar. 4.485 och 4.486 har ett
uttryckligt krav på en decimal, vilket inte får kringgås av en bred tolerans.
3.1233 är nu träningsnivå 4. Det angivna inloggningskontot undantas från
rapportbonus i klienten; andra konton och befintlig XP bevaras.

## Fellogg 2026-11-02 13:19: derivator och förväntat värde

[Granskning och rapportkommentarer](FELRAPPORTER_2026-11-02_1319.md):
En derivataetikett som f′(x)= är ett namn på uttrycket, inte ett villkor eller
ett ekvationssystem. Jämför högerleden algebraiskt och acceptera både utvecklad
och faktoriserad derivata, men avvisa avvikande funktionsnamn, variabel,
derivataordning och tecken. Bevara fungerande exaktsvar om algebrabiblioteket
inte laddas. Exempel: Ma3 2.302 a godtar 18x²−2x och 2x(9x−1).

I riskuppgifter måste förväntat värde förklaras som ett genomsnitt, snarare än
som ett säkert faktiskt utfall; enhet och period ska framgå. Beroendeantaganden
måste anges när upprepade sannolikheter kombineras. Undvik irrelevanta
ledtrådar. För extrempunkter används minimi-/maximipunkt. Träningsnivå bedöms
separat från E/C/A-poäng och kan justeras när djupare resonemang krävs.

## Fellogg 2026-11-02 13:38: olika modeller och delfacit

[Genomgång](FELRAPPORTER_2026-11-02_1338.md). Ma3 3.132 har olika givna
hastighetsfunktioner i lärarversionen och delkorten. Kontrollera varje faktiskt
visad fråga, och ge kort med annat scenario eget `rättSvar`; ärv inte förälderns
nyckel. I 3.731 och jämförbara heluppgifter kräver manuella delar uttryckligt
`delfacit`, även om deras lösning redan finns i huvudfacit. Ett tidigare facit
får inte avslöja senare frågor.

Vid kostnadstakt i tkr eller Mkr ska frågan ange önskad enhet, facit ange
samma enhet och rättningsmålet lagra full precision. Kunskapsgymmet hanterar
kr/tkr/Mkr som samma valuta med korrekt skala; kontrollera både korrekt
avrundning och fel enhet. Ma3 3.500 och 3.486 är skyddade av riktade tester.

## Fellogg 2026-11-02 13:52: alternativ saknas i lärarvyn

[Genomgång](FELRAPPORTER_2026-11-02_1352.md). Uppgiftslabbet visar
alternativfältet bara om texten anger alternativval. Frågor som hänvisar till
påståenden eller till ”följande uttryck” måste därför uttryckligen be eleven
välja ett alternativ om de är beroende av listan. Kontrollera lärarkort, facit
och exportunderlag samt Kunskapsgymmets faktiska alternativ. Gör inte om öppna,
självbärande frågor bara för att de har alternativa svar i Kunskapsgymmet.
Ma1 0.89:s utfyllnadsruta är synlig och matematiken korrekt; rapporten saknar
kommentar, så någon mer specifik orsak kan inte fastställas.

## Ma1: fler alternativberoende uppgifter 2026-11-02

[Fortsatt avgränsad granskning](MA1_DOLDA_ALTERNATIV_2026-11-02.md) skyddar
0.51, 0.264, 0.267, 0.280, 0.301, 0.309 och 0.404. Flervalsuppgifter med
ofullständigt underlag i lärarvyn behöver visa alternativen; felalternativens
kommentarer ska förklara varför de är fel. De öppna och självbärande
jämförelseuppgifterna behöver inte göras om till flervalsfrågor.

## Ma1: ytterligare påståenden och areaenhet 2026-11-02

[Genomgång](MA1_DOLDA_PASTAENDEN_2026-11-02.md) skyddar 0.55, 0.87,
0.256, 0.540, 0.740 och 0.744. Påståenden som frågan kräver ska visas i
lärarvyn; varje felval ska få återkoppling som pekar ut dess faktiska fel.
När areans talvärde jämförs vid enhetsbyte måste både ursprunglig och ny
areaenhet anges. Själva arean ändras inte.

## Ma1: modeller och funktioner med dolda alternativ 2026-11-02

[Genomgång](MA1_DOLDA_MODELLER_2026-11-02.md) skyddar 1.1067, 2.15,
2.106, 2.532, 2.533 och 3.13. När en fråga hänvisar till en lista av
funktioner eller modeller ska listan vara synlig i Uppgiftslabbet. Definiera
variabeln i praktiska modeller och skilj en beskrivning av ett funktionsvillkor
från en given relation. Förklara varför varje felalternativ inte passar.

## Ma1: fler beskrivningar och intervall 2026-11-02

[Genomgång](MA1_DOLDA_BESKRIVNINGAR_2026-11-02.md) skyddar 1.121, 1.907,
2.236, 2.287 och 2.319. Visa påståenden när frågan ber eleven välja ett;
ange temperaturens enhet och vad tiden räknas från. Kommentera varje felval
utan att påstå att ett annat funktionsvärde är omöjligt när det bara inte
följer av den givna punkten.

## Ma1: dolda omdömen och modelljämförelse 2026-11-02

[Genomgång](MA1_DOLDA_OMDOMEN_2026-11-02.md) skyddar 1.148, 1.933,
1.939 och 2.341. Visa de påståenden en fråga ber eleven välja bland och ge
specifik återkoppling på felval. När ett påstående gäller två konkreta modeller
kan ett beräknat motexempel visa att slutsatsen är fel, inte bara att den
saknar motivering. I 2.341 är A(20)=20 och B(20)≈44,2.

## Ma1: lika startvärde, årlig förändring och ränta 2026-11-02

[Genomgång](MA1_PROCENT_VILLKOR_2026-11-02.md) skyddar 1.82, 3.210,
3.411, 3.453, 3.454, 3.512 och 3.526. Jämförelse av slutvärden kräver
samma positiva startvärde. En genomsnittlig procentsats får inte bedömas som
konstant årlig ränta utan att detta anges. Nollränta kan göra två alternativ
sanna; ange positiv ränta och om räntan återförs när det krävs för entydighet.
Visa alternativen och ge individuella förklaringar vid felval.

## Ma1: geometri och sannolikhet med dolda alternativ 2026-11-02

[Genomgång](MA1_SANNOLIKHET_GEOMETRI_2026-11-02.md) skyddar 4.47, 4.402,
5.192, 5.212, 5.245, 5.416 och 5.539. Frågor som förutsätter en alternativlista
ska visa den i lärarvyn och ge individuella kommentarer i träningen. Ge gärna
en generell fråga ett konkret ämne; vid avläsningsfel förklarar ”se skalan
snett” orsaken utan att eleven behöver kunna termen parallax.

## Ma1: urval, bortfall och sannolikhet 2026-11-02

[Genomgång](MA1_URVAL_SANNOLIKHET_2026-11-02.md) skyddar 4.550, 5.20,
5.44, 5.81, 5.106, 5.108 och 5.187. Visa påståendena en fråga hänvisar
till och förklara varför varje felval är fel. Bortfall kan snedvrida även en
avsedd totalundersökning; ett slumpurval garanterar inte exakt representation
eller frånvaro av bortfall. Samvariation fastslår inte orsaksriktning.

## Ma1: korrelation, urval och mätningar 2026-11-02

[Genomgång](MA1_SAMBAND_MATNING_2026-11-02.md) skyddar 5.201, 5.202,
5.205, 5.500, 5.567, 7.05 och 7.88. En större undersökning med samma
sneda urval kan minska slumpmässig osäkerhet men behöver inte undanröja
systematisk snedvridning. Använd inte en ovillkorlig garanti för en förändring
som förutsättningarna inte säkrar. Visa alternativa påståenden och kommentera
felval, men bevara självbärande öppna frågor.

## Ma1: korrelation och statistisk signifikans 2026-11-03

[Genomgång](MA1_KORRELATION_BEGREPP_2026-11-03.md) skyddar 5.198, 5.512
och 5.90. Att ett punktmoln är tätare kring en trend räcker inte ensamt för
att jämföra korrelationskoefficienter utan jämförbara förutsättningar. En
korrelation bevisar inte orsak; ett orsakssamband behöver inte heller alltid
synas som en enkel korrelation. Ett p-värde är inte sannolikheten att
nollhypotesen är sann, och statistisk signifikans garanterar varken praktisk
betydelse eller representativt urval.

I [uppföljningen](MA1_KORRELATION_JAMFORELSE_2026-11-03.md) förtydligades
ytterligare 5.07, 5.25 och 5.69. När ett punktmoln beskrivs som tätare får
den relativa spridningen inte ensam avgöra vilket som har starkast linjär
korrelation; i 5.69 anges i stället att A är perfekt negativt och B inte är
det. Kontrollera också diagramrubrikers storlek när bilden skalas för mobil.

I [fortsättningen](MA1_KORRELATION_ENHETER_2026-11-03.md) rättades 5.197,
5.678 och 5.681. Att byta enhet genom att skala variabler med olika positiva
faktorer bevarar korrelationskoefficienten men kan ändra diagrammets visuella
form. Ange avrundning när exakta koefficienter anges till en figur som ger
avrundade värden; kontrollera punkterna numeriskt.

## Olikhetstecken i HTML 2026-11-03

[Genomgång](OLIKHETER_HTML_2026-11-03.md) rättar Ma2 2.1091 och Ma3
2.1152. Ett rått `<` direkt före en bokstav i text som infogas som HTML kan
tolkas som början på en tagg och kapa formeln innan KaTeX hinner se den.
Använd `&lt;` i HTML-text och HTML-renderade alternativ och kommentarer.
Ändra däremot inte maskinläsbara `rättSvar` på detta sätt utan att kontrollera
hur rättningsmotorn läser dem.

## Fellogg 2026-11-03 09:15

[Fullständig genomgång](FELRAPPORTER_2026-11-03_0915.md) skyddar Ma1
5.554 och 5.97, Ma2 3.691, 4.514, 6.10 och 3.2064, Ma3 4.23, 4.274 och
4.548 samt Ma4 2.17. En figur måste visa namngivna hörn, ha läsbar skala
och visa rätt vinkel och längdförhållande. Kontrollera areasatsen numeriskt;
ett facit kan vara fel även om metoden är korrekt. Detaljerade delfacit får
inte ärva generisk vägledning som behandlar en annan uppgiftstyp. För
normalfördelning kan 68-procentsregeln förklaras i ledtråden utan att hävda
att grafritare krävs. Frågor om sant och falskt kan få självrättande
alternativ så eleven vet vilken svarstyp som efterfrågas.

Vid uppföljningen av 3.691 hittades ytterligare omärkta trianglar i Ma2
3.692 och 3.695. [Kontrollen](MA2_TRIANGELHORN_2026-11-03.md) anger
hörnens placering och vilka jämförbara figurer som granskats. En text som
namnger trianglarnas hörn kräver att samma bokstäver syns i figuren.

## Fellogg 2026-11-03 10:34: nivå på ekvationer

[Genomgång](FELRAPPORTER_2026-11-03_1034.md): Ma1 1.1311 har flyttats
från träningsnivå 1 till 2. Eleven måste ställa uttryck lika och sedan lösa en
ekvation med variabeltermer och konstanter i båda leden; lösningen är negativ.
E-poängen är oförändrad. Facit visar ekvationen, omformningen och en kontroll.

## Fellogg 2026-11-03 14:00: ovanliga vinkelbegrepp

[Genomgång](FELRAPPORTER_2026-11-03_1400.md): Ma2 3.495 har `spel:false`
efter önskemålet om att ta bort den från träningen; den finns kvar i
Uppgiftslabbet. I 3.327 och 3.2075 anges summan 90° direkt i stället för att
kräva ordet komplementvinkel. Geometrin och rättningssvaren är oförändrade.

## Fellogg 2026-11-04 07:57: enheter, överslag och träddiagram

[Genomgång](FELRAPPORTER_2026-11-04_0757.md) skyddar Ma1 7.789, 7.435,
7.178, 7.123, 7.147, 7.161, 7.142, 5.607, 2.27 och 2.05. Ange efterfrågad
enhet i både fråga och rättningsmetadata. En exakt angiven förutsättning får
inte av misstag tolkas som krav på exakt slutsvar; bevara ett tillräckligt
precist numeriskt facit och ange svarsformat. Överslag med fria avrundningar
behöver ett rimligt godkänt intervall. Bråkens nämnare i ett sannolikhetsträd
behöver inte vara antal kulor: använd även villkorade sannolikheter. Placera
graderingen intill respektive koordinataxel och kontrollera att grafens
matematiska koordinater inte ändras.


## Ma1: bråkrutin och enkel nivå 1–2, 2026-11-04

[56 nya uppgifter och fullständig kontroll](MA1_BRAKRUTIN_2026-11-04.md)
lägger till #1.1567–1.1622 i `ekv_brak`. Användarens uttryckliga beslut för
denna påfyllnad: nivå 1–2 har enkla bråktermer utan parenteser eller summor
i täljaren. Parenteser börjar på nivå 3; nya nivå 4–5 har x i nämnaren.
Det är ett beslut om progression i dessa nya rutiner, inte en automatisk
omklassificering av alla äldre ekvationer. Förbjudna värden och kontroll i
ursprungsekvationen ska finnas i rationella ekvationers facit. De två gamla
#1.1364/#1.270 har korrekt svar men förbättrade facitrubriker/svarsrad.

Nivå 1–2 kan mängdtränas med avsiktligt snarlika uttryck, men tecken,
nämnare och operationer varieras. Ekvivalenta färdigförenklade polynom
accepteras; oförkortade bråk och osamlade termer är inte färdiga svar.
Bevara explicit exakthetskrav när ekvationen efterfrågar ett bråksvar.
Skydd: `ma1-brak-rutin-2026-11-04.test.js` och browserharnessen/cases i båda
repona, samt konsumentens tidigare `brakuttryck.test.js`.


## Fy1 kapitel 2–3: enhetsfacit, 2026-11-04

[Granskning och alla ID](FY1_KAP23_FACIT_2026-11-04.md). Samtliga 71 enhetsuppgifter följer nu den nya numrerade facitmallen, inklusive 110 egna delfacit. Återinför inte den tidigare onumrerade fysikprosan: FACITMALL.md 2026-11-04 är det senare beslutet. Kontrollera att varje delfacit har en egen komplett svarsruta; 2.227 ska sammanfatta p=1, q=2 och faktorn 18. Bevara 2.12:s avsiktligt olika givna data och resultat mellan huvuduppgift och kort b. 2.10 måste ange årsmodellen som ”sådana år” hänvisar till. Långa enhetskedjor behöver brytas även om KaTeX i sig accepterar dem.

### Fy1 mätnoggrannhet: fullständiga frågor och osäkerhet (2026-11-04)

Se `FY1_MATNOGG_FACIT_2026-11-04.md` för samtliga 68 ID. Kontrollera avklippta slutsatser i frågor (2.250/251), visa härledningen innan approximativa osäkerhetsformler används och skilj strikt mindre än från högst (2.273: 41 ark). Regression kräver digitalt verktyg och en läsbar graf (2.46). Ett avvikande mätvärde ska undersökas, inte automatiskt strykas. Använd TeX:s `\lt`/`\gt` för jämförelser i HTML-facit.

## KG – topplistan ska uppdateras medan den visas (2026-11-04)

Se konsumentens `docs/TOPPLISTA_UPPDATERING_2026-11-04.md`. Topplistan hämtades endast vid öppning/periodbyte. Den får nu 30-sekunders uppdatering i synlig vy, knapp och hämtningstid. Bevara öppna klasser och ignorera sena svar från tidigare perioder. Klassbidragets tak är avsiktligt; ändra inte XP-regler för att rätta gammal visningsdata. Jämför samma elev och samma tidsperiod innan profil, adminhändelser och dygnsbokföring bedöms som fel. Publika periodlistor stämde inbördes vid kontroll; eventuell skillnad mot privata elevresultat är fortfarande outredd. Skydd: `tools/topplista-uppdatering-2026-11-04.browser.py`.

## KG – antal uppgifter i lärarens Just nu (2026-11-04)

Se konsumentens `docs/JUST_NU_UPPGIFTER_2026-11-04.md`. Kolumnen Uppgifter i dag visar godkända profilförsök i alla kurser från beständig dygnsbokföring, svensk kalenderdag. Noll ska vara 0, saknat RPC-fält ska vara streck; använd inte trunkerad profilhistorik som exakt dygnsräknare. Behåll gruppbehörighet och tillgången till offline-elevers antal. SQL `2026-11-04-fokus-uppgifter.sql` behöver installeras; den ändrar inga poäng. Lokala integrationstester och browserprov skyddar tidsperiod, gruppavgränsning, äldre SQL och mobilvisning.

## Fy1 densitet: delindelning, mellanled och grafmodeller (2026-11-04)

[Alla 178 ID och kommentarer](FY1_DENSITET_FACIT_2026-11-04.md). Den nya facitmallen gäller också densitet. Läs den faktiska frågan: antalet delkort säger inte alltid hur många delar huvuduppgiften har. 2.90 behöver volymantagandet före del a. Bevara fullprecisionsnycklar även när slutsvaret visas avrundat. 2.99:s avläsningskoordinater måste ligga inom grafen. Luftbubblor ger för stor volym, alltså en punkt under masslinjen, inte över. Skilj neutralt flytande vid likhet från strikt flytvillkor i 2.91; använd yttervolym för undanträngt vatten och materialvolym för massa. Grafkonstruktion/linjeanpassning ska tillåta GeoGebra; 14 sådana uppgifter är korrigerade. Skydd: `tools/fysik1-densitet-facit-2026-11-04.test.js` och de äldre numeriska densitetstesterna.

## Fy1 medelhastighet: kompletta delfacit och grafiska ekvationer (2026-11-04)

[Alla 92 ID och kommentarsförslag](FY1_MEDELHASTIGHET_FACIT_2026-11-04.md). Bevara fullständiga svarsrutor på delkort och skilj vägsträcka från förflyttning. Lika långa delsträckor ger inte ett vanligt medelvärde av farterna; lika långa tidsperioder gör det. Förklara tidsstart vid fördröjd start, dubbel sträcka vid eko och summan av längder vid fullständig tågomkörning. 2.301 c, 2.303 och 2.315 ska ha grafisk ekvationslösning med GeoGebra tillåtet och kontroll i ursprungsmodellen. Använd ≈ vid avrundade mellanled, och behåll oavrundade värden i fortsatta beräkningar. Numerisk täckning för varje huvudnyckel: `tools/fysik1-medelhastighet-facit-2026-11-04.test.js`.


## Fy1 kapitel 2–3: mobilfacit och HTML-tolkning av TeX (2026-11-04)

[Slutkontroll, alla 522 ID och kommentarer](FY1_KAP23_SLUTKONTROLL_2026-11-04.md) kompletterar områdesgranskningarna. KaTeX utan syntaxfel räcker inte: mät radbredd med båda apparnas faktiska CSS, även i huvudfacitets indragna delavsnitt. 77 uppgifter behöver ytterligare radbrytningar. I 3.222 tolkades TeX-strängen `&gt` av HTML som > innan KaTeX kördes; placera alignmenttecknet efter vänsterledet. 3.65 har fyra frågor och ska ha fyra uttryckliga delar. Bevara 3.388:s exakta hastighet 142/11 i den efterföljande beräkningen; avrundade mellanled får inte jämställas med exakta resultat. Skydd: `tools/fysik1-kap23-slutkontroll-2026-11-04.test.js` och browserharnessen.

## Fy1 blandade kopplingar: fullständiga svar och egna kortdata (2026-11-04)

[Alla 26 ID, 37 delkort och kommentarer](FY1_BLANDADE_KOPPLINGAR_FACIT_2026-11-04.md). Sammanfatta samtliga efterfrågade strömmar/spänningar i varje svarsruta (8.18, 8.87, 8.90). Skilj totalström från grenström. Fristående kort får inte använda saknade tal eller kretsbeteckningar (8.54 d, 8.126 b/c, 8.130 d). Bevara kortens egna givna mellanvärden: 8.43 c/d och 8.53 d kan avsiktligt ge något andra resultat än huvuduppgiften. Behåll full precision i huvuduppgiftens mellanled (8.256). Numeriska nycklar, toleranser, verktygsval och nivåer är verifierade och oförändrade. Skydd: `tools/fysik1-blandade-kopplingar-facit-2026-11-04.test.js` och browserharnessen. [Inventeringen](FACIT_INVENTERING_2026-11-04.md) prioriterar resterande kopplingsfacit och Ma4; indikatorer på gammal mall är inte belägg för räknefel.

## Fy1 elektrisk effekt och energi: enheter, delkort och precision (2026-11-04)

[Alla 80 ID och 78 delfacit med kommentarer](FY1_ELEFFEKT_FACIT_2026-11-04.md). Stegvis facit enligt FACITMALL.md gäller även äldre effektuppgifter. Redovisa båda sökta storheterna i svarsrutan (8.98 b/c, 8.594, 8.600, 8.605). Visa W → MW efter SI-insättning (8.98). Ledtrådar ska inte kräva P=UI när effekten redan är given (8.194, 8.202, 8.205, 8.39 a, 8.97 b, 8.446 b, 8.449 b, 8.461 b). Delkortens egna avrundade data gäller, även om huvudfacit använder full precision. 8.659 ska lagra 500·√(0,50/400), inte avrundade 17,7; verklig rättningsfunktion verifierar korrekta 1–5 värdesiffror. Bevara orimligt driftfall i 8.98 som modellkritik och konstant-resistansvillkoret för lampor. Det gamla testförbudet mot numrerade fysikfacit ersätts av FACITMALL.md 2026-11-04. Skydd: `fysik1-eleffekt-facit-2026-11-04.test.js`, browserharnessen och konsumentens rättningstest.

## Fy1 ems och inre resistans: enheter och egna kortdata (2026-11-04)

[Alla 48 ID och 48 delkort med kommentarer](FY1_EMS_FACIT_2026-11-04.md). 8.225 ska ha Ω i både facit och svarEnhet, inte A. 8.162 och 8.164 ska ha alla efterfrågade värden i svarsraderna. 8.99 c får inte kräva den saknade resistansen från huvudfrågan. Bevara kortens egna mellanvärden i 8.95, 8.162, 8.402, 8.403, 8.407 och 8.409. 8.10:s linjeanpassning/kortslutning och 8.13:s maxeffekt visas grafiskt; 8.13 a tillåter GeoGebra men inte rutin-kort b. Bevara 8.10 som labbuppgift och befintliga nivåbeslut. 8.406 måste räkna om lampströmmen efter ändrad polspänning. Skydd: `fysik1-ems-facit-2026-11-04.test.js`, browserharness och konsumentens enhetsrättningstest.

## Fy1 effektandelar och varierad batteriträning (2026-11-04)

[14 förbättrade och 12 nya uppgifter, alla kommentarer](FY1_VERKNINGSGRAD_FACIT_2026-11-04.md). 8.237 söker inre värmeandel; ledtråden får inte peka på yttre effekt. 8.242 jämför inre med yttre effekt, 8.243 yttre med total. 8.45:s fyra delkort ska ha egna fullständiga svar. 8.729 ska summera I²r·t för varje intervall, inte kvadrera medelström. 8.732 använder polspänningen för motorn och accepterar sina tre angivna tabellvarianter. 8.735 har två fysiska strömrötter, men den mindre ger högst verkningsgrad; graf/GeoGebra och två ordnade fält bevaras. 8.736 väljer cellkoppling utifrån verkningsgradskrav, inte maximal effekt. Nya 8.727–8.738 har individuellt bedömda nivåer; fler steg i sig motiverar inte nivåhöjning. Skydd: efficiency-facit- och efficiency-rattning-testerna.

## 4 november: flygplansfigurer, pilfjäder och redan rättad alternativvisning

Se [fellogg 14:04](FELRAPPORTER_2026-11-04_1404.md). Fy1 3.73/3.93 har handritade sidovyer med cockpit, vingar, motor och landningsställ. Anpassa givna värden till varje delkort: 3.73 a/b får inte ärva den begränsade banlängden 800 m; 3.73 d får inte visa den gamla accelerationen; 3.93 c har 78 m/s och får inte ärva 68 m/s eller 1156 m. Alla figurkopior, inklusive `spelIntro`, måste uppdateras. 3.88:s fjäder är speglad medan pilspetsen pekar framåt. 3.88/3.93 anger nu konstant acceleration, modellen som facit redan använde. Inga svar eller nivåer ändrades.

Ma1 0.879 är redan rättad den 2 november: `Välj ett alternativ` gör att lärar- och exportunderlaget visar de fyra uttrycken. Ny kontroll visar inget nytt fel. Ta inte bort formuleringen utan att verifiera den faktiska alternativrenderingen. Skydd: `fellogg-2026-11-04-1404.test.js` och tidigare test från 2 november. Browserkontroller måste kräva renderad KaTeX och HTML-doctype; frånvaro av `.katex-error` räcker inte för att upptäcka ett fel i själva testvyn.

## 4 november: absorberad dos – facitstruktur, avrundning och egna delvärden

[Manuell granskning av 20 dosuppgifter och åtta kretsuppgifter](FY1_ABSORBERAD_DOS_FACIT_2026-11-04.md), totalt 39 huvud-/delfacit. I 9.380 b är 2,125 J cirka 2,13 J, inte 2,12 J; den numeriska nyckeln var redan korrekt. Det fristående kortet anger 14 Gy och ska fortfarande ge 2,1 J. Samma princip gäller 9.97 och 9.373: kortets egna givna värden styr det egna facit. 9.373 a använder skillnaden mellan startantal och kvarvarande kärnor, inte konstant startaktivitet gånger tid. Temperaturökning i 9.363/9.365 b behandlas utan Celsius-offset. Formelledtrådar i begreppsfrågorna 9.155/9.156/9.167 får inte avslöja rätt alternativ. Inga svar, frågor eller nivåer ändras i omgången.

Skydd: `fysik1-absorberad-dos-facit-2026-11-04.test.js`, tidigare stråldos-/kopplingstester och konsumentens `fysik1-absorberad-dos-rattning-2026-11-04.test.js`. Kontrollera även bredden hos inre KaTeX-displayelement och granska de långa formlerna visuellt; en sida utan horisontell överströmning räcker inte ensam.

## 4 november: Ma2 2.291 löses med pq-formeln

Lärarens metodönskemål: [2.291](FELRAPPORT_MA2_2291_2026-11-04.md) använder nu pq-formeln med p=−17, q=60 och kontroll av talen 5 och 12. Den gamla faktoriseringen var korrekt; återinför den inte som enda metod. Den specifika beställningen om algebraisk pq-lösning prioriteras här framför den generella grafiska facitmetoden. Verktyg och svar är oförändrade. Fem jämförelser är matematiskt kontrollerade; 2.502 behöver fortfarande en utförligare rotberäkning vid en kommande Ma2-omgång. Skydd: `ma2-pq-2291-2026-11-04.test.js`.

## 4 november: Ma2 – pq som normalmetod framför gissade faktorer

Användaren förtydligade efter 2.291 att faktorisering inte ska vara standard när faktorer måste gissas. 26 huvuduppgifter och tre delkort har fått pq-formeln med insättning och rottolkning. Utbrytning, konjugatregeln, kvadratrotsmetoden och redan given produktform behålls där de passar. FACITMALL.md har ett uttryckligt undantag för algebraisk Ma2-lösning; lägg inte tillbaka krav på grafisk huvudmetod eller faktorgissning här. Se [fullständig ID- och kommentarslista](MA2_PQ_METOD_2026-11-04.md) och JSON-listan över återstående sökkandidater. Regression: `tools/ma2-pq-metod-2026-11-04.test.js`.

## Ma2 pq, runda 2 (4 november)

[25 åtgärdade uppgifter, två delkort och sex metodjämförelser](MA2_PQ_RUNDA2_2026-11-04.md). Bevara prövning av extralösningar och förklaringar av öppna/slutna intervall. I 2.488 är x den längre sidan enligt bilden: x(x−2)=48. I 2.65 avser streckningen krävd höjd inklusive marginal, inte fordonets egen höjd. I 2.1148 är division med x+1 tillåten eftersom produkten är 5; återinför inte påståendet att den förlorar lösningar. 2.338 anger sekunder och meter. 2.342 har geometrifamilj, 2.730 lösningsformel och 5.21 träningsnivå 3. Skydd: `tools/ma2-pq-runda2-2026-11-04.test.js`.

## Ma2 pq, runda 3 (4 november)

[16 åtgärdade huvuduppgifter, åtta delkort och sex metodjämförelser](MA2_PQ_RUNDA3_2026-11-04.md). 2.05 b:s fristående kort använder egna koefficienter, inte hänvisning till a). 2.302 har ordnade fält med tydliga etiketter och stigande ordning. 2.164 ska behålla både positiva och negativa heltalspar; 2.485 ska gå tillbaka från två u-värden till fyra x-rötter. 2.692 bevarar kvadratrotsmetoden respektive utbrytning i a/b, pq används i c. 3.182:s nollvinkel förkastas och tidigare figurfix bevaras. 3.510 söker hela bron, inte bara x. 2.245/2.303 har korrigerad familj, 2.05 har träningsnivåerna 2/1/2. Skydd: `tools/ma2-pq-runda3-2026-11-04.test.js`. De sex metodjämförelserna är inte slutgranskade mot hela facitmallen.

## 5 november: likformighet och GeoGebra i statistikfacit

Användaren vill minska mängden uppgifter som enbart söker längdskala och hellre fråga efter sidlängder, med variation och ibland förhållanden. När statistiska mått beräknas ska facit visa hur GeoGebra används, särskilt för Sx. Bedöm begreppsfrågor och givna normalfördelningsparametrar individuellt. Se [pågående granskning och kommentarer](MA2_LIKFORMIGHET_STATISTIK_2026-11-05.md); sökträffar är inte automatiskt fel.

## 5 november: felrapporter, avrundning och funktionsetiketter

[Alla rapporter och kommentarsförslag](FELRAPPORTER_2026-11-05_0758.md). Ma2 1.1133 ska acceptera V(t)= och V= med samma funktion; respektera olika namn och variabler. 6.10 och sex jämförelser om intervallet ±1 standardavvikelse tillåter 68 % när avrundning inte anges. 3.43 frågar efter förhållandet och 3.639 efter en sidlängd; återinför inte obligatorisk skalnotation. 3.2116 har en figur. 4.348 använder Sx och visar GeoGebra; 4.116 visar sannolikhetskalkylatorns vänsterarea. 7.21 b gäller expansionskärlets volym och 7.411 har en dörröppning i väggen.

## 5 november: första särskilda statistikomgången

[4.05, 4.10, 4.14 och 4.28](MA2_STATISTIK_GEOGEBRA_2026-11-05.md) anger hur man läser av Sx och andra efterfrågade mått i GeoGebra. 4.14 tillåter nu GeoGebra och miniräknare; Sx är cirka 6,44 före och 1,92 efter att 24 tas bort. Delkort behöver egna instruktioner, men facit i a får inte avslöja svaret i b.

## 5 november: begripliga normalfördelningsintervall

[Ma2 4.87 och fem jämförelser](FELRAPPORT_MA2_487_2026-11-05.md): beskriv de mittersta 90 procenten genom att 5 procent ligger under den nedre gränsen och 5 procent över den övre. Det fristående b-kortet frågar direkt efter längden som 5 procent är kortare än; c frågar efter längden som 5 procent är längre än. Använd inte ett oförklarat ”symmetriskt 90 %-intervall”. Båda kortens facit beskriver GeoGebras sannolikhetskalkylator och avslöjar inte det andra kortets svar. 4.72, 4.117, 4.215 och 4.2125 har förtydligats på motsvarande sätt. Test: `tools/ma2-normalintervall-2026-11-05.test.js`.

## 5 november: GeoGebra i statistikfacit med verkliga skärmbilder

[Första omgången, 11 uppgifter](MA2_STATISTIK_GEOGEBRA_BILDER_2026-11-05.md). GeoGebras svenska Classic-statistikpanel visar stickprovsstandardavvikelse på raden **s**, inte Sx; facit ska förklara att detta är Sx och skilja det från σ. Markera kalkylbladets värden → stapeldiagramknappen → Envariabelanalys → Σx. 4.450 och 6.09 har riktiga skärmbilder med respektive uppgifts data, i `bilder/`; inkludera bildfilerna vid synkning. 4.453 ska lista alla 15 observationer, inte bara fem olika storlekar. Svar, toleranser och nivåer bevarades. Test: `tools/ma2-geogebra-statistik-2026-11-05.test.js`. Hela statistikbanken återstår att gå igenom.

## 5 november: tabell- och diagramdata i statistikfacit

[Ma2 4.328–4.332](MA2_STATISTIK_GEOGEBRA_TABELLER_2026-11-05.md): varje huvuddel och fristående kort visar hur uppgiftens egna observationer matas in och efterfrågat mått fås fram i GeoGebra. Upprepa värden enligt frekvens, läs typvärde från Stolpdiagram och beräkna kvartilavstånd från Q3−Q1. Q1=0 och Q3=2,5 för 4.330 är kontrollerat i GeoGebra. 4.328 c har en riktig beskuren skärmbild som visar Medel och s utan att visa senare d-svaret. Kopiera `bilder/geogebra-statistik-vantetider-2026-11-05.png` vid synkning. Test: `tools/ma2-geogebra-tabellserie-2026-11-05.test.js`.

## 5 november: tabell- och diagramdata, andra omgången

[Ma2 4.333–4.337](MA2_STATISTIK_GEOGEBRA_TABELLER2_2026-11-05.md): alla huvuddelar och delkort visar hur observationerna matas in, hur man hittar typvärdet i Stolpdiagram och hur övriga mått tas fram. 4.334 c har riktig GeoGebra-skärmbild med Medel = 15 och s ≈ 2,6458 utan att avslöja senare d-svar. Kopiera `bilder/geogebra-statistik-plantor-2026-11-05.png` med banken. Test: `tools/ma2-geogebra-tabellserie2-2026-11-05.test.js`.

## 5 november: tabell- och diagramdata, tredje omgången

[Ma2 4.338–4.342](MA2_STATISTIK_GEOGEBRA_TABELLER3_2026-11-05.md): huvuddelar och delkort beskriver inmatning och avläsning av respektive mått. 4.340 c har en riktig GeoGebra-skärmbild med Medel = 190 och s ≈ 7,0711 utan att avslöja senare d-svar. Kopiera `bilder/geogebra-statistik-koppvolymer-2026-11-05.png` med banken. Test: `tools/ma2-geogebra-tabellserie3-2026-11-05.test.js`.

## 5 november: GeoGebra utan att prova parametrar

[Normalfördelning 4.13, 4.104, 4.287, 4.260, 4.263 och 4.2046](MA2_NORMALFORDELNING_DIREKT_2026-11-05.md): läs av gränsen direkt i sannolikhetskalkylatorn för en jämförelsefördelning med kända parametrar och använd avståndet till medelvärdet, i stället för att upprepat justera okänt μ eller σ. Var tydlig med att parametrarna är tillfälliga hjälpmedel och visa beräkningen efteråt. 4.260:s exakta 84 % ger σ ≈ 20,11146; 20 g ska fortfarande godtas. 4.2046:s avrundade 2,2 % ger ≈ 6,95 och tidigare 7 ska också godtas. 4.263:s avrundade andelar ger cirka 510,004 och 9,998; även 510 och 10 godtas. 4.72 och 4.87:s övre delkort ska fortsatt beskriva intervallet självständigt. Banktest: `tools/ma2-normalfordelning-direkt-2026-11-05.test.js`; rättningstest i Kunskapsgymmet: `tools/ma2-normalfordelning-direkt-rattning-2026-11-05.test.js`.

## 5 november: normalfördelningsgränser och andelar

[Ma2 4.45, 4.53, 4.57, 4.70, 4.95, 4.218 och 4.237](MA2_NORMALFORDELNING_GRANSER_2026-11-05.md): när en gräns söks, ange sannolikheten efter likhetstecknet i GeoGebras sannolikhetskalkylator och läs av X-gränsen. När en andel söks, mata in gräns(er) och läs av sannolikheten. Övre 12 % motsvarar vänsterarea 0,88. 4.70:s cirka 75,5 kan avrundas till 76 om resultatet är heltal; båda godtas. 4.95 c:s fristående figur och egna 10 %-andelar bevaras. Skydd: `tools/ma2-normalfordelning-granser-2026-11-05.test.js`.

## 5 november: fler konkreta GeoGebra-avläsningar

[Ma2 4.81, 4.89, 4.116, 4.117, 4.151, 4.152, 4.178 och 4.2086](MA2_NORMALFORDELNING_YTTERLIGARE_2026-11-05.md) visar konkreta parametrar och fält i sannolikhetskalkylatorn. I 4.178 används sannolikheten cirka 0,0668 från skola A som högerarea för skola B före avrundning; gränsen är cirka 97 poäng. Delkort för 4.116, 4.117 och 4.151 har egna steg utan facitläckage. Test: `tools/ma2-normalfordelning-ytterligare-2026-11-05.test.js`.

## 5 november: mittersta andelar och precis avrundning

[Ma2 4.38, 4.176, 4.177, 4.216, 4.231 och 4.44](MA2_NORMALFORDELNING_MITTEN_2026-11-05.md): en andel i ett intervall räcker inte för att entydigt bestämma båda gränserna; ange att de mittersta värdena söks. Facit visar GeoGebras vänsterareor och tolerans 0,1 godtar både tidigare heltalsgränser och verktygets precisare värden. 4.44:s tidigare 654,4 avrundades felaktigt till 655; GeoGebras andel 0,8186 ger cirka 654,9 och därmed 655 kattungar. Svarsnycklarna bevaras. Banktest: `tools/ma2-normalfordelning-mitten-2026-11-05.test.js`; rättningsmotorn testas i Kunskapsgymmet.

## 5 november: flerledade normalfördelningsmodeller

[Ma2 4.26, 4.27, 4.66 och 4.106](MA2_NORMALFORDELNING_FLERDELADE_2026-11-05.md): ange GeoGebras parametrar, välj rätt område och visa hur resultatet tolkas. 4.26 b-kortet har sin egen andel 5,02 % och får inte hänvisa till osynlig a; modellens ungefärliga antal ska inte beskrivas som exakt utfall. 4.27 a söker direkt en jämförelsegräns i GeoGebra utan att prova σ; b har egen given σ = 3. 4.66 b räknar själv ut σ från givna gränser och tillåter GeoGebra. 4.106 skiljer en modells förväntade andel från ett faktiskt stickprov. Test: `tools/ma2-normalfordelning-flerdelade-2026-11-05.test.js`.

## 5 november: standardavvikelse från ett mittenintervall

[Ma2 4.07, 4.19, 4.37, 4.51, 4.69, 4.304 och 4.2045](MA2_NORMALFORDELNING_SIGMA_MITT_2026-11-05.md): använd vänsterarea (1 + mittenandelen)/2 i GeoGebras sannolikhetskalkylator med tillfälligt μ = 0 och σ = 1. Läs av jämförelsegränsen och dividera det verkliga avståndet till medelvärdet med gränsen. Avrundade uppgiftsandelar ger ofta en standardavvikelse som ligger nära men inte exakt på äldre facit: rättningen ska godta båda. Varje delkort ska ha sin egen förklaring. Test: `tools/ma2-normalfordelning-sigma-mitt-2026-11-05.test.js` och Kunskapsgymmets rättningstest.

## 5 november: standardavvikelse från diagram och tabell

[Ma2 4.451, 4.455 och 4.456](MA2_STATISTIK_GEOGEBRA_DIAGRAM_2026-11-05.md): visa varje observation som ska in i GeoGebras kalkylblad; ta med upprepningar enligt frekvens och beräkna först skillnader vid parade mätningar. I svensk Envariabelanalys visar raden s stickprovets Sx, medan σ avser populationsstandardavvikelse. Test: `tools/ma2-geogebra-sx-diagram-2026-11-05.test.js`.

## 5 november: GeoGebra och ändrade datamaterial

[Ma2 4.46, 4.97, 4.157, 4.371 och 4.373](MA2_STATISTIK_GEOGEBRA_FORANDRING_2026-11-05.md): ange varje värde och hur Envariabelanalys öppnas; raden s visar Sx. Visa beräkningar före och efter ändringen och förklara vad som händer. I 4.97 måste full precision behållas: 3·3,87 är 11,61 medan 3√15 ≈ 11,62. Fristående kort behöver egen arbetsgång. Det tidigare valet av Sx i `STATISTIK_SX_2026-10-14.md` och samtliga svar bevaras. Test: `tools/ma2-geogebra-sx-forandring-2026-11-05.test.js`.

## 5 november: frekvenstabeller, histogram och små stickprov

[Ma2 4.14, 4.306, 4.364, 4.365 och 4.366](MA2_STATISTIK_GEOGEBRA_HISTOGRAM_2026-11-05.md): visa hur varje observation eller intervallmittpunkt upprepas enligt frekvens i GeoGebra. Histogrammens mittpunkter ger uppskattningar, inte exakta ursprungliga mätvärden. 4.306:s korrekta Sx-metod och 75 % bevaras; en enda andel i ett litet stickprov bevisar inte normalfördelning. 4.14 var korrekt utan ändring. Test: `tools/ma2-geogebra-histogram-sx-2026-11-05.test.js`.

## 5 november: tabeller och diagram, fjärde omgången

[Ma2 4.343–4.347](MA2_STATISTIK_GEOGEBRA_TABELLER4_2026-11-05.md): varje delkort visar inmatningen i GeoGebra och hur dess mått hittas. Typvärdena i 4.345 och 4.347 kommer från högsta frekvens och de oordnade svaren bevaras. Alla lika värden ger Sx = 0 i 4.344. Test: `tools/ma2-geogebra-tabellserie4-2026-11-05.test.js`.

## 5 november: jämförelser och frekvenser, femte tabellomgången

[Ma2 4.349–4.353](MA2_STATISTIK_GEOGEBRA_TABELLER5_2026-11-05.md): 4.349–351 har självständiga GeoGebra-steg i alla delkort, med korrekta frekvenser och Sx. I 4.352–353 ges färdiga percentiler och de efterfrågade svaren kan läsas och beräknas direkt utan påhittade rådata. Test: `tools/ma2-geogebra-tabellserie5-2026-11-05.test.js`.

## 5 november: jämförelser med och utan en observation

[Ma2 4.241, 4.299 och 4.302](MA2_STATISTIK_GEOGEBRA_JAMFORELSE_2026-11-05.md): visa varje datamaterial och dess avläsning på raden s i GeoGebra. 4.299 d använder Beas fem kvarvarande tider och Sx ≈ 0,62. 4.302 behåller undantaget att en redan noll standardavvikelse förblir noll. Tidigare Sx-svarsnycklar och ordnade fält bevaras. Test: `tools/ma2-geogebra-sx-jamforelse-2026-11-05.test.js`.

## 5 november: antaganden för fördelning och sammanslagna stickprov

[Ma2 4.65, 4.102, 4.114, 4.121 och 4.213](MA2_STATISTIK_MODELLANTAGANDEN_2026-11-05.md): sammanslagna Sx beror på gruppstorlek och ska inte utan vidare antas lika med gruppernas Sx. 4.102 och 4.114 anger nu antal och räknar med n−1. Medelvärde och standardavvikelse bestämmer inte en svanssannolikhet utan fördelningsantagande: 4.213 anger normalmodell och visar sannolikheterna i GeoGebra. Detta ersätter tidigare bedömningar utan ändring i `STATISTIK_SX_2026-10-14.md`. Test: `tools/ma2-statistik-modellantaganden-2026-11-05.test.js`.

## 5 november: normalfördelningens gränser och svansar, ytterligare en omgång

[Ma2 4.153, 4.2092–4.2094, 4.2126–4.2127](MA2_NORMALFORDELNING_GRANSER2_2026-11-05.md): visa parametrar och vänsterområde eller intervall i GeoGebra, samt sannolikhetsfältet när en gräns ska läsas av. 4.2126 behövde ett explicit normalfördelningsantagande; standardavvikelse och medelvärde räcker annars inte för en svanssannolikhet. Normalparametern σ får inte bytas mot rådatamåttet Sx. Test: `tools/ma2-normalfordelning-granser2-2026-11-05.test.js`.

## 5 november: normalfördelning och avrundade tumregler

[Ma2 4.2042–4.2044, 4.2047, 4.2049–4.2051](MA2_NORMALFORDELNING_PRECISION_2026-11-05.md): avrundade normalfördelningsandelar får inte behandlas som exakta när frågan anger ett exakt procentvillkor. 4.2044 ger cirka 27 flaskor; tidigare 26 godtas som ungefärligt. 4.2051:s gräns för 2,2 % är σ ≈ 4,965, medan σ = 5 ger cirka 2,275 %; både 4,97 och avrundat 5 godtas. 4.2043 godtar både tidigare heltalsgränser och GeoGebras precisare värden. 4.2050 anger inte Omars fördelning och får inte påstå en viss percentil. Detta preciserar de tidigare tumreglerna i `MA2_STATISTIK_S1_2026-10-25.md`. Test: `tools/ma2-normalfordelning-precision-2026-11-05.test.js` och verklig rättning i Kunskapsgymmet.

## 5 november: tolka normalfördelningsområden i GeoGebra

[Ma2 4.2120–4.2125](MA2_NORMALFORDELNING_TOLKA_2026-11-05.md): ange parametrar, val av vänster-/högerområde eller intervall och vilket fält som ska användas. En sökt gräns fås genom att mata in sannolikheten efter likhetstecknet och läsa av X-gränsen. Ett antal från en sannolikhetsmodell är en uppskattning. Test: `tools/ma2-normalfordelning-tolka-2026-11-05.test.js`.

## 5 november: spridning i listor och diagram

[Ma2 4.175, 4.386, 4.387, 4.389 och 4.461](MA2_STATISTIK_GEOGEBRA_VISUELLT_2026-11-05.md): visa hur de avlästa observationerna analyseras i GeoGebra och jämför raden s. 4.387 använder intervallmittpunkter med diagrammens frekvenser och resultatet är en uppskattning; 4.389 visar att ett tillägg exakt vid medelvärdet minskar en positiv Sx. Test: `tools/ma2-geogebra-sx-visual-2026-11-05.test.js`.

## 5 november: lådagram med uttrycklig kvartilkonvention

[Ma2 4.355, 4.357 och 4.360–4.362](MA2_STATISTIK_GEOGEBRA_LADAGRAM_2026-11-05.md): för 4.361–362 anges hur medianen av varje halva kan kontrolleras separat i GeoGebra enligt frågans kvartilkonvention. 4.362 har exakt de två möjligheterna 4 och 5, i valfri ordning; 4.360 har fem värden och därför ett entydigt medelvärde trots att lådagram i allmänhet inte bestämmer medelvärdet. Delkorten i 4.361 ärver GeoGebra/miniräknare från huvuduppgiften. Test: `tools/ma2-geogebra-ladagram-2026-11-05.test.js` och konsumentens kortexpansionstest.

## 5 november: regressionstest efter tillagd figur

[Ma2 S5:s figurkontroll](MA2_STATISTIK_TEST_FIGURER_2026-11-05.md): testets historiska antal 27 var föråldrat efter att felrapporterade 3.2116 fick en figur. Testet kräver nu samtliga ursprungliga 27 figurer och 3.2116, utan att förbjuda fler figurer. `tools/ma2-s5-2026-10-25.test.js` passerar.

## 5 november: GeoGebra för svansar och intervall

[Ma2 4.254, 4.255, 4.258, 4.259, 4.262 och 4.264](MA2_NORMALFORDELNING_OMRADEN_2026-11-05.md): visa normalparametrar och rätt område i GeoGebra, omvandla andelen och bevara precision innan beräkning av förväntat antal. I 4.255 ger exaktare andel cirka 45,5 och därmed ungefär 46; både 45 och 46 godtas. Test: `tools/ma2-normalfordelning-omraden-2026-11-05.test.js` och konsumentens rättningstest.

## 5 november: fyllningsgränser och följdberäkningar

[Ma2 4.256, 4.257, 4.261, 4.285 och 4.286](MA2_NORMALFORDELNING_FYLLNING_2026-11-05.md): ange GeoGebras normalmodell och områden. 4.261:s exakta 2,3 % ger cirka 257,98 g; även 258 godtas. I 4.285 ger exakt 0,13 % nytt medelvärde cirka 504,046 g, cirka 429 färre påsar och 80,9 kg extra mjöl; tidigare avrundade svar 504, 428 och 80 godtas. 4.256:s 81,85 % ger σ cirka 6,002, och både detta och 6 godtas. Detta preciserar tidigare avrundade lösningar. Test: `tools/ma2-normalfordelning-fyllning-2026-11-05.test.js` och konsumentens rättningstest.

## 5 november: grundläggande normalfördelning med GeoGebra

[Ma2 4.06, 4.08, 4.20, 4.39, 4.80, 4.94, 4.99, 4.105 och 4.115](MA2_NORMALFORDELNING_GRUND_2026-11-05.md): visa parametrar och områden i GeoGebra. 4.08 anger nu att de mittersta 95,4 % söks och godtar både heltalsgränser och precisare värden. De mer precisa andelarna ger cirka 63 personer i 4.20 och 27 påsar i 4.39; tidigare avrundningar 64 och 28 godtas också. Test: `tools/ma2-normalfordelning-grund-2026-11-05.test.js` och konsumentens rättningstest.

## 5 november kl. 11.34: vimpel, yttervinkel, längdenheter och statistikfacit

[Alla rapporter, jämförelser och kommentarsförslag](FELRAPPORTER_2026-11-05_1134.md): 3.2140 anger sidornas mittpunkter; 3.322 har tydligt namngivna vinklar och en granskad figur. 3.670 har 7 längdenheter men elevens exakta inmatning är okänd; `7 l.e.` underkändes tidigare. 3.269/290/664/666/668/670 anger nu svarsenheten längdenheter. Kunskapsgymmet normaliserar enhet/enheter, längdenhet/längdenheter och l.e./le endast när denna svarsenhet efterfrågas. 4.137:s ledtråd utgår från given modell; 4.28:s huvudfacit är odelat medan separata delkort behålls. Liknande 3.16, 4.139 och 4.143 är också förtydligade. Test: `tools/ma2-felrapporter-2026-11-05-1134.test.js`, konsumentens rättningstest och enhetsregressioner.

## 5 november: självständiga normalfördelningskort

[Ma2 4.72, 4.197, 4.215, 4.231, 4.298 och 4.301](MA2_NORMALFORDELNING_DELKORT_2026-11-05.md): varje kort visar sin egen GeoGebra-avläsning och behåller givna förutsättningar. 4.197 anger att mittenintervallet söks; 4.301 anger normalfördelning även för klass B i huvudfråga och spelintro. 4.72, 4.197 och 4.215 godtar både tidigare heltalsgränser och mer precisa avläsningar. 4.231 var redan korrekt. Test: `tools/ma2-normalfordelning-delstatus-2026-11-05.test.js` och konsumentens rättnings-/korttest.

## 5 november: programanknutna normalfördelningsuppgifter

[Ma2 5.17, 5.24, 5.38, 5.48, 5.53 och 5.65](MA2_NORMALFORDELNING_PROGRAM_2026-11-05.md): visa parametrar, sannolikhetsområde och avläsning i GeoGebra. Mittenintervall måste vara tydligt angivna även på separata delkort; 5.53:s övre gräns anger nu vilket intervall som avses. Tidigare avrundade gränser och GeoGebras precisare avläsningar godtas. Test: `tools/ma2-normalfordelning-program-2026-11-05.test.js` och konsumentens rättningstest.

## 5 november: programanknutna mätvärden och Sx

[Ma2 5.41, 5.66, 5.71, 5.94 och 5.110](MA2_STATISTIK_PROGRAM_SX_2026-11-05.md): visa inmatning och raden s i GeoGebras Envariabelanalys. I 5.41 kontrolleras kvartiler med medianen i vardera halvan; huvudfacit är odelat men korten har egna facit. 5.66 visar varför ett extremvärde kan ge större Sx trots oförändrad median och kvartilavstånd. Test: `tools/ma2-statistik-program-sx-2026-11-05.test.js` och konsumentens rättningstest.

## 5 november: programmens normalmodeller och referensintervall

[Ma2 5.70, 5.74, 5.84, 5.93, 5.107, 5.127, 5.132, 5.175 och 5.180](MA2_NORMALFORDELNING_PROGRAM2_2026-11-05.md): visa GeoGebras intervall eller svans och tolka uppskattat antal som modellresultat. 5.175 använder oberoende, komplementhändelsen och logaritmer för att direkt bestämma minst 15 provsorter. Test: `tools/ma2-normalfordelning-program2-2026-11-05.test.js` och konsumentens rättningstest.

## 5 november: programmens percentiler och mittenintervall

[Ma2 5.115, 5.139, 5.144, 5.156, 5.165 och 5.168](MA2_NORMALFORDELNING_PROGRAM3_2026-11-05.md): ange att ett mittenintervall söks och visa hur vänsterandelar matas in och gränser avläses i GeoGebra. Rättningen accepterar tidigare avrundade gränser och verktygets precisare värden. Test: `tools/ma2-normalfordelning-program3-2026-11-05.test.js` och konsumentens rättningstest.

## 5 november: ytterligare gränser och andelar i GeoGebra

[Ma2 4.122, 4.155, 4.181, 4.184, 4.196, 4.214, 4.232, 4.251 och 4.252](MA2_NORMALFORDELNING_GRUND2_2026-11-05.md): visa område och avläsning i GeoGebra. 4.251 och 4.252 godtar både tidigare heltalsgränser och mer precisa värden; 4.252:s 97,72 % ger cirka 165,99. 4.196 och 4.214 var redan korrekta direktberäkningar. Test: `tools/ma2-normalfordelning-grund2-2026-11-05.test.js` och konsumentens rättningstest.

### 2026-11-05: Lägesmått med GeoGebra
För tabeller och frekvensdiagram ska facit visa hur varje observation matas in och hur medelvärde och median läses i envariabelanalysen. För typvärde kan högsta stapeln användas. En huvudfråga utan delfrågor får ett samlat facit även om träningsläget delar upp svaret; separata kort ska ha fristående lösningar. Granskade exempel och kontrollvärden finns i `MA2_STATISTIK_GEOGEBRA_LAGESMATT_2026-11-05.md`.

### 2026-11-05: Median när ett värde tas bort
Att medianen är robust mot storleken på ett extremvärde innebär inte att medianen nödvändigtvis ändras lite när en observation tas bort. Materialet 1, 100, 1000 har median 100; utan 1000 blir medianen 50,5. Formulera uppgiften så dessa två situationer inte blandas ihop. Se `MA2_STATISTIK_GEOGEBRA_LAGESMATT2_2026-11-05.md`.

### 2026-11-05: Ma2-standardavvikelse utan krav på formeln
Användaren har förtydligat att eleverna inte behöver kunna eller känna igen formeln för standardavvikelse. Detta ersätter tidigare beslut att exponera kvadratsummor och nämnare i Ma2-frågor, ledtrådar och facit. Behåll beräkningen Sx men använd GeoGebra och visa inmatning och avläsning. 4.283 och 4.284 har konstruerats om. Se [granskning och samtliga ändrade uppgifter](FELRAPPORTER_2026-11-05_1243.md).

Svar på en fråga om flera onamngivna vinklar ska inte kräva en viss ordning: 3.173 och 3.172 är uttryckligen svarsmängder. När varje svar har en namngiven roll behålls ordnade fält.

### 2026-11-05: abstrakta längdenheter vid koordinatavstånd
Om koordinater saknar fysisk skala och en fråga ber om en längd kan `svarEnhet: längdenheter` användas för att godkänna bland annat l.e. och längdenheter. Sätt inte metadatan på koordinater eller där frågan anger en fysisk enhet. Exakta rotsvar måste testas i Kunskapsgymmets riktiga numeriska tolk. Se [rapport 12:56](FELRAPPORTER_2026-11-05_1256.md).

### 2026-11-05: korrekt avrundning av heltalsavstånd
Ett exakt heltalsresultat kan ha en korrekt avrundning till en värdesiffra som skiljer sig från heltalet, exempelvis 54 m → 50 m. När uppgiften inte kräver exakt svar eller särskild precision och avser en uppmätt storhet kan den avrundningen läggas till som ett separat `svarTabell`-värde. Använd inte en bred tolerans och tillämpa inte regeln generellt på exakta antal. Kontrollera enheter och separata träningskort. Se [rapport 13:35](FELRAPPORT_MA2_2026-11-05_1335.md).

## 5 november: GeoGebra-skärmbilder i resten av envariabelfacit

[60 Ma2-uppgifter med lägesmått, standardavvikelse och lådagram](MA2_STATISTIK_GEOGEBRA_SKARMBILDER_2026-11-05.md) visar nu GeoGebra steg för steg med riktiga skärmbilder: kalkylblad, inmatning, Envariabelanalys, Σx och avläsning. Frekvenstabeller skrivs med värden i kolumn A och antal i kolumn B. Rubrikerna nämner uppgiftens data. Bilderna kan tas utan Playwright med `GGB_WEBB=1` (geogebra.org). I 4.284 rättades kontrollvärdet för kandidaten 50 till 2,83.

## 5 november: regression och korrelation med GeoGebra-skärmbilder

[11 Ma2-uppgifter](MA2_REGRESSION_GEOGEBRA_BILDER_2026-11-05.md) (4.138, 4.139, 4.141, 4.146, 2.372, 2.773, 4.383, 4.400, 4.2098, 4.2107, 4.2129) visar Tvåvariabels regressionsanalys steg för steg med riktiga skärmbilder: x i kolumn A och y i kolumn B, Regressionsmodell, ekvationen och r med Σx. Tunna delkortsfacit i 4.138 och 4.139 har fått steglista och svarsrad. Lådagramsuppgiften 4.362 har fått Envariabelanalys med bilder.


## Ma1: ren talrutin i bråk och procent, 2026-11-05

[36 huvuduppgifter / 108 kort](MA1_TALRUTIN_2026-11-05.md), #0.1266–0.1301,
är avsiktlig mängdträning på nivå 1–2 för samtliga Ma1-spår. Användaren vill
ha vanliga a), b), c) utan extra twister: gör inte om dessa till textproblem
för att undvika heuristikens likhetsflaggor. Bråkfrågorna kräver exakt värde
men accepterar ekvivalenta bråk/decimaler. Procentandelar har numeriskt
svar med enheten %, inte det äldre breda procentformatet. Bråkkorten har
ett motiverat räknarundantag eftersom just bråkproceduren tränas; procent
tillåter miniräknare. Varje del har eget facit, ledtråd och verktygsmetadata.
Skydd: `ma1-talrutin-2026-11-05.test.py` i master och motsvarande `.test.js`
i konsumenten, med riktiga delkort och rättningsfunktioner.


## Alternativberoende jämförelser och lådagram, 2026-11-05 kl. 16:14

[Alla 14 granskade ID:n och kommentarer](FELRAPPORTER_2026-11-05_1614.md).
Sju Ma1- och fyra Ma2-frågor behöver synliga alternativ i lärarvy/export.
Frågan måste uttryckligen säga ”alternativ” enligt befintlig presenter;
”Välj alla som stämmer” räckte inte. Gör inte samtidigt om självständiga
öppna frågor som Ma1 0.36 och Ma2 4.52/103 till flerval.

Ma2 4.2143: av lådagrammets maxvärde 6 följer inte att nästan ingen ligger
över 5,5. Beskriv bara median och kvartilavstånd som diagrammet säkrar.
Ma2 4.2084: villkoret att det rättade värdet fortfarande är störst krävs
för lösningens nya maxvärde 38; tidigare kunde ett annat värde vara högre.
Rätta alternativ är oförändrade. Skydd: `fellogg-2026-11-05-1614.test.js`,
webbläsartestet med samma namn och tidigare dolda-alternativ-/flervalstester.

### 2026-11-05: flera lösningar i ett fält per lösning
Svar med flera lösningar ska inte vara fritext med varierande facitformat ({-3,0,3}, x=-2,0,2, a=2 och b=3). Använd ett svarsfält per lösning: svarsstruktur "mängd" med etiketten x (valfri ordning) eller "ordnad" med namngivna fält (a, b). Kunskapsgymmet godtar då även hela svaret samlat i ett fält. Se [FELRAPPORTER_2026-11-05_2156.md](FELRAPPORTER_2026-11-05_2156.md).

### 2026-11-06: symbolknapparna skriver ^()
Knapparna xⁿ och ·10ⁿ i Kunskapsgymmet skriver `^()`. Varje strikt svarsformat måste godta exponenter i parentes (`x^(3)`), annars underkänns svar som ser exakt ut som facit. `förenklat_polynom` rättades för 1.1014; se [FELRAPPORTER_2026-11-06_0824.md](FELRAPPORTER_2026-11-06_0824.md).

## Saknat underlag och dolda alternativ, 2026-11-06

[42 granskade, 28 åtgärdade, alla ID:n och kommentarstexter](SAKNAT_UNDERLAG_2026-11-06.md).
27 alternativberoende frågor får `visaAlternativ: true`. Ordet ”alternativ” räcker inte alltid: givna påståenden A/B kan felaktigt tolkas som en redan utskriven lista. Flaggan går före denna heuristik men efter skydden mot tomma och rena bokstavslistor. Använd bara efter manuell kontroll; öppna frågor ska förbli öppna.
Fy1 3.32 behöver uttryckligen konstant acceleration under fartökning och inbromsning för facits räta linjer och 120 m. Matf1 4.513 får relevant ledtråd och räknare; tidigare kontroll av differentialekvation på intervall bevaras. Skydd: `saknat-underlag-2026-11-06.test.js` och motsvarande webbläsartest.

## Ma1 kapitel 0: mängdträning med 1–4 delar i stigande svårighet, 2026-11-06

[86 uppgifter / 208 kort](MA1_KAP0_MANGDTRANING_2026-11-06.md), #0.1302–0.1387, plus felrapport 08:31.
Mängdträning i kapitel 0 är vanliga beräkningar, ibland en uppgift och ibland a)–d), där a) är
enklast och varje del har en egen `traningsniva` i stigande ordning. Bygg inte alla flerdelade
uppgifter som tre likvärdiga delar (rapport 0.02, som nu är a)–d) med nivå 1, 2, 2, 3).
”Strikt” används inte i Ma1-banken: skriv **mellan** i fetstil i frågor och vanligt ”mellan”
i facit (rapport 0.125). ”Strikt växande” i Ma3–Ma5 är kvar. Elevexempel med fel räkneordning
visar elevens mellanresultat (−7·(−5)), inte en parentes som eleven aldrig skrev (rapport 0.62).
Skydd: `tools/ma1-kap0-mangdtraning-2026-11-06.test.js` i båda repona.

## Förkortade svar: svarsformatet `förkortat_uttryck`, 2026-11-06

[Ma3c 1.1078–1.1099](MA3C_KAP1_MANGDTRANING_2026-11-06.md). Med `uttryck` godtas allt som är
algebraiskt lika med facit, alltså även en avskriven oförkortad fråga. När frågan ber eleven
förkorta eller skriva som ett enda bråk ska `svarFormat: "förkortat_uttryck"` användas. Då krävs
också att täljare och nämnare saknar gemensam faktor och att svaret inte är en summa av bråk.
Kravet gäller **bara** dessa uppgifter (användarens fråga 2026-11-06). Andra uttryckssvar behöver
inte vara förkortade. Byt inte äldre uppgifter till formatet utan granskning.
Skydd: `KG_TEST_MA4_SVAR` i Kunskapsgymmet (`tools/kg-sjalvtester.cjs`) och
`tools/ma3c-kap1-mangdtraning3-2026-11-06.test.js`.

## Ma1 kapitel 1: mängdträning i algebra, 2026-11-06

[52 uppgifter / 120 kort](MA1_KAP1_MANGDTRANING_2026-11-06.md), #1.1623–1.1674, fyller de tunnaste
algebraområdena som undervisas nu: ekvationer, förenkling, multiplikation, värdet av uttryck och formler.
Upplägget är detsamma som i kapitel 0: 1–4 delar med stigande träningsnivå. Ekvationsfacit avslutas med
en kontroll VL = HL. Faktorisering och mönster tas i egna omgångar. Formatet `faktoriserat` kräver inte
största gemensamma faktor, så bygg inte enfältsdrill i faktorisering med det formatet. Skydd:
`tools/ma1-kap1-mangdtraning-2026-11-06.test.js` i båda repona.

## Ma1 – blandningar och ekvationsproblem, 2026-11-06

[Tio nya problem 1.1675–1.1684](MA1_EKVATIONSPROBLEM_2026-11-06.md), nivå 4–5, med SVG och kontrollerande stegfacit. Bevara variationen: tillsats av ren vätska, två halter, urtappning/ersättning, avdunstning följd av tillsats, kassor, rabattkedja, gemensamt stängsel, kabeldelar, paus under ikappkörning och två erbjudanden. Oljan ingår i hela volymen (1.1675); tappad blandning tar med glykol (1.1677); bredd är mellanresultat men längd söks (1.1681); mötet sker under pausen och tiden räknas från 09.00 (1.1683). Alla tillåter miniräknare. Test och browserprov: `ma1-ekvationsproblem-2026-11-06.*`.

## Bryta ut största faktor: svarsformatet `största_faktor`, 2026-11-06

[Ma1 1.1685–1.1704](MA1_FAKTORISERING_2026-11-06.md). Läraren vill att eleverna bryter ut **största
möjliga** faktor. Formatet `faktoriserat` godtar 2(6x²+9x), så faktoriseringsdrill i ett enda svarsfält
ska använda `svarFormat: "största_faktor"`. Det formatet kräver en produkt där varje parentes saknar
gemensam talfaktor och gemensam variabel. Ma1:s äldre tvåfältsuppgifter är omgjorda till ett fält
(användarbeslut samma dag), utom 1.261 som kräver en viss första term. Ma2:s `faktoriserat` är oförändrat.
Skydd: `KG_TEST_STORSTA_FAKTOR`, `tools/storsta-faktor-2026-11-06.browser.cjs` (KG) och
`tools/ma1-faktorisering-2026-11-06.test.js` (master).

## Ma2 normalfördelning med digitala verktyg: ingen uppmaning att använda GeoGebra, 2026-11-06

[Felrapport 10:00](FELRAPPORTER_2026-11-06_1000.md), 4.2122–4.2126. Läraren: ”de ska inse det själva”.
Frågetexterna i `normalfordelning_digitala_verktyg` säger inte ”Använd GeoGebra” eller ”med GeoGebra”.
Facit och ledtrådar får visa GeoGebra-metoden, och `geogebra: true` står kvar. Frågor där GeoGebra är själva
ämnet behålls (vilka värden som ska skrivas in, tolka en GeoGebra-uträkning, beskriv metoden i GeoGebra).
Samma dag utvidgat till hela Ma2 (65 uppgifter till): har en uppgift `geogebra: true` ska eleven själv förstå
att GeoGebra ska användas. Skriv alltså inte ”Använd GeoGebra” eller ”med GeoGebra” i nya Ma2-frågor. ”Använd Sx” får stå. Skydd: `tools/ma2-felrapporter-2026-11-06-1000.test.js`.

## Ord före ett talsvar, felrapport Ma2 4.2090, 2026-11-06

Frågan ”Under vilken vikt säljs en limpa billigare?” har facit 320,3 g (340 − 1,6449 · 12 ≈ 320,26), och det är rätt.
Eleven skrev att svaret var rätt avrundat, men rapporten innehåller inte själva svaret. Kunskapsgymmet godtog redan
320,3, 320,3 g, 320,26 och x ≈ 320,3. Däremot underkändes ”under 320,3 g”, ”ca 320,3” och ”320,3g.”.
Facit och uppgiften är oförändrade. Kunskapsgymmet godtar nu ca, cirka, ungefär, omkring och runt före talet. Jämförelseord
(under, över, högst, minst, mindre/mer än …) godtas bara när samma ord står i frågan. Talet rättas som vanligt.
”gr” godtas inte som gram, eftersom det betyder grader i Kunskapsgymmet. Skydd: `KG_TEST_MA4_SVAR`.

## Ma2: okänt medelvärde får inte bara gissas, 2026-11-06

[4.257 och fyra nya uppgifter 4.2148–4.2151](MA2_MEDELVARDEN_2026-11-06.md). Visa intervallets bredd i standardavvikelser och procentbanden som motiverar placeringen innan ett medelvärde matas in i GeoGebra. Alternativ numerisk sökning börjar i intervallets mitt och motiverar riktningen. Bevara symmetrin, villkor som väljer spegelplacering och skillnaden mellan nytt medelvärde och sänkning. Procentbanden är avrundade; låt inte 81,85/81,86 % bli ett falskt facitfel. 4.257 kräver två decimaler eftersom fri heltalsavrundning annars godtar den andra lösningen 6. Sex nya bilder från riktig GeoGebra, utan urklippsåtkomst. Uppgiftslabbets lokala bankbilder löses mot `APP_ROOT` även efter kursadressbyte. Skydd: `tools/ma2-medelvarden-2026-11-06.test.js` och `.browser.cjs`. Den nya författarkällan gäller framför äldre generatorer för 4.257.

## pq-formeln i alla kurser, aldrig abc-formeln, 2026-11-06

[Alla banker och en genomgång i Kunskapsgymmet](PQ_FORMELN_2026-11-06.md). Läraren: ”Vi använder PQ-formeln i alla kurser, inte ABC.” Visa division till normalformen x² + px + q = 0 och pq-formeln. Inget (−b ± √(b² − 4ac))/2a, ingen abc-diskriminant och inte ordet ”lösningsformeln” eller ”andragradsformeln”. Skydd: `tools/pq-formeln-2026-11-06.test.js`.

## Fellogg 9 november: lokalt g, kompletta svarsfält och blandade textdelar

[Alla 21 rapporter och riktade jämförelser](FELRAPPORTER_2026-11-09_0758.md).
Lokalt g på Mars/månen ska anges när formelsamlingen inte entydigt ger uppgiftens
värde. Beräknade `svarTabell`-alternativ för Mars 3,71/3,72 behåller samma enhets-
och precisionsregler; vidga inte toleransen generellt. Fy1 4.190 har två
rekommenderade värdesiffror utifrån 78 kg och ett förenligt avrundat slutsvar.
Positionstidsgrafers tidsaxel ska ligga vid s=0 även när negativa positioner visas
(3.452/3.453).

Uttrycksformat måste följa funktionens delkort (Ma2 2.259/2.629), och varje
namngiven parameter måste få ett svarsfält (Ma4 2.52: a och b). Ma2 4.279 gäller
exakt likhet: fri grov avrundning får inte förbruka ett annat svar i en oordnad
mängd. Alla sex ordningar samt dubbletter skyddas med browserfall.
Manuellt bedömda delar får textarea även i blandade heluppgifter (Ma4 4.38).
Ord för små antal accepteras bara i avgränsade numeriska antalsfrågor utan enhet.
Tangentderivator måste använda samma radianenhet i intervall och svar (1.345).
Polynomfrågor anger reell domän när komplexa rötter inte ingår (4.333).
Skydd: `tools/felrapporter-2026-11-09.test.js`, browserharness och cases.json.

## 10 november: precision ska komma från data och massmarkering i felloggen

[Alla sex rapporter, jämförelser och kommentarer](FELRAPPORTER_2026-11-10_0824.md).
Fy1 3.217:s sju siffror och 4.73 c:s fyra siffror kom från facit och ska inte
återinföras. Använd oavrundade mål och relevanta mätdata. Vid subtraktion av
26 och 20 cm är förlängningen 6 cm med en värdesiffra. 7.144 b behöver inte få
ett påhittat precist mellanresultat för att vara självständigt; ge originaldata
och räkna med kvoten mellan värmekapaciteter. 7.139 a behåller sitt uttryckliga
heltalskrav; 1715 godtas. 8.439–8.444 är märkt fördjupning med modell och `spel:false`.

Felloggens massknapp använder samma granskning som enskilda rader och får bara
behandla öppna grupper. Sparfel får aldrig presenteras som genomförd granskning.
Skydd: `felrapporter-2026-11-10.browser.cjs` med cases samt
Kunskapsgymmets `fellogg-alla-2026-11-10.browser.cjs`.

## Fellogg 2026-11-10 08:28: faktorisering med ledande koefficient och jämna tal

[Genomgång](FELRAPPORTER_2026-11-10_0828.md). Ma3c 1.41 c: ett andragradspolynom med ledande koefficient
skild från 1 faktoriseras i facit via faktorsatsen. Först normalform, sedan pq-formeln och en grafisk kontroll.
Visa uttryckligen hur koefficienten kommer med, alltså 3(x − 2/3) = 3x − 2. Facit får aldrig säga bara ”identifiera faktorer”.
En deluppgift som ska multipliceras ut får inte heta ”Förenkla eller faktorisera” när uttrycket redan är faktoriserat.
Använd formatet `förenklat_polynom`. Ma1 1.982: problem om jämna eller udda tal skriver talen som 2n eller 2n + 1, så att
antagandet är inbyggt, och kontrollerar att n blir ett heltal. Skydd: `tools/fellogg-2026-11-10.test.js`.

## Fy2 längdkontraktion: specifika steg och rätt observatör (10 november)

[27 manuellt omskrivna facit och kvarvarande ID:n](FY2_LANGDKONTRAKTION_FACIT_2026-11-10.md).
Börja inte slentrianmässigt med Lorentzfaktorn: 6.16 frågar efter jordens tid
och behöver bara t=L/v. Identifiera konkret egenlängden och observatören.
6.21:s tidigare maskinfacit 100 m var fel; rätt längd är cirka 98,9598 m.
Fråga efter en decimal och godta 99,0, inte 100 eller 101 m. 6.22:s mätning
är samtidig i tågets referenssystem, inte fotografiskt utseende. Bevara
6.12:s två beräknade tabellalternativ. Skydd: browserfallen med prefix
`fy2-langdkontraktion-facit-2026-11-10`.

Uppföljning samma dag: områdets sju återstående uppgifter och deras delfacit
är klara, alltså 34/34 i längdkontraktion. I 6.52 ska samtidighetstransformationen
ange vilken port som subtraheras och vilken riktning som är positiv. Bortre minus
bakre portens stängning ger −35,6 ns i stångens system; ett positivt belopp utan
ordningsdefinition förklarar inte varför bortre porten stängs först.

## Fy2 tidsdilatation: konkreta facit och rätt klocka (10 november)

[Alla 34 uppgifter och GPS-delarna](FY2_TIDSDILATATION_FACIT_2026-11-10.md)
är omskrivna enligt facitmallen. Skilj mellan jordtid och egentid med hänvisning
till de faktiska händelserna i uppgiften. Tidskvoten är inte alltid jordtid delad
med skeppstid: i 6.10 sker händelserna på samma plats på jorden. 6.302:s
halveringstid ska inte blandas ihop med medellivslängden i 6.324. 6.55 b söker
signalavståndsfelet c·δt, inte en exakt positionsavvikelse för en GPS-mottagare.
Fråga inte efter egentid i ledtrådar till rena gamma- eller signalavståndsfrågor.
Skydd: `fy2-tidsdilatation-facit-2026-11-10.test.js`, browserharness och cases.

## Ma1 0.167: beskriv operationsföljden tydligt (10 november)

[Rapport och fem jämförelser](MA1_0_167_2026-11-10.md). 0.167 ber eleven lägga
samman 4 och 2 och sedan dividera 48 med resultatet. Skriv operationerna som
två meningar och förklara parentesens funktion utan ”divisor”. Rätt svar och
öppen lärarfråga bevaras; detta ersätter inte beslutet om dolda alternativ.

## Fy2 relativistisk energi: färdiga facit och konsekvent modell (10 november)

[Alla 37 ID:n och 12 delfacit](FY2_RELATIVISTISK_ENERGI_FACIT_2026-11-10.md)
är omskrivna. Förklara om energin är viloenergi, total eller kinetisk innan
formeln väljs. Ingen Lorentzfaktor behövs i rena viloenergi-/massdefektfrågor.
6.53 avser efter rättningen en konstantfartspassage efter accelerationen; under
själva accelerationen finns inget enda vilosystem/gamma för hela sträckan.
6.36:s K/c² är en massekvivalent i vägens system, inte ändrad vilomassa.
6.54:s livstid bygger på konstant effekt; 6.56:s ring ska inte längdkontraheras
som en rak stav. Skydd: `fy2-relativistisk-energi-facit-2026-11-10.test.js`
och motsvarande faktiska browserfall.

## A-uppgifter på nivå 4–5: konstruktion och rättning, 2026-11-10

[15 uppgifter / 38 kort](A_UPPGIFTER_2026-11-10.md) i Ma3c (2.1285, 3.1271–3.1273, 4.609, 4.610, 1.1100) och Fy1 (3.746, 4.910,
4.911, 5.637, 5.638, 6.565, 7.231, 8.739). Användaren vill ha välkonstruerade A-uppgifter i de centrala områdena, inte i små
specialområden. Kontrollera alltid idén mot banken först: två planerade uppgifter fanns redan (2.51, 6.22). Delarna går i stigande
nivå och den sista är A på nivå 5. Ett behövt mellanresultat skrivs i delkortets fråga men inte i huvuduppgiften. Fysikfacit lagras
oavrundat. Ett facit avrundat till n + 2 värdesiffror ger dubbelavrundning (5,08 underkändes mot 5,085). Ett heltalsfacit som 580 m
med `svarVardesiffror` godtar 600 som avrundning. Sätt `null` och tolerans när ett näraliggande givet tal annars blir rätt.
Skydd: `tools/a-uppgifter-2026-11-10.test.js`.

## A-uppgifter, omgång 2: tal som tål avrundade mellanresultat, 2026-11-11

[6 uppgifter / 17 kort](A_UPPGIFTER_2026-11-11.md) i Fy1 (4.912, 5.639, 5.640, 7.232, 3.747, 5.641). När en senare del
bygger på ett tidigare svar räknar eleven ofta vidare med sitt avrundade delsvar. Välj talen så att slutsvaret blir detsamma med
två och tre värdesiffror, oavsett om eleven använder det exakta eller det avrundade mellanresultatet. Mellanresultatet bör alltså
ligga nära ett avrundat värde (som 24,03 m eller 80,99 °C), inte nära en avrundningsgräns. I första utkastet gav 25 m i stället
för 24,89 m farten 56 km/h i stället för 57 km/h. Skriv mellanresultatet i delkortets fråga med en värdesiffra mer än svaret.
Kontrollera också idéerna mot banken: fyra planerade uppgifter fanns redan (4.398/4.547, 5.78/5.272, 5.366, 3.657).
Skydd: `tools/a-uppgifter-2026-11-11.test.js`.

## AI-bank: entydig sökordning och synliga rutnät, 2026-11-11

[Åtta nya uppgifter](AI_BANK_2026-11-11.md), AI 1.01–1.02, 2.01–2.03 och
3.01–3.03. Ange grannordning, tie-break, stoppvillkor och vad ett besök är.
Besöksnummer från 1 får inte förväxlas med g(start)=0. Alfa–beta returnerar
ibland gränser, inte exakta interna minimaxvärden. Alla labyrinter använder
mörka 1,5 px SVG-rutlinjer och samma start-/mål-/väggmarkeringar.
Första omgången är lärarbank med manuella helhetsfacit, inte gymkort.
Skydd: `tools/ai-bank-2026-11-11.test.js`.

## AI: användarens förenklade layout, 2026-11-11

[Revision av åtta och fem nya uppgifter](AI_BANK_REVISION_2026-11-11.md).
Ersätter tidigare S/G-bokstäver med grön/röd ruta och färgförklaring.
Frågor skrivs kort som a), b), c); algoritmernas grundregler förklaras inte
i uppgiftstext. Behåll den ordning som behövs för ett entydigt facit.
Spelträd använder SCEN:s upp-/nedåtriktade trianglar, nodnamn utanför;
MAX/MIN endast i symbolförklaringen. Alla 39 delar har egna facit/ledtrådar.

## AI: söklägen, flera rätta alternativ och terräng, 2026-11-11

[Tolv nya uppgifter](AI_VARIATION_2026-11-11.md), 1.06–1.09, 2.06–2.11,
3.04–3.05. Nästa-ruta-uppgifter visar hela öppna listan och g/h för ett givet
sökläge. Skilj känt g i sökningen från kortaste g som efterfrågas i en fristående
f-uppgift. Alternativ ska fånga specifika feltankar och ha förklarande kommentarer.
Ange uttryckligen när flera alternativ är rätta. Låt inte terrängexempel lära
ut ”undvik alltid is”: båda utfallen finns. Unika löv-ID:n gör beskärning tydlig.
De två rapporterade textlikheterna gäller avsiktligt olika figurer, se rapporten.

## AI: enhetliga inledningar, färgade träd och fler uppgifter, 2026-11-11

[Lärarkommentarer och 26 nya uppgifter](AI_PAFYLLNAD_2026-11-11.md). Lärarens beslut:
varje figuruppgift inleds med ”Labyrinten/Trädet/Grafen/Spelträdet söks igenom med
<algoritm> (ordning …)”. Startnoden i ett sökträd är grön och målnoderna röda, med
färgförklaring, som i labyrinterna. Kö-, stack- och prioritetsköuppgifter beskriver
stegen i ord (”lägg in A, B och C → ta ut en nod → …”). Tabeller har `class="data"`
och vänsterställda celler. Alternativ i huvudtexten skrivs som A., B., … och inte som
`<ol>`, eftersom appen visar `<ol>` som a), b), … och de då förväxlas med deluppgifter.
Ett delkort som behöver ett tidigare delsvar får det i sin fråga.
Skydd: `tools/ai-pafyllnad-2026-11-11.test.js`.

## AI: UCS ingår inte, 2026-11-11

Användarbeslut: informerad sökning tränas bara med girig bäst först och A*. Använd
inte UCS (eller Dijkstra) i uppgiftstext, alternativ, facit, ledtrådar eller
områdesnamn. Billigaste väg kan fortfarande efterfrågas utan algoritmnamn.
Skillnaden mellan girig bäst först och A* visas med terräng eller kantkostnader;
i små rutnät med enhetskostnad blir vägarna oftast lika långa.
[Omskrivna uppgifter och 20 nya](AI_PAFYLLNAD2_2026-11-11.md).
Skydd: `tools/ai-pafyllnad-2026-11-11.test.js` (ingen UCS) och
`tools/ai-pafyllnad2-2026-11-11.test.js`.

## AI: tabeller att fylla i och ordet "tas ut", 2026-11-11

Användarbeslut: tabeller som eleven fyller i har tomma, rymliga celler, inte ”…”
eller ”–”. Startraden i tabeller med kolumnen ”Tas ut” heter ”Från början”. I BFS
och A* skrivs ”tas ut ur kön/öppna listan”, inte ”besöks”. Alfa–beta-träd för
övningsblad frågar alltid efter rotens värde och vilka grenar som kan beskäras.
Undvik frågor om rotens drag när två barn ger samma värde.
[Granskning och 24 nya uppgifter](AI_PAFYLLNAD3_2026-11-11.md).
Skydd: `tools/ai-pafyllnad3-2026-11-11.test.js`.

## AI: självrättande kort för Kunskapsgymmet, 2026-11-11

Nya AI-uppgifter byggs så att de kan rättas automatiskt: heltal (`numeriskt`,
tolerans 0) eller ett rätt alternativ med kommentarer. Ordningsföljder och vägar
frågas inte som fritext. Gör svaren entydiga: inga lika värden utan uttalad regel,
och inga dragfrågor där två barn ger samma värde. Användaren har gett stående
tillstånd att pusha till `main` när ett arbete är klart (2026-11-11).
[Format och 30 uppgifter](AI_KUNSKAPSGYMMET_2026-11-11.md).
Skydd: `tools/ai-kunskapsgymmet-2026-11-11.test.js`.

## AI: nivåindelning efter betygskriterierna, 2026-11-11

Användarbeslut: alfa–beta-beskärning är A-nivå, och banken ska ha många E-uppgifter.
E/C/A sätts per delkort efter vad eleven gör, inte efter träningsnivån eller
rättningsformatet. f med g runt väggar eller genom terräng är C, och f med rak g
eller givet g är E. Minimax är E utom resonemang (C) och generalisering (A).
[Instruktion](AI_NIVAINDELNING.md). Skydd: `tools/ai-nivaer-2026-11-11.test.js`.

## AI: beskärning med stöd är C, 2026-11-11

Användarbeslut: fler beskärningsuppgifter på E–C-nivå. Fullständig alfa–beta-spårning
är fortfarande A. Beskärning med stöd (två nivåer, givet mellanvärde, ett beslut) är C,
och begreppsfrågor om beskärning är E. Facitrubriker får inte vara bara ”Ja” eller ”Nej”.
[Uppgifter](AI_PAFYLLNAD6_2026-11-11.md). Skydd: `tools/ai-pafyllnad6-2026-11-11.test.js`
och `tools/ai-nivaer-2026-11-11.test.js`.

## Fy1: tabellkonstanter, inledande enheter och grundblad, 2026-11-11

[Alla fem rapporter, 15 ändrade ID, jämförelser och kontroller](FELRAPPORTER_2026-11-11_1630.md).
2.59 ersätter knop med 14,0 m/s → 50,4 km/h och 840,0 m/min (en decimal). Återinför inte knop via äldre tester. Energi-/effektomvandlingarna 2.19/2.29/2.33/2.36/2.209/2.217/2.220/2.362 ligger nu i kapitel 5 med sina ursprungliga ID. 8.294 (V=kq/r) är märkt fördjupning i Uppgiftslabbet och har spel=false; vanlig spänning/arbete/laddning i 8.280–8.284 ligger kvar.

7.221 a måste godta både 17,2 och 17,3 °C från vanliga vattendensiteter. Även 7.220 har separat beräknade densitetsalternativ. 6.338 godtar 6,23 och 6,24 liter från olika vanliga R. 6.337/6.201 a skyddar motsvarande precisionseffekt. Använd svarTabell per svarsfält, bevara enheter och precisionsregler, bredda inte toleranser globalt. 6.201 behöver kombinationen R-val och Kelvin-offset; b beror på kvoter och får inte ärva a:s alternativ. Tabellvärden ska inte stoppas in i frågan enbart för att tvinga en viss formelsamling.

Fysik 1 har ett tvåsidigt grundblad (prefix/enheter först, senare formler på sida 2) via befintlig Formelblad-knapp. Källa: tools/bygg-fy1-grundblad-2026-11-11.py. Skydd: fellogg-fy1-2026-11-11.test.js, felrapporter-2026-11-11.browser.cjs/cases.json och konsumentens fy1-grundblad-2026-11-11.browser.cjs. 7.221:s facit följer den senare FACITMALL.md; återinför inte det äldre förbudet mot numrerade fysikfacit.

## Felrapporter 2026-11-12 18:41: AI-figurer, formelblad, Bézout i Ma5 och mått i figurer

[Genomgång](FELRAPPORTER_2026-11-12_1841.md). AI: det som står i en figur ska inte upprepas i uppgiftstexten.
Förklaringen av punkter i kNN- och k-means-diagram och betydelsen av neuronens indata, formeln för z och
aktiveringsfunktionens regel står i figuren. När ett värde ändras mellan delar (4.85: bias) får delen en egen
figur. Flervalsalternativ ska vara luriga, ungefär lika långa och bygga på vanliga missförstånd. AI-kursen har
ett formelblad (`formelblad/ai.pdf`). Ma5: heltalskombination av sgd (Bézout) ingår inte i kursens läroböcker
och används inte. Ma2 3.439: ett mått som gäller en hel sida ska ha en måttlinje över hela sidan. Kunskapsgymmet
godtar ”A∩B = {5, 7}” som mängdsvar och ”12” för klockslaget 12.00. Skydd: `tools/fellogg-2026-11-12-1841.test.js`.

## Felrapporter 2026-11-13 09:39: dopplereffekt i Fy2, separabla ekvationer och explicita formler ur rekursion i Ma5

[Genomgång](FELRAPPORTER_2026-11-13_0939.md). Fy2 tar inte upp dopplereffekten, varken för ljud eller ljus.
Använd ekolod, ekolokalisering, gångtid och våglängd i stället. Rödförskjutning med v ≈ zc och Hubbles lag
ingår i kosmologin och ska inte kallas dopplereffekt. Ma5: separabla differentialekvationer används inte. Ge
lösningsformen och låt eleven bestämma konstanten och kontrollera genom derivering (4.358). Ma5 tar inte upp
den allmänna metoden från rekursion till explicit formel (jämviktsvärde och geometrisk avvikelse). Ge den
explicita formeln och låt eleven kontrollera och använda den, eller led eleven till ett mönster i frågan
(2.56, 2.180). Skydd: `tools/fellogg-2026-11-13-0939.test.js`.

## Fy1: område Vektorer i kraftkapitlet, 2026-11-13

[Logg](FY1_KRAFTVEKTORER_2026-11-13.md). Nytt område `kraftvektorer` (”Vektorer”) först i kap 4; nyckeln är inte `vektorer` eftersom kap 3 redan har den och Kunskapsgymmet sparar resultat per `omr`. Vektordelmomenten flyttades från `newton1` med `omrTidigare`. 48 nya uppgifter 4.913–4.960. Friktion (och andra kontaktkrafter från underlaget) ritas längs kontaktytan, aldrig mitt på föremålet. Resultanten är grön i facitfigurer. Pilar i rutnät börjar och slutar på kryss. Skydd: `tools/fy1-kraftvektorer-2026-11-13.test.js`.

Tillägg samma dag: delmomenten i Vektorer är ”Resultantbestämning utan trigonometri”, ”Resultantbestämning med trigonometri” och ”Komposantuppdelning”, så att elever utan trigonometri kan träna. Lägg nya vektoruppgifter med sinus, cosinus eller tangens i delmomentet med trigonometri.

## Fy2: avståndsreferens, nettostrålning, gymnasiedecibel och klass-XP, 2026-11-13

[Alla nio rapporter, 18 ändrade bank-ID, jämförelser, tester och databasbegränsning](FELRAPPORTER_2026-11-13_1830.md).
4.403 mäter vågrätt från lodlinjen genom ögat till fisken: 0,52 + 0,408 ≈ 0,93 m; figuren anger x och båda höjderna. 4.456 anger omgivningen 20 °C och nettostrålning: 1457,1557 °C. Återinför inte det tidigare implicita T₀=0-antagandet; 4.454 anger däremot uttryckligen att inkommande strålning försummas. 2.104 och fem ljudjämförelser ska förklara intensitet, avståndets kvadrat och logaritm/potenssteg; ersätt inte med en kompakt specialformel för nivåändring. 2.135:s längdetiketter står längs piporna men ska även ha typografisk friyta mot måttlinjen; alla figurkopior gäller. 2.69 har nu samma utbredningsfart 0,30 m/s för båda pulserna; linjär superposition på samma homogena lina ska inte kombineras med olika farter. 2.69 behöver både tydlig mötespunkt och hela summaprofilen, vars negativa sidopartier inte får raderas.

4.940 a/b var redan nivå 2 och förblir det. 4.948:s delning fungerar i elevkedjan; adminbläddring visar nu också a–d med gemensam figur en gång. Admin får inte mutera den sparade elevkedjan, även när samma uppgiftsdel besvaras. Sex kraftkedjors långa facitrader är brutna för mobil. Skydd: fellogg-2026-11-13-1830.test.js, browser/cases, SVG-harness samt konsumentens UI-harness.

Klasstopplistans All time high behöver obegränsat elevbidrag, medan dag/vecka/månad behåller sina tak. Migrationen 2026-11-13-klasstopp-alla-utan-tak.sql returnerar NULL för klass_tak('alla'); PostgreSQL LEAST ignorerar NULL. Klienten beskriver obegränsat först efter att RPC returnerar det nya värdet. SQL testad i riktig lokal PostgreSQL, **inte körd i produktion i denna session**. Ändra inte Ma5 2.670 för denna funktionsrapport. Befintliga XP, medaljer och klassmedlemskap ska inte skrivas om.

## Ma1 kapitel 4 – uppgifter som visas var för sig (2026-11-18)

I 4.38 kan flera trianglar ha samma tangensvärde. Del b måste ange de två katetlängder som hör till maskinsvaret 17. I 4.167 behöver båda tornuppgifterna mätpunkterna, avståndet och höjdvinklarna även när eleven bara får ett delkort. Pappersuppgifter som ber eleven välja mellan givna uttryck ska visa uttrycken. Se `tools/sprak-2026-11-17.test.js` och lägestabellen i `SPRAKOMSKRIVNING_INSTRUKTION.md`. I 4.50 visas den tidigare beslutade avrundningen i Kunskapsgymmet genom `kgInstruktion`. Rättningen kontrolleras i `tools/felrapporter-2026-11-01.test.js`.

## Fy1 densitet: blandningsandel ur densitet är A-nivå, 2026-11-18

[Beslut, nya uppgifter och kontroller](FY1_DENSITET_A_2026-11-18.md). Läraren (felrapport #2.51): uppgifter där mängden av två ämnen bestäms ur blandningens densitet är A-uppgifter. 2.51, 2.90, 2.146, 2.200 och 2.202 är flyttade till A. Sex nya A-uppgifter med figur är tillagda (2.365–2.370). Framåtriktade blandningsuppgifter (blandningens densitet ur kända mängder) och uppgifter som bara kräver subtraktion (2.196, 2.201) ligger kvar på E/C. Sänk inte de fem tillbaka till C. Skydd: `tools/fysik1-densitet-a-2026-11-18.test.js`.

## Felrapporter 2026-11-18 12:36: kraftvektorer, π-svar och tydligare frågor

[Sju rapporter och åtgärder](FELRAPPORTER_2026-11-18_1236.md). Kraftuppgifter hör till `kraftvektorer` (kap 4), inte `vektorer` (”Hastighet som vektor”, kap 3); 66 uppgifter (3.620–3.731) är flyttade med historik. Lägg inga nya kraftuppgifter i `vektorer`. I Ma4 cirkelsektorn godtas både exakt svar med π och korrekt avrundat decimaltal när frågan inte säger ”exakt” (numeriskt, tolerans 1e-9). Fy1 3.196 har tabell per del och riktningsfigur. Ma1 2.306 c förklaras med ordningen och talen, inte med ”kommutativ”. Ma1 1.87 rättas som uttryck så att parentes godtas. Skydd: `tools/felrapporter-2026-11-18-1236.test.js`.

## Ma1 grundläggande sannolikhet, 2026-11-18

I 5.561 ska 132/480 avrundas till 0,28. Det tidigare intervallet godkände även 0,27. För 5.568 och 5.569 a ska tre decimaler skilja det korrekt avrundade svaret från närmaste grannvärden. De exakta värdena är 25/216, 27/216 och 130/600. Fallen kontrolleras i `tools/sprak-2026-11-17.test.js` och har prövats i träningsvyn.

## Ma1 – exakt sannolikhet i 5.573, 2026-11-19

För exakt två träffar på tre oberoende straffkast med träffsannolikhet 0,70 är sannolikheten exakt 0,441. Toleransen 0,001 godtog även 0,440 och 0,442. Uppgiften använder nu 1e-9 som flera andra exakta sannolikhetssvar i området. Grannvärdena kontrolleras i `tools/ma1-oberoende-handelser-2026-10-25.test.js`.

## Fysik 1, kraftkapitlets bilder, 2026-11-20

Läraren vill behålla originalfotot i bänkpressuppgiften 4.191 och har tagit bort uppgift 4.514 om biceps och en bok. I vägguppgifterna 4.146 och 4.816 ska kontakten mellan föremålet och handen vara lätt att läsa. Markera tryckpunkten när eleven ska rita krafterna själv, och rita den givna kraften när den behövs i frågan. Se [granskningen av kraftkapitlets bilder](FY1_KAP4_FIGURER_2026-11-19.md).

## Felrapporter 2026-11-20 08:05: grundpotensform i omvandlingar, a/b som förhållande, radianer

[Elva rapporter och åtgärder](FELRAPPORTER_2026-11-20_0805.md). Enhets- och prefixbyten i Ma1 rättas med formatet `omvandling`: målenheten krävs men grundpotensform godtas (`decimalform` behålls bara där decimalformen är det som tränas eller `kgInstruktion` ber om vanligt tal). Ett förhållande a:b godtas som a/b med samma tal. Periodfrågor i `kurvor_radianer` säger ”i radianer”. Sidlängder och andra utbytbara svarspar rättas som `mängd`. `rättSvarAlternativ` läses inte av Kunskapsgymmet; lägg inte alternativ där i tron att de godtas.

## Ma3c, funktioner före derivatans definition, 2026-11-20

Direkt numerisk insättning i funktionsuttryck är träning på nivå 1, även när en pappersuppgift innehåller flera sådana beräkningar. Högre nivåer i avsnittet Funktioner prövar bland annat symboliska argument, ändringskvoter och resonemang utifrån grafer. Se [granskningen med uppgifts-ID:n och nivåer](MA3_FUNKTIONER_C_2026-10-25.md).

Läraren vill tills vidare begränsa Kunskapsgymmets träning i Funktioner till bokuppslagets innehåll. Bland annat diskreta funktioner och fristående modelluppgifter är bortkopplade med `spel: false` och finns kvar i lärarbanken. ID-listan finns i samma granskning.

## Fy1 kopplade klossar och häftet om Newtons andra lag, 2026-11-20

[Häfte och 26 nya uppgifter](FY1_KOPPLADE_KLOSSAR_2026-11-20.md). Lärarens gamla facit till ”Färdighetsträning – Newtons andra lag” hade fel i 12 av 15 uppgifter och blandade g = 9,82 och g = 10. Använd det nya facit (g = 9,82 m/s²) i `material/fysik1/`. Uppgifterna i banken (4.979–4.1004, delmomentet ”Kopplade klossar med snören och trissor”) är fristående och anger alla massor i kg. Figurer och friläggningar ritas med `tools/newton2_klossar.py`.

Ma3c 1.1126 kräver ett exakt gränsvärde för steglängden. Fri avrundning av tal får annars 0,1 att godtas för 0,05 trots att steget blir för stort. Frågan anger nu att gränsen ska bestämmas exakt. Se [andra bokomgången i Funktioner](MA3_FUNKTIONER_C_2026-10-25.md).

## Fysik 2, kondensatorer pausade i Kunskapsgymmet, 2026-11-20

På lärarens begäran är 30 uppgifter pausade tills vidare med `spel: false`. Samtliga kan väljas till arbetsblad i Uppgiftslabbet. Pausen omfattar även uppgifter där eleven behöver en kondensator för att resonera om växelström eller resonans.

- Elektriska fält, familjen Kondensatorer (13): 3.4–3.6, 3.104–3.105 och 3.115–3.122.
- Växelström, kapacitiv reaktans och kretsar med kondensator (17): 3.23–3.24, 3.108–3.109, 3.142–3.144, 3.303, 3.311, 3.423–3.426, 3.545 och 3.548–3.550.

De tio uppgifterna som enbart behandlar spolar i det gemensamma växelströmsavsnittet ingår fortfarande i elevträningen.

Tillägg 2026-12-06 (användarbeslut): kondensatoruppgifterna 3.586 och 3.589–3.602, som lades till 2026-12-04 med `spel: true` trots pausen, får vara kvar i Kunskapsgymmet. Inga fler kondensatoruppgifter görs just nu.

## Begreppet ”diskret funktion” används inte, 2026-11-20

[Ma3c Funktioner utan ”diskret”](MA3C_FUNKTIONER_UTAN_DISKRET_2026-11-20.md). Läraren vill inte ha begreppet diskret funktion i uppgifter, facit eller ledtrådar. Beskriv i stället att variabeln bara kan anta heltal. Fyra klonade summauppgifter (1.545, 1.546, 1.551, 1.552) är ersatta med egna sammanhang, tabell, graf och funktionsuttryck.

## Insättning med flera termer är träningsnivå 3 (Ma3c), 2026-11-20

[Felrapport 1.1103](FELRAPPORTER_2026-11-20_1104.md). Uppgifter som f(x+h) − f(x) eller f(3+h) − f(3) där funktionen har flera termer och kvadreringsregeln behövs är E men träningsnivå 3. Linjära funktioner och en enda kvadratterm kan vara nivå 1–2.

## Uppgiftslabbet visar rena uppgifter: svarsinstruktioner och tabellvärden bara i Kunskapsgymmet, 2026-11-23

Användarbeslut 2026-11-23. Uppgiftstexten `t` i Uppgiftslabbet skrivs utan instruktioner om svarets form (”Avrunda till …”, ”Svara exakt.”, ”Svara med två decimaler.”, ”Svara i enklaste form.”) och utan tabellvärden som eleven slår upp själv (vattnets specifika värmekapacitet, isens smältvärme, vattnets densitet, kopparns resistivitet, ljudets fart, brytningsindex för vatten, halveringstid för kol-14 osv.). Sådant står i `kgInstruktion`, som Kunskapsgymmet lägger sist i texten, så att självrättningen och facit stämmer där. Undantag: när svarsformen eller avrundningen är det som tränas, när värdet är uppgiftens eget (inte tabellvärdet), och när ämnet annars inte framgår av uppgiften. Ny text i uppgifter ska följa detta. Beslutet ersätter, för texten i Uppgiftslabbet, tidigare praxis att skriva materialdata i frågan. Verktyg: `tools/sprak/svar_till_kg.py`, `tools/sprak/tabell_till_kg.py`, och testerna läser Kunskapsgymmets vy via `tools/kg-vy.cjs`. Logg: [SPRAKOMSKRIVNING_INSTRUKTION.md](SPRAKOMSKRIVNING_INSTRUKTION.md).

## Figurtext ska vara läsbar i mobil, och SVG skrivs med rätt skiftläge, 2026-11-24

[SVG_UTSEENDE_2026-11-24.md](SVG_UTSEENDE_2026-11-24.md). Kunskapsgymmets kort är cirka 320 px breda i mobil. Rita
figurer så att texten blir minst cirka 10 px där: med viewBox-bredden B ska font-size vara minst 10 · B / 320 (till
exempel 19 i en figur som är 600 enheter bred), eller rita smalare. Kör `tools/svg-textstorlek-2026-11-24.cjs --bank <fil>`
som kontroll. Skriv aldrig om SVG med en HTML-tolkare (BeautifulSoup m.fl.), som gör viewBox, refX och markerWidth
gemena, och byt aldrig bindestreck mot typografiskt minus inne i taggar (`font−size`, `dy="−6"`). Testet
`svg-utseende-2026-11-24` stoppar båda.

## Rätt svar godtas med fler eller färre decimaler inom rimliga gränser, 2026-11-24

Användaren: ”Att facit inte svarar med rätt antal värdesiffror gör inget, men det är viktigt att man får rätt i
kunskapsgymmet även om man använder fler eller färre decimaler (så länge det är inom rimliga gränser).”

Ändrat i Kunskapsgymmets `index.html` (`fysikVardesiffrorRatt`, ny `rimligAvrundningRatt`), test
`kunskapsgymmet/tools/rimlig-avrundning-2026-11-24.test.js`:

- Med `svarVardesiffror`: oförändrat n−2 till n+2 värdesiffror, men ett värde exakt mitt emellan får avrundas åt
  båda hållen från två värdesiffror (7,545 → 7,54 eller 7,55; med en siffra uppåt: 8,5 → 9). Avslutande
  heltalsnollor prövas i alla tolkningar (200 för 199,7 med fyra rekommenderade siffror).
- Utan aktiv värdesifferrättning, för närmevärden: ett korrekt avrundat svar godtas med en värdesiffra färre till
  tre fler än facit visar, minst två (17, 17,5, 17,46 för 17,4576). Anger uppgiften antal decimaler godtas en
  decimal färre till tre fler. Närmevärden = fysik (utom antal, ”hela …”), matte där facit är ett långt oavrundat
  tal, och uppgifter som ber om avrundning.
- Strikt som förut: ”exakt” (men inte ”exakt eller med tre decimaler”), ”utan avrundning”, avrunda ett givet tal,
  avrundningsgränser, avrundnings- och enhetsområdena (`matnogg`, `enheter`, `avrundning`,
  `decimaltal_positionssystem` …), heltal i matte (antal, kronbelopp) och exakta decimaltal i matte.
- Kontroll i webbläsaren över alla sju banker: för varje numeriskt svar provades facits värde avrundat till p−1, p
  och p+1 värdesiffror och 3 % fel. Före: 698 rimliga svar underkändes (bl.a. 7,54 för 7,545, 0,0012 för 0,00118).
  Efter: kvar är bara avsiktligt strikta uppgifter. Inga fel svar godtas som inte redan godtogs, utom korrekta
  avrundningar (halvsteg, en värdesiffra färre).
- Uppgifternas egna toleranser (`tolerans`) är orörda; en del är vida (Fy2 4.64: 0,2).

## Matematik – procedur och problemlösning, 2026-11-24

Bedöm strategivalet i den konkreta frågan på kursens nivå. En given ekvation med parentesprodukter, standardberäkning av en tangent i en given punkt eller direkt integrering av ett givet positivt flöde kan kräva flera steg och ändå vara en rutinuppgift. Behåll problemlösning när eleven exempelvis själv måste finna en geometrisk konstruktion eller kombinera villkor för att hitta en framkomlig väg. Samtliga bedömda ID:n finns i [förmågegranskningen](MATEMATIK_FORMAGOR_2026-11-24.md).

För de sex matematiska förmågorna och separat K-poäng, följ [förmågoreglerna](PEDAGOGISKA_REGLER.md#förmågor-och-provpoäng-i-matematik). Beslut per uppgift finns i [andra granskningsomgången](MATEMATIK_FORMAGOR_2026-11-24.md#andra-omgången).

## Fy1: `svarVardesiffror` efter givna värden, inte efter facits decimaler, 2026-11-27

[Felrapport 2026-11-27 08:09](FELRAPPORTER_2026-11-27_0809.md), Fy1 4.271 b: ”Lite väl många värdesiffror krävs.”

- `svarVardesiffror` ska följa de minst noggranna givna värden som behövs, inte antalet siffror i facits svarsrad.
  Svarsrader med två decimaler (122,75 N) hade gett 5–7 värdesiffror i 60 Fy1-uppgifter. Värdet har nu satts per
  uppgift efter de givna värdena (`tools/felrapporter-2026-11-27-0809.py`).
- Absoluttryck (lufttryck plus vätsketryck) får 4, så att bara lufttrycket (≈ 100 kPa) inte godtas med en
  värdesiffra.
- 5 eller fler behålls bara när data eller omvandlingen kräver det: °C och K (6.38, 6.138, 7.31), atommassor
  (9.389–9.572), fyrsiffriga data (6.505 a, 5.470 a, 6.152 b).
- Facit och `rättSvar` (oavrundat) är oförändrade. Det följer beslutet 2026-11-24 om facits värdesiffror ovan, och
  de äldre testerna kräver att svarsraden visar `rättSvar`.
- Testet `tools/felrapporter-2026-11-27-0809.test.js` stoppar nya Fy1-uppgifter med 5–7 värdesiffror utanför
  undantagen.

## Grafer: talen på axlarna står intill axlarna, 2026-11-27

Lärare om Ma3c 1.904: ”Graderingen på axlarna ska sitta jämte axeln.” När koordinataxlarna går genom rutan ska
x-talen stå under x-axeln och y-talen till vänster om y-axeln, inte vid en ram. Nollan skrivs en gång vid origo, och
axlarna har pilspets. Ma3c-generatorns 15 grafer är omgjorda (`tools/mato1-axelgradering-2026-11-27.py`). Rita nya
grafer så.

## Figurtext mäts med IBM Plex Mono, 2026-11-27

[Kvalitetsrapporten 2026-11-27](KVALITETSRAPPORT_2026-11-27.md): textförstoringen 2026-11-24 mättes med ett
reservtypsnitt, eftersom `tools/granska-svg.js` inte laddade webbtypsnitten. I Kunskapsgymmet, som ritar figurtexten med
IBM Plex Mono, klipptes därför etiketter av i 64 figurer. Ramarna är nu vidgade.

- SVG-granskningen laddar nu typsnitten och varnar när de saknas.
- Mät alltid figurtext med typsnittet som visas för eleven.
- Kunskapsgymmets egen kvalitetsgranskning (admin) mäter i webbläsaren med appens typsnitt. Kör den efter större
  figurändringar.
- Kvalitetsgranskningens facitkontroll provar fysikfacit avrundat till `svarVardesiffror`. Ett oavrundat maskinvärde
  som underkänns är inget fel.
- Etiketter som avsiktligt står på en linje eller cirkel får en vit kant (`stroke="#fff"` och `paint-order="stroke"`,
  eller en vit kopia under texten). Krockkontrollen räknar dem som läsbara.
- En inledning i plural är rätt i deluppgifter som visas i kedjan. Bara fristående delkort (`kgFristaendeDelar`) visar en
  enda deluppgift.


## FP30 ersatt: fullvärdet i rättSvar vid exakta halvsteg (2026-11-27)

FP30 (2026-10-11) lagrade det rätt avrundade grannvärdet (4810 för 4805) med en tolerans som godtog fullvärdet.
Sedan dess rättar Kunskapsgymmet fysik med `svarVardesiffror`, som inte använder `tolerans`. Ett heltal i `rättSvar`
behandlas då som exakt, och ett avrundat decimaltal jämförs strikt på sin egen precision. Fullvärdet 4805, 245,5 och
0,5625 underkändes alltså. Användarbeslutet 2026-11-24 säger dessutom att ett exakt halvsteg får avrundas åt båda
hållen. Därför lagras nu fullvärdet i `rättSvar`, som Kunskapsgymmet förutsätter (”rättSvar lagras oavrundat”).
Facit visar fortfarande det avrundade svaret. Samma fel fanns i Fy1 kap 5 utanför FP30 (3.370 a, 5.142, 5.272). Se
`agent/FY1_GRANSKNING_2026-11-27.md` och `tools/fy1-granskning-kap5-2026-11-27.py`. Skydd: de sex uppdaterade testerna
som listas där. Återinför inte avrundade grannvärden i `rättSvar` för fysik med `svarVardesiffror`.

### AI · Viktade rutor, labyrintgångar och Manhattan-notis (2026-11-27)

Viktad terräng i en labyrint ger träningsnivå minst 3 på samtliga delkort, även h-frågan. Det ersätter undantaget för h i nivåbeslutet 26 november. Vikter på grafkanter bedöms separat. Skriv Manhattan-notisen efter frågan på elevkortet och en gång sist på arbetsbladet. [Granskning, formelblad och kontroller](AI_FELRAPPORTER_2026-11-27.md).

AI-labyrinter ska visa hela kvadratiska rutor. Varje gångruta, även terräng och mål, ska kunna nås från start med lodräta och vågräta steg. Se [uppföljningen för 2.175 och 1.08](AI_FELRAPPORTER_2026-11-27.md).

### Ma2 · grafer utan svarsprickar och med synligt rutnät (2026-12-01)

Grafer i uppgiftstexten ska inte ha prickar eller etiketter vid punkter som eleven ska läsa av (nollställen, vertex). Rutnätet ska synas vid kopiering (minst #A29EA8, bredd 1,2), och kurvan klipps vid rutnätets kant. Ren grafavläsning har `miniräknare: false`. Uppgifter med `miniräknare: false` ska ha heltal eller enkla tal i pq-formeln. [Logg](FELRAPPORTER_2026-12-01_0848.md), skydd `tools/felrapporter-ul-2026-12-01-0848.test.js`.

### Ma1a · lärarens repetitionsblad i algebra (VVS & ventilation), 2026-12-01

189 uppgifter (1.1705–1.1893) från lärarens blad, kurs 1a, källa i `kallaBlad`. Lärarens facit är kontrollerat; trasiga exponenter (x^{3y2}, x^{2y}) är rättade och plåtdetaljen i ”Lösa problem med ekvationer” 4 har nya mått så att figuren går ihop. Förklaringsfrågor har klickbara alternativ i Kunskapsgymmet. [Logg](MA1_VVS_ALGEBRA_2026-12-01.md), skydd `tools/ma1-vvs-algebra-2026-12-01.test.js`.

### Ma2/Fy1 · uppföljning av Carolin Brinks rapporter: rutnät, prickar, miniräknare (2026-12-01)

Rutnät i alla Ma2- och Fy1-figurer är #A29EA8 (stödlinjer #BDB9C2), så att de syns vid kopiering. Avläsningsgrafer har inga prickar eller etiketter vid punkterna eleven ska läsa av. Ren grafavläsning med högst ett enkelt räknesteg i heltal har `miniräknare: false` (ersätter ”Avläsningskort får miniräknare” för sådana kort); algebraiska flerstegsproblem och decimalräkning behåller miniräknaren. [Logg](FELRAPPORTER_2026-12-01_UPPFOLJNING.md), skydd `tools/felrapporter-ul-2026-12-01-uppfoljning.test.js`.

### Fy2 · rättSvar lagras oavrundat (2026-12-01)

Fy2 rättar med tolerans. Ett avrundat `rättSvar` (1,2 med toleransen 0,018) underkänner korrekt avrundade svar med en siffra till (felrapport 3.8). 58 uppgifter har fått oavrundade svar, omräknade från uppgiftens data och kontrollerade mot de lagrade avrundningarna. Nya Fy2-uppgifter lagrar `rättSvar` oavrundat. [Logg](FY2_OAVRUNDADE_SVAR_2026-12-01.md), skydd `tools/fy2-oavrundade-svar-2026-12-01.test.js`.

### Alla banker · inget ”schematisk” i figurer (2026-12-02)

Figurer har ingen notis om att de är schematiska (”Schematisk figur”, ”Schematisk bild” …), inte heller i verktygstips (`<title>`), skärmläsartext (`aria-label`) eller facit (felrapport Ma3c 1.939). Behövs en skalupplysning skrivs vad som gäller, till exempel ”Ej skalenlig” bara när eleven annars skulle mäta, eller ”Sett ovanifrån”. [Logg](FELRAPPORTER_2026-12-02_0829.md), skydd `tools/schematisk-bort-2026-12-02.test.js`.

### Fy1 · tyngdkraften i tyngdpunkten i roterade lådor (2026-12-02)

Kraftpilen mg börjar i lådans tyngdpunkt, beräknad ur lådans rotation (felrapport 3.634, 3.635, 3.673, 3.714, 3.716: mallen hade fel tecken på 17·sin θ). [Logg](FELRAPPORTER_2026-12-02_0858.md), skydd `tools/fy1-tyngdkraft-lada-2026-12-02.test.js`.

### Matematik · förmågor, tredje omgången: modellering och problemlösning på E (2026-12-02)

Modellering kräver att eleven själv formulerar, väljer, tolkar eller värderar ett samband i en verklig situation. Given formel eller modell, rak amortering, ränta, recept, enhetsbyten och trigonometri i vardagsfigurer är procedur. Problemlösning på E kräver en enkel egen idé, inte bara en standardmetod. Beslut per uppgift: `tools/fixtures/matematik-formagor-2026-12-02.json`. [Logg](MATEMATIK_FORMAGOR_2026-12-02.md), skydd `tools/matematik-formagor-2026-12-02.test.js`. Alla fem matematikbankerna klara (Ma1, Ma2, Ma3c, Ma4, Ma5). Ma4: given trigonometrisk modell och integraler av flöde och effekt är procedur, egen sinusmodell ur en verklig situation är modellering. Ma3c: derivata och integral i given modell är procedur, egen funktion för ett verkligt föremål är modellering. Ma2: normalfördelning och given modell är procedur, geometriska textproblem på C/A får problemlösning.

### Kunskapsgymmet · förmågor i lärarens statistik (2026-12-02)

Träningspassets sammanställning och elevsidan i lärarvyn visar andel rätt per förmåga i matematik, för gruppen och per elev. Kommunikation räknas inte; fysik och AI visas inte. Kräver att `sql/2026-12-02-formagor-statistik.sql` körs i Supabase. [Logg](KG_FORMAGOR_STATISTIK_2026-12-02.md).

### Fysik 2 · kraft på ledare i magnetfält (2026-12-04)

De 44 befintliga uppgifterna under ”Magnetism” handlar om kraft på strömförande ledare. Området visas nu som ”Kraft på ledare i magnetfält” och behåller nyckeln `magnetism`. Uppgifterna 3.568–3.581 kompletterar området med bland annat sneda ledare, jordfältets lutning, en böjd ledare och mätningar med kraftgivare. Uppgifterna 3.582–3.584 behandlar magnetfältens riktning och vektorsumma och finns under ”Magnetfält kring strömledare”.

Vid en böjd ledare i ett homogent fält adderas krafterna längs ledaren. I 3.573 ligger ledaren i ett plan vinkelrätt mot fältet, och avståndet mellan ändpunkterna kan läsas av med figurens skalstreck. I 3.576 är skillnaden mellan dynamometerns avläsningar vid strömvändning dubbla den magnetiska kraften. I 3.571 medföljer fältbredd, flödestäthet och figur till båda träningskorten.

[Uppgifter och facit för utskrift](fy2-kraft-pa-ledare/Kraft-pa-ledare.pdf) · [Regressionstest](../tools/fy2-kraft-pa-ledare-2026-12-04.test.js)

### Fysik 2 · homogent magnetfält vid ledaren (2026-12-04)

I 3.170–3.172, 3.462, 3.464 och 3.465 såg fältet svagare ut i mitten därför att figurens fältpilar eller fältsymboler hade större mellanrum runt ledaren. Samma mall används i 3.161–3.172 och 3.460–3.467. Alla 20 figurer visar nu parallella fältlinjer med konstant avstånd eller ett regelbundet rutnät av kryss och punkter. Ledaren ritas framför fältet. Kontrollera avstånd, pilriktning och att fältet fortsätter på båda sidor om ledaren när liknande figurer konstrueras. [De sex rapporterade figurerna](fy2-kraft-pa-ledare/Homogena-magnetfalt.svg)

## Ma 3 – NP-nivå för modellprövning och verkliga dubbletter (2026-12-04)

2.545 ger en E-poäng för att pröva en tillväxtmodell vid en gymnasieålder. En fristående fråga måste ange vad variablerna betyder. Kontrollera givna värden, tecken, figurer och svarsalternativ innan träffar från en dubblettsökning ersätts. Uppföljning och testfall finns i [granskningen av modeller och extremvärden](MA3_MODELLER_OCH_EXTREMVARDEN_2026-12-04.md).

## Ma 5 – avrundade sannolikheter och argument för konvergens (2026-12-04)

Skriv likhetstecken endast mellan exakt lika tal i sannolikhetsfacit. När frågan uttryckligen kräver ett gränsvärdesargument ska lösningen visa den ändliga integralen och gränsövergången. På provbladet får en senare fråga inte ge svaret på en tidigare del. Samma mellanvärde kan behövas på ett fristående träningskort. Exempel, inklusive 1.198, 3.157 och 4.523, finns i [granskningen av Ma 5](MA5_SPRAK_OCH_FACIT_2026-12-04.md).

## Deluppgifter med hopfälld historik och avbrutna listor (2026-12-04)

Elevens aktuella fråga och den synliga inledningen ska tillsammans innehålla frågans samtliga givna värden, figurer och villkor. Pröva även att återuppta uppgiften i del b eller c. När ett nytt villkor delar en bokstaverad lista i två ska nästa bokstav följa med till utskrift och Word. Ett facit för hela resonemanget får visas vid självbedömningen efter sista svarsfältet. [Exempel och verifiering i Ma 5](MA5_SPRAK_OCH_FACIT_2026-12-04.md#uppföljning-med-fem-a-uppgifter-och-granskning-av-deluppgifterna)

## Delkort med gemensamt underlag och flera svarsfält, 2026-12-04

Låt en tabell eller figur som behövs senare ligga kvar när föregående del fälls ihop. När ett delkort efterfrågar olika storheter ska fältens etiketter och rättningsordning motsvara storheterna. En gemensam motivering hör till det sista svaret. Vid kontroll av provblad ska även fristående figurer utan omslutande figurelement rymmas i textkolumnen. [Exempel och verifiering i samtliga banker](DELUPPGIFTER_ALLA_BANKER_2026-12-04.md)

## Upprepning mellan områdespass, 2026-12-04

Räkna spelbara huvuduppgifter per elevsynligt område och kursspår vid påfyllnad. Flera delar med samma inledning ger inte lika många nya uppgiftssituationer. Pröva två pass i följd med samma områdesval, även efter omladdning och när ett annat delkort ur en tidigare uppgift ligger på den nya nivån. [Inventering, avgränsningar och kontroll av urvalet](PASSVARIATION_2026-12-04.md)

## Likartade frågor inom samma delmoment, 2026-12-04

Vid påfyllnad kan samma uppgift återkomma med nya tal och en annan inledning. Jämför vad eleven får veta, vilken storhet som söks och vilka beslut lösningen kräver. Bland tangentuppgifterna ersattes ett sådant utkast med en fråga om hur en kurva och ett linjestycke kan fogas ihop utan hörn. [Uppgifter och verifiering](MANGDTRANING_SJU_DELMOMENT_2026-12-04.md)

I Ma 1a gav de tre ursprungliga skaluppgifterna samma två sidlängdsberäkningar. Vid påfyllnaden valdes även skalstock, area och val av ritningsskala. Ma 1a räknades separat eftersom just detta delmoment är knutet till spåret. [Fördelning och uppgiftsnummer](MANGDTRANING_FEM_DELMOMENT_2026-12-04.md)

Vid påfyllnad av en viss träningsnivå ska antalet beräknas efter nivåfiltret för varje områdeskort och spår. I Ma 2c ingår exempelvis lådagram i samma kort som kvartiler och percentiler, vilket ger ett annat utgångsläge än i 2a och 2b. [Inventering för träningsnivå 3](TRANINGSNIVA3_FEM_OMRADEN_2026-12-04.md)

Vid granskning av polynomdivision behöver även restens grad kontrolleras. En riktig likhet mellan täljaren och produkten plus resten räcker inte för att divisionen ska vara färdig. [Ma 4, uppgift 4.640](TRANINGSNIVA3_FLER_OMRADEN_2026-12-04.md)

Urvalet vid fortsatt mängdträning följer den [nya områdesavgränsningen](ARBETSINSTRUKTION.md#områden-vid-påfyllnad-av-träningsbankerna). [Första påfyllnaden med avgränsningen](TRANINGSNIVA3_MATEMATIK_OCH_FYSIK_2026-12-04.md) omfattar fem områdeskort.

När två motriktade fjädrar drar i en vagn ska båda kraftändringarna räknas med efter en förskjutning från jämviktsläget. Förspänningen försvinner ur differensen. [Fy 1, uppgift 4.1214](TRANINGSNIVA3_FYRA_OMRADEN_2026-12-04.md)

En ledtråd får inte innehålla den förklaring som frågan ber eleven ge. I Ma 4, uppgift 1.116 sade ledtråden att villkoret \(-\pi<v\le\pi\) gör att bara ett \(v\) passar, och facit (gammal form med ”Metod”) förklarade inte varför. Det saknade också att \(A>0\) behövs, eftersom \(A=-2\), \(v=\frac{2\pi}{3}\) annars ger samma graf. Ledtråden pekar nu bara på metoden, och facit följer facitmallen (2026-12-07, användarens ”om det står konstigt ändra det”). Skydd: `tools/ma4-kurvor-1116-2026-12-07.test.js`.

## Komposanter heter F_x och F_y, 2026-12-08

Användarbeslut: vid lutande plan och liknande uppdelningar skrivs komposanterna \(F_x\) (längs planet eller riktningen) och \(F_y\) (vinkelrätt mot den), genomgående i frågor, facit och ledtrådar. \(F_\parallel\) och \(F_\perp\) används inte längre. Resultantens komposanter skrivs \(R_x\) och \(R_y\). När tyngdkraftens komposant står bredvid en annan krafts komposant i samma uppgift heter den \(F_{gy}\) (Fy 1, uppgift 4.1364 och 4.1365). Rubriken säger fortfarande med ord vilken riktning komposanten har, till exempel ”Tyngdkraftens komposant längs planet: \(F_x=mg\sin\alpha\)”. Hastighetskomposanter (\(v_\perp\) i Fy 1 och Fy 2) är inte krafter och ändrades inte. Bytet görs av `tools/sprak/fy1_fx_fy.py`, som också ändrar byggskripten, och `tools/fy1-fx-fy-2026-12-08.test.js` stoppar den gamla beteckningen i Fy 1.

## Anpassad linje genom rutkryss och spridda mätpunkter, 2026-12-09

Användarbeslut (felrapport Fy1 2.8): i fysikdiagram med mätpunkter och en redan anpassad linje får punkterna inte ligga för nära linjen. Eleven ska tvingas läsa av punkter på linjen som inte är mätvärden. Rutnätet ska vara sådant att den anpassade linjen går exakt genom ett rutkryss långt ut, så att punkten kan avläsas. Mätpunkterna ligger inte på lodräta rutnätslinjer, och lutningen från origo (eller skärningen) till en enskild mätpunkt ger ett svar utanför toleransen. Linjen är minstakvadratanpassningen till punkterna. Gäller Fy1 2.8, 2.39, 2.171–2.174 och Fy2 5.464; nya kort av samma typ följer samma regel. Se `agent/FY_ANPASSAD_LINJE_RUTKRYSS_2026-12-09.md`.

Ma 3c 1.1625 har nästlade absolutbelopp. Två intilliggande lodstreck kan feltolkas som styckebrytning vid textbearbetning. Använd separata yttre avgränsare i LaTeX och kontrollera att hela uttrycket renderas inom ett stycke. [Test för nästlade absolutbelopp](../tools/ma3c-niva45-fem-omraden.test.js)

## Fysik 1 · v–t-diagram och mätningar i seriekretsar

I 3.956 ger arean med tecken förflyttningen. Korrigera mätfelet innan delsträckorna summeras med positiva tecken. I 8.984 och 8.986 ska voltmetern vara ansluten till just de två punkter som avgränsar den uppmätta komponenten. Ange även vad varje mätvärde avser i svartvit utskrift. Se [figurer och lösningar](fy1-niva45/README.md) samt [figur- och svarstest](../tools/fy1-niva45-figurer.test.js).

## Ma1a · Språk om funktioner och rättning av värdetabeller

Användarens förebild är lärobokssidan med 3115–3123. Använd ”funktion” i stället för ”funktionsuttryck” i elevtext. Skriv exempelvis ”Beskriv funktionen med en formel”. Kontrollera att svarsfälten följer värdetabellens kolumner från vänster till höger och visar om eleven ska ange x eller y. I frågor där två x-värden söks, som 2.759, ska ordningen vara fri. [Exempel och lösningar](ma1a-graf-tabell-formel/README.md) och [regressionstest](../tools/ma1a-graf-tabell-formel.test.js).

## Svarsenheter som rättningen läser, och miniräknare i byggskript, 2026-12-15

`svarEnhet` med flera ord (”kr per år”, ”tusen kronor”, ”mg/l per timme”) läses inte av Kunskapsgymmets
enhetsjämförelse, så ett svar med enheten utskriven underkänns. Skriv enheten i standardform: `kr/år`, `tkr`,
`mg/(l·h)`. De formerna godtar också ”kr per år”, ”tusen kronor” och ”mg/l per timme” utskrivet. Byggskript för
fysik får aldrig sätta `miniräknare: false` (beslut 2026-10-09). Formatet `grader` ska inte kombineras med
`svarVardesiffror`, eftersom det rättar med `tolerans` och struntar i värdesiffrorna. Se
[KVALITETSRAPPORT_2026-12-15.md](KVALITETSRAPPORT_2026-12-15.md).

## Klocksvar rättas som klockslag, 2026-12-15

När svaret är vad en klocka visar ska `rättSvar` vara klockslaget ”hh.mm” med `svarFormat: kort_text` (inte ett tal), så att Kunskapsgymmet godtar 9, 9:00, 09.00 och kl. 9. Felrapport Ma5 2.679 b; samma ändring i 2.679 a, 2.26 och 2.723. Se `agent/FELRAPPORTER_2026-12-15_1351.md`.

## Ma1a · Förkunskaper vid arbete med graf, värdetabell och formel

I representationer före räta linjens ekvation får eleven utgå från en given regel, fylla i tabeller, rita utifrån punkter och avläsa grafer. Kontrollera även ledtrådar, facit och återkoppling. Exempelvis kräver 2.750 bara fyra avläsningar och fyra insättningar. Undvik att härleda en linjes formel som mellanled. Se [granskningen](ma1a-graf-tabell-formel/granskning.md) och testet i tools/ma1a-graf-tabell-formel.test.js.

## Fy1 · Grepp om rep i bilder med trissor

I 4.671 såg repet ut att sluta vid personens huvud. Visa händerna på repet, tydligt avstånd mellan huvud och rep och fria fötter. Motvikten ska stå på golvet för att normalkraften ska vara begriplig. [Referensbild](fy1-trissa-4.671.svg) och verktyget för figurer i kapitel 4 har samma geometri. Kontrollera både hela uppgiften och de delkort som visar figuren.

## Ma1a · Tabeller utan klassen data

I 2.550–2.552 fanns en komplett värdetabell i banken. Utan stil för `prov-flodestabell` flöt cellerna ihop. Ge även äldre tabeller i uppgifter och facit cellkanter och luft. Behåll radetiketter, enheter och eventuell tabellrubrik i utskrift och Word. Prova att ändra texten före tabellen, spara och kontrollera att både tabellen och efterföljande deluppgifter är kvar. I textredigeraren står en markör som `[[Tabell 1]]` för den ursprungliga tabellen.

## Mallserier, upprepade inledningar och generisk återkoppling, 2026-12-16

Kvalitetslyftet fas 1. Samma text med nya tal i minst tre uppgifter i ett område (`TEMPLATE_SERIES`), samma inledning i många uppgifter i ett område (`REPEATED_OPENING`, till exempel ”För funktionen f gäller att …”) och generiska flervalskommentarer (`GENERIC_FEEDBACK`, till exempel ”Pröva sambandet för de givna villkoren.” och ”Se förklaringen i facit.”) flaggas av `tools/granska-uppgifter.js` som INFO. Fynden är skäl att läsa serien tillsammans, aldrig att massändra. Ny text får inte skapa nya sådana fynd. Variantnyckeln (`tools/variantnyckel.js`) räknas ur texten och sparas inte i bankerna. Se `agent/KVALITETSLYFT_FAS1_2026-12-16.md` och testerna `tools/variantnyckel.test.js` och `tools/granska-uppgifter.test.js`.

Kvalitetslyftet fas 4 (2026-12-16). Generiska flervalskommentarer (”Pröva sambandet för de givna villkoren.”, ”Se förklaringen i facit.”) ersätts för hand, kort för kort: på ett fel svar säger kommentaren vilket tankefel som ger svaret och vad eleven ska tänka på i stället, på det rätta svaret kort varför det stämmer. Kommentaren får inte avslöja andra delars svar, och rättning, text och id:n ändras inte. Ingen mall och ingen massgenerering. Första omgången: Fy1 kopplingar, kretsar och nuklider (33 kort), se `agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md` och `tools/kvalitetslyft-fas4-fy1-2026-12-16.test.js`.

Fristående delkort utan överflödiga data (användarens finslipning 2026-12-16). En deluppgift som inte använder inledningens tal, till exempel begreppsfrågan Fy1 8.5c om kylskåpet, ska inte visa effekt, elpris och andra data som eleven inte behöver. När alla delar bär sig själva (egna mellanresultat) får uppgiften `kgFristaendeDelar: true` och varje del en egen `t` med bara sina data (Fy1 8.5). Uppgiftslabbets `t` är oförändrad. Kandidater listas med `node tools/bygg-fristaende-delkort-lista.js` och läses för hand. Ändra dem inte i klump. Se `agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md`.

Fy1, fas 4 (2026-12-16). Kontrollera kommentaren till ett rätt svar både ensam och ihop med varje felval. I 8.5c har värmetransporten och elenergin var sin förklaring. Avgränsa påståenden om frigjord energi till angivna reaktioner (9.469 och 9.569) och skilj kärnans atomnummer från total laddning (9.520). [Beslut, exempel och tester](KVALITETSLYFT_FAS4_FY1_KORTA_SVAR_2026-12-16.md).

Fy2, fas 4 (2026-12-16). Utgå från det valda svaret när eleven läser en figur. I 3.464 behöver den som har valt strömpilens riktning annan hjälp än den som vänt på fältet. En ledtråd om riktning ska hjälpa eleven att tolka figuren. Ge varje del i en följd som 5.24 en egen ledtråd. [Exempel och tester](KVALITETSLYFT_FAS4_FY2_2026-12-16.md).

Fas 4, Ma2, Ma4 och Ma5 (2026-12-16). Kontrollera om två felsvar är logiskt likvärdiga även när texten skiljer sig. För tre heltal är ”exakt ett är udda” och ”två är jämna och ett är udda” samma fall. I Ma5 2.729 prövas nu också ”minst två”. [Beslut och tester](KVALITETSLYFT_FAS4_MA245_2026-12-16.md).

Fy1, fas 5 (2026-12-17). Vid jämvikt ska en sökt extra kraft visas med en separat motriktad pil. Den gröna resultanten hör till de givna krafterna. En nollresultant saknar riktning. Kontrollera alltid om frågan gäller kvarvarande andel, sönderfallen andel, förändring eller slutvärde. [Ändrade frågor, svar och kontroller](KVALITETSLYFT_FAS5_FY1_2026-12-17.md).

AI 2.48b (2026-12-17). En fråga som ”Vilket h(n)-värde har den rutan?” tappar sin referens när föregående del är hopfälld eller hoppas över. Ange rutan i elevkortets fraga. Hämta den från föregående dels verifierade svar vid ombyggnad. Behåll pappersversionens koppling mellan delarna så att frågan inte avslöjar svaret på papper. Se agent/AI_DELKORT_2026-12-17.md och tools/ai-sjalvbarande-2026-12-17.test.js.

AI, hela banken (2026-12-17). Läs delkortet med tidigare svar dolda. En ändring i ett spelträd måste stå även på kortet där eleven räknar om roten (3.52c). Låt eleven se arbetsbladets tabell som stöd men fråga bara efter de värden svarsfälten tar emot (2.21a). Ange tidigare stegs värde när nästa beräkning utgår från det. Använd kgFristaende för rena begreppsfrågor där en tidigare figur kan vilseleda. Se AI_DELKORT_GRANSKNING_2026-12-17.md.

AI, fas 4 och 5 (2026-12-17). g och h i A* måste ha samma enhet. Fågelvägen är ett avstånd, men delad med högsta möjliga hastighet ger den en undre gräns för restiden. Skilj på tillstånd som ryms i en tabell och tillstånd som kan nås från start. Jämför felkommentarer inom samma fråga och koppla varje kommentar till alternativets text. Se KVALITETSLYFT_AI_2026-12-17.md.

Ma1 3.186 a, öppet fel (2026-12-17). När facit börjar med K(n) kan delSvarRatt förväxla funktionsnamnet K med en heltalsparameter och byta exponent. Testa också felaktiga förändringsfaktorer med tidsgräns. [Spårning och testfall](KVALITETSLYFT_AVSTAMNING_2026-12-17.md).

AI 4.100 och sex andra tidskort (2026-12-17). En instruktion om minuter räcker inte för rättningen. Sätt svarEnhet på både huvuduppgift och delkort. Testa motsvarande tid i sekunder och samma tal med fel enhet. Fristående kort har egna svarsfält. [Logg och testfall](AI_ENHETER_OCH_TESTER_2026-12-17.md).

Ma4 2.586 och 2.587 (2026-12-17). Kontrollera hela paret kapitel och område mot kursstrukturen. Id-prefixet kan vara historiskt och ett kort som går att träna på kan ändå saknas i Uppgiftslabbets kapitelurval. [Logg med kontroll av mobilfacit och Ma3 2.1752](DERIVATA_KAPITEL_OCH_FACIT_2026-12-17.md).

Fy2 2.170, 2.171, 2.356 och 4.404 (2026-12-17). Fysikkursens standardval för räknare i Kunskapsgymmet kunde dölja saknade fält i Uppgiftslabbets filter. Ange båda fälten i banken. I 2.171a är läget känt, i b söks läget med en ekvation som motiverar GeoGebra. [Granskning av hjälpmedel och 3.585](FY2_HJALPMEDEL_2026-12-17.md).

Fy2 4.330 och 3.575 (2026-12-18). Kontrollera om figuren visar hela den sökta sträckan. Mellan ordning −2 och +2 finns fyra bandavstånd. Prova både småvinkelapproximationen och exakt geometri i elevvyn. När ett g-värde stryks ur frågan behöver även svar med fler värdesiffror prövas för 9,81 och 9,82 m/s². Lägg beräknade alternativ för samma svarsfält i samma lista i svarTabell. [Granskning och provsvar](FY2_MALLSERIER_2026-12-18.md).

Ma1a linjära funktioner 2.823–2.878 (2026-12-18). Läraren vill ha korta rutinfrågor om k, m och y. Använd två ordnade fält för k och m i samma fråga. Kontrollera även att omkastade svar underkänns. På blad med tre olika formler behöver det fristående elevkortet en fråga i singular. I prisfrågor fungerar både y = 450x + 300 och 300 + 450x. [Exempel och tester](MA1A_LINJARA_FUNKTIONER_2026-12-18.md).

Ma1, spårval för 99 uppgifter (2026-12-18). Läraren valde att reservera de äldre uppgifterna med riktningskoefficient, funktionsvärde eller funktionsuttryck i elevtext, ledtråd eller facit för Ma1b och Ma1c. Använd k, m och y i enkla uppgifter för Ma1a. Bevara befintlig spelstatus när kursfältet ändras. [Urval och kontroller](MA1_FUNKTIONSTERMER_2026-12-18.md).

Ma1, linjer och priser (2026-12-18). Läraren vill använda x och y i gemensamma nybörjaruppgifter i alla tre spår. Skriv exempelvis ”Vad kostar varje extra timme?” eller ”Skriv en formel för priset y kr om du åker x kilometer.” Undvik ”kostnadsfunktion” och K(x) även i ledtrådar och facit. [Urval och kontroller](MA1_XY_2026-12-18.md).

Ma1 5.672 och Ma3 1.1568 (2026-12-21). Ange riktningen i frågan när minsta resultatet för två åtskilda intervall avser en ökning. I 1.1568 behöver eleven välja uttryck före insättning. Visa villkoren på varsin rad och använd träningsnivå 2. [Beslut och jämförelser](FELRAPPORTER_2026-12-21_0824.md).

Ma3, deriverbarhet (2026-12-21). I en styckvis funktion kräver valet av uttryck före gränsvärde eller derivering normalt träningsnivå 2. Ange när tabellens mönster antas fortsätta. Kontrollera även att svarsalternativ som behövs på papperet visas och att ”Visa svar” före eget svar visar formlerna i rätt kommentar. [Granskning och tester](MA3_DERIVERBARHET_2026-12-21.md).

Ma3, skarvar och parametrar (2026-12-21). Fråga vad lutningen närmar sig när ett ensidigt gränsvärde avses. ”Strax till vänster” anger ingen bestämd punkt. Låt elever jämföra sin motivering med facit först efter sista talsvaret. Prova avrundade svar på det inlästa spelkortet med `kgInstruktion`. Rådata saknade kravet ”Svara exakt.” i testet för 3.1213. [Granskning och tester](MA3_SKARVAR_2026-12-21.md).

Fy1, snören och summatecken (2026-12-21). Beskriv en last i två snören med en figur och en kort text, inte med ”i samma vertikala plan” eller ”symmetriskt åt var sin sida”. Fysikfacit använder inte summatecken: skriv \(F_{\text{upp}}=F_{\text{ned}}\), \(F_{\text{höger}}=F_{\text{vänster}}\), \(M_{\text{moturs}}=M_{\text{medurs}}\) och \(F_{\text{res}}\). 4.316 och 4.317 fick figurer och nya facit, och 556 summatecken i 229 Fy1-uppgifter ersattes. [Beslut, uppgifter och tester](FY1_SNOREN_SUMMATECKEN_2026-12-21.md).

Fy1 och Fy2, spännkraft F_s (2026-12-21, felrapport Fy1 4.896). Spännkraften i snören, rep, linor, vajrar och kedjor skrivs \(F_s\), med s som index. Skriv inte S, T, \(F_{\text{rep}}\) eller \(F_{\text{lina}}\). Flera spännkrafter skrivs \(F_{s1}\) och \(F_{s2}\), och i figurer skrivs F med nedsänkt s. Komposanterna heter fortfarande \(F_x\) och \(F_y\). En kraft som texten kallar vågrät ritas vågrät: repet i 4.896 lutade. Arbete \(W=F\cdot s\), kraftvektorer och periodtid och temperatur T ändrades inte. [Omfattning, undantag och tester](FY_SPANNKRAFT_FS_2026-12-21.md).

Fy2, spolar från sidan (2026-12-21). Rita lindningen som spole 1 i 3.97: främre halvvarv mörka och tjocka, bakre ljusa och tunna, så att lindningsriktningen syns. Lägg ingen pil ovanpå lindningen; markera strömriktningen på ledningen. 3.476–3.482 hade lika ellipser och ritades om, och i 3.34, 3.63, 3.70, 3.99 och 3.102 flyttades strömpilen. Facit i 3.70 innehöll text om rörelsemängd och skrevs om. [Ändringar och kontroller](FY2_SPOLAR_FIGURER_2026-12-21.md).

[Fy1 Newtons lagar, 2026-12-21](FY1_NEWTON_2026-12-21.md). Läs delkortets hela text även när frågan skiljer sig från inledningen med några ord. Behåll gemensam inledning och nödvändiga mellanresultat. I 4.201 och 4.237 kunde figuren behållas genom att korta frågan. Byt eller utelämna en kraftbild när kraftläget ändras. Kontrollera delarnas bokstäver mot facit. Tyngdkraften utgår från det valda systemets tyngdpunkt, kontaktkrafter från kontakten. Skilj luftmotståndet på skärmen från selens kraft på personen. Lägg förklaringar i lösningen och behåll bara nödvändiga beteckningar i bilden.

[Fy1, resten av kraftkapitlet den 21 december 2026](FY1_KRAFTKAPITEL_2026-12-21.md). Vid ändrad geometri ska bara bilden för det aktuella försöket visas. Kontrollera särskilt 4.245 c och 4.251 b. I 4.911 och 4.912 börjar friktion och normalkraft i kontaktytan. Vid glidning utan rotation ska även momentet kring tyngdpunkten vara noll. Kontrollera a, b och c mot facit också på pappersuppgifter och spelkort med flera svarsfält. Ta med äldre 3-nummer när kapitel 4 granskas.

[Fy1 och Fy2, deluppgifter och figurer den 21 december 2026](FYSIK_DELUPPGIFTER_2026-12-21.md). Kontrollera hela kortet när flera delar skiljs åt av enheten. I Fy2 5.19 och 5.20 försvann enheten ur frågan trots att den fanns i rättningen. Låt mellanresultat som behövs efter ett hopp stå kvar. I flerval ska frågan passa alternativen även om lärarbladet ber om en motivering. Vid figurjämförelser ska båda försöken synas samtidigt. I Fy1 8.126 kontrollerar testerna nu att det finns två kompletta kretsar med tre lampor var i samma bild. Följ kraftpilen från dess verkliga startpunkt, exempelvis från linans fäste i 5.627.

[Fy1 kapitel 8 och 9, fristående frågor och deluppgifter](FY1_FRISTAENDE_8_9_2026-12-22.md) (2026-12-22). Kontrollera om inledning, figur eller alternativtext namnger den kärna som eleven ska bestämma. Lägg data för senare beräkningar i rätt del. Räkna om facit utifrån visade siffror när spelet och övningsbladet har olika precision, som i 8.424 b. Se `tools/fy1-fristaende-8-9-2026-12-22.test.js`.

[Fy2, figurer i flerdelade uppgifter](FY2_FIGURKORT_2026-12-22.md) (2026-12-22). Granska även banans form och figurens alternativtext. I 1.65 avslöjade den ritade banan svaret i c. Kontrollera hastighetspilens tangent och låt fältkryss lämna plats åt pilar och mått. Se `tools/fy2-figurkort-2026-12-22.test.js`.

[Kraftpilar och fält i Fy2](FY2_KRAFTFALT_2026-12-22.md) (2026-12-22). Rita båda fälten i hastighetsväljaren. Kontrollera partikelns ingångshöjd, banans tangent och cirkelradier vid samma fart respektive samma accelerationsspänning. Håll isär laddningens tecken och beloppet vid kraftberäkningar. Se `tools/fy2-kraftfalt-2026-12-22.test.js`.

2026-12-22. [Fy2 – induktionsfigurer](FY2_INDUKTIONSFIGURER_2026-12-22.md). Visa försöket utan att rita svaret (3.474). Placera magneten mellan bakre och främre halvvarv när den ligger i spolen (3.497). Vid konstant fält och växande slinga ska fältsymbolerna ligga kvar (3.197).

2026-12-22. [Fy2 – jordens magnetfält och växelström](FY2_JORDFALT_VAXELSTROM_2026-12-22.md). Kontrollera nålens sida med högerhandsregeln även när frågan bara gäller beloppet (3.29 och 3.539). Ta bort bokstavsinstruktioner när svarsknapparna visar ord (3.230–3.240). Visa en last när det går sekundärström (3.77).

2026-12-22. [Fy2 – vågrörelselära och stråloptik](FY2_OPTIK_2026-12-22.md). Mät infallsvinkeln från normalen (4.12). Rita pilar i ljusets riktning från föremålet till ögat (4.399 och 4.403). Visa bara infallet när eleven själv ska avgöra brytningens riktning (4.10 och 4.55).

2026-12-22. [Fy2 – elektromagnetiska vågor och temperaturstrålning](FY2_STRALNING_2026-12-22.md). Kontrollera både topparnas våglängd och kurvornas gemensamma skala (4.8, 4.59, 4.71). Kontrollera även att beräknad temperatur är rimlig för föremålet (4.477) och att ett exempelavstånd inte kallas minimiavstånd (4.497).

2026-12-22. [Fy2 – fotoner, de Broglie-vågor och atomstruktur](FY2_ATOM_2026-12-22.md). Fotoelektroner lämnar den belysta ytan (4.14–4.15). Rita energinivåerna proportionellt och låt eleven själv hitta möjliga övergångar i ett prov med många atomer (4.527, 4.550). Kontrollera både delkortets text och dess separata frågefält (4.509 b).

2026-12-22. [Fy2 – avståndsmätning och magnituder](FY2_PARALLAX_2026-12-22.md). Ange ytterlägen och korrigering för egenrörelse när en uppmätt förskjutning ska halveras (5.436). Kontrollera att stjärnans och solens magnituder avser samma strålning (5.447).

2026-12-22. [Fy2 – HR-diagram och stjärnors utveckling](FY2_HR_2026-12-22.md). Skriv inte ut namnet på det band eleven ska identifiera (5.47). Rita riktningspilar från den markerade stjärnan (5.386). Ta bara med resultat från a om b behöver det (5.49).

2026-12-22. [Fy2 – exoplaneter](FY2_EXOPLANETER_2026-12-22.md). Anpassa planetens storlek till transitdjupet. Kontrollera att skalan räcker för den precision facit kräver (5.377). Mät perioden mellan två nollpassager i samma riktning (5.474).

2026-12-22. [Fy2 – kosmologi](FY2_KOSMOLOGI_2026-12-22.md). Rita samma relativa våglängdsändring för alla linjer från samma galax (5.10 och 5.488). Ange att fart beräknad med v ≈ zc är en grov uppskattning vid z = 0,25 (5.52).

2026-12-22. [Fy2 – tidsdilatation och längdkontraktion](FY2_TID_LANGD_2026-12-22.md). Fråga i vilket referenssystem båda utsändningarna sker på samma plats (6.366). Ingen klocka är i vila relativt en ljuspuls. Visa mätstaven respektive kuben när uppgiften gäller deras längder (6.331 och 6.333).

2026-12-22. [Fy2 – relativistisk energi](FY2_ENERGI_2026-12-22.md). Skilj på en ändring i vilomassa och den massa som motsvarar rörelseenergin (6.36). Visa mätvärdet i figuren utan att ge formeln som eleven ska välja (6.340). Kontrollera om grafen visar total energi eller rörelseenergi (6.345, 6.363–6.364).

2026-12-22. [Fy1 och Fy2 – helhetsgranskning](FYSIK_HELHET_2026-12-22.md). Lägg gemensamma villkor i samma inledning på varje delkort. Visa bara figurer som stämmer med den aktuella delen. Lägg nödvändiga antaganden i frågan och spara förklaringen till facit. Märk kraftpilar och kontrollera både angreppspunkt och riktning.

2026-12-22. [Pedagogiska lösningsförslag i Fy1 och Fy2](FYSIK_PEDAGOGISKA_FACIT_2026-12-22.md). Skilj på kraftens tecken och storlek. Visa hur en fartändring fås ur impulsen. Behåll oavrundade mellanvärden och visa den slutliga avrundningen direkt, särskilt i 5.814 i Fy1 och 5.332 i Fy2.

2026-12-22. [Fy1 och Fy2 – språk på nivå 1–3](FYSIK_SPRAK_NIVA123_2026-12-22.md). Fråga direkt efter det eleven ska ta reda på. Ange om en fjäders förlängning är total eller tillkommer. Fråga efter att nå gränsen när beräkningen använder likhet. Ange rörelseriktningen när den påverkar tecknet på arbetet.

2026-12-22. [Språk i hela Fy1 och Fy2](FYSIK_HELA_BANKER_SPRAK_2026-12-22.md). Håll ihop varje tal med rätt föremål och riktning. Ange referenssystem när flera farter jämförs. Kontrollera om samma ekvation ger fler än en möjlig vinkel. Behåll de villkor som avgör svaret på varje delkort.

2026-12-23. [AI och SCEN](AI_SCEN_2026-12-23.md). Ange alltid klassgränsen. I genomgångens exempel ger exakt 50 % klass 0. Ange även vilken gren som besöks först vid DFS. Skilj sneda urval i data från bias som parameter i en modell.

2026-12-27. [AI-aktiviteter och SCEN](AI_AKTIVITETER_2026-12-27.md). AI har nu fristående kort även i kapitel 1 och 2. Läs frågan ur t för dessa, fraga för delkort. Utgå från kap och omr, inte ID-prefix. I NIM förlorar den som tar sista pinnen.

2026-12-27. [AI-figurer](AI_FIGURER_2026-12-27.md). Skilj formens facit från områdets klass. Kontrollera avståndet till den ritade gränsen och räkna om svar från de synliga talen. Håll isär givna Q-värden och summerade belöningar.

2026-12-27. [Arbetsgång för AI1](AI_ARBETSGANG.md) och [progressionslogg](AI_PROGRESSION.md). Räkna huvuduppgifter och elevkort separat. Vid öppna provfall ges bedömningsstöd per del på papper. Spelalternativen tränar igenkänning av resonemang. Se 0.116–0.121.
