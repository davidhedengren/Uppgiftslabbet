"""Variera frågan i Ma3c-drillserien ”Förenkla f(x + h) − f(x)” (16 kort, lärarbeslut 2026-12-17, ”kör dina förslag”
i granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 2).

Fyra kort på nivå 3 frågar i stället efter ändringskvoten (f(x + h) − f(x))/h, som 1.1143 redan gör. Facit får ett
sista steg där varje term delas med h. Svaren kontrolleras med sympy.

Användning: python -X utf8 tools/sprak/omskr/mato1_drill_andringskvot.py [--skriv]
"""
import os, re, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dubbletthjalp import andra, k

from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

x, h = sp.symbols('x h')


def tolka(txt):
    return parse_expr(txt.replace('^', '**'), local_dict={'x': x, 'h': h},
                      transformations=standard_transformations + (implicit_multiplication_application,))

KVOT = r'\(\dfrac{f(x+h)-f(x)}{h}\)'

KORT = [
    ('1.1134', x**2 - 5 * x, r'<p>För funktionen \(f(x)=x^2-5x\) ska \(f(x+h)-f(x)\) förenklas. Skriv uttrycket utan parenteser.</p>',
     rf'<p>För funktionen \(f(x)=x^2-5x\) ska ändringskvoten {KVOT} förenklas. Anta att \(h\ne0\).</p>',
     '2xh+h^2-5h', '2x+h-5', r'2x+h-5'),
    ('1.1138', -x**2 + 6 * x, r'<p>Förenkla \(f(x+h)-f(x)\) för \(f(x)=-x^2+6x\).</p>',
     rf'<p>Förenkla ändringskvoten {KVOT} för \(f(x)=-x^2+6x\). Anta att \(h\ne0\).</p>',
     '-2xh-h^2+6h', '-2x-h+6', r'-2x-h+6'),
    ('1.1139', -3 * x**2 + 2 * x - 1, r'<p>För funktionen \(f\) gäller att \(f(x)=-3x^2+2x-1\). Förenkla \(f(x+h)-f(x)\) så långt som möjligt.</p>',
     rf'<p>För funktionen \(f\) gäller att \(f(x)=-3x^2+2x-1\). Förenkla ändringskvoten {KVOT} så långt som möjligt. Anta att \(h\ne0\).</p>',
     '-6xh-3h^2+2h', '-6x-3h+2', r'-6x-3h+2'),
    ('1.1144', x**2 - 2 * x + 5, r'<p>Skriv \(f(x+h)-f(x)\) utan parenteser när \(f(x)=x^2-2x+5\).</p>',
     rf'<p>Förenkla ändringskvoten {KVOT} när \(f(x)=x^2-2x+5\). Anta att \(h\ne0\).</p>',
     '2xh+h^2-2h', '2x+h-2', r'2x+h-2'),
]
for uid, f, gammal, ny, diff_txt, svar, svar_tex in KORT:
    d = sp.expand(f.subs(x, x + h) - f)
    assert d == tolka(diff_txt), uid
    assert sp.expand(d / h) == tolka(svar), uid
    q = k.Q[uid]
    if q['t'] == ny:
        continue
    s = q['s']
    diff_tex = re.search(r'<strong>Svar:</strong> \\\((.*?)\\\)\.</p>', s).group(1)
    steg = (f'<li><p class="facit-rubrik">Dela varje term med \\(h\\)</p><div class="facit-matte">'
            f'\\[\\frac{{{diff_tex}}}{{h}}={svar_tex}\\]</div></li></ol>')
    assert s.count('</ol>') == 1
    s = s.replace('</ol>', steg).replace(f'<strong>Svar:</strong> \\({diff_tex}\\).', f'<strong>Svar:</strong> \\({svar_tex}\\).')
    andra(uid, gammal, t=ny, s=s, rättSvar=svar,
          ledtrad=r'<p>Förenkla först täljaren \(f(x+h)-f(x)\). Alla termer som blir kvar innehåller \(h\), så varje term kan delas med \(h\).</p>')
k.spara('--skriv' in sys.argv)
