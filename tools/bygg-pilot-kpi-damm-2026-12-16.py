r"""Kvalitetslyftet fas 1, pilotprov (användarbeslut 2026-12-16): två mallserier görs om för hand.

- Ma1 3.459–3.463 (index, nivå 2): fem uppgifter med samma text och nya tal ("En vara kostade … KPI …").
  Mängdträningen behålls men eleven gör olika saker: räkna fram nytt pris (3.459), räkna baklänges (3.460),
  granska ett påstående (3.461), jämföra ett verkligt pris med KPI (3.462) och tolka KPI som köpkraft (3.463).
  Andra KPI-sammanhang i området (jacka 3.638, biobiljett 3.634, hyra 3.641, lön 3.642) används inte.
- Ma3c 3.877, 3.888, 3.971, 3.980, 3.1055 (extrempunkter): samma dammfråga i fem versioner, med en modell som gav
  28,8 m höjning på ett dygn. Nu kortare mätningar med rimliga förändringar (beräknade nedan) och olika frågor:
  när nivån går från att sjunka till att stiga, under vilken tid den sjunker, en graf över förändringshastigheten,
  ett klockslag och ett påstående att granska.

ID:n behålls. Objekten byts textuellt, så bankens format i övrigt är orört. Logg: agent/KVALITETSLYFT_PILOT_2026-12-16.md.
Test: tools/kvalitetslyft-pilot-2026-12-16.test.js.

  python tools/bygg-pilot-kpi-damm-2026-12-16.py [--skriv]
"""
import json
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from a_uppgifter_hjalp import mt, al, p, li, facit, linje, Plot, BLA  # noqa: E402

MARKERING = 'kvalitetslyft pilot 2026-12-16'


def lika(a, b):
    assert a == b, (a, b)


# ------------------------------------------------------------------ KPI, Ma1
FAKTOR = r'Förändringsfaktor = nytt värde / gammalt värde'


def kpi_3459(g):
    lika(Fr(118, 100) * 250, 295)
    t = p('Ett par vinterskor kostade 250 kr när KPI var 100. Vad skulle de kosta när KPI är 118, om priset har följt KPI?')
    s = facit([
        li(FAKTOR + ' för KPI', mt(r'\frac{118}{100}=1{,}18'), p('KPI har ökat med 18 %. Priset ska ha ökat lika mycket.')),
        li('Multiplicera det gamla priset med förändringsfaktorn', mt(r'250\cdot1{,}18=295\ \text{kr}')),
    ], '295 kr')
    return dict(t=t, s=s, ledtrad=p('Med vilken faktor har KPI ökat från 100 till 118?'),
                svarstyp='numeriskt', svarFormat='numeriskt', rättSvar=295, tolerans=0, svarEnhet='kr',
                formaga=['procedur'], poang='1/0/0', traningsniva=2)


def kpi_3460(g):
    lika(Fr(2500) / Fr(200, 160), 2000)
    t = (p('Ett årskort till simhallen kostar nu 2 500 kr. Priset har följt KPI, som har stigit från 160 till 200.')
         + p('Vad kostade årskortet innan priset höjdes?'))
    s = facit([
        li(FAKTOR + ' för KPI', mt(r'\frac{200}{160}=1{,}25'), p('Priset på årskortet har ökat med samma faktor.')),
        li(r'Räkna baklänges: det gamla priset \(x\) gånger 1,25 ska bli 2 500 kr',
           al(r'x\cdot1{,}25=2\,500', r'x=\frac{2\,500}{1{,}25}=2\,000\ \text{kr}')),
        li('Kontroll', p('2 000 kr · 1,25 = 2 500 kr. Kortet var billigare förut, som det ska vara när KPI har stigit.')),
    ], '2 000 kr')
    return dict(t=t, s=s, ledtrad=p('Det gamla priset gånger KPI:s förändringsfaktor ska bli 2 500 kr.'),
                svarstyp='numeriskt', svarFormat='numeriskt', rättSvar=2000, tolerans=0, svarEnhet='kr',
                formaga=['procedur'], poang='1/0/0', traningsniva=2)


