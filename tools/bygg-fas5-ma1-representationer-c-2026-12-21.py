r"""Kvalitetslyft fas 5, Ma1 kapitel 2, området `representationer`, tredje delen: 2.765–2.822 (58 uppgifter,
2026-12-21).

Serien är ny och har egna ledtrådar och steglistor. Ändringarna:
- Rubrikerna i ritningsuppgifterna 2.797–2.804 var desamma i alla åtta uppgifterna. De säger nu vilka punkterna är, hur
  en av dem prickas in och vad linjen visar i just den uppgiften.
- Mallrubrikerna ”Kontrollera de andra formlerna” (2.784–2.787), ”Pröva med talparen i tabellen” (2.784, 2.785), ”Läs
  av två punkter på grafen” (2.788, 2.789), ”Lös ekvationen” (2.792) och ”Kontrollera talparen” (2.807) är utbytta.
  Pilraden i 2.792 delas.
- 2.777 b: kontrollen hade samma rubrik som i a. Den skriver nu ut uträkningen.
- Namn i stället för pronomen: 2.782 (Leon), 2.811 (Saga i stället för ”en elev”), 2.817 (Amir) och 2.821 (Lin).

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-representationer-c-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import ers, rub, kor, lt_delar, sla_ihop  # noqa: E402
from a_uppgifter_hjalp import p  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'representationer'
RAD = r'\]</div><div class="facit-matte">\['
P1 = r'Varje kolumn i tabellen är en punkt \((x,y)\)'
P2 = 'Pricka in punkterna: först i sidled, sedan uppåt eller nedåt'
P3 = 'Punkterna ligger på en rät linje, så dra linjen genom dem'
AND = 'Kontrollera de andra formlerna'

RITA = {
    '2.797': (r'Fyra punkter, från \((0,\ 1)\) till \((3,\ 4)\)', r'Pricka in \((1,\ 2)\): 1 åt höger, 2 uppåt',
              'Linjen stiger ett steg för varje steg åt höger'),
    '2.798': (r'Fyra punkter, från \((-2,\ -3)\) till \((4,\ 3)\)', r'Pricka in \((0,\ -1)\): ett steg under origo',
              r'Linjen går genom alla fyra punkterna, även de under \(x\)-axeln'),
    '2.799': ('Fem punkter, en för varje timme', r'Pricka in \((1,\ 6)\) och \((4,\ 0)\)',
              'Linjen sjunker 2 liter per timme'),
    '2.800': ('Fem punkter, en för varje morgon', r'Pricka in \((1,\ 6)\): tre rutor upp',
              'Linjen stiger 2 cm per dag'),
    '2.801': (r'Fyra punkter, från \((0,\ -3)\) till \((3,\ 3)\)', r'Pricka in \((1,\ -1)\): under \(x\)-axeln',
              'Linjen stiger två steg för varje steg åt höger'),
    '2.802': (r'Fyra punkter, alla med \(y=3\)', r'Pricka in \((0,\ 3)\) och de andra på samma höjd',
              'Dra linjen genom de fyra punkterna'),
    '2.803': ('Fyra punkter, en varannan timme', r'Pricka in \((2,\ 80)\): fyra rutor upp',
              'Linjen sjunker 20 procentenheter på 2 timmar'),
    '2.804': ('Fyra punkter, en var tionde minut', r'Pricka in \((10,\ 3)\): två rutor åt höger',
              'Linjen börjar i origo och stiger 3 km på 10 minuter'),
}


def rita(uid):
    a, b, c = RITA[uid]
    extra = RITA_EXTRA.get(uid, [])
    return lambda g: ers(g, _=[rub(P1, a), rub(P2, b), rub(P3, c)] + extra)


RITA_EXTRA = {'2.804': [('Efter 20 min har hon cyklat 6 km', 'Efter 20 min har Nora cyklat 6 km')]}


def u_2_767(g):
    return ers(g, _=[(r'-2+4=2,\qquad 0+4=4,\qquad 3+4=7', r'-2+4=2' + RAD + r'0+4=4' + RAD + r'3+4=7')])


def u_2_770(g):
    return ers(g, _=[(r'6\cdot0-2=-2,\qquad 6\cdot5-2=28', r'6\cdot0-2=-2' + RAD + r'6\cdot5-2=28'),
                     (r'6x-2=16\ \Rightarrow\ 6x=18\ \Rightarrow\ x=3', r'6x-2=16' + RAD + r'6x=18' + RAD + r'x=3')])


def u_2_771(g):
    return ers(g, _=[(r'1{,}5\cdot2+2=5,\qquad 1{,}5\cdot6+2=11', r'1{,}5\cdot2+2=5' + RAD + r'1{,}5\cdot6+2=11'),
                     (r'1{,}5x+2=14\ \Rightarrow\ 1{,}5x=12\ \Rightarrow\ x=8',
                      r'1{,}5x+2=14' + RAD + r'1{,}5x=12' + RAD + r'x=8')])


def u_2_777(g):
    return ers(g, b=[rub(r'Kontrollera med formeln \(y=x^2-1\)', r'Kontroll: \((-2)^2-1=4-1=3\)')])


def u_2_784(g):
    return ers(g, _=[rub('Pröva med talparen i tabellen', r'Pröva \(y=5x\) i alla fyra kolumnerna'),
                     rub(AND, r'De andra formlerna ger fel värde redan för \(x=0\)')])


def u_2_785(g):
    return ers(g, _=[rub('Pröva med talparen i tabellen', r'Pröva \(y=10-x\) i alla tre kolumnerna'),
                     rub(AND, 'Varje annan formel ger fel värde i någon kolumn')])


def u_2_786(g):
    return ers(g, _=[rub(AND, r'\(y=x\), \(y=3x-2\) och \(y=x+2\) missar någon kolumn')])


def u_2_787(g):
    return ers(g, _=[rub(AND, r'Med två glassar ger de andra formlerna fel pris')])


def u_2_788(g):
    return ers(g, _=[rub('Läs av två punkter på grafen', r'Grafen går genom \((0,\ 0)\) och \((2,\ 4)\)')])


def u_2_789(g):
    return ers(g, _=[rub('Läs av två punkter på grafen', r'Grafen skär axlarna i \((0,\ 4)\) och \((2,\ 0)\)')])


def u_2_792(g):
    return ers(g, _=[rub('Lös ekvationen', r'Lös \(2x-8=0\)'), (r'2x=8\ \Rightarrow\ x=4', r'2x=8' + RAD + 'x=4')])


def u_2_807(g):
    return ers(g, _=[rub('Kontrollera talparen', r'Räkna ut \(y=10-3x\) för varje \(x\)')])


TEXT = {
    '2.811': [('har en elev gjort en värdetabell', 'har Saga gjort en värdetabell')],
    '2.813': [('När Max börjar med talet 4 får han samma resultat som Lo.',
               'När Max börjar med talet 4 får Max samma resultat som Lo.')],
    '2.815': [('Nora berättar bara vilket värde hon får på', 'Nora berättar bara vilket värde som kommer ut för'),
              ('vilken funktion hon har valt?', 'vilken funktion Nora har valt?')],
    '2.821': [('om hon lägger ihop alla talen hon har skrivit upp', 'om Lin lägger ihop alla talen')],
}


def u_2_782(g):
    t = r'<p>Leon har 500 kr och sparar 75 kr till varje vecka.</p><p>Beskriv med en formel hur mycket pengar \(y\) kr Leon har efter \(x\) veckor.</p>'
    assert 'sparar han 75 kr till' in g['t']
    return dict(t=t, ledtrad=p('Vad är startbeloppet, och hur mycket ökar beloppet för varje vecka?'))


def u_2_796(g):
    return lt_delar(g, a='Hur långt cyklar Mia på 1 timme? På 2 timmar?')


def u_2_813(g):
    return sla_ihop(text('2.813')(g), ers(g, _=[(r'<p>Han får först', r'<p>Max får först')]))


def u_2_815(g):
    assert g['ledtrad'] == '<p>När skulle två olika funktioner kunna ge samma ledtråd?</p>'
    return sla_ihop(text('2.815')(g), dict(ledtrad=p(r'För vilka \(x\) ger två av funktionerna samma värde på \(y\)?')))


def u_2_817(g):
    t0 = (r'<p>Amir väljer ett tal på \(x\)-axeln och läser av \(y\) i grafen. Amir använder sedan det avlästa talet '
          r'som nytt värde på \(x\) i samma graf. Då får Amir \(y=4\).</p>')
    t1 = (r'<p>Amir väljer ett tal på \(x\)-axeln och läser av \(y\) i grafen. Det avlästa talet använder Amir sedan '
          r'som nytt värde på \(x\) i samma graf, och då blir \(y=4\).</p>')
    t = g['t'].replace('Han använder sedan', 'Amir använder sedan').replace('Då får han', 'Då får Amir')
    assert t.count(t0) == 1
    return sla_ihop(dict(t=t.replace(t0, t1)),
                    ers(g, _=[(r'Första gången måste han ha fått \(y=6\). Det får han vid',
                               r'Första avläsningen måste ha gett \(y=6\). Det händer vid')]))


def text(uid):
    def f(g):
        t = g['t']
        for o, n in TEXT[uid]:
            assert t.count(o) == 1, (uid, o)
            t = t.replace(o, n)
        return dict(t=t)
    return f


ANDRINGAR = {uid: rita(uid) for uid in RITA}
_r804 = ANDRINGAR['2.804']


def _u_2_804(g):
    o = 'Tabellen visar hur långt hon har cyklat.'
    assert g['t'].count(o) == 1
    return sla_ihop(_r804(g), dict(t=g['t'].replace(o, 'Tabellen visar hur långt Nora har cyklat efter olika tider.')))


ANDRINGAR['2.804'] = _u_2_804
ANDRINGAR.update({k.replace('u_', '').replace('_', '.'): v for k, v in dict(globals()).items()
                  if k.startswith('u_') and callable(v)})
for _uid in TEXT:
    if _uid not in ANDRINGAR:
        ANDRINGAR[_uid] = text(_uid)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
