r"""Dubbletter som skilde sig bara i mellanslag eller uppställning, och Fy2-serier utan sammanhang
(kvalitetslyftet fas 5, omgång 10, 2026-12-22).

Tio uppgifter i Ma1, Ma3c och Ma4 var samma uppgift som en annan i banken. Den senare i varje par får nya tal,
ett nytt facit och en ny ledtråd. Tjugo uppgifter i Fy2 får ett verkligt sammanhang med oförändrade tal, figurer
och svar. Figuren till 4.345 visar nu ljuset nerifrån vattnet. Tio ekvationer i Ma4 och två i Ma3c hade punkt mitt i meningen.

  python -X utf8 tools/dubbletter-2026-12-22.py [--skriv]
"""
import math
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

RAD = '<br><span aria-hidden="true" style="display:block;height:7px"></span>'


def steg(rubrik, *matte):
    return f'<li><p class="facit-rubrik">{rubrik}</p>' + ''.join(f'<div class="facit-matte">\\[{m}\\]</div>' for m in matte) + '</li>'


def kropp(st, svar):
    return f'<ol class="facit-steglista" role="list">{"".join(st)}</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p>'


def facit(st, svar):
    return f'<div class="facit-v2 facit-stegvis">{kropp(st, svar)}</div>'


def delat(q, intro, delar, ledtrad, nivå=None):
    """Kortet och delkorten byggs ur samma källa. delar: (fråga, steg, svar i text, rättSvar)."""
    assert len(delar) == len(q['spelDelar'])
    q['spelIntro'] = f'<p>{intro}</p>'
    q['t'] = q['spelIntro'] + '<p>' + RAD.join(f'{d["etikett"]}) \\({f}\\)' for d, (f, *_) in zip(q['spelDelar'], delar)) + '</p>'
    q['s'] = '<div class="facit-v2 facit-stegvis">' + ''.join(
        f'<div class="facit-del"><span class="facit-mark">{d["etikett"]})</span><div class="facit-arbete">{kropp(st, sv)}</div></div>'
        for d, (_, st, sv, _r) in zip(q['spelDelar'], delar)) + '</div>'
    q['rättSvar'] = [r for *_, r in delar]
    q['ledtrad'] = f'<p>{ledtrad}</p>'
    if nivå:
        q['traningsniva'] = nivå
    for d, (f, st, sv, r) in zip(q['spelDelar'], delar):
        assert set(d) <= {'etikett', 'fraga', 's', 'niva', 'traningsniva', 'poang', 'formaga', 'arbetsinsats'}, d.keys()
        d['fraga'], d['s'] = f'<p>\\({f}\\)</p>', facit(st, sv)
        if nivå:
            d['traningsniva'] = nivå


SUMMA_SIN = r'Additionsformeln: \(\sin(u+v)=\sin u\cos v+\cos u\sin v\)'
SUMMA_COS = r'Additionsformeln: \(\cos(u+v)=\cos u\cos v-\sin u\sin v\)'
DIFF_SIN = r'Subtraktionsformeln: \(\sin(u-v)=\sin u\cos v-\cos u\sin v\)'
DIFF_COS = r'Subtraktionsformeln: \(\cos(u-v)=\cos u\cos v+\sin u\sin v\)'
HUVUD = r'Integralkalkylens huvudsats: \(F(b)-F(a)\)'


def ma1(k):
    q = k.kopia('1.1767')
    q['t'] = r'<p>Lös ekvationen.</p><p>\[\frac{4x-2}{3}=6\]</p>'
    q['s'] = facit([steg(r'Multiplicera båda leden med 3; hela täljaren \(4x-2\) blir kvar', '4x-2=18'),
                    steg('Addera 2 till båda leden', '4x=20'), steg('Dividera båda leden med 4', 'x=5')], r'\(x=5\)')
    q['rättSvar'] = 5
    q['ledtrad'] = r'<p>Hur får du bort nämnaren 3? Vad händer då med täljaren \(4x-2\)?</p>'
    assert (4 * 5 - 2) / 3 == 6
    k.byt(q)


