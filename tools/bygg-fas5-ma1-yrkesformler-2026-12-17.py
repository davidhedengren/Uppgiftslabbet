r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `yrkesformler` (Formler i yrkeslivet, 49 uppgifter).
Nionde området i kapitel 7.

Brister:
- De flesta facit saknade rubriker och hade bara löpande rader (”Det återstår”, ”Förhållandet ger”). 7.65 och 7.173
  hade mallrubriken ”Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, …”, och 7.502–7.507 hade alla rubriken ”Sätt in de
  kända värdena i formeln”. Alla facit har nu rubriker med formeln eller det som räknas, och en svarsrad.
- Trasig formel i facit: ”3·150 = 450 m l u t” (7.54), ”\frac{2 m g}{m} l” (7.77), ”16 m m” (7.59), ”k r” (7.61,
  7.87) och ”5 m = 500” utan enhet i \mathrm (7.46, 7.48).
- Delkorten i 7.73 hade ett stycke inne i ett annat (<p>…<p>) och samma ledtråd i alla tre delarna. 7.41, 7.52 och 7.80
  slutade med mallraden ”Kontrollera ditt resonemang: …”. 7.86 hade facit i ordningen a, c, b.
- Svarsform i texten är borttagen: ”Bestäm n med en decimal” (7.48), ”avrundad till en decimal” (7.49), ”avrundad
  till hela kronor. Behåll full precision under beräkningen” (7.61), ”Svara i ml/timme.” (7.55) och ”med två
  decimaler” (7.73 c). kgInstruktion om avrundning är borttagen (7.59, 7.86, 7.505, 7.793–7.795), och svaren lagras
  exakt: 7.48 = 1 000/15, 7.49 = 108,675 g, 7.59 = 3,072π liter, 7.61 = 561π kr, 7.73 c = 16,443 kr, 7.505 = 0,0025π m³,
  7.793 = 3 100/230 A, 7.794 = 80/0,15 − 200 ml och 7.795 b = 1,875 m.
- Flervalen 7.33 och 7.56 hade samma kommentar på alla fel alternativ. Nu förklarar varje kommentar felet.
- Sammanhang där korten liknade varandra (fyra pumpar som tömde ”en behållare”, tre tomma tankar):

  | Uppgift | Nu |
  |---|---|
  | 7.22 | badkar |
  | 7.39 | infusionspump (500 ml, 80 ml/h) |
  | 7.51 | mixtur 20 mg/ml |
  | 7.54 | dropp med två hastigheter |
  | 7.55 | dropp som gått för långsamt |
  | 7.60 | regnvattentank |
  | 7.78 | sondmatning |
  | 7.85 | utomhusspa |
  | 7.401 | tankning |

- Låsta värden behålls: 7.88 (fyra kommenterade alternativ, `ma1-samband-matning-2026-11-02`) och 7.793–7.796
  (`ma1-niva3-omgang-b-2026-10-25`, där inget annat kort i området får ha samma svar).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-yrkesformler-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'yrkesformler'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def flera(varden, enheter, **o):
    n = len(varden)
    return dict(rättSvar=varden, tolerans=[1e-9] * n, svarFormat=['numeriskt'] * n, svarEnhet=enheter, **o)


def alt(*par):
    return [dict(txt=t, ratt=True) if k is None else dict(txt=t, ratt=False, kommentar=k) for t, k in par]


# --- Flöde, volym och tid ------------------------------------------------------------------------------------------

def u_7_22(g):
    har(g, 'En behållare fylls med 24 liter per minut.')
    steg = [li('Hur mycket som ska fyllas på', mt(r'180-36=144\text{ liter}')),
            li('Tid = volym / flöde', mt(r't=\frac{144}{24}=6\text{ min}')),
            li('Kontroll', mt(r'36+24\cdot6=180\text{ liter}'))]
    return enkel(steg, '6 minuter', 'Ska hela slutvolymen eller bara ökningen fyllas på?',
                 t='Ett badkar innehåller 36 liter vatten. Kranen fyller på 24 liter per minut. Hur lång tid tar det '
                   'tills badkaret innehåller 180 liter?')


def u_7_60(g):
    har(g, 'En tom tank rymmer 600 liter och fylls med 20 liter per minut.')
    steg = [li('Tid = volym / flöde', mt(r't=\frac{600}{20}=30\text{ min}'))]
    return enkel(steg, '30 minuter', 'Hur många gånger ryms 20 liter i 600 liter?',
                 t='En tom regnvattentank rymmer 600 liter. Den fylls med en slang som ger 20 liter per minut. Hur '
                   'många minuter tar det att fylla tanken?')


