"""A*-labyrinter med kopierat sammanhang (språkgranskning 2026-12-23).

26 uppgifter i astar_varden och astar_sokning hade samma inledning som en annan uppgift med en annan karta (”En
robotdammsugare ska städa hallen.” tre gånger, ”En hund springer genom en hinderbana.” tre gånger …). Det ser
massproducerat ut. Här får de senare kopiorna egna sammanhang. Ord i facit, ledtrådar och alternativ som hör till det gamla
sammanhanget byts samtidigt (”skattkistan” blir ”vraket”). Skriptet visar varje ändrad mening vid torrkörning, så att den
kan läsas. Ledtrådar som byggs i tools/ai_egna_ledtradar.py ändras där. Idempotent; torrkörning utan --skriv.
"""
import json
import os
import re
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'uppgifterai.js')

# id: (gammal mening, ny mening, [(gammalt ord, nytt ord)])
NY = {
    '2.96': ('En räddningsrobot söker igenom ett rasat hus. Den söker med A*.',
             'En gruvrobot letar efter utgången ur en gruva. Den söker med A*.', []),
    '2.109': ('En gräsklipparrobot ska tillbaka till sin station. Den söker vägen med A*.',
              'En självkörande sopbil ska tillbaka till sin station. Den söker vägen med A*.', []),
    '2.110': ('En drönare flyger mellan hyllorna i ett lager. Den söker vägen med A*.',
              'En robot plockar varor i en matbutik efter stängningsdags. Den söker vägen med A*.', []),
    '2.111': ('En spelfigur letar efter en skattkista. Spelet söker med A*.',
              'I ett äventyrsspel letar en pirat efter en skattkista. Spelet söker med A*.', []),
    '2.137': ('En robot ska vattna en planta i ett växthus. Vägen söks med A*.',
              'En robot ska hämta en bok på ett bibliotek. Vägen söks med A*.', [('Plantan', 'Boken'), ('plantan', 'boken')]),
    '2.138': ('En robotbil letar efter en parkeringsplats. Vägen söks med A*.',
              'En ambulans ska fram till sjukhusets entré. Vägen söks med A*.',
              [('Parkeringsplatsen', 'Entrén'), ('parkeringsplatsen', 'entrén')]),
    '2.153': ('En spelfigur letar efter en skattkista. Vägen söks med A*.',
              'En dykare letar efter ett skeppsvrak. Vägen söks med A*.', [('Skattkistan', 'Vraket'), ('skattkistan', 'vraket')]),
    '2.154': ('En servitörsrobot kör till ett bord. Vägen söks med A*.',
              'En leveransrobot kör en pizza till en ytterdörr. Vägen söks med A*.',
              [('Servitörsroboten', 'Leveransroboten'), ('bordet', 'dörren')]),
    '2.155': ('En robotdammsugare ska städa hallen. Vägen söks med A*.',
              'En fönsterputsrobot ska till ett smutsigt fönster. Vägen söks med A*.', []),
    '2.156': ('En hund springer genom en hinderbana. Vägen söks med A*.',
              'En katt letar sig fram till sin matskål i ett möblerat rum. Vägen söks med A*.', []),
    '2.157': ('En robotbil letar efter en parkeringsplats. Vägen söks med A*.',
              'En självkörande taxi ska hämta en kund. Vägen söks med A*.', [('parkeringsplatsen', 'kunden')]),
    '2.158': ('En drönare flyger till lagrets utgång. Vägen söks med A*.',
              'En budcykel tar sig genom stadens gator till ett kontor. Vägen söks med A*.', [('Drönaren', 'Budcykeln')]),
    '2.159': ('En brandrobot kör genom en rökfylld byggnad. Vägen söks med A*.',
              'En snöröjningsrobot kör till skolans entré efter ett snöfall. Vägen söks med A*.', []),
    '2.160': ('En gräsklipparrobot kör till ett hörn av gräsmattan. Vägen söks med A*.',
              'En robot som målar linjer på en fotbollsplan kör till hörnflaggan. Vägen söks med A*.',
              [('Gräsklipparroboten', 'Roboten')]),
    '2.161': ('En tävlingsrobot kör mot mållinjen. Vägen söks med A*.',
              'En app visar en besökare vägen till hissen i ett köpcentrum. Vägen söks med A*.', []),
    '2.162': ('En mus letar efter en ostbit. Vägen söks med A*.',
              'En ekorre letar efter en nöt i en trädgård. Vägen söks med A*.', [('Osten', 'Nöten')]),
    '2.163': ('En truck flyttar en pall till lastkajen. Vägen söks med A*.',
              'En traktor kör till en höbal på en åker. Vägen söks med A*.', [('Trucken', 'Traktorn')]),
    '2.164': ('En lagerrobot ska hämta en låda. Vägen söks med A*.',
              'En robot på en postterminal ska hämta ett paket. Vägen söks med A*.', [('lådan', 'paketet')]),
    '2.165': ('En räddningsrobot letar efter en instängd person. Vägen söks med A*.',
              'En sökhund letar efter en vilsen vandrare i skogen. Vägen söks med A*.', []),
    '2.166': ('En robot ska vattna en planta i ett växthus. Vägen söks med A*.',
              'En robot ska vattna en blomkruka på en takterrass. Vägen söks med A*.', [('plantan', 'blomkrukan')]),
    '2.167': ('En sjukhusrobot kör mediciner till en avdelning. Vägen söks med A*.',
              'En robot på ett hotell kör handdukar till ett rum. Vägen söks med A*.', []),
    '2.168': ('En bagagevagn kör till ett flygplan. Vägen söks med A*.',
              'En färja ska lägga till vid en brygga i skärgården. Vägen söks med A*.',
              [('Flygplanet står', 'Bryggan ligger'), ('Flygplanet', 'Bryggan'), ('flygplanet', 'bryggan')]),
    '2.169': ('En spelfigur letar efter en skattkista. Vägen söks med A*.',
              'I ett spel letar en riddare efter en drake. Vägen söks med A*.',
              [('Spelfiguren', 'Riddaren'), ('skattkistan', 'draken')]),
    '2.170': ('En servitörsrobot kör till ett bord. Vägen söks med A*.',
              'En robot i en fabrik kör reservdelar till en maskin. Vägen söks med A*.', [('bordet', 'maskinen')]),
    '2.171': ('En robotdammsugare ska städa hallen. Vägen söks med A*.',
              'En städrobot i en skolmatsal ska till diskrummet. Vägen söks med A*.', []),
    '2.172': ('En hund springer genom en hinderbana. Vägen söks med A*.',
              'En räv smyger genom en trädgård till ett hönshus. Vägen söks med A*.', [('Hunden', 'Räven')]),
}
FALT = ('t', 'spelIntro', 'fraga', 's', 'ledtrad', 'kgInstruktion')


