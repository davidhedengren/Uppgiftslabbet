r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `formler` (2026-12-21).

Ändringar:
- Facit utan rubriker eller utan steg (1.04, 1.32–1.35, 1.39, 1.97–1.99, 1.101, 1.104, 1.168–1.171, 1.173, 1.174,
  1.193, 1.194, 1.208, 1.209, 1.215, 1.220, 1.438, 1.442, 1.444, 1.446, 1.1054 och 1.1055) får steglistor där formeln
  står i en rubrik, värdena sätts in och den sökta storheten löses ut. Raden ”Kontrollera ditt resonemang: …” är borta.
- 1.1050–1.1055 hade samma ledtråd (”… Räkna multiplikation före addition.”), även där det inte fanns någon addition.
  De får egna ledtrådar, och mallrubriken ”Sätt in de kända värdena i formeln” byts mot formelns namn.
- Delade ledtrådar i delkorten 1.1668–1.1674 och i 1.103 byts mot egna.
- 1.446: ”med en decimal” flyttas från uppgiftstexten till `kgInstruktion`.
- Rader med `\qquad` i 1.36, 1.105, 1.175 och 1.1827 delas. I 1.1827 står ”teknikern” i stället för ”han”.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-formler-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, delad  # noqa: E402
from fas5_hjalp import enkel, ers, rub, lt_delar, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'formler'
SK = 'Sätt in de kända värdena i formeln'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


# Sätt in i en formel.

def u_1_1050(g):
    har(g, r'Beräkna arean då b = 8 cm och h = 5 cm.')
    return sla_ihop(ers(g, _=[rub(SK, r'Triangelns area: \(A=\frac{b\cdot h}{2}\)')]),
                    dict(ledtrad=p('Multiplicera basen med höjden och dela med 2.')))


def u_1_1051(g):
    har(g, r'Beräkna F då C = 25.')
    return sla_ihop(ers(g, _=[rub(SK, r'Sätt in \(C=25\) i \(F=1{,}8C+32\)')]),
                    dict(ledtrad=p(r'Räkna \(1{,}8\cdot25\) först och lägg sedan till 32.')))


def u_1_1052(g):
    har(g, r'Beräkna omkretsen då l = 7,5 m och b = 4 m.')
    return sla_ihop(ers(g, _=[rub(SK, r'Rektangelns omkrets: \(O=2l+2b\)')]),
                    dict(ledtrad=p('Rektangeln har två långsidor och två kortsidor.')))


def u_1_1053(g):
    har(g, r'En bil kör med farten 80 km/h i 2,5 h.')
    return sla_ihop(ers(g, _=[rub(SK, r'Sträcka är fart gånger tid: \(s=v\cdot t\)')]),
                    dict(ledtrad=p('Hur långt kör bilen på en timme? Och på två och en halv?')))


def u_1_1054(g):
    har(g, r'En cyklist cyklar 36 km på 1,5 h.')
    return enkel([
        li(r'Sätt in \(s=36\) och \(t=1{,}5\) i \(s=v\cdot t\)', mt(r'36=v\cdot1{,}5')),
        li(r'Dela båda leden med 1,5', mt(r'v=\frac{36}{1{,}5}=24\,\text{km/h}')),
    ], '24 km/h', r'Sätt in sträckan och tiden. Vilket tal gånger 1,5 blir 36?')


def u_1_1055(g):
    har(g, r'En resa kostade 230 kr. Hur lång var resan?')
    return enkel([
        li(r'Sätt in \(K=230\)', mt(r'50+15s=230')),
        li('Dra bort startavgiften från båda leden', mt(r'15s=180')),
        li('Dela båda leden med 15', mt(r's=12\,\text{km}')),
    ], '12 km', 'Hur mycket av priset är kvar när startavgiften är betald?')