def u_7_85(g):
    har(g, 'En tom tank rymmer 800 liter och fylls med 12 liter per minut.')
    steg = [li('Tid = volym / flöde', mt(r't=\frac{800}{12}=66{,}66\ldots\text{ min}'),
               p('Det är 66 hela minuter och en del av en minut.')),
            li('Det som återstår efter 66 minuter', mt(r'800-66\cdot12=800-792=8\text{ liter}')),
            li('8 liter tar 8/12 minut', mt(r'\frac{8}{12}\cdot60=40\text{ s}'))]
    return enkel(steg, '66 minuter och 40 sekunder', 'Hur många sekunder är 0,66… minut?',
                 t='Ett tomt utomhusspa rymmer 800 liter och fylls med 12 liter per minut. Bestäm fylltiden i hela '
                   'minuter och återstående sekunder.')


def u_7_401(g):
    har(g, 'Volymen som fylls på ges av V = qt')
    steg = [li('Formeln: V = qt', mt(r'V=18\cdot2{,}5=45\text{ liter}'),
               p('Liter per minut gånger minuter ger liter.'))]
    return enkel(steg, '45 liter',
                 t=r'När en bil tankas gäller \(V=q\cdot t\), där \(q\) är flödet i liter per minut och \(t\) tiden i '
                   r'minuter. Pumpen ger 18 liter per minut och tankningen tar 2,5 minuter. Hur mycket bensin tankas?')


def u_7_33(g):
    har(g, 'Vilken enhet får V/q?')
    steg = [li('Dela enheterna med varandra', mt(r'\frac{\text{liter}}{\text{liter/minut}}'),
               mt(r'=\text{liter}\cdot\frac{\text{minut}}{\text{liter}}=\text{minut}'),
               p('Kvoten V/q är alltså tiden det tar att fylla volymen.'))]
    return enkel(steg, 'minuter', alternativ=alt(
        ('liter', 'Liter delat med liter per minut ger inte liter. Litrarna tar ut varandra.'),
        ('liter/minut', 'Det är enheten för flödet q, inte för V/q.'),
        ('minuter', None),
        ('minuter/liter', 'Det är enheten för q/V upp och ned, alltså 1/q per liter. V/q blir minuter.')))


def u_7_88(g):
    har(g, 'Två pumpar fyller lika stora tomma tankar.')
    steg = [li('Fylltid = volym / flöde', mt(r't_A=\frac{V}{18}'), mt(r't_B=\frac{V}{12}')),
            li('Jämför tiderna med en kvot', mt(r'\frac{t_A}{t_B}=\frac{V/18}{V/12}=\frac{12}{18}=\frac{2}{3}'),
               p('Volymen tar ut sig, så påståendet gäller för alla tankar. En skillnad på 6 liter per minut ger '
                 'ingen fast skillnad på 6 minuter.'))]
    return enkel(steg, 'A tar 2/3 av tiden som B behöver.')


def u_7_39(g):
    har(g, 'En pump tömmer en behållare med 500 ml i jämn takt, 80 ml per timme.')
    steg = [li('Tid = volym / flöde', mt(r't=\frac{500}{80}=6{,}25\text{ h}'),
               p('0,25 timme är 15 minuter, så tiden är 6 timmar och 15 minuter.')),
            li('Klockslaget när påsen är tom', mt(r'09{:}00+6\text{ h }15\text{ min}=15{:}15')),
            li('Mängden kvar klockan 13.00', mt(r'500-4\cdot80=180\text{ ml}'))]
    return enkel(steg, 'Klockan 15.15. Klockan 13.00 är 180 ml kvar.', 'Hur många minuter är 0,25 timme?',
                 t='En infusionspump ger 500 ml vätska i jämn takt, 80 ml per timme. Pumpen startar klockan 09.00. '
                   'När är påsen tom, och hur mycket är kvar klockan 13.00?')


def u_7_54(g):
    har(g, 'De första 3 timmarna är flödet 150 ml/timme och därefter 100 ml/timme.')
    steg = [li('Volym = flöde · tid under de första 3 timmarna', mt(r'150\cdot3=450\text{ ml}')),
            li('Det som återstår går med 100 ml/h', mt(r'\frac{1\,000-450}{100}=\frac{550}{100}=5{,}5\text{ h}')),
            li('Total tid och sluttid', mt(r'3+5{,}5=8{,}5\text{ h}=8\text{ h }30\text{ min}'),
               mt(r'07{:}30+8\text{ h }30\text{ min}=16{:}00'))]
    return enkel(steg, 'Klockan 16.00.', 'Hur mycket är kvar när hastigheten ändras?',
                 t='Ett dropp med 1 000 ml startar klockan 07.30. De första 3 timmarna ges 150 ml per timme och '
                   'därefter 100 ml per timme. När är droppet klart?')


