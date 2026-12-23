# Omgång 69: "respektive hiss", "respektive punkt" blir "varje hiss", "varje punkt".
# "respektive" mellan två led ("35° respektive 43°", "växande respektive avtagande") är kvar.
# Svarsalternativen i ett kort slutar antingen alla med punkt eller alla utan.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'rättSvar')
NAMN = ('serie hiss bils delsträcka läge punkt massa spänning krafts bild våg passage stjärna system '
        'vilosystem produkt visare modell situation grupp sak tabell steglängd resurs målfunktion aktivitet diagonal '
        'kolumn term kvadrant intervall gräns').split()
FORE = [
    ('för varje steg i \\(x\\)-led i respektive tabell?', 'i varje tabell när \\(x\\) ökar med 1?'),
    ('i respektive fall', 'i vart och ett av fallen'),
    ('respektive hiss acceleration under dess inledande fartökning', 'accelerationen för varje hiss när den ökar farten i början'),
    ('större än respektive gräns, som inte ingår', 'större än gränsen, som inte ingår'),
    ('vid sin respektive gräns', 'vid sin gräns'),
    ('för just respektive delsträcka', 'för just den delsträckan'),
    ('säga respektive sak', 'säga var och en av sakerna'),
]
MONSTER = re.compile(r'\brespektive (?=(?:' + '|'.join(NAMN) + r')\b)')


def ny(s):
    for a, b in FORE:
        s = s.replace(a, b)
    return MONSTER.sub('varje ', s)


def utan_taggar(s):
    return re.sub(r'<[^>]+>', '', s).strip()


def punkter(o, visa):
    alt = [a for a in o.get('alternativ') or [] if isinstance(a, dict)]
    slut = [utan_taggar(a.get('txt') or '').endswith(('.', '!', '?')) for a in alt]
    if any(slut) and not all(slut):
        for a in alt:
            gammal = a['txt']
            n = re.sub(r'\.((?:</[^>]+>)*\s*)$', r'\1', gammal)
            if n != gammal:
                visa('txt', gammal, n)
                a['txt'] = n
                if o.get('rättSvar') == gammal:
                    o['rättSvar'] = n


def ga(o, visa):
    punkter(o, visa)
    for f in FALT:
        if isinstance(o.get(f), str):
            n = ny(o[f])
            if n != o[f]:
                visa(f, o[f], n)
                o[f] = n
    for a in ('alternativ', 'spelDelar'):
        for d in o.get(a) or []:
            if isinstance(d, dict):
                ga(d, visa)


def main(skriv, ex):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)

            def visa(f, a, b):
                if ex:
                    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
                    print(kurs, uid, f, '|', re.sub(r'<[^>]+>', '/', b[max(0, i - 60):i + 70]).replace('\n', ' '))
            ga(q, visa)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