def kpi_3461(g):
    lika(Fr(120, 96), Fr(5, 4)); lika(Fr(150, 120), Fr(5, 4)); lika(Fr(30, 150), Fr(1, 5))
    t = (p('Priset på en dagens lunch har stigit från 96 kr till 120 kr. Under samma tid har KPI gått från 120 till 150.')
         + p('”Lunchen har blivit dyrare även om man tar hänsyn till inflationen”, säger Ali.')
         + p('Har Ali rätt? Motivera.'))
    s = facit([
        li(FAKTOR + ' för lunchpriset', mt(r'\frac{120}{96}=1{,}25'), p('Lunchen har blivit 25 % dyrare.')),
        li(FAKTOR + ' för KPI', mt(r'\frac{150}{120}=1{,}25'), p('Prisnivån i stort har också stigit med 25 %.')),
        li('Faktorerna är lika stora', p('Lunchpriset har ökat precis lika mycket som priserna i allmänhet. När man tar '
                                         'hänsyn till inflationen kostar lunchen alltså lika mycket som förut.')),
        li('Kontroll: lunchpriset om det hade följt KPI', mt(r'96\cdot1{,}25=120\ \text{kr}'),
           p('Det är precis dagens pris.')),
    ], 'Nej, Ali har fel. Lunchen och KPI har båda ökat med 25 %, så lunchen har inte blivit dyrare när man tar hänsyn '
       'till inflationen.')
    alternativ = [
        {'txt': 'Nej. Lunchpriset och KPI har båda ökat med 25 %, så lunchen har inte blivit dyrare när man tar hänsyn till inflationen.',
         'ratt': True,
         'kommentar': 'Ja. Förändringsfaktorerna är lika: 120/96 = 1,25 och 150/120 = 1,25.'},
        {'txt': 'Ja. Lunchen kostar 24 kr mer än förut.', 'ratt': False,
         'kommentar': '24 kr är ökningen i kronor, men inflationen gör att nästan allt kostar mer. Jämför lunchens '
                      'ökning i procent med KPI:s: 24/96 = 25 % och 30/120 = 25 %.'},
        {'txt': 'Ja. Lunchen har ökat med 25 %, men KPI bara med 20 %.', 'ratt': False,
         'kommentar': 'KPI:s ökning ska räknas från startvärdet 120: 30/120 = 25 %. Du har delat med slutvärdet 150.'},
        {'txt': 'Nej. Lunchen har blivit billigare, eftersom KPI har ökat med 30 men lunchen bara med 24 kr.', 'ratt': False,
         'kommentar': 'KPI-enheter och kronor går inte att jämföra direkt. Jämför ökningen i procent: båda har ökat med '
                      '25 %, så lunchen har följt inflationen.'},
    ]
    return dict(t=t, s=s, ledtrad=p('Jämför lunchprisets ökning i procent med KPI:s ökning i procent.'),
                svarstyp='alternativ', rättSvar=None, tolerans=None, självrättning=True, alternativ=alternativ,
                formaga=['begrepp', 'resonemang'], poang='2/0/0', traningsniva=2, _bort=['svarFormat', 'svarEnhet'])


def kpi_3462(g):
    lika(Fr(600) * Fr(325, 300), 650); lika(680 - 650, 30)
    t = (p('En månadsbiljett för bussen kostade 600 kr när KPI var 300. Nu är KPI 325, och biljetten kostar 680 kr.')
         + p('Hur mycket dyrare är biljetten än om priset hade följt KPI?'))
    s = facit([
        li('Priset om det hade följt KPI: gamla priset · nytt KPI / gammalt KPI',
           mt(r'600\cdot\frac{325}{300}=650\ \text{kr}'), p('600/300 = 2, så priset är 2 kr per KPI-enhet och 2 · 325 = 650.')),
        li('Jämför med det verkliga priset', mt(r'680-650=30\ \text{kr}'),
           p('Biljetten har blivit dyrare än prisnivån i stort.')),
    ], '30 kr dyrare')
    return dict(t=t, s=s, ledtrad=p('Vad skulle biljetten kosta nu om priset hade ökat lika mycket som KPI?'),
                svarstyp='numeriskt', svarFormat='numeriskt', rättSvar=30, tolerans=0, svarEnhet='kr',
                formaga=['procedur', 'begrepp'], poang='1/0/0', traningsniva=2)


