"""Byt uppgiftsobjekt i en bankfil med exakt samma indrag som originalobjektet (2026-12-07).

bankobjekt.ersatt drar om vissa objekt (t.ex. de som har "  {" men nycklarna på två blanksteg) till ett annat
indrag. Den här varianten läser indraget ur originaltexten, kontrollerar att det återskapar originalet exakt och
skriver det nya objektet på samma sätt. Objekt kan också tas bort (ta_bort).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bankobjekt as B  # noqa: E402


def _dump2(obj, p0, p1):
    rader = json.dumps(obj, ensure_ascii=False, indent=2).split('\n')
    return p0 + rader[0] + '\n' + '\n'.join(p1 + r for r in rader[1:])


def _indrag(text, obj):
    """(indrag för första raden, indrag för resten)."""
    rader = text.split('\n')
    p0 = rader[0][:len(rader[0]) - len(rader[0].lstrip())]
    p1 = rader[1][:len(rader[1]) - len(rader[1].lstrip())][2:]
    if _dump2(obj, p0, p1) != text:
        raise ValueError(f"okänt format för {obj.get('id')}")
    return p0, p1


def _strangar(o, vag=()):
    """Alla strängvärden med sin väg i objektet."""
    if isinstance(o, str):
        yield vag, o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from _strangar(v, vag + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _strangar(v, vag + (i,))


def _byt_strangar(text, gammal, ny):
    """Objekt med eget format (t.ex. arrayer på en rad): byt bara de ändrade strängliteralerna i texten.
    Strukturen måste vara densamma; bara strängvärden får skilja."""
    g, n = dict(_strangar(gammal)), dict(_strangar(ny))
    assert g.keys() == n.keys(), (gammal.get('id'), 'strukturen ändrad')
    for vag in g:
        if g[vag] != n[vag]:
            a, b = json.dumps(g[vag], ensure_ascii=False), json.dumps(n[vag], ensure_ascii=False)
            assert text.count(a) == 1, (gammal.get('id'), vag, text.count(a))
            text = text.replace(a, b)
    assert json.loads(text) == ny, gammal.get('id')
    return text


def ersatt(src, nya, ta_bort=()):
    delar, pos, gjorda = [], 0, set()
    for start, slut, obj in B.spann(src):
        uid = str(obj.get('id'))
        if uid in ta_bort:
            komma = src.rindex(',', 0, start)  # ta bort objektet och kommatecknet före det
            delar.append(src[pos:komma])
            pos = slut
            gjorda.add(uid)
        elif uid in nya:
            text = src[start:slut]
            try:
                p = _indrag(text, obj)
                ny_text = _dump2(nya[uid], *p)
            except ValueError:
                ny_text = _byt_strangar(text, obj, nya[uid])
            delar.append(src[pos:start])
            delar.append(ny_text)
            pos = slut
            gjorda.add(uid)
    delar.append(src[pos:])
    saknas = (set(nya) | set(ta_bort)) - gjorda
    assert not saknas, saknas
    ut = ''.join(delar)
    json.loads(ut[ut.index('['):ut.rindex(']') + 1])
    return ut
