r"""Uppgifter som bara frågade efter summan av lösningarna eller den största lösningen frågar nu efter alla (fas 5, omgång 12, 2026-12-22).

Tolv kort i Ma3c och ett i Ma4: Kunskapsgymmet har ett svarsfält per lösning, så omvägen behövs inte. Ordningen spelar ingen roll.
2.684 hade samma funktion som 2.514 och har fått en egen.

  python -X utf8 tools/alla-losningar-2026-12-22.py [--skriv] [mapp för provkörning]
"""
import importlib.util
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sp = importlib.util.spec_from_file_location('dubbletter22', os.path.join(HÄR, 'dubbletter-2026-12-22.py'))
D = importlib.util.module_from_spec(sp)
sp.loader.exec_module(D)
steg = D.steg

INTE = 'Ange för vilka \\(x\\) uttrycket inte är definierat.'
NOLL = 'Uttrycket är inte definierat när nämnaren är 0'
PROD = 'Nollproduktmetoden: en produkt är 0 när någon faktor är 0'


def och(*v):
    return '\\quad\\text{och}\\quad '.join(f'x={i}' for i in v) if len(v) == 2 else ',\\quad '.join(f'x={i}' for i in v)


def uttryck(formel):
    return f'<p>Uttrycket är \\[{formel}.\\]</p><p>{INTE}</p>'


def derivata(formel):
    return f'<p>För funktionen \\(f\\) gäller att \\(f(x)={formel}\\).</p><p>Lös ekvationen \\(f\'(x)=0\\).</p>'


