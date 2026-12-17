"""Gränsvärde i Ma3c (uppgiftermato1.js): nivå 1–2 utan ensidiga gränsvärden och med enklare uppgifter (2026-12-17).

Användaren 2026-12-17: ”Många nivå 1 är lite svåra och vi behöver några rakt på enkla, vi behöver inte blanda in
höger- och vänstergränsvärde alls i detta skede, det kommer inte förrän man pratar om deriverbarhet.” och ”gäller
även nivå 2”.

- 16 kort med vänster- och högergränsvärden (styckvisa funktioner, grafer med språng, |x|/x, 1/x från två håll) flyttas
  från gransvarde till deriverbarhet (kapitel 3), familjen ”Vänster- och högergränsvärden”. Nivåerna står kvar.
- Nivå 1 → 2: tio kort som kräver mer än insättning eller c/x → 0 (förkortning med x, division med x, exponentiella
  modeller, en parameter).
- Nivå 2 → 3: elva kort med parameter som gör gränsvärdet ändligt, konjugat med rötter, rot ur kvot, faktorisering av
  både täljare och nämnare eller ett tredjegradsuttryck (niva C, poäng 0/1/0, som nivå 3 i området i övrigt).
- 1.148: ledtråden handlade om kontinuitet för en styckvis funktion, inte om uppgiften.
Nya enkla kort läggs till med tools/bygg-mato1-gransvarde-enkla-2026-12-17.py (körs efter detta skript).

  python -X utf8 tools/mato1-gransvarde-nivaer-2026-12-17.py [--skriv]
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FLYTT = ['1.483', '1.941', '1.1568', '1.1661', '1.1666', '1.1670', '1.1502', '1.1517',
         '3.51', '3.816', '1.1516', '1.1579', '1.1679', '1.276', '1.277', '1.1687']
UPP_1_2 = ['1.1501', '1.1504', '1.1506', '1.1507', '1.1565', '1.1567', '1.1664', '1.1665', '1.1667', '1.1668']
UPP_2_3 = ['1.436', '1.437', '1.525', '1.1575', '3.803', '3.804', '1.1515', '1.1578', '1.1677', '1.1674', '1.1681']
FAM = 'Vänster- och högergränsvärden'


def main():
    k = Kortbyte('mato1')
    for uid in FLYTT:
        q = k.kopia(uid)
        if q['omr'] == 'deriverbarhet':
            continue
        assert q['omr'] == 'gransvarde', uid
        q['omrTidigare'] = list(dict.fromkeys((q.get('omrTidigare') or []) + ['gransvarde']))
        q['familjTidigare'] = list(dict.fromkeys((q.get('familjTidigare') or []) + [q['familj']]))
        q.update(omr='deriverbarhet', kap=3, familj=FAM)
        k.byt(q)
    for uid in UPP_1_2:
        q = k.kopia(uid)
        if q['traningsniva'] == 1:
            assert q['omr'] == 'gransvarde' and q['niva'] == 'E', uid
            q.update(traningsniva=2, arbetsinsats=2)
            k.byt(q)
    for uid in UPP_2_3:
        q = k.kopia(uid)
        if q['traningsniva'] == 2:
            assert q['omr'] == 'gransvarde' and q['niva'] == 'E' and not q.get('spelDelar'), uid
            q.update(traningsniva=3, niva='C', poang='0/1/0', arbetsinsats=2)
            k.byt(q)
    q = k.kopia('1.148')
    gl = ('<p>Kontinuitet i en punkt betyder att vänstergränsvärde, högergränsvärde och funktionsvärde ska mötas i samma '
          'värde. För en styckvis funktion räcker det därför inte att bara sätta in punkten i ena uttrycket.</p>')
    if q['ledtrad'] == gl:
        q['ledtrad'] = r'<p>Förkorta kvoten för \(x\ne a\). Vilket uttryck i \(a\) närmar sig kvoten när \(x\) närmar sig \(a\)?</p>'
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
