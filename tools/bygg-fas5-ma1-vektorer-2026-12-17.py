r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `vektorer` (Vektorer i koordinatform, 50 uppgifter).

Brister:
- Facit var oftast en rad (”Slutpunkt = startpunkt + vektor”) med ett uttryck. Flera hade ”Steg 1:”, ”Metod:” eller
  ”Nyckelidé:”, och delkorten i 4.196 hade en mallmening i stället för lösning. Nu har alla facit steglistor där
  rubriken säger vad som händer, till exempel ”Slutpunkt minus startpunkt: \(\overrightarrow{AB}=(x_B-x_A,\ y_B-y_A)\)”.
- Mallserier:
  - 4.471–4.476 hade exakt samma text (”Bestäm vektorn AB då A = … och B = …”) och samma ledtråd. Nu handlar de om en hund,
    en kajak, en spårvagn, en passning, en lina och ett flygplan på en radarskärm.
  - 4.477–4.479 hade samma ledtråd. 4.477 är nu en spelpjäs, och varje uppgift har en egen ledtråd.
  - 4.98, 4.771 och 4.92 var alla en robot eller ”steg i ett rutnät”. 4.98 är nu ett datorspel och 4.771 en myra.
  - 4.413 hade samma text som 4.412 och handlar nu om ett pappersflygplan. 4.772 är en karta över en nöjespark.
- Dubbletter: 4.06 gav samma vektor (5, 3) som 4.190 och har nu B = (6, −2). 4.104 var nästan samma uppgift som 4.820
  (startpunkt (−2, 5)) och handlar nu om en skidåkare med nya tal.
- Fel: i 4.91 c kallades vinkeln \(\vec w\), som om den vore en vektor. Den heter nu \(\alpha\). 4.93 skrev \(\vec{BC}\) i
  stället för \(\overrightarrow{BC}\). I 4.773 var alternativen ensamma bokstäver (”b”) och är nu \(\vec b\).
- 4.823 hade svaret avrundat med toleransen 0,05 och avrundningsinstruktionen ”en decimal”. Nu är svaret exakt
  (\(\sqrt{97}\)), toleransen 1e-9 och instruktionen borttagen, så att alla korrekt avrundade svar godtas.
- Låsta svar: 4.103, 4.770–4.779 och 4.820–4.823 har svar som äldre tester låser. De ändras inte.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-vektorer-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'vektorer'

AB = r'Slutpunkt minus startpunkt: \(\overrightarrow{AB}=(x_B-x_A,\ y_B-y_A)\)'
PQ = r'Slutpunkt minus startpunkt: \(\overrightarrow{PQ}=(x_Q-x_P,\ y_Q-y_P)\)'
SLUT = 'Slutpunkt = startpunkt + vektor'


def v(x, y):
    """Svarsrad för en vektor eller punkt."""
    return rf'\(({x},\ {y})\)'.replace('-', '−')


def u_4_06(g):
    har(g, 'Skriv vektorn från \\(A=(2,1)\\) till \\(B=(7,4)\\) i koordinatform.')
    # Nya tal: (5, 3) var samma svar som 4.190.
    steg = [li(AB, mt(r'\overrightarrow{AB}=(6-2,\ -2-1)=(4,\ -3)')),
            li('Kontrollera med en skiss', p('Från A går man 4 steg åt höger och 3 steg nedåt för att komma till B.'))]
    return enkel(steg, v(4, -3), 'Hur många steg i x-led och i y-led är det från A till B?',
                 t=r'Skriv vektorn från \(A=(2,1)\) till \(B=(6,-2)\) i koordinatform.', rättSvar=[4, -3])


def u_4_22(g):
    har(g, 'är vinkelräta och har längderna 5 respektive 12')
    steg = [li('Vinkelräta vektorer bildar en rätvinklig triangel',
               p(r'Lägg \(\vec v\) efter \(\vec u\). Summan \(\vec u+\vec v\) går från början av \(\vec u\) till spetsen av '
                 r'\(\vec v\). Den är hypotenusa i en triangel med kateterna 5 och 12.')),
            li(r'Pythagoras sats: \(|\vec u+\vec v|=\sqrt{|\vec u|^2+|\vec v|^2}\)',
               mt(r'|\vec u+\vec v|=\sqrt{5^2+12^2}=\sqrt{169}=13')),
            li(r'\(\vec u-\vec v=\vec u+(-\vec v)\), och \(-\vec v\) är också vinkelrät mot \(\vec u\)',
               p(r'\(-\vec v\) pekar åt motsatt håll men har samma längd 12. Triangeln får samma kateter.'),
               mt(r'|\vec u-\vec v|=\sqrt{5^2+12^2}=13'))]
    return enkel(steg, r'\(|\vec u+\vec v|=13\) och \(|\vec u-\vec v|=13\)')