def u_7_55(g):
    har(g, 'En pump ska tömma 1 000 ml jämnt under 8 timmar.')
    steg = [li('Det som återstår', mt(r'1\,000-400=600\text{ ml}'), mt(r'8-3=5\text{ h}')),
            li('Flöde = volym / tid', mt(r'\frac{600}{5}=120\text{ ml/h}'))]
    return enkel(steg, '120 ml per timme',
                 t='Ett dropp med 1 000 ml ska ges under 8 timmar. Efter 3 timmar har bara 400 ml runnit in. Vilken '
                   'jämn hastighet behövs resten av tiden för att droppet ska bli klart i tid?')


def u_7_78(g):
    har(g, 'En behållare med 500 ml ska tömmas jämnt på 4 timmar.')
    steg = [li('Flöde = volym / tid', mt(r'\frac{500}{4}=125\text{ ml/h}'))]
    return enkel(steg, '125 ml per timme', 'Fördela volymen jämnt på de fyra timmarna.',
                 t='En sondmatningspump ska ge 500 ml näringslösning jämnt under 4 timmar. Vilken hastighet ska '
                   'pumpen ställas på, i ml per timme?')


def u_7_53(g):
    har(g, 'Ett laboratorieaggregat ger 20 droppar per ml.')
    steg = [li('Droppar per timme: 20 droppar för varje ml', mt(r'90\cdot20=1\,800\text{ droppar/h}')),
            li('En timme är 60 minuter', mt(r'\frac{1\,800}{60}=30\text{ droppar/min}'))]
    return enkel(steg, '30 droppar per minut',
                 t='Ett dropp ger 20 droppar per ml. Det ska ge 90 ml per timme. Hur många droppar per minut blir det?')


def u_7_45(g):
    har(g, 'Vid en svetsning används 12 liter skyddsgas per minut.')
    steg = [li('Gas som får användas: 90 % av flaskan', mt(r'0{,}90\cdot10\,000=9\,000\text{ liter}')),
            li('Gas per fog: flöde · tid', mt(r'12\cdot4=48\text{ liter}')),
            li('Antal fogar, avrundat nedåt', mt(r'\frac{9\,000}{48}=187{,}5'),
               p('188 fogar skulle kräva 9 024 liter och ta av reserven.'))]
    return enkel(steg, '187 fogar', **tal(187, 'fogar'))


def u_7_87(g):
    har(g, 'En dusch använder 12 liter per minut.')
    steg = [li('Vattenmängd = flöde · tid', mt(r'12\cdot8=96\text{ liter}=0{,}096\text{ m}^3')),
            li('Kostnad = volym · pris per m³', mt(r'0{,}096\cdot25=2{,}40\text{ kr}'))]
    return enkel(steg, '2,40 kr')


# --- Koncentration och dosering ------------------------------------------------------------------------------------

def u_7_35(g):
    har(g, 'En patient ska få 15 mg av ett läkemedel per kg kroppsvikt i varje dos.')
    steg = [li('En dos: 15 mg för varje kg', mt(r'15\cdot22=330\text{ mg}')),
            li('Volym = mängd / koncentration', mt(r'\frac{330}{24}=13{,}75\text{ ml}')),
            li('Dygnsgränsen: 60 mg för varje kg', mt(r'60\cdot22=1\,320\text{ mg}'),
               mt(r'\frac{1\,320}{330}=4\text{ doser}'))]
    return enkel(steg, 'En dos är 13,75 ml, och högst 4 doser får ges per dygn.',
                 **flera([13.75, 4], ['ml', 'doser']))


def u_7_37(g):
    har(g, 'I ett laboratorium innehåller 6 ml av en homogen lösning 240 mg färgämne.')
    steg = [li('Koncentration = mängd / volym', mt(r'\frac{240}{6}=40\text{ mg/ml}')),
            li('Volym för 300 mg', mt(r'\frac{300}{40}=7{,}5\text{ ml}')),
            li('Mängden i 8 ml', mt(r'8\cdot40=320\text{ mg}'), mt(r'320-300=20\text{ mg för mycket}'))]
    return enkel(steg, '7,5 ml behövs. Med 8 ml blir det 20 mg för mycket.', **flera([7.5, 20], ['ml', 'mg']))


def u_7_51(g):
    har(g, 'En lösning innehåller 20 mg färgämne per ml.')
    steg = [li('Volym = mängd / koncentration', mt(r'\frac{60}{20}=3\text{ ml}'))]
    return enkel(steg, '3 ml', 'Varje ml innehåller 20 mg. Hur många ml behövs för 60 mg?',
                 t='En hostmixtur innehåller 20 mg läkemedel per ml. Hur många ml motsvarar 60 mg?')


