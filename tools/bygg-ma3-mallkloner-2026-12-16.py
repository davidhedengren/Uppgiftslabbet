r"""Ma3c: mallkloner slås ihop eller varieras (2026-12-16, användarens godkännande samma dag).

Användaren 2026-12-16 (språk i toppklass, kvalitetslyft fas 5): ”ja, jag håller med ditt förslag”, alltså
- tangent_sekant 1.1070–1.1077 (åtta kort med samma mall och olika polynom): 1.1070 står kvar som algebraisk
  grundversion, 1.1073 blir en figuruppgift (läsa av sekanter och tangent), 1.1075 får ett sammanhang (Lina cyklar
  nedför en backe). 1.1071, 1.1072, 1.1074, 1.1076 och 1.1077 tas bort;
- gransvarde 1.103, 1.106, 1.109, 1.112 och 1.115 (lim(x + a), samma mall): 1.103 blir en uppgift med a)–c),
  övriga tas bort;
- gransvarde 3.03 (samma gränsvärde som 1.29) och 1.488 (samma gränsvärde som 1.09) tas bort.
1.44 (gränsvärde ur tabell) och 1.136 (samma gränsvärde algebraiskt) står kvar: de prövar olika saker.
ID:n återanvänds inte. Objekten byts textuellt, så bankens övriga format är orört. Logg:
agent/SPRAK_TOPPKLASS_2026-12-16.md. Test: tools/ma3-mallkloner-2026-12-16.test.js.

  python tools/bygg-ma3-mallkloner-2026-12-16.py [--skriv]
"""
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, p, li, BLA, ORA  # noqa: E402

