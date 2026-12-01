"""Felrapporter Kunskapsgymmet 2026-12-01 14:51 (Fy2 3.321 b, 3.8; Ma1 4.186 a; Ma2 4.284, 1.1028; Ma4 2.66, 2.244).
Logg: agent/FELRAPPORTER_2026-12-01_1451.md

  python tools/felrapporter-kg-2026-12-01-1451.py [--skriv]
"""
import json
import math
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent


def li(rubrik, *rader):
    inner = ''.join(r if r.startswith('<') else f'<div class="facit-matte">\\[{r}\\]</div>' for r in rader)
    return f'<li><p class="facit-rubrik">{rubrik}</p>{inner}</li>'


def facit(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


# ---------------------------------------------------------------- Fy2 3.321
INTRO_3321 = ('<p>En proton rör sig vinkelrätt mot ett magnetfält med flödestätheten 0,30 T i en cirkelbana med radien '
              '5,5 cm.</p>')
S3321 = {
    'a': facit([li('Givet och sökt', '<p>\\(B=0{,}30\\) T, \\(r=5{,}5\\) cm \\(=0{,}055\\) m. Protonens laddning '
                   '\\(e\\) och massa \\(m_p\\) slås upp i formelsamlingen. Sökt: farten \\(v\\).</p>'),
                li('Den magnetiska kraften är centripetalkraften: \\(qvB=\\dfrac{mv^2}{r}\\)',
                   'v=\\frac{qBr}{m}'),
                li('Sätt in värdena', 'v=\\frac{1{,}602\\cdot10^{-19}\\cdot0{,}30\\cdot0{,}055}{1{,}673\\cdot10^{-27}}'
                   '\\approx1{,}58\\cdot10^{6}\\ \\mathrm{m/s}')],
               '\\(1{,}58\\cdot10^{6}\\) m/s'),
    'b': facit([li('Rörelseenergi: \\(E_k=\\dfrac{mv^2}{2}\\)',
                   'E_k=\\frac{1{,}673\\cdot10^{-27}\\cdot(1{,}58\\cdot10^{6})^2}{2}\\approx2{,}09\\cdot10^{-15}\\ \\mathrm J')],
               '\\(2{,}09\\cdot10^{-15}\\) J'),
    'c': facit([li('Omvandla med \\(1\\ \\mathrm{MeV}=1{,}602\\cdot10^{-13}\\) J',
                   '\\frac{2{,}09\\cdot10^{-15}}{1{,}602\\cdot10^{-13}}\\approx0{,}0130\\ \\mathrm{MeV}')],
               '\\(0{,}0130\\) MeV'),
}


def fy2_3321(q):
    givet = {'a': '', 'b': 'Protonens fart är \\(1{,}58\\cdot10^6\\) m/s.',
             'c': 'Rörelseenergin är \\(2{,}09\\cdot10^{-15}\\) J.'}
    fraga = {'a': 'Vilken fart har protonen?', 'b': 'Hur stor rörelseenergi har protonen?',
             'c': 'Ange rörelseenergin i MeV.'}
    for d in q['spelDelar']:
        e = d['etikett']
        assert d['fraga'] == fraga[e], (e, d['fraga'])
        d['fraga'] = (givet[e] + ' ' + fraga[e]).strip()
        d['t'] = INTRO_3321 + f'<p>{d["fraga"]}</p>'
        d['s'] = S3321[e]
    q['spelDelar'][2]['ledtrad'] = '<p>Hur många joule är 1 MeV? Slå upp det i formelsamlingen.</p>'
    q['spelDelar'][1]['ledtrad'] = '<p>Använd den givna farten i formeln för rörelseenergi.</p>'
    q['s'] = ('<div class="facit-v2 facit-stegvis">' + ''.join(f'<p><strong>{e})</strong></p>' + S3321[e]
                                                               for e in 'abc') + '</div>')


# ---------------------------------------------------------------- Fy2 3.8
def fy2_38(q):
    q['rättSvar'] = 0.018 * 9.82 / (0.60 * 0.25)
    q['svarVardesiffror'] = 2
    q['svarTabell'] = {'0': [0.018 * g / (0.60 * 0.25) for g in (9.81, 9.8)]}
    q['s'] = facit([
        li('Givet och sökt', '<p>\\(l=0{,}25\\) m, \\(m=18\\) g \\(=0{,}018\\) kg, \\(B=0{,}60\\) T. Sökt: strömmen '
                             '\\(I\\) när staven precis svävar.</p>'),
        li('Kraft på strömförande ledare: \\(F=BIl\\), som ska vara lika stor som tyngdkraften \\(mg\\)',
           'BIl=mg\\ \\Rightarrow\\ I=\\frac{mg}{Bl}'),
        li('Sätt in värdena', 'I=\\frac{0{,}018\\cdot9{,}82}{0{,}60\\cdot0{,}25}\\approx1{,}18\\ \\mathrm A',
           '<p>Strömmens riktning väljs så att högerhandsregeln ger en kraft uppåt.</p>')],
        '\\(1{,}2\\) A (\\(1{,}18\\) A)')
    q['ledtrad'] = '<p>Den magnetiska kraften på staven ska vara lika stor som tyngdkraften.</p>'


# ---------------------------------------------------------------- Ma1 4.186 a
def ma1_4186(q):
    d = q['spelDelar'][0]
    gl = '<p>Visa att hypotenusan kan vara 13.</p>'
    assert d['t'].endswith(gl)
    d['t'] = d['t'][:-len(gl)] + '<p>Den kortaste kateten är 5. Hur lång är hypotenusan?</p>'
    d['s'] = facit([li('Tangens är motstående katet genom närliggande katet: \\(\\tan v=\\frac{5}{12}\\)',
                       '<p>Den kortaste kateten är 5, så den andra kateten är 12.</p>'),
                    li('Pythagoras sats: \\(c^2=a^2+b^2\\)', 'c=\\sqrt{5^2+12^2}=\\sqrt{169}=13')], '\\(13\\)')


# ---------------------------------------------------------------- Ma2 4.284
def ma2_4284(q):
    gl = ('<p>Ett nionde värde läggs till. Vilka två av talen 46,79, 50 och 53,21 ger samma standardavvikelse som '
          'ursprungsmaterialet, avrundat till två decimaler?</p>')
    assert gl in q['t']
    q['t'] = q['t'].replace(gl, '<p>Man lägger till ett nionde värde. Pröva talen 46,79; 50 och 53,21 ett i taget som '
                                'det nionde värdet. Vilka två av dem ger samma standardavvikelse som ursprungsmaterialet, '
                                'avrundat till två decimaler?</p>')


# ---------------------------------------------------------------- Ma2 1.1028
def ma2_1028(q):
    gl = ('Första kvadreringsregeln: \\((a+b)^2=a^2+2ab+b^2\\) och andra kvadreringsregeln')
    assert gl in q['s']
    q['s'] = q['s'].replace(gl, 'Kvadreringsreglerna: \\((a+b)^2=a^2+2ab+b^2\\) och \\((a-b)^2=a^2-2ab+b^2\\)')
    q['s'] = q['s'].replace('Subtrahera hela parentesen', 'Subtrahera hela den andra parentesen: '
                                                          '\\(4x-(-4x)=8x\\) och \\(4-4=0\\)')


# ---------------------------------------------------------------- Ma4 2.66
def ma4_266(q):
    q['rättSvar'] = math.sqrt(2)
    q['s'] = q['s'].replace('\\(\\boxed{1{,}41\\text{ km}}\\)', '\\(\\boxed{\\sqrt2\\approx1{,}41\\text{ km}}\\)')
    assert '\\sqrt2\\approx1{,}41' in q['s']


# ---------------------------------------------------------------- Ma4 2.244
def ma4_2244(q):
    q.update(svarstyp='flera_delar', rättSvar=[math.sqrt(6), 2 * math.sqrt(6)], tolerans=[None, None],
             svarFormat=['numeriskt', 'numeriskt'], självrättning=[True, True], svarsstruktur='ordnad',
             svarEtiketter=['Bredd (m)', 'Höjd (m)'], svarEnhet=['m', 'm'],
             kgInstruktion='Bredden är över- och underkantens längd. Ange bredden och höjden i varsitt fält.')
    q['ledtrad'] = ('<p>Låt bredden vara \\(x\\) och använd arean för att skriva höjden med \\(x\\). Tänk på att '
                    'över- och underkanten kostar dubbelt så mycket per meter.</p>')
    q['s'] = facit([
        li('Låt bredden vara \\(x\\) m. Arean 12 m² ger höjden', 'y=\\frac{12}{x}'),
        li('Sätt priset för sidokant till 1 per meter. Över- och underkant kostar 2 per meter',
           'K(x)=2\\cdot 2x+1\\cdot 2\\cdot\\frac{12}{x}=4x+\\frac{24}{x}'),
        li('Derivera och sätt \\(K\'(x)=0\\)', "K'(x)=4-\\frac{24}{x^2}=0\\ \\Rightarrow\\ x^2=6\\ \\Rightarrow\\ x=\\sqrt6"),
        li('Andraderivatan är positiv, så det är ett minimum', "K''(x)=\\frac{48}{x^3}>0\\ \\text{ för }x>0"),
        li('Höjden', 'y=\\frac{12}{\\sqrt6}=2\\sqrt6\\approx4{,}90')],
        'Bredden \\(\\sqrt6\\approx2{,}45\\) m och höjden \\(2\\sqrt6\\approx4{,}90\\) m.')


AND = {'uppgifter2.js': {'3.321': fy2_3321, '3.8': fy2_38}, 'uppgifterma1.js': {'4.186': ma1_4186},
       'uppgifterma2.js': {'4.284': ma2_4284, '1.1028': ma2_1028},
       'uppgiftermato2.js': {'2.66': ma4_266, '2.244': ma4_2244}}


def main():
    for fil, fn in AND.items():
        p = ROT / fil
        src = p.read_text(encoding='utf-8')
        dec, pos, delar, sist, gjorda = json.JSONDecoder(), src.index('[') + 1, [], 0, []
        while True:
            while src[pos] in ' \n\r\t,':
                pos += 1
            if src[pos] == ']':
                break
            obj, slut = dec.raw_decode(src, pos)
            if obj['id'] in fn:
                gam = src[pos:slut]
                kandidater = [lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')),
                              lambda o: json.dumps(o, ensure_ascii=False),
                              lambda o: json.dumps(o, ensure_ascii=False, indent=2)]
                rs = src.rfind('\n', 0, pos) + 1
                ind = src[rs:pos] if src[rs:pos].strip() == '' else ''
                kandidater.append(lambda o: json.dumps(o, ensure_ascii=False, indent=2).replace('\n', '\n' + ind))
                f = next((k for k in kandidater if k(obj) == gam), kandidater[-1 if '\n' in gam else 0])
                ny = json.loads(json.dumps(obj))
                fn[obj['id']](ny)
                assert ny != obj
                delar += [src[sist:pos], f(ny)]
                sist = slut
                gjorda.append(obj['id'])
            pos = slut
        ny_src = ''.join(delar) + src[sist:]
        json.loads(ny_src[ny_src.index('['):ny_src.rindex(']') + 1])
        assert set(gjorda) == set(fn), (fil, gjorda)
        print(fil, gjorda)
        if '--skriv' in sys.argv:
            p.write_text(ny_src, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