def kpi_3463(g):
    lika(Fr(5000) * Fr(330, 250), 6600)
    assert 3787 < 5000 / 1.32 < 3789
    t = (p('När Moa fyllde tio år fick hon 5 000 kr av sin mormor. Pengarna har legat i en spargris sedan dess. '
           'Då var KPI 250, och nu är KPI 330.')
         + p('Hur mycket pengar skulle Moa behöva i dag för att kunna köpa lika mycket som hon kunde för 5 000 kr då?'))
    s = facit([
        li(FAKTOR + ' för KPI', mt(r'\frac{330}{250}=1{,}32'), p('Priserna har i genomsnitt stigit med 32 %.')),
        li('Samma varor kostar 32 % mer i dag', mt(r'5\,000\cdot1{,}32=6\,600\ \text{kr}')),
        li('Vad är pengarna i spargrisen värda?', p('Moa har fortfarande 5 000 kr, men de räcker bara till lika mycket som '
                                                    'ungefär 3 800 kr gjorde då, eftersom 5 000/1,32 ≈ 3 788.')),
    ], '6 600 kr')
    return dict(t=t, s=s, ledtrad=p('Hur många procent har priserna stigit sedan Moa fick pengarna?'),
                svarstyp='numeriskt', svarFormat='numeriskt', rättSvar=6600, tolerans=0, svarEnhet='kr',
                formaga=['procedur', 'begrepp'], poang='1/0/0', traningsniva=2)


# ------------------------------------------------------------------ dammen, Ma3c
def andring(a, b, T):
    """Nivåns ändring mellan t = 0 och t = T när h'(t) = (t − a)(t − b)."""
    F = lambda t: Fr(t) ** 3 / 3 - Fr(a + b) * Fr(t) ** 2 / 2 + Fr(a * b) * t  # noqa: E731
    return F(T) - F(0)


def teckentabell(a, b, slut):
    return mt(r'\begin{array}{c|ccccccc}t & 0 & & ' + str(a) + r' & & ' + str(b) + r' & & ' + str(slut) + r'\\ \hline '
              r"h'(t) & & + & 0 & - & 0 & + & \\ h(t) & & \nearrow & \text{max} & \searrow & \text{min} & \nearrow &"
              r'\end{array}')


def damm_3877(g):
    lika(andring(3, 4, 6), 18)  # +18 cm på sex timmar, högst 12 cm/h: rimligt för en damm med tillflöde
    t = (p(r'Vattennivån i en damm mäts under sex timmar. Efter \(t\) timmar ändras nivån med \((t-3)(t-4)\) cm/h.')
         + p('Efter hur lång tid går vattennivån från att sjunka till att stiga?'))
    s = facit([
        li(r"Förändringshastigheten är \(h'(t)=(t-3)(t-4)\) cm/h",
           p(r"Nivån sjunker när \(h'(t)\lt 0\) och stiger när \(h'(t)\gt 0\). Den byter riktning där \(h'(t)=0\).")),
        li(r'Nollproduktmetoden: \((t-3)(t-4)=0\)', mt(r't=3\quad\text{eller}\quad t=4')),
        li(r"Teckentabell för \(h'(t)\) när \(0\le t\le6\)", teckentabell(3, 4, 6),
           p(r"Till exempel är \(h'(3{,}5)=0{,}5\cdot(-0{,}5)=-0{,}25\lt 0\).")),
        li(r"Vid \(t=4\) byter \(h'(t)\) tecken från − till +",
           p(r'Där slutar nivån sjunka och börjar stiga. Vid \(t=3\) är det tvärtom: nivån slutar stiga och börjar sjunka.')),
    ], 'Efter 4 timmar.')
    return dict(t=t, s=s, ledtrad=p('När är förändringshastigheten negativ, och när blir den positiv igen?'),
                rättSvar=4, svarEnhet='h', svarFormat='numeriskt', svarstyp='numeriskt', tolerans=None,
                poang='2/0/0', traningsniva=2, arbetsinsats=1)


