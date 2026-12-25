# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 329: kort som övar samma sak frågar inte längre med samma mening.

Elva Ma1-kort löd "X skriver … Likheten stämmer inte …", elva Ma3c-kort "Två sidor i en triangel är … Bestäm arean" och
fem "… 90° … Bestäm den tredje sidan med cosinussatsen". Tal, figurer, facit och svar är oförändrade. Ungefär hälften av
texterna är nya: ett sammanhang, en avläsning i figuren eller en annan fråga om samma likhet.

    python -X utf8 tools/samma-tal-olika-fragor-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# id: hela texten. {F} är kortets figur, som inte ändras.
TEXT = {
    'ma1': {
        '0.653': r'<p>Ett skolbygge kostar \(320\cdot10^5\) kr. Hur skrivs kostnaden i grundpotensform?</p>',
        '0.655': r'<p>En spik är \(76\cdot10^{-3}\) m lång. Vilket av talen är spikens längd i meter, skriven i grundpotensform?</p>',
        '0.656': r'<p>Maja påstår att \(0{,}08\cdot10^4=8\cdot10^4\). Det stämmer inte. Vad är \(0{,}08\cdot10^4\) skrivet i grundpotensform?</p>',
        '0.657': r'<p>I ett lager finns 1 250 lådor med \(10^2\) skruvar i varje, alltså \(1\,250\cdot10^2\) skruvar. '
                 r'Hur skrivs antalet i grundpotensform?</p>',
        '0.658': r'<p>I Ebbas uträkning står det \(0{,}0031\cdot10^8=3{,}1\cdot10^8\), men exponenten till höger är fel. '
                 r'Vilket högerled är rätt?</p>',
        '0.659': r'<p>En cell är \(95\cdot10^{-7}\) m bred. Vilket av talen anger samma bredd i meter?</p>',
        '0.660': r'<p>En ärta har diametern \(0{,}7\cdot10^{-2}\) m. Hur skrivs diametern i grundpotensform?</p>',
        '0.662': r'<p>I ett land bor det 0,025 miljarder människor, alltså \(0{,}025\cdot10^9\). '
                 r'Hur skrivs invånarantalet i grundpotensform?</p>',
    },
    'mato1': {
        '4.311': r'<p>Ett tygmärke har formen av en triangel. Två av sidorna är 9,0 cm och 12,0 cm, och vinkeln mellan dem är 35°. '
                 r'Hur stor area har märket?</p>{F}',
        '4.450': r'<p>En trekantig glasbit i ett mosaikfönster har två sidor som är 8 cm och 7 cm. Vinkeln mellan dem är \(120^\circ\). '
                 r'Hur stor är glasbitens area?</p>{F}',
        '4.462': r'<p>I triangeln i figuren ligger vinkeln \(40^\circ\) mellan två kända sidor. Bestäm triangelns area.</p>{F}',
        '4.778': r'<p>En metallbricka är triangelformad. Två av kanterna är 45 mm och 60 mm, och vinkeln mellan dem är 52°.</p>'
                 r'<p>Bestäm brickans area i cm².</p>',
        '4.447': r'<p>Två pinnar med längderna 3 cm och 4 cm läggs så att de bildar vinkeln \(90^\circ\). '
                 r'Hur långt är det mellan pinnarnas fria ändar? Använd cosinussatsen.</p>{F}',
        '4.461': r'<p>En rektangel har sidorna 8 cm och 15 cm. Diagonalen delar rektangeln i två trianglar, och figuren visar den ena. '
                 r'Bestäm diagonalens längd med cosinussatsen.</p>{F}',
        '4.464': r'<p>Bestäm sidan \(c\) i den rätvinkliga triangeln med cosinussatsen.</p>{F}',
    },
}
# Orden i facit följer den nya frågan.
FACIT = {
    'mato1': {'4.311': [('<strong>Svar:</strong> Cirka ', '<strong>Svar:</strong> Märkets area är cirka ')],
              '4.450': [('<strong>Svar:</strong> Arean är cirka ', '<strong>Svar:</strong> Glasbitens area är cirka ')],
              '4.778': [('<strong>Svar:</strong> Arean är ', '<strong>Svar:</strong> Brickans area är ')]},
}
FIGUR = re.compile(r'<(span|div) class="fig[^"]*">[\s\S]*?</svg></\1>')

if __name__ == '__main__':
    for kurs, kort in TEXT.items():
        k = Kortbyte(kurs)
        for i, ny in kort.items():
            q = k.kopia(i)
            if '{F}' in ny:
                ny = ny.replace('{F}', FIGUR.search(q['t']).group(0))
            else:
                assert '<svg' not in q['t'], i
            s = q['s']
            for a, b in FACIT.get(kurs, {}).get(i, []):
                assert a in s or b in s, i
                s = s.replace(a, b)
            if (q['t'], q['s']) != (ny, s):
                q['t'], q['s'] = ny, s
                k.byt(q)
        print(kurs, *k.spara('--skriv' in sys.argv), sep='\n')
