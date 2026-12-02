"""Ta bort ”schematisk figur” och liknande ur alla figurer (felrapport Uppgiftslabbet 2026-12-02 08:29, Ma3c 1.939).

Läraren: ”Ta bort ”schematisk figur” leta även efter denna formuleringen i alla figurer i banken och ta bort det.”

- Synliga textrutor i figurerna som bara är en sådan notis tas bort helt (”Schematisk figur”, ”Schematisk bild”,
  ”Schematisk nivåbild – ej energiskala”, ”Schematisk skalfaktor – inga observationsdata”, ”Fördelningen mellan
  hjulen är schematisk.”). Textrutor med annat innehåll behåller resten (”Schematisk bild · B = bredd” → ”B = bredd”).
- Verktygstips (<title>) och skärmläsartext (aria-label) skrivs om utan ordet (”En schematisk rektangel …” →
  ”En rektangel …”, ”…; schematisk figur” och ”Figuren är schematisk.” bort).
- Facit Fy1 4.418: meningen ”Kraftpilarna visar riktningarna schematiskt.” bort.

  python tools/schematisk-bort-2026-12-02.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
FILER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgifterma2.js', 'uppgiftermatf1.js',
         'uppgiftermato1.js', 'uppgiftermato2.js']

HELA = ['Schematisk figur', 'Schematisk bild', 'Schematisk nivåbild – ej energiskala',
        'Schematisk skalfaktor – inga observationsdata', 'Fördelningen mellan hjulen är schematisk.']
DELVIS = {'Schematisk bild · B = bredd': 'B = bredd', 'Schematisk bild från sidan': 'Sett från sidan',
          'Schematiskt, sett ovanifrån': 'Sett ovanifrån',
          'Schematisk bild – vågrät placering skiljer studsar åt.': 'Vågrät placering skiljer studsar åt.'}


def rensa_beskrivning(s):
    s = re.sub(r';\s*schematisk figur', '', s)
    s = re.sub(r',\s*schematiskt ritad', '', s)
    s = re.sub(r'\s*Figuren är schematisk\.', '', s)
    s = re.sub(r'\s*Schematisk figur\.', '', s)
    s = re.sub(r'\b[Ss]chematisk(?:t|a)?\s+', lambda m: '', s)
    s = s.strip()
    return s[:1].upper() + s[1:] if s else s


def main():
    totalt = {}
    for fil in FILER:
        p = ROT / fil
        src = p.read_text(encoding='utf-8')
        ny = src
        n = {'text bort': 0, 'text ändrad': 0, 'title': 0, 'aria': 0, 'facit': 0}
        for t in HELA:
            ny, k = re.subn(r'<text\b[^>]*>' + re.escape(t) + r'</text>', '', ny)
            n['text bort'] += k
        for gl, nytt in DELVIS.items():
            ny, k = re.subn(r'(<text\b[^>]*>)' + re.escape(gl) + r'(</text>)', lambda m: m.group(1) + nytt + m.group(2), ny)
            n['text ändrad'] += k
        ny, k = re.subn(r'<title>([^<]*[Ss]chematisk[^<]*)</title>',
                        lambda m: '<title>' + rensa_beskrivning(m.group(1)) + '</title>', ny)
        n['title'] += k
        ny, k = re.subn(r'aria-label=\\"([^"\\]*[Ss]chematisk[^"\\]*)\\"',
                        lambda m: 'aria-label=\\"' + rensa_beskrivning(m.group(1)) + '\\"', ny)
        n['aria'] += k
        ny, k = re.subn(r'<p>\s*Kraftpilarna visar riktningarna schematiskt\.\s*</p>', '', ny)
        n['facit'] += k
        json.loads(ny[ny.index('['):ny.rindex(']') + 1])
        kvar = re.findall(r'.{60}[Ss]chematisk.{40}', ny)
        assert not kvar, (fil, kvar[:3])
        assert '<p></p>' not in ny.replace('<p></p>', '') or ny.count('<p></p>') == src.count('<p></p>')
        totalt[fil] = n
        print(fil, n)
        if '--skriv' in sys.argv and ny != src:
            p.write_text(ny, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