def damm_3888(g):
    lika(andring(6, 9, 12), 144)  # +144 mm = 14,4 cm på tolv timmar, högst 54 mm/h
    t = (p(r'En damm används för att reglera ett vattendrag. Under tolv timmar ändras vattennivån i dammen med '
           r'\((t-6)(t-9)\) mm/h, där \(t\) är tiden i timmar från mätningens början.')
         + p('Under vilken del av mätningen sjunker vattennivån?'))
    s = facit([
        li(r"Nivån sjunker när förändringshastigheten \(h'(t)=(t-6)(t-9)\) är negativ",
           p(r"Tecknet kan bara byta där \(h'(t)=0\).")),
        li(r'Nollproduktmetoden: \((t-6)(t-9)=0\)', mt(r't=6\quad\text{eller}\quad t=9')),
        li(r"Teckentabell för \(h'(t)\) när \(0\le t\le12\)", teckentabell(6, 9, 12),
           p(r"Mellan nollställena har faktorerna olika tecken, till exempel \(h'(7)=1\cdot(-2)=-2\lt 0\).")),
        li(r"\(h'(t)\lt 0\) mellan \(t=6\) och \(t=9\)", p('Där sjunker nivån. Före och efter stiger den.')),
    ], r'Mellan \(t=6\) och \(t=9\), alltså från 6 till 9 timmar efter mätningens början.')
    return dict(t=t, s=s, ledtrad=p(r'När är \((t-6)(t-9)\) negativ? Börja med att ta reda på när den är noll.'),
                svarstyp='flera_delar', svarsstruktur='ordnad', svarFormat=['numeriskt', 'numeriskt'],
                rättSvar=[6, 9], tolerans=[0, 0], självrättning=True, svarEtiketter=['Från t =', 'Till t ='],
                svarEnhet=['h', 'h'], poang='2/0/0', traningsniva=2, arbetsinsats=1)


def fig_3971():
    f = lambda t: (t - 3) * (t - 9)  # noqa: E731
    lika(f(0), 27); lika(f(6), -9); lika(f(12), 27)
    pl = Plot(0, 13.4, -12, 35, W=420, H=300, ml=48, mr=34)
    # Rutnätet ritas bara mellan −10 och 30 och till t = 12, så att axeletiketterna står fritt.
    for v in range(0, 13):
        pl.ut.append(linje(pl.X(v), pl.Y(-10), pl.X(v), pl.Y(30), '#d7e0e7', 1))
    for v in range(-10, 31, 5):
        pl.ut.append(linje(pl.X(0), pl.Y(v), pl.X(12), pl.Y(v), '#d7e0e7', 1))
    pl.axlar(xt=range(0, 13), yt=range(-10, 31, 5), xlabel='t (h)', ylabel="h′(t) (mm/h)", rut=False)
    pl.kurva(f, 0, 12, BLA)
    return pl.svg("Grafen till h′(t) för 0 ≤ t ≤ 12. Den är 27 vid t = 0, skär t-axeln vid t = 3 och t = 9, "
                  "är som lägst −9 vid t = 6 och är 27 igen vid t = 12.")


def damm_3971(g):
    lika(andring(3, 9, 12), 36)  # +36 mm på tolv timmar, mellan −9 och 27 mm/h
    t = (p(r"Figuren visar hur snabbt vattennivån i en damm ändras under tolv timmar. Förändringshastigheten är "
           r"\(h'(t)\) mm/h, där \(t\) är tiden i timmar.") + fig_3971()
         + p('Efter hur lång tid slutar vattennivån att stiga och börjar sjunka?'))
    s = facit([
        li(r"Läs av var grafen till \(h'(t)\) skär \(t\)-axeln", p(r"\(h'(t)=0\) när \(t=3\) och när \(t=9\).")),
        li(r"Tecknet på \(h'(t)\) avgör om nivån stiger eller sjunker",
           p(r'Före \(t=3\) ligger grafen över \(t\)-axeln, så nivån stiger. Mellan \(t=3\) och \(t=9\) ligger den under, '
             r'så nivån sjunker.')),
        li('Teckentabell', teckentabell(3, 9, 12)),
        li(r"Vid \(t=3\) byter \(h'(t)\) tecken från + till −",
           p(r'Där har nivån ett lokalt maximum. Vid \(t=9\) går nivån i stället från att sjunka till att stiga.')),
    ], 'Efter 3 timmar.')
    return dict(t=t, s=s, ledtrad=p(r'Var går grafen från att ligga över \(t\)-axeln till att ligga under den?'),
                rättSvar=3, svarEnhet='h', svarFormat='numeriskt', svarstyp='numeriskt', tolerans=None,
                formaga=['procedur', 'begrepp'], poang='1/0/0', traningsniva=2, arbetsinsats=1)


