# -*- coding: utf-8 -*-
r"""Omgång 203: företag tillverkar cyklar och muggar, inte "enheter"

I ekonomikorten stod det att ett företag tillverkar "x enheter av en vara". Nu har varan ett namn, vald så att antal och
priser blir rimliga. Detsamma gäller "ett värde", "en händelse" och "enheter" i några Ma1-kort. Tal och svar är oförändrade.

Kör:  python -X utf8 tools/varan-har-ett-namn-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

BYT = {
    'mato1': {
        '3.98': [('Ett mindre företags vinst per dag', 'Ett bageris vinst per dag'), ('är antalet producerade tiotal enheter och', 'är antalet tiotal bakade tårtor och'),
                 ('12 tiotal, alltså 120 enheter.', '12 tiotal, alltså 120 tårtor.'), ('alltså 120 enheter per dag.', 'alltså 120 tårtor per dag.')],
        '3.161': [('Ett företag modellerar vinsten med', 'Ett snickeri modellerar vinsten i kronor med'), ('är antal tillverkade enheter.', 'är antalet tillverkade fågelholkar.'),
                  ('Hur många enheter ska tillverkas', 'Hur många fågelholkar ska tillverkas'), ('Antalet enheter kan inte', 'Antalet fågelholkar kan inte'),
                  ('</strong> 30 enheter.', '</strong> 30 fågelholkar.'), ('för rimliga produktionsvolymer', 'för rimliga antal')],
        '3.400': [(r'När ett företag tillverkar \(x\) enheter är kostnaden per enhet', r'När ett företag trycker \(x\) muggar är kostnaden per mugg i kronor'),
                  ('Hur många enheter ska tillverkas för att kostnaden per enhet ska', 'Hur många muggar ska tryckas för att kostnaden per mugg ska'), (r'</strong> \(x=300\) enheter', '</strong> 300 muggar')],
        '3.409': [(r'Ett företag modellerar intäkten och kostnaden vid produktion av \(x\) enheter med', r'Ett företag säljer \(x\) mobilskal per månad. Intäkten och kostnaden i kronor är'),
                  ('Bestäm den produktionsnivå som ger största möjliga vinst enligt modellen.', 'Hur många mobilskal ger störst vinst enligt modellen?'), ('</strong> 300 enheter', '</strong> 300 mobilskal')],
        '3.651': [(r'Intäkten när ett företag säljer \(x\) enheter av en vara är', r'Intäkten när en butik säljer \(x\) tröjor är'), ('Ytterligare en enhet ger', 'Ytterligare en tröja ger'), ('40 kr per enhet', '40 kr per tröja')],
        '3.654': [(r'för att tillverka \(x\) enheter av en vara är', r'för att tillverka \(x\) ljuslyktor är'), ('6 kr per enhet', '6 kr per ljuslykta')],
        '3.811': [(r'Vinsten i tusen kronor vid försäljning av \(x\) enheter modelleras av', r'Vinsten i tusen kronor när ett varv säljer \(x\) båtar modelleras av'), ('</strong> 20 enheter', '</strong> 20 båtar')],
        '2.1556': [('Kostnaden per enhet är', 'Kostnaden per klänning är'), (r'när ett företag tillverkar \(x\) enheter.', r'när en ateljé syr \(x\) klänningar.'),
                   ('När tillverkningen ökar från 10 enheter minskar kostnaden per enhet med cirka 15 kr per extra enhet.', 'När antalet ökar från 10 klänningar minskar kostnaden per klänning med cirka 15 kr för varje extra klänning.')],
        '2.1562': [('Kostnaden per enhet är', 'Kostnaden per kruka är'), (r'när \(x\) enheter tillverkas.', r'när \(x\) krukor tillverkas.'), ('den lägsta kostnaden per enhet?', 'den lägsta kostnaden per kruka?'), ('160 kr per enhet.', '160 kr per kruka.')],
        '3.1501': [(r'Kostnaden \(K(x)\) kr för att tillverka \(x\) enheter har derivatan', r'När en fabrik tillverkar \(x\) stolar är kostnaden \(K(x)\) kr per stol. Kostnaden har derivatan')],
        '3.1507': [(r'kr per enhet när ett företag tillverkar \(x\) enheter.', r'kr per boll när ett företag tillverkar \(x\) bollar.'), ('den lägsta kostnaden per enhet?', 'den lägsta kostnaden per boll?'), ('45 kr per enhet.', '45 kr per boll.')],
        '4.69': [('Minst 20 enheter protein och minst 18 enheter mineral krävs.', 'Blandningen ska innehålla minst 20 hg protein och minst 18 hg fibrer.'),
                 ('Ett kg X ger 4 protein och 2 mineral och', 'Ett kg X innehåller 4 hg protein och 2 hg fibrer och'), ('Ett kg Y ger 2 protein och 3 mineral och', 'Ett kg Y innehåller 2 hg protein och 3 hg fibrer och'),
                 ('vilket ger mineralen?', 'vilket ger fibrerna?')],
        '4.95': [('producerar den 12 000 enheter.', 'producerar den 12 000 flaskor.'), ('Hur många enheter producerar', 'Hur många flaskor producerar'), (r'</strong> \(84\,800\) enheter', r'</strong> \(84\,800\) flaskor')],
        '4.269': [(r'Ett företag tillverkar \(x\) enheter av produkt A och \(y\) enheter av produkt B.', r'Ett snickeri tillverkar \(x\) pallar och \(y\) hyllor i veckan.')],
        '4.307': [(r'En leverans ska innehålla \(x\) enheter av vara A och \(y\) enheter av vara B.', r'En fruktkorg ska innehålla \(x\) äpplen och \(y\) apelsiner.')],
        '3.521': [(r'När ett företag tillverkar \(x\) enheter är kostnaden per enhet \(K(x)', r'När en fabrik tillverkar \(x\) tält är kostnaden per tält \(K(x)'), ('minsta kostnaden per enhet i', 'minsta kostnaden per tält i'),
                  (r'\text{kr per enhet}', r'\text{kr per tält}'), ('294,04 kr per enhet', '294,04 kr per tält')],
        '3.527': [(r'tillverkar \(x\) enheter på en dag', r'tillverkar \(x\) ryggsäckar på en dag')],
        '3.1515': [(r'Kostnaden för att tillverka \(x\) enheter är \(K(x)=0{,}5x^2-30x+800\) kr. Vilken är den lägsta kostnaden?',
                    r'När en verkstad lackerar \(x\) cyklar är kostnaden per cykel \(K(x)=0{,}5x^2-30x+800\) kr.</p><p>Vilken är den lägsta kostnaden per cykel?'),
                   ('efter antalet enheter eller kostnaden?', 'efter antalet cyklar eller kostnaden?'), ('Den lägsta kostnaden är 350 kr.', 'Den lägsta kostnaden är 350 kr per cykel.')],
        '3.1525': [(r'att tillverka \(x\) enheter är', r'att tillverka \(x\) muggar är'), ('Vilken är den lägsta kostnaden per enhet?', 'Vilken är den lägsta kostnaden per mugg?'),
                   ('Hur får du kostnaden per enhet av', 'Hur får du kostnaden per mugg av'), ('Kostnad per enhet', 'Kostnad per mugg'), ('18 kr per enhet.', '18 kr per mugg.')],
        '4.79': [(r'Vid en möjlig produktionsplan används \(x=5\) och \(y=8\). Två resursvillkor är', r'Ett bageri bakar \(x\) satser bullar och \(y\) satser sockerkaka. Mjölet i kg och antalet ägg ger villkoren'),
                 ('Hur mycket av varje resurs återstår vid denna plan?', 'Hur mycket mjöl och hur många ägg blir över när bageriet bakar 5 satser bullar och 8 satser sockerkaka?'),
                 ('Hur mycket av varje resurs går åt när', 'Hur mycket mjöl och hur många ägg går åt när'), ('Första resursen: högerled minus förbrukning', 'Mjölet: högerledet minus det som går åt'),
                 ('Andra resursen: högerled minus förbrukning', 'Äggen: högerledet minus det som går åt'), ('2 respektive 6 enheter', '2 kg mjöl och 6 ägg blir över.')],
        '3.1243': [('</strong> 2 enheter.', r'</strong> \(f(4)\) är 2 större än \(f(0)\).')],
    },
    'mato2': {
        '2.20': [('Kabeln kostar 1 enhet per meter på A-sidan och 2 enheter per meter på B-sidan.', 'Kabeln kostar dubbelt så mycket per meter på B-sidan som på A-sidan.'),
                 (r'Skriv kostnaden som en funktion av \(x\)', 'Kostnaden när en meter kostar 1 på A-sidan och 2 på B-sidan')],
        '3.471': [(r'för att producera \(x\) enheter är', r'för att tillverka \(x\) lampor är'), ('kr/enhet', 'kr/lampa'), ('Bestäm kostnaden för 1000 producerade enheter.', 'Bestäm kostnaden för att tillverka 1000 lampor.')],
        '2.627': [(r'Att tillverka \(x\) enheter kostar', r'Att tillverka \(x\) leksaksbilar kostar'), ('Genomsnittskostnaden per enhet är', 'Genomsnittskostnaden per bil är'), ('på allt fler enheter och', 'på allt fler bilar och')],
    },
    'ma1': {
        '2.405': [('Ett värde är 200 från början och ökar med 10 % per år. Bestäm värdet efter 3 år.', 'Ett samlarkort är värt 200 kr. Värdet ökar med 10 % per år. Vad är kortet värt efter 3 år?'), ('</strong> 266,2', '</strong> Kortet är värt cirka 266 kr.')],
        '2.451': [('Ett värde ökar först med 30 % och minskar sedan med 30 %.', 'Priset på en cykel höjs först med 30 % och sänks sedan med 30 %.'), ('Värdet har minskat med 9 %.', 'Priset har minskat med 9 %.'),
                  ('på det högre värdet.', 'på det högre priset.')],
        '2.534': [('Ett värde ökar med 50 kr varje månad.', 'Saldot på ett konto ökar med 50 kr varje månad.'), ('Ökar värdet med lika många kronor', 'Ökar saldot med lika många kronor'),
                  ('Värdet ökar med 50 kr varje månad.', 'Saldot ökar med 50 kr varje månad.'), ('Här ökar värdet med', 'Här ökar saldot med')],
        '3.61': [(r'Ett värde ökar först med', r'En akties värde ökar först med')],
        '3.160': [('Ett värde ökar i två steg.', 'Priset på en konsertbiljett ökar i två steg.')],
        '5.228': [('En händelse har risk 12 % och 250 personer utsätts för samma risk. Det förväntade antalet händelser är 30.', 'Risken för en viss biverkning är 12 %. Medicinen ges till 250 personer, och det förväntade antalet med biverkningen är 30.'),
                  ('Inträffar det exakt 30 händelser varje gång?', 'Får exakt 30 personer biverkningen varje gång?'), ('kan det bli 25 eller 36 händelser.', 'kan 25 eller 36 få biverkningen.'),
                  ('Exakt 30 händelser måste inträffa bland de 250 personerna.', 'Exakt 30 av de 250 personerna måste få biverkningen.'),
                  ('Varje person får 30 händelser med sannolikheten 12 %.', 'Varje person får biverkningen 30 gånger med sannolikheten 12 %.'),
                  ('som väntas få ungefär 30 händelser, inte varje person.', 'som väntas få ungefär 30 fall, inte varje person.'),
                  ('Minst 30 händelser kommer att inträffa eftersom risken är 12 %.', 'Minst 30 personer kommer att få biverkningen eftersom risken är 12 %.'),
                  ('I genomsnitt väntas cirka 30 händelser i lika stora grupper.', 'I genomsnitt väntas cirka 30 fall i lika stora grupper.'), ('kan få fler eller färre händelser.', 'kan få fler eller färre fall.')],
        '6.60': [('En algmängd mäts under fyra veckor och resultaten är ungefär 100, 110, 120 och 130 enheter.', 'Mängden alger i ett akvarium mäts under fyra veckor och är ungefär 100, 110, 120 och 130 g.')],
        '2.203': [('Modell A ökar med 120 enheter per år. Modell B ökar med 6 % per år.', 'Två modeller beskriver antalet medlemmar i en förening. Enligt modell A ökar antalet med 120 medlemmar per år. Enligt modell B ökar det med 6 % per år.'),
                  ('A ökar med lika många enheter varje år', 'A ökar med lika många medlemmar varje år')],
        '2.544': [('för hur ett skogsbestånd växer.', 'för antalet träd i en skog efter \\(x\\) år.'), ('200 är beståndet från början.', '200 är antalet träd från början.'), ('Beståndet växer med 15 enheter per år', 'Antalet träd ökar med 15 per år'),
                  ('Beståndet växer med 15 % per år', 'Antalet träd ökar med 15 % per år'), ('Beståndet är 15 år gammalt', 'Skogen är 15 år gammal'), ('Beståndet är 15 enheter från början', 'Det finns 15 träd från början')],
        '0.140': [('−5 enheter, alltså en minskning med 5 enheter.', '−5 varor, alltså en minskning med 5 varor.')],
        '1.277': [('Två abonnemang kostar A: 79 kr + 2,50 kr per använd enhet och B: 139 kr + 1 kr per enhet. Antalet enheter är ett icke-negativt heltal. För vilket antal enheter är alternativen lika dyra?',
                   'Två laddabonnemang för elbil kostar A: 79 kr + 2,50 kr per kWh och B: 139 kr + 1 kr per kWh. Räkna med hela kWh. För vilket antal kWh är alternativen lika dyra?'),
                  (r'Priserna för \(x\) enheter', r'Priserna för \(x\) kWh'), ('Vid 40 enheter kostar båda', 'Vid 40 kWh kostar båda'), ('För 0–39 enheter är A billigast, och från 41 enheter är B billigast.', 'För 0–39 kWh är A billigast, och från 41 kWh är B billigast.'),
                  ('Lika dyra vid 40 enheter. A är billigast för 0–39 enheter och B för 41 enheter eller fler.', 'Lika dyra vid 40 kWh. A är billigast för 0–39 kWh och B för 41 kWh eller mer.'),
                  ('Vid vilket antal enheter är', 'Vid vilket antal kWh är')],
        '6.84': [('En maskins produktion under', 'En maskins produktion av kullager under'), ('skiljer sig med minst 100 enheter?', 'skiljer sig med minst 100 kullager?'),
                 ('Ida: cirka 373 enheter, Amir: cirka 432 enheter', 'Ida: cirka 373 kullager, Amir: cirka 432 kullager')],
        '7.116': [('En tabell anger att 4 enheter kräver 12 skruvar och 7 enheter kräver 21 skruvar. Hur många skruvar går det åt per enhet enligt tabellen?',
                   'Enligt en monteringsanvisning kräver 4 hyllor 12 skruvar och 7 hyllor 21 skruvar. Hur många skruvar går det åt per hylla?'), ('för de 7 enheterna också?', 'för de 7 hyllorna också?'),
                  ('Skruvar per enhet i första raden', 'Dela antalet skruvar med antalet hyllor'), ('Kontroll med andra raden', 'Kontroll med de 7 hyllorna'), ('3 skruvar per enhet', '3 skruvar per hylla')],
    },
    'matf1': {
        '4.673': [('är ljusstyrkan 81 enheter och', 'är ljusstyrkan 81 cd och'), ('är den 36 enheter.', 'är den 36 cd.'), ('</strong> 54 enheter.', '</strong> Ljusstyrkan var 54 cd.'),
                  ('till L′ = −kL är', r"till \(L'=-kL\) är")],
        '4.668': [(r'\text{l/min}', r'\text{liter/min}')],
        '4.671': [('</strong> 0.', r'</strong> \(y\) närmar sig 0.')],
        '4.675': [(r'är \(g(x)\) alltså 1,5 · 20 = 30.', r'är alltså \(g(x)=1{,}5\cdot20=30\).'), ('</strong> 30.', r'</strong> \(g(x)=30\).')],
        '4.677': [(r'blir m(t) = \(60e^{-0{,}4t}\).', r'blir \(m(t)=60e^{-0{,}4t}\).'), (r'\(60e^{-0{,}4t}\) = 15 ger', r'\(60e^{-0{,}4t}=15\) ger'), ('</strong> 3,5 h.', '</strong> Det tar 3,5 timmar.')],
    },
}
FALT = {
    'mato1': {'3.651': {'svarEnhet': 'kr/tröja'}, '3.654': {'svarEnhet': 'kr/ljuslykta'}, '3.521': {'svarEnhet': 'kr/tält'}, '4.79': {'svarEnhet': ['kg', None]}},
    'ma1': {'2.405': {'svarEnhet': 'kr'}},
    'matf1': {'4.673': {'svarEnhet': 'cd'}},
}

for kurs, kort in BYT.items():
    k = Kortbyte(kurs)
    for uid, par in kort.items():
        q = k.kopia(uid)
        andrad = ersatt(q, par)
        for f, v in FALT.get(kurs, {}).get(uid, {}).items():
            if q.get(f) != v:
                q[f] = v
                andrad = True
        if andrad:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
