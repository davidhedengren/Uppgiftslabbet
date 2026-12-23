r"""Omgång 130: svarsraden säger vad talet är.

Frågan "Bestäm \(k\)" besvarades med bara "16" på en del kort och med "\(k=16\)" på andra. Nu står bokstaven eller
funktionsvärdet från frågan med överallt: "\(k=16\)", "\(F(1)=3\)". Ett avrundat värde får ungefärstecken, precis som
i räkningen ovanför. Rena räkneuppgifter ("Beräkna \(42\div7\cdot3\)") och integraler behåller det korta svaret.
Areor och volymer i rena matematikuppgifter får "Arean är ... areaenheter."

I nio facit slutade mellanvärdet på 5 medan svaret var avrundat nedåt (4,635 blev 4,63), så att avrundningen såg fel ut.
Där visas nu mellanvärdet med en siffra till eller med svarets avrundning (TAL).

Kör:  python -X utf8 tools/svar-namnger-storheten-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
FRAGA = re.compile(r"(?:Bestäm|Beräkna|Vad är|Hur stort är|Hur stor är)(?: värdet av| talet| konstanten| vinkeln| exponenten| basen| koefficienten| längden| sidan| höjden| radien)? \\\(([^=]{1,24}?)\\\)[.?]$")
# "Bestäm \(f''(2)\) för \(f(x)=...\)." och "Uppskatta \(f'(2)\) med en symmetrisk differenskvot."
FRAGA_MED = re.compile(r"(?:Bestäm|Beräkna|Uppskatta|Ange) (?:värdet av )?\\\(([^=]{1,24}?)\\\) (?:för|då|när|om|med|ur|genom|utan|exakt|algebraiskt|grafiskt|numeriskt)(?:(?! och ange| och bestäm| samt )[^.?]|(?<=\d)\.(?=\d))*[.?]$")
NAMN = re.compile(r"^(?:[a-zA-Z](?:_\{?\w\}?)?|[A-Z]{2}|(?!P\()[a-zA-Z](?:_\{?\w\}?)?(?:'{1,3}|\^\{(?:\\prime)+\}|\^\{-1\})?\([^()]*\)|\|[a-z](?:_\d)?\||\\(?:sin|cos|tan) [a-zA-Z]|\\(?:sin|cos|tan)\((?=[^()]*(?<![a-z])[vxu](?![a-z]))[^()]*\))$")
SVAR = re.compile(r'(<p class="facit-svar"><strong>Svar:</strong> )(.*?)(</p>)', re.S)
TALUTTRYCK = re.compile(r'^(?:\\\((?P<m>[^a-zA-Z\\=]*(?:\\(?:d?frac|tfrac|sqrt|pi|circ|cdot|ln|lg|sin|cos|tan|left|right|,)[^a-zA-Z\\=]*)*)\\\)|(?P<t>[−-]?[\d \u00a0]+(?:,\d+)?))(?P<enhet> ?(?:cm|m|km|dm|mm|°)[²³]?)?(?P<punkt>\.?)$')
AREA = {'mato1': ['2.233', '3.65', '3.155', '3.255', '3.263', '3.319', '3.320', '3.321', '3.323', '3.428', '3.430', '3.471', '3.537', '3.590', '3.592',
                  '3.1130', '3.1135', '4.474']}
CIRKA = ['3.590', '3.592']
VOLYM = {'mato2': ['3.194', '3.203', '3.220', '3.512', '3.514', '3.516', '3.517']}
TAL = {
    'mato2': {'2.273': [(r't_1\approx4{,}635', r't_1\approx4{,}63'), (r'P(4{,}635)', r'P(4{,}63)')],
              '4.743': [(r'A=1-\frac\pi4\approx0{,}215', r'A=1-\frac\pi4\approx0{,}21')],
              '3.200': [(r'\approx6297\)', r'\approx6\,297\) personer'), (r'\approx6297', r'\approx6\,297'), ('5000', r'5\,000'), ('2000', r'2\,000')]},
    'mato1': {'3.403': [(r't\approx1{,}085', r't\approx1{,}09'), (r't\approx4{,}915', r't\approx4{,}91'), ('D(1{,}085)', 'D(1{,}09)'), ('D(4{,}915)', 'D(4{,}91)')],
              '2.252': [(r'<p>Minus gånger minus ger plus: \(-18\cdot(-4)=72\).</p>', '')]},
    'fy2': {'2.508': [(r'\approx0{,}1625', r'\approx0{,}162'), (r'E_k=0{,}1625', r'E_k=0{,}162')],
            '2.30': [(r'\approx0{,}815\ ', r'\approx0{,}8147\ '), (r'\cdot0{,}815}', r'\cdot0{,}8147}'), (r'\approx89{,}4\ ', r'\approx89{,}3\ '), ('{89{,}4}', '{89{,}3}')],
            '3.50': [(r'\approx7{,}15\cdot', r'\approx7{,}145\cdot'), (r'{7{,}15\cdot', r'{7{,}145\cdot')],
            '4.29': [(r'1{,}205\cdot', r'1{,}2047\cdot')],
            '5.447': [(r'\approx11{,}25\ ', r'\approx11{,}249\ '), (r'\frac{11{,}25}', r'\frac{11{,}249}')]},
    'fy1': {'4.399': [(r'\approx0{,}287', r'\approx0{,}2867'), (r'\approx0{,}325', r'\approx0{,}3249')]},
    'matf1': {'1.821': [(r'</strong> \(\{2,3,5\}\).', r'</strong> \(B=\{2,3,5\}\).')]},
    'ma1': {'2.713': [(r'<p>\(3x+1=31\).</p>', r'<div class="facit-matte">\[3x+1=31\]</div>'), (r'Lös \(3x+1=31\)', 'Subtrahera 1 och dela med 3'),
                      (r'<p>\(3x=30\) ger \(x=10\).</p>', r'<div class="facit-matte">\[3x=30\\x=10\]</div>')],
            '2.722': [(r'<p>\(2x+5=13\).</p>', r'<div class="facit-matte">\[2x+5=13\]</div>'), (r'Lös \(2x+5=13\)', 'Subtrahera 5 och dela med 2'),
                      (r'<p>\(2x=8\) ger \(x=4\).</p>', r'<div class="facit-matte">\[2x=8\\x=4\]</div>')],
            '2.710': [(r'y=5\cdot 2+10=20', r'y=10+5\cdot2=20'), (r'y=5\cdot 3+10=25', r'y=10+5\cdot3=25')],
            '2.723': [(r'Därför är \(y=\frac{x}{2}\).', r'Att dela med 2 är samma sak som att multiplicera med 0,5.')]},
}


def fragetext(q, o):
    t = o.get('t') or (q.get('spelIntro') or '') + (o.get('fraga') or '')
    t = re.sub(r'<(svg|span class="fig")[\s\S]*?</svg>(?:</span>)?', '', t)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).strip()


def fraga(t):
    return FRAGA.search(t) or FRAGA_MED.search(t)


def nytt_svar(namn, svar, facit, ratt):
    m = TALUTTRYCK.match(svar.strip())
    if not m:
        return svar
    tal = m['m'] if m['m'] is not None else re.sub(r'[ \u00a0]', r'\\,', m['t']).replace(',', '{,}').replace('\\{,}', '\\,').replace('−', '-')
    arbete = re.sub(r'\s|\\,', '', facit[:facit.rfind('facit-svar')])
    rent = re.sub(r'\s|\\,', '', tal)
    tecken = r'\approx' if re.search(r'\\approx' + re.escape(rent) + r'(?![\d{])', arbete) else '='
    if tecken == '=' and isinstance(ratt, (int, float)) and re.fullmatch(r'-?\d+(?:\{,\}\d+)?', rent) and abs(float(rent.replace('{,}', '.')) - ratt) > 1e-9:
        tecken = r'\approx'
    prim = lambda x: re.sub(r'\s|\\,', '', x).replace(r'^{\prime\prime}', "''").replace(r'^{\prime}', "'")
    if prim(namn) + r'\approx' in prim(facit):
        tecken = r'\approx'
    enhet = m['enhet'] or ''
    if enhet.strip() == '°':
        tal, enhet = tal + r'^\circ', ''
    tal = re.sub(r'\\,$', '', tal)
    return f'\\({namn}{tecken}{tal}\\)' + (' ' + enhet.strip() if enhet else '') + m['punkt']


def main():
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q0 = k.Q[uid]
            if q0.get('historisk') or not isinstance(q0.get('s'), str):
                continue
            q = k.kopia(uid)
            for a, b in TAL.get(kurs, {}).get(uid, []):
                q['s'] = q['s'].replace(a, b) if b not in q['s'] or a not in b else q['s']
                for d in q.get('spelDelar') or []:
                    d['s'] = d['s'].replace(a, b) if b not in d['s'] or a not in b else d['s']
            if kurs == 'mato2' and uid == '3.200':
                q['svarEnhet'] = 'personer'
                q['t'] = q['t'].replace('5000', '5\u00a0000')
            for namn, enhet, lista in (('Arean', 'areaenheter', AREA), ('Volymen', 'volymenheter', VOLYM)):
                if uid in lista.get(kurs, []) and f'{namn} är' not in q['s'][q['s'].rfind('facit-svar'):]:
                    q['s'] = SVAR.sub(lambda m: f'{m[1]}{namn} är {"cirka " if uid in CIRKA else ""}{re.sub(" volymenheter", "", m[2]).rstrip(".")} {enhet}.{m[3]}', q['s'])
            if kurs.startswith('ma'):
                delar = q.get('spelDelar') or []
                if delar:
                    byten = {}
                    for d in delar:
                        m = fraga(fragetext(q, d))
                        svar = SVAR.findall(d.get('s') or '')
                        if m and NAMN.match(m[1]) and len(svar) == 1:
                            gammal = svar[0][1]
                            n = nytt_svar(m[1], gammal, d['s'], d.get('rättSvar'))
                            if n != gammal:
                                d['s'] = SVAR.sub(lambda x: x[1] + n + x[3], d['s'])
                                byten[ord(d['etikett'][0]) - ord('a')] = (gammal, n)
                    nr = iter(range(99))

                    def kort(x):
                        gammal, n = byten.get(next(nr), (None, None))
                        return x[1] + n + x[3] if n and x[2] == gammal else x[0]
                    q['s'] = SVAR.sub(kort, q['s'])
                elif not delar:
                    m = fraga(fragetext(q, q))
                    svar = SVAR.findall(q['s'])
                    if m and NAMN.match(m[1]) and len(svar) == 1:
                        n = nytt_svar(m[1], svar[0][1], q['s'], q.get('rättSvar'))
                        q['s'] = SVAR.sub(lambda x: x[1] + n + x[3], q['s'])
            if q != q0:
                k.byt(q)
        print(kurs, *k.spara(SKRIV), sep='\n')


if __name__ == '__main__':
    main()
