"""Felrapport Ma1 2.337 (Kunskapsgymmet 2026-12-15 10:28, spår 1a, ”Frågan är otydlig”):
eleven skrev ”vad är a) b) och c) ?”.

Orsak: uppgiften har tre svar men inga svarEtiketter. Kunskapsgymmets answerLayout behandlar då varje uppgift med
svarstyp flera_delar (utan svarsstruktur ”mängd”) som deluppgifter och visar ”Deluppgift a av 3”, ”Svar a”,
”Svar b” … fast frågan inte har några a), b), c).

Samma fel finns i alla uppgifter med flera svar, utan svarEtiketter, utan delkort och utan a)/b) i texten
(49 uppgifter i Ma1, Ma2 och Ma3c). Varje uppgift har valts för hand:
- uppgifter där svaren är lösningar i valfri ordning får svarsstruktur ”mängd” (”ordningen spelar ingen roll”),
- övriga får en etikett per svar, i samma ordning som rättSvar.
Uppgiftstext, facit och rättSvar ändras inte.

Kör med --skriv för att spara. Idempotent."""
import json
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / 'tools'))
import bankobjekt as BO  # noqa: E402
import importlib.util  # noqa: E402

# Formatbevarande ersatt som klarar både kompakta (Ma2) och indragna objekt
_spec = importlib.util.spec_from_file_location('dub', ROT / 'tools' / 'dubbletter-2026-12-15.py')
_dub = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_dub)

M = 'mängd'
ANDRA = {
    'uppgifterma1.js': {
        '2.337': ['y när x = 0', 'y när x = 1', 'y när x = 2'],
    },
    'uppgifterma2.js': {
        '1.105': ['f(x)', 'g(x)'],
        '1.135': ['a', 'b'],
        '2.162': ['pris (kr)', 'maximal vinst (kr)'],
        '2.163': ['p', 'den andra roten'],
        '2.246': ['k', 'lösningen x'],
        '2.253': ['djup (m)', 'bredd (m)', 'största area (m²)'],
        '2.351': ['x där modellerna är lika', 'störst för stora x (f eller g)'],
        '3.144': ['andra sidan', 'arean'],
        '3.161': ['höjden', 'hypotenusan'],
        '3.188': ['x-koordinat för B', 'y-koordinat för B'],
    },
    'uppgiftermato1.js': {
        '2.29': M,
        '2.282': M,
        '3.21': ['a', 'b'],
        '3.27': ['a', 'gränsvärdet'],
        '3.38': ['x', 'maximal intäkt (kr)'],
        '3.133': ['längden x (m)', 'kortsidan y (m)'],
        '3.145': ['kortsidan (m)', 'sidan längs floden (m)'],
        '3.264': ['tid t (min)', 'största vattenmängd (liter)'],
        '3.295': ['det ena talet', 'det andra talet'],
        '3.397': ['det ena talet', 'det andra talet'],
        '3.405': ['djup (m)', 'bredd (m)'],
        '3.411': ['biljettpris (kr)', 'största intäkt (kr)'],
        '3.478': ['integralen', 'arean'],
        '3.609': ['tid (s)', 'sträcka (m)'],
        '3.645': ['k', 'm'],
        '3.730': ['minsta värde', 'största värde'],
        '3.734': ['minsta hastighet (kg/år)', 'största hastighet (kg/år)'],
        '4.142': ['största värdet av Z', 'x', 'y'],
        '4.154': ['minsta värdet av Z', 'x', 'y'],
        '4.159': M,
        '4.162': M,
        '4.165': ['cos v', 'sin v'],
        '4.167': ['första termen', 'kvoten'],
        '4.184': ['x', 'y', 'minimikostnad'],
        '4.190': M,
        '4.202': M,
        '4.238': M,
        '4.239': M,
        '4.240': ['cos 37°', 'sin 37°'],
        '4.241': M,
        '4.264': ['x', 'y'],
        '4.276': ['cos 30°', 'sin 30°'],
        '4.277': ['cos 120°', 'sin 120°'],
        '4.278': ['cos 225°', 'sin 225°'],
        '4.279': ['cos 330°', 'sin 330°'],
        '4.295': ['första termen a', 'kvoten k'],
        '1.491': M,
        '1.530': M,
    },
}


def main():
    skriv = '--skriv' in sys.argv
    totalt = 0
    for fil, val in ANDRA.items():
        src, bank = BO.las(ROT / fil)
        crlf = '\r\n' in src
        src = src.replace('\r\n', '\n')
        Q = {u['id']: u for u in bank}
        nya = {}
        for id_, v in val.items():
            u = Q[id_]
            assert isinstance(u['rättSvar'], list) and len(u['rättSvar']) > 1, id_
            assert not (u.get('spelDelning') == 'deluppgifter' and len(u.get('spelDelar') or []) > 1), id_
            w = dict(u)
            if v == M:
                if u.get('svarsstruktur') == M and not u.get('svarEtiketter'):
                    continue
                w.pop('svarEtiketter', None)
                w['svarsstruktur'] = M
            else:
                assert len(v) == len(u['rättSvar']), id_
                if u.get('svarEtiketter') == v:
                    continue
                assert not u.get('svarEtiketter'), id_
                w['svarEtiketter'] = v
            nya[id_] = w
        if nya:
            src = _dub.ersatt(src, nya)
            json.loads(src[src.index('['):src.rindex(']') + 1])
            if skriv:
                BO.skriv(ROT / fil, src.replace('\n', '\r\n') if crlf else src)
        totalt += len(nya)
        print(fil, len(nya))
    print('ändrade:', totalt)


if __name__ == '__main__':
    main()
