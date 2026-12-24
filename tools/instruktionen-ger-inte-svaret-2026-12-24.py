r"""Kvalitetslyftet omgång 224: värdet i instruktionen är inte svaret på frågan.

Fy1 3.132 a frågade hur många meter ett ljusår är, och under svarsrutan stod ”1 ljusår är 9,461·10¹⁵ m”. I åtta andra
kort var svaret samma tal som en given konstant (340 Hz när ljudfarten är 340 m/s, jordradien, kol-14:s halveringstid)
eller samma som exemplet på hur man skriver (Ma4 1.748, 2.803). De har fått andra tal, eller ett annat exempel.
I Fy2 2.85 ritades dessutom punkten på mittlinjen fast avstånden är olika.

    python -X utf8 tools/instruktionen-ger-inte-svaret-2026-12-24.py [--skriv]
"""
import math
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402
from strangbyte import Strangbyte  # noqa: E402

LJUS = 'Ljusets fart är 2,998·10⁸ m/s.'
AR = 'Ett år är 3,156·10⁷ s.'

TEXT = {
    'fy1': {
        '3.132': [('Tabellen ger cirka 3,156 · 10⁷ sekunder per år och \\(c\\approx2{,}998\\cdot10^{8}\\) m/s.',
                   'Ett år är 3,156 · 10⁷ s och ljusets fart är \\(2{,}998\\cdot10^{8}\\) m/s.')],
        '2.104': [('Jämför med tabellen', 'Jämför med de givna densiteterna')],
        '2.169': [('Jämför med tabellen', 'Jämför med de givna densiteterna')],
        '2.188': [('Jämför densiteten från a) med tabellen', 'Jämför med de givna densiteterna')],
        '6.114': [('Ett föremål placeras i etanol.', 'En plastbit och en träbit läggs i etanol.'),
                  ('Vilken är den högsta densitet ett föremål kan ha utan att sjunka i etanol?',
                   'Plastbiten har volymen 40,0 cm³. Hur stor massa kan den högst ha utan att sjunka?'),
                  ('En träbit har densiteten 0,600 g/cm³ och flyter stilla. Hur många procent av volymen ligger under ytan?',
                   'Träbiten har densiteten 0,600 g/cm³ och flyter stilla. Hur många procent av dess volym ligger under ytan?'),
                  ('En träbit med densiteten 0,600 g/cm³ flyter stilla i etanol. Hur många procent av träbitens volym ligger under ytan?',
                   'Träbiten har densiteten 0,600 g/cm³ och flyter stilla. Hur många procent av dess volym ligger under ytan?'),
                  ('Jämför densiteterna: \\(\\rho_\\text{föremål}\\le\\rho_\\text{etanol}\\)', 'Den största massan: \\(m=\\rho_\\text{etanol}V\\)'),
                  ('<p>Ett föremål med högre densitet än etanolen sjunker. Gränsen är därför etanolens egen densitet.</p>',
                   '<p>Plastbiten sjunker om den har högre densitet än etanolen. Vid gränsen är densiteterna lika.</p>'
                   '<div class="facit-matte">\\[m=0{,}789\\cdot40{,}0\\approx31{,}6\\ \\mathrm{g}\\]</div>'),
                  ('</strong> 0,789 g/cm³.', '</strong> Plastbitens massa kan högst vara 31,6 g.'),
                  ('Vilken densitet har etanol? Vad händer med ett föremål som är tätare?',
                   'Vad händer om plastbiten är tätare än etanolen? Vad väger 1 cm³ etanol?'),
                  ('Jämför föremålets densitet med etanolens. Vad krävs för att det ska flyta?',
                   'Jämför plastens och träets densitet med etanolens. Vad krävs för att en bit ska flyta?')],
        '9.135': [('har hälften så hög kol-14-aktivitet per gram kol som levande trä',
                   'har en fjärdedel av kol-14-aktiviteten per gram kol i levande trä'),
                  ('Efter en halveringstid återstår hälften', 'Efter två halveringstider återstår en fjärdedel'),
                  ('<p>Halva aktiviteten betyder att en halveringstid har gått sedan trädet dog.</p>',
                   '<p>Aktiviteten har halverats två gånger sedan trädet dog.</p>'
                   '<div class="facit-matte">\\[t=2\\cdot5\\,730=11\\,460\\ \\text{år}\\]</div>'),
                  ('Cirka 5 730 år', 'Träbiten är cirka 11 500 år gammal.')],
        '9.182': [('får den absorberade dosen 2,4 mGy av gamma och lika stor absorberad dos av alfa.',
                   'får den absorberade dosen 4,8 mGy av gammastrålning och 1,2 mGy av alfastrålning.'),
                  ('H_\\gamma=1\\cdot2{,}4=2{,}4', 'H_\\gamma=1\\cdot4{,}8=4{,}8'), ('H_\\alpha=20\\cdot2{,}4=48', 'H_\\alpha=20\\cdot1{,}2=24'),
                  ('\\frac{48}{2{,}4}=20', '\\frac{24}{4{,}8}=5'),
                  ('</strong> 20 gånger större.', '</strong> Den ekvivalenta dosen från alfastrålningen är 5 gånger större.'),
                  ('den ekvivalenta dosen från alfa?', 'den ekvivalenta dosen från alfastrålningen?'),
                  ('Den absorberade dosen är lika stor. Vad skiljer då de ekvivalenta doserna åt?',
                   'Hur stor är den ekvivalenta dosen från varje sorts strålning? Vilken roll spelar viktfaktorn?')],
        '4.1385': [('en fjärdedel av den vid jordytan', 'en niondel av den vid jordytan'), ('g=\\tfrac14 g_0', 'g=\\tfrac19 g_0'),
                   ('En fjärdedel så stor \\(g\\) kräver att \\(r^2\\) blir fyra gånger så stort, alltså att \\(r\\) fördubblas.',
                    'En niondel så stor \\(g\\) kräver att \\(r^2\\) blir nio gånger så stort, alltså att \\(r\\) blir tre gånger så stort.'),
                   ('\\[r=2R\\]', '\\[r=3R\\]'), ('h=r-R=2R-R=R', 'h=r-R=3R-R=2R'),
                   ('h=6\\,371\\ \\text{km}\\approx6\\,400\\ \\text{km}', 'h=2\\cdot6\\,371\\ \\text{km}\\approx12\\,700\\ \\text{km}'),
                   ('Cirka 6 400 km över jordytan, alltså en jordradie.', 'Cirka 12 700 km över jordytan, alltså två jordradier.')],
    },
    'fy2': {
        '2.85': [('4,60 m till den andra', '4,35 m till den andra'), ('4{,}60-4{,}10=0{,}50', '4{,}35-4{,}10=0{,}25'),
                 ('2\\cdot0{,}50=1{,}00', '2\\cdot0{,}25=0{,}50'), ('\\frac{340}{1{,}00}=340', '\\frac{340}{0{,}50}=680'),
                 ('frekvens är 340 Hz', 'frekvens är 680 Hz')],
        '2.358': [('3,50 m från den andra', '3,20 m från den andra'), ('3{,}50-3{,}00=0{,}50', '3{,}20-3{,}00=0{,}20'),
                  ('\\frac{0{,}50}{0{,}5}=1{,}0', '\\frac{0{,}20}{0{,}5}=0{,}40'), ('\\frac{340}{1{,}0}=340', '\\frac{340}{0{,}40}=850'),
                  ('\\frac{0{,}50}{1{,}5}\\approx0{,}3333', '\\frac{0{,}20}{1{,}5}\\approx0{,}1333'),
                  ('\\frac{340}{0{,}3333}\\approx1\\,020', '\\frac{340}{0{,}1333}\\approx2\\,550'),
                  ('lägsta frekvensen är 340 Hz', 'lägsta frekvensen är 850 Hz'), ('lägsta frekvensen är 1 020 Hz', 'lägsta frekvensen är 2 550 Hz')],
        '2.610': [('gymnastiksal 1,5 m från varandra', 'gymnastiksal 3,0 m från varandra'), ('mittpunktsnormalen, 2,0 m från', 'mittpunktsnormalen, 4,0 m från'),
                  ('\\sqrt{2{,}0^2+1{,}5^2}=2{,}5', '\\sqrt{4{,}0^2+3{,}0^2}=5{,}0'), ('2{,}5-2{,}0=0{,}50', '5{,}0-4{,}0=1{,}0'),
                  ('2\\cdot0{,}50=1{,}0', '2\\cdot1{,}0=2{,}0'), ('\\frac{340}{1{,}0}=340', '\\frac{340}{2{,}0}=170'),
                  ('frekvens är 340 Hz', 'frekvens är 170 Hz')],
        '5.457': [('maximum vid 500 nm', 'maximum vid 450 nm'), ('{500\\cdot10^{-9}}\\approx5\\,796', '{450\\cdot10^{-9}}=6\\,440'),
                  ('\\frac{5\\,772}{5\\,796}\\right)^2\\approx1{,}4', '\\frac{5\\,772}{6\\,440}\\right)^2\\approx1{,}13'),
                  ('Yttemperaturen är 5 800 K', 'Yttemperaturen är 6 400 K'), ('radien 1,4 solradier', 'radien 1,1 solradier')],
    },
    'mato2': {
        '1.748': [('Skriv sqrt(2) för √2.', 'Skriv sqrt(5) för √5.')],
        '2.803': [('Skriv ln(3) för ln 3.', 'Skriv ln(5) för ln 5.')],
    },
}
L = 10 ** (0.4 * 0.74)
FALT = {
    'fy1': {
        '6.114': {'rättSvar': [0.789 * 40, 60 / 0.789], 'tolerans': [0.05, 0.05], 'svarEnhet': ['g', '%'], 'typ': 'största massa för att flyta, och andel under ytan'},
        '9.135': {'rättSvar': 11460, 'tolerans': 286.5},
        '9.182': {'rättSvar': 5, 'tolerans': 0.125},
        '4.1385': {'rättSvar': 12742, 'tolerans': 128, 'svarVardesiffror': 3, 'typ': 'höjden där g är en niondel'},
    },
    'fy2': {
        '2.85': {'rättSvar': 680, 'tolerans': 10.2},
        '2.358': {'rättSvar': [850, 2550], 'tolerans': [12.75, 127.5]},
        '2.610': {'rättSvar': 170, 'tolerans': 3.4},
        '5.457': {'rättSvar': [6440, 4, L, math.sqrt(L) * (5772 / 6440) ** 2], 'tolerans': [64.4, 0.06, L * 0.1, 0.079]},
    },
    'mato2': {},
}
FIGUR = {
    '2.85': [
        ('>4,60 m<', '>4,35 m<'),
        ('<line x1="92" y1="60" x2="272" y2="106"', '<line x1="92" y1="106" x2="300" y2="106" stroke="#B8C2CC" stroke-width="1.2" stroke-dasharray="4 4"/>'
         '<line x1="92" y1="60" x2="272" y2="75"'),
        ('<text x="182" y="74"', '<text x="182" y="60"'), ('<line x1="92" y1="152" x2="272" y2="106"', '<line x1="92" y1="152" x2="272" y2="75"'),
        ('<circle cx="280" cy="106"', '<circle cx="280" cy="75"'), ('<text x="291" y="110"', '<text x="291" y="79"'),
        ('<text x="294" y="156"', '<text x="298" y="56"'),
    ],
    '2.610': [('>1,5 m<', '>3,0 m<'), ('>2,0 m<', '>4,0 m<')],
}


def main(skriv):
    for kurs in TEXT:
        k = Kortbyte(kurs)
        for id_, par in TEXT[kurs].items():
            q = k.kopia(id_)
            ersatt(q, par)
            q.update(FALT[kurs].get(id_, {}))
            if id_ == '3.132':
                q['kgInstruktion'] = f'{LJUS} {AR}'
                q['spelDelar'][0]['kgInstruktion'] = f'{LJUS} {AR}'
                q['spelDelar'][1]['kgInstruktion'] = LJUS
            k.byt(q)
        k.spara(skriv)
    s = Strangbyte('fy2')
    for id_, par in FIGUR.items():
        q = s.kopia(id_)
        t = q['t']
        for a, b in par:
            if b not in t:
                assert t.count(a) == 1, (id_, a)
                t = t.replace(a, b)
        if t != q['t']:
            q['t'] = t
            s.byt(q)
    s.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
