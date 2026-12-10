r"""Påfyllnad Ma2 normalfördelning med digitala verktyg (10 december 2026), omgång 39 i den löpande Ma2-påfyllnaden.

Området hade 56 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
kurvans form och standardavvikelsen, cirka 68 % och 95 % runt medelvärdet, symmetri, andelar över, under och i ett
intervall, percentiler och gränser, antal av ett stort material, val av knapp i Sannolikhetskalkylatorn, jämförelser,
rimlighet (negativa väntetider), medelvärde eller standardavvikelse som ska ställas in, två percentiler som ger μ och
σ (ett ekvationssystem) och ett prov där gränserna för F och A bestämmer fördelningen. GeoGebra-stegen har riktiga
skärmbilder från Sannolikhetskalkylatorn (tools/geogebra-skarmbilder.js med GGB_WEBB=1).
Logg: agent/MA2_NORMALFORDELNING_2026-12-10.md.

  python tools/bygg-ma2-normalfordelning-2026-12-10.py [--skriv] [--geogebra]
"""
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, p, li, BLA, ROD, GRON, ORA, INK, GRA, svg, tt, linje, pil  # noqa: E402

G = Omgang('normalfordelning_digitala_verktyg', 4, K2ABC, 'ma2 normalfordelning 2026-12-10')
K = G.K
SO, GP = 'Sannolikhet över, under och i intervall', 'Bestämma gränsvärde och percentil'
GGJOBB = []
MODE = {'vanster': 'Öppet åt vänster', 'intervall': 'Intervall', 'hoger': 'Öppet åt höger'}
PLATS = {'vanster': 'den första', 'intervall': 'den andra', 'hoger': 'den sista'}


def sv(x):
    """Tal med decimalkomma och utan onödiga nollor."""
    return ('%g' % x).replace('.', ',').replace('-', '−')


def tx(x):
    return ('%g' % x).replace('.', '{,}')


def gx(x):
    """Tal som det skrivs i GeoGebra: decimalpunkt."""
    return '%g' % x


def punkt(*xs):
    return ' Skriv decimaltal med punkt i GeoGebra.' if any('.' in gx(x) for x in xs) else ''


def img(fil, alt, maxw):
    return f'<span class="fig"><img src="bilder/{fil}" alt="{alt}" style="width:100%;max-width:{maxw}px;height:auto"/></span>'


OPPNA = ('Gå till geogebra.org/classic. Klicka på menyknappen ☰ uppe till höger, välj <strong>Perspektiv</strong> och '
         'sedan <strong>Sannolikhet</strong>. Kontrollera att det står <strong>Normalfördelning</strong> i listan.')
OPPNA_BILD = img('geogebra-sannolikhet-perspektiv.png', 'GeoGebra Classic med menyn öppen. Inringat: 1 menyknappen, 2 Perspektiv, 3 Sannolikhet.', 340)


def berakna(mu, s, mode, a=None, b=None, pr=None):
    n = NormalDist(mu, s)
    if pr is not None:
        return round(n.inv_cdf(pr) if mode == 'vanster' else n.inv_cdf(1 - pr), 4)
    lo = n.cdf(a) if mode in ('intervall', 'hoger') else 0
    hi = n.cdf(b) if mode in ('intervall', 'vanster') else 1
    return round(hi - lo, 4)


def gg(slug, beskr, mu, s, mode, a=None, b=None, pr=None, forsta=True):
    """GeoGebra-stegen i Sannolikhetskalkylatorn med skärmbild. Returnerar (steg, värdet GeoGebra visar)."""
    v = berakna(mu, s, mode, a, b, pr)
    j = {'slug': slug, 'typ': 'normal', 'mu': mu, 'sigma': s, 'mode': mode, 'expect': v}
    for k, x in (('a', a), ('b', b), ('p', pr)):
        if x is not None:
            j[k] = x
    GGJOBB.append(j)
    steg = []
    if forsta:
        steg.append(li(f'Öppna Sannolikhetskalkylatorn för {beskr}', p(OPPNA), OPPNA_BILD))
    steg.append(li(f'Ange μ = {sv(mu)} och σ = {sv(s)}' + ('' if forsta else f' för {beskr}'),
                   p(f'Klicka i rutan Parameter μ (1), skriv {gx(mu)} och tryck Enter. Gör sedan likadant i rutan Parameter σ (2) med {gx(s)}.' + punkt(mu, s))))
    knapp = f'Klicka på knappen <strong>{MODE[mode]}</strong> (3), {PLATS[mode]} av de fyra knapparna under Intervall.'
    if pr is not None:
        steg.append(li(f'Välj {MODE[mode]} och skriv andelen {sv(pr)}',
                       p(f'{knapp} Skriv {gx(pr)} i rutan efter likhetstecknet (4) och tryck Enter.' + punkt(pr) + ' Då räknar GeoGebra ut gränsen.')))
        las = li(r'Läs av gränsen \(x\)', p(f'I gränsrutan (5) står {v:.4f}. GeoGebra skriver decimaltal med punkt.'))
        indata = f'4 sannolikheten {sv(pr)} och 5 svaret {v:.4f}'
    else:
        if mode == 'intervall':
            t = f'Skriv {gx(a)} i den vänstra rutan och {gx(b)} i den högra (4). Tryck Enter efter varje tal.' + punkt(a, b)
            gr_ = f'{sv(a)} och {sv(b)}'
        elif mode == 'vanster':
            t = f'Skriv {gx(b)} i rutan efter X ≤ (4) och tryck Enter.' + punkt(b)
            gr_ = sv(b)
        else:
            t = f'Skriv {gx(a)} i rutan före ≤ X (4) och tryck Enter.' + punkt(a)
            gr_ = sv(a)
        steg.append(li(f'Välj {MODE[mode]} och skriv {"gränserna" if mode == "intervall" else "gränsen"} {gr_}', p(f'{knapp} {t}')))
        uttr = (rf'P({tx(a)}\le X\le {tx(b)})' if mode == 'intervall' else
                rf'P(X\le {tx(b)})' if mode == 'vanster' else rf'P(X\ge {tx(a)})')
        las = li(rf'Läs av andelen \({uttr}\)', p(f'Efter likhetstecknet (5) står {v:.4f}. GeoGebra skriver decimaltal med punkt.'))
        indata = f'4 {"gränserna" if mode == "intervall" else "gränsen"} {gr_} och 5 svaret {v:.4f}'
    alt = (f'Sannolikhetskalkylatorn med μ = {sv(mu)} och σ = {sv(s)} och knappen {MODE[mode]}. '
           f'Inringat: 1 μ, 2 σ, 3 knappen, {indata}.')
    las = las[:-5] + img(f'geogebra-{slug}.png', alt, 520) + '</li>'
    steg.append(las)
    return steg, v


