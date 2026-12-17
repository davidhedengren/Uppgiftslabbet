r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `skala_likformighet` (Skala och likformighet, 58 uppgifter).
Andra området i kapitel 7.

Brister:
- Mallrubriker: ”Skala \(1:n\): verkligheten är \(n\) gånger större än bilden” stod i femton facit, och
  ”Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, 1 h = 60 min, 1 l = 1 000 ml, 1 m³ = 1 000 l” i fem facit där bara
  meter till centimeter behövdes. 7.411–7.417 delade ledtråden ”Skala 1:N betyder att …”. Ett tjugotal facit hade
  inga rubriker alls (7.02, 7.11, 7.12, 7.26, 7.92, 7.93, 7.95, 7.97, 7.205, 7.526, 7.537, 7.544–7.546, 7.700–7.713).
  Nu har varje steg en rubrik för just uppgiften.
- Fel:
  - 7.208: svaret 30 cm hade svarEnhet m, så ”30 cm” rättades som 0,3 m och underkändes.
  - 7.212: ”längdskalfaktorn 0,5 från den mindre till den större” motsäger sig själv. Nu förminskas ett foto.
  - 7.703: alternativet ”1 m på ritningen motsvarar 50 m i verkligheten” var sant men markerat som fel. Det är utbytt.
  - 7.97 och 7.02 hade ”k m” och ”m” som variabler i formeln.
  - 7.701 och 7.800 hade båda svaret 8, vilket ma1-geometri-variation-2026-10-24 förbjuder. 7.800 har nu 36 cm² på
    ritningen och svaret 9 m².
- Kloner och nästan-kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 7.100, 7.206 | 7.99, 7.411 (ritning 1:50, ”rum”, X cm) | säng 4 cm (2 m); trädgårdsgång 1:200, 6,5 cm (13 m) |
  | 7.412 | 7.98 (karta 1:25 000) | orienteringskarta 1:10 000, 4 cm (400 m) |
  | 7.413 | 7.207 (rum i skala 1:100) | badkar 1,7 m i skala 1:20 (8,5 cm) |
  | 7.209 | 7.203 (1,5 och 6,0 cm, bestäm skalan) | soffa 2,1 m som 7,0 cm (1:30) |
  | 7.416 | 7.707 (skala 1:50 ur en längd) | altan 3,6 m som 4,5 cm (N = 80) |
  | 7.546 | 7.544, 7.545 (rum och trädgård) | fotbollsplan 105 m × 68 m i skala 1:1 000 |
  | 7.92 c | (”hur många cm motsvarar 1 cm”, bara skalans definition) | fönster 3,5 cm på ritningen (87,5 cm) |
  | 7.537 | 7.97 (sjö på karta) | naturreservat (7.97 har en sjö i figuren) |
  | 7.210–7.213 | varandra (”två likformiga figurer har …”) | affisch, trädgårdsland, fotokopia, pizza |

- Sammanhang: 7.02 (duschvägg), 7.93 (namnskyltar), 7.96 (ramp på en scen), 7.98 (vandringsled), 7.99 (garage),
  7.202 (cykelväg), 7.203 (camping och badplats), 7.207 (hus), 7.208 (motorcykel), 7.411 (vardagsrum), 7.414 (skruv),
  7.538 (carport).
- ”Svara i …” står inte längre i uppgiftstexten (7.92, 7.94, 7.202, 7.206, 7.207, 7.411–7.415, 7.526, 7.538,
  7.544–7.546, 7.797) utan i kgInstruktion eller svarEtiketter. svarEnhet på alla numeriska svar.
- Låsta värden behålls: 7.700–7.713 (ma1-geometri-variation-2026-10-24: svar, figurer, inga samma svar som andra
  kort i området), texten ”5 m lång och 3 m bred” i 7.545 och alternativen i 7.798 och 7.799
  (kvalitetslyft-fas4-ma1-2026-12-16).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-skala-likformighet-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'skala_likformighet'
CM_M = 'Centimeter till meter'
M_CM = 'Meter till centimeter'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def bt(g, *par):
    """Byt fraser i den gamla uppgiftstexten (figuren behålls). Mellanslag matchar även hårt mellanslag."""
    t = g['t']
    for gammal, ny in par:
        mon = re.escape(gammal).replace(r'\ ', '[ \u00a0]')
        assert len(re.findall(mon, t)) == 1, (g['id'], gammal)
        t = re.sub(mon, lambda _m: ny, t)
    return t


# --- Skala: från ritning eller karta till verklighet ----------------------------------------------------------------

def u_7_99(g):
    har(g, 'På en ritning i skala 1:50 är en vägg 8,6 cm lång.')
    steg = [li('Väggen är 50 gånger längre i verkligheten', mt(r'8{,}6\cdot50=430\text{ cm}')),
            li(CM_M, mt(r'430\text{ cm}=4{,}3\text{ m}'))]
    return dict(enkel(steg, 'Väggen är 4,3 m lång.', **tal(4.3, 'm')),
                t=bt(g, ('På en ritning i skala 1:50', 'På ritningen till ett garage i skala 1:50'), ('>rum<', '>garage<')))


def u_7_100(g):
    har(g, 'En ritning har skala 1:50. En sträcka är 4 cm på ritningen.')
    steg = [li('Sängen är 50 gånger längre i verkligheten', mt(r'4\cdot50=200\text{ cm}')),
            li(CM_M, mt(r'200\text{ cm}=2\text{ m}'))]
    return dict(enkel(steg, 'Sängen är 2 m lång.', 'Hur många centimeter i verkligheten motsvarar 1 cm på ritningen?',
                      **tal(2, 'm')),
                t=bt(g, ('En ritning har skala 1:50. En sträcka är 4 cm på ritningen. Hur lång är den i verkligheten?',
                         'På en möbleringsritning i skala 1:50 är en säng 4 cm lång. Hur lång är sängen i verkligheten?'),
                     ('>rum<', '>säng<')))


