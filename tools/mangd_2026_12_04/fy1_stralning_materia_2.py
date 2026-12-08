"""Fy1, Strålningens växelverkan med materia (stralning_materia), andra omgången. Tio uppgifter, sju på nivå 1 och tre
på nivå 2 (2026-12-08).

Området hade 38 kort på nivå 1–2, och nästan hälften räknade med halveringstjocklek. Läraren vill inte ha nivå 3 här.
Den här omgången räknar inte med halveringstjocklek. Här finns alfapartiklarnas räckvidd i luft ur en graf,
bagagekontrollen på flygplatsen, skydd med avstånd, antalet jonpar längs en alfapartikels väg, bassängen med använt
kärnbränsle, geigerröret, varför strålningen avtar med avståndet, avståndet till en gammakälla, bakgrundsstrålning i en
mätning och jonisationen per centimeter för alfa och beta.
"""
from .figurer import BLA, INK, graf, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'stralning_materia'
VARDESIFFROR = 2
SKARM = 'Skärmning och halveringstjocklek'
JON = 'Joniserande strålning och genomträngning'
GRA = '#4a5b6a'

ALFA = [(1.0, 1200), (1.5, 1050), (2.0, 930), (2.5, 840), (3.0, 760), (3.5, 690), (4.0, 520), (4.5, 30), (5.0, 22),
        (5.5, 20), (6.0, 21), (6.5, 19), (7.0, 20)]


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