KORT = {
    'mato1': {
        '1.425': (uttryck('\\frac{2x-3}{x^2-9}'), [steg('Konjugatregeln i nämnaren', 'x^2-9=(x-3)(x+3)'), steg(NOLL, och(-3, 3))], [-3, 3],
                  'När är ett bråk inte definierat? Hur kan nämnaren faktoriseras?'),
        '1.426': (uttryck('\\frac{x^2+1}{x^2-5x+6}'), [steg('Faktorisera nämnaren: summa \\(-5\\), produkt 6', 'x^2-5x+6=(x-2)(x-3)'), steg(NOLL, och(2, 3))], [2, 3],
                  'Vilken del av bråket får inte bli noll? Vilka två tal har produkten 6 och summan \\(-5\\)?'),
        '1.427': (uttryck('\\frac{x-7}{x^2+x-12}'), [steg('Faktorisera nämnaren: summa 1, produkt \\(-12\\)', 'x^2+x-12=(x+4)(x-3)'), steg(NOLL, och(-4, 3))], [-4, 3],
                  'Vilka två tal har produkten \\(-12\\) och summan 1? Vad säger de om nämnaren?'),
        '1.428': (uttryck('\\frac{x+2}{x^3-x}'), [steg('Bryt ut \\(x\\) och använd konjugatregeln', 'x^3-x=x(x^2-1)=x(x-1)(x+1)'), steg(NOLL, och(-1, 0, 1))], [-1, 0, 1],
                  'Vilken faktor finns i båda termerna i nämnaren? Kan det som blir kvar faktoriseras vidare?'),
        '2.514': (derivata('x^3-3x'), [steg('Derivera och faktorisera med konjugatregeln', "f'(x)=3x^2-3=3(x-1)(x+1)"), steg(PROD, och(-1, 1))], [-1, 1],
                  'Vad blir \\(f\'(x)\\)? Hur många lösningar kan en andragradsekvation ha?'),
        '2.515': (derivata('x^4-8x^2'), [steg('Derivera och bryt ut \\(4x\\)', "f'(x)=4x^3-16x=4x(x^2-4)=4x(x-2)(x+2)"), steg(PROD, och(-2, 0, 2))], [-2, 0, 2],
                  'Vad kan brytas ut ur \\(f\'(x)\\)? Vad händer om du i stället delar båda leden med \\(x\\)?'),
        '2.517': (derivata('x^4-4x^3'), [steg('Derivera \\(x^4-4x^3\\)', "f'(x)=4x^3-12x^2"), steg('Bryt ut \\(4x^2\\)', "f'(x)=4x^2(x-3)"), steg(PROD, och(0, 3))], [0, 3],
                  'Vilken är den största faktor som finns i båda termerna i \\(f\'(x)\\)?'),
        '1.475': ('<p>Lös ekvationen \\(|x+1|=4\\).</p>', [steg('\\(x+1\\) är 4 eller \\(-4\\)', 'x+1=4\\quad\\text{eller}\\quad x+1=-4'),
                                                          steg('Subtrahera 1 från båda leden', 'x=3\\quad\\text{eller}\\quad x=-5')], [-5, 3],
                  'Vilka två tal har absolutbeloppet 4?'),
        '1.476': ('<p>Lös ekvationen \\((x-2)(x+2)=0\\).</p>', [steg(PROD, 'x-2=0\\quad\\text{eller}\\quad x+2=0'), steg('Lös ekvationerna', 'x=2\\quad\\text{eller}\\quad x=-2')], [-2, 2],
                  'När blir en produkt av två faktorer noll?'),
        '1.534': ('<p>Lös ekvationen \\(|x+2|=3\\).</p>', [steg('\\(x+2\\) är 3 eller \\(-3\\)', 'x+2=3\\quad\\text{eller}\\quad x+2=-3'),
                                                          steg('Subtrahera 2 från båda leden', 'x=1\\quad\\text{eller}\\quad x=-5')], [-5, 1],
                  'Vilka tal ligger 3 steg från \\(-2\\) på tallinjen?'),
        '2.684': (derivata('x^3-3x^2-9x'), [steg('Bestäm derivatan med verktyget', "f'(x)=3x^2-6x-9"),
                                            steg("Lös \\(f'(x)=0\\) med verktyget", '3x^2-6x-9=0\\quad\\Rightarrow\\quad x=-1\\ \\text{eller}\\ x=3')], [-1, 3],
                  'Hur får du fram derivatan i verktyget? Var skär derivatans graf \\(x\\)-axeln?'),
    },
    'mato2': {
        '1.582': ('<p>Lös ekvationen \\(\\sin x=0\\) för \\(0^\\circ\\le x\\lt360^\\circ\\).</p>',
                  [steg('Sinus är \\(y\\)-koordinaten på enhetscirkeln, och den är 0 på \\(x\\)-axeln', 'x=0^\\circ\\quad\\text{och}\\quad x=180^\\circ').replace('</li>', '<p>\\(360^\\circ\\) ingår inte i intervallet.</p></li>')],
                  [0, 180], 'Var på enhetscirkeln är \\(y\\)-koordinaten 0?'),
    },
}


def main():
    mapp = [a for a in sys.argv[1:] if a != '--skriv']
    for kurs, kort in KORT.items():
        k = D.Kortbyte(kurs)
        for uid, (t, st, v, led) in kort.items():
            q = k.kopia(uid)
            g = '^\\circ' if kurs == 'mato2' else ''
            varden = [f'\\(x={i}{g}\\)' for i in v]
            q['t'], q['s'] = t, D.facit(st, ', '.join(varden[:-1]) + ' och ' + varden[-1])
            q['svarstyp'], q['rättSvar'], q['tolerans'] = 'flera_delar', v, [1e-9] * len(v)
            q['svarFormat'], q['svarEtiketter'] = [q['svarFormat']] * len(v), ['x'] * len(v)
            q['ledtrad'] = f'<p>{led}</p>'
            if uid in ('2.514', '2.515', '2.517'):
                q.pop('kgInstruktion')  # "Om inget positivt nollställe finns, svara 0."
            k.byt(q)
        if mapp:
            k.fil = os.path.join(mapp[0], os.path.basename(str(k.fil)))
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