def u_7_411(g):
    har(g, 'På en ritning i skala 1:50 är en vägg 12 cm lång.')
    steg = [li('Skala 1:50: 1 cm på ritningen är 50 cm i verkligheten', mt(r'12\cdot50=600\text{ cm}')),
            li(CM_M, mt(r'600\text{ cm}=6\text{ m}'))]
    return dict(enkel(steg, 'Väggen är 6 m lång.', 'Hur lång blir varje centimeter på ritningen i verkligheten?',
                      kgInstruktion='Svara i meter.', **tal(6, 'm')),
                t=bt(g, ('På en ritning i skala 1:50', 'På ritningen av ett vardagsrum i skala 1:50'),
                     (' Svara i meter.', '')))


def u_7_206(g):
    har(g, 'En ritning har skalan 1:50. En sträcka är 8 cm på ritningen.')
    steg = [li('Skala 1:200: gången är 200 gånger längre i verkligheten', mt(r'6{,}5\cdot200=1\,300\text{ cm}')),
            li(CM_M, mt(r'1\,300\text{ cm}=13\text{ m}'))]
    return dict(enkel(steg, 'Gången är 13 m lång.', 'Räkna först i centimeter och byt till meter sist.',
                      kgInstruktion='Svara i meter.', **tal(13, 'm')),
                t=bt(g, ('En ritning har skalan 1:50. En sträcka är 8 cm på ritningen. Hur lång är sträckan i '
                         'verkligheten? Svara i m.',
                         'På en trädgårdsritning i skala 1:200 är en gång 6,5 cm lång. Hur lång är gången i '
                         'verkligheten?'),
                     ('>rum<', '>trädgård<'), ('>8 cm<', '>6,5 cm<'), ('>Skala 1:50<', '>Skala 1:200<')))


def u_7_96(g):
    har(g, 'På en ritning i skala 1:40 är en detalj 7,5 cm lång.')
    steg = [li('Skala 1:40: rampen är 40 gånger längre i verkligheten', mt(r'7{,}5\cdot40=300\text{ cm}')),
            li(CM_M, mt(r'300\text{ cm}=3{,}0\text{ m}'))]
    return enkel(steg, 'Rampen är 3,0 m lång.', 'Hur många centimeter i verkligheten är 1 cm på ritningen?',
                 t='På en ritning av en scen i skala 1:40 är en ramp 7,5 cm lång. Hur lång är rampen i verkligheten?',
                 kgInstruktion='Svara i meter.', **tal(3, 'm'))


def u_7_101(g):
    har(g, 'En modellbil är i skala 1:18 och är 24 cm lång.')
    steg = [li('Den riktiga bilen är 18 gånger längre än modellen', mt(r'24\cdot18=432\text{ cm}')),
            li(CM_M, mt(r'432\text{ cm}=4{,}32\text{ m}'))]
    return enkel(steg, 'Bilen är 4,32 m lång.', **tal(4.32, 'm'))


def u_7_415(g):
    har(g, 'En modell av en båt är byggd i skala 1:20 och är 45 cm lång.')
    steg = [li('Båten är 20 gånger längre än modellen', mt(r'45\cdot20=900\text{ cm}')),
            li(CM_M, mt(r'900\text{ cm}=9\text{ m}'))]
    return dict(enkel(steg, 'Båten är 9 m lång.', 'I skala 1:20 är den riktiga båten 20 gånger så lång som modellen.',
                      kgInstruktion='Svara i meter.', **tal(9, 'm')),
                t=bt(g, (' Svara i meter.', '')))


def u_7_706(g):
    har(g, 'Ett modelltåg är byggt i skala 1:87.')
    steg = [li('Det riktiga loket är 87 gånger längre', mt(r'17\cdot87=1\,479\text{ cm}')),
            li(CM_M, mt(r'1\,479\text{ cm}\approx14{,}8\text{ m}'))]
    return enkel(steg, 'Loket är ungefär 14,8 m långt.', **tal(14.79, 'm'))


def u_7_98(g):
    har(g, 'På en karta i skala 1:25 000 är avståndet mellan två platser 7,2 cm.')
    steg = [li('Skala 1:25 000: 1 cm på kartan är 25 000 cm', mt(r'7{,}2\cdot25\,000=180\,000\text{ cm}')),
            li('Centimeter till meter och sedan till kilometer', mt(r'180\,000\text{ cm}=1\,800\text{ m}=1{,}8\text{ km}'))]
    return dict(enkel(steg, 'Leden är 1,8 km lång.', **tal(1.8, 'km')),
                t=bt(g, ('På en karta i skala 1:25 000 är avståndet mellan två platser 7,2 cm. Hur långt är det i '
                         'verkligheten?',
                         'På en vandringskarta i skala 1:25 000 är leden mellan två rastplatser 7,2 cm. Hur lång är '
                         'leden i verkligheten?')))


def u_7_202(g):
    har(g, 'En karta har skalan 1:50 000. En sträcka är 3,2 cm på kartan.')
    steg = [li('Skala 1:50 000: multiplicera med 50 000', mt(r'3{,}2\cdot50\,000=160\,000\text{ cm}')),
            li('Centimeter till kilometer: 1 km = 100 000 cm', mt(r'\frac{160\,000}{100\,000}=1{,}6\text{ km}'))]
    return dict(enkel(steg, 'Cykelvägen är 1,6 km lång.', kgInstruktion='Svara i km.', **tal(1.6, 'km')),
                t=bt(g, ('En karta har skalan 1:50 000. En sträcka är 3,2 cm på kartan. Hur lång är sträckan i '
                         'verkligheten? Svara i km.',
                         'På en cykelkarta i skala 1:50 000 är cykelvägen mellan två byar 3,2 cm. Hur lång är '
                         'cykelvägen i verkligheten?')))


def u_7_412(g):
    har(g, 'På en karta i skala 1:25 000 är avståndet mellan två platser 4 cm.')
    steg = [li('Skala 1:10 000: multiplicera med 10 000', mt(r'4\cdot10\,000=40\,000\text{ cm}')),
            li('Centimeter till meter: dela med 100', mt(r'\frac{40\,000}{100}=400\text{ m}'))]
    return dict(enkel(steg, 'Det är 400 m mellan kontrollerna.', 'Hur många meter i verkligheten är 1 cm på kartan?',
                      kgInstruktion='Svara i meter.', **tal(400, 'm')),
                t=bt(g, ('På en karta i skala 1:25 000 är avståndet mellan två platser 4 cm. Hur långt är det i '
                         'verkligheten? Svara i km.',
                         'På en orienteringskarta i skala 1:10 000 är det 4 cm mellan två kontroller. Hur långt är det '
                         'mellan kontrollerna i verkligheten?'),
                     ('>Skala 1:25 000<', '>Skala 1:10 000<')))


