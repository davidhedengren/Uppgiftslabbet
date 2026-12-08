"""Språkomskrivning Ma2 fran_graf_till_formel (8 december 2026), omgång 4 i den löpande Ma2-påfyllnaden.

2.23 och 2.330 hade ”Dessutom gäller f(…) = …”, och delkorten i 2.259, 2.330 och 2.333 skrev ”Funktionen f ges av”.
Svaren ändras inte.
"""

GES = (r'Funktionen \(f\) ges av \(f(x)=', r'Funktionen är \(f(x)=')

BYT = {
    '2.23': [(r'. Dessutom gäller \(f(0)=12\).', r', och \(f(0)=12\).')],
    '2.259': [GES],
    '2.330': [(r'. Dessutom gäller \(f(3)=-16\).', r', och \(f(3)=-16\).'), GES],
    '2.333': [GES],
}
