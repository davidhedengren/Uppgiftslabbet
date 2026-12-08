"""Språkomskrivning Ma3c polynom (8 december 2026), omgång 20.

”Polynomet p ges av p(x) = …” (1.531, 1.990, 1.1018–1.1029) får lärarens inledning ”För polynomet p gäller att
p(x) = …”, på samma sätt som ”Funktionen f ges av” byttes i felrapport 1.65 (2026-12-07). Paret träffar både
uppgiftstexten och spelIntro. 1.284 hade ”För polynomet p(x) = …, bestäm” med kommatecken både i uppgiften och i
delkorten. Svaren ändras inte.
"""

GES = [(r'<p>Polynomet \(p\) ges av \(p(x)=', r'<p>För polynomet \(p\) gäller att \(p(x)=')]

BYT = {
    '1.531': [(r'<p>Polynomet \(P\) ges av \(P(x)=4x^4-2x+5\). Vilken är koefficienten framför \(x^2\)?</p>',
               r'<p>För polynomet \(P\) gäller att \(P(x)=4x^4-2x+5\).</p><p>Vilken koefficient har \(x^2\)-termen?</p>')],
    '1.990': [(r'<p>Polynomet \(p\) ges av \(p(x)=2x^3-x^2+a\). Det gäller att \(p(2)=15\).',
               r'<p>För polynomet \(p\) gäller att \(p(x)=2x^3-x^2+a\) och \(p(2)=15\).')],
    '1.284': [(r'För polynomet \(p(x)=2x^3-x^2+4\), bestäm',
               r'För polynomet \(p\) gäller att \(p(x)=2x^3-x^2+4\).</p><p>Bestäm')],
}
for _id in ['1.1018', '1.1019', '1.1020', '1.1021', '1.1022', '1.1023',
            '1.1024', '1.1025', '1.1026', '1.1027', '1.1028', '1.1029']:
    BYT[_id] = GES

KG = {}