def u_7_705(g):
    har(g, 'På en karta i skala 1:500 000 är det 12 cm mellan två städer.')
    steg = [li('Skala 1:500 000: multiplicera med 500 000', mt(r'12\cdot500\,000=6\,000\,000\text{ cm}')),
            li('Centimeter till kilometer: 1 km = 100 000 cm', mt(r'\frac{6\,000\,000}{100\,000}=60\text{ km}'))]
    return enkel(steg, 'Det är 60 km mellan städerna.')


def u_7_700(g):
    har(g, 'Skalstocken visar att 2 cm motsvarar 1 km.')
    steg = [li('Skalstocken: 2 cm på kartan är 1 km', mt(r'1\text{ cm}\to\frac{1}{2}\text{ km}=0{,}5\text{ km}')),
            li('5 cm på kartan', mt(r'5\cdot0{,}5=2{,}5\text{ km}'))]
    return enkel(steg, 'Det är 2,5 km mellan A och B.')


def u_7_797(g):
    har(g, 'En husritning har kopierats i mindre format.')
    steg = [li('Läs skalstocken på kopian', p('30 mm på kopian motsvarar 6 m i verkligheten.'),
               mt(r'\frac{6\text{ m}}{30}=0{,}2\text{ m per mm}')),
            li('Räkna om bänkens längd', mt(r'12\cdot0{,}2=2{,}4\text{ m}'))]
    return dict(enkel(steg, 'Bänken är 2,4 m lång.', kgInstruktion='Svara i meter.'),
                t=bt(g, (' Svara i meter.', '')))


# --- Skala: från verklighet till ritning ----------------------------------------------------------------------------

def u_7_94(g):
    har(g, 'En bil är 4,6 m lång i verkligheten.')
    steg = [li(M_CM, mt(r'4{,}6\text{ m}=460\text{ cm}')),
            li('Modellen i skala 1:20 är 20 gånger kortare', mt(r'\frac{460}{20}=23\text{ cm}'))]
    return dict(enkel(steg, 'Modellen blir 23 cm lång.', kgInstruktion='Svara i centimeter.', **tal(23, 'cm')),
                t=bt(g, (' Svara i centimeter.', '')))


def u_7_207(g):
    har(g, 'En vägg är 12 m lång i verkligheten.')
    steg = [li(M_CM, mt(r'12\text{ m}=1\,200\text{ cm}')),
            li('På ritningen är allt 100 gånger kortare', mt(r'\frac{1\,200}{100}=12\text{ cm}'))]
    return dict(enkel(steg, 'Långsidan blir 12 cm på ritningen.', kgInstruktion='Svara i centimeter.',
                      **tal(12, 'cm')),
                t=bt(g, ('En vägg är 12 m lång i verkligheten. Hur lång blir väggen på en ritning i skala 1:100? '
                         'Svara i centimeter.',
                         'Ett hus är 12 m långt. Hur lång blir husets långsida på en ritning i skala 1:100?')))


def u_7_413(g):
    har(g, 'Ett rum är 4,2 m långt.')
    steg = [li(M_CM, mt(r'1{,}7\text{ m}=170\text{ cm}')),
            li('På ritningen är badkaret 20 gånger kortare', mt(r'\frac{170}{20}=8{,}5\text{ cm}'))]
    return dict(enkel(steg, 'Badkaret blir 8,5 cm på ritningen.',
                      'Ska du multiplicera eller dividera med 20 när du går från verklighet till ritning?',
                      kgInstruktion='Svara i centimeter.', **tal(8.5, 'cm')),
                t=bt(g, ('Ett rum är 4,2 m långt. Hur långt blir det på en ritning i skala 1:100? Svara i cm.',
                         'Ett badkar är 1,7 m långt. Hur långt blir det på en badrumsritning i skala 1:20?'),
                     ('>4,2 m i verkligheten<', '>1,7 m i verkligheten<'), ('>Skala 1:100<', '>Skala 1:20<')))


def u_7_538(g):
    har(g, 'En vägg är 7,2 m lång.')
    steg = [li(M_CM, mt(r'7{,}2\text{ m}=720\text{ cm}')),
            li('Dela med 50 för att få längden på ritningen', mt(r'\frac{720}{50}=14{,}4\text{ cm}'))]
    return enkel(steg, 'Carporten blir 14,4 cm lång på ritningen.',
                 t='En carport är 7,2 m lång. Hur lång blir den på en ritning i skala 1:50?',
                 kgInstruktion='Svara i centimeter.', **tal(14.4, 'cm'))


def _sidor(g, steg, svar, ratt, t=None):
    d = enkel(steg, svar, kgInstruktion='Svara i centimeter. Ange längden först.', rättSvar=ratt,
              tolerans=1e-9, svarEnhet=['cm', 'cm'])
    d['t'] = t or bt(g, (' Svara i centimeter.', ''))
    return d


def u_7_544(g):
    har(g, 'Ett badrum är 4,2 m långt och 2,6 m brett.')
    steg = [li(M_CM, mt(r'4{,}2\text{ m}=420\text{ cm}'), mt(r'2{,}6\text{ m}=260\text{ cm}')),
            li('Skala 1:50: dela de verkliga måtten med 50', mt(r'\frac{420}{50}=8{,}4\text{ cm}'),
               mt(r'\frac{260}{50}=5{,}2\text{ cm}'))]
    return _sidor(g, steg, 'Badrummet blir 8,4 cm långt och 5,2 cm brett på ritningen.', [8.4, 5.2])


def u_7_545(g):
    har(g, 'En trädgård är 5 m lång och 3 m bred.')
    steg = [li('Skala 1:100: 1 cm på ritningen är 100 cm = 1 m i verkligheten',
               p('Varje meter i trädgården blir alltså 1 cm på ritningen.')),
            li('Sidorna på ritningen', mt(r'5\text{ m}\to5\text{ cm}'), mt(r'3\text{ m}\to3\text{ cm}'))]
    return _sidor(g, steg, 'Trädgården blir 5 cm lång och 3 cm bred på ritningen.', [5, 3])


