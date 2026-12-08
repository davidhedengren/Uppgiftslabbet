"""Språkomskrivning Ma3c enhetscirkeln (8 december 2026), omgång 29.

4.96 hade ”Dessutom gäller”. 4.209, 4.210, 4.211 och 4.215 upprepade ”… med hjälp av figuren.” i båda deluppgifterna.
4.213 och 4.216 hade ”ungefär” (”Bestäm ungefär”, ”Figuren visar ungefär …”). 4.240 hade svarsformen ”med tre decimaler”
i frågan, som flyttas till kgInstruktion. 4.66 bad om ”alla vinklar … som har denna punkt som ändpunkt” fast det finns
en. 4.86, 4.203 och 4.428 skrev ”positiva x-axeln” utan LaTeX. kgInstruktion i 4.574, 4.575 och 4.578 hade ”Avrunda …”.
Svaren ändras inte.
"""


def figur(v1, f1, v2, f2):
    return (rf'<ol type="a"><li>Bestäm \({f1} {v1}^\circ\) med hjälp av figuren.</li><li>Bestäm \({f2} {v2}^\circ\) med hjälp av figuren.</li></ol>',
            rf'<p>Bestäm med hjälp av figuren</p><ol type="a"><li>\({f1} {v1}^\circ\)</li><li>\({f2} {v2}^\circ\)</li></ol>')


BYT = {
    '4.96': [('Dessutom gäller</p>', 'Det gäller också att</p>')],
    '4.209': [figur(40, r'\sin', 220, r'\cos')],
    '4.210': [figur(50, r'\cos', 230, r'\sin')],
    '4.211': [figur(35, r'\sin', 215, r'\cos')],
    '4.215': [figur(140, r'\sin', 140, r'\cos')],
    '4.213': [('Bestäm ungefär a)', 'Bestäm a)')],
    '4.216': [('<p>Figuren visar ungefär \\(\\cos40^\\circ=0{,}77\\) och \\(\\sin40^\\circ=0{,}64\\).',
               '<p>I figuren kan du läsa av att \\(\\cos40^\\circ\\approx0{,}77\\) och \\(\\sin40^\\circ\\approx0{,}64\\).'),
              (r', och bestäm det gemensamma värdet ungefär.</p>', r'. Bestäm också värdet av \(\tan40^\circ\).</p>')],
    '4.240': [(r' Bestäm punktens koordinater med tre decimaler och ange därmed \(\cos37^\circ\) och \(\sin37^\circ\).</p>',
               r'</p><p>Bestäm punktens koordinater och därmed \(\cos37^\circ\) och \(\sin37^\circ\).</p>')],
    '4.66': [(r'<p>Bestäm alla vinklar \(v\) i intervallet \(0^\circ\le v&lt;360^\circ\) som har denna punkt som ändpunkt.</p>',
              r'<p>Bestäm vinkeln \(v\), där \(0^\circ\le v&lt;360^\circ\).</p>')],
    '4.86': [(r'och har y-koordinaten \(3/5\). Låt \(v\) vara punktens vinkel från positiva x-axeln. Bestäm \(\cos v\) exakt.</p>',
              r'och har \(y\)-koordinaten \(\frac35\). Vinkeln från positiva \(x\)-axeln till punkten är \(v\).</p><p>Bestäm \(\cos v\) exakt.</p>')],
    '4.203': [(r'har x-koordinaten \(-3/5\)', r'har \(x\)-koordinaten \(-\frac35\)'),
              (r'där \(v\) är punktens vinkel räknad från positiva x-axeln.', r'där \(v\) är vinkeln från positiva \(x\)-axeln till \(P\).')],
    '4.428': [(r'och har y-koordinaten \(\sqrt3/2\).', r'och har \(y\)-koordinaten \(\frac{\sqrt3}{2}\).'),
              (r'mätt från positiva x-axeln till \(P\).', r'från positiva \(x\)-axeln till \(P\).')],
    '4.574': [('Avrunda till tre decimaler.', 'Svara med tre decimaler.')],
    '4.575': [('Avrunda till två decimaler och vinkeln till en decimal.', 'Svara på y-koordinaten med två decimaler och på vinkeln med en decimal.')],
    '4.578': [('Avrunda till tre decimaler.', 'Svara med tre decimaler.')],
}

KG = {'4.240': {'': 'Svara med tre decimaler.'}}