def text(o):
    return re.sub(r'<svg.*?</svg>', '', o, flags=re.S)


def byt_ord(s, par, visa):
    for gammal, ny in par:
        for m in re.finditer(r'[^.<>]*\b' + gammal + r'\b[^.<>]*', text(s)):
            visa.append(m.group(0).strip())
        s = re.sub(r'\b' + gammal + r'\b', ny, s)
    return s


def andra(u, visa):
    gammal, ny, par = NY[u['id']]
    assert gammal in u['t'] or ny in u['t'], u['id']
    for obj in [u] + u['spelDelar']:
        for f in FALT:
            if isinstance(obj.get(f), str):
                obj[f] = byt_ord(obj[f].replace(gammal, ny), par, visa)
        for a in obj.get('alternativ') or []:
            a['txt'] = byt_ord(a['txt'], par, visa)
            a['kommentar'] = byt_ord(a['kommentar'], par, visa)
    allt = json.dumps(u, ensure_ascii=False)
    assert ny in u['t'] and gammal not in allt, u['id']
    for g, _ in par:
        assert not re.search(r'\b' + g + r'\b', text(allt)), (u['id'], g)


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    U = {u['id']: u for u in bank}
    assert len({v[1] for v in NY.values()}) == len(NY)
    for id_ in NY:
        visa = []
        andra(U[id_], visa)
        if '--visa' in sys.argv:
            for m in dict.fromkeys(visa):
                print(id_, '|', m)
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(NY)} uppgifter. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
