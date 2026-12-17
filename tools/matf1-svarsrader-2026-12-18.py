r"""Matf1: svarsrad i facit som saknar den (2026-12-18).

FACITMALL kräver en svarsrad (<p class="facit-svar"><strong>Svar:</strong> …</p>) sist i varje facit. 390 facit i
Matf1 saknade den. Svarsraderna skrivs för hand, område för område, och svarar på hela frågan. Facit där ”Svar:” stod
i ett vanligt stycke får klassen facit-svar.

  python -X utf8 tools/matf1-svarsrader-2026-12-18.py [--skriv]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SVAR = {
    # mängdlära, mängdoperatorer, venndiagram, multiplikations- och additionsprincipen
    '1.01': r'\(A=\{x\in\mathbb R\mid x\lt100\}\).',
    '1.03': r'\(\{\text{måndag, tisdag, onsdag, torsdag, fredag, lördag, söndag}\}\), \(\varnothing\) och \(\{1,2,3\}\).',
    '1.04': r'\(A\cap B=\{3,4,5,6,8\}\) och \(A\cup B=\{1,3,4,5,6,7,8,9\}\).',
    '1.05': [r'\(|A\cap B|=12\).', r'\(|A\cup C|=39\).', r'De elever som tillhör \(A\) men inte \(B\).'],
    '1.06': r'\(A\cup B=\{1,2,3,4,5,6,7\}\), \(B\cap C=\varnothing\), \(C\cup A=\{1,2,3,4,5,6,7\}\) och \(B\cap(A\cup C)=\{1,3,5,7\}\).',
    '1.07': [r'Hela \(A\) och hela \(B\).', r'De delar av \(A\) som ligger i \(B\) eller \(C\).', r'Allt utanför \(A\) och hela \(B\).', r'De delar av \(B\) och \(C\) som ligger utanför \(A\).'],
    '1.08': r'\(A\cap M=\{0\}\), \(M^c=\{1,2,4,5,6,8,9,10,12,13,15,\ldots,20\}\), \(M\cup A^c=\{0,2,3,4,6,7,9,10,11,12,14,\ldots,19\}\) och \(M\setminus A=\{3,7,11,14\}\).',
    '1.10': r'\(C=\{3,5,7,8,10\}\).',
    '1.11': r'Med ord: de positiva jämna heltalen mindre än 12. Listform: \(\{2,4,6,8,10\}\). Mängdbyggare: \(\{2n\mid n\in\mathbb Z,\ 1\le n\le5\}\).',
    '1.111': r'\(A=\{2n\mid n\in\mathbb Z,\ 1\le n\le10\}\).',
    '1.112': r'\(B=\{-3,-2,-1,0,1,2,3\}\).',
    '1.13': r'\((B\cap C)\setminus A\).',
    '1.14': [r'\(A\setminus B\).', r'\((A\cup B)^c\).'],
    '1.46': r'\((B\cap C)\setminus A\), eller \(B\cap C\cap A^c\).',
    '1.115': [r'9 elever.', r'34 elever.', r'6 elever.'],
    '1.161': [r'\(A\cap B=\{5,7\}\).', r'\(A\setminus B=\{1,3\}\).', r'\((A\cup B)^c=\{11\}\).'],
    '1.162': r'\(B\setminus A\).',
    '1.163': r'\((A\cap C)\setminus B\) eller \(A\cap C\cap B^c\).',
    '1.165': r'\(C\setminus(A\cup B)\) eller \(C\cap A^c\cap B^c\).',
    '1.15': r'a) Falskt. b) Sant.',
    '1.113': [r'\(A\cup B=\{1,3,4,5,6,7,9\}\).', r'\(A\cap B=\{3,5\}\).'],
    '1.114': r'\(U\setminus A=A^c=\{1,3,5,7\}\).',
    '1.146': r'\(\{1,2,5,6\}\).',
    '1.331': r'Båda leden består av de element som ligger i exakt en av mängderna \(A\) och \(B\). Mängderna är alltså lika.',
    '1.167': [r'\(x=6\).', r'44.', r'32.'],
    '1.169': [r'Varje element kan tas med eller inte, vilket ger \(2^n\) val.', r'\(2^8=256\) delmängder.', r'\(\binom83=56\).', r'Båda leden räknar alla delmängder, så \(\sum_{k=0}^{n}\binom nk=2^n\).'],
    '1.170': [r'\(A\,\triangle\,B=\{1,2,3,7,8\}\).', r'Områdena som ligger i exakt en av cirklarna.', r'Att ligga i exakt en av mängderna är att ligga i \(A\cup B\) men inte i \(A\cap B\).'],
    '1.340': r'Med regionerna \(x\), \(y\) och \(z\) blir båda leden \(x+2y+z\).',
    '1.47': r'128 elever.',
    '1.56': r'64 elever.',
    '1.57': r'36 personer.',
    '1.346': r'\(A\) delas i de disjunkta delarna \(A\setminus B\) och \(A\cap B\), så \(|A|=|A\setminus B|+|A\cap B|\).',
    '1.116': r'26 elever.',
    '1.166': [r'15 personer.', r'12 personer.'],
    '1.171': r'140 tal.',
    '1.23': r'169 sätt.',
    '1.24': r'10 000 pinkoder.',
    '1.25': r'2100 outfits.',
    '1.67': r'Det finns bara \(n\) möjliga rester vid division med \(n\). Bland \(n+1\) tal har två samma rest, och deras differens är delbar med \(n\).',
    '1.52': r'55 200 koder.',
    '1.53': r'360 avatarer.',
    '1.54': r'66 desserter.',
    '1.55': r'320 flaggor.',
    '1.130': r'12 luncher.',
    '1.132': r'48 paket.',
    '1.149': r'30 240 koder.',
    '1.565': r'8 delmängder.',
    '1.566': r'16 delmängder.',
    '1.567': r'32 delmängder.',
    # lådprincipen, permutationer, kombinationer, binomialsatsen
    '1.19': r'Med högst 6 elever per land ryms bara \(5\cdot6=30\) elever. Med 31 elever har minst ett land minst 7.',
    '1.38': r'25 personer.',
    '1.51': r'73 tal fördelas på de 72 paren \((1,2),\ldots,(143,144)\), så något par innehåller två valda tal. De är på varandra följande.',
    '1.58': r'30 ord fördelas på alfabetets 29 bokstäver, så minst två ord börjar på samma bokstav.',
    '1.59': r'17 strumpor.',
    '1.61': r'Det finns bara 9 möjliga rester. Bland 10 tal har därför två samma rest.',
    '1.63': r'7 tal fördelas på de 6 paren med summan 13, så två valda tal hör till samma par.',
    '1.64': r'6 tal fördelas på de 5 paren \((1,2),\ldots,(9,10)\), så två valda tal är på varandra följande.',
    '1.66': r'Två av punkterna hamnar i samma kvadrat med sidan \(\tfrac12\), och avståndet mellan dem är högst diagonalen \(\tfrac{\sqrt2}{2}\).',
    '1.119': r'13 personer fördelas på 12 månader, så minst två är födda samma månad.',
    '1.133': r'8 personer.',
    '1.134': r'Sex tal fördelas på fem möjliga rester, så minst två har samma rest.',
    '1.135': r'301 elever.',
    '1.150': r'9 pennor.',
    '1.151': r'11 tal fördelas på de 10 paren \((1,2),\ldots,(19,20)\), så två valda tal är på varandra följande.',
    '1.20': r'\(P(16,5)=16\cdot15\cdot14\cdot13\cdot12\).',
    '1.21': r'33 649 grupper.',
    '1.26': r'622 080 ordningar.',
    '1.27': r'2 598 960 händer.',
    '1.28': r'\(\binom nk\) är antalet sätt att välja \(k\) av \(n\) objekt när ordningen inte spelar roll: \(\binom nk=\dfrac{n!}{k!(n-k)!}\).',
    '1.40': r'45 360 ordningar.',
    '1.69': r'336 sätt.',
    '1.70': r'5040 sätt.',
    '1.71': r'20 160 ordningar.',
    '1.72': r'80 640 sätt.',
    '1.73': r'15 120 ordningar.',
    '1.74': r'2 903 040 ordningar.',
    '1.75': r'240 sätt.',
    '1.76': r'14 400 sätt.',
    '1.78': r'27 216 koder.',
    '1.137': r'60 ordningar.',
    '1.138': r'10 080 sätt.',
    '1.153': r'8640 sätt.',
    '1.41': r'371 grupper.',
    '1.42': r'27 720 sätt.',
    '1.43': r'Båda leden räknar paren bland \(n+1\) personer: par utan P och par med P.',
    '1.48': r'945 grupper.',
    '1.79': r'495 urval.',
    '1.80': r'84 pizzor.',
    '1.81': r'4410 kommittéer.',
    '1.82': r'1485 lag.',
    '1.83': r'1940 prov.',
    '1.84': r'540 team.',
    '1.85': r'182 urval.',
    '1.86': r'805 prov.',
    '1.87': r'36 par.',
    '1.88': r'336 grupper.',
    '1.89': r'196 urval.',
    '1.90': r'6720 urval.',
    '1.91': r'2000 lag.',
    '1.92': r'420 kommittéer.',
    '1.93': r'56 vägar.',
    '1.94': r'20 prov.',
    '1.142': r'381 kommittéer.',
    '1.154': r'2 598 960 händer.',
    '1.156': r'672 grupper.',
    '1.22': r'5.',
    '1.400': r'\(a=2\).',
    '1.30': r'\(16x^4+16x^3y+6x^2y^2+xy^3+\tfrac{1}{16}y^4\).',
    '1.31': r'\(81x^4+216x^3+216x^2+96x+16\).',
    '1.44': r'\(a=2\).',
    '1.49': r'\(-48\,384\).',
    '1.95': r'80.',
    '1.97': r'280.',
    '1.98': r'\(a=-2\) eller \(a=2\).',
    '1.100': r'Sätt \(a=b=1\) i \((a+b)^n=\sum_{k=0}^n\binom nk a^{n-k}b^k\). Då blir vänsterledet \(2^n\) och högerledet \(\sum_{k=0}^n\binom nk\).',
    '1.101': r'\(n=10\).',
    '1.143': r'\(x^4+12x^3+54x^2+108x+81\).',
    '1.144': r'\(-560x^4\).',
    '1.157': r'60.',
    '1.158': r'\(a=3\).',
    '1.179': r'\(16x^4+96x^3+216x^2+216x+81\).',
    '1.182': r'\(1+8x+28x^2+56x^3\).',
    # delbarhet, gemensamma faktorer, talbaser, kongruens
    '2.35': r'7 kassor.',
    '2.325': r'\(k=3\).',
    '2.61': r'\(\mathrm{sgd}(84,126)=42\).',
    '2.326': r'\(n^2+3n=3(3k^2+3k)\), som är delbart med 3.',
    '2.80': r'\(\mathrm{sgd}(168,252)=84\).',
    '2.81': r'72.',
    '2.114': r'\(\mathrm{sgd}(391,299)=23\).',
    '2.136': r'Produkten innehåller alltid en faktor 2 och en faktor 3, och är därför delbar med 6.',
    '2.155': r'\(n^5-n\) är delbart med 2, 3 och 5, och därmed med \(2\cdot3\cdot5=30\).',
    '2.158': r'\(\mathrm{sgd}(420,588)=84\).',
    '2.335': r'\(k=5\).',
    '2.336': r'\(n^2+7n=7(7k^2+7k)\), som är delbart med 7.',
    '2.160': [r'Ja.', r'Ja.', r'Ja.'],
    '2.207': r'\(\mathrm{sgd}(945,630)=315\).',
    '2.208': r'Klockan 12.00.',
    '2.345': r'\(x=3\).',
    '2.34': r'\(1123_4\).',
    '2.53': r'446.',
    '2.353': r'\(x=6\).',
    '2.54': r'\(22222_3\).',
    '2.354': r'\(4444_5=4(5^3+5^2+5+1)=5^4-1\).',
    '2.83': r'182.',
    '2.84': r'\(110101_2\).',
    '2.85': r'485.',
    '2.86': r'\(430_5\).',
    '2.117': r'\(a=3\).',
    '2.365': r'\(175_8\).',
    '2.138': r'\(334_5\).',
    '2.152': r'\(b=9\).',
    '2.165': r'\(1433_5\).',
    '2.168': r'\(1111111_2\).',
    '2.172': r'\(b=6\).',
    '2.19': r'\(n=4\).',
    '2.20': r'2.',
    '2.21': r'Till exempel 16 och 25, eftersom \(16-7=9\) och \(25-7=18\) är delbara med 9.',
    '2.22': r'2.',
    '2.23': r'1.',
    '2.389': r'Klockan visar 12.00.',
    '2.24': r'Måndag.',
    '2.25': [r'38 och 3 ger samma rest vid division med 5.', r'17 och 23 ger samma rest vid division med 3.'],
    '2.390': r'Produkten av tre på varandra följande heltal innehåller faktorerna 2 och 3, så \(n(n-1)(n+1)\equiv0\pmod6\).',
    '2.64': r'Resten är 2, och \(58\equiv2\pmod7\).',
    '2.87': r'\(n=5\).',
    '2.88': r'Ja, eftersom \(41-17=24\) är delbart med 8.',
    '2.89': r'Till exempel \(-3\).',
    '2.118': r'Till exempel \(-4\), 2 och 8.',
    '2.26': r'Timvisaren pekar på 11.',
    '2.27': r'1.',
    '2.30': r'9.',
    '2.31': r'Lördag.',
    '2.58': r'Fredag.',
    '2.95': r'Fredag.',
    '2.121': r'6.',
    '2.122': r'\(n=7\).',
    '2.32': r'\(x=32\).',
    '2.57': r'6.',
    '2.65': r'1.',
    '2.92': r'4.',
    '2.93': r'3.',
    '2.200': r'01.',
    '2.535': r'Måndag.',
    '2.536': r'Onsdag.',
    '2.538': r'Torsdag.',
    # talföljder, summor, rekursion, induktion
    '2.09': r'A är aritmetisk. C och D är geometriska.',
    '2.55': r'a) \(a_n=n^2+1\). b) \(a_{20}=401\).',
    '2.67': [r'23, 27 och 31.', r'En aritmetisk talföljd.'],
    '2.96': r'Geometrisk, med kvoten 3.',
    '2.97': r'36, 49 och 64. Termerna är kvadraterna \(n^2\).',
    '2.415': r'162.',
    '2.98': r'\(a_n=n^2+2n\).',
    '2.123': r'\(a_n=3n+1\).',
    '2.73': r'\(\displaystyle\sum_{k=1}^{5}4k\).',
    '2.106': r'\(\displaystyle\sum_{k=1}^{5}(3k-1)\).',
    '2.107': r'780.',
    '2.153': r'a) \(S_n=1-\dfrac{1}{n+1}=\dfrac{n}{n+1}\). b) \(S_{99}=\dfrac{99}{100}\).',
    '2.154': r'140.',
    '2.07': r'a) 60 och 67. b) 355.',
    '2.10': r'\(a_1=11,\ a_{n+1}=a_n+7\); \(a_n=7n+4\); summan är 35 750.',
    '2.13': r'2620 platser.',
    '2.99': r'\(a_{30}=157\).',
    '2.100': r'348 platser.',
    '2.101': r'\(n=14\).',
    '2.125': r'\(a_1=2\) och \(d=4\).',
    '2.140': r'\(a_{15}=59\).',
    '2.18': r'Varje dos ska vara ungefär 208,6 mg.',
    '2.102': r'\(a_8=1{,}25\).',
    '2.104': r'Efter 5 år.',
    '2.127': r'16.',
    '2.139': r'\(a_1=2\).',
    '2.185': r'a) Geometrisk. b) Kvoten är \(q=\tfrac12\).',
    '2.188': r'\(n=9\).',
    '2.509': r'23, 27 och 31.',
    '2.08': r'\(a_1=2,\ a_{n+1}=2a_n\).',
    '2.14': r'\(a_1=0,\ a_{n+1}=a_n+n+1\).',
    '2.470': [r'100.', r'\(P_n-100=-80\cdot0{,}75^n\to0\), så \(P_n\to100\) oavsett startvärde.'],
    '2.109': r'\(a_1=11,\ a_{n+1}=a_n+4\).',
    '2.130': r'\(a_3=5\), \(a_4=8\) och \(a_5=13\).',
    '2.131': r'a) \(a_n=4\cdot3^{n-1}\). b) \(a_7=2916\).',
    '2.156': [r'\(a_2=10\), \(a_3=34\) och \(a_4=106\).', r'Basfallet och induktionssteget gäller, så \(a_n=4\cdot3^{n-1}-2\) för alla \(n\ge1\).'],
    '2.12': r'Basfall, induktionsantagande och induktionssteg. Basfallet startar kedjan och steget för den vidare till alla \(n\ge n_0\).',
    '2.37': r'\((k+1)^3+2(k+1)=(k^3+2k)+3(k^2+k+1)\), så \(3\mid(n^3+2n)\) för alla positiva heltal \(n\).',
    '2.40': r'Basfallet och induktionssteget gäller, så \(1+2+\cdots+n=\dfrac{n(n+1)}{2}\) för alla positiva heltal \(n\).',
    '2.42': r'Några exempel visar inget för alla \(n\). Man måste visa att påståendet för \(n=k\) medför påståendet för \(n=k+1\).',
    '2.43': r'Två basfall och induktionssteget ger \(a_n=3^n-2^n\) för alla \(n\ge0\).',
    '2.45': r'Basfallet och induktionssteget gäller, så \(\sum_{k=1}^{n}k^3=\dfrac{n^2(n+1)^2}{4}\) för alla positiva heltal \(n\).',
    '2.46': r'Basfallet och induktionssteget gäller, så \(\sum_{n=1}^{k}F_n=F_{k+2}-1\) för alla \(k\ge1\).',
    '2.47': r'Basfallet och induktionssteget gäller, så \(2+5+\cdots+(3n-1)=\dfrac{n(3n+1)}{2}\) för alla positiva heltal \(n\).',
    '2.75': r'Basfallet och induktionssteget gäller, så \(1+3+\cdots+(2n-1)=n^2\) för alla \(n\ge1\).',
    '2.702': r'Basfallet.',
    '2.703': r'\(n_0=5\).',
    '2.704': r'\(\dfrac{(k+1)(k+2)}{2}\).',
    '2.705': r'\(7^{k+1}-1=7(7^k-1)+6\).',
    '2.706': r'Steget från \(k=1\) till \(k+1=2\): de två grupperna med en häst har ingen gemensam häst.',
    # bevis, generaliserade integraler, förändringshastigheter
    '2.51': r'Antagandet \(\sqrt2=p/q\) i förkortad form ger att både \(p\) och \(q\) är jämna, en motsägelse. Alltså är \(\sqrt2\) irrationellt.',
    '2.52': r'Talet \(N=p_1p_2\cdots p_n+1\) har en primtalsdelare som inte finns i listan, en motsägelse. Alltså finns oändligt många primtal.',
    '2.59': r'Om \(\sqrt2+\sqrt3\) vore rationellt skulle \(\sqrt6\) vara rationellt, en motsägelse. Alltså är \(\sqrt2+\sqrt3\) irrationellt.',
    '2.77': r'Antagandet \(\sqrt{12}=a/b\) i förkortad form ger att både \(a\) och \(b\) är delbara med 3, en motsägelse. Alltså är \(\sqrt{12}\) irrationellt.',
    '2.113': r'Om \(n\) vore jämnt skulle \(n^2=2(2k^2)\) vara jämnt, en motsägelse. Alltså är \(n\) udda.',
    '2.134': r'Om \(r\) vore minst skulle \(r/2\) vara ett mindre positivt rationellt tal, en motsägelse. Det finns alltså inget minsta.',
    '2.141': r'\(a+b=2m+2n=2(m+n)\), som är jämnt.',
    '2.142': r'\(a+b=2(m+n+1)\), som är jämnt.',
    '2.143': r'\(x+y=\dfrac{ad+bc}{bd}\), en kvot av två heltal, så summan är rationell.',
    '2.144': r'Om \(n\) är udda är \(n^2=2(2k^2+2k)+1\) udda. Kontrapositionen gäller, så om \(n^2\) är jämnt är \(n\) jämnt.',
    '2.145': r'Ett direkt bevis går från antagandet till slutsatsen. Ett indirekt bevis görs till exempel med kontraposition eller med motsägelsebevis.',
    '2.146': r'\(c=bn=(am)n=a(mn)\), så \(a\mid c\).',
    '2.147': r'\(n^2=4k(k+1)+1=8m+1\), så resten är 1.',
    '2.150': r'Produkten innehåller alltid en faktor 2 och en faktor 3, och är därför delbar med 6.',
    '2.312': r'\(N+2\) är ett större jämnt tal än \(N\), en motsägelse. Det finns alltså inget största jämnt heltal.',
    '2.314': r'Summan \(2(m+n+1)\) är jämn, en motsägelse. Två udda tal kan alltså inte ha en udda summa.',
    '2.315': r'\(5m+5n=5(m+n)\), som är delbart med 5.',
    '2.316': r'Om \(n\) är jämnt är \(n^2=2(2k^2)\) jämnt. Kontrapositionen gäller, så om \(n^2\) är udda är \(n\) udda.',
    '2.317': r'Direkt bevis: \(n=6k=3(2k)\), alltså är \(n\) delbart med 3.',
    '2.508': r'Direkt bevis: \(3b-2c=a(3m-2n)\), så \(a\mid(3b-2c)\).',
    '3.04': r'Integralen konvergerar för \(p\gt1\).',
    '3.05': r'\(\dfrac13\).',
    '3.06': r'Integralen konvergerar för \(a\gt-1\).',
    '3.16': r'Arean är 1 areaenhet.',
    '3.17': r'Integralen konvergerar för \(0\lt p\lt1\).',
    '3.25': r'Integralen konvergerar och värdet är \(\dfrac12\).',
    '3.35': r'\(\dfrac12\).',
    '3.36': r'\(\dfrac12\).',
    '3.38': r'Integralen konvergerar och värdet är 2.',
    '3.39': r'Bara för \(p=1{,}4\).',
    '3.60': r'Integralen divergerar.',
    '3.87': r'Integralen divergerar.',
    '3.190': r'Tangentens lutning är \(-0{,}75\).',
    '3.191': r'Arean ökar med \(4\pi\approx12{,}6\) cm²/s.',
    '3.193': r'Volymen ökar med ungefär 11,8 cm³/s.',
    '3.66': r'Arean ökar med 18 cm²/s.',
    '3.67': r'Volymen ökar med \(3{,}6\pi\approx11{,}3\) dm³/min.',
    '3.13': r'Integralen divergerar, eftersom \(2\sqrt R-2\to\infty\). CAS-värdet är inte integralens värde.',
    '3.23': r'Integranden är obegränsad vid \(x=1\) och integralen divergerar. Värdet \(-2\) är därför fel.',
    '3.263': r'Volymen ökar med 108 cm³/s.',
    '3.303': r'\(\dfrac{dh}{dt}\approx-0{,}67\) m/min. Vattennivån sjunker med ungefär 0,67 m/min.',
    '3.308': r'Arean minskar med ungefär 27 cm²/min.',
    '3.309': r'\(\dfrac{dy}{dt}=-7{,}5\) m/s. Stegens övre ände rör sig nedåt med 7,5 m/s.',
    '2.708': r'\(n=40\).',
    '2.709': r'Omvändningen är falsk. Till exempel är 4 jämnt men inte delbart med 6.',
    '2.710': r'Diagonalen delar fyrhörningen i två trianglar, så vinkelsumman är \(2\cdot180^\circ=360^\circ\).',
    '2.711': r'Till exempel \(a=-3\) och \(b=2\).',
    '2.712': r'Divisionen med \(a-b\), eftersom \(a-b=0\).',
    '2.713': r'5.',
    '2.714': r'Det finns ett primtal som är jämnt.',
    '2.715': r'3 strumpor.',
    '2.716': r'13 personer.',
    '2.717': r'Om \(x=2\), så är \(x^2=4\).',
    '2.718': r'59.',
    '2.719': r'\(q^2=2k^2\).',
    # förändringsmodeller och differentialekvationer av andra ordningen, riktningsfält och Euler
    '4.93': r'Halveringstiden är \(\dfrac{\ln2}{0{,}035}\approx19{,}8\) tidsenheter.',
    '4.487': [r'\(M(t)=175e^{0{,}03t}\).', r'Ungefär 203 sniglar.', r'Ungefär 74 sniglar.'],
    '4.488': [r'Ungefär 10 600 år.', r'Ungefär 9 800–11 400 år. Sambandet är exponentiellt, så ±10 % i antalet ger inte ±10 % i åldern.'],
    '4.04': r'\(y=Ce^{4x}+De^{8x}\).',
    '4.05': r'Till exempel \(y=e^x\).',
    '4.53': r'\(y=Ce^{2x}+De^{3x}\).',
    '4.73': r'\(y=C_1e^{2x}+C_2e^{-3x}\).',
    '4.74': r'\(y=C_1e^{-2x}+C_2e^{-3x}\).',
    '4.97': r'\(y=C_1e^x+C_2e^{-4x}\).',
    '4.98': r'\(y=3e^x+e^{2x}\).',
    '4.12': r'a) \(y=10e^{8x}\). b) \(y=e^{-2x}(C_1\cos3x+C_2\sin3x)\).',
    '4.22': r'\(y=(2-5x)e^{3x}\).',
    '4.54': r'\(y=(C_1+C_2x)e^{2x}\).',
    '4.75': r'\(y=(C_1+C_2x)e^{-3x}\).',
    '4.99': r'\(y=(C_1+C_2x)e^{-4x}\).',
    '4.100': r'\(y=(1-x)e^x\).',
    '4.23': r'\(y=e^{-x}(3\cos3x+\sin3x)\).',
    '4.55': r'\(y=C_1\cos3x+C_2\sin3x\).',
    '4.77': r'\(y=e^{-x}(C_1\cos2x+C_2\sin2x)\).',
    '4.101': r'\(y=C_1\cos4x+C_2\sin4x\).',
    '4.27': r'\(y=Ce^x+De^{2x}+3\).',
    '4.28': r'\(y=C_1e^x+C_2e^{-2x}-2x-1\).',
    '4.29': r'\(y=C_1e^{2x}+C_2e^{3x}+\tfrac32e^x\).',
    '4.30': r'\(y=C_1e^x+C_2e^{2x}-xe^x\).',
    '4.31': r'\(y=C_1\cos2x+C_2\sin2x+\tfrac83\cos x\).',
    '4.32': r'\(e^{2x}\) och \(xe^{2x}\) löser redan den homogena ekvationen. En lämplig ansats är \(y_p=Ax^2e^{2x}\).',
    '4.33': r'\(y=-\tfrac12e^{-x}+\tfrac32e^x-2x-1\).',
    '4.34': r'\(y=\tfrac32x\sin2x\). Amplituden \(\tfrac32x\) växer obegränsat.',
    '4.35': r'\(g(x)=x^2-4x+2\).',
    '4.79': r'\(y=C_1e^x+C_2e^{-2x}-4\).',
    '4.80': r'\(y_p=-6x\).',
    '4.103': r'\(y=C_1e^x+C_2e^{-x}+\tfrac43e^{2x}\).',
    '4.104': r'\(y_p=\tfrac85\cos2x\).',
    '4.105': r'\(y=C_1\cos x+C_2\sin x+3x-2\).',
    '4.106': r'\(y_p=\tfrac12x^2e^{2x}\).',
    '4.119': r'\(y=(C_1+C_2x)e^x+5\).',
    '4.153': r'\(y=C_1e^{2x}+C_2e^{3x}-xe^{2x}\).',
    '4.06': r'\(y=2e^{-2x}-e^{-4x}\).',
    '4.07': r'\(y=\tfrac32e^{2x}-\tfrac12e^{6x}\).',
    '4.400': r'\(y(3)=20\). Villkoret \(y\prime(0)=3\) bestämmer \(C_1\) och \(y(0)=2\) bestämmer \(C_2\).',
    '4.82': r'\(y=1{,}5e^{2x}+1{,}5e^{-2x}\).',
    '4.83': r'\(y=2\cos2x-2\sin2x\).',
    '4.108': r'\(y=-2\cos x+\sin x+2\).',
    '4.121': [r'\(y=3\cos3x-4\sin3x\).', r'\(y\approx5\cos(3x+0{,}927)\). Amplituden är 5.'],
    '4.19': r'\(y(1)\approx2{,}5\).',
    '4.39': r'\(y(0{,}50)\approx0{,}625\).',
    '4.85': r'\(y(1)\approx1{,}75\).',
    '4.111': r'\(y(0{,}6)\approx1{,}728\).',
    '4.112': r'Mindre steglängd ger en bättre approximation, men kräver fler steg.',
    '4.20': r'Lutningarna är 0, 1 och \(-2\). Riktningsstrecken är horisontella längs linjen \(y=x\).',
    '4.37': r'\(y\prime=x-y\).',
    '4.38': r'\(y=x-1+2e^{-x}\).',
    '4.84': r'Lösningar med \(y(0)\gt2\) minskar och lösningar med \(y(0)\lt2\) ökar. Alla närmar sig den stabila jämvikten \(y=2\).',
    '4.110': r'Lösningen sjunker till att börja med. Nära linjen \(y=x\) blir lutningen 0 och kurvan böjer av.',
    '4.122': [r'Eulers metod ger approximationen av \(y(1)\).', r'Det absoluta felet är skillnaden mellan exakt värde och approximation.', r'Lösningskurvan är konvex, och tangenterna ligger under den. Varje Eulersteg hamnar därför för lågt.'],
    '4.134': [r'\(-1\).', r'2.', r'1.'],
    '4.136': [r'\(y(1)\approx0{,}25\).', r'\(y(1)\approx0{,}3164\).', r'\(h=0{,}25\) ger den bästa approximationen.'],
    '4.137': [r'Där är \(x-2y=0\), så lutningen är 0.', r'Lutningen är \(-2\), så lösningen sjunker.'],
    '4.172': [r'2.', r'0.', r'\(-1\).'],
    '4.17': r'Ungefär 44,8 °C.',
    '4.18': r'a) \(y\prime=12-0{,}03y,\ y(0)=1000\). b) Ungefär 783 g.',
    '4.24': r'a) \(v(t)=24{,}55\left(1-e^{-0{,}40t}\right)\). b) Ungefär 15,3 m.',
    '4.40': r'a) \(S\prime=1{,}20-0{,}025S,\ S(0)=20\). b) Ungefär 34,8 g.',
    '4.41': r'a) \(y\prime\prime+9y=6\cos2t,\ y(0)=0,\ y\prime(0)=0\). b) \(y(t)=\tfrac65(\cos2t-\cos3t)\).',
    '4.42': r'\(y=2-e^{-t}(2\cos2t+\sin2t)\). När \(t\to\infty\) gäller \(y\to2\), som är jämviktsläget.',
    '4.86': r'\(T\prime=-k(T-20),\ T(0)=90\), där \(k\gt0\).',
    '4.113': r'\(P\prime=kP\), där \(k\gt0\).',
    '4.115': r'\(S\prime=0{,}32-0{,}04S,\ S(0)=5\).',
    '4.116': r'\(C=60\) och \(k=\dfrac{\ln2}{10}\approx0{,}0693\).',
    '4.25': r'Både differentialekvationen och villkoret \(y(0)=1\) stämmer, så GeoGebras lösning är korrekt.',
    '4.26': r'a) 2,25. b) Ungefär 2,4414. Mindre steglängd ger mindre fel.',
    '4.45': r'Lösningen är korrekt. \(e^x\) och \(e^{2x}\) löser den homogena ekvationen, så de ger 0 i vänsterledet.',
    '4.87': r'\(y\prime+2y=10\), så lösningen är korrekt.',
    '4.118': r'Det absoluta felet är ungefär 0,118. Steglängden är grov.',
    '4.308': r'\(k=\dfrac{\ln2}{6}\approx0{,}116\).',
    '4.310': r'\(k=\dfrac{\ln2}{10}\).',
    '4.598': r'Alla lösningar närmar sig 3.',
    '4.599': r'\(y_p=Ae^x\).',
    '4.601': r'\(A=2\).',
    '4.603': r'\(y(1)=4\).',
    '4.604': r'\(y_1+3y_2\).',
    '4.138': r'a) \(y=0\) och \(y=2\). b) Lösningen närmar sig 2 underifrån. c) Lösningen närmar sig 2 ovanifrån.',
    '4.174': r'a) \(y=-2\) och \(y=1\). b) \(y=1\) är stabil och \(y=-2\) är instabil.',
}

# Deluppgifter i spelläget (spelDelar), nyckel id#index.
SPEL = {
    '1.115#0': r'9 elever.', '1.115#1': r'34 elever.', '1.115#2': r'6 elever.',
    '1.15#0': r'Falskt.', '1.15#1': r'Sant.',
    '1.113#0': r'\(A\cup B=\{1,3,4,5,6,7,9\}\).', '1.113#1': r'\(A\cap B=\{3,5\}\).',
    '1.166#0': r'15 personer.', '1.166#1': r'12 personer.',
    '1.36#1': r'Koefficienten är 4032.',
    '2.67#0': r'23, 27 och 31.', '2.67#1': r'En aritmetisk talföljd.',
    '2.153#0': r'\(S_n=1-\dfrac{1}{n+1}=\dfrac{n}{n+1}\).', '2.153#1': r'\(S_{99}=\dfrac{99}{100}\).',
    '2.125#0': r'\(a_1=2\).', '2.125#1': r'\(d=4\).',
    '2.185#0': r'Geometrisk.', '2.185#1': r'\(q=\tfrac12\).',
    '2.470#0': r'100.', '2.470#1': r'\(P_n-100=(P_0-100)\cdot0{,}75^n\to0\), så \(P_n\to100\) oavsett startvärde.',
    '2.110#0': r'\(a_0=10000,\ a_{n+1}=1{,}03a_n+2000\).', '2.110#1': r'\(a_3=17\,109{,}07\) kr.',
    '2.131#0': r'\(a_n=4\cdot3^{n-1}\).', '2.131#1': r'\(a_7=2916\).',
    '2.156#0': r'\(a_2=10\), \(a_3=34\) och \(a_4=106\).', '2.156#1': r'Basfallet och induktionssteget gäller, så \(a_n=4\cdot3^{n-1}-2\) för alla \(n\ge1\).',
    '2.178#0': r'\(S_0=5000,\ S_{n+1}=1{,}04S_n+1200\).', '2.178#1': r'\(S_3=9370{,}24\) kr.',
    '4.485#0': r'\(k=\dfrac{\ln2{,}5}{8}\approx0{,}115\ \text{h}^{-1}\).',
    '4.487#2': r'Ungefär 74 sniglar.',
    '4.134#0': r'\(-1\).', '4.134#1': r'2.', '4.134#2': r'1.',
    '4.172#0': r'2.', '4.172#1': r'0.', '4.172#2': r'\(-1\).',
}

# Övriga rättelser i facit: (id, gammal text, ny text).
ERSATT = [
    ('2.102', r'<p>Första termen är 160 och kvoten</p><div class="facit-matte">\[k=0,5\].</div>', r'<p>Första termen är 160 och kvoten</p><div class="facit-matte">\[q=0{,}5.\]</div>'),
    ('2.127', r'<li><p>När flera geometriska termer ska summeras används \(S_n=a_1(1-q^n)/(1-q)\); ordna termerna så att första termen och antalet termer blir tydliga.</p></li>', r'<li><p>En oändlig geometrisk serie med \(|q|\lt1\) har summan \(S=\dfrac{a_1}{1-q}\).</p></li>'),
    ('2.127', r'Eftersom \(|k|\lt1\) konvergerar', r'Här är \(q=0{,}25\). Eftersom \(|q|\lt1\) konvergerar'),
    ('2.127', r'\frac{a_1}{1-k}', r'\frac{a_1}{1-q}'),
    ('2.509', r'\[30/25=36/30=1,2\].', r'\[30/25=36/30=1{,}2.\]'),
    ('3.39', r'Därför divergerar fallen \(p=0,8\) och \(p=1\), medan <strong>\(p=1,4\)</strong> ger', r'Därför divergerar fallen \(p=0{,}8\) och \(p=1\), medan <strong>\(p=1{,}4\)</strong> ger'),
    ('4.479', r'Med positiv riktning nedåt blir ekvationen', r'Räknas hastigheten positiv nedåt blir ekvationen'),
    ('4.400', r'y=\frac{2}2x^2+C_1x+C_2', r'y=x^2+C_1x+C_2'),
    ('4.39', r'(x_1,y_1)=(0,25,0,75)', r'(x_1;\ y_1)=(0{,}25;\ 0{,}75)'),
    ('1.36', r'=4032\)</strong>.</p></div></div></div></div></div>', r'=4032\)</strong>.</p></div><p class="facit-svar"><strong>Svar:</strong> Koefficienten är 4032.</p></div></div></div></div>'),
    ('1.715', r'<p class="facit-svar"><strong>Svar:</strong> \(\approx8{,}64\cdot10^{-4}\)</p></li></ol><p>Sannolikheten är under 0,1 %. Utfallet är alltså mycket osannolikt om medicinen inte har effekt, vilket talar för att den fungerar.</p></div>',
     r'<p>Sannolikheten är under 0,1 %. Utfallet är alltså mycket osannolikt om medicinen inte har effekt, vilket talar för att den fungerar.</p><p class="facit-svar"><strong>Svar:</strong> \(P(X\ge7)\approx8{,}64\cdot10^{-4}\). Det talar för att medicinen fungerar.</p></li></ol></div>'),
    # 2.156: a-delens beräkning låg utanför delen och b-delen saknade markering.
    ('2.156', r'<li><p>Rekursionen ger</p></li></ol></div></div><ol class="facit-steglista" role="list"><li><p>\[a_2=3\cdot2+4=10,\qquad a_3=3\cdot10+4=34,\qquad a_4=3\cdot34+4=106.\]</p></li><li><p><strong>b) Basfall.</strong>',
     r'<li><p>Rekursionen ger</p></li><li><p>\[a_2=3\cdot2+4=10,\qquad a_3=3\cdot10+4=34,\qquad a_4=3\cdot34+4=106.\]</p></li></ol></div></div><div class="facit-del"><span class="facit-mark">b)</span><div class="facit-arbete"><ol class="facit-steglista" role="list"><li><p><strong>Basfall.</strong>'),
    ('2.156', r'som i a).</p></li></ol></div>', r'som i a).</p></li></ol></div></div></div>'),
]

# Allmänna mallsteg som inte passar uppgiften byts mot ett konkret steg eller tas bort (None).
EUKLID = ('Euklides algoritm: dividera det större talet med det mindre och fortsätt med divisorn och resten. '
          'Den sista resten som inte är 0 är den största gemensamma delaren.')
STEG = {
    '2.325': [(r'<strong>Kontroll:</strong> Kontrollera genom att multiplicera tillbaka faktorerna eller verifiera att resten verkligen blir 0.', r'<strong>Kontroll:</strong> \(4+3=7\), som är delbart med 7.')],
    '2.335': [(r'<strong>Kontroll:</strong> Kontrollera genom att multiplicera tillbaka faktorerna eller verifiera att resten verkligen blir 0.', r'<strong>Kontroll:</strong> \(2+5=7\), som är delbart med 7.')],
    '2.345': [(r'<strong>Kontroll:</strong> Kontrollera genom att multiplicera tillbaka faktorerna eller verifiera att resten verkligen blir 0.', r'<strong>Kontroll:</strong> Siffersumman i 5823 är \(5+8+2+3=18\), som är delbar med 9.')],
    '2.326': [(r'<strong>Slutsats:</strong> Kongruensen eller faktoriseringen visar att resten är 0, vilket är precis det delbarhetspåstående som skulle visas.', None)],
    '2.336': [(r'<strong>Slutsats:</strong> Kongruensen eller faktoriseringen visar att resten är 0, vilket är precis det delbarhetspåstående som skulle visas.', None)],
    '1.340': [(r'<strong>Slutsats:</strong> De två sidorna beskriver samma element/regioner, och därför gäller identiteten.', None)],
    '1.346': [(r'<strong>Slutsats:</strong> De två sidorna beskriver samma element/regioner, och därför gäller identiteten.', None)],
    '3.190': [(r'<strong>Kontroll:</strong> Kontrollera enheterna efter deriveringen och att tecknet stämmer med om storheten ökar eller minskar.', r'<strong>Kontroll:</strong> Radien till \((3,4)\) har lutningen \(\tfrac43\), och tangenten är vinkelrät mot den: \(\tfrac43\cdot\left(-\tfrac34\right)=-1\).')],
    '3.193': [(r'<strong>Kontroll:</strong> Kontrollera enheterna efter deriveringen och att tecknet stämmer med om storheten ökar eller minskar.', r'<strong>Kontroll:</strong> Enheten blir cm² · cm/s = cm³/s, och derivatan är positiv eftersom volymen ökar.')],
    '2.508': [(r'<strong>Slutsats:</strong> De genomförda stegen leder till det efterfrågade påståendet, så beviset är klart.', None)],
    '4.400': [(r'<strong>Kontroll:</strong> Kontrollera både differentialekvationen och samtliga begynnelsevillkor.', r'<strong>Kontroll:</strong> \(y=x^2+3x+2\) ger \(y\prime\prime=2\), \(y(0)=2\) och \(y\prime(0)=3\).')],
    '2.35': [(r'Bryt ned talet i primfaktorer genom att dela med små primtal i tur och ordning.', None),
             (r'Fortsätt tills alla faktorer är primtal; produkten ger sedan en kontroll av faktoriseringen.', None)],
}
for _id in ('2.114', '2.158', '2.207'):
    STEG[_id] = [(r'Primtalsfaktorisera talen och jämför faktorerna.', EUKLID),
                 (r'SGD innehåller de gemensamma primfaktorerna med minsta förekommande exponent, medan MGM använder varje primfaktor med största förekommande exponent.', None)]


def svarsrad(text):
    text = text.replace(r'\prime\prime', "''").replace(r'\prime', "'")
    return '<p class="facit-svar"><strong>Svar:</strong> ' + text + '</p>'


def slut_div(s, start):
    """Index för den </div> som stänger <div …> som börjar vid start."""
    djup, i = 0, start
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        djup += 1 if m.group().startswith('<div') else -1
        if djup == 0:
            return start + m.start()
    raise ValueError('obalanserade div')


def lagg_till(s, text):
    """Lägg svarsraden sist i facit. Har facit delar (a, b, c …) får varje del sin egen svarsrad."""
    assert 'class="facit-svar"' not in s
    assert s.startswith('<div class="facit-v2') and s.endswith('</div>'), s[-40:]
    delar = [m.start() for m in re.finditer(r'<div class="facit-arbete">', s)
             if s[:m.start()].endswith('</span>')]
    if isinstance(text, list):
        assert len(delar) == len(text), (len(delar), len(text))
        for start, t in sorted(zip(delar, text), reverse=True):
            slut = slut_div(s, start)
            s = s[:slut] + svarsrad(t) + s[slut:]
        return s
    assert not delar, 'facit med delar kräver en lista med svar'
    return s[:-len('</div>')] + svarsrad(text) + '</div>'


def steglista(steg):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            + ''.join('<li><p>' + x + '</p></li>' for x in steg) + '</ol></div>')


def ersatt(text, gammal, ny):
    assert text.count(gammal) == 1, (gammal, text.count(gammal))
    return text.replace(gammal, ny)


def kort_falt(k):
    q = k.kopia('3.39')
    q['t'] = ersatt(q['t'], r'\(p=0,8\)', r'\(p=0{,}8\)')
    q['t'] = ersatt(q['t'], r'\(p=1,4\)', r'\(p=1{,}4\)')
    k.byt(q)
    q = k.kopia('3.309')
    q['t'] = ersatt(q['t'], 'lodrät vägg', 'vertikal vägg')
    k.byt(q)


def rattelser(k):
    """Facit där ”Svar:” stod i ett vanligt stycke får klassen facit-svar."""
    for q0 in list(k.bank):
        q = k.nya.get(q0['id'], q0)
        s = q.get('s') or ''
        if 'class="facit-svar"' in s or '<p><strong>Svar:</strong>' not in s:
            continue
        q = k.kopia(q['id'])
        q['s'] = re.sub(r'<p><strong>Svar:</strong></p>(\\\[(?:(?!\\\]).)*\\\])', r'<p class="facit-svar"><strong>Svar:</strong> \1</p>', q['s'], flags=re.S)
        q['s'] = q['s'].replace('<p><strong>Svar:</strong>', '<p class="facit-svar"><strong>Svar:</strong>')
        k.byt(q)


EULERKONTROLL = ('4.58', '4.112', '4.37', '4.110', '4.133', '4.136', '4.137')


def byt_steg(k):
    # En allmän kontrollrad om Eulersteg stod sist även i facit utan Eulersteg. Den tas bort.
    for uid in EULERKONTROLL:
        q = k.kopia(uid)
        q['s'], n = re.subn(r'<ol class="[^"]*" role="list"><li><p class="facit-not"><strong>Kontroll:</strong> '
                            r'Kontrollera att varje Eulersteg använder Eulerformeln med lutningen beräknad i den gamla punkten\.</p></li></ol>',
                            '', q['s'])
        assert n == 1, uid
        k.byt(q)
    for uid, par in STEG.items():
        q = k.kopia(uid)
        for gammal, ny in par:
            q['s'] = ersatt(q['s'], '<li><p>' + gammal + '</p></li>', '' if ny is None else '<li><p>' + ny + '</p></li>')
        k.byt(q)
    for uid, gammal, ny in ERSATT:
        q = k.kopia(uid)
        q['s'] = ersatt(q['s'], gammal, ny)
        k.byt(q)


# Decimaltal i formler skrivs med {,} så att KaTeX inte sätter ett mellanrum efter kommat.
DECIMAL = {
    '2.06': ['1,052'], '2.18': ['0,78'], '2.187': ['0,7'], '2.201': ['72,9'],
    '3.08': ['1,04'], '3.42': ['27,3'], '3.63': ['0,06'], '3.65': ['1,08'], '3.116': ['1,05'], '3.279': ['8,3'],
    '3.10': ['6,0', '1,5'], '3.11': ['2,0'], '3.19': ['3,0', '4,0'], '3.27': ['5,0', '0,6'], '3.46': ['6,0'],
    '3.47': ['6,0', '8,0'], '3.68': ['1,5'], '3.98': ['5,0'], '3.100': ['4,0', '5,0', '0,60'], '3.101': ['2,0'],
    '3.111': ['1,6'], '3.112': ['0,5', '1,2', '1,3', '145,2'], '3.113': ['2,0'], '3.114': ['5,0', '3,0'],
    '3.115': ['1,6', '2,0'], '3.117': ['3,0', '1,0'], '3.205': ['0,4'], '3.242': ['1,2', '0,06', '0,60', '0,08'],
    '3.243': ['1,0', '6,25'], '3.244': ['1,0'], '3.249': ['0,6'], '3.250': ['0,4'], '3.251': ['0,5'], '3.258': ['0,5'],
    '3.262': ['0,60'], '3.265': ['0,50'], '3.266': ['7,0'],
    '4.123': ['0,5'], '4.485': ['2,5'], '4.488': ['6,50', '1,80', '1,98', '1,62'], '4.82': ['1,5'], '4.121': ['0,927'],
    '4.19': ['0,5', '1,5', '2,5'], '4.39': ['0,50', '0,25', '0,75'], '4.58': ['0,5'], '4.85': ['0,5', '1,5'],
    '4.111': ['0,2', '0,6'], '4.112': ['0,5'], '4.122': ['0,5'], '4.132': ['0,25'], '4.133': ['0,5', '0,25', '0,125'],
    '4.136': ['0,5'], '4.138': ['0,5'], '4.139': ['0,2', '2,4', '13,6', '2,72'], '4.173': ['0,2', '0,4', '1,4'],
    '4.11': ['0,52'], '4.24': ['0,40'], '4.59': ['0,5', '2,5'], '4.26': ['0,5'], '4.118': ['0,5'], '4.176': ['0,3'],
    '4.491': ['0,00372', '0,00219', '0,017'], '4.511': ['49,1'],
}
MATTE = re.compile(r'\\\(.*?\\\)|\\\[.*?\\\]', re.S)


def decimalkomma(k):
    for uid, tal in DECIMAL.items():
        q = k.kopia(uid)
        antal = 0
        for falt in ('t', 's', 'ledtrad'):
            if not isinstance(q.get(falt), str):
                continue

            def byt(m):
                nonlocal antal
                x = m.group(0)
                for t in tal:
                    x, n = re.subn(r'(?<![\d,])' + re.escape(t) + r'(?![\d])', t.replace(',', '{,}'), x)
                    antal += n
                return x
            q[falt] = MATTE.sub(byt, q[falt])
        assert antal, uid
        k.byt(q)


# Facit där klassen facit-svar användes för en rubrik eller ett mellanresultat. Klassen tas bort och en riktig
# svarsrad läggs sist.
OMKLASSA = {
    '1.316': r'Båda leden ger villkoret \(x\in A\), \(x\notin B\) och \(x\notin C\), så \(A\setminus(B\cup C)=(A\setminus B)\cap(A\setminus C)\).',
    '1.472': r'\(33\le x\le58\) och \(y=58-x\), där \(x\) och \(y\) är heltal.',
    '2.151': r'\(342_5+143_5=1040_5\).',
    '2.36': r'Basfallet och induktionssteget gäller, så formeln gäller för alla \(n\ge1\).',
    '2.48': r'Basfallet och induktionssteget gäller, så \(2^n\ge n+1\) för alla heltal \(n\ge0\).',
    '2.60': r'\(5^{2(k+1)}-1=24(25m+1)\), så \(5^{2n}-1\) är delbart med 24 för alla \(n\ge1\).',
    '2.76': r'Basfallet och induktionssteget gäller, så \(7^{2n}-1\) är delbart med 48 för alla \(n\ge1\).',
    '2.111': r'Basfallet och induktionssteget gäller, så \(2+4+\cdots+2n=n(n+1)\) för alla \(n\ge1\).',
    '2.112': r'\(4^{k+1}-1=3(4m+1)\), så \(4^n-1\) är delbart med 3 för alla \(n\ge1\).',
    '2.133': r'Basfallet och induktionssteget gäller, så \(1+2+\cdots+2^n=2^{n+1}-1\) för alla \(n\ge0\).',
    '2.148': r'Om \(n\) inte är delbart med 3 ger \(n^2\) resten 1. Kontrapositionen gäller, så om \(3\mid n^2\) är \(3\mid n\).',
    '2.149': r'Om \(a\) eller \(b\) är jämnt är \(ab\) jämnt. Kontrapositionen gäller, så om \(ab\) är udda är både \(a\) och \(b\) udda.',
    '4.13': r'\(y=e^{-2x}(A\cos3x+B\sin3x)\). Insättning ger \(y\prime\prime+4y\prime+13y=0\).',
    '4.81': r'\(y_p=x(A\cos2x+B\sin2x)\), eftersom \(\cos2x\) och \(\sin2x\) redan löser den homogena ekvationen.',
    '4.147': r'\(T(t)=20+Ce^{-0{,}3t}\). Talet 20 är jämviktstemperaturen, alltså omgivningens temperatur.',
}
# Facit med delar där a-delens svar och en del av b-delens steg låg utanför delarna.
DELSVAR = {
    '4.52': (r'\(T(t)=20+60e^{-0{,}10t}\).', r'Efter ungefär 6,9 min.'),
    '4.176': (r'\(M(t)=60\left(1-e^{-0{,}3t}\right)\).', r'Efter ungefär 4,6 timmar.'),
}
SVAR_EFTER_KONTROLL = re.compile(
    r'(<p class="facit-svar">(?:(?!</p>).)*</p>)</div>'
    r'(<ol class="facit-steglista" role="list">(?:(?!</ol>).)*facit-not(?:(?!</ol>).)*</ol>)</div>$', re.S)


def struktur(k):
    for q0 in list(k.bank):
        q = k.kopia(q0['id'])
        s = q.get('s') or ''
        # Svaret i en div byts mot standardraden.
        s = re.sub(r'<div class="facit-svar"><p><strong>Svar:</strong>((?:(?!</p>).)*)</p></div>',
                   r'<p class="facit-svar"><strong>Svar:</strong>\1</p>', s, flags=re.S)
        # En rubrik som ”Exakt 1 chef:” är inte en svarsrad.
        s = re.sub(r'<p class="facit-svar">(<strong>(?!Svar:)[^<]*:</strong></p>)', r'<p>\1', s)
        # En kontrollrad efter svaret flyttas före svaret.
        s = SVAR_EFTER_KONTROLL.sub(r'\2\1</div></div>', s)
        if s != q.get('s'):
            q['s'] = s
            k.byt(q)
    q = k.kopia('2.407')
    q['s'], n = re.subn(r'(<p class="facit-svar">(?:(?!</p>).)*</p>)(<ol class="facit-steglista" role="list"><li><p><strong>Kontroll:</strong>(?:(?!</ol>).)*</ol>)</div>$',
                        r'\2\1</div>', q['s'], flags=re.S)
    assert n == 1
    k.byt(q)
    for uid, text in OMKLASSA.items():
        q = k.kopia(uid)
        q['s'] = lagg_till(q['s'].replace('<p class="facit-svar">', '<p>'), text)
        k.byt(q)
    for uid, (a, b) in DELSVAR.items():
        q = k.kopia(uid)
        q['s'], n = re.subn(
            r'</ol></div></div><p class="facit-svar"><strong>\\\[(?:(?!</p>).)*</p>'
            r'(<div class="facit-del"><span class="facit-mark">b\)</span><div class="facit-arbete"><ol class="facit-steglista" role="list">(?:(?!</ol>).)*)</ol></div></div>'
            r'<ol class="facit-steglista" role="list">((?:(?!</ol>).)*)</ol><p class="facit-svar">(?:(?!</p>).)*</p></div>',
            lambda m: '</ol>' + svarsrad(a) + '</div></div>' + m.group(1) + m.group(2) + '</ol>' + svarsrad(b) + '</div></div></div>',
            q['s'], flags=re.S)
        assert n == 1, uid
        k.byt(q)


def spel(k):
    for q0 in list(k.bank):
        if not q0.get('spelDelar'):
            continue
        q = k.kopia(q0['id'])
        for i, e in enumerate(q['spelDelar']):
            d = e.get('s') or ''
            if not d or 'class="facit-svar"' in d:
                continue
            if '<strong>Svar:</strong>' in d:
                e['s'] = d.replace('<p><strong>Svar:</strong>', '<p class="facit-svar"><strong>Svar:</strong>')
                continue
            text = SPEL.pop(q['id'] + '#' + str(i))
            assert d.startswith('<div class="facit-v2') and d.endswith('</div>'), (q['id'], i)
            e['s'] = d[:-len('</div>')] + svarsrad(text) + '</div>'
        k.byt(q)
    assert not SPEL, SPEL


def main(skriv):
    k = Kortbyte('matf1')
    rattelser(k)
    struktur(k)
    kort_falt(k)
    byt_steg(k)
    for uid, text in SVAR.items():
        q = k.kopia(uid)
        if 'class="facit-svar"' in q['s']:
            continue
        q['s'] = lagg_till(q['s'], text)
        k.byt(q)
    spel(k)
    decimalkomma(k)
    k.spara(skriv)


main('--skriv' in sys.argv)
