# -*- coding: utf-8 -*-
r"""Omgång 207: lådorna i hissen och på rampen blir bestämda föremål

20 av 92 normalkraftskort och 19 av 137 kort om lutande plan i Fy1 började med "En låda". Tolv av dem, alla utan figur, får ett
föremål med rimlig massa. Tal och svar är oförändrade.

Kör:  python -X utf8 tools/fler-foremal-3-2026-12-24.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

spec = importlib.util.spec_from_file_location('foremal2', HAR / 'fler-foremal-2-2026-12-24.py')
foremal2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(foremal2)

KORT = {
    '4.36': ('resväska', 'resväskan'), '4.480': ('kyl', 'kylen'), '4.1110': ('cementsäck', 'cementsäcken'), '4.1117': ('staty', 'statyn'),
    '4.636': ('motor', 'motorn'), '4.809': ('gasflaska', 'gasflaskan'), '4.1111': ('väska', 'väskan'), '4.589': ('kälke', 'kälken'),
    '4.604': ('frysbox', 'frysboxen'), '4.610': ('bok', 'boken'), '4.1196': ('vagn', 'vagnen'), '4.488': ('mobil', 'mobilen'),
}
SEDAN = {
    '4.589': [('nedför ett plan som lutar 29°', 'nedför en backe som lutar 29°'), ('Vilka krafter verkar längs planet?', 'Vilka krafter verkar längs backen?')],
    '4.1196': [('står på en friktionsfri ramp som lutar 20°. Hur', 'står på en ramp som lutar 20°. Bortse från friktionen. Hur'), ('få den att glida ned?', 'få den att rulla ned?')],
    '4.488': [('ligger på ett plan. Planet lutas mer och mer', 'ligger på en pärm. Pärmen lutas mer och mer'), ('Delen vinkelrätt mot planet blir', 'Delen vinkelrätt mot pärmen blir'),
              ('tyngdkraftens del vinkelrätt mot planet.', 'tyngdkraftens del vinkelrätt mot pärmen.'), ('Det gäller bara när planet är vågrätt.', 'Det gäller bara när pärmen är vågrät.'),
              ('Normalkraft på planet:', 'Normalkraft på pärmen:')],
}

if __name__ == '__main__':
    k = Kortbyte('fy1')
    for uid, ny in KORT.items():
        q = k.kopia(uid)
        andrad = foremal2.rek(q, ('låda', 'lådan'), ny)
        andrad |= bool(ersatt(q, SEDAN.get(uid, [])))
        if andrad:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
