r"""Kvalitetslyftet omgång 250: eleven får de massor och omvandlingstal som facit räknar med.

Massdefekter kräver väteatomens och neutronens massa, och avstånd i ljusår kräver 1 pc = 3,26 ljusår. Ungefär vart
fjärde kort angav värdena, resten inte. De står nu i instruktionen, med samma siffror som facit använder.

    python -X utf8 tools/massor-och-omvandlingar-anges-2026-12-24.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

UNDANTAG = set()


def ren(x):
    x = re.sub(r'<svg.*?</svg>', ' ', x or '', flags=re.S)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]*>', ' ', x).replace('{,}', ','))


def forsta(monster, facit, fraga):
    """Facitets värde, om eleven inte redan ser det."""
    m = re.search(monster, facit)
    return m.group(0) if m and m.group(0)[:6] not in fraga else None


def rader(kurs, facit, fraga):
    ut = []
    if kurs == 'fy1':
        vate = forsta(r'1,00782\d*', facit, fraga)
        proton = forsta(r'1,007276', facit, fraga)
        neutron = forsta(r'1,00866\d*', facit, fraga)
        led = [f'{namn} {"har massan " if i == 0 else ""}{v.rstrip("0")} u'
               for i, (namn, v) in enumerate((n, v) for n, v in
                                             [('en väteatom', vate), ('en proton', proton), ('en neutron', neutron)] if v)]
        if led:
            text = ' och '.join(led)
            ut.append(text[0].upper() + text[1:] + '.')
        if forsta(r'0,000549', facit, fraga):
            ut.append('En elektron har massan 0,000549 u.')
        if re.search(r'3,7 ?\\cdot ?10\^\{10\}', facit) and 'Ci' in fraga and '3,7' not in fraga:
            ut.append('1 Ci är 3,7·10¹⁰ Bq.')
    else:
        m = re.search(r'3,26(?:16)?(?=~?\\text\{ljusår\}|\\?\)? ljusår)', facit)
        if m and '3,26' not in fraga:
            ut.append(f'1 pc är {m.group(0)} ljusår.')
    return ut


def komplettera(kurs, q):
    andrat = False
    delar = q.get('spelDelar') or []
    for x in [q, *delar]:
        id_ = q['id'] + (x.get('etikett') or '')
        if id_ in UNDANTAG:
            continue
        fraga = ren(x.get('t') or (q.get('spelIntro') or '') + ' ' + (x.get('fraga') or '')) + ' ' + (x.get('kgInstruktion') or '')
        nya = rader(kurs, ren(x['s']), fraga)
        if nya:
            text = ' '.join([*nya, x.get('kgInstruktion') or '']).strip()
            x['kgInstruktion'] = text.replace('1 pc är 3,26 ljusår. 1 pc är 3,086·10¹⁶ m.', '1 pc är 3,086·10¹⁶ m eller 3,26 ljusår.')
            andrat = True
    return andrat


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ['fy1', 'fy2']:
        k = Kortbyte(kurs)
        for id_ in [q['id'] for q in k.bank if not q.get('historisk')]:
            if kurs == 'fy1' and not re.match(r'9\.|KG-FY1', id_) or kurs == 'fy2' and not id_.startswith('5.') and id_ != '6.35':
                continue
            q = k.kopia(id_)
            andrat = komplettera(kurs, q)
            if id_ == '9.53':  # heliumatomens massa stod två gånger i delkort a
                ersatt(q, [('Väteatomens massa är 1,007825 u och heliumatomens 4,002603 u.', 'Väteatomens massa är 1,007825 u.')])
                andrat = True
            if id_ == '9.415':  # 1,6735 är väteatomens massa, protonens är 1,673
                ersatt(q, [(r'1{,}6735\cdot10^{-27}', r'1{,}673\cdot10^{-27}')])
                for x in [q, next(d for d in q['spelDelar'] if d['etikett'] == 'b')]:
                    x['kgInstruktion'] = 'Protonens massa är 1,673·10⁻²⁷ kg.'
                andrat = True
            if id_ == '6.35' and not q.get('kgInstruktion'):
                q['kgInstruktion'] = 'Vattnets specifika värmekapacitet är 4,18 kJ/(kg·K).'
                andrat = True
            if andrat:
                k.byt(q)
                if '--visa' in sys.argv:
                    print(id_, q.get('kgInstruktion'), [(d['etikett'], d.get('kgInstruktion')) for d in q.get('spelDelar') or []])
        k.spara(skriv)
