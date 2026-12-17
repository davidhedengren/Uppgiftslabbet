r"""Fy1: elva facit utan formel i någon rubrik (2026-12-17).

tools/fysik1-rorelse-facit-2026-11-04.test.js kräver att facit i de färdiga områdena följer agent/FACITMALL.md:
minst en rubrik med formel, beräkningen i facit-matte och en svarsrad ”Svar:”. Elva kort, de flesta tillagda efter
testet, hade bara ordrubriker (”Medelacceleration”, ”Tiden”) och räkningar i löptext, och fem saknade kolon efter
Svar. Facit skrivs om för hand med samma lösningsgång och samma svar.

Dessutom:
- 3.906: ”ungefär 640 m” (förbjudet ord) och en summa som hoppade direkt till 640. Nu 637,5 m ≈ 640 m, ”cirka”.
- 5.835: frågan nämnde ”båda fallen” innan det andra fallet var beskrivet. Meningarna har bytt plats.
- 5.272: facit avrundar nedåt till 402 kg (lasten får inte överskrida effektgränsen), men rättSvar var 402,2258 med
  tolerans 0. rättSvar är nu 402 med toleransen 0,3, så både 402 och 402,2 godtas.
- 5.117 a/b: varje delkort är ett enda fall men började med ”Jämför två fall.” Meningen står kvar bara i helkortet,
  inte i spelIntro eller delkorten.

  python -X utf8 tools/fy1-facitrubriker-2026-12-17.py [--skriv]
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def R(rubrik, *inne):
    return '<li><p class="facit-rubrik">' + rubrik + '</p>' + ''.join(inne) + '</li>'


def M(tex):
    return '<div class="facit-matte">\\[' + tex + '\\]</div>'


def P(text):
    return '<p>' + text + '</p>'


def F(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg)
            + '</ol><p class="facit-svar"><strong>Svar:</strong> ' + svar + '</p></div>')


NYTT = {
    '3.750': F([
        R(r'Hastighetsändring: \(\Delta v=v_2-v_1\)',
          P(r'Räkna åt höger som positiv riktning. Då är \(v_1=+2{,}4\) m/s och \(v_2=-0{,}8\) m/s.'),
          M(r'\Delta v=-0{,}8-2{,}4=-3{,}2\ \text{m/s}')),
        R(r'Medelacceleration: \(a=\dfrac{\Delta v}{\Delta t}\)',
          M(r'a=\frac{-3{,}2}{2{,}0}=-1{,}6\ \text{m/s}^2'),
          P('Minustecknet betyder att medelaccelerationen är riktad åt vänster.'))],
        r'\(-1{,}6\ \text{m/s}^2\), riktad åt vänster.'),
    '3.751': F([
        R(r'Hastighetsändringen under accelerationen: \(\Delta v=a\cdot t\)',
          M(r'\Delta v=1{,}2\cdot4{,}0=4{,}8\ \text{m/s}'),
          P('Under den jämna farten ändras hastigheten inte mer.')),
        R(r'Hela tiden ur medelaccelerationen: \(t=\dfrac{\Delta v}{a_{\text{medel}}}\)',
          M(r't=\frac{4{,}8}{0{,}40}=12\ \text{s}')),
        R('Tiden med jämn fart', M(r'12-4{,}0=8{,}0\ \text{s}'))],
        'Hon åkte med jämn fart i 8,0 s.'),
    '3.752': F([
        R(r'Hastigheten när bromsningen börjar: \(v=a\cdot t\)',
          M(r'v=0{,}80\cdot2{,}5=2{,}0\ \text{m/s}'),
          P('Hissen startar från vila, så hastigheten är 2,0 m/s uppåt.')),
        R(r'Accelerationen under bromsningen: \(a=\dfrac{v_2-v_1}{\Delta t}\)',
          M(r'a=\frac{0{,}50-2{,}0}{1{,}5}=-1{,}0\ \text{m/s}^2'),
          P('Med uppåt som positiv riktning betyder minustecknet att accelerationen är riktad nedåt, fast hissen fortfarande rör sig uppåt.'))],
        r'\(-1{,}0\ \text{m/s}^2\), det vill säga 1,0 m/s² riktad nedåt.'),
    '3.904': F([
        R(r'Den högsta farten: \(v_{\max}=14\) m/s',
          P('Grafen ligger högst, på 14 m/s, mellan 30 s och 50 s.')),
        R(r'Tiden: \(\Delta t=t_2-t_1\)', M(r'\Delta t=50\ \text{s}-30\ \text{s}=20\ \text{s}'))],
        'Hästen håller sin högsta fart i 20 s.'),
    '3.906': F([
        R(r'Sträckan är arean under grafen till \(v(t)\)',
          P('Dela ytan i tre delar: en triangel, en rektangel och en triangel.')),
        R(r'Arean av varje del: \(s=v\cdot t\) för rektangeln och \(s=\dfrac{v\cdot t}{2}\) för trianglarna',
          M(r's_1=\dfrac{10\ \text{s}\cdot15\ \text{m/s}}{2}=75\ \text{m}'),
          M(r's_2=30\ \text{s}\cdot15\ \text{m/s}=450\ \text{m}'),
          M(r's_3=\dfrac{15\ \text{s}\cdot15\ \text{m/s}}{2}=112{,}5\ \text{m}')),
        R(r'Lägg ihop: \(s=s_1+s_2+s_3\)', M(r's=75+450+112{,}5=637{,}5\ \text{m}\approx640\ \text{m}'))],
        'Det är cirka 640 m mellan stationerna.'),
    '4.1211': F([
        R(r'Hookes lag: förlängningen är proportionell mot kraften, \(F=k\cdot\Delta x\)',
          P('När kraften ökar med 2,0 N ökar längden med 4,0 cm.'),
          M(r'k=\frac{2{,}0\ \text{N}}{4{,}0\ \text{cm}}=0{,}50\ \text{N/cm}')),
        R(r'Förlängningen vid 1,5 N: \(\Delta x=\dfrac{F}{k}\)', M(r'\Delta x=\frac{1{,}5}{0{,}50}=3{,}0\ \text{cm}')),
        R(r'Längden utan last: \(L_0=L-\Delta x\)', M(r'L_0=14{,}0-3{,}0=11{,}0\ \text{cm}'))],
        'Fjädern är 11,0 cm lång utan last.'),
    '4.1212': F([
        R(r'Samma kraft i båda fjädrarna: \(\Delta x=\dfrac{F}{k}\)',
          P('I seriekopplingen är dragkraften lika stor i båda fjädrarna. Den styvare fjädern har dubbelt så stor fjäderkonstant och sträcks därför hälften så mycket.')),
        R('Dela upp den totala förlängningen',
          P(r'Låt den styvare fjädern sträckas \(x\) cm. Då sträcks den mjukare \(2x\) cm.'),
          M(r'x+2x=9{,}0\quad\Rightarrow\quad x=3{,}0\ \text{cm}'))],
        'Den styvare fjädern har förlängts 3,0 cm.'),
    '4.1213': F([
        R(r'Korrigera för nollpunkten: \(\Delta F=2{,}8-0{,}40\)', M(r'\Delta F=2{,}4\ \text{N}')),
        R(r'Förlängningen: \(\Delta x=\dfrac{\Delta F}{0{,}60\ \text{N/cm}}\)', M(r'\Delta x=\frac{2{,}4}{0{,}60}=4{,}0\ \text{cm}'))],
        'Fjädern har dragits ut 4,0 cm.'),
    '4.1214': F([
        R(r'Kraftändringen i varje fjäder: \(\Delta F=k\cdot x\)',
          P(r'I jämviktsläget tar fjädrarnas krafter ut varandra. När vagnen flyttas \(x\) meter åt höger ökar den vänstra fjäderns kraft åt vänster med \(24x\) N, och den högra fjäderns kraft åt höger minskar med \(36x\) N. Båda ändringarna ger en kraft åt vänster.')),
        R(r'Jämvikt med din kraft: \((24+36)\cdot x=1{,}8\)', M(r'x=\frac{1{,}8}{60}=0{,}030\ \text{m}=3{,}0\ \text{cm}'))],
        'Vagnen har flyttats 3,0 cm.'),
    '4.1377': F([
        R(r'Newtons tredje lag: \(F_{\text{sten på jord}}=F_{\text{jord på sten}}\)',
          P('Jorden drar i stenen och stenen drar i jorden. Det är samma växelverkan, så krafterna är lika stora och motsatt riktade.')),
        R(r'Varför märks bara stenens rörelse? \(a=\dfrac{F}{m}\)',
          P('Kraften 15 N ger stenen en stor acceleration, men jordens massa är så stor att jordens acceleration blir omärkligt liten.'))],
        'Stenen drar i jorden med kraften 15 N.'),
    '5.835': F([
        R(r'Bromsarbetet tar bort rörelseenergin: \(F\cdot s=\dfrac{mv^2}{2}\)',
          P(r'Med samma bromskraft \(F\) är bromssträckan proportionell mot \(v^2\).')),
        R(r'Dubbel fart: \(v^2\) blir fyra gånger så stort',
          P('Då blir bromssträckan fyra gånger så lång.'),
          M(r's=4\cdot14\ \text{m}=56\ \text{m}'))],
        'Bromssträckan blir 56 m.'),
}
T_5835 = ('<p>En bil som kör i 50 km/h har bromssträckan 14 m. Bromskraften är lika stor i båda fallen.</p>'
          '<p>Hur lång blir bromssträckan om bilen kör i 100 km/h?</p>',
          '<p>En bil som kör i 50 km/h har bromssträckan 14 m.</p>'
          '<p>Hur lång blir bromssträckan om bilen kör i 100 km/h? Bromskraften är lika stor i båda fallen.</p>')


def main():
    k = Kortbyte('fy1')
    for uid, s in NYTT.items():
        q = k.kopia(uid)
        assert not q.get('spelDelar'), uid
        q['s'] = s
        if uid == '5.835' and q['t'] == T_5835[0]:
            q['t'] = T_5835[1]
        k.byt(q)
    q = k.kopia('5.272')
    assert abs(q['rättSvar'] - 402.2258) < 1e-3 and q['tolerans'] == 0
    q['rättSvar'] = 402
    q['tolerans'] = 0.3
    k.byt(q)
    q = k.kopia('5.117')
    q['spelIntro'] = q['spelIntro'].replace(' Jämför två fall.</p>', '</p>')
    for d in q['spelDelar']:
        d['t'] = d['t'].replace(' Jämför två fall.</p>', '</p>')
        assert 'Jämför' not in d['t']
    k.byt(q)
    k.spara('--skriv' in sys.argv)


main()

