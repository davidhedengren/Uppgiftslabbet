r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner_tillampningar, fjärde delen 2.1088–2.1274 (19 uppgifter, 2026-12-22).

Nivå 1–3-korten hade ekvationer utan rubriker (2.1088, 2.1095), korta stycken (2.1089–2.1093), aligned-block,
\quad, ⇒ och allmänna rubriker som ”Kontroll”, ”Tolka” och ”Tolka lösningarna”. Pq-stegen saknade p och q. Nu har
varje facit rubriker som säger vad som händer i just det sammanhanget, en räkning per rad och pq-formeln med p och q
utskrivna. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-agf-tillampningar-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner_tillampningar'
PQT = r'Pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
PQX = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1088(g):
    return en(
        [li(r'På marken: \(h(t)=0\)', mt(r'-5t^2+15t=0')),
         li(r'Bryt ut \(5t\)', mt(r'5t(3-t)=0'), mt(r't=0\ \text{eller}\ t=3')),
         li(r'\(t=0\) är uppskjutningen', p('Föremålet landar vid den andra lösningen.'))],
        '3 s', ledtrad=r'Föremålet är på marken när \(h(t)=0\). Bryt ut \(5t\).')


def u_2_1089(g):
    return en(
        [li(r'Nollställena 0 och 10 ger symmetrilinjen \(x=5\)', mt(r'x=\frac{0+10}{2}=5'),
            p('Parabeln är nedåtvänd, så arean är störst där.')),
         li(r'Största arean \(A(5)\)', mt(r'A(5)=5\cdot(10-5)=25'), p('Rastgården är då en kvadrat.'))],
        '25 m²')


def u_2_1090(g):
    return en(
        [li(r'Bryt ut \(-1\): symmetrilinjen för \(x^2-40x\) är \(x=20\)', mt(r'V(x)=-(x^2-40x)-300'),
            mt(r'x=-\frac{p}{2}=\frac{40}{2}=20'), p('Parabeln är nedåtvänd, så vinsten är störst där.')),
         li(r'Den största vinsten \(V(20)\)', mt(r'V(20)=-400+800-300=100'), p('Vinsten är då 100 kr.'))],
        '20 enheter')


def u_2_1091(g):
    return en(
        [li(r'Bryt ut \(-x\) för att hitta nollställena', mt(r'-x^2+4x=-x(x-4)'), mt(r'x=0\ \text{eller}\ x=4')),
         li(r'Parabeln är nedåtvänd: \(h(x)\gt0\) mellan nollställena',
            p(r'Vid \(x=0\) och \(x=4\) är höjden 0, så de ingår inte.'))],
        r'\(0\lt x\lt4\)')


def u_2_1093(g):
    return en(
        [li(r'Halva omkretsen är 12 cm: \(A(x)=x(12-x)\)', p(r'Sidorna är \(x\) och \(12-x\).')),
         li(r'Nollställena 0 och 12 ger symmetrilinjen \(x=6\)', mt(r'x=\frac{0+12}{2}=6')),
         li(r'Största arean \(A(6)\)', mt(r'A(6)=6\cdot6=36'), p('Rektangeln är då en kvadrat.'))],
        '36 cm²', ledtrad=r'Teckna arean med sidorna \(x\) och \(12-x\).')


def u_2_1094(g):
    return en(
        [li(r'Bågen når marken där \(h(x)=0\)', mt(r'-0{,}5x^2+4x=0')),
         li(r'Bryt ut \(x\)', mt(r'x(-0{,}5x+4)=0')),
         li('Nollproduktmetoden: en produkt är 0 när någon faktor är 0', mt(r'x=0\ \text{eller}\ -0{,}5x+4=0'),
            mt(r'x=8'), p('Bågen står på marken vid 0 m och 8 m.'))],
        '8 m', ledtrad=r'Bågen möter marken där \(h(x)=0\).')


def u_2_1095(g):
    return en(
        [li(r'Gränserna uppfyller \(h(t)=15\)', mt(r'-5t^2+20t=15'), mt(r'-5t^2+20t-15=0'),
            p(r'Dela med \(-5\).'), mt(r't^2-4t+3=0')),
         li(PQT, p(r'Här är \(p=-4\) och \(q=3\).'), mt(r't=2\pm\sqrt{4-3}'), mt(r't=2\pm1'),
            mt(r't=1\ \text{eller}\ t=3')),
         li('Parabeln är nedåtvänd: bollen är högre än 15 m mellan gränserna',
            p(r'Vid \(t=1\) passerar bollen 15 m på väg upp och vid \(t=3\) på väg ner.'))],
        'Mellan 1 s och 3 s.', ledtrad=r'Lös först \(h(t)=15\).')


