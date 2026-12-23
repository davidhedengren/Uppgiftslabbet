r"""Svarsformen står i kgInstruktion eller svarEnhet, inte i frågan (kvalitetslyftet fas 5, 2026-12-22).

TEXT byter i frågan, inledningen och delkorten. KG är det nya kgInstruktion, och TOL vidgar toleransen där
elever tidigare fick en avrundningsregel som nu är borttagen.

  python -X utf8 tools/svarsform-i-instruktion-2026-12-22.py [--skriv]
"""
import importlib.util
import json
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import objektspann, j  # noqa: E402
spec = importlib.util.spec_from_file_location('instr', os.path.join(HÄR, 'fy-instruktion-delkort-2026-12-22.py'))
instr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(instr)

BRÅK, BRÅK_ENKLAST = 'Svara med ett bråk.', 'Svara med ett bråk i enklaste form.'
TEXT = {
    'uppgifter.js': {
        '2.11': [(' (Ange slutsvaren med tre värdesiffror. Avrunda inte mellanleden.)', '')],
        '2.255': [('<br>(Ange svaret med en decimal.)', '')],
        '2.222': [('<p>Avrunda kvoten till två decimaler.</p>', '')],
        '2.362': [('Hur mycket energi ger den? Ange svaret både i kJ och i kWh.', 'Hur mycket energi ger den i kJ och i kWh?')],
        '8.989': [(' Svara i centimeter.', '')],
        '9.410': [(' Svara i joule.', '')],
    },
    'uppgifter2.js': {
        '4.13': [('Bestäm energin hos en foton med våglängden 500 nm. Ange svaret både i joule och i elektronvolt.',
                  'En foton har våglängden 500 nm. Bestäm dess energi i joule och i elektronvolt.')],
        '6.9': [('</em>och läser', '</em> och läser'), ('Hur mycket längre bort från jorden hinner rymdskeppet under tiden? Ange svaret både enligt oss på jorden och enligt Pelle.',
                                                       'Hur långt färdas skeppet i jordens system under läsningen? Hur långt rör sig jorden under samma läsning i Pelles system?')],
        '1.81': [(' Ange svaret också i km/h.', '')],
        **{i: [(' Ange svaret i mN.', '')] for i in ('3.571', '3.578')},
        **{i: [(' Ange svaret i mT.', '')] for i in ('3.577', '3.584')},
        '3.588': [(' i millihenry. Avrunda till hela millihenry.', '.')],
        '3.589': [(' Avrunda till hela hertz.', '')],
        '3.599': [(' Svara i kilohertz.', '')],
        '3.602': [(' Svara i millihenry.', '')],
        '4.547': [(' Svara i mikrosekunder.', '')],
    },
    'uppgifterma1.js': {
        '0.03': [(' Svara med ett bråk i enklaste form.', '')],
        '0.787': [(' Svara som bråk i enklaste form.', '')],
        **{i: [(' Svara i bråkform.', '')] for i in ('0.951', '0.955')},
        **{i: [(' Svara med ett förkortat bråk.', '')] for i in ('0.1148', '0.1149', '0.1150')},
        '1.1165': [(' Svara med ett förenklat uttryck.', '')],
        **{i: [(' Svara med ett bråk.', '')] for i in ('0.1200', '0.1210', '0.1212')},
        **{i: [(' Svara med ett bråk i enklaste form.', '')] for i in ('0.1201', '0.1203')},
        '2.678': [(' Svara med en formel.', '')],
    },
    'uppgiftermatf1.js': {
        '2.166': [('. Svara i bas två.', ' i bas två.')],
        '2.701': [(' Svara med sex decimaler.', '')],
        '4.469': [(' Svara med kvoten mellan felen.', '')],
        '4.677': [(' Svara i timmar med en decimal.', ''), (r'm\prime=', "m'=")],
        **{i: [(' Svara med en mängd.', '')] for i in ('1.820', '1.821')},
        **{i: [(' Svara med ett helt antal.', '')] for i in ('1.696', '1.708', '1.725', '1.728')},
    },
    'uppgiftermato1.js': {
        '2.25': [(r' Svara med \(f\), \(a\) och \(h\).', '')],
        '1.434': [(' <strong>Ange svaret i miljarder.</strong>', '')],
        '3.486': [(' Svara i miljoner kronor (Mkr).', '')],
        '3.500': [(' Svara i tusen kronor (tkr).', '')],
        '2.648': [(r' Svara med ett uttryck i \(a\).', '')],
        '2.712': [(' Avrunda lösningen till två decimaler.', '')],
        '2.821': [(' Svara i individer per år med en decimal.', '')],
        '3.1088': [(' Avrunda till tiondels liter.', '')],
        '3.1600': [(' Svara i areaenheter.', '')],
    },
    'uppgiftermato2.js': {
        **{i: [('. Svara i intervallet', ' i intervallet')] for i in ('4.151', '4.152', '4.153', '4.154', '4.155')},
        **{i: [('. Svara i polär form.', ' i polär form.')] for i in ('4.259', '4.260', '4.261', '4.262')},
        '1.138': [('<p>Bestäm tecknet på uttrycket. Svara med <strong>+</strong> eller <strong>−</strong>.</p>',
                   '<p>Bestäm tecknet på uttrycket.</p>')],
        '1.69': [('<p>Ange svaret i grader.</p>', '')],
        '3.495': [('Svara med hjälp av en integral eller en area.', 'Bestäm sträckan med en integral eller en area.')],
        # Rutorna har egna etiketter, så ordningen framgår ändå.
        **{i: [(' Svara i den ordningen.', '')] for i in ('1.664', '1.665', '1.670', '2.602')},
    },
}
KG = {
    'uppgifterma1.js': {
        '0.03': 'Bråket ska stå i enklaste form.', '0.787': BRÅK_ENKLAST, '0.951': BRÅK, '0.955': BRÅK,
        '0.1148': BRÅK_ENKLAST, '0.1149': BRÅK_ENKLAST, '0.1150': BRÅK_ENKLAST, '1.1165': 'Svara med ett förenklat uttryck.',
        '0.1200': BRÅK, '0.1210': BRÅK, '0.1212': BRÅK, '0.1201': BRÅK_ENKLAST, '0.1203': BRÅK_ENKLAST, '2.678': 'Svara med en formel.',
    },
    'uppgiftermatf1.js': {'2.701': 'Svara med sex decimaler.', '4.469': 'Svara med kvoten mellan felen.', '1.820': 'Svara med en mängd.', '1.821': 'Svara med en mängd.'},
    'uppgiftermato1.js': {'2.648': r'Svara med ett uttryck i a.', '2.712': 'Svara med två decimaler.', '2.821': 'Svara i individer per år.',
                          '3.1600': 'Svara i areaenheter.'},
}
# Delkort som saknade kortets instruktion i Kunskapsgymmet: fil → [{id: (etiketter, text)}]
DELAR = {
    'uppgiftermatf1.js': [{'1.35': ('ab', 'Du kan svara med exakt bråk, decimaltal eller procent.'), '2.699': ('a', 'Avrunda till fyra decimaler.')},
                          {'1.696': ('c', 'Svara med ett heltal.'), '1.708': ('cd', 'Svara med ett heltal.'), '1.725': ('b', 'Svara med ett heltal.'),
                           '1.728': ('c', 'Svara med ett heltal.')},
                          {'2.699': ('b', 'Svara i procent. Avrunda till två värdesiffror.')}],
    'uppgiftermato1.js': [{'2.25': ('a', 'Svara med f, a och h.')}],
    'uppgiftermato2.js': [{'1.487': ('b', 'Svara exakt.'), '2.282': (['negativ', 'positiv'], 'Avrunda till tre decimaler.'),
                           '2.109': ('abcd', 'Skriv den vågräta asymptotens \\\\(y\\\\)-värde.')}],
}
TOL = {
    'uppgifter.js': {'2.11': [6e7, 0.24, 0.02], '2.255': 0, '2.222': 0.005},
    'uppgifter2.js': {'3.602': 0.3, '4.547': 0.01},
    'uppgiftermato1.js': {'2.821': [0.6, 0.6]},
}


