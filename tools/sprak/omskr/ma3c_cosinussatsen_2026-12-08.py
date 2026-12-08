"""Språkomskrivning Ma3c cosinussatsen (8 december 2026), omgång 25.

Fem kort skrev ”den mellanliggande vinkeln”, som läraren inte använder (”vinkeln mellan dem”). 4.270 och 4.272 sa
”markerade” och ”alltså” om figuren, 4.284 och 4.288 bad om ”en lämplig triangelsats” som inte rättas, och 4.289 och
4.523 hade ”Beräkna den markerade vinkeln”. 4.419 upprepade vinkeln från figuren i en bisats. 4.137 hade ”i
gränsfallet”. Korten 4.549–4.566 skrev x, AB och 6√3 som vanlig text och får LaTeX, och ”mittemot” blir ”mitt emot”.
Figurernas beskrivningar (aria-label och title) sa ”markerade mått” och ”mellanliggande vinkel” och skrivs om på
samma sätt. Svaren ändras inte.
"""

BYT = {
    '4.02': [('och den mellanliggande vinkeln 48°.', r'och vinkeln mellan dem är \(48^\circ\).')],
    '4.07': [('Bestäm vinkeln mittemot sidan 10,0 cm.', 'Bestäm vinkeln mitt emot sidan 10,0 cm.')],
    '4.107': [('och den mellanliggande vinkeln 90°.', r'och vinkeln mellan dem är \(90^\circ\).')],
    '4.111': [('och den mellanliggande vinkeln 28°.', r'och vinkeln mellan dem är \(28^\circ\).')],
    '4.115': [('och den mellanliggande vinkeln 75°.', r'och vinkeln mellan dem är \(75^\circ\).')],
    '4.137': [('<p>Två sidor i en triangel är a och b. Visa med cosinussatsen att den tredje sidan är som längst när den '
               'mellanliggande vinkeln är 180° i gränsfallet.</p>',
               r'<p>Två sidor i en triangel är \(a\) och \(b\). Vinkeln \(C\) mellan dem kan ändras.</p>'
               r'<p>Visa med cosinussatsen att den tredje sidan blir längre när \(C\) ökar. Vilket värde närmar sig den '
               r'tredje sidan när \(C\) närmar sig \(180^\circ\)?</p>')],
    '4.245': [(r'och den mellanliggande vinkeln är \(73^\circ\).', r'och vinkeln mellan dem är \(73^\circ\).')],
    '4.270': [('<p>Två sidor och den mellanliggande vinkeln är markerade i triangeln. Bestäm den tredje sidan.</p>',
               '<p>Bestäm triangelns tredje sida.</p>')],
    '4.272': [('<p>Bestäm avståndet mellan de två markerade hörnen, alltså triangelns tredje sida.</p>',
               '<p>Hur lång är triangelns tredje sida?</p>')],
    '4.284': [(r'<p>Bestäm sidan \(x\) med en lämplig triangelsats.</p>', r'<p>Bestäm sidan \(x\).</p>')],
    '4.288': [(r'<p>Bestäm vinkeln \(v\) och ange vilken triangelsats som passar.</p>', r'<p>Bestäm vinkeln \(v\).</p>')],
    '4.289': [(r'<p>Beräkna den markerade vinkeln \(v\).</p>', r'<p>Bestäm vinkeln \(v\) i triangeln.</p>')],
    '4.419': [('De två övriga vinklarna är 31° och 44°, så vinkeln mellan de givna sidorna är 105°.</p>',
               r'De två andra vinklarna är \(31^\circ\) och \(44^\circ\).</p>')],
    '4.523': [(r'<p>Beräkna den markerade vinkeln \(v\).</p>', r'<p>Bestäm vinkeln \(v\).</p>')],
    '4.549': [('<p>Två sidor i en triangel är x cm och (x+3) cm. Vinkeln mellan dem är 60° och den tredje sidan är 7 cm. Bestäm x.</p>',
               r'<p>Två sidor i en triangel är \(x\) cm och \((x+3)\) cm. Vinkeln mellan dem är \(60^\circ\), och den tredje sidan är 7 cm.</p><p>Bestäm \(x\).</p>')],
    '4.550': [('<p>Två sidor i en triangel är x cm och 2x cm. Vinkeln mellan dem är 120° och den motstående sidan är 14 cm. Bestäm x.</p>',
               r'<p>Två sidor i en triangel är \(x\) cm och \(2x\) cm. Vinkeln mellan dem är \(120^\circ\), och sidan mitt emot vinkeln är 14 cm.</p><p>Bestäm \(x\).</p>')],
    '4.552': [('<p>I triangeln är AB = 14 cm, AC = 10 cm och BC = 12 cm. M är mittpunkten på AB. Bestäm CM.</p>',
               r'<p>I triangeln \(ABC\) är \(AB=14\) cm, \(AC=10\) cm och \(BC=12\) cm. Punkten \(M\) är mittpunkt på \(AB\).</p><p>Bestäm \(CM\).</p>')],
    '4.555': [('Två vajrar går från punkter A och B på plan mark till toppen C på en mast. AB = 10 m, AC = 8 m och BC = 9 m.',
               r'Två vajrar går från punkterna \(A\) och \(B\) på plan mark till toppen \(C\) på en mast. \(AB=10\) m, \(AC=8\) m och \(BC=9\) m.')],
    '4.556': [('tills vinkeln mittemot 11 cm blir rät.', 'tills vinkeln mitt emot sidan 11 cm blir rät.')],
    '4.557': [('<p>I fyrhörningen ABCD är AB = 6 cm, BC = 8 cm, CD = 7 cm och DA = 5 cm. Vinkeln B är 60°. Bestäm vinkeln D.</p>',
               r'<p>I fyrhörningen \(ABCD\) är \(AB=6\) cm, \(BC=8\) cm, \(CD=7\) cm och \(DA=5\) cm. Vinkeln \(B\) är \(60^\circ\).</p><p>Bestäm vinkeln \(D\).</p>')],
    '4.558': [('<p>Två sidor i en triangel är x cm och 2x cm. Vinkeln mellan dem är 60° och arean är 6√3 cm². Bestäm den tredje sidan.</p>',
               r'<p>Två sidor i en triangel är \(x\) cm och \(2x\) cm. Vinkeln mellan dem är \(60^\circ\), och arean är \(6\sqrt3\) cm².</p><p>Bestäm den tredje sidan.</p>')],
    '4.559': [('<p>Triangeln har AB = 10 cm, AC = 12 cm och BC = 14 cm. AD delar vinkeln A i två lika stora delar. D ligger på BC. Bestäm AD.</p>',
               r'<p>I triangeln \(ABC\) är \(AB=10\) cm, \(AC=12\) cm och \(BC=14\) cm. Sträckan \(AD\) delar vinkeln \(A\) mitt itu, och \(D\) ligger på \(BC\).</p><p>Bestäm \(AD\).</p>')],
    '4.561': [('<p>En triangels sidor är x cm, (x+1) cm och (x+2) cm. Den största vinkeln är 120°. Bestäm x.</p>',
               r'<p>En triangel har sidorna \(x\) cm, \((x+1)\) cm och \((x+2)\) cm. Den största vinkeln är \(120^\circ\).</p><p>Bestäm \(x\).</p>')],
    '4.566': [('<p>I triangeln är AB = 7 cm, AC = 10 cm och BC = 15 cm. Höjden från C träffar linjen genom A och B i H, utanför sidan AB. Hur långt är det från A till H?</p>',
               r'<p>I triangeln \(ABC\) är \(AB=7\) cm, \(AC=10\) cm och \(BC=15\) cm. Höjden från \(C\) träffar linjen genom \(A\) och \(B\) i punkten \(H\), utanför sidan \(AB\).</p><p>Hur långt är det från \(A\) till \(H\)?</p>')],
}

MM = ('Triangel med markerade mått', 'Triangel med givna mått')
ML = ('Triangel med två sidor och mellanliggande vinkel', 'Triangel med två sidor och vinkeln mellan dem')
for _id in ('4.02', '4.107', '4.111', '4.115', '4.284', '4.285', '4.286', '4.288', '4.289'):
    BYT.setdefault(_id, []).append(MM)
for _id in ('4.270', '4.271', '4.272'):
    BYT.setdefault(_id, []).append(ML)
BYT['5.14'] = [('Två sidor i en triangel och mellanliggande vinkel', 'Två sidor i en triangel och vinkeln mellan dem')]
BYT['4.553'] = [('En vandring med en markerad sväng.', 'En vandring med en sväng vid B.')]
BYT['4.563'] = [('med två radier markerade.', 'med två radier inritade.')]

KG = {}
