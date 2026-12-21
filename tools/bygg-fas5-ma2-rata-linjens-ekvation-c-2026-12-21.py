r"""Kvalitetslyft fas 5, Ma2c: rata_linjens_ekvation, tredje delen 1.1369–1.1432 (64 uppgifter, 2026-12-21).

Serien har redan rubriker, kontroller och flerval med kommentarer. Här ändras bara:
- ⇒-kedjor och rader med \qquad, \quad\text{och}\quad eller flera likheter delas i en rad per steg, i samma
  formelblock;
- tolv mallrubriker (”Räkna”, ”Lös ut \(x\)”) får rubriker som säger vad som görs;
- ledtrådar där formler stod som vanlig text (”Sätt in x = 0.”) skrivs som matematik;
- sju rubriker som bara hette ”Kontroll” säger vad som kontrolleras;
- pq-stegen i 1.1399, 1.1400, 1.1430 och 1.1432 visar \(p\) och \(q\) (Ma2-undantaget i FACITMALL avsnitt 4).
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-rata-linjens-ekvation-c-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'rata_linjens_ekvation'
MATTE = re.compile(r'<div class="facit-matte">\\\[(.*?)\\\]</div>', re.S)
PIL = re.compile(r'\s*(?:\\quad)?\s*\\Rightarrow\s*(?:\\quad)?\s*')


# Rader som är bredare än mobilskärmen och inte delas vid ⇒, ”och” eller kommatecken.
DELA = {
    r'k=-0{,}625\pm\sqrt{0{,}390625-0{,}25}=-0{,}625\pm0{,}375':
        [r'k=-0{,}625\pm\sqrt{0{,}390625-0{,}25}', r'k=-0{,}625\pm0{,}375'],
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
        delar += [x.strip() for x in re.split(r',\s*\\qquad\s*|,\s*\\quad\s*|\\quad\\text\{och\}\\quad\s*', bit)]
    assert all(delar), inre
    return ''.join(f'<div class="facit-matte">\\[{d}\\]</div>' for d in delar)


RUBRIK = {
    '1.1372': ('Räkna', r'Multiplicera först och subtrahera sedan'),
    '1.1380': (r'Lös ut \(x\)', r'Addera \(2x\) till båda leden och dela med 2'),
    '1.1386': (r'Lös ut \(x\)', r'Samla \(x\)-termerna i vänsterledet och dela med 6'),
    '1.1391': (r'Lös ut \(k\)', r'Addera \(8k\) till båda leden och dela med 8'),
    '1.1392': (r'Lös ut \(a\)', r'Samla \(a\)-termerna i vänsterledet och dela med 2'),
    '1.1404': (r'Lös ut \(x\)', r'Subtrahera 2 från båda leden och dela med 5'),
    '1.1412': ('Räkna', r'Multiplicera först och addera sedan'),
    '1.1417': (r'Lös ut \(k\)', r'Addera 3 till båda leden och dela med \(-4\)'),
    '1.1420': ('Räkna', r'Multiplicera ändringen i \(x\) med \(k=-1{,}5\)'),
    '1.1422': (r'Lös ut \(y\)', r'Subtrahera \(\frac x2\) från båda leden'),
    '1.1423': (r'Lös ut \(a\)', r'Dela båda leden med 0,2 och subtrahera sedan 1'),
    '1.1425': (r'Lös ut \(x\)', r'Subtrahera \(15x\) från båda leden och dela med 30'),
    '1.1431': ('Lös ut', r'Multiplicera båda ekvationerna med 2'),
}

# En ensam rubrik ”Kontroll” säger inte vad som kontrolleras (facitgranskning 2026-10-25).
KONTROLL = {
    '1.1392': r'Kontroll: båda riktningskoefficienterna blir 32',
    '1.1397': r'Kontroll: båda abonnemangen kostar lika mycket när \(x=132\)',
    '1.1400': r'Kontroll: triangelns area med \(y=-1{,}5x+6\)',
    '1.1423': r'Kontroll: produkten av riktningskoefficienterna är \(-1\)',
    '1.1425': r'Kontroll: intäkter och kostnader är båda 3600 kr',
    '1.1430': r'Kontroll: linjerna får samma lutning men olika \(m\)',
    '1.1432': r'Kontroll: båda linjerna ger arean 18',
}

# pq-formeln: normalform, p och q före insättningen.
PQ = {
    '1.1399': (r'\[a=-3\pm\sqrt{9+7}', r'<p>Normalformen \(a^2+6a-7=0\) har \(p=6\) och \(q=-7\).</p>'),
    '1.1400': (r'\[k=-1{,}5\pm\sqrt', r'<p>pq-formeln med \(p=3\) och \(q=2{,}25\):</p>'),
    '1.1430': (r'\[k=0{,}5\pm\sqrt', r'<p>Normalformen \(k^2-k-6=0\) har \(p=-1\) och \(q=-6\).</p>'),
    '1.1432': (r'\[k=-0{,}625\pm\sqrt', r'<p>Normalformen har \(p=1{,}25\) och \(q=0{,}25\).</p>'),
}

# Ledtrådar: (en bit av den gamla texten som skydd, ny text).
LT = {
    '1.1369': ('rutkryss', r'Välj två punkter där linjen går genom rutkryss. Hur mycket ändras \(y\) när \(x\) ökar med 1?'),
    '1.1370': ('x = 0', r'Vilket \(y\)-värde har linjen när \(x=0\)? Hur mycket ökar \(y\) för varje steg i \(x\)?'),
    '1.1372': ('x-koordinaten', r'Sätt in \(x\)-koordinaten i ekvationen.'),
    '1.1373': ('−1', r'Vilket tal ska riktningskoefficienten 2 multipliceras med för att produkten ska bli \(-1\)?'),
    '1.1374': ('x = 0', r'Sätt in \(x=0\). Vilken linje får då \(y=0\)?'),
    '1.1375': ('y = −2x + m', r'Skriv \(y=-2x+m\) och sätt in \(x=1\) och \(y=5\).'),
    '1.1376': ('med h', r'Vad händer med \(h\) när \(t\) ökar med 1?'),
    '1.1377': ('y = kx + m', r'Lös ut \(y\) först, så att ekvationen får formen \(y=kx+m\).'),
    '1.1378': ('läs av x', r'Leta upp punkten där linjerna korsar varandra och läs av \(x\) och \(y\).'),
    '1.1379': ('skär L', r'Vilken riktningskoefficient har parallella linjer? Var skär \(L\) \(y\)-axeln?'),
    '1.1380': ('y-värde', r'Vilket \(y\)-värde har alla punkter på \(x\)-axeln?'),
    '1.1381': ('steg i x', r'Linjen går inte genom ett rutkryss för varje steg i \(x\). Leta upp två punkter som ligger '
                           r'exakt på rutkryss.'),
    '1.1382': ('y = kx + m', r'Räkna först ut \(k\). Sätt sedan in en av punkterna i \(y=kx+m\).'),
    '1.1383': ('kolumnerna', r'\(x\) ökar med 2 mellan kolumnerna. Hur mycket ökar \(y\) när \(x\) ökar med 1?'),
    '1.1385': ('först k', r'Bestäm först \(k\) med villkoret för vinkelräta linjer. Sätt sedan in punkten.'),
    '1.1386': ('lös ut x', r'Sätt högerleden lika med varandra och lös ut \(x\).'),
    '1.1387': ('x = −2', r'Sätt in \(x=-2\). Minus gånger minus blir plus.'),
    '1.1388': ('x = 0', r'På \(y\)-axeln är \(x=0\). Du kan också lösa ut \(y\) först.'),
    '1.1389': ('ökar y', r'Hur mycket ökar \(y\) när \(x\) ökar med 1? Lägg märke till att \(x\) inte ökar lika mycket '
                         'hela tiden.'),
    '1.1391': ('lös ut k', r'Sätt in punktens koordinater i ekvationen och lös ut \(k\).'),
    '1.1393': ('Ställ sedan upp k', r'Bestäm först vilken riktningskoefficient den nya linjen måste ha. Ställ sedan upp '
                                    r'\(k\) med de två punkterna.'),
    '1.1395': ('A och B', r'Läs av koordinaterna för \(A\) och \(B\). Räkna först ut \(k\).'),
    '1.1396': ('x-axeln', r'Basen ligger på \(x\)-axeln. Var skär linjerna \(x\)-axeln? Höjden är \(y\)-värdet i '
                          'skärningspunkten.'),
    '1.1398': ('för L', r'Bestäm först ekvationen för \(L\). Sätt sedan uttrycken för \(y\) lika.'),
    '1.1399': ('tredje ekvationen', r'Bestäm först skärningspunkten mellan \(y=2x-a\) och \(y=-x+5\), uttryckt i '
                                    r'\(a\). Sätt sedan in den i den tredje ekvationen.'),
    '1.1400': ('Skriv m', r'Skriv \(m\) med hjälp av \(k\). Uttryck sedan triangelns två sidor längs axlarna med \(k\) '
                          r'och \(m\).'),
    '1.1401': ('y-axeln', r'Följ \(y\)-axeln nedåt till punkten där linjen korsar den.'),
    '1.1402': ('framför x', r'Titta bara på talet framför \(x\).'),
    '1.1403': ('har k', r'Vilket tecken har \(k\) för en linje som lutar nedåt?'),
    '1.1404': ('y-värdet', r'Sätt in \(y\)-värdet och lös ekvationen.'),
    '1.1405': ('(0, 0)', r'Origo är punkten \((0,0)\). Räkna ut \(k\) med de två punkterna.'),
    '1.1406': ('y-koordinater', r'Jämför punkternas \(y\)-koordinater. Vad har punkterna på linjen gemensamt?'),
    '1.1407': ('har x', r'Vilket värde har \(x\) när laddningen börjar?'),
    '1.1408': ('ändringen i y', r'Räkna ändringen i \(y\) delat med ändringen i \(x\), i samma ordning.'),
    '1.1409': ('x = 0', r'Läs av \(y\) när \(x=0\). Ökar eller minskar \(y\) när \(x\) ökar?'),
    '1.1410': ('så att y', r'Dela båda leden med 5 så att \(y\) står ensamt.'),
    '1.1411': ('x-axeln', r'Leta upp punkten där linjen korsar \(x\)-axeln och läs av skalan noga.'),
    '1.1412': ('C = 25', r'Sätt in \(C=25\) i formeln.'),
    '1.1413': ('ut k', r'Var noga med minustecknen när du räknar ut \(k\).'),
    '1.1414': ('−1/3', r'Vilket tal ger produkten \(-1\) tillsammans med \(-\frac13\)?'),
    '1.1415': ('y = 0', r'På \(x\)-axeln är \(y=0\) och på \(y\)-axeln är \(x=0\).'),
    '1.1417': ('x = −4', r'Sätt in \(x=-4\) och \(y=7\) och lös ut \(k\).'),
    '1.1419': ('ut k', r'Räkna ut \(k\). Var skär linjen \(y\)-axeln?'),
    '1.1420': ('ökar x', r'Hur mycket ökar \(x\)? Hur mycket ändras \(y\) för varje steg i \(x\)?'),
    '1.1422': ('så att y', r'Multiplicera så att \(y\) står utan nämnare. Lös sedan ut \(y\).'),
    '1.1423': ('a + 1', r'Riktningskoefficienten för den första linjen är \(a+1\). Använd villkoret för vinkelräta '
                         'linjer.'),
    '1.1426': ('så k', r'Punkterna ligger på samma linje, så \(k\) blir lika stort för alla par av punkter.'),
    '1.1427': ('y-koordinaten', r'Bestäm först \(y\)-koordinaten för skärningspunkten med den linje som är helt känd.'),
    '1.1428': ('punkten P', r'Rita en skiss. Lägg basen längs \(y\)-axeln. Vad betyder höjden för punkten \(P\)?'),
    '1.1432': ('Skriv m', r'Skriv \(m\) med hjälp av \(k\). Uttryck triangelns sidor längs axlarna med \(k\) och '
                          r'\(m\).'),
}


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
        if uid in PQ:
            bit, rad = PQ[uid]
            nyckel = '<div class="facit-matte">' + bit
            assert s.count(nyckel) == 1, uid
            s = s.replace(nyckel, rad + nyckel)
        assert not re.search(r'\\Rightarrow|\\qquad', s), uid
        if s != g['s']:
            ut['s'] = s
        if uid in LT:
            skydd, ny = LT[uid]
            assert skydd in g['ledtrad'] and r'\(' not in g['ledtrad'], (uid, g['ledtrad'])
            ut['ledtrad'] = f'<p>{ny}</p>'
        assert ut, uid
        return ut
    return fn


ANDRINGAR = {f'1.{n}': andra(f'1.{n}') for n in range(1369, 1433)
             if f'1.{n}' not in ('1.1371', '1.1390')}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
