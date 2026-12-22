r"""Kvalitetslyft fas 4, Ma2: egna ledtrådar i stället för ledtrådar som delas av många uppgifter (2026-12-22).

Efter fas 5 användes 32 ledtrådar på fler än två uppgifter i Ma2, sammanlagt 135 uppgifter. Regeln är att ledtråden är
specifik för uppgiften och pekar mot nästa tanke utan att ge svaret. Varje ledtråd nedan är skriven för hand.
Facit, svar och alternativ ändras inte.

Varje rad: (id, en bit av den gamla ledtråden, ny ledtråd). Skriptet kontrollerar att den gamla ledtråden finns kvar,
så att en ledtråd som redan har ändrats inte skrivs över. Det kan köras om (en redan ny ledtråd hoppas över).

Kör: python3 tools/bygg-fas4-ma2-ledtradar-2026-12-22.py [--skriv]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import span  # noqa: E402

FIL = Path(__file__).parent.parent / 'uppgifterma2.js'

KOR1 = 'Värden nära \\(1\\) eller \\(-1\\)'
KOR2 = 'mäter styrkan i ett linjärt samband'
KOR3 = 'Tecknet på \\(r\\) ger riktningen'
KOR4 = 'visa statistiken med Σx'
REG1 = 'Läs av lutning och konstantterm innan du gör prognosen'
REG2 = 'Skilj mellan vad modellen säger'
REG3 = 'Utgå från modellens lutning och konstantterm'
REG4 = 'Sätt in \\(x=4\\) i modellen'
REG5 = 'Vad händer med y när x ökar med 1?'

LED = [
    # Korrelationskoefficient
    ('4.126', KOR1, r'Titta på två saker i \(r=-0{,}92\): tecknet och hur nära \(-1\) värdet ligger. Kan ett tal räknat ur mätvärden visa vad som orsakar vad?'),
    ('4.131', KOR1, r'I vilket diagram ligger punkterna tätast kring en tänkt rät linje? För b): stiger eller faller punkterna i diagram A när du går åt höger?'),
    ('4.132', KOR1, r'Minustecknet säger något om riktningen och \(0{,}88\) något om styrkan. Säger ett starkt samband i en studie vad som är orsaken?'),
    ('4.133', KOR1, r'Ligger punkterna nära en stigande linje, eller är de utspridda? Välj värdet som passar hur tätt de ligger.'),
    ('4.130', KOR2, r'Tänk på punkter som bildar en tydlig båge, till exempel en parabel. Passar en rät linje dem? Vad händer då med \(r\)?'),
    ('4.134', KOR2, r'\(r\) mäter hur väl punkterna följer en rät linje. Följer ett böjt mönster en rät linje, även om det stiger hela tiden?'),
    ('4.135', KOR2, r'Tänk på punkter som först faller och sedan stiger igen. Vilken form har ett sådant diagram, och hur väl passar en rät linje?'),
    ('4.161', KOR3, r'Stryk först värdet som inte är positivt. Vilket av de två som är kvar ligger närmast 1?'),
    ('4.162', KOR3, r'Hur mycket ändras \(y\) varje gång \(x\) ökar med 1? Ligger alla punkterna på en och samma räta linje?'),
    ('4.167', KOR3, r'Stryk först värdet som inte är negativt. Vilket av de två som är kvar ligger närmast \(-1\)?'),
    ('4.168', KOR3, r'Rita gärna ett diagram med en punkt långt från linjen. Hamnar punkterna närmare eller längre från en rät linje? Drar punkten linjen åt sitt håll?'),
    ('4.169', KOR3, r'Hur långt från linjen ligger \(P\) jämfört med de andra punkterna? Tänk på hur mycket en enda sådan punkt kan ändra hur väl en rät linje passar.'),
    ('4.170', KOR3, r'Stiger eller faller punkterna när du går åt höger? Ligger de tätt längs en linje eller utspridda?'),
    ('4.179', KOR3, r'I vilket material ligger punkterna tätast längs en stigande linje? För b): blir resten av punkterna i A mer eller mindre lika en rät linje utan den avvikande punkten?'),
    ('4.180', KOR3, r'Fundera på vad som händer på varma sommardagar. Finns det något som kan få både glassförsäljningen och badandet att öka?'),
    ('4.185', KOR3, r'Stiger eller faller punkterna? Ligger de nära en linje eller ganska utspridda? Välj värdet som passar båda.'),
    ('4.186', KOR3, r'Bestäm först om punkterna stiger eller faller åt höger. Det stryker ett eller två av värdena.'),
    ('4.187', KOR3, r'Beskriv först riktningen och sedan hur utspridda punkterna är kring en tänkt linje. Vilket värde passar ett tydligt men inte starkt samband?'),
    ('4.188', KOR3, r'Syns någon tydlig riktning alls i diagrammet? Ett värde nära 0 betyder att punkterna inte följer någon rät linje.'),
    ('4.189', KOR3, r'Är \(0{,}32\) närmare 0 eller närmare 1? Tecknet ger riktningen.'),
    ('4.190', KOR3, r'Båda värdena är positiva. Vilket av dem ligger närmast 1?'),
    ('4.2272', KOR4, r'Skriv priserna i kolumn A och antalet bullar i kolumn B i GeoGebras kalkylblad. Välj Tvåvariabels regressionsanalys och Linjär. Var står \(r\)?'),
    ('4.2276', KOR4, r'Skriv antalet personer i kolumn A och litrarna i kolumn B i GeoGebras kalkylblad. Gör en linjär regressionsanalys och leta upp raden \(r\) i statistiken.'),
    ('4.2277', KOR4, r'Pappornas längder är \(x\) och sönernas längder \(y\). Skriv in dem i två kolumner i GeoGebra och gör en linjär regressionsanalys. Var står \(r\)?'),
    ('4.2282', KOR4, r'Skriv in böckerna och poängen i GeoGebra och läs av \(r\). Ser punkterna ut att följa en linje, eller hoppar poängen upp och ner?'),
    # Linjär regression
    ('4.136', REG1, r'Skriv \(x\) och \(y\) i två kolumner i GeoGebra och använd linjär regression. Sätt sedan in \(x=6\) i linjens ekvation.'),
    ('4.138', REG1, r'Gör en linjär regression i GeoGebra och skriv modellen som \(y=kx+m\). Sätt sedan in \(x=6\).'),
    ('4.141', REG1, r'Gör två regressioner i GeoGebra, en med alla fem punkter och en utan \((5,\,20)\). Hur mycket ändras lutningen?'),
    ('4.145', REG2, r'Mätningarna gäller \(0\le n\le10\). Vet vi hur batteriet beter sig långt efter det? Och visar ett högt \(|r|\) vad som orsakar minskningen?'),
    ('4.147', REG2, r'Data finns bara för 2 till 8 utbildningstimmar. Hur långt ifrån ligger 30 timmar? Kan något annat förklara att vissa både utbildar sig mer och producerar mer?'),
    ('4.159', REG2, r'Kontrollera först uträkningen. Fundera sedan på om ett kylrum kan fortsätta bli 1,6 grader kallare i timmen i mer än ett dygn.'),
    ('4.146', REG3, r'Gör en linjär regression i GeoGebra och sätt in \(x=8\) i modellen. För c): mellan vilka \(x\)-värden finns det mätvärden?'),
    ('4.158', REG3, r'Sätt in \(x=15\) i modellen. För b): hur mycket ändras \(y\) när \(x\) ökar med 1?'),
    ('4.160', REG3, r'Sätt in \(x=12\) i modellen. För b): vilket värde får modellen när \(x=0\)?'),
    ('4.182', REG3, r'Hur mycket ökar testresultatet per vecka enligt modellen? För b): jämför 30 veckor med de veckor som det finns mätvärden för i diagrammet.'),
    ('4.222', REG4, r'Byt ut \(x\) mot 4 i \(y=2{,}5x+6\). Räkna multiplikationen först.'),
    ('4.229', REG4, r'Modellvärdet får du genom att byta ut \(x\) mot 4 i \(y=3{,}5x+12\).'),
    ('2.903', REG4, r'Här är \(x\) antalet minuter. Byt ut \(x\) mot 4 i \(y=3{,}5x+12\).'),
    ('4.2057', REG5, r'Jämför plantans vikt efter till exempel 3 och 4 dagar. Hur mycket skiljer det?'),
    ('4.2113', REG5, r'Räkna ut temperaturen efter 10 och 11 minuter. Hur mycket har den ändrats på en minut?'),
    ('2.1943', REG5, r'Hur mycket högre blir solrosen när \(x\) ökar från 2 till 3 veckor?'),
    ('4.2244', KOR4, r'Skriv läxtimmarna i kolumn A och poängen i kolumn B i GeoGebras kalkylblad. Välj Tvåvariabels regressionsanalys och Linjär, och leta upp \(r\) i statistiken.'),
]

# Delkort som annars ärver huvuduppgiftens ledtråd: (id, delens index, ledtråd).
DELLED = [
    ('4.131', 0, r'I vilket diagram ligger punkterna tätast kring en tänkt rät linje?'),
    ('4.131', 1, r'Följ punkterna i diagram A från vänster till höger. Stiger de eller faller de?'),
    ('4.136', 0, r'Skriv \(x\) och \(y\) i två kolumner i GeoGebra och använd linjär regression. Lutningen är talet framför \(x\).'),
    ('4.136', 1, r'Använd samma regression. \(m\) är konstanttermen i \(y=kx+m\).'),
    ('4.136', 2, r'Sätt in \(x=6\) i regressionslinjens ekvation.'),
    ('4.138', 0, r'Gör en linjär regression i GeoGebra. Lutningen \(k\) är talet framför \(x\).'),
    ('4.138', 1, r'Konstanttermen \(m\) är det tal i modellen som står utan \(x\).'),
    ('4.138', 2, r'Byt ut \(x\) mot 6 i modellen \(y=kx+m\).'),
]


def skriv_objekt(src, uid, q):
    """Byt objektet i bankfilen och behåll dess format (samma logik som `kor` i fas5_hjalp)."""
    a, b, kompakt = span(src, uid, med_form=True)
    if kompakt:
        return src[:a] + json.dumps(q, ensure_ascii=False, separators=(',', ':')) + src[b:]
    rad = src[src.rfind('\n', 0, a) + 1:a]
    indrag = rad[:len(rad) - len(rad.lstrip())]
    if '\n' not in src[a:b] and rad.strip():
        return src[:a] + json.dumps(q, ensure_ascii=False) + src[b:]
    return src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]


def main(skriv):
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    ids = [u for u, _, _ in LED]
    assert len(ids) == len(set(ids)), 'dubbla id'
    nya = [n for _, _, n in LED]
    assert len(nya) == len(set(nya)), 'två uppgifter får samma ledtråd'
    andrade = 0
    for uid, gammal, ny in LED:
        q = json.loads(json.dumps(finns[uid]))
        ny_html = '<p>' + ny + '</p>'
        if q['ledtrad'] == ny_html:
            continue
        assert gammal in q['ledtrad'], (uid, q['ledtrad'])
        q['ledtrad'] = ny_html
        src = skriv_objekt(src, uid, q)
        andrade += 1
    for uid in sorted({u for u, _, _ in DELLED}):
        q = json.loads(json.dumps(json.loads(src[src.index('['):src.rindex(']') + 1])[[x['id'] for x in bank].index(uid)]))
        for u, j, ny in DELLED:
            if u == uid:
                assert q['spelDelar'][j].get('ledtrad') in (None, '<p>' + ny + '</p>'), (uid, j)
                q['spelDelar'][j]['ledtrad'] = '<p>' + ny + '</p>'
        src = skriv_objekt(src, uid, q)
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        d = {k for k in set(q0) | set(q1) if q0.get(k) != q1.get(k)}
        assert d <= {'ledtrad', 'spelDelar'}, (q0['id'], d)
        if 'spelDelar' in d:
            for d0, d1 in zip(q0['spelDelar'], q1['spelDelar']):
                assert {k: v for k, v in d1.items() if k != 'ledtrad'} == {k: v for k, v in d0.items() if k != 'ledtrad'}
    print(f'{andrade} ledtrådar ändrade')
    if skriv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