def normfig(mu, s, ticks, xl, label, skugga=None, W=440, H=220, kurvor=None, texter=()):
    """Normalkurva (eller flera) med x-axel. skugga = (a, b), None betyder öppet åt det hållet."""
    x0, x1 = mu - 3.6 * s, mu + 3.6 * s
    ml, mr, bas, topp = 24, 24, H - 58, 26
    X = lambda x: ml + (x - x0) / (x1 - x0) * (W - ml - mr)  # noqa: E731
    kurvor = kurvor or [(mu, s, BLA, None)]
    fmax = max(NormalDist(m, ss).pdf(m) for m, ss, _, _ in kurvor)
    Y = lambda y: bas - y / fmax * (bas - topp)  # noqa: E731
    b = ''
    if skugga:
        a_, b_ = skugga[0] if skugga[0] is not None else x0, skugga[1] if skugga[1] is not None else x1
        n = NormalDist(mu, s)
        pts = [(X(a_ + (b_ - a_) * i / 120), Y(n.pdf(a_ + (b_ - a_) * i / 120))) for i in range(121)]
        pts += [(X(b_), bas), (X(a_), bas)]
        b += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{ORA}" fill-opacity="0.35" stroke="none"/>'
    for m, ss, col, _ in kurvor:
        n = NormalDist(m, ss)
        pts = [(X(x0 + (x1 - x0) * i / 240), Y(n.pdf(x0 + (x1 - x0) * i / 240))) for i in range(241)]
        b += (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" '
              f'stroke-width="2.4" stroke-linejoin="round"/>')
    b += pil(ml - 6, bas, W - 8, bas, INK, 1.6, 9)
    for v in ticks:
        b += linje(X(v), bas - 4, X(v), bas + 4, INK, 1.4) + tt(X(v), bas + 19, sv(v), 13)
    b += tt(W / 2, H - 10, xl, 14, fill=GRA)
    for x, y, t, col in texter:
        b += tt(X(x), Y(y), t, 14, fill=col, bold=True, halo=True)
    return svg(W, H, b, label)