def u_1_04(g):
    har(g, r'Hur stor är radien om omkretsen är 25 cm?')
    return enkel([
        li(r'Omkretsen: \(C=2\pi r\). Sätt in \(C=25\)', mt(r'25=2\pi r')),
        li(r'Dela båda leden med \(2\pi\)', mt(r'r=\frac{25}{2\pi}\approx3{,}98\,\text{cm}')),
        li('Avrunda och kontrollera', p(r'Radien är 4,0 cm. \(2\pi\cdot4{,}0\approx25{,}1\) cm, och skillnaden mot 25 cm beror '
                                        r'på avrundningen.')),
    ], '4,0 cm')


def u_1_168(g):
    har(g, r'Bestäm R när U = 12 V och I = 0,5 A.')
    return enkel([
        li(r'Ohms lag: \(U=IR\). Dela båda leden med \(I\)', mt(r'R=\frac UI')),
        li('Sätt in värdena', mt(r'R=\frac{12}{0{,}5}=24\,\Omega'), p(r'Kontroll: \(0{,}5\cdot24=12\) V.')),
    ], r'\(24\,\Omega\)')


def u_1_194(g):
    har(g, r'En maskin matar fram 150 m kabel på 6 minuter')
    return enkel([
        li(r'\(s=vt\): dela sträckan med tiden', mt(r'v=\frac st=\frac{150}{6}=25\,\text{m/min}')),
        li('Kontroll', mt(r'25\cdot6=150\,\text{m}')),
    ], '25 m/min')


def u_1_208(g):
    har(g, r'En apparat har effekten 750 W och används i 2 minuter.')
    return enkel([
        li('Formeln kräver tiden i sekunder', mt(r't=2\cdot60=120\,\text{s}')),
        li(r'Energi: \(E=Pt\)', mt(r'E=750\cdot120=90\,000\,\text{J}')),
    ], '90 000 J')


def u_1_444(g):
    har(g, r'Beräkna omkretsen av en cirkel med radien 6,5 cm.')
    return enkel([
        li(r'Omkrets: \(O=2\pi r\). Sätt in \(r=6{,}5\)', mt(r'O=2\pi\cdot6{,}5=13\pi')),
        li('Räkna ut med π-knappen och avrunda', mt(r'13\pi\approx40{,}84\approx40{,}8\,\text{cm}')),
    ], '40,8 cm')


def u_1_446(g):
    har(g, r'En bil har förbrukat 4,2 liter på 62 km. Beräkna \(F\) med en decimal.')
    t = g['t'].replace(r'Beräkna \(F\) med en decimal.', r'Beräkna \(F\).')
    assert t != g['t']
    return dict(enkel([
        li(r'Sätt in \(V=4{,}2\) och \(s=62\) i \(F=\dfrac{100V}{s}\)', mt(r'F=\frac{100\cdot4{,}2}{62}=\frac{420}{62}')),
        li('Räkna ut och avrunda', mt(r'\frac{420}{62}\approx6{,}77\approx6{,}8')),
    ], '6,8 liter per 100 km'), t=t, kgInstruktion='Svara med en decimal.')


def u_1_220(g):
    har(g, r'Temperaturen stiger från 10 °C till 25 °C.')
    return enkel([
        li('Ökningen i Celsiusgrader', mt(r'25-10=15')),
        li(r'Varje Celsiusgrad är 1,8 Fahrenheitgrader i \(F=1{,}8C+32\)', mt(r'1{,}8\cdot15=27'),
           p('Konstanten 32 försvinner när två temperaturer subtraheras.')),
        li('Kontroll', mt(r'F(25)-F(10)=77-50=27')),
    ], '27 Fahrenheitgrader')


def u_1_39(g):
    har(g, r'Temperaturen i en ugn beskrivs av formeln T = 208 − 0,7t')
    return enkel([
        li(r'Koefficienten \(-0{,}7\): temperaturen sjunker 0,7 °C per minut', mt(r'0{,}7\cdot10=7\,{}^\circ\text{C}')),
        li('Tio minuter senare', mt(r'187-7=180\,{}^\circ\text{C}'),
           p(r'Man kan också räkna ut \(t\): \(208-0{,}7t=187\) ger \(t=30\), och \(T(40)=180\).')),
    ], '180 °C')


