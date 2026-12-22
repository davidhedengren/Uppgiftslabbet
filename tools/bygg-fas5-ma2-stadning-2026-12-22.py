r"""Kvalitetslyft fas 4 och 5, Ma2: sista städningen efter genomgången av alla områden (2026-12-22).

Efter fas 5 i hela `uppgifterma2.js` söktes banken igenom efter ord och tecken som facitmallen inte använder.
Kvar fanns ”alltså” i 26 facit, som här byts mot en formulering som passar meningen (”det vill säga”, ”så”,
”därför” eller ingenting). Varje ersättning är granskad för hand i sitt sammanhang. ⇒ i `sats_bevis` står kvar,
eftersom det är implikationstecknet som tränas där.

Felvalen i 5.185 och 5.188 (samhällsvetenskapsprogrammet) saknade kommentarer och får egna.

Svar, rättSvar och uppgiftstexter ändras inte.

Kör: python3 tools/bygg-fas5-ma2-stadning-2026-12-22.py [--skriv]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import span  # noqa: E402

FIL = Path(__file__).parent.parent / 'uppgifterma2.js'

# (id, gammal text, ny text). Varje gammal text ska finnas i uppgiftens facit (huvudfacit och delkort).
ALLTSA = [
    ('1.12', 'minskar från 9 till 5, alltså med 4.', 'minskar från 9 till 5, det vill säga med 4.'),
    ('1.55', 'minskar \\(y\\) med 3, alltså med 1,5 per steg.', 'minskar \\(y\\) med 3, det vill säga med 1,5 per steg.'),
    ('1.58', 'blir \\(x\\) negativt. Alltså måste \\(k\\lt1{,}4\\).', 'blir \\(x\\) negativt. Därför måste \\(k\\lt1{,}4\\).'),
    ('1.61', '\\(3x-3y=9\\), alltså \\(y=x+4\\)', '\\(3x-3y=9\\), det vill säga \\(y=x+4\\)'),
    ('1.62', 'De är alltså parallella.', 'De är därför parallella.'),
    ('1.102', 'så \\(y=m\\). Alltså är \\(m=7\\).', 'så \\(y=m\\). Därför är \\(m=7\\).'),
    ('1.129', 'i \\((0,1)\\), alltså \\(m=1\\).', 'i \\((0,1)\\), så \\(m=1\\).'),
    ('1.149', 'dubbelt så stor, alltså om \\(a=2\\cdot2=4\\).', 'dubbelt så stor, det vill säga om \\(a=2\\cdot2=4\\).'),
    ('1.153', 'Elias skrev \\(11-4\\), alltså utan att byta tecken', 'Elias skrev \\(11-4\\) utan att byta tecken'),
    ('1.178', '\\(y=21\\), alltså \\((10,\\ 21)\\)', '\\(y=21\\), det vill säga \\((10,\\ 21)\\)'),
    ('1.227', 'ligger alltså inte på linjen', 'ligger därför inte på linjen'),
    ('1.228', 'och är alltså parallella.', 'och är därför parallella.'),
    ('1.230', 'blir \\(x\\) negativt. Alltså måste \\(a\\gt-0{,}5\\).', 'blir \\(x\\) negativt. Därför måste \\(a\\gt-0{,}5\\).'),
    ('1.265', 'Funktionen är alltså \\(f(x)=4x+m\\).', 'Funktionen är därför \\(f(x)=4x+m\\).'),
    ('1.329', '\\(b=5\\), alltså \\(y=-x+5\\).', '\\(b=5\\), det vill säga \\(y=-x+5\\).'),
    ('1.342', 'Brantare linjer, alltså större \\(a\\),', 'Brantare linjer, det vill säga större \\(a\\),'),
    ('1.342', '\\(2+3a\\gt0\\), alltså \\(a\\gt-\\frac23\\).', '\\(2+3a\\gt0\\), så \\(a\\gt-\\frac23\\).'),
    ('1.342', '\\(12a-2\\gt0\\), alltså \\(a\\gt\\frac16\\).', '\\(12a-2\\gt0\\), så \\(a\\gt\\frac16\\).'),
    ('1.342', '\\(a\\gt\\frac16\\), alltså \\(g=\\frac16', '\\(a\\gt\\frac16\\), det vill säga \\(g=\\frac16'),
    ('2.103', '\\(c^2=16\\), alltså \\(c=4\\)', '\\(c^2=16\\), så \\(c=4\\)'),
    ('2.569', 'cm², alltså \\(x^2+3x\\) cm².', 'cm², det vill säga \\(x^2+3x\\) cm².'),
    ('1.711', 'Linjen skär alltså \\(y\\)-axeln', 'Linjen skär därför \\(y\\)-axeln'),
    ('6.04', 'hjul för många, alltså 8 trehjulingar.', 'hjul för många, så det finns 8 trehjulingar.'),
    ('1.1054', '\\((3,0)\\), alltså 2 steg nedåt per steg.', '\\((3,0)\\), det vill säga 2 steg nedåt per steg.'),
    ('2.1013', 'Lösningarna blir alltså \\(x=4\\pm3\\).', 'Lösningarna blir därför \\(x=4\\pm3\\).'),
    ('1.1150', '1,25 timmar, alltså klockan 09.15', '1,25 timmar, det vill säga klockan 09.15'),
    ('1.1176', 'Ekvationen har alltså lösningen', 'Ekvationen har därför lösningen'),
    ('1.1181', 'skär \\(x\\)-axeln, alltså där \\(y=0\\)', 'skär \\(x\\)-axeln, det vill säga där \\(y=0\\)'),
    ('1.1234', 'De är alltså parallella eller sammanfaller.', 'De är därför parallella eller sammanfaller.'),
]

KOMMENTARER = {
    '5.185': {
        'Både antalet och andelen som cyklar är högre bland de svarande i Väster.':
            'Antalet är högre i Väster, men andelen är 120/600 = 20 % där och 90/300 = 30 % i Öster.',
        'Dubbelt så stor andel av de svarande cyklar i Öster som i Väster.':
            'Andelarna är 30 % och 20 %. Det är 1,5 gånger så stor andel, inte dubbelt så stor.',
        'Tabellen visar att exakt 25 % av de svarande cyklar.':
            'Totalt cyklar 210 av 900 svarande, cirka 23 %. Andelen är 20 % i Väster och 30 % i Öster.',
    },
    '5.188': {
        'En fjärdedel.': 'Med en fjärdedel långa blir medellängden 12 · 0,75 + 30 · 0,25 = 16,5 minuter, inte 18.',
        'Hälften.': 'Med hälften långa blir medellängden (12 + 30)/2 = 21 minuter, inte 18.',
        'Två tredjedelar.': 'Med två tredjedelar långa blir medellängden 12/3 + 30 · 2/3 = 24 minuter, inte 18.',
    },
}


def facitfalt(q):
    yield q, 's'
    for d in q.get('spelDelar', []):
        if 's' in d:
            yield d, 's'


def andra(q):
    q = json.loads(json.dumps(q))
    for uid, gammal, ny in ALLTSA:
        if uid != q['id']:
            continue
        traff = 0
        for obj, k in facitfalt(q):
            traff += obj[k].count(gammal)
            obj[k] = obj[k].replace(gammal, ny)
        assert traff >= 1, (uid, gammal)
    for txt, kommentar in KOMMENTARER.get(q['id'], {}).items():
        alt = [a for a in q['alternativ'] if a['txt'] == txt]
        assert len(alt) == 1 and not alt[0]['ratt'] and not alt[0].get('kommentar'), (q['id'], txt)
        alt[0]['kommentar'] = kommentar
    return q


def skriv_objekt(src, uid, q):
    """Byt objektet i bankfilen och behåll dess format (samma logik som `kor` i fas5_hjalp)."""
    a, b, kompakt = span(src, uid, med_form=True)
    if kompakt:
        return src[:a] + json.dumps(q, ensure_ascii=False, separators=(',', ':')) + src[b:]
    rad = src[src.rfind('\n', 0, a) + 1:a]
    indrag = rad[:len(rad) - len(rad.lstrip())]
    if '\n' not in src[a:b] and rad.strip():
        return src[:a] + json.dumps(q, ensure_ascii=False) + src[b:]
    return src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]


def main(skriv):
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    ids = list(dict.fromkeys([x[0] for x in ALLTSA] + list(KOMMENTARER)))
    for uid in ids:
        src = skriv_objekt(src, uid, andra(finns[uid]))
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in ids:
            assert q0 == q1, q0['id']
        else:
            for k in ('t', 'rättSvar', 'svarstyp'):
                assert q0.get(k) == q1.get(k), (q0['id'], k)
    print(f'{len(ids)} uppgifter ändrade')
    if skriv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
