# Fy1: tre kort som tillkommit efter handgenomläsningen 2026-11-18 och som språktestet sprak-2026-11-17 stoppar
# (”positiv riktning” och ”sammanlagd” i uppgiftstexten). Omskrivna för hand 2026-12-07. Riktningen står i kgInstruktion.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '3.750': {'t': p('En vagn rullar åt höger genom en fotocell. 2,0 s senare passerar den samma fotocell på väg åt vänster. '
                     'I tabellen visas farten vid de två passagerna.') + '[F1]'
                   + p('Hur stor är vagnens medelacceleration mellan passagerna?'),
              'kg': 'Höger räknas som positiv riktning.'},
    '3.752': {'t': p('En hiss startar och accelererar uppåt med 0,80 m/s² i 2,5 s. Sedan bromsar den med konstant acceleration '
                     'i 1,5 s, tills hastigheten är 0,50 m/s uppåt. Vilken acceleration har hissen under bromsningen?'),
              'kg': 'Uppåt räknas som positiv riktning.'},
    '4.1212': {'t': p('Två lätta fjädrar sitter efter varandra och dras långsamt ut. Tillsammans förlängs de 9,0 cm. '
                      'Den ena fjädern har dubbelt så stor fjäderkonstant som den andra. Hur mycket har den styvare fjädern förlängts?')},
}
