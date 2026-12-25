r"""Kvalitetslyftet omgång 301: småfel från genomläsningen.

Fy1 8.159 frågar om partiklar men alternativen talade om kulor. I 5.61 och 5.490 bröts en mening av nästa rubrik.
Tre meningar i frågor började med ett tal, och två facitstycken i Ma3c och Ma4 saknade punkt. Fem formelblock innehöll
flera formler eller text; de är nu ett block per formel.

    python -X utf8 tools/smafel-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

NYTT_BLOCK = '</div><div class="facit-matte">'
RADER = {
    'fy1': {
        '8.159': [('Kulorna stöter bort varandra.', 'Partiklarna stöter bort varandra.'), ('Kulorna dras mot varandra.', 'Partiklarna dras mot varandra.'),
                  ('Ingen kraft verkar mellan kulorna.', 'Ingen kraft verkar mellan partiklarna.')],
        '5.61': [('Med kraften \\(\\dfrac{mg}{4}\\) längs rampen gäller</p>', 'Kraften längs rampen är \\(\\dfrac{mg}{4}\\).</p>')],
        '5.490': [('Med 25 cm och 1,5 cm blir kvoten mellan bromskraft och tyngd</p>', 'Fallhöjden är 25 cm och bromssträckan 1,5 cm.</p>')],
        '7.47': [('\\(1{,}0\\ \\mathrm{kg}\\) av ett salt tar upp', 'Ett salt med massan \\(1{,}0\\ \\mathrm{kg}\\) tar upp')],
        '7.63': [('\\(2{,}00\\ \\mathrm{kg}\\) vatten värms med en värmare märkt', 'Hon värmer \\(2{,}00\\ \\mathrm{kg}\\) vatten med en värmare märkt')],
        '8.481': [('\\(1{,}3\\cdot10^9\\) elektroner flyttas från det ena klotet till det andra.', 'Sedan flyttas \\(1{,}3\\cdot10^9\\) elektroner från det ena klotet till det andra.')],
    },
    'ma1': {'5.242': [(r'=5+x\]\[2+2x', r'=5+x\]' + NYTT_BLOCK + r'\[2+2x'), (r'2+2x=5+x\]\[x=3', r'2+2x=5+x\]' + NYTT_BLOCK + r'\[x=3')]},
    'matf1': {
        '3.02': [(r'e^x\,dx\]\[=xe^x', r'e^x\,dx\]' + NYTT_BLOCK + r'\[=xe^x')],
        '3.01': [
            ('<p>Med produktregeln försvinner de extra termerna:</p><div class="facit-matte"><p>Sätt', '<p>Sätt'),
            (r'Produktregeln ger</p>\[', r'Med produktregeln försvinner de extra termerna:</p><div class="facit-matte">\['),
            (r"P'(x))\end{aligned}\]\[2P(x)-P'(x)\]\[=x^2+x", r"P'(x))\end{aligned}\]" + NYTT_BLOCK + r"\[2P(x)-P'(x)=x^2+x"),
            (r'=x^2\]<p>Derivatan är alltså \(x^2e^{-2x}\).</p></div>', r'=x^2\]</div><p>Derivatan är alltså \(x^2e^{-2x}\).</p>'),
        ],
    },
    'mato1': {'4.551': [('Kalla vinkeln A.', 'Kalla vinkeln \\(A\\).'), (r'=\frac17\]\[A=', r'=\frac17\]' + NYTT_BLOCK + r'\[A=')],
              '4.555': [(r'=\frac{45}{144}\]\[C=', r'=\frac{45}{144}\]' + NYTT_BLOCK + r'\[C=')],
              '4.44': [('Det fås i punkten \\((4,4)\\)', 'Det fås i punkten \\((4,4)\\).')]},
    'mato2': {'4.687': [('de naturliga talen \\(0, 1, 2, \\ldots\\)</p>', 'de naturliga talen \\(0, 1, 2, \\ldots\\).</p>')]},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            andrat = ersatt(q, par)
            if isinstance(q.get('rättSvar'), list):  # rätt alternativ står också i kortets lista
                byte = dict(par)
                ny = [byte.get(x, x) if isinstance(x, str) else x for x in q['rättSvar']]
                andrat, q['rättSvar'] = andrat or ny != q['rättSvar'], ny
            if andrat:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
