"""Variera frågan i Ma3c-drillserien ”Flöde i liter per minut, hur mycket passerar” (13 kort på nivå 1–2,
lärarbeslut 2026-12-17, ”kör dina förslag” i granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 2).

Fem kort står kvar som mängdträning (3.902, 3.1023, 3.904, 3.1024, 3.1037). De åtta övriga får andra sammanhang
(sträcka från fart, regn) eller andra frågor: baklänges, ett delintervall, det som är kvar och medelflödet. Svaren
kontrolleras med sympy.

Användning: python -X utf8 tools/sprak/omskr/mato1_drill_flode.py [--skriv]
"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dubbletthjalp import facit, andra, k

t = sp.symbols('t', positive=True)
I = lambda f, a, b: sp.integrate(f, (t, a, b))  # noqa: E731

# 3.903: konstant fart i stället för flöde (familjen är ”Sträcka och förflyttning från hastighet”)
andra('3.903', r'<p>Ett flöde är konstant 2 liter/minut under 3 minuter. Hur många liter har passerat totalt?</p>',
      t=r'<p>En cyklist håller den konstanta farten 5 m/s i 20 sekunder. Hur lång sträcka cyklar hon?</p>',
      s=facit([('Konstant fart: fart · tid', r'5\cdot20=100\ \text{m}')], '100 m'),
      ledtrad='<p>Vid konstant fart är arean under hastighetsgrafen en rektangel: fart gånger tid.</p>',
      rättSvar=100)

# 3.1047: samma integral som sträcka från hastighet
assert I(2 * t + 2, 0, 4) == 24
andra('3.1047', r'<p>Ett flöde beskrivs av \(q(t)=2t+2\) liter/minut för \(0\le t\le 4\). Hur många liter passerar under tiden?</p>',
      t=r'<p>En bil accelererar så att hastigheten är \(v(t)=2t+2\) m/s, där \(t\) är tiden i sekunder. Hur lång sträcka kör bilen under de fyra första sekunderna?</p>',
      s=facit([('Sträckan är integralen av hastigheten', r'\int_0^4(2t+2)\,dt'),
               ('Primitiv funktion och gränserna', r'\left[t^2+2t\right]_0^4=16+8=24\ \text{m}')], '24 m'),
      ledtrad='<p>Sträckan är arean under hastighetsgrafen, alltså integralen av hastigheten över tiden.</p>',
      rättSvar=24)

# 3.1036: baklänges – när har 20 liter passerat?
assert sp.solve(sp.Eq(I(2 * t + 1, 0, sp.Symbol('T', positive=True)), 20)) == [4]
andra('3.1036', r'<p>Ett flöde ökar med tiden och är \(q(t)=2t+1\) liter/minut. Hur många liter passerar under de första 4 minuterna?</p>',
      t=r'<p>Ett flöde ökar med tiden och är \(q(t)=2t+1\) liter/minut. Efter hur många minuter har totalt 20 liter passerat?</p>',
      s=facit([(r'Volymen efter \(T\) minuter', r'\int_0^T(2t+1)\,dt=\left[t^2+t\right]_0^T=T^2+T'),
               ('Sätt volymen lika med 20', r'T^2+T-20=0\quad\Rightarrow\quad T=-\frac12\pm\sqrt{\frac14+20}=-\frac12\pm\frac92'),
               ('Bara den positiva lösningen gäller', r'T=4')], '4 minuter'),
      ledtrad=r'<p>Skriv volymen efter \(T\) minuter som en integral med övre gränsen \(T\). Sätt den lika med 20 och lös ekvationen.</p>',
      rättSvar=4)

# 3.1041: regn i stället för flöde
assert I(t + 2, 0, 4) == 16
andra('3.1041', r'<p>Ett flöde beskrivs av \(q(t)=t+2\) liter/minut för \(0\le t\le 4\). Hur många liter passerar under tiden?</p>',
      t=r'<p>Under ett regnoväder ökar regnmängden per timme. Den beskrivs av \(r(t)=t+2\) mm/h, där \(t\) är tiden i timmar och \(0\le t\le 4\). Hur många millimeter regn faller under de fyra timmarna?</p>',
      s=facit([('Regnmängden är integralen av regnintensiteten', r'\int_0^4(t+2)\,dt'),
               ('Primitiv funktion och gränserna', r'\left[\frac{t^2}{2}+2t\right]_0^4=8+8=16\ \text{mm}')], '16 mm'),
      ledtrad='<p>Den totala regnmängden är arean under grafen till \\(r(t)\\), alltså integralen över tiden.</p>',
      rättSvar=16)

# 3.1051: ett delintervall
assert I(t + 2, 2, 4) == 10
andra('3.1051', r'<p>Ett flöde beskrivs av \(q(t)=t+2\) liter/minut för \(0\le t\le 2\). Hur många liter passerar under tiden?</p>',
      t=r'<p>Ett flöde beskrivs av \(q(t)=t+2\) liter/minut. Hur många liter passerar mellan \(t=2\) och \(t=4\)?</p>',
      s=facit([('Volym = integralen av flödet över intervallet', r'\int_2^4(t+2)\,dt'),
               ('Primitiv funktion och gränserna', r'\left[\frac{t^2}{2}+2t\right]_2^4=(8+8)-(2+4)=10\ \text{liter}')],
              '10 liter'),
      ledtrad='<p>Integrera flödet från 2 till 4. Glöm inte att dra bort värdet vid den undre gränsen.</p>',
      rättSvar=10)

# 3.1061: hur mycket är kvar?
assert 50 - I(12 - 2 * t, 0, 6) == 14
andra('3.1061', r'<p>Flödet ut ur ett kärl avtar och är \(q(t)=12-2t\) liter/minut för \(0\le t\le6\). Hur många liter rinner ut under den tiden?</p>',
      t=r'<p>Ett kärl innehåller 50 liter vatten. Flödet ut ur kärlet avtar och är \(q(t)=12-2t\) liter/minut för \(0\le t\le6\). Hur många liter finns kvar i kärlet efter 6 minuter?</p>',
      s=facit([('Det som rinner ut är integralen av flödet', r'\int_0^6(12-2t)\,dt=\left[12t-t^2\right]_0^6=72-36=36\ \text{liter}'),
               ('Dra bort från det som fanns från början', r'50-36=14\ \text{liter}')], '14 liter'),
      ledtrad='<p>Beräkna först hur mycket som rinner ut med en integral. Dra sedan bort det från 50 liter.</p>',
      rättSvar=14)

# 3.1095: den sjätte minuten
assert I(2 * t + 1, 5, 6) == 12
andra('3.1095', r'<p>Ett flöde ökar med tiden och är \(q(t)=2t+1\) liter/minut. Hur många liter passerar under de första 6 minuterna?</p>',
      t=r'<p>Ett flöde ökar med tiden och är \(q(t)=2t+1\) liter/minut. Hur många liter passerar under den sjätte minuten, alltså mellan \(t=5\) och \(t=6\)?</p>',
      s=facit([('Volym = integralen av flödet över den sjätte minuten', r'\int_5^6(2t+1)\,dt'),
               ('Primitiv funktion och gränserna', r'\left[t^2+t\right]_5^6=(36+6)-(25+5)=12\ \text{liter}')],
              '12 liter'),
      ledtrad='<p>Den sjätte minuten börjar vid \\(t=5\\) och slutar vid \\(t=6\\). Integrera flödet mellan de gränserna.</p>',
      rättSvar=12)

# 3.1118: medelflödet
assert I(3 * t + 1, 0, 4) / 4 == 7
andra('3.1118', r'<p>Ett flöde ökar med tiden och är \(q(t)=3t+1\) liter/minut. Hur många liter passerar under de första 4 minuterna?</p>',
      t=r'<p>Ett flöde ökar med tiden och är \(q(t)=3t+1\) liter/minut. Vilket är medelflödet under de första 4 minuterna?</p>',
      s=facit([('Volymen under de fyra minuterna', r'\int_0^4(3t+1)\,dt=\left[1{,}5t^2+t\right]_0^4=24+4=28\ \text{liter}'),
               ('Medelflöde = total volym / tid', r'\frac{28}{4}=7\ \text{liter/minut}')], '7 liter/minut'),
      ledtrad='<p>Beräkna först hur många liter som passerar. Dela sedan med tiden.</p>',
      rättSvar=7)
k.spara('--skriv' in sys.argv)