def u_7_56(g):
    har(g, 'En patient ska få 375 mg av ett läkemedel.')
    steg = [li('Antal tabletter = dos / mängd per tablett', mt(r'\frac{375}{250}=1{,}5')),
            li('Kontroll: en hel och en halv tablett', mt(r'250+125=375\text{ mg}'))]
    return enkel(steg, '1,5 tabletter', alternativ=alt(
        ('0,75 tabletter', '0,75 tablett innehåller bara 187,5 mg, alltså hälften av dosen.'),
        ('1,25 tabletter', '1,25 tabletter innehåller 312,5 mg, och tabletterna kan bara delas mitt itu.'),
        ('2,5 tabletter', '2,5 tabletter innehåller 625 mg, vilket är för mycket.'),
        ('1,5 tabletter', None)))


def u_7_173(g):
    har(g, 'Varje tablett innehåller 500 mg av ett läkemedel.')
    steg = [li('Samma enhet: 1 g = 1 000 mg', mt(r'1{,}5\text{ g}=1\,500\text{ mg}')),
            li('Antal tabletter = dos / mängd per tablett', mt(r'\frac{1\,500}{500}=3'))]
    return enkel(steg, '3 tabletter', svarEnhet='tabletter')


def u_7_76(g):
    har(g, 'Två färglösningar innehåller samma ämne.')
    steg = [li('Volym = mängd / koncentration för A', mt(r'\frac{100}{40}=2{,}5\text{ ml}')),
            li('Volym för B', mt(r'\frac{100}{25}=4\text{ ml}')),
            li('Skillnaden', mt(r'4-2{,}5=1{,}5\text{ ml}'),
               p('Lägre koncentration kräver större volym för samma mängd ämne.'))]
    return enkel(steg, '1,5 ml')


def u_7_77(g):
    har(g, 'färglösning med koncentrationen 100 mg/ml späds till totalvolymen 50 ml.')
    steg = [li('Mängden färgämne från början', mt(r'5\cdot100=500\text{ mg}')),
            li('Koncentration efter första spädningen', mt(r'\frac{500}{50}=10\text{ mg/ml}')),
            li('Mängden i provet på 5 ml', mt(r'5\cdot10=50\text{ mg}')),
            li('Koncentration efter andra spädningen', mt(r'\frac{50}{25}=2\text{ mg/ml}'))]
    return enkel(steg, '2 mg/ml')


def u_7_80(g):
    har(g, 'En homogen lösning har volymen V ml och koncentrationen c mg/ml')
    steg = [li('Mängden ämne ändras inte', mt(r'm=cV')),
            li('Ny koncentration med totalvolymen V + x', mt(r'c_{\text{ny}}=\frac{cV}{V+x}')),
            li('Sätt den nya koncentrationen till kc och lös ut x', mt(r'\frac{cV}{V+x}=kc'), mt(r'V=k(V+x)'),
               mt(r'x=\frac{V-kV}{k}=V\left(\frac{1}{k}-1\right)'),
               p(r'Eftersom \(0\lt k\lt 1\) är \(1/k\gt 1\), så \(x\) blir positivt.')),
            li('Tolka formeln för k = 1/2 och k = 1/10', mt(r'k=\tfrac12:\quad x=V(2-1)=V'),
               mt(r'k=\tfrac{1}{10}:\quad x=V(10-1)=9V'),
               p('För halva koncentrationen tillsätter man lika mycket lösningsmedel som man har lösning. För en '
                 'tiondel tillsätter man nio gånger så mycket, så att totalvolymen blir tio gånger så stor.'))]
    return enkel(steg, r'\(x=V\left(\frac{1}{k}-1\right)\). Halva koncentrationen kräver \(x=V\) och en tiondel '
                       r'kräver \(x=9V\).')


def u_7_794(g):
    har(g, 'Du har 200 ml av en lösning med koncentrationen 40 %.')
    steg = [li('Mängden ämne ändras inte', mt(r'0{,}40\cdot200=80\text{ ml}')),
            li('Total volym när 80 ml är 15 %', mt(r'\frac{80}{0{,}15}\approx533{,}3\text{ ml}')),
            li('Vatten som tillsätts', mt(r'533{,}3-200\approx333\text{ ml}'))]
    return enkel(steg, 'Ungefär 333 ml', kgInstruktion=None, **tal(80 / 0.15 - 200, 'ml'))


