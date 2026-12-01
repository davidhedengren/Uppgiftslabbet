"""Lärarens repetitionsblad i algebra för Ma1a (VVS & ventilation, år 1) in i Ma1-banken, 2026-12-01.

Källa: ”Repetition algebra – grund” (tio blad med facit) och ”Repetition algebra – C–A” (blad 1–4 och
”Uppgifter på C–A-nivå”). Uppgifterna står för hand i tools/ma1_vvs_algebra/*.py med egna facitsteg och
ledtrådar. Lärarens facit är kontrollerat; avvikelser står i agent/MA1_VVS_ALGEBRA_2026-12-01.md.

  python tools/bygg-ma1-vvs-algebra-2026-12-01.py [--skriv]
"""
import importlib
import json
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR))
from ma1_vvs_algebra.hjalp import Alt, Flera, facit_html, kontrollera  # noqa: E402

BANK = HAR.parent / 'uppgifterma1.js'
START = 1705
BLAD = ['g01_forenkla', 'g02_losa_ekv', 'g03_uttryck_parenteser', 'g04_ekv_parenteser', 'g05_ekv_brak',
        'g06_problem', 'g07_multiplikation', 'g08_faktorisering', 'g09_formler', 'g10_monster',
        'ca1_uttryck', 'ca2_parenteser', 'ca3_ekvationer', 'ca4_monster', 'ca5_blandat']
PROV = {'g': 'Repetition algebra VVS & ventilation – grund', 'ca': 'Repetition algebra VVS & ventilation – C–A'}
INTERVALL = '<div class="deluppgifter" style="display:grid;gap:0.85rem;margin:0.8rem 0;">'


def niva_av(poang):
    e, c, a = (int(x) for x in poang.split('/'))
    return 'A' if a else ('C' if c else 'E')


def summa(poang):
    return '/'.join(str(sum(int(p.split('/')[i]) for p in poang)) for i in range(3))


def bygg(u, uid):
    kod, blad, nr = u['kalla']
    o = {'id': uid, 'kap': 1, 'omr': u['omr'], 'kurs': ['1a'], 'niva': u['niva'], 'poang': u['poang']}
    if u.get('typ'):
        o['typ'] = u['typ']
    fig = f'<span class="fig">{u["fig"]}</span>' if u.get('fig') else ''
    if not u['delar']:
        assert u['svar'] is not None and u['steg'], uid
        kontrollera(u['kontroll'], uid)
        o['t'] = u['t'].replace('{FIG}', fig)
        assert '{FIG}' not in o['t'] and (not fig or fig in o['t']), uid
        o['s'] = facit_html(u['steg'], u['svartext'])
        o.update(familj=u['familj'], geogebra=False, miniräknare=u['raknare'], självrättning=u['svar'].sjalv,
                 formaga=u['formaga'])
        o.update(u['svar'].falt())  # Flera ger en lista i självrättning
        o['spel'] = u['svar'].sjalv
        if not u['svar'].sjalv:
            o['manuellKomplettering'] = True
        o['ledtrad'] = f'<p>{u["ledtrad"]}</p>'
        o['traningsniva'] = u['tn']
        o['arbetsinsats'] = u['arbetsinsats'] or (1 if u['tn'] <= 2 else 2)
    else:
        intro = u['intro'] + fig
        o['t'] = intro + INTERVALL + ''.join(f'<div>{d["etikett"]}) {d["fraga"]}</div>' for d in u['delar']) + '</div>'
        o['s'] = ('<div class="facit-v2 facit-stegvis">'
                  + ''.join(f'<p><strong>{d["etikett"]})</strong></p>' + facit_html(d['steg'], d['svartext'])
                            for d in u['delar']) + '</div>')
        delar, falt = [], []
        for d in u['delar']:
            kontrollera(d['kontroll'], f'{uid} {d["etikett"]}')
            f = d['svar'].falt()
            falt.append(f)
            dk = {'etikett': d['etikett'], 't': intro + f'<p>{d["kgfraga"] or d["fraga"]}</p>',
                  's': facit_html(d['steg'], d['svartext']), 'ledtrad': f'<p>{d["ledtrad"]}</p>',
                  'niva': d['niva'] or niva_av(d['poang']), 'poang': d['poang'], 'traningsniva': d['tn']}
            if isinstance(d['svar'], Flera):
                dk.update(svarsstruktur='ordnad', svarEtiketter=f['svarEtiketter'])
            if isinstance(d['svar'], Alt):
                dk.update(svarstyp='alternativ', rättSvar=f['rättSvar'], alternativ=f['alternativ'])
            if not d['svar'].sjalv:
                dk['självrättning'] = False
            if f.get('svarEnhet'):
                dk['svarEnhet'] = f['svarEnhet']
            if d['kg']:
                dk['kgInstruktion'] = d['kg']
            delar.append(dk)
        sjalv = [d['svar'].sjalv for d in u['delar']]
        assert summa([d['poang'] for d in u['delar']]) == u['poang'], (uid, u['poang'])
        o.update(familj=u['familj'], geogebra=False, miniräknare=u['raknare'], självrättning=sjalv,
                 formaga=u['formaga'], svarstyp='flera_delar', svarsstruktur='ordnad',
                 rättSvar=[f['rättSvar'] for f in falt], tolerans=[f['tolerans'] for f in falt],
                 svarFormat=[f['svarFormat'] for f in falt], spelDelning='deluppgifter', spelDelar=delar,
                 spel=any(sjalv))
        if not all(sjalv):
            o['manuellKomplettering'] = True
        o['ledtrad'] = f'<p>{u["ledtrad"]}</p>'
        o['traningsniva'] = max(d['tn'] for d in u['delar'])
        o['arbetsinsats'] = u['arbetsinsats'] or 2
    if u.get('kg'):
        o['kgInstruktion'] = u['kg']
    o['kallaBlad'] = {'prov': PROV[kod], 'blad': blad, 'uppgift': nr}
    for k in ('t', 's', 'ledtrad'):
        assert '<p></p>' not in o[k] and 'None' not in o[k], (uid, k)
    return o


def alla():
    ut = []
    for b in BLAD:
        try:
            m = importlib.import_module(f'ma1_vvs_algebra.{b}')
        except ModuleNotFoundError:
            continue
        ut.extend(m.UPPG)
    return ut


def main():
    src = BANK.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id'] for q in bank}
    nya = [bygg(u, f'1.{START + i}') for i, u in enumerate(alla())]
    assert not finns & {q['id'] for q in nya}
    assert not any(q.get('kallaBlad', {}).get('prov', '').startswith('Repetition algebra VVS') for q in bank), \
        'redan inlagda'
    print(len(nya), 'uppgifter', f'{nya[0]["id"]}–{nya[-1]["id"]}' if nya else '')
    if '--skriv' in sys.argv:
        slut = src.rindex(']')
        fore = src[:slut].rstrip()
        assert fore.endswith('}')
        tillagg = ''.join(',\n  ' + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n  ') for q in nya)
        BANK.write_text(fore + tillagg + '\n' + src[slut:], encoding='utf-8', newline='')
    return nya


if __name__ == '__main__':
    main()
