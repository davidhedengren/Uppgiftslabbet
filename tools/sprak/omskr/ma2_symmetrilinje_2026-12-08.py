"""Språkomskrivning Ma2 symmetrilinje_extrempunkt (8 december 2026), omgång 5 i den löpande Ma2-påfyllnaden.

Sex uppgifter började med ”Funktionen f ges av f(x) = …”, och 2.317, 2.504 och 2.505 hade ”dessutom”. Svaren
ändras inte.
"""

GES = (r'Funktionen \(f\) ges av \(f(x)=', r'Funktionen är \(f(x)=')

BYT = {
    '2.157': [GES],
    '2.247': [GES],
    '2.319': [GES],
    '2.547': [GES],
    '2.566': [GES],
    '2.1065': [GES],
    '2.317': [(r'. Dessutom gäller att \(f(0)=5\) och \(f(4)=5\).', r', och \(f(0)=f(4)=5\).')],
    '2.504': [('som dessutom går genom', 'som går genom')],
    '2.505': [(r'. Dessutom gäller \(f(1)=7\) och \(f(2)=0\).', r'. Grafen går genom punkterna \((1,\ 7)\) och \((2,\ 0)\).')],
}