def u_7_546(g):
    har(g, 'Ett rum är 3,6 m långt och 2,4 m brett.')
    steg = [li(M_CM, mt(r'105\text{ m}=10\,500\text{ cm}'), mt(r'68\text{ m}=6\,800\text{ cm}')),
            li('Skala 1:1 000: dela de verkliga måtten med 1 000', mt(r'\frac{10\,500}{1\,000}=10{,}5\text{ cm}'),
               mt(r'\frac{6\,800}{1\,000}=6{,}8\text{ cm}'))]
    t = bt(g, ('Ett rum är 3,6 m långt och 2,4 m brett.', 'En fotbollsplan är 105 m lång och 68 m bred.'),
           ('aria-label="Rum sett ovanifrån, 3,6 m långt och 2,4 m brett."',
            'aria-label="Fotbollsplan sedd ovanifrån, 105 m lång och 68 m bred."'),
           ('<title>Rum sett ovanifrån, 3,6 m långt och 2,4 m brett.', '<title>Fotbollsplan sedd ovanifrån, 105 m lång och 68 m bred.'),
           ('>3,6 m<', '>105 m<'), ('>2,4 m<', '>68 m<'),
           ('Det ska ritas i skala 1:20. Hur långa blir sidorna på ritningen? Svara i centimeter.',
            'Den ska ritas i skala 1:1 000. Hur långa blir sidorna på ritningen?'))
    return _sidor(g, steg, 'Planen blir 10,5 cm lång och 6,8 cm bred på ritningen.', [10.5, 6.8], t)


# --- Bestäm skalan -------------------------------------------------------------------------------------------------

def u_7_02(g):
    har(g, 'På en ritning är en verklig sträcka på 2,0 m avbildad som 5,0 cm.')
    steg = [li('Samma enhet för båda längderna', mt(r'2{,}0\text{ m}=200\text{ cm}')),
            li('Skala = ritning : verklighet', mt(r'5{,}0:200=1:40'), p('Dela båda talen med 5.'))]
    return enkel(steg, 'Skalan är 1:40.',
                 t='På en ritning av ett badrum är duschväggen 5,0 cm bred. I verkligheten är den 2,0 m bred. '
                   'Vilken skala har ritningen?')


def u_7_203(g):
    har(g, 'En verklig sträcka är 1,5 km och mäter 6,0 cm på en karta.')
    return dict(t=bt(g, ('En verklig sträcka är 1,5 km och mäter 6,0 cm på en karta. Bestäm kartans skala.',
                         'Det är 1,5 km från en camping till en badplats. På en karta är avståndet 6,0 cm. Vilken skala '
                         'har kartan?')))


def u_7_209(g):
    har(g, 'En sträcka som är 1,5 m i verkligheten är 6,0 cm på en ritning.')
    steg = [li(M_CM, mt(r'2{,}1\text{ m}=210\text{ cm}')),
            li('Förhållandet ritning : verklighet', mt(r'7{,}0:210')),
            li('Dela båda talen med 7,0', mt(r'7{,}0:210=1:30'))]
    return enkel(steg, 'Skalan är 1:30.',
                 'Skriv båda längderna i centimeter. Hur många centimeter i verkligheten motsvarar 1 cm på ritningen?',
                 t='En soffa är 2,1 m lång. På en möbleringsritning är den 7,0 cm. Vilken skala har ritningen?',
                 rättSvar='1:30')


def u_7_416(g):
    har(g, 'En altan är 3,6 m bred och ritas 7,2 cm bred.')
    steg = [li(M_CM, mt(r'3{,}6\text{ m}=360\text{ cm}')),
            li('N är den verkliga längden delad med längden på ritningen', mt(r'N=\frac{360}{4{,}5}=80'))]
    return dict(enkel(steg, 'N = 80, alltså skala 1:80.',
                      'Hur många centimeter i verkligheten motsvarar 1 cm på ritningen?', rättSvar=80),
                t=bt(g, ('En altan är 3,6 m bred och ritas 7,2 cm bred. Skalan är 1:N.',
                         'En altan är 3,6 m bred. På en bygglovsritning är den 4,5 cm bred. Ritningens skala är 1:N.'),
                     ('>7,2 cm<', '>4,5 cm<')))


def u_7_707(g):
    har(g, 'På en ritning är en dörr 1,8 cm bred.')
    steg = [li('Hur många gånger bredare är dörren i verkligheten?', mt(r'\frac{90}{1{,}8}=50')),
            li('Skriv skalan', p('1 cm på ritningen motsvarar 50 cm i verkligheten.'))]
    return enkel(steg, 'Skalan är 1:50.')


def u_7_414(g):
    har(g, 'En maskindetalj är 3 mm lång i verkligheten och ritas 15 mm lång.')
    steg = [li('Förstoring: längden på bilden delad med den verkliga längden', mt(r'\frac{15}{3}=5')),
            li('Skriv skalan', p('Bilden är 5 gånger större än skruven, så skalan är 5:1.'))]
    return enkel(steg, 'k = 5.', 'Hur många gånger större är skruven på bilden än i verkligheten?',
                 t='En skruv är 3 mm bred. I en reservdelskatalog är den ritad förstorad och 15 mm bred. Skalan är '
                   'k:1. Bestäm k.')


def u_7_709(g):
    har(g, 'Ett foto som är 10 cm × 15 cm förstoras till 20 cm × 30 cm.')
    steg = [li('Jämför motsvarande sidor', mt(r'\frac{20}{10}=2\qquad\frac{30}{15}=2')),
            li('Vid förstoring står bildens tal först', p('Den nya bilden är 2 gånger större än originalet.'))]
    return enkel(steg, 'Skalan är 2:1.')


