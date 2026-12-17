"""Gränsvärde och kontinuitet i Ma3c: inget talet e, och tillämpningar på minst nivå 2 (2026-12-17).

Användaren 2026-12-17: ”talet e har vi heller inte gått igenom vid detta skede, så ta bort det, och alla
tillämpningsuppgifter får vara minst nivå 2”.

- De 13 korten i gransvarde med e får en exponentialfunktion a^t med 0 < a < 1 i stället (eller 2^x), som eleverna känner
  från Ma2. Basen är vald nära e^(-k) så att modellerna och figuren i 1.1506 stämmer, och gränsvärdena är desamma.
  Lösningarna förklarar att a^t går mot 0 eftersom basen ligger mellan 0 och 1.
- Tillämpningskort på nivå 1 får nivå 2: 1.942 och 1.1570 i gransvarde, 1.925, 1.926, 1.1434, 1.1594 och 1.1601 i
  kontinuitet.

  python -X utf8 tools/mato1-gransvarde-utan-e-2026-12-17.py [--skriv]
"""
import json
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BAS = {'1.431': '0{,}6', '1.435': '0{,}97', '1.520': '0{,}5', '1.521': '0{,}7', '1.1501': '0{,}95', '1.1506': '0{,}82',
       '1.1525': '0{,}65', '1.1565': '0{,}85', '1.1584': '0{,}75', '1.1665': '0{,}9', '1.1680': '0{,}8'}
AT = r'\(a^t\to0\) när \(t\to\infty\), om \(0\lt a\lt1\)'
MANUELL = {
    '1.431': [('s', r'<p class="facit-rubrik">Vad händer med \(e^{-0{,}5t}\) när t blir stort?</p><div class="facit-matte">\[e^{-0{,}5t}=\frac{1}{e^{0{,}5t}}\ \to\ 0\]</div>',
               r'<p class="facit-rubrik">Vad händer med \(0{,}6^{t}\) när t blir stort?</p><p>Basen ligger mellan 0 och 1. Varje år multipliceras potensen med 0,6, så den blir mindre och mindre.</p><div class="facit-matte">\[0{,}6^{t}\to0\]</div>'),
              ('ledtrad', 'Undersök vad exponentialtermen går mot', r'Undersök vad \(0{,}6^{t}\) går mot')],
    '1.435': [('s', 'Exponentialtermen försvinner när t växer', r'\(0{,}97^{t}\to0\) när t växer')],
    '1.454': [('t', r'(e^x+7)', r'(2^x+7)'),
              ('s', r'\(e^x+7\) har inga hål – sätt in direkt</p><div class="facit-matte">\[e^0+7\]', r'\(2^x+7\) har inga hål – sätt in direkt</p><div class="facit-matte">\[2^0+7\]'),
              ('s', r'\(e^0=1\)', r'\(2^0=1\)')],
    '1.1501': [('s', r'<p>Exponenten blir allt mer negativ, och \(e\) upphöjt till ett stort negativt tal är nära 0.</p>',
                r'<p>Varje minut multipliceras potensen med 0,95. Basen ligger mellan 0 och 1, så potensen blir mindre och mindre.</p>'),
               ('s', 'Termen med e försvinner och 21 blir kvar', 'Termen med potensen försvinner och 21 blir kvar')],
    '1.1527': [('t', r'\frac{7e^{x}+4}{2e^{x}+e^{-x}}', r'\frac{7\cdot2^{x}+4}{2\cdot2^{x}+2^{-x}}'),
               ('s', r'Dela täljare och nämnare med \(e^x\)</p><div class="facit-matte">\[\frac{7+4e^{-x}}{2+e^{-2x}}\]',
                r'Dela täljare och nämnare med \(2^x\)</p><div class="facit-matte">\[\frac{7+4\cdot2^{-x}}{2+2^{-2x}}\]'),
               ('s', r'\(e^{-x}\to0\) och \(e^{-2x}\to0\) när \(x\to\infty\)</p><div class="facit-matte">\[\lim_{x\to\infty}\frac{7+4e^{-x}}{2+e^{-2x}}',
                r'\(2^{-x}\to0\) och \(2^{-2x}\to0\) när \(x\to\infty\)</p><div class="facit-matte">\[\lim_{x\to\infty}\frac{7+4\cdot2^{-x}}{2+2^{-2x}}')],
    '1.1565': [('ledtrad', 'Vad händer med e upphöjt till ett stort negativt tal?', r'Vad händer med \(0{,}85^{t}\) när t blir mycket stort?')],
    '1.1584': [('ledtrad', 'Vad blir e⁰? Sätt in t = 0 och lös ut b.', r'Vad blir \(0{,}75^{0}\)? Sätt in t = 0 och lös ut b.')],
    '1.1665': [('ledtrad', 'Vad händer med e upphöjt till ett allt mer negativt tal?', r'Vad händer med \(0{,}9^{t}\) när t blir mycket stort?')],
    '1.1680': [('ledtrad', 'Vad händer sedan med e^(−0,2t) när t växer?', r'Vad händer sedan med \(0{,}8^{t}\) när t växer?')],
}
TILLAMPNING = ['1.942', '1.1570', '1.925', '1.926', '1.1434', '1.1594', '1.1601']
E_KVAR = re.compile(r'(?<![a-zA-Z\\])e\^|e⁰|e upphöjt|\\\(e\\\)|med e ')


def main():
    k = Kortbyte('mato1')
    for uid in sorted(set(BAS) | set(MANUELL)):
        q = k.kopia(uid)
        assert q['omr'] == 'gransvarde' and not q.get('spelDelar'), uid
        for f, a, b in MANUELL.get(uid, []):
            assert q[f].count(a) == 1, (uid, f, a)
            q[f] = q[f].replace(a, b)
        if uid in BAS:
            B = BAS[uid]
            for f in ('t', 's', 'ledtrad'):
                v = q[f].replace(r'\(e^{-kt}\to0\) när \(t\to\infty\), om \(k\gt 0\)', AT)
                v = re.sub(r'(\d|b)(?:\\,)?e\^\{-0\{,\}\d+t\}', lambda m: m.group(1) + r'\cdot ' + B + '^{t}', v)
                v = re.sub(r'e\^\{-0\{,\}\d+t\}', B + '^{t}', v)
                v = v.replace('e^0=1', B + '^0=1')
                q[f] = v
        assert not E_KVAR.search(json.dumps([q['t'], q['s'], q['ledtrad'], q.get('alternativ')], ensure_ascii=False)), uid
        k.byt(q)
    for uid in TILLAMPNING:
        q = k.kopia(uid)
        if q['traningsniva'] >= 2:
            continue
        assert q['omr'] in ('gransvarde', 'kontinuitet') and not q.get('spelDelar'), uid
        q.update(traningsniva=2, arbetsinsats=2)
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
