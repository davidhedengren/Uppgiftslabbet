"""Ledtrådar Ma3c cosinussatsen (8 december 2026), omgång 25.

Tolv kort hade nästan samma mall: ”Två sidor och den mellanliggande vinkeln är kända. Använd cosinussatsen för den
tredje sidan.” (4.284–4.287), ”Vilken triangelsats använder just dessa tre uppgifter direkt?” (4.111, 4.115) och
”cos 90° = 0. Kom ihåg att ta kvadratroten för att få sidans längd.” (4.446, 4.447, 4.461, 4.464), med cos 90° som
vanlig text. ”Mellanliggande” används inte. 5.14 hade bara ”Triangeln är inte rätvinklig.” och 4.419 får en ledtråd som
pekar på vinkeln i figuren. Varje kort får en ledtråd för just sin triangel.
"""

L = {
    '4.02': r'Vinkeln \(48^\circ\) ligger mellan de två kända sidorna. Den tredje sidan ligger mitt emot den.',
    '4.07': 'Skriv cosinussatsen så att sidan 10,0 cm står ensam i vänsterledet. Lös sedan ut cosinusvärdet.',
    '4.103': 'Du känner till alla tre sidorna. Vinkeln mellan 5,5 cm och 8,2 cm ligger mitt emot sidan 7,5 cm.',
    '4.111': r'Den okända sidan ligger mitt emot vinkeln \(28^\circ\). Skriv cosinussatsen med den sidan i vänsterledet.',
    '4.115': r'Vinkeln \(75^\circ\) ligger mellan sidorna 6,5 cm och 9,2 cm. Vilken triangelsats använder två sidor och vinkeln mellan dem?',
    '4.123': 'Den största vinkeln ligger mitt emot den längsta sidan, 10 cm.',
    '4.245': r'Rita först den ena sidan och vinkeln \(73^\circ\) i ena änden. Mät sedan av den andra sidan längs vinkelns andra ben.',
    '4.270': r'Sidorna 8 cm och 11 cm möts vid vinkeln \(37^\circ\). Den tredje sidan ligger mitt emot vinkeln.',
    '4.271': r'Sätt in sidorna 7 cm och 10 cm och vinkeln \(52^\circ\) mellan dem i cosinussatsen.',
    '4.272': r'Den okända sidan ligger mitt emot vinkeln \(68^\circ\). Skriv den ensam i vänsterledet i cosinussatsen.',
    '4.284': r'Vinkeln \(48^\circ\) ligger mellan sidorna 5,2 cm och 7,4 cm, och \(x\) ligger mitt emot den.',
    '4.285': r'Vilken sida ligger mitt emot vinkeln \(72^\circ\)? Skriv cosinussatsen med \(x^2\) i vänsterledet.',
    '4.286': r'Två sidor och vinkeln \(35^\circ\) mellan dem är kända. Vilken triangelsats passar då?',
    '4.287': r'Triangeln är likbent. Sätt in båda sidorna 7,2 cm och vinkeln \(110^\circ\) i cosinussatsen.',
    '4.288': r'Alla tre sidorna är kända. Vilken sida ligger mitt emot \(v\)? Den ska stå ensam i vänsterledet.',
    '4.289': r'Skriv cosinussatsen med sidan mitt emot \(v\) i vänsterledet och lös ut \(\cos v\).',
    '4.309': r'Sätt in 7,0 cm, 10,0 cm och \(\cos60^\circ=0{,}5\) i cosinussatsen.',
    '4.312': 'Vinkeln mellan sidorna 5,0 cm och 7,0 cm ligger mitt emot sidan 8,0 cm.',
    '4.419': 'Vinkeln mellan de givna sidorna står i figuren. Den tredje sidan ligger mitt emot den vinkeln.',
    '4.430': r'I cosinussatsen blir \(\cos90^\circ=0\). Vad finns kvar av formeln?',
    '4.446': r'Sätt in \(\cos90^\circ=0\) i cosinussatsen. Då försvinner sista termen.',
    '4.447': r'Med \(\cos90^\circ=0\) blir cosinussatsen samma sak som Pythagoras sats.',
    '4.461': r'Sista termen \(2ab\cos90^\circ\) blir 0. Dra roten ur \(c^2\) på slutet.',
    '4.463': r'Vinkeln \(60^\circ\) ligger mellan sidorna 9 cm och 12 cm. Vilket exakt värde har \(\cos60^\circ\)?',
    '4.464': r'Vad blir \(2\cdot5\cdot12\cdot\cos90^\circ\)? Dra sedan roten ur \(c^2\).',
    '4.520': r'Vilken sida ligger mitt emot vinkeln \(60^\circ\)?',
    '4.523': 'Vilken av de tre sidorna ligger mitt emot vinkeln som söks?',
    '4.524': r'Vinklarna mitt emot de två diagonalerna är tillsammans \(180^\circ\). Vad händer om du adderar de två cosinussambanden?',
    '4.552': r'Bestäm en vinkel som triangeln \(ABC\) och triangeln \(ACM\) har gemensam.',
    '4.553': r'Vinkeln i triangeln vid \(B\) är inte \(60^\circ\). Hur stor blir den när vandraren svänger \(60^\circ\)?',
    '4.558': r'Du behöver inte beräkna \(x\) som decimaltal. Det räcker med \(x^2\) i båda satserna.',
    '4.566': r'\(H\) ligger på förlängningen av \(BA\), bortom \(A\). Bestäm först vinkeln \(A\) i triangeln.',
    '4.610': r'Diagonalen \(BD\) delar parallellogrammen i två trianglar där alla sidor är kända.',
    '5.14': r'Triangeln är inte rätvinklig. Vinkeln \(60^\circ\) ligger mellan de två kända sidorna.',
}
