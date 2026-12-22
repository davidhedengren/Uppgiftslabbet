r"""Kvalitetslyft fas 5, Ma2c: geometriska begrepp och definitioner, tredje delen 3.2191–3.2209 (12 uppgifter, 2026-12-22).

Påfyllnaden hade redan stegfacit och rättas bara riktat:
- aligned- och quad-rader delas upp till en räkning per rad
- ”Kontroll” blir ”Pröva …” med summan som prövas
- allmänna rubriker blir uppgiftens egen ekvation, till exempel ”Vinkelsumman: \(v+v+2v=180^\circ\)”
- rubriker som blandade ihop regeln \(u+v=180^\circ\) med uppgiftens vinkel \(v\) säger nu vad \(v\) är

Figurerna i uppgifterna och alla svar är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-geometriska-begrepp-c-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'geometriska_begrepp_definitioner'
DIV = '<div class="facit-matte">'
SPLIT = r'\]</div>' + DIV + r'\['


def rattning(g, rubriker=(), byt=(), ledtrad=None):
    s = g['s']
    for gammal, ny in byt:
        assert s.count(gammal) == 1, (g['id'], gammal)
        s = s.replace(gammal, ny)

    def al(m):
        rader = [r.lstrip('&') for r in m.group(1).split(r'\\')]
        return ''.join(DIV + r'\[' + r + r'\]</div>' for r in rader)
    s = re.sub(re.escape(DIV) + r'\\\[\\begin\{aligned\}(.*?)\\end\{aligned\}\\\]</div>', al, s)
    for gammal, ny in rubriker:
        a = f'<p class="facit-rubrik">{gammal}</p>'
        assert s.count(a) == 1, (g['id'], gammal)
        s = s.replace(a, f'<p class="facit-rubrik">{ny}</p>')
    assert not re.search(r'aligned|\\q?quad|\\Rightarrow|facit-rubrik">Kontroll<', s), g['id']
    ut = dict(s=s)
    if ledtrad is not None:
        ut['ledtrad'] = f'<p>{ledtrad}</p>'
    return ut


def u_3_2191(g):
    return rattning(g, byt=[(r'2\cdot28+16=72^\circ,\quad 4\cdot28-4=108^\circ,\quad 72^\circ+108^\circ=180^\circ',
                             r'2\cdot28+16=72^\circ' + SPLIT + r'4\cdot28-4=108^\circ' + SPLIT
                             + r'72^\circ+108^\circ=180^\circ')],
                    rubriker=[('Kontroll', r'Pröva: vinklarna blir \(72^\circ\) och \(108^\circ\)')])


def u_3_2192(g):
    return rattning(g, rubriker=[(r'Vinkelsumman i en triangel: \(A+B+C=180^\circ\)',
                                  r'Vinkelsumman: \(v+v+2v=180^\circ\)')],
                    ledtrad=r'Kalla en basvinkel \(v\). Hur stora är de tre vinklarna uttryckta i \(v\)?')


def u_3_2196(g):
    return rattning(g, rubriker=[(r'Supplementvinklar: \(u+v=180^\circ\). Kalla vinkeln \(v\)',
                                  r'Kalla vinkeln \(v\): supplementvinkeln är \(v+40^\circ\)'),
                                 ('Kontroll', r'Pröva: supplementvinkeln är \(110^\circ\)')],
                    ledtrad=r'Kalla vinkeln \(v\). Hur skriver du supplementvinkeln med \(v\)?')


def u_3_2197(g):
    return rattning(g, rubriker=[(r'Vinkelsumman i en triangel: \(A+B+C=180^\circ\)',
                                  r'Vinkelsumman: \(x+2x+3x=180^\circ\)'),
                                 ('Kontroll', r'Pröva: vinklarna är \(30^\circ\), \(60^\circ\) och \(90^\circ\)')])


def u_3_2200(g):
    return rattning(g, rubriker=[('Kontroll', r'Pröva: en 15-hörning har vinkelsumman \(13\cdot180^\circ\)')])


def u_3_2202(g):
    return rattning(g, rubriker=[(r'Komplementvinklar: \(u+v=90^\circ\) och supplementvinklar: \(u+v=180^\circ\)',
                                  r'Komplementvinkeln och supplementvinkeln uttryckta med \(v\)'),
                                 ('Ställ upp ekvationen', r'Summan av dem är \(200^\circ\)'),
                                 ('Kontroll', r'Pröva: komplementvinkeln \(55^\circ\) och supplementvinkeln \(145^\circ\)')],
                    ledtrad=r'Kalla vinkeln \(v\) och skriv både komplementvinkeln och supplementvinkeln med \(v\).')


def u_3_2203(g):
    return rattning(g, rubriker=[('Den största vinkeln', r'Den största vinkeln är \(6k\)')],
                    ledtrad=r'Kalla vinklarna \(2k\), \(3k\), \(4k\) och \(6k\). Vad är vinkelsumman i en fyrhörning?')


def u_3_2205(g):
    return rattning(g, byt=[(r'(2x+8)+(3x-4)+(5x-4)=180', r'(2x+8)+(3x-4)' + SPLIT + r"{}+(5x-4)=180"),
                            (r'2\cdot18+8=44^\circ,\quad 3\cdot18-4=50^\circ,\quad 5\cdot18-4=86^\circ',
                             r'2\cdot18+8=44^\circ' + SPLIT + r'3\cdot18-4=50^\circ' + SPLIT + r'5\cdot18-4=86^\circ')],
                    rubriker=[('Bestäm vinklarna', r'Sätt in \(x=18\) i uttrycken'),
                              ('Kontroll', 'Pröva vinkelsumman')],
                    ledtrad=r'Ställ upp vinkelsumman som en ekvation. Glöm inte att sätta in \(x\) för att få vinklarna.')


def u_3_2206(g):
    return rattning(g, rubriker=[('Ställ upp ekvationen', r'Vinklarna \(v\) och \(v+46^\circ\) har summan \(180^\circ\)'),
                                 ('Den största vinkeln', r'Den största vinkeln: \(v+46^\circ\)')])


def u_3_2207(g):
    return rattning(g, ledtrad=r'Använd formeln för vinkelsumman och lös ut \(n\).')


def u_3_2208(g):
    return rattning(
        g,
        byt=[(r'\\&v=36^\circ', r'\\&5v=180^\circ\\&v=36^\circ'),
             (r'\angle BDC=180^\circ-(180^\circ-2v)=2v', r'\angle BDC=180^\circ-(180^\circ-2v)' + SPLIT + r'\angle BDC=2v')],
        rubriker=[(r'Kalla vinkeln \(A\) för \(v\). Triangeln \(ABD\) är likbent eftersom \(AD=BD\). Vinkelsumman i en '
                   r'triangel: \(A+B+C=180^\circ\)',
                   r'Kalla vinkeln \(A\) för \(v\). Triangeln \(ABD\) är likbent eftersom \(AD=BD\)'),
                  (r'Sidovinklar: \(u+v=180^\circ\)', r'Sidovinklar vid \(D\)'),
                  ('Vinkelsumman i triangeln ABC', r'Vinkelsumman i triangeln \(ABC\)')],
        ledtrad=r'Kalla vinkeln \(A\) för \(v\). Använd de likbenta trianglarna en i taget och uttryck vinklarna med \(v\).')


def u_3_2209(g):
    return rattning(
        g,
        rubriker=[(r'Kalla vinklarna \(B=2b\) och \(C=2c\). Bisektriserna delar dem i \(b\) och \(c\). Vinkelsumman i en '
                   r'triangel: \(A+B+C=180^\circ\) för triangeln \(BIC\)',
                   r'Kalla \(B=2b\) och \(C=2c\). Vinkelsumman i triangeln \(BIC\)'),
                  ('Vinkelsumman i triangeln ABC', r'Vinkelsumman i triangeln \(ABC\)')],
        ledtrad=r'Använd vinkelsumman i triangeln \(BIC\) först. Hur hänger de halva vinklarna ihop med \(B\) och \(C\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
