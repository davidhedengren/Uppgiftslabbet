# Omgång 79: semikolon mellan två satser i löptext blir två meningar. I en facitrubrik flyttas den andra satsen till steget.
# "ungefär" framför ett tal i facit blir "cirka", som i resten av bankerna.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro'}
HOPPA = {('ma1', '6.459'), ('ma1', '7.530')}  # semikolon i kalkylbladets OM-formel
SKYDD = re.compile(r'(<svg[\s\S]*?</svg>|<[^>]+>|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|&\w+;)')
EGNA = {
    ('ma1', '0.62'): [('; korrekt värde är', '. Rätt värde är')],
    ('ma1', '0.66'): [('; kvoten är', ' och kvoten är')],
    ('ma1', '0.504'): [('; talvärdet', ' och talvärdet')],
    ('fy1', '8.573'): [('; voltmetern mellan', ' och voltmetern mellan'), ('vid P. Voltmetern i serie', 'vid P och voltmetern i serie')],
    ('fy1', '8.676'): [('; den andra lyser som förut', ' och den andra lyser som förut')],
    ('mato1', '1.484'): [('Nej; ', 'Nej, '), ('Ja; ', 'Ja, ')],
    ('mato1', '3.264'): [('efter 3 min; största mängden 29 liter', 'Efter 3 min. Den största mängden är 29 liter.')],
    ('mato1', '1.574'): [('; tredje nollstället', ' och det tredje nollstället')],
    ('fy1', '4.232'): [('; friktionstalet minst 0,48', '. Friktionstalet är minst 0,48')],
    ('fy1', '3.234'): [('Medelfart cirka 0,667 m/s; medelhastighet 0 m/s.', 'Medelfarten är cirka 0,667 m/s och medelhastigheten är 0 m/s.')],
    ('fy1', '4.73'): [('; lös ut', ', så lös ut')],
    ('fy2', '6.12'): [('; cirka 34,2', ' och cirka 34,2')],
    ('ma1', '5.643'): [('; multiplicera', ', så multiplicera')],
    ('ma1', '5.657'): [('; multiplicera', ', så multiplicera')],
    ('ma1', '5.659'): [('; multiplicera', ', så multiplicera')],
    ('fy1', '8.564'): [('; i serie', ', i serie'), ('. Parallellt med motståndet', ', parallellt med motståndet')],
    ('matf1', '4.123'): [('Växer mellan 0 och 400; minskar över 400', 'Växer mellan 0 och 400 och minskar över 400')],
    ('ma1', '6.79'): [(r'\); \(E\) är', r'\). \(E\) är'), (r'\); \(L\) är', r'\). \(L\) är'), (r'\(x=11{,}77\); \(L\) är störst före och \(E\) efter.', r'\(x=11{,}77\). \(L\) är störst före och \(E\) efter.')],
    ('fy2', '6.327'): [(r'<strong>Svar:</strong> Ungefär \(\gamma=2{,}3\)', r'<strong>Svar:</strong> \(\gamma\approx2{,}3\)')],
    # Semikolon före en formel eller ett tal
    ('fy1', '2.238'): [('som kraften; 18,2 N', 'som kraften. 18,2 N')],
    ('fy1', '2.65'): [(r'm²/s²; \(', r'm²/s² och \(')],
    ('fy1', '2.104'): [('3,4 kg; 1,0 kg', '3,4 kg och 1,0 kg')],
    ('fy1', '9.167'): [('per sekund; Gy', 'per sekund och Gy')],
    ('fy1', '8.521'): [('laddning; B ger', 'laddning och B ger')],
    ('ma1', '0.172'): [(r'; \(A=B\) när \(c=1\); ', r', \(A=B\) när \(c=1\) och '), (r'; \(A\lt B\) när \(c=1\); ', r', \(A\lt B\) när \(c=1\) och '),
                       (r'; \(A\gt B\) när \(c=1\); ', r', \(A\gt B\) när \(c=1\) och ')],
    ('ma1', '0.328'): [('; ', ' och ')],
    ('ma1', '0.643'): [('; ', ' och ')],
    ('ma1', '0.402'): [('hundradelar; 1,008', 'hundradelar och 1,008'), ('hundradel; 1,008', 'hundradel och 1,008')],
    ('ma1', '0.744'): [('decimalfaktorn; 0,52', 'decimalerna. Talet 0,52')],
    ('ma1', '1.148'): [('rätt; −2', 'rätt. −2'), ('fel; −2', 'fel. −2')],
    ('ma1', '3.410'): [(r'; \(\dfrac{36}{4}=9{,}0\%\) per år', r'. Det ger \(\dfrac{36}{4}=9{,}0\%\) per år'), (r'; \(\dfrac{36}{5}=7{,}2\%\) per år', r'. Det ger \(\dfrac{36}{5}=7{,}2\%\) per år'),
                       (r'multiplikativt; \(q^5', r'multiplikativt. \(q^5')],
    ('ma1', '3.454'): [(r'ökning; \(', r'ökning. \(')],
    ('ma1', '5.198'): [('linje; B har', 'linje. B har')],
    ('ma1', '7.204'): [('Inget är fel; 450', 'Inget är fel. 450')],
    ('ma1', '1.1148'): [(r'; \((-3)', r', där \((-3)')],
    ('ma1', '1.1392'): [(r'; \(-3', r', där \(-3')],
    ('ma1', '1.1395'): [(r'; \(-2', r', där \(-2')],
    ('ma1', '1.1562'): [(r'; \(-4', r', där \(-4')],
    ('ma1', '1.1718'): [(r'31x\); \(3y', r'31x\), men \(3y')],
    ('ma1', '1.1745'): [(r'; \(-3', r', där \(-3')],
    ('ma1', '1.1748'): [(r'; \(-x', r', där \(-x')],
    ('ma1', '1.1756'): [(r'; \(-2', r', där \(-2'), (r'Subtrahera 12; \(-x=3\) ger \(x=-3\)', r'Subtrahera 12 och byt tecken: \(-x=3\) ger \(x=-3\)')],
    ('ma1', '1.1802'): [(r'Lägg ihop; \(', r'Lägg ihop, där \(')],
    ('ma1', '1.1850'): [(r'; \(-3', r', där \(-3')],
    ('ma1', '1.1851'): [(r'varandra; \(', r'varandra och \(')],
    ('ma1', '1.1880'): [(r'; \(-2', r', där \(-2')],
    ('matf1', '4.521'): [('i längden; 15 kg', 'i längden och 15 kg')],
    ('mato1', '1.580'): [(r'(x+2)\); \(', r'(x+2)\) och \(')],
    ('mato1', '1.587'): [(r'; \(p(0)', r', där \(p(0)')],
    ('mato1', '4.515'): [(r'större area; \(', r'större area. \(')],
    ('mato1', '1.918'): [(r'definierat; \(', r'definierat. \(')],
    ('mato1', '3.1226'): [(r'tillåten; \(', r'tillåten. \(')],
    ('mato2', '1.189'): [(r'kvadranten; \(', r'kvadranten: \(')],
    ('mato2', '1.200'): [(r'0^\circ\); \(', r'0^\circ\) och \(')],
    ('mato2', '1.515'): [(r'0^\circ\); \(', r'0^\circ\) och \(')],
    ('fy1', '6.154'): [('; dess vattenyta', ', och dess vattenyta')],
}