def ma3(k):
    q = k.kopia('1.1321')
    q['t'] = r'<p>Lös ekvationen \(2x^3-18x=0\).</p>'
    q['s'] = facit([steg(r'Bryt ut den gemensamma faktorn: \(ab+ac=a(b+c)\)', '2x^3-18x=2x(x^2-9)'),
                    steg(r'Konjugatregeln: \(a^2-b^2=(a+b)(a-b)\)', '2x(x+3)(x-3)=0'),
                    steg(r'Nollproduktmetoden: \(ab=0\) om \(a=0\) eller \(b=0\)', r'x=0\quad x=-3\quad x=3')],
                   r'\(x=0\), \(x=-3\) och \(x=3\)')
    q['ledtrad'] = r'<p>Vilken faktor finns i båda termerna? Vilken lösning försvinner om du i stället delar med \(x\)?</p>'
    assert all(2 * x ** 3 - 18 * x == 0 for x in q['rättSvar'])
    k.byt(q)
    q = k.kopia('3.1103')
    q['t'] = r'<p>Beräkna \(\int_1^2 4x^3\,dx\).</p>'
    q['s'] = facit([steg(r'Primitiv funktion till \(x^n\): \(\dfrac{x^{n+1}}{n+1}\)', r'F(x)=4\cdot\frac{x^4}{4}=x^4'),
                    steg(HUVUD, '2^4-1^4=16-1=15')], '15')
    q['rättSvar'], q['ledtrad'] = 15, r'<p>Vilken funktion har derivatan \(4x^3\)?</p>'
    k.byt(q)
    q = k.kopia('3.286')
    q['t'] = r'<p>Beräkna</p><p>\[\int_1^3(2x+3)\,dx.\]</p>'
    q['s'] = facit([steg('Primitiv funktion term för term', 'F(x)=x^2+3x'),
                    steg(r'Integralkalkylens huvudsats: \(\int_a^b f(x)\,dx=F(b)-F(a)\)', 'F(3)-F(1)=18-4=14')], '14')
    q['rättSvar'] = 14
    q['ledtrad'] = r'<p>Vilken funktion har derivatan \(2x+3\)? Vad gör du sedan med gränserna 1 och 3?</p>'
    k.byt(q)
    for uid in ('1.431', '1.435'):
        punkt(k, uid)


def punkt(k, uid):
    q = k.kopia(uid)
    q['t'], n = re.subn(r'\.\\\]</p><p>(?=(?:för|där) )', r'\\]</p><p>', q['t'])
    assert n <= 1, uid  # 0 när skriptet redan är kört
    k.byt(q)


