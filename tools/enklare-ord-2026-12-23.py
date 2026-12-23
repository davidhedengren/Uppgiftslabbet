# Omgång 68: enklare ord. "befinner sig" blir "är", "ligger" eller "finns", "utgör" blir "är",
# "avser" blir "gäller". Formler, figurer och fältet typ ändras inte.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'rättSvar')
DELA = re.compile(r'(<svg[\s\S]*?</svg>|<[^>]*>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])')
KORT = {
    ('fy1', '4.148'): [('befinner sig i en cirkulär bana', 'går i en cirkulär bana')],
    ('fy1', '8.491'): [('En elektron och en proton befinner sig var för sig', 'En elektron och en proton placeras var för sig')],
    ('fy1', '3.105'): [('accelerationens tecken och om huruvida den är konstant?', 'accelerationens tecken? Är accelerationen konstant?')],
    ('fy1', '9.525'): [('utgörs av kvarkarnas', 'kommer från kvarkarnas')],
    ('fy1', '2.377'): [('utgörs av slutna', 'är slutna')],
    ('fy1', '5.108'): [('Vilken startpunkt avser den givna rörelseenergin?', 'I vilken punkt gäller den givna rörelseenergin?')],
    ('fy1', '9.213'): [('Nukleon avser kärnpartiklarna proton och neutron.', 'Nukleon är ett gemensamt namn på proton och neutron.')],
    ('fy1', '2.76'): [('Milli avser gram.', 'Milli hör till gram.')],
    ('fy1', '3.52'): [('befinner sig mottagaren', 'står mottagaren')],
    ('fy1', '4.610'): [('En låda befinner sig på ett plan', 'En låda ligger på ett plan')],
    ('fy1', '4.351'): [('befinner sig utanför', 'finns utanför')],
    ('fy1', '8.696'): [('resistansen utgör resistorn', 'resistansen har resistorn')],
    ('fy2', '3.65'): [('Vilket fält befinner sig varje ledare i?', 'I vilket fält ligger varje ledare?')],
    ('ma1', '0.69'): [('Vilken helhet avser bråket två tredjedelar?', 'Två tredjedelar av vad?')],
    ('ma1', '0.108'): [('Vilken helhet avser båda de använda andelarna?', 'Vilken helhet är båda de använda andelarna delar av?')],
    ('ma1', '0.137'): [('Vilken mängd avser en tredjedel i det andra steget?', 'Vad ska du ta en tredjedel av i det andra steget?')],
    ('fy2', '4.403'): [('Avståndet avser alltså inte någon vattenkant.', 'Avståndet räknas från lodlinjen genom ögonen, inte från vattenkanten.')],
    ('fy2', '3.64'): [('Vilket fält befinner sig varje ledare i?', 'I vilket fält ligger varje ledare?')],
    ('fy2', '5.45'): [('befinner sig 340', 'ligger 340')],
    ('fy2', '6.15'): [('befinner sig 8,6', 'ligger 8,6')],
    ('ma1', '0.1073'): [('Hur stor andel av jordens massa utgör alla människor tillsammans?', 'Hur stor andel av jordens massa är människornas massa tillsammans?')],
    ('mato1', '2.678'): [('om huruvida funktionen växer eller avtar?', 'om funktionen? Växer den eller avtar den?')],
    ('mato2', '2.561'): [('arean, samt den', 'arean, och den')],
    ('mato2', '4.29'): [(', samt bestäm dess absolutbelopp.', '. Bestäm också talets absolutbelopp.')],
}
UNDANTAG = {('fy2', '6.52')}   # "Låt skillnaden avse …"
FINNS = re.compile(r'((?:[Ee]lektron|[Pp]roton|[Oo]ljedroppar|elektriska fält|Den) )befinner sig(?= i (?:ett|fältet|samma))')
ORD = [('befinner sig', 'är'), ('befinna sig', 'vara'), ('utgörs av', 'är'), ('utgöra', 'vara'), ('utgör', 'är'),
       ('avser', 'gäller')]


def ny(s, nyckel):
    for a, b in KORT.get(nyckel, []):
        s = s.replace(a, b)
    ut = []
    for bit in DELA.split(s):
        if bit and not bit.startswith(('<', '\\(', '\\[')):
            bit = FINNS.sub(r'\1finns', bit)
            for a, b in ORD:
                bit = re.sub(r'\b' + a + r'\b', b, bit)
        ut.append(bit or '')
    return ''.join(ut)


def ga(o, nyckel, visa):
    for f in FALT:
        if isinstance(o.get(f), str):
            n = ny(o[f], nyckel)
            if n != o[f]:
                visa(f, o[f], n)
                o[f] = n
    for a in ('alternativ', 'spelDelar'):
        for d in o.get(a) or []:
            if isinstance(d, dict):
                ga(d, nyckel, visa)


def main(skriv, ex):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            if (kurs, uid) in UNDANTAG:
                continue
            q = k.kopia(uid)

            def visa(f, a, b):
                if ex:
                    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
                    print(kurs, uid, f, '|', re.sub(r'<[^>]+>', '/', b[max(0, i - 45):i + 60]).replace('\n', ' '))
            ga(q, (kurs, uid), visa)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