def u_4_23(g):
    har(g, 'ska ha samma riktning som \\((4,3)\\)')
    steg = [li('Samma riktning: den ena vektorn är ett positivt tal gånger den andra',
               mt(r'(x,\ 6)=k\cdot(4,\ 3)=(4k,\ 3k)')),
            li('y-komponenterna ger talet k', mt(r'3k=6\quad\Rightarrow\quad k=2')),
            li('x-komponenten blir lika många gånger större', mt(r'x=4k=4\cdot2=8'))]
    return enkel(steg, r'\(x=8\)', 'Hur många gånger större är 6 än 3? Samma tal gäller för x-komponenten.')


def u_4_91(g):
    har(g, 'Bestäm vinkeln mellan \\(\\vec u\\) och \\(\\vec v\\).')
    a = [li('Båda vektorerna börjar i origo, så spetsarnas koordinater är vektorerna',
            p(r'\(\vec u\) slutar i (4, 0) och \(\vec v\) i (3, 3).'))]
    b = [li(r'Längden med Pythagoras sats: \(|\vec v|=\sqrt{x^2+y^2}\)',
            al(r'|\vec v|=\sqrt{3^2+3^2}=\sqrt{18}', r'=\sqrt{9\cdot2}=3\sqrt2'))]
    c = [li(r'\(\vec u\) pekar längs positiva x-axeln',
            p(r'Vinkeln mellan vektorerna är vinkeln \(\alpha\) mellan \(\vec v\) och x-axeln.')),
         li(r'Kateterna 3 och 3: \(\tan\alpha=\frac{3}{3}=1\)', mt(r'\alpha=\tan^{-1}1=45^\circ'))]
    return flerdel([('', a, r'\(\vec u=(4,\ 0)\) och \(\vec v=(3,\ 3)\)',
                     'När en vektor börjar i origo har spetsen samma koordinater som vektorn.', ''),
                    ('', b, r'\(|\vec v|=3\sqrt2\)',
                     'Komponenterna 3 och 3 är kateter i en rätvinklig triangel. Förenkla roten.', ''),
                    ('', c, '45°', r'\(\vec u\) ligger längs x-axeln. Vilken vinkel bildar \(\vec v\) med x-axeln?', '')],
                   ledtrad='Läs av spetsarnas koordinater. Längden ges av Pythagoras sats och vinkeln av tangens.')


def u_4_92(g):
    har(g, 'En robot går 7 m österut och 2 m söderut.')
    steg = [li('Välj tecken efter riktningen',
               p('Öster är positiv x-riktning, så 7 m österut ger x-komponenten 7. Norr är positiv y-riktning, så 2 m '
                 'söderut ger y-komponenten −2.'))]
    return enkel(steg, v(7, -2), 'Vilken av riktningarna är negativ: öster eller söder?')


def u_4_93(g):
    har(g, 'Punkten \\(C\\) ligger så att \\(\\vec{BC}=-2\\vec u\\).')
    a = [li(SLUT, mt(r'B=(3+5,\ -2+4)=(8,\ 2)'))]
    b = [li(r'Multiplicera vektorn med \(-2\)', al(r'-2\vec u=(-2\cdot5,\ -2\cdot4)', r'=(-10,\ -8)')),
         li('Gå från B med den nya vektorn', mt(r'C=(8-10,\ 2-8)=(-2,\ -6)'))]
    c = [li('Bestäm två vektorer som börjar i A',
            al(r'\overrightarrow{AB}=(8-3,\ 2-(-2))=(5,\ 4)', r'\overrightarrow{AC}=(-2-3,\ -6-(-2))', r'=(-5,\ -4)')),
         li(r'\(\overrightarrow{AC}=-1\cdot\overrightarrow{AB}\), alltså är vektorerna parallella',
            p('Båda vektorerna utgår från A och är parallella, så de ligger längs samma linje genom A.'))]
    return flerdel([('', a, v(8, 2), 'Lägg till vektorns komponenter till A:s koordinater.', ''),
                    ('', b, v(-2, -6), r'Beräkna först \(-2\vec u\). Åt vilket håll pekar den jämfört med \(\vec u\)?', ''),
                    ('', c, 'A, B och C ligger på samma räta linje.',
                     r'Bestäm \(\overrightarrow{AB}\) och \(\overrightarrow{AC}\). Är den ena ett tal gånger den andra?', '')],
                   g=g, byt=[(r'\vec{BC}', r'\overrightarrow{BC}')])


