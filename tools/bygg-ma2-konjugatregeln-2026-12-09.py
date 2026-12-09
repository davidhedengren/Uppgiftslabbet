r"""Påfyllnad Ma2 konjugatregeln (9 december 2026), omgång 17 i den löpande Ma2-påfyllnaden.

Området hade 45 kort, bara 2 på nivå 4. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): utveckla och faktorisera med konjugatregeln, huvudräkning som 41 · 39 och 9,8 · 10,2, rektangelns area,
saknat tal, ekvationer med nollproduktmetoden, uttryck som först kräver utbrytning, skillnad mellan två kvadrater,
heltal i följd, platta med kvadratiskt hål (figur), \(x^4-81\), en lång kedja av konjugat, tyg som förstoras, två udda tal
med produkten 2 499 och \(\frac{2025^2-1}{2024}\). Alla svar räknas om här.
Logg: agent/MA2_KONJUGATREGELN_2026-12-09.md.

  python tools/bygg-ma2-konjugatregeln-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, INK, BLA  # noqa: E402

G = Omgang('konjugatregeln', 1, K2ABC, 'ma2 konjugatregeln 2026-12-09')
K = G.K
U, FL = 'Utveckla och räkna med konjugatregeln', 'Faktorisera och lösa ekvationer med konjugatregeln'
KONJ = r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)'
BAK = r'Konjugatregeln baklänges: \(a^2-b^2=(a+b)(a-b)\)'
NOLL = r'Nollproduktmetoden: \(A\cdot B=0\) om \(A=0\) eller \(B=0\)'


def UT(*a, svar, fmt='förenklat_polynom', **kw):
    q = K(*a, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat=fmt)
    return q


def t(x, y, s, size=14, anchor='middle', fill=INK):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}">{s}</text>'


def fig_platta():
    b = [f'<rect x="70" y="20" width="210" height="210" fill="#dbe9f4" stroke="{BLA}" stroke-width="2"/>',
         f'<rect x="115" y="95" width="90" height="90" fill="#ffffff" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 3"/>',
         t(175, 250, '3,5 m'), t(62, 130, '3,5 m', anchor='end'), t(160, 88, '1,5 m'), t(212, 145, '1,5 m', anchor='start')]
    return svg(320, 262, ''.join(b), 'En kvadratisk platta med sidan 3,5 m och ett kvadratiskt hål med sidan 1,5 m')


def bygg():
    # ================================================================== nivå 1
    UT(U, 1, p(r'Förenkla \((x+8)(x-8)\).'),
       [li(KONJ, p(r'Här är \(a=x\) och \(b=8\).')),
        li(r'Kvadrera båda termerna: \(8^2=64\)', mt(r'(x+8)(x-8)=x^2-64'))],
       r'\(x^2-64\)', 'Parenteserna har samma termer men olika tecken. Vilken regel passar då?', 'x^2-64', svar='x^2-64')

    UT(U, 1, p(r'Förenkla \((3a-1)(3a+1)\).'),
       [li(KONJ, p(r'Här är den första termen \(3a\) och den andra 1.')),
        li(r'Kvadrera hela termen \(3a\): \((3a)^2=9a^2\)', mt(r'(3a-1)(3a+1)=9a^2-1'))],
       r'\(9a^2-1\)', r'Glöm inte att både 3 och \(a\) ska kvadreras i den första termen.', '9a^2-1', svar='9a^2-1')

    UT(U, 1, p(r'Förenkla \((6-t)(6+t)\).'),
       [li(KONJ, p(r'Här kommer talet först: den första termen är 6 och den andra \(t\).')),
        li(r'Kvadrera: \(6^2=36\)', mt(r'(6-t)(6+t)=36-t^2'))],
       r'\(36-t^2\)', 'Vilken term står först i båda parenteserna? Den ska kvadreras först.', '36-t^2', svar='36-t^2')

    UT(FL, 1, p(r'Faktorisera \(x^2-36\).'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(36=6^2\)', mt(r'x^2-36=x^2-6^2')),
        li(BAK, mt(r'x^2-6^2=(x+6)(x-6)'))],
       r'\((x+6)(x-6)\)', r'Vilket tal har kvadraten 36? Skriv uttrycket som \(a^2-b^2\).', '(x+6)(x-6)', svar='(x+6)(x-6)',
       fmt='faktoriserat')

    UT(FL, 1, p(r'Faktorisera \(9y^2-16\).'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(9y^2=(3y)^2\) och \(16=4^2\)', mt(r'9y^2-16=(3y)^2-4^2')),
        li(BAK, mt(r'(3y)^2-4^2=(3y+4)(3y-4)'))],
       r'\((3y+4)(3y-4)\)', r'Vilket uttryck har kvadraten \(9y^2\)? Vilket tal har kvadraten 16?', '(3y+4)(3y-4)', svar='(3y+4)(3y-4)',
       fmt='faktoriserat')

    K(U, 1, p(r'Beräkna \(41\cdot39\) med hjälp av konjugatregeln.'),
      [li(r'Skriv talen som \(40+1\) och \(40-1\)', mt(r'41\cdot39=(40+1)(40-1)')),
       li(KONJ, mt(r'40^2-1^2=1\,600-1=1\,599'))],
      r'\(41\cdot39=1\,599\)', 'Båda talen ligger lika långt från 40. Skriv dem som 40 plus och 40 minus något.', 1599)

    K(U, 1, p(r'Beräkna \(21\cdot19\) med hjälp av konjugatregeln.'),
      [li(r'Skriv talen som \(20+1\) och \(20-1\)', mt(r'21\cdot19=(20+1)(20-1)')),
       li(KONJ, mt(r'20^2-1^2=400-1=399'))],
      r'\(21\cdot19=399\)', 'Vilket tal ligger mitt emellan 21 och 19? Skriv båda talen med hjälp av det.', 399)

    K(FL, 1, p(r'Lös ekvationen \((x+10)(x-10)=0\).'),
      [li(NOLL, mt(r'x+10=0\quad\text{eller}\quad x-10=0')),
       li('Lös varje ekvation', mt(r'x=-10\quad\text{eller}\quad x=10'))],
      r'\(x=-10\) eller \(x=10\)', 'En produkt är noll när någon av faktorerna är noll. Du behöver inte multiplicera ihop parenteserna.',
      [-10, 10], mangd='x', formaga=('procedur', 'begrepp'))

    r = r'\(4x^2-9\)'
    K(U, 1, p(r'Vilket uttryck är lika med \((2x+3)(2x-3)\)?'),
      [li(KONJ, p(r'Här är den första termen \(2x\) och den andra 3.')),
       li(r'Kvadrera båda termerna: \((2x)^2=4x^2\) och \(3^2=9\)', mt(r'(2x+3)(2x-3)=4x^2-9'))],
      r'\(4x^2-9\)', r'Kvadrera den första termen \(2x\) och den andra termen 3. Vilket tecken blir det mellan dem?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(4x^2+9\)', r'Det blir minus mellan kvadraterna. Termerna \(+6x\) och \(-6x\) tar ut varandra och kvar blir \(-9\).'),
           (r'\(2x^2-9\)', r'Hela termen \(2x\) ska kvadreras: \((2x)^2=4x^2\), inte \(2x^2\).'),
           (r, None),
           (r'\(4x^2+12x-9\)', r'Mittermerna \(+6x\) och \(-6x\) tar ut varandra. Det finns ingen \(x\)-term kvar.')])

    K(FL, 1, p(r'Vilket tal ska stå i rutan? \[x^2-\square=(x+12)(x-12)\]'),
      [li(KONJ, mt(r'(x+12)(x-12)=x^2-12^2')),
       li(r'Beräkna \(12^2\)', mt(r'12^2=144'))],
      'Talet är 144.', 'Utveckla högerledet med konjugatregeln. Vilket tal blir den andra kvadraten?', 144, formaga=('begrepp',))

    UT(U, 1, p(r'En rektangel har sidorna \((a+3)\) cm och \((a-3)\) cm, där \(a\gt3\). Skriv ett förenklat uttryck för rektangelns area.'),
       [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', mt(r'A=(a+3)(a-3)')),
        li(KONJ, mt(r'A=a^2-9'))],
       r'Arean är \((a^2-9)\) cm².', 'Arean är sidorna multiplicerade med varandra. Vilken regel kan du använda på produkten?', 'a^2-9', svar='a^2-9',
       formaga=('procedur', 'modellering'))

    UT(FL, 1, p(r'Faktorisera \(4x^2-1\).'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(4x^2=(2x)^2\) och \(1=1^2\)', mt(r'4x^2-1=(2x)^2-1^2')),
        li(BAK, mt(r'(2x)^2-1^2=(2x+1)(2x-1)'))],
       r'\((2x+1)(2x-1)\)', r'Talet 1 är också en kvadrat. Vilket uttryck har kvadraten \(4x^2\)?', '(2x+1)(2x-1)', svar='(2x+1)(2x-1)',
       fmt='faktoriserat')

    # ================================================================== nivå 2
    UT(U, 2, p(r'Förenkla \(\left(x^3+2\right)\left(x^3-2\right)\).'),
       [li(KONJ, p(r'Här är den första termen \(x^3\) och den andra 2.')),
        li(r'Potenslagen: \(\left(x^3\right)^2=x^6\)', mt(r'\left(x^3+2\right)\left(x^3-2\right)=x^6-4'))],
       r'\(x^6-4\)', r'Den första termen är \(x^3\). Vad blir \(\left(x^3\right)^2\)?', 'x^6-4', svar='x^6-4')

    K(U, 2, p(r'Förenkla \((2x+5)(2x-5)-4x^2\).'),
      [li(KONJ, mt(r'(2x+5)(2x-5)=4x^2-25')),
       li(r'Subtrahera \(4x^2\)', mt(r'4x^2-25-4x^2=-25'))],
      r'\(-25\)', r'Använd konjugatregeln på produkten först. Vad händer sedan med \(x^2\)-termerna?', -25)

    UT(FL, 2, p(r'Faktorisera \(50-2x^2\) så långt som möjligt.'),
       [li(r'Bryt ut den gemensamma faktorn 2', mt(r'50-2x^2=2\left(25-x^2\right)')),
        li(BAK, mt(r'2\left(5^2-x^2\right)=2(5+x)(5-x)'))],
       r'\(2(5+x)(5-x)\)', 'Varken 50 eller 2 är kvadrattal. Finns det en faktor som du kan bryta ut först?', '2(5+x)(5-x)',
       svar='2(5+x)(5-x)', fmt='faktoriserat')

    K(FL, 2, p(r'Lös ekvationen \(4x^2-81=0\) genom att faktorisera.'),
      [li(BAK, mt(r'4x^2-81=(2x)^2-9^2=(2x+9)(2x-9)')),
       li(NOLL, al(r'2x+9=0\quad\Rightarrow\quad x=-4{,}5', r'2x-9=0\quad\Rightarrow\quad x=4{,}5'))],
      r'\(x=-4{,}5\) eller \(x=4{,}5\)', r'Skriv vänsterledet som \((2x)^2-9^2\) och faktorisera. När är produkten noll?', [-4.5, 4.5], mangd='x')

    K(U, 2, p(r'Beräkna \(9{,}8\cdot10{,}2\) med hjälp av konjugatregeln.'),
      [li(r'Skriv talen som \(10-0{,}2\) och \(10+0{,}2\)', mt(r'9{,}8\cdot10{,}2=(10-0{,}2)(10+0{,}2)')),
       li(KONJ, mt(r'10^2-0{,}2^2=100-0{,}04=99{,}96'))],
      r'\(9{,}8\cdot10{,}2=99{,}96\)', 'Båda talen ligger lika långt från 10. Hur långt?', 99.96)

    K(U, 2, p(r'Beräkna \(75^2-25^2\) utan räknare.'),
      [li(BAK, mt(r'75^2-25^2=(75+25)(75-25)')),
       li('Räkna parenteserna först', mt(r'100\cdot50=5\,000'))],
      r'\(75^2-25^2=5\,000\)', 'Skillnaden mellan två kvadrater kan skrivas som en produkt. Vad blir summan och skillnaden av talen?', 5000)

    K(FL, 2, p(r'Lös ekvationen \((x-2)(x+2)=60\).'),
      [li(KONJ, al(r'x^2-4=60', r'x^2=64')),
       li('Dra roten ur. Båda tecknen ger en lösning', mt(r'x=\pm\sqrt{64}=\pm8'))],
      r'\(x=-8\) eller \(x=8\)', r'Högerledet är inte 0, så nollproduktmetoden fungerar inte direkt. Utveckla vänsterledet först.',
      [-8, 8], mangd='x')

    UT(U, 2, p(r'Förenkla \((a+b)(a-b)+b^2\).'),
       [li(KONJ, mt(r'(a+b)(a-b)=a^2-b^2')),
        li(r'Addera \(b^2\)', mt(r'a^2-b^2+b^2=a^2'))],
       r'\(a^2\)', r'Använd konjugatregeln på produkten. Vad händer med \(b^2\)-termerna?', 'a^2', svar='a^2')

    r = r'\(x^2-49\)'
    K(FL, 2, p('Vilket av uttrycken kan faktoriseras med konjugatregeln?'),
      [li(BAK, p(r'Uttrycket ska vara en skillnad mellan två kvadrater.')),
       li(r'\(x^2-49=x^2-7^2\)', mt(r'x^2-49=(x+7)(x-7)'))],
      r'\(x^2-49=(x+7)(x-7)\)', 'Konjugatregeln baklänges kräver två kvadrater med minustecken emellan. Vilket uttryck har det?', r,
      fmt='text', formaga=('begrepp',),
      alt=[(r'\(x^2+49\)', r'Det står plus mellan kvadraterna. Konjugatregeln ger alltid en skillnad, \(a^2-b^2\).'),
           (r, None),
           (r'\(x^3-49\)', r'\(x^3\) är inte en kvadrat. Båda termerna måste vara kvadrater.'),
           (r'\(x^2-49x\)', r'Termen \(49x\) är inte en kvadrat. Här kan man i stället bryta ut \(x\): \(x(x-49)\).')])

    K(U, 2, p(r'Beräkna \(1\,001^2-999^2\) utan räknare.'),
      [li(BAK, mt(r'1\,001^2-999^2=(1\,001+999)(1\,001-999)')),
       li('Räkna parenteserna först', mt(r'2\,000\cdot2=4\,000'))],
      r'\(1\,001^2-999^2=4\,000\)', 'Kvadrera inte talen. Skriv skillnaden som en produkt av summan och skillnaden.', 4000)

    # ================================================================== nivå 3
    UT(FL, 3, p(r'Förenkla \((2x+3)^2-(2x-3)^2\) utan att utveckla kvadraterna.'),
       [li(r'Konjugatregeln baklänges med \(a=2x+3\) och \(b=2x-3\): \(a^2-b^2=(a+b)(a-b)\)',
           mt(r'\big((2x+3)+(2x-3)\big)\big((2x+3)-(2x-3)\big)')),
        li('Förenkla parenteserna', mt(r'(4x)\cdot(6)=24x'))],
       r'\(24x\)', 'Se hela parenteserna som a och b i a² − b². Vad blir a + b och a − b?', '24x', svar='24x', formaga=('procedur', 'problemlösning'))

    K(FL, 3, p(r'Lös ekvationen \((3x-1)^2-(x+5)^2=0\).'),
      [li(r'Konjugatregeln baklänges med \(a=3x-1\) och \(b=x+5\): \(a^2-b^2=(a+b)(a-b)\)',
           mt(r'\big((3x-1)+(x+5)\big)\big((3x-1)-(x+5)\big)=0')),
       li('Förenkla parenteserna', mt(r'(4x+4)(2x-6)=0')),
       li(NOLL, mt(r'4x+4=0\Rightarrow x=-1,\qquad 2x-6=0\Rightarrow x=3'))],
      r'\(x=-1\) eller \(x=3\)', 'Vänsterledet är en skillnad mellan två kvadrater. Faktorisera med parenteserna som a och b.', [3, -1],
      mangd='x', formaga=('procedur', 'problemlösning'))

    K(U, 3, p(r'Beräkna \(\left(\sqrt{11}+\sqrt6\right)\left(\sqrt{11}-\sqrt6\right)\) exakt.'),
      [li(KONJ, mt(r'\left(\sqrt{11}\right)^2-\left(\sqrt6\right)^2')),
       li(r'\(\left(\sqrt a\right)^2=a\)', mt(r'11-6=5'))],
      r'Värdet är 5.', 'Använd konjugatregeln. Vad blir en kvadratrot i kvadrat?', 5, formaga=('procedur', 'begrepp'))

    q = K(FL, 3, p('Skillnaden mellan kvadraterna av två heltal som följer direkt efter varandra är 45. Bestäm talen.'),
          [li(r'Kalla talen \(n\) och \(n+1\). ' + BAK, mt(r'(n+1)^2-n^2=\big((n+1)+n\big)\big((n+1)-n\big)')),
           li('Förenkla parenteserna', al(r'(2n+1)\cdot1=45', r'2n=44', r'n=22')),
           li(r'Kontroll: \(23^2-22^2\)', mt(r'529-484=45'))],
          'Talen är 22 och 23.', r'Kalla talen \(n\) och \(n+1\). Skriv skillnaden mellan kvadraterna som en produkt.', [22, 23],
          formaga=('problemlösning', 'procedur'))
    ordnad(q, [22, 23], ['det mindre talet', 'det större talet'])

    K(U, 3, p('Figuren visar en kvadratisk platta med ett kvadratiskt hål. Beräkna plattans area utan räknare.') + fig_platta(),
      [li('Arean är den stora kvadraten minus hålet', mt(r'A=3{,}5^2-1{,}5^2')),
       li(BAK, mt(r'(3{,}5+1{,}5)(3{,}5-1{,}5)=5\cdot2=10'))],
      'Plattans area är 10 m².', 'Teckna arean som en skillnad mellan två kvadrater. Behöver du räkna ut kvadraterna?', 10, enhet='m²',
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 4
    UT(FL, 4, p(r'Faktorisera \(x^4-81\) så långt som möjligt.'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(x^4=\left(x^2\right)^2\) och \(81=9^2\)', mt(r'x^4-81=\left(x^2+9\right)\left(x^2-9\right)')),
        li(BAK + r' en gång till på \(x^2-9\)', mt(r'x^2-9=(x+3)(x-3)')),
        li(r'\(x^2+9\) är en summa och kan inte faktoriseras med konjugatregeln', mt(r'x^4-81=\left(x^2+9\right)(x+3)(x-3)'))],
       r'\(\left(x^2+9\right)(x+3)(x-3)\)', r'Skriv \(x^4\) som \(\left(x^2\right)^2\). Kan någon av faktorerna du får faktoriseras igen?',
       '(x^2+9)(x+3)(x-3)', svar='(x^2+9)(x+3)(x-3)', fmt='faktoriserat', formaga=('procedur', 'problemlösning'))

    UT(U, 4, p(r'Förenkla \((a-2)(a+2)\left(a^2+4\right)\left(a^4+16\right)\).'),
       [li(KONJ + r' på de två första faktorerna', mt(r'(a-2)(a+2)=a^2-4')),
        li('Konjugatregeln igen', mt(r'\left(a^2-4\right)\left(a^2+4\right)=a^4-16')),
        li('Och en gång till', mt(r'\left(a^4-16\right)\left(a^4+16\right)=a^8-256'))],
       r'\(a^8-256\)', 'Multiplicera faktorerna i tur och ordning från vänster. Varje ny produkt blir ett konjugatpar.', 'a^8-256',
       svar='a^8-256', formaga=('procedur', 'problemlösning'))

    K(U, 4, p(r'Ett rektangulärt tyg har sidorna \((x+7)\) dm och \((x-7)\) dm. Om tyget görs 1 dm längre åt båda hållen blir arean '
               r'29 dm² större. Bestäm \(x\).'),
      [li(r'De nya sidorna är \(x+8\) och \(x-6\)', mt(r'(x+8)(x-6)-(x+7)(x-7)=29')),
       li(KONJ + r' på den andra produkten', al(r'x^2+2x-48-\left(x^2-49\right)=29', r'2x+1=29')),
       li(r'Lös ut \(x\)', mt(r'x=14')),
       li(r'Kontroll: \(22\cdot8-21\cdot7\)', mt(r'176-147=29'))],
      r'\(x=14\)', 'Teckna den nya arean minus den gamla. Använd konjugatregeln på den gamla arean.', 14, formaga=('modellering', 'problemlösning'))
    assert (14 + 8) * (14 - 6) - (14 + 7) * (14 - 7) == 29

    # ================================================================== nivå 5
    q = K(FL, 5, p('Två positiva udda tal som följer direkt efter varandra har produkten 2 499. Bestäm talen utan räknare.'),
          [li(r'Kalla talen \(n-1\) och \(n+1\), där \(n\) är talet mitt emellan. ' + KONJ, mt(r'(n-1)(n+1)=n^2-1=2\,499')),
           li(r'Lös ut \(n\). Talen är positiva, så \(n\gt0\)', al(r'n^2=2\,500', r'n=50')),
           li('Talen', mt(r'n-1=49,\qquad n+1=51')),
           li(r'Kontroll: \(49\cdot51=50^2-1\)', mt(r'2\,500-1=2\,499'))],
          'Talen är 49 och 51.', 'Kalla talet som ligger mitt emellan de två udda talen n. Hur kan produkten skrivas då?', [49, 51],
          formaga=('problemlösning', 'resonemang'))
    ordnad(q, [49, 51], ['det mindre talet', 'det större talet'])

    K(U, 5, p(r'Beräkna \(\dfrac{2\,025^2-1}{2\,024}\) utan räknare.'),
      [li(BAK + r' med \(b=1\)', mt(r'2\,025^2-1^2=(2\,025+1)(2\,025-1)=2\,026\cdot2\,024')),
       li(r'Förkorta med \(2\,024\)', mt(r'\frac{2\,026\cdot2\,024}{2\,024}=2\,026'))],
      r'Värdet är 2 026.', 'Talet 1 är en kvadrat. Skriv täljaren som en produkt. Kan något förkortas?', 2026,
      formaga=('problemlösning', 'resonemang'))
    assert (2025 ** 2 - 1) // 2024 == 2026 and (2025 ** 2 - 1) % 2024 == 0
    assert 49 * 51 == 2499 and 23 ** 2 - 22 ** 2 == 45 and math.isclose(3.5 ** 2 - 1.5 ** 2, 10)
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
