"""Gemensamma hjälpfunktioner för den löpande Ma2-påfyllnaden från 8 december 2026.

En omgång = ett område (`omr`) och 32 handskrivna kort, normalt nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3 och
nivå 5: 2. Korten byggs med `kort()` i bygg-pafyllnad-exp-sinus-2026-12-07.py. Nivå 3 får niva C och poäng 0/1/0
(som i Ma2 i övrigt), nivå 4 niva C och poäng 0/2/0,
nivå 5 niva A och poäng 0/1/2. Byggskripten anropar `Omgang.main()`, som numrerar korten efter bankens högsta id i
kapitlet och skriver dem med --skriv.
"""
import collections
import json
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402

K2ABC, K2BC, K2C = ['2a', '2b', '2c'], ['2b', '2c'], ['2c']
HOGNIVA = {3: ('C', '0/1/0', 2), 4: ('C', '0/2/0', 3), 5: ('A', '0/1/2', 3)}


def tabell(huvud, rader, bredd=380):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return f'<table class="data" style="width:100%;max-width:{bredd}px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def ordnad(q, ratt, etiketter, tol=1e-9, enhet=None):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt),
             tolerans=[tol] * len(ratt), svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    if enhet:
        q['svarEnhet'] = [enhet] * len(ratt)
    return q


class Omgang:
    def __init__(self, omr, kap, kurs, tillagd, fil='uppgifterma2.js'):
        self.omr, self.kap, self.kurs, self.tillagd, self.fil = omr, kap, list(kurs), tillagd, fil
        self.U = []
        O.TILLAGD = tillagd

    def K(self, fam, tn, t, steg, svar, led, ratt, **kw):
        kurs = kw.pop('kurs', self.kurs)
        q = O.kort(self.omr, self.kap, kurs, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = self.tillagd
        if tn >= 3:
            niva, poang, ai = HOGNIVA[tn]
            q.update(traningsniva=tn, niva=niva, poang=poang, arbetsinsats=ai)
        self.U.append(q)
        return q

    def main(self, nivaer=None):
        src, bank = H.las(self.fil)
        fam = {q['familj'] for q in bank if q.get('omr') == self.omr}
        assert {q['familj'] for q in self.U} <= fam, ({q['familj'] for q in self.U} - fam, fam)
        nya = [O.rutnat(q) for q in O.numrera(bank, self.kap, self.U)]
        # Som tools/ma2-omgang-6-2026-10-25.test.js: inget kort får ha samma rättSvar som ett annat kort i området.
        sv = lambda q: json.dumps(q.get('rättSvar'), ensure_ascii=False)  # noqa: E731
        ovr = [q for q in bank if q.get('omr') == self.omr and q.get('svarstyp') != 'alternativ' and q.get('rättSvar') is not None]
        for q in nya:
            if q['svarstyp'] != 'alternativ':
                krock = [w['id'] for w in ovr + nya if w['id'] != q['id'] and w.get('svarstyp') != 'alternativ' and sv(w) == sv(q)]
                assert not krock, f"{q['id']} har samma svar {sv(q)} som {krock}"
        for q in nya:
            print(q['id'], 'n', q['traningsniva'], q['niva'], q['poang'], q['familj'][:14], q['svarstyp'],
                  str(q['rättSvar'])[:40], q.get('svarEnhet', ''), 'MR' if q['miniräknare'] else '')
        niv = collections.Counter(q['traningsniva'] for q in nya)
        print(len(nya), 'kort', dict(sorted(niv.items())), dict(collections.Counter(q['familj'] for q in nya)))
        if nivaer:
            assert dict(sorted(niv.items())) == nivaer, niv
        if '--skriv' in sys.argv:
            H.lagg_till(self.fil, src, nya)
            print('skrivet')
        return nya
