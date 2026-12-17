# Fy1 vatsketryck, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_vatsketryck_2026-12-17.py [--skriv]
#
# Genomläsning av alla 123 kort. Sju omvända mängdträningskort var baklängeskonstruerade: tryckvärden som
# 21,3585 kPa, 27,496 kPa och 17 676 Pa var valda för att svaret skulle bli jämnt med g = 9,82. Nu är de givna
# värdena avrundade som i en lärobok, och svaret avrundas i stället. Tolerans och värdesiffror följer det nya svaret.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte

G = 9.82
P = '<div class="facit-v2 facit-stegvis"><p>'
DJUP = 'Använd tryckskillnaden från ytan och lös ut djupet ur \\(\\Delta p=\\rho gh\\).</p>'
DENS = 'Lös ut densiteten ur \\(\\Delta p=\\rho gh\\).</p>'


def svar(x):
    return '<p class="facit-svar"><strong>Svar:</strong> \\(' + x + '\\).</p></div>'


def ny(k, uid, gammalt, nytt, s, falt):
    q = k.kopia(uid)
    if gammalt not in q['t']:
        assert nytt in q['t'], uid
        return
    assert q['t'].count(gammalt) == 1, uid
    q['t'] = q['t'].replace(gammalt, nytt)
    q['s'] = s
    q.update(falt)
    k.byt(q)


def main():
    k = Kortbyte('fy1')
    ny(k, '6.253', '24,55 kPa', '24,6 kPa',
       P + DENS + r'\[\Delta p=24\,600\,\mathrm{Pa}.\]\[\rho=\frac{\Delta p}{gh}=\frac{24\,600}{9{,}82\cdot2{,}5}\approx1000\,\mathrm{kg/m^3}.\]' + svar(r'1000\,\mathrm{kg/m^3}'),
       {'rättSvar': 24600 / (G * 2.5), 'tolerans': 10, 'svarVardesiffror': 2})
    ny(k, '6.254', '29,46 kPa', '29,5 kPa',
       P + DJUP + r'\[\Delta p=29\,500\,\mathrm{Pa}.\]\[h=\frac{\Delta p}{\rho g}=\frac{29\,500}{1000\cdot9{,}82}\approx3{,}0\,\mathrm m.\]' + svar(r'3{,}0\,\mathrm{m}'),
       {'rättSvar': 29500 / (1000 * G), 'svarVardesiffror': 2})
    ny(k, '6.267', '27,496 kPa', '27,5 kPa',
       '<div class="facit-v2 facit-stegvis"><p>Oljan och vattnet bidrar tillsammans till tryckökningen 27,5 kPa = 27 500 Pa.</p>'
       r'\[27\,500=(800\cdot1{,}0+1000h)\cdot9{,}82.\]<p>Dividera först med g. Dra bort oljans bidrag och dividera sedan med vattnets densitet.</p>'
       r'\[h=\frac{27\,500/9{,}82-800}{1000}\approx2{,}0\,\mathrm m.\]' + svar(r'2{,}0\,\mathrm{m}'),
       {'rättSvar': (27500 / G - 800) / 1000, 'svarVardesiffror': 2})
    ny(k, '6.268', '21,3585 kPa', '21,4 kPa',
       P + DENS + r'\[\Delta p=21\,400\,\mathrm{Pa}.\]\[\rho=\frac{\Delta p}{gh}=\frac{21\,400}{9{,}82\cdot2{,}5}\approx870\,\mathrm{kg/m^3}.\]' + svar(r'870\,\mathrm{kg/m^3}'),
       {'rättSvar': 21400 / (G * 2.5), 'tolerans': 10, 'svarVardesiffror': 2})
    ny(k, '6.305', 'Trycket ökar med 3928 Pa', 'Trycket ökar med 3,9 kPa',
       P + DJUP + r'\[\Delta p=3900\,\mathrm{Pa}.\]\[h=\frac{\Delta p}{\rho g}=\frac{3900}{1000\cdot9{,}82}\approx0{,}40\,\mathrm m.\]' + svar(r'0{,}40\,\mathrm{m}'),
       {'rättSvar': 3900 / (1000 * G), 'svarVardesiffror': 2})
    ny(k, '6.306', 'tryckökningen 17 676 Pa', 'tryckökningen 17,7 kPa',
       P + DENS + r'\[\Delta p=17\,700\,\mathrm{Pa}.\]\[\rho=\frac{\Delta p}{gh}=\frac{17\,700}{9{,}82\cdot2{,}0}\approx900\,\mathrm{kg/m^3}.\]' + svar(r'900\,\mathrm{kg/m^3}'),
       {'rättSvar': 17700 / (G * 2), 'tolerans': 10, 'svarVardesiffror': 2})
    ny(k, '6.356', '19,64 kPa', '19,6 kPa',
       P + DJUP + r'\[\Delta p=19\,600\,\mathrm{Pa}.\]\[h=\frac{\Delta p}{\rho g}=\frac{19\,600}{1000\cdot9{,}82}\approx2{,}0\,\mathrm m.\]' + svar(r'2{,}0\,\mathrm{m}'),
       {'rättSvar': 19600 / (1000 * G), 'tolerans': 0.02, 'svarVardesiffror': 2})
    k.spara('--skriv' in sys.argv)


main()