def u_7_796(g):
    har(g, 'Ett läkemedel ska ges med dosen 0,1 mg per kg kroppsvikt och minut.')
    steg = [li('Dos per minut: 0,1 mg för varje kg', mt(r'0{,}1\cdot70=7\text{ mg/min}')),
            li('Volym per minut = dos / koncentration', mt(r'\frac{7}{2}=3{,}5\text{ ml/min}')),
            li('En timme är 60 minuter', mt(r'3{,}5\cdot60=210\text{ ml/h}'))]
    return enkel(steg, '210 ml/h', tolerans=1e-9)


def u_7_172(g):
    har(g, 'På en avdelning förs vätskelista under ett dygn.')
    steg = [li('a) Tillförsel = dryck + soppa + infusion', mt(r'1\,250+500+750=2\,500\text{ ml}')),
            li('b) Förlust = urin + perspiratio', mt(r'1\,800+600=2\,400\text{ ml}')),
            li('c) Vätskebalans = tillförsel − förlust', mt(r'2\,500-2\,400=+100\text{ ml}'),
               p('Plustecknet betyder att patienten fick in 100 ml mer än som lämnade kroppen. Perspiratio är '
                 'uppskattad, så balansen är en beräkning och inget exakt mått.'))]
    return enkel(steg, 'a) 2 500 ml  b) 2 400 ml  c) +100 ml, alltså mer in än ut.')


def u_7_52(g):
    har(g, 'Dropphastigheten för ett dropp ges av D = dv/(60n)')
    steg = [li('Formeln: D = dv/(60n)', mt(r'D=\frac{dv}{60n}')),
            li('Ny hastighet när volymen och tiden ändras', mt(r'D_{\text{ny}}=\frac{d\cdot k_v v}{60\cdot k_n n}'),
               mt(r'D_{\text{ny}}=\frac{k_v}{k_n}\cdot D')),
            li('Oförändrad hastighet kräver att kvoten är 1', mt(r'\frac{k_v}{k_n}=1\;\Leftrightarrow\;k_v=k_n'),
               p('Om tiden till exempel tredubblas måste volymen också tredubblas.')),
            li('Även d ändras med faktorn k_d', mt(r'D_{\text{ny}}=\frac{k_d k_v}{k_n}\cdot D'),
               mt(r'k_d\cdot k_v=k_n'))]
    return enkel(steg, r'\(k_v=k_n\) när d är oförändrat. Allmänt gäller \(k_d\cdot k_v=k_n\).')


# --- Formler med insättning ----------------------------------------------------------------------------------------

def u_7_40(g):
    har(g, 'Ett färgrecept anger 10 gram färgämne per kilogram textil.')
    steg = [li('10 g för varje kilogram', mt(r'10\cdot25=250\text{ g}'))]
    return enkel(steg, '250 g')


def u_7_50(g):
    har(g, 'En öppen behållare har invändiga måtten')
    steg = [li('Formeln: V = lbh', mt(r'V=1{,}2\cdot0{,}8\cdot0{,}5=0{,}48\text{ m}^3')),
            li('1 m³ = 1 000 liter', mt(r'0{,}48\cdot1\,000=480\text{ liter}'))]
    return enkel(steg, '480 liter')


def u_7_59(g):
    har(g, 'Ett cylindriskt rör är 12 m långt och har innerdiametern 32 mm.')
    steg = [li('Radien i meter', mt(r'r=\frac{32}{2}=16\text{ mm}=0{,}016\text{ m}')),
            li('Formeln: V = πr²h', mt(r'V=\pi\cdot0{,}016^2\cdot12\approx0{,}009\,651\text{ m}^3')),
            li('1 m³ = 1 000 liter', mt(r'0{,}009\,651\cdot1\,000\approx9{,}65\text{ liter}'))]
    return enkel(steg, 'Ungefär 9,65 liter', kgInstruktion=None, **tal(math.pi * 0.016 ** 2 * 12 * 1000, 'liter'))


def u_7_61(g):
    har(g, 'Ett rör med ytterdiametern 60 mm och längden 25 m ska isoleras.')
    steg = [li('Formeln: A = πdh', mt(r'A=\pi\cdot0{,}060\cdot25\approx4{,}712\text{ m}^2')),
            li('10 % mer material', mt(r'1{,}10\cdot4{,}712\approx5{,}184\text{ m}^2')),
            li('Kostnad = yta · pris per m²', mt(r'5{,}184\cdot340\approx1\,762\text{ kr}'),
               p(r'Räknat utan avrundning blir det \(561\pi\approx1\,762{,}43\) kr.'))]
    return enkel(steg, 'Ungefär 1 762 kr',
                 t='Ett rör med ytterdiametern 60 mm och längden 25 m ska isoleras. Mantelytan ges av A = πdh. '
                   'Materialet kostar 340 kr per m², och man köper 10 % mer material än mantelytan. Vad kostar '
                   'materialet?', **tal(561 * math.pi, 'kr'))