def damm_3980(g):
    lika(andring(8, 9, 12), 216)  # +216 mm på tolv timmar, högst 72 mm/h
    t = (p(r'Vid ett kraftverk regleras vattennivån i en damm. Från klockan 12.00 ändras nivån med \((t-8)(t-9)\) mm/h, '
           r'där \(t\) är antalet timmar efter klockan 12.00. Mätningen pågår till midnatt.')
         + p('Vilken tid på dygnet har vattennivån ett lokalt minimum?'))
    s = facit([
        li(r"Lokalt minimum där \(h'(t)\) byter tecken från − till +",
           p(r"Förändringshastigheten är \(h'(t)=(t-8)(t-9)\). Den är noll när \(t=8\) eller \(t=9\).")),
        li(r"Teckentabell för \(h'(t)\) när \(0\le t\le12\)", teckentabell(8, 9, 12),
           p(r"Till exempel är \(h'(8{,}5)=0{,}5\cdot(-0{,}5)=-0{,}25\lt 0\).")),
        li(r'Lokalt minimum när \(t=9\)', p('Där slutar nivån sjunka och börjar stiga.')),
        li('Räkna om till klockslag', mt(r'12.00+9\ \text{h}=21.00')),
    ], 'Klockan 21.00.')
    return dict(t=t, s=s, ledtrad=p(r'Bestäm först \(t\), och räkna sedan fram klockslaget.'),
                svarstyp='numeriskt', svarFormat='kort_text', rättSvar='21.00', tolerans=None,
                poang='2/0/0', traningsniva=2, arbetsinsats=1, _bort=['svarEnhet'])


def damm_31055(g):
    lika(andring(5, 8, 10), Fr(250, 3))  # cirka +83 mm på tio timmar
    t = (p(r"Under tio timmar ändras vattennivån i en damm med \(h'(t)=(t-5)(t-8)\) mm/h, där \(t\) är tiden i timmar.")
         + p(r"Kalle säger: ”Eftersom \(h'(5)=0\) har vattennivån ett lokalt minimum efter fem timmar.”")
         + p('Har Kalle rätt? Motivera.'))
    s = facit([
        li(r'Nollproduktmetoden: \((t-5)(t-8)=0\)', mt(r't=5\quad\text{eller}\quad t=8'),
           p(r"Att \(h'(5)=0\) räcker inte. Det kan vara ett maximum, ett minimum eller en terrasspunkt.")),
        li(r"Teckentabell för \(h'(t)\) när \(0\le t\le10\)", teckentabell(5, 8, 10),
           p(r"Till exempel är \(h'(6)=1\cdot(-2)=-2\lt 0\) och \(h'(4)=(-1)\cdot(-4)=4\gt 0\).")),
        li(r"Vid \(t=5\) byter \(h'(t)\) tecken från + till −",
           p(r'Nivån slutar stiga och börjar sjunka. Det är ett lokalt maximum. Det lokala minimet är vid \(t=8\).')),
    ], r'Nej. Vid \(t=5\) har vattennivån ett lokalt maximum, inte ett minimum. Det lokala minimet är efter 8 timmar.')
    alternativ = [
        {'txt': 'Nej. Vid t = 5 går nivån från att stiga till att sjunka, så där är ett lokalt maximum. Det lokala minimet är vid t = 8.',
         'ratt': True, 'kommentar': 'Ja. Att h′(5) = 0 räcker inte. Man måste se hur tecknet på h′(t) ändras.'},
        {'txt': 'Ja. Där derivatan är noll har funktionen ett lokalt minimum.', 'ratt': False,
         'kommentar': 'Derivatan är noll både i maximi- och minimipunkter. Före t = 5 är h′(t) positiv och efter negativ, '
                      'så nivån slutar stiga där. Det är ett maximum.'},
        {'txt': 'Nej. Eftersom h′(5) = 0 står nivån still hela tiden runt t = 5.', 'ratt': False,
         'kommentar': 'h′(5) = 0 betyder bara att nivån står still precis i det ögonblicket. Strax före stiger den och strax '
                      'efter sjunker den.'},
        {'txt': 'Ja, eftersom nivån sjunker efter t = 5.', 'ratt': False,
         'kommentar': 'Om nivån stiger före t = 5 och sjunker efter, är t = 5 en topp, alltså ett lokalt maximum.'},
    ]
    return dict(t=t, s=s, ledtrad=p(r"Gör en teckentabell för \(h'(t)\). Vad händer med nivån strax före och strax efter \(t=5\)?"),
                svarstyp='alternativ', rättSvar=None, tolerans=None, självrättning=True, alternativ=alternativ,
                formaga=['procedur', 'resonemang'], poang='2/0/0', traningsniva=2, arbetsinsats=1,
                _bort=['svarFormat', 'svarEnhet'])


