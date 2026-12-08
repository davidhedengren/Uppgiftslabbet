"""Fy1, Coulombs lag (coulomb), andra omgången. Nio uppgifter, sju på träningsnivå 1 och två på nivå 2 (2026-12-08).

Området hade 14 kort på nivå 1, lägst i Fy1. Nya sammanhang, skilda från första omgången (8.896–8.905): den ena
laddningen fördubblas, båda laddningarna halveras (flerval), kraften i en väteatom, ballongen och metallskeden
(flerval), ballongen som fastnar på väggen (flerval), två kulor med olika tecken som nuddar varandra, kraften på en
laddning mellan en positiv och en negativ laddning (flerval), kraften ur en mättabell och vad kraften inte beror på
(flerval). Konstanterna k och e står inte i texten.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_coulomb import CL, GRA, LAG, LED, RES, K, E, kula, matt, pil
from .fy1_fjadrar import tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'coulomb'
VARDESIFFROR = 2
NB = '\u00a0'


# ------------------------------------------------------------------ figurer
def fig_dubbel():
    inre = (kula(120, 55, '+') + kula(300, 55, '+') + pil((104, 55), (54, 55)) + pil((316, 55), (366, 55))
            + text(120, 90, 'Q₁', 14, fill=GRA, bold=True) + text(300, 90, 'Q₂', 14, fill=GRA, bold=True)
            + text(210, 50, f'0,24{NB}N', 14, fill=BLA, bold=True)
            + kula(120, 150, '+') + kula(300, 150, '+', 19) + pil((104, 150), (54, 150)) + pil((320, 150), (370, 150))
            + text(120, 185, 'Q₁', 14, fill=GRA, bold=True) + text(300, 189, '2Q₂', 14, fill=GRA, bold=True)
            + text(210, 145, '?', 16, fill=ROD, bold=True))
    return svg(420, 205, 'Överst två positivt laddade kulor Q1 och Q2 som stöter bort varandra med kraften 0,24 newton. '
               'Nederst samma kulor på samma avstånd, men den högra kulan har laddningen 2 Q2. Kraften är okänd.', inre)


def fig_vate():
    inre = (kula(90, 70, '+', 18) + kula(340, 70, '-', 11) + matt(90, 340, 120, '5,3·10⁻¹¹ m')
            + text(90, 40, 'proton', 13, fill=GRA, bold=True) + text(340, 40, 'elektron', 13, fill=GRA, bold=True))
    return svg(420, 145, 'En proton och en elektron på avståndet 5,3 gånger 10 upphöjt till minus 11 meter.', inre)


def fig_vagg():
    vagg = f'<rect x="240" y="20" width="60" height="200" fill="#efe6d8" stroke="{INK}" stroke-width="1.6"/>'
    par = ''
    for y in (50, 80, 110, 140, 170):
        par += text(254, y + 5, '+', 15, fill=ROD, bold=True) + text(286, y + 5, '−', 15, fill=BLA, bold=True)
    ballong = ('<ellipse cx="170" cy="110" rx="56" ry="66" fill="#f6b7b2" stroke="' + INK + '" stroke-width="1.8"/>'
               '<path d="M170 176 l-6 10 l12 0 Z" fill="#f6b7b2" stroke="' + INK + '" stroke-width="1.4"/>'
               '<path d="M170 186 C 160 205, 180 215, 168 232" fill="none" stroke="' + INK + '" stroke-width="1.2"/>')
    minus = ''.join(text(x, y, '−', 16, fill=BLA, bold=True) for x, y in ((150, 92), (186, 92), (140, 122), (196, 122), (168, 150)))
    inre = vagg + par + ballong + minus + text(270, 238, 'vägg', 13, fill=GRA, bold=True) + text(80, 40, 'ballong', 13, fill=GRA, bold=True)
    return svg(400, 250, 'En negativt laddad ballong intill en vägg. Väggen är oladdad, men positiv laddning har samlats på sidan närmast ballongen och negativ laddning på den bortre sidan.', inre)


def fig_nudda():
    inre = (text(70, 40, 'före', 14, 'start', GRA, True)
            + kula(150, 80, '+', 20) + kula(260, 80, '-', 20) + text(150, 125, f'+8,0{NB}nC', 14, fill=ROD, bold=True)
            + text(260, 125, f'−2,0{NB}nC', 14, fill=BLA, bold=True)
            + text(70, 170, 'efter', 14, 'start', GRA, True)
            + kula(150, 210, '+', 20) + kula(260, 210, '+', 20) + text(150, 255, '?', 16, fill=ROD, bold=True) + text(260, 255, '?', 16, fill=ROD, bold=True))
    return svg(400, 270, 'Två likadana metallkulor. Före: den vänstra har laddningen plus 8,0 nanocoulomb och den högra minus 2,0 nanocoulomb. '
               'Efter att de har nuddat varandra har båda samma okända laddning.', inre)


def fig_mellan():
    inre = (linje((40, 80), (400, 80), '#c9d3dc', 1.2, '5 4') + kula(80, 80, '+', 18) + kula(220, 80, '+', 11) + kula(360, 80, '-', 18)
            + text(80, 125, '+Q', 15, fill=ROD, bold=True) + text(220, 115, 'q', 15, fill=ROD, bold=True) + text(360, 125, '−Q', 15, fill=BLA, bold=True))
    return svg(440, 145, 'Tre laddningar på en rad. Till vänster plus Q, i mitten en liten positiv laddning q och till höger minus Q.', inre)


# ------------------------------------------------------------------ uppgifter
# k·e²/r² = 8,21·10⁻⁸ N. Facit lagras avrundat, så att svar räknade med e = 1,60·10⁻¹⁹ C (8,19·10⁻⁸ N) också godtas.
VATE = K * E ** 2 / 5.3e-11 ** 2
assert abs(VATE - 8.2e-8) < 0.05e-8

UPPG = [
    U('kraften när den ena laddningen fördubblas', CL,
      f'<p>Två laddade kulor stöter bort varandra med kraften 0,24{NB}N. Sedan får den ena kulan dubbelt så stor laddning. '
      'Avståndet mellan kulorna är detsamma.</p>{FIG}<p>Hur stor blir kraften mellan kulorna?</p>',
      Num(0.48, 'N', 1e-9),
      [givet('\\(F_1=0{,}24\\) N. Den ena laddningen blir \\(2Q_2\\), samma avstånd. Sökt: den nya kraften \\(F_2\\).'),
       S(LAG, P('Med samma avstånd är kraften proportionell mot produkten av laddningarna. Dubbla laddningen på den ena kulan ger dubbla kraften.'),
         M('F_2=2\\cdot0{,}24\\ \\text{N}=0{,}48\\ \\text{N}'))],
      'Kraften blir 0,48 N.', 'Hur beror kraften på laddningen hos den ena kulan?', 1,
      fig_dubbel(), formaga=('begrepp',)),
    U('båda laddningarna halveras', CL,
      '<p>Två laddade kulor påverkar varandra med en elektrisk kraft. Båda kulornas laddningar halveras, och avståndet mellan dem är detsamma.</p>'
      '<p>Hur stor blir kraften jämfört med förut?</p>',
      Alt([('Hälften så stor', False, 'Båda laddningarna halveras. Produkten av laddningarna blir då en fjärdedel.'),
           ('Lika stor', False, 'Kraften beror på laddningarna. Mindre laddningar ger mindre kraft.'),
           ('En fjärdedel så stor', True, 'Produkten av laddningarna blir \\(\\tfrac{1}{2}\\cdot\\tfrac{1}{2}=\\tfrac{1}{4}\\) av den förra.'),
           ('Dubbelt så stor', False, 'Mindre laddningar ger mindre kraft, inte större.')]),
      [S(LAG, P('Med samma avstånd är kraften proportionell mot produkten \\(Q_1Q_2\\).')),
       S('Båda laddningarna halveras', M('F_2=k\\dfrac{(Q_1/2)\\cdot(Q_2/2)}{r^2}'), M('F_2=\\dfrac{1}{4}\\cdot k\\dfrac{Q_1Q_2}{r^2}=\\dfrac{F_1}{4}'))],
      'Kraften blir en fjärdedel så stor.', 'Vad händer med produkten av laddningarna?', 2,
      formaga=('begrepp', 'procedur')),
    U('kraften mellan protonen och elektronen i en väteatom', CL,
      '<p>I en väteatom är avståndet mellan protonen och elektronen ungefär \\(5{,}3\\cdot10^{-11}\\) m.</p>{FIG}'
      '<p>Hur stor är den elektriska kraften mellan protonen och elektronen?</p>',
      Num(8.2e-8, 'N', 4e-10),
      [givet('\\(r=5{,}3\\cdot10^{-11}\\) m. Protonen har laddningen \\(e\\) och elektronen \\(-e\\), med \\(e=1{,}602\\cdot10^{-19}\\) C. '
             '\\(k=8{,}99\\cdot10^{9}\\ \\text{Nm}^2/\\text{C}^2\\). Sökt: kraften \\(F\\).'),
       S(LAG, M('F=8{,}99\\cdot10^{9}\\cdot\\dfrac{(1{,}602\\cdot10^{-19})^2}{(5{,}3\\cdot10^{-11})^2}\\ \\text{N}'),
         M('F\\approx8{,}2\\cdot10^{-8}\\ \\text{N}'))],
      'Kraften är ungefär \\(8{,}2\\cdot10^{-8}\\) N.', 'Slå upp k och elementarladdningen i formelsamlingen.', 1,
      fig_vate(), formaga=('procedur',)),
    U('ballongen och metallskeden', LED,
      '<p>Om du gnider en ballong mot håret blir ballongen laddad. Om du håller en metallsked i handen och gnider den mot håret '
      'blir skeden inte laddad.</p><p>Varför blir skeden inte laddad?</p>',
      Alt([('Metall kan inte ta emot eller lämna ifrån sig elektroner', False, 'Metaller har många elektroner som kan röra sig fritt.'),
           ('Metallen leder bort laddningen genom handen och kroppen', True, 'Skeden är en ledare. Laddningen sprids till handen och kroppen.'),
           ('Skeden är för tung för att bli laddad', False, 'Massan avgör inte om ett föremål kan bli laddat.'),
           ('Hår kan bara ge laddning till plast och gummi', False, 'Det är ledningsförmågan hos skeden som avgör, inte vilket material håret gnids mot.')]),
      [S('Ledare och isolatorer', P('Ballongen är en isolator. Laddningen stannar där den hamnar. Metall är en ledare, '
                                    'så laddningen kan röra sig genom skeden.')),
       S('Laddningen bevaras men sprids: \\(Q_\\text{före}=Q_\\text{efter}\\)',
         P('När du håller i skeden leds laddningen vidare till handen och kroppen. Den sprids över en så stor yta att skeden i stort sett blir oladdad.'))],
      'Skeden blir inte laddad, eftersom metallen leder bort laddningen genom handen och kroppen.', 'Vad är skillnaden mellan en ledare och en isolator?', 1,
      formaga=('begrepp', 'resonemang')),
    U('ballongen som fastnar på väggen', LED,
      '<p>En negativt laddad ballong hålls intill en vägg och fastnar där. Väggen är oladdad.</p>{FIG}<p>Varför fastnar ballongen?</p>',
      Alt([('Väggen var positivt laddad redan från början', False, 'Väggen är oladdad. Den har lika mycket positiv och negativ laddning.'),
           ('Ballongen blir magnetisk när den laddas', False, 'Det är en elektrisk kraft, inte en magnetisk.'),
           ('Laddningarna i väggens yta förskjuts, så att positiv laddning hamnar närmast ballongen', True,
            'Det kallas influens. Den positiva laddningen ligger närmare ballongen än den negativa och attraheras mer.'),
           ('Luften trycker ballongen mot väggen', False, 'Luften trycker lika mycket från alla håll. Det förklarar inte varför ballongen fastnar.')]),
      [S('Influens', P('Ballongens negativa laddning stöter bort elektroner i väggens yta en liten bit. Närmast ballongen blir det då ett överskott av positiv laddning.')),
       S(LAG, P('Kraften är större ju mindre avståndet är. Den positiva laddningen ligger närmast och dras till ballongen mer än den negativa stöts bort. '
                 'Totalt dras ballongen mot väggen.'))],
      'Laddningarna i väggens yta förskjuts så att positiv laddning hamnar närmast ballongen. Därför dras ballongen mot väggen.',
      'Vad händer med elektronerna i väggen när den negativa ballongen kommer nära?', 1,
      fig_vagg(), formaga=('begrepp', 'resonemang')),
    U('två kulor med olika laddning som nuddar varandra', LED,
      f'<p>Två likadana metallkulor har laddningarna +8,0{NB}nC och −2,0{NB}nC. Kulorna får nudda varandra och flyttas sedan isär.</p>{{FIG}}'
      '<p>Hur stor laddning har varje kula efteråt?</p>',
      Num(3.0, 'nC', 1e-9),
      [givet('\\(Q_1=+8{,}0\\) nC, \\(Q_2=-2{,}0\\) nC, likadana kulor. Sökt: laddningen \\(Q\\) på varje kula efteråt.'),
       S('Laddningen bevaras: \\(Q_1+Q_2=2Q\\)', M('Q_1+Q_2=8{,}0\\ \\text{nC}+(-2{,}0\\ \\text{nC})=6{,}0\\ \\text{nC}'),
         P('Kulorna är likadana, så de delar lika på den totala laddningen.'), M('Q=\\dfrac{6{,}0\\ \\text{nC}}{2}=+3{,}0\\ \\text{nC}'))],
      'Varje kula har laddningen +3,0 nC.', 'Hur stor är den totala laddningen? Hur delas den mellan två likadana kulor?', 1,
      fig_nudda(), formaga=('procedur', 'begrepp')),
    U('kraften på en laddning mellan plus och minus', RES,
      '<p>En liten positiv laddning q ligger mitt emellan laddningarna +Q och −Q.</p>{FIG}<p>Åt vilket håll är den totala elektriska kraften på q?</p>',
      Alt([('Åt vänster', False, '+Q stöter bort q åt höger, och −Q drar q åt höger. Ingen av krafterna pekar åt vänster.'),
           ('Kraften är noll', False, 'Krafterna tar inte ut varandra. Båda pekar åt samma håll.'),
           ('Rakt uppåt', False, 'Alla laddningar ligger på samma linje, så krafterna är riktade längs linjen.'),
           ('Åt höger', True, '+Q stöter bort q och −Q drar till sig q. Båda krafterna pekar åt höger.')]),
      [S('Lika laddningar stöter bort varandra, olika drar till sig', P('+Q stöter bort den positiva laddningen q, alltså åt höger. '
                                                                       '−Q drar till sig q, också åt höger.')),
       S('Den totala kraften: \\(F_\\text{tot}=F_1+F_2\\)', P('Båda krafterna pekar åt höger, så de läggs ihop. Den totala kraften är åt höger.'))],
      'Den totala kraften på q är åt höger.', 'Rita kraften från varje laddning för sig. Åt vilket håll pekar de?', 1,
      fig_mellan(), formaga=('begrepp',)),
    U('kraften ur en mättabell', CL,
      '<p>Ida mäter kraften mellan två laddade kulor vid olika avstånd. Laddningarna är desamma hela tiden.</p>'
      + tabell(['Avstånd (cm)', 'Kraft (N)'], [['10', '4,8'], ['20', '1,2'], ['40', '?']])
      + '<p>Hur stor är kraften när avståndet är 40 cm?</p>',
      Num(0.30, 'N', 1e-9),
      [givet('\\(F=4{,}8\\) N vid 10 cm och \\(F=1{,}2\\) N vid 20 cm. Sökt: kraften vid 40 cm.'),
       S(LAG, P('Kraften är omvänt proportionell mot kvadraten på avståndet. Dubbla avståndet ger en fjärdedel av kraften. '
                 'Det stämmer med tabellen: \\(4{,}8/4=1{,}2\\).')),
       S('Från 20 cm till 40 cm', M('F=\\dfrac{1{,}2\\ \\text{N}}{4}=0{,}30\\ \\text{N}'))],
      'Kraften är 0,30 N vid 40 cm.', 'Hur ändras kraften när avståndet fördubblas från 10 cm till 20 cm?', 2,
      formaga=('procedur', 'begrepp')),
    U('vad Coulombkraften inte beror på', CL,
      '<p>Två små laddade kulor påverkar varandra med en elektrisk kraft.</p><p>Vilket av följande påverkar inte hur stor den elektriska kraften är?</p>',
      Alt([('Kulornas laddningar', False, 'Kraften är proportionell mot produkten av laddningarna.'),
           ('Avståndet mellan kulorna', False, 'Kraften minskar när avståndet ökar.'),
           ('Kulornas massor', True, 'Massan finns inte med i Coulombs lag. Den elektriska kraften beror bara på laddningarna och avståndet.'),
           ('Både laddningarna och avståndet', False, 'Båda finns med i Coulombs lag och påverkar kraften.')]),
      [S(LAG, P('I formeln finns laddningarna \\(Q_1\\) och \\(Q_2\\) och avståndet \\(r\\), men inte massorna.')),
       S('Slutsats', P('Den elektriska kraften beror inte på kulornas massor. Massan avgör däremot hur stor accelerationen blir.'))],
      'Kulornas massor påverkar inte den elektriska kraften.', 'Vilka storheter finns med i Coulombs lag?', 1,
      formaga=('begrepp',)),
]
