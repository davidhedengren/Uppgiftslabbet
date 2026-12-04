"""Förmågegranskning av Ma1 (2026-12-04): resonemang och övriga förmågor. En parallell session gjorde samma dag
en omgång för Ma2 med filnamnen matematik-formagor-2026-12-04.*.

Användaren 2026-12-04: ”gör även en extra kontroll att förmågorna är korrekt taggade i varje uppgift”.
Urvalet är varje uppgift med taggen resonemang där frågan inte ber om någon motivering (610 i Ma1), och
varje uppgift som ber om motivering, bedömning eller härledning men saknar taggen. Varje uppgift är läst och
bedömd för sig enligt PEDAGOGISKA_REGLER.md (”Förmågor och provpoäng i matematik”). Besluten står i
tools/fixtures/matematik-formagor-ma1-2026-12-04.json som id → nya taggar
(B begrepp, P procedur, R resonemang, M modellering, PL problemlösning, K kommunikation).

Skriptet ändrar bara `formaga`. Taggar som står kvar behåller sin ordning, och nya taggar läggs sist.
Problemlösning tas aldrig bort från en uppgift som granskningen 2026-11-24 behöll som problemlösning eller
som granskningen 2026-12-02 gav problemlösning, och kommunikation rörs inte. Uppgifter som granskningen
2026-12-02 beslutade om får inte ändras här utom genom tillägg.

  python tools/matematik-formagor-ma1-2026-12-04.py <bank> [--skriv]     bank: ma1
"""
import json
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
FIL = {'ma1': 'uppgifterma1.js', 'ma2': 'uppgifterma2.js', 'mato1': 'uppgiftermato1.js',
       'mato2': 'uppgiftermato2.js', 'matf1': 'uppgiftermatf1.js'}
AB = {'B': 'begrepp', 'P': 'procedur', 'R': 'resonemang', 'M': 'modellering', 'PL': 'problemlösning',
      'K': 'kommunikation'}


def tidigare_behallna(bank):
    """Id:n som granskningen 2026-11-24 behöll med problemlösning (kolumnen ”Behåller båda”)."""
    doc = (ROT / 'agent/MATEMATIK_FORMAGOR_2026-11-24.md').read_text(encoding='utf-8')
    avsnitt = re.split(r'^### ', doc.split('## Andra omgången')[0], flags=re.M)
    ids = set()
    for a in avsnitt:
        if a.split('\n', 1)[0].strip() == bank:
            for rad in a.splitlines():
                c = rad.split('|')
                if len(c) > 3:
                    ids |= set(re.findall(r'\d+\.\d+', c[3]))
    return ids


def ny_lista(gammal, kod):
    ny = [AB[x] for x in kod.split('/')]
    assert len(ny) == len(set(ny)) and ny
    return [x for x in gammal if x in ny] + [x for x in ny if x not in gammal]


def main():
    bank = sys.argv[1]
    besl = json.loads((ROT / 'tools/fixtures/matematik-formagor-ma1-2026-12-04.json').read_text(encoding='utf-8'))[bank]
    forra = json.loads((ROT / 'tools/fixtures/matematik-formagor-2026-12-02.json').read_text(encoding='utf-8')).get(bank, {})
    p = ROT / FIL[bank]
    src = p.read_text(encoding='utf-8')
    fore = {q['id']: q for q in json.loads(src[src.index('['):src.rindex(']') + 1])}
    behallna = tidigare_behallna(bank)
    for i, kod in besl.items():
        q = fore[i]
        ny = ny_lista(q['formaga'], kod)
        assert set(ny) != set(q['formaga']), (i, 'oförändrad')
        assert ('kommunikation' in ny) == ('kommunikation' in q['formaga']), (i, 'kommunikation')
        if i in behallna or 'PL' in forra.get(i, '').split('/'):
            assert 'problemlösning' in ny, (i, 'problemlösning behölls 2026-11-24 eller 2026-12-02')
        if i in forra:
            assert set(q['formaga']) <= set(ny), (i, 'beslutad 2026-12-02, bara tillägg')
    dec, pos, delar, sist, gjorda = json.JSONDecoder(), src.index('[') + 1, [], 0, set()
    while True:
        while src[pos] in ' \n\r\t,':
            pos += 1
        if src[pos] == ']':
            break
        obj, slut = dec.raw_decode(src, pos)
        if obj['id'] in besl:
            span = src[pos:slut]
            m = re.search(r'"formaga":\s*(\[[^\]]*\])', span)
            gl = m.group(1)
            assert json.loads(gl) == obj['formaga']
            ny = ny_lista(obj['formaga'], besl[obj['id']])
            if '\n' in gl:
                ind = re.search(r'\n(\s*)"', gl).group(1)
                txt = '[\n' + ',\n'.join(ind + json.dumps(x, ensure_ascii=False) for x in ny) + '\n' + ind[:-2] + ']'
            else:
                sep = ', ' if ', ' in gl else ','
                txt = '[' + sep.join(json.dumps(x, ensure_ascii=False) for x in ny) + ']'
            span = span[:m.start(1)] + txt + span[m.end(1):]
            assert span.count('"formaga"') == 1, obj['id']
            delar += [src[sist:pos], span]
            sist = slut
            gjorda.add(obj['id'])
        pos = slut
    assert gjorda == set(besl), set(besl) - gjorda
    ny_src = ''.join(delar) + src[sist:]
    efter = {q['id']: q for q in json.loads(ny_src[ny_src.index('['):ny_src.rindex(']') + 1])}
    for i in fore:
        a, b = fore[i], efter[i]
        if i in besl:
            assert {k: v for k, v in a.items() if k != 'formaga'} == {k: v for k, v in b.items() if k != 'formaga'}, i
            assert set(b['formaga']) == {AB[x] for x in besl[i].split('/')}, i
        else:
            assert a == b, i
    rakna = lambda B, f: sum(f in q['formaga'] for q in B.values())
    print(bank, len(besl), 'uppgifter ändrade.',
          'Resonemang %d → %d,' % (rakna(fore, 'resonemang'), rakna(efter, 'resonemang')),
          'begrepp %d → %d,' % (rakna(fore, 'begrepp'), rakna(efter, 'begrepp')),
          'procedur %d → %d,' % (rakna(fore, 'procedur'), rakna(efter, 'procedur')),
          'modellering %d → %d,' % (rakna(fore, 'modellering'), rakna(efter, 'modellering')),
          'problemlösning %d → %d.' % (rakna(fore, 'problemlösning'), rakna(efter, 'problemlösning')))
    if '--skriv' in sys.argv:
        p.write_text(ny_src, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