ANDRINGAR = {
    'uppgifterma1.js': {'3.459': kpi_3459, '3.460': kpi_3460, '3.461': kpi_3461, '3.462': kpi_3462, '3.463': kpi_3463},
    'uppgiftermato1.js': {'3.877': damm_3877, '3.888': damm_3888, '3.971': damm_3971, '3.980': damm_3980, '3.1055': damm_31055},
}


def span(src, uid):
    nyckel = f'"id": "{uid}"'
    assert src.count(nyckel) == 1, uid
    start = src.rindex('{', 0, src.index(nyckel))
    _, slut = json.JSONDecoder().raw_decode(src, start)
    return start, slut


def hart_mellanslag(v):
    """Tusentalsavgränsare i löptext blir hårt mellanslag, så att 2 500 inte bryts på mobilen."""
    if isinstance(v, str):
        # Bara text utanf\u00f6r taggar: koordinaterna i en SVG-polylinje f\u00e5r inte r\u00f6ras.
        delar = re.split(r'(<[^>]*>)', v)
        return ''.join(d if d.startswith('<') else re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', d)
                       for d in delar)
    if isinstance(v, list):
        return [hart_mellanslag(x) for x in v]
    if isinstance(v, dict):
        return {k: hart_mellanslag(x) for k, x in v.items()}
    return v


def ny_uppgift(gammal, fn):
    andr = {k: (hart_mellanslag(v) if k in ('t', 's', 'ledtrad', 'alternativ') else v) for k, v in fn(gammal).items()}
    bort = andr.pop('_bort', [])
    q = dict(gammal)
    for k in bort:
        q.pop(k, None)
    q.update(andr)
    q.setdefault('självrättning', True)
    q['ändrad'] = MARKERING
    return q


def main():
    for fil, fns in ANDRINGAR.items():
        src = (HERE.parent / fil).read_text(encoding='utf-8')
        bank = json.loads(src[src.index('['):src.rindex(']') + 1])
        finns = {q['id']: q for q in bank}
        for uid, fn in fns.items():
            q = ny_uppgift(finns[uid], fn)
            a, b = span(src, uid)
            indrag = src[src.rindex('\n', 0, a) + 1:a]
            src = src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]
            print(fil, uid, q['niva'], q['poang'], q['traningsniva'], json.dumps(q['rättSvar'], ensure_ascii=False))
        ut = json.loads(src[src.index('['):src.rindex(']') + 1])
        assert [q['id'] for q in ut] == [q['id'] for q in bank]
        for q0, q1 in zip(bank, ut):
            if q0['id'] not in fns:
                assert q0 == q1, q0['id']
        if '--skriv' in sys.argv:
            with open(HERE.parent / fil, 'w', encoding='utf-8', newline='') as fh:
                fh.write(src)
            print('skrivet', fil)


if __name__ == '__main__':
    main()
