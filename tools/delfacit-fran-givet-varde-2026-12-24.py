r"""Kvalitetslyftet omgång 231: delkortets facit börjar i det värde som frågan ger.

När en senare del visas för sig står resultatet från den förra delen i frågan ("Perioden är 0,567 s."). Facit räknade ändå
fram samma tal en gång till innan det besvarade frågan. De stegen är borttagna i delkortet; i hela kortets facit står
uträkningen kvar i den del där den hör hemma.

BORT: kurs -> "id del" -> (steg att ta bort, antal steg som ska vara kvar). TEXT: byten i delens facit. FRAGA: fler siffror
i det givna värdet där svaret annars skulle skilja sig från hela kortets svar.

    python -X utf8 tools/delfacit-fran-givet-varde-2026-12-24.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

HOR = r'<p>\(I_0=10^{-12}\) W/m² är hörtröskeln.</p>'
NIVA = r'Den totala ljudnivån: \(L=10\lg\dfrac{I}{I_0}\)</p>'
NIVA2 = r'Ljudnivån: \(L=10\lg\dfrac{I}{I_0}\)</p>'

BORT = {
    'fy1': {'7.13 a': ([0], 2), '8.143 b': ([0], 1), '8.146 b': ([0], 1), '3.386 b': ([0], 1),
            '4.912 c': ([1, 2], 4), '5.641 b': ([1], 2)},
    'fy2': {
        '1.35 c': ([0], 2), '1.73 b': ([0], 2), '1.77 c': ([0], 1), '1.119 b': ([0], 1), '1.122 c': ([0], 1),
        '1.133 b': ([0, 1], 1), '2.466 b': ([0], 1), '2.466 c': ([0], 1), '2.472 b': ([0, 1], 2), '2.476 b': ([0], 2),
        '2.507 c': ([0], 1), '2.508 c': ([0], 2), '2.518 b': ([0], 2), '2.521 b': ([0, 1], 1), '2.528 c': ([0], 2),
        '2.537 c': ([0], 1), '4.48 c': ([0, 1], 1), '2.449 b': ([0], 1), '2.449 c': ([0], 2), '2.453 c': ([0], 2),
        '2.461 b': ([0], 1), '2.351 b': ([0], 1), '2.352 b': ([0], 2), '2.352 c': ([0], 2), '2.353 b': ([0], 2),
        '2.353 c': ([0], 2), '2.357 b': ([0], 2), '2.357 c': ([0], 2), '3.353 b': ([0, 1], 1), '3.320 b': ([0], 1),
        '3.324 b': ([0], 2), '3.328 b': ([0], 2), '3.333 b': ([0], 1), '2.428 b': ([0], 1), '2.429 c': ([0], 3),
        '2.432 c': ([0], 1), '2.436 b': ([0], 2), '2.388 b': ([0], 1), '2.404 b': ([0, 1], 1), '2.405 b': ([0], 2),
        '2.413 b': ([2], 3), '2.418 b': ([0, 1], 1), '2.420 b': ([0], 1), '2.364 b': ([1], 2), '2.369 b': ([0, 1], 1),
        '2.370 b': ([0], 2), '2.371 b': ([0], 1), '2.378 b': ([0, 1], 2), '2.383 b': ([0, 1], 3), '2.383 c': ([0, 1, 2], 3),
        '2.321 b': ([0], 1), '2.321 c': ([0], 1), '2.322 b': ([0], 1), '2.322 c': ([0, 1], 2), '2.323 b': ([0, 1], 2),
        '2.325 b': ([0, 1, 2], 1), '2.326 b': ([0, 1, 2], 1), '2.335 c': ([0], 1), '2.339 b': ([0, 1], 1),
        '2.349 b': ([0, 1], 2), '2.349 c': ([0, 1], 2), '2.350 b': ([0, 1], 2), '2.350 c': ([0, 1, 2, 3], 1),
        '3.388 b': ([0], 1), '3.397 b': ([0], 1), '3.397 c': ([0], 1), '4.423 b': ([0], 1), '3.402 c': ([1], 2),
        '3.407 b': ([0, 1], 1), '3.407 c': ([0, 1], 1), '3.407 d': ([0, 1, 2], 1), '4.499 b': ([0], 2),
        '4.373 b': ([0, 1], 1), '4.382 b': ([0], 1), '4.382 c': ([0], 1), '4.405 b': ([0], 1), '4.405 c': ([0, 1], 1),
        '4.407 b': ([0], 2), '2.488 b': ([0], 1), '2.492 b': ([0], 1), '2.505 d': ([0], 1),
        '2.374 b': ([0], 1), '2.440 b': ([0], 1), '2.484 b': ([0], 1), '3.328 c': ([0], 2), '3.404 b': ([0, 1], 1),
        '2.424 b': ([0], 1), '4.433 b': ([0], 3), '2.533 b': ([0], 1), '2.533 c': ([0], 1),
    },
    'ma1': {'7.21 b': ([0], 1)},
    'matf1': {'2.612 b': ([0], 4), '2.614 b': ([0, 1, 2], 2), '4.531 b': ([1], 3)},
}
TEXT = {
    'fy1': {
        '5.82 b': [(r'\Delta p=220\cdot0{,}40=88\ ', r'\Delta p=I=88\ \mathrm{Ns}=88\ ')],
        '5.161 b': [(r'\Delta p=80\cdot0{,}25=20\ ', r'\Delta p=I=20\ \mathrm{Ns}=20\ ')],
        '8.47 d': [('N. Tyngdkraften är:</p><div class="facit-matte">'
                    r'\[F_g=mg=9{,}109\cdot10^{-31}\cdot9{,}82\approx8{,}95\cdot10^{-30}\ \mathrm{N}\]</div>',
                    r'N och tyngdkraften är \(8{,}95\cdot10^{-30}\) N.</p>')],
        '4.912 c': [(r'\begin{aligned}&m=40\ \mathrm{kg}\\&\mu_k=0{,}40\\&s=2{,}5\ \mathrm m\\&a_{\text{lastbil}}=-6{,}5\ \mathrm{m/s^2}\end{aligned}',
                     r'\begin{aligned}&s=2{,}5\ \mathrm m\\&a_{\text{lastbil}}=-6{,}5\ \mathrm{m/s^2}\\&a_{\text{låda}}=-3{,}93\ \mathrm{m/s^2}\end{aligned}')],
        '3.386 b': [(r'2\cdot\frac{832}{441}\cdot280', r'2\cdot1{,}887\cdot280')],
        '3.388 b': [
            ('Startfart och acceleration</p><p>Startfarten är</p><div class="facit-matte">'
             r'\[v_A=\frac{142}{11}\approx12{,}91\ \mathrm{m/s}\]</div><p>Med hastighetsformeln:</p>',
             r'Hastighetsformeln: \(v=v_0+at\), lös ut \(a\)</p>'),
            (r'\[a=\frac{18-\frac{142}{11}}{11}=\frac{56}{121}\approx0{,}463\ ', r'\[a=\frac{18-12{,}91}{11}\approx0{,}4627\ ')],
    },
    'fy2': {
        '1.119 b': [('34{,}64', '34{,}6')], '1.122 c': [('704{,}3', '704')],
        '2.436 b': [('S-vågornas tid</p>', r'S-vågornas tid: \(t=\dfrac{s}{v}\)</p>')],
        '3.320 b': [('8{,}51', '8{,}5')], '3.333 b': [('5{,}10', '5{,}1')], '2.428 b': [('{10{,}0}', '{10}')],
        '2.405 b': [('24{,}32', '24{,}3')], '2.418 b': [('78{,}57', '78{,}6')], '2.335 c': [('3{,}31', '3{,}3'), (NIVA, NIVA + HOR)],
        '2.321 b': [('6{,}04', '6{,}0')], '2.321 c': [(r'6{,}04\cdot3600\approx22\,000', r'6{,}0\cdot3600=21\,600')],
        '2.323 b': [('gränsvärdet 94 dB</p>', r'gränsvärdet 94 dB: \(I=I_0\cdot10^{L/10}\)</p>' + HOR)],
        '2.339 b': [(NIVA, NIVA + HOR)], '2.349 b': [(NIVA2, NIVA2 + HOR)], '2.350 b': [(NIVA2, NIVA2 + HOR)],
        '2.349 c': [('Intensiteten vid 30 dB</p>', r'Intensiteten vid 30 dB: \(I=I_0\cdot10^{L/10}\)</p>' + HOR)],
        '4.423 b': [('2{,}831', '2{,}83')], '3.407 b': [('0{,}1287', '0{,}129')], '3.407 c': [('0{,}1287', '0{,}129')],
        '4.373 b': [('1{,}418', '1{,}42')], '2.488 b': [('2{,}456', '2{,}46')], '2.505 d': [('0{,}604', '0{,}60')],
        '2.424 b': [(r'Vågens hastighet: \(v=\dfrac{\lambda}{T}\)', r'Vågens hastighet: \(v=f\lambda\)'),
                    (r'\[v=\frac{2{,}76}{3{,}50}\approx', r'\[v=0{,}286\cdot2{,}76\approx')],
        '2.440 b': [(r'\frac{84\,800\cdot0', r'\frac{8{,}5\cdot10^4\cdot0')], '2.484 b': [('{129\\,600}', r'{1{,}3\cdot10^5}')],
        '3.404 b': [('4\\,585{,}9', '4\\,586')],
        '3.328 c': [(r'Rörelseenergi: \(E_k=\dfrac{mv^2}{2}\)</p>', r'Från megaelektronvolt till joule: \(1~\text{MeV}=1{,}602\cdot10^{-13}~\text{J}\)</p>'),
                    (r'\[E_k=\frac{6{,}64\cdot10^{-27}\cdot(1{,}807\cdot10^7)^2}{2}\approx1{,}084\cdot', r'\[E_k=6{,}8\cdot1{,}602\cdot10^{-13}\approx1{,}089\cdot'),
                    (r'\frac{1{,}084\cdot', r'\frac{1{,}089\cdot')],
        '4.48 c': [(r'Massan i atommassenheter: \(1~\text{u}=1{,}66\cdot10^{-27}~\text{kg}\)</p><div class="facit-matte">'
                    r'\[\frac{3{,}34\cdot10^{-27}}{1{,}66\cdot10^{-27}}\approx2{,}0\]</div><p>Protonen',
                    r'Jämför massan \(2{,}0\ \mathrm u\) med partiklarnas massor</p><p>Protonen')],
        '2.413 b': [
            (r'\[v_1=\sqrt', r'\[v=\sqrt'),
            (r'<div class="facit-matte">\[v_2=\sqrt{\frac{16{,}0\cdot9{,}82}{0{,}00200}}\approx280{,}3\ \mathrm{m/s}\]</div>', ''),
            (r'Antalet bukar: \(f=\dfrac{nv}{2L}\)</p><p>Frekvensen är densamma. Den lättare vikten ger en buk till.</p>',
             r'Antalet bukar med 25,0 kg: \(f=\dfrac{nv}{2L}\), lös ut \(n\)</p>'),
            (r'\[\begin{aligned}&n\cdot350{,}4=(n+1)\cdot280{,}3\\&70{,}1n=280{,}3\\&n\approx4\end{aligned}\]',
             r'\[n=\frac{2Lf}{v}=\frac{2\cdot2{,}00\cdot350}{350{,}4}\approx4\]')],
        '2.364 b': [(r'Grundton i en öppen pipa: \(L=\dfrac{\lambda}{2}\)</p>',
                     r'Grundton i en öppen pipa: \(L=\dfrac{\lambda}{2}\)</p><p>När frekvensen fördubblas halveras våglängden. '
                     r'Då halveras också pipans längd.</p>')],
        '2.383 b': [(r'Grundton i en öppen pipa: \(L=\dfrac{\lambda}{2}\)</p><div class="facit-matte">'
                     r'\[L=\frac{0{,}7795}{2}\approx0{,}3898\ ',
                     r'Grundton i en öppen pipa: \(L=\dfrac{\lambda}{2}\), lös ut \(\lambda\)</p><div class="facit-matte">'
                     r'\[\lambda=2\cdot0{,}390=0{,}780\ '),
                    (r'{0{,}7795}', r'{0{,}780}')],
    },
}
FRAGA = {'fy2': {
    '1.133 b': ('12,4 s', '12,44 s'), '2.507 c': ('11,5 N/m', '11,52 N/m'), '2.449 b': ('är 200 N/m', 'är 199,6 N/m'),
    '2.449 c': ('är 200 N/m', 'är 199,6 N/m'), '3.328 b': (r'1{,}8\cdot10^7', r'1{,}807\cdot10^7'),
    '2.325 b': (r'5{,}5\cdot', r'5{,}54\cdot'), '2.326 b': (r'5{,}5\cdot', r'5{,}54\cdot'),
    '3.388 b': ('4,15 mT', '4,147 mT'), '3.402 c': ('är 60 V', 'är 60,3 V'),
    '3.404 b': ('4,59 kV', '4,586 kV'), '2.533 b': ('28,4 mJ', '28,35 mJ'), '2.533 c': ('28,4 mJ', '28,35 mJ'),
}}


def kapa(s, bort, kvar, var):
    fore, resten = s.split('<li>', 1)
    steg = ('<li>' + resten).split('</li>')
    slut = steg.pop()
    if len(steg) == kvar:
        return s
    assert len(steg) == kvar + len(bort) and all(x.startswith('<li>') for x in steg), (var, len(steg))
    return fore + ''.join(x + '</li>' for i, x in enumerate(steg) if i not in bort) + slut


def ersatt(s, a, b, var):
    if (b and b in s) or (not b and a not in s):
        return s
    assert a in s, (var, a)
    return s.replace(a, b)


def main(skriv):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1'):
        k = Kortbyte(kurs)
        bort, text, fraga = BORT.get(kurs, {}), TEXT.get(kurs, {}), FRAGA.get(kurs, {})
        delar = {}
        for nyckel in [*bort, *text, *fraga]:
            uid, e = nyckel.split(' ')
            delar.setdefault(uid, {})[e] = nyckel
        for uid, lista in delar.items():
            q = k.kopia(uid)
            for d in q['spelDelar']:
                n = lista.get(d['etikett'])
                if not n:
                    continue
                if n in bort:
                    d['s'] = kapa(d['s'], *bort[n], n)
                for a, b in text.get(n, []):
                    d['s'] = ersatt(d['s'], a, b, n)
                if n in fraga:
                    traff = 0
                    for f in ('t', 'fraga'):
                        for mellan in (' ', '\u00a0'):
                            a, b = (x.replace(' N/m', mellan + 'N/m') for x in fraga[n])
                            if d.get(f) and (a in d[f] or b in d[f]):
                                traff += 1
                                d[f] = d[f] if b in d[f] else d[f].replace(a, b)
                                break
                    assert traff, (n, fraga[n])
            k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
