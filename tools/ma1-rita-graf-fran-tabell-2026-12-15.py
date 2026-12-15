"""Ma1, området ”Koordinatsystem, formel, värdetabell och graf” (representationer), 2026-12-15.

Användaren: ”lägg också till några rita grafen från en värdetabell” (till övningshäftet om koordinatsystem,
värdetabell, graf och formel). Banken hade inga uppgifter där värdetabellen är given och eleven ritar grafen i ett
färdigt rutnät. Åtta nya uppgifter, 2.797–2.804, träningsnivå 1–2, för papper (svarstyp figur, ingen självrättning,
spel: false som 2.727). Varje uppgift har värdetabellen och ett tomt koordinatsystem i frågan, och facit visar
punkterna och linjen. Delar som läses av i grafen har svarsenhet för svarsraderna i Uppgiftslabbet.

Kör med --skriv för att spara. Idempotent."""
import importlib.util
import json
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / 'tools'))
import bankobjekt as BO  # noqa: E402

_spec = importlib.util.spec_from_file_location('rep', ROT / 'tools' / 'ma1-representationer-urval-2026-12-15.py')
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)
p, li, facit, facit_delar, tabell, tal = R.p, R.li, R.facit, R.facit_delar, R.tabell, R.tal
RED, BLUE, AX = R.RED, R.BLUE, R.AX

FIL = ROT / 'uppgifterma1.js'
RUTA = 20
MORK = '#922e15'


def koord(x0, x1, y0, y1, xsteg, ysteg):
    L, T = 56, 30
    return (lambda x: L + (x - x0) / xsteg * RUTA), (lambda y: T + (y1 - y) / ysteg * RUTA)


def rutnat(g, aria):
    """Tomt koordinatsystem i frågan."""
    return R.graf([], *g['fonster'], aria, ruta=RUTA, **g['axlar'])


def losning(g, f, pts, aria, avlas=None):
    """Punkterna och linjen. avlas=(x, y): visa avläsningen med tunna blå linjer och en blå punkt."""
    x0, x1, y0, y1 = g['fonster']
    svg = R.graf([(f, RED, False)], x0, x1, y0, y1, aria, ruta=RUTA, **g['axlar'],
                 punkter=[(x, y, MORK) for x, y in pts] + ([(avlas[0], avlas[1], BLUE)] if avlas else []))
    if avlas:
        X, Y = koord(x0, x1, y0, y1, g['axlar'].get('xsteg', 1), g['axlar'].get('ysteg', 1))
        ax, ay = avlas
        y_axel = Y(0) if y0 <= 0 <= y1 else Y(y0)
        x_axel = X(0) if x0 <= 0 <= x1 else X(x0)
        linje = (f'<path d="M{X(ax):g} {y_axel:g}V{Y(ay):g}H{x_axel:g}" fill="none" stroke="{BLUE}" '
                 f'stroke-width="1.8" />')
        # Linjerna läggs under punkterna: före den första cirkeln.
        i = svg.index('<circle')
        svg = svg[:i] + linje + svg[i:]
    return svg


def punkter_text(pts):
    return ', '.join(f'\\(({tal(x)},{tal(y)})\\)' for x, y in pts[:-1]) + f' och \\(({tal(pts[-1][0])},{tal(pts[-1][1])})\\)'


def steg_rita(pts, xnamn, ynamn, forklaring, svg):
    """De tre stegen för att rita grafen ur tabellen."""
    x, y = pts[1]
    return [
        li('Varje kolumn i tabellen är en punkt \\((x,y)\\)',
           p(f'Läs kolumnerna uppifrån och ned. Punkterna är {punkter_text(pts)}.')),
        li('Pricka in punkterna: först i sidled, sedan uppåt eller nedåt',
           p(f'För \\(({tal(x)},{tal(y)})\\): gå till {tal(x)} på {xnamn} och sedan till {tal(y)} '
             f'på {ynamn}. {forklaring}')),
        li('Punkterna ligger på en rät linje, så dra linjen genom dem', p('Använd linjal.') + svg),
    ]


BAS = {'kap': 2, 'omr': 'representationer', 'kurs': ['1a', '1b', '1c'], 'familj': 'Växla mellan text, graf och tabell',
       'niva': 'E', 'miniräknare': False, 'geogebra': False, 'spel': False, 'självrättning': False,
       'svarstyp': 'figur', 'rättSvar': None, 'tolerans': None}
NYA = []


