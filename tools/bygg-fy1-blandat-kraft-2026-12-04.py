"""Fy1 kapitel 4: nya varierade kort i blandat_kraft (rörelse och kraft) (2026-12-04, omgång 5).

Användaren 2026-12-04: ”fortsätt”. blandat_kraft hade bara 7 kort på nivå 1. Varje kort kombinerar Newtons andra lag
med en rörelseformel, i nya sammanhang och med olika sökta storheter. fysik1-blandade-krafter läser det sista
”= tal” / ”≈ tal” i facits uträkning, så den sista raden visar svaret med tre värdesiffror och samma enhet, och alla kort
har ett svar. Hjälpfunktionerna kommer från bygg-fy1-newton-variation-2026-12-04.py.
Logg: agent/FY1_BLANDAT_KRAFT_2026-12-04.md. python tools/bygg-fy1-blandat-kraft-2026-12-04.py [--skriv]"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
kort, facit = NV.kort, NV.facit
G = 9.82
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, PL = ['procedur'], ['procedur', 'problemlösning']
BK = ('Blandat – rörelse och kraft', 'blandat_kraft__rorelse_och_kraft')
N2L = 'Newtons andra lag: \\(F_{\\text{res}}=ma\\)'
HAST = 'Hastighetsformeln: \\(v=v_0+at\\)'
STR = 'Sträckformeln: \\(s=v_0t+\\dfrac{at^2}{2}\\)'
TID = 'Tidlösa formeln: \\(v^2=v_0^2+2as\\)'

kort('4.1270', 'blandat_kraft', *BK, 'elbil som startar', 1,
     '<p>En elbil med massan 1 600 kg startar från stillastående. Den resulterande kraften framåt är 4,8 kN. Vilken fart har bilen efter 5,0 s?</p>',
     facit([(N2L, '$$a=\\frac{4\\,800}{1\\,600}=3{,}0\\ \\mathrm{m/s^2}'), (HAST + ' från vila', '$$v=3{,}0\\cdot5{,}0=15\\ \\mathrm{m/s}')], '15 m/s.'),
     '<p>Räkna först ut accelerationen.</p>', P, svar=(15, 'm/s', 2))
kort('4.1271', 'blandat_kraft', *BK, 'kundvagn som skjuts iväg', 1,
     '<p>En kundvagn med massan 20 kg står stilla. Du skjuter den så att den resulterande kraften blir 30 N. Hur långt har vagnen rullat efter 2,0 s?</p>',
     facit([(N2L, '$$a=\\frac{30}{20}=1{,}5\\ \\mathrm{m/s^2}'), (STR + ' från vila', '$$s=\\frac{1{,}5\\cdot2{,}0^2}{2}=3{,}0\\ \\mathrm m')], '3,0 m.'),
     '<p>Accelerationen får du ur kraften. Vagnen startar från vila.</p>', P, svar=(3.0, 'm', 2))
kort('4.1272', 'blandat_kraft', *BK, 'puck som bromsas på isen', 1,
     '<p>En hockeypuck med massan 0,17 kg glider med farten 12 m/s och stannar på 4,0 s. Hur stor är den bromsande kraften?</p>',
     facit([(HAST + ', lös ut \\(a\\)', '$$a=\\frac{0-12}{4{,}0}=-3{,}0\\ \\mathrm{m/s^2}'), (N2L, '$$F=0{,}17\\cdot3{,}0=0{,}51\\ \\mathrm N')], '0,51 N.'),
     '<p>Hur snabbt minskar farten varje sekund?</p>', P, svar=(0.51, 'N', 2))
kort('4.1273', 'blandat_kraft', *BK, 'hiss som startar', 1,
     '<p>En hiss med massan 900 kg ökar farten från 0 till 2,0 m/s på 2,5 s. Hur stor är den resulterande kraften på hissen?</p>',
     facit([(HAST + ', lös ut \\(a\\)', '$$a=\\frac{2{,}0}{2{,}5}=0{,}80\\ \\mathrm{m/s^2}'), (N2L, '$$F=900\\cdot0{,}80=720\\ \\mathrm N')], '720 N.'),
     '<p>Räkna ut accelerationen ur fartändringen.</p>', P, svar=(720, 'N', 2))
kort('4.1274', 'blandat_kraft', *BK, 'löpare i starten', 1,
     '<p>En sprinter med massan 65 kg ökar farten från 0 till 8,0 m/s på 2,0 s efter starten. Hur stor är den resulterande kraften på sprintern i medel?</p>',
     facit([(HAST + ', lös ut \\(a\\)', '$$a=\\frac{8{,}0}{2{,}0}=4{,}0\\ \\mathrm{m/s^2}'), (N2L, '$$F=65\\cdot4{,}0=260\\ \\mathrm N')], '260 N.'),
     '<p>Medelaccelerationen är fartändringen delad med tiden.</p>', P, svar=(260, 'N', 2))
kort('4.1275', 'blandat_kraft', *BK, 'bromskraft ur bromssträcka', 1,
     '<p>En bil med massan 1 200 kg bromsar från 25 m/s till stillastående på sträckan 50 m. Hur stor är bromskraften?</p>',
     facit([(TID + ', lös ut \\(a\\)', '$$a=\\frac{0-25^2}{2\\cdot50}=-6{,}25\\ \\mathrm{m/s^2}'),
            (N2L, '$$F=1\\,200\\cdot6{,}25=7{,}5\\cdot10^{3}\\ \\mathrm N')], '7 500 N.'),
     '<p>Tiden är inte given. Vilken rörelseformel klarar sig utan den?</p>', P, svar=(7500, 'N', 2))
kort('4.1276', 'blandat_kraft', *BK, 'spark på en fotboll', 1,
     '<p>En fotboll med massan 0,43 kg ligger stilla. En spark som varar 0,010 s ger bollen farten 25 m/s. Hur stor är medelkraften från foten?</p>',
     facit([(HAST + ', lös ut \\(a\\)', '$$a=\\frac{25}{0{,}010}=2\\,500\\ \\mathrm{m/s^2}'),
            (N2L, '$$F=0{,}43\\cdot2\\,500\\approx1{,}08\\cdot10^{3}\\ \\mathrm N')], 'Ungefär 1 100 N.'),
     '<p>Sparken är kort, så accelerationen blir mycket stor.</p>', P, svar=(1075, 'N', 2))
kort('4.1277', 'blandat_kraft', *BK, 'vagn på ett luftspår', 1,
     '<p>En vagn med massan 2,0 kg står stilla på ett friktionsfritt luftspår. Den dras med den horisontella kraften 0,80 N. Vilken fart har den när den har rullat 1,5 m?</p>',
     facit([(N2L, '$$a=\\frac{0{,}80}{2{,}0}=0{,}40\\ \\mathrm{m/s^2}'), (TID + ' från vila', '$$v=\\sqrt{2\\cdot0{,}40\\cdot1{,}5}\\approx1{,}10\\ \\mathrm{m/s}')], '1,10 m/s.'),
     '<p>Tiden är inte given.</p>', P, svar=(math.sqrt(1.2), 'm/s', 2))
kort('4.1278', 'blandat_kraft', *BK, 'skidåkare som glider ut', 2,
     '<p>En skidåkare glider på plan mark med farten 6,0 m/s. Friktionstalet mellan skidorna och snön är 0,050. Hur långt glider hon innan hon stannar? Bortse från luftmotståndet.</p>',
     facit([('Friktionen ger retardationen: \\(a=\\mu g\\)', '$$a=0{,}050\\cdot9{,}82=0{,}491\\ \\mathrm{m/s^2}'),
            (TID, '$$s=\\frac{6{,}0^2}{2\\cdot0{,}491}\\approx36{,}7\\ \\mathrm m')], 'Ungefär 37 m.'),
     '<p>Massan behövs inte: \\(\\mu mg=ma\\).</p>', PL, svar=(36 / (2 * 0.05 * G), 'm', 2))
kort('4.1279', 'blandat_kraft', *BK, 'modellraket när motorn slocknar', 2,
     '<p>En modellraket med massan 2,5 kg står på marken. Motorn ger kraften 60 N rakt uppåt i 1,2 s. Vilken fart har raketen när motorn slocknar? Bortse från luftmotståndet och från att massan minskar.</p>',
     facit([(N2L + ', uppåt positivt', '$$a=\\frac{60-2{,}5\\cdot9{,}82}{2{,}5}\\approx14{,}18\\ \\mathrm{m/s^2}'),
            (HAST + ' från vila', '$$v=14{,}18\\cdot1{,}2\\approx17{,}0\\ \\mathrm{m/s}')], '17 m/s.'),
     '<p>Tyngdkraften verkar nedåt hela tiden. Vilken är den resulterande kraften?</p>', PL, svar=((60 - 2.5 * G) / 2.5 * 1.2, 'm/s', 2))
kort('4.1280', 'blandat_kraft', *BK, 'hissens höjd efter starten', 2,
     '<p>En hiss med massan 800 kg står stilla. Kabeln drar sedan hissen uppåt med kraften 9,0 kN. Hur högt har hissen kommit efter 3,0 s?</p>',
     facit([(N2L + ', uppåt positivt', '$$a=\\frac{9\\,000-800\\cdot9{,}82}{800}=1{,}43\\ \\mathrm{m/s^2}'),
            (STR + ' från vila', '$$s=\\frac{1{,}43\\cdot3{,}0^2}{2}\\approx6{,}44\\ \\mathrm m')], '6,4 m.'),
     '<p>Den resulterande kraften är kabelkraften minus tyngden.</p>', PL, svar=((9000 - 800 * G) / 800 * 4.5, 'm', 2))
kort('4.1281', 'blandat_kraft', *BK, 'pulka med friktion', 2,
     '<p>En pulka med massan 12 kg står stilla. Ali drar den horisontellt med kraften 40 N. Friktionstalet mot snön är 0,15. Vilken fart har pulkan efter 4,0 s?</p>',
     facit([('Friktionskraft: \\(F_f=\\mu mg\\)', '$$F_f=0{,}15\\cdot12\\cdot9{,}82\\approx17{,}7\\ \\mathrm N'),
            (N2L, '$$a=\\frac{40-17{,}7}{12}\\approx1{,}86\\ \\mathrm{m/s^2}'), (HAST + ' från vila', '$$v=1{,}86\\cdot4{,}0\\approx7{,}44\\ \\mathrm{m/s}')],
           '7,4 m/s.'),
     '<p>Räkna ut friktionen, sedan den resulterande kraften och accelerationen.</p>', PL, svar=((40 - 0.15 * 12 * G) / 12 * 4, 'm/s', 2))
kort('4.1282', 'blandat_kraft', *BK, 'bromstid i 72 km/h', 2,
     '<p>En bil med massan 1 500 kg kör i 72 km/h. Föraren bromsar och den resulterande bromsande kraften är 9,0 kN. Hur lång tid tar det innan bilen står still?</p>',
     facit([(N2L, '$$a=\\frac{9\\,000}{1\\,500}=6{,}0\\ \\mathrm{m/s^2}'),
            (HAST + ', lös ut \\(t\\)', '$$72\\ \\mathrm{km/h}=20\\ \\mathrm{m/s},\\quad t=\\frac{20}{6{,}0}\\approx3{,}33\\ \\mathrm s')], '3,3 s.'),
     '<p>Gör om farten till m/s.</p>', P, svar=(20 / 6, 's', 2))
kort('4.1283', 'blandat_kraft', *BK, 'lastbilens drivkraft', 2,
     '<p>En lastbil med massan 8 000 kg ökar farten från 0 till 54 km/h på 20 s. Motståndskrafterna är tillsammans 1 200 N. Hur stor drivande kraft behövs?</p>',
     facit([(HAST + ', lös ut \\(a\\)', '$$54\\ \\mathrm{km/h}=15\\ \\mathrm{m/s},\\quad a=\\frac{15}{20}=0{,}75\\ \\mathrm{m/s^2}'),
            (N2L + ': \\(F-F_m=ma\\)', '$$F=8\\,000\\cdot0{,}75+1\\,200=7{,}2\\cdot10^{3}\\ \\mathrm N')], '7 200 N.'),
     '<p>Drivkraften ska både accelerera lastbilen och övervinna motståndet.</p>', PL, svar=(7200, 'N', 2))
kort('4.1284', 'blandat_kraft', *BK, 'kloss som skjuts uppför ett plan', 3,
     '<p>En kloss skjuts uppför ett friktionsfritt plan som lutar 25°. Den lämnar handen med farten 5,0 m/s. Hur lång tid tar det innan den vänder?</p>',
     facit([('Tyngdkraftens komposant bromsar: \\(a=g\\sin\\alpha\\)', '$$a=9{,}82\\cdot\\sin25^\\circ\\approx4{,}15\\ \\mathrm{m/s^2}'),
            (HAST + ', lös ut \\(t\\)', '$$t=\\frac{5{,}0}{4{,}15}\\approx1{,}20\\ \\mathrm s')], '1,2 s.'),
     '<p>Klossen vänder när farten är noll.</p>', PL, svar=(5 / (G * math.sin(math.radians(25))), 's', 2))
kort('4.1285', 'blandat_kraft', *BK, 'kraften i släpvagnens koppling', 3,
     '<p>En bil med massan 1 300 kg drar en släpvagn med massan 500 kg. De ökar farten från 0 till 15 m/s på 10 s. Bortse från motståndskrafter. Hur stor är kraften i kopplingen mellan bilen och släpvagnen?</p>',
     facit([(HAST + ', lös ut \\(a\\)', '$$a=\\frac{15}{10}=1{,}5\\ \\mathrm{m/s^2}'),
            (N2L + ' för släpvagnen', '$$F=500\\cdot1{,}5=750\\ \\mathrm N')], '750 N.'),
     '<p>Frilägg släpvagnen. Vilken kraft accelererar den?</p>', PL, svar=(750, 'N', 2))
kort('4.1286', 'blandat_kraft', *BK, 'fallskärm som vecklas ut', 3,
     '<p>En fallskärmshoppare med massan 80 kg faller med farten 50 m/s. När skärmen vecklas ut bromsas farten till 6,0 m/s på 2,0 s. Hur stor är luftmotståndet i medel under inbromsningen?</p>',
     facit([(HAST + ', lös ut \\(a\\)', '$$a=\\frac{6{,}0-50}{2{,}0}=-22\\ \\mathrm{m/s^2}\\ \\text{(nedåt positivt)}'),
            (N2L + ', nedåt positivt: \\(mg-F_L=ma\\)', '$$F_L=80\\cdot(9{,}82+22)\\approx2{,}55\\cdot10^{3}\\ \\mathrm N')], 'Ungefär 2 500 N.'),
     '<p>Accelerationen är riktad uppåt. Luftmotståndet måste vara större än tyngden.</p>', PL, svar=(80 * (G + 22), 'N', 2))
kort('4.1287', 'blandat_kraft', *BK, 'hissens fart ur vågens utslag', 3,
     '<p>Amir har massan 55 kg och står på en våg i en hiss. Hissen startar från stillastående uppåt, och under de första 2,0 s visar vågen 600 N. Vilken fart har hissen efter de 2,0 s?</p>',
     facit([(N2L + ', uppåt positivt: \\(F_N-mg=ma\\)', '$$a=\\frac{600-55\\cdot9{,}82}{55}\\approx1{,}09\\ \\mathrm{m/s^2}'),
            (HAST + ' från vila', '$$v=1{,}09\\cdot2{,}0\\approx2{,}18\\ \\mathrm{m/s}')], '2,2 m/s.'),
     '<p>Vågen visar normalkraften. Vilken acceleration ger den?</p>', PL, svar=((600 - 55 * G) / 55 * 2, 'm/s', 2))

NY = NV.NY


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    arr = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    sist = [u['id'] for u in arr if u['omr'] == 'blandat_kraft'][-1]
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    m = src.index(f'"id": "{sist}"')
    _, slut = json.JSONDecoder().raw_decode(src, src.rindex('{', 0, m))
    txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in NY)
    src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort')
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_BLANDAT_KRAFT_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
