r"""Påfyllnad Ma2 normalfördelning med digitala verktyg på nivå 2–3 (10 december 2026), omgång 43.

Användaren tycker att områdets nivå 4–5-kort är för svåra och vill ha fler kort på nivå 2–3. Här läggs 32 handskrivna
kort till (nivå 2: 18, nivå 3: 14). Nivå 2: en körning i Sannolikhetskalkylatorn (andel över, under eller i ett
intervall, eller en gräns/percentil) och högst ett enkelt steg till (procent, antal av ett stort material). Nivå 3: två
körningar eller en körning och ett steg som kräver eftertanke: jämföra två maskiner, betygsgränser åt båda hållen,
intäkt och garantikostnad, två ägg, före och efter en ny inställning, kvartilavstånd, ändring mellan två år, gräns ur
ett antal, andel långt från medelvärdet, lika långa intervall med olika andel, två grupper tillsammans och ett
pizzalöfte. Inga μ eller σ söks. Inga svar upprepar ett annat kort i området.
Logg: agent/MA2_NORMALFORDELNING_NIVA23_2026-12-10.md.

  python tools/bygg-ma2-normalfordelning-niva23-2026-12-10.py [--skriv] [--geogebra]
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location('nf39', HERE / 'bygg-ma2-normalfordelning-2026-12-10.py')
nf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(nf)   # bygg() körs bara som huvudprogram
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402

gg, sv, tx, GGJOBB = nf.gg, nf.sv, nf.tx, nf.GGJOBB
G = Omgang('normalfordelning_digitala_verktyg', 4, K2ABC, 'ma2 normalfördelning nivå 2-3 2026-12-10')
K = G.K
SO, GP = nf.SO, nf.GP


def pc(v, n=2):
    """Andel (0–1) som procent med n decimaler, som tal."""
    return round(v * 100, n)


def ptx(v, n=2):
    return tx(pc(v, n))


def andel(slug, beskr, mu, s, mode, a=None, b=None, forsta=True):
    return gg('ma2-nf2-' + slug, beskr, mu, s, mode, a=a, b=b, forsta=forsta)


def grans(slug, beskr, mu, s, mode, pr, forsta=True):
    return gg('ma2-nf2-' + slug, beskr, mu, s, mode, pr=pr, forsta=forsta)


def procentsteg(v, text):
    return li(r'Andelen i procent: \(' + tx(v) + r'=' + ptx(v) + r'\ \%\)', p(text))


def bygg():
    # ================================================================== nivå 2
    steg, v = andel('apple', 'äpplenas vikt', 150, 20, 'intervall', a=130, b=180)
    K(SO, 2, p('Vikten hos äpplena i en skörd är normalfördelad med medelvärdet 150 g och standardavvikelsen 20 g.')
      + p('Hur stor andel av äpplena väger mellan 130 g och 180 g?'),
      steg + [procentsteg(v, 'Andelen är större än hälften, eftersom intervallet innehåller medelvärdet.')],
      f'Cirka {sv(pc(v, 1))} % av äpplena väger mellan 130 g och 180 g.', 'Vilken knapp passar när andelen ligger mellan två gränser?',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    steg, v = andel('laddtid', 'laddtiderna', 95, 12, 'hoger', a=110)
    K(SO, 2, p('Tiden det tar att ladda en mobil från 0 % till 100 % är normalfördelad med medelvärdet 95 min och standardavvikelsen 12 min.')
      + p('Hur stor andel av laddningarna tar mer än 110 min?'),
      steg + [procentsteg(v, '110 min ligger drygt en standardavvikelse över medelvärdet, så andelen är liten.')],
      f'Cirka {sv(pc(v, 1))} % av laddningarna tar mer än 110 min.', 'Mer än 110 min: ligger andelen till höger eller till vänster om 110?',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    steg, v = andel('kor', 'mjölkmängden', 28, 4, 'vanster', b=22)
    n = v * 1200
    K(SO, 2, p('På en stor gård finns 1 200 kor. Mängden mjölk som en ko ger per dag är normalfördelad med medelvärdet 28 liter och standardavvikelsen 4 liter.')
      + p('Hur många av korna kan förväntas ge mindre än 22 liter per dag?'),
      steg + [li(r'Antalet: andelen gånger \(1\,200\)', mt(tx(v) + r'\cdot1\,200\approx' + tx(round(n, 1))))],
      f'Cirka {round(n)} kor kan förväntas ge mindre än 22 liter per dag.', 'Räkna först ut andelen. Hur många är det av 1 200?',
      round(n, 1), tol=1, mr=True, gg=True, enhet='kor', formaga=('procedur', 'modellering'))

    steg, v = grans('langdhopp', 'hopplängderna', 4.2, 0.4, 'hoger', 0.1)
    K(GP, 2, p('I en skoltävling i längdhopp är resultaten normalfördelade med medelvärdet 4,2 m och standardavvikelsen 0,4 m. '
               'De 10 % som hoppar längst får en medalj.')
      + p('Hur långt måste man minst hoppa för att få en medalj?'),
      steg + [li(r'De längsta hoppen ligger till höger: \(P(X\ge x)=0{,}1\)', mt(r'x\approx' + tx(round(v, 2)) + r'\ \text{m}'))],
      f'Man måste hoppa minst cirka {sv(round(v, 2))} m.', 'De 10 % längsta hoppen ligger till höger. Vilken knapp passar?',
      round(v, 2), enhet='m', tol=0.01, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = grans('matkasse', 'leveranstiderna', 38, 7, 'vanster', 0.9)
    K(GP, 2, p('En butik kör hem matkassar. Leveranstiden är normalfördelad med medelvärdet 38 min och standardavvikelsen 7 min. '
               'Butiken vill lova en tid som 90 % av leveranserna klarar.')
      + p('Vilken tid ska butiken lova?'),
      steg + [li(r'90 % av leveranserna ska ta högst \(x\) min: \(P(X\le x)=0{,}9\)', mt(r'x\approx' + tx(round(v, 1)) + r'\ \text{min}'))],
      f'Butiken ska lova cirka {sv(round(v, 1))} min.', '90 % ska klara tiden, det vill säga ha kortare tid. Ligger de till vänster eller till höger?',
      round(v, 1), enhet='min', tol=0.2, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = andel('reaktion', 'reaktionstiderna', 250, 45, 'vanster', b=200)
    K(SO, 2, p('I ett test trycker eleverna på en knapp så fort en lampa tänds. Reaktionstiden är normalfördelad med medelvärdet 250 ms och standardavvikelsen 45 ms.')
      + p('Hur stor andel av eleverna har en reaktionstid under 200 ms?'),
      steg + [procentsteg(v, 'Cirka var sjunde elev reagerar så snabbt.')],
      f'Cirka {sv(pc(v, 1))} % av eleverna har en reaktionstid under 200 ms.', 'Under 200 ms: andelen ligger till vänster om 200.',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    steg, v = andel('buss', 'förseningarna', 3, 1.5, 'hoger', a=6)
    K(SO, 2, p('En buss är ofta lite sen. Förseningen är normalfördelad med medelvärdet 3 min och standardavvikelsen 1,5 min.')
      + p('Hur stor andel av turerna är mer än 6 min sena?'),
      steg + [procentsteg(v, '6 min ligger två standardavvikelser över medelvärdet, så bara ett par procent av turerna är så sena.')],
      f'Cirka {sv(pc(v, 1))} % av turerna är mer än 6 min sena.', 'Mer än 6 min sen: andelen ligger till höger om 6.',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    steg, v = andel('lampa', 'lampornas livslängd', 1000, 80, 'hoger', a=900)
    K(SO, 2, p('Livslängden hos en sorts lampor är normalfördelad med medelvärdet 1 000 h och standardavvikelsen 80 h.')
      + p('Hur stor andel av lamporna håller minst 900 h?'),
      steg + [procentsteg(v, '900 h ligger under medelvärdet, så de flesta lamporna håller så länge.')],
      f'Cirka {sv(pc(v, 1))} % av lamporna håller minst 900 h.', 'Minst 900 h betyder 900 h eller mer.',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    steg, v = grans('dorr', 'männens längd', 180, 7, 'vanster', 0.95)
    K(GP, 2, p('Längden hos vuxna män i ett land är normalfördelad med medelvärdet 180 cm och standardavvikelsen 7 cm. '
               'En tillverkare av sängar vill att 95 % av männen ska vara kortare än sängen.')
      + p('Hur lång ska sängen minst vara?'),
      steg + [li(r'95 % ska vara kortare: \(P(X\le x)=0{,}95\)', mt(r'x\approx' + tx(round(v, 1)) + r'\ \text{cm}'))],
      f'Sängen ska vara minst cirka {sv(round(v, 1))} cm lång.', 'De 95 % kortaste ligger till vänster om gränsen.',
      round(v, 1), enhet='cm', tol=0.2, mr=True, gg=True, formaga=('procedur', 'modellering'))

    steg, v = andel('godis', 'påsarnas vikt', 205, 3, 'vanster', b=200)
    K(SO, 2, p('En fabrik fyller godispåsar som ska väga minst 200 g. Vikten är normalfördelad med medelvärdet 205 g och standardavvikelsen 3 g.')
      + p('Hur stor andel av påsarna väger för lite?'),
      steg + [procentsteg(v, 'För lite betyder under 200 g. Cirka var tjugonde påse väger för lite.')],
      f'Cirka {sv(pc(v, 1))} % av påsarna väger för lite.', 'Vilken vikt är för lite? Ligger de påsarna till vänster eller till höger?',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    steg, v = andel('flaska', 'flaskornas innehåll', 331, 2, 'hoger', a=335)
    n = v * 5000
    K(SO, 2, p('Ett bryggeri fyller 5 000 flaskor läsk. Mängden i en flaska är normalfördelad med medelvärdet 331 ml och standardavvikelsen 2 ml.')
      + p('Hur många av flaskorna kan förväntas innehålla mer än 335 ml?'),
      steg + [li(r'Antalet: andelen gånger \(5\,000\)', mt(tx(v) + r'\cdot5\,000\approx' + tx(round(n))))],
      f'Cirka {round(n)} flaskor kan förväntas innehålla mer än 335 ml.', 'Räkna först ut andelen. Hur många är det av 5 000?',
      round(n), tol=1, mr=True, gg=True, enhet='flaskor', formaga=('procedur', 'modellering'))

    steg, v = grans('lamm', 'lammens vikt', 4.5, 0.6, 'vanster', 0.25)
    K(GP, 2, p('Vikten hos nyfödda lamm på en gård är normalfördelad med medelvärdet 4,5 kg och standardavvikelsen 0,6 kg.')
      + p('Bestäm den 25:e percentilen för vikten.'),
      steg + [li(r'Den 25:e percentilen har 25 % under sig: \(P(X\le x)=0{,}25\)', mt(r'x\approx' + tx(round(v, 2)) + r'\ \text{kg}'))],
      f'Den 25:e percentilen är cirka {sv(round(v, 2))} kg.', 'Den 25:e percentilen är den vikt som 25 % av lammen väger mindre än.',
      round(v, 2), enhet='kg', tol=0.01, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = grans('somn', 'sömntiden', 7.6, 0.8, 'vanster', 0.75)
    K(GP, 2, p('Hur länge elever på en skola sover en natt före en skoldag är normalfördelat med medelvärdet 7,6 h och standardavvikelsen 0,8 h.')
      + p('Bestäm den 75:e percentilen för sömntiden.'),
      steg + [li(r'Den 75:e percentilen har 75 % under sig: \(P(X\le x)=0{,}75\)', mt(r'x\approx' + tx(round(v, 2)) + r'\ \text{h}'))],
      f'Den 75:e percentilen är cirka {sv(round(v, 2))} h.', 'Hur stor andel av eleverna sover kortare tid än den 75:e percentilen?',
      round(v, 2), enhet='h', tol=0.01, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = andel('tag', 'restiderna', 48, 3, 'intervall', a=45, b=50)
    K(SO, 2, p('Restiden för ett tåg mellan två städer är normalfördelad med medelvärdet 48 min och standardavvikelsen 3 min.')
      + p('Bestäm sannolikheten att en resa tar mellan 45 min och 50 min.'),
      steg + [li(r'Sannolikheten är andelen resor i intervallet: \(P(45\le X\le50)\)', mt(r'P\approx' + tx(round(v, 3))))],
      f'Sannolikheten är cirka {sv(round(v, 3))}.', 'Sannolikheten är lika stor som andelen av resorna. Vilken knapp passar?',
      round(v, 3), tol=0.002, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = grans('katt', 'katternas vikt', 4.8, 0.7, 'hoger', 0.3)
    K(GP, 2, p('Vikten hos katterna på ett katthem är normalfördelad med medelvärdet 4,8 kg och standardavvikelsen 0,7 kg.')
      + p('Bestäm den vikt som 30 % av katterna väger mer än.'),
      steg + [li(r'30 % ligger till höger om gränsen: \(P(X\ge x)=0{,}3\)', mt(r'x\approx' + tx(round(v, 2)) + r'\ \text{kg}'))],
      f'30 % av katterna väger mer än cirka {sv(round(v, 2))} kg.', 'Mer än gränsen: andelen ligger till höger.',
      round(v, 2), enhet='kg', tol=0.01, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = andel('tomat', 'plantornas höjd', 85, 9, 'intervall', a=80, b=100)
    n = v * 300
    K(SO, 2, p('I ett växthus finns 300 tomatplantor. Höjden är normalfördelad med medelvärdet 85 cm och standardavvikelsen 9 cm.')
      + p('Hur många av plantorna kan förväntas vara mellan 80 cm och 100 cm höga?'),
      steg + [li(r'Antalet: andelen gånger \(300\)', mt(tx(v) + r'\cdot300\approx' + tx(round(n, 1))))],
      f'Cirka {round(n)} plantor kan förväntas vara mellan 80 cm och 100 cm höga.', 'Räkna först ut andelen. Hur många är det av 300?',
      round(n, 1), tol=1, mr=True, gg=True, enhet='plantor', formaga=('procedur', 'modellering'))

    steg, v = andel('kyl', 'temperaturerna', 4.0, 0.7, 'hoger', a=5.5)
    K(SO, 2, p('Temperaturen i kylskåpen i en butik är normalfördelad med medelvärdet 4,0 °C och standardavvikelsen 0,7 °C. '
               'Ett kylskåp som är varmare än 5,5 °C måste justeras.')
      + p('Hur stor andel av kylskåpen måste justeras?'),
      steg + [procentsteg(v, 'Bara ett fåtal kylskåp är så varma.')],
      f'Cirka {sv(pc(v, 1))} % av kylskåpen måste justeras.', 'Varmare än 5,5 °C: andelen ligger till höger om 5,5.',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    steg, v = andel('vatten', 'vattenförbrukningen', 140, 25, 'intervall', a=100, b=150)
    K(SO, 2, p('Hur mycket vatten en person i en stad använder per dag är normalfördelat med medelvärdet 140 liter och standardavvikelsen 25 liter.')
      + p('Hur stor andel av personerna använder mellan 100 liter och 150 liter per dag?'),
      steg + [procentsteg(v, 'Intervallet ligger inte symmetriskt runt medelvärdet, så andelen måste räknas ut.')],
      f'Cirka {sv(pc(v, 1))} % av personerna använder mellan 100 och 150 liter per dag.', 'Vilken knapp passar när andelen ligger mellan två gränser?',
      pc(v), enhet='%', tol=0.06, mr=True, gg=True, formaga=('procedur',))

    # ================================================================== nivå 3
    stegA, vA = andel('maskinA', 'maskin A', 250, 3, 'vanster', b=245)
    stegB, vB = andel('maskinB', 'maskin B', 252, 5, 'vanster', b=245, forsta=False)
    q = K(SO, 3, p('Två maskiner fyller burkar med kaffe. Burkar som väger mindre än 245 g kasseras. Maskin A fyller med medelvärdet 250 g och '
                   'standardavvikelsen 3 g. Maskin B fyller med medelvärdet 252 g och standardavvikelsen 5 g. Vikten är normalfördelad.')
          + p('Hur stor andel av burkarna kasseras från maskin A och från maskin B?'),
          stegA + stegB + [li(r'Jämför andelarna', mt(r'A:\ ' + ptx(vA) + r'\ \%,\qquad B:\ ' + ptx(vB) + r'\ \%')
                              + p('Maskin B har högre medelvärde, men den större spridningen gör att fler burkar blir för lätta.'))],
          f'Från maskin A kasseras cirka {sv(pc(vA, 1))} % och från maskin B cirka {sv(pc(vB, 1))} %.',
          'Räkna ut andelen under 245 g för varje maskin. Byt μ och σ mellan körningarna.', [pc(vA), pc(vB)], mr=True, gg=True,
          formaga=('procedur', 'resonemang'))
    ordnad(q, [pc(vA), pc(vB)], ['maskin A', 'maskin B'], tol=0.06, enhet='%')

    stegA, gA = grans('betygA', 'gränsen för A', 58, 14, 'hoger', 0.15)
    stegF, gF = grans('betygF', 'gränsen för F', 58, 14, 'vanster', 0.25, forsta=False)
    q = K(GP, 3, p('Resultaten på ett prov är normalfördelade med medelvärdet 58 poäng och standardavvikelsen 14 poäng. '
                   'De 15 % som har högst resultat får betyget A, och de 25 % som har lägst resultat får betyget F.')
          + p('Bestäm poänggränsen för A och poänggränsen för F.'),
          stegA + [li(r'Gränsen för A: \(P(X\ge x)=0{,}15\)', mt(r'x\approx' + tx(round(gA, 1))))]
          + stegF + [li(r'Gränsen för F: \(P(X\le x)=0{,}25\)', mt(r'x\approx' + tx(round(gF, 1))),
                        p('Gränsen för A ligger över medelvärdet och gränsen för F under, som väntat.'))],
          f'Gränsen för A är cirka {sv(round(gA, 1))} poäng och gränsen för F cirka {sv(round(gF, 1))} poäng.',
          'De bästa ligger till höger och de sämsta till vänster. Det blir två körningar med olika knappar.',
          [round(gA, 2), round(gF, 2)], mr=True, gg=True, formaga=('procedur', 'begrepp'))
    ordnad(q, [round(gA, 2), round(gF, 2)], ['gräns för A', 'gräns för F'], tol=0.1, enhet='poäng')

    steg, v = andel('bulle', 'bullarnas vikt', 60, 4, 'vanster', b=54)
    latta = v * 2000
    intakt = latta * 5 + (2000 - latta) * 10
    K(SO, 3, p('Ett bageri bakar 2 000 bullar. Vikten är normalfördelad med medelvärdet 60 g och standardavvikelsen 4 g. '
               'Bullar som väger mindre än 54 g säljs för 5 kr. De andra säljs för 10 kr.')
      + p('Hur mycket kan bageriet förväntas få in om alla bullar säljs?'),
      steg + [li(r'Antalet lätta bullar: \(' + tx(v) + r'\cdot2\,000\)', mt(r'\approx' + tx(round(latta, 1)) + r'\ \text{bullar}')),
              li(r'Intäkten: antal gånger pris', mt(tx(round(latta, 1)) + r'\cdot5+' + tx(round(2000 - latta, 1)) + r'\cdot10\approx'
                                                     + f'{round(intakt):,}'.replace(',', r'\,') + r'\ \text{kr}'))],
      f'Bageriet kan förväntas få in cirka {round(intakt):,} kr.'.replace(',', ' '),
      'Hur många bullar säljs för 5 kr? Resten säljs för 10 kr.', round(intakt), tol=10, mr=True, gg=True, enhet='kr',
      formaga=('problemlösning', 'modellering'))

    steg, v = andel('garanti', 'batteriernas livslängd', 3.2, 0.6, 'vanster', b=2)
    antal = v * 10000
    K(SO, 3, p('Batterierna i en sorts elcyklar håller i genomsnitt 3,2 år. Livslängden är normalfördelad med standardavvikelsen 0,6 år. '
               'Det är två års garanti, och ett batteri som går sönder inom garantin byts ut. Ett nytt batteri kostar tillverkaren 800 kr.')
      + p('Tillverkaren säljer 10 000 elcyklar. Vad kan bytena förväntas kosta?'),
      steg + [li(r'Antalet byten: \(' + tx(v) + r'\cdot10\,000\)', mt(r'\approx' + tx(round(antal)) + r'\ \text{batterier}')),
              li(r'Kostnaden: antal gånger \(800\) kr', mt(tx(round(antal)) + r'\cdot800=' + f'{round(antal) * 800:,}'.replace(',', r'\,') + r'\ \text{kr}'))],
      f'Bytena kan förväntas kosta cirka {round(antal) * 800:,} kr.'.replace(',', ' '),
      'Hur stor andel går sönder inom två år? Hur många är det av 10 000?', round(antal) * 800, tol=1000, mr=True, gg=True, enhet='kr',
      formaga=('problemlösning', 'modellering'))

    steg, v = andel('agg', 'äggens vikt', 62, 4, 'hoger', a=65)
    K(SO, 3, p('Vikten hos äggen från ett hönseri är normalfördelad med medelvärdet 62 g och standardavvikelsen 4 g. Ägg som väger mer än 65 g kallas stora.')
      + p('Lova tar två ägg på måfå. Hur stor är sannolikheten att båda är stora?'),
      steg + [li(r'Båda stora: multiplicera sannolikheterna, \(P\cdot P\)', mt(tx(v) + r'\cdot' + tx(v) + r'\approx' + tx(round(v * v, 4))),
                 p('Äggen tas ur en stor mängd, så det andra ägget påverkas inte av det första.'))],
      f'Sannolikheten är cirka {sv(round(v * v, 3))}.', 'Räkna ut sannolikheten för ett stort ägg. Hur får man sannolikheten för två?',
      round(v * v, 4), tol=0.002, mr=True, gg=True, formaga=('procedur', 'problemlösning'))

    st1, v1 = andel('paket1', 'medelvärdet 1 002 g', 1002, 5, 'intervall', a=990, b=1010)
    st2, v2 = andel('paket2', 'medelvärdet 1 000 g', 1000, 5, 'intervall', a=990, b=1010, forsta=False)
    k1, k2 = 1 - v1, 1 - v2
    q = K(SO, 3, p('En maskin fyller mjölpaket. Ett paket godkänns om det väger mellan 990 g och 1 010 g. Vikten är normalfördelad med '
                   'standardavvikelsen 5 g. Medelvärdet är 1 002 g, men det kan ställas om till 1 000 g.')
          + p('Hur stor andel av paketen kasseras före och efter omställningen?'),
          st1 + [li(r'Kasseras före: \(1-P(990\le X\le1\,010)\)', mt(r'1-' + tx(v1) + r'=' + tx(round(k1, 4)) + r'\approx' + ptx(k1) + r'\ \%'))]
          + st2 + [li(r'Kasseras efter: \(1-P(990\le X\le1\,010)\)', mt(r'1-' + tx(v2) + r'=' + tx(round(k2, 4)) + r'\approx' + ptx(k2) + r'\ \%'),
                      p('Med medelvärdet mitt i intervallet blir det minst kassation.'))],
          f'Före omställningen kasseras cirka {sv(pc(k1))} % och efter cirka {sv(pc(k2))} %.',
          'Räkna ut andelen som godkänns. Resten kasseras. Gör samma sak med det nya medelvärdet.', [pc(k1), pc(k2)], mr=True, gg=True,
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [pc(k1), pc(k2)], ['före', 'efter'], tol=0.06, enhet='%')

    st1, q1 = grans('q1', 'den nedre kvartilen', 70, 10, 'vanster', 0.25)
    st3, q3 = grans('q3', 'den övre kvartilen', 70, 10, 'vanster', 0.75, forsta=False)
    K(GP, 3, p('Resultaten på ett test är normalfördelade med medelvärdet 70 poäng och standardavvikelsen 10 poäng.')
      + p('Bestäm kvartilavståndet.'),
      [li(r'Kvartilavståndet: \(Q_3-Q_1\)', p('Den nedre kvartilen Q₁ har 25 % under sig och den övre kvartilen Q₃ har 75 % under sig.'))]
      + st1 + st3
      + [li(r'Kvartilavståndet \(Q_3-Q_1\)', mt(tx(round(q3, 2)) + r'-' + tx(round(q1, 2)) + r'\approx' + tx(round(q3 - q1, 2))),
            p('Kvartilerna ligger lika långt från medelvärdet, så det hade räckt att räkna ut den ena och dubbla avståndet till 70.'))],
      f'Kvartilavståndet är cirka {sv(round(q3 - q1, 1))} poäng.', 'Bestäm den nedre och den övre kvartilen. Vilken andel ligger under var och en?',
      round(q3 - q1, 2), tol=0.05, mr=True, gg=True, enhet='poäng', formaga=('procedur', 'begrepp'))

    st1, v1 = andel('ifjol', 'förra året', 52, 10, 'hoger', a=40)
    st2, v2 = andel('iar', 'i år', 56, 9, 'hoger', a=40, forsta=False)
    okn = pc(v2) - pc(v1)
    K(SO, 3, p('På ett prov krävs minst 40 poäng för godkänt. Förra året var resultaten normalfördelade med medelvärdet 52 poäng och '
               'standardavvikelsen 10 poäng. I år var medelvärdet 56 poäng och standardavvikelsen 9 poäng.')
      + p('Med hur många procentenheter ökade andelen godkända?'),
      st1 + st2 + [li(r'Ökningen: skillnaden mellan andelarna', mt(ptx(v2) + r'\ \%-' + ptx(v1) + r'\ \%=' + tx(round(okn, 2)) + r'\ \text{procentenheter}'))],
      f'Andelen godkända ökade med cirka {sv(round(okn, 1))} procentenheter.', 'Räkna ut andelen godkända båda åren och jämför.',
      round(okn, 2), tol=0.1, mr=True, gg=True, enhet='procentenheter', formaga=('procedur', 'problemlösning'))

    steg, v = grans('antagning', 'provresultaten', 210, 30, 'hoger', 0.125)
    K(GP, 3, p('4 000 personer skriver ett antagningsprov till en utbildning. Resultaten är normalfördelade med medelvärdet 210 poäng och '
               'standardavvikelsen 30 poäng. De 500 bästa kommer in.')
      + p('Hur många poäng behöver man för att komma in?'),
      [li(r'Andelen som kommer in: \(\dfrac{500}{4\,000}\)', mt(r'\frac{500}{4\,000}=0{,}125'))]
      + steg + [li(r'De bästa ligger till höger: \(P(X\ge x)=0{,}125\)', mt(r'x\approx' + tx(round(v, 1)) + r'\ \text{poäng}'))],
      f'Man behöver cirka {sv(round(v, 1))} poäng.', 'Hur stor andel av de 4 000 kommer in? Den andelen ligger till höger om gränsen.',
      round(v, 1), tol=0.2, mr=True, gg=True, enhet='poäng', formaga=('procedur', 'problemlösning'))

    steg, v = andel('z15', 'μ = 0 och σ = 1', 0, 1, 'intervall', a=-1.5, b=1.5)
    K(SO, 3, p('En storhet är normalfördelad. Hur stor andel av värdena ligger mer än 1,5 standardavvikelser från medelvärdet?'),
      [li(r'Svaret är detsamma för alla \(\mu\) och \(\sigma\)', p('Andelen beror bara på hur många standardavvikelser från medelvärdet gränserna ligger. '
                                                                     'Välj därför μ = 0 och σ = 1. Då ligger gränserna i −1,5 och 1,5.'))]
      + steg + [li(r'Utanför intervallet: \(1-P(-1{,}5\le X\le1{,}5)\)', mt(r'1-' + tx(v) + r'=' + tx(round(1 - v, 4)) + r'\approx' + ptx(1 - v) + r'\ \%'))],
      f'Cirka {sv(pc(1 - v, 1))} % av värdena ligger mer än 1,5 standardavvikelser från medelvärdet.',
      'Pröva med medelvärdet 0 och standardavvikelsen 1. Vilka gränser blir det då?', pc(1 - v), enhet='%', tol=0.06, mr=True, gg=True,
      formaga=('begrepp', 'problemlösning'))

    st1, v1 = andel('lena1', 'intervallet 40–50', 45, 8, 'intervall', a=40, b=50)
    st2, v2 = andel('lena2', 'intervallet 50–60', 45, 8, 'intervall', a=50, b=60, forsta=False)
    q = K(SO, 3, p('Vikten hos hundar av en ras är normalfördelad med medelvärdet 45 kg och standardavvikelsen 8 kg. Lena säger: '
                   '”Andelen som väger mellan 40 och 50 kg är lika stor som andelen som väger mellan 50 och 60 kg, eftersom båda intervallen är 10 kg.”')
          + p('Bestäm båda andelarna.'),
          st1 + st2 + [li(r'Jämför: \(P(40\le X\le50)\) och \(P(50\le X\le60)\)', mt(ptx(v1) + r'\ \%\quad\text{och}\quad' + ptx(v2) + r'\ \%'),
                          p('Lena har fel. Intervallet 40–50 kg ligger runt medelvärdet där kurvan är högst. Där finns fler hundar än längre ut.'))],
          f'Mellan 40 och 50 kg väger cirka {sv(pc(v1, 1))} % och mellan 50 och 60 kg cirka {sv(pc(v2, 1))} %. Lena har fel.',
          'Räkna ut båda andelarna. Var ligger intervallen i förhållande till medelvärdet?', [pc(v1), pc(v2)], mr=True, gg=True,
          formaga=('procedur', 'resonemang'))
    ordnad(q, [pc(v1), pc(v2)], ['40–50 kg', '50–60 kg'], tol=0.06, enhet='%')

    st1, v1 = andel('flickor', 'flickorna', 165, 6, 'hoger', a=180)
    st2, v2 = andel('pojkar', 'pojkarna', 178, 7, 'hoger', a=180, forsta=False)
    tot = v1 * 300 + v2 * 280
    K(SO, 3, p('På en skola finns 300 flickor och 280 pojkar i årskurs 3. Flickornas längd är normalfördelad med medelvärdet 165 cm och '
               'standardavvikelsen 6 cm. Pojkarnas längd är normalfördelad med medelvärdet 178 cm och standardavvikelsen 7 cm.')
      + p('Hur många av eleverna i årskurs 3 kan förväntas vara längre än 180 cm?'),
      st1 + st2 + [li(r'Antalet: andel gånger antal i varje grupp', al(tx(v1) + r'\cdot300+' + tx(v2) + r'\cdot280',
                                                                         r'\approx' + tx(round(v1 * 300, 1)) + r'+' + tx(round(v2 * 280, 1)) + r'\approx' + tx(round(tot))))],
      f'Cirka {round(tot)} elever kan förväntas vara längre än 180 cm.', 'Räkna ut andelen för flickor och pojkar var för sig. Hur många blir det i varje grupp?',
      round(tot), tol=1, mr=True, gg=True, enhet='elever', formaga=('procedur', 'problemlösning'))

    stA, vA = andel('ali', 'pojkarnas tider', 14.0, 0.8, 'vanster', b=12.8)
    stB, vB = andel('bea', 'flickornas tider', 15.2, 1.0, 'vanster', b=13.9, forsta=False)
    assert vA < vB
    r = 'Ali, eftersom en mindre andel av pojkarna springer snabbare än han'
    K(SO, 3, p('Ali springer 100 m på 12,8 s. Pojkarnas tider är normalfördelade med medelvärdet 14,0 s och standardavvikelsen 0,8 s. '
               'Bea springer på 13,9 s. Flickornas tider är normalfördelade med medelvärdet 15,2 s och standardavvikelsen 1,0 s.')
      + p('Vem av dem är bäst jämfört med sin egen grupp?'),
      stA + stB + [li(r'Jämför andelarna som är snabbare: \(P(X\le\text{tiden})\)', mt(r'\text{Ali: }' + ptx(vA) + r'\ \%,\qquad\text{Bea: }' + ptx(vB) + r'\ \%'),
                      p('Snabbare betyder kortare tid. Färre pojkar är snabbare än Ali än flickor som är snabbare än Bea.'))],
      'Ali är bäst jämfört med sin grupp.', 'Hur stor andel i varje grupp springer snabbare? Snabbare betyder kortare tid.', r, fmt='text',
      mr=True, gg=True, formaga=('procedur', 'resonemang'),
      alt=[
          ('Bea, eftersom hon är 1,3 s snabbare än medelvärdet och Ali bara 1,2 s', 'Grupperna har olika spridning. Jämför andelarna som är snabbare: 6,7 % mot 9,7 %.'),
          (r, None),
          ('De är lika bra, eftersom båda är snabbare än medelvärdet', 'Båda är snabbare än medelvärdet, men olika stor andel i grupperna är ännu snabbare.'),
          ('Ali, eftersom han har kortare tid än Bea', 'Ali och Bea ska jämföras med sina egna grupper, inte med varandra.')])

    steg, v = grans('pizza', 'leveranstiderna', 32, 6, 'hoger', 0.02)
    T = math.ceil(v)
    st2, v2 = andel('pizzaT', f'gränsen {T} min', 32, 6, 'hoger', a=T, forsta=False)
    q = K(GP, 3, p('En pizzeria lovar gratis pizza om hemkörningen tar mer än \\(T\\) minuter. Leveranstiden är normalfördelad med medelvärdet 32 min '
                   'och standardavvikelsen 6 min. \\(T\\) ska vara ett helt antal minuter, och högst 2 % av pizzorna får bli gratis.')
          + p('Bestäm det minsta möjliga värdet på \\(T\\). Hur många av 3 000 pizzor kan då förväntas bli gratis?'),
          steg + [li(r'Högst 2 % till höger om \(T\): \(P(X\ge x)=0{,}02\)', mt(r'x\approx' + tx(round(v, 2))),
                     p(f'T måste vara minst {sv(round(v, 2))} och ett helt antal minuter, så T = {T}.'))]
          + st2 + [li(r'Antalet gratis pizzor: \(' + tx(v2) + r'\cdot3\,000\)', mt(r'\approx' + tx(round(v2 * 3000, 1))))],
          f'T = {T} min. Cirka {round(v2 * 3000)} av 3 000 pizzor kan förväntas bli gratis.',
          'Bestäm gränsen som 2 % ligger över. Vilket är det närmaste hela antalet minuter över gränsen? Räkna ut andelen över det.',
          [T, round(v2 * 3000, 1)], mr=True, gg=True, formaga=('problemlösning', 'procedur'))
    ordnad(q, [T, round(v2 * 3000, 1)], ['T (min)', 'antal gratis pizzor'], tol=1)
    q['tolerans'] = [0, 1]


if __name__ == '__main__':
    bygg()
    if '--geogebra' in sys.argv:
        ut = HERE / 'ma2-normalfordelning-niva23-2026-12-10-geogebra.json'
        ut.write_text(json.dumps({'jobs': GGJOBB}, ensure_ascii=False, indent=1), encoding='utf-8')
        print('skrev', ut.name, len(GGJOBB), 'jobb')
    G.main({2: 18, 3: 14})
