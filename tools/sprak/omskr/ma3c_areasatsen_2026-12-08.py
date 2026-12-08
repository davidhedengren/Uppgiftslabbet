"""Språkomskrivning Ma3c areasatsen (8 december 2026), omgång 18.

”mellanliggande vinkel” (4.125, 4.311, 4.129, 4.204, 4.247) skrivs som ”vinkeln mellan dem”, som i lärarens prov
och i områdets övriga kort. ”två sidor 10 cm och 14 cm” (4.129, 4.22) får ”som är”. Svaren ändras inte.
"""

BYT = {
    '4.125': [('<p>En triangel har sidorna 8 cm och 11 cm med mellanliggande vinkel 42°. Bestäm arean.</p>',
               '<p>En triangel har sidorna 8 cm och 11 cm, och vinkeln mellan dem är 42°. Hur stor är arean?</p>')],
    '4.311': [('<p>En triangel har sidorna 9,0 cm och 12,0 cm med mellanliggande vinkel 35°. Bestäm triangelns area.</p>',
               '<p>En triangel har sidorna 9,0 cm och 12,0 cm, och vinkeln mellan dem är 35°. Bestäm triangelns area.</p>')],
    '4.129': [('<p>En triangel har två sidor 10 cm och 14 cm. För vilken mellanliggande vinkel blir arean störst? Motivera.</p>',
               '<p>En triangel har två sidor som är 10 cm och 14 cm. Vinkeln mellan sidorna kan ändras.</p>'
               '<p>För vilken vinkel blir arean störst? Motivera.</p>')],
    '4.204': [(r'<p>En likbent triangel har två lika sidor som är 6,4 cm och den mellanliggande vinkeln är \(38^\circ\).</p>',
               r'<p>En likbent triangel har två lika långa sidor som är 6,4 cm, och vinkeln mellan dem är \(38^\circ\).</p>')],
    '4.247': [(r'<p>I en triangel är två sidor 5 cm och 8 cm och den mellanliggande vinkeln \(v\) varierar mellan \(10^\circ\) och \(170^\circ\).</p>',
               r'<p>I en triangel är två sidor 5 cm och 8 cm. Vinkeln \(v\) mellan dem kan variera från \(10^\circ\) till \(170^\circ\).</p>')],
    '4.22': [('<p>En triangel har två sidor 6,0 cm och 10,0 cm.',
              '<p>En triangel har två sidor som är 6,0 cm och 10,0 cm.')],
}

KG = {}