def stor(s):
    return s[:1].upper() + s[1:]


def satser(s):
    s = re.sub(r'; (inte definiera[dt])', r', \1', s)
    return re.sub(r'; ([a-zåäö])', lambda m: '. ' + m[1].upper(), s)


def utanfor(s, f):
    bitar = SKYDD.split(s)
    ut = []
    for i, b in enumerate(bitar):
        ut.append(b if i % 2 else f(b))
    return ''.join(ut)


def rubrik(m):
    # Leta efter semikolonet utanför formler.
    pos = 0
    for i, b in enumerate(SKYDD.split(m[1])):
        if not i % 2:
            x = re.search(r'; (?=[a-zåäö])', b)
            if x:
                a, rest = m[1][:pos + x.start()], m[1][pos + x.end():]
                rest = re.sub(r'^(sinus|cosinus|tangens) (positiv|negativ) i', r'\1 är \2 i', rest)
                rest = stor(utanfor(rest, satser))
                rest = rest if rest[-1] in '.!?' else rest + '.'
                efter = m[2]
                if efter == '<p>':
                    return f'<p class="facit-rubrik">{a}</p><p>{rest} '
                return f'<p class="facit-rubrik">{a}</p><p>{rest}</p>{efter}'
        pos += len(b)
    return m[0]


def falt(s, namn, nyckel):
    for a, b in EGNA.get(nyckel, []):
        s = s.replace(a, b)
    s = re.sub(r'<p class="facit-rubrik">((?:(?!</p>)[\s\S])*)</p>(<p>|)', rubrik, s)
    s = utanfor(s, satser)
    if namn == 's' and nyckel != ('fy2', '2.634'):
        s = re.sub(r'\bungefär (?=\d|\\\()', 'cirka ', s)
        s = re.sub(r'\bUngefär (?=\d|\\\()', 'Cirka ', s)
    return s


def rek(o, nyckel):
    if isinstance(o, list):
        return [rek(x, nyckel) for x in o]
    if isinstance(o, dict):
        ny = {k: falt(v, k, nyckel) if k in FALT and isinstance(v, str) else rek(v, nyckel) if isinstance(v, (list, dict)) else v for k, v in o.items()}
        ratt = [(a.get('txt'), b.get('txt')) for a, b in zip(o.get('alternativ') or [], ny.get('alternativ') or []) if a.get('ratt')]
        if len(ratt) == 1 and o.get('rättSvar') == ratt[0][0]:
            ny['rättSvar'] = ratt[0][1]
        return ny
    return o


if __name__ == '__main__':
    for kurs in ['fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2']:
        k = Kortbyte(kurs)
        for q in list(k.bank):
            if (kurs, q['id']) in HOPPA:
                continue
            ny = rek(q, (kurs, q['id']))
            if ny != q:
                k.byt(ny)
                if '--visa' in sys.argv:
                    from difflib import SequenceMatcher
                    A, B = q['s'], ny['s']
                    for t, i1, i2, j1, j2 in SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if len(A) < 9000 else []:
                        if t != 'equal':
                            print(kurs, q['id'], '|', re.sub(r'\s+', ' ', B[max(0, j1 - 70):j2 + 60]))
        print(kurs, end=' ')
        k.spara('--skriv' in sys.argv)