def u_4_94(g):
    har(g, 'Skriv en vektor med samma längd men motsatt riktning.')
    steg = [li(r'Motsatt riktning: multiplicera med \(-1\)', mt(r'-1\cdot(4,\ -6)=(-4,\ 6)')),
            li('Längden ändras inte', p('Båda komponenterna byter tecken men behåller sitt belopp.'))]
    return enkel(steg, v(-4, 6), 'Tänk dig en förflyttning. Hur ser förflyttningen ut om du går samma väg tillbaka?')


def u_4_95(g):
    har(g, 'Vilken vektor beskriver vägen från den sista punkten rakt tillbaka till start?')
    steg = [li('Lägg ihop de tre förflyttningarna',
               al(r'(5,\ 2)+(-1,\ 4)+(-6,\ -3)', r'=(5-1-6,\ 2+4-3)', r'=(-2,\ 3)')),
            li('Vägen tillbaka är den motsatta vektorn', mt(r'-(-2,\ 3)=(2,\ -3)'))]
    return enkel(steg, v(2, -3), 'Var står orienteraren efter de tre förflyttningarna, räknat från start?')


def u_4_96(g):
    har(g, 'Från origo till \\(B=(-4,7)\\)')
    a = [li(AB, mt(r'(6-1,\ 5-3)=(5,\ 2)'))]
    b = [li('Dra startpunkten från slutpunkten, en komponent i taget', al(r'(3-(-2),\ -1-4)', r'=(5,\ -5)'))]
    c = [li('Från origo är startpunkten (0, 0)', mt(r'(-4-0,\ 7-0)=(-4,\ 7)'),
            p('Vektorn har samma koordinater som punkten B.'))]
    return flerdel([('', a, v(5, 2), 'Hur långt är det från A till B i x-led och i y-led?', ''),
                    ('', b, v(5, -5), r'Var noga med tecknen när du räknar \(3-(-2)\) och \(-1-4\).', ''),
                    ('', c, v(-4, 7), 'Vilka koordinater har origo?', '')])


def u_4_97(g):
    har(g, 'Använd vektorer för att bestämma koordinaterna för mittpunkten')
    steg = [li(r'Vektorn från A till B: \(\overrightarrow{AB}=(b_1-a_1,\ b_2-a_2)\)',
               p('Mittpunkten M ligger halvvägs längs den här vektorn, räknat från A.')),
            li(r'Gå från A halva vektorn: \(M=A+\frac12\overrightarrow{AB}\)',
               al(r'M=\left(a_1+\frac{b_1-a_1}{2},\right.', r'\left.\quad a_2+\frac{b_2-a_2}{2}\right)')),
            li('Skriv varje koordinat på ett gemensamt bråkstreck',
               al(r'a_1+\frac{b_1-a_1}{2}=\frac{2a_1+b_1-a_1}{2}', r'=\frac{a_1+b_1}{2}'),
               p('På samma sätt blir y-koordinaten \\(\\dfrac{a_2+b_2}{2}\\).')),
            li('Kontroll med tal', p('A = (1, 2) och B = (5, 8) ger M = (3, 5), som ligger mitt emellan.'))]
    nara((1 + 5) / 2, 3)
    nara((2 + 8) / 2, 5)
    return enkel(steg, r'\(M=\left(\dfrac{a_1+b_1}{2},\ \dfrac{a_2+b_2}{2}\right)\)')


def u_4_98(g):
    har(g, 'Du går 5 steg åt höger och 2 steg nedåt i ett rutnät.')
    steg = [li('Höger är positiv x-riktning och nedåt negativ y-riktning',
               p('5 rutor åt höger ger x-komponenten 5 och 2 rutor nedåt ger y-komponenten −2.'))]
    return enkel(steg, v(5, -2), 'Vilken komponent blir negativ när figuren rör sig nedåt?',
                 t='I ett datorspel flyttar du en figur 5 rutor åt höger och 2 rutor nedåt. '
                   'Skriv förflyttningen som en vektor.')


def u_4_99(g):
    har(g, 'Figuren visar tre vektorer.')
    a = [li(r'Räkna rutor från början till spetsen på \(\vec a\)', p('Vektorn går 3 rutor åt höger och 1 ruta uppåt.'))]
    b = [li(r'Räkna rutor från början till spetsen på \(\vec c\)',
            p('Vektorn går 2 rutor åt vänster och 2 rutor nedåt. Vänster och nedåt ger negativa komponenter.'))]
    return flerdel([('', a, v(3, 1), r'Börja där \(\vec a\) börjar. Hur många rutor går den åt höger och uppåt?', ''),
                    ('', b, v(-2, -2), r'Åt vilka håll går \(\vec c\)? Vilka komponenter blir negativa?', '')])