def u_2_1096(g):
    return en(
        [li(r'Vanten når marken där \(h(t)=0\)', mt(r'180-5t^2=0'), mt(r'5t^2=180'), mt(r't^2=36')),
         li(r'Kvadratrotsmetoden: \(t^2=a\) ger \(t=\pm\sqrt a\)', mt(r't=\pm6'),
            p(r'Tiden efter att vanten tappades är positiv, så \(t=6\).'))],
        '6 s', ledtrad=r'Lös \(h(t)=0\). Bara positiv tid är rimlig.')


def u_2_1262(g):
    return en(
        [li(r'Sätt in \(t=0{,}5\) i \(h(t)=-5t^2+10t\)', mt(r'h(0{,}5)=-5\cdot0{,}5^2+10\cdot0{,}5'),
            mt(r'=-5\cdot0{,}25+5'), mt(r'=-1{,}25+5=3{,}75'))],
        '3,75 m över vattnet.',
        ledtrad=r'Sätt in 0,5 i stället för \(t\). Räkna ut \(0{,}5^2\) först.')


def u_2_1264(g):
    return en(
        [li(r'\(h(t)\) är höjden i meter vid tiden \(t\) sekunder', p(r'I \(h(1)=5\) är \(t=1\) och höjden 5 m.')),
         li(r'Räkna ut \(h(1)\) med modellen', mt(r'h(1)=-5+8+2=5'))],
        '1 s efter kastet är bollen 5 m över marken.')


def u_2_1266(g):
    return en(
        [li(r'Kulan är vid starten när \(s(t)=0\)', mt(r'6t-t^2=0'), mt(r't(6-t)=0'), mt(r't=0\ \text{eller}\ t=6')),
         li(r'Symmetrilinjen ligger mitt mellan nollställena: \(t=\frac{t_1+t_2}{2}\)', mt(r't=\frac{0+6}{2}=3'),
            p('Där vänder kulan.')),
         li(r'Längst upp: \(s(3)\)', mt(r's(3)=6\cdot3-3^2'), mt(r'=18-9=9'))],
        '9 m upp på rampen.')


