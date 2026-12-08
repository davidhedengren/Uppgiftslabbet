"""Språkomskrivning Ma3c talet_e (8 december 2026), omgång 17.

2.80 får lärarens inledning ”För funktionen f gäller att …” i stället för ”För f(x) = …:”, och 2.20 b) skriver
x = 0 i LaTeX. Stela formuleringar skrivs om: ”den unika positiva bas a för vilken …” (2.159), ”initialt” (2.169),
”Bestäm basen a > 0, a ≠ 1, så att … har tangent i x = 0 med ekvationen …” (2.174), ”En exponentiell funktion …
uppfyller …” (2.179) och ”där k &gt; 0” utan LaTeX (2.1200). Avrundningskravet i 2.748 och 2.758 flyttas till
kgInstruktion. Svaren ändras inte.
"""

TVA = [(r' med två decimaler.</p>', '.</p>')]

BYT = {
    '2.80': [(r'<p>För \(f(x)=2 e^{\frac{x}{10}}\):</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=2e^{\frac{x}{10}}\).</p>')],
    '2.20': [('Bestäm tangentens ekvation vid x = 0.', r'Bestäm tangentens ekvation i punkten där \(x=0\).')],
    '2.159': [(r'<p>Förklara varför \(e\) är den unika positiva bas \(a\) för vilken derivatan av \(a^x\) är exakt \(a^x\).</p>',
               r'<p>Förklara varför \(e\) är den enda positiva basen \(a\) där derivatan av \(a^x\) är lika med \(a^x\).</p>')],
    '2.169': [(r'Jämför deras tangentlutningar där och avgör vilken graf som initialt växer snabbast.',
               r'Jämför grafernas lutning i den punkten och avgör vilken graf som växer snabbast där.')],
    '2.174': [(r'<p>Bestäm basen \(a&gt;0\), \(a\neq1\), så att \(f(x)=a^x\) har tangent i \(x=0\) med ekvationen \(y=1+2x\).</p>',
               r'<p>Tangenten till kurvan \(y=a^x\) i punkten där \(x=0\) har ekvationen \(y=1+2x\).</p><p>Bestäm \(a\).</p>')],
    '2.179': [(r'<p>En exponentiell funktion \(f(x)=Ca^x\) uppfyller \(f(0)=6\) och \(f^{\prime}(0)=3\). Bestäm \(C\) och \(a\).</p>',
               r'<p>För funktionen \(f\) gäller att \(f(x)=C\cdot a^x\), \(f(0)=6\) och \(f^{\prime}(0)=3\).</p><p>Bestäm \(C\) och \(a\).</p>')],
    '2.1200': [(r'där k &gt; 0.', r'där \(k\gt0\).'), ('Bestäm k och a.', r'Bestäm \(k\) och \(a\).')],
    '2.748': TVA,
    '2.758': TVA,
}

KG = {
    '2.748': {'': 'Svara med två decimaler.'},
    '2.758': {'': 'Svara med två decimaler.'},
}