def ma4(k):
    r3, r2, r6 = r'\sqrt3', r'\sqrt2', r'\sqrt6'
    h = r'\frac{\sqrt2}{2}'
    t = r'\frac{\sqrt3}{2}'

    def rad(vl, mitt, hl):
        return rf'\begin{{aligned}}{vl}&={mitt}\\&={hl}\end{{aligned}}'
    q = k.kopia('1.38')
    delat(q, 'Bestäm exakt med additions- eller subtraktionsformler.', [
        (r'\sin255^\circ', [steg(r'\(255^\circ\) som summa av kända vinklar', r'255^\circ=225^\circ+30^\circ'),
                            steg(SUMMA_SIN, rad(r'\sin255^\circ', rf'-{h}\cdot{t}-{h}\cdot\frac12', rf'-\frac{{{r6}+{r2}}}{{4}}'))],
         rf'\(-\frac{{{r6}+{r2}}}{{4}}\)', rf'-\frac{{{r6}+{r2}}}{{4}}'),
        (r'\cos255^\circ', [steg(r'\(255^\circ\) som summa av kända vinklar', r'255^\circ=225^\circ+30^\circ'),
                            steg(SUMMA_COS, rad(r'\cos255^\circ', rf'-{h}\cdot{t}+{h}\cdot\frac12', rf'\frac{{{r2}-{r6}}}{{4}}'))],
         rf'\(\frac{{{r2}-{r6}}}{{4}}\)', rf'\frac{{{r2}-{r6}}}{{4}}'),
        (r'\sin345^\circ', [steg(r'\(345^\circ\) som summa av kända vinklar', r'345^\circ=300^\circ+45^\circ'),
                            steg(SUMMA_SIN, rad(r'\sin345^\circ', rf'-{t}\cdot{h}+\frac12\cdot{h}', rf'\frac{{{r2}-{r6}}}{{4}}'))],
         rf'\(\frac{{{r2}-{r6}}}{{4}}\)', rf'\frac{{{r2}-{r6}}}{{4}}'),
        (r'\cos345^\circ', [steg(r'\(345^\circ\) som summa av kända vinklar', r'345^\circ=300^\circ+45^\circ'),
                            steg(SUMMA_COS, rad(r'\cos345^\circ', rf'\frac12\cdot{h}+{t}\cdot{h}', rf'\frac{{{r6}+{r2}}}{{4}}'))],
         rf'\(\frac{{{r6}+{r2}}}{{4}}\)', rf'\frac{{{r6}+{r2}}}{{4}}'),
    ], 'Kan vinkeln skrivas som summa eller skillnad av två vinklar med kända exakta värden? I vilken kvadrant ligger den?')
    a, b = math.sqrt(6), math.sqrt(2)
    for v, f, x in ((255, math.sin, -(a + b) / 4), (255, math.cos, (b - a) / 4), (345, math.sin, (b - a) / 4), (345, math.cos, (a + b) / 4)):
        assert abs(f(math.radians(v)) - x) < 1e-12
    k.byt(q)

    q = k.kopia('1.145')
    delat(q, 'Bestäm exakt med hjälp av additions- eller subtraktionsformler.', [
        (r'\sin20^\circ\cos10^\circ+\cos20^\circ\sin10^\circ',
         [steg(SUMMA_SIN, rad(r'\sin20^\circ\cos10^\circ+\cos20^\circ\sin10^\circ', r'\sin(20^\circ+10^\circ)', r'\sin30^\circ=\frac12'))], r'\(\frac12\)', r'\frac{1}{2}'),
        (r'\cos50^\circ\cos20^\circ+\sin50^\circ\sin20^\circ',
         [steg(DIFF_COS, rad(r'\cos50^\circ\cos20^\circ+\sin50^\circ\sin20^\circ', r'\cos(50^\circ-20^\circ)', rf'\cos30^\circ={t}'))], rf'\({t}\)', t),
        (r'\sin100^\circ\cos55^\circ-\cos100^\circ\sin55^\circ',
         [steg(DIFF_SIN, rad(r'\sin100^\circ\cos55^\circ-\cos100^\circ\sin55^\circ', r'\sin(100^\circ-55^\circ)', rf'\sin45^\circ={h}'))], rf'\({h}\)', h),
    ], 'Vilken formel har ett led med samma mönster av sinus och cosinus? Vilken enda vinkel får du då?')
    k.byt(q)

    q = k.kopia('1.70')
    q['miniräknare'] = False
    delat(q, 'Bestäm exakt med formler för dubbla vinkeln.', [
        (r'2\sin15^\circ\cos15^\circ', [steg(r'Dubbla vinkeln för sinus: \(\sin2x=2\sin x\cos x\)', r'2\sin15^\circ\cos15^\circ=\sin30^\circ=\frac12')], r'\(\frac12\)', r'\frac{1}{2}'),
        (r'\cos^215^\circ-\sin^215^\circ', [steg(r'Dubbla vinkeln för cosinus: \(\cos2x=\cos^2x-\sin^2x\)', rf'\cos^215^\circ-\sin^215^\circ=\cos30^\circ={t}')], rf'\({t}\)', t),
        (r'1-2\sin^2 22{,}5^\circ', [steg(r'Formen med sinus: \(\cos2x=1-2\sin^2x\)', rf'1-2\sin^2 22{{,}}5^\circ=\cos45^\circ={h}')], rf'\({h}\)', h),
        (r'2\cos^275^\circ-1', [steg(r'Formen med cosinus: \(\cos2x=2\cos^2x-1\)', rf'2\cos^275^\circ-1=\cos150^\circ=-{t}')], rf'\(-{t}\)', '-' + t),
    ], 'Vilken formel för dubbla vinkeln har ett led med samma mönster? Vilken vinkel får du när vinkeln fördubblas?', 2)
    c = lambda v: math.cos(math.radians(v))  # noqa: E731
    s = lambda v: math.sin(math.radians(v))  # noqa: E731
    for x, y in ((2 * s(15) * c(15), .5), (c(15) ** 2 - s(15) ** 2, math.sqrt(3) / 2), (1 - 2 * s(22.5) ** 2, b / 2), (2 * c(75) ** 2 - 1, -math.sqrt(3) / 2),
                 (s(20) * c(10) + c(20) * s(10), .5), (c(50) * c(20) + s(50) * s(20), math.sqrt(3) / 2), (s(100) * c(55) - c(100) * s(55), b / 2)):
        assert abs(x - y) < 1e-12
    k.byt(q)

    q = k.kopia('1.243')
    q['t'] = r'<p>Lös ekvationen</p><p>\[\sin2x=\sqrt3\sin x\]</p><p>för \(0\le x&lt;360^\circ\).</p>'
    q['s'] = facit([steg(r'Dubbla vinkeln: \(\sin2x=2\sin x\cos x\)', r'2\sin x\cos x=\sqrt3\sin x'),
                    steg(r'Dela inte med \(\sin x\): bryt ut den i stället', r'\sin x\,(2\cos x-\sqrt3)=0'),
                    steg(r'Två fall: \(\sin x=0\) eller \(\cos x=\tfrac{\sqrt3}{2}\)', r'x=0^\circ,\ 180^\circ\qquad x=30^\circ,\ 330^\circ')],
                   r'\(x=0^\circ,\ 30^\circ,\ 180^\circ\) och \(330^\circ\)')
    q['rättSvar'] = ['0', '30', '180', '330']
    assert all(abs(s(2 * v) - math.sqrt(3) * s(v)) < 1e-12 for v in (0, 30, 180, 330))
    assert sum(abs(s(2 * v) - math.sqrt(3) * s(v)) < 1e-9 for v in range(360)) == 4
    k.byt(q)

    q = k.kopia('3.40')
    delat(q, 'Beräkna integralen exakt.', [
        (r'\int_{-1}^2(3x^2-2x+1)\,dx', [steg(HUVUD, r'\left[x^3-x^2+x\right]_{-1}^2=6-(-3)=9')], '9', 9),
        (r'\int_0^{\pi/3}\sin x\,dx', [steg(r'Primitiv funktion till \(\sin x\): \(-\cos x\)', r'\left[-\cos x\right]_0^{\pi/3}=-\frac12-(-1)=\frac12')], r'\(\frac12\)', .5),
        (r'\int_1^{e^2}\frac{3}{x}\,dx', [steg(r'Primitiv funktion till \(\frac1x\): \(\ln x\) för \(x\gt0\)', r'\left[3\ln x\right]_1^{e^2}=3\cdot2-0=6')], '6', 6),
        (r'\int_0^1 6e^{3x}\,dx', [steg(r'Primitiv funktion till \(e^{kx}\): \(\frac{e^{kx}}{k}\)', r'\left[2e^{3x}\right]_0^1=2e^3-2e^0=2e^3-2')], r'\(2e^3-2\)', '2e^3-2'),
    ], 'Vilken funktion har integranden som derivata? Får du tillbaka rätt konstant när du deriverar ditt förslag?')
    q['t'] = q['t'].replace('Beräkna integralen exakt.', 'Beräkna integralerna exakt.')
    k.byt(q)

    q = k.kopia('3.34')
    delat(q, 'Beräkna.', [
        (r'\int_0^2(3x^2+2)\,dx', [steg(HUVUD, r'\left[x^3+2x\right]_0^2=(8+4)-0=12')], '12', 12),
        (r'\int_0^{\pi/6}4\cos x\,dx', [steg(r'Primitiv funktion till \(\cos x\): \(\sin x\)', r'\left[4\sin x\right]_0^{\pi/6}=4\cdot\frac12-0=2')], '2', 2),
        (r'\int_e^{e^4}\frac{1}{x}\,dx', [steg(r'Primitiv funktion till \(\frac1x\): \(\ln x\) för \(x\gt0\)', r'\left[\ln x\right]_e^{e^4}=4-1=3')], '3', 3),
        (r'\int_0^{\ln5}e^x\,dx', [steg(r'Primitiv funktion till \(e^x\): \(e^x\)', r'\left[e^x\right]_0^{\ln5}=5-1=4')], '4', '4'),
    ], 'Vilken funktion har integranden som derivata? Vad gör du sedan med gränserna?')

    def integral(f, lo, hi, n=20000):
        d = (hi - lo) / n
        return sum(f(lo + (i + .5) * d) for i in range(n)) * d
    e = math.e
    for f, lo, hi, x in ((lambda x: 3 * x * x - 2 * x + 1, -1, 2, 9), (math.sin, 0, math.pi / 3, .5), (lambda x: 3 / x, 1, e ** 2, 6),
                         (lambda x: 6 * math.exp(3 * x), 0, 1, 2 * e ** 3 - 2), (lambda x: 3 * x * x + 2, 0, 2, 12),
                         (lambda x: 4 * math.cos(x), 0, math.pi / 6, 2), (lambda x: 1 / x, e, e ** 4, 3), (math.exp, 0, math.log(5), 4)):
        assert abs(integral(f, lo, hi) - x) < 1e-5, x
    k.byt(q)
    for uid in ('1.237', '1.238', '1.239', '1.241', '1.242', '1.244', '1.245', '1.246', '1.247', '1.248'):
        punkt(k, uid)