def u_1_34(g):
    har(g, r'Bil A använder 18 liter på 240 km och bil B 14 liter på 200 km.')
    return enkel([
        li(r'Förbrukning per 100 km: \(c=\frac{100F}{s}\)', mt(r'c_A=\frac{100\cdot18}{240}=7{,}5'), mt(r'c_B=\frac{100\cdot14}{200}=7')),
        li('Skillnaden på 600 km, alltså 6 gånger 100 km', mt(r'(7{,}5-7)\cdot6=3\,\text{liter}')),
    ], '3 liter')


def u_1_169(g):
    har(g, r'En taxiresa kostar K = 49 + 18x kronor')
    return enkel([
        li('Priset får vara högst 265 kr', mt(r'49+18x\le265')),
        li('Dra bort startavgiften och dela med 18', mt(r'18x\le216'), mt(r'x\le12')),
    ], '12 km')


# Lös ut en storhet ur en formel.

def u_1_33(g):
    har(g, r'Omkretsen av en rektangel är P = 2l + 2b. Vilken formel ger bredden b?')
    return enkel([
        li(r'Subtrahera \(2l\) från båda leden', mt(r'P-2l=2b')),
        li('Dela båda leden med 2', mt(r'b=\frac{P-2l}{2}=\frac P2-l')),
    ], r'\(b=P/2-l\)')


def u_1_35(g):
    har(g, r'En triangel har arean 63 cm² och basen 9 cm.')
    return enkel([
        li(r'Sätt in i \(A=\frac{bh}{2}\)', mt(r'63=\frac{9h}{2}')),
        li('Multiplicera båda leden med 2 och dela med 9', mt(r'126=9h'), mt(r'h=14\,\text{cm}')),
        li('Kontroll', mt(r'\frac{9\cdot14}{2}=63\,\text{cm}^2')),
    ], '14 cm')


def u_1_104(g):
    har(g, r'En rektangel har omkretsen 34 cm och bredden 5 cm.')
    return enkel([
        li(r'Sätt in i \(P=2l+2b\)', mt(r'34=2l+2\cdot5=2l+10')),
        li('Dra bort 10 och dela med 2', mt(r'2l=24'), mt(r'l=12\,\text{cm}')),
        li('Kontroll', mt(r'2\cdot12+2\cdot5=34\,\text{cm}')),
    ], '12 cm')


def u_1_174(g):
    har(g, r'Formeln \(A=\frac{bh}{2}\) beskriver arean av en triangel.')
    return enkel([
        li('Multiplicera båda leden med 2', mt(r'2A=bh')),
        li(r'Lös ut \(h\) och \(b\) genom att dela med den andra', mt(r'h=\frac{2A}{b}'), mt(r'b=\frac{2A}{h}')),
        li(r'Sätt in \(A=30\) och \(b=12\)', mt(r'h=\frac{2\cdot30}{12}=5\,\text{cm}')),
    ], r'a) \(h=\frac{2A}{b}\) b) \(b=\frac{2A}{h}\) c) 5 cm')


def u_1_438(g):
    har(g, r'Lös ut höjden h och visa dina steg.')
    return enkel([
        li('Multiplicera båda leden med 2', mt(r'2A=(a+b)h')),
        li(r'Dela båda leden med hela summan \(a+b\)', mt(r'h=\frac{2A}{a+b}'),
           p(r'Baserna är positiva, så \(a+b\gt0\) och divisionen är tillåten.')),
    ], r'\(h=\frac{2A}{a+b}\)')


def u_1_442(g):
    har(g, r'Arean av en parallelltrapets är \(A=(a+b)h/2\).')
    return enkel([
        li(r'Multiplicera med 2 och dela med \(h\)', mt(r'\frac{2A}{h}=a+b')),
        li(r'Dra bort \(b\)', mt(r'a=\frac{2A}{h}-b')),
        li(r'När är \(a\gt0\)?', mt(r'\frac{2A}{h}\gt b\ \Leftrightarrow\ 2A\gt bh'),
           p(r'Om \(2A=bh\) blir \(a=0\), och figuren är en triangel i stället för en parallelltrapets. Om \(2A\lt bh\) blir '
             r'\(a\) negativ, vilket är omöjligt.')),
    ], r'\(a=\frac{2A}{h}-b\), positiv när \(2A\gt bh\).')


