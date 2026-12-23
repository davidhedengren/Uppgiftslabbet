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
              'En geolog letar efter en sällsynt sten i ett stenbrott. Vägen söks med A*.',
              [('Skattkistan', 'Stenen'), ('skattkistan', 'stenen')]),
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
# Omgång 7: samma sak för labyrinter som delade första mening med en BFS- eller DFS-uppgift (1.83–1.90, 1.108) eller
# med en annan A*-uppgift (girig bäst först 2.173–2.188). Bara den första meningen byts; resten av inledningen står kvar.
NY.update({
    '1.87': ('En räddningsrobot letar efter överlevande i ett rasat hus.',
             'En sökrobot letar efter en borttappad mobil i en stor kontorsbyggnad.', []),
    '2.92': ('En mus letar efter osten i en labyrint.', 'En hamster letar efter ett solrosfrö i en labyrint av rör.',
             [('Musen', 'Hamstern'), ('musens', 'hamsterns'), ('Osten', 'Fröet'), ('osten', 'fröet')]),
    '2.93': ('En leveransrobot ska hitta fram till en hylla i ett lager.',
             'En robot på ett apotek ska hämta en förpackning på en hylla.', []),
    # 2.94: ”figuren” med liten bokstav är bilden och står kvar.
    '2.94': ('En figur i ett datorspel ska ta sig till utgången.', 'I ett plattformsspel ska en hjälte ta sig till en portal.',
             [('Figuren', 'Hjälten'), ('Utgången', 'Portalen'), ('utgången', 'portalen')]),
    '2.95': ('En räddningsrobot söker igenom ett rasat hus.', 'En robot letar efter en gasläcka i en fabrik.', []),
    '2.97': ('En gräsklipparrobot ska tillbaka till sin station.', 'En självkörande golfbil ska tillbaka till klubbhuset.',
             [('Gräsklipparen', 'Golfbilen'), ('roboten', 'golfbilen'), ('Stationen', 'Klubbhuset'),
              ('stationen', 'klubbhuset')]),
    '2.98': ('En drönare flyger mellan hyllorna i ett lager.', 'En drönare inspekterar solpaneler på ett stort tak.', []),
    '2.99': ('En spelfigur letar efter en skattkista.', 'I ett mobilspel ska en robot nå en energikristall.',
             [('skattkistan', 'kristallen'), ('skatten', 'kristallen')]),
    '2.100': ('En leveransrobot ska hitta fram till en hylla i ett lager.',
              'En snöskoter ska över ett fält där djup snö drar mer bränsle.', []),
    '2.101': ('En figur i ett datorspel ska ta sig till utgången.',
              'I ett strategispel flyttas en armé över en karta där skog och träsk tar längre tid.', []),
    '2.102': ('En räddningsrobot söker igenom ett rasat hus.',
              'En rullstolsanvändare väljer väg genom en stadsdel där backar och kullersten är jobbiga.', []),
    '2.103': ('En gräsklipparrobot ska tillbaka till sin station.',
              'En robot på en byggarbetsplats ska tillbaka till förrådet.', []),
    '2.112': ('En robotdammsugare letar efter sin laddstation.',
              'En självkörande elbil letar efter en ledig laddstation i ett parkeringshus.', []),
    '2.113': ('En drönare flyger mellan hyllorna i ett lager.',
              'En kajakpaddlare väljer väg mellan öar, där strömt vatten kräver mer kraft.', []),
    '2.114': ('En spelfigur letar efter en skattkista.', 'En budbil kör genom en stad där vissa gator har kö.', []),
    '2.115': ('En robotdammsugare letar efter sin laddstation.',
              'En terrängcyklist väljer väg genom en skog med lera och stenar.', []),
    '2.116': ('En mus letar efter osten i en labyrint.',
              'En orienterare väljer väg genom en skog där tät granskog tar längre tid.', []),
    '2.123': ('En lagerrobot ska hämta en låda.', 'En robot på ett kafé ska hämta en kaffekopp.',
              [('Lådan', 'Koppen'), ('lådan', 'koppen')]),
    '2.126': ('En spelfigur letar efter en skattkista.', 'En arkeolog letar efter en gammal grav på en utgrävningsplats.',
              [('Skattkistan', 'Graven'), ('skattkistan', 'graven')]),
    '2.173': ('En robotbil letar efter en parkeringsplats.', 'En självkörande buss kör till sin hållplats.',
              [('Parkeringsplatsen', 'Hållplatsen'), ('parkeringsplatsen', 'hållplatsen'), ('bilen', 'bussen')]),
    '2.174': ('En drönare flyger till lagrets utgång.', 'En drönare ska landa på ett sjukhustak.',
              [('utgången', 'landningsplatsen')]),
    '2.175': ('En brandrobot kör genom en rökfylld byggnad.', 'En robot letar efter läckor i ett stort vattenrör.',
              [('Brandroboten', 'Roboten')]),
    '2.176': ('En gräsklipparrobot kör till ett hörn av gräsmattan.', 'En skurmaskin kör till ett hörn av en idrottshall.', []),
    '2.177': ('En tävlingsrobot kör mot mållinjen.', 'En självkörande gokart kör mot mållinjen på en bana med hinder.',
              [('Tävlingsroboten', 'Gokarten')]),
    '2.178': ('En mus letar efter en ostbit.', 'En myra letar efter en sockerbit på ett köksgolv.',
              [('Musen', 'Myran'), ('Osten', 'Sockerbiten'), ('osten', 'sockerbiten')]),
    '2.179': ('En truck flyttar en pall till lastkajen.', 'En robot på ett bageri kör en plåt bullar till ugnen.',
              [('Trucken', 'Roboten'), ('Lastkajen', 'Ugnen'), ('lastkajen', 'ugnen')]),
    '2.180': ('En lagerrobot ska hämta en låda.', 'En kranbil ska hämta en container i en hamn.', [('lådan', 'containern')]),
    '2.181': ('En räddningsrobot letar efter en instängd person.', 'En räddningsdrönare letar efter en skadad skidåkare på ett fjäll.',
              [('Räddningsroboten', 'Drönaren'), ('Personen', 'Skidåkaren'), ('personen', 'skidåkaren')]),
    '2.182': ('En robot ska vattna en planta i ett växthus.', 'En robot ska plocka jordgubbar på en åker.',
              [('plantan', 'jordgubbarna')]),
    '2.183': ('En sjukhusrobot kör mediciner till en avdelning.', 'En robot på ett äldreboende kör ut posten till ett rum.',
              [('Sjukhusroboten', 'Roboten'), ('avdelningen', 'rummet')]),
    '2.184': ('En bagagevagn kör till ett flygplan.', 'En robot på en tågstation kör bagage till ett tåg.',
              [('flygplanet', 'tåget')]),
    '2.185': ('En spelfigur letar efter en skattkista.', 'En sjöräddningsbåt letar efter en kapsejsad segelbåt.',
              [('Spelfiguren', 'Båten'), ('skattkistan', 'segelbåten')]),
    '2.186': ('En servitörsrobot kör till ett bord.', 'En robot i en sporthall kör ut bollar till en plan.',
              [('bordet', 'planen')]),
    '2.187': ('En robotdammsugare ska städa hallen.', 'En poolrobot rengör botten av en simbassäng.',
              [('Dammsugaren', 'Poolroboten')]),
    '2.188': ('En hund springer genom en hinderbana.', 'En kanin letar efter en morot i en kaninhage.',
              [('hunden', 'kaninen')]),
})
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
    print(f'{len(NY)} labyrinter. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
