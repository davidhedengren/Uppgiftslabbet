"""Påfyllnad Ma3c algebra_polynom (7 december 2026), omgång 5 i den löpande Ma3c-påfyllnaden.

Området hade 21 kort på nivå 1–2, de flesta ”Förenkla uttrycket:” med kolon, och åtta mängdträningskort på nivå 3
(1.1004–1.1011, står kvar). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4):
begrepp (gradtal, koefficient, konstantterm, vad som är ett polynom), polynomvärden i sammanhang (taxi, vinst),
kvadrerings- och konjugatregeln, felsökning, areor och volymer i figurer och okända koefficienter.

  Förenkla, utveckla och räkna med potenser 16    Polynom i figurer och begrepp 16

Alla svar räknas om här. Logg: agent/MA3_ALGEBRA_POLYNOM_2026-12-07.md.

  python tools/bygg-ma3-algebra-polynom-2026-12-07.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
spec2 = importlib.util.spec_from_file_location('pf', HERE / 'bygg-ma3-polynomfunktioner-2026-12-07.py')
PF = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(PF)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD, GRA, GRON, INK, tt, linje, polygon  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 algebra_polynom 2026-12-07'
OMR = 'algebra_polynom'
K3 = ['1b', '1c']
FF, FB = 'Förenkla, utveckla och räkna med potenser', 'Polynom i figurer och begrepp'
KVA = r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)'
KVS = r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)'
KON = r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)'


def rekt(w, h, bred, hog, label, hal=None, fyll='#e8f1fa', W=360, H_=230):
    """Rektangel w × h pixlar med måtten bred (under) och hog (vänster). hal = (hw, hh, text) ritas i övre högra hörnet."""
    x0, y0 = 70, 30
    s = [polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=fyll, stroke=INK, w=2.2)]
    if hal:
        hw, hh, txt = hal
        s.append(polygon([(x0 + w - hw, y0), (x0 + w, y0), (x0 + w, y0 + hh), (x0 + w - hw, y0 + hh)], fill='#ffffff', stroke=INK, w=2))
        s.append(tt(x0 + w - hw / 2, y0 + hh / 2 + 5, txt, 14, 'middle', ORA, True, True))
    s.append(tt(x0 + w / 2, y0 + h + 24, bred, 15, 'middle', BLA, True, True))
    s.append(tt(x0 - 10, y0 + h / 2 + 5, hog, 15, 'end', BLA, True, True))
    return H.svg(W, H_, ''.join(s), label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, 1, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def KU(fam, tn, t, steg, svar, led, uttr, **kw):
        q = K(fam, tn, t, steg, svar, led, uttr, **kw)
        PF.uttryck(q, uttr)
        return q

    # ================================================================== nivå 1
    K(FB, 1, p(r'För polynomet \(p\) gäller att \(p(x)=4x^3-2x+7\).') + p('Vilket gradtal har polynomet?'),
      [li(r'Gradtalet är den högsta exponenten: \(4x^3\)', p('Termen med högst exponent är 4x³. Exponenten är 3.')),
       li('Övriga termer har lägre grad', p('−2x har graden 1 och 7 har graden 0.'))],
      'Polynomet har gradtalet 3.', 'Leta efter den term där x har störst exponent.', 3, formaga=('begrepp',))

    K(FB, 1, p(r'För polynomet \(p\) gäller att \(p(x)=5x^2-3x-8\).') + p('Vilken är polynomets konstantterm?'),
      [li('Konstanttermen saknar x', p(r'Termerna är \(5x^2\), \(-3x\) och \(-8\). Bara \(-8\) saknar x.')),
       li(r'Konstanttermen är \(p(0)\)', mt(r'p(0)=5\cdot0^2-3\cdot0-8=-8'))],
      'Konstanttermen är −8.', 'Vilken term innehåller inget x? Tänk på tecknet framför.', -8, formaga=('begrepp',))

    r3 = r'\(\frac{2}{x}+1\)'
    K(FB, 1, p('Vilket av uttrycken är inte ett polynom?'),
      [li(r'Ett polynom har bara termer av typen \(ax^n\) där \(n=0,1,2,\ldots\)', p('Exponenterna ska vara icke-negativa heltal.')),
       li(r'\(\frac{2}{x}=2x^{-1}\) har en negativ exponent', p('Därför är 2/x + 1 inte ett polynom. Konstanten 7 är ett polynom av grad 0.'))],
      r3, 'Kan alla termer skrivas som ett tal gånger x upphöjt till ett heltal som är 0 eller större?', r3, formaga=('begrepp',),
      alt=[(r'\(x^2+1\)', 'Båda termerna har exponenter 2 och 0, så det är ett polynom.'), (r3, None),
           (r'\(3x-\sqrt2\)', r'\(\sqrt2\) är bara en konstant. Uttrycket är ett polynom av grad 1.'),
           (r'\(7\)', 'En konstant är ett polynom av grad 0.')])

    K(FB, 1, p(r'För polynomet \(p\) gäller att \(p(x)=x^2-4x+1\).') + p(r'Beräkna \(p(3)\).'),
      [li(r'Ersätt x med 3: \(p(3)=3^2-4\cdot3+1\)', mt(r'p(3)=9-12+1=-2')),
       li('Kontroll av räkneordningen', p('Potensen och multiplikationen räknas före additionen och subtraktionen.'))],
      r'\(p(3)=-2\)', 'Sätt in 3 överallt där det står x.', -2)

    KU(FF, 1, p(r'Förenkla \((3x^2+2x)-(x^2-5x)\).'),
       [li(r'Minustecknet framför parentesen byter tecken: \(-(x^2-5x)=-x^2+5x\)', mt(r'3x^2+2x-x^2+5x')),
        li(r'Samla termer av samma slag: \(3x^2-x^2=2x^2\) och \(2x+5x=7x\)', mt(r'2x^2+7x'))],
       r'\(2x^2+7x\)', 'Vad händer med tecknen när du tar bort en parentes med minus framför?', '2x^2+7x')

    KU(FB, 1, p(r'En rektangel har sidorna \(x\) cm och \(x+5\) cm.')
       + rekt(240, 110, 'x + 5', 'x', 'Rektangel med bredden x + 5 och höjden x')
       + p('Skriv rektangelns area i cm² som ett polynom utan parenteser.'),
       [li(r'Arean är bredd gånger höjd: \(A=x(x+5)\)', p('Multiplicera x med båda termerna i parentesen.')),
        li(r'Multiplicera in: \(x\cdot x+x\cdot5\)', mt(r'A=x^2+5x'))],
       r'\(x^2+5x\)', 'Arean är bredd gånger höjd. Multiplicera in x i parentesen.', 'x^2+5x')

    KU(FF, 1, p(r'Multiplicera in och förenkla \(3x(2x-4)\).'),
       [li(r'Multiplicera \(3x\) med varje term: \(3x\cdot2x-3x\cdot4\)', mt(r'6x^2-12x')),
        li('Kontroll med x = 1', p(r'\(3\cdot1\cdot(2-4)=-6\) och \(6-12=-6\). Det stämmer.'))],
       r'\(6x^2-12x\)', 'Multiplicera 3x med båda termerna i parentesen.', '6x^2-12x')

    K(FB, 1, p(r'En taxiresa kostar \(K(x)=45+12x\) kronor, där \(x\) är antalet kilometer.') + p('Hur mycket kostar en resa på 10 km?'),
      [li(r'Sätt in \(x=10\): \(K(10)=45+12\cdot10\)', mt(r'K(10)=45+120=165')),
       li('Startavgift och kilometerpris', p('45 kr är startavgiften och 12 kr är priset per kilometer.'))],
      'Resan kostar 165 kr.', 'Ersätt x med 10 i uttrycket.', 165, enhet='kr')

    K(FF, 1, p(r'Utveckla \((x+5)(x+2)\).') + p(r'Vilken koefficient får \(x\)-termen?'),
      [li(r'Multiplicera varje term med varje term: \((x+5)(x+2)=x^2+2x+5x+10\)', mt(r'x^2+7x+10')),
       li('x-termen är 7x', p('Talet framför x är koefficienten, här 7.'))],
      'Koefficienten är 7.', 'Multiplicera ut parenteserna och samla x-termerna.', 7)

    K(FB, 1, p(r'Vilket gradtal har polynomet \((x^2+1)(x^3-2)\)?'),
      [li(r'Högsta termen i produkten: \(x^2\cdot x^3=x^5\)', p('Den högsta potensen fås när de högsta termerna i parenteserna multipliceras.')),
       li('Hela produkten som kontroll', mt(r'(x^2+1)(x^3-2)=x^5-2x^2+x^3-2'))],
      'Gradtalet är 5.', 'Vilken blir den högsta potensen när parenteserna multipliceras?', 5, formaga=('begrepp',))

    KU(FF, 1, p(r'Utveckla \((x+6)^2\).'),
       [li(KVA, mt(r'(x+6)^2=x^2+2\cdot x\cdot6+6^2')),
        li(r'Dubbla produkten \(2\cdot x\cdot6=12x\) och kvadraten \(6^2=36\)', mt(r'x^2+12x+36'))],
       r'\(x^2+12x+36\)', 'Använd kvadreringsregeln. Glöm inte dubbla produkten.', 'x^2+12x+36')

    KU(FF, 1, p(r'Utveckla \((2x-3)(2x+3)\).'),
       [li(KON, mt(r'(2x-3)(2x+3)=(2x)^2-3^2')),
        li(r'\((2x)^2=4x^2\)', mt(r'4x^2-9'))],
       r'\(4x^2-9\)', 'Parenteserna har samma termer men olika tecken. Vilken regel passar?', '4x^2-9')

    # ================================================================== nivå 2
    KU(FF, 2, p(r'Förenkla \(x(x+2)-(x-1)(x+1)\) så långt som möjligt.'),
       [li(r'Multiplicera in och använd ' + KON, mt(r'x^2+2x-(x^2-1)')),
        li(r'Minustecknet byter tecken på båda termerna: \(x^2+2x-x^2+1\)', mt(r'2x+1'))],
       r'\(2x+1\)', 'Använd konjugatregeln på den andra produkten och sätt den inom parentes innan du subtraherar.', '2x+1')

    KU(FB, 2, p(r'En kvadrat med sidan \(x+3\) har ett kvadratiskt hål med sidan 3 i ett hörn.')
       + rekt(170, 170, 'x + 3', 'x + 3', 'Kvadrat med sidan x + 3 och ett kvadratiskt hål med sidan 3 i övre högra hörnet', hal=(60, 60, '3'), H_=250, W=320)
       + p('Skriv arean av den färgade delen som ett polynom utan parenteser.'),
       [li(r'Hela kvadraten minus hålet: \(A=(x+3)^2-3^2\)', p('Hålet är en kvadrat med arean 9.')),
        li(KVA, al(r'A=x^2+6x+9-9', r'A=x^2+6x'))],
       r'\(x^2+6x\)', 'Räkna ut hela kvadratens area och dra bort hålet.', 'x^2+6x')

    K(FB, 2, p(r'För polynomet \(p\) gäller att \(p(x)=x^3+ax-4\), där \(a\) är en konstant. Man vet att \(p(2)=6\).')
      + p(r'Bestäm \(a\).'),
      [li(r'Sätt in \(x=2\): \(p(2)=2^3+2a-4\)', mt(r'p(2)=4+2a')),
       li(r'Lös ekvationen \(4+2a=6\)', mt(r'2a=2\quad\Rightarrow\quad a=1'))],
      r'\(a=1\)', 'Sätt in x = 2 i polynomet och sätt resultatet lika med 6.', 1)

    KU(FB, 2, p(r'En låda har formen av ett rätblock med kanterna \(x\), \(x+1\) och \(x+2\) dm.') + p('Skriv lådans volym i dm³ som ett polynom utan parenteser.'),
       [li(r'Volymen är längd · bredd · höjd: \(V=x(x+1)(x+2)\)', p('Multiplicera två parenteser först.')),
        li(r'\((x+1)(x+2)=x^2+3x+2\)', al(r'V=x(x^2+3x+2)', r'V=x^3+3x^2+2x'))],
       r'\(x^3+3x^2+2x\)', 'Multiplicera ihop de två parenteserna först och multiplicera sedan med x.', 'x^3+3x^2+2x')

    r17 = 'Hon har glömt termen 8x.'
    K(FF, 2, p(r'Lina skriver \((x+4)^2=x^2+16\).') + p('Vilket fel har Lina gjort?'),
      [li(KVA, mt(r'(x+4)^2=x^2+2\cdot x\cdot4+4^2=x^2+8x+16')),
       li(r'Kontroll med \(x=1\)', p(r'\((1+4)^2=25\) men \(1^2+16=17\). Linas svar stämmer inte.'))],
      r17, 'Jämför med kvadreringsregeln. Hur många termer ska det bli?', r17, formaga=('begrepp', 'resonemang'),
      alt=[('Hon skulle ha skrivit x² + 4².', 'Det är samma sak som x² + 16 och lika fel.'), (r17, None),
           ('Hon har räknat rätt.', 'Med x = 1 blir vänsterledet 25 och högerledet 17.'),
           ('Hon skulle ha skrivit x² − 16.', 'Det är konjugatregeln, som gäller (x + 4)(x − 4).')])

    KU(FF, 2, p(r'För polynomet \(p\) gäller att \(p(x)=2x^2-3x\).') + p(r'Bestäm \(p(x+1)\) och förenkla.'),
       [li(r'Ersätt x med \(x+1\): \(p(x+1)=2(x+1)^2-3(x+1)\)', p('Varje x byts mot hela parentesen.')),
        li(KVA, al(r'2(x^2+2x+1)-3x-3', r'2x^2+4x+2-3x-3=2x^2+x-1'))],
       r'\(2x^2+x-1\)', 'Byt ut varje x mot (x + 1). Glöm inte parenteserna.', '2x^2+x-1', formaga=('procedur', 'begrepp'))

    KU(FB, 2, p(r'En rektangel har sidorna \(2x+1\) och \(x-3\), där \(x\gt3\).')
       + rekt(250, 100, '2x + 1', 'x − 3', 'Rektangel med bredden 2x + 1 och höjden x − 3')
       + p('Skriv rektangelns omkrets som ett förenklat polynom.'),
       [li(r'Omkretsen är två bredder och två höjder: \(O=2(2x+1)+2(x-3)\)', p('Alla fyra sidor räknas med.')),
        li('Multiplicera in och samla termerna', al(r'O=4x+2+2x-6', r'O=6x-4'))],
       r'\(6x-4\)', 'Omkretsen är summan av alla fyra sidor.', '6x-4')

    K(FF, 2, p(r'Produkten \((x^2+2x-1)(x+3)\) ska utvecklas.') + p(r'Vilken koefficient får \(x^2\)-termen?'),
      [li(r'\(x^2\)-termerna: \(x^2\cdot3\) och \(2x\cdot x\)', p('Bara de produkter där exponenterna tillsammans blir 2 behövs.')),
       li('Lägg ihop de två x²-termerna', mt(r'3x^2+2x^2=5x^2'))],
      'Koefficienten är 5.', 'Du behöver inte utveckla allt. Vilka par av termer ger x²?', 5, formaga=('procedur', 'begrepp'))

    q21 = K(FB, 2, p(r'För polynomet \(p\) gäller att \(p(x)=(2x-1)^3\).') + p(r'Bestäm polynomets gradtal och koefficienten framför \(x^3\).'),
            [li(r'Högsta termen: \((2x)^3=8x^3\)', p('Den högsta termen kommer från 2x · 2x · 2x.')),
             li('Den högsta termen ger både gradtal och koefficient', p('Gradtalet är 3 och koefficienten framför x³ är 8.'))],
            'Gradtalet är 3 och koefficienten är 8.', 'Du behöver inte utveckla allt. Vilken term får högst exponent?', [3, 8], formaga=('begrepp',))
    PF.ordnad(q21, [3, 8], ['Gradtal', 'Koefficient framför x³'])

    K(FF, 2, p(r'Utveckla och förenkla \((x+5)^2-x(x+10)\).') + p('Vilket tal blir kvar?'),
      [li(KVA, mt(r'(x+5)^2=x^2+10x+25')),
       li(r'Subtrahera \(x(x+10)=x^2+10x\)', mt(r'x^2+10x+25-x^2-10x=25'))],
      'Det blir 25 kvar, oavsett vad x är.', 'Utveckla båda delarna. Vad händer med x-termerna?', 25)

    K(FB, 2, p(r'Ett företags vinst är \(V(x)=-2x^2+40x-50\) tusen kronor när företaget säljer \(x\) hundra produkter.')
      + p('Hur stor är vinsten när företaget säljer 500 produkter?'),
      [li(r'500 produkter betyder \(x=5\)', p('x räknas i hundratal.')),
       li(r'Sätt in: \(V(5)=-2\cdot5^2+40\cdot5-50\)', mt(r'V(5)=-50+200-50=100'))],
      'Vinsten är 100 000 kr.', 'Vad blir x när företaget säljer 500 produkter? x räknas i hundratal.',
      100, enhet='tusen kronor', kg='Svara i tusen kronor.')

    # ================================================================== nivå 3
    K(FF, 3, p(r'Bestäm talet \(a\) så att \((x+a)(x-2)=x^2+3x-10\) för alla \(x\).'),
      [li(r'Utveckla vänsterledet: \((x+a)(x-2)=x^2+(a-2)x-2a\)', p('Jämför koefficienterna med högerledet.')),
       li(r'Konstanttermen: \(-2a=-10\)', mt(r'a=5')),
       li(r'Kontroll av x-termen: \(a-2=3\)', p('Med a = 5 stämmer båda.'))],
      r'\(a=5\)', 'Utveckla vänsterledet och jämför termerna med högerledet.', 5, formaga=('procedur', 'problemlösning'))

    KU(FB, 3, p(r'Ett kvadratiskt land har sidan \(x\) m. Varje sida görs 3 m längre.')
       + rekt(180, 180, 'x + 3', 'x + 3', 'Kvadrat med sidan x + 3. Det gamla landet, en vit kvadrat med sidan x, ligger i övre högra hörnet. Ökningen är färgad.',
              hal=(130, 130, 'gamla landet'), fyll='#eaf5ec', W=330, H_=260)
       + p('Hur mycket ökar arean? Skriv ökningen som ett förenklat polynom.'),
       [li(r'Ny area minus gammal area: \((x+3)^2-x^2\)', p('Ökningen är skillnaden mellan areorna.')),
        li(KVA, al(r'x^2+6x+9-x^2', r'6x+9'))],
       r'Arean ökar med \(6x+9\) m².', 'Skriv den nya arean och dra bort den gamla.', '6x+9', formaga=('procedur', 'modellering'))

    KU(FF, 3, p(r'Tre heltal som följer på varandra är \(n-1\), \(n\) och \(n+1\).') + p(r'Förenkla \((n-1)n(n+1)-n^3\).'),
       [li(KON, mt(r'(n-1)(n+1)=n^2-1')),
        li(r'Multiplicera med n och subtrahera \(n^3\)', al(r'n(n^2-1)-n^3=n^3-n-n^3', r'=-n'))],
       r'\(-n\)', 'Multiplicera ihop (n − 1) och (n + 1) först. Vilken regel passar?', '-n', formaga=('procedur', 'resonemang'))

    KU(FF, 3, p(r'För polynomet \(p\) gäller att \(p(x)=x^2-3x\).') + p(r'Förenkla \(p(x+2)-p(x)\).'),
       [li(KVA, al(r'p(x+2)=(x+2)^2-3(x+2)', r'=x^2+4x+4-3x-6=x^2+x-2')),
        li(r'Subtrahera \(p(x)=x^2-3x\)', al(r'x^2+x-2-(x^2-3x)', r'=4x-2'))],
       r'\(4x-2\)', 'Bestäm p(x + 2) först. Sätt p(x) inom parentes när du subtraherar.', '4x-2', formaga=('procedur', 'begrepp'))

    q28 = K(FB, 3, p(r'För polynomet \(p\) gäller att \(p(x)=x^3+bx^2+cx\). Man vet att \(p(1)=0\) och \(p(2)=0\).') + p(r'Bestäm \(b\) och \(c\).'),
            [li(r'Två ekvationer: \(p(1)=1+b+c=0\) och \(p(2)=8+4b+2c=0\)', p('Dela den andra ekvationen med 2: 4 + 2b + c = 0.')),
             li('Subtrahera den första ekvationen', al(r'(4+2b+c)-(1+b+c)=0', r'3+b=0\quad\Rightarrow\quad b=-3', r'c=-1-b=2')),
             li('Kontroll med faktorform', p(r'\(p(x)=x^3-3x^2+2x=x(x-1)(x-2)\). Nollställena 1 och 2 stämmer.'))],
            r'\(b=-3\) och \(c=2\).', 'Sätt in x = 1 och x = 2. Du får ett ekvationssystem.', [-3, 2], formaga=('procedur', 'problemlösning'))
    PF.ordnad(q28, [-3, 2], ['b', 'c'])

    # ================================================================== nivå 4
    K(FF, 4, p(r'Bestäm det positiva talet \(k\) så att \((x+k)^2-(x-k)^2=24x\) för alla \(x\).'),
      [li(KVA + ' och ' + KVS.replace('Kvadreringsregeln: ', ''), al(r'(x+k)^2=x^2+2kx+k^2', r'(x-k)^2=x^2-2kx+k^2')),
       li('Termerna x² och k² tar ut varandra', mt(r'(x+k)^2-(x-k)^2=4kx')),
       li(r'Jämför: \(4k=24\)', mt(r'k=6'))],
      r'\(k=6\)', 'Utveckla båda kvadraterna. Vad blir kvar när du subtraherar?', 6, formaga=('procedur', 'problemlösning'))

    KU(FB, 4, p(r'Från en kvadratisk plåt med sidan 30 cm klipps lika stora kvadrater med sidan \(x\) cm bort i hörnen. Kanterna viks upp till en låda utan lock.')
       + p('Skriv lådans volym som ett polynom utan parenteser.'),
       [li(r'Lådans mått: botten \((30-2x)\) gånger \((30-2x)\), höjd \(x\)', mt(r'V=x(30-2x)^2')),
        li(KVS, mt(r'(30-2x)^2=900-120x+4x^2')),
        li('Multiplicera varje term med höjden x', mt(r'V=4x^3-120x^2+900x'))],
       r'\(V=4x^3-120x^2+900x\)', 'Hur lång blir bottnens sida när två hörnbitar klipps bort? Höjden är x.', '4x^3-120x^2+900x',
       formaga=('modellering', 'procedur'))

    K(FB, 4, p(r'För polynomet \(p\) gäller att \(p(x)=x^2+bx+c\). Man vet att \(p(1)=4\) och \(p(-1)=8\).') + p(r'Bestäm \(p(3)\).'),
      [li(r'Två ekvationer: \(1+b+c=4\) och \(1-b+c=8\)', p('Addera ekvationerna: 2 + 2c = 12, så c = 5.')),
       li('Sätt in c = 5 i den första ekvationen', mt(r'1+b+5=4\quad\Rightarrow\quad b=-2')),
       li(r'Beräkna \(p(3)\) med \(p(x)=x^2-2x+5\)', mt(r'p(3)=9-6+5=8'))],
      r'\(p(3)=8\)', 'Sätt in x = 1 och x = −1. Addera ekvationerna så försvinner b.', 8, formaga=('problemlösning', 'procedur'))

    K(FB, 4, p(r'En rektangel har sidorna \(2x+1\) och \(x+3\). Ur den klipps en kvadrat med sidan \(x+1\) bort.')
      + rekt(250, 140, '2x + 1', 'x + 3', 'Rektangel 2x + 1 gånger x + 3 med en kvadrat med sidan x + 1 bortklippt i övre högra hörnet',
             hal=(95, 95, 'x + 1'), H_=220)
      + p(r'Den kvarvarande arean är 26. Bestäm \(x\).'),
      [li('Kvarvarande area', al(r'A=(2x+1)(x+3)-(x+1)^2', r'=2x^2+7x+3-(x^2+2x+1)=x^2+5x+2')),
       li(r'pq-formeln för \(x^2+5x-24=0\)', al(r'x^2+5x+2=26', r'x=-2{,}5\pm\sqrt{6{,}25+24}=-2{,}5\pm5{,}5')),
       li(r'Bara \(x=3\) ger positiva sidor', p(r'\(x=-8\) ger negativa sidor och förkastas.'))],
      r'\(x=3\)', 'Skriv den kvarvarande arean som ett polynom och sätt det lika med 26.', 3, formaga=('problemlösning', 'modellering'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
