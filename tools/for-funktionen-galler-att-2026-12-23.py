# -*- coding: utf-8 -*-
"""Omgång 97: "Funktionen f ges av" i Ma1, Matf1 och Ma4.

Läraren skrev i felrapport 1.65 (2026-12-07) att det är konstigt att börja med "funktionen ges av" och bad oss ändra alla.
Ma3c rättades då. Här får de andra kurserna samma formuleringar:
  korta frågor:  "Bestäm f'(2) då f(x)=..."
  övriga:        "För funktionen f gäller att f(x)=..."

Kör:  python -X utf8 tools/for-funktionen-galler-att-2026-12-23.py [--visa] [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TEXTFALT = ('t', 'fraga', 'spelIntro')
MATTE = r'\\\((?:(?!\\\)).)*\\\)'
MELLAN = r'(?:</p>\s*<p>|\s|<br>)*'
KORT = re.compile(r'^<p>Funktionen \\\((\w)\\\) ges av (' + MATTE + r')\.' + MELLAN + r'(Bestäm|Beräkna) (' + MATTE + r'(?:\+' + MATTE + r')?)( exakt)?\.</p>$')
ASYMPTOT = re.compile(r'^<p>Funktionen \\\(f\\\) ges av (' + MATTE + r')\.' + MELLAN + r'Bestäm den sneda asymptoten\.</p>$')
# Meningar som inte följer mönstret.
EGNA = {
    ('ma1', '2.226'): [('Dessutom vet man att', 'Det gäller också att')],
    # Frågan sade "följande kvotderivering" men visade bara funktionen. Inledningen på delkorten berättar vad Noah gör.
    ('mato2', '2.154'): [(r'<p>Granska följande kvotderivering.</p><p>\[f(x)=\frac{x^2+1}{x}.\]</p>',
                          r'<p>För funktionen \(f\) gäller att \(f(x)=\frac{x^2+1}{x}\). Noah försöker derivera täljare och nämnare var för sig.</p>')],
    ('ma1', '2.84'): [(r'Funktionen \(f\) ges av \(f(x)=2x+3\) och har definitionsmängden \(\{0,1,2,3\}\).', r'För funktionen \(f\) gäller att \(f(x)=2x+3\). Definitionsmängden är \(\{0,1,2,3\}\).')],
}


def namn(m):
    """Funktionens namn ur 'f(x)=...'; None när formeln börjar med y."""
    g = re.match(r'\s*([A-Za-z])\s*(?:\\left)?\(', m)
    return g[1] if g else None


def ny_text(s):
    m = KORT.match(s)
    if m:
        if m[5]:
            return '<p>Bestäm det exakta värdet av %s då %s.</p>' % (m[4], m[2])
        return '<p>%s %s då %s.</p>' % (m[3], m[4], m[2])
    m = ASYMPTOT.match(s)
    if m:
        return r'<p>Bestäm den sneda asymptoten till %s.</p>' % m[1]
    s = re.sub(r'\bEn ((?:potens|exponential)?funktion) ges av (?=\\\()', r'För en \1 gäller att ', s)
    s = re.sub(r'\bFunktionerna \\\(f\\\) och \\\(g\\\) ges av\b', r'För funktionerna \\(f\\) och \\(g\\) gäller att', s)
    s = re.sub(r'\bFunktionerna ges av(?=</p><p>\\\[f\(x\))', r'För funktionerna \\(f\\) och \\(g\\) gäller att', s)
    s = re.sub(r'\bFunktionen \\\((\w)\\\) ges av\b', r'För funktionen \\(\1\\) gäller att', s)

    def utan_namn(m):
        n = namn(m[2])
        return (r'För funktionen \(%s\) gäller att' % n if n else 'För en funktion gäller att') + m[1] + m[2]
    s = re.sub(r'\bFunktionen ges av((?:</p>\s*<p>|\s)*\\[\[(])((?:.|\n){0,12})', utan_namn, s)
    s = re.sub(r'\bPolynomet \\\((\w)\\\) ges av\b', r'För polynomet \\(\1\\) gäller att', s)
    s = re.sub(r'\bPolynomet ges av((?:</p>\s*<p>|\s)*\\[\[(])(\w)\(', r'För polynomet \\(\2\\) gäller att\1\2(', s)
    return s


def ga(o):
    for f in TEXTFALT:
        if isinstance(o.get(f), str):
            o[f] = ny_text(o[f])
    # En inledning som bara är en formel blir en mening.
    if isinstance(o.get('spelIntro'), str):
        o['spelIntro'] = re.sub(r'^<p>(\\\(f\(x\)=(?:(?!\\\)).)*\\\))</p>$', r'<p>För funktionen \\(f\\) gäller att \1.</p>', o['spelIntro'])
    for d in o.get('spelDelar') or []:
        ga(d)


if __name__ == '__main__':
    for kurs in ('ma1', 'matf1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)
            for a, b in EGNA.get((kurs, uid), []):
                for f in TEXTFALT:
                    if isinstance(q.get(f), str):
                        q[f] = q[f].replace(a, b)
            ga(q)
            if q != k.kopia(uid):
                k.byt(q)
                if '--visa' in sys.argv:
                    print(kurs, uid, '|', re.sub(r'<svg.*?</svg>', '[F]', q['t'], flags=re.S)[:260])
                    if q.get('spelIntro') and not q['t'].startswith(q['spelIntro'][:40]):
                        print('     intro:', q['spelIntro'][:150])
        k.spara('--skriv' in sys.argv)
