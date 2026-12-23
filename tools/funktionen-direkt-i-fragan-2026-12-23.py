# -*- coding: utf-8 -*-
"""Omgång 93: i korta Ma3c-frågor står funktionen direkt i frågan i stället för "För funktionen f gäller att …".

Bara korta enkelfrågor där funktionen är given med en formel ändras. Tal, svar, facit och ledtrådar är orörda.

Kör:  python -X utf8 tools/funktionen-direkt-i-fragan-2026-12-23.py [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

M = r'\\\((?:(?!\\\)).)+\\\)'  # en formel i löpande text
START = re.compile(r'^<p>För funktionen \\\(f\\\) gäller att (?P<f>\\\(f\(x\)=(?:(?!\\\)).)+\\\))\.(?:</p>\s*<p>| )(?P<q>.+)</p>$')
REGLER = [
    # Bestäm f'(2) då f(x)=…
    (rf'^(?P<a>(?:Bestäm|Beräkna) {M}(?: exakt)?(?: med hjälp av derivatans definition)?)\.$', r'\g<a> då {f}.'),
    (rf'^(?P<a>Lös ekvationen {M})\.$', r'\g<a> då {f}.'),
    (rf'^(?P<a>Bestäm \\\([a-z]\\\) om )(?P<b>{M})\.$', r'\g<a>{f} och \g<b>.'),
    (rf'^(?P<a>Förenkla (?:ändringskvoten |differenskvoten )?{M}(?: så långt som möjligt)?)\.(?P<b>(?: (?:Anta|Utgå från) att .+)?)$', r'\g<a> då {f}.\g<b>'),
    # … grafen till f(x)=… …
    (r'^(?P<a>[^.?]*?\bgrafen)(?P<b> (?:har|är|varken)\b[^.?]*[.?](?: Ange \\\(x\\\)-värde(?:t|na)\.)?)$', r'\g<a> till {f}\g<b>'),
    (r'^(?P<a>(?:För vilket|För vilka|Var|I vilka|I vilken)[^.?]*?\bhar grafen)(?P<b> [^.?]*[.?](?: Ange \\\(x\\\)-värde(?:t|na)\.)?)$', r'\g<a> till {f}\g<b>'),
    # Största och minsta värde, extrempunkter
    (r'^Bestäm funktionens (?P<a>största|minsta) värde\.$', r'Bestäm det \g<a> värdet av {f}.'),
    (r'^Vilket är funktionens (?P<a>största|minsta) värde\?$', r'Vilket är det \g<a> värdet av {f}?'),
    (r'^(?P<a>Vid vilket \\\(x\\\)-värde) får funktionen (?P<b>sitt (?:största|minsta) värde\?)$', r'\g<a> har {f} \g<b>'),
    (r'^(?P<a>Vid vilket (?:positivt )?\\\(x\\\)-värde har) \\\(f\\\) (?P<b>en lokal (?:maximi|minimi)punkt\?)$', r'\g<a> {f} \g<b>'),
    # Förändringskvot och förändringshastighet
    (r'^(?P<a>Bestäm (?:förändringskvoten|den (?:genomsnittliga|momentana) förändringshastigheten))(?P<b> (?:mellan|från|vid) [^.?]*\.)$', r'\g<a> för {f}\g<b>'),
    (rf'^(?P<a>För vil(?:ket|ka) \\\(x\\\) (?:är|gäller)) (?P<b>{M})\?$', r'\g<a> \g<b> då {f}?'),
    (r'^Bestäm funktionens nollställen\.$', r'Bestäm nollställena till {f}.'),
]


def ny_text(t):
    m = START.match(t)
    if not m or re.search(r'<(?:svg|table|ol|br|div)|\\\[', t):
        return None
    for rx, mall in REGLER:
        r = re.match(rx, m['q'])
        if r:
            return '<p>' + r.expand(mall.replace('{f}', '\0')).replace('\0', m['f']) + '</p>'
    return None


if __name__ == '__main__':
    k = Kortbyte('mato1')
    for uid, q0 in k.Q.items():
        if q0.get('spelDelar') or not isinstance(q0.get('t'), str):
            continue
        ny = ny_text(q0['t'])
        if ny:
            q = k.kopia(uid)
            q['t'] = ny
            k.byt(q)
            if '--visa' in sys.argv:
                print(uid, ny[3:-4])
    k.spara('--skriv' in sys.argv)