def ny(id_, niva, poang, arbetsinsats, formaga, t, ledtrad, s, **extra):
    u = dict(id=id_, **BAS)
    u.update(traningsniva=niva, poang=poang, formaga=formaga, arbetsinsats=arbetsinsats, ledtrad=ledtrad, t=t, s=s)
    u.update(extra)
    NYA.append(u)
    return u


# Facit kontrolleras i kontroll(): alla tabellpunkter ligger på linjen och avläsningarna stämmer.
FALL = {}

# ------------------------------------------------------------------------------------------------ 2.797
g = dict(fonster=(-1, 5, -1, 5), axlar={})
f = lambda x: x + 1
xs = [0, 1, 2, 3]
pts = [(x, f(x)) for x in xs]
FALL['2.797'] = (f, pts, [])
ny('2.797', 1, '2/0/0', 1, ['begrepp', 'procedur'],
   p('Rita grafen till värdetabellen.') + tabell(xs, [y for _, y in pts])
   + rutnat(g, 'Tomt koordinatsystem där x går från −1 till 5 och y från −1 till 5.'),
   '<p>Varje kolumn i tabellen är en punkt. Gå först åt höger till \\(x\\)-värdet och sedan uppåt till '
   '\\(y\\)-värdet.</p>',
   facit(steg_rita(pts, '\\(x\\)-axeln', '\\(y\\)-axeln', 'Sätt en prick där.',
                   losning(g, f, pts, 'Punkterna (0, 1), (1, 2), (2, 3) och (3, 4) och en rät linje genom dem.')),
         'Grafen är den räta linjen genom punkterna i figuren.'))

# ------------------------------------------------------------------------------------------------ 2.798
g = dict(fonster=(-3, 5, -4, 4), axlar={})
f = lambda x: x - 1
xs = [-2, 0, 2, 4]
pts = [(x, f(x)) for x in xs]
FALL['2.798'] = (f, pts, [])
ny('2.798', 1, '2/0/0', 1, ['begrepp', 'procedur'],
   p('Rita linjen som går genom punkterna i värdetabellen.') + tabell(xs, [y for _, y in pts])
   + rutnat(g, 'Tomt koordinatsystem där x går från −3 till 5 och y från −4 till 4.'),
   '<p>Minustecknet visar riktningen: \\(x=-2\\) är två steg åt vänster från origo, och \\(y=-3\\) är tre steg '
   'nedåt.</p>',
   facit(steg_rita(pts, '\\(x\\)-axeln', '\\(y\\)-axeln', 'Ett negativt \\(y\\)-värde betyder att punkten ligger under \\(x\\)-axeln.',
                   losning(g, f, pts,
                           'Punkterna (−2, −3), (0, −1), (2, 1) och (4, 3) och en rät linje genom dem.')),
         'Grafen är den räta linjen genom punkterna i figuren.'))

# ------------------------------------------------------------------------------------------------ 2.799
g = dict(fonster=(0, 5, 0, 9), axlar=dict(xnamn='tid (h)', ynamn='vatten (liter)'))
f = lambda x: 8 - 2 * x
xs = [0, 1, 2, 3, 4]
pts = [(x, f(x)) for x in xs]
FALL['2.799'] = (f, pts, [(2.5, 3)])
ny('2.799', 2, '3/0/0', 2, ['begrepp', 'procedur'],
   p('En dunk med vatten läcker lika mycket varje timme. Tabellen visar hur mycket vatten som är kvar i dunken.')
   + tabell(xs, [y for _, y in pts], rad=('tid (h)', 'vatten (liter)'))
   + p('a) Rita grafen i koordinatsystemet.')
   + rutnat(g, 'Tomt koordinatsystem med tid i timmar från 0 till 5 och vatten i liter från 0 till 9.')
   + p('b) Hur mycket vatten är kvar efter 2,5 timmar? Läs av i grafen.'),
   '<p>a) Tiden står på den vågräta axeln och vattnet på den lodräta. b) Leta upp 2,5 h mitt emellan 2 och 3, gå '
   'rakt upp till linjen och sedan åt vänster.</p>',
   facit_delar([
       ('a', steg_rita(pts, 'tidsaxeln', 'vattenaxeln', 'Punkten \\((4,0)\\) ligger på tidsaxeln: då är dunken tom.',
                       losning(g, f, pts, 'Punkterna (0, 8), (1, 6), (2, 4), (3, 2) och (4, 0) och en rät linje '
                                          'genom dem.')),
        'Grafen är den räta linjen genom punkterna i figuren.'),
       ('b', [li('Gå från 2,5 h rakt upp till linjen och sedan vågrätt till vattenaxeln',
                 p('2,5 ligger mitt emellan 2 och 3. Linjen är där i höjd med 3 liter.')
                 + losning(g, f, pts, 'Avläsning: från 2,5 timmar upp till linjen och vågrätt till 3 liter.',
                           avlas=(2.5, 3))),
              li('Kontrollera med tabellen', p('Efter 2 h är det 4 liter och efter 3 h 2 liter. Halvvägs '
                                               'däremellan är det 3 liter.'))],
        '3 liter'),
   ]),
   svarEnhet=['', 'liter'])