def u_7_63(g):
    har(g, 'Ett snett stag är hypotenusan i en rätvinklig triangel')
    steg = [li('Pythagoras sats: c = √(a² + b²)', mt(r'c=\sqrt{30^2+40^2}=\sqrt{900+1\,600}'),
                                                         mt(r'c=\sqrt{2\,500}=50\text{ cm}'))]
    return enkel(steg, '50 cm')


def u_7_47(g):
    har(g, 'Två punkter skiljer sig 120 cm i framåtriktningen')
    steg = [li('Pythagoras sats i sidled och höjdled', mt(r'\sqrt{40^2+30^2}=\sqrt{2\,500}=50\text{ cm}')),
            li('Den sträckan är vinkelrät mot framåtriktningen'),
            li('Pythagoras sats en gång till', mt(r'\sqrt{120^2+50^2}=\sqrt{16\,900}=130\text{ cm}'))]
    steg[1] = li('Den sträckan är vinkelrät mot framåtriktningen',
                 p('Sträckan på 50 cm och framåtriktningen på 120 cm blir kateter i en ny rätvinklig triangel.'))
    return enkel(steg, '130 cm')


def u_7_83(g):
    har(g, 'Elektrisk effekt ges av P = UI.')
    steg = [li('Formeln: P = UI, lös ut I', mt(r'I=\frac{P}{U}=\frac{1\,150}{230}=5\text{ A}')),
            li('Kontroll', mt(r'230\cdot5=1\,150\text{ W}'))]
    return enkel(steg, '5 A')


def u_7_502(g):
    har(g, 'Beräkna spänningen U i volt när R = 46 Ω och I = 5 A.')
    steg = [li('Ohms lag: U = R · I', mt(r'U=46\cdot5=230\text{ V}'))]
    return enkel(steg, '230 V')


def u_7_503(g):
    har(g, 'Beräkna effekten P i watt när U = 230 V och I = 8 A.')
    steg = [li('Effekt: P = U · I', mt(r'P=230\cdot8=1\,840\text{ W}'))]
    return enkel(steg, '1 840 W')


def u_7_504(g):
    har(g, 'En lastbil kör 270 km på 3,6 h.')
    steg = [li('Medelhastighet: v = s/t', mt(r'v=\frac{270}{3{,}6}=75\text{ km/h}'))]
    return enkel(steg, '75 km/h')


def u_7_505(g):
    har(g, 'Beräkna volymen per meter när r = 0,05 m.')
    steg = [li('Kvadrera radien', mt(r'0{,}05^2=0{,}0025')),
            li('Formeln: V = πr²', mt(r'V=\pi\cdot0{,}0025\approx0{,}0079\text{ m}^3'))]
    return enkel(steg, 'Ungefär 0,0079 m³ per meter', kgInstruktion=None, **tal(math.pi * 0.0025, 'm³'))


def u_7_506(g):
    har(g, 'Beräkna strömmen när U = 12 V och R = 4,8 Ω.')
    steg = [li('Ohms lag: I = U/R', mt(r'I=\frac{12}{4{,}8}=2{,}5\text{ A}'))]
    return enkel(steg, '2,5 A')


def u_7_507(g):
    har(g, 'Beräkna BMI för m = 81 kg och L = 1,80 m.')
    steg = [li('Kvadrera längden', mt(r'1{,}80^2=3{,}24')),
            li('BMI = m/L²', mt(r'\frac{81}{3{,}24}=25'))]
    return enkel(steg, '25')


def u_7_793(g):
    har(g, 'En vattenkokare (2 200 W) och en brödrost (900 W)')
    steg = [li('Effekterna från apparaterna läggs ihop', mt(r'2\,200+900=3\,100\text{ W}')),
            li('Lös ut strömmen ur P = U · I', mt(r'I=\frac{P}{U}=\frac{3\,100}{230}\approx13{,}5\text{ A}'),
               p('Strömmen är större än 10 A, så säkringen löser ut om båda används samtidigt.'))]
    return enkel(steg, 'Ungefär 13,5 A', kgInstruktion=None, **tal(3100 / 230, 'A'))