def u_2_1267(g):
    return en(
        [li(r'Avstamp och landning: \(h(x)=0\)', mt(r'x-0{,}25x^2=0'), mt(r'x(1-0{,}25x)=0'),
            mt(r'x=0\ \text{eller}\ x=4')),
         li(r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{0+4}{2}=2')),
         li(r'Högsta höjden \(h(2)\)', mt(r'h(2)=2-0{,}25\cdot4'), mt(r'=2-1=1'))],
        '1 dm.')


def u_2_1268(g):
    return en(
        [li(r'Höjden när nyckeln kastas: \(h(0)=1{,}2\)', p('Vi söker när höjden är 1,2 m igen.')),
         li(r'Lös \(h(t)=1{,}2\)', mt(r'-5t^2+10t+1{,}2=1{,}2'), mt(r'-5t^2+10t=0'), mt(r't(-5t+10)=0'),
            mt(r't=0\ \text{eller}\ t=2')),
         li(r'\(t=0\) är kastet', p('Nyckeln är på samma höjd igen vid den andra lösningen.'))],
        'Efter 2 s.', ledtrad=r'Räkna först ut höjden när \(t=0\). När har nyckeln samma höjd igen?')


def u_2_1269(g):
    return en(
        [li(r'Raketen landar när \(h(t)=0\): bryt ut \(t\)', mt(r'-4{,}9t^2+34{,}3t=0'), mt(r't(-4{,}9t+34{,}3)=0')),
         li('Nollproduktmetoden', mt(r't=0\ \text{eller}\ -4{,}9t+34{,}3=0'), mt(r't=\frac{34{,}3}{4{,}9}=7')),
         li(r'\(t=0\) är uppskjutningen', p('Raketen landar efter 7 s.'))],
        '7 s.', ledtrad=r'Vilken höjd har raketen när den landar? Bryt ut \(t\) ur uttrycket.')


def u_2_1270(g):
    return en(
        [li(r'Uppskjutning och landning: \(h(t)=0\)', mt(r'-5t^2+30t=0'), mt(r'-5t(t-6)=0'),
            mt(r't=0\ \text{eller}\ t=6')),
         li(r'Symmetrilinjen ligger mitt mellan nollställena: \(t=\frac{t_1+t_2}{2}\)', mt(r't=\frac{0+6}{2}=3')),
         li(r'Högsta höjden \(h(3)\)', mt(r'h(3)=-5\cdot9+30\cdot3'), mt(r'=-45+90=45'))],
        '45 m.')


def u_2_1271(g):
    return en(
        [li(r'Mira når vattnet när \(h(t)=0\)', mt(r'-5t^2+5t+10=0'), p(r'Dela med \(-5\).'), mt(r't^2-t-2=0')),
         li(PQT, p(r'Här är \(p=-1\) och \(q=-2\).'), mt(r't=\frac{1}{2}\pm\sqrt{\frac{1}{4}+2}'),
            mt(r't=\frac{1}{2}\pm\frac{3}{2}'), mt(r't=-1\ \text{eller}\ t=2')),
         li(r'Tiden räknas från hoppet, så \(t=-1\) passar inte', p('Mira når vattnet efter 2 s.'))],
        'Efter 2 s.', ledtrad=r'Sätt \(h(t)=0\) och dela med \(-5\) så att du kan använda pq-formeln.')


def u_2_1272(g):
    return en(
        [li(r'Samma höjd: \(a(t)=b(t)\)', mt(r'-5t^2+20t=-5t^2+15t+10')),
         li(r'Termen \(-5t^2\) finns i båda leden och tar ut varandra', mt(r'20t=15t+10'), mt(r'5t=10'), mt(r't=2')),
         li(r'Båda bollarnas höjd när \(t=2\)', mt(r'a(2)=-20+40=20'), mt(r'b(2)=-20+30+10=20'))],
        'Efter 2 s (båda är då 20 m upp).',
        ledtrad=r'Sätt uttrycken lika. Vad händer med \(t^2\)-termerna?')


def u_2_1273(g):
    return en(
        [li(r'Nollställena uttryckta med \(b\): bryt ut \(t\)', mt(r't(-5t+b)=0'),
            mt(r't=0\ \text{eller}\ t=\frac{b}{5}')),
         li(r'Symmetrilinjen ligger mitt mellan nollställena: \(t=\frac{t_1+t_2}{2}\)',
            mt(r't=\frac{0+\frac{b}{5}}{2}=\frac{b}{10}')),
         li('Toppen ska ligga vid 1,4 s', mt(r'\frac{b}{10}=1{,}4'), mt(r'b=14'),
            p(r'\(h(t)=-5t^2+14t\) har nollställena 0 och 2,8, och mitt emellan ligger 1,4.'))],
        r'\(b=14\)', ledtrad=r'Uttryck nollställena med \(b\). Var ligger toppen i förhållande till nollställena?')


def u_2_1274(g):
    return en(
        [li(r'Bollen är i korgens höjd när \(h(x)=3{,}05\)', mt(r'-0{,}1x^2+0{,}9x+2=3{,}05'),
            mt(r'-0{,}1x^2+0{,}9x-1{,}05=0'), p(r'Multiplicera med \(-10\).'), mt(r'x^2-9x+10{,}5=0')),
         li(PQX, p(r'Här är \(p=-9\) och \(q=10{,}5\).'), mt(r'x=4{,}5\pm\sqrt{20{,}25-10{,}5}'),
            mt(r'x=4{,}5\pm\sqrt{9{,}75}'), mt(r'x\approx1{,}38\ \text{eller}\ x\approx7{,}62')),
         li(r'Toppen ligger vid \(x=4{,}5\): bollen är på väg nedåt efter toppen',
            p(r'Vid \(x\approx1{,}38\) är bollen på väg uppåt. Den går ner i korgen vid \(x\approx7{,}62\).'))],
        r'\(\approx7{,}6\) m.',
        ledtrad=r'Lös \(h(x)=3{,}05\). Du får två lösningar. Vilken av dem är bollen på väg nedåt?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
