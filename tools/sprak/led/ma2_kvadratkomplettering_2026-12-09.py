"""Ledtrådar Ma2 kvadratkomplettering (9 december 2026), omgång 9 i den löpande Ma2-påfyllnaden.

Många ledtrådar skrev x, (x+4)², (x−4)² och b utan LaTeX (2.19, 2.88, 2.375, 2.376, 2.449, 2.585, 2.1000, 2.1002, 2.1004,
2.1010, 2.1231). 2.1001, 2.584 och 2.1007 var mycket korta, och 2.190, 2.1005 och 2.1006 gav hela omskrivningen.
Varje kort får en ledtråd för just sitt uttryck.
"""

L = {
    '2.19': r'Halva koefficienten framför \(x\) är \(-3\). Vad blir \((x-3)^2\) utvecklat, och hur mycket fattas till 13?',
    '2.88': {'': r'Bryt först ut 2 ur termerna med \(x\). Kvadratkomplettera sedan \(x^2-4x\). Symmetrilinjen syns när funktionen står på kvadratkompletterad form.',
             'b': r'För vilket \(x\) blir \(x-2\) lika med noll?'},
    '2.190': r'Halva koefficienten framför \(x\) är 3. Vad blir \((x+3)^2\) utvecklat?',
    '2.375': r'Kvadratkomplettera och använd både minsta värdet och villkoret att minimipunktens \(x\)-koordinat är positiv.',
    '2.376': r'Ta halva koefficienten framför \(x\) och bygg kvadraten med det talet. Justera sedan konstanttermen.',
    '2.449': r'Halva koefficienten 8 är 4. Jämför \((x+4)^2=x^2+8x+16\) med det ursprungliga uttrycket.',
    '2.584': r'Halva koefficienten 6 är 3. Hur stor konstantterm ger \((x+3)^2\), och hur mycket fattas till 10?',
    '2.585': r'Uttrycket \((x-4)^2\) kan aldrig bli negativt. När är det 0?',
    '2.1000': r'Halva koefficienten framför \(x\), i kvadrat, är det tal som behövs för en jämn kvadrat.',
    '2.1001': r'Vilka mått har hörnet? Titta på de korta sidorna hos rektanglarna.',
    '2.1002': r'Ta halva koefficienten framför \(x\) och kvadrera den.',
    '2.1004': r'Halva koefficienten framför \(x\) är \(-2\). Hur stor konstantterm ger \((x-2)^2\)?',
    '2.1005': r'Halva koefficienten framför \(x\) är 3. Lägg till och dra bort samma tal så att uttrycket inte ändras.',
    '2.1006': r'Vad blir \((x-6)^2\) utvecklat? Jämför konstanttermen med 30.',
    '2.1007': r'När blir parentesen noll? Vad är \(f(x)\) då?',
    '2.1010': r'Skriv vänsterledet som \((x+2)^2+b\) och flytta över \(b\).',
    '2.1231': r'Skriv arean på formen \(-(x-a)^2+b\). Vilket värde på \(x\) gör kvadraten lika med 0?',
}
