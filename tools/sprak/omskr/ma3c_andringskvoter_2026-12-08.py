"""Språkomskrivning Ma3c andringskvoter (8 december 2026), omgång 16.

Mallinledningen ”För funktionen f(x)=…, bestäm …” (2.37, 2.41, 2.45, 2.384, 2.615) skrivs som en vanlig uppgift som
börjar med ”Bestäm”, och den genererade LaTeX-formen ”x^{2} + 2 x” städas. 2.619 får lärarens inledning ”För funktionen f gäller att …”.
2.81 och 2.96 säger vad funktionen mäter, och 2.1184 skrivs utan ”börjar ett intervall … slutar …”. I 2.05 c) och
delkort c står −2 som tal i LaTeX och frågan blir kortare. Svaren ändras inte.
"""

BYT = {
    '2.37': [(r'<p>För funktionen \(f(x)=x^{2} + 2 x\), bestäm den genomsnittliga förändringshastigheten på intervallet \(1\le x\le 3\).</p>',
              r'<p>Bestäm den genomsnittliga förändringshastigheten för \(f(x)=x^2+2x\) i intervallet \(1\le x\le3\).</p>')],
    '2.41': [(r'<p>För funktionen \(f(x)=x^{3}\), bestäm den genomsnittliga förändringshastigheten på intervallet \(0\le x\le 2\).</p>',
              r'<p>Bestäm den genomsnittliga förändringshastigheten för \(f(x)=x^3\) i intervallet \(0\le x\le2\).</p>')],
    '2.45': [(r'<p>För funktionen \(f(x)=3 x^{2} - x\), bestäm den genomsnittliga förändringshastigheten på intervallet \(2\le x\le 4\).</p>',
              r'<p>Bestäm den genomsnittliga förändringshastigheten för \(f(x)=3x^2-x\) i intervallet \(2\le x\le4\).</p>')],
    '2.384': [(r'<p>För \(f(x)=x^2+1\), bestäm ändringskvoten mellan \(x=1\) och \(x=3\).</p>',
               r'<p>Bestäm ändringskvoten för \(f(x)=x^2+1\) mellan \(x=1\) och \(x=3\).</p>')],
    '2.615': [(r'<p>För \(f(x)=x^2\), bestäm den genomsnittliga förändringshastigheten från \(x=3\) till \(x=5\).</p>',
               r'<p>Bestäm den genomsnittliga förändringshastigheten för \(f(x)=x^2\) från \(x=3\) till \(x=5\).</p>')],
    '2.619': [(r'<p>För \(f(x)=x^2\):</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2\).</p>')],
    '2.81': [(r'<p>En bils position är \(s(t)=t^2+4t\) meter.',
              r'<p>En bil har kört \(s(t)=t^2+4t\) meter efter \(t\) sekunder.')],
    '2.96': [(r'<p>En cyklist färdas enligt \(s(t)=3t^2+2t\).',
              r'<p>En cyklist har kört \(s(t)=3t^2+2t\) meter efter \(t\) sekunder.')],
    '2.1184': [(r'<p>För funktionen \(f(x)=x^2+2x\) börjar ett intervall vid \(x=1\) och slutar vid \(x=b\), där \(b\gt1\). Förändringskvoten på intervallet är 8.</p>',
                r'<p>Förändringskvoten för \(f(x)=x^2+2x\) mellan \(x=1\) och \(x=b\), där \(b\gt1\), är 8.</p>')],
    '2.05': [(r'c) Förklara kort vad skillnaden mellan svaren i a) och b) säger om grafens utveckling.',
              r'c) Vad säger svaren i a) och b) om hur grafen ändras?'),
             (r'och på \(2\le x\le 4\) är den -2. Förklara vad detta säger om grafens utveckling.',
              r'och på \(2\le x\le 4\) är den \(-2\). Vad säger det om hur grafen ändras?')],
}

KG = {}
