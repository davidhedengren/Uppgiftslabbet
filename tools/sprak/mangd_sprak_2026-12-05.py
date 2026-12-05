"""Språkkontroll av mängdträningsuppgifterna 2026-12-04/05 (tillagd = ”mängdträning 2026-12-04”).

Användarens fråga 2026-12-05: ”gör du alla kontroller med figurer, språk osv i de nya uppgifterna också?”
Körningen av tools/sprak/konstigt.py och kvar.py och en genomläsning mot stilguiden i
agent/SPRAKOMSKRIVNING_INSTRUKTION.md gav följande, som rättas här:

1. ”Svara i X.” i kgInstruktion fast kortet har svarEnhet. Kunskapsgymmet visar redan ”Svara i X” vid
   svarsrutan, så raden dubbleras. Den tas bort. ”… med två decimaler” blir ”Avrunda till två decimaler.” och
   ”Ange tecken: negativt om temperaturen sjunker.” blir ”En temperatur som sjunker har negativ ändringstakt.”
   Kort utan svarEnhet (gradsvar) behåller ”Svara i grader.”, eftersom inget visas vid rutan då.
2. Ändringar i uppgiftstexten (TEXT nedan): ”En elev” får ett namn, ”digitalt verktyg” heter GeoGebra,
   ”från vila” heter ”från stillastående” (fysik) och en metodanvisning i frågan (2.773) tas bort.

Skriptet ändrar bara strängar inom respektive uppgifts JSON-objekt och stoppar om en sträng inte finns exakt en gång.
    python tools/sprak/mangd_sprak_2026-12-05.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
MARK = 'mängdträning 2026-12-04'
BANKER = ['uppgifter.js', 'uppgifter2.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js']

# (bank, id, gammal text, ny text) i uppgiftstexten t
TEXT = [
    ('uppgifter2.js', '2.637', 'En elev för handen', 'Sara för handen'),
    ('uppgifter2.js', '2.640', 'En elev filmar', 'Oskar filmar'),
    ('uppgifter2.js', '3.615', 'startar från vila', 'startar från stillastående'),
    ('uppgifter2.js', '3.619', 'startar från vila', 'startar från stillastående'),
    ('uppgiftermatf1.js', '3.365', 'En elev beräknar', 'Leo beräknar'),
    ('uppgiftermatf1.js', '3.379', 'Använd ett digitalt verktyg.', 'Använd GeoGebra.'),
    ('uppgiftermatf1.js', '3.380', 'Använd ett digitalt verktyg.', 'Använd GeoGebra.'),
    ('uppgiftermato1.js', '2.1295', 'En elev räknar', 'Nora räknar'),
    ('uppgiftermato1.js', '2.1299', 'En elev ska bestämma', 'Hugo ska bestämma'),
    ('uppgiftermato1.js', '2.1304', 'med ett digitalt verktyg', 'med GeoGebra'),
    ('uppgiftermato1.js', '2.1306', 'med ett digitalt verktyg', 'med GeoGebra'),
    ('uppgiftermato1.js', '2.1307', 'Ett digitalt verktyg ger', 'GeoGebra ger'),
    ('uppgiftermato2.js', '2.773', ' Sätt in \\(x=0^\\circ\\) i båda uttrycken och jämför.', ''),
]


def ny_kg(kg):
    k = kg.replace('Ange tecken: negativt om temperaturen sjunker.', 'En temperatur som sjunker har negativ ändringstakt.')
    k = re.sub(r'Svara i [^.]*? med (en|två|tre) decimal(?:er)?\.', lambda m: f'Avrunda till {m.group(1)} decimal'
               + ('er' if m.group(1) != 'en' else '') + '.', k)
    k = re.sub(r'Svara i [^.]*\.', '', k)
    return re.sub(r'\s+', ' ', k).strip() or None


def spann(src):
    dec = json.JSONDecoder()
    i = src.index('[') + 1
    ut = []
    while True:
        while src[i] in ' \n\r\t,':
            i += 1
        if src[i] == ']':
            return ut
        obj, e = dec.raw_decode(src, i)
        ut.append((i, e, obj))
        i = e


def byt_i_objekt(src, s, e, gammal, ny):
    obj = src[s:e]
    assert obj.count(gammal) == 1, (gammal, obj.count(gammal))
    return src[:s] + obj.replace(gammal, ny) + src[e:]


def main():
    skriv = '--skriv' in sys.argv
    totalt = 0
    for fil in BANKER:
        p = ROT / fil
        src = p.open(encoding='utf-8', newline='').read()
        andr = []  # (start, slut, gammal, ny) i JSON-kodad form
        for s, e, q in spann(src):
            if q.get('tillagd') != MARK:
                continue
            for b, id_, g, n in TEXT:
                if b == fil and id_ == q['id']:
                    assert g in q['t'], (id_, g)
                    andr.append((s, e, json.dumps(g, ensure_ascii=False)[1:-1], json.dumps(n, ensure_ascii=False)[1:-1], id_))
            kg = q.get('kgInstruktion')
            if kg and 'Svara i' in kg and q.get('svarEnhet') and any(q['svarEnhet'] if isinstance(q['svarEnhet'], list) else [1]):
                n = ny_kg(kg)
                gam = '"kgInstruktion": ' + json.dumps(kg, ensure_ascii=False)
                obj = src[s:e]
                assert obj.count(gam) == 1, q['id']
                if n is None:  # ta bort hela raden
                    m = re.search(r',\n[ \t]*' + re.escape(gam) + r'(?=[,\n])', obj)
                    assert m, q['id']
                    andr.append((s, e, m.group(0), '', q['id']))
                else:
                    andr.append((s, e, gam, '"kgInstruktion": ' + json.dumps(n, ensure_ascii=False), q['id']))
                print(f'{fil} {q["id"]}: {kg!r} -> {n!r}')
        for s, e, g, n, id_ in sorted(andr, key=lambda x: x[0], reverse=True):
            src = byt_i_objekt(src, s, e, g, n)
            totalt += 1
        data = json.loads(src[src.index('['):src.rindex(']') + 1])
        for b, id_, g, n in TEXT:
            if b == fil:
                q = next(x for x in data if x['id'] == id_)
                assert g not in q['t'] and (not n or n in q['t']), id_
        if skriv:
            p.open('w', encoding='utf-8', newline='').write(src)
    print('ändringar:', totalt, '(skrivet)' if skriv else '(torrkörning)')


if __name__ == '__main__':
    main()
