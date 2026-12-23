"""Kö och stack 1.77–1.82 och prioritetsköerna 2.88–2.91: sammanhanget säger kunder, lådor, sidor … men stegen och frågorna sa ”nod” (språkgranskning
2026-12-23). En kund vid en kassa är ingen nod. Här får varje uppgift sitt eget ord i uppgiften, delkorten, facit,
ledtrådarna, alternativen och rättSvar. 1.78 talar om ändringar i stället för steg, så att ordet inte krockar med ”Sedan
görs följande steg”. Ledtrådarna står i tools/ai_egna_ledtradar.py. Idempotent; torrkörning utan --skriv.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, '..', '..', 'uppgifterai.js')

# id: (en/ett, obestämd, bestämd, plural bestämd)
ORD = {
    '1.77': ('en', 'utskrift', 'utskriften', 'utskrifterna'),
    '1.78': ('en', 'ändring', 'ändringen', 'ändringarna'),
    '1.79': ('en', 'kund', 'kunden', 'kunderna'),
    '1.80': ('en', 'låda', 'lådan', 'lådorna'),
    '1.81': ('ett', 'meddelande', 'meddelandet', 'meddelandena'),
    '1.82': ('en', 'sida', 'sidan', 'sidorna'),
    '2.88': ('en', 'beställning', 'beställningen', 'beställningarna'),
    '2.89': ('en', 'patient', 'patienten', 'patienterna'),
    '2.90': ('ett', 'batteri', 'batteriet', 'batterierna'),
    '2.91': ('en', 'patient', 'patienten', 'patienterna'),
}
EXTRA = {
    '1.78': [('Ångra-stegen i ett ritprogram sparas i en stack.', 'Ändringarna i ett ritprogram sparas i en stack, så att de kan ångras.')],
}


def byt(text, art, obest, best, plur):
    neutr = art == 'ett'
    den = 'det' if neutr else 'den'
    Den = den.capitalize()
    vilken = 'Vilket' if neutr else 'Vilken'
    par = [
        ('Den översta noden', f'{Den} översta {best}'), ('Den nod som', f'{Den} {obest} som'),
        ('den nod som', f'{den} {obest} som'),
        ('den äldsta noden', f'{den} äldsta {best}'), ('den senast inlagda noden', f'{den} senast inlagda {best}'),
        ('Vilken nod', f'{vilken} {obest}'), ('ta ut en nod', f'ta ut {art} {obest}'),
        ('Noderna', plur.capitalize()), ('noderna', plur),
        ('Noden ', best.capitalize() + ' '), ('noden', best),
    ]
    for gammal, ny in par:
        text = text.replace(gammal, ny)
    assert not re.search(r'\bnod(en|er|erna)?\b', text, re.I), text[:200]
    return text


def andra(u):
    art, obest, best, plur = ORD[u['id']]
    for gammal, ny in EXTRA.get(u['id'], []):
        traff = False
        for obj in [u] + u['spelDelar']:
            for f in ('t', 'spelIntro', 'ledtrad'):
                if gammal in (obj.get(f) or ''):
                    obj[f] = obj[f].replace(gammal, ny)
                    traff = True
        assert traff or ny in u['t'], (u['id'], gammal)
    for obj in [u] + u['spelDelar']:
        for f in ('t', 'spelIntro', 'fraga', 's', 'ledtrad', 'kgInstruktion'):
            if isinstance(obj.get(f), str):
                obj[f] = byt(obj[f], art, obest, best, plur)
        if isinstance(obj.get('rättSvar'), str):
            obj['rättSvar'] = byt(obj['rättSvar'], art, obest, best, plur)
        elif isinstance(obj.get('rättSvar'), list):
            obj['rättSvar'] = [byt(x, art, obest, best, plur) if isinstance(x, str) else x for x in obj['rättSvar']]
        for a in obj.get('alternativ') or []:
            a['txt'] = byt(a['txt'], art, obest, best, plur)
            a['kommentar'] = byt(a['kommentar'], art, obest, best, plur)


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    U = {u['id']: u for u in bank}
    for id_ in ORD:
        andra(U[id_])
        d = [x for x in U[id_]['spelDelar'] if x.get('alternativ')]
        for x in d:
            assert x['rättSvar'] in [a['txt'] for a in x['alternativ']], id_
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(ORD)} uppgifter. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
