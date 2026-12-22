r"""Varierade frågor till Ma3c-kort om extrempunkter ur derivatan (kvalitetslyftet fas 5, 2026-12-22).

23 kort frågade med exakt samma mening efter x-koordinaten för en lokal extrempunkt. 18 av dem har nu andra frågor,
varav sex i ett verkligt sammanhang. Derivatorna och svaren är oförändrade.

  python -X utf8 tools/extrempunkter-varianter-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# Bara frågan ändras. D är derivatan som den står på kortet.
FRAGOR = {
    '3.840': r"Grafen till en funktion \(f\) har en topp och en dal. Derivatan är D. Vilken \(x\)-koordinat har toppen?",
    '3.907': r"Funktionen \(f\) har derivatan D. Elin säger att den lokala maximipunkten ligger där \(x=-1\), eftersom det är det största nollstället. Det stämmer inte. Vilken \(x\)-koordinat har maximipunkten?",
    '3.914': r"Funktionen \(f\) har derivatan D och är avtagande i ett enda intervall. Vid vilket \(x\)-värde slutar det intervallet?",
    '3.925': r"Derivatan till en funktion \(f\) är D. Följ grafen till \(f\) från vänster till höger. Vid vilket \(x\)-värde börjar den gå nedåt?",
    '3.1056': r"Derivatan D har två nollställen. I vilket av dem har funktionen \(f\) ett lokalt maximum?",
    '3.1059': r"Derivatan D har två nollställen. I vilket av dem har funktionen \(f\) ett lokalt minimum?",
    '3.931': r"Derivatan till en funktion \(f\) är D. Följ grafen till \(f\) från vänster till höger. Vid vilket \(x\)-värde slutar den gå nedåt?",
    '3.852': r"Grafen till en funktion \(g\) har en dal och en topp. Derivatan är D. Vilken \(x\)-koordinat har dalen?",
    '3.924': r"Funktionen \(g\) har derivatan D. Nils glömmer minustecknet framför parenteserna och svarar att den lokala minimipunkten ligger där \(x=3\). Vilken \(x\)-koordinat har minimipunkten egentligen?",
    '3.976': r"Derivatan D har två nollställen. I vilket av dem har funktionen \(g\) ett lokalt maximum?",
    '2.778': r"Funktionen \(g\) har derivatan D och är växande i ett enda intervall. Vid vilket \(x\)-värde börjar det intervallet?",
    '3.972': r"Funktionen \(f\) har derivatan D och är avtagande i ett enda intervall. Vid vilket \(x\)-värde börjar det intervallet?",
}

# Verkliga sammanhang: (funktionens namn, fråga, enhet, svar, sista förklaringen i facit)
SAMMANHANG = {
    '3.929': ('h', r"En drönare stiger, sjunker en stund och stiger sedan igen. Höjden är \(h(t)\) meter efter \(t\) sekunder, och D när \(0\le t\le8\). Efter hur många sekunder börjar drönaren sjunka?",
              's', 'Efter 3 s.', 'Drönaren stiger de första 3 sekunderna och sjunker sedan.'),
    '3.843': ('h', r"Efter ett regn stiger vattnet i en damm, sjunker lite och stiger sedan igen. Vattennivån har ändrats med \(h(t)\) millimeter efter \(t\) dygn, och D när \(0\le t\le10\). Efter hur många dygn börjar nivån stiga igen?",
              'dygn', 'Efter 7 dygn.', 'Nivån sjunker mellan dygn 5 och dygn 7 och stiger sedan.'),
    '3.1102': ('K', r"Ett nystartat företag har \(K(t)\) tusen kronor i kassan efter \(t\) månader, och D när \(0\le t\le12\). Efter hur många månader slutar kassan minska och börjar växa igen?",
               'månader', 'Efter 7 månader.', 'Kassan minskar mellan månad 1 och månad 7 och växer sedan.'),
    '3.975': ('h', r"En luftballong är på höjden \(h(t)\) meter \(t\) minuter efter klockan 10.00, och D när \(0\le t\le8\). Efter hur många minuter slutar ballongen sjunka?",
              'min', 'Efter 6 min.', 'Ballongen sjunker mellan 1 och 6 minuter och stiger sedan.'),
    '3.977': ('h', r"En örn dyker mot en sjö och stiger sedan igen. Höjden över vattnet är \(h(t)\) meter efter \(t\) sekunder, och D när \(0\le t\le6\). Efter hur många sekunder är örnen som lägst?",
              's', 'Efter 2 s.', 'Örnen sjunker de första 2 sekunderna och stiger sedan.'),
    '3.876': ('N', r"På en marknad finns \(N(t)\) hundra besökare \(t\) timmar efter klockan 12.00, och D när \(0\le t\le7\). Efter hur många timmar är antalet besökare som störst?",
              'h', 'Efter 2 timmar.', 'Antalet besökare ökar de första 2 timmarna och minskar sedan.'),
}


def satt_in(fraga, derivata):
    ny, n = re.subn(r'\bD\b', lambda m: derivata, fraga)
    assert n == 1, fraga
    return ny


def main():
    k = Kortbyte('mato1')
    for uid, fraga in FRAGOR.items():
        q = k.kopia(uid)
        d = re.search(r"\\\(([fg]'\(x\)=[^\\]+)\\\)", q['t'])[0]
        q['t'] = '<p>' + satt_in(fraga, d) + '</p>'
        k.byt(q)
    for uid, (f, fraga, enhet, svar, slut) in SAMMANHANG.items():
        q = k.kopia(uid)
        gammal = 'g' if "g'(" in q['s'] or "g'(" in q['t'] else 'f'
        if f"{f}'(t)" not in q['t']:
            d = re.search(r"\\\([fg]'\(x\)=([^\\]+)\\\)", q['t'])[1].replace('x', 't')
            q['t'] = '<p>' + satt_in(fraga, rf"\({f}'(t)={d}\)") + '</p>'
            s = q['s']
            # sista stegets förklaring och svaret är nya, resten byter bara namn på funktion och variabel
            s = re.sub(r'<p>[^<]*</p></li></ol>', lambda m: f'<p>{slut}</p></li></ol>', s)
            s = re.sub(r'(<strong>Svar:</strong>).*?</p>', lambda m: f'{m[1]} {svar}</p>', s)
            def formel(m):
                x = m[0]
                x = x.replace(f"{gammal}'(x)", f"{f}'(t)").replace(f"{gammal}(x)", f"{f}(t)").replace(f"{gammal}'", f"{f}'")
                return re.sub(r'(?<![a-zA-Z\\])x(?![a-zA-Z])', 't', x)
            s = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', formel, s, flags=re.S)
            q['s'] = s
        q['svarEnhet'] = enhet
        k.byt(q)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
