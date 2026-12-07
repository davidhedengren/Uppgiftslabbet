"""Språkomskrivning Ma3c sinussatsen (8 december 2026), omgång 10.

Äldre kort hade ”mittemot” som preposition (ska vara ”mitt emot”), krångliga meningar som ”Från två punkter A och B
på en rak strand är avståndet 120 m”, ”Beräkna sidan x från det kända sida–vinkel-paret”, ”vänt på
sinusfaktorerna” och metatext om figuren (”Figuren är ett exempel, inte gränsfallet”). Svaren ändras inte.
"""

BYT = {
    '4.52': [('där a och b ligger mittemot A respektive B?', 'där a och b ligger mitt emot A respektive B?')],
    '4.72': [('ligger mittemot vinklarna', 'ligger mitt emot vinklarna'),
             ('Vilken ordning på sidornas längder är korrekt?', 'Hur ska sidorna ordnas efter längd?')],
    '4.97': [('Bestäm längden av triangelns längsta sida.', 'Hur lång är triangelns längsta sida?')],
    '4.117': [(r'\(a=8\) cm, \(A=42^\circ\), \(B=71^\circ\). Bestäm sidan b.', r'\(a=8\) cm, \(A=42^\circ\) och \(B=71^\circ\). Bestäm sidan \(b\).')],
    '4.273': [('Från två punkter A och B på en rak strand är avståndet 120 m. En boj C syns under vinklarna \\(38^\\circ\\) från A och \\(67^\\circ\\) från B, mätta mot sträckan AB.',
               'Två punkter A och B på en rak strand ligger 120 m från varandra. En boj C syns från A i en riktning som bildar \\(38^\\circ\\) med AB och från B i en riktning som bildar \\(67^\\circ\\) med AB.')],
    '4.290': [(r'Bestäm den markerade sidan \(x\) med sinussatsen.', r'Bestäm sidan \(x\).')],
    '4.291': [(r'Beräkna sidan \(x\) från det kända sida–vinkel-paret.', r'Hur lång är sidan \(x\)?')],
    '4.443': [(r'I en triangel är sidan 5 cm mot vinkeln \(30^\circ\). En annan sida ligger mot vinkeln \(90^\circ\). Bestäm den andra sidan.',
               r'I en triangel ligger sidan 5 cm mitt emot vinkeln \(30^\circ\). Hur lång är sidan mitt emot vinkeln \(90^\circ\)?')],
    '4.493': [(r'Sidan \(a\) mittemot \(A\)', r'Sidan \(a\) mitt emot \(A\)'), (r'sidan \(b\) mittemot \(B\)', r'sidan \(b\) mitt emot \(B\)')],
    '4.527': [(r'Vinkeln mittemot sidan \(b\)', r'Vinkeln mitt emot sidan \(b\)')],
    '4.528': [(r'Hon har vänt på sinusfaktorerna. Beräkna det korrekta värdet på \(b\).',
               r'Hon har bytt plats på de två sinusvärdena. Vilket är det rätta värdet på \(b\)?')],
    '4.534': [('Sidorna a och b, mittemot dessa vinklar, är tillsammans 20 cm.', 'Sidorna a och b, mitt emot dessa vinklar, är tillsammans 20 cm.')],
    '4.536': [('Sidorna a och b ligger mittemot A respektive B.', 'Sidorna a och b ligger mitt emot A respektive B.'),
              ('Figuren visar en möjlig form.', 'Figuren visar ett av fallen.')],
    '4.537': [('Sidan b, mittemot B, är 10 cm.', 'Sidan b, mitt emot B, är 10 cm.'),
              ('Figuren är ett exempel, inte gränsfallet.', 'Figuren visar ett exempel.')],
    '4.538': [('Figuren visar en av formerna.', 'Figuren visar en av dem.')],
    '4.540': [('Vinkeln upp till takpunkten C är 40° från A och 65° från B. Hur högt över marken ligger C?',
               'Takets högsta punkt C syns under höjdvinkeln 40° från A och 65° från B. Hur högt över marken ligger C?')],
    '4.543': [('Bestäm sidan c mittemot C.', 'Bestäm sidan c mitt emot C.')],
    '4.546': [('och har B &gt; 90°? Figuren visar en möjlig form.', 'och har en trubbig vinkel B? Figuren visar ett av fallen.')],
}

M = ('mittemot', 'mitt emot')  # prepositionen skrivs isär, även i figurernas beskrivningar
for _id in ['4.494', '4.530', '4.531', '4.542', '4.548']:
    BYT[_id] = [M]
BYT['4.527'].append(M)
BYT['4.528'].append(M)

KG = {}
