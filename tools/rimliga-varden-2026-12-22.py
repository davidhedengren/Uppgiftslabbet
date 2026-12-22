r"""Orimliga värden och fel föremål i Fy1 och Ma3c (omgång 24, 2026-12-22). Idempotent.

  python -X utf8 tools/rimliga-varden-2026-12-22.py [--skriv]

5.598/5.599: bensin ger cirka 32 MJ per liter, det vill säga 43 MJ per kg vid densiteten 0,75 kg/L.
"""
import json
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BYT = {  # (gammalt, nytt) i alla kortets texter
    'fy1': {
        '3.28': [('En simmare startar', 'En elsparkcykel startar'), ('har simmaren', 'har elsparkcykeln')],
        '4.687': [('kör in i en bergvägg', 'kör in i en snövall'), ('Under kollisionen bromsas bilen', 'I snön bromsas bilen')],
        '5.493': [('En skateboardåkare med massan 55 kg', 'En snowboardåkare med massan 55 kg')],
        '5.113': [('konstant 80 N', 'konstant 240 N'), (r'\frac{1200-80}{850}\approx1{,}32', r'\frac{1200-240}{850}\approx1{,}13'),
                  (r'\frac{600-80}{850}\approx0{,}612', r'\frac{600-240}{850}\approx0{,}424'), ('1200 N och 1,32 m/s², respektive 600 N och 0,612 m/s²', '1200 N och 1,13 m/s², respektive 600 N och 0,424 m/s²'),
                  (r'\frac{6000}{80}=75', r'\frac{6000}{240}=25'), ('</strong> 75 m/s', '</strong> 25 m/s')],
        '5.598': [('ger 40 MJ per liter', 'ger 32 MJ per liter'), (r'0{,}35\cdot40\cdot10^6=1{,}4\cdot10^7', r'0{,}35\cdot32\cdot10^6=1{,}12\cdot10^7'),
                  (r'\frac{1{,}4\cdot10^7}{2500}=5600', r'\frac{1{,}12\cdot10^7}{2500}=4480'), ('</strong> 5600 m', '</strong> 4480 m'),
                  (r'0{,}80\cdot40\cdot10^6=6{,}4\cdot10^6', r'0{,}80\cdot32\cdot10^6=5{,}12\cdot10^6'), (r'\frac{6{,}4\cdot10^6}{10\,000}=640', r'\frac{5{,}12\cdot10^6}{10\,000}=512'),
                  ('</strong> 640 N', '</strong> 512 N'), (r'\dfrac{E}{40\ \mathrm{MJ/L}}', r'\dfrac{E}{32\ \mathrm{MJ/L}}'),
                  (r'\frac{3{,}64\cdot10^6}{40\cdot10^6}\approx0{,}0909\ \mathrm L=90{,}9', r'\frac{3{,}64\cdot10^6}{32\cdot10^6}\approx0{,}114\ \mathrm L=114'), ('</strong> 90,9 ml', '</strong> 114 ml')],
        '5.599': [('densitet är 0,80 kg/L, och bensinen ger 32 MJ per kg', 'densitet är 0,75 kg/L, och bensinen ger 43 MJ per kg'), (r'V\cdot32\ \mathrm{MJ/kg}', r'V\cdot43\ \mathrm{MJ/kg}'),
                  (r'm=0{,}80\cdot0{,}75=0{,}60\ ', r'm=0{,}75\cdot0{,}75\approx0{,}563\ '), (r'0{,}60\cdot32\cdot10^6=1{,}92\cdot10^7', r'0{,}563\cdot43\cdot10^6\approx2{,}42\cdot10^7'),
                  (r'{1{,}92\cdot10^7}\approx0{,}321=32{,}1', r'{2{,}42\cdot10^7}\approx0{,}255=25{,}5'), ('</strong> 32,1 %', '</strong> 25,5 %')],
        '5.600': [('Bensinen ger 40 MJ per liter', 'Bensinen ger 32 MJ per liter'), (r'\frac{2{,}3\cdot40\cdot10^6}{3600}\approx25\,556', r'\frac{2{,}3\cdot32\cdot10^6}{3600}\approx20\,444'),
                  (r'\frac{3400}{25\,556}\approx0{,}133=13{,}3', r'\frac{3400}{20\,444}\approx0{,}166=16{,}6'), ('</strong> 13,3 %', '</strong> 16,6 %')],
    },
    'mato1': {
        '3.349': [('Höjden hos en boll modelleras', 'Höjden hos en drönare modelleras'), ('När är bollen som högst', 'När är drönaren som högst')],
        '3.1574': [('Temperaturen i ett kylrum', 'Temperaturen i ett frysrum'), ('efter att kylaggregatet startade', 'efter att frysaggregatet startade')],
    },
}
LISTA = {  # delfrågor i löptext blir en lista som i övriga kort
    'fy2': {
        '5.477': [('<p>a) Hur mycket massa', '<ol type="a"><li>Hur mycket massa'), ('varje sekund?<br>b) Hur många', 'varje sekund?</li><li>Hur många'), ('luminositeten är konstant?</p>', 'luminositeten är konstant?</li></ol>')],
        '6.370': [('<p>Hur lång tid tar resan</p><p>a) enligt', '<p>Hur lång tid tar resan</p><ol type="a"><li>enligt'), ('klockor på jorden</p><p>b) enligt besättningens klockor?</p>', 'klockor på jorden</li><li>enligt besättningens klockor?</li></ol>')],
    },
    'matf1': {
        '2.15': [('<p>a) Beräkna', '<ol type="a"><li>Beräkna'), ('.</p><p>b) Visa', '.</li><li>Visa'), ('.</p><p>c) Vilket värde närmar sig populationen på lång sikt?</p>', '.</li><li>Vilket värde närmar sig populationen på lång sikt?</li></ol>')],
        '4.46': [('<p>a) ', '<ol type="a"><li>'), (' &nbsp;&nbsp; b) ', '</li><li>'), (' &nbsp;&nbsp; c) ', '</li><li>'), (' &nbsp;&nbsp; d) ', '</li><li>'), (r'\(f(x)=x^2\)</p>', r'\(f(x)=x^2\)</li></ol>')],
    },
}
SVAR = {'5.598': ([4480, 512, 800000 / 0.22 / 32e6 * 1000], [5, 0.5, 0.5]), '5.599': ([None, 13700 * 450 / (0.75 * 0.75 * 43e6) * 100], None),
        '5.600': ([None, 3.4 * 3.6 / (2.3 * 32) * 100, None, None], None)}

for kurs, kort in BYT.items():
    k = Kortbyte(kurs)
    for uid, par in kort.items():
        q = k.kopia(uid)
        text = json.dumps(q, ensure_ascii=False)
        for gammalt, nytt in par:
            g, n = (json.dumps(x, ensure_ascii=False)[1:-1] for x in (gammalt, nytt))
            if g not in text and n not in text:
                print('HITTAR INTE', uid, gammalt)
            text = text.replace(g, n)
        q = json.loads(text)
        if uid in SVAR:
            varden, tol = SVAR[uid]
            q['rättSvar'] = [g if v is None else v for v, g in zip(varden, q['rättSvar'])]
            q['tolerans'] = tol or q['tolerans']
        if q != k.Q[uid]:
            print(uid)
            k.byt(q)
    k.spara('--skriv' in sys.argv)

for kurs, kort in LISTA.items():
    k = Kortbyte(kurs)
    for uid, par in kort.items():
        q = k.kopia(uid)
        t = q['t']
        if '<ol type="a">' in t:
            continue
        for g, n in par:
            assert t.count(g) == 1, (uid, g)
            t = t.replace(g, n)
        q['t'] = t
        k.byt(q)
        print(uid, t)
    k.spara('--skriv' in sys.argv)
