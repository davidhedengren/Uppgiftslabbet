r"""Egna sammanhang för textuppgifter som bara skilde sig i talen (kvalitetslyftet fas 5, omgång 20, 2026-12-22).

Ma1, Ma3c, Matf1 och Fy2. Talen är oförändrade utom i Ma1 0.827, som var identisk med 0.795.
Fy2 2.507 c, 2.508 c, 2.521 b och 2.522 b angav mellanresultat som inte stämde med svaret i a. Idempotent.

  python -X utf8 tools/sammanhang-2-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# kurs -> id -> (ny fråga, ny ledtråd eller None, [(gammalt, nytt) i facit], {övriga nycklar})
NYTT = {
    'ma1': {
        '0.827': ('I en påse är förhållandet röda kulor : gröna kulor = 7:4. När 9 röda kulor tas bort blir det lika många röda som gröna. Hur många gröna kulor finns i påsen?',
                  'Skriv antalen som 7k och 4k. Vad händer med antalet röda kulor när 9 tas bort?',
                  [('flickor: ', 'röda: '), ('pojkar: ', 'gröna: '), ('5k', '7k'), ('6 flickor har gått', '9 röda kulor har tagits bort'), ('grupperna lika stora', 'antalen lika stora'),
                   ('7k-6=4k', '7k-9=4k'), ('k=6', 'k=3'), ('Pojkarna från början', 'Antalet gröna kulor'), (r'4\cdot6=24', r'4\cdot3=12'), ('24 pojkar', '12 gröna kulor')], {'rättSvar': 12}),
        '0.683': ('En guldsmed sågar ett 2,4 m långt silverrör i pärlor som är 3 mm långa. För varje pärla försvinner dessutom 0,4 mm av röret som spån. Hur många hela pärlor räcker röret till?',
                  'Hur mycket av röret går åt för varje färdig pärla, spånet inräknat?',
                  [('Varje bit tar', 'Varje pärla tar'), ('705 bitar', '705 pärlor'), ('705 hela bitar', '705 hela pärlor')], {}),
        '0.692': ('Ett plaströr som är 1,68 m långt sågas till brickor som är 4 mm tjocka. Sågbladet tar bort 0,8 mm av röret för varje bricka. Hur många hela brickor blir det?',
                  'Hur långt är röret i millimeter? Hur mycket tar varje bricka med sågspåret?',
                  [('Varje bit tar', 'Varje bricka tar'), ('350 hela bitar', '350 hela brickor')], {}),
        '0.689': ('En rund trästav som är 1,26 m lång sågas till spelmarker som är 3,5 mm tjocka. För varje spelmarker blir 0,7 mm av staven sågspån. Hur många hela spelmarker räcker staven till?',
                  'Hur många millimeter av staven går åt till en spelmarker, sågspånet inräknat?',
                  [('Varje distans tar', 'Varje spelmarker tar'), ('300 hela distanser', '300 hela spelmarker')], {}),
        '0.690': ('Forskare skivar en 0,72 m lång borrkärna av is i skivor som är 1,5 mm tjocka. För varje skiva försvinner 0,3 mm is när sågen går igenom. Hur många hela skivor får de?',
                  'Skriv borrkärnans längd i millimeter. Hur mycket is går åt per skiva?',
                  [('Varje bit tar', 'Varje skiva tar'), ('400 hela bitar', '400 hela skivor')], {}),
        '0.691': ('En godisfabrik skär en 4,5 m lång lakritssträng i bitar som är 9 mm långa. För varje bit går 1 mm lakrits förlorad. Hur många hela bitar blir det?',
                  'Varje bit tar 9 mm plus spillet. Hur lång är lakritssträngen i millimeter?', [], {}),
        '0.1131': ('Räntan på ett sparkonto är 2 %, och det ger 500 kr på ett år. Hur många kronor skulle räntan 5 % ge på samma belopp?',
                   'Hur många kronor är 1 % av beloppet om 2 % är 500 kr?', [('av lönen', 'av beloppet')], {}),
        '0.1132': ('En kund får 2,5 % rabatt på en resa och betalar då 450 kr mindre. Hur många kronor skulle rabatten ha blivit om den varit 6 %?',
                   'Hur många kronor är 1 % av resans pris?', [('av lönen', 'av priset')], {}),
        '2.539': ('Två orter har 5000 invånare var. Ort A växer med 400 personer per år. Ort B växer med 6 % per år. Hur många invånare har varje ort efter 5 år?',
                  'Hur många fler invånare får ort A varje år? Vad multipliceras antalet med varje år i ort B?',
                  [('Plan A ökar med 400 kr per år', 'Ort A växer med 400 personer per år'), ('Plan B ökar med 6 % per år', 'Ort B växer med 6 % per år'),
                   ('6 % av 5 000 kr är 300 kr, mindre än 400 kr', '6 % av 5 000 är 300, mindre än 400'), ('7 000 kr', '7 000 invånare'), ('6 691 kr', '6 691 invånare')], {'svarEtiketter': ['ort A', 'ort B']}),
        '2.540': ('Två videokanaler har 2000 följare var. Kanal A får 150 nya följare per månad. Kanal B ökar med 5 % per månad. Hur många följare har varje kanal efter 10 månader?',
                  r'Hur många nya följare får kanal A på 10 månader? Vad är \(1{,}05^{10}\)?',
                  [('Plan A ökar med 150 kr per år', 'Kanal A får 150 nya följare per månad'), ('Plan B ökar med 5 % per år', 'Kanal B ökar med 5 % per månad'),
                   ('5 % av 2 000 kr är 100 kr', '5 % av 2 000 är 100'), ('Efter 10 år', 'Efter 10 månader'), ('3 500 kr', '3 500 följare'), ('3 258 kr', '3 258 följare')], {'svarEtiketter': ['kanal A', 'kanal B']}),
        '0.1150': (r'Första dagen går Maja \(\frac{3}{8}\) av en vandringsled. Andra dagen går Maja \(\frac{1}{5}\) av det som då är kvar. Hur stor del av leden är fortfarande kvar?',
                   'Andra dagens femtedel gäller inte hela leden. Vilken del av leden är kvar efter första dagen?',
                   [('Andra dagen målas en del', 'Andra dagen går Maja en del'), ('Det som fortfarande är omålat', 'Det som fortfarande är kvar'), ('av huset', 'av leden')], {}),
    },
    'mato1': {
        '3.987': (r'Ett isblock smälter. Massan är \(m(t)=500-2t^2\) gram efter \(t\) minuter. Hur snabbt minskar massan när \(t=4\)?',
                  r'Vad är derivatan av massan när \(t=4\)? Vad betyder dess tecken?',
                  [("V'(", "m'("), ('volymen ändras', 'massan ändras'), ('Volymen minskar med 16 liter', 'Massan minskar med 16 gram'), ('16 liter/minut', '16 gram/minut')], {'svarEnhet': 'gram/minut'}),
        '3.1105': (r'En ballong läcker luft. Volymen är \(V(t)=500-3t^2\) cm³ efter \(t\) sekunder. Hur snabbt minskar volymen när \(t=5\)?', None,
                   [('30 liter per minut', '30 cm³ per sekund'), ('30 liter/minut', '30 cm³/s')], {'svarEnhet': 'cm³/s'}),
        '3.990': (r'En drönare sjunker mot marken och stiger sedan igen. Höjden är \(h(t)=t^2-10t+30\) meter efter \(t\) sekunder. Vid vilken tidpunkt är drönaren som lägst?',
                  'Vilken hastighet har drönaren i höjdled när den är som lägst? Hur får du hastigheten av höjden?',
                  [('Stilla: hastigheten är noll', 'När drönaren är som lägst är hastigheten i höjdled noll'), ('v(t)=2t-10', "h'(t)=2t-10")], {}),
        '3.1044': (r'En app har \(N(t)=4000+10t+t^2\) användare \(t\) veckor efter lanseringen. Med hur många användare per vecka ökar antalet när det har gått 3 veckor?',
                   r'Vad berättar derivatan av \(N\) om antalet användare? Vilket värde har \(t\)?',
                   [(r'År 2023 motsvarar \(t=3\)', 'Derivatan anger ökningen per vecka'), ('16 invånare per år', '16 användare per vecka')], {}),
        '2.754': (r'En pappersraket skjuts rakt upp. Höjden är \(h(t)=15t-5t^2\) meter efter \(t\) sekunder. Vilken hastighet har raketen efter 1 sekund? Är den på väg upp eller ner?',
                  None, [('Bollens hastighet', 'Raketens hastighet'), ('bollen stiger', 'raketen stiger')], {}),
        '3.1096': ('Under ett oväder regnar det först 4 mm per timme i 3 timmar och sedan 2 mm per timme i 6 timmar. Hur mycket regn faller totalt?',
                   'Hur många millimeter regn faller under de första 3 timmarna? Hur många under de följande 6?',
                   [('konstant flöde', 'konstant regnintensitet'), (r'\text{liter}', r'\text{mm}'), ('24 liter', '24 mm')], {'svarEnhet': 'mm'}),
        '3.1107': ('En vandrare går först med farten 5 km/h i 2 timmar och sedan uppför med farten 2 km/h i 5 timmar. Hur långt går vandraren totalt?',
                   'Hur långt går vandraren under de första 2 timmarna? Hur långt under de följande 5?',
                   [('konstant flöde', 'konstant fart'), (r'\text{liter}', r'\text{km}'), ('20 liter', '20 km')], {'svarEnhet': 'km'}),
        '3.1062': ('En elbil laddas från ett vanligt vägguttag med effekten 2 kW i 3 timmar. Hur mycket energi tar bilen emot?', None, [], {}),
        '3.911': ('En rektangulär badplats vid en rak strand ska avgränsas med 60 m flytlina. Ingen lina behövs längs stranden. Hur långt ut från stranden ska badplatsen gå för att arean ska bli så stor som möjligt?',
                  r'Hur mycket lina blir kvar till sidan längs stranden om de andra två är \(x\)?', [('längs väggen', 'längs stranden')], {}),
        '3.1001': (r'En leksaksraket skjuts rakt upp från en ramp. Höjden över marken är \(h(t)=-5t^2+10t+1\) meter efter \(t\) sekunder. Hur högt når raketen?',
                   'Vad är derivatan när raketen är som högst? Vilken höjd har den då?', [('Bollen är', 'Raketen är')], {}),
        '3.917': (r'Ett kafé säljer kakor för \(x\) kr styck. Vinsten per dag är då \(V(x)=-2x^2+60x-50\) kr. Bestäm den största möjliga vinsten.',
                  'Vilket pris ger störst vinst? Hur stor är vinsten då?', [('Största vinsten vid 15 varor', 'Största vinsten när en kaka kostar 15 kr')], {}),
        '3.879': (r'Två positiva tal har summan 6. Det ena talet är \(x\) och det andra är \(6-x\). För vilket värde på \(x\) blir produkten av talen störst?',
                  r'Hur skriver du produkten som en funktion av \(x\)? För vilket \(x\) är den störst?', [('Arean är en nedåtvänd parabel', 'Produktens graf är en nedåtvänd parabel'), ('A(x)', 'P(x)')], {}),
        '3.883': (r'Ett 60 cm långt snöre läggs ut så att det bildar en rektangel. Ena sidan är \(x\) cm och den andra blir då \(30-x\) cm. För vilket värde på \(x\) blir rektangelns area störst?', None, [], {}),
        '3.933': (r'En rektangulär rabatt ska få en kant av sten som är totalt 44 m lång. Ena sidan är \(x\) m och den andra blir då \(22-x\) m. För vilket värde på \(x\) blir rabattens area störst?', None, [], {}),
    },
    'matf1': {
        '1.561': ('I en låda ligger 10 batterier, varav 4 är urladdade. Två batterier tas slumpmässigt ur lådan. Bestäm sannolikheten att båda är urladdade.',
                  'På hur många sätt kan båda väljas bland de urladdade? Hur många urval finns det totalt?',
                  [('10 föremålen', '10 batterierna'), ('4 av den efterfrågade sorten', '4 urladdade'), ('6 övriga', '6 laddade')], {}),
        '1.562': ('I ett elevråd sitter 9 elever, varav 3 går i årskurs 1. Tre av eleverna väljs slumpmässigt till en arbetsgrupp. Bestäm sannolikheten att exakt en av dem går i årskurs 1.',
                  'Hur många av de tre ska komma från de andra årskurserna? På hur många sätt kan varje del väljas?',
                  [('9 föremålen', '9 eleverna'), ('3 av den efterfrågade sorten', '3 i årskurs 1')], {}),
    },
    'fy2': {
        '4.343': ('En blu-ray-spelare läser skivan med en laser som har våglängden 405 nm och effekten 5,0 mW. Hur många fotoner sänder lasern ut per sekund?', None, [], {}),
        '5.59': (r'Ljuset från en avlägsen galax visar att den rör sig bort från oss med farten 14 000 km/s. Hubblekonstanten är \(70\) km/(s·Mpc). Uppskatta hur långt bort galaxen ligger.', None, [], {}),
        '6.60': ('En astronaut reser med farten 0,95c. Astronautens klocka visar att resan tar 2 år. Hur lång tid tar resan enligt jorden?', None, [('ser skeppet röra sig', 'ser astronauten röra sig')], {}),
        '6.63': ('I ett tankeexperiment har ett tåg egenlängden 50 m och passerar en perrong med farten 0,9c. Vilken längd mäts från perrongen?',
                 'I vilket system är tåget 50 m långt? Hur stor är gammafaktorn vid den farten?',
                 [('skeppet', 'tåget'), ('på jorden', 'på perrongen'), ('från jorden', 'från perrongen')], {}),
        '3.134': ('En metallstav som är 0,4 m lång dras med farten 5 m/s genom ett homogent magnetfält på 0,45 T. Staven, rörelsen och fältet är vinkelräta mot varandra. Bestäm den inducerade spänningen mellan stavens ändar.', None, [], {}),
        '2.197': ('Ljudnivån i en verkstad är 35 dB högre än i ett bibliotek. Hur många gånger större är ljudintensiteten i verkstaden?', None, [], {}),
    },
}

# Givna mellanresultat i delfrågor som inte stämde med svaret i en tidigare del.
MELLANVARDEN = [
    ('2.507', 'Fjäderkonstanten är 5,0 N/m', 'Fjäderkonstanten är 11,5 N/m'),
    ('2.508', 'Den totala energin är 17,1 J', 'Den totala energin är 0,162 J'),
    ('2.521', 'Fjäderkonstanten är 59 N/m', 'Fjäderkonstanten är 44,8 N/m'),
    ('2.522', 'Amplituden är 5,5 cm', 'Amplituden är 6,2 cm'),
    ('2.472', 'Fjäderkonstanten är 18 N/m', 'Fjäderkonstanten är 18,5 N/m'),
]


def main():
    ut = {}
    for kurs, kort in NYTT.items():
        k = ut[kurs] = Kortbyte(kurs)
        for uid, (t, led, byten, ovrigt) in kort.items():
            q = k.kopia(uid)
            ny = f'<p>{t}</p>'
            if q['t'] == ny:
                continue
            assert '<svg' not in q['t'] and '<table' not in q['t'] and not q.get('spelDelar'), uid
            q['t'] = ny
            if led:
                q['ledtrad'] = f'<p>{led}</p>' if q['ledtrad'].startswith('<p>') else led
            for a, b in byten:
                rx = re.escape(a).replace(r'\ ', r'\s')
                assert re.search(rx, q['s']), (uid, a)
                q['s'] = re.sub(rx, lambda m: b, q['s'])
            q.update(ovrigt)
            k.byt(q)
        if kurs == 'fy2':
            for uid, gammalt, nytt in MELLANVARDEN:
                q = k.kopia(uid)
                d = next(d for d in q['spelDelar'] if gammalt in d['t'] or nytt in d['t'])
                d['t'] = d['t'].replace(gammalt, nytt)
                k.byt(q)
        k.spara('--skriv' in sys.argv)
    return ut


if __name__ == '__main__':
    main()
