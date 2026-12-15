"""Mängdträning på nivå 1–2 i tunna områden, 2026-12-04 (användarbeslut: fler unika uppgifter med varierade
sammanhang och olika saker att bestämma, inga malluppgifter, inte i de programinriktade områdena).

Uppgifterna står för hand i tools/mangd_2026_12_04/<modul>.py med egna facitsteg, ledtrådar och figurer.
Varje modul anger bank, kapitel, kurs och område. Id:n tas efter det högsta id:t i kapitlet.
Logg: agent/MANGDTRANING_2026-12-04.md.

  python tools/bygg-mangdtraning-2026-12-04.py <modul> [--skriv]
"""
import importlib
import json
import re
import tempfile
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR))
from mangd_2026_12_04.hjalp import facit_html  # noqa: E402

MARK = 'mängdträning 2026-12-04'

# Språkspärr (2026-12-05, efter språkkontrollen i tools/sprak/mangd_sprak_2026-12-05.py): stilguiden i
# agent/SPRAKOMSKRIVNING_INSTRUKTION.md och ”Rena uppgifter i Uppgiftslabbet” i CLAUDE.md.
FORBJUDET_I_T = ['En elev', 'en elev', 'digitalt verktyg', 'Svara ', 'Avrunda', 'decimal', 'värdesiffr', 'Sätt in']
FYSIKBANKER = ('uppgifter.js', 'uppgifter2.js')
MATTE = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)


def sprakkoll(o, bank):
    """Stoppar formuleringar som stilguiden förbjuder och ”<bokstav” i formler (läses som en HTML-tagg)."""
    uid, t = o['id'], o['t']
    for f in FORBJUDET_I_T + (['från vila'] if bank in FYSIKBANKER else []):
        assert f not in t, (uid, 'uppgiftstexten', f)
    kg = o.get('kgInstruktion', '')
    enh = o.get('svarEnhet')
    if enh and (any(enh) if isinstance(enh, list) else True):
        # Kunskapsgymmet skriver redan ”Svara i <enhet>” vid svarsrutan.
        assert 'Svara i' not in kg and 'Ange temperaturen i' not in kg, (uid, 'kgInstruktion dubblerar svarEnhet', kg)
    texter = [t, o['s'], o.get('ledtrad', '')] + [a.get(k, '') for a in o.get('alternativ', []) for k in ('txt', 'kommentar')]
    for x in texter:
        for m in MATTE.finditer(x):
            assert not re.search(r'<[A-Za-z]', m.group(1) or m.group(2) or ''), (uid, 'skriv \\lt i formeln', m.group(0)[:60])


def bygg(m, u, uid):
    o = {'id': uid, 'kap': m.KAP, 'omr': m.OMR}
    if m.KURS:  # Ma5-banken har inget kursfält
        o['kurs'] = list(m.KURS)
    o.update(niva=u['niva'], poang=u['poang'], typ=u['typ'])
    fig = f'<span class="fig">{u["fig"]}</span>' if u['fig'] else ''
    t = u['t'].replace('{FIG}', fig)
    assert '{FIG}' not in t and (not fig or fig in t), uid
    o['t'] = t
    if u['kg']:
        o['kgInstruktion'] = u['kg']
    o['s'] = facit_html(u['steg'], u['svartext'])
    # Fysik har alltid miniräknare (användarbeslut 2026-10-09, kvalitetsrapporten 2026-12-15).
    raknare = True if m.BANK in FYSIKBANKER else (u['raknare'] or u['geogebra'])
    o.update(familj=u['familj'], formaga=u['formaga'], miniräknare=raknare,
             geogebra=u['geogebra'], spel=True, självrättning=True)
    f = u['svar'].falt()
    o.update(f)
    if getattr(m, 'VARDESIFFROR', None) and f.get('svarstyp') == 'numeriskt' and not getattr(u['svar'], 'exakt', False):  # fysik: precisionen ligger här; antal rättas exakt
        o['svarVardesiffror'] = m.VARDESIFFROR
    if f.get('svarstyp') == 'flera_delar':
        o['självrättning'] = [True] * len(f['rättSvar'])
    o['traningsniva'] = u['tn']
    o['arbetsinsats'] = u['arbetsinsats'] or (1 if u['tn'] <= 2 else 2)
    o['ledtrad'] = f'<p>{u["ledtrad"]}</p>'
    o['tillagd'] = MARK
    for k in ('t', 's', 'ledtrad'):
        assert '<p></p>' not in o[k] and 'None' not in o[k], (uid, k)
    assert u['tn'] in (1, 2, 3), uid
    sprakkoll(o, m.BANK)
    return o


def main():
    modul = sys.argv[1]
    m = importlib.import_module(f'mangd_2026_12_04.{modul}')
    fil = HAR.parent / m.BANK
    src = fil.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    pre = getattr(m, 'IDPREFIX', m.KAP)  # id-prefixet är det gamla kapitlet när området har flyttats
    nr = max(int(q['id'].split('.')[1]) for q in bank if q['id'].startswith(f'{pre}.'))
    nya = [bygg(m, u, f'{pre}.{nr + 1 + i}') for i, u in enumerate(m.UPPG)]
    # Ett område kan få flera omgångar (t.ex. ma4_trig_ekv_formler_2, 2026-12-07). Spärren gäller därför modulens egna
    # uppgifter: finns någon av dem redan i banken är modulen inlagd.
    finns = {q['t'][:120] for q in bank if q.get('tillagd') == MARK and q.get('omr') == m.OMR}
    if any(q['t'][:120] in finns for q in nya):
        print('redan inlagda:', modul, m.OMR)
        return []
    assert not {q['id'] for q in bank} & {q['id'] for q in nya}
    print(len(nya), 'uppgifter', f'{nya[0]["id"]}–{nya[-1]["id"]}', m.BANK, m.OMR)
    if '--skriv' in sys.argv:
        slut = src.rindex(']')
        fore = src[:slut].rstrip()
        assert fore.endswith('}')
        tillagg = ''.join(',\n  ' + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n  ') for q in nya)
        fil.write_text(fore + tillagg + '\n' + src[slut:], encoding='utf-8', newline='')
    else:
        (Path(tempfile.gettempdir()) / f'mangd_{modul}.json').write_text(json.dumps(nya, ensure_ascii=False, indent=1), encoding='utf-8')
    return nya


if __name__ == '__main__':
    main()