def u_4_100(g):
    har(g, 'Figuren visar vektorn \\(\\vec v\\). Skriv den i koordinatform.')
    steg = [li('Räkna rutor från vektorns början till spetsen',
               p('Vektorn går 4 rutor åt höger och 3 rutor uppåt. Båda riktningarna är positiva.'))]
    return enkel(steg, r'\(\vec v=(4,\ 3)\)')


def u_4_101(g):
    har(g, 'Skriv de tre vektorerna i koordinatform.')
    steg = [li(r'\(\vec u\) går 3 rutor åt höger och 2 rutor uppåt', mt(r'\vec u=(3,\ 2)')),
            li(r'\(\vec v\) går 3 rutor åt vänster och 4 rutor uppåt', mt(r'\vec v=(-3,\ 4)')),
            li(r'\(\vec w\) är vågrät: 4 rutor åt höger och ingen uppåt', mt(r'\vec w=(4,\ 0)'))]
    return enkel(steg, r'\(\vec u=(3,\ 2)\), \(\vec v=(-3,\ 4)\) och \(\vec w=(4,\ 0)\)')


def u_4_102(g):
    har(g, 'Bestäm \\(\\overrightarrow{AB}\\) när \\(A=(-1,3)\\) och \\(B=(4,-1)\\).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(4-(-1),\ -1-3)', r'=(5,\ -4)')),
            li('Kontrollera i figuren', p('Från A går man 5 rutor åt höger och 4 rutor nedåt till B.'))]
    return enkel(steg, v(5, -4), 'Vilken punkt är startpunkt? Dra dess koordinater från den andra punktens.')


