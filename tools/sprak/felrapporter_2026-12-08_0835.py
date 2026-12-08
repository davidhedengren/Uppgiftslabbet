"""Felrapporter från Kunskapsgymmet 2026-12-08 08:35. Logg: agent/FELRAPPORTER_2026-12-08_0835.md

- fy1 8.72 c (”Fel svar i facit”, elev: ”Jag räknade ju rätt med formeln och allt.”): facit och rättning stämmer, men
  delkortet sa ”Avståndet ändras inte” direkt efter del b där avståndet fördubblades. Den som räknar med formeln och
  6,0 cm får 5,4·10⁻⁴ N. Del b och c säger nu uttryckligen vilket avstånd som gäller, och den givna kraften står med
  två värdesiffror som i a-svaret. Svaren är oförändrade.

De övriga fyra rapporterna i loggen (mato1 3.732, matf1 2.195, ma2 1.1140, matf1 1.717 b) åtgärdades 2026-12-07
(agent/FELRAPPORTER_2026-12-07_1729.md).
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(TOOLS / 'sprak'))
import a_uppgifter_hjalp as H  # noqa: E402
from bank_ersatt_exakt import ersatt  # noqa: E402

GAMMAL_B = ('Kraften mellan två laddningar är 5,394·10⁻⁴ N. Avståndet mellan dem fördubblas. Laddningarna ändras inte. '
            'Hur stor blir kraften när avståndet fördubblas?')
GAMMAL_C = ('Kraften mellan två laddningar är 5,394·10⁻⁴ N. Båda laddningarna fördubblas. Avståndet ändras inte. '
            'Hur stor blir kraften när båda laddningarna fördubblas?')
NY_B = ('Vid avståndet 3,0 cm är kraften 5,4·10⁻⁴ N. Kulorna flyttas isär till avståndet 6,0 cm. Laddningarna är '
        'desamma. Hur stor blir kraften nu?')
NY_C = ('Vid avståndet 3,0 cm är kraften 5,4·10⁻⁴ N. Båda laddningarna fördubblas, till +12 nC och +18 nC. Avståndet '
        'är fortfarande 3,0 cm. Hur stor blir kraften nu?')
GAMMAL_TC = ('<p>c) Utgå från de ursprungliga laddningarna och avståndet. Hur stor blir kraften när båda laddningarna '
             'fördubblas?</p>')
NY_TC = '<p>c) Avståndet är 3,0 cm igen. Hur stor blir kraften om båda laddningarna fördubblas?</p>'

# Delkortens facit utgår från den givna kraften 5,4·10⁻⁴ N.
FACIT_B = [(r'\frac{5{,}394\cdot10^{-4}}{4}=1{,}3485\cdot10^{-4}', r'\frac{5{,}4\cdot10^{-4}}{4}\approx1{,}35\cdot10^{-4}')]
FACIT_C = [(r'4\cdot5{,}394\cdot10^{-4}', r'4\cdot5{,}4\cdot10^{-4}'),
           (r'F_{\mathrm{ny}}=2{,}1576\cdot10^{-3}', r'F_{\mathrm{ny}}\approx2{,}16\cdot10^{-3}')]


def byt(text, gammal, ny):
    assert text.count(gammal) == 1, (gammal[:60], text.count(gammal))
    return text.replace(gammal, ny)


def fix_872(bank):
    q = dict(next(u for u in bank if u['id'] == '8.72'))
    q['t'] = byt(q['t'], GAMMAL_TC, NY_TC)
    delar = [dict(d) for d in q['spelDelar']]
    for d, gammal, ny, facit in ((delar[1], GAMMAL_B, NY_B, FACIT_B), (delar[2], GAMMAL_C, NY_C, FACIT_C)):
        d['fraga'] = byt(d['fraga'], gammal, ny)
        d['t'] = byt(d['t'], gammal, ny)
        assert d['t'] == q['spelIntro'] + '<p>' + ny + '</p>'
        for g, n in facit:
            d['s'] = byt(d['s'], g, n)
    # Svaren räknade från den givna kraften 5,4·10⁻⁴ N ligger inom toleransen.
    assert abs(5.4e-4 / 4 - delar[1]['rättSvar']) <= delar[1]['tolerans']
    assert abs(4 * 5.4e-4 - delar[2]['rättSvar']) <= delar[2]['tolerans']
    q['spelDelar'] = delar
    return q


def main():
    skriv = '--skriv' in sys.argv
    src, bank = H.las('uppgifter.js')
    q = fix_872(bank)
    print('uppgifter.js', q['id'], 'ändrad')
    if skriv:
        (H.ROOT / 'uppgifter.js').write_text(ersatt(src, {q['id']: q}, ()), encoding='utf-8', newline='')
    print('skrivet' if skriv else 'torrkörning')


if __name__ == '__main__':
    main()
