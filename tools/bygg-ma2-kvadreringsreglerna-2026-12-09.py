r"""Påfyllnad Ma2 kvadreringsreglerna (9 december 2026), omgång 22 i den löpande Ma2-påfyllnaden.

Området hade 49 kort, bara 2 på nivå 4. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): utveckla med första och andra kvadreringsregeln, huvudräkning som \(21^2\), \(99^2\) och \(48^2\), den glömda
mellantermen (flerval), mattans area, uttryck med två variabler, bråk och rötter, ekvationer där \(x^2\) tar ut varandra,
arean som ökar, \(x^2+y^2\) ur summa och produkt, bestämma \(a\) och \(b\), kvadratkomplettering, ram runt en tavla (figur),
produkt ur summa och differens, två heltal i följd med kvadratsumman 365 och \(\left(x-\frac1x\right)^2\). Ekvationen i nivå 5
löses med pq-formeln. Inga svar upprepar ett annat kort i området. Alla svar räknas om här.
Logg: agent/MA2_KVADRERINGSREGLERNA_2026-12-09.md.

  python tools/bygg-ma2-kvadreringsreglerna-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, INK, BLA  # noqa: E402

G = Omgang('kvadreringsreglerna', 1, K2ABC, 'ma2 kvadreringsreglerna 2026-12-09')
K = G.K
U, P = 'Utveckla med kvadreringsreglerna', 'Kvadreringsregler med parametrar och rötter'
K1 = r'Första kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)'
K2 = r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'


def UT(*a, svar, fmt='förenklat_polynom', kg=None, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat=fmt)
    if kg:
        q['kgInstruktion'] = kg
    return q


def t(x, y, s, size=15, anchor='middle', italic=False):
    st = ' font-style="italic"' if italic else ''
    return f'<text x="{x}" y="{y}" fill="{INK}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}"{st}>{s}</text>'


def fig_ram():
    b = [f'<rect x="60" y="20" width="200" height="200" fill="#e7d3b0" stroke="{INK}" stroke-width="2"/>',
         f'<rect x="85" y="45" width="150" height="150" fill="#dbe9f4" stroke="{BLA}" stroke-width="2"/>',
         t(160, 125, 'tavla', size=14),
         f'<line x1="85" y1="234" x2="235" y2="234" stroke="{INK}" stroke-width="1"/>',
         f'<line x1="85" y1="228" x2="85" y2="240" stroke="{INK}" stroke-width="1"/>',
         f'<line x1="235" y1="228" x2="235" y2="240" stroke="{INK}" stroke-width="1"/>',
         f'<line x1="260" y1="228" x2="260" y2="240" stroke="{INK}" stroke-width="1"/>',
         f'<line x1="235" y1="234" x2="260" y2="234" stroke="{INK}" stroke-width="1"/>',
         t(160, 254, 'x dm'), t(266, 255, '1 dm', size=13, anchor='start')]
    return svg(320, 264, ''.join(b), 'En kvadratisk tavla med sidan x dm och en ram som är 1 dm bred runt om.')


def bygg():
    # ================================================================== nivå 1
    UT(U, 1, p(r'Skriv \((x+9)^2\) utan parenteser.'),
       [li(K1 + r' med \(a=x\) och \(b=9\)', mt(r'(x+9)^2=x^2+2\cdot x\cdot9+9^2')),
        li('Beräkna termerna', mt(r'x^2+18x+81'))],
       r'\(x^2+18x+81\)', 'Glöm inte mellantermen: två gånger produkten av termerna.', svar='x^2+18x+81')

    UT(U, 1, p(r'Utveckla \((a-4)^2\) med andra kvadreringsregeln.'),
       [li(K2 + r' med \(b=4\)', mt(r'(a-4)^2=a^2-2\cdot a\cdot4+4^2')),
        li('Beräkna termerna', mt(r'a^2-8a+16'))],
       r'\(a^2-8a+16\)', 'Mellantermen får minustecken, men den sista termen är en kvadrat och blir positiv.', svar='a^2-8a+16')

    UT(U, 1, p(r'Använd första kvadreringsregeln och utveckla \((2x+1)^2\).'),
       [li(K1 + r' med \(a=2x\) och \(b=1\)', mt(r'(2x+1)^2=(2x)^2+2\cdot2x\cdot1+1^2')),
        li(r'\((2x)^2=4x^2\)', mt(r'4x^2+4x+1'))],
       r'\(4x^2+4x+1\)', r'Kvadrera hela termen \(2x\), inte bara \(x\).', svar='4x^2+4x+1')

    UT(U, 1, p(r'Utveckla \((5-y)^2\) och ordna termerna med \(y^2\)-termen först.'),
       [li(K2 + r' med \(a=5\) och \(b=y\)', mt(r'(5-y)^2=25-10y+y^2')),
        li('Ordna termerna', mt(r'y^2-10y+25'))],
       r'\(y^2-10y+25\)', r'Här är \(a=5\) och \(b=y\). Vad blir \(2ab\)?', svar='y^2-10y+25')

    K(P, 1, p(r'Skriv 21 som \(20+1\) och räkna ut \(21^2\) i huvudet.'),
      [li(K1, mt(r'(20+1)^2=20^2+2\cdot20\cdot1+1^2')),
       li('Lägg ihop', mt(r'400+40+1=441'))],
      r'\(21^2=441\)', 'Använd första kvadreringsregeln på 20 + 1.', 441, mr=False)

    K(P, 1, p(r'Hur mycket är \(99^2\)? Tänk på 99 som \(100-1\).'),
      [li(K2, mt(r'(100-1)^2=100^2-2\cdot100\cdot1+1^2')),
       li('Räkna', mt(r'10\,000-200+1=9\,801'))],
      r'\(99^2=9\,801\)', 'Använd andra kvadreringsregeln på 100 − 1.', 9801, mr=False)

    r = r'\(12x\)'
    K(U, 1, p(r'Elsa skriver \((x+6)^2=x^2+36\). Vilken term har hon glömt?'),
      [li(K1 + r' med \(a=x\) och \(b=6\)', mt(r'(x+6)^2=x^2+2\cdot x\cdot6+36')),
       li(r'Mellantermen är \(2\cdot x\cdot6=12x\)', mt(r'(x+6)^2=x^2+12x+36'))],
      r'Hon har glömt mellantermen \(12x\).', r'Vilken term ger \(2ab\) i kvadreringsregeln?', r, fmt='text', mr=False, formaga=('begrepp',),
      alt=[(r'\(6x\)', r'Mellantermen är \(2ab\), och det är två gånger \(6x\).'),
           (r, None),
           (r'\(36x\)', r'Talet 36 är \(6^2\). Mellantermen är \(2\cdot x\cdot6\).'),
           (r'\(2x\)', r'Glöm inte att multiplicera med 6: \(2\cdot x\cdot6=12x\).')])

    UT(U, 1, p(r'En kvadratisk matta har sidan \(x+2\) meter. Skriv mattans area som ett polynom.'),
       [li(r'Kvadratens area: \(A=s^2\)', mt(r'A=(x+2)^2')),
        li(K1, mt(r'x^2+4x+4'))],
       r'Arean är \(x^2+4x+4\) m².', 'Arean av en kvadrat är sidan i kvadrat.', svar='x^2+4x+4',
       formaga=('procedur', 'modellering'))

    K(P, 1, p(r'Vilken konstantterm får du när du utvecklar \((x-7)^2\)?'),
      [li(K2, mt(r'(x-7)^2=x^2-14x+49')),
       li(r'Konstanttermen är \(b^2=7^2\)', mt(r'49'))],
      r'Konstanttermen är 49.', 'Konstanttermen är den term som saknar x. Vad blir 7 i kvadrat?', 49, mr=False)

    UT(U, 1, p(r'Utveckla \((x-10)^2\).'),
       [li(K2 + r' med \(b=10\)', mt(r'(x-10)^2=x^2-2\cdot x\cdot10+100')),
        li('Beräkna termerna', mt(r'x^2-20x+100'))],
       r'\(x^2-20x+100\)', 'Vilket tecken får mellantermen i andra kvadreringsregeln? Vad blir 10 i kvadrat?', svar='x^2-20x+100')

    UT(U, 1, p(r'Utveckla \((4+x)^2\) och skriv svaret med \(x^2\)-termen först.'),
       [li(K1 + r' med \(a=4\) och \(b=x\)', mt(r'(4+x)^2=16+8x+x^2')),
        li('Ordna termerna', mt(r'x^2+8x+16'))],
       r'\(x^2+8x+16\)', 'Ordningen i parentesen spelar ingen roll för resultatet. Använd första kvadreringsregeln.', svar='x^2+8x+16')

    UT(U, 1, p(r'Utveckla \((3a+1)^2\).'),
       [li(K1 + r' med första termen \(3a\)', mt(r'(3a+1)^2=(3a)^2+2\cdot3a\cdot1+1^2')),
        li(r'\((3a)^2=9a^2\)', mt(r'9a^2+6a+1'))],
       r'\(9a^2+6a+1\)', r'Vad blir \((3a)^2\)? Glöm inte mellantermen.', svar='9a^2+6a+1')

    # ================================================================== nivå 2
    UT(U, 2, p(r'Utveckla \(\left(x+\frac12\right)^2\).'),
       [li(K1 + r' med \(b=\frac12\)', mt(r'x^2+2\cdot x\cdot\frac12+\left(\frac12\right)^2')),
        li(r'\(2\cdot\frac12=1\) och \(\left(\frac12\right)^2=\frac14\)', mt(r'x^2+x+\frac14'))],
       r'\(x^2+x+\frac14\)', r'Vad blir \(2\cdot\frac12\)? Vad blir \(\frac12\) i kvadrat?', svar='x^2+x+1/4')

    UT(U, 2, p(r'Utveckla \((2x-3y)^2\).'),
       [li(K2 + r' med \(a=2x\) och \(b=3y\)', mt(r'(2x)^2-2\cdot2x\cdot3y+(3y)^2')),
        li('Beräkna termerna', mt(r'4x^2-12xy+9y^2'))],
       r'\(4x^2-12xy+9y^2\)', r'Båda termerna har en koefficient. Kvadrera hela \(2x\) och hela \(3y\).', svar='4x^2-12xy+9y^2')

    UT(P, 2, p(r'Förenkla \((x+3)^2-x^2\).'),
       [li(K1, mt(r'(x+3)^2=x^2+6x+9')),
        li(r'\(x^2\) och \(-x^2\) tar ut varandra', mt(r'x^2+6x+9-x^2=6x+9'))],
       r'\(6x+9\)', 'Utveckla kvadraten först. Vad händer med x²-termerna?', svar='6x+9')

    UT(P, 2, p(r'Förenkla \((x-1)^2+(x+1)^2\).'),
       [li(K2 + ' och ' + K1[0].lower() + K1[1:], al(r'(x-1)^2=x^2-2x+1', r'(x+1)^2=x^2+2x+1')),
        li(r'Lägg ihop. \(-2x\) och \(2x\) tar ut varandra', mt(r'2x^2+2'))],
       r'\(2x^2+2\)', 'Utveckla båda kvadraterna. Vilka termer tar ut varandra?', svar='2x^2+2')

    K(P, 2, p(r'Lös ekvationen \((x-2)^2=x^2-16\).'),
      [li(K2, mt(r'x^2-4x+4=x^2-16')),
       li(r'\(x^2\) finns i båda leden och tar ut varandra', al(r'-4x+4=-16', r'-4x=-20')),
       li(r'Dela med \(-4\)', mt(r'x=5'))],
      r'\(x=5\)', 'Utveckla vänsterledet. Vad händer med x² när du jämför leden?', 5, mr=False)
    assert (5 - 2) ** 2 == 5 ** 2 - 16

    UT(P, 2, p(r'Utveckla och förenkla \(\left(\sqrt5-1\right)^2\).'),
       [li(K2 + r' med \(a=\sqrt5\)', mt(r'\left(\sqrt5\right)^2-2\cdot\sqrt5\cdot1+1^2')),
        li(r'\(\left(\sqrt5\right)^2=5\)', mt(r'5-2\sqrt5+1=6-2\sqrt5'))],
       r'\(6-2\sqrt5\)', r'Vad blir \(\sqrt5\) gånger \(\sqrt5\)? Mellantermen innehåller fortfarande en rot.', svar='6-2*sqrt(5)', fmt='uttryck')
    assert abs((math.sqrt(5) - 1) ** 2 - (6 - 2 * math.sqrt(5))) < 1e-12

    UT(U, 2, p(r'Utveckla och förenkla \(2(x+4)^2\).'),
       [li(K1 + '. Utveckla kvadraten först', mt(r'(x+4)^2=x^2+8x+16')),
        li('Multiplicera varje term med 2', mt(r'2\left(x^2+8x+16\right)=2x^2+16x+32'))],
       r'\(2x^2+16x+32\)', 'Kvadrera först, multiplicera med 2 sedan. Talet 2 ska inte in i kvadraten.', svar='2x^2+16x+32')

    K(P, 2, p(r'Beräkna \(48^2\) utan räknare med hjälp av en kvadreringsregel.'),
      [li(K2 + r'. Skriv \(48=50-2\)', mt(r'(50-2)^2=50^2-2\cdot50\cdot2+2^2')),
       li('Räkna', mt(r'2\,500-200+4=2\,304'))],
      r'\(48^2=2\,304\)', 'Vilket jämnt tal ligger nära 48? Skriv 48 som en skillnad.', 2304, mr=False)

    UT(P, 2, p(r'En kvadrat har sidan \(x\) cm. Sidan ökas med 5 cm. Hur mycket ökar arean?'),
       [li(r'Ny area minus gammal area. Kvadratens area: \(A=s^2\)', mt(r'(x+5)^2-x^2')),
        li(K1, mt(r'x^2+10x+25-x^2=10x+25'))],
       r'Arean ökar med \(10x+25\) cm².', 'Teckna den nya arean och den gamla. Subtrahera.', svar='10x+25', formaga=('procedur', 'modellering'))

    UT(U, 2, p(r'Utveckla \(\left(x^2+3\right)^2\).'),
       [li(K1 + r' med \(a=x^2\)', mt(r'\left(x^2\right)^2+2\cdot x^2\cdot3+3^2')),
        li(r'\(\left(x^2\right)^2=x^4\)', mt(r'x^4+6x^2+9'))],
       r'\(x^4+6x^2+9\)', r'Den första termen är \(x^2\). Vad blir \(x^2\) i kvadrat?', svar='x^4+6x^2+9')

    # ================================================================== nivå 3
    q = K(P, 3, p(r'Bestäm konstanterna \(a\) och \(b\), där \(a\gt0\), så att \[(ax+b)^2=9x^2-24x+16\] gäller för alla \(x\).'),
          [li(K1, mt(r'(ax+b)^2=a^2x^2+2abx+b^2')),
           li(r'Jämför \(x^2\)-termerna: \(a^2=9\)', mt(r'a=3\quad(a\gt0)')),
           li(r'Jämför \(x\)-termerna: \(2ab=-24\)', al(r'6b=-24', r'b=-4')),
           li(r'Kontroll av konstanttermen: \(b^2=16\)', p('Det stämmer.'))],
          r'\(a=3\) och \(b=-4\)', r'Utveckla vänsterledet och jämför koefficienterna en i taget. Börja med \(x^2\)-termen.', [3, -4],
          mr=False, formaga=('procedur', 'begrepp'))
    ordnad(q, [3, -4], ['a', 'b'])

    K(P, 3, p(r'För två tal gäller att summan är 9 och produkten är 14. Beräkna summan av talens kvadrater utan att bestämma talen.'),
      [li(r'Kalla talen \(x\) och \(y\). ' + K1, mt(r'(x+y)^2=x^2+2xy+y^2')),
       li(r'Lös ut \(x^2+y^2\)', mt(r'x^2+y^2=(x+y)^2-2xy')),
       li('Sätt in', mt(r'9^2-2\cdot14=81-28=53'))],
      r'Summan av kvadraterna är 53.', 'Vilken kvadreringsregel innehåller både x + y, xy och x² + y²?', 53, mr=False,
      formaga=('problemlösning', 'begrepp'))
    assert 7 ** 2 + 2 ** 2 == 53

    K(P, 3, p(r'Lös ekvationen \((x+5)^2-(x-3)^2=80\).'),
      [li(K1 + ' och ' + K2[0].lower() + K2[1:], al(r'(x+5)^2=x^2+10x+25', r'(x-3)^2=x^2-6x+9')),
       li('Subtrahera. Minustecknet byter tecken på varje term', mt(r'x^2+10x+25-x^2+6x-9=16x+16')),
       li(r'Lös \(16x+16=80\)', mt(r'x=4'))],
      r'\(x=4\)', 'Utveckla båda kvadraterna. Sätt den andra inom parentes innan du subtraherar.', 4, mr=False)
    assert (4 + 5) ** 2 - (4 - 3) ** 2 == 80

    UT(P, 3, p(r'Utveckla och förenkla \(\left(\sqrt7+\sqrt3\right)^2\).'),
       [li(K1, mt(r'\left(\sqrt7\right)^2+2\sqrt7\sqrt3+\left(\sqrt3\right)^2')),
        li(r'\(\sqrt7\cdot\sqrt3=\sqrt{21}\)', mt(r'7+2\sqrt{21}+3=10+2\sqrt{21}'))],
       r'\(10+2\sqrt{21}\)', r'Vad blir \(\sqrt7\cdot\sqrt3\)? Lägg ihop de termer som saknar rot.', svar='10+2*sqrt(21)', fmt='uttryck')
    assert abs((math.sqrt(7) + math.sqrt(3)) ** 2 - (10 + 2 * math.sqrt(21))) < 1e-12

    K(P, 3, p(r'En kvadratisk tomt har sidan \(s\) meter. En annan kvadratisk tomt har sidan \(s+4\) meter. Den större tomten är '
              r'120 m² större än den mindre. Bestäm \(s\).'),
      [li(r'Skillnaden i area. Kvadratens area: \(A=s^2\)', mt(r'(s+4)^2-s^2=120')),
       li(K1, al(r's^2+8s+16-s^2=120', r'8s+16=120')),
       li(r'Lös ut \(s\)', mt(r's=13'))],
      r'\(s=13\) m', 'Teckna areaskillnaden och utveckla. Vad händer med s²?', 13, enhet='m', mr=False,
      formaga=('procedur', 'modellering'))
    assert 17 ** 2 - 13 ** 2 == 120

    # ================================================================== nivå 4
    K(P, 4, p('Två tal har summan 11 och differensen 5. Bestäm talens produkt med hjälp av kvadreringsreglerna, utan att bestämma talen.'),
      [li(K1 + ' och ' + K2[0].lower() + K2[1:], al(r'(a+b)^2=a^2+2ab+b^2', r'(a-b)^2=a^2-2ab+b^2')),
       li('Subtrahera', mt(r'(a+b)^2-(a-b)^2=4ab')),
       li('Sätt in summan och differensen', al(r'11^2-5^2=4ab', r'96=4ab\quad\Rightarrow\quad ab=24'))],
      'Produkten är 24.', r'Vad blir \((a+b)^2-(a-b)^2\) när du utvecklar?', 24, mr=False, formaga=('problemlösning', 'resonemang'))
    assert 8 * 3 == 24 and 8 + 3 == 11 and 8 - 3 == 5

    q = K(P, 4, p(r'Bestäm konstanterna \(a\) och \(b\) så att \[(x+a)^2+b=x^2-6x+14\] gäller för alla \(x\).'),
          [li(K1, mt(r'(x+a)^2+b=x^2+2ax+a^2+b')),
           li(r'Jämför \(x\)-termerna: \(2a=-6\)', mt(r'a=-3')),
           li(r'Jämför konstanttermerna: \(a^2+b=14\)', al(r'9+b=14', r'b=5')),
           li(r'Kontroll: \((x-3)^2+5=x^2-6x+9+5\)', mt(r'x^2-6x+14'))],
          r'\(a=-3\) och \(b=5\)', r'Utveckla vänsterledet. Vilken koefficient bestämmer \(a\)?', [-3, 5], mr=False,
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [-3, 5], ['a', 'b'])

    K(P, 4, p(r'En kvadratisk tavla har sidan \(x\) dm. Runt tavlan sitter en ram som är 1 dm bred. Ramens area är 32 dm². Bestäm \(x\).')
      + fig_ram(),
      [li(r'Hela kvadratens sida är \(x+2\). Ramens area är hela arean minus tavlans', mt(r'(x+2)^2-x^2=32')),
       li(K1, al(r'x^2+4x+4-x^2=32', r'4x+4=32')),
       li(r'Lös ut \(x\)', mt(r'x=7'))],
      r'\(x=7\) dm', 'Ramen är 1 dm på båda sidor. Hur lång är hela kvadratens sida?', 7, enhet='dm', mr=False,
      formaga=('modellering', 'problemlösning'))
    assert 9 ** 2 - 7 ** 2 == 32

    # ================================================================== nivå 5
    q = K(P, 5, p('Summan av kvadraterna av två på varandra följande positiva heltal är 365. Vilka är talen?'),
          [li(r'Kalla talen \(n\) och \(n+1\). ' + K1, al(r'n^2+(n+1)^2=365', r'2n^2+2n+1=365')),
           li(r'Dela med 2 och skriv på normalform', mt(r'n^2+n-182=0')),
           li(PQ, mt(r'n=-0{,}5\pm\sqrt{0{,}25+182}=-0{,}5\pm13{,}5')),
           li(r'Talen ska vara positiva, så \(n=13\)', mt(r'13^2+14^2=169+196=365'))],
          'Talen är 13 och 14.', r'Kalla det minsta talet \(n\). Teckna kvadratsumman och använd första kvadreringsregeln.', [13, 14],
          mr=False, formaga=('problemlösning', 'modellering'))
    ordnad(q, [13, 14], ['minsta talet', 'största talet'])
    assert 13 ** 2 + 14 ** 2 == 365

    K(P, 5, p(r'Det gäller att \(x+\dfrac1x=4\). Vad är då \(\left(x-\dfrac1x\right)^2\)?'),
      [li(K2, mt(r'\left(x-\frac1x\right)^2=x^2-2+\frac1{x^2}')),
       li(K1, mt(r'\left(x+\frac1x\right)^2=x^2+2+\frac1{x^2}')),
       li('Skillnaden mellan kvadraterna är 4', mt(r'\left(x-\frac1x\right)^2=\left(x+\frac1x\right)^2-4=16-4=12'))],
      r'\(\left(x-\frac1x\right)^2=12\)', r'Utveckla båda kvadraterna. Vad blir \(2\cdot x\cdot\frac1x\)?', 12, mr=False,
      formaga=('problemlösning', 'resonemang'))
    x = 2 + math.sqrt(3)
    assert abs(x + 1 / x - 4) < 1e-12 and abs((x - 1 / x) ** 2 - 12) < 1e-9
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
