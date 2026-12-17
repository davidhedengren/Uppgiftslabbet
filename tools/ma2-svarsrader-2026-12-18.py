r"""Ma2: svarsrad i facit som saknar den (2026-12-18).

FACITMALL kräver en svarsrad (<p class="facit-svar"><strong>Svar:</strong> …</p>) sist i varje facit. 230 facit och
226 deluppgifter i spelläget saknade den i Ma2. Svarsraderna skrivs för hand. Facit där ”Svar:” stod i ett vanligt
stycke får klassen facit-svar. Svarsrader utan ledet ”Svar:” (1088 st, oftast <strong>…</strong>) får standardformen.
85 facit hade steglistor utanför sin facit-del, och sex av dem hade en hänvisning som ”i a)” som brutits ut till en
falsk deluppgift. Delarna byggs om så att varje steg ligger i sin del. Ma2-banken skrivs med Strangbyte (exakta
strängbyten inom varje kort).

  python -X utf8 tools/ma2-svarsrader-2026-12-18.py [--skriv]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

SVAR = {
    # algebra, linjära funktioner och ekvationssystem
    '1.41': r'\(2x^2+7x-15\).',
    '1.44': r'\((x-5)(x+5)\).',
    '1.46': [r'\(x^2+12x+36\).', r'\(9x^2-12x+4\).'],
    '1.47': r'\((n+2)^2-n^2=4(n+1)=8k\), som är delbart med 8.',
    '1.48': r'Leo har tappat mittentermen. Rätt är \((x-4)^2=x^2-8x+16\).',
    '1.49': r'\(4x^2-20x+25\).',
    '1.81': [r'Oändligt många lösningar.', r'Ingen lösning.', r'En lösning.'],
    '1.86': r'\((x-3-2y)(x-3+2y)\).',
    '1.105': r'\(f(x)=\frac{11}{3}x+\frac{2}{3}\) och \(g(x)=\frac{2}{3}x+\frac{11}{3}\).',
    '1.209': [r'Ingen lösning.', r'Oändligt många lösningar.', r'En lösning.'],
    '1.265': r'Nej. Villkoren är oförenliga, så ingen linjär funktion uppfyller båda.',
    '1.332': r'65 535.',
    '1.313': [r'Nej. Vägningarna räcker inte, och det finns oändligt många möjliga vikter.', r'Lådan väger 1 kg och en bok 0,5 kg.'],
    '1.314': [r'Utan paus möts de tidigare. Pausen gör att cyklisten står still medan vandraren fortsätter.', r'Efter 30 min, 6 km från cyklistens startplats.'],
    '1.315': [r'6 st 35-kronorskuponger och 8 st 50-kronorskuponger, eller 16 och 1.', r'Nej. Båda sätten kräver fler än 12 kuponger.'],
    '1.327': r'\(x=1\).',
    '1.675': r'200 minuter.',
    '1.679': r'\(y=2x-2\) och \(y=-0{,}5x+3\).',
    '1.680': r'Ingen lösning.',
    '1.681': r'Insättning av \(x=4\) ger \(y=3\) i båda ekvationerna.',
    '1.682': r'\(y=2x+1\).',
    '1.684': r'\(k=-0{,}5\) och \(m=3\).',
    '1.686': r'12 kr per kilometer.',
    '1.687': r'När man använder mindre än 6 GB.',
    '1.688': r'\(y=11\).',
    '1.689': r'\(y=1{,}5x-1\).',
    '1.690': r'\(y=-x+3\) och \(y=-x-1\).',
    '1.691': r'\(y=2x-3\).',
    '1.692': r'Aldrig. Gym A kostar alltid 200 kr mer.',
    '1.693': r'Nej. Den andra ekvationen ger ingen ny information, så systemet har oändligt många lösningar.',
    '1.694': r'Systemet saknar lösning. Linjerna är parallella.',
    '1.695': r'\(a=2\).',
    '1.696': r'Ett äpple väger 150 g och melonen 800 g.',
    '1.698': r'10 liter av varje lösning.',
    '1.700': r'36.',
    '1.701': r'Båtens fart är 10 km/h och strömmens fart 2 km/h.',
    '1.702': r'Ljuset var 22 cm från början och har brunnit ut efter 11 timmar.',
    '1.703': r'77 °F.',
    '1.704': r'16 cm.',
    '1.705': r'Klockan 18.00.',
    '1.706': r'Startavgiften är 55 kr och priset 20 kr/km.',
    '1.707': r'Efter 6 år.',
    '1.708': r'\(k=-0{,}5\).',
    '1.709': r'\((2,\,4)\).',
    '1.710': r'\(y=2x-3\).',
    '1.712': r'300 kr är den fasta avgiften, som betalas oavsett antal dagar.',
    '1.713': r'\((2,\,3)\).',
    # andragradsekvationer, funktioner, logaritmer och modeller
    '2.32': r'\(a=\frac{9+3\sqrt{105}}{16}\) eller \(a=\frac{9-3\sqrt{105}}{16}\).',
    '2.63': r'\(a=9\).',
    '2.69': r'Residualen är \(-2{,}9\) för den linjära modellen och ungefär \(0{,}2\) för den exponentiella. Vid \(x=4\) passar den exponentiella bättre.',
    '2.71': r'\((x+2)^2-3\).',
    '2.72': r'Potensmodellen, eftersom sträckan ökar allt snabbare. Långt utanför intervallet kan sambandet ändras.',
    '2.88': r'a) \(f(x)=2(x-2)^2-5\). b) \(x=2\).',
    '2.98': [r'\(f(3)=75\). Efter 3 minuter finns 75 liter kvar.', r'\(t=6\) minuter.'],
    '2.104': r'\(k=11\).',
    '2.123': [r'\(x=0\) eller \(x=5\).', r'\(x=0\) eller \(x=-4\).', r'\(x=2\) eller \(x=-2\).'],
    '2.131': r'\(p=6\) eller \(p=-6\).',
    '2.133': [r'\(x=-\tfrac32\) eller \(x=4\).', r'\(x=2\) eller \(x=-1\).', r'\(x=-\tfrac14\) eller \(x=3\).'],
    '2.137': r'a) \(f(x)=(x+4)(x-3)\). b) \(f(x)=x^2+x-12\).',
    '2.142': r'\(x=-3\) och \(x=1\).',
    '2.183': [r'2.', r'\(-3\).', r'7.'],
    '2.206': r'a) 25. b) 12. c) Funktionerna används i olika ordning, så mellanvärdena blir olika.',
    '2.208': r'\(f(x)=3x-2\) eller \(f(x)=-3x+4\), och \(f(2)=4\) eller \(f(2)=-2\).',
    '2.212': r'Påståendet är falskt, till exempel för \(f(x)=3x+(x-2)(x-4)\). Om man vet att \(f\) är linjär blir slutsatsen säker.',
    '2.213': [r'3.', r'\(-2\).', r'12.'],
    '2.214': r'23.',
    '2.220': r'\(x=9\).',
    '2.230': r'\(x^4=80\) är en potensekvation och löses med fjärderoten. \(4^x=80\) är en exponentialekvation och löses med logaritmer.',
    '2.240': r'Ökningen är 7 % per \(x\)-enhet.',
    '2.256': [r'\(x=0\) eller \(x=4\).', r'\(x=0\) eller \(x=-3\).', r'\(x=-3\) eller \(x=3\).'],
    '2.364': r'\(g\) har störst startvärde, och \(f\) har förändringsfaktor större än 1.',
    '2.378': r'\(x\approx5{,}64\).',
    '2.391': [r'Ja. Varje parkeringstid ger exakt en kostnad.', r'Nej. Samma kostnad hör till flera parkeringstider.'],
    '2.396': r'\(f(10)=31\).',
    '2.399': r'\(x=-3\) eller \(x=3\).',
    '2.405': r'Till exempel \(x=y^2\), där \(x=4\) ger både \(y=2\) och \(y=-2\).',
    '2.406': r'Ja. Varje första tal har exakt ett värde.',
    '2.412': r'\(f(5)=90\). Efter 5 minuter finns 90 liter kvar.',
    '2.510': r'Efter 11 år.',
    '2.513': r'En linjär modell, \(y=3x+5\), eftersom differenserna är konstanta.',
    '2.521': [r'\(x=0\) eller \(x=9\).', r'\(x=0\) eller \(x=-5\).', r'\(x=0\) eller \(x=3\).'],
    '2.660': r'Ungefär 7,2 % per år.',
    '2.706': [r'Ramens bredd är 2 cm.', r'Den större lösningen ger negativa sidlängder.'],
    '2.707': [r'Priset 110 kr, med intäkten 7920 kr.', r'5 extra platser.'],
    '2.708': [r'Ungefär 0,056 m.', r'Ungefär 0,121 m.'],
    '2.709': [r'5 m, 12 m och 13 m.', r'Ungefär 36,74 m band.'],
    '2.710': [r'2 minuter.', r'\(d=0{,}75\).'],
    '2.711': [r'\(a=0{,}5\), \(b=0{,}5\) och \(c=1\).', r'\(E(3)=8\) och \(Q(3)=7\). Båda modellerna passar mätpunkterna exakt, så punkterna kan inte skilja dem åt.'],
    '2.712': [r'4 körningar.', r'7 körningar. Arean minskar med 19 % per körning, inte 10 %.'],
    '2.713': [r'Efter 2 veckor.', r'Efter ungefär 2,38 veckor. Då har kampanj B flest registreringar.'],
    '2.714': [r'Ungefär 30,41. Det är intensiteterna som adderas, inte mätarvärdena.', r'10 lampor.'],
    '2.715': [r'Efter 34 månader.', r'25 %. Minskningen räknas på det förhöjda antalet.'],
    '2.716': [r'24 personer.', r'Högst 3 personer.'],
    '2.717': [r'Kvadratens sida är ungefär 5,3 cm och cirkelns radie ungefär 3,0 cm.', r'Gustav har fel. Cirkelns area är ungefär 27,3 % större.'],
    '2.718': [r'\(k=10\).', r'Linjen ligger som mest 4 cm under kurvan.'],
    '2.770': r'En exponentiell modell.',
    '2.771': r'En linjär modell med negativ lutning.',
    '2.772': r'En andragradsmodell.',
    '2.774': r'\(b\approx1{,}40\).',
    '2.775': r'Ungefär 45 tusen bakterier.',
    '2.776': r'Den exponentiella modellen.',
    '2.777': r'Modellen kan inte användas långt utanför mätområdet.',
    '2.778': r'Graf B.',
    '2.779': r'\(a=1{,}5\).',
    '2.780': r'Efter 9 timmar.',
    '2.781': r'För \(x\) större än ungefär 2,9.',
    '2.782': r'Grafen blir dubbelt så hög och skär \(y\)-axeln i \(2C\).',
    '2.783': r'20 %.',
    '2.784': r'4000 bakterier.',
    '2.785': r'Graf A.',
    '2.786': r'Ingen reell lösning.',
    '2.787': r'\(k\gt-3\).',
    '2.789': r'Han tappar lösningen \(x=0\). Ekvationen har lösningarna \(x=0\) och \(x=6\).',
    '2.792': r'\(p=-3\) och \(q=-4\).',
    '2.793': r'\(x=5\).',
    '2.794': r'\(x=5\).',
    '2.795': r'Båda rötterna är negativa.',
    '2.796': r'\(q=8\).',
    '2.797': r'\(p=-4\) och \(q=1\).',
    '2.798': r'\(2\lt x\lt4\).',
    '2.799': r'A.',
    '2.800': r'\(x=9\).',
    '2.801': r'\(f(x)=5x^2\).',
    '2.802': r'A.',
    '2.803': r'\(a=3\) och \(n=3\).',
    '2.905': r'Modellen följer mätpunkterna mycket väl.',
    # geometri
    '3.01': [r'En sträcka mellan två hörn som inte ligger bredvid varandra.', r'En stråle som delar en vinkel i två lika stora delar.', r'En sträcka från ett hörn vinkelrätt mot motstående sida.'],
    '3.21': r'Ja. Alla kvadrater är rektanglar.',
    '3.92': r'En diameter är en korda genom medelpunkten och en bisektris delar en vinkel i två lika delar.',
    '3.93': r'De ligger i motsvarande läge vid de två skärningspunkterna.',
    '3.94': r'De ligger mellan de parallella linjerna och på varsin sida om transversalen.',
    '3.96': r'Motsvarande vinklar är lika och motsvarande längder har samma skalfaktor.',
    '3.122': r'\(x=4\).',
    '3.124': r'\(c=9\).',
    '3.125': r'Diagonalen delar fyrhörningen i två trianglar, så vinkelsumman är \(180^\circ+180^\circ=360^\circ\).',
    '3.169': r'\(x=4\) cm.',
    '3.189': [r'En sträcka mellan två punkter på en cirkel.', r'En stråle som delar en vinkel i två lika stora delar.', r'En linje som skär två andra linjer.'],
    '3.190': [r'En vinkel med spetsen på cirkelns rand.', r'En vinkel med spetsen i cirkelns medelpunkt.'],
    '3.191': r'En diameter går genom medelpunkten och är dubbelt så lång som radien.',
    '3.194': r'Triangeln med vinklarna \(40^\circ\), \(60^\circ\) och \(80^\circ\) är ett motexempel. Ett motexempel räcker för att ett påstående om alla trianglar är falskt.',
    '3.237': r'\(x=13,\,14,\,\ldots,\,95\).',
    '3.238': r'\(u+z=180^\circ\) och \(v+z=180^\circ\), så \(u=v\).',
    '3.239': r'\(z+w=180^\circ\) och \(u+v+z=180^\circ\), så \(w=u+v\).',
    '3.287': r'\(10+2\sqrt{13}\) längdenheter.',
    '3.344': r'Ja, eftersom \(AC=BC=\sqrt{13}\).',
    '3.393': r'\(DE=6\) cm.',
    '3.394': r'\(EB=4{,}5\) cm.',
    '3.395': r'\(CE=12\) cm.',
    '3.396': [r'\(DE=10\) cm.', r'\(EC=12\) cm.'],
    '3.397': r'\(DE=3\) cm. Skalan är \(\frac{x}{3x}=\frac13\), så \(x\) förkortas bort.',
    '3.398': [r'\(MK=20\) cm.', r'45 cm.'],
    '3.399': r'Trädet är 9,5 m högt.',
    '3.400': r'Ån är 12 m bred.',
    '3.401': [r'\(AC=6\) m.', r'\(FG=1{,}8\) m.'],
    '3.402': [r'\(DB=2{,}0\) m.', r'\(CB=3{,}2\) m.'],
    '3.403': [r'Skuggan är 3,0 m.', r'Skuggan är 4,0 m.'],
    '3.404': [r'54 cm².', r'30 cm².'],
    '3.405': [r'\(FG=10{,}5\) cm.', r'\(AB=18\) cm.'],
    '3.406': [r'Vertikalvinklarna vid \(P\) och alternatvinklarna vid \(A\) och \(C\) är lika, så trianglarna är likformiga enligt VV.', r'\(PC=10\) cm.'],
    '3.407': [r'Felix jämför \(CD\) med \(DA\) i stället för med hela \(CA\).', r'\(DE=4\) cm.'],
    '3.408': [r'\(x=4\).', r'\(AC=12\) cm och \(BC=6\) cm.'],
    '3.409': [r'Areorna växer med kvadraten på längdskalan.', r'\(CD=9\sqrt2\approx12{,}73\) cm.', r'\(\dfrac{CD}{CA}=\dfrac{1}{\sqrt{m+1}}\).'],
    '3.410': [r'\(\dfrac{AP}{PC}=\dfrac{AB}{CD}=\dfrac{18}{8}=\dfrac94\).', r'16 cm².', r'169 cm².'],
    '3.411': [r'\(h=2{,}88\) m.', r'\(h=\dfrac{ab}{a+b}\), som inte beror på avståndet mellan väggarna.'],
    '3.412': [r'\(x=\tfrac43(9-y)\).', r'\(y=3\) cm eller \(y=6\) cm.', r'Bredderna är 8 cm respektive 4 cm, och båda rektanglarna har arean 24 cm².'],
    '3.413': [r'\(P=(4,\,-3)\) eller \(P=(4,\,3)\).', r'\(P=(4,\,-3)\). Bara den punkten ligger 11 m från \(C\).'],
    '3.415': [r'\(x=108^\circ\).', r'\(y=85^\circ\).'],
    '3.421': r'\(w\) är en yttervinkel till triangeln \(ABM\), så \(w=v+v=2v\).',
    '3.423': r'Vinkelsumman ger \(2(u+v)=180^\circ\), så \(\angle ACB=u+v=90^\circ\).',
    '3.511': r'\(u\) är en yttervinkel till triangeln \(OBC\), så \(u=v+v=2v\).',
    '3.428': r'Steg 1 och 2: alternatvinklar vid parallella linjer. Steg 3: vinklarna längs en rät linje är tillsammans \(180^\circ\). Steg 4: insättning av steg 1 och 2 i steg 3.',
    '3.429': r'Iris använder slutsatsen, att triangeln är likbent, som utgångspunkt. Det är ett cirkelresonemang.',
    '3.431': r'\(\angle DOE=\dfrac u2+\dfrac v2=\dfrac{180^\circ}{2}=90^\circ\).',
    '3.433': [r'Summan av yttervinklarna är \(360^\circ\).', r'\(n\cdot180^\circ-(n-2)\cdot180^\circ=360^\circ\), oberoende av \(n\).'],
    '3.435': r'\(\angle A=t\) och \(t=\angle C\), så \(\angle A=\angle C\).',
    '3.506': [r'Sant.', r'Falskt. En parallellogram utan räta vinklar är ett motexempel.', r'Nej. Omvändningen är ”Om \(x^2\gt9\) så är \(x\gt3\)”, och \(x=-4\) är ett motexempel.'],
    '3.446': r'\(\angle ACB=\angle ACH+\angle HAC=90^\circ\), så vinkeln vid \(C\) är rät.',
    '3.457': [r'Vinkeln vid \(M\) är \(180^\circ-90^\circ=90^\circ\).', r'\(\frac{a^2+2ab+b^2}{2}=\frac{2ab+c^2}{2}\), så \(a^2+b^2=c^2\).'],
    '3.555': r'\(x=75^\circ\).',
    '3.556': r'\(x=100^\circ\).',
    '3.557': r'\(x=107^\circ\).',
    '3.558': r'\(x=110^\circ\).',
    '3.559': r'\(x=35^\circ\).',
    '3.560': r'\(x=60^\circ\).',
    '3.561': r'Vinkeln \(\beta\).',
    '3.562': r'\(x=65^\circ\).',
    '3.614': r'\(a\cdot b=c\cdot d\).',
    '3.619': r'När två kordor skär varandra i en punkt inne i cirkeln.',
    '3.626': r'Sidan \(QR\).',
    '3.627': r'\(p^2+q^2=r^2\).',
    '3.681': r'\(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\).',
    '3.682': r'\(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\).',
    '3.690': r'De är vertikalvinklar, och vertikalvinklar är lika stora.',
    # statistik och programspecifika uppgifter
    '4.24': r'Punkten drar ned linjen i höger ände, så lutningen minskar. Sambandet blir svagare och \(|r|\) kan minska.',
    '4.140': r'a) 78 cm. b) Nej. Vecka 20 ligger långt utanför mätperioden.',
    '4.221': r'Sambanden är lika starka men har motsatt riktning.',
    '4.226': r'Kurva A.',
    '4.300': [r'\(r\approx-0{,}99\), ett mycket starkt negativt samband.', r'Nej. Bara skalan ändras.'],
    '4.376': [r'\(r\approx0{,}97\).', r'\(r\approx0{,}87\).', r'\(r\approx-0{,}25\).', r'Klass B studerade mer men skrev ett svårare prov, så det sammanslagna \(r\) visar skillnaden mellan klasserna.'],
    '4.377': [r'\(r\approx0{,}98\).', r'\(r\approx1{,}00\).', r'Maja har fel. Punkterna böjer uppåt, så sträckan följer \(v^2\) och inte \(v\).'],
    '4.378': [r'\(r\approx0{,}82\).', r'Elev 7. Punkten ligger långt under de andra.', r'\(r\approx0{,}99\).', r'Kontrollera mätningen och rätta ett skrivfel. Ta inte bort punkten bara för att \(r\) blir högre.'],
    '4.379': [r'\(r\approx-0{,}98\).', r'\(r\approx-0{,}64\).', r'Temperaturen varierar lite under sommaren och huset värms knappt. Temperaturen påverkar ändå förbrukningen.'],
    '4.380': [r'\(r\approx0{,}90\).', r'\(r\approx0{,}89\).', r'Försök 1. I försök 2 planar skörden ut, så punkterna följer en kurva.'],
    '4.396': r'Diagram A.',
    '4.397': r'Det finns bara ett mycket svagt linjärt samband.',
    '4.398': r'Båda styrs troligen av en tredje faktor, varmt väder.',
    '4.399': r'Lutningen blir mindre, från ungefär 3,7 till ungefär 2,0.',
    '4.401': r'\(r\approx0{,}999\).',
    '4.478': r'Längderna kan beskrivas med en normalfördelning, eftersom andelarna ligger nära 68 % och 95 %.',
    '4.528': r'\(\mu=40\) och \(\sigma=5\).',
    '4.529': r'Sannolikheten att ett värde är högst 60, alltså arean till vänster om 60 under kurvan.',
    '4.382': [r'\(r\approx0{,}96\).', r'Nej. Båda har ökat över tid, och korrelation visar inte orsak.'],
    '5.101': r'0,50 m × 0,90 m eller 0,90 m × 0,50 m. Den största arean är 0,49 m², så 0,50 m² är inte möjlig.',
    '5.138': r'\(V(x)=25x-5000\).',
    '5.147': r'6 långa besök.',
    '5.150': r'\(V(x)=35x-7000\).',
    '5.151': r'30 premiumbiljetter och 50 standardbiljetter.',
}

SPEL = {
    '2.06#0': r'\(x=-2\) och \(x=4\).',
    '2.06#1': r'\(x=1\).',
    '2.10#1': r'\(x=0\) eller \(x=9\).',
    '2.10#2': r'\(x=5\) eller \(x=-5\).',
    '2.16#2': r'\(x=\frac52\) eller \(x=-\frac52\).',
    '2.41#1': r'\(x=0\) eller \(x=7\).',
    '2.41#2': r'\(x=0\) eller \(x=-5\).',
    '2.195#0': r'\(f(x)=(x+3)^2-11\).',
    '2.768#0': r'0,35 m.',
    '2.768#1': r'\(h(5)\approx0{,}76\). Fem år efter planteringen är granen ungefär 0,76 m hög.',
    '2.768#2': r'Ungefär 14 år.',
    '2.768#3': r'Båda modellerna ger 0,35 m vid planteringen och nästan samma höjd efter ungefär 25 år. Maries modell ökar med lika mycket varje år, medan Sörens ökar med lika många procent.',
    '2.768#4': r'Sören tänker sig en procentuell tillväxt och Marie en lika stor ökning varje år. Det är orimligt att granen växer obegränsat.',
    '2.620#1': r'\((1,\,3)\).',
    '2.620#2': r'\(k=2+2\sqrt5\) och \(k=2-2\sqrt5\).',
    '3.78#0': r'\(\angle ACB=90^\circ\).',
    '3.78#1': r'\(\angle BMC=68^\circ\).',
    '3.180#0': r'\(\angle ACB=90^\circ\).',
    '3.180#1': r'\(\angle BMC=54^\circ\).',
    '3.201#0': r'\(A=(-3,\,11)\).',
    '3.202#0': r'\((4,\,3)\).',
    '3.202#1': r'\(r=\sqrt{10}\).',
    '3.202#2': r'\((x-4)^2+(y-3)^2=10\).',
    '3.507#0': r'\(v=68^\circ\).',
    '3.507#1': r'\(\angle AOB=180^\circ-2w\), så \(v=\dfrac{180^\circ-2w}{2}=90^\circ-w\).',
    '3.529#0': r'60 % av kakan.',
    '3.529#1': r'Andelen är \(\dfrac{AB}{AB+AC}\), som inte innehåller \(BC\).',
    '4.136#0': r'\(k\approx1{,}99\).',
    '4.136#1': r'\(m\approx5{,}09\).',
    '4.136#2': r'Ungefär 17,03.',
    '4.143#0': r'Resultatet ökar med 1,8 per träningspass.',
    '4.143#1': r'60.',
    '5.23#0': r'144 000 kr.',
    '5.23#1': r'Efter ungefär 9,77 år.',
    '5.26#0': r'Efter ungefär 8,33 år.',
    '5.26#1': r'Efter ungefär 9,61 år.',
    '5.31#0': r'15 korta besök.',
    '5.31#1': r'9 långa besök.',
    '5.31#2': r'927 minuter.',
    '5.43#0': r'6 personer.',
    '5.43#1': r'8 personer.',
    '5.43#2': r'17 520 kr.',
    '5.56#0': r'8 personer.',
    '5.56#1': r'12 personer.',
    '5.58#1': r'5 m.',
    '5.60#0': r'\(a=-2\).',
    '5.60#1': r'\(C=720\).',
    '5.62#0': r'\(a=2000\).',
    '4.383#1': r'2,0 °C.',
    '4.383#2': r'Nej. Termometrarna följs åt, men B visar i medel 2,0 °C mer än A.',
}

# Facit där bara några delar hade en svarsrad: svar för de övriga delarna (index räknas från 0).
DELSVAR = {
    '1.55': {1: r'\(y=9\), \(6\), \(3\) och \(0\).',
             2: r'I grafen sjunker linjen 1,5 enheter för varje steg åt höger, och i tabellen minskar \(y\) med 3 när \(x\) ökar med 2.'},
    '2.10': {1: r'\(x=0\) eller \(x=9\).', 2: r'\(x=5\) eller \(x=-5\).'},
    '2.16': {2: r'\(x=\frac52\) eller \(x=-\frac52\).'},
    '2.41': {1: r'\(x=0\) eller \(x=7\).', 2: r'\(x=0\) eller \(x=-5\).'},
    '4.146': {1: r'\(y\approx88{,}5\).'},
    '4.383': {1: r'2,0 °C.', 2: r'Nej. Termometrarna följs åt, men B visar i medel 2,0 °C mer än A.'},
}

EFTER_DELSVAR = [
    ('4.146', r'<strong>Svar:</strong> Modell: \(y\approx5{,}7x+42{,}9\), prognos \(88{,}5\), men prognosen är osäker eftersom den ligger utanför dataintervallet.',
     r'<strong>Svar:</strong> Prognosen är osäker, eftersom \(x=8\) ligger utanför mätintervallet.'),
    ('1.55', r'\(k=\frac{3-6}{2-0}=-\frac32=-1,5\)', r'\(k=\frac{3-6}{2-0}=-\frac32=-1{,}5\)'),
    ('1.55', r'Insättning ger \(9,6,3,0\) för \(x=-2,0,2,4\).',
     r'Insättning av \(x=-2\), \(0\), \(2\) och \(4\) ger \(y=9\), \(6\), \(3\) och \(0\).'),
]


def delsvar_i(k):
    for uid, svar in DELSVAR.items():
        q = k.kopia(uid)
        s = q['s']
        starter = [m.start() for m in re.finditer(r'<div class="facit-arbete">', s) if s[:m.start()].endswith('</span>')]
        for i in sorted(svar, reverse=True):
            slut = slut_div(s, starter[i])
            assert 'class="facit-svar"' not in s[starter[i]:slut], (uid, i)
            s = s[:slut] + svarsrad(svar[i]) + s[slut:]
        q['s'] = s
        for uid2, gammal, ny in EFTER_DELSVAR:
            if uid2 == uid:
                q['s'] = ersatt(q['s'], gammal, ny)
        k.byt(q)


# Kombinerade svar som hänvisade till lösningen (”se beviset”) skrivs ut.
SAMMANSATT = {
    '3.419': r'a) \(28^\circ\). b) \(\angle ARB=28^\circ+\angle RBS\) och \(\angle RBS\gt0^\circ\), så vinkeln är större än \(28^\circ\).',
    '3.427': r'a) 3 cm. b) Trianglarna har samma area men olika långa hypotenusor, så de är inte kongruenta. Ett motexempel räcker.',
    '3.440': r'a) Trianglarna har två par lika stora vinklar och är därför likformiga, vilket ger \(DE\cdot BF=AB\cdot AD\). b) \(BF=7{,}5\) cm.',
    '3.442': r'a) \(h=2\) m. b) Likformighetssambanden adderas till \(\frac1h=\frac1a+\frac1b\), och avståndet mellan stolparna förkortas bort.',
    '3.444': r'a) Trianglarna är likformiga med längdskalan \(AD:CM=2\), så \(AP:PC=2:1\). b) 12 cm².',
    '3.448': r'a) Trianglarna \(PAD\) och \(PCB\) är likformiga, vilket ger \(PA\cdot PB=PC\cdot PD\). b) \(CD=9\) cm.',
    '3.454': r'a) 5 cm. b) Både \(PT^2\) och \(PA\cdot PB\) är lika med \(p^2-r^2\).',
    '3.458': r'a) Pythagoras sats ger \(h^2=\frac{3a^2}{4}\), alltså \(h=\frac{\sqrt3}{2}a\). b) \(24\sqrt3\) cm², cirka 41,6 cm².',
    '3.462': r'a) Pythagoras sats ger \(a=4d\), så sidorna är \(3d\), \(4d\) och \(5d\). b) 15 cm. c) 54 cm².',
}


def sammansatt(k):
    for uid, text in SAMMANSATT.items():
        q = k.kopia(uid)
        rader = re.findall(r'<p class="facit-svar">.*?</p>', q['s'], re.S)
        assert len(rader) == 1 and 'se ' in rader[0], (uid, rader)
        q['s'] = q['s'].replace(rader[0], svarsrad(text))
        k.byt(q)

# Övriga rättelser i facit: (id, gammal text, ny text).
ERSATT = [
    ('2.123', r'\Rightarrow x=0,5\]', r'\Rightarrow x=0\text{ eller }x=5\]'),
    ('2.123', r'\Rightarrow x=0,-4\]', r'\Rightarrow x=0\text{ eller }x=-4\]'),
    ('2.256', r'\Rightarrow x=0,4\]', r'\Rightarrow x=0\text{ eller }x=4\]'),
    ('2.256', r'\Rightarrow x=0,-3\]', r'\Rightarrow x=0\text{ eller }x=-3\]'),
    ('2.69', r'=0,2\]', r'=0{,}2\]'),
    ('2.510', r'\frac{1,09}{1,05}', r'\frac{1{,}09}{1{,}05}'),
    ('2.510', r'\lg(1,09/1,05)', r'\lg(1{,}09/1{,}05)'),
    ('3.511', r'<p><strong>Kommunikation (1 A-poäng).</strong> Eleven använder tydliga beteckningar och redovisar hur de avgörande leden leder fram till slutsatsen.</p>', ''),
    ('3.446', r'<p><strong>Kommunikation (1 A-poäng).</strong> Eleven använder tydliga beteckningar och redovisar hur de avgörande leden leder fram till slutsatsen.</p>', ''),
    ('5.92', r' <strong>Svar: \(47\ ^\circ\mathrm{C}\).</strong></p></li></ol></div>', r'</p></li></ol><p class="facit-svar"><strong>Svar:</strong> \(T(x)=-x+40\). När det är \(-7\ ^\circ\mathrm{C}\) ute blir framledningstemperaturen \(47\ ^\circ\mathrm{C}\).</p></div>'),
    ('1.327', 'den lodräta linjen', 'den vertikala linjen'),
    # 2.625: mellanrubriken ”Den sammanlagda ytan.” var en svarsrad, och stegen den inleder hör till b)
    ('2.625', '</div></div><p class="facit-svar"><strong>Den sammanlagda ytan.</strong></p><ol class="facit-steglista" role="list"><li><p>\\[n\\cdot4\\pi r^2',
     '</div></div><div class="facit-del"><span class="facit-mark">b)</span><div class="facit-arbete"><ol class="facit-steglista" role="list"><li><p><strong>Den sammanlagda ytan.</strong></p></li><li><p>\\[n\\cdot4\\pi r^2'),
    ('2.625', '</p></li></ol><div class="facit-del"><span class="facit-mark">b)</span><div class="facit-arbete"><ol class="facit-steglista" role="list"><li><div class="facit-matte">\\[\\sqrt[3]{n}=3',
     '</p></li><li><div class="facit-matte">\\[\\sqrt[3]{n}=3'),
    ('1.25', '<p class="facit-svar">Svaret är alltså fel.</p>', '<p>Svaret är alltså fel.</p>'),
    ('2.787', 'den vågräta linjen', 'den horisontella linjen'),
    ('3.413', 'samma vågräta linje', 'samma horisontella linje'),
    ('4.308', 'den lodräta skalan', 'den vertikala skalan'),
]


def svarsrad(text):
    text = text.replace(r'\prime\prime', "''").replace(r'\prime', "'")
    return '<p class="facit-svar"><strong>Svar:</strong> ' + text + '</p>'


def slut_div(s, start):
    """Index för den </div> som stänger <div …> som börjar vid start."""
    djup, i = 0, start
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        djup += 1 if m.group().startswith('<div') else -1
        if djup == 0:
            return start + m.start()
    raise ValueError('obalanserade div')


def lagg_till(s, text):
    """Lägg svarsraden sist i facit. Har facit delar (a, b, c …) får varje del sin egen svarsrad."""
    assert 'class="facit-svar"' not in s
    assert s.startswith('<div class="facit-v2') and s.endswith('</div>'), s[-40:]
    delar = [m.start() for m in re.finditer(r'<div class="facit-arbete">', s)
             if s[:m.start()].endswith('</span>')]
    if isinstance(text, list):
        assert len(delar) == len(text), (len(delar), len(text))
        for start, t in sorted(zip(delar, text), reverse=True):
            slut = slut_div(s, start)
            s = s[:slut] + svarsrad(t) + s[slut:]
        return s
    assert not delar, 'facit med delar kräver en lista med svar'
    return s[:-len('</div>')] + svarsrad(text) + '</div>'


def ersatt(text, gammal, ny):
    assert text.count(gammal) == 1, (gammal, text.count(gammal))
    return text.replace(gammal, ny)


TAG = re.compile(r'<(/?)([a-zA-Z][\w-]*)\b[^>]*?(/?)>')
VOID = {'br', 'img', 'hr', 'input', 'wbr'}


def barn(s):
    """Toppnivåelement i s som (start, slut, tagg, öppningstagg). Text mellan elementen ger fel."""
    ut, djup, start, namn, opp = [], 0, None, None, None
    pos = 0
    for m in TAG.finditer(s):
        stang, tagg, sjalv = m.group(1), m.group(2).lower(), m.group(3)
        if djup == 0:
            assert not s[pos:m.start()].strip(), ('text', s[pos:m.start()][:60])
        if tagg in VOID or sjalv:
            if djup == 0:
                ut.append((m.start(), m.end(), tagg, m.group(0)))
                pos = m.end()
            continue
        if not stang:
            if djup == 0:
                start, namn, opp = m.start(), tagg, m.group(0)
            djup += 1
        else:
            djup -= 1
            if djup == 0:
                assert tagg == namn, (tagg, namn)
                ut.append((start, m.end(), namn, opp))
                pos = m.end()
    assert djup == 0 and not s[pos:].strip()
    return ut


def inre(s, el):
    a, b, tagg, opp = el
    return s[a + len(opp):b - len('</%s>' % tagg)]


def punkter(s):
    """<li>-elementen i en steglista."""
    ut = []
    for el in barn(s):
        assert el[2] == 'li', el[3]
        ut.append(s[el[0]:el[1]])
    return ut


OL = '<ol class="facit-steglista" role="list">'


def tokens(s):
    """Innehållet i en facit-arbete som ('li', html) och ('raw', html)."""
    ut = []
    for el in barn(s):
        if el[3] == OL:
            ut += [('li', x) for x in punkter(inre(s, el))]
        else:
            ut.append(('raw', s[el[0]:el[1]]))
    return ut


def arbete(toks):
    ut, i = '', 0
    while i < len(toks):
        if toks[i][0] == 'raw':
            ut += toks[i][1]
            i += 1
            continue
        j = i
        while j < len(toks) and toks[j][0] == 'li':
            j += 1
        ut += OL + ''.join(t[1] for t in toks[i:j]) + '</ol>'
        i = j
    return ut


def bygg_om(s):
    """Steglistor direkt efter en facit-del flyttas in i delen; falska delmärken slås ihop med texten före."""
    m0 = re.match(r'<div class="facit-v2[^"]*">', s)
    assert m0 and s.endswith('</div>')
    opp = m0.group(0)
    kropp = s[len(opp):-len('</div>')]
    fore, delar, vantar = [], [], []  # delar: [märke, tokens, svarsrader]

    def placera(el_html, el):
        if el[3] == OL:
            delar[-1][1].extend(('li', x) for x in punkter(inre(kropp, el)))
        elif el[3] == '<p class="facit-svar">':
            delar[-1][2].append(el_html)
        else:
            delar[-1][1].append(('raw', el_html))

    for el in barn(kropp):
        html = kropp[el[0]:el[1]]
        if el[3] == '<div class="facit-del">':
            for h, e in vantar:
                placera(h, e)
            vantar = []
            d = inre(kropp, el)
            m = re.match(r'<span class="facit-mark">([^<]*)</span>', d)
            assert m, d[:80]
            toks, svar = [], []
            rest = d[m.end():]
            for e2 in barn(rest):
                if e2[3] == '<div class="facit-arbete">':
                    toks += tokens(inre(rest, e2))
                else:
                    assert e2[3] == '<p class="facit-svar">', e2[3]
                    svar.append(rest[e2[0]:e2[1]])
            delar.append([m.group(1), toks, svar])
        elif not delar:
            fore.append(html)
        else:
            vantar.append((html, el))
    # efter sista delen: steglistor direkt efter delen hör till den, resten är svans
    svans = []
    for h, e in vantar:
        if e[3] == OL and not svans and not delar[-1][2]:
            placera(h, e)
        else:
            svans.append(h)
    rena = []
    for mark, toks, svar in delar:
        vant = chr(97 + len(rena)) + ')'
        if mark == vant:
            rena.append([mark, toks, svar])
            continue
        assert not svar and not rena[-1][2]
        assert rena and toks and toks[0][0] == 'li' and rena[-1][1][-1][0] == 'li', mark
        forra = rena[-1][1]
        ms = re.fullmatch(r'<li><p>(.*)</p></li>', forra[-1][1], re.S)
        mf = re.fullmatch(r'<li><p>(.*)</p></li>', toks[0][1], re.S)
        assert ms and mf, (forra[-1][1][-80:], toks[0][1][:80])
        if ms.group(1).rstrip().endswith((':', '.')):
            forra.append(('li', '<li><p>I %s %s</p></li>' % (mark, mf.group(1))))
        else:
            forra[-1] = ('li', '<li><p>%s %s %s</p></li>' % (ms.group(1).rstrip(), mark, mf.group(1)))
        forra += toks[1:]
    ut = opp + ''.join(fore)
    for mark, toks, svar in rena:
        assert toks, mark
        ut += ('<div class="facit-del"><span class="facit-mark">%s</span><div class="facit-arbete">%s%s</div></div>'
               % (mark, arbete(toks), ''.join(svar)))
    return ut + ''.join(svans) + '</div>'


# Efter ombyggnaden av delarna: hänvisningar som tidigare var falska deluppgifter
EFTER_DELAR = [
    ('2.616', r'<li><p>I a) ger \(1{,}1761\) och', r'<li><p>Uttrycket i a) ger \(1{,}1761\), och'),
    ('2.616', r'<li><p>I c) ger \(x\approx5{,}49\) och', r'<li><p>Uttrycket i c) ger \(x\approx5{,}49\), och'),
    ('3.457', 'rätvinklig enligt a) med kateterna', 'rätvinklig enligt a), med kateterna'),
]


def delstruktur(k):
    for q0 in list(k.bank):
        q = k.kopia(q0['id'])
        s = q.get('s') or ''
        if 'class="facit-del"' not in s:
            continue
        try:
            ny = bygg_om(s)
        except AssertionError:
            # facit med en inre facit-v2 i varje del (2.390 m.fl.) har redan svarsrader och lämnas
            assert q0['id'] in {'2.390', '2.395', '2.413', '2.444', '5.28'}, q0['id']
            continue
        if ny != s:
            q['s'] = ny
            k.byt(q)
    for uid, gammal, ny in EFTER_DELAR:
        q = k.kopia(uid)
        q['s'] = ersatt(q['s'], gammal, ny)
        k.byt(q)


def norm_rad(m):
    inne = m.group(1)
    if inne.startswith('<strong>Svar:</strong>'):
        # mellanrum mellan delsvaren skrivs som vanligt mellanslag
        return '<p class="facit-svar">' + re.sub(r'\s*(?:&nbsp;)+\s*', ' ', inne) + '</p>'
    h = re.fullmatch(r'<strong>(?:Svar:?\s*)?((?:(?!</strong>).)*)</strong>', inne, re.S)
    assert h, inne[:80]
    text = re.sub(r'\s*(?:&nbsp;)+\s*', ' ', h.group(1)).strip()
    return '<p class="facit-svar"><strong>Svar:</strong> ' + text + '</p>'


def normalisera(s):
    return re.sub(r'<p class="facit-svar">(.*?)</p>', norm_rad, s, flags=re.S)


def svarsformat(k):
    """Svarsrader utan ledet ”Svar:” får standardformen."""
    for q0 in list(k.bank):
        q = k.kopia(q0['id'])
        if q.get('s'):
            q['s'] = normalisera(q['s'])
        for e in q.get('spelDelar') or []:
            if e.get('s'):
                e['s'] = normalisera(e['s'])
        k.byt(q)


def rattelser(k):
    """Facit där ”Svar:” stod i ett vanligt stycke får klassen facit-svar."""
    for uid, gammal, ny in ERSATT:
        q = k.kopia(uid)
        q['s'] = ersatt(q['s'], gammal, ny)
        k.byt(q)
    for q0 in list(k.bank):
        q = k.kopia(q0['id'])
        s = q.get('s') or ''
        if 'class="facit-svar"' in s or '<p><strong>Svar:' not in s:
            continue
        q['s'] = s.replace('<p><strong>Svar:', '<p class="facit-svar"><strong>Svar:')
        k.byt(q)


def delsvar(s, n):
    """Svarsraderna för facitets n delar, eller None. Kombinerade svar (”a) … b) …”) delas upp."""
    delar = re.findall(r'<div class="facit-del"><span class="facit-mark">[^<]*</span>(.*?)(?=<div class="facit-del">|$)', s, re.S)
    rader = [re.findall(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', d, re.S) for d in delar]
    if delar and len(delar) == n and all(len(r) == 1 for r in rader):
        return [r[0] for r in rader]
    alla = re.findall(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', s, re.S)
    if n == 1 and not delar and len(alla) == 1:
        return alla
    if len(alla) == 1:
        bitar = re.split(r'(?:^|\s)([a-h])\)\s', alla[0])
        if bitar[0].strip() == '' and len(bitar) == 2 * n + 1 and \
                [bitar[i] for i in range(1, len(bitar), 2)] == [chr(97 + i) for i in range(n)]:
            ut = []
            for i in range(2, len(bitar), 2):
                t = bitar[i].strip().rstrip(',;').strip()
                ut.append(t[0].upper() + t[1:] if t[:1].islower() else t)
            return ut
    return None


def spel(k):
    for q0 in list(k.bank):
        if not q0.get('spelDelar'):
            continue
        q = k.kopia(q0['id'])
        harled = None
        for i, e in enumerate(q['spelDelar']):
            d = e.get('s') or ''
            if not d or 'class="facit-svar"' in d:
                continue
            if '<p><strong>Svar:' in d:
                e['s'] = normalisera(d.replace('<p><strong>Svar:', '<p class="facit-svar"><strong>Svar:'))
                continue
            nyckel = q['id'] + '#' + str(i)
            if nyckel in SPEL:
                text = SPEL.pop(nyckel)
            else:
                if harled is None:
                    harled = delsvar(q['s'], len(q['spelDelar'])) or []
                if not harled:
                    SAKNAS.append(nyckel)
                    continue
                text = harled[i]
                HARLEDDA.append((nyckel, text))
            assert d.startswith('<div class="facit-v2') and d.endswith('</div>'), (q['id'], i)
            e['s'] = d[:-len('</div>')] + svarsrad(text) + '</div>'
        k.byt(q)
    assert not SPEL, SPEL


SAKNAS, HARLEDDA = [], []


def main(skriv):
    k = Strangbyte('ma2')
    rattelser(k)
    delstruktur(k)
    svarsformat(k)
    sammansatt(k)
    delsvar_i(k)
    for uid, text in SVAR.items():
        q = k.kopia(uid)
        if 'class="facit-svar"' in q['s']:
            continue
        try:
            q['s'] = lagg_till(q['s'], text)
        except AssertionError as e:
            raise AssertionError((uid, e))
        k.byt(q)
    spel(k)
    if '--visa' in sys.argv:
        for nyckel, text in HARLEDDA:
            print('H', nyckel, text)
    assert not SAKNAS, ' '.join(SAKNAS)
    k.spara(skriv)


main('--skriv' in sys.argv)