def bygg():
    nd = NormalDist()
    # ================================================================== nivå 1
    f = normfig(0, 1, [], 'mätvärde', 'Tre normalkurvor A, B och C med samma medelvärde. A är smalast och högst, C är bredast och lägst.',
                kurvor=[(0, 0.6, ROD, 'A'), (0, 1, BLA, 'B'), (0, 1.7, GRON, 'C')], skugga=None,
                texter=[(0.55, 0.62, 'A', ROD), (1.2, 0.3, 'B', BLA), (2.6, 0.12, 'C', GRON)])
    r = 'Kurva C'
    K(SO, 1, p('I figuren visas tre normalfördelningar A, B och C som har samma medelvärde.') + f
      + p('Vilken av fördelningarna har störst standardavvikelse?'),
      [li(r'Standardavvikelsen \(\sigma\) visar spridningen', p('Ju större standardavvikelse, desto mer sprids värdena ut från medelvärdet.')),
       li('En bred kurva betyder stor spridning', p('Arean under varje kurva är 100 %. När kurvan blir bredare måste den bli lägre. '
                                                    'C är bredast och lägst.'))],
      r, 'Vilken kurva är mest utspridd från mitten?', r, fmt='text', formaga=('begrepp',),
      alt=[('Kurva A', 'A är smalast. Där ligger värdena tätt kring medelvärdet, så standardavvikelsen är minst.'),
           ('Kurva B', 'B är bredare än A men smalare än C.'),
           (r, None),
           ('De har samma standardavvikelse', 'De har samma medelvärde, men kurvorna är olika breda. Då är standardavvikelserna olika.')])

    r = 'Mellan 32 kg och 48 kg'
    K(SO, 1, p('Vikten hos nyfödda kalvar på en gård är normalfördelad med medelvärdet 40 kg och standardavvikelsen 4 kg.')
      + p('Inom vilket intervall ligger cirka 95 % av vikterna?'),
      [li(r'Cirka 95 % ligger inom två standardavvikelser: \(\mu\pm2\sigma\)', mt(r'40-2\cdot4=32,\qquad 40+2\cdot4=48')),
       li(r'Jämför: \(\mu\pm\sigma\) ger cirka 68 %', p('Mellan 36 kg och 44 kg ligger cirka 68 % av vikterna, och mellan 28 kg och 52 kg nästan alla.'))],
      'Cirka 95 % av vikterna ligger mellan 32 kg och 48 kg.', 'Cirka 95 % av värdena ligger inom två standardavvikelser från medelvärdet.',
      r, fmt='text', formaga=('begrepp', 'procedur'),
      alt=[('Mellan 36 kg och 44 kg', 'Det är en standardavvikelse åt varje håll. Där ligger cirka 68 %.'),
           (r, None),
           ('Mellan 28 kg och 52 kg', 'Det är tre standardavvikelser åt varje håll. Där ligger nästan alla, cirka 99,7 %.'),
           ('Mellan 38 kg och 42 kg', 'Det är bara en halv standardavvikelse åt varje håll, så andelen är mycket mindre än 95 %.')])

    K(SO, 1, p('Längden hos en sorts gurkor är normalfördelad med medelvärdet 30 cm och standardavvikelsen 2 cm. Hur stor '
               'andel av gurkorna är längre än 30 cm?'),
      [li(r'Normalkurvan är symmetrisk kring medelvärdet \(\mu=30\)', p('Lika stor del av arean ligger på var sida om medelvärdet.')),
       li(r'Hälften av arean ligger över \(\mu\)', mt(r'P(X>30)=0{,}5=50\ \%'))],
      'Hälften, 50 %, av gurkorna är längre än 30 cm.', 'Var ligger 30 cm i förhållande till medelvärdet?', 50, enhet='%',
      formaga=('begrepp',))

    K(SO, 1, p('Vikten hos sandsäckar är normalfördelad med medelvärdet 25 kg. Av säckarna väger 12 % mindre än 24,4 kg. '
               'Hur stor andel av säckarna väger mer än 25,6 kg?'),
      [li(r'Avståndet till medelvärdet \(\mu=25\)', mt(r'25-24{,}4=0{,}6,\qquad 25{,}6-25=0{,}6')),
       li('Normalkurvan är symmetrisk', p('24,4 kg och 25,6 kg ligger lika långt från medelvärdet på var sin sida. '
                                         'Därför är arean över 25,6 kg lika stor som arean under 24,4 kg.'))],
      '12 % av säckarna väger mer än 25,6 kg.', 'Hur långt från medelvärdet ligger 24,4 kg och 25,6 kg?', 12, enhet='%',
      formaga=('begrepp', 'resonemang'))

    f = normfig(100, 15, [55, 70, 85, 100, 115, 130, 145], 'poäng',
                'Normalkurva med medelvärdet 100. Andelarna 34 % mellan 85 och 100 och mellan 100 och 115, 13,5 % mellan 70 och 85 '
                'och mellan 115 och 130.', skugga=(85, 130),
                texter=[(92.5, 0.006, '34 %', INK), (107.5, 0.006, '34 %', INK), (77, 0.0024, '13,5 %', INK), (123, 0.0024, '13,5 %', INK)])
    K(SO, 1, p('Resultaten på ett test är normalfördelade med medelvärdet 100 poäng och standardavvikelsen 15 poäng. '
               'I figuren visas hur stor andel av resultaten som ligger mellan olika gränser.') + f
      + p('Hur stor andel av resultaten ligger mellan 85 och 130 poäng?'),
      [li(r'Gränserna är \(\mu-\sigma=85\) och \(\mu+2\sigma=130\)', p('Det skuggade området består av tre delar i figuren.')),
       li('Lägg ihop andelarna', mt(r'34\ \%+34\ \%+13{,}5\ \%=81{,}5\ \%'))],
      '81,5 % av resultaten ligger mellan 85 och 130 poäng.', 'Vilka delar av figuren ligger mellan 85 och 130?', 81.5, enhet='%',
      formaga=('begrepp', 'procedur'))

    steg, v = gg('ma2-nf-solros', 'solrosornas höjd', 180, 20, 'hoger', a=210)
    K(SO, 1, p('Höjden hos solrosorna på en åker är normalfördelad med medelvärdet 180 cm och standardavvikelsen 20 cm. '
               'Hur stor andel av solrosorna är högre än 210 cm?') + normfig(180, 20, [140, 160, 180, 200, 220], 'höjd (cm)',
                                                                         'Normalkurva med medelvärdet 180. Området över 210 är skuggat.', skugga=(210, None)),
      steg + [li(r'Skriv andelen i procent', mt(r'P(X\ge210)\approx' + tx(v) + r'=' + tx(round(v * 100, 2)) + r'\ \%'))],
      'Cirka 6,7 % av solrosorna är högre än 210 cm.', 'Andelen över en gräns: välj området till höger.', 6.68, enhet='%', tol=0.05,
      mr=True, gg=True, formaga=('procedur',))

    steg, v = gg('ma2-nf-mjolk', 'mjölkpaketen', 1010, 6, 'intervall', a=1000, b=1020)
    K(SO, 1, p('Ett mejeri fyller mjölkpaket. Mängden mjölk är normalfördelad med medelvärdet 1 010 ml och standardavvikelsen '
               '6 ml. Hur stor andel av paketen innehåller mellan 1 000 ml och 1 020 ml?'),
      steg + [li(r'Skriv andelen i procent', mt(r'P(1\,000\le X\le1\,020)\approx' + tx(v) + r'=' + tx(round(v * 100, 2)) + r'\ \%'))],
      'Cirka 90,4 % av paketen innehåller mellan 1 000 ml och 1 020 ml.', 'Två gränser: välj Intervall.', 90.44, enhet='%', tol=0.05,
      mr=True, gg=True, formaga=('procedur',))

    steg, v = gg('ma2-nf-kassa', 'väntetiden', 4, 1.2, 'vanster', b=5)
    K(SO, 1, p('Väntetiden i kassan i en matbutik är normalfördelad med medelvärdet 4 min och standardavvikelsen 1,2 min. '
               'Hur stor andel av kunderna väntar högst 5 minuter?'),
      steg + [li(r'Skriv andelen i procent', mt(r'P(X\le5)\approx' + tx(v) + r'=' + tx(round(v * 100, 2)) + r'\ \%'))],
      'Cirka 79,8 % av kunderna väntar högst 5 minuter.', '”Högst 5 minuter” betyder 5 minuter eller kortare.', 79.77, enhet='%', tol=0.05,
      mr=True, gg=True, formaga=('procedur',))

    steg, v = gg('ma2-nf-abborre', 'abborrarnas längd', 40, 5, 'vanster', pr=0.2)
    K(GP, 1, p('Längden hos abborrarna i en sjö är normalfördelad med medelvärdet 40 cm och standardavvikelsen 5 cm. '
               'Bestäm den längd som de 20 % kortaste abborrarna är kortare än.'),
      steg + [li(r'Gränsen är den 20:e percentilen', mt(r'P(X\le x)=0{,}2\quad\Rightarrow\quad x\approx' + tx(round(v, 1))))],
      'De 20 % kortaste abborrarna är kortare än 35,8 cm.', 'Andelen är känd och gränsen söks. Skriv 0,2 efter likhetstecknet.',
      35.79, enhet='cm', tol=0.05, mr=True, gg=True, formaga=('procedur',))

    K(GP, 1, p('Vikten hos limporna från ett bageri är normalfördelad med medelvärdet 320 g och standardavvikelsen 9 g. '
               'Vilken vikt är den 50:e percentilen?'),
      [li('Den 50:e percentilen delar värdena i två lika stora halvor', p('Hälften av limporna väger mindre och hälften mer.')),
       li(r'Normalkurvan är symmetrisk kring \(\mu=320\)', p('Därför ligger den 50:e percentilen vid medelvärdet. Standardavvikelsen behövs inte.'))],
      'Den 50:e percentilen är 320 g.', 'Under den 50:e percentilen ligger hälften av värdena.', 320, enhet='g', formaga=('begrepp',))

    f = normfig(60, 10, [30, 40, 50, 60, 70, 80, 90], 'tid (min)', 'Normalkurva med medelvärdet 60. Området över 70 är skuggat och märkt 16 %.',
                skugga=(70, None), texter=[(73, 0.0035, '16 %', INK)])
    K(GP, 1, p('Tiden det tar att montera en bokhylla är normalfördelad med medelvärdet 60 min och standardavvikelsen 10 min. '
               'I figuren visas att 16 % av monteringarna tar mer än 70 minuter.') + f
      + p('Vilken percentil är 70 minuter?'),
      [li('Percentilen säger hur stor andel som ligger under värdet', p('Den 84:e percentilen är värdet som 84 % av tiderna är kortare än.')),
       li(r'Andelen under 70 min: \(P(X\le70)\)', mt(r'100\ \%-16\ \%=84\ \%'))],
      '70 minuter är den 84:e percentilen.', 'Hur stor andel av tiderna är kortare än 70 minuter?', 84, formaga=('begrepp',))

    r = 'Öppet åt höger'
    K(SO, 1, p('Vikten hos hundarna av en ras är normalfördelad med medelvärdet 26 kg och standardavvikelsen 3 kg. Du ska '
               'räkna ut hur stor andel av hundarna som väger mer än 30 kg i GeoGebras sannolikhetskalkylator.')
      + p('Vilken knapp väljer du?'),
      [li(r'”Mer än 30 kg” är området till höger om 30: \(P(X\ge30)\)', p('Knappen Öppet åt höger räknar ut andelen över en gräns.')),
       li('De andra knapparna', p('Öppet åt vänster ger andelen under en gräns, och Intervall ger andelen mellan två gränser.'))],
      r, 'Ligger de tunga hundarna till vänster eller till höger på x-axeln?', r, fmt='text', formaga=('begrepp',),
      alt=[('Öppet åt vänster', 'Den ger andelen som väger mindre än gränsen, till vänster om 30.'),
           ('Intervall', 'Intervall behövs när det finns två gränser. Här finns bara en.'),
           (r, None),
           ('Det spelar ingen roll', 'Knapparna ger olika områden under kurvan och olika svar.')])

    # ================================================================== nivå 2
    steg, v = gg('ma2-nf-lopp', 'löptiderna', 12.5, 1.5, 'vanster', b=10)
    K(SO, 2, p('800 elever springer ett 3 km-lopp. Tiderna är normalfördelade med medelvärdet 12,5 min och standardavvikelsen '
               '1,5 min. Hur många elever kan förväntas springa på under 10 minuter?'),
      steg + [li(r'Antalet: andelen gånger antalet elever', mt(r'0{,}0478\cdot800\approx38'))],
      'Cirka 38 elever kan förväntas springa på under 10 minuter.', 'Räkna först ut andelen. Hur många är det av 800?', 38.24,
      tol=0.5, mr=True, gg=True, formaga=('procedur', 'modellering'))
    assert v == 0.0478

    steg, v = gg('ma2-nf-skruv', 'skruvarnas längd', 12, 0.15, 'intervall', a=11.7, b=12.3)
    K(SO, 2, p('En maskin tillverkar skruvar. Längden är normalfördelad med medelvärdet 12,0 mm och standardavvikelsen 0,15 mm. '
               'Skruvar som är kortare än 11,7 mm eller längre än 12,3 mm kasseras. Hur stor andel av skruvarna kasseras?'),
      steg + [li('Kasserade skruvar ligger utanför intervallet', mt(r'1-' + tx(v) + r'=' + tx(round(1 - v, 4)) + r'\approx4{,}6\ \%'))],
      'Cirka 4,6 % av skruvarna kasseras.', 'Räkna ut andelen som godkänns. Vilken andel blir kvar?', 4.55, enhet='%', tol=0.06,
      mr=True, gg=True, formaga=('procedur', 'problemlösning'))

    steg, v = gg('ma2-nf-simning', 'simtiderna', 52, 4, 'vanster', pr=0.05)
    K(GP, 2, p('I ett simlopp är tiderna normalfördelade med medelvärdet 52 s och standardavvikelsen 4 s. De 5 % snabbaste '
               'simmarna går vidare till final. Bestäm den tid som en simmare högst får ha för att gå vidare.'),
      steg + [li(r'De snabbaste har de kortaste tiderna: \(P(X\le x)=0{,}05\)', mt(r'x\approx' + tx(round(v, 1)) + r'\ \text{s}'))],
      'En simmare får högst ha tiden 45,4 s.', 'Snabbast betyder kortast tid. Ligger de till vänster eller till höger?', 45.42,
      enhet='s', tol=0.05, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = gg('ma2-nf-langd', 'elevernas längd', 170, 8, 'vanster', pr=0.05)
    q = K(GP, 2, p('Längden hos eleverna i årskurs 9 i en stor kommun är normalfördelad med medelvärdet 170 cm och '
                   'standardavvikelsen 8 cm. Bestäm de gränser som de mittersta 90 % av längderna ligger mellan.'),
          [li('De mittersta 90 % lämnar 5 % i varje svans', p(r'Den nedre gränsen har 5 % under sig: \(P(X\le x)=0{,}05\).'))]
          + steg + [li(r'Den övre gränsen ligger lika långt över \(\mu=170\)', mt(r'170-' + tx(round(v, 2)) + r'=' + tx(round(170 - v, 2))
                                                                                   + r',\qquad 170+' + tx(round(170 - v, 2)) + r'=' + tx(round(340 - v, 2))))],
          'De mittersta 90 % av längderna ligger mellan 156,8 cm och 183,2 cm.', 'Hur stor andel ligger utanför på var sida?',
          [156.84, 183.16], mr=True, gg=True, formaga=('procedur', 'begrepp'))
    ordnad(q, [156.84, 183.16], ['nedre gräns', 'övre gräns'], tol=0.05, enhet='cm')

    stegA, vA = gg('ma2-nf-klassA', 'klass A', 50, 8, 'hoger', a=60)
    stegB, vB = gg('ma2-nf-klassB', 'klass B', 54, 4, 'hoger', a=60, forsta=False)
    r = 'Klass A'
    K(SO, 2, p('Två stora klasser skrev samma prov. Resultaten är normalfördelade. Klass A har medelvärdet 50 poäng och '
               'standardavvikelsen 8 poäng. Klass B har medelvärdet 54 poäng och standardavvikelsen 4 poäng.')
      + p('I vilken klass fick störst andel mer än 60 poäng?'),
      stegA + stegB + [li('Jämför andelarna', mt(r'A:\ ' + tx(vA) + r'\approx10{,}6\ \%,\qquad B:\ ' + tx(vB) + r'\approx6{,}7\ \%')
                         + p('Klass B har högre medelvärde, men klass A har större spridning och fler resultat långt över medelvärdet.'))],
      r, 'Räkna ut andelen över 60 poäng i båda klasserna.', r, fmt='text', mr=True, gg=True, formaga=('procedur', 'resonemang'),
      alt=[('Klass B', 'Klass B har högre medelvärde men liten spridning. Bara 6,7 % i B har mer än 60 poäng mot 10,6 % i A.'),
           (r, None),
           ('Lika stor andel i båda', 'Andelarna är 10,6 % och 6,7 %. Räkna ut dem i GeoGebra.'),
           ('Det går inte att avgöra utan alla resultat', 'Med medelvärde och standardavvikelse går andelarna att räkna ut.')])

    steg, v = gg('ma2-nf-banan', 'bananernas vikt', 180, 25, 'intervall', a=150, b=210)
    K(SO, 2, p('En fruktgrossist tar emot 2 000 bananer. Vikten är normalfördelad med medelvärdet 180 g och standardavvikelsen '
               '25 g. Bananer som väger mellan 150 g och 210 g säljs i lösvikt. Hur många av bananerna kan förväntas säljas i lösvikt?'),
      steg + [li(r'Antalet: andelen gånger 2 000', mt(tx(v) + r'\cdot2\,000\approx1\,540'))],
      'Cirka 1 540 bananer kan förväntas säljas i lösvikt.', 'Räkna ut andelen mellan 150 g och 210 g först.', 1540, tol=1,
      mr=True, gg=True, formaga=('procedur', 'modellering'))

    steg, v = gg('ma2-nf-batteri', 'batteritiden', 9.5, 0.8, 'hoger', a=10.8)
    K(SO, 2, p('Batteritiden hos en sorts trådlösa hörlurar är normalfördelad med medelvärdet 9,5 h och standardavvikelsen 0,8 h. '
               'Hur stor andel av hörlurarna har en batteritid som är längre än 10,8 h?'),
      steg + [li(r'Skriv andelen i procent', mt(r'P(X\ge10{,}8)\approx' + tx(v) + r'=' + tx(round(v * 100, 2)) + r'\ \%'))],
      'Cirka 5,2 % av hörlurarna har en batteritid över 10,8 h.', 'Längre än 10,8 h ligger till höger om gränsen.', 5.21, enhet='%', tol=0.05,
      mr=True, gg=True, formaga=('procedur',))

    steg, v = gg('ma2-nf-elin', 'provresultaten', 62, 9, 'vanster', b=74)
    K(SO, 2, p('Resultaten på ett nationellt prov är normalfördelade med medelvärdet 62 poäng och standardavvikelsen 9 poäng. '
               'Elin fick 74 poäng. Hur stor andel av eleverna fick lägre resultat än Elin?'),
      steg + [li('Andelen under Elins resultat', mt(r'P(X\le74)\approx' + tx(v) + r'=' + tx(round(v * 100, 2)) + r'\ \%')
                 + p('Elins resultat ligger nära den 91:a percentilen.'))],
      'Cirka 90,9 % av eleverna fick lägre resultat än Elin.', 'Lägre resultat ligger till vänster om 74 poäng.', 90.88, enhet='%', tol=0.05,
      mr=True, gg=True, formaga=('procedur', 'begrepp'))

    steg, v = gg('ma2-nf-garanti', 'livslängden', 6, 1.2, 'vanster', pr=0.02)
    K(GP, 2, p('Livslängden hos en sorts tvättmaskiner är normalfördelad med medelvärdet 6 år och standardavvikelsen 1,2 år. '
               'Tillverkaren vill att högst 2 % av maskinerna ska gå sönder under garantitiden. Hur lång får garantitiden vara?'),
      steg + [li(r'Garantitiden: \(P(X\le x)=0{,}02\)', mt(r'x\approx' + tx(round(v, 2)) + r'\ \text{år}')
                 + p('Garantitiden får vara högst cirka 3,5 år.'))],
      'Garantitiden får vara högst 3,54 år, cirka 3,5 år.', 'De maskiner som går sönder tidigt har kort livslängd. Var ligger de?',
      3.54, enhet='år', tol=0.05, mr=True, gg=True, formaga=('procedur', 'modellering'))

    K(GP, 2, p('Vikten hos äggen från ett hönseri är normalfördelad. Hur stor andel av äggen väger mellan den 50:e och den '
               '90:e percentilen?'),
      [li('Percentilen säger hur stor andel som ligger under', p('Under den 90:e percentilen ligger 90 % och under den 50:e ligger 50 %.')),
       li('Andelen mellan percentilerna', mt(r'90\ \%-50\ \%=40\ \%')),
       li(r'Varken \(\mu\) eller \(\sigma\) behövs', p('Percentilerna anger själva andelarna.'))],
      '40 % av äggen väger mellan den 50:e och den 90:e percentilen.', 'Hur stor andel ligger under var och en av percentilerna?', 40,
      enhet='%', formaga=('begrepp',))

    # ================================================================== nivå 3
    steg, v = gg('ma2-nf-z03', 'antalet standardavvikelser', 0, 1, 'vanster', pr=0.03)
    K(GP, 3, p('En kaffeautomat fyller muggar. Mängden är normalfördelad med standardavvikelsen 5 ml, och medelvärdet kan '
               'ställas in. Högst 3 % av muggarna får innehålla mindre än 180 ml. Vilket medelvärde ska automaten minst ställas in på?'),
      [li(r'Gränsen 180 ml ska ligga \(z\) standardavvikelser under \(\mu\)', p('Bestäm antalet standardavvikelser med andelen 0,03 till vänster.'), p(r'Med \(\mu=0\) och \(\sigma=1\) blir gränsen just antalet standardavvikelser från medelvärdet. Kalla det \(z\). Ett negativt \(z\) ligger under medelvärdet.'))]
      + steg + [li(r'\(180=\mu+z\cdot5\)', mt(r'180=\mu-1{,}8808\cdot5\quad\Rightarrow\quad\mu=180+9{,}404\approx189{,}4'))],
      'Automaten ska minst ställas in på 189,4 ml.', 'Hur många standardavvikelser under medelvärdet ska 180 ml ligga?', 189.4,
      enhet='ml', tol=0.05, mr=True, gg=True, formaga=('problemlösning', 'procedur'))
    assert v == -1.8808

    steg, v = gg('ma2-nf-z95', 'antalet standardavvikelser', 0, 1, 'vanster', pr=0.95)
    K(GP, 3, p('Restiden för en bussresa är normalfördelad med medelvärdet 35 min. Bolaget vill att högst 5 % av resorna ska '
               'ta mer än 40 min. Hur stor får standardavvikelsen högst vara?'),
      [li(r'40 min ska vara den 95:e percentilen', p('Bestäm antalet standardavvikelser med andelen 0,95 till vänster.'), p(r'Med \(\mu=0\) och \(\sigma=1\) blir gränsen just antalet standardavvikelser från medelvärdet. Kalla det \(z\). Ett negativt \(z\) ligger under medelvärdet.'))]
      + steg + [li(r'\(40=35+z\cdot\sigma\)', mt(r'5=1{,}6449\,\sigma\quad\Rightarrow\quad\sigma=\frac{5}{1{,}6449}\approx3{,}04'))],
      'Standardavvikelsen får högst vara 3,04 min.', 'Hur många standardavvikelser över medelvärdet ligger den 95:e percentilen?',
      3.04, enhet='min', tol=0.005, mr=True, gg=True, formaga=('problemlösning', 'procedur'))
    assert v == 1.6449

    steg, v = gg('ma2-nf-vanta', 'väntetiden', 3, 4, 'vanster', b=0)
    r = 'Nej, modellen ger att 22,7 % av väntetiderna är negativa.'
    K(SO, 3, p('Väntetiden på svar i en kundtjänst har medelvärdet 3 min och standardavvikelsen 4 min. Kim vill beskriva '
               'väntetiden med en normalfördelning.') + p('Är det en rimlig modell?'),
      steg + [li('Andelen negativa väntetider', mt(r'P(X\le0)\approx' + tx(v) + r'\approx22{,}7\ \%')
                 + p('En väntetid kan inte vara negativ. Modellen passar inte, eftersom standardavvikelsen är stor jämfört med medelvärdet.'))],
      r, 'Vad säger modellen om väntetider under 0 minuter?', r, fmt='text', mr=True, gg=True, formaga=('resonemang', 'modellering'),
      alt=[('Ja, alla mätvärden kan beskrivas med en normalfördelning.', 'En normalfördelning ger värden åt båda hållen. Här blir många negativa.'),
           ('Ja, eftersom medelvärdet är positivt.', 'Medelvärdet är positivt, men spridningen är så stor att 22,7 % hamnar under 0.'),
           (r, None),
           ('Nej, eftersom standardavvikelsen är större än 1.', 'Det är förhållandet mellan σ och μ som spelar roll, inte att σ är större än 1.')])

    stegA, vA = gg('ma2-nf-paketA', 'maskin A', 500, 4, 'vanster', b=495)
    stegB, vB = gg('ma2-nf-paketB', 'maskin B', 503, 3, 'vanster', b=495, forsta=False)
    K(SO, 3, p('Två maskiner fyller paket med flingor. Paket som väger mindre än 495 g kasseras. Maskin A fyller med '
               'medelvärdet 500 g och standardavvikelsen 4 g. Maskin B fyller med medelvärdet 503 g och standardavvikelsen 3 g. '
               'Vikterna är normalfördelade.') + p('Hur många fler paket per 1 000 kasserar maskin A än maskin B?'),
      stegA + stegB + [li('Skillnaden per 1 000 paket', mt(r'(' + tx(vA) + '-' + tx(vB) + r')\cdot1\,000=' + tx(round((vA - vB) * 1000, 1)) + r'\approx102'))],
      'Maskin A kasserar cirka 102 fler paket per 1 000.', 'Räkna ut andelen under 495 g för båda maskinerna.', 101.8, tol=0.5,
      mr=True, gg=True, formaga=('procedur', 'problemlösning'))

    st1, z1 = gg('ma2-nf-c40', 'provresultaten', 48, 12, 'vanster', pr=0.4)
    st2, z2 = gg('ma2-nf-c70', 'den övre gränsen', 48, 12, 'vanster', pr=0.7, forsta=False)
    q = K(GP, 3, p('Resultaten på ett prov är normalfördelade med medelvärdet 48 poäng och standardavvikelsen 12 poäng. '
                   'Betyget C ges till dem som har resultat mellan den 40:e och den 70:e percentilen. Bestäm poänggränserna för C.'),
          st1 + st2 + [li(r'Gränserna för C', mt(r'P(X\le x_1)=0{,}4\ \Rightarrow\ x_1\approx' + ('%.1f' % z1).replace('.', '{,}')
                                                   + r',\qquad P(X\le x_2)=0{,}7\ \Rightarrow\ x_2\approx' + tx(round(z2, 1))))],
          'Betyget C ges för resultat mellan 45,0 och 54,3 poäng.', 'En percentil är en andel till vänster. Räkna ut båda gränserna.',
          [44.96, 54.29], mr=True, gg=True, formaga=('procedur', 'begrepp'))
    ordnad(q, [44.96, 54.29], ['nedre gräns', 'övre gräns'], tol=0.05)

    # ================================================================== nivå 4
    st1, z1 = gg('ma2-nf-z10', 'antalet standardavvikelser', 0, 1, 'vanster', pr=0.1)
    st2, z2 = gg('ma2-nf-z75', '25 % till höger', 0, 1, 'hoger', pr=0.25, forsta=False)
    s4 = 15 / (z2 - z1)
    m4 = 100 - z1 * s4
    q = K(GP, 4, p('Sluttiderna i ett halvmaraton för motionärer är normalfördelade. 10 % av löparna sprang på kortare tid än '
                   '100 min, och 25 % behövde längre tid än 115 min.')
          + p('Bestäm medelvärdet och standardavvikelsen.'),
          [li('Gränserna uttryckta med z-värden', p('Bestäm antalet standardavvikelser för 10 % till vänster och för 25 % till höger.'), p(r'Med \(\mu=0\) och \(\sigma=1\) blir gränsen just antalet standardavvikelser från medelvärdet. Kalla det \(z\). Ett negativt \(z\) ligger under medelvärdet.'))]
          + st1 + st2
          + [li(r'Ekvationssystem: \(x=\mu+z\sigma\)', mt(r'\begin{cases}\mu-1{,}2816\,\sigma=100\\\mu+0{,}6745\,\sigma=115\end{cases}')),
             li(r'Subtrahera: \(\mu\) tar ut varandra', mt(r'1{,}9561\,\sigma=15\quad\Rightarrow\quad\sigma\approx7{,}67')),
             li(r'Sätt in \(\sigma\)', mt(r'\mu=100+1{,}2816\cdot7{,}67\approx109{,}8'))],
          'Medelvärdet är 109,8 min och standardavvikelsen 7,7 min.', 'Varje percentil ger en ekvation med μ och σ.',
          [round(m4, 2), round(s4, 2)], mr=True, gg=True, formaga=('problemlösning', 'modellering'))
    ordnad(q, [round(m4, 2), round(s4, 2)], ['medelvärde', 'standardavvikelse'], tol=0.1, enhet='min')
    assert abs(z1 + 1.2816) < 1e-4 and abs(z2 - 0.6745) < 1e-4

    steg, v = gg('ma2-nf-z99', 'antalet standardavvikelser', 0, 1, 'vanster', pr=0.99)
    q = K(GP, 4, p('En maskin fyller burkar med nötter. Standardavvikelsen är 2 g, och medelvärdet kan ställas in. Högst 1 % '
                   'av burkarna får väga mindre än 250 g, och högst 1 % får väga mer än 262 g.')
          + p('Mellan vilka värden kan medelvärdet ställas in?'),
          [li(r'Båda gränserna ligger \(z\) standardavvikelser från \(\mu\)', p('1 % i varje svans: bestäm antalet standardavvikelser med andelen 0,99 till vänster.'), p(r'Med \(\mu=0\) och \(\sigma=1\) blir gränsen just antalet standardavvikelser från medelvärdet. Kalla det \(z\). Ett negativt \(z\) ligger under medelvärdet.'))]
          + steg
          + [li(r'Undre villkoret: \(250\le\mu-2{,}3263\cdot2\)', mt(r'\mu\ge250+4{,}653=254{,}65')),
             li(r'Övre villkoret: \(\mu+2{,}3263\cdot2\le262\)', mt(r'\mu\le262-4{,}653=257{,}35'))],
          'Medelvärdet kan ställas in mellan 254,7 g och 257,3 g.', 'Varje villkor ger en gräns för medelvärdet.',
          [254.65, 257.35], mr=True, gg=True, formaga=('problemlösning', 'resonemang'))
    ordnad(q, [254.65, 257.35], ['lägsta medelvärde', 'högsta medelvärde'], tol=0.05, enhet='g')

    stegA, vA = gg('ma2-nf-sigma4', 'den gamla maskinen', 500, 4, 'vanster', b=492)
    stegB, vB = gg('ma2-nf-sigma3', 'servicen', 500, 3, 'vanster', b=492, forsta=False)
    K(SO, 4, p('Ett mejeri fyller ostbitar med medelvärdet 500 g och standardavvikelsen 4 g. Ostbitar som väger mindre än '
               '492 g säljs som andrasortering. Efter en service blir standardavvikelsen 3 g, med samma medelvärde.')
      + p('Hur många färre ostbitar per 10 000 blir andrasortering efter servicen?'),
      stegA + stegB + [li('Andelarna före och efter', mt(r'\sigma=4:\ ' + tx(vA) + r',\qquad\sigma=3:\ ' + tx(vB))),
                       li('Skillnaden per 10 000 ostbitar', mt(r'(' + tx(vA) + '-' + tx(vB) + r')\cdot10\,000=' + tx(round((vA - vB) * 1e4))))],
      f'Cirka {round((vA - vB) * 1e4)} färre ostbitar per 10 000 blir andrasortering.', 'Räkna ut andelen under 492 g med båda standardavvikelserna.',
      190, tol=1, mr=True, gg=True, formaga=('procedur', 'problemlösning'))
    assert round((vA - vB) * 1e4) == 190

    # ================================================================== nivå 5
    st1, z1 = gg('ma2-nf-z85', 'antalet standardavvikelser', 0, 1, 'vanster', pr=0.15)
    st2, z2 = gg('ma2-nf-z10h', '10 % till höger', 0, 1, 'hoger', pr=0.1, forsta=False)
    s5 = 50 / (z2 - z1)
    m5 = 30 - z1 * s5
    st3, v3 = gg('ma2-nf-prov', 'provet', round(m5, 1), round(s5, 1), 'intervall', a=50, b=60, forsta=False)
    q = K(SO, 5, p('En lärare konstruerar ett prov. Resultaten antas bli normalfördelade. Läraren vill att 15 % ska få under '
                   '30 poäng och att 10 % ska få över 80 poäng.')
          + p('a) Bestäm medelvärdet och standardavvikelsen.') + p('b) Hur stor andel får då mellan 50 och 60 poäng?'),
          [li(r'Varje gräns ligger \(z\) standardavvikelser från \(\mu\)', p('Bestäm antalet standardavvikelser för 15 % till vänster och för 10 % till höger.'), p(r'Med \(\mu=0\) och \(\sigma=1\) blir gränsen just antalet standardavvikelser från medelvärdet. Kalla det \(z\). Ett negativt \(z\) ligger under medelvärdet.'))]
          + st1 + st2
          + [li(r'a) Ekvationssystem: \(x=\mu+z\sigma\)', mt(r'\begin{cases}\mu-1{,}0364\,\sigma=30\\\mu+1{,}2816\,\sigma=80\end{cases}')
                + mt(r'2{,}3180\,\sigma=50\quad\Rightarrow\quad\sigma\approx' + tx(round(s5, 2)) + r',\qquad\mu=30+1{,}0364\,\sigma\approx' + tx(round(m5, 2))))]
          + st3
          + [li('b) Andelen mellan 50 och 60 poäng', mt(r'P(50\le X\le60)\approx' + tx(v3) + r'\approx' + tx(round(v3 * 100, 1)) + r'\ \%'))],
          f'a) Medelvärdet är {sv(round(m5, 1))} poäng och standardavvikelsen {sv(round(s5, 1))} poäng. b) Cirka {sv(round(v3 * 100, 1))} % får mellan 50 och 60 poäng.',
          'Varje gräns ger en ekvation med μ och σ. Använd sedan fördelningen i b.',
          [round(m5, 2), round(s5, 2), round(v3 * 100, 1)], mr=True, gg=True, formaga=('problemlösning', 'modellering'))
    ordnad(q, [round(m5, 2), round(s5, 2), round(v3 * 100, 1)], ['medelvärde', 'standardavvikelse', 'andel'])
    q['tolerans'] = [0.1, 0.1, 0.3]
    q['svarEnhet'] = [None, None, '%']
    assert abs(z1 + 1.0364) < 1e-4 and abs(z2 - 1.2816) < 1e-4

    steg, v = gg('ma2-nf-z98', 'antalet standardavvikelser', 0, 1, 'vanster', pr=0.98)
    q = K(SO, 5, p('Två företag fyller juiceförpackningar som ska innehålla 1 000 ml. Hos företag A är standardavvikelsen 3 ml '
                   'och hos företag B 6 ml. Mängden är normalfördelad. Båda vill att högst 2 % av förpackningarna ska innehålla '
                   'mindre än 1 000 ml.')
          + p('a) Vilket medelvärde behöver företag A och företag B minst ställa in?')
          + p('b) Förklara varför företag B behöver fylla mer juice i genomsnitt.'),
          [li(r'1 000 ml ska ligga \(z\) standardavvikelser under \(\mu\)', p('Bestäm antalet standardavvikelser med andelen 0,98 till vänster.'), p(r'Med \(\mu=0\) och \(\sigma=1\) blir gränsen just antalet standardavvikelser från medelvärdet. Kalla det \(z\). Ett negativt \(z\) ligger under medelvärdet.'))]
          + steg
          + [li(r'a) \(\mu=1\,000+2{,}0537\,\sigma\)', mt(r'A:\ 1\,000+2{,}0537\cdot3\approx1\,006{,}2,\qquad B:\ 1\,000+2{,}0537\cdot6\approx1\,012{,}3')),
             li('b) Större spridning kräver större marginal', p('Marginalen till 1 000 ml är 2,05 standardavvikelser. Med dubbelt så stor '
                                                                 'standardavvikelse blir marginalen dubbelt så stor, 12,3 ml mot 6,2 ml.'))],
          'a) Företag A behöver minst 1 006,2 ml och företag B minst 1 012,3 ml. b) Marginalen är 2,05 standardavvikelser, och B:s standardavvikelse är dubbelt så stor.',
          'Samma andel i svansen betyder samma antal standardavvikelser under medelvärdet.', [1006.16, 1012.32], mr=True, gg=True,
          formaga=('problemlösning', 'resonemang'))
    ordnad(q, [1006.16, 1012.32], ['företag A', 'företag B'], tol=0.05, enhet='ml')
    assert v == 2.0537


if __name__ == '__main__':
    bygg()
    if '--geogebra' in sys.argv:
        ut = Path(__file__).parent / 'ma2-normalfordelning-2026-12-10-geogebra.json'
        ut.write_text(json.dumps({'jobs': GGJOBB}, ensure_ascii=False, indent=1), encoding='utf-8')
        print('skrev', ut.name, len(GGJOBB), 'jobb')
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