def u_7_703(g):
    har(g, 'En ritning är gjord i skala 1:50. Vad betyder det?')
    alt = [dict(a) for a in g['alternativ']]
    assert alt[3]['txt'] == '1 m på ritningen motsvarar 50 m i verkligheten', alt[3]
    alt[3].update(txt='1 cm på ritningen motsvarar 50 m i verkligheten',
                  kommentar='50 m är 5 000 cm. Då vore skalan 1:5 000.')
    steg = [li('Första talet gäller ritningen, det andra verkligheten',
               p('1 cm på ritningen motsvarar 50 cm i verkligheten. Allt på ritningen är 50 gånger mindre.'))]
    return enkel(steg, '1 cm på ritningen motsvarar 50 cm i verkligheten.', alternativ=alt)


def u_7_798(g):
    har(g, 'På en monteringsritning är ett beslag förstorat.')
    steg = [li('Jämför samma avstånd', p('Skalan anges som längden på ritningen mot den verkliga längden: 54:18.')),
            li('Förkorta förhållandet: dela båda talen med 18', mt(r'54:18=3:1'))]
    return enkel(steg, 'Skalan är 3:1.')


def u_7_799(g):
    har(g, 'En scen är 12 m bred.')
    steg = [li('Gränsen för ritningens bredd',
               p('12 m är 1 200 cm. För att få plats på 16 cm måste längderna delas med minst 1 200/16 = 75.')),
            li('Pröva skalorna i listan',
               p('1:50 ger 24 cm, som är för brett. 1:80 ger 15 cm, 1:100 ger 12 cm och 1:200 ger 6 cm. '
                 'Av dem som får plats ger 1:80 den största ritningen.'))]
    return enkel(steg, 'Skala 1:80.')


def u_7_801(g):
    har(g, 'På en planritning i skala 1:100 ligger två rör 26 mm från varandra')
    steg = [li('Det verkliga avståndet (skala 1:100)', mt(r'26\cdot100=2\,600\text{ mm}=260\text{ cm}')),
            li('Detaljritningens skala', mt(r'\frac{260}{13}=20'), p('13 cm på detaljritningen motsvarar 260 cm.'))]
    return enkel(steg, 'Skalan är 1:20, så talet i rutan är 20.')


def u_7_11(g):
    har(g, 'På en karta är en väg som i verkligheten är 1,6 km lång 4,0 cm på kartan.')
    a = [li('Samma enhet: kilometer till centimeter', mt(r'1{,}6\text{ km}=160\,000\text{ cm}')),
         li('Verklig längd per centimeter på kartan', mt(r'\frac{160\,000}{4{,}0}=40\,000\text{ cm}'))]
    b = [li('Skala 1:40 000: multiplicera med 40 000', mt(r'8{,}5\cdot40\,000=340\,000\text{ cm}')),
         li('Centimeter till kilometer', mt(r'340\,000\text{ cm}=3\,400\text{ m}=3{,}4\text{ km}'))]
    d = flerdel([('', a, 'Skalan är 1:40 000.',
                  'Skriv 1,6 km i centimeter. Hur många centimeter i verkligheten motsvarar 1 cm på kartan?', ''),
                 ('', b, 'Vägen är 3,4 km lång.',
                  'Hur många centimeter i verkligheten motsvarar 1 cm på kartan? Använd det för 8,5 cm.', '',
                  {'svarEnhet': 'km'})],
                g=g, ledtrad='Bestäm först hur många centimeter i verkligheten som motsvarar 1 cm på kartan.')
    d['svarEnhet'] = [None, 'km']
    return d


def u_7_205(g):
    har(g, 'Samma verkliga väg ritas på två kartor')
    steg = [li('Mindre tal efter kolon ger större bild',
               p('På 1:20 000-kartan motsvarar 1 cm bara 20 000 cm i verkligheten, så vägen tar mer plats där.')),
            li('Jämför skalornas tal', mt(r'\frac{50\,000}{20\,000}=2{,}5'))]
    return enkel(steg, 'Vägen blir längst på kartan i skala 1:20 000, 2,5 gånger så lång som på den andra.')


def u_7_204(g):
    har(g, 'Isak räknar 4,5·100 000 = 450 000')
    steg = [li('Skalan jämför längder i samma enhet',
               p('Kartsträckan 4,5 cm är mätt i centimeter, så 4,5 · 100 000 = 450 000 är också centimeter.')),
            li('Från centimeter till kilometer', mt(r'450\,000\text{ cm}=4\,500\text{ m}=4{,}5\text{ km}'))]
    return enkel(steg, 'Produkten 450 000 är i centimeter, inte meter.')


# --- Ritningar med flera mått --------------------------------------------------------------------------------------

def u_7_12(g):
    har(g, 'Ett rektangulärt rum mäter 6,0 cm × 4,0 cm på en ritning i skala 1:100.')
    steg = [li('Skala 1:100: 1 cm på ritningen är 100 cm = 1 m',
               mt(r'6{,}0\text{ cm}\to6{,}0\text{ m}'), mt(r'4{,}0\text{ cm}\to4{,}0\text{ m}')),
            li('Rektangelns area: längd · bredd', mt(r'6{,}0\cdot4{,}0=24\text{ m}^2'))]
    return enkel(steg, 'Rummet är 24 m².', **tal(24, 'm²'))


