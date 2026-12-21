"""Felrapporter 21 december. Kör utan argument för kontroll, --skriv för uppdatering."""
import json
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]


def uppdatera(bank, uid, svar, **fält):
    fil = ROT / f'uppgifter{bank}.js'
    with fil.open(encoding='utf-8', newline='') as f:
        text = f.read()
    start = text.index('[')
    data = json.loads(text[start:text.rindex(']') + 1])
    q, = [t for t in data if t['id'] == uid]
    assert q['rättSvar'] == svar and not q.get('spelDelar')
    ny = dict(q, **fält)
    if ny == q:
        return
    assert q['traningsniva'] == (3 if bank == 'ma1' else 1)
    nl = '\r\n' if '\r\n' in text else '\n'
    def objekt(t):
        return json.dumps(t, ensure_ascii=False, indent=2).replace('\n', nl + '  ')
    assert text.count(objekt(q)) == 1
    ut = text.replace(objekt(q), objekt(ny), 1)
    q.update(fält)
    assert json.loads(ut[start:ut.rindex(']') + 1]) == data
    print(bank, uid, list(fält))
    if '--skriv' in sys.argv:
        with fil.open('w', encoding='utf-8', newline='') as f:
            f.write(ut)


if __name__ == '__main__':
    uppdatera('ma1', '5.672', 26,
        t=('<p>I mars fick ett parti 21 % i en opinionsmätning. I nästa mätning ökar stödet för partiet. '
           'Felmarginalen är ±2 procentenheter i båda mätningarna.</p>'
           '<p>Vilket är det lägsta resultatet i hela procent som partiet kan få i den nya mätningen '
           'om osäkerhetsintervallen inte får ha någon gemensam punkt?</p>'))

    uppdatera('mato1', '1.1568', 24,
        t=(r'<p>\[f(x)=\begin{cases}x^2 &amp; x\lt 3\\x+21 &amp; x\ge 3\end{cases}\]</p>'
           r'<p>Vilket värde närmar sig \(f(x)\) när \(x\) går mot 3 från höger?</p>'),
        ledtrad=r'<p>Tänk dig att \(x=3{,}01\). Vilken rad i formeln ska du använda då?</p>',
        s=('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Till höger om 3 är \(x\gt 3\)</p>'
           r'<p>Då gäller den undre raden, \(f(x)=x+21\).</p></li>'
           r'<li><p class="facit-rubrik">Låt \(x\) gå mot 3 från höger</p>'
           r'<div class="facit-matte">\[\lim_{x\to3^+}(x+21)=3+21=24\]</div></li></ol>'
           r'<p class="facit-svar"><strong>Svar:</strong> \(f(x)\) närmar sig 24.</p></div>'),
        traningsniva=2, arbetsinsats=2)
