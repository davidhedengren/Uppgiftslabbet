r"""Dubbletter som doldes av olika TeX-skrivsätt får egna tal (kvalitetslyftet fas 5, omgång 22, 2026-12-22). Idempotent.

  python -X utf8 tools/dolda-dubbletter-2026-12-22.py [--skriv]
"""
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# (kurs, id, del, svar, [(gammalt, nytt) i fråga, facit och ledtråd], [byten som bara gäller kortets ledtråd])
KORT = [
    ('fy1', '9.13', 'b', 6.25, [('ett 6 cm tjockt', 'ett 4,8 cm tjockt'), (r'n=\frac{6}{1{,}2}=5', r'n=\frac{4{,}8}{1{,}2}=4'), (r'\right)^5=0{,}03125', r'\right)^4=0{,}0625'),
                                ('3,125', '6,25'), ('1,2 cm i 6 cm', '1,2 cm i 4,8 cm')], []),
    ('ma1', '0.42', None, '9/10', [(r'\frac23\div\frac45=\frac23\cdot\frac54=\frac{10}{12}=\frac56', r'\frac34\div\frac56=\frac34\cdot\frac65=\frac{18}{20}=\frac{9}{10}'),
                                   (r'\frac23\div\frac45', r'\frac34\div\frac56'), (r'</strong> \(\frac56\)', r'</strong> \(\frac{9}{10}\)')], []),
    ('ma1', '0.705', None, '7/8', [(r'\frac{2}{3}+\frac{1}{6}', r'\frac{1}{2}+\frac{3}{8}'), ('Förläng två tredjedelar med 2 till sjättedelar', 'Förläng en halv med 4 till åttondelar'),
                                   (r'\frac23=\frac46', r'\frac12=\frac48'), ('nämnaren 6', 'nämnaren 8'), (r'\frac46+\frac16=\frac56', r'\frac48+\frac38=\frac78'), (r'\(\frac56\)', r'\(\frac78\)')], []),
    ('ma1', '1.940', None, 13, [('x+7=12', 'x+8=21'), ('Subtrahera 7', 'Subtrahera 8'), ('x=12-7=5', 'x=21-8=13'), (r'\(x=5\)', r'\(x=13\)'), ('läggas till 7 för att få 12', 'läggas till 8 för att få 21')], []),
    ('ma1', '3.443', None, 62, [('0,35', '0,62'), (r'0{,}35=\frac{35}{100}=35', r'0{,}62=\frac{62}{100}=62'), ('</strong> 35', '</strong> 62')], []),
    ('ma1', '1.1300', None, 5, [('5x=2x+12', '7x=3x+20'), (r'\(2x\)', r'\(3x\)'), ('5x-2x=12', '7x-3x=20'), (r'\[3x=12\]', r'\[4x=20\]'), ('Dela med 3', 'Dela med 4'), ('x=4', 'x=5')], []),
    ('ma1', '1.1324', None, 5, [('2(x+3)=14', '5(x+2)=35'), ('Dela båda leden med 2', 'Dela båda leden med 5'), ('Subtrahera 3', 'Subtrahera 2'), ('x+3', 'x+2'), ('x=4', 'x=5'), ('om dubbla värdet är 14', 'om fem gånger värdet är 35')], []),
    ('ma1', '0.1332', None, '17/20', [(r'\frac{2}{5}+\frac{1}{3}', r'\frac{3}{5}+\frac{1}{4}'), ('gemensamma nämnaren 15', 'gemensamma nämnaren 20'),
                                      (r'\frac{2}{5}=\frac{2\cdot 3}{5\cdot 3}=\frac{6}{15}', r'\frac{3}{5}=\frac{3\cdot 4}{5\cdot 4}=\frac{12}{20}'),
                                      (r'\frac{1}{3}=\frac{1\cdot 5}{3\cdot 5}=\frac{5}{15}', r'\frac{1}{4}=\frac{1\cdot 5}{4\cdot 5}=\frac{5}{20}'), ('nämnaren 15', 'nämnaren 20'),
                                      (r'\frac{6+5}{15}=\frac{11}{15}', r'\frac{12+5}{20}=\frac{17}{20}'), (r'\(\frac{11}{15}\)', r'\(\frac{17}{20}\)'), ('både 5 och 3', 'både 5 och 4')], []),
    ('ma1', '0.1330', 'a', '5/7', [(r'\frac{1}{5}+\frac{2}{5}', r'\frac{2}{7}+\frac{3}{7}'), ('behåll nämnaren 5', 'behåll nämnaren 7'), (r'\frac{1+2}{5}=\frac{3}{5}', r'\frac{2+3}{7}=\frac{5}{7}'), (r'\(\frac{3}{5}\)', r'\(\frac{5}{7}\)'),
                                   ('Femtedelarna är lika stora. Hur många femtedelar blir en och två femtedelar?', 'Sjundedelarna är lika stora. Hur många sjundedelar blir två och tre sjundedelar?')], []),
    ('ma1', '0.1336', 'a', '13/5', [(r'2-\frac{3}{4}', r'3-\frac{2}{5}'), (r'Skriv \(2\) som ett bråk med nämnaren 4', r'Skriv \(3\) som ett bråk med nämnaren 5'), (r'2=\frac{8}{4}', r'3=\frac{15}{5}'),
                                    ('behåll nämnaren 4', 'behåll nämnaren 5'), (r'\frac{8-3}{4}=\frac{5}{4}', r'\frac{15-2}{5}=\frac{13}{5}'), (r'\(\frac{5}{4}\)', r'\(\frac{13}{5}\)'), ('Hur många fjärdedelar är 2?', 'Hur många femtedelar är 3?')], []),
    ('ma1', '0.1340', 'a', '1/2', [(r'\frac{4}{7}\cdot \frac{7}{8}', r'\frac{5}{9}\cdot \frac{9}{10}'), ('täljarna (4 och 7) och nämnarna (7 och 8)', 'täljarna (5 och 9) och nämnarna (9 och 10)'),
                                   (r'\frac{4\cdot 7}{7\cdot 8}=\frac{28}{56}', r'\frac{5\cdot 9}{9\cdot 10}=\frac{45}{90}'), ('Förkorta med 28', 'Förkorta med 45'), (r'\frac{28}{56}=', r'\frac{45}{90}='),
                                   ('Sjuan i täljaren och sjuan i nämnaren tar ut varandra. Vad blir kvar av 4 och 8?', 'Nian i täljaren och nian i nämnaren tar ut varandra. Vad blir kvar av 5 och 10?')], []),
    ('ma1', '0.1337', 'b', '1/6', [(r'\frac{3}{4}\cdot \frac{2}{9}', r'\frac{5}{8}\cdot \frac{4}{15}'), ('täljarna (3 och 2) och nämnarna (4 och 9)', 'täljarna (5 och 4) och nämnarna (8 och 15)'),
                                   (r'\frac{3\cdot 2}{4\cdot 9}=\frac{6}{36}', r'\frac{5\cdot 4}{8\cdot 15}=\frac{20}{120}'), ('Förkorta med 6', 'Förkorta med 20'), (r'\frac{6}{36}=', r'\frac{20}{120}='),
                                   ('Täljarna blir 3 · 2 och nämnarna 4 · 9. Vilket tal delar både 6 och 36?', 'Täljarna blir 5 · 4 och nämnarna 8 · 15. Vilket tal delar både 20 och 120?')], []),
    ('ma1', '0.1338', 'a', 4, [(r'Att dela med \(\frac{1}{4}\) är samma sak som att multiplicera med \(4\)', r'Att dela med \(\frac{1}{6}\) är samma sak som att multiplicera med \(6\)'),
                               (r'\frac{1}{2}\div \frac{1}{4}=\frac{1}{2}\cdot 4', r'\frac{2}{3}\div \frac{1}{6}=\frac{2}{3}\cdot 6'), (r'\frac{1}{2}\div \frac{1}{4}', r'\frac{2}{3}\div \frac{1}{6}'),
                               ('täljarna (1 och 4) och nämnarna (2 och 1)', 'täljarna (2 och 6) och nämnarna (3 och 1)'), (r'\frac{1\cdot 4}{2\cdot 1}=\frac{4}{2}', r'\frac{2\cdot 6}{3\cdot 1}=\frac{12}{3}'), ('Förkorta med 2', 'Förkorta med 3'),
                               (r'\frac{4}{2}=2', r'\frac{12}{3}=4'), (r'</strong> \(2\)', r'</strong> \(4\)'), (r'division med \(\frac{1}{4}\)', r'division med \(\frac{1}{6}\)')], []),
    ('ma1', '0.1370', 'a', 15, [(r'\(6\) av \(24\)', r'\(3\) av \(20\)'), ('Dela delen 6 med det hela 24', 'Dela delen 3 med det hela 20'), (r'\frac{6}{24}=0{,}25', r'\frac{3}{20}=0{,}15'), (r'0{,}25=\ 25', r'0{,}15=\ 15'), (r'</strong> \(25\)', r'</strong> \(15\)'),
                                ('Hur många gånger ryms 6 i 24? Vilken andel är det?', 'Hur många hundradelar är 3 av 20?')], []),
    ('ma1', '1.1808', 'a', '5(2x+3)', [('6x+9=3(2x+3)', '10x+15=5(2x+3)'), (r'\(6x+9\)', r'\(10x+15\)'), ('till 6 och 9 är 3', 'till 10 och 15 är 5'), (r'6x=3\cdot 2x', r'10x=5\cdot 2x'), (r'9=3\cdot 3', r'15=5\cdot 3'), ('Bryt ut 3', 'Bryt ut 5'), (r'\(3(2x+3)\)', r'\(5(2x+3)\)'),
                                       ('delar både 6 och 9', 'delar både 10 och 15')], []),
    ('mato1', '1.169', 'b', -15, [(r'Bestäm \(f(1)\)', r'Bestäm \(f(3)\)'), ('Byt x mot 1<', 'Byt x mot 3<'), (r'f(1)=-1^3+4\cdot1', r'f(3)=-3^3+4\cdot3'), ('=-1+4=3', '=-27+12=-15'), ('</strong> 3<', r'</strong> \(-15\)<')], []),
    ('mato1', '1.169', 'c', 15, [(r'Bestäm \(f(2)\)', r'Bestäm \(f(-3)\)'), ('Byt x mot 2<', r'Byt x mot \(-3\) med parentes<'), (r'f(2)=-2^3+4\cdot2', r'f(-3)=-(-3)^3+4\cdot(-3)'),
                                 (r'\(-2^3\) betyder \(-(2\cdot2\cdot2)\)', r'\((-3)^3=-27\), och minus framför gör det till \(+27\)'), ('=-8+8=0', '=27-12=15'), ('</strong> 0<', '</strong> 15<'), ('Hör minustecknet till potensen eller till basen?', r'Vad är \((-3)^3\)? Vad gör minustecknet framför?')],
     [(r'Vad är \((-2)^3\)?', r'Vad är \((-2)^3\) och \((-3)^3\)?')]),
    ('mato1', '2.303', 'c', '(5x^(3/2))/(2)', [(r'f(x)=x^{\frac{3}{2}}', r'f(x)=x^{\frac{5}{2}}'), (r'Exponenten \(\tfrac32\) blir faktor, ny exponent \(\tfrac12\)', r'Exponenten \(\tfrac52\) blir faktor, ny exponent \(\tfrac32\)'),
                                               (r'\tfrac32x^{1/2}=\frac{3\sqrt x}{2}', r'\tfrac52x^{3/2}=\frac{5x\sqrt x}{2}'), (r'Exponenten \(\tfrac32\) flyttas fram och minskas till \(\tfrac12\)', r'Exponenten \(\tfrac52\) flyttas fram och minskas till \(\tfrac32\)'),
                                               (r'\dfrac{3\sqrt{x}}{2}', r'\dfrac{5x\sqrt{x}}{2}'), (r'exponenten \(\frac32\)', r'exponenten \(\frac52\)')], []),
    ('mato1', '1.1098', 'b', 'x+6', [(r'\dfrac{x^2-4}{x+3}\div\dfrac{x-2}{x+3}', r'\dfrac{x^2-36}{x+4}\div\dfrac{x-6}{x+4}'), (r'\dfrac{x^2-4}{x+3}\cdot\dfrac{x+3}{x-2}', r'\dfrac{x^2-36}{x+4}\cdot\dfrac{x+4}{x-6}'),
                                     (r'\dfrac{(x+2)(x-2)(x+3)}{(x+3)(x-2)}\\&=x+2', r'\dfrac{(x+6)(x-6)(x+4)}{(x+4)(x-6)}\\&=x+6'), (r'</strong> \(x+2\)', r'</strong> \(x+6\)'), (r'\(x^2-4\)', r'\(x^2-36\)')], []),
    ('mato2', '1.126', 'c', -1, [(r'\tan135^\circ', r'\tan315^\circ'), (r'\(135^\circ=180^\circ-45^\circ\) ligger i andra kvadranten', r'\(315^\circ=360^\circ-45^\circ\) ligger i fjärde kvadranten'),
                                 ('Sinus är positiv och cosinus negativ', 'Sinus är negativ och cosinus positiv')], []),
    ('mato2', '1.569', None, '5cos(x)^2', [(r'Förenkla \(1-\sin^2x\)', r'Förenkla \(5-5\sin^2x\)'), (r'Läs av \(1-\sin^2x\)', r'Bryt ut 5 och byt \(1-\sin^2x\) mot \(\cos^2x\)'),
                                           (r'\[1-\sin^2x=\cos^2x\]', r'\[5-5\sin^2x=5(1-\sin^2x)=5\cos^2x\]'), (r'</strong> \(\cos^2x\)', r'</strong> \(5\cos^2x\)'),
                                           ('Vilket samband finns', 'Vad kan du bryta ut? Vilket samband finns')], []),
    ('mato2', '1.78', 'a', None, [(r'\sin2x=0', r'\tan2x=0'), (r'\sin w=0\) när \(w=180^\circ n\), med \(w=2x', r'\tan w=0\) när \(w=180^\circ n\), med \(w=2x')], []),
    ('mato2', '2.521', None, '7cos(7x)', [(r'f(x)=\sin4x', r'f(x)=\sin7x'), (r"f'(x)=4\cos4x", r"f'(x)=7\cos7x")], []),
    ('mato2', '3.23', 'a', 16, [('(3x^2+1)', '(3x^2+4)'), (r'\left[x^3+x\right]_0^2=(8+2)-0=10', r'\left[x^3+4x\right]_0^2=(8+8)-0=16'), ('</strong> 10.', '</strong> 16.')], []),
    ('mato2', '3.06', 'c', 3, [(r'\int_1^e\frac{1}{x}\,dx', r'\int_1^e\frac{3}{x}\,dx'), (r'välja \(F(x)=\ln x\)', r'välja \(F(x)=3\ln x\)'), (r'\int_1^e\frac1x\,dx=\ln e-\ln1=1-0=1', r'\int_1^e\frac3x\,dx=3\ln e-3\ln1=3-0=3'), ('</strong> 1.', '</strong> 3.')], []),
    ('mato2', '3.485', None, 3, [(r'\int_1^{e}\frac1x', r'\int_1^{e^3}\frac1x'), (r'\Big[\ln x\Big]_1^e=\ln e-\ln1=1-0=1', r'\Big[\ln x\Big]_1^{e^3}=\ln e^3-\ln1=3-0=3'), ('</strong> 1', '</strong> 3'), (r'för \(e\)', r'för \(e^3\)')], []),
    ('mato2', '3.481', None, 27, [(r'\int_0^2 3x^2', r'\int_0^3 3x^2'), (r'\Big[x^3\Big]_0^2=8-0=8', r'\Big[x^3\Big]_0^3=27-0=27'), ('</strong> 8', '</strong> 27')], []),
    ('mato2', '3.47', 'c', 'e^2-1', [(r'\int_0^1 e^x', r'\int_0^2 e^x'), (r'\int_0^1e^x\,dx=\left[e^x\right]_0^1=e^1-e^0=e-1', r'\int_0^2e^x\,dx=\left[e^x\right]_0^2=e^2-e^0=e^2-1'), (r'\(e-1\)', r'\(e^2-1\)')], []),
    ('mato2', '3.484', None, 1, [(r'\int_0^{\pi}\sin', r'\int_0^{\pi/2}\sin'), (r'\Big[-\cos x\Big]_0^\pi=-\cos\pi+\cos0=1+1=2', r'\Big[-\cos x\Big]_0^{\pi/2}=-\cos\frac{\pi}{2}+\cos0=0+1=1'), ('</strong> 2', '</strong> 1'), (r'för \(\pi\)', r'för \(\frac{\pi}{2}\)')], []),
    ('mato2', '3.104', 'c', 1, [(r'\int_0^{\pi}\sin x\,dx=\left[-\cos x\right]_0^{\pi}=1-(-1)=2', r'\int_{\pi/2}^{\pi}\sin x\,dx=\left[-\cos x\right]_{\pi/2}^{\pi}=1-0=1'), (r'\int_0^{\pi}\sin', r'\int_{\pi/2}^{\pi}\sin'), ('</strong> 2.', '</strong> 1.')], []),
    ('mato2', '4.491', None, '3+4i', [('(1+i)^2=1+2i+i^2=1+2i-1=2i', '(2+i)^2=4+4i+i^2=4+4i-1=3+4i'), ('(1+i)^2', '(2+i)^2'), (r'\(2i\)', r'\(3+4i\)')], []),
]
FALT = ('t', 'fraga', 's', 'ledtrad')