def u_7_92(g):
    har(g, 'En ritning är gjord i skala 1:25.')
    a = [li('Skala 1:25: verklig längd = längd på ritningen · 25', mt(r'12{,}4\cdot25=310\text{ cm}')),
         li(CM_M, mt(r'310\text{ cm}=3{,}1\text{ m}'))]
    b = [li(M_CM, mt(r'2{,}00\text{ m}=200\text{ cm}')),
         li('Från verklighet till ritning: dela med 25', mt(r'\frac{200}{25}=8\text{ cm}'))]
    c = [li('Fönstret är 25 gånger bredare i verkligheten', mt(r'3{,}5\cdot25=87{,}5\text{ cm}'))]
    fraga_c = 'Ett fönster är 3,5 cm brett på ritningen. Hur brett är det i verkligheten?'
    d = flerdel([('', a, 'Väggen är 3,1 m lång.', 'Varje centimeter på ritningen är 25 cm i verkligheten.', '',
                  {'kgInstruktion': 'Svara i meter.', 'svarEnhet': 'm'}),
                 ('', b, 'Dörren blir 8 cm bred på ritningen.',
                  'Du går från verklighet till ritning. Ska du multiplicera eller dividera med 25?', '',
                  {'kgInstruktion': 'Svara i centimeter.', 'svarEnhet': 'cm'}),
                 ('', c, 'Fönstret är 87,5 cm brett.', 'Multiplicera måttet på ritningen med 25.', '',
                  {'svarEnhet': 'cm'})],
                g=g, byt=[('En ritning är gjord i skala 1:25.', 'En ritning av ett sovrum är gjord i skala 1:25.'),
                          (' Svara i meter.', ''), (' Svara i centimeter.', ''),
                          ('Hur många centimeter i verkligheten motsvarar 1 cm på ritningen?', fraga_c)],
                ledtrad='Skala 1:25 betyder att 1 cm på ritningen motsvarar 25 cm i verkligheten.')
    d.update(rättSvar=[3.1, 8, 87.5], tolerans=1e-9, svarFormat=['numeriskt'] * 3, svarEnhet=['m', 'cm', 'cm'],
             svarEtiketter=['a) Väggens längd (m)', 'b) Dörrens bredd (cm)', 'c) Fönstrets bredd (cm)'])
    return d


def u_7_95(g):
    har(g, 'På en planritning i skala 1:50 mäter ett rum 8,4 cm × 6,2 cm.')
    steg = [li('Rummets verkliga mått (skala 1:50)', mt(r'8{,}4\cdot50=420\text{ cm}=4{,}2\text{ m}'),
               mt(r'6{,}2\cdot50=310\text{ cm}=3{,}1\text{ m}')),
            li('Golvyta = rummets area − skåpets area', mt(r'4{,}2\cdot3{,}1-1{,}2\cdot0{,}6'),
               mt(r'=13{,}02-0{,}72=12{,}30\text{ m}^2')),
            li('8 % extra för spill: multiplicera med 1,08', mt(r'12{,}30\cdot1{,}08\approx13{,}28\text{ m}^2')),
            li('Antal paket avrundas uppåt till hela paket', mt(r'\frac{13{,}28}{2{,}2}\approx6{,}04'),
               p('6 paket räcker inte, så det behövs 7.'))]
    return enkel(steg, 'Det behövs 7 paket.', **tal(7, 'paket'))


def u_7_26(g):
    har(g, 'En planritning är gjord i skala 1:50 men skrivs ut förminskad till 80 % av originalets längd och bredd.')
    a = [li('Utskriften är förminskad till 80 %',
            p('1 cm på utskriften motsvarar 1/0,80 = 1,25 cm på originalet.')),
         li('Originalets skala 1:50 gäller för de 1,25 cm', mt(r'1{,}25\cdot50=62{,}5\text{ cm}'),
            p('1 cm på utskriften motsvarar alltså 62,5 cm i verkligheten.'))]
    b = [li('Skala 1:62,5: multiplicera med 62,5', mt(r'6{,}4\cdot62{,}5=400\text{ cm}=4{,}0\text{ m}'),
            mt(r'4{,}8\cdot62{,}5=300\text{ cm}=3{,}0\text{ m}')),
         li('Rummets area', mt(r'4{,}0\cdot3{,}0=12\text{ m}^2'))]
    c = [li('Felaktig beräkning med skala 1:50', mt(r'6{,}4\cdot50=320\text{ cm}=3{,}2\text{ m}'),
            mt(r'4{,}8\cdot50=240\text{ cm}=2{,}4\text{ m}'), mt(r'3{,}2\cdot2{,}4=7{,}68\text{ m}^2')),
         li('Skillnaden i procent av den rätta arean', mt(r'\frac{12-7{,}68}{12}=0{,}36=36\ \%')),
         li('Kontroll med areaskalan \\(0{,}80^2\\)', mt(r'1-0{,}80^2=1-0{,}64=0{,}36'))]
    return flerdel([('', a, 'Utskriftens skala är 1:62,5.',
                     '80 % gäller längderna. Hur lång sträcka på originalet motsvarar 1 cm på utskriften?', ''),
                    ('', b, 'Rummet är 12 m².', 'Använd utskriftens skala för båda måtten och räkna sedan ut arean.',
                     ''),
                    ('', c, 'Arean blir 36 % för liten.',
                     'Räkna ut den area man får med skala 1:50 och jämför med den rätta arean.', '')], g=g,
                   # Ordet ”förminskas” låg över kanten på den vänstra ritningen. Det flyttas upp över pilen.
                   byt=[('<text x="212" y="92"', '<text x="215" y="34"'),
                        ('font-family="monospace"', 'font-family="Arial,sans-serif"')])


def u_7_800(g):
    har(g, 'Arean på papperet är 32 cm².')
    steg = [li('Arean som motsvarar en ruta på 1 cm²',
               p('En centimeter på papperet är 0,50 m i förrådet. En kvadratcentimeter motsvarar därför '
                 '0,50 · 0,50 = 0,25 m².')),
            li('Hela golvet', mt(r'36\cdot0{,}25=9\text{ m}^2'))]
    return dict(enkel(steg, 'Golvet är 9 m².', rättSvar=9), t=bt(g, ('32 cm²', '36 cm²')))


# --- Likformighet, areaskala och volymskala ------------------------------------------------------------------------

def u_7_93(g):
    har(g, 'Två likformiga skyltar har areorna 80 cm² respektive 180 cm².')
    steg = [li('Areaskalan från den lilla till den stora skylten', mt(r'\frac{180}{80}=2{,}25')),
            li('Längdskalan är kvadratroten ur areaskalan', mt(r'k=\sqrt{2{,}25}=1{,}5')),
            li('Textens bredd på den stora skylten', mt(r'5{,}0\cdot1{,}5=7{,}5\text{ cm}'))]
    return dict(enkel(steg, 'Texten är 7,5 cm bred på den stora skylten.', **tal(7.5, 'cm')),
                t=bt(g, ('Två likformiga skyltar har areorna 80 cm² respektive 180 cm². En viss längd på den mindre '
                         'skylten är 5,0 cm.',
                         'Två likformiga namnskyltar har areorna 80 cm² och 180 cm². Texten på den mindre skylten är '
                         '5,0 cm bred.'),
                     ('Hur lång är motsvarande sträcka på den större skylten?',
                      'Hur bred är texten på den större skylten?')))


