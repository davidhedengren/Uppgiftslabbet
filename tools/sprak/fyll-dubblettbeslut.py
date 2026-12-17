"""Fyll i kolumnen Beslut i granskning/2026-12-16/fas5/ma3c-dubbletter.md med det som gjordes (2026-12-17).

Läraren svarade ”kör dina förslag”. Skriptet jämför banken nu med banken när listan byggdes (UL 754eaf61) och
skriver för varje kort som ändrades vad som hände. Kort som står kvar enligt förslaget får ”ok”.
Användning: python -X utf8 tools/sprak/fyll-dubblettbeslut.py [--skriv]
"""
import json, os, re, subprocess, sys
HÄR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.dirname(os.path.dirname(HÄR))
LISTA = os.path.join(ROT, 'granskning', '2026-12-16', 'fas5', 'ma3c-dubbletter.md')
BAS = '754eaf61'


def bank(src):
    src = src.replace('\r\n', '\n')
    return {q['id']: q for q in json.loads(src[src.index('['):src.rindex(']') + 1])}


fore = bank(subprocess.run(['git', 'show', f'{BAS}:uppgiftermato1.js'], cwd=ROT, capture_output=True,
                           encoding='utf-8', check=True).stdout)
nu = bank(open(os.path.join(ROT, 'uppgiftermato1.js'), encoding='utf-8').read())

# Ändringar där bara frågan byttes (figuren eller funktionen står kvar); övriga ändrade kort fick nya tal.
NY_FRAGA = {'1.159', '4.125', '2.400', '2.402', '2.403', '3.204', '2.260', '2.629', '2.742', '4.248', '4.108',
            '4.106', '4.110', '3.976', '3.935', '3.1049', '3.1065', '1.1134', '1.1138', '1.1139', '1.1144',
            '3.903', '3.1047', '3.1036', '3.1041', '3.1051', '3.1061', '3.1095', '3.1118'}
SARSKILT = {'2.90': 'ok, behålls: figurerna visar olika grafer',
            '3.738': 'ok, NP-uppgiften står kvar; 3.95 och 3.113 fick nya tal',
            '2.568': 'nya tal, källan blev ”Variant av NP …”; 3.210 står kvar'}


def beslut(uid, sarskilt=True, omr=False):
    if sarskilt and uid in SARSKILT:
        return SARSKILT[uid]
    a, b = fore.get(uid), nu.get(uid)
    if a is None or b is None:
        return ''
    if omr and a.get('omr') != b.get('omr'):
        return f'flyttat till `{b["omr"]}`'
    if a.get('t') != b.get('t') or a.get('rättSvar') != b.get('rättSvar'):
        return 'ny fråga' if uid in NY_FRAGA else 'nya tal'
    return ''


ra = open(LISTA, encoding='utf-8', newline='').read()
NL = '\r\n' if '\r\n' in ra else '\n'
rader = ra.split(NL)
ut, grupp, andrade = [], [], 0


def tom_grupp():
    """Skriv ok på gruppens första rad om inget kort i gruppen ändrades."""
    global grupp
    if grupp and not any(beslut(uid) for _, uid in grupp):
        i, _ = grupp[0]
        ut[i] = re.sub(r'\| *\|$', '| ok |', ut[i])
    grupp = []


avsnitt = 0
for rad in rader:
    if rad.startswith('## '):
        tom_grupp()
        avsnitt = int(rad[3]) if rad[3].isdigit() else avsnitt
    m1 = re.match(r'\| *(\d*) *\| *(\d+\.\d+) *\|', rad) if avsnitt == 1 else None
    m2 = re.match(r'\| *\d+ *\|.*?\| *((?:\d+\.\d+, )*\d+\.\d+) \(\d+\) *\|', rad) if avsnitt == 2 else None
    m3 = re.match(r'\| *(\d+\.\d+) *\| *\d *\|', rad) if avsnitt == 3 else None
    if m1 and re.search(r'\| *\|$', rad):
        if m1.group(1):
            tom_grupp()
        uid = m1.group(2)
        b = beslut(uid)
        if b:
            rad = re.sub(r'\| *\|$', f'| {b} |', rad)
            andrade += 1
        ut.append(rad)
        grupp.append((len(ut) - 1, uid))
        continue
    if m2 and re.search(r'\| *\|$', rad):
        ids = m2.group(1).split(', ')
        byt = [i for i in ids if beslut(i, False)]
        if byt:
            slag = sorted({beslut(i, False) for i in byt})
            b = f'{len(byt)} av {len(ids)} kort varierade ({", ".join(slag)}): {", ".join(byt)}'
        else:
            b = 'ok, behålls som mängdträning' if 'mängdträning' in rad else 'ok, alla kort behålls'
        rad = re.sub(r'\| *\|$', f'| {b} |', rad)
        andrade += 1
    if m3 and re.search(r'\| *\|$', rad):
        b = beslut(m3.group(1), False, True)
        if b:
            rad = re.sub(r'\| *\|$', f'| {b} |', rad)
            andrade += 1
    ut.append(rad)
tom_grupp()
text = NL.join(ut)
text = text.replace('Ingenting här är ändrat i banken: listan väntar på dina beslut.',
                    'Läraren svarade 2026-12-17 ”kör dina förslag”, och förslagen är genomförda. Kolumnen Beslut visar '
                    'vad som gjordes med varje kort (skriptet `tools/sprak/fyll-dubblettbeslut.py`).')
print(f'{andrade} rader fick ett beslut')
if '--skriv' in sys.argv:
    open(LISTA, 'w', encoding='utf-8', newline='').write(text)
