r"""Kvalitetslyftet omgång 228: rubriker och meningar i facit börjar med stor bokstav, och tre genusfel är rättade.

”pq-formeln” får stå med litet p i löpande text men en rubrik skrivs ”Lös med pq-formeln”.

    python -X utf8 tools/stor-bokstav-forst-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

START = r'(<p(?: class="facit-rubrik")?>)'
RUBRIK = r'(<p class="facit-rubrik">)'
MONSTER = [
    (START + r'de Broglie-', r'\1De Broglie-'),
    (START + r'km delat med', r'\1Kilometer delat med'),
    (r'(?<=[.] )km delat med', r'Kilometer delat med'),
    (r'(?<=[.] )kWh dividerat med kW ger', r'Kilowattimmar dividerat med kilowatt ger'),
    (RUBRIK + r'km/h till m/s:', r'\1Från km/h till m/s:'),
    (RUBRIK + r'm/s till km/h:', r'\1Från m/s till km/h:'),
    (RUBRIK + r'cos minskar och sin ökar', r'\1Cosinus minskar och sinus ökar'),
    (RUBRIK + r'cos minskar', r'\1Cosinus minskar'),
    (START + r'uud ger', r'\1Kombinationen uud ger'),
    (START + r'lg är tiologaritmen och hörtröskeln', r'\1Med lg menas tiologaritmen, och hörtröskeln är'),
    (START + r'lg är tiologaritmen', r'\1Med lg menas tiologaritmen'),
    (r'(?<=[.] )lg är tiologaritmen', r'Med lg menas tiologaritmen'),
    (RUBRIK + r'(?:Lös med )?pq-formeln: en lösning när', r'\1Enligt pq-formeln finns en lösning när'),
    (RUBRIK + r'pq-formeln(?=</p>|:)', r'\1Lös med pq-formeln'),
    (RUBRIK + r'pq-formeln ger', r'\1Använd pq-formeln, som ger'),
    (RUBRIK + r'pq-formeln med (\\\(p=[^<]*?\\\)) och (\\\(q=[^<]*?\\\))(?=</p>)', r'\1Sätt in \2 och \3 i pq-formeln'),
    (RUBRIK + r'pq-formeln (?:på|för) (?=\\\()', r'\1Lös med pq-formeln: '),
    (START + r'pq-formeln ger samma', r'\1Med pq-formeln fås samma'),
    (RUBRIK + r'ln och (?=\\\(e)', r'\1Logaritmen ln och '),
    (RUBRIK + r'ln ger exponenten', r'\1Logaritmen ln ger exponenten'),
    (RUBRIK + r'π är en', r'\1Talet π är en'),
    (RUBRIK + r'h är ändringen i \\\(x\\\) från P till Q', r'\1Ändringen i \\(x\\) från P till Q är \\(h\\)'),
    (RUBRIK + r'β⁻-partikeln är negativ', r'\1Partikeln β⁻ är negativ'),
    (RUBRIK + r'cm² är en areaenhet', r'\1Enheten cm² mäter area'),
    (RUBRIK + r'sum delat med len är medelvärdet', r'\1Medelvärdet är sum delat med len'),
    (RUBRIK + r'([mµc]) betyder', r'\1Prefixet \2 betyder'),
    (r'10 m upp\? pq-formeln:', r'10 m upp? Lös med pq-formeln:'),
]
TEXT = {'ma1': {
    '0.325': [('En gram är en miljon mikrogram', 'Ett gram är en miljon mikrogram')],
    '7.468': [('Ett kött väger 2 kg före tillagning och 1,5 kg efter', 'En köttbit väger 2 kg före tillagningen och 1,5 kg efter')],
    '1.1776': [('formad som ett parallelltrapets', 'formad som en parallelltrapets')],
}}


def ga(x, f):
    if isinstance(x, dict):
        for n, v in x.items():
            if isinstance(v, str):
                x[n] = f(v)
            else:
                ga(v, f)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, str):
                x[i] = f(v)
            else:
                ga(v, f)


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        par = TEXT.get(kurs, {})
        for id_ in list(k.Q):
            q = k.Q[id_]
            s = q.get('s') or ''
            if id_ not in par and not any(re.search(a, s) for a, _ in MONSTER):
                continue
            q = k.kopia(id_)

            def byt(t, id_=id_):
                for a, b in MONSTER:
                    t = re.sub(a, b, t)
                for a, b in par.get(id_, []):
                    t = t.replace(a, b)
                return t
            ga(q, byt)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