def u_7_97(g):
    har(g, 'En sjö täcker 18 cm² på samma karta.')
    steg = [li('Samma enhet: kilometer till centimeter', mt(r'2{,}4\text{ km}=240\,000\text{ cm}')),
            li('Längdskalan', mt(r'\frac{240\,000}{6{,}0}=40\,000'), p('Kartans skala är 1:40 000.')),
            li('1 cm² på kartan är en kvadrat med sidan 0,4 km', mt(r'40\,000\text{ cm}=400\text{ m}=0{,}4\text{ km}'),
               mt(r'0{,}4\cdot0{,}4=0{,}16\text{ km}^2')),
            li('Sjöns area', mt(r'18\cdot0{,}16=2{,}88\text{ km}^2')),
            li('Varför arean inte multipliceras med 40 000',
               p('En yta har både längd och bredd, och båda blir 40 000 gånger större. Arean blir därför '
                 '40 000 · 40 000 = 40 000² gånger större. Multiplicerar man bara med 40 000 har man förstorat ytan '
                 'i en riktning.'))]
    return enkel(steg, 'Sjön är 2,88 km², ungefär 2,9 km².')


def u_7_537(g):
    har(g, 'På en karta i skala 1 : 25 000 har en sjö arean 6 cm².')
    steg = [li('1 cm på kartan i meter', mt(r'25\,000\text{ cm}=250\text{ m}')),
            li('1 cm² på kartan är en kvadrat med sidan 250 m', mt(r'250\cdot250=62\,500\text{ m}^2')),
            li('Naturreservatets area', mt(r'6\cdot62\,500=375\,000\text{ m}^2')),
            li('Kvadratmeter till hektar: dela med 10 000', mt(r'\frac{375\,000}{10\,000}=37{,}5\text{ hektar}')),
            li('Vanligt fel', p('Att bara multiplicera 6 cm² med 25 000. Både längd och bredd förstoras, så arean '
                                'ska multipliceras med 25 000².'))]
    return dict(enkel(steg, 'Naturreservatet är 37,5 hektar.', **tal(37.5, 'hektar')),
                t=bt(g, ('skala 1 : 25 000 har en sjö arean', 'skala 1:25 000 har ett naturreservat arean'),
                     ('Hur stor är sjöns verkliga area', 'Hur stor är naturreservatets verkliga area')))


def u_7_711(g):
    har(g, 'En park täcker 2 cm² på en karta i skala 1:10 000.')
    steg = [li('1 cm på kartan i meter', mt(r'10\,000\text{ cm}=100\text{ m}')),
            li('1 cm² på kartan är en kvadrat med sidan 100 m', mt(r'100\cdot100=10\,000\text{ m}^2')),
            li('Parkens area', mt(r'2\cdot10\,000=20\,000\text{ m}^2'))]
    return enkel(steg, 'Parken är 20 000 m².')


def u_7_210(g):
    har(g, 'Två likformiga figurer har längdskalfaktorn 2 från den mindre till den större.')
    steg = [li('Både bredd och höjd multipliceras med 2', mt(r'2\cdot2=2^2=4'),
               p('Arean är bredd · höjd, så den multipliceras med 2 två gånger.'))]
    return enkel(steg, 'Arean blir 4 gånger så stor.', 'Hur många av den gamla affischen ryms i den nya?',
                 t='En affisch förstoras så att både bredden och höjden blir dubbelt så stora. Hur många gånger så stor '
                   'blir affischens area?')


def u_7_211(g):
    har(g, 'Två likformiga figurer har areaskalfaktorn 9 från den mindre till den större.')
    steg = [li('Areaskalan är längdskalan i kvadrat', mt(r'k^2=9')),
            li('Längdskalan är kvadratroten ur areaskalan', mt(r'k=\sqrt9=3'))]
    return enkel(steg, 'Varje sida blir 3 gånger så lång.', 'Vilket tal gånger sig självt blir 9?',
                 t='Ett kvadratiskt trädgårdsland görs större så att arean blir 9 gånger så stor. Hur många gånger så '
                   'lång blir varje sida?')


def u_7_212(g):
    har(g, 'Två likformiga figurer har längdskalfaktorn 0,5 från den mindre till den större.')
    steg = [li('Areaskalan är längdskalan i kvadrat', mt(r'0{,}5^2=0{,}5\cdot0{,}5=0{,}25'),
               p('Kopian har en fjärdedel av originalets area.'))]
    return enkel(steg, 'Arean multipliceras med 0,25.', 'Både bredden och höjden multipliceras med 0,5.',
                 t='Ett foto kopieras förminskat, så att alla längder på kopian är 0,5 gånger originalets. Med vilket '
                   'tal ska originalets area multipliceras för att få kopians area?')


def u_7_213(g):
    har(g, 'Två likformiga figurer har areaskalfaktorn 2,25 från den mindre till den större.')
    steg = [li('Två cirklar är alltid likformiga', p('Areaskalan är därför längdskalan i kvadrat, och diametern är '
                                                     'en längd.'), mt(r'k^2=2{,}25')),
            li('Längdskalan är kvadratroten ur areaskalan', mt(r'k=\sqrt{2{,}25}=1{,}5'),
               p('Kontroll: \\(1{,}5\\cdot1{,}5=2{,}25\\).'))]
    return enkel(steg, 'Den stora pizzans diameter är 1,5 gånger så stor.',
                 'Arean ändras med längdskalan i kvadrat. Vilket tal i kvadrat blir 2,25?',
                 t='En stor pizza har 2,25 gånger så stor area som en liten pizza. Båda är runda. Hur många gånger så '
                   'stor är den stora pizzans diameter?')


def u_7_704(g):
    har(g, 'En kvadratisk bild med sidan 5 cm förstoras så att sidan blir 20 cm.')
    steg = [li('Längdskalan', mt(r'\frac{20}{5}=4')),
            li('Areaskalan är längdskalan i kvadrat', mt(r'4^2=16'),
               p('I figuren får 4 · 4 = 16 små kvadrater plats i den stora.'))]
    return enkel(steg, 'Arean blir 16 gånger större.')