def u_1_171(g):
    har(g, r'Lös ut den andra sidan b ur P = 2a + 2b.')
    return enkel([
        li(r'Subtrahera \(2a\) och dela med 2', mt(r'b=\frac P2-a')),
        li(r'Villkor: \(b\gt0\)', mt(r'\frac P2-a\gt0\ \Leftrightarrow\ P\gt2a'),
           p(r'Tillsammans med \(a\gt0\) ger det två positiva sidor med omkretsen \(P\).')),
    ], r'\(b=\frac P2-a\), med villkoret \(P\gt2a\).')


def u_1_101(g):
    har(g, r'Vid vilken temperatur visar de båda skalorna samma tal?')
    return enkel([
        li(r'Samma tal betyder \(F=C\)', mt(r'C=1{,}8C+32')),
        li(r'Samla \(C\) i ena ledet', mt(r'-0{,}8C=32'), mt(r'C=-40')),
        li(r'Kontroll: sätt in \(C=-40\) i \(F=1{,}8C+32\)', mt(r'F=1{,}8\cdot(-40)+32'), mt(r'F=-72+32=-40')),
    ], r'\(-40\) grader')


def u_1_170(g):
    har(g, r'Arean är oförändrad när längden fördubblas.')
    return enkel([
        li(r'Produkten \(lw\) ska vara lika stor', mt(r'2l\cdot w_{\text{ny}}=l\cdot w')),
        li(r'Dela båda leden med \(2l\)', mt(r'w_{\text{ny}}=\frac w2')),
    ], 'Den halveras.')


def u_1_98(g):
    har(g, r'Vilken enhet ska t ha för att s ska få enheten meter?')
    return enkel([
        li('Enheterna i formeln multipliceras', mt(r'\frac{\text{m}}{\text{s}}\cdot\text{s}=\text{m}'),
           p('Sekunderna tar ut varandra. Tid i minuter måste först räknas om till sekunder.')),
    ], 'sekunder')


def u_1_209(g):
    har(g, r'Kalle skriver b = A − l.')
    return enkel([
        li('Välj en rektangel och räkna ut arean', mt(r'l=4,\ b=3\ \Rightarrow\ A=4\cdot3=12')),
        li('Pröva Kalles formel', mt(r'b=12-4=8'), p(r'Formeln ger 8 men bredden är 3. Rätt omskrivning är \(b=\frac Al\).')),
    ], 'l = 4 och b = 3 ger A = 12, men 12 − 4 = 8.')


# Flera steg och resonemang.

def u_1_32(g):
    har(g, r'För en viss trapets gäller dessutom \(b=a+4\).')
    return enkel([
        li(r'Sätt in \(b=a+4\), \(A=96\) och \(h=8\) i \(A=\frac{(a+b)h}{2}\)', mt(r'96=\frac{(2a+4)\cdot8}{2}=8a+16')),
        li(r'Lös ut \(a\) och räkna ut \(b\)', mt(r'8a=80\ \Rightarrow\ a=10\,\text{cm}'), mt(r'b=10+4=14\,\text{cm}')),
        li('Höjden ökas med 25 %', mt(r'h=1{,}25\cdot8=10\,\text{cm}'), mt(r'A=\frac{(10+14)\cdot10}{2}=120\,\text{cm}^2')),
    ], r'a) \(a=10\) cm och \(b=14\) cm b) 120 cm²')