def u_4_103(g):
    har(g, 'En drönares första förflyttning är')
    k = math.sqrt(84) - 4
    nara((4 + k) ** 2 + 16, 100, 1e-9)
    # ma1-felrapporter-2026-11-23-1646 låser svaret och raden med 2\sqrt{21}-4.
    steg = [li('Lägg ihop förflyttningarna', al(r'\vec u+\vec v=(4+k,\ 1+3)', r'=(4+k,\ 4)')),
            li(r'Längden ska vara 10: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'(4+k)^2+4^2=10^2', r'(4+k)^2=84', r'4+k=\pm\sqrt{84}')),
            li('Drönaren hamnar längre åt höger, så x-komponenten är positiv', mt(r'4+k=\sqrt{84}')),
            li('Lös ut k', mt(r'k=\sqrt{84}-4=2\sqrt{21}-4\approx5{,}17'))]
    return enkel(steg, r'\(k=\sqrt{84}-4\approx5{,}17\)',
                 'Skriv summan av förflyttningarna med k. Längden 10 ger en ekvation med två lösningar. '
                 'Vilken av dem ger en större x-koordinat?')


def u_4_104(g):
    har(g, 'har startpunkt \\(A=(-2,5)\\)')
    # Nya tal och sammanhang: startpunkten (−2, 5) var densamma som i 4.820.
    steg = [li(SLUT, mt(r'(-1+6,\ 4+(-3))=(5,\ 1)'))]
    return enkel(steg, v(5, 1), 'Vektorn säger hur mycket x och y ändras från stugan.',
                 t=r'En skidåkare startar vid stugan \(A=(-1,\ 4)\) på en karta och åker enligt vektorn \((6,\ -3)\). '
                   'Vilka koordinater har platsen där skidåkaren kommer fram?', rättSvar=[5, 1])


def u_4_155(g):
    har(g, 'Läs av vektorn \\(\\vec u\\).')
    steg = [li('Räkna rutor från vektorns början till spetsen', p('Vektorn går 3 rutor åt vänster och 4 rutor uppåt.')),
            li('Välj tecken efter riktningen', p('Åt vänster ger negativ x-komponent och uppåt positiv y-komponent.'))]
    d = enkel(steg, r'\(\vec u=(-3,\ 4)\)')
    d['t'] = g['t'].replace('Läs av vektorn \\(\\vec u\\).', 'Skriv vektorn \\(\\vec u\\) i koordinatform.')
    return d


def u_4_190(g):
    har(g, 'Figuren visar förflyttningen från \\(A=(1,2)\\) till \\(B=(6,5)\\).')
    steg = [li(AB, mt(r'\overrightarrow{AB}=(6-1,\ 5-2)=(5,\ 3)')),
            li('Kontrollera i figuren', p('Pilen går 5 rutor åt höger och 3 rutor uppåt.'))]
    return enkel(steg, v(5, 3), 'Hur långt är det från A till B i x-led och i y-led?')


def u_4_196(g):
    har(g, 'Skriv den vektor som går från \\(\\vec u\\):s spets till \\(\\vec v\\):s spets.')
    a = [li(r'\(\vec u\) börjar i origo, så spetsens koordinater är vektorn', p('Spetsen ligger i (6, 2).'))]
    b = [li(r'Läs av spetsen på \(\vec v\)', p('Spetsen ligger i (2, 5).'))]
    c = [li('Från spetsen (6, 2) till spetsen (2, 5): slutpunkt minus startpunkt', mt(r'(2-6,\ 5-2)=(-4,\ 3)')),
         li(r'Det är samma vektor som \(\vec v-\vec u\)', p(r'Går man först \(\vec u\) och sedan den här vektorn kommer man till '
                                                             r'spetsen av \(\vec v\).'))]
    return flerdel([('', a, r'\(\vec u=(6,\ 2)\)', 'Vektorn börjar i origo. Vilka koordinater har spetsen?', ''),
                    ('', b, r'\(\vec v=(2,\ 5)\)', r'Läs av var spetsen på \(\vec v\) ligger.', ''),
                    ('', c, v(-4, 3), 'Vilken spets är startpunkt och vilken är slutpunkt?', '')])


def u_4_412(g):
    har(g, 'Punkterna är \\(P(2,-1)\\) och \\(Q(7,3)\\).')
    steg = [li(PQ, al(r'\overrightarrow{PQ}=(7-2,\ 3-(-1))', r'=(5,\ 4)'))]
    return enkel(steg, v(5, 4), r'Vektorn \(\overrightarrow{PQ}\) börjar i P. Dra P:s koordinater från Q:s.')


def u_4_413(g):
    har(g, 'Punkterna är \\(P(-4,5)\\) och \\(Q(1,-2)\\).')
    steg = [li(PQ, al(r'\overrightarrow{PQ}=(1-(-4),\ -2-5)', r'=(5,\ -7)'))]
    return enkel(steg, v(5, -7), 'Startpunkten är P. Var noga med minustecknen när du subtraherar.',
                 t=r'Ett pappersflygplan kastas från \(P=(-4,\ 5)\) och landar i \(Q=(1,\ -2)\) i ett rutnät på golvet. '
                   r'Bestäm vektorn \(\overrightarrow{PQ}\).')


def u_4_414(g):
    har(g, 'börjar i \\(P=(3,6)\\)')
    steg = [li(r'Slutpunkt = startpunkt + vektor: \(Q=P+\overrightarrow{PQ}\)', mt(r'Q=(3+(-5),\ 6+3)=(-2,\ 9)'))]
    return enkel(steg, v(-2, 9), 'Vektorn talar om hur långt man går i x-led och i y-led från P.')


def u_4_415(g):
    har(g, 'Bestäm startpunkten \\(P\\).')
    steg = [li(r'Gå baklänges: \(P=Q-\overrightarrow{PQ}\)',
               p(r'Eftersom \(Q=P+\overrightarrow{PQ}\) får man P genom att dra bort vektorn från Q.'),
               mt(r'P=(4-9,\ 2-5)=(-5,\ -3)')),
            li('Kontroll', mt(r'(-5+9,\ -3+5)=(4,\ 2)=Q'))]
    return enkel(steg, v(-5, -3))


def u_4_471(g):
    har(g, 'då A = (1, 2) och B = (4, 7).')
    steg = [li(AB, mt(r'\overrightarrow{AB}=(4-1,\ 7-2)=(3,\ 5)')),
            li('Tolka svaret', p('Hunden springer 3 m i x-riktningen och 5 m i y-riktningen.'))]
    return enkel(steg, v(3, 5), 'Hur långt springer hunden i x-led och i y-led?',
                 t=r'En hund springer över en gräsmatta från \(A=(1,\ 2)\) till \(B=(4,\ 7)\). En längdenhet är 1 m. '
                   r'Bestäm vektorn \(\overrightarrow{AB}\).')


def u_4_472(g):
    har(g, 'då A = (3, −1) och B = (0, 5).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(0-3,\ 5-(-1))', r'=(-3,\ 6)'))]
    return enkel(steg, v(-3, 6), 'Badplatsen är slutpunkten. Dra bryggans koordinater från badplatsens.',
                 t=r'En kajak paddlar från bryggan i \(A=(3,\ -1)\) till en badplats i \(B=(0,\ 5)\) på en karta. '
                   r'Bestäm vektorn \(\overrightarrow{AB}\).')