def u_7_73(g):
    har(g, 'Ett hushåll värmer 150 liter från 10 °C till 55 °C.')
    intro = (r'Energin som går åt för att värma vatten kan beräknas med \(E=1{,}16\cdot V\cdot\Delta T\) Wh, där '
             r'\(V\) är volymen i liter och \(\Delta T\) temperaturökningen i °C. Ett hushåll värmer 150 liter vatten '
             'från 10 °C till 55 °C. Elen kostar 2,10 kr/kWh. Bortse från värmeförluster.')
    a = [li('Temperaturökning = sluttemperatur − starttemperatur', mt(r'\Delta T=55-10=45\text{ °C}'))]
    b = [li(r'Formeln: E = 1,16 · V · ΔT', mt(r'E=1{,}16\cdot150\cdot45=7\,830\text{ Wh}')),
         li('1 kWh = 1 000 Wh', mt(r'7\,830\text{ Wh}=7{,}83\text{ kWh}'))]
    c = [li('Kostnad = energi · pris per kWh', mt(r'7{,}83\cdot2{,}10\approx16{,}44\text{ kr}'))]
    return flerdel([('Hur stor är temperaturökningen?', a, '45 °C', 'Hur många grader stiger temperaturen?', ''),
                    ('Hur många kWh går åt?', b, '7,83 kWh',
                     'Sätt in V och ΔT i formeln. Svaret blir i Wh.', '<p><em>Temperaturökningen är 45 °C.</em></p>'),
                    ('Vad kostar uppvärmningen?', c, 'Ungefär 16,44 kr', 'Priset gäller en kWh.',
                     '<p><em>Energin är 7,83 kWh.</em></p>')],
                   intro=intro, ledtrad='Formeln använder temperaturökningen, och priset gäller kWh.',
                   **flera([45, 7.83, 7.83 * 2.10], ['°C', 'kWh', 'kr']))


# --- Fall, lutning och rör -----------------------------------------------------------------------------------------

def u_7_65(g):
    har(g, 'Fall 1:100 betyder här 1 cm höjdminskning per 100 cm vågrät sträcka.')
    steg = [li('Samma enhet: 1 m = 100 cm', mt(r'6\text{ m}=600\text{ cm}')),
            li('1 cm för varje 100 cm', mt(r'\frac{600}{100}=6\text{ cm}'))]
    return enkel(steg, '6 cm')


def u_7_48(g):
    har(g, 'Ett rörs fall anges som 1:n')
    steg = [li('Samma enhet: 1 m = 100 cm', mt(r'10\text{ m}=1\,000\text{ cm}')),
            li('Hur många cm vågrätt per cm höjd', mt(r'n=\frac{1\,000}{15}\approx66{,}7')),
            li('Fallet som förhållande', p('Fallet är ungefär 1:66,7.'))]
    return enkel(steg, 'n ≈ 66,7',
                 t='Ett rörs fall anges som 1:n. Det betyder att röret sjunker 1 cm för varje n cm vågrät sträcka. '
                   'Den vågräta sträckan är 10 m och röret sjunker 15 cm. Bestäm n.', **tal(1000 / 15, None))


def u_7_795(g):
    har(g, 'Ett tak stiger 1,2 m på den vågräta sträckan 4,8 m.')
    steg = [li('a) Lutning = höjdskillnad / vågrät sträcka', mt(r'\frac{1{,}2}{4{,}8}=0{,}25=25\,\%')),
            li('b) Samma lutning på 7,5 m', mt(r'0{,}25\cdot7{,}5=1{,}875\approx1{,}88\text{ m}'))]
    return enkel(steg, 'a) 25 %  b) ungefär 1,88 m', kgInstruktion=None, **flera([25, 1.875], ['%', 'm']))


def u_7_23(g):
    har(g, 'Vattnets övertryck i en ledning minskar med ungefär 1 bar för varje 10 meter uppåt.')
    steg = [li('Tryckminskning upp till kranen: 1 bar per 10 m', mt(r'\frac{11{,}2}{10}=1{,}12\text{ bar}')),
            li('Trycket vid marken = trycket vid kranen + minskningen', mt(r'2+1{,}12=3{,}12\text{ bar}'))]
    return enkel(steg, '3,12 bar')


def u_7_46(g):
    har(g, 'Ett 5 m långt rör kapas i bitar som är 40 cm långa.')
    steg = [li('Samma enhet: 1 m = 100 cm', mt(r'5\text{ m}=500\text{ cm}')),
            li('Antal hela bitar', mt(r'\frac{500}{40}=12{,}5'), p('Det blir 12 hela bitar.')),
            li('Det som blir över', mt(r'500-12\cdot40=20\text{ cm}'))]
    return enkel(steg, '12 bitar och 20 cm över', **flera([12, 20], ['bitar', 'cm']))


