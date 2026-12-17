"""Variera svaren i två Ma3c-drillserier i extrempunkter (lärarbeslut 2026-12-17, ”kör dina förslag” i
granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 2).

* ”Hur många nollställen har derivatan?”: alla nio kort hade svaret 2. Fem kort får derivator med en dubbelrot,
  utan rot eller med tre rötter, så att svaret blir 0, 1 eller 3.
* ”Lokalt maximum eller minimum?” med linjär derivata: alla fyra hade svaret minimum. Två kort får negativ
  lutning och därmed ett maximum.
* g′(x) = −(x + a)(x − b), ”bestäm minimipunkten”: fyra kort; 3.976 frågar i stället efter maximipunkten.

Användning: python -X utf8 tools/sprak/omskr/mato1_drill_teckenstudium.py [--skriv]
"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dubbletthjalp import facit, andra, k

x = sp.symbols('x')


def antal(fp):
    return len(sp.solveset(fp, x, sp.S.Reals))


NOLL = [
    ('3.844', r"<p>För funktionen \(f\) gäller att \(f'(x)=(x+11)(x+9)\). Hur många nollställen har derivatan?</p>",
     r"<p>För funktionen \(f\) gäller att \(f'(x)=(x+9)^2\). Hur många nollställen har derivatan?</p>",
     (x + 9)**2, 1,
     [('Kvadraten är noll bara när parentesen är noll', r'x+9=0\ \Rightarrow\ x=-9'),
      ('En dubbelrot är ett enda nollställe', r'<p>Båda faktorerna i \((x+9)(x+9)\) ger samma x-värde, så derivatan har ett nollställe.</p>')],
     r'<p>Skriv \((x+9)^2\) som \((x+9)(x+9)\). Ger faktorerna olika x-värden?</p>'),
    ('3.866', r"<p>Derivatan till funktionen \(f\) är \(f'(x)=(x+4)(x-4)\). Hur många nollställen har derivatan?</p>",
     r"<p>Derivatan till funktionen \(f\) är \(f'(x)=x^2+4\). Hur många nollställen har derivatan?</p>",
     x**2 + 4, 0,
     [(r'Sätt derivatan lika med noll', r'x^2+4=0\ \Rightarrow\ x^2=-4'),
      ('En kvadrat är aldrig negativ', r'<p>Ekvationen saknar reella lösningar. Derivatan är alltid minst 4, så den har inga nollställen.</p>')],
     r'<p>Sätt \(x^2+4=0\). Kan en kvadrat bli negativ?</p>'),
    ('3.873', r"<p>För funktionen \(f\) gäller att \(f'(x)=(x+9)(x+5)\). Hur många nollställen har derivatan?</p>",
     r"<p>För funktionen \(f\) gäller att \(f'(x)=x(x+5)(x-5)\). Hur många nollställen har derivatan?</p>",
     x * (x + 5) * (x - 5), 3,
     [('Varje faktor ger ett nollställe', r'x=0,\qquad x+5=0\ \Rightarrow\ x=-5,\qquad x-5=0\ \Rightarrow\ x=5'),
      ('−5, 0 och 5 är olika', '<p>Derivatan har alltså tre nollställen.</p>')],
     '<p>Varje faktor ger ett x-värde där derivatan är noll. Räkna med faktorn x också.</p>'),
    ('3.881', r"<p>Funktionen \(f\) har derivatan \(f'(x)=(x-6)(x-12)\). Hur många nollställen har derivatan?</p>",
     r"<p>Funktionen \(f\) har derivatan \(f'(x)=x^2-12x+36\). Hur många nollställen har derivatan?</p>",
     x**2 - 12 * x + 36, 1,
     [('Andra kvadreringsregeln', r'x^2-12x+36=(x-6)^2'),
      ('En dubbelrot är ett enda nollställe', r'x-6=0\ \Rightarrow\ x=6'),
      ('Kontroll med pq-formeln', r'x=6\pm\sqrt{36-36}=6')],
     r'<p>Känner du igen \(x^2-12x+36\) som en kvadrat? Annars kan du använda pq-formeln.</p>'),
    ('3.915', r"<p>Derivatan till funktionen \(f\) är \(f'(x)=(x-6)(x-14)\). Hur många nollställen har derivatan?</p>",
     r"<p>Derivatan till funktionen \(f\) är \(f'(x)=x^2+2x+5\). Hur många nollställen har derivatan?</p>",
     x**2 + 2 * x + 5, 0,
     [('pq-formeln på \\(x^2+2x+5=0\\)', r'x=-1\pm\sqrt{1-5}=-1\pm\sqrt{-4}'),
      ('Negativt tal under rottecknet', '<p>Ekvationen saknar reella lösningar, så derivatan har inga nollställen.</p>')],
     '<p>Använd pq-formeln. Vad händer om talet under rottecknet blir negativt?</p>'),
]
for uid, gammal, ny, fp, svar, steg, led in NOLL:
    assert antal(fp) == svar, uid
    andra(uid, gammal, t=ny, s=facit(steg, str(svar)), ledtrad=led, rättSvar=svar)


def maxkort(uid, a, kf):
    """f'(x) = −kf(x + a) ger ett lokalt maximum i x = −a."""
    fp = -kf * (x + a)
    assert fp.subs(x, -a - 1) > 0 > fp.subs(x, -a + 1)
    p = -a
    andra(uid, rf"<p>För en funktion gäller \(f'(x)={kf}(x+{a})\). Har \(f\) ett lokalt maximum eller ett lokalt minimum där \(x={p}\)?</p>",
          t=rf"<p>För en funktion gäller \(f'(x)=-{kf}(x+{a})\). Har \(f\) ett lokalt maximum eller ett lokalt minimum där \(x={p}\)?</p>",
          s=facit([(rf'Derivatan är 0 när \(x={p}\)', rf'-{kf}(x+{a})=0'),
                   ('Teckentabell för den linjära derivatan, som har negativ lutning',
                    r"\begin{array}{c|ccc}x &  & " + str(p) + r" & \\ \hline f'(x) & + & 0 & -\\ f(x) & \nearrow & \text{max} & \searrow\end{array}")],
                  'Ett lokalt maximum'),
          alternativ=[{"txt": "Ett lokalt minimum", "ratt": False,
                       "kommentar": rf"Derivatan går från + till − vid \(x={p}\), inte från − till +."},
                      {"txt": "Ett lokalt maximum", "ratt": True},
                      {"txt": "En terrasspunkt", "ratt": False,
                       "kommentar": rf"Derivatan byter tecken vid \(x={p}\), så det är ingen terrasspunkt."}])


maxkort('3.970', 2, 5)
maxkort('3.1086', 6, 4)

andra('3.976', r"<p>Funktionen \(g\) har derivatan \(g'(x)=-(x+6)(x-6)\). Bestäm \(x\)-koordinaten för funktionens lokala minimipunkt.</p>",
      t=r"<p>Funktionen \(g\) har derivatan \(g'(x)=-(x+6)(x-6)\). Bestäm \(x\)-koordinaten för funktionens lokala maximipunkt.</p>",
      s=facit([(r"Nollställen till \(g'(x)=-(x+6)(x-6)\)", r'x=-6\quad\text{och}\quad x=6'),
               ('Teckentabell – minustecknet framför vänder alla tecken',
                r"\begin{array}{c|ccccc}x &  & -6 &  & 6 & \\ \hline g'(x) & - & 0 & + & 0 & -\\ g(x) & \searrow & \text{min} & \nearrow & \text{max} & \searrow\end{array}"),
               (r'Från + till − ger lokalt maximum vid \(x=6\)', '<p>g växer fram till 6 och avtar sedan.</p>')],
              r'\(x=6\)'),
      rättSvar=6)
k.spara('--skriv' in sys.argv)
