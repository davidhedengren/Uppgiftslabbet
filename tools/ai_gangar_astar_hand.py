"""Handskrivna delar till bygg-ai-gangar-astar-2026-12-02.py: uppgifter där även talen eller uttagsordningen är nya."""

TD = '<td style="text-align:left">'


def rad(*x):
    return '<tr>' + ''.join(f'{TD}{c}</td>' for c in x) + '</tr>'


# Vägar och summor översätts inte automatiskt i dessa
HELT_FOR_HAND = {'2.09', '2.17', '2.28', '2.174'}

# Blå rutor (”Utforskad”) i 2.09: rutorna som girig bäst först har tagit ut när öppna listan är P, Q, R och S
UTFORSKADE = {'2.09': ('F1', 'E1', 'D1', 'C1', 'B1', 'A1', 'A2', 'A3', 'A4', 'B4')}

# Nya numeriska svar per delkort
SVAR = {'2.19': {'a': 16}, '2.76': {'b': 12}, '2.174': {'a': 6, 'b': 4}}

HAND = {
    '2.09': [
        (rad('P', 3, 11), rad('P', 5, 9)), (rad('Q', 13, 9), rad('Q', 11, 7)), (rad('R', 2, 12), rad('R', 3, 11)),
        ('P: h(n)=11, f(n)=14; Q: h(n)=9, f(n)=22; R: h(n)=12, f(n)=14;',
         'P: h(n)=9, f(n)=14; Q: h(n)=7, f(n)=18; R: h(n)=11, f(n)=14;'),
        ('P har h(n)=11,', 'P har h(n)=9,'), ('Q har h(n)=9, f(n)=22', 'Q har h(n)=7, f(n)=18'),
        ('R har h(n)=12,', 'R har h(n)=11,'),
    ],
    '2.17': [
        (rad('C1', 'C2 (2, 5, 7), D2') + rad('C2', 'B2 (3, 4, 7), C3 (3, 4, 7), D2') + rad('B2', 'A2 (4, 3, 7), C3, D2')
         + rad('A2', 'A3 (5, 2, 7), C3, D2') + rad('A3', 'C3, D2') + rad('C3', 'C4 (4, 3, 7), D2, D3 (4, 5, 9)')
         + rad('C4', 'B4 (5, 2, 7), C5 (5, 2, 7), D2, D3, D4 (5, 4, 9)') + rad('B4', 'B5 (6, 1, 7), C5, D2, D3, D4')
         + rad('B5', 'A5 (7, 0, 7), C5, D2, D3, D4'),
         rad('C1', 'B1 (2, 5, 7), D2') + rad('B1', 'D2') + rad('D2', 'D3 (2, 5, 7)')
         + rad('D3', 'C3 (3, 4, 7), D4 (3, 4, 7)') + rad('C3', 'B3 (4, 3, 7), D4')
         + rad('B3', 'A3 (5, 2, 7), B4 (5, 2, 7), D4') + rad('A3', 'B4, D4') + rad('B4', 'B5 (6, 1, 7), D4')
         + rad('B5', 'A5 (7, 0, 7), C5 (7, 2, 9), D4')),
        ('B2 före C3 leder in i en återvändsgränd', 'C1 och A3 leder in i återvändsgränder'),
        ('B2 och C3 har samma f(n) och h(n). B2 kommer först i bokstavsordning, så A* går B2 → A2 → A3. A3 ligger nära '
         'målet men har en vägg på höger sida. Därefter fortsätter A* från C3.',
         'C1 och D2 har samma f(n) och h(n). C1 kommer först i bokstavsordning, men den gången slutar i B1. Därefter '
         'fortsätter A* från D2. På samma sätt tas A3 ut före B4. A3 ligger nära målet men har en vägg på höger sida.'),
        ('D1, C1, C2, B2, A2, A3, C3, C4, B4, B5, A5', 'D1, C1, B1, D2, D3, C3, B3, A3, B4, B5, A5'),
        ('D1 → C1 → C2 → C3 → C4 → B4 → B5 → A5', 'D1 → D2 → D3 → C3 → B3 → B4 → B5 → A5'),
        ('B2, A2 och A3', 'C1, B1 och A3'), ('"B2, A2, A3"', '"C1, B1, A3"'),
    ],
    '2.19': [
        ('Labyrinten har 18 vita rutor', 'Labyrinten har 16 vita rutor'), ('Svar:</strong> 18 rutor', 'Svar:</strong> 16 rutor'),
        ('BFS tar ut 18 rutor', 'BFS tar ut 16 rutor'), ('tar ut alla 18 ', 'tar ut alla 16 '),
    ],
    '2.28': [
        (rad('C1', 1, 6, 7) + rad('C2', 2, 5, 7) + rad('C3', 3, 4, 7) + rad('B3', 4, 3, 7) + rad('A3', 5, 2, 7)
         + rad('A4', 6, 1, 7),
         rad('A1', 1, 4, 5) + rad('B2', 1, 4, 5) + rad('C2', 2, 5, 7) + rad('C3', 3, 4, 7) + rad('C4', 4, 3, 7)
         + rad('B4', 5, 2, 7) + rad('A4', 6, 1, 7)),
        ('B1, C1, C2, C3, B3, A3, A4, A5', 'B1, A1, B2, C2, C3, C4, B4, A4, A5'),
        ('A2 (f(n) = 9), B4 (f(n) = 7), C4 (f(n) = 7), D2 (f(n) = 9)',
         'A3 (f(n) = 9), C5 (f(n) = 7), D2 (f(n) = 9), D4 (f(n) = 9)'),
        ('A2, B4, C4, D2', 'A3, C5, D2, D4'),
        ('B4 ligger kvar', 'C5 ligger kvar'), ('ut före B4', 'ut före C5'), ('och B4 har h(n) = 2', 'och C5 har h(n) = 2'),
        ('B4 kan inte nå', 'C5 kan inte nå'), ('skillnad: B4 har', 'skillnad: C5 har'),
    ],
    # 2.58 och 2.76 hade g-värden som inte gick att få i labyrinten (Q låg 4 steg från start men hade g(n) = 3)
    '2.58': [
        ('Q i D2: 0 + 3 = 3', 'Q i C2: 1 + 3 = 4'), ('Q: 3 + 3 = 6', 'Q: 3 + 4 = 7'),
        ('P har samma h(n) men högre g(n), f(n) = 9.', 'P har lägre h(n) men f(n) = 9, högre än Q:s 7.'),
        ('Q har lägst f(n) = 6.', 'Q har lägst f(n) = 7.'),
    ],
    '2.76': [
        (rad('P', 5), rad('P', 7)), (rad('Q', 6), rad('Q', 9)), (rad('R', 4), rad('R', 5)),
        ('P: 5 + 3 = 8. Q: 6 + 3 = 9. R: 4 + 3 = 7.', 'P: 7 + 3 = 10. Q: 9 + 3 = 12. R: 5 + 3 = 8.'),
        ('Q: 6 + 3 = 9.', 'Q: 9 + 3 = 12.'), ('Svar:</strong> 9.', 'Svar:</strong> 12.'),
        ('P har f(n) = 5 + 3 = 8, högre än R:s 7.', 'P har f(n) = 7 + 3 = 10, högre än R:s 8.'),
        ('Q har högst g(n) och f(n) = 9.', 'Q har högst g(n) och f(n) = 12.'), ('lägst f(n) = 7, eftersom', 'lägst f(n) = 8, eftersom'),
    ],
    '2.174': [
        ('P ligger i F4 och målet i E7: 1 + 3 = 4', 'P ligger i D2 och målet i E7: 1 + 5 = 6'),
        ('Q ligger i D5 och målet i E7: 1 + 2 = 3', 'Q ligger i C5 och målet i E7: 2 + 2 = 4'),
        ('Svar:</strong> 4.', 'Svar:</strong> 6.'), ('Svar:</strong> 3.', 'Svar:</strong> 4.'),
        ('h(P) = 4, h(Q) = 3.', 'h(P) = 6, h(Q) = 4.'), ('h(P) = 4, högre än h(Q) = 3', 'h(P) = 6, högre än h(Q) = 4'),
        ('h(Q) = 3. Det är', 'h(Q) = 4. Det är'),
        ('till P (F4) går en väg utan omväg: F1 → F2 → F3 → F4.', 'till P (D2) går en väg utan omväg: F1 → F2 → E2 → D2.'),
        ('till Q (D5) går en väg utan omväg: F1 → F2 → F3 → E3 → E4 → D4 → D5. Den har 6 steg',
         'till Q (C5) går en väg utan omväg: F1 → F2 → F3 → F4 → E4 → E5 → D5 → C5. Den har 7 steg'),
        ('3 + 4 = 7, f(Q) = g(Q) + h(Q) = 6 + 3 = 9', '3 + 6 = 9, f(Q) = g(Q) + h(Q) = 7 + 4 = 11'),
        ('f(Q) = 9, högre än f(P) = 7', 'f(Q) = 11, högre än f(P) = 9'), ('f(P) = 7. Det är', 'f(P) = 9. Det är'),
    ],
}