# ------------------------------------------------------------------ figurer
def fig_alfa():
    def extra(X, Y):
        d = ' '.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in ALFA)
        ut = f'<polyline points="{d}" fill="none" stroke="{BLA}" stroke-width="2.4" stroke-linejoin="round"/>'
        ut += ''.join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="{BLA}"/>' for x, y in ALFA)
        return (ut + text(X(7.6), Y(0) + 38, 'avstånd (cm)', 14, 'end')
                + text(X(0) + 8, Y(1400) - 10, 'pulser per minut', 14, 'start'))
    return morkt(graf(420, 300, 0, 7.6, 0, 1400, [],
                      [(v, str(v)) for v in range(1, 8)] + [(v + 0.5, '') for v in range(0, 7)],
                      [(v, str(v)) for v in (200, 400, 600, 800, 1000, 1200, 1400)], xnamn='', ynamn='',
                      marg=(56, 30, 40, 50), extra=extra,
                      etikett='Antal pulser per minut mot avståndet mellan en alfakälla och en detektor. Från 1 cm till '
                              '4 cm minskar pulserna från 1 200 till 520 per minut. Vid 4,5 cm och längre bort är det '
                              'ungefär 20 pulser per minut.'))


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    r_10 = 0.50 * (90 / 10) ** 0.5
    return [
    U('alfapartiklarnas räckvidd i luft', JON,
      '<p>Ida flyttar en detektor allt längre bort från en alfakälla och mäter antalet pulser per minut. '
      'Bakgrundsstrålningen är ungefär 20 pulser per minut.</p>{FIG}'
      '<p>Ungefär hur långt kommer alfapartiklarna i luft?</p>',
      Num(4.3, 'cm', 0.3),
      [S('Vad visar grafen?', P('Så länge alfapartiklarna når detektorn är det många pulser. När detektorn är för långt '
         'bort registreras bara bakgrundsstrålningen, ungefär 20 pulser per minut.')),
       S('Läs av var pulserna faller till bakgrunden', P('Vid 4,0 cm är det fortfarande 520 pulser per minut, men vid 4,5 cm '
         'är det bara 30. Alfapartiklarna stoppas alltså av luften efter ungefär 4–4,5 cm.'))],
      'Alfapartiklarna kommer ungefär 4,3 cm, alltså mellan 4,0 och 4,5 cm.',
      'Var blir antalet pulser lika lågt som bakgrundsstrålningen?', 1,
      fig_alfa(), formaga=('procedur', 'begrepp')),
    U('röntgen i bagagekontrollen', JON,
      '<p>På flygplatsen röntgas handbagaget. På skärmen syns metallföremål, som en nyckelknippa, mycket tydligare än '
      'kläder och böcker.</p><p>Varför?</p>',
      Alt([('Metall absorberar mycket mer röntgenstrålning än tyg och papper', True,
            'Där strålningen stoppas blir det en tydlig skugga av föremålet.'),
           ('Metall sänder själv ut röntgenstrålning när den belyses', False,
            'Bilden visar hur mycket av strålningen som går igenom bagaget. Metallen lyser inte själv.'),
           ('Röntgenstrålning går rakt igenom metall men inte genom tyg', False, 'Det är tvärtom. Tyg och papper släpper igenom mest.'),
           ('Metall leder ström och laddar upp detektorn', False, 'Det är strålningen som når detektorn som bildar bilden.')]),
      [S('Hur bilden bildas', P('Röntgenstrålningen går genom väskan och träffar en detektor på andra sidan. Där lite '
         'strålning kommer fram syns en skugga av föremålet.')),
       S('Täta material med tunga atomer stoppar mest', P('Metall har hög densitet och tunga atomer och absorberar därför '
         'mycket mer strålning än tyg och papper.'))],
      'Metall absorberar mycket mer röntgenstrålning än tyg och papper, så metallen syns tydligt på bilden.',
      'Vilka material stoppar strålning bäst?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('lång tång när strålkällan flyttas', SKARM,
      '<p>När en tekniker flyttar en stark strålkälla håller hon den med en lång tång i stället för med handen. Hon gör '
      'också arbetet så snabbt som möjligt.</p><p>Hur skyddar den långa tången teknikern?</p>',
      Alt([('Avståndet till källan blir större, så mindre strålning når händerna', True,
            'Strålningen sprids ut åt alla håll och blir svagare längre bort.'),
           ('Tången skärmar strålningen som ett blyskikt', False, 'En tunn tång stoppar nästan ingen gammastrålning.'),
           ('Tången leder bort strålningen till golvet', False, 'Strålning leds inte bort som ström.'),
           ('Tången gör att källan sänder ut mindre strålning', False,
            'Källan sänder ut lika mycket strålning hur man än håller i den.')]),
      [S('Tre sätt att skydda sig', P('Man skyddar sig mot strålning med kort tid, stort avstånd och skärmning.')),
       S('Tången ger avstånd', P('Med tången kommer händerna längre från källan. Strålningen sprids ut över en större yta, '
         'så mindre strålning träffar händerna. Att arbeta snabbt ger kortare tid.'))],
      'Tången ger större avstånd till källan, och då träffas händerna av mindre strålning.',
      'Vilket av skyddssätten tid, avstånd och skärmning ger tången?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('jonpar längs en alfapartikels väg', JON,
      '<p>En alfapartikel med rörelseenergin 5,0 MeV bromsas i luft. Varje gång den joniserar en molekyl i luften förlorar '
      'den ungefär 34 eV.</p><p>Hur många molekyler joniserar alfapartikeln innan den stannar?</p>',
      Num(5.0e6 / 34, None, 1.5e3),
      [givet('\\(E=5{,}0\\ \\text{MeV}=5{,}0\\cdot10^{6}\\) eV, 34 eV per jonisation. Sökt: antal jonisationer.'),
       S('Dela hela energin med energin per jonisation', M('N=\\dfrac{5{,}0\\cdot10^{6}\\ \\text{eV}}{34\\ \\text{eV}}'),
         M('N\\approx1{,}5\\cdot10^{5}')),
       S('Därför stannar den så snabbt', P('Alfapartikeln joniserar ungefär 150 000 molekyler på bara några centimeter. '
         'Den lämnar ifrån sig energin på en kort sträcka.'))],
      'Alfapartikeln joniserar ungefär \\(1{,}5\\cdot10^{5}\\) molekyler.', 'Gör om MeV till eV först.', 1,
      None, formaga=('procedur',)),
    U('bassängen med använt kärnbränsle', SKARM,
      '<p>Använt kärnbränsle förvaras i flera år i en bassäng med vatten. Bränslet ligger på botten, under ungefär 8 m '
      'vatten. Personalen kan gå på kanten av bassängen.</p><p>Vad gör vattnet ovanför bränslet?</p>',
      Alt([('Det skärmar strålningen och kyler bränslet', True,
            'Åtta meter vatten är många halveringstjocklekar för gammastrålningen.'),
           ('Det gör bränslet mindre radioaktivt', False, 'Vattnet ändrar inte hur många kärnor som sönderfaller.'),
           ('Det tar upp de radioaktiva ämnena så att bränslet blir rent', False,
            'De radioaktiva ämnena sitter kvar i bränslestavarna.'),
           ('Det stoppar bara alfastrålningen', False,
            'Alfastrålning stoppas redan av bränslestavarnas hölje. Vattnet behövs för gammastrålningen.')]),
      [S('Bränslet är starkt radioaktivt', P('Det använda bränslet innehåller klyvningsprodukter som sänder ut gammastrålning '
         'och utvecklar mycket värme.')),
       S('Vattnet skärmar och kyler', P('Gammastrålningen halveras ungefär för varje decimeter vatten. Åtta meter vatten '
         'är omkring 80 halveringar, så nästan ingen strålning når ytan. Vattnet för också bort värmen.'))],
      'Vattnet skärmar strålningen och kyler bränslet.', 'Vad händer med gammastrålning som går genom ett tjockt lager?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('geigerröret', JON,
      '<p>Ett geigerrör är fyllt med en gas. Varje gång strålning kommer in i röret registreras en puls.</p>'
      '<p>Vad gör strålningen med gasen så att en puls uppstår?</p>',
      Alt([('Den joniserar gasen, så att en kort ström kan gå genom röret', True,
            'Jonerna och de lösa elektronerna gör gasen ledande en kort stund.'),
           ('Den värmer gasen så att trycket ökar', False, 'En enda partikel ger nästan ingen uppvärmning.'),
           ('Den får gasen att lysa, och ljuset räknas', False, 'Det är en annan typ av detektor. Ett geigerrör räknar strömpulser.'),
           ('Den gör gasen radioaktiv', False, 'Strålningen joniserar gasen men gör den inte radioaktiv.')]),
      [S('Joniserande strålning', P('Strålningen slår loss elektroner från gasens atomer. Då bildas positiva joner och fria '
         'elektroner.')),
       S('Strömpulsen', P('Mellan röret och en tråd i mitten finns en spänning. De laddade partiklarna gör att en kort ström '
         'går, och den strömmen registreras som en puls.'))],
      'Strålningen joniserar gasen, och då går en kort ström som registreras som en puls.',
      'Vad betyder det att strålningen är joniserande?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('varför strålningen avtar med avståndet', SKARM,
      '<p>En liten gammakälla sänder ut strålning åt alla håll. En detektor registrerar mycket mindre strålning på 2 m '
      'avstånd än på 1 m, fast luften nästan inte stoppar gammastrålning.</p><p>Varför?</p>',
      Alt([('Strålningen sprids ut över en större yta längre bort', True,
            'Samma strålning fördelas på en sfär med större area, så mindre träffar detektorn.'),
           ('Gammastrålningen tappar energi och stannar efter någon meter', False,
            'Gammastrålning har lång räckvidd i luft. Den stannar inte efter några meter.'),
           ('Källan sänder ut mindre strålning åt det hållet', False, 'Källan sänder ut lika mycket åt alla håll.'),
           ('Luften blir radioaktiv och tar upp strålningen', False, 'Luften blir inte radioaktiv av gammastrålningen.')]),
      [S('Strålningen går ut åt alla håll', P('Den strålning som lämnar källan varje sekund fördelas på en sfär runt källan.')),
       S('Större avstånd, större sfär', P('Sfärens area är \\(4\\pi r^2\\). Med dubbelt så stort avstånd blir arean fyra gånger '
         'så stor, och detektorn träffas av en fjärdedel så mycket strålning.'))],
      'Strålningen sprids ut över en större yta, så mindre av den träffar detektorn längre bort.',
      'Tänk på hur stor yta strålningen fördelas på.', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('avståndet till en gammakälla', SKARM,
      '<p>På 0,50 m från en liten gammakälla är dosraten 90 µSv per timme. Dosraten är omvänt proportionell mot kvadraten '
      'på avståndet.</p><p>Hur långt från källan ska man stå för att dosraten ska vara 10 µSv per timme?</p>',
      Num(r_10, 'm', 0.015),
      [givet('\\(r_1=0{,}50\\) m, dosraten 90 µSv/h där. Sökt: avståndet \\(r_2\\) där dosraten är 10 µSv/h.'),
       S('Avståndslagen: dosraten \\(\\sim\\dfrac{1}{r^2}\\)', P('Dosraten ska bli 9 gånger mindre.'),
         M('\\dfrac{90}{10}=9=\\left(\\dfrac{r_2}{r_1}\\right)^2')),
       S('Lös ut avståndet', M('\\dfrac{r_2}{r_1}=\\sqrt9=3'), M('r_2=3\\cdot0{,}50\\ \\text{m}=1{,}5\\ \\text{m}'))],
      'Man ska stå 1,5 m från källan.', 'Hur många gånger mindre ska dosraten bli?', 2,
      None, formaga=('procedur',)),
    U('bakgrundsstrålning i en mätning', SKARM,
      '<p>Bakgrundsstrålningen i ett klassrum är 30 pulser per minut. När en blyskiva sätts mellan en gammakälla och '
      'detektorn registreras 230 pulser per minut. Blyskivan är precis en halveringstjocklek tjock.</p>'
      '<p>Hur många pulser per minut registreras utan blyskivan?</p>',
      Num(2 * (230 - 30) + 30, None, 4.3),
      [givet('Bakgrund 30 pulser/min, med skivan 230 pulser/min, en halveringstjocklek. Sökt: pulser utan skivan.'),
       S('Dra bort bakgrunden', P('Bakgrunden kommer inte från källan, så den påverkas inte av skivan.'),
         M('230-30=200\\ \\text{pulser/min från källan}')),
       S('Utan skivan kommer dubbelt så mycket från källan', M('2\\cdot200=400\\ \\text{pulser/min}'),
         M('400+30=430\\ \\text{pulser/min}'))],
      'Utan blyskivan registreras ungefär 430 pulser per minut.', 'Vilka av pulserna kommer inte från källan?', 2,
      None, formaga=('procedur', 'resonemang')),
    U('jonisation per centimeter för alfa och beta', JON,
      '<p>En alfapartikel med energin 5,0 MeV stannar efter ungefär 4 cm i luft. En betapartikel med energin 1,0 MeV '
      'stannar efter ungefär 4 m i luft.</p><p>Hur många gånger mer energi lämnar alfapartikeln per centimeter än '
      'betapartikeln?</p>',
      Num((5.0 / 4) / (1.0 / 400), None, 5.0),
      [givet('Alfa: 5,0 MeV på 4 cm. Beta: 1,0 MeV på 4 m = 400 cm. Sökt: kvoten mellan energin per centimeter.'),
       S('Energi per centimeter', M('\\text{alfa: }\\dfrac{5{,}0\\ \\text{MeV}}{4\\ \\text{cm}}=1{,}25\\ \\text{MeV/cm}'),
         M('\\text{beta: }\\dfrac{1{,}0\\ \\text{MeV}}{400\\ \\text{cm}}=0{,}0025\\ \\text{MeV/cm}')),
       S('Jämför', M('\\dfrac{1{,}25}{0{,}0025}=500'),
         P('Alfapartikeln joniserar därför mycket tätare och gör stor skada i en liten volym.'))],
      'Alfapartikeln lämnar ungefär 500 gånger mer energi per centimeter.', 'Gör om 4 m till centimeter.', 2,
      None, formaga=('procedur',)),
    ]


UPPG = uppgifter()
