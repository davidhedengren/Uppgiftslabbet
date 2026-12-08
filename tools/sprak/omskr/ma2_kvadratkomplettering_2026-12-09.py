"""Språkomskrivning Ma2 kvadratkomplettering (9 december 2026), omgång 9 i den löpande Ma2-påfyllnaden.

Sex kort skrev ”Funktionen f ges av f(x) = …” (2.88 och 2.195 även i delkort b), 2.190 slutade med ”Endast svar krävs.”
och 2.1233 skrev ”där minimipunkten är markerad”. Svaren ändras inte.
"""

BYT = {
    '2.88': [(r'Funktionen \(f\) ges av \(f(x)=2x^2-8x+3\).', r'Funktionen är \(f(x)=2x^2-8x+3\).'),
             (r'Funktionen \(f\) ges av \(f(x)=2(x-2)^2-5\).', r'Funktionen är \(f(x)=2(x-2)^2-5\).')],
    '2.190': [('<p><em>Endast svar krävs.</em></p>', '')],
    '2.195': [(r'Funktionen \(f\) ges av \(f(x)=x^2+6x-2\).', r'Funktionen är \(f(x)=x^2+6x-2\).'),
              (r'Funktionen \(f\) ges av \(f(x)=(x+3)^2-11\).', r'Funktionen är \(f(x)=(x+3)^2-11\).')],
    '2.585': [(r'Funktionen \(f\) ges av \(f(x)=(x-4)^2+2\).', r'Funktionen är \(f(x)=(x-4)^2+2\).')],
    '2.1007': [(r'Funktionen \(f\) ges av \(f(x)=(x+1)^2-6\).', r'Funktionen är \(f(x)=(x+1)^2-6\).')],
    '2.1230': [(r'Funktionen \(f\) ges av \(f(x)=-x^2+4x+1\).', r'Funktionen är \(f(x)=-x^2+4x+1\).')],
    '2.1233': [('där minimipunkten är markerad', 'med minimipunkten utsatt')],
}
