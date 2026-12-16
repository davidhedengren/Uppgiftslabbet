"""Fy1 kapitel 3–9. Kör med --skriv för att uppdatera kommentarer och tre preciseringar.
Nyckeln är alltid alternativets text, även om ordningen i elevvyn ändras.
"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    'forsta', Path(__file__).with_name('bygg-fy1-aterkoppling-2026-12-16.py'))
forsta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(forsta)

# Kort, svarstext, tidigare kommentar, ny förklaring.
ANDRINGAR = {
    '3.737': [
        ('3 m/s² (0–2 s), 0 (2–5 s), −6 m/s² (5–6 s)', 'Rätt.',
         'Läs av hur mycket hastigheten ändras per sekund. Först ökar den med 3 m/s varje sekund, sedan är den konstant och sista sekunden minskar den med 6 m/s.'),
    ],
    '4.889': [
        ('Balansvågen jämför massor, och g påverkar båda sidor lika', 'Rätt.',
         'På månen drar tyngdkraften svagare i både föremålet och vikterna. Vågen är därför fortfarande i balans.'),
    ],
    '4.893': [
        ('Sladdens kraft uppåt på lampan och lampans kraft nedåt på sladden', 'Rätt.',
         'Lampan och sladden drar i varandra. Den ena kraften verkar på lampan och den andra på sladden.'),
        ('Tyngdkraften på lampan och takets kraft på sladden', 'De verkar på olika föremål men är inte varandras motkrafter.',
         'Här ingår två olika växelverkningar. Jorden drar i lampan och taket håller i sladden.'),
    ],
    '4.895': [
        ('Lagen drar lika hårt i repet. A vinner för att marken ger A en större friktionskraft än B', 'Rätt.',
         'Se båda lagen och repet som ett enda system. Då är det friktionskrafterna från marken som avgör åt vilket håll systemet accelererar.'),
        ('Repet drar mindre i A än i B', 'Repet drar lika hårt i båda lagen.',
         'Repet är så lätt att det behövs en försumbar kraft för att accelerera själva repet. Därför kan vi räkna med samma spänning i hela repet.'),
    ],
    '4.1086': [
        ('Den fördubblas', 'Rätt.',
         'Accelerationen är den resulterande kraften delad med vagnens massa. Här fördubblas täljaren medan nämnaren är oförändrad.'),
        ('Den halveras', 'Det gäller om massan fördubblas.',
         'För att halvera accelerationen med samma vagn behöver man halvera den resulterande kraften.'),
    ],
    '4.1087': [
        ('A:s acceleration är hälften så stor som B:s', 'Rätt.',
         'Kraften är lika stor på båda slädarna. För A delar man den med en dubbelt så stor massa.'),
    ],
    '4.1102': [
        ('Den ökar lika mycket som den övre bokens tyngd', 'Rätt.',
         'Den övre boken trycker nedåt på den undre med sin tyngd. Bordet måste ge en lika stor extra kraft uppåt.'),
    ],
    '4.1135': [
        ('Den beror på normalkraften och på materialen i ytorna', 'Rätt.',
         'Ju hårdare lådan pressas mot golvet, desto större blir glidfriktionen. Hur mycket den ökar beror på vilka ytor som glider mot varandra.'),
    ],
    '4.1163': [
        ('Förlängningen tredubblas', 'Rätt.',
         'Enligt Hookes lag är förlängningen proportionell mot kraften. En förlängning på till exempel 2 cm blir då 6 cm.'),
    ],
    '4.1164': [
        ('A sträcks 2,5 gånger så mycket som B', 'Rätt.',
         'A är mjukare. En kraft på 10 N skulle förlänga A med 5 cm och B med 2 cm. Kvoten blir 5/2 = 2,5.'),
    ],
    '4.1193': [
        ('Vinkelrätt ut från planet', 'Rätt.',
         'Tänk dig att du vrider planet. Normalkraften följer med och bildar hela tiden vinkeln 90° med ytan.'),
    ],
    '4.1194': [
        ('Vilofriktionen från planet', 'Rätt.',
         'Vilofriktionen verkar uppför planet och balanserar den del av tyngdkraften som drar lådan nedför.'),
    ],
    '4.1226': [
        ('Avståndet halveras', 'Rätt.',
         'I gravitationslagen delar man med avståndet i kvadrat. Halveras avståndet blir nämnaren en fjärdedel så stor.'),
        ('Avståndet fördubblas', 'Det ger en fjärdedel av kraften.',
         'Dubbelt avstånd innebär att man delar med ett fyra gånger så stort tal. Kraften blir då mindre.'),
        ('Båda massorna halveras', 'Det ger en fjärdedel av kraften.',
         'Kraften beror på produkten av massorna. Två halveringar ger en fjärdedel av den ursprungliga kraften.'),
    ],
    '4.1244': [
        ('Momentarmen för handens kraft blir större', 'Rätt.',
         'Med ett tjockare handtag verkar kraften längre från skruvmejselns mittlinje. Samma kraft ger då ett större vridmoment.'),
        ('Handen får bättre grepp, men momentet blir lika stort', 'Momentet blir faktiskt större med större momentarm.',
         'Greppet kan bli bättre. Tänk också på hur långt från vridaxeln handen tar i.'),
    ],
    '5.704': [
        ('Den blir fyra gånger så stor', 'Rätt.',
         'Rörelseenergin beror på farten i kvadrat. När farten fördubblas blir faktorn 2 · 2 = 4.'),
        ('Den fördubblas', 'Farten står i kvadrat i formeln.',
         'Dubbel fart ger dubbel rörelsemängd. I formeln för rörelseenergi ingår farten två gånger.'),
    ],
    '5.707': [
        ('Bil A har dubbelt så stor rörelseenergi', 'Rätt.',
         'Vid samma fart är rörelseenergin proportionell mot massan. Därför ger dubbla massan dubbel rörelseenergi.'),
    ],
    '5.806': [
        ('A har halva farten jämfört med B', 'Rätt.',
         'Massan gånger farten ska ge samma värde för båda föremålen. Dubbel massa och halv fart ger samma produkt.'),
    ],
    '6.703': [
        ('Lika stort i alla tre', 'Rätt.',
         'I alla tre kärlen är det lika långt från vattenytan till botten. På samma djup i samma vätska är trycket lika stort.'),
    ],
    '6.722': [
        ('Lika stor som tyngden', 'Rätt.',
         'Klossen ligger stilla. Vattnet måste därför trycka klossen uppåt lika mycket som jorden drar den nedåt.'),
    ],
    '6.744': [
        ('Större area ger mindre tryck', 'Rätt.',
         'Snöskorna fördelar tyngden över en större yta. Då blir kraften på varje kvadratcentimeter snö mindre.'),
    ],
    '6.762': [
        ('0 K, alltså −273 °C', 'Rätt.',
         'Vid konstant tryck är volymen proportionell mot temperaturen i kelvin. I modellen blir båda noll samtidigt.'),
        ('−100 °C', 'Gasens volym är inte noll där.',
         'Vid −100 °C är temperaturen fortfarande ungefär 173 K. Gasen har då en volym kvar enligt gaslagen.'),
        ('Volymen kan aldrig bli noll vid någon tänkbar temperatur', 'Modellen ger volymen noll vid den absoluta nollpunkten.',
         'En verklig gas kan övergå i vätska när den kyls. Här gäller frågan vad idealgaslagen förutsäger.'),
    ],
    '7.263': [
        ('Den är oförändrad, 0 °C', 'Rätt.',
         'Energin går åt till att lösa upp isens kristallstruktur. Först när all is har smält kan vattnets temperatur stiga.'),
        ('Den stiger hela tiden', 'Energin går till smältningen, inte till att höja temperaturen.',
         'En isbit som är kallare än 0 °C värms först upp. Här har isen redan nått smältpunkten.'),
        ('Den sjunker', 'Temperaturen sjunker inte när energi tillförs.',
         'För att kyla blandningen av is och vatten skulle man behöva föra bort energi.'),
        ('Den stiger först och sjunker sedan', 'Temperaturen är konstant under hela smältningen.',
         'Så länge is och vatten är i jämvikt vid samma tryck har de en gemensam smälttemperatur.'),
    ],
    '7.267': [
        ('Vattnet avdunstar och tar energi från huden', 'Rätt.',
         'Vinden för bort fuktig luft så att mer vatten kan avdunsta. Ju snabbare vattnet avdunstar, desto snabbare kyls huden.'),
    ],
    '8.5c': [
        ('Kylskåpet tillför värme till rummet.', 'Kylskåpet flyttar värme från insidan ut genom baksidan, och med öppen dörr ligger båda i samma rum. Dessutom blir elenergin som kompressorn tar från nätet värme i rummet.',
         'Elenergin som driver kompressorn blir till värme i rummet. Därför stiger temperaturen.'),
        ('Kylskåpet kyler hela rummet.', 'Luften som strömmar ut ur skåpet är kall, men vart tar värmen vägen? Kylskåpet lämnar den genom baksidan, alltså i samma rum. Dessutom blir elenergin som kompressorn använder värme. Rummet blir därför varmare.',
         'Luften vid dörren känns kall, men vart tar värmen vägen? Den kommer ut på baksidan, i samma rum.'),
        ('Rummets energi påverkas inte.', 'Det hade stämt om kylskåpet bara flyttade värme inom rummet. Men kompressorn tar också elenergi från nätet, och den energin blir till slut värme i rummet. Rummets energi ökar alltså.',
         'Värmen som flyttas inom rummet ändrar inte rummets totala energi. Men vad kommer in genom sladden?'),
    ],
    '8.646': [
        ('Strömmen ökar och ersättningsresistansen minskar', 'Rätt.',
         'Strömmarna genom lamporna adderas. Vid samma spänning betyder en större totalström att ersättningsresistansen är mindre.'),
    ],
    '8.652': [
        ('Bladen går ihop, eftersom elektroner dras upp mot knappen', 'Rätt.',
         'När elektroner lämnar bladen minskar deras negativa laddning. Då stöter bladen bort varandra svagare.'),
        ('Bladen går ännu mer isär, eftersom staven är laddad', 'Det händer om staven har samma tecken som elektroskopet.',
         'Bladen skulle först gå mer isär om en negativ stav drev fler elektroner från knappen till bladen.'),
    ],
    '8.654': [
        ('A är positivt laddad eller oladdad', 'Rätt.',
         'B stöter bort C och är alltså negativ. Om A är oladdad kan B förskjuta elektronerna i A så att den närmaste sidan blir positiv.'),
    ],
    '8.660': [
        ('Lampa 2 har kortslutits, så att strömmen går förbi den', 'Rätt.',
         'När strömmen går förbi lampa 2 minskar kretsens resistans. Då går det mer ström genom lampa 1 och 3, som lyser starkare.'),
    ],
    '8.842': [
        ('De stöter bort varandra', 'Rätt.',
         'Varje kula påverkas av en kraft som är riktad bort från den andra kulan. Det gäller både två positiva och två negativa kulor.'),
    ],
    '8.843': [
        ('Elektroner har flyttats från tröjan till ballongen', 'Rätt.',
         'Ballongen har fått ett överskott av elektroner. Tröjan har förlorat lika många elektroner och blir positivt laddad.'),
    ],
    '8.845': [
        ('Sidan närmast staven', 'Rätt.',
         'Den positiva staven drar till sig fria elektroner i metallen. De samlas på den sida av burken som är närmast staven.'),
        ('Sidan längst från staven', 'Elektronerna dras mot den positiva staven, inte bort från den.',
         'På den bortre sidan uppstår ett underskott av elektroner. Den sidan blir därför positiv.'),
    ],
    '8.851': [
        ('Elektroner leds till jorden och kulan blir oladdad', 'Rätt.',
         'Metalltråden ger de extra elektronerna en väg bort från kulan. När överskottet är borta är kulan neutral.'),
    ],
    '9.473': [
        ('Ultraviolett strålning', 'Rätt.',
         'Strax bortom violett i spektrumet börjar det ultravioletta området. Vid ännu högre frekvenser kommer röntgenstrålningen.'),
        ('Gammastrålning', 'Gamma har högre frekvens än röntgen.',
         'I den vanliga bilden av spektrumet ligger gamma på andra sidan röntgenområdet, mot högre frekvenser.'),
    ],
    '9.474': [
        ('Mikrovågor', 'Rätt.',
         'Följ pilen mot högre frekvens. I figuren ligger mikrovågorna efter radiovågorna och före den infraröda strålningen.'),
    ],
    '9.479': [
        ('En foton blått ljus', 'Rätt.',
         'Ju högre frekvens ljuset har, desto mer energi bär varje foton. Av de fyra alternativen har blått ljus högst frekvens.'),
    ],
    '9.480': [
        ('Den fördubblas', 'Rätt.',
         'Fotonens energi är frekvensen gånger Plancks konstant. När frekvensen fördubblas blir också produkten dubbelt så stor.'),
    ],
    '9.487': [
        ('Några millimeter aluminium', 'Rätt.',
         'Betapartiklar förlorar energi när de passerar genom aluminium. Hur tjock plåt som behövs beror på partiklarnas energi.'),
        ('Flera decimeter bly', 'Så mycket behövs för stark gammastrålning, inte för beta.',
         'Så tjockt bly skulle också stoppa partiklarna. Frågan gäller hur mycket material som behövs.'),
    ],
    '9.488': [
        ('Alfastrålning', 'Rätt.',
         'Alfapartikeln har två positiva elementarladdningar. Den påverkar elektroner i många atomer på en kort sträcka.'),
    ],
    '9.489': [
        ('Gammafotoner saknar laddning och växelverkar sällan med atomerna', 'Rätt.',
         'En gammafoton kan passera många atomer utan att lämna ifrån sig energi. Därför kan den nå långt in i ett material.'),
    ],
    '9.490': [
        ('Betastrålning', 'Rätt.',
         'Betapartiklarna tar sig igenom papperet. I den tätare aluminiumplåten förlorar de resten av sin rörelseenergi.'),
    ],
    '9.498': [
        ('En positron och en neutrino', 'Rätt.',
         'När en proton blir en neutron tar positronen med sig den positiva laddningen. Samtidigt lämnar en neutrino kärnan.'),
    ],
    '9.499': [
        ('En proton i kärnan fångar en elektron och blir en neutron', 'Rätt.',
         'En elektron från ett av atomens inre skal fångas in i kärnan. Då minskar atomnumret med ett medan masstalet är oförändrat.'),
    ],
    '9.500': [
        ('Den sänder ut gammastrålning', 'Rätt.',
         'Överskottsenergin kan lämna kärnan som en gammafoton. Kärnan har då kvar samma antal protoner och neutroner.'),
    ],
    '9.501': [
        ('Beta-minus', 'Rätt.',
         'Vid beta-minus-sönderfall omvandlas en neutron till en proton. Då minskar skillnaden mellan antalet neutroner och antalet protoner med två.'),
    ],
    '9.502': [
        ('Beta-minus', 'Rätt.',
         'Följ pilen från start till slut. Antalet neutroner går från 8 till 7 medan antalet protoner går från 6 till 7. En neutron har alltså blivit en proton.'),
    ],
    '9.515': [
        ('En proton', 'Rätt.',
         'På vänster sida är summan av masstalen 15 och laddningen är +7e. Kolkärnan står för 14 och +6e. Det fattas alltså en partikel med masstalet 1 och laddningen +e.'),
        ('En neutron', 'Atomnumret stämmer inte då.',
         'En neutron skulle ge rätt masstal men lämna en positiv elementarladdning för lite på höger sida.'),
        ('En elektron', 'Masstalet stämmer inte då.',
         'En elektron har masstalet noll. Då skulle summan av masstalen bara bli 14 på höger sida.'),
    ],
    '9.516': [
        ('En alfapartikel', 'Rätt.',
         'Före reaktionen finns fyra protoner och fyra neutroner. De fördelas lika mellan de två partiklarna, så varje partikel får två av varje sort.'),
    ],
    '9.520': [
        ('Summan av masstalen och den totala elektriska laddningen', 'Rätt.',
         'Summera masstalen och laddningarna på vardera sidan. Räkna också med laddningen hos till exempel en elektron som lämnar kärnan.'),
    ],
    '9.522': [
        ('En heliumkärna med två protoner och två neutroner', 'Rätt.',
         'De fyra partiklarna i kärnan ger masstalet 4. Två av dem är protoner, så kärnan har atomnumret 2 och tillhör helium.'),
    ],
    '9.530': [
        ('Den starka kraften avtar inte med avståndet, och energin bildar nya kvarkpar', 'Rätt.',
         'När man försöker dra isär kvarkarna kan energin bilda en ny kvark och en antikvark. De binder sig till de ursprungliga kvarkarna.'),
    ],
    '9.533': [
        ('Den starka kraften har kort räckvidd, men den elektriska repulsionen verkar mellan alla protoner', 'Rätt.',
         'Varje proton binds främst till sina närmaste grannar. I en stor kärna tillkommer många protoner som stöter bort den på längre avstånd.'),
    ],
    '9.534': [
        ('Den elektromagnetiska kraften', 'Rätt.',
         'Kompassnålen är en liten magnet. Jordens magnetfält vrider nålen så att den ställer in sig längs fältet.'),
        ('Den svaga kraften', 'Den svaga kraften verkar bara inne i atomkärnor.',
         'Den svaga kraften medverkar till exempel vid betasönderfall. Dess räckvidd är mycket kort.'),
    ],
    '9.535': [
        ('De flesta neutriner passerar genom hela jorden utan att växelverka', 'Rätt.',
         'Neutriner saknar elektrisk laddning. Sannolikheten att en neutrino från solen ska reagera med en partikel i jorden är mycket liten.'),
    ],
    '9.536': [
        ('Den elektriska repulsionen och den starka kraften', 'Rätt.',
         'Båda protonerna är positivt laddade och stöter bort varandra. Den starka kärnkraften kan dra dem mot varandra först på mycket kort avstånd.'),
    ],
    '9.559': [
        ('En elektron blir över i atomen och dessutom skapas en positron', 'Rätt.',
         'En neutral dotteratom har en elektron mindre än moderatomen. När man räknar med atommassor måste man därför ta med både den extra elektronens och positronens massa.'),
    ],
    '9.455': [
        ('Varje klyvning frigör nya neutroner som kan klyva fler kärnor', 'Rätt.',
         'En neutron från en klyvning kan få en annan urankärna att klyvas. Då frigörs i sin tur nya neutroner.'),
        ('Gammastrålningen delar nästa kärna', 'Det är neutronerna som startar nya klyvningar.',
         'Gammastrålning kan också sändas ut vid klyvningen. Här är det neutronerna som för kedjan vidare.'),
    ],
    '9.456': [
        ('Att bromsa neutronerna så att de lättare klyver uran-235', 'Rätt.',
         'När snabba neutroner kolliderar med atomkärnor i vattnet förlorar de rörelseenergi. De långsammare neutronerna fångas lättare in av uran-235.'),
    ],
    '9.457': [
        ('De fångar fler neutroner och antalet klyvningar minskar', 'Rätt.',
         'En neutron som fångas av en styrstav kan inte längre klyva en urankärna. Då frigörs mindre energi per sekund.'),
    ],
    '9.465': [
        ('I stjärnornas inre', 'Rätt.',
         'I solens centrum är temperaturen och trycket så höga att vätekärnor kan komma tillräckligt nära varandra för att fusionera.'),
    ],
    '9.466': [
        ('Helium', 'Rätt.',
         'I flera steg bildas en kärna med två protoner och två neutroner. Antalet protoner ger atomnumret 2, alltså helium.'),
        ('Kol', 'Kol bildas först i äldre och tyngre stjärnor.',
         'Kol kan bildas senare i en stjärnas liv, när heliumkärnor slås ihop.'),
    ],
    '9.469': [
        ('Massan minskar och energi frigörs', 'Rätt.',
         'I båda exemplen blir protonerna och neutronerna hårdare bundna. Skillnaden i bindningsenergi frigörs.'),
        ('Den totala massan ökar i båda', 'Massan minskar. Det är därför energi frigörs.',
         'En ökning av partiklarnas sammanlagda vilomassa skulle kräva att energi tillförs.'),
    ],
    '9.472': [
        ('Bränslet måste vara extremt varmt och hållas inneslutet', 'Rätt.',
         'De positiva kärnorna stöter bort varandra. I en het gas rör de sig snabbt. Gasen behöver hållas samlad så att tillräckligt många kärnor hinner reagera.'),
    ],
    '9.569': [
        ('Nukleonerna är svagare bundna i den nya kärnan än i järn-56', 'Rätt.',
         'Järn-56 ligger nära toppen av kurvan för bindningsenergi per nukleon. När bindningsenergin per nukleon minskar krävs ett tillskott av energi.'),
        ('Järnkärnor är för kalla', 'Det handlar om bindningsenergin, inte om temperaturen.',
         'Hög temperatur gör att kärnorna lättare kommer nära varandra. Den avgör inte om reaktionen frigör energi.'),
    ],
}


# Preciseringar av fysiken. Samma alternativ är rätt i alla tre kort.
PRECISERINGAR = {
    '9.469': {
        'Vad har fission och fusion gemensamt?':
            'Vad har klyvning av uran-235 och fusion av väte till helium gemensamt?',
        'I båda fallen har produkterna mindre massa än det man började med. Massminskningen motsvarar den energi som frigörs.':
            'I just de här reaktionerna har produkterna tillsammans mindre massa än partiklarna hade före reaktionen. Masskillnaden motsvarar den energi som frigörs.',
    },
    '9.520': {
        'Både masstalet och laddningen (atomnumret)': 'Summan av masstalen och den totala elektriska laddningen',
        'Summan av masstalen och summan av laddningarna (atomnumren) är densamma före och efter. Massan i u minskar däremot lite när energi frigörs.':
            'Summan av masstalen är densamma före och efter reaktionen. Den totala laddningen bevaras också. Vid beta-minus-sönderfall ökar kärnans laddning med en elementarladdning, samtidigt som en elektron med motsatt laddning sänds ut.',
        'Både masstalet och laddningen.': 'Summan av masstalen och den totala elektriska laddningen.',
    },
    '9.569': {
        'I stora stjärnor bildas grundämnen genom fusion ända upp till järn. Varför kan fusion av järnkärnor inte frigöra energi?':
            'Varför krävs det energi för att slå ihop två järn-56-kärnor till en enda tyngre kärna?',
        'Järn har störst bindningsenergi per nukleon, så tyngre kärnor är mindre hårt bundna':
            'Nukleonerna är svagare bundna i den nya kärnan än i järn-56',
    },
}


def precisera(src):
    for kid, byten in PRECISERINGAR.items():
        a, b = forsta.span(src, kid)
        deltext = src[a:b]
        for före, efter in byten.items():
            n = 2 if före.startswith('Järn har störst') else 1
            if deltext.count(efter) >= n and före not in deltext:
                continue
            assert deltext.count(före) == n and efter not in deltext, (kid, före)
            deltext = deltext.replace(före, efter)
        src = src[:a] + deltext + src[b:]
    return src



def main():
    import json, sys, tempfile
    src = precisera(forsta.FIL.read_text(encoding="utf-8"))
    bank = {q["id"]: q for q in json.loads(src[src.index("["):src.rindex("]")+1])}
    alla = {}
    for kid, rader in ANDRINGAR.items():
        d = bank[kid] if kid in bank else next(
            d for d in bank[kid[:-1]]["spelDelar"] if d["etikett"] == kid[-1])
        byten = {txt: (gammal, ny) for txt, gammal, ny in rader}
        assert len(byten) == len(rader) and byten.keys() <= {a["txt"] for a in d["alternativ"]}
        assert [a["txt"] for a in d["alternativ"] if a["ratt"]] == [rader[0][0]], kid
        alla[kid] = [(a["txt"], *byten.get(a["txt"], (a["kommentar"], a["kommentar"])))
                     for a in d["alternativ"]]
    with tempfile.TemporaryDirectory() as mapp:
        fil = Path(mapp) / forsta.FIL.name
        fil.write_text(src, encoding="utf-8", newline="")
        forsta.main(alla, fil)
        if "--skriv" in sys.argv:
            forsta.FIL.write_bytes(fil.read_bytes())


if __name__ == "__main__":
    main()
