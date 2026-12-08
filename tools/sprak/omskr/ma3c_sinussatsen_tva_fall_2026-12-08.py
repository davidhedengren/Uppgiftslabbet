"""Språkomskrivning Ma3c sinussatsen_tva_fall (8 december 2026), omgång 21.

4.206 hade det förbjudna ”dessutom” och ”klarar trådvillkoret”. 4.38 började med ”Från punkt A mäts avståndet till B
till 160 m” och skrev punkterna utan LaTeX. 4.112 hade ”icke mellanliggande vinkel”. 4.498–4.501 och 5.15 skrev
a, A och B i ren text. 4.131 räknade upp måtten med kommatecken och skrev ”utan att fullständigt lösa”. Decimaltal i
LaTeX (4,4 och 7,0 …) får {,} så att det inte blir mellanslag efter kommat (4.206, 4.243, 4.401). Svaren ändras inte.
"""

MOT = [(r'där sidan a ligger mitt emot vinkeln A.', r'där sidan \(a\) står mitt emot vinkeln \(A\).')]

BYT = {
    '4.206': [(r'\(AB=4,4\) cm och \(BC=3,2\) cm', r'\(AB=4{,}4\) cm och \(BC=3{,}2\) cm'),
              ('<p>Utred vilka trianglar som geometriskt är möjliga och vilka som dessutom klarar trådvillkoret.</p>',
               '<p>Utred vilka trianglar som är möjliga och vilka av dem som tråden räcker till.</p>')],
    '4.38': [(r'<p>Från punkt A mäts avståndet till B till 160 m. Ett träd T ligger så att \(\angle BAT=35^\circ\). Avståndet \(BT\) är 100 m.</p>',
              r'<p>Avståndet mellan punkterna \(A\) och \(B\) är 160 m. Ett träd \(T\) står så att vinkeln \(BAT\) är \(35^\circ\) och avståndet \(BT\) är 100 m.</p>')],
    '4.112': [('två sidor och en icke mellanliggande vinkel är givna', 'två sidor och en vinkel som inte ligger mellan dem är givna')],
    '4.243': [(r'\(a=7,0\) cm och \(b=9,0\) cm', r'\(a=7{,}0\) cm och \(b=9{,}0\) cm')],
    '4.401': [(r'\(a=8,0\) cm och \(b=10,0\) cm', r'\(a=8{,}0\) cm och \(b=10{,}0\) cm')],
    '4.131': [(r'<p>I en triangel är \(a=8\), \(b=12\), \(A=30^\circ\). Avgör utan att fullständigt lösa triangeln om det kan finnas två olika trianglar.</p>',
               r'<p>I en triangel är \(a=8\), \(b=12\) och \(A=30^\circ\).</p><p>Avgör utan att lösa hela triangeln om det kan finnas två olika trianglar.</p>')],
    '5.15': [(r'sidan mitt emot A är 5 cm och sidan mitt emot B är 8 cm', r'sidan mitt emot \(A\) är 5 cm och sidan mitt emot \(B\) är 8 cm')],
    '4.498': MOT, '4.499': MOT, '4.500': MOT, '4.501': MOT,
}

KG = {}
