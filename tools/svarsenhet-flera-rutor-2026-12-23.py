# -*- coding: utf-8 -*-
"""Omgång 96: svarsenhet på matematikkort med flera svarsrutor.

1. Etiketter som "höjd (m)" blir "höjd", och enheten flyttas till svarEnhet. Då visas den en gång, vid rutan, och fel enhet underkänns.
2. Kort i LISTA hade enheten bara i facit.

Kör:  python -X utf8 tools/svarsenhet-flera-rutor-2026-12-23.py [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

ENHETER = 'kr % m cm dm mm km ° °C kg g liter m² cm² m³ cm³ s min h år m/s W kg/år liter/min m³/h'.split()
# kort-id (ev. med del) -> en enhet per ruta, i samma ordning som rättSvar
LISTA = {
    'ma1': {
        '2.37c': '- %', '2.43b': 'kr kr', '2.70c': 'liter liter liter', '2.257a': 'kr kr', '2.292b': 's s', '2.249': '- %', '3.66': 'kr kr kr', '3.221a': 'kr kr',
        '4.31': 'm m', '4.64a': 'cm cm', '7.09': 'liter liter', '7.29a': 'cm cm', '7.29b': 'kg kg', '7.29c': 'ml ml', '3.30a': '- %', '7.75a': 'cm cm', '7.132a': '% %', '7.135a': 'kg kg',
        '7.136a': 'cm cm', '7.136b': 'cm cm', '7.159': 'liter liter',
    },
    'mato1': {
        '3.96': 'm m', '3.436': 'kr kr', '3.441': 'h W', '3.447': 's m', '3.456': 'km/h -', '3.460': '°C °C', '3.556': 'm m', '4.51': 'cm cm',
        '4.299': '- cm', '3.787': 'cm cm', '2.785c': 'h h', '2.798a': 'min min', '2.1270': 'kr/år kr', '4.592': 'cm cm', '2.1844': 'm/s m/s',
    },
    'mato2': {'1.02a': 'm m', '2.455': 'cm cm'},
}
# Etiketter där enheten stod på något annat sätt än i en egen parentes.
ETIKETTER = {
    'ma1': {
        '2.37': [('c) Förändring (%)', 'c) Förändring')],
        '2.43': [('b) Värde A (kr)', 'b) Värde A'), ('b) Värde B (kr)', 'b) Värde B')],
        '2.257': [('a) A efter 1000 h (kr)', 'a) A efter 1000 h'), ('a) B efter 1000 h (kr)', 'a) B efter 1000 h')],
        '3.30': [('a) Minskning (%)', 'a) Minskning')],
        '3.194': [('a) Kantlängd (cm)', 'a) Kantlängd')],
        '4.31': [('kanalbredd i m', 'kanalens bredd'), ('masthöjd i m', 'mastens höjd')],
        '4.64': [('x i cm', 'a) x'), ('y i cm', 'a) y'), ('omkretsskillnad i cm', 'b) omkretsskillnad')],
        '7.09': [('Koncentrat före processen (L)', 'Koncentrat före processen'), ('Vatten före processen (L)', 'Vatten före processen')],
        '7.75': [('a) min cm', 'a) min'), ('a) max cm', 'a) max')],
        '7.132': [('50,0 ± 0,2: %', '50,0 ± 0,2'), ('8,0 ± 0,1: %', '8,0 ± 0,1')],
        '7.136': [('c) ± cm', 'c) ±')],
        '7.159': [('30 %-lösning (L)', '30 %-lösning'), ('5 %-lösning (L)', '5 %-lösning')],
        '7.526': [('b) Vikt (ton)', 'b) Vikt')],
    },
    'mato1': {'2.1270': [('a) kr/år', 'a) förändringshastighet'), ('b) kr', 'b) ökning')]},
}
TALFORMAT = (None, 'numeriskt', 'procent')


def falt(v, i):
    return v[i] if isinstance(v, list) else v


def flytta(q):
    """Enheten i etikettens parentes blir svarEnhet."""
    et, ratt = q.get('svarEtiketter'), q.get('rättSvar')
    if not isinstance(et, list) or not isinstance(ratt, list) or len(et) != len(ratt):
        return
    # Lösningsmängder får skrivas i en enda ruta ("2 och 5"). Det gäller bara utan svarEnhet, så de lämnas.
    if q.get('svarsstruktur') == 'mängd' and not q.get('svarEnhet'):
        return
    enh = q.get('svarEnhet')
    enh = list(enh) if isinstance(enh, list) else [enh or None] * len(ratt)
    flyttad = False
    for i, e in enumerate(et):
        m = isinstance(e, str) and re.fullmatch(r'(.*\S)\s*\(([^()]+)\)', e)
        if not m or m[2] not in ENHETER or isinstance(ratt[i], (list, str)) or ratt[i] is None or enh[i] not in (None, '', m[2]):
            continue
        if falt(q.get('svarFormat'), i) not in TALFORMAT:
            continue
        et[i], enh[i] = m[1], m[2]
        flyttad = True
    if flyttad:
        q['svarEnhet'] = enh


def byt_etikett(q, par):
    def ga(v):
        return [ga(x) for x in v] if isinstance(v, list) else dict(par).get(v, v)
    q['svarEtiketter'] = ga(q['svarEtiketter'])
    for d in q.get('spelDelar') or []:
        if 'svarEtiketter' in d:
            d['svarEtiketter'] = ['Minskning' if e == 'Minskning i procent' else e for e in d['svarEtiketter']]


def fran_lista(q, del_, enheter):
    varden = [None if e == '-' else e for e in enheter.split()]
    if del_ is None:
        assert len(varden) == len(q['rättSvar']), q['id']
        q['svarEnhet'] = varden
        return
    i = next(i for i, d in enumerate(q['spelDelar']) if d['etikett'][0] == del_)
    assert len(varden) == len(q['rättSvar'][i]), (q['id'], del_)
    enh = q.get('svarEnhet')
    enh = list(enh) if isinstance(enh, list) else [enh or None] * len(q['spelDelar'])
    enh[i] = varden
    q['svarEnhet'] = enh


if __name__ == '__main__':
    for kurs in ('ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        nya = {}
        for uid in k.Q:
            q = k.kopia(uid)
            flytta(q)
            nya[uid] = q
        for nyckel, enheter in LISTA.get(kurs, {}).items():
            uid, del_ = (nyckel[:-1], nyckel[-1]) if nyckel[-1].isalpha() else (nyckel, None)
            fran_lista(nya[uid], del_, enheter)
        for uid, par in ETIKETTER.get(kurs, {}).items():
            byt_etikett(nya[uid], par)
        for uid, q in nya.items():
            if q != k.kopia(uid):
                k.byt(q)
                if '--visa' in sys.argv:
                    print(kurs, uid, q.get('svarEtiketter'), q['svarEnhet'], q['rättSvar'])
        k.spara('--skriv' in sys.argv)