def u_4_473(g):
    har(g, 'då A = (−2, −3) och B = (2, −3).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(2-(-2),\ -3-(-3))', r'=(4,\ 0)')),
            li('y-komponenten är 0', p('Hållplatserna har samma y-koordinat, så vektorn är vågrät och pekar österut.'))]
    return enkel(steg, v(4, 0), 'Vad har hållplatserna gemensamt? Vad betyder det för y-komponenten?',
                 t=r'En spårvagn kör rakt österut från hållplatsen \(A=(-2,\ -3)\) till hållplatsen \(B=(2,\ -3)\) på en '
                   r'karta där x-axeln pekar österut. Bestäm vektorn \(\overrightarrow{AB}\).')


def u_4_474(g):
    har(g, 'då A = (5, 4) och B = (−1, −2).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(-1-5,\ -2-4)', r'=(-6,\ -6)')),
            li('Tolka svaret', p('Bollen rör sig 6 m i negativ x-riktning och 6 m i negativ y-riktning.'))]
    return enkel(steg, v(-6, -6), 'Medspelaren står i slutpunkten. Blir komponenterna positiva eller negativa?',
                 t=r'En fotboll passas från en spelare i \(A=(5,\ 4)\) till en medspelare i \(B=(-1,\ -2)\). '
                   r'En längdenhet är 1 m. Bestäm vektorn \(\overrightarrow{AB}\).')


def u_4_475(g):
    har(g, 'då A = (−3, 6) och B = (2, 1).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(2-(-3),\ 1-6)', r'=(5,\ -5)')),
            li('Tolka svaret', p('Linan går lika långt åt höger som nedåt.'))]
    return enkel(steg, v(5, -5), 'Vektorn börjar i A. Dra A:s koordinater från B:s.',
                 t=r'En lina spänns mellan fästpunkterna \(A=(-3,\ 6)\) och \(B=(2,\ 1)\) på en ritning. '
                   r'Bestäm vektorn \(\overrightarrow{AB}\).')


def u_4_476(g):
    har(g, 'då A = (−4, 2) och B = (3, −5).')
    steg = [li(AB, al(r'\overrightarrow{AB}=(3-(-4),\ -5-2)', r'=(7,\ -7)'))]
    return enkel(steg, v(7, -7), 'Var syns flygplanet först och var syns det sedan?',
                 t=r'Ett flygplan syns på en radarskärm först i \(A=(-4,\ 2)\) och en minut senare i \(B=(3,\ -5)\). '
                   r'Bestäm vektorn \(\overrightarrow{AB}\), som beskriver förflyttningen under minuten.')


def u_4_477(g):
    har(g, 'Du startar i punkten (2, 1)')
    steg = [li(SLUT, mt(r'(2+3,\ 1+4)=(5,\ 5)'))]
    return enkel(steg, v(5, 5), 'Vektorn säger hur många steg pjäsen flyttas i x-led och i y-led.',
                 t=r'En spelpjäs står på rutan \((2,\ 1)\) på en spelplan och flyttas enligt vektorn \(\vec v=(3,\ 4)\). '
                   'På vilken ruta hamnar pjäsen?')


def u_4_478(g):
    har(g, 'En robot startar i (−1, 5)')
    steg = [li(SLUT, mt(r'(-1+4,\ 5+(-6))=(3,\ -1)'))]
    return enkel(steg, v(3, -1), 'Lägg till vektorns komponenter till startpunkten. Vad gör den negativa komponenten med y?')


def u_4_479(g):
    har(g, 'ritas med början i (0, −2)')
    steg = [li('Pilspetsen = startpunkt + vektor', al(r'(0+(-3),\ -2+(-3))', r'=(-3,\ -5)'))]
    return enkel(steg, v(-3, -5), 'Båda komponenterna är negativa. Åt vilka håll går pilen från (0, −2)?')


def u_4_480(g):
    har(g, 'Vad beskriver en vektor?')
    steg = [li('En vektor har två egenskaper',
               p('Den har en storlek (längd) och en riktning. Exempel är en förflyttning eller en kraft.')),
            li('Varför de andra svaren inte stämmer',
               p('En punkt har bara ett läge, en vinkel är ett mått mellan två linjer, och bara en storlek saknar riktning.'))]
    return enkel(steg, 'En storhet med både storlek och riktning', 'Tänk på en förflyttning. Räcker det att veta hur långt?')


