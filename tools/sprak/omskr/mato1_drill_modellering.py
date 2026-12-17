"""Variera frågan i två Ma3c-drillserier i extremvarde_modellering (lärarbeslut 2026-12-17, ”kör dina förslag” i
granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 2).

* Rektangel med given omkrets: sju kort frågade efter samma sak. Fem står kvar som mängdträning; 3.935 frågar efter
  den största arean och 3.1049 tolkar en given areafunktion.
* Hage mot en vägg: 3.1065 frågar efter den största arean i stället för sidans längd.

Användning: python -X utf8 tools/sprak/omskr/mato1_drill_modellering.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dubbletthjalp import facit, andra, k

assert 14 * (28 - 14) == 196 and 10 * (40 - 2 * 10) == 200

andra('3.935', r'<p>En rektangel har omkretsen \(56\) cm. Om ena sidan är \(x\) cm blir den andra \(28-x\) cm. Vilket \(x\)-värde ger störst area?</p>',
      t=r'<p>En rektangel har omkretsen \(56\) cm. Om ena sidan är \(x\) cm blir den andra \(28-x\) cm. Hur stor är den största möjliga arean?</p>',
      s=facit([('Arean är en nedåtvänd parabel', r'A(x)=x(28-x)=-x^2+28x'),
               ('Nollställena 0 och 28 – symmetrilinjen mitt emellan', r'x=\frac{0+28}{2}=14'),
               (r'Sätt in \(x=14\)', r'A(14)=14\cdot14=196\ \text{cm}^2')], r'196 cm²'),
      ledtrad=r'<p>Bestäm först vilket \(x\) som ger störst area. Sätt sedan in det i \(A(x)=x(28-x)\).</p>',
      rättSvar=196)
andra('3.1049', r'<p>En rektangel har omkretsen 20 cm. Om den ena sidan är \(x\) cm är den andra \(10-x\) cm. Vilket \(x\)-värde ger störst area?</p>',
      t=r'<p>Arean av en rektangel är \(A(x)=x(10-x)\) cm², där \(x\) cm är längden av den ena sidan. Hur stor är rektangelns omkrets?</p>',
      s=facit([('Tolka faktorerna', r'<p>Faktorerna \(x\) och \(10-x\) är rektangelns två sidor.</p>'),
               ('Omkretsen är två gånger summan av sidorna', r'O=2\bigl(x+(10-x)\bigr)=2\cdot10=20\ \text{cm}')],
              '20 cm'),
      ledtrad=r'<p>Arean är bas gånger höjd. Vilka är rektangelns två sidor? Lägg ihop dem och multiplicera med 2.</p>',
      rättSvar=20)
andra('3.1065', r'<p>En rektangulär hage ska byggas mot en vägg. Väggen ersätter en långsida, och 40 m stängsel räcker till de tre andra sidorna. Hur långa ska sidorna vinkelräta mot väggen vara för att arean ska bli så stor som möjligt?</p>',
      t=r'<p>En rektangulär hage ska byggas mot en vägg. Väggen ersätter en långsida, och 40 m stängsel räcker till de tre andra sidorna. Hur stor kan hagens area som mest bli?</p>',
      s=facit([(r'Sidan längs väggen är \(40-2x\)', r'A(x)=x(40-2x)=40x-2x^2'),
               (r"Lös \(A'(x)=0\)", r"A'(x)=40-4x=0\quad\Rightarrow\quad x=10"),
               (r'Största arean med \(x=10\)', r'A(10)=10\cdot20=200\ \text{m}^2')], '200 m²'),
      ledtrad=r'<p>Uttryck den sida som är parallell med väggen med hjälp av x. Bestäm var \(A'+"'"+r'(x)=0\) och beräkna arean där.</p>',
      rättSvar=200)
k.spara('--skriv' in sys.argv)
