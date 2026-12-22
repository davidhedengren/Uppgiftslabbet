r"""Kvalitetslyft fas 5, Ma2c: fyra ord i facit i områden som redan är klara (2026-12-22).

Inventeringen letade bara efter ”ungefär” och ”dessutom” med liten bokstav i rubrikfria facit. När den skärptes hittades
fyra förekomster i facit som fas 5 redan har gått igenom: ”ungefär” i svarsraderna i 2.1132, 2.1137 och 2.1152 och
”Dessutom” i prövningen i 1.345. Orden byts mot ”cirka” och ”Siffrorna stämmer också”. Inget annat ändras.

Kör: python3 tools/fas5-ma2-cirka-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

FIL = Path(__file__).parent.parent / 'uppgifterma2.js'
BYTEN = [
    ('Det tar ungefär 2,02 s', 'Det tar cirka 2,02 s'),
    ('Varje katet är ungefär 7,1 cm', 'Varje katet är cirka 7,1 cm'),
    ('Svar:</strong> Ungefär 6,2 cm', 'Svar:</strong> Cirka 6,2 cm'),
    (r'<p>Dessutom är \\(6+8+2=16\\) och \\(8=6+2\\).</p>',
     r'<p>Siffrorna stämmer också: \\(6+8+2=16\\) och \\(8=6+2\\).</p>'),
]

src = FIL.read_text(encoding='utf-8')
for gammal, ny in BYTEN:
    assert src.count(gammal) == 1, (gammal, src.count(gammal))
    src = src.replace(gammal, ny)
if '--skriv' in sys.argv:
    with open(FIL, 'w', encoding='utf-8', newline='') as f:
        f.write(src)
    print('skrivet', FIL.name)
else:
    print(len(BYTEN), 'byten kontrollerade')