def u_7_49(g):
    har(g, 'Sex rörfogar ska svetsas.')
    steg = [li('Sammanlagd foglängd', mt(r'6\cdot0{,}35=2{,}1\text{ m}')),
            li('Tråd: 45 g för varje meter', mt(r'2{,}1\cdot45=94{,}5\text{ g}')),
            li('15 % påslag: förändringsfaktor 1,15', mt(r'94{,}5\cdot1{,}15=108{,}675\approx108{,}7\text{ g}'))]
    return enkel(steg, 'Ungefär 108,7 g',
                 t='Sex rörfogar ska svetsas. Varje fog är 0,35 m lång och kräver 45 g tråd per meter fog. Vid '
                   'inköpet läggs 15 % till den beräknade trådmängden. Hur mycket tråd ska köpas?',
                 **tal(108.675, 'g'))


def u_7_86(g):
    har(g, 'Två vågräta rör ligger parallellt men förskjutna 60 cm i höjdled.')
    steg = [li('a) Förskjutningen är den lodräta kateten', p('Höjdskillnaden på 60 cm är triangelns lodräta sida.')),
            li('c) Båda spetsiga vinklarna är 45°', p('Vinkelsumman är 180°, så den tredje vinkeln är '
                                                      '180° − 90° − 45° = 45°. Lika stora vinklar ger lika långa '
                                                      'kateter, så den vågräta sträckan är också 60 cm.')),
            li('b) Pythagoras sats: c² = a² + b²', mt(r'c=\sqrt{60^2+60^2}=60\sqrt{2}\approx84{,}85\text{ cm}'))]
    return enkel(steg, 'a) Den lodräta kateten.  b) Ungefär 85 cm.  c) Båda spetsiga vinklarna är 45°, så kateterna '
                       'är lika långa.', kgInstruktion=None)


def u_7_64(g):
    har(g, 'En rördragning ska förskjutas 45 cm i sidled.')
    steg = [li('Förskjutningen är motstående katet till θ',
               p('Snedröret är hypotenusan, och utrymmet i längdled är den närliggande kateten.')),
            li('Sinus och tangens ger snedlängd och utrymme', mt(r'\sin\theta=\frac{45}{d}\;\Rightarrow\;'
                                                                 r'd=\frac{45}{\sin\theta}'),
               mt(r'\tan\theta=\frac{45}{u}\;\Rightarrow\;u=\frac{45}{\tan\theta}')),
            li('Vinkeln 30°', mt(r'd=\frac{45}{\sin30^\circ}=90\text{ cm}'),
               mt(r'u=\frac{45}{\tan30^\circ}\approx77{,}9\text{ cm}')),
            li('Vinkeln 45°', mt(r'd=\frac{45}{\sin45^\circ}\approx63{,}6\text{ cm}'),
               mt(r'u=\frac{45}{\tan45^\circ}=45\text{ cm}')),
            li('Villkoret u ≤ 50 ger en undre gräns för θ', mt(r'\frac{45}{\tan\theta}\le50'),
               mt(r'\tan\theta\ge0{,}9'), mt(r'\theta\ge\tan^{-1}0{,}9\approx42{,}0^\circ'),
               p('Tangens växer när vinkeln växer, så alla vinklar från 42,0° upp till 90° fungerar.'))]
    return enkel(steg, 'Vid 30°: 90 cm och 77,9 cm. Vid 45°: 63,6 cm och 45 cm. Tillåtna vinklar: ungefär '
                       '42,0° ≤ θ &lt; 90°.')


def u_7_41(g):
    har(g, 'Två modeller för förbrukad mängd är A = (a/150)V och B = cV/(c + 12).')
    steg = [li('Skriv A med tiden i år: a = 12c', mt(r'A=\frac{12c}{150}V=0{,}08cV')),
            li('Sätt A = B och dela med cV', mt(r'0{,}08cV=\frac{cV}{c+12}'), mt(r'0{,}08=\frac{1}{c+12}'),
               mt(r'c+12=12{,}5'), mt(r'c=0{,}5')),
            li('Jämför 0,08 med 1/(c + 12) före och efter c = 0,5',
               mt(r'A-B=cV\left(0{,}08-\frac{1}{c+12}\right)'),
               p(r'För \(0\lt c\lt 0{,}5\) är \(c+12\lt 12{,}5\), så \(\frac{1}{c+12}\gt 0{,}08\) och \(A-B\lt 0\). '
                 r'Då ger B störst mängd. För \(c\gt 0{,}5\) är \(\frac{1}{c+12}\lt 0{,}08\), så A ger störst mängd.'))]
    return enkel(steg, 'Modellerna ger samma mängd vid c = 0,5 år (6 månader). Före dess ger B störst mängd och '
                       'efter dess A.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
