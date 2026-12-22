r"""Kvalitetslyft fas 5, Ma2c: kordasatsen_biskarningssatsen, första delen 3.09–3.204 (22 uppgifter, 2026-12-22).

Förut:
- Pq-lösningarna hade aligned-block och rubrikerna ”Utveckla och samla termer” och ”Beräkna båda rötterna”.
- Andra facit var lösa stycken med ⇒, eller svar som kom direkt efter ”Därför är”.
- Tio uppgifter utan figur beskrev kordorna bara i ord: 3.30, 3.37, 3.44, 3.111, 3.119, 3.133, 3.168, 3.169, 3.178
  och 3.179.
- Flera ledtrådar gav hela ekvationen, till exempel ”Kordasatsen ger 4·6=8x”.

Nu:
- Varje facit har rubriken ”Kordasatsen: \(AP\cdot PB=CP\cdot PD\)” eller motsvarande med delarnas namn, och en
  räkning per rad.
- Pq-formeln står i egna steg (”Pq-formeln”, ”Sätt in p och q”), som `ma2-pq-metod` kräver.
- De tio uppgifterna har fått en schematisk figur med två kordor (`fig_kordor`).
- Ledtrådarna pekar mot metoden utan att ge ekvationen, och har bokstäverna i matematikläge.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-korda-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_kordor, ORA  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kordasatsen_biskarningssatsen'
KS = r'Kordasatsen: \(AP\cdot PB=CP\cdot PD\)'
KS_ORD = r'Kordasatsen: produkterna av delarna är lika, \(a\cdot b=c\cdot d\)'
PQ = r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
LT_KS = 'Två kordor skär varandra. Vilka två delar hör till samma korda, och vad gäller för deras produkter?'


def med_fig(g, fig):
    """Lägger figuren före sista stycket i uppgiftstexten."""
    t = g['t']
    i = t.rfind('<p>')
    return t[:i] + fig + t[i:]


def pq_steg(ekv, utv, pp, qq, halv, rader, x1, x2, villkor, x):
    """Kordasatsens ekvation, normalform, pq-formeln, insättning och val av positiv rot."""
    return [li(KS_ORD, mt(ekv)),
            li(r'Multiplicera ut och samla termerna i normalform', *[mt(r) for r in utv]),
            li(PQ, p(rf'Ekvationen har formen \(x^2+px+q=0\). Här är \(p={pp}\) och \(q={qq}\).')),
            li(rf'Sätt in p och q: \(-\frac p2={halv}\)', *[mt(r) for r in rader], mt(x1), mt(x2)),
            li(rf'Delarna måste vara positiva: {villkor}', p(rf'Den negativa roten ger en negativ längd. Kvar blir \({x}\).'))]


def u_3_09(g):
    return enkel(pq_steg(r'x(x+2)=3\cdot8', [r'x^2+2x=24', r'x^2+2x-24=0'], 2, -24, '-1',
                         [r'x=-1\pm\sqrt{1+24}', r'x=-1\pm5'], 'x_1=4', 'x_2=-6', r'\(x\gt0\)', 'x=4'),
                 r'\(x=4\).',
                 ledtrad='Multiplicera delarna på varje korda och sätt produkterna lika. Vilken av lösningarna kan vara '
                         'en längd?')


def u_3_10(g):
    return enkel([li(KS, mt(r'5\cdot6=3\cdot x'), mt(r'30=3x')), li(r'Dela med \(3\)', mt(r'x=10'))],
                 r'\(x=10\).', ledtrad=LT_KS)


def u_3_20(g):
    return enkel([li(KS, p(r'I figuren är \(AP=4\), \(PB=10\), \(CP=x\) och \(PD=8\).'), mt(r'4\cdot10=x\cdot8'),
                     mt(r'40=8x')),
                  li(r'Dela med \(8\)', mt(r'x=5'))],
                 r'\(x=5\).')


def u_3_30(g):
    fig = fig_kordor('', '', 'a', 'b', mitt='AB', label='Kordorna AB och CD skär varandra i P, som är mittpunkt på AB. '
                                                         'CP är a och PD är b.')
    a = [li(r'\(P\) är mittpunkt på \(AB\): \(AP=PB=x\)'),
         li(KS, mt(r'x\cdot x=a\cdot b'), mt(r'x^2=ab')),
         li(r'\(x\) är en längd, så \(x\gt0\)', mt(r'x=\sqrt{ab}')),
         li(r'Hela kordan: \(AB=AP+PB\)', mt(r'AB=2x=2\sqrt{ab}'))]
    b = [li(r'Sätt in \(a=4{,}5\) och \(b=8{,}0\) i \(AB=2\sqrt{ab}\)', mt(r'AB=2\sqrt{4{,}5\cdot8{,}0}'),
            mt(r'AB=2\sqrt{36}'), mt(r'AB=12\text{ cm}'))]
    return dict(delf(g, (a, r'\(AB=2\sqrt{ab}\).'), (b, '12 cm.')), t=med_fig(g, fig))


def u_3_37(g):
    fig = fig_kordor('x', 'x + 1', '4', '9', farg={'PA': ORA}, namn=False,
                     label='Två kordor som skär varandra. Den ena delas i x och x + 1, den andra i 4 och 9.')
    return enkel([li(KS_ORD, mt(r'x(x+1)=4\cdot9')),
                  li(r'Multiplicera ut och samla termerna i normalform', mt(r'x^2+x=36'), mt(r'x^2+x-36=0')),
                  li(PQ, p(r'Ekvationen har formen \(x^2+px+q=0\). Här är \(p=1\) och \(q=-36\).')),
                  li(r'Sätt in p och q: \(-\frac p2=-\frac12\)', mt(r'x=-\frac12\pm\sqrt{\frac14+36}'),
                     mt(r'x=-\frac12\pm\sqrt{\frac{145}{4}}'), mt(r'x=\frac{-1\pm\sqrt{145}}{2}')),
                  li(r'Delarna måste vara positiva: \(x\gt0\)',
                     p(r'Bara plustecknet ger en positiv längd.'), mt(r'x=\frac{-1+\sqrt{145}}{2}\approx5{,}52'))],
                 r'\(x=\frac{-1+\sqrt{145}}2\approx5{,}52\).',
                 ledtrad=r'Produkten av delarna på den ena kordan är lika med produkten på den andra. Ekvationen blir av '
                         r'andra graden.',
                 t=med_fig(g, fig))


def u_3_44(g):
    fig = fig_kordor('4', '9', '6', 'x', farg={'PD': ORA}, namn=False,
                     label='Två kordor som skär varandra. Den ena delas i 4 och 9, den andra i 6 och x.')
    return enkel([li(KS_ORD, mt(r'4\cdot9=6x'), mt(r'36=6x')), li(r'Dela med \(6\)', mt(r'x=6'))],
                 '6 cm', t=med_fig(g, fig))


def u_3_49(g):
    return enkel(pq_steg(r'x(x+5)=3\cdot12', [r'x^2+5x=36', r'x^2+5x-36=0'], 5, -36, r'-2{,}5',
                         [r'x=-2{,}5\pm\sqrt{6{,}25+36}', r'x=-2{,}5\pm\sqrt{42{,}25}', r'x=-2{,}5\pm6{,}5'],
                         'x_1=4', 'x_2=-9', r'\(x\gt0\)', 'x=4'),
                 r'\(x=4\).')


def u_3_59(g):
    return enkel(pq_steg(r'x(x+3)=4\cdot10', [r'x^2+3x=40', r'x^2+3x-40=0'], 3, -40, r'-1{,}5',
                         [r'x=-1{,}5\pm\sqrt{2{,}25+40}', r'x=-1{,}5\pm\sqrt{42{,}25}', r'x=-1{,}5\pm6{,}5'],
                         'x_1=5', 'x_2=-8', r'\(x\gt0\)', 'x=5'),
                 r'\(x=5\).')


def u_3_70(g):
    return enkel([li(KS_ORD, p(r'Delarna \(6\) och \(x+1\) ligger på samma korda, \(4\) och \(9\) på den andra.'),
                     mt(r'6(x+1)=4\cdot9'), mt(r'6(x+1)=36')),
                  li(r'Dela med \(6\)', mt(r'x+1=6'), mt(r'x=5'))],
                 r'\(x=5\).')


def u_3_79(g):
    return enkel([li(r'Sömmarna är kordor: \(5\cdot6=3\cdot x\)',
                     p('Mattans kant är en cirkel, så kordasatsen gäller: produkterna av delarna är lika.'),
                     mt(r'30=3x')),
                  li(r'Dela med \(3\)', mt(r'x=10'))],
                 '10 dm')


def u_3_89(g):
    return enkel([li(KS, mt(r'4\cdot6=x\cdot8'), mt(r'24=8x')), li(r'Dela med \(8\)', mt(r'x=3'))],
                 r'\(x=3\).', ledtrad=LT_KS)


def u_3_111(g):
    fig = fig_kordor('a', 'b', '', '', mitt='CD', label='Kordorna AB och CD skär varandra i P, som är mittpunkt på CD. '
                                                         'PA är a och PB är b.')
    return enkel([li(r'\(P\) är mittpunkt på \(CD\): \(PC=PD=x\)'),
                  li(r'Kordasatsen: \(PA\cdot PB=PC\cdot PD\)', mt(r'ab=x\cdot x'), mt(r'x^2=ab')),
                  li(r'\(x\) är en längd, så \(x\gt0\)', mt(r'x=\sqrt{ab}'))],
                 r'\(PC=PD=x=\sqrt{ab}\).',
                 ledtrad=r'Kalla \(PC=PD=x\) och använd kordasatsen.', t=med_fig(g, fig))


def u_3_119(g):
    fig = fig_kordor('x + 1', 'x + 5', '6', '8', namn=False,
                     label='Två kordor som skär varandra. Den ena delas i x + 1 och x + 5, den andra i 6 och 8.')
    return enkel([li(KS_ORD, mt(r'(x+1)(x+5)=6\cdot8')),
                  li(r'Multiplicera ut och samla termerna i normalform', mt(r'x^2+6x+5=48'), mt(r'x^2+6x-43=0')),
                  li(PQ, p(r'Ekvationen har formen \(x^2+px+q=0\). Här är \(p=6\) och \(q=-43\).')),
                  li(r'Sätt in p och q: \(-\frac p2=-3\)', mt(r'x=-3\pm\sqrt{9+43}'), mt(r'x=-3\pm\sqrt{52}'),
                     mt(r'x=-3\pm2\sqrt{13}')),
                  li(r'Delarna måste vara positiva: \(x=-3+2\sqrt{13}\)', mt(r'x\approx4{,}21'),
                     p(r'Med minustecknet blir \(x+1\) negativ.')),
                  li(r'Delarna: \(x+1\) och \(x+5\)', mt(r'x+1=-2+2\sqrt{13}\approx5{,}21'),
                     mt(r'x+5=2+2\sqrt{13}\approx9{,}21'))],
                 r'\(x=-3+2\sqrt{13}\), delarna \(-2+2\sqrt{13}\) och \(2+2\sqrt{13}\) cm.',
                 ledtrad='Multiplicera delarna på varje korda och sätt produkterna lika. Kontrollera sedan vilken lösning '
                         'som ger positiva längder.',
                 t=med_fig(g, fig))


def u_3_122(g):
    return enkel(pq_steg(r'x(x+2)=4\cdot6', [r'x^2+2x=24', r'x^2+2x-24=0'], 2, -24, '-1',
                         [r'x=-1\pm\sqrt{1+24}', r'x=-1\pm5'], 'x_1=4', 'x_2=-6', r'\(x\gt0\)', 'x=4'),
                 r'\(x=4\).',
                 ledtrad='Kordasatsen ger en andragradsekvation. Kan en längd vara negativ?')


def u_3_133(g):
    fig = fig_kordor('3', '12', 'x', 'x + 5', farg={'PC': ORA, 'PD': ORA}, namn=False,
                     label='Två kordor som skär varandra. Den ena delas i 3 och 12, den andra i x och x + 5.')
    return enkel(pq_steg(r'x(x+5)=3\cdot12', [r'x^2+5x=36', r'x^2+5x-36=0'], 5, -36, r'-2{,}5',
                         [r'x=-2{,}5\pm\sqrt{6{,}25+36}', r'x=-2{,}5\pm\sqrt{42{,}25}', r'x=-2{,}5\pm6{,}5'],
                         'x_1=4', 'x_2=-9', r'\(x\gt0\)', 'x=4'),
                 r'\(x=4\).', t=med_fig(g, fig))


def u_3_166(g):
    return enkel([li(KS_ORD, p(r'Delarna \(2\) och \(x\) ligger på samma korda, \(3\) och \(6\) på den andra.'),
                     mt(r'2\cdot x=3\cdot6'), mt(r'2x=18')),
                  li(r'Dela med \(2\)', mt(r'x=9'))],
                 r'\(x=9\).')


def u_3_168(g):
    fig = fig_kordor('x − 1', 'x + 2', '4', '7', namn=False,
                     label='Två kordor som skär varandra. Den ena delas i x − 1 och x + 2, den andra i 4 och 7.')
    return enkel(pq_steg(r'(x-1)(x+2)=4\cdot7', [r'x^2+x-2=28', r'x^2+x-30=0'], 1, -30, r'-0{,}5',
                         [r'x=-0{,}5\pm\sqrt{0{,}25+30}', r'x=-0{,}5\pm\sqrt{30{,}25}', r'x=-0{,}5\pm5{,}5'],
                         'x_1=5', 'x_2=-6', r'\(x\gt1\), så att \(x-1\gt0\)', 'x=5'),
                 r'\(x=5\).', t=med_fig(g, fig))


def u_3_169(g):
    fig = fig_kordor('2', '8', 'x', 'x', mitt='CD', namn=False,
                     label='Två kordor som skär varandra. Den ena delas i 2 och 8, den andra i två lika delar x.')
    return enkel([li(KS_ORD, mt(r'2\cdot8=x\cdot x'), mt(r'x^2=16')),
                  li(r'\(x\) är en längd, så \(x\gt0\)', mt(r'x=4'))],
                 r'\(x=4\) cm.', t=med_fig(g, fig))


def u_3_170(g):
    return enkel([li(KS, mt(r'3\cdot8=4x'), mt(r'24=4x')), li(r'Dela med \(4\)', mt(r'x=6'))],
                 r'\(x=6\).')


def u_3_178(g):
    fig = fig_kordor('6', '9', '3', '?', farg={'PD': ORA}, namn=False,
                     label='Två kordor som skär varandra. Den ena delas i 6 och 9. Den andra har en del som är 3 och '
                           'en okänd del.')
    return enkel([li(r'Kordasatsen med den okända delen \(x\): \(6\cdot9=3x\)', mt(r'54=3x'), mt(r'x=18')),
                  li(r'Hela kordan: \(3+x\)', mt(r'3+18=21'))],
                 '21 cm', t=med_fig(g, fig))


def u_3_179(g):
    fig = fig_kordor('x', 'x + 5', '6', '14', farg={'PA': ORA, 'PB': ORA}, namn=False,
                     label='Två kordor som skär varandra. Den ena delas i x och x + 5, den andra i 6 och 14.')
    return enkel(pq_steg(r'x(x+5)=6\cdot14', [r'x^2+5x=84', r'x^2+5x-84=0'], 5, -84, r'-2{,}5',
                         [r'x=-2{,}5\pm\sqrt{6{,}25+84}', r'x=-2{,}5\pm\sqrt{90{,}25}', r'x=-2{,}5\pm9{,}5'],
                         'x_1=7', 'x_2=-12', r'\(x\gt0\)', 'x=7'),
                 r'\(x=7\).', t=med_fig(g, fig))


def u_3_204(g):
    return enkel(pq_steg(r'x(x+5)=6\cdot14', [r'x^2+5x=84', r'x^2+5x-84=0'], 5, -84, r'-2{,}5',
                         [r'x=-2{,}5\pm\sqrt{6{,}25+84}', r'x=-2{,}5\pm\sqrt{90{,}25}', r'x=-2{,}5\pm9{,}5'],
                         'x_1=7', 'x_2=-12', r'\(x\gt0\)', 'x=7'),
                 r'\(x=7\).',
                 ledtrad='Kordasatsen ger en andragradsekvation. Vilken av lösningarna kan vara en längd?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