def u_1_97(g):
    har(g, r'För en viss familj av trianglar gäller både')
    return enkel([
        li(r'Sätt in \(b=3h\) i \(A=\frac{bh}{2}\)', mt(r'A=\frac{3h^2}{2}')),
        li(r'Lös ut \(h\). Höjden är positiv, så den positiva roten väljs', mt(r'h^2=\frac{2A}{3}'), mt(r'h=\sqrt{\frac{2A}{3}}')),
        li('Arean multipliceras med 1,44', mt(r'\sqrt{1{,}44}=1{,}2'), p('Höjden ökar med 20 %.')),
        li('Varför inte 44 %?', p(r'Basen är \(3h\), så den ökar också med 20 %. Arean ändras då med \(1{,}2\cdot1{,}2=1{,}44\).')),
    ], r'a) \(h=\sqrt{\frac{2A}{3}}\) b) 20 % c) Både basen och höjden ökar med 20 %.')


def u_1_99(g):
    har(g, r'Den andra konens radie är 20 % större än den förstas.')
    return enkel([
        li(r'Samma volym: \(\frac{\pi}{3}\) förkortas bort', mt(r'r^2h_1=(1{,}2r)^2h_2=1{,}44r^2h_2')),
        li('Förhållandet mellan höjderna', mt(r'\frac{h_2}{h_1}=\frac{1}{1{,}44}=\frac{25}{36}\approx0{,}694')),
        li('Minskningen i procent', mt(r'\left(1-\frac{25}{36}\right)\cdot100\approx30{,}6\,\%')),
    ], '30,6 %')


def u_1_173(g):
    har(g, r'Två modeller för en lämplig cykelstorlek är')
    return enkel([
        li(r'Sätt in \(x=68\)', mt(r'68-20=48'), mt(r'0{,}65\cdot68=44{,}2')),
        li('Samma värde', mt(r'x-20=0{,}65x'), mt(r'0{,}35x=20\ \Rightarrow\ x=\frac{400}{7}\approx57{,}1')),
        li('Skillnaden mellan modellerna', mt(r'(x-20)-0{,}65x=0{,}35x-20'),
           p(r'Skillnaden är positiv när \(x\gt\frac{400}{7}\), så \(y=x-20\) ger störst värde där.')),
    ], r'a) 48 cm och 44,2 cm b) \(x\approx57{,}1\) cm c) \(y=x-20\)')


def u_1_193(g):
    har(g, r'Två formler är \(Q=mv\)')
    return enkel([
        li(r'Lös ut \(m\) ur \(Q=mv\)', mt(r'm=\frac Qv')),
        li(r'Sätt in i \(E=\frac12mv^2\)', mt(r'E=\frac12\cdot\frac Qv\cdot v^2=\frac{Qv}{2}'), mt(r'v=\frac{2E}{Q}')),
        li(r'Sätt in \(v\) i \(m=\frac Qv\)', mt(r'm=\frac{Q}{\frac{2E}{Q}}=\frac{Q^2}{2E}'),
           p(r'\(m\) och \(v\) är positiva, så även \(E\) och \(Q\) är det och divisionerna är tillåtna.')),
    ], r'\(v=\frac{2E}{Q}\) och \(m=\frac{Q^2}{2E}\)')


def u_1_215(g):
    har(g, r'En resa består av två lika långa sträckor, vardera s km.')
    return enkel([
        li(r'Tid för varje del: \(t=\frac sv\)', mt(r't_1=\frac sv'), mt(r't_2=\frac{s}{2v}')),
        li('Total sträcka och total tid', mt(r'2s'), mt(r'\frac sv+\frac{s}{2v}=\frac{3s}{2v}')),
        li('Medelfart är total sträcka genom total tid', mt(r'\frac{2s}{\frac{3s}{2v}}=\frac{4v}{3}')),
        li(r'Varför inte \(\frac{3v}{2}\)?', p('Den långsamma delen tar dubbelt så lång tid. Mer av tiden går med den lägre '
                                               'farten, så medelfarten blir lägre än medelvärdet av farterna.')),
    ], r'Medelfarten är \(\frac{4v}{3}\).')


# Delkort med samma ledtråd får egna.

