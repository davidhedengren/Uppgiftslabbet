# Fy1 arkimedes, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_arkimedes_2026-12-17.py [--skriv]
#
# Genomläsning av alla 165 kort. Fyra kort var baklängeskonstruerade: lyftkrafter och kraftmätarvärden som
# 21,604 N, 6,285 N och 6,835 N var valda för att svaret skulle bli jämnt eller för att g = 9,82 skulle ta ut sig.
# En kraftmätare i skolan visar inte tusendelar av en newton. Nu har de givna värdena två eller tre värdesiffror.
# - 6.271: 19,64 N blir 19,6 N (2,0 liter).
# - 6.274: 21,604 N blir 21,6 N (800 kg/m³).
# - 6.276: 9,82 N och 6,285 N blir 9,8 N och 6,3 N (2800 kg/m³). Figuren följer med.
# - 6.278: 11,78 N och 6,835 N blir 11,5 N och 6,5 N (2300 kg/m³). Figuren följer med.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte

G = 9.82


def ny(k, uid, par, s_par, falt):
    q = k.kopia(uid)
    if par[0][0] not in q['t']:
        assert par[0][1] in q['t'], uid
        return
    for a, c in par:
        assert q['t'].count(a) == 1, (uid, a)
        q['t'] = q['t'].replace(a, c)
    for a, c in s_par:
        assert q['s'].count(a) == 1, (uid, a)
        q['s'] = q['s'].replace(a, c)
    q.update(falt)
    k.byt(q)


def main():
    k = Kortbyte('fy1')
    ny(k, '6.271', [('Lyftkraften är 19,64 N.', 'Lyftkraften är 19,6 N.')],
       [(r'\frac{19{,}64}{1\,000\cdot9{,}82}=0{,}0020\ ', r'\frac{19{,}6}{1\,000\cdot9{,}82}\approx0{,}0020\ ')],
       {'rättSvar': 19.6 / (1000 * G) * 1000})
    ny(k, '6.274', [('Lyftkraften är 21,604 N.', 'Lyftkraften är 21,6 N.')],
       [('21,604/(9,82 · 0,00275) = 800 kg/m³', '21,6/(9,82 · 0,00275) ≈ 800 kg/m³')],
       {'rättSvar': 21.6 / (G * 0.00275), 'tolerans': 5, 'svarVardesiffror': 2})
    ny(k, '6.276', [('9,82 N i luft och 6,285 N', '9,8 N i luft och 6,3 N'), ('>9,82 N<', '>9,8 N<'), ('>6,285 N<', '>6,3 N<')],
       [('Lyftkraften är 9,82−6,285 = 3,535 N. m = 9,82/g och', 'Lyftkraften är 9,8 − 6,3 = 3,5 N. Massan är 9,8/g och volymen är'),
        (r'V=\frac{3{,}535}{1000 g}', r'V=\frac{3{,}5}{1000 g}'),
        (r'\rho=\frac{1000\cdot 9{,}82}{3{,}535}\approx 2777{,}93\, \mathrm{kg/m^3}', r'\rho=\frac{1000\cdot 9{,}8}{3{,}5}=2800\, \mathrm{kg/m^3}'),
        ('<strong>Svar:</strong> 2778 kg/m³.', '<strong>Svar:</strong> 2800 kg/m³.')],
       {'rättSvar': 9.8 / 3.5 * 1000, 'tolerans': 5, 'svarVardesiffror': 2})
    ny(k, '6.278', [('11,78 N i luft och 6,835 N', '11,5 N i luft och 6,5 N'), ('>11,78 N<', '>11,5 N<'), ('>6,835 N<', '>6,5 N<')],
       [(r'11{,}78-6{,}835=4{,}945\, \mathrm{N}', r'11{,}5-6{,}5=5{,}0\, \mathrm{N}'),
        ('Massan är 11,78/g och volymen 4,945/(1000g).', 'Massan är 11,5/g och volymen 5,0/(1000g).'),
        (r'\rho=\frac{1000\cdot 11{,}78}{4{,}945}\approx 2382{,}20\, \mathrm{kg/m^3}', r'\rho=\frac{1000\cdot 11{,}5}{5{,}0}=2300\, \mathrm{kg/m^3}'),
        ('<strong>Svar:</strong> 2382 kg/m³.', '<strong>Svar:</strong> 2300 kg/m³.')],
       {'rättSvar': 11.5 / 5.0 * 1000, 'tolerans': 5, 'svarVardesiffror': 2})
    k.spara('--skriv' in sys.argv)


main()
