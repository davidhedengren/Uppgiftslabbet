"""Ledtrådar Ma3c areasatsen (8 december 2026), omgång 18.

Mallfrasen ”Använd de två givna sidorna och vinkeln mellan dem i areasatsen. Vinkeln behöver inte vara rät.” stod
ordagrant i 4.438, 4.450, 4.462 och 4.467 och byts mot ledtrådar för varje uppgift. ”mellanliggande vinkel” (4.204,
4.420) skrivs som ”vinkeln mellan dem”, ”Sätt in dessa direkt” (4.125) blir en fråga, och ”sin v” i ren text (4.509,
4.511) skrivs i LaTeX med en förklaring av vad v är.
"""

L = {
    '4.125': r'Du känner till två sidor och vinkeln mellan dem. Vilken areaformel använder just de tre måtten?',
    '4.204': r'De två lika långa sidorna möts i vinkeln \(38^\circ\). Vilken areaformel använder två sidor och vinkeln mellan dem?',
    '4.420': r'Två sidor och vinkeln mellan dem är kända. Sätt in dem i areasatsen \(T=\dfrac{ab\sin C}{2}\).',
    '4.438': r'Sidorna 8 cm och 5 cm möts i vinkeln \(50^\circ\). Sätt in de tre måtten i areasatsen.',
    '4.450': r'Vinkeln \(120^\circ\) är trubbig, men areasatsen fungerar ändå. Vad är \(\sin120^\circ\)?',
    '4.462': r'Vilka två sidor möts i vinkeln \(40^\circ\)? Sätt in dem och vinkeln i areasatsen.',
    '4.467': r'Vinkeln \(150^\circ\) är trubbig. Jämför \(\sin150^\circ\) med \(\sin30^\circ\) och sätt in i areasatsen.',
    '4.509': r'Arean är \(\dfrac{6\cdot10\cdot\sin v}{2}\), där \(v\) är vinkeln mellan sidorna. Vilket är det största värde som \(\sin v\) kan ha?',
    '4.511': r'Sätt in sidorna och arean i areasatsen och lös ut \(\sin v\), där \(v\) är vinkeln mellan de lika långa sidorna.',
}
