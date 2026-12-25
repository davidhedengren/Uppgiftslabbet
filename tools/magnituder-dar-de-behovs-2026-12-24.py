r"""Kvalitetslyftet omgång 238: "Magnituderna gäller all strålning" står bara där frågan har magnituder.

Sju delfrågor i Fy2 om luminositet och temperatur hade meningen fast de inte nämnde någon magnitud. I fyra kort med
två stjärnor heter det "från stjärnorna". Elektronen i 3.312 rör sig i 1,2 mT och inte 1,2 kT. Två formler i Fy1
har fått mellanrum före enheten, och glödtråden i Ma4 3.529 är 2 700 K varm i stället för 5 200 K.

    python -X utf8 tools/magnituder-dar-de-behovs-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

EN = 'Magnituderna gäller all strålning från stjärnan.'
FLERA = 'Magnituderna gäller all strålning från stjärnorna.'
TVA_STJARNOR = ('5.35', '5.36', '5.37', '5.363')
UTAN = ('5.32a', '5.37a', '5.39a', '5.360a', '5.362a', '5.363a', '5.365a')


def utan(text):
    for m in (EN, FLERA):
        text = text.replace(f'<p>{m}</p>', '').replace(' ' + m, '').replace(m + ' ', '')
    assert 'Magnituderna gäller' not in text, text
    return text


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('fy2')
    for id_ in TVA_STJARNOR:
        q = k.kopia(id_)
        ersatt(q, [(EN, FLERA)])
        k.byt(q)
    for idd in UTAN:
        q = k.kopia(idd[:-1])
        if q.get('spelIntro'):
            q['spelIntro'] = utan(q['spelIntro'])
        for d in q['spelDelar']:
            if d['etikett'].strip('()') == idd[-1]:
                for f in ('t', 'fraga'):
                    if d.get(f):
                        d[f] = utan(d[f])
        k.byt(q)
    q = k.kopia('3.312')
    ersatt(q, [('1,2 kT', '1,2 mT'), (r'\cdot1{,}2\cdot10^3\approx5{,}8\cdot10^{-10}', r'\cdot1{,}2\cdot10^{-3}\approx5{,}8\cdot10^{-16}'),
               ('5,8·10⁻¹⁰ N', '5,8·10⁻¹⁶ N')])
    q['rättSvar'], q['tolerans'] = 1.602e-19 * 3.0e6 * 1.2e-3, 8.65e-18
    k.byt(q)
    k.spara(skriv)

    k = Kortbyte('fy1')
    for id_ in ('5.814', '5.815'):
        q = k.kopia(id_)
        ersatt(q, [(r'\right)\mathrm N', r'\right)\ \mathrm N')])
        k.byt(q)
    q = k.kopia('8.281')
    ersatt(q, [('Hur stor rörelseenergi har en elektron när den når anoden i eV?', 'Hur stor rörelseenergi i eV har en elektron när den når anoden?')])
    k.byt(q)
    k.spara(skriv)

    k = Kortbyte('mato2')
    q = k.kopia('3.529')
    ersatt(q, [(r'1{,}5\cdot10^{-6}', r'2{,}0\cdot10^{-5}'), (r'\text{W/m}^2\text{K}^4', r'\text{W/(m}^2\text{K}^4\text{)}'),
               ('5154', '2697'), (r'2{,}147', r'1{,}124'), ('cirka 2,1 K/s', 'cirka 1,1 K/s')])
    q['rättSvar'] = (60 / (5.67e-8 * 2.0e-5)) ** 0.25 / (4 * 60) * 0.10
    k.byt(q)
    k.spara(skriv)
