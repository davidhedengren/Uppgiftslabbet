"""Omgång 28: primtecknet i f\\prime(x) stod nere på raden. Det skrivs nu f'(x), upphöjt som i resten av banken.

    python -X utf8 tools/primtecken-2026-12-22.py [--skriv]
"""
import json, os, re, sys
UL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RX = re.compile(r'(?<=[A-Za-z)}])((?:\\\\prime)+)(?![A-Za-z])')
for fil in ('uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js'):
    p = os.path.join(UL, fil)
    ra = open(p, encoding='utf-8', newline='').read()

    def f(m):
        fore = ra[max(0, m.start() - 12):m.start()]
        if re.search(r'\^\{$|\^$', fore) or re.search(r'\\\\prime$', fore):
            return m.group(0)
        return "'" * m.group(1).count('prime')
    ny, n = RX.subn(f, ra)
    ny = ny.replace("' (", "'(") if False else ny
    kvar = len(re.findall(r'(?<=[A-Za-z)])\\\\prime', ny))
    json.loads(ny[ny.index('['):ny.rindex(']') + 1])
    print(fil, ra.count('\\\\prime') - ny.count('\\\\prime'), 'bytta, kvar', kvar)
    if '--skriv' in sys.argv and ny != ra:
        open(p, 'w', encoding='utf-8', newline='').write(ny)
