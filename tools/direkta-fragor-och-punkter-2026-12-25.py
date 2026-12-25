r"""Kvalitetslyftet omgång 281: frågor med verb i stället för "fartökningens tid", och punkter som går att läsa.

(4,14), (7,24,5) skrivs (4, 14) och (7; 24,5). Lådprincipens sista steg säger varför en till räcker.

    python -X utf8 tools/direkta-fragor-och-punkter-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

TAL = r'5\cdot10^{14}'
LADA = ('<p class="facit-rubrik">En till än i det värsta fallet räcker</p>', '<p class="facit-rubrik">Nu är alla lådor fulla, så nästa räcker</p>')
BYT = {
    'fy1': {
        '2.18': [('Vilken volym upptar varje metall för sig?', 'Vilken volym har varje metall för sig?')],
        '2.77': [('Vilken volym upptar själva järnet?', 'Vilken volym har själva järnet?')],
        '2.89': [('Hur stor volym upptar en mol', 'Hur stor volym har en mol')],
        '2.117': [('Hur stor volym upptar 88,0 g titan?', 'Hur stor volym har 88,0 g titan?')],
        '3.6': [('Hur lång tid tar en fartökning på 150 km/h?', 'Hur lång tid tar det att öka farten med 150 km/h?'),
                ('Hur långt färdas raketen under en fartökning från stillastående till 150 km/h med denna acceleration?',
                 'Raketen startar från stillastående. Hur långt har den färdats när farten är 150 km/h?')],
        '3.195': [('Hur lång tid tar fartökningen från 11 till 21 m/s?', 'Hur lång tid tar det att öka farten från 11 till 21 m/s?'),
                  ('Hur lång tid tar fartökningen från 31 till 41 m/s?', 'Hur lång tid tar det att öka farten från 31 till 41 m/s?')],
        '3.370': [(rf'Elektroner har konstant acceleration från stillastående på \({TAL}\) m/s² längs 15 cm. Bestäm slutfarten.',
                   rf'En elektron startar från stillastående och har den konstanta accelerationen \({TAL}\) m/s² på en 15 cm lång sträcka. Bestäm slutfarten.'),
                  ('Hur lång tid tar elektronernas fartökning?', 'Hur lång tid tar det för elektronen att nå slutfarten?'),
                  ('har konstant acceleration 5·10¹⁴ m/s² under en sträcka på 15 cm. Hur lång tid tar accelerationen?',
                   rf'har den konstanta accelerationen \({TAL}\) m/s² på en 15 cm lång sträcka. Hur lång tid tar det för elektronen att nå slutfarten?'),
                  ('Hur lång tid tar accelerationen?', 'Hur lång tid tar det för elektronen att nå slutfarten?'),
                  ('Vilken fart har elektronerna från början?', 'Vilken fart har elektronen från början?'),
                  ('Vilken medelfart har elektronerna under fartökningen?', 'Vilken medelfart har elektronen medan farten ökar?')],
        '3.386': [('Bestäm AC.', 'Bestäm sträckan AC.'),
                  ('Hur lång tid tar den andra bilens fartökning från 11 m/s i A till 29 m/s i C?', 'Hur lång tid tar det för den andra bilen att köra från A till C?')],
        '4.93': [('Hur många dygn tar en fartökning på 900 m/s?', 'Hur många dygn tar det att öka farten med 900 m/s?')],
        '5.95': [('Hur mycket av den frigjorda lägesenergin återfinns som rörelseenergi?', 'Hur mycket av den frigjorda lägesenergin har blivit rörelseenergi?')],
    },
    'ma1': {
        '0.831': [(r'(2,\,7)\), (4,14), (7,24,5)', r'(2,\,7)\), \((4,\,14)\) och \((7;\,24{,}5)\)'), (r'(2,\,7)\), (4,13), (7,22)', r'(2,\,7)\), \((4,\,13)\) och \((7,\,22)\)')],
        '2.204': [(r'Beskriv vad som händer med modellernas inbördes ordning när \(x\) växer.', r'Jämför modellernas värden. Vad händer när \(x\) växer?')],
    },
    'matf1': {
        **{i: [LADA] for i in '1.38 1.59 1.120 1.133 1.135 1.150 1.506 1.610 1.611 1.612 1.613 1.617 1.621 1.622 1.624 1.777 1.778 1.779'.split()},
        '1.776': [(LADA[0], '<p class="facit-rubrik">Nästa tröja räcker</p>')],
        '1.810': [('Reservera en plats</p><p>Skiftnyckeln upptar en plats. Av de sex övriga tillåtna verktygen behövs fyra.',
                   'Skiftnyckeln tar en av de fem platserna</p><p>Lödkolven räknas bort. Då ska fyra av de sex andra verktygen väljas.')],
    },
    'mato1': {
        '2.1686': [(r'(0{,}5,\,2)', r'(0{,}5;\,2)')],
        '2.1819': [(r'(6{,}5,\,0)', r'(6{,}5;\,0)')],
        '2.1825': [(r'(3{,}5,\,7)', r'(3{,}5;\,7)')],
        '4.532': [('Använd triangelns tredje vinkel för att få stigarnas längder</p><p>Toppvinkeln är \\(180^\\circ-40^\\circ-65^\\circ=75^\\circ\\). Använd \\(AB\\) som känd sida i sinussatsen.</p>',
                   'Vinkelsumman i en triangel är \\(180^\\circ\\)</p><div class="facit-matte">\\[C=180^\\circ-40^\\circ-65^\\circ=75^\\circ\\]</div></li><li><p class="facit-rubrik">Sinussatsen: \\(\\dfrac{a}{\\sin A}=\\dfrac{b}{\\sin B}\\)</p><p>Sidan \\(AB\\) och vinkeln \\(C\\) är kända.</p>'),
                  ('Jämför vägen via \\(C\\) med den direkta vägen</p><p>Lägg ihop de två stigdelarna och dra bort 80 m. Behåll extra decimaler tills du avrundar.</p>',
                   'Jämför stigen med sträckan \\(AB\\)</p><p>Lägg ihop de två delarna av stigen och dra bort 80 m.</p>'),
                  ('<strong>Svar:</strong> 48,30 m.', '<strong>Svar:</strong> Stigen är cirka 48,30 m längre.')],
    },
    'mato2': {'1.642': [(r'(0,\,1{,}5)', r'(0;\,1{,}5)')]},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for id_, rader in kort.items():
            q = k.kopia(id_)
            if ersatt(q, rader):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
