r"""Kvalitetslyft fas 5, Ma2c: linjara_representationer, tredje delen 1.1529–1.1560 (32 uppgifter, 28 ändrade,
2026-12-21).

Serien har redan rubriker med formler, kontroller och flerval med kommentarer. Här ändras bara:
- ⇒-kedjor och rader med \qquad delas i en rad per steg;
- mallrubriker (”Formeln”, ”Lös ekvationen”, ”Sätt in värdena”, ”Läs av två punkter”) och ensamma ”Kontroll”
  säger vad som görs eller kontrolleras;
- ledtrådar där formler stod som vanlig text (”Sätt in t = 2 i formeln.”) skrivs som matematik;
- 1.1540 och 1.1554 använder namn i stället för ”hon”.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-linjara-representationer-c-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'linjara_representationer'
MATTE = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
PIL = re.compile(r'\s*(?:\\quad)?\s*\\Rightarrow\s*(?:\\quad)?\s*')

# Rader som får ett mellanled när de delas.
DELA = {
    r'\frac{11-a}{2}=\frac{2a-10}{4}\quad\Rightarrow\quad 22-2a=2a-10\quad\Rightarrow\quad a=8':
        [r'\frac{11-a}{2}=\frac{2a-10}{4}', r'22-2a=2a-10', r'32=4a', r'a=8'],
    r'-0{,}5x=-2\quad\Rightarrow\quad x=4': [r'-0{,}5x=-2', r'x=\frac{-2}{-0{,}5}=4'],
}


def dela_rad(m):
    r"""En ⇒-kedja eller en rad med \qquad blir en formelrad per steg."""
    inre = m[1]
    if inre in DELA:
        return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in DELA[inre])
    if not re.search(r'\\Rightarrow|\\qquad|\\quad', inre):
        return m[0]
    delar = []
    for bit in PIL.split(inre):
        delar += [x.strip() for x in re.split(r',\s*\\qquad\s*|,\s*\\quad\s*', bit)]
    assert all(delar), inre
    return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in delar)


RUBRIK = {
    '1.1532': ('Formeln', r'Sätt in \(k=-1{,}5\) och \(m=25\), med \(t\) i stället för \(x\)'),
    '1.1533': (r'Tolka \(k\)', r'Talet framför \(x\) är ändringen för varje mil'),
    '1.1540': ('Läs av två punkter', 'Grafen börjar på 60 km och når 0 km efter 4 timmar'),
    '1.1544': ('Lös ekvationen', r'Addera \(1{,}5x\) till båda leden och dela med 1,5'),
    '1.1548': ('Sätt in värdena', r'Sätt in \(x=0\), \(x=1\) och \(x=2\)'),
    '1.1559': ('Lös ekvationen', r'Multiplicera båda leden med 4 och samla \(a\)-termerna'),
    '1.1560': ('Avståndet från Jönköping', r'Sätt in \(t=1{,}2\) i bilens formel'),
}

# En ensam rubrik ”Kontroll” säger inte vad som kontrolleras (facitgranskning 2026-10-25).
KONTROLL = {
    '1.1542': r'Kontroll med punkten \((7,\ -20)\)',
    '1.1551': r'Kontroll: båda abonnemangen kostar 200 kr vid 100 minuter',
    '1.1552': r'Kontroll: båda tunnorna har 12 liter efter 9 minuter',
    '1.1557': r'Kontroll: båda har sparat 1 300 kr efter 6 månader',
    '1.1559': r'Kontroll med \(a=8\): samma lutning på båda sträckorna',
}

# Ledtrådar: (en bit av den gamla texten som skydd, ny text).
LT = {
    '1.1529': ('x = 0', r'Hur mycket ökar \(y\) för varje steg i \(x\)? Vilket \(y\)-värde hör till \(x=0\)?'),
    '1.1530': ('Stegen i x', r'Stegen i \(x\) är 2, inte 1. Hur mycket ändras \(y\) för varje steg på 1?'),
    '1.1533': ('framför x', r'Talet 0,6 står framför \(x\). Vad händer med \(y\) när \(x\) ökar med 1?'),
    '1.1534': ('t = 2', r'Sätt in \(t=2\) i formeln.'),
    '1.1535': ('x = −2', r'Leta upp punkten på linjen rakt ovanför \(x=-2\) och läs av dess \(y\)-värde.'),
    '1.1536': ('y-axeln', r'Var skär linjen \(y\)-axeln? Hur många steg uppåt går den för varje steg åt höger?'),
    '1.1537': ('y-axeln', r'Lutar linjen uppåt eller nedåt? Var skär den \(y\)-axeln?'),
    '1.1538': ('x = 0', r'Hur mycket ökar \(y\) för varje steg i \(x\)? Börja från \(x=0\).'),
    '1.1541': ('x = 0', r'Tabellen börjar inte på \(x=0\). Räkna ut \(k\) först och sätt sedan in en punkt.'),
    '1.1542': ('Stegen i x', r'Stegen i \(x\) är 3. Hur mycket ändras \(y\) för varje steg på 1?'),
    '1.1543': ('efter t minuter', r'Skriv först en formel för höjden efter \(t\) minuter.'),
    '1.1544': ('har y', r'Vilket värde har \(y\) när sjön är på normal nivå?'),
    '1.1545': ('y-axeln', r'Var skär linjen \(y\)-axeln? Följ linjen åt höger till nästa ställe där den går exakt '
                         r'genom ett rutkryss.'),
    '1.1548': ('x = 0', r'Börja med \(x=0\). Hur ändras \(y\) för varje steg i \(x\)?'),
    '1.1550': ('y = 2', r'Var har linjen \(y=2\)? Ligger linjen högre till vänster eller till höger om den punkten?'),
}

# Namn i stället för ”hon” (1.1540 och 1.1554).
TEXT = {
    '1.1540': {
        't': [('En cyklist cyklar mot ett mål. Grafen visar hur många km hon har kvar',
               'Elsa cyklar mot ett mål. Grafen visar hur många km Elsa har kvar'),
              ('Hur många km cyklar hon varje timme?', 'Hur många km cyklar Elsa varje timme?')],
        's': [('Hon cyklar 15 km varje timme.', 'Elsa cyklar 15 km varje timme.')],
    },
    '1.1554': {'t': [('Hur många km körde hon?', 'Hur många km körde Sara?')]},
}


def byt(text, par, uid):
    for gammal, ny in par:
        assert text.count(gammal) == 1, (uid, gammal)
        text = text.replace(gammal, ny)
    return text


def andra(uid):
    def fn(g):
        ut = {}
        s = MATTE.sub(dela_rad, g['s'])
        if uid in RUBRIK:
            gammal, ny = RUBRIK[uid]
            nyckel = f'<p class="facit-rubrik">{gammal}</p>'
            assert s.count(nyckel) == 1, uid
            s = s.replace(nyckel, f'<p class="facit-rubrik">{ny}</p>')
        if uid in KONTROLL:
            nyckel = '<p class="facit-rubrik">Kontroll</p>'
            assert s.count(nyckel) == 1, uid
            s = s.replace(nyckel, f'<p class="facit-rubrik">{KONTROLL[uid]}</p>')
        if 's' in TEXT.get(uid, {}):
            s = byt(s, TEXT[uid]['s'], uid)
        assert not re.search(r'\\Rightarrow|\\qquad', s), uid
        if s != g['s']:
            ut['s'] = s
        if 't' in TEXT.get(uid, {}):
            ut['t'] = byt(g['t'], TEXT[uid]['t'], uid)
        if uid in LT:
            skydd, ny = LT[uid]
            assert skydd in g['ledtrad'] and r'\(' not in g['ledtrad'], (uid, g['ledtrad'])
            ut['ledtrad'] = f'<p>{ny}</p>'
        assert ut, uid
        return ut
    return fn


# 1.1531, 1.1539, 1.1546 och 1.1547 var redan bra.
ANDRINGAR = {f'1.{n}': andra(f'1.{n}') for n in range(1529, 1561)
             if f'1.{n}' not in ('1.1531', '1.1539', '1.1546', '1.1547')}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
