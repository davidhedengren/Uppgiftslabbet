"""Ma3c tangent och sekant, språkgenomläsning 2026-12-07 (agent/MA3_TANGENT_SEKANT_2026-12-07.md).

Jämfört med NP Ma3c och lärarens prov (”För funktionen f gäller att”, ”Figuren visar grafen till”): banken hade
”betraktas punkterna”, ”bildas en sekant”, ”samt två linjer”, ”beräknas lutningen”, en onödig hänvisning till
derivatan och en svarsinstruktion (”exakt eller med tre decimaler”) i uppgiftstexten. Mängdträningskorten
1.1070–1.1077 står kvar med flit. Bara uppgiftstexten ändras, aldrig facit eller svar.

  python tools/sprak/byt_falt.py mato1 tools/sprak/omskr/ma3c_tangent_sekant_2026-12-07.py [--skriv]
"""

BYT = {
    '1.04': [(r'Figuren visar grafen till en funktion \(f\) samt två linjer \(\ell\) och \(m\).', r'Figuren visar grafen till en funktion \(f\) och två linjer \(\ell\) och \(m\).')],
    '1.14': [(r'<p>För funktionen \(f(x)=x^2\) bildas en sekant genom punkterna på grafen med x-koordinaterna \(2\) och \(2+h\), där \(h\neq0\).</p>',
              r'<p>För funktionen \(f\) gäller att \(f(x)=x^2\). En sekant dras genom punkterna på grafen där \(x=2\) och \(x=2+h\), med \(h\neq0\).</p>')],
    '1.261': [(r'<p>För \(f(x)=x^3-2x+1\) betraktas punkterna \(A=(1,f(1))\) och \(B=(1+h,f(1+h))\).</p><p>Bestäm sekantens lutning och undersök vad den närmar sig när \(h\) går mot 0.</p>',
               r'<p>För funktionen \(f\) gäller att \(f(x)=x^3-2x+1\). Punkterna \(A=(1,\,f(1))\) och \(B=(1+h,\,f(1+h))\) ligger på grafen.</p><p>Bestäm lutningen för sekanten genom \(A\) och \(B\). Vad närmar sig lutningen när \(h\) går mot 0?</p>')],
    '1.569': [(r'<p>För \(f(x)=x^3\) beräknas lutningen för sekanten mellan \(x=2\) och \(x=2+h\) för allt mindre \(h\):</p>',
               r'<p>För funktionen \(f(x)=x^3\) har sekanten mellan \(x=2\) och \(x=2+h\) de här lutningarna:</p>'),
              (r'<p>Vilket värde närmar sig sekantens lutning? Det är tangentens lutning i punkten där \(x=2\).</p>',
               r'<p>Vilket värde närmar sig sekantens lutning när \(h\) blir allt mindre? Det värdet är tangentens lutning i punkten där \(x=2\).</p>')],
    '1.579': [(r' Bestäm \(a\) exakt eller med tre decimaler.</p>', r' Bestäm \(a\).</p>')],
    '1.827': [('Bestäm tangentens lutning, som är derivatans värde i P.', 'Bestäm tangentens lutning.')],
}

KG = {'1.579': {'': 'Svara exakt eller med tre decimaler.'}}