def u_1_103(g):
    har(g, r'En cylinder har volymen \(V=\pi r^2h\).')
    byt = [(r'\,\mathrm{cm}\approx9{,}94718', r'\,\mathrm{cm}' + RAD + r'h\approx9{,}94718'),
           (r'{\pi r^2h}=1{,}25^2', r'{\pi r^2h}' + RAD + r'\frac{V_\mathrm{ny}}{V_\mathrm{gammal}}=1{,}25^2')]
    nya = []
    for d in g['spelDelar']:
        t = d['s']
        for a, b in byt:
            t = t.replace(a, b)
        nya.append(t)
    assert sum(x != d['s'] for x, d in zip(nya, g['spelDelar'])) == 2
    out = lt_delar(g)
    out['s'] = delad(nya)
    out['delar'] = [dict(d0, s=x) for d0, x in zip(out['delar'], nya)] if out.get('delar') else [dict(s=x) for x in nya]
    return out


def u_1_1668(g):
    har(g, r'Formeln \(P=2l+2b\) är given.')
    return lt_delar(g, a=r'Räkna \(2\cdot7\) och \(2\cdot4\) först och lägg ihop.',
                    b=r'Sätt in \(P=30\) och \(l=9\). Vad är kvar för \(2b\)?')


def u_1_1669(g):
    har(g, r'Formeln \(A=\frac{bh}{2}\) är given.')
    return lt_delar(g, a=r'Multiplicera 8 med 5 och dela med 2.',
                    b=r'Sätt in \(A=36\) och \(b=9\). Multiplicera sedan båda leden med 2.')


def u_1_1670(g):
    har(g, r'Formeln \(s=vt\) är given.')
    return lt_delar(g, a=r'Sträckan är fart gånger tid.')


def u_1_1671(g):
    har(g, r'Formeln \(K=45+12n\) är given.')
    return lt_delar(g, a=r'Räkna \(12\cdot6\) först och lägg sedan till 45.')


def u_1_1672(g):
    har(g, r'Formeln \(F=1{,}8C+32\) är given. Beräkna \(F\) då \(C=25\).')
    return dict(ledtrad=p(r'Multiplicera 25 med 1,8. Lägg sedan till 32.'))


def u_1_1674(g):
    har(g, r'Formeln \(V=lbh\) är given.')
    return lt_delar(g, a=r'Volymen är längd gånger bredd gånger höjd.',
                    b=r'Sätt in \(V=120\), \(l=5\) och \(b=4\). Vad är \(5\cdot4\), och hur många gånger går det i 120?',
                    c=r'Sätt in \(V=90\), \(l=6\) och \(h=2{,}5\). Räkna \(6\cdot2{,}5\) först.')


# Rader med \qquad delas, så att de får plats på mobilen.
RAD = r'\]</div><div class="facit-matte">\['


def _rader(s):
    for m in re.finditer(r'\\qquad', s):
        fore = s[:m.start()]
        assert fore.rfind(r'\[') > fore.rfind(r'\]'), 'qquad utanför display-matematik'
    return re.sub(r',?\\qquad\s*', lambda _: RAD, s)


def _form(g):
    if not g.get('spelDelar'):
        return dict(s=_rader(g['s']))
    nya = [_rader(d['s']) for d in g['spelDelar']]
    return dict(s=delad(nya), delar=[dict(s=n) for n in nya])


def u_1_36(g):
    har(g, r'920')
    return _form(g)


def u_1_105(g):
    har(g, r'dubbelt så')
    return _form(g)


def u_1_175(g):
    har(g, r'60')
    return _form(g)


def u_1_1827(g):
    har(g, r'Vilken medelfart har han på hela resan?')
    d = _form(g)
    gammal, ny = 'eftersom han kör längre tid', 'eftersom teknikern kör längre tid'
    assert gammal in d['delar'][1]['s']
    d['delar'][1]['s'] = d['delar'][1]['s'].replace(gammal, ny)
    d['s'] = d['s'].replace(gammal, ny)
    d['t'] = g['t'].replace('har han på', 'har teknikern på')
    d['delar'][1]['t'] = g['spelDelar'][1]['t'].replace('har han på', 'har teknikern på')
    assert d['t'] != g['t'] and d['delar'][1]['t'] != g['spelDelar'][1]['t']
    return d


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
