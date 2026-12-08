"""Språkomskrivning Ma3c primitiva_villkor (8 december 2026), omgång 26.

3.186 och 3.1196 hade ”Dessutom är …”, och 3.1258 hade ”…, alltså s(0) = 4”. 3.1011 hade svarsformen ”med två
decimaler” i frågan, och den flyttas till kgInstruktion. 3.1261 förklarade det negativa flödet efter frågan. 3.1200
hade en tabell med rubriken ”Givet samband” för två samband. 3.353 och 3.354 skrev punkten med semikolon, (1;4).
3.1147 hade ”Svara exakt.” i kgInstruktion. Svaren ändras inte.
"""

BYT = {
    '3.186': [(r'Dessutom är \(F(1)=4\) och', r'Det gäller att \(F(1)=4\) och')],
    '3.1196': [(r'<p>Funktionen har derivatan \(F^{\prime}(x)=2\) för alla \(x\). Dessutom är \(F(3)=10\). Bestäm \(F(4)\).</p>',
                r'<p>Funktionen \(F\) har derivatan \(F^{\prime}(x)=2\) för alla \(x\), och \(F(3)=10\).</p><p>Bestäm \(F(4)\).</p>')],
    '3.1258': [(r'befinner sig föremålet 4 m från startlinjen, alltså \(s(0)=4\). Hur långt',
                r'befinner sig föremålet 4 m från startlinjen.</p><p>Hur långt')],
    '3.1011': [(r'Bestäm \(F(1)\) med två decimaler.', r'Bestäm \(F(1)\).')],
    '3.1261': [('Från början finns 50 liter i tanken. När är volymen störst, och hur stor är den då? Flödet blir negativt efter en stund, vilket betyder att vatten rinner ut.</p>',
                'När flödet är negativt rinner vatten ut. Från början finns 50 liter i tanken.</p><p>När är volymen störst, och hur stor är den då?</p>')],
    '3.1200': [('<p>En funktion uppfyller båda sambanden i tabellen.</p><table class="data" style="width:100%;max-width:340px;text-align:center"><tr><th>Givet samband</th></tr><tr><td>\\(F^{\\prime}(x)=2x\\)</td></tr><tr><td>\\(F(2)-F(0)=4\\)</td></tr></table>',
                r'<p>För funktionen \(F\) gäller att \(F^{\prime}(x)=2x\) och \(F(2)-F(0)=4\).</p>')],
    '3.353': [(r'Punkten \((1;4)\) ligger', r'Punkten \((1,\,4)\) ligger'), ('>(1; 4)</text>', '>(1, 4)</text>')],
    '3.354': [(r'Punkten \((1;2)\) ligger', r'Punkten \((1,\,2)\) ligger'), ('>(1; 2)</text>', '>(1, 2)</text>')],
    '3.1147': [('Svara exakt.', 'Svara i bråkform.')],
}

KG = {'3.1011': {'': 'Svara med två decimaler.'}}