# ------------------------------------------------------------------------------------------------ 2.800
g = dict(fonster=(0, 6, 0, 14), axlar=dict(xnamn='tid (dagar)', ynamn='höjd (cm)', ysteg=2))
f = lambda x: 2 * x + 4
xs = [0, 1, 2, 3, 4]
pts = [(x, f(x)) for x in xs]
FALL['2.800'] = (f, pts, [(2.5, 9)])
ny('2.800', 2, '3/0/0', 2, ['begrepp', 'procedur'],
   p('Tove mäter sin solros varje morgon. Tabellen visar hur hög den är.')
   + tabell(xs, [y for _, y in pts], rad=('tid (dagar)', 'höjd (cm)'))
   + p('a) Rita grafen i koordinatsystemet.')
   + rutnat(g, 'Tomt koordinatsystem med tid i dagar från 0 till 6 och höjd i cm från 0 till 14.')
   + p('b) Efter hur många dagar är solrosen 9 cm hög? Läs av i grafen.'),
   '<p>a) Varje kolumn ger en punkt: tiden i sidled och höjden uppåt. På höjdaxeln är varje ruta 2 cm. b) Den här gången vet du höjden. Börja vid 9 '
   'på höjdaxeln och gå åt höger till linjen.</p>',
   facit_delar([
       ('a', steg_rita(pts, 'tidsaxeln', 'höjdaxeln', 'Varje ruta uppåt är 2 cm, så 6 cm är tre rutor upp.',
                       losning(g, f, pts, 'Punkterna (0, 4), (1, 6), (2, 8), (3, 10) och (4, 12) och en rät linje '
                                          'genom dem.')),
        'Grafen är den räta linjen genom punkterna i figuren.'),
       ('b', [li('Gå från 9 cm vågrätt till linjen och sedan rakt ned till tidsaxeln',
                 p('9 cm ligger mitt i rutan mellan 8 och 10. Linjen är där mitt emellan 2 och 3 dagar.')
                 + losning(g, f, pts, 'Avläsning: från 9 cm vågrätt till linjen och ned till 2,5 dagar.',
                           avlas=(2.5, 9))),
              li('Kontrollera med tabellen', p('Efter 2 dagar är den 8 cm och efter 3 dagar 10 cm. 9 cm ligger '
                                               'mitt emellan.'))],
        'Efter 2,5 dagar'),
   ]),
   svarEnhet=['', 'dagar'])

# ------------------------------------------------------------------------------------------------ 2.801
g = dict(fonster=(-2, 4, -4, 4), axlar={})
f = lambda x: 2 * x - 3
xs = [0, 1, 2, 3]
pts = [(x, f(x)) for x in xs]
FALL['2.801'] = (f, pts, [(1.5, 0)])
ny('2.801', 2, '3/0/0', 2, ['begrepp', 'procedur'],
   p('Värdetabellen hör till en rät linje.') + tabell(xs, [y for _, y in pts])
   + p('a) Rita grafen.')
   + rutnat(g, 'Tomt koordinatsystem där x går från −2 till 4 och y från −4 till 4.')
   + p('b) Vilket värde har \\(y\\) när \\(x=1{,}5\\)? Läs av i grafen.'),
   '<p>a) Två av punkterna har negativa \\(y\\)-värden och hamnar under \\(x\\)-axeln. b) Gå från \\(x=1{,}5\\) '
   'rakt upp eller ned till linjen.</p>',
   facit_delar([
       ('a', steg_rita(pts, '\\(x\\)-axeln', '\\(y\\)-axeln', 'Ett negativt \\(y\\)-värde betyder att punkten ligger under \\(x\\)-axeln.',
                       losning(g, f, pts, 'Punkterna (0, −3), (1, −1), (2, 1) och (3, 3) och en rät linje genom '
                                          'dem.')),
        'Grafen är den räta linjen genom punkterna i figuren.'),
       ('b', [li('Linjen skär \\(x\\)-axeln vid \\(x=1{,}5\\)',
                 p('Från \\(x=1{,}5\\) behöver du inte gå uppåt eller nedåt alls: linjen går genom punkten '
                   '\\((1{,}5;\\,0)\\).')
                 + losning(g, f, pts, 'Linjen skär x-axeln i punkten där x är 1,5.', avlas=(1.5, 0))),
              li('Kontrollera med tabellen', p('Vid \\(x=1\\) är \\(y=-1\\) och vid \\(x=2\\) är \\(y=1\\). Mitt '
                                               'emellan är \\(y=0\\).'))],
        '\\(y=0\\)'),
   ]),
   svarEnhet=['', ''])

