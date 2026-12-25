r"""Kvalitetslyftet omgång 278: eleven avrundar själv, och en fysikrad börjar inte med ett löst likhetstecken.

Ma1 7.430-7.435 är överslag, men instruktionen gav de avrundade talen ("Avrunda till 4 m och 5 m."). Den säger nu
till vilken noggrannhet eleven ska avrunda. Två ledtrådar gjorde samma sak och frågar nu efter de runda talen.
I tolv Fy2-facit och två Fy1-facit stod beräkningen på två rader där den andra började med "=" eller "≈" utan
vänsterled. Raderna är hopslagna, och 4.350 och 4.352 har fått rubriker som säger vad steget gör.
Tre frågor skrev f(2,01) med ett komma som gav ett glapp mitt i talet, och SGD(84, 126) kunde läsas som ett decimaltal.

    python -X utf8 tools/overslag-och-losa-likhetstecken-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

OVERSLAG = {
    '7.430': ('Avrunda antalet till tiotal och priset till hundratal.', None),
    '7.431': ('Avrunda måtten till hela meter.', 'Vilken hel meter ligger närmast 3,9 m, och vilken ligger närmast 5,1 m?'),
    '7.432': ('Avrunda volymen till hundratal och antalet dunkar till tiotal.',
              'Hur många hundra liter är det ungefär? Hur många tiotal dunkar?'),
    '7.433': ('Avrunda timlönen till hundratal och antalet timmar till tiotal.',
              'Vilka runda tal ligger nära 207 och 41?'),
    '7.434': ('Avrunda vikten till en decimal och priset till hundratal.',
              'Är 0,48 kg nära ett helt eller ett halvt kilo? Ungefär vad kostar ett kilo?'),
    '7.435': ('Avrunda beloppet till tusental och antalet personer till tiotal.', None),
}
HOP = {
    'fy2': ['3.130', '3.131', '4.318', '4.319', '4.329', '4.330', '4.331', '4.349', '4.350', '4.352', '4.353', '6.370'],
    'fy1': ['9.833', '9.884'],
}
# Rubriker som inte sa vad steget gör. Byts efter hopslagningen.
EXTRA = {
    '3.131': [(r'{0{,}015}\,\mathrm V=4{,}0', r'{0{,}015}=4{,}0')],
    '4.349': [(r'10^{-7}}\,\mathrm K=3', r'10^{-7}}=3')],
    '4.350': [(r'\lambda_{\max}=\frac{b}{T}=\frac{2{,}898\cdot10^{-3}}{3\,200}\,\mathrm m\]</div>',
               r'\lambda_{\max}=\frac{b}{T}=\frac{2{,}898\cdot10^{-3}}{3\,200}\approx9{,}06\cdot10^{-7}\,\mathrm m\]</div>'),
              (r'<div class="facit-matte">\[\lambda_{\max}\approx9{,}06\cdot10^{-7}\,\mathrm m\]</div>',
               '<p>Synligt ljus har våglängder mellan cirka 400 nm och 700 nm, så strålning med våglängden 906 nm syns inte.</p>')],
    '4.352': [('Utstrålad effekt per area enligt Stefan–Boltzmanns lag</p><div class="facit-matte">\\[\\frac{P}{A}=\\sigma T^4\\]</div></li><li>'
               '<p class="facit-rubrik">Väggens absoluta temperatur</p>',
               'Utstrålad effekt per area enligt Stefan–Boltzmanns lag: \\(\\dfrac{P}{A}=\\sigma T^4\\)</p>')],
}
RAD = re.compile(r'\\\[((?:(?!\\\]).)*?)\\\]</div>\s*<div class="facit-matte">\\\[\s*(=|\\approx)\s*((?:(?!\\\]).)*?)\\\]', re.S)
ENHET = re.compile(r'(?:\\,|\\ )(?:\\mu)?(?:\\mathrm\{?[^{}]+\}?|\\mathrm [A-Z]|\\text\{[^}]+\})$')


def hop(s):
    def ny(m):
        v, tecken, h = m[1].rstrip(), m[2], m[3]
        e = ENHET.search(v)
        if e and h.rstrip().endswith(e[0]):
            v = v[:e.start()]
        return '\\[' + v + tecken + h + '\\]'
    forra = None
    while forra != s:
        forra, s = s, RAD.sub(ny, s, count=1)
    return s


KOMMA = {
    'mato1': {'2.386': [('f(2,01)', 'f(2{,}01)')]},
    'mato2': {'1.503': [('f(2,5)', 'f(2{,}5)'), ('f(7,5)', 'f(7{,}5)')], '2.491': [('s(2,5)', 's(2{,}5)')]},
}
FALT = ('t', 's', 'fraga', 'spelIntro', 'ledtrad', 'txt', 'kommentar', 'miss', 'rättSvar')
TALPAR = re.compile(r'(\\text\{(?:SGD|MGM)\}\()(\d+(?:,(?:\\,)?\s*\d+)+)(?=\))')
POTENS = re.compile(r'(?<=[\d}]),(?=10\^)')


def overallt(o, f):
    if isinstance(o, list):
        return [overallt(x, f) for x in o]
    if isinstance(o, dict):
        return {k: (f(v) if k in FALT and isinstance(v, str) else overallt(v, f) if isinstance(v, (list, dict)) else v)
                for k, v in o.items()}
    return o


def talpar(s):
    return TALPAR.sub(lambda m: m[1] + ',\\,'.join(re.findall(r'\d+', m[2])), s)


def komma(skriv):
    for kurs, kort in KOMMA.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            def f(s, par=par):
                for a, b in par:
                    s = s.replace(a, b)
                return s
            k.byt(overallt(k.kopia(uid), f))
        print(kurs, end=' ')
        k.spara(skriv)
    k = Kortbyte('matf1')
    for uid, q in k.Q.items():
        ny = overallt(q, talpar)
        if ny != q:
            k.byt(ny)
    print('matf1', end=' ')
    k.spara(skriv)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    komma(skriv)
    k = Kortbyte('ma1')
    for uid, (instr, led) in OVERSLAG.items():
        q = k.kopia(uid)
        q['kgInstruktion'] = instr
        if led:
            q['ledtrad'] = f'<p>{led}</p>'
        k.byt(q)
    q = k.kopia('3.196')
    q['alternativ'] = overallt(q['alternativ'], lambda s: POTENS.sub(lambda m: ',\\ ', s))
    k.byt(q)
    print('ma1', end=' ')
    k.spara(skriv)
    for kurs, idn in HOP.items():
        k = Kortbyte(kurs)
        for uid in idn:
            q = k.kopia(uid)
            q['s'] = hop(q['s'])
            for gammal, ny in EXTRA.get(uid, []):
                if ny not in q['s']:
                    assert gammal in q['s'], (uid, gammal)
                    q['s'] = q['s'].replace(gammal, ny)
            k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
