r"""Räknar efter likheterna i formelraderna i tools/fy1-rubriker-*-2026-12-21.txt, eller ma3-, ma4- och matf1-rubriker-* med ma3, ma4 eller matf1 först.

Varje led som bara innehåller tal räknas ut och jämförs med ledet före. Avvikelser över 2,1 % skrivs ut.

  python -X utf8 tools/fy1-rubriker-rakna-2026-12-21.py [ma3|ma4|matf1] [område …]
"""
import glob
import math
import os
import re
import sys
import warnings
HÄR = os.path.dirname(os.path.abspath(__file__))
warnings.simplefilter("ignore", SyntaxWarning)  # t.ex. 2(x) i ett led med okända tecken


def tal(t):
    t = re.sub(r'~\S+', '', t)
    t = re.sub(r'(?<=\d),(?=\d)', '.', t)
    t = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '', t)
    t = t.split(r'\gt')[0].split(r'\lt')[0]
    t = t.replace(r'\left', '').replace(r'\right', '').replace(r'\cdot', '*').replace(r'\,', '').replace(r'\pi', 'pi').replace(r'\dfrac', r'\frac')
    # Kortformer: \frac\pi2, \frac{2\pi}3 och \frac12
    t = re.sub(r'\\frac(pi|\d)', r'\\frac{\1}', t)
    t = re.sub(r'(\\frac\{[^{}]*\})(pi|\d)', r'\1{\2}', t)
    t = re.sub(r'(?<=\d)pi', '*pi', t)
    t = re.sub(r'\\(sin|cos|tan)\s*([\d.]+)\^\\circ', lambda m: f'{m.group(1)}(radians({m.group(2)}))', t)
    t = re.sub(r'\\ln\s*([\d.]+)', r'log(\1)', t)
    t = re.sub(r'(?<=pi)\s*(?=\\sqrt|\\frac)', '*', t)
    for _ in range(6):
        t = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', t)
        t = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', t)
        t = re.sub(r'\^\{([^{}]*)\}', r'**(\1)', t)
        t = re.sub(r'\^(\d)', r'**\1', t)
    t = re.sub(r'(?<=\d)\s*\\lg', r'*\\lg', t)
    t = re.sub(r'\\lg\s*(?=\()', 'log10', t)
    t = re.sub(r'\\lg\s*([\d.]+(?:\*\*(?:\d+|\([^()]*\)))?)', r'log10(\1)', t)
    if not re.fullmatch(r'(?:[\d.+*/() -]|sqrt|log|pi|sin|cos|tan|radians)+', t) or not re.search(r'\d', t):
        return None
    try:
        return eval(t.strip(), {'sqrt': math.sqrt, 'log': math.log, 'log10': math.log10, 'pi': math.pi, 'sin': math.sin, 'cos': math.cos, 'tan': math.tan, 'radians': math.radians})
    except (SyntaxError, TypeError, NameError, ZeroDivisionError):
        return None


def main():
    fel = antal = 0
    kurs, omr = (sys.argv[1], sys.argv[2:]) if sys.argv[1:2] in (['fy2'], ['ma1'], ['ma3'], ['ma4'], ['matf1']) else ('fy1', sys.argv[1:])
    for fil in [os.path.join(HÄR, f'{kurs}-rubriker-{o}-2026-12-21.txt') for o in omr] or sorted(
            glob.glob(os.path.join(HÄR, f'{kurs}-rubriker-*-2026-12-21.txt'))):
        uid = ''
        for rad in open(fil, encoding='utf-8'):
            if rad.startswith('## '):
                uid = rad[3:].strip()
            if not rad.startswith('$ '):
                continue
            led = [tal(x) for x in re.split(r'=|\\approx', rad[2:].strip())]
            for a, b in zip(led, led[1:]):
                if a is None or b is None:
                    continue
                antal += 1
                if abs(a - b) > 0.021 * max(abs(a), abs(b), 1e-12):
                    fel += 1
                    print(uid, rad.strip(), a, b)
    print(antal, 'likheter,', fel, 'avviker')
    return fel


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