# ------------------------------------------------------------------------------------------------ 2.802
g = dict(fonster=(-3, 4, -1, 5), axlar={})
f = lambda x: 3
xs = [-2, 0, 1, 3]
pts = [(x, f(x)) for x in xs]
FALL['2.802'] = (f, pts, [])
ny('2.802', 2, '3/0/0', 2, ['begrepp', 'resonemang'],
   tabell(xs, [y for _, y in pts])
   + p('a) Rita grafen till värdetabellen.')
   + rutnat(g, 'Tomt koordinatsystem där x går från −3 till 4 och y från −1 till 5.')
   + p('b) Hur ser grafen ut? Förklara varför den ser ut så.'),
   '<p>Titta på raden med \\(y\\)-värden. Vad händer med \\(y\\) när \\(x\\) ändras?</p>',
   facit_delar([
       ('a', steg_rita(pts, '\\(x\\)-axeln', '\\(y\\)-axeln', 'Alla punkter hamnar tre rutor ovanför \\(x\\)-axeln.',
                       losning(g, f, pts, 'Punkterna (−2, 3), (0, 3), (1, 3) och (3, 3) och en vågrät linje '
                                          'genom dem.')),
        'Grafen är den vågräta linjen genom punkterna i figuren.'),
       ('b', [li('Alla punkter har samma \\(y\\)-värde',
                 p('I tabellen är \\(y=3\\) för alla \\(x\\). Alla punkter ligger därför lika högt, tre rutor '
                   'ovanför \\(x\\)-axeln.')),
              li('En linje där \\(y\\) inte ändras är vågrät', p('Formeln är \\(y=3\\).'))],
        'Grafen är en vågrät linje, eftersom \\(y\\) är 3 för alla \\(x\\).'),
   ]),
   svarEnhet=['', ''])

# ------------------------------------------------------------------------------------------------ 2.803
g = dict(fonster=(0, 10, 0, 100), axlar=dict(xnamn='tid (h)', ynamn='batteri (%)', ysteg=20))
f = lambda x: 100 - 10 * x
xs = [0, 2, 4, 6]
pts = [(x, f(x)) for x in xs]
FALL['2.803'] = (f, pts, [(3, 70), (10, 0)])
ny('2.803', 2, '4/0/0', 2, ['begrepp', 'procedur'],
   p('Elias spelar på mobilen utan att ladda den. Tabellen visar hur mycket batteri som är kvar.')
   + tabell(xs, [y for _, y in pts], rad=('tid (h)', 'batteri (%)'))
   + p('a) Rita grafen i koordinatsystemet.')
   + rutnat(g, 'Tomt koordinatsystem med tid i timmar från 0 till 10 och batteri i procent från 0 till 100.')
   + p('b) Hur mycket batteri är kvar efter 3 timmar?')
   + p('c) Batteriet fortsätter att laddas ur lika fort. Efter hur många timmar är det tomt?'),
   '<p>a) På batteriaxeln är varje ruta 20 %. b) Läs av vid 3 h, mellan två av punkterna. c) Förläng linjen tills '
   'den når tidsaxeln.</p>',
   facit_delar([
       ('a', steg_rita(pts, 'tidsaxeln', 'batteriaxeln', 'Varje ruta uppåt är 20 %, så 80 % är fyra rutor upp.',
                       losning(g, f, pts, 'Punkterna (0, 100), (2, 80), (4, 60) och (6, 40) och en rät linje genom '
                                          'dem.')),
        'Grafen är den räta linjen genom punkterna i figuren.'),
       ('b', [li('Gå från 3 h rakt upp till linjen och sedan vågrätt till batteriaxeln',
                 p('70 % ligger mitt i rutan mellan 60 och 80. Där är linjen när tiden är 3 h.')
                 + losning(g, f, pts, 'Avläsning: från 3 timmar upp till linjen och vågrätt till 70 procent.',
                           avlas=(3, 70))),
              li('Kontrollera med tabellen', p('Batteriet minskar 20 % på 2 h, alltså 10 % per timme. '
                                               'Efter 3 h: \\(100-3\\cdot10=70\\).'))],
        '70 %'),
       ('c', [li('Förläng linjen tills den når tidsaxeln',
                 p('Där är batteriet 0 %. Linjen når tidsaxeln vid 10 h.')
                 + losning(g, f, pts, 'Linjen förlängd till tidsaxeln vid 10 timmar.', avlas=(10, 0))),
              li('Kontrollera', p('10 % per timme räcker i \\(100/10=10\\) timmar.'))],
        'Efter 10 timmar'),
   ]),
   svarEnhet=['', '%', 'h'])

