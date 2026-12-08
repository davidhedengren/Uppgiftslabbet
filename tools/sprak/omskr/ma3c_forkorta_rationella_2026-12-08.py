"""Språkomskrivning Ma3c forkorta_rationella (8 december 2026), omgång 14.

”Vilka värden på x är inte tillåtna i uttrycket?” i 1.1086–1.1091 får lärarens formulering ”Ange för vilka x uttrycket
inte är definierat.” (felrapport Ma3 1.28). 1.502 får hela meningar i stället för etiketterna ”Förenklat uttryck” och
”x-värde där …”, och 1.03 börjar som lärarens prov. Svaren ändras inte.
"""

TILLATNA = [('Vilka värden på x är inte tillåtna i uttrycket?', r'Ange för vilka \(x\) uttrycket inte är definierat.')]

BYT = {
    '1.502': [(r'<p>Förenkla \(\frac{x^2-4x}{x-4}\). Ange också för vilket \(x\) uttrycket inte är definierat.</p><p>a) Förenklat uttryck<br>b) \(x\)-värde där uttrycket inte är definierat</p>',
               r'<p>Uttrycket är \(\frac{x^2-4x}{x-4}\).</p><p>a) Förenkla uttrycket.<br>b) Ange för vilket \(x\) uttrycket inte är definierat.</p>')],
    '1.03': [('<p>Det rationella uttrycket</p>', '<p>Uttrycket är</p>'),
             (r'<p>är inte definierat för alla reella \(x\).</p>', '')],
}
for _id in ('1.1086', '1.1087', '1.1088', '1.1089', '1.1090', '1.1091'):
    BYT[_id] = TILLATNA

KG = {}
