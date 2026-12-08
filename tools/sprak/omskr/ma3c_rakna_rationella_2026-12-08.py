"""Språkomskrivning Ma3c rakna_rationella (8 december 2026), omgång 13.

Definitionsfrågorna i 1.204 och 1.885 får lärarens formulering ”Ange för vilka x uttrycket inte är definierat.”
i ett eget stycke efter uttrycket. 1.854 och 1.921 blir mindre stela (i 1.854 står meningen om att delningen går jämnt upp kvar, se FELMONSTER #1.854), och svarsinstruktionen i 1.922 flyttas
till kgInstruktion. Svaren ändras inte.
"""

BYT = {
    '1.204': [('<p>Bestäm alla reella x-värden för vilka uttrycket</p>', '<p>Uttrycket är</p>'),
              ('<p>inte är definierat. Motivera att inga värden saknas.</p>',
               r'<p>Ange för vilka \(x\) uttrycket inte är definierat. Motivera att du har fått med alla värden.</p>')],
    '1.885': [(r'<p>För vilka värden på \(x\) saknar uttrycket ett värde? \[', r'<p>Uttrycket är \['),
              (r'.\]</p>', r'\]</p><p>Ange för vilka \(x\) uttrycket inte är definierat.</p>')],
    '1.854': [(r'Ett rep är \(\dfrac{x^2-1}{6}\) m långt. Det delas', r'Ett rep som är \(\dfrac{x^2-1}{6}\) m långt delas'),
              (r' m långa (\(x\gt1\)). Delningen går jämnt upp, utan någon rest. Hur', r' m långa, där \(x\gt1\). Delningen går jämnt upp, utan någon rest. Hur')],
    '1.921': [(' Inga pauser görs.', ' Cyklisten stannar inte på vägen.')],
    '1.922': [(r' Antalet \(n\) är ett positivt heltal. Svara med ett uttryck i kr.</p>', '</p>')],
}

KG = {'1.922': {'': 'Svara med ett uttryck i kr.'}}
