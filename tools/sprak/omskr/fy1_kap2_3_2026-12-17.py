# Fy1 kapitel 2 och 3, kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_kap2_3_2026-12-17.py [--skriv]
#
# Alla 1047 kort i kapitel 2 och 3 är genomlästa. Talen och sammanhangen var redan bra. Kvar var ”väger” om massa
# (det tidigare språkpasset tog bara mönstret ”väger 50 g”). Verbet om att väga något på en våg står kvar.
# Kör om skriptet: byten som redan är gjorda hoppas över.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import kor

ERS = {
    '2.105': [('Därför väger P mindre än en massiv bit med samma yttervolym.', 'Därför har P mindre massa än en massiv bit med samma yttervolym.')],
    '2.190': [('När samma flaska fylls med en okänd vätska väger den 89,22 g.', 'När samma flaska fylls med en okänd vätska har den massan 89,22 g.')],
    '2.193': [('Kvicksilvret väger mer än vattnet, men volymerna är lika stora.', 'Kvicksilvret har större massa än vattnet, men volymerna är lika stora.')],
    '2.200': [('Då väger kopparn 820 − x gram.', 'Då är kopparns massa 820 − x gram.')],
    '2.328': [('Med 200 cm³ vätska i väger den 330 g.', 'Med 200 cm³ vätska i har den massan 330 g.')],
    '2.365': [('Då väger blyet 52,0 − x gram.', 'Då är blyets massa 52,0 − x gram.')],
    '2.366': [('En viss volym fett väger därför mindre än lika mycket skummjölk,', 'En viss volym fett har därför mindre massa än samma volym skummjölk,')],
    '2.368': [('Tillsammans väger de 120 g.', 'Tillsammans har de massan 120 g.'),
              ('Hur mycket väger stenen?', 'Hur stor massa har stenen?'),
              ('Då väger isen 120 − x gram.', 'Då är isens massa 120 − x gram.')],
    '2.370': [('Balsaträet väger då 9,6 − 7,8 ≈ 1,8 g.', 'Balsaträet har då massan 9,6 − 7,8 ≈ 1,8 g.')],
    '2.372': [('Då väger guldet 1000 − x gram.', 'Då är guldets massa 1000 − x gram.')],
    '2.373': [('Vattnet väger x gram.', 'Vattnet har massan x gram.')],
    '2.374': [('Luften i porerna väger nästan ingenting,', 'Luften i porerna har nästan ingen massa,')],
    '2.375': [('En kropp som flyter tränger undan lika stor massa vätska som den själv väger.', 'En kropp som flyter tränger undan lika stor massa vätska som den själv har.')],
    '2.377': [('Nu väger den 244,0 g.', 'Nu har den massan 244,0 g.'),
              ('Vattnet som stannar kvar i de öppna porerna väger 244,0 − 216,0 = 28,0 g.', 'Vattnet som stannar kvar i de öppna porerna har massan 244,0 − 216,0 = 28,0 g.')],
    # Kapitel 3, st_diagram: tangentformuleringen som språkkontrollen (sprak-toppklass) inte godtar, och två korttexter
    # som var ordagrant lika andra kort i området (3.240 = 3.242, 3.265 = 3.268).
    '3.410': [('Diagrammet visar en vagns läge. Den streckade linjen är tangent till kurvan vid t = 2 s.', 'Diagrammet visar en vagns läge. Tangenten till kurvan vid t = 2 s är streckad.')],
    '3.454': [('Den blå kurvan visar en vagns position. Den streckade linjen är tangent till kurvan vid 4 s.', 'Diagrammet visar en vagns position. Tangenten till kurvan vid 4 s är streckad.')],
    '3.742': [('Den blå kurvan visar läget för en bil som bromsar. Den streckade linjen är tangent till kurvan vid t = 2 s och går', 'Diagrammet visar läget för en bil som bromsar. Tangenten till kurvan vid t = 2 s är streckad och går')],
    '3.810': [('Diagrammet visar motorcykelns läge. Den streckade linjen är tangent till kurvan vid t = 4 s.', 'Diagrammet visar motorcykelns läge. Tangenten till kurvan vid t = 4 s är streckad.')],
    '3.242': [('<p>Diagrammet visar ett föremåls läge som funktion av tiden.</p>', '<p>Diagrammet visar en radiostyrd bils läge längs en rak bana.</p>'),
              ('<p>Bestäm hastigheten.</p>', '<p>Bestäm bilens hastighet.</p>')],
    '3.268': [('<p>Diagrammet visar ett föremåls läge.</p>', '<p>Diagrammet visar läget för en cyklist på en rak väg.</p>'),
              ('<p>Bestäm hastigheten.</p>', '<p>Bestäm cyklistens hastighet.</p>')],
}

kor('fy1', ERS, '--skriv' in sys.argv)
