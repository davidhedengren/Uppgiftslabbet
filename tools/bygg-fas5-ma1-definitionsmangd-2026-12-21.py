r"""Kvalitetslyft fas 5, Ma1: området definitionsmangd_vardemangd (45 uppgifter, 2026-12-21).

De flesta facit var löpande text utan rubriker, ibland med ”Steg 1:” och fetstilta svarsrader inne i listan. De är
nu steglistor enligt agent/FACITMALL.md, med rubriker som säger vad som händer i just den uppgiften. Delade
ledtrådar (2.504–2.507, 2.508–2.509, 2.510–2.513 och delkorten i 2.54, 2.82 och 2.85) är ersatta med egna.
2.81 hade råa < och > i facit, så att svaret syntes som ”0”. Pronomen är utbytta mot namn (2.77, 2.80, 2.313).
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-definitionsmangd-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, andringar, kor, har, sla_ihop  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'definitionsmangd_vardemangd'


def tabell(xs, ys, xn='x', yn='y'):
    rad = lambda n, v: f'<tr><th scope="row">{n}</th>' + ''.join(f'<td>{a}</td>' for a in v) + '</tr>'
    return f'<table class="data"><tbody>{rad(xn, xs)}{rad(yn, ys)}</tbody></table>'


def byt_t(g, *par):
    t = g['t']
    for o, n in par:
        assert t.count(o) == 1, (g['id'], o)
        t = t.replace(o, n)
    return t


def u_2_03(g):
    har(g, r'Funktionen \(f(x)=2x+1\) används bara för')
    return enkel([
        li(r'\(2x+1\) växer när \(x\) växer, så ändpunkterna ger gränserna',
           p(r'Det minsta värdet fås vid \(x=0\) och det största vid \(x=6\).')),
        li('Räkna ut värdena i ändpunkterna', mt(r'f(0)=2\cdot0+1=1'), mt(r'f(6)=2\cdot6+1=13')),
    ], r'\(1\le f(x)\le13\)')


def u_2_20(g):
    har(g, 'Grafen har inga vändpunkter.')
    return enkel([
        li(r'Definitionsmängden: grafen går från \(x=-2\) till \(x=4\)',
           p('Båda ändpunkterna är fyllda, så de ingår.'), mt(r'-2\le x\le4')),
        li(r'Värdemängden: grafen går utan avbrott från höjden 5 ned till \(-1\)',
           p(r'Funktionen är avtagande och sammanhängande, så den tar varje värde mellan \(-1\) och 5. '
             r'Ändpunkterna är fyllda, så även 5 och \(-1\) ingår.'), mt(r'-1\le f(x)\le5')),
    ], r'Definitionsmängd \(-2\le x\le4\), värdemängd \(-1\le f(x)\le5\).')


def u_2_21(g):
    har(g, r'Bestäm \(a\).')
    return enkel([
        li(r'\(f(x)=11-3x\) är avtagande, så vänstra ändpunkten ger det största värdet',
           mt(r'f(-2)=11-3\cdot(-2)=17'), p('Det stämmer med värdemängdens största värde 17.')),
        li(r'Högra ändpunkten \(x=a\) ska ge det minsta värdet \(-4\)',
           mt(r'11-3a=-4'), mt(r'-3a=-15'), mt(r'a=5')),
    ], r'\(a=5\)')


def u_2_54(g):
    har(g, 'En triangel ska ha arean 30 m².')
    d = delf(g, (
        [li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'\frac{b\cdot h}{2}=30')),
         li(r'Multiplicera med 2 och dela med \(h\)', mt(r'b\cdot h=60'), mt(r'b(h)=\frac{60}{h}'))],
        r'\(b(h)=\dfrac{60}{h}\)',
        r'Sätt in arean 30 i formeln för triangelns area och lös ut \(b\).'
    ), (
        [li('Höjden ska vara minst 1 m', mt(r'h\ge1')),
         li('Basen ska vara minst 2 m', mt(r'\frac{60}{h}\ge2'),
            p(r'Multiplicera med \(h\), som är positivt, och dela med 2.'), mt(r'60\ge2h'), mt(r'h\le30')),
         li('Sätt ihop de två villkoren', p(r'Med \(h=30\) blir basen exakt 2 m, så 30 ingår.'), mt(r'1\le h\le30'))],
        r'\(1\le h\le30\)',
        r'Höjden har ett krav direkt. Kravet på basen blir ett krav på \(h\) när du använder \(b(h)\).'
    ))
    tb = g['spelDelar'][1]['t']
    gammal = r'<p>En triangel ska ha arean 30 m². Basen \(b\) beror på höjden \(h\) enligt</p><p>\[b(h)=\frac{60}{h}.\]</p>'
    assert tb.count(gammal) == 1
    ny = r'<p>En triangel ska ha arean 30 m². Basen är \(b\) meter och höjden \(h\) meter.</p>'
    d['delar'][1]['t'] = tb.replace(gammal, ny) + r'<p><em>Du kan använda att \(b(h)=\dfrac{60}{h}\).</em></p>'
    return d


def u_2_76(g):
    har(g, r'Funktionen \(f(x)=x+2\) används för')
    return enkel([
        li(r'\(x+2\) blir större när \(x\) blir större',
           p(r'Det minsta värdet fås därför vid det minsta tillåtna \(x\), alltså \(x=0\).')),
        li(r'Sätt in \(x=0\)', mt(r'f(0)=0+2=2')),
    ], '2')


def u_2_77(g):
    return enkel([
        li(r'Antalet passagerare är ett heltal',
           p(r'Olikheten \(0\le n\le48\) tillåter också till exempel \(n=12{,}5\), men det kan inte åka en halv '
             'passagerare. Gränserna 0 och 48 är rätt.'),
           mt(r'n\in\{0,1,2,\ldots,48\}')),
        li('Intäkten ökar i steg om 80 kr',
           p('Varje ny passagerare ger 80 kr till, så en intäkt på till exempel 100 kr är omöjlig.'),
           mt(r'I(48)=80\cdot48=3840'), mt(r'I(n)\in\{0,80,160,\ldots,3840\}')),
    ], r'Ida har missat att antalet passagerare är ett heltal och att intäkten därför bara ändras i steg om 80 kr. '
       r'Definitionsmängd \(\{0,1,2,\ldots,48\}\), värdemängd \(\{0,80,160,\ldots,3840\}\) kr.',
        t=byt_t(g, ('Förklara vad hon har missat', 'Förklara vad Ida har missat')))


def u_2_78(g):
    har(g, 'En funktion består av punkterna')
    return enkel([
        li(r'Definitionsmängden är punkternas \(x\)-värden',
           p(r'De första koordinaterna är \(-2\), 0, 4 och 7.'), mt(r'\{-2,\ 0,\ 4,\ 7\}')),
        li(r'Värdemängden är punkternas \(y\)-värden, varje värde en gång',
           p(r'De andra koordinaterna är 5, 1, 5 och \(-3\). Värdet 5 finns två gånger men skrivs bara en gång.'),
           mt(r'\{-3,\ 1,\ 5\}')),
    ], r'Definitionsmängd \(\{-2,0,4,7\}\), värdemängd \(\{-3,1,5\}\).')


def u_2_79(g):
    har(g, 'Ett tryckeri tar 120 kr i startavgift')
    return enkel([
        li('Högst 600 kr ger det största antalet sidor', mt(r'120+15n\le600'), mt(r'15n\le480'), mt(r'n\le32')),
        li('Antalet sidor är ett heltal från och med 1', mt(r'n\in\{1,2,3,\ldots,32\}')),
        li('Kostnaden ökar med 15 kr för varje sida',
           mt(r'K(1)=120+15\cdot1=135'), mt(r'K(32)=120+15\cdot32=600'),
           p('Däremellan blir kostnaden 150 kr, 165 kr och så vidare.')),
    ], r'Definitionsmängd \(\{1,2,3,\ldots,32\}\), värdemängd \(\{135,150,165,\ldots,600\}\) kr.')


def u_2_80(g):
    d = delf(g, (
        [li(r'Antalet barn är \(240-x\)', mt(r'I(x)=90x+55(240-x)')),
         li('Multiplicera in och förenkla', mt(r'I(x)=90x+13\,200-55x'), mt(r'I(x)=35x+13\,200'))],
        r'\(I(x)=35x+13\,200\)'
    ), (
        [li('Antalet vuxna är ett heltal från 0 till 240', mt(r'x\in\{0,1,2,\ldots,240\}')),
         li('Minsta och största intäkt', mt(r'I(0)=13\,200'), mt(r'I(240)=35\cdot240+13\,200'), mt(r'I(240)=21\,600')),
         li('Intäkten ökar med 35 kr för varje vuxen',
            p('Möjliga intäkter är 13 200 kr, 13 235 kr, 13 270 kr och så vidare upp till 21 600 kr.'))],
        r'Definitionsmängd \(\{0,1,2,\ldots,240\}\), värdemängd \(\{13\,200,\ 13\,235,\ 13\,270,\ldots,\ 21\,600\}\) kr.'
    ), (
        [li(r'En vuxen i stället för ett barn ger \(90-55=35\) kr mer',
            p('Intäkten blir alltid 13 200 kr plus ett helt antal gånger 35 kr. '
              'Till exempel går det inte att få 13 201 kr eller 13 220 kr.'))],
        'Ebba har fel, eftersom intäkten bara kan ändras i steg om 35 kr.'
    ))
    d['t'] = byt_t(g, ('Förklara varför hon har fel.', 'Förklara varför Ebba har fel.'))
    return d


def u_2_81(g):
    har(g, 'Båda sidlängderna måste vara positiva.')
    return enkel([
        li('Båda sidorna ska ha positiv längd', mt(r'x\gt0'), mt(r'10-x\gt0')),
        li(r'Lös olikheten \(10-x\gt0\)', mt(r'10\gt x'), p(r'Bredden måste alltså vara mindre än 10 cm.')),
    ], r'\(0\lt x\lt10\)',
        ledtrad=r'Skriv villkoret att båda sidorna är positiva som två olikheter, en för \(x\) och en för \(10-x\).')


def u_2_82(g):
    har(g, r'I en triangel är vinklarna \(x\), \(x+25\) och \(y\) grader.')
    return delf(g, (
        [li('Vinkelsumman i en triangel är 180°', mt(r'x+(x+25)+y=180')),
         li(r'Förenkla och lös ut \(y\)', mt(r'2x+25+y=180'), mt(r'y=155-2x'))],
        r'\(y=155-2x\)',
        r'Vinklarna i en triangel är tillsammans 180°. Ställ upp en ekvation och lös ut \(y\).'
    ), (
        [li('Alla tre vinklarna ska vara större än 0', mt(r'x\gt0'), mt(r'x+25\gt0'), mt(r'155-2x\gt0')),
         li(r'Lös olikheten \(155-2x\gt0\)',
            p(r'Villkoret \(x+25\gt0\) gäller redan när \(x\gt0\).'), mt(r'155\gt2x'), mt(r'x\lt77{,}5')),
         li(r'Värdemängden: \(y=155-2x\) mellan ändpunkterna',
            p(r'\(x=0\) skulle ge \(y=155\) och \(x=77{,}5\) skulle ge \(y=0\). Ändpunkterna ingår inte, '
              'så inte heller 0 och 155.'), mt(r'0\lt y\lt155'))],
        r'Definitionsmängd \(0\lt x\lt77{,}5\), värdemängd \(0\lt y\lt155\).',
        r'Varje vinkel ska vara större än 0. Vilka villkor ger det på \(x\)?'
    ))


def u_2_83(g):
    har(g, r'Bestäm funktionens värdemängd på det angivna intervallet.')
    return enkel([
        li(r'Parabeln har sin lägsta punkt där \(x=1\)',
           p(r'Kvadraten \((x-1)^2\) är aldrig negativ och är 0 när \(x=1\).'), mt(r'f(1)=0{,}25\cdot0-2=-2')),
        li('Det största värdet finns i en ändpunkt',
           mt(r'f(-4)=0{,}25\cdot(-5)^2-2=4{,}25'), mt(r'f(6)=0{,}25\cdot5^2-2=4{,}25')),
    ], r'\(-2\le f(x)\le4{,}25\)')


def u_2_84(g):
    har(g, r'har definitionsmängden \(\{0,1,2,3\}\)')
    return enkel([
        li(r'Sätt in varje tal i definitionsmängden i \(f(x)=2x+3\)',
           mt(r'f(0)=2\cdot0+3=3'), mt(r'f(1)=2\cdot1+3=5'), mt(r'f(2)=2\cdot2+3=7'), mt(r'f(3)=2\cdot3+3=9')),
        li('Definitionsmängden har fyra tal, så värdemängden har fyra värden', mt(r'\{3,\ 5,\ 7,\ 9\}')),
    ], r'Värdemängden är \(\{3,5,7,9\}\).')


def u_2_85(g):
    har(g, 'En konsertsal har 280 platser.')
    d = delf(g, (
        [li(r'\(x\) av de 280 platserna har vuxna', p(r'På resten av platserna, \(280-x\), sitter ungdomar.'))],
        r'\(280-x\) är antalet ungdomar.',
        'Salen är full. Vilka sitter på de platser som inte har vuxna?'
    ), (
        [li('Förenkla intäkten', mt(r'I(x)=180x+30\,800-110x'), mt(r'I(x)=70x+30\,800')),
         li('Intäkten ska vara minst 45 000 kr', mt(r'70x+30\,800\ge45\,000'), mt(r'70x\ge14\,200'),
            mt(r'x\ge202{,}857\ldots')),
         li('Antalet vuxna är ett heltal', p('202 vuxna räcker inte, så det behövs minst 203.'))],
        'Minst 203 vuxna.',
        r'Förenkla \(I(x)\) först. Ställ sedan upp en olikhet med 45 000 kr.'
    ), (
        [li('Antalet vuxna är ett heltal från 0 till 280', mt(r'x\in\{0,1,2,\ldots,280\}')),
         li('Minsta och största intäkt', mt(r'I(0)=110\cdot280=30\,800'), mt(r'I(280)=180\cdot280=50\,400')),
         li(r'En vuxen i stället för en ungdom ger \(180-110=70\) kr mer',
            p('Intäkten ändras därför i steg om 70 kr.'))],
        r'Definitionsmängd \(\{0,1,2,\ldots,280\}\), värdemängd \(\{30\,800,\ 30\,870,\ 30\,940,\ldots,\ 50\,400\}\) kr.',
        'Antalet personer är ett heltal. Hur mycket ändras intäkten när en vuxen tar en ungdoms plats?'
    ))
    o, n = 'Hur många vuxna krävs för minst', 'Hur många vuxna måste det minst vara för att intäkten ska bli'
    d['t'] = byt_t(g, (o, n))
    tb = g['spelDelar'][1]['t']
    assert tb.count(o) == 1
    d['delar'][1]['t'] = tb.replace(o, n)
    return d


def u_2_247(g):
    har(g, 'Ange en rimlig definitionsmängd för tiden')
    return enkel([
        li('Registreringen pågår från start till stopp',
           p(r'Tiden räknas från \(t=0\) när hissen startar till \(t=35\) när den stannar. '
             'Båda tidpunkterna är med i mätningen.')),
    ], r'\(0\le t\le35\)')


def u_2_252(g):
    har(g, 'Modellen gäller tills behållaren är tom.')
    return enkel([
        li(r'Modellen börjar när \(x=0\)', mt(r'f(0)=20-3\cdot0=20'), p('Behållaren innehåller då 20 liter.')),
        li(r'Behållaren är tom när \(f(x)=0\)', mt(r'20-3x=0'), mt(r'x=\frac{20}{3}')),
        li('Mängden minskar hela tiden från 20 till 0 liter',
           p(r'Tiden går från 0 till \(\frac{20}{3}\) minuter, och mängden från 0 till 20 liter.')),
    ], r'Definitionsmängd \(0\le x\le\frac{20}{3}\), värdemängd \(0\le f(x)\le20\).')


def u_2_263(g):
    har(g, r'Bestäm \(k\) och motivera varför tecknet på \(k\) är bestämt.')
    return enkel([
        li('Jämför intervallens längd',
           p(r'Definitionsmängden går från \(-1\) till 3 och har längden 4. '
             r'Värdemängden går från \(-10\) till 6 och har längden 16.')),
        li(r'\(y\) ändras med \(|k|\) för varje steg i \(x\)', mt(r'|k|=\frac{16}{4}=4')),
        li(r'Pröva \(k=4\)', mt(r'f(-1)=4\cdot(-1)+2=-2'),
           p(r'\(-2\) är ingen ändpunkt i värdemängden, så \(k=4\) stämmer inte.')),
        li(r'Pröva \(k=-4\)', mt(r'f(-1)=-4\cdot(-1)+2=6'), mt(r'f(3)=-4\cdot3+2=-10'),
           p(r'Båda ändpunkterna stämmer. Det största värdet hör till den vänstra ändpunkten, '
             'så funktionen är avtagande och k är negativt.')),
    ], r'\(k=-4\)')


def u_2_308(g):
    har(g, r'Funktionen \(f(x)=2x+1\) används för \(0\le x\le 4\).')
    return enkel([
        li(r'Räkna ut värdena vid \(x=0\) och \(x=4\)', mt(r'f(0)=2\cdot0+1=1'), mt(r'f(4)=2\cdot4+1=9')),
        li('En rät linje tar alla värden mellan ändpunkternas',
           p('Linjen är växande, så värdemängden går från 1 till 9.')),
    ], r'\(1\le f(x)\le9\)')


def u_2_309(g):
    har(g, r'Funktionen \(f(x)=3x-2\) används för')
    return enkel([
        li(r'Räkna ut värdena vid \(x=-1\) och \(x=3\)', mt(r'f(-1)=3\cdot(-1)-2=-5'), mt(r'f(3)=3\cdot3-2=7')),
        li('Lutningen 3 är positiv',
           p(r'Funktionen är växande, så \(-5\) är det minsta och 7 det största värdet.')),
    ], r'\(-5\le f(x)\le7\)')


def u_2_310(g):
    har(g, r'Funktionen \(f(x)=-2x+8\) används för')
    return enkel([
        li(r'Räkna ut värdena vid \(x=1\) och \(x=5\)', mt(r'f(1)=-2\cdot1+8=6'), mt(r'f(5)=-2\cdot5+8=-2')),
        li('Skriv det minsta värdet först',
           p(r'Lutningen är negativ, så det största värdet kommer vid \(x=1\) och det minsta vid \(x=5\).')),
    ], r'\(-2\le f(x)\le6\)')


def u_2_311(g):
    har(g, r'Funktionen \(f(x)=5-x\) används för')
    return enkel([
        li(r'\(5-x\) blir mindre när \(x\) blir större',
           p(r'Det minsta värdet fås därför vid det största tillåtna \(x\), alltså \(x=4\).')),
        li(r'Räkna ut \(f(4)\)', mt(r'f(4)=5-4=1')),
    ], '1')


def u_2_312(g):
    har(g, r'Bestäm \(a\).')
    return enkel([
        li(r'Lutningen 4 är positiv, så högra ändpunkten \(x=1\) ger det största värdet',
           mt(r'f(1)=4\cdot1+3=7'), p('Det stämmer med värdemängdens största värde.')),
        li(r'Det minsta värdet \(-5\) hör till \(x=a\)', mt(r'4a+3=-5'), mt(r'4a=-8'), mt(r'a=-2')),
    ], r'\(a=-2\)')


def u_2_313(g):
    har(g, 'Elias säger att värdemängden')
    return enkel([
        li('Räkna ut värdena i ändpunkterna', mt(r'f(0)=10-3\cdot0=10'), mt(r'f(3)=10-3\cdot3=1')),
        li('Funktionen når aldrig 0 på intervallet',
           p(r'Värdet 0 fås först när \(x=\frac{10}{3}\), och det ligger utanför intervallet. '
             r'Elias har antagit att funktionen går ned till 0 utan att räkna ut \(f(3)\).')),
    ], r'Värdemängden är \(1\le f(x)\le10\).')


def u_2_314(g):
    har(g, 'Vilket är det största värdet i värdemängden?')
    return enkel([
        li(r'Värdemängden är punkternas \(y\)-värden', mt(r'\{1,\ 5,\ 7\}')),
        li(r'Det största \(y\)-värdet finns i punkten \((3,\ 7)\)'),
    ], '7')


def u_2_315(g):
    har(g, 'Vilket är det största värdet i definitionsmängden?')
    return enkel([
        li(r'Definitionsmängden är punkternas \(x\)-värden', mt(r'\{1,\ 4,\ 6\}')),
        li(r'Det största \(x\)-värdet finns i punkten \((6,\ 8)\)'),
    ], '6')


def u_2_316(g):
    har(g, r'Ett samband ges av punkterna \((0,10)\)')
    return enkel([
        li(r'Skriv upp punkternas \(y\)-värden', p('10, 6 och 10')),
        li('Värdet 10 finns två gånger men räknas en gång', mt(r'\{6,\ 10\}')),
    ], '2 olika värden.')


def u_2_317(g):
    har(g, 'Vilket är det största värde på')
    return enkel([
        li('Modellen gäller tills behållaren är tom', mt(r'V(t)=0')),
        li(r'Volymen blir 0 när \(120-8t=0\)', mt(r'120=8t'), mt(r't=15')),
    ], '15 minuter.')


def u_2_318(g):
    har(g, 'Ange en rimlig definitionsmängd.')
    return enkel([
        li(r'Behållaren är tom när \(V(t)=0\)', mt(r'210-15t=0'), mt(r'15t=210'), mt(r't=14')),
        li('Tiden går från start till tom behållare', p(r'Både \(t=0\) och \(t=14\) ingår.')),
    ], r'\(0\le t\le14\)')


def u_2_319(g):
    har(g, 'Vilket påstående beskriver definitionsmängden bäst?')
    return enkel([
        li(r'Behållaren blir tom när \(96-6t=0\)', mt(r'6t=96'), mt(r't=16')),
        li('Både starten och den tomma behållaren ingår',
           p(r'Modellen gäller från \(t=0\) till och med \(t=16\). Efter 16 minuter skulle volymen bli negativ.')),
    ], r'\(0\le t\le16\)')


def u_2_504(g):
    har(g, 'Vilket är funktionens största värde?')
    return enkel([
        li(r'Funktionen växer, så det största värdet finns vid \(x=5\)',
           p(r'När \(x\) ökar, ökar också \(2x+1\).')),
        li(r'Räkna ut \(f(5)\)', mt(r'f(5)=2\cdot5+1=11')),
    ], '11', ledtrad=r'Blir \(2x+1\) större eller mindre när \(x\) ökar? Vilket \(x\) ger då det största värdet?')


def u_2_505(g):
    har(g, 'Vilket är funktionens minsta värde?')
    return enkel([
        li('Det minsta värdet finns vid den vänstra ändpunkten',
           p(r'Funktionen är växande, så \(x=0\) ger det minsta värdet.')),
        li(r'Räkna ut \(f(0)\)', mt(r'f(0)=2\cdot0+1=1')),
    ], '1', ledtrad=r'Funktionen växer. Vilken ände av intervallet \(0\le x\le5\) ger det minsta värdet?')


def u_2_506(g):
    har(g, 'Vilket är funktionens minsta värde?')
    return enkel([
        li(r'Lutningen \(-3\) är negativ, så funktionen är avtagande',
           p(r'Det minsta värdet fås vid den högra ändpunkten \(x=4\).')),
        li(r'Räkna ut \(f(4)\)', mt(r'f(4)=-3\cdot4+20=8')),
    ], '8', ledtrad=r'Ökar eller minskar \(-3x+20\) när \(x\) ökar? Vilken ändpunkt ger då det minsta värdet?')


def u_2_507(g):
    har(g, 'Vilket är funktionens största värde?')
    return enkel([
        li('Funktionen är avtagande, så den vänstra ändpunkten ger det största värdet',
           mt(r'f(0)=-3\cdot0+20=20')),
        li('Jämför med den högra ändpunkten', mt(r'f(4)=-3\cdot4+20=8'), p('8 är mindre än 20.')),
    ], '20', ledtrad=r'Räkna ut värdet både vid \(x=0\) och vid \(x=4\) och jämför.')


def u_2_508(g):
    har(g, 'ingå i definitionsmängden för')
    return enkel([
        li('Det går inte att dela med 0', p(r'Bråket saknar värde när nämnaren \(x-3\) är 0.')),
        li(r'Nämnaren är 0 när \(x=3\)', mt(r'x-3=0'), mt(r'x=3')),
    ], '3', ledtrad='Vad händer med ett bråk om nämnaren blir 0?',
        t=byt_t(g, ('Vilket x-värde kan', r'Vilket värde på \(x\) kan')))


def u_2_509(g):
    har(g, 'Ett tåg kör med farten 120 km/h i högst 4 timmar.')
    return enkel([
        li('Tiden kan vara från 0 till 4 timmar', mt(r'0\le t\le4')),
        li(r'Sträckan växer med tiden, så \(t=4\) ger den längsta sträckan', mt(r's(4)=120\cdot4=480')),
    ], '480 km', ledtrad='Hur länge kör tåget som längst? Hur långt hinner det då?')


def u_2_510(g):
    har(g, 'högst 6 biljetter får köpas')
    return enkel([
        li('Antalet biljetter är ett heltal från 0 till 6',
           p(r'Det går inte att köpa en halv biljett, och högst 6 får köpas. '
             r'Talen 0, 85, 170, … är kostnader, alltså värden på \(K(x)\).')),
    ], 'x = 0, 1, 2, 3, 4, 5, 6',
        ledtrad=r'Definitionsmängden består av de \(x\) som är möjliga. Vad står \(x\) för här?',
        t=byt_t(g, ('Kostnaden K(x) beror på antalet köpta biljetter x,',
                    r'Kostnaden \(K(x)\) kr beror på antalet köpta biljetter \(x\),')))


def u_2_511(g):
    har(g, 'Vad beskriver värdemängden för en funktion?')
    return enkel([
        li(r'Värdemängden hör till \(y\)-värdena',
           p(r'Definitionsmängden är alla \(x\)-värden man får sätta in. '
             r'Värdemängden är alla \(y\)-värden som funktionen ger för dessa \(x\).')),
    ], r'Alla \(y\)-värden som funktionen kan anta.',
        ledtrad=r'Vilken av mängderna hör till \(x\), och vilken hör till \(y\)?')


def u_2_512(g):
    har(g, 'Vilken är värdemängden?')
    return enkel([
        li('Ett kvadrerat tal är aldrig negativt', mt(r'x^2\ge0')),
        li(r'Värdet 0 fås när \(x=0\)',
           p(r'Alla positiva tal går också att få, till exempel 9 när \(x=3\). '
             r'Därför ingår alla \(y\) från 0 och uppåt.')),
    ], r'\(y\ge0\)', ledtrad=r'Kan \(x^2\) bli negativt? Kan \(x^2\) bli 0?',
        t=byt_t(g, ('Funktionen f(x) = x² har', r'Funktionen \(f(x)=x^2\) har')))


def u_2_513(g):
    har(g, 'Vad innehåller definitionsmängden?')
    return enkel([
        li('Definitionsmängden är de tider då temperaturen mäts',
           p(r'Mätningen görs varje hel timme från \(t=0\) till \(t=24\). Temperaturerna hör till värdemängden.')),
    ], 'Tiderna 0, 1, 2, …, 24.', ledtrad=r'Vad står \(t\) för, och vilka värden kan \(t\) ha?',
        t=byt_t(g, ('En temperatur T(t) mäts varje timme under ett dygn, t = 0, 1, 2, …, 24.',
                    r'En temperatur \(T(t)\) mäts varje timme under ett dygn, vid \(t=0,\ 1,\ 2,\ \ldots,\ 24\).')))


def u_2_548(g):
    har(g, 'Använd en graf eller en tabell.')
    return enkel([
        li('Båda sidorna som går ut från väggen och sidan längs väggen ska vara positiva',
           mt(r'x\gt0'), mt(r'60-2x\gt0'), mt(r'x\lt30')),
        li(r'Gör en värdetabell för \(A(x)=x(60-2x)\)',
           tabell([10, 15, 20], [400, 450, 400], 'x', 'A(x)'),
           p(r'Med \(x=5\) och \(x=25\) blir arean 250. Värdena är symmetriska kring \(x=15\).')),
        li(r'Arean är störst mitt emellan 0 och 30, vid \(x=15\)',
           mt(r'A(15)=15\cdot30=450'),
           p(r'Nära \(x=0\) och \(x=30\) blir arean nästan 0, men aldrig exakt 0.')),
    ], r'Definitionsmängd \(0\lt x\lt30\), värdemängd \(0\lt A(x)\le450\) m².')


SVAR = ('<strong>Svar</strong>', '<strong>Svar:</strong>')


def u_2_656(g):
    return ers(g, _=[rub('Hitta gränserna mellan två visningar', 'Gränserna ligger mitt emellan två visningar'),
                     rub('Pröva båda gränserna', 'Exakt 2,35 kg visas som 2,4 kg, men exakt 2,45 kg visas som 2,5 kg'),
                     SVAR])


def u_2_657(g):
    return ers(g, _=[rub('Översätt inställningarna till millimeter', 'Sidan kan vara 10, 11, …, 120 mm'),
                     rub('Pröva alternativen', 'Vilken sida kräver varje area?'), SVAR])


def u_2_658(g):
    return ers(g, _=[rub('Beräkna utfallen', r'Sätt in \(x=0,\ 1,\ 2,\ 3,\ 4,\ 5\) i \((x-2)^2\)'),
                     rub('Räkna olika värden', 'Värdena 1 och 4 kommer två gånger var men räknas en gång'), SVAR])


def u_2_659(g):
    return ers(g, _=[rub('Uttryck den andra sidan med x', r'Halva omkretsen är 9 m, så den andra sidan är \(9-x\)'),
                     rub('Kombinera villkoren', r'Villkoren \(9-x\ge2\) och \(x\ge9-x\)'), SVAR])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
