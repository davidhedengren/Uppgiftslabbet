"""Omgång 51 (2026-12-23): fysikfacit som bara påstod ett mellanresultat, till exempel \\(a\\approx0{,}227\\), utan uträkning.

Uträkningen skrivs ut i delens facit och på samma ställe i kortets samlade facit.  --skriv sparar.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BÖRJAN = '<ol class="facit-steglista" role="list">'
M = r'\[%s\]'
A559 = (r'\[a\approx0{,}227\ \mathrm{m/s^2}\]', r'\[a=\frac{160-0{,}52\cdot30\cdot9{,}82}{30}\approx0{,}227\ \mathrm{m/s^2}\]')
A564 = (r'\[a\approx1{,}6535\ \mathrm{m/s^2}\]', r'\[a=\frac{650-0{,}18\cdot190\cdot9{,}82}{190}\approx1{,}6535\ \mathrm{m/s^2}\]')
SYSTEM = ('>Accelerationen<', r'>Hela systemet: \(F_{\text{res}}=m_{\text{tot}}\,a\)<')
F120 = (r'\[F\approx10\,720\ \mathrm N\]', r'\[F=12\,000\cdot9{,}82\sin4{,}0^\circ+2500\approx10\,720\ \mathrm N\]')
W123 = [(r'\[mgs\sin15^\circ\approx686{,}23\ \mathrm J\]', r'\[\begin{aligned}mgs\sin15^\circ&=45\cdot9{,}82\cdot6{,}0\sin15^\circ\\&\approx686{,}23\ \mathrm J\end{aligned}\]'),
        (r'\[\mu mg\cos15^\circ\cdot s\approx640{,}26\ \mathrm J\]', r'\[\begin{aligned}&\mu mg\cos15^\circ\cdot s\\&=0{,}25\cdot45\cdot9{,}82\cos15^\circ\cdot6{,}0\\&\approx640{,}26\ \mathrm J\end{aligned}\]')]
S671 = (r'\[F_s=589{,}2\ \mathrm N\]', r'\[F_s=mg=60\cdot9{,}82=589{,}2\ \mathrm N\]')
S672 = (r'\[F_s=39{,}28\ \mathrm N\]', r'\[F_s=4{,}0\cdot9{,}82=39{,}28\ \mathrm N\]')
FY1 = {
    ('4.237', 'd'): [(r'\[F_1+F_2=785{,}6\ \mathrm N\]', r'\[F_1+F_2=80\cdot9{,}82=785{,}6\ \mathrm N\]')],
    ('4.559', 'b'): [SYSTEM],
    ('4.559', 'c'): [SYSTEM, A559],
    ('4.564', 'b'): [SYSTEM, A564],
    ('4.564', 'c'): [A564],
    ('4.570', 'b'): [SYSTEM, (r'\[a\approx2{,}455\ \mathrm{m/s^2}\]', r'\[a=\frac{3{,}0\cdot9{,}82-0{,}20\cdot5{,}0\cdot9{,}82}{8{,}0}=2{,}455\ \mathrm{m/s^2}\]')],
    ('4.573', 'a'): [(r'\frac{29{,}46-7{,}86}', r'\frac{3{,}0\cdot9{,}82-7{,}86}')],
    ('4.573', 'b'): [('>Största vilofriktion<', r'>Största vilofriktion: \(\mu F_N\)<'),
                     (r'\[F_{\text{max}}\approx7{,}86\ \mathrm N\]', r'\[F_{\text{max}}=0{,}40\cdot2{,}0\cdot9{,}82\approx7{,}86\ \mathrm N\]'), (r'\frac{29{,}46+7{,}86}', r'\frac{3{,}0\cdot9{,}82+7{,}86}')],
    ('4.711', 'b'): [(r'\[F_{\text{res}}=109{,}2\ \mathrm N\]', r'\[F_{\text{res}}=52\cdot2{,}1=109{,}2\ \mathrm N\]')],
    ('4.724', 'd'): [(r'\[b\approx44{,}6\ \mathrm{m/s^2}\]', r'\[b=\frac{5{,}975^2}{2\cdot0{,}40}\approx44{,}63\ \mathrm{m/s^2}\]'), (r'F_N=3570+80\cdot9{,}82', r'F_N=80\cdot44{,}63+80\cdot9{,}82')],
    ('4.700', 'b'): [(r'{2\cdot294{,}6}', r'{2\cdot30\cdot9{,}82}')],
    ('4.715', 'c'): [(BÖRJAN, BÖRJAN + r'<li><p class="facit-rubrik">Resulterande kraft uppåt: \(F_{\text{res}}=F_{\text{lyft}}-F_g\)</p><div class="facit-matte">\[F_{\text{res}}=2{,}35-2{,}00=0{,}35\ \mathrm N\]</div></li>'
                      r'<li><p class="facit-rubrik">Ballongens massa ur tyngdkraften: \(F_g=mg\)</p><div class="facit-matte">\[m=\frac{2{,}00}{9{,}82}\approx0{,}2037\ \mathrm{kg}\]</div></li>')],
    ('4.671', 'b'): [S671], ('4.671', 'c'): [S671], ('4.672', 'b'): [S672], ('4.672', 'c'): [S672],
    ('4.687', 'c'): [(r'\[v_0\approx27{,}78\ \mathrm{m/s}\]', r'\[v_0=\frac{100}{3{,}6}\approx27{,}78\ \mathrm{m/s}\]')],
    ('5.56', 'b'): [(r'\[\Delta E_k=58{,}92\ \mathrm J\]', r'\[\Delta E_k=mgh=1{,}5\cdot9{,}82\cdot4{,}0=58{,}92\ \mathrm J\]')],
    ('5.99', 'b'): [(r'\[u\approx2{,}1213\ \mathrm{m/s}\]', r'\[u=0{,}12\sqrt{\frac{250}{0{,}80}}\approx2{,}1213\ \mathrm{m/s}\]')],
    ('5.110', 'c'): [(r'Newtons andra lag: \(F_{\text{res}}=ma\) och sträckformeln: \(s=\dfrac{at^2}{2}\)', r'Newtons andra lag: \(F_{\text{res}}=ma\), sedan \(v=at\) och \(s=\dfrac{at^2}{2}\)'),
                      (r'\[a=5{,}18\ \mathrm{m/s^2},\quad v=7{,}77\ \mathrm{m/s}\]', r'\[a=\frac{18{,}0-1{,}20\cdot9{,}82}{1{,}20}=5{,}18\ \mathrm{m/s^2}\]</div><div class="facit-matte">\[v=5{,}18\cdot1{,}50=7{,}77\ \mathrm{m/s}\]')],
    ('5.120', 'b'): [F120], ('5.120', 'c'): [F120],
    ('5.123', 'a'): W123, ('5.123', 'b'): W123,
    ('5.132', 'c'): [(r'\[u\approx-7{,}0071\ \mathrm{m/s},\quad v\approx5{,}6057\ \mathrm{m/s}\]', r'\[\begin{aligned}u&=-\sqrt{2\cdot9{,}82\cdot2{,}50}\approx-7{,}0071\ \mathrm{m/s}\\v&=\sqrt{2\cdot9{,}82\cdot1{,}60}\approx5{,}6057\ \mathrm{m/s}\end{aligned}\]')],
}
ABS = [('>Absoluta temperaturer<', r'>Temperaturer i kelvin: \(T=t+273{,}15\)<')]
HELA = {
    'fy1': {
        '5.171': [(r'\[W_f\approx-7{,}09\ \mathrm{kJ}\]', r'\[\begin{aligned}W_f&=-0{,}080\cdot80\cdot9{,}82\cos20^\circ\cdot120\\&\approx-7{,}09\ \mathrm{kJ}\end{aligned}\]'),
                  (r'\[a\approx2{,}620\ \mathrm{m/s^2}\]', r'\[\begin{aligned}a&=9{,}82(\sin20^\circ-0{,}080\cos20^\circ)\\&\approx2{,}620\ \mathrm{m/s^2}\end{aligned}\]')],
        '4.218': [(r'\frac{68{,}74}{1{,}80}', r'\frac{35\cdot9{,}82\cdot0{,}20}{1{,}80}'), (r'\frac{68{,}74}{0{,}90}', r'\frac{35\cdot9{,}82\cdot0{,}20}{0{,}90}')],
        '6.767': ABS, '6.768': ABS, '6.773': ABS,
    },
    'fy2': {
        '4.60': [(r'\mathrm{J}\cdot m\]', r'\mathrm{J\cdot m}\]'), (r'\mathrm{J}\cdot s\]', r'\mathrm{J\cdot s}\]')],
        '4.456': [(r'&\approx1730{,}31\ \mathrm K', r'&\approx1730\ \mathrm K'), (r't&\approx1730{,}31-273{,}15\\&=1457{,}16\ {}', r't&\approx1730-273\\&=1457\ {}'),
                  ('Om inkommande strålning försummas blir svaret cirka 1456,80 °C. Skillnaden är bara 0,36 °C, men omgivningens temperatur ska inte behöva gissas.', 'Omgivningens strålning höjer här svaret med mindre än en grad.')],
    },
}
# "I b och c ändras …" stod också i delarna, där det inte finns något b och c
GAMMAL = ' I b och c ändras en sak i taget från det ursprungliga fallet. Glidfriktionstalet är oförändrat.'
F519 = [(GAMMAL, ''), ('om massan fördubblas?', 'om massan fördubblas men glidfriktionstalet är detsamma?'),
        ('om kontaktytan fördubblas men massan är oförändrad?', 'om massan fortfarande är 120 kg men kontaktytan fördubblas? Glidfriktionstalet är detsamma.')]


def inre(s):
    return s[s.index(BÖRJAN):s.rindex('</p>') + 4]


def byt(s, byten, var):
    fel = 0
    for a, b in byten:
        if (b in s if a in b else a not in s and b in s):
            continue
        if s.count(a) != 1:
            print('SAKNAS', var, s.count(a), a[:90]); fel += 1
            continue
        s = s.replace(a, b)
    return s, fel


def main():
    skriv, fel = '--skriv' in sys.argv, 0
    for kurs in ('fy1', 'fy2'):
        k, n = Kortbyte(kurs), set()
        for (uid, et), byten in (FY1 if kurs == 'fy1' else {}).items():
            q = k.kopia(uid)
            d = next(d for d in q['spelDelar'] if str(d['etikett']).rstrip(')') == et)
            före = inre(d['s'])
            efter, f = byt(före, byten, uid + et)
            fel += f
            if efter == före:
                continue
            d['s'] = d['s'].replace(före, efter)
            if q['s'].count(före) == 1:
                q['s'] = q['s'].replace(före, efter)
            else:
                print('bara delen', uid, et, q['s'].count(före))
            k.byt(q); n.add(uid)
        for uid, byten in HELA[kurs].items():
            q = k.kopia(uid)
            efter, f = byt(q['s'], byten, uid)
            fel += f
            for d in q.get('spelDelar') or []:
                for a, b in byten:
                    if d.get('s') and not (a in b and b in d['s']):
                        d['s'] = d['s'].replace(a, b)
            q['s'] = efter
            if q != k.kopia(uid):
                k.byt(q); n.add(uid)
        if kurs == 'fy1':
            q = k.kopia('4.519')
            for o in [q, *q['spelDelar']]:
                for f in ('t', 'fraga', 'spelIntro'):
                    if o.get(f):
                        for a, b in F519:
                            o[f] = o[f].replace(a, b)
            if q != k.kopia('4.519'):
                k.byt(q); n.add('4.519')
        print(kurs, len(n), sorted(n))
        if not fel:
            k.spara(skriv)


main()