def u_7_708(g):
    har(g, 'En modell av ett hus är byggd i skala 1:10.')
    steg = [li('Volymen beror på tre längder', p('Längd, bredd och höjd blir alla 10 gånger större.'),
               mt(r'10\cdot10\cdot10=10^3=1\,000'))]
    return enkel(steg, 'Det riktiga huset har 1 000 gånger så stor volym.')


def u_7_526(g):
    har(g, 'En segelbåt byggs först som modell i skala 1 : 20')
    steg = [li('Längdskala 1:20', p('Den riktiga båten är 20 gånger så lång, bred och hög som modellen.')),
            li('a) Areaskalan är \\(20^2\\)', mt(r'20^2=400'), mt(r'0{,}5\cdot400=200\text{ m}^2')),
            li('b) Vikten följer volymen, och volymskalan är \\(20^3\\)', mt(r'20^3=8\,000'),
               mt(r'3\cdot8\,000=24\,000\text{ kg}=24\text{ ton}')),
            li('Vikten växer mycket snabbare än seglet',
               p('Vikten blir 8 000 gånger större men seglets area bara 400 gånger. Därför kan man inte förstora en '
                 'modell som seglar bra rakt av.'))]
    return dict(enkel(steg, 'a) 200 m²  b) 24 ton'),
                t=bt(g, ('skala 1 : 20', 'skala 1:20'), ('Hur mycket väger den riktiga båten, i ton?',
                                                         'Hur mycket väger den riktiga båten?')),
                svarEtiketter=['a) Segelarea (m²)', 'b) Vikt (ton)'], tolerans=1e-9)


def u_7_417(g):
    har(g, 'Två likformiga rektanglar har sidorna 4 cm och 6 cm respektive 10 cm och x cm')
    steg = [li('Längdskalan från den lilla till den stora rektangeln', mt(r'k=\frac{10}{4}=2{,}5')),
            li('Sidan 6 cm motsvarar x', mt(r'x=6\cdot2{,}5=15\text{ cm}'))]
    return enkel(steg, 'x = 15 cm.', 'Hur många gånger längre är 10 cm än 4 cm? Samma tal gäller för alla sidor.')


def u_7_702(g):
    har(g, 'Trianglarna är likformiga.')
    steg = [li('Motsvarande sidor 3 och 6 ger skalfaktorn', p('Läs av motsvarande sidor i figuren.'),
               mt(r'k=\frac63=2')),
            li('Sidan x motsvarar sidan 5 i den lilla triangeln', mt(r'x=2\cdot5=10'))]
    return enkel(steg, 'x = 10.')


def u_7_710(g):
    har(g, 'De två rektanglarna är likformiga.')
    steg = [li('Längdskalan ur de motsvarande långsidorna', mt(r'k=\frac{20}{8}=2{,}5')),
            li('Höjden i den stora rektangeln', mt(r'x=2{,}5\cdot5=12{,}5\text{ cm}'))]
    return enkel(steg, 'Den stora rektangeln är 12,5 cm hög.')


def u_7_712(g):
    har(g, 'Två trianglar har vinklarna 40°, 60° och 80°')
    steg = [li('Jämför vinklarna', p('Båda trianglarna har vinklarna 40°, 60° och 80°. Bara ordningen i '
                                     'uppräkningen skiljer.')),
            li('Lika vinklar räcker för likformighet',
               p('Två trianglar med samma vinklar har samma form. Den ena är en förstoring eller förminskning av den '
                 'andra.'))]
    return enkel(steg, 'Ja, trianglarna är likformiga.')


def u_7_701(g):
    har(g, 'I en bok är en bild av en myra förstorad i skala 5:1.')
    steg = [li('Skala 5:1: bilden är 5 gånger större än myran', mt(r'\frac{4\text{ cm}}{5}=0{,}8\text{ cm}')),
            li('Centimeter till millimeter', mt(r'0{,}8\text{ cm}=8\text{ mm}'))]
    return enkel(steg, 'Myran är 8 mm lång.')


def u_7_713(g):
    har(g, 'Ett mikroskop förstorar 400 gånger.')
    steg = [li('Förstoringen 400 gånger: dela bildens storlek med 400', mt(r'\frac{2\text{ mm}}{400}=0{,}005\text{ mm}')),
            li('Kontroll', mt(r'0{,}005\cdot400=2\text{ mm}'))]
    return enkel(steg, 'Cellen är 0,005 mm.')


def u_7_208(g):
    har(g, 'En modell i skala 1:20 är 15 cm lång.')
    steg = [li('Skala 1:10 ger dubbelt så stora längder som 1:20',
               p('I skala 1:20 är modellen 1/20 av verkligheten och i skala 1:10 är den 1/10. Eftersom '
                 '1/10 = 2 · 1/20 blir den nya modellen dubbelt så lång.'), mt(r'15\cdot2=30\text{ cm}')),
            li('Kontroll via den verkliga längden', mt(r'15\cdot20=300\text{ cm}'),
               mt(r'\frac{300}{10}=30\text{ cm}'))]
    return enkel(steg, 'Den nya modellen blir 30 cm lång.',
                 t='En modell av en motorcykel i skala 1:20 är 15 cm lång. En ny modell av samma motorcykel ska '
                   'byggas i skala 1:10. Hur lång blir den nya modellen?', **tal(30, 'cm'))


# -------------------------------------------------------------------------------------------------------------------

def _procent(v):
    """Hårt mellanslag före %, så att det inte bryts på mobilen. Formler, figurer och taggar rörs inte."""
    if isinstance(v, str):
        return ''.join(d if d.startswith(('\\(', '\\[', '<svg')) else re.sub(r'(?<=\d) %', '\u00a0%', d)
                       for d in re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|<svg[\s\S]*?</svg>)', v))
    if isinstance(v, list):
        return [_procent(x) for x in v]
    if isinstance(v, dict):
        return {k: _procent(x) if k in ('t', 's', 'ledtrad', 'txt', 'kommentar', 'delar', 'alternativ') else x
                for k, x in v.items()}
    return v


ANDRINGAR = {k: (lambda f: lambda g: _procent(f(g)))(v) for k, v in andringar(globals()).items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