VL, FR = 'Bestäm våglängden i vakuum.', 'Bestäm frekvensen.'
FY2 = {
    '4.61': ['En kommunikationsradio sänder radiovågor med frekvensen 150 MHz.', VL],
    '4.62': ['Ett trådlöst nätverk använder radiovågor med frekvensen 2 400 MHz.', VL],
    '4.314': ['En väderradar sänder ut mikrovågor med frekvensen 3,0 GHz. ' + VL],
    '4.315': ['Orange ljus har våglängden 600 nm i vakuum. Bestäm ljusets frekvens.'],
    '4.334': [r'En radiostyrd båt styrs med radiovågor som har frekvensen \(4{,}00\cdot10^{7}\,\mathrm{Hz}\).', VL],
    '4.335': [r'En mikrovågsugn värmer maten med mikrovågor som har frekvensen \(2{,}45\cdot10^{9}\,\mathrm{Hz}\).', VL],
    '4.336': [r'En lysdiod sänder ut ljus med frekvensen \(5{,}00\cdot10^{14}\,\mathrm{Hz}\).', 'Bestäm ljusets våglängd i vakuum.'],
    '4.337': ['Solens yttre atmosfär sänder ut ultraviolett strålning med våglängden 10 nm.', 'Bestäm strålningens frekvens.'],
    '4.338': ['Ett röntgenrör med kopparanod sänder ut röntgenstrålning med våglängden 0,15 nm.', 'Bestäm strålningens frekvens.'],
    '4.72': ['En blå lysdiod sänder ut ljus med våglängden 450 nm.', 'Bestäm energin hos en foton i eV.'],
    '4.73': ['En streckkodsläsare lyser med rött ljus som har våglängden 650 nm.', 'Bestäm energin hos en foton i eV.'],
    '4.339': ['Tandläkaren härdar en lagning med blått ljus som har våglängden 470 nm.', 'Bestäm energin hos en foton i eV.'],
    '4.341': ['En övervakningskamera lyser upp mörkret med infraröd strålning som har våglängden 850 nm.', 'Bestäm energin hos en foton i eV.'],
    '4.344': ['En ljusstråle i luft träffar en glasyta med infallsvinkeln 30°. Luften har brytningsindex 1,0 och glaset har brytningsindex 1,7.', 'Bestäm brytningsvinkeln.'],
    '4.345': ['En lampa på botten av en simbassäng sänder en ljusstråle mot vattenytan. Infallsvinkeln är 35°. Vattnet har brytningsindex 1,33 och luften har brytningsindex 1,0.', 'Bestäm brytningsvinkeln.'],
    '4.346': ['Solljus träffar en spegelblank sjö med infallsvinkeln 50°. Luften har brytningsindex 1,0 och vattnet har brytningsindex 1,33.', 'Bestäm brytningsvinkeln.'],
    '3.115': ['En elev kopplar en kondensator med kapacitansen 22 μF till ett batteri på 9 V.', 'Hur stor laddning lagras i kondensatorn?'],
    '3.117': ['I ett nätaggregat sitter en kondensator med kapacitansen 470 μF. Den laddas till 12 V.', 'Hur stor laddning lagras i kondensatorn?'],
    '2.190': ['En elastisk tråd är spänd mellan två stativ som står 0,8 m från varandra. Vågor rör sig med hastigheten 24 m/s i tråden.', 'Bestäm frekvensen för den tredje harmoniska tonen.'],
    '2.191': ['Ett gummiband är spänt mellan två fästen 1,5 m från varandra. Vågor rör sig med hastigheten 45 m/s i bandet. Bandet svänger i sin femte harmoniska ton.', 'Med vilken frekvens svänger bandet?'],
}


