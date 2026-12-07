"""Språkomskrivning Ma3c trig_ratvinkliga (8 december 2026), omgång 9.

Äldre kort i området hade myndighetssvenska och översättningsspråk: "mäts höjdvinkeln till", "befinner sig … i en
riktning som bildar 35° mot horisontalplanet", "elevationsvinkeln", "En cirkel omskrivs en regelbunden femhörning",
"alltså snett åt sydost", "Konstruera situationen", "mittemot" och "utan räknare" i en uppgift som redan har räknaren
avstängd. Svaren ändras inte. Mängdträningskorten står kvar.
"""

BYT = {
    '4.43': [('Från en punkt 20 m från foten av ett torn mäts höjdvinkeln till tornets topp till 25°. Marken är plan. Bestäm tornets höjd.',
              'Ali står 20 m från foten av ett torn och ser tornets topp under höjdvinkeln 25°. Hur högt är tornet?')],
    '4.51': [('Bestäm längden av de båda kateterna.', 'Hur långa är kateterna?')],
    '4.53': [('En vandringsstig går 80 m horisontellt och stiger samtidigt 12 m.',
              'En vandringsstig stiger 12 m på en sträcka av 80 m längs marken.'),
             (r'Bestäm stigens lutningsvinkel \(v\).', r'Hur stor är stigens lutningsvinkel \(v\)?')],
    '4.56': [(r'I en rätvinklig triangel är den katet som ligger intill vinkeln \(52^\circ\) lika med 8,6 cm. Bestäm hypotenusans längd.',
              r'I en rätvinklig triangel är kateten intill vinkeln \(52^\circ\) 8,6 cm lång. Hur lång är hypotenusan?')],
    '4.61': [(r'Bestäm den spetsiga vinkel \(v\) som ligger mittemot kateten 3,6 cm.',
              r'Hur stor är vinkeln \(v\) mitt emot kateten 3,6 cm?')],
    '4.68': [('En takstol bildar en likbent triangel. Varje sned taksida är 5,2 m och vinkeln mellan taksidorna vid nocken är 74°.',
              'En takstol har formen av en likbent triangel. De sneda sidorna är 5,2 m och vinkeln mellan dem i nocken är 74°.'),
             ('Bestäm takstolens bredd.', 'Hur bred är takstolen?')],
    '4.102': [('Från en punkt 30 m från ett torn mäts höjdvinkeln till 38°. Bestäm tornets höjd.',
               'Tornets topp syns under höjdvinkeln 38° från en punkt på marken 30 m från tornet. Bestäm tornets höjd.')],
    '4.114': [('En drönare befinner sig 120 m från en observatör i en riktning som bildar 35° mot horisontalplanet. Bestäm drönarens höjd över observatörens nivå.',
               'Sara ser en drönare under höjdvinkeln 35°. Avståndet till drönaren är 120 m räknat i rak linje. Hur högt över Saras ögon flyger drönaren?')],
    '4.250': [(r'En mast står vertikalt. Från en punkt 35 m från mastens fot mäts höjdvinkeln till toppen till \(58^\circ\). Konstruera situationen och bestäm mastens höjd.',
               r'Från en punkt 35 m från foten av en mast ser man mastens topp under höjdvinkeln \(58^\circ\). Rita en figur och bestäm mastens höjd.')],
    '4.308': [('Från en punkt 30 m från ett torn mäts höjdvinkeln till tornets topp till 35°. Marken är horisontell. Bestäm tornets höjd.',
               'Ett torn står på plan mark. När man står 30 m från tornet är höjdvinkeln till toppen 35°. Hur högt är tornet?')],
    '4.431': [('sidan mittemot vinkeln', 'sidan mitt emot vinkeln')],
    '4.474': [('Bestäm sexhörningens area exakt, med hjälp av exakta trigonometriska värden.', 'Bestäm sexhörningens area exakt.')],
    '4.487': [('Hur bred måste rampen vara horisontellt?', 'Hur långt sträcker sig rampen längs marken?')],
    '4.488': [('Ett flygplan flyger med farten 390 km/h i en vinkel på 6,0° snett nedåt.',
               'Ett flygplan går ner för landning med farten 390 km/h. Det sjunker i vinkeln 6,0° mot marken.')],
    '4.489': [('En ubåt på 24 m djup kör med farten 14 km/h snett uppåt i vinkeln 5,0° mot horisontalplanet.',
               'En ubåt på 24 m djup stiger mot ytan med farten 14 km/h. Den går uppåt i vinkeln 5,0° mot vattenytan.')],
    '4.490': [(' söder om öst–västlinjen, alltså snett åt sydost.', ' söder om öst–västlinjen.')],
    '4.491': [('Från en punkt A är elevationsvinkeln till toppen av ett torn 32,1°. Från en punkt B, 150 m närmare tornet, är den 36,5°. Bestäm tornets höjd.',
               'Från punkten A ser man toppen av ett torn under höjdvinkeln 32,1°. Från punkten B, som ligger 150 m närmare tornet, är höjdvinkeln 36,5°. Hur högt är tornet?')],
    '4.492': [('En cirkel omskrivs en regelbunden femhörning med sidan 5,0 cm. Bestäm cirkelns radie.',
               'En regelbunden femhörning med sidan 5,0 cm är inskriven i en cirkel. Bestäm cirkelns radie.')],
    '4.585': [('En 5,0 m lång stege står lutad mot en vertikal vägg.', 'En 5,0 m lång stege lutar mot en vägg.')],
    '4.588': [(r'Bestäm kateterna \(a\) och \(b\) exakt, utan räknare.', r'Bestäm kateterna \(a\) och \(b\) exakt.')],
    '4.589': [('a) Vilken vinkel bildar vägen med horisontalplanet?', 'a) Hur stor är vägens lutningsvinkel?')],
}

KG = {}
