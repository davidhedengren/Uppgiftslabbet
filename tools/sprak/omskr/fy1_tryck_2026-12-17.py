# Fy1 tryck, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_tryck_2026-12-17.py [--skriv]
#
# Genomläsning av alla 124 kort. Tre kort var baklängeskonstruerade: givna värden med många decimaler
# (36,825 kPa, 19,64 kPa, 687,4 N) för att svaret skulle bli jämnt. Nu är de givna värdena rimligt avrundade,
# och svaret avrundas i stället.
# - 6.239: 36,825 kPa blir 37 kPa; kontaktytan blir 199 cm², alltså ungefär 200 cm².
# - 6.241: 19,64 kPa blir 20 kPa; massan blir 49 kg.
# - 6.243: 687,4 N blir 690 N; trycket blir 38 kPa.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte

G = 9.82


def ny(k, uid, t_par, s, falt):
    q = k.kopia(uid)
    for a, c in t_par:
        assert q['t'].count(a) == 1, (uid, a)
        q['t'] = q['t'].replace(a, c)
    q['s'] = s
    q.update(falt)
    k.byt(q)


def main():
    k = Kortbyte('fy1')
    if '36,825 kPa' in k.Q['6.239']['t']:
        A = 75 * G / 37000 * 1e4
        ny(k, '6.239', [('36,825 kPa', '37 kPa')],
           '<div class="facit-v2 facit-stegvis"><p>Omvandla trycket till 37 000 Pa och beräkna tyngdkraften.'
           r'\[F=75\cdot9{,}82=736{,}5\,\mathrm N\]\[A=\frac{736{,}5}{37\,000}\approx0{,}0199\,\mathrm{m^2}\]'
           'Omvandla till cm²: 0,0199 · 10 000 ≈ 199.</p><p class="facit-svar"><strong>Svar:</strong> 200 cm².</p></div>',
           {'rättSvar': A, 'tolerans': 2, 'svarVardesiffror': 2})
    if '19,64 kPa' in k.Q['6.241']['t']:
        m = 20000 * 0.024 / G
        ny(k, '6.241', [('19,64 kPa', '20 kPa')],
           '<div class="facit-v2 facit-stegvis"><p>Omvandla arean till 0,0240 m² och trycket till 20 000 Pa. Tryckkraften motsvarar lastens tyngdkraft.'
           r'\[F=pA=20\,000\cdot0{,}0240=480\,\mathrm N\]\[m=\frac{F}{g}=\frac{480}{9{,}82}\approx48{,}9\,\mathrm{kg}\]'
           '</p><p class="facit-svar"><strong>Svar:</strong> 49 kg.</p></div>',
           {'rättSvar': m, 'tolerans': 0.5, 'svarVardesiffror': 2})
    if '687,4 N' in k.Q['6.243']['t']:
        p = 690 / 0.0180 / 1000
        ny(k, '6.243', [('687,4 N', '690 N')],
           '<div class="facit-v2 facit-stegvis"><p>Kontaktytan är 180/10 000 = 0,0180 m².'
           r'\[p=\frac{690}{0{,}0180}\approx38\,300\,\mathrm{Pa}\]'
           '</p><p class="facit-svar"><strong>Svar:</strong> 38 kPa.</p></div>',
           {'rättSvar': p, 'tolerans': 0.4, 'svarVardesiffror': 2})
    k.spara('--skriv' in sys.argv)


main()