def flytta(svg, text, x, y):
    ny, n = re.subn(rf'<text x="[\d.]+" y="[\d.]+"([^>]*)>{re.escape(text)}</text>', rf'<text x="{x:.2f}" y="{y:.2f}"\1>{text}</text>', svg)
    assert n == 1, text
    return ny


def upp_och_ner(svg):
    """Strålarna och vinkelbågen speglas i gränsytan (y = 135). Vattnet och texterna ligger kvar."""
    def y(v):
        return f'{270 - float(v):.3f}'
    svg = re.sub(r'(<line [^>]*?y1=")([\d.]+)("[^>]*?y2=")([\d.]+)"', lambda m: m[1] + y(m[2]) + m[3] + y(m[4]) + '"', svg)
    return re.sub(r'(points=")([^"]+)"', lambda m: m[1] + ' '.join(f'{float(a):.3f},{y(b)}' for a, b in (c.split(',') for c in m[2].split())) + '"', svg)


def brytning(k):
    """4.345 går från vatten upp i luft. Vinkeletiketterna låg på strålarna i 4.344–4.346."""
    q = k.kopia('4.345')
    s = upp_och_ner(q['t'])
    s = flytta(flytta(s, '35°', 219, 205), 'β = ?', 272, 72)
    s = flytta(flytta(s, 'n₁ = 1,33', 77, 242), 'n₂ = 1', 77, 45)
    q['t'] = flytta(s, 'normal', 205, 26)
    k.byt(q)
    q = k.kopia('4.344')
    q['t'] = flytta(q['t'], '30°', 222, 74)
    k.byt(q)
    q = k.kopia('4.346')
    q['t'] = flytta(flytta(q['t'], '50°', 211, 78), 'β = ?', 269, 225)
    k.byt(q)


def fy2(k):
    def tal(h):
        return sorted(re.findall(r'\d+(?:[,.]\d+)?', re.sub(r'(?<=\d) (?=\d{3}\b)', '', re.sub(r'<svg.*?</svg>', '', h, flags=re.S).replace('{,}', ','))))
    for uid, stycken in FY2.items():
        q = k.kopia(uid)
        i = q['t'].find('<span class="fig">')
        figur = q['t'][i:] if i >= 0 else ''
        ny = ''.join(f'<p>{s}</p>' for s in stycken) + figur
        # Talen ska vara oförändrade. Tonens nummer står nu som ord.
        gamla = tal(re.sub(r'\d:e', '', q['t']))
        assert tal(ny) == gamla, (uid, tal(ny), gamla)
        assert not q.get('spelDelar'), uid
        q['t'] = ny
        k.byt(q)
    brytning(k)


if __name__ == '__main__':
    for kod, f in (('ma1', ma1), ('mato1', ma3), ('mato2', ma4), ('fy2', fy2)):
        k = Kortbyte(kod)
        f(k)
        print(kod, end=': ')
        k.spara('--skriv' in sys.argv)