def u_4_481(g):
    har(g, 'Jämför \\(\\vec u=(3,-2)\\) och \\(\\vec v=(-3,2)\\).')
    steg = [li('Jämför komponenterna', p(r'Båda komponenterna har bytt tecken, så \(\vec v=-\vec u\).')),
            li('Längd och riktning',
               p(r'Multiplikation med −1 vänder riktningen men behåller längden \(\sqrt{3^2+2^2}=\sqrt{13}\).'))]
    return enkel(steg, 'De är lika långa men motsatt riktade.',
                 'Jämför tecknen i komponenterna. Vad händer med en vektor när båda tecknen byts?')


def u_4_575(g):
    har(g, 'Tre hörn i parallellogrammen')
    steg = [li(r'Motstående sidor i en parallellogram är parallella och lika långa: '
               r'\(\overrightarrow{AD}=\overrightarrow{BC}\)'),
            li('Bestäm vektorn BC', mt(r'\overrightarrow{BC}=(8-6,\ 7-3)=(2,\ 4)')),
            li('Gå från A med samma vektor', mt(r'D=(1+2,\ 2+4)=(3,\ 6)')),
            li(r'Kontroll: \(\overrightarrow{DC}\) ska vara lika med \(\overrightarrow{AB}\)',
               al(r'\overrightarrow{DC}=(8-3,\ 7-6)=(5,\ 1)', r'\overrightarrow{AB}=(6-1,\ 3-2)=(5,\ 1)'))]
    return enkel(steg, r'\(D=(3,\ 6)\)')


def u_4_770(g):
    har(g, 'Figuren visar vektorn \\(\\vec u\\).')
    steg = [li('Räkna rutor från vektorns början till spetsen',
               p('Vektorn börjar i (1, 1) och slutar i (4, 3). Den går 3 rutor åt höger och 2 rutor uppåt.'),
               mt(r'\vec u=(4-1,\ 3-1)=(3,\ 2)'))]
    return enkel(steg, r'\(\vec u=(3,\ 2)\)')


def u_4_771(g):
    har(g, 'En robot går 4 steg åt vänster och 3 steg uppåt.')
    steg = [li('Vänster är negativ x-riktning och uppåt positiv y-riktning',
               p('4 rutor åt vänster ger x-komponenten −4 och 3 rutor uppåt ger y-komponenten 3.'))]
    return enkel(steg, v(-4, 3), 'Vilken av riktningarna ger en negativ komponent?',
                 t='En myra kryper 4 rutor åt vänster och 3 rutor uppåt på ett rutat papper. '
                   'Skriv förflyttningen som en vektor.')


def u_4_772(g):
    har(g, 'startar i \\(A=(-2,\\ -1)\\)')
    steg = [li(SLUT, mt(r'(-2+5,\ -1+4)=(3,\ 3)'))]
    return enkel(steg, v(3, 3), t=r'På en karta över en nöjespark ligger entrén i \(A=(-2,\ -1)\). Från entrén går man enligt '
                                  r'vektorn \((5,\ 4)\) till karusellen. Vilka koordinater har karusellen?')


def u_4_773(g):
    har(g, 'Vilken av de andra vektorerna är lika med \\(\\vec a\\)?')
    lika([a['txt'] for a in g['alternativ']], ['b', 'c', 'd', 'Ingen'])
    steg = [li('Skriv vektorerna i koordinatform', al(r'\vec a=(2,\ 3),\quad\vec b=(2,\ 3)', r'\vec c=(2,\ 2),\quad\vec d=(2,\ -3)')),
            li('Lika vektorer har samma längd och samma riktning',
               p(r'\(\vec b\) har samma komponenter som \(\vec a\). Att den börjar på ett annat ställe spelar ingen roll.'))]
    alt = [{'txt': r'\(\vec b\)', 'ratt': True},
           {'txt': r'\(\vec c\)', 'ratt': False, 'kommentar': r'\(\vec c=(2,\ 2)\) har en annan riktning än \(\vec a=(2,\ 3)\).'},
           {'txt': r'\(\vec d\)', 'ratt': False, 'kommentar': r'\(\vec d=(2,\ -3)\) pekar snett nedåt, inte snett uppåt.'},
           {'txt': 'Ingen', 'ratt': False,
            'kommentar': r'\(\vec b=(2,\ 3)\) är lika med \(\vec a\). Var en vektor börjar spelar ingen roll.'}]
    return enkel(steg, r'\(\vec b\)', alternativ=alt)


def u_4_774(g):
    har(g, 'Bestäm vektorn \\(\\overrightarrow{BA}\\).')
    steg = [li(r'\(\overrightarrow{BA}\) börjar i B och slutar i A: \(\overrightarrow{BA}=(x_A-x_B,\ y_A-y_B)\)',
               mt(r'\overrightarrow{BA}=(6-1,\ -2-4)=(5,\ -6)'))]
    return enkel(steg, v(5, -6))