def main(skriv):
    for fil, kort in TEXT.items():
        p = os.path.join(os.path.dirname(HÄR), fil)
        rå = open(p, encoding='utf8', newline='').read()
        src, n = rå.replace('\r\n', '\n'), 0
        spann = objektspann(src)
        for uid in sorted(set(kort) | set(TOL.get(fil, {})), key=lambda u: -spann[u][0]):
            a, b = spann[uid]
            obj = före = src[a:b]
            for gammal, ny in kort.get(uid, []):
                g, y = j(gammal), j(ny)
                # Bara i frågan, inledningen och delkortens frågor, aldrig i facit eller ledtråd.
                nytt = re.sub(r'"(t|spelIntro|fraga)": ?"((?:[^"\\]|\\.)*)"', lambda m: m[0].replace(g, y), obj)
                assert nytt != obj or g not in obj and (not y or y in obj), (fil, uid, gammal)
                obj = nytt
            if uid in TOL.get(fil, {}):
                ny = json.dumps(TOL[fil][uid])
                m = re.search(r'\n( +)"tolerans": (\[[^\]]*\]|[-\d.e]+|null)', obj)
                if json.loads(m[2]) != TOL[fil][uid]:
                    obj = obj[:m.start(2)] + ny + obj[m.end(2):]
            n += obj != före
            src = src[:a] + obj + src[b:]
        print(fil, 'ändrade kort:', n)
        if skriv and n:
            open(p, 'w', encoding='utf8', newline='').write(src.replace('\n', '\r\n') if '\r\n' in rå else src)
        for i, delar in enumerate(DELAR.get(fil, [{}])):
            instr.kor(fil, {} if i else KG.get(fil, {}), delar, skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