_src = (HERE / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

FIL = 'uppgiftermato1.js'
BORT = ['1.1071', '1.1072', '1.1074', '1.1076', '1.1077', '1.106', '1.109', '1.112', '1.115', '3.03', '1.488']
SEK = r'Sekantens lutning: \(k=\dfrac{f(b)-f(a)}{b-a}\)'
LUT = r'Lutningen genom två punkter: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
MV = r'Medelhastighet: \(\bar v=\dfrac{s(b)-s(a)}{b-a}\)'


def nara(a, b, e=1e-9):
    assert abs(a - b) < e, (a, b)


def d(fraga, steg, svar, led, ratt, tn, poang, fmt='numeriskt', kortfraga=None, enhet=None):
    return H.del_(fraga, steg, svar, led, ratt, None, tn, poang, fmt=fmt, tol=1e-9, kortfraga=kortfraga, enhet=enhet)


def fig_1073():
    f = lambda x: 0.25 * x * x + 1  # noqa: E731
    nara(f(0), 1); nara(f(2), 2); nara(f(4), 5)
    return gr([(f, BLA, -1.6, 5.2), (lambda x: x, ORA, -0.8, 5.8)], -1.5, 5.5, -1, 7.5, range(-1, 6), range(-1, 8),
              'Grafen till f med punkterna A = (0, 1), P = (2, 2) och B = (4, 5) och den orange tangenten y = x i P',
              punkter=[(0, 1, 'A', -10, -8, 'end'), (2, 2, 'P', 10, 16, 'start'), (4, 5, 'B', -10, -6, 'end')], H=320)


def uppg_1073(gammal):
    f = lambda x: 0.25 * x * x + 1  # noqa: E731
    nara((f(4) - f(0)) / 4, 1); nara((f(4) - f(2)) / 2, 1.5)
    intro = p(r'Figuren visar grafen till funktionen \(f\) och tangenten till grafen i punkten \(P\). '
              r'Punkterna \(A\), \(P\) och \(B\) ligger på grafen.') + fig_1073()
    delar = [
        d(r'Bestäm lutningen för sekanten genom \(A\) och \(B\).',
          [li(r'Läs av \(A\) och \(B\) i rutnätet', p(r'\(A=(0,\,1)\) och \(B=(4,\,5)\)')),
           li(LUT, mt(r'k=\frac{5-1}{4-0}=\frac{4}{4}=1'))],
          'Sekantens lutning är 1.', r'Hur mycket ökar \(y\) när du går från \(A\) till \(B\), och hur mycket ökar \(x\)?', 1, 1, (1, 0, 0)),
        d(r'Beräkna lutningen för sekanten genom \(P\) och \(B\).',
          [li(r'Läs av \(P\) och \(B\) i rutnätet', p(r'\(P=(2,\,2)\) och \(B=(4,\,5)\)')),
           li(LUT, mt(r'k=\frac{5-2}{4-2}=\frac{3}{2}=1{,}5'))],
          'Sekantens lutning är 1,5.', r'Punkten \(P\) ligger där \(x=2\). Vilket \(y\)-värde har den?', 1.5, 1, (1, 0, 0)),
        d(r'Bestäm tangentens lutning i \(P\).',
          [li('Välj två punkter på tangenten där den går genom rutkryss', p(r'Tangenten går genom \((0,\,0)\) och \((4,\,4)\).')),
           li(LUT, mt(r'k=\frac{4-0}{4-0}=1')),
           li(r'Tangenten i \(P\) är parallell med sekanten genom \(A\) och \(B\)',
              p(r'Båda har lutningen 1. Sekanten genom \(P\) och \(B\) är brantare, eftersom grafen blir brantare till höger om \(P\).'))],
          'Tangentens lutning är 1.', 'Läs inte av på kurvan. Leta upp två rutkryss som tangenten går rakt igenom.', 1, 2, (1, 0, 0)),
    ]
    q = H.bygg(gammal['id'], 1, 'tangent_sekant', 'Läsa av sekanter och tangenter i grafer', intro, delar,
               ['begrepp', 'procedur'], False, False, 'Lutningen är ändringen i y delat med ändringen i x mellan två punkter.', {},
               kurs=['1b', '1c'])
    q['niva'] = 'E'
    return q


def uppg_1075(gammal):
    s = lambda t: t * t + 2 * t  # noqa: E731
    nara((s(4) - s(0)) / 4, 6); nara((s(4.1) - s(4)) / 0.1, 10.1)
    for h in (0.5, 0.01, -0.3):
        nara((s(4 + h) - s(4)) / h, h + 10)
    intro = p(r'Lina cyklar nedför en lång backe. Efter \(t\) sekunder har hon cyklat \(s(t)=t^2+2t\) meter, '
              r'där \(0\le t\le6\).')
    M = r'\text{ m/s}'
    delar = [
        d(r'Beräkna Linas medelhastighet under de fyra första sekunderna.',
          [li('Sträckan efter 0 och 4 sekunder', mt(r's(0)=0\qquad s(4)=4^2+2\cdot4=24')),
           li(MV, mt(r'\bar v=\frac{24-0}{4-0}=6' + M))],
          'Medelhastigheten är 6 m/s.', 'Hur långt har hon cyklat efter 4 sekunder?', 6, 1, (1, 0, 0), enhet='m/s'),
        d(r'Beräkna medelhastigheten mellan \(t=4\) och \(t=4{,}1\).',
          [li('Sträckan efter 4 och 4,1 sekunder', mt(r's(4)=24\qquad s(4{,}1)=4{,}1^2+2\cdot4{,}1=16{,}81+8{,}2=25{,}01')),
           li(MV, mt(r'\bar v=\frac{25{,}01-24}{0{,}1}=\frac{1{,}01}{0{,}1}=10{,}1' + M))],
          'Medelhastigheten är 10,1 m/s.', 'Hon cyklar bara 0,1 sekunder. Hur långt hinner hon?', 10.1, 2, (1, 0, 0), enhet='m/s'),
        d(r'Teckna och förenkla ett uttryck för medelhastigheten mellan \(t=4\) och \(t=4+h\), där \(h\ne0\).',
          [li(r'Sätt in \(4+h\) i \(s(t)\)', mt(r's(4+h)=(4+h)^2+2(4+h)=16+8h+h^2+8+2h=24+10h+h^2')),
           li(MV, mt(r'\bar v=\frac{s(4+h)-s(4)}{h}=\frac{10h+h^2}{h}')),
           li(r'Bryt ut \(h\) i täljaren och förkorta', mt(r'\frac{h(10+h)}{h}=h+10'))],
          r'Medelhastigheten är \(h+10\) m/s.', r'Utveckla \((4+h)^2\) och dra bort \(s(4)=24\). Då har varje term i täljaren en faktor \(h\).',
          'h+10', 3, (0, 1, 0), fmt='uttryck'),
        d(r'Bestäm Linas hastighet när \(t=4\).',
          [li(r'Hastigheten är gränsvärdet av medelhastigheten när tidsintervallet krymper',
              mt(r'v(4)=\lim_{h\to0}(h+10)=10' + M)),
           li('Rimlighet', p('Medelhastigheten mellan 4 och 4,1 sekunder var 10,1 m/s, alltså nära 10 m/s. '
                             '10 m/s är 36 km/h, en rimlig fart nedför en backe.'))],
          'Hastigheten är 10 m/s.', r'Vad händer med \(h+10\) när tidsintervallet \(h\) blir allt kortare?', 10, 3, (0, 1, 0), enhet='m/s'),
    ]
    return H.bygg(gammal['id'], 1, 'tangent_sekant', gammal['familj'], intro, delar, ['begrepp', 'procedur', 'modellering'],
                  True, False, 'Medelhastigheten är sträckan delat med tiden. Det är lutningen för en sekant till grafen till s.', {},
                  kurs=['1b', '1c'])


def uppg_103(gammal):
    gv = [(1, r'x+1', 2, r'1+1=2'), (-3, r'x-3', -6, r'-3-3=-6'), (4, r'x+4', 8, r'4+4=8')]
    led = ['Finns det något som hindrar dig från att sätta in x = 1 direkt?',
           'Sätt in x = −3. Var noga med tecknet.',
           'Uttrycket är definierat för alla x, så du kan sätta in x = 4.']
    delar = []
    for (a, u, v, rak), ld in zip(gv, led):
        delar.append(d(rf'\(\displaystyle\lim_{{x\to{a}}}\,({u})\)',
                       [li(rf'\({u}\) är ett polynom, så \(x={a}\) kan sättas in direkt',
                           mt(rf'\lim_{{x\to{a}}}({u})={rak}'))],
                       str(v).replace('-', '−'), ld, v, 1, (1, 0, 0)))
    q = H.bygg(gammal['id'], 1, 'gransvarde', gammal['familj'], p('Beräkna gränsvärdena.'), delar, ['procedur', 'begrepp'],
               True, False, 'Sätt in x-värdet direkt när uttrycket är definierat där.', {}, kurs=['1b', '1c'])
    q['niva'] = 'E'
    q['traningsniva'] = 1
    return q


def behall(q, gammal):
    for k in ('familjTidigare', 'omrTidigare', 'tillagd'):
        if k in gammal:
            q[k] = gammal[k]
    q['ändrad'] = 'ma3 mallkloner 2026-12-16'
    return q


def span(src, uid):
    nyckel = f'"id": "{uid}"'
    i = src.index(nyckel)
    assert src.count(nyckel) == 1, uid
    start = src.rindex('{', 0, i)
    _, slut = json.JSONDecoder().raw_decode(src, start)
    return start, slut


def main():
    src = (HERE.parent / FIL).read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    nya = {uid: behall(fn(finns[uid]), finns[uid]) for uid, fn in (('1.1073', uppg_1073), ('1.1075', uppg_1075), ('1.103', uppg_103))}
    for uid, q in nya.items():
        a, b = span(src, uid)
        indrag = src[src.rindex('\n', 0, a) + 1:a]
        txt = json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)
        src = src[:a] + txt + src[b:]
    for uid in [u for u in BORT if u in finns]:
        a, b = span(src, uid)
        a = src.rindex('\n', 0, a) + 1           # radens början
        if src[b:].lstrip().startswith(','):     # objektet följs av fler: ta bort det och kommat efter
            c = b + src[b:].index(',') + 1
            c += 2 if src[c:c + 2] == '\r\n' else (1 if src[c:c + 1] == '\n' else 0)
            src = src[:a] + src[c:]
        else:                                    # sista objektet: ta bort kommat före
            k = src.rindex(',', 0, a)
            src = src[:k] + src[b:]
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = [q['id'] for q in ut]
    assert len(ut) == len(bank) - len([u for u in BORT if u in finns]) and not set(BORT) & set(ids) and len(set(ids)) == len(ids)
    for uid, q in nya.items():
        print(uid, q['niva'], q['poang'], q['traningsniva'], q['rättSvar'])
    print(len(bank), '->', len(ut), 'uppgifter')
    if '--skriv' in sys.argv:
        with open(HERE.parent / FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet')


if __name__ == '__main__':
    main()