def u_4_775(g):
    har(g, 'En båt startar i punkten')
    steg = [li('Lägg ihop förflyttningarna', mt(r'(2,\ -1)+(-5,\ 4)=(-3,\ 3)')),
            li('Slutpunkt = startpunkt + hela förflyttningen', mt(r'(1-3,\ 1+3)=(-2,\ 4)'))]
    return enkel(steg, v(-2, 4), 'Lägg ihop de två förflyttningarna först, eller ta dem en i taget.')


def u_4_776(g):
    har(g, 'Vilken av vektorerna pekar rakt uppåt?')
    steg = [li('Rakt uppåt betyder ingen förflyttning i x-led',
               p('x-komponenten ska vara 0 och y-komponenten positiv. Det gäller bara (0, 3).'))]
    return enkel(steg, v(0, 3))


def u_4_777(g):
    har(g, 'En drönare landar i')
    steg = [li('Gå baklänges: startpunkt = slutpunkt − vektor', mt(r'(4-(-3),\ 2-5)=(7,\ -3)')),
            li('Kontroll', mt(r'(7+(-3),\ -3+5)=(4,\ 2)'))]
    return enkel(steg, v(7, -3))


def u_4_778(g):
    har(g, 'Bestäm vektorn \\(\\overrightarrow{AC}\\).')
    steg = [li(r'Att gå från A till C via B: \(\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}\)',
               mt(r'\overrightarrow{AC}=(4+2,\ -2+5)=(6,\ 3)'))]
    return enkel(steg, v(6, 3))


def u_4_779(g):
    har(g, 'Figuren visar vektorn \\(\\vec v\\).')
    steg = [li('Räkna rutor från vektorns början till spetsen',
               p('Vektorn börjar i (4, 4) och slutar i (2, 1). Den går 2 rutor åt vänster och 3 rutor nedåt.'),
               mt(r'\vec v=(2-4,\ 1-4)=(-2,\ -3)'))]
    return enkel(steg, r'\(\vec v=(-2,\ -3)\)')


def u_4_820(g):
    har(g, 'Bestäm koordinaterna för punkten B.')
    steg = [li(SLUT, mt(r'B=(-2+7,\ 5+(-3))=(5,\ 2)'))]
    return enkel(steg, r'\(B=(5,\ 2)\)')


def u_4_821(g):
    har(g, 'Vilka två vektorer är lika?')
    steg = [li('Skriv vektorerna i koordinatform',
               al(r'\vec a=(3,\ 2),\quad\vec b=(3,\ 2)', r'\vec c=(-3,\ -2),\quad\vec d=(2,\ 3)')),
            li('Lika vektorer har samma längd och samma riktning, var de än börjar',
               p(r'Det gäller \(\vec a\) och \(\vec b\). \(\vec c\) är lika lång men motsatt riktad, och \(\vec d\) har en '
                 r'annan riktning.'))]
    return enkel(steg, r'\(\vec a\) och \(\vec b\)')


def u_4_822(g):
    har(g, 'Bestäm talet k så att')
    steg = [li('Bestäm vektorerna från A',
               al(r'\overrightarrow{AB}=(4-1,\ 5-1)=(3,\ 4)', r'\overrightarrow{AC}=(10-1,\ 13-1)=(9,\ 12)')),
            li(r'Jämför komponenterna: \(\overrightarrow{AC}=k\cdot\overrightarrow{AB}\)', mt(r'k=\frac{9}{3}=\frac{12}{4}=3')),
            li('Samma tal för båda komponenterna',
               p(r'\(\overrightarrow{AC}\) är alltså 3 gånger \(\overrightarrow{AB}\). Därför ligger A, B och C på samma '
                 'räta linje.'))]
    return enkel(steg, r'\(k=3\)')


def u_4_823(g):
    har(g, 'Hur långt från startpunkten är drönaren efter båda förflyttningarna?')
    lika(g['rättSvar'], 9.8)
    nara(math.hypot(12 - 3, -5 + 9), math.sqrt(97))
    steg = [li('Lägg ihop förflyttningarna', mt(r'(12+(-3),\ -5+9)=(9,\ 4)')),
            li(r'Avståndet är vektorns längd: \(|(x,\ y)|=\sqrt{x^2+y^2}\)',
               al(r'\sqrt{9^2+4^2}=\sqrt{81+16}', r'=\sqrt{97}\approx9{,}8'))]
    return enkel(steg, 'Cirka 9,8 m', rättSvar=math.sqrt(97), tolerans=1e-9, kgInstruktion=None)


ANDRINGAR = andringar(globals())
lika(len(ANDRINGAR), 50)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