def sp(s):
    return s.replace('\u00a0', ' ').replace('\u202f', ' ')


def byt(s, a, b):
    """Byt a mot b; hårda blanksteg i s räknas som vanliga blanksteg vid sökningen."""
    ut, i, plan = [], 0, sp(s)
    while (j := plan.find(a, i)) >= 0:
        ut += [s[i:j], b]
        i = j + len(a)
    return ''.join(ut) + s[i:]


def main():
    ut, varn = {}, []
    for kurs, uid, etikett, svar, par, extra in KORT:
        k = ut.setdefault(kurs, Kortbyte(kurs))
        q = k.kopia(uid)
        d = next(x for x in q['spelDelar'] if x['etikett'] == etikett) if etikett else q
        fraga = 'fraga' if etikett and 'fraga' in d and par[0][0] in sp(d['fraga']) else 't'
        if not any(a in sp(str(d.get(f))) for a, _ in par for f in ('t', 'fraga')):
            continue
        if etikett:  # kortets eget facit har samma steg som delfrågans: byt hela blocket
            gs = d['s']
            i, j = gs.find('<li>'), gs.rfind('</p>')
            inre = gs[i:j]
        for a, b in par:
            n = 0
            for f in FALT:
                if isinstance(d.get(f), str) and a in sp(d[f]):
                    d[f] = byt(d[f], a, b)
                    n += 1
            if not n and not (etikett and any(a in sp(str(q.get(f))) for f in FALT)):
                varn.append((uid, etikett, 'saknas', a))
        if etikett:
            ny = d['s'][i:len(d['s']) - (len(gs) - j)]
            if q['s'].count(inre) == 1:
                q['s'] = q['s'].replace(inre, ny)
            else:
                varn.append((uid, etikett, 'annat facit i kortet', q['s'].count(inre)))
            for a, b in par:
                for f in ('t', 'ledtrad'):
                    if isinstance(q.get(f), str):
                        q[f] = byt(q[f], a, b)
        for a, b in extra:
            q['ledtrad'] = byt(q['ledtrad'], a, b)
        if svar is not None:
            if etikett:
                q['rättSvar'][[x['etikett'] for x in q['spelDelar']].index(etikett)] = svar
                if 'rättSvar' in d:
                    d['rättSvar'] = svar
            else:
                q['rättSvar'] = svar
        k.byt(q)
    return ut, varn


if __name__ == '__main__':
    kurser, varningar = main()
    for v in varningar:
        print(v)
    if varningar and '--skriv' in sys.argv:
        sys.exit('avbryter')
    for k in kurser.values():
        k.spara('--skriv' in sys.argv)
