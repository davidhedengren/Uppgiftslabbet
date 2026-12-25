r"""Kvalitetslyftet omgång 311: samma formel får samma namn i facitrubrikerna.

Fy1: Massa/Volym (inte Densitet) när formeln ger m eller V, Lodrät jämvikt, Tid vid konstant fart, Hastighetsformeln, Elektrisk effekt.
Fy2: Vågens hastighet för v = f*lambda. Ma3c: Enpunktsformen, Integralkalkylens huvudsats, Sinus/Cosinus/Tangens i stället för Definitionen.
Ma4: Integralkalkylens huvudsats, Enpunktsformen och kvadreringsregeln. Produkt- och kvotregeln skrivs med u och v, för funktionen heter ofta f.

    python -X utf8 tools/ett-namn-per-regel-3-2026-12-25.py [--skriv]
"""
import glob
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# (det gamla namnet med början på formeln, det nya)
NAMN = {
    'fy1': [
        (r'Densitet: \(m=', r'Massa: \(m='),
        (r'Densitet: \(V=', r'Volym: \(V='),
        (r'Lodrät kraftjämvikt: ', r'Lodrät jämvikt: '),
        (r'Tid med konstant fart: ', r'Tid vid konstant fart: '),
        (r'Sträcka med konstant fart: ', r'Sträcka vid konstant fart: '),
        (r'Hastighet vid konstant acceleration: \(v=v_0+at\)', r'Hastighetsformeln: \(v=v_0+at\)'),
        (r'Tyngdkraften: \(F_g=mg\)', r'Tyngdkraft: \(F_g=mg\)'),
        (r'Accelerationen: \(a=\dfrac{\Delta v}', r'Acceleration: \(a=\dfrac{\Delta v}'),
        (r'Effekt: \(P=UI', r'Elektrisk effekt: \(P=UI'),
        (r'Effekt: \(E=Pt\)', r'Energi: \(E=Pt\)'),
        (r'Tid för arbetet: \(P=', r'Effekt: \(P='),
        (r'Rörelseenergin: \(E_k=', r'Rörelseenergi: \(E_k='),
    ],
    'fy2': [(r'Vågekvationen: \(v=', r'Vågens hastighet: \(v=')],
    'mato1': [
        ('Punkt–riktningsformen: ', 'Enpunktsformen: '),
        ('Integralkalkylens fundamentalsats: ', 'Integralkalkylens huvudsats: '),
        (r'Integralens värde: \(\displaystyle', r'Integralkalkylens huvudsats: \(\displaystyle'),
        (r'Definitionen: \(\sin v=', r'Sinus: \(\sin v='),
        (r'Definitionen: \(\cos v=', r'Cosinus: \(\cos v='),
        (r'Definitionen: \(\tan v=', r'Tangens: \(\tan v='),
        (r'Derivera: \(D(e^x)=e^x\)', r'Derivatan av \(e^x\): \(D(e^x)=e^x\)'),
        (r'Derivera: \(D(e^{kx})=', r'Derivatan av \(e^{kx}\): \(D(e^{kx})='),
    ],
    'mato2': [
        (r'Integralens värde: \(\displaystyle', r'Integralkalkylens huvudsats: \(\displaystyle'),
        ('Enpunktsformeln: ', 'Enpunktsformen: '),
        ('Andra kvadreringsregeln: ', 'Kvadreringsregeln: '),
        ('Utveckla med andra kvadreringsregeln', 'Utveckla med kvadreringsregeln'),
        (r"Kvotregeln: \(D\dfrac fg=\dfrac{f'g-fg'}{g^2}\)",
         r"Kvotregeln: \(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\)"),
        (r"Kvotregeln: \(\left(\dfrac fg\right)'=\dfrac{f'g-fg'}{g^2}\)",
         r"Kvotregeln: \(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\)"),
        (r"Kvotregeln \(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\)",
         r"Kvotregeln: \(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\)"),
        (r"Produktregeln: \(D(f\cdot g)=f'g+fg'\)",
         r"Produktregeln: \((uv)'=u'v+uv'\)"),
        (r"Produktregeln: \((fg)'=f'g+fg'\)",
         r"Produktregeln: \((uv)'=u'v+uv'\)"),
        (r"Kedjeregeln: \(\left(\tan u\right)'=\dfrac{u'}{\cos^2u}\)",
         r"Kedjeregeln: \(\left(\tan u\right)'=\dfrac{1}{\cos^2u}\cdot u'\)"),
    ],
}
RUBRIK = re.compile(r'(<p class="facit-rubrik">)(.*?)(</p>)', re.S)
LISTOR = {'fy1': 'fy1-rubriker-*.txt', 'fy2': 'fy2-rubriker-*.txt', 'mato1': 'ma3-rubriker-*.txt', 'mato2': 'ma4-rubriker-*.txt'}


def nytt_namn(rubrik, par):
    for gammal, ny in par:
        if rubrik.startswith(gammal):
            return ny + rubrik[len(gammal):]
    return rubrik


def main():
    skriv = '--skriv' in sys.argv
    andrat = False
    for kurs, par in NAMN.items():
        k = Kortbyte(kurs)
        n = 0
        for q0 in list(k.Q.values()):
            if q0.get('historisk') or not any(g[0] in str(q0.get('s') or '') or any(g[0] in str(d.get('s') or '') for d in q0.get('spelDelar') or []) for g in par):
                continue
            q = k.kopia(q0['id'])
            fore = repr(q)
            for v in [q] + (q.get('spelDelar') or []):
                if isinstance(v.get('s'), str):
                    v['s'] = RUBRIK.sub(lambda m: m[1] + nytt_namn(m[2], par) + m[3], v['s'])
            if repr(q) != fore:
                k.byt(q)
                n += 1
        if n:
            k.spara(skriv)
            andrat = True
        print(kurs, n, 'kort')
        for fil in glob.glob(os.path.join(HAR, LISTOR[kurs])):
            with open(fil, encoding='utf-8', newline='') as f:
                text = f.read()
            ny = re.sub(r'(?m)^(# )([^\r\n]*)', lambda m: m[1] + nytt_namn(m[2], par), text)
            if ny != text:
                andrat = True
                print('  ', os.path.basename(fil))
                if skriv:
                    with open(fil, 'w', encoding='utf-8', newline='') as f:
                        f.write(ny)
    print(('skrivet' if skriv else 'provkörning') if andrat else 'inga ändringar')


if __name__ == '__main__':
    main()
