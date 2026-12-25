r"""Kvalitetslyftet omgång 307: steg som bara gav ett färdigt tal, till exempel "Lös ut F: F ≈ 137 N", visar nu uträkningen.

Dessutom: ledtrådarna i Ma1 0.1282 och 0.1283 frågar i stället för att ge första steget, och Fy1 9.95 skriver ut
gammastrålning och alfastrålning.

    python -X utf8 tools/uppstallningen-syns-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'fy1': {
        '2.313': [(r'\[t_A\approx536{,}29\ \mathrm s,\quad t_B\approx538{,}46\ \mathrm s\]',
                   r'\[\begin{aligned}t_A&\approx375{,}00+161{,}29=536{,}29\ \mathrm s\\t_B&\approx333{,}33+205{,}13=538{,}46\ \mathrm s\end{aligned}\]'),
                  ('<p>Subtrahera med oavrundade tider. A har den kortare tiden.</p>', '<p>A har den kortare tiden.</p>'),
                  (r'\[\Delta t\approx2{,}17\ \mathrm s\]', r'\[\Delta t\approx538{,}46-536{,}29=2{,}17\ \mathrm s\]')],
        '4.34': [(r'\[m=2{,}5\ \mathrm{kg}\]', r'\[m=\frac{3{,}0}{1{,}2}=2{,}5\ \mathrm{kg}\]')],
        '4.516': [(r'\[f\approx81\ \mathrm N\]', r'\[f=f_{\max}\approx81\ \mathrm N\]')],
        '4.616': [(r'\[a\approx-6{,}76\ \mathrm{m/s^2}\]',
                   r'\[a=-9{,}82(\sin35{,}0^\circ+0{,}14\cos35{,}0^\circ)\approx-6{,}76\ \mathrm{m/s^2}\]')],
        '4.1257': [(r'\[F\approx137\ \mathrm N\]', r'\[F=\frac{70\cdot9{,}82\cdot0{,}30}{1{,}5}\approx137\ \mathrm N\]')],
        '4.1258': [(r'\[N\approx26{,}8\ \mathrm N\]', r'\[N=\frac{15\cdot9{,}82\cdot2{,}0\cos70^\circ}{4{,}0\sin70^\circ}\approx26{,}8\ \mathrm N\]')],
        '4.1259': [(r'\[F\approx430\ \mathrm N\]', r'\[F=\frac{5{,}0\cdot9{,}82\cdot0{,}35}{0{,}040}\approx430\ \mathrm N\]')],
        '5.152': [(r'<div class="facit-matte">\[\frac{m}{t}=2{,}5\ \mathrm{kg/s}\]',
                   r'<p>En liter vatten har massan 1,0 kg.</p><div class="facit-matte">\[\frac{m}{t}=1{,}0\cdot2{,}5=2{,}5\ \mathrm{kg/s}\]')],
        '5.254': [(r'\[W=35\,000\ \mathrm J\]', r'\[W=5000+30\,000=35\,000\ \mathrm J\]')],
        '5.497': [(r'\[W=17\,676\ \mathrm J', r'\[W=10\cdot1767{,}6=17\,676\ \mathrm J')],
        '5.546': [(r'\[W\approx1{,}49\cdot10^6\ \mathrm J\]', r'\[W\approx273\,000+969\,000+247\,500\approx1{,}49\cdot10^6\ \mathrm J\]')],
        '7.271': [(r'\[E\approx14{,}7\ \mathrm{kJ}\]', r'\[E\approx13{,}36+1{,}34=14{,}7\ \mathrm{kJ}\]')],
        '7.272': [(r'\[E\approx50{,}2\ \mathrm{kJ}\]', r'\[E\approx45{,}2+5{,}02\approx50{,}2\ \mathrm{kJ}\]')],
        '7.275': [(r'\[m\approx0{,}118\ \mathrm{kg}\]', r'\[m=\frac{41{,}8}{334+20{,}9}\approx0{,}118\ \mathrm{kg}\]')],
        '8.405': [(r'\mathcal E_{\text{tot}}&=3{,}0\ \mathrm V\\r_{\text{tot}}&=0{,}410\ \Omega',
                   r'\mathcal E_{\text{tot}}&=1{,}5+1{,}5=3{,}0\ \mathrm V\\r_{\text{tot}}&=0{,}255+0{,}155=0{,}410\ \Omega')],
        '9.95': [('<p>En vävnad får 4,0 mGy av gamma eller alfa.</p>',
                  '<p>En vävnad kan bestrålas med gammastrålning eller med alfastrålning. Den absorberade dosen är 4,0 mGy i båda fallen.</p>'),
                 ('Bestäm ekvivalent dos för gamma i mSv.', 'Bestäm den ekvivalenta dosen för gammastrålningen i mSv.'),
                 ('Bestäm ekvivalent dos för alfa i mSv.', 'Bestäm den ekvivalenta dosen för alfastrålningen i mSv.'),
                 ('Varför kan alfa ge större skada vid samma absorberade dos?', 'Varför kan alfastrålningen ändå ge större biologisk skada?'),
                 ('Den absorberade dosen är lika stor i båda fallen. Varför kan alfa ändå ge större biologisk skada?',
                  'Varför kan alfastrålningen ändå ge större biologisk skada?')],
    },
    'fy2': {
        '2.104': [(r'\[I_3\approx3{,}962\cdot10^{-5}', r'\[I_3\approx4\cdot9{,}906\cdot10^{-6}\approx3{,}962\cdot10^{-5}'),
                  (r'\[I_4\approx4{,}755\cdot10^{-6}', r'\[I_4\approx0{,}12\cdot3{,}962\cdot10^{-5}\approx4{,}754\cdot10^{-6}'),
                  (r'\frac{4{,}755\cdot10^{-6}}', r'\frac{4{,}754\cdot10^{-6}}')],
        '2.105': [(r'\[I_1\approx3{,}981\cdot10^{-4}', r'\[I_1=10^{-12}\cdot10^{86/10}\approx3{,}981\cdot10^{-4}')],
    },
    'ma1': {},
}
BRAK = {
    '0.1282': ('Hur kan heltalet 3 skrivas som ett bråk? Vilka tal ger sedan den nya täljaren?',
               'Vilken nämnare kan du ge heltalet 6? Har svarets täljare och nämnare en gemensam delare?',
               'Vilket bråk är lika med heltalet 4? Vad blir täljaren när du multiplicerar?'),
    '0.1283': ('Vilket bråk är lika med heltalet 8? Går svaret jämnt ut?',
               'Hur kan heltalet 12 skrivas som ett bråk? Hur många gånger ryms nämnaren i täljaren på slutet?',
               'Vad blir den nya täljaren och den nya nämnaren? Vilket är det största talet som delar båda?'),
}


def brak(q, texter):
    hela = ''.join(f'<p><strong>{d["etikett"]}</strong> {t}</p>' for d, t in zip(q['spelDelar'], texter))
    if q['ledtrad'] == hela:
        return False
    q['ledtrad'] = hela
    for d, t in zip(q['spelDelar'], texter, strict=True):
        d['ledtrad'] = f'<p>{t}</p>'
    return True


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        if kurs == 'ma1':
            for id_, text in BRAK.items():
                q = k.kopia(id_)
                if brak(q, text):
                    k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