# ------------------------------------------------------------------------------------------------ 2.804
g = dict(fonster=(0, 35, 0, 10), axlar=dict(xnamn='tid (min)', ynamn='sträcka (km)', xsteg=5))
f = lambda x: 0.3 * x
xs = [0, 10, 20, 30]
pts = [(x, f(x)) for x in xs]
FALL['2.804'] = (f, pts, [(25, 7.5)])
ny('2.804', 2, '3/0/0', 2, ['begrepp', 'procedur'],
   p('Nora cyklar till träningen i jämn fart. Tabellen visar hur långt hon har cyklat.')
   + tabell(xs, [round(y, 9) for _, y in pts], rad=('tid (min)', 'sträcka (km)'))
   + p('a) Rita grafen i koordinatsystemet.')
   + rutnat(g, 'Tomt koordinatsystem med tid i minuter från 0 till 35 och sträcka i km från 0 till 10.')
   + p('b) Hur långt har Nora cyklat efter 25 minuter? Läs av i grafen.'),
   '<p>a) På tidsaxeln är varje ruta 5 minuter, så 10 minuter är två rutor. b) Gå från 25 minuter rakt upp till '
   'linjen.</p>',
   facit_delar([
       ('a', steg_rita([(x, round(y, 9)) for x, y in pts], 'tidsaxeln', 'sträckaxeln',
                       'Varje ruta åt höger är 5 minuter, så 10 minuter är två rutor.',
                       losning(g, f, pts, 'Punkterna (0, 0), (10, 3), (20, 6) och (30, 9) och en rät linje genom '
                                          'dem.')),
        'Grafen är den räta linjen genom punkterna i figuren.'),
       ('b', [li('Gå från 25 min rakt upp till linjen och sedan vågrätt till sträckaxeln',
                 p('Linjen är mitt emellan 7 och 8 km.')
                 + losning(g, f, pts, 'Avläsning: från 25 minuter upp till linjen och vågrätt till 7,5 km.',
                           avlas=(25, 7.5))),
              li('Kontrollera med tabellen', p('Efter 20 min har hon cyklat 6 km och efter 30 min 9 km. Mitt '
                                               'emellan är det 7,5 km.'))],
        '7,5 km'),
   ]),
   svarEnhet=['', 'km'])


# ------------------------------------------------------------------------------------------------ kör
def kontroll(Q):
    for id_, (f, pts, avl) in FALL.items():
        u = Q[id_]
        for x, y in pts:
            assert abs(f(x) - y) < 1e-9
            assert f'<td>{tal(round(y, 9))}</td>' in u['t'], (id_, y)
        for x, y in avl:
            assert abs(f(x) - y) < 1e-9, (id_, x, y)
        assert RED not in u['t'] and '<circle' not in u['t'], id_
        assert u['s'].count(RED) >= 1 + len(avl), id_
        assert '<p></p>' not in u['t'] + u['s'] + u['ledtrad']
        assert 'streck' not in u['t'] + u['s']
    for u in NYA:
        assert 'Rita grafen' in u['t'] or 'Rita linjen' in u['t']


def main():
    skriv = '--skriv' in sys.argv
    src, bank = BO.las(FIL)
    crlf = '\r\n' in src
    src = src.replace('\r\n', '\n')
    Q = {u['id']: u for u in bank}
    andrade = {u['id']: u for u in NYA if u['id'] in Q and Q[u['id']] != u}
    src = BO.ersatt(src, andrade) if andrade else src
    nya = [u for u in NYA if u['id'] not in Q]
    if nya:
        slut = src.rindex('\n]')
        src = src[:slut] + ''.join(',\n' + BO._dump(u) for u in nya) + src[slut:]
    bank2 = json.loads(src[src.index('['):src.rindex(']') + 1])
    Q2 = {u['id']: u for u in bank2}
    kontroll(Q2)
    print(f'nya: {len(nya)}, ändrade: {len(andrade)}')
    if skriv:
        BO.skriv(FIL, src.replace('\n', '\r\n') if crlf else src)


if __name__ == '__main__':
    main()
