r"""Kvalitetslyftet omgång 305: samma sak som omgång 304 men i fysiken. I drygt 60 delar byggde facit på ett tal från en
tidigare del utan att visa uträkningen. Kunskapsgymmet visar en del i taget, så nu står den med i varje del.

    python -X utf8 tools/delens-facit-star-sjalvt-fysik-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

M = '<div class="facit-matte">'


def fore(rad, text, formel=''):
    """Lägg en mening, och kanske en formel, före det formelblock som börjar med rad."""
    return (M + rad, f'<p>{text}</p>' + (M + formel + '</div>' if formel else '') + M + rad)


OSCAR = r'\(0{,}35\cdot120\cdot9{,}82\approx412{,}4\) N'
RADER = {
    'fy1': {
        '3.3': [('Dela hela tiden med antalet kilometer. 178 s', r'Tiden är \(2\cdot3600+5\cdot60=7500\) s. Dela den med antalet kilometer. 178 s')],
        '3.231': [fore(r'\[s=35\cdot24=840', r'Farten är \(\dfrac{126}{3{,}6}=35\) m/s.')],
        '3.62': [fore(r'\[\begin{aligned}&s_A=\frac{19{,}44+25{,}00}{2}', r'Farterna är \(\dfrac{70}{3{,}6}\approx19{,}44\) m/s och \(\dfrac{90}{3{,}6}=25{,}00\) m/s.')],
        '3.120': [fore(r'\[\frac{16{,}33}{9{,}82}', r'Accelerationens storlek är \(\dfrac{55-6{,}0}{3{,}0}\approx16{,}33\) m/s².')],
        '3.239': [fore(r'\[t=\frac{12{,}0-18\cdot0{,}25}{18+24}', 'A har cyklat i 15 min = 0,25 h när B startar.')],
        '3.373': [(r'&v_0=12{,}5\ \mathrm{m/s}\\&v\approx20{,}83', r'&v_0=\frac{45}{3{,}6}=12{,}5\ \mathrm{m/s}\\&v=\frac{75}{3{,}6}\approx20{,}83')],
        '3.377': [(r'&v_0\approx69{,}4444\ \mathrm{m/s}\\&v=0', r'&v_0=\frac{250}{3{,}6}\approx69{,}4444\ \mathrm{m/s}\\&v=0')],
        '4.3': [fore(r'\[F_{\text{res}}=90-49{,}1', r'Tyngdkraften är \(5000\cdot9{,}82=49\,100\) N, alltså 49,1 kN.')],
        '4.63': [fore(r'\[x=\frac{29{,}46}{600}', r'Klossens tyngdkraft är \(3{,}0\cdot9{,}82=29{,}46\) N.')],
        '4.73': [fore(r'\[k=\frac{0{,}500\cdot9{,}82}{0{,}06}\approx81{,}83', r'Med 500 g är förlängningen \(26-20=6\) cm, alltså 0,06 m.')],
        '4.85': [fore(r'\[\frac{666{,}67}{9{,}82}', r'Diagrammet ger accelerationen \(\dfrac{0{,}8}{1{,}2\cdot10^{-3}}\approx666{,}67\) m/s².'),
                 fore(r'\[F=4{,}5\cdot10^{-7}\cdot666{,}67', r'Enligt diagrammet är accelerationen \(\dfrac{0{,}8}{1{,}2\cdot10^{-3}}\approx666{,}67\) m/s².')],
        '4.93': [fore(r'\[t=\frac{900}{1{,}8\cdot10^{-4}}', r'Accelerationen är \(\dfrac{0{,}090}{500}=1{,}8\cdot10^{-4}\) m/s².')],
        '4.166': [fore(r'\[\mu=\frac{19\cdot0{,}15}{19\cdot9{,}82}', r'Accelerationens storlek är \(\dfrac{2{,}4-1{,}2}{8{,}0}=0{,}15\) m/s².')],
        '4.181': [('<p>Båda fjädrarna dras ut med samma kraft.</p>' + M + r'\[x=\frac{4{,}91}{30}+', r'<p>Båda fjädrarna dras ut med samma kraft, \(0{,}50\cdot9{,}82=4{,}91\) N.</p>' + M + r'\[x=\frac{4{,}91}{30}+')],
        '4.206': [(r'<p>De två handkrafterna är lika stora.</p>' + M + r'\[\begin{aligned}&2F=638{,}3', r'<p>De två handkrafterna är lika stora. Tyngdkraften är \(65\cdot9{,}82=638{,}3\) N.</p>' + M + r'\[\begin{aligned}&2F=638{,}3')],
        '4.214': [fore(r'\[k=\frac{0{,}40\cdot9{,}82}{0{,}065}', r'Med 0,40 kg är förlängningen \(24{,}5-18{,}0=6{,}5\) cm, alltså 0,065 m.')],
        '4.273': [fore(r'\[F=2{,}444\cdot1{,}62', r'På jorden är fjäderkraften \(400\cdot0{,}060=24{,}0\) N. Påsens massa är därför \(\dfrac{24{,}0}{9{,}82}\approx2{,}444\) kg.')],
        '4.298': [fore(r'\[a=\frac{52-39{,}28}{4{,}0}', r'Tyngdkraften är \(4{,}0\cdot9{,}82=39{,}28\) N.')],
        '4.527': [('<p>Oscars kraft tar ut friktionen.</p>', f'<p>Friktionen är {OSCAR}. Oscars kraft är lika stor och tar ut den.</p>'),
                  fore(r'\[540-412{,}4\approx128', f'Oscars kraft och den största möjliga friktionen är båda {OSCAR}.')],
        '4.545': [('Normalkraften är därför större än tyngdkraften.', r'Normalkraften är därför större än tyngdkraften, som är \(25{,}0\cdot9{,}82=245{,}5\) N.'),
                  ('Normalkraften är därför mindre än tyngdkraften.', r'Normalkraften är därför mindre än tyngdkraften, som är \(25{,}0\cdot9{,}82=245{,}5\) N.')],
        '4.547': [fore(r'\[\mu=\frac{62{,}23}{199{,}71}', r'Vid konstant fart är friktionen \(88\cos45^\circ\approx62{,}23\) N och normalkraften \(14{,}0\cdot9{,}82+88\sin45^\circ\approx199{,}71\) N.')],
        '4.567': [(r'&F_1=3{,}93\ \mathrm N', r'&F_1=0{,}40\cdot1{,}0\cdot9{,}82\approx3{,}93\ \mathrm N')],
        '4.569': [fore(r'\[a=\frac{294{,}6-274{,}96}{100}', r'Hinkens tyngdkraft är \(30\cdot9{,}82=294{,}6\) N och friktionen på lådan \(0{,}40\cdot70\cdot9{,}82\approx274{,}96\) N.')],
        '4.619': [fore(r'\[t_1=\sqrt{\frac{2\cdot8{,}0}{4{,}91}}', r'Accelerationen i backen är \(9{,}82\sin30^\circ=4{,}91\) m/s².'),
                  (r'\(v_0=\sqrt{78{,}56}\approx8{,}86', r'\(v_0=4{,}91\cdot1{,}805\approx8{,}86')],
        '4.656': [fore(r'\[\begin{aligned}&s=\frac{4{,}209\cdot0{,}50^2}{2}', r'Accelerationen är \(\dfrac{(5{,}0-2{,}0)\cdot9{,}82}{7{,}0}\approx4{,}209\) m/s².')],
        '4.659': [fore(r'\[F_s=2{,}0(9{,}82+2{,}209)', r'Accelerationen är \(\dfrac{(5{,}0-2{,}0)\cdot9{,}82-2\cdot7{,}0}{7{,}0}\approx2{,}209\) m/s².'),
                  ('<p>Beräkna farten när A landar:</p>', '<p>Accelerationen innan A landar:</p>' + M + r'\[a=\frac{(5{,}0-2{,}0)\cdot9{,}82-2\cdot7{,}0}{7{,}0}\approx2{,}209\ \mathrm{m/s^2}\]</div><p>Farten när A landar:</p>')],
        '4.662': [('<p>Räkna ut fart och sträcka efter 2,00 s.</p>', '<p>Accelerationen innan snöret går av:</p>' + M
                   + r'\[a=\frac{4{,}00\cdot9{,}82-3{,}00\cdot9{,}82\sin37{,}0^\circ-10{,}5}{7{,}00}\approx1{,}579\ \mathrm{m/s^2}\]</div><p>Fart och sträcka efter 2,00 s:</p>')],
        '4.665': [fore(r'\[K=10\,000\cdot0{,}05+', r'Accelerationen är \(\dfrac{40^2}{2\cdot16\,000}=0{,}05\) m/s².'),
                  fore(r'\[K=200\,000\cdot0{,}05+', r'Accelerationen är \(\dfrac{40^2}{2\cdot16\,000}=0{,}05\) m/s².')],
        '4.667': [('<p>Beräkna farten när snöret går av:</p>', '<p>Accelerationen innan snöret går av:</p>' + M
                   + r'\[a=\frac{5{,}0\cdot9{,}82-0{,}20\cdot7{,}5\cdot9{,}82}{12{,}5}\approx2{,}75\ \mathrm{m/s^2}\]</div><p>Farten när snöret går av:</p>')],
        '5.216': [('<p>På väg ner blir', r'<p>På väg upp var luftmotståndets arbete \(\dfrac{2{,}0\cdot20^2}{2}-294{,}6=105{,}4\) J, där 294,6 J är \(mgh\). '
                   r'Kraften är alltså \(\dfrac{105{,}4}{15}\approx7{,}027\) N. På väg ner blir')],
        '5.228': [fore(r'\[t=\frac{25}{0{,}2946}', r'Friktionen är den enda vågräta kraften, så accelerationens storlek är \(0{,}030\cdot9{,}82=0{,}2946\) m/s².')],
        '5.239': [fore(r'\[W=223\,860+', r'Rörelseenergin ökar med \(\dfrac{1230(20^2-6{,}0^2)}{2}=223\,860\) J. Med \(\sin\theta\approx0{,}2195\) kommer bilen \(615\cdot0{,}2195\approx135\) m högre upp, så lägesenergin ökar med '
                       r'\(1230\cdot9{,}82\cdot135=1\,630\,611\) J. Motkrafternas arbete är \(400\cdot615=246\,000\) J.')],
        '6.490': [fore(r'\[m_\text{vatten}=1\,025\cdot0{,}360', r'Hela blocket har volymen \(2{,}00\cdot2{,}00\cdot0{,}0900=0{,}360\) m³.'),
                  ('<p>Blockets massa är', r'<p>Med mannen på är \(2{,}00\cdot2{,}00\cdot0{,}024=0{,}096\) m³ under vattnet. Blockets massa är')],
        '3.77': [('<p>Dubbel startfart ger', r'<p>Från 25 m/s är bromssträckan \(\dfrac{25^2}{2\cdot5}=62{,}5\) m. Dubbel startfart ger')],
        '4.35': [(r'\[a=\frac{4900}{1400}', r'\[a=\frac{3500\cdot1{,}4}{1400}')],
        '4.241': [fore(r'\[F=2F_s=2\cdot343{,}7', r'Spännkraften i vajern är lika stor som magasinets tyngdkraft, \(35\cdot9{,}82=343{,}7\) N.')],
        '4.535': [fore(r'\[s_1=\frac{13{,}34', r'Med raketen är accelerationen \(\dfrac{39\,600-790}{2910}\approx13{,}34\) m/s².'),
                  fore(r'\[s_2=\frac{40{,}01^2}', r'När raketen stängs av är farten \(\dfrac{38\,810}{2910}\cdot3{,}00\approx40{,}01\) m/s. '
                       r'Friktionen ger sedan retardationen \(\dfrac{790}{2910}\approx0{,}27148\) m/s².')],
        '4.566': [(M + r'\[F_{s2}=0{,}300(2{,}0+1{,}964)+1{,}784', r'<p>Kraften i snöret mellan lådorna är \(F_{s1}=0{,}450(2{,}0+0{,}20\cdot9{,}82)\approx1{,}784\) N.</p>'
                   + M + r'\[F_{s2}=0{,}300(2{,}0+0{,}20\cdot9{,}82)+1{,}784')],
        '4.577': [(r'\[F=0{,}15\cdot450=', r'\[F=0{,}15\cdot(250+200)=')],
        '4.614': [fore(r'\[v=\sqrt{2\cdot3{,}89\cdot2{,}108}', r'På vägen upp var retardationen \(9{,}82(\sin30^\circ+0{,}12\cos30^\circ)\approx5{,}93\) m/s². '
                       r'Sträckan är därför \(\dfrac{5{,}0^2}{2\cdot5{,}93}\approx2{,}108\) m.')],
        '5.511': [fore(r'\[s=\frac{164\cdot10^6}', r'Rörelseenergin ökar med \(\dfrac{68\,000\cdot69{,}44^2}{2}\approx164\cdot10^6\) J, där 69,44 m/s är 250 km/h.')],
        '5.575': [('riktade bakåt.</p>' + M + r'\[F\approx16{,}88', r'riktade bakåt. Komposanten är \(60\cdot9{,}82\sin4{,}0^\circ\approx41{,}10\) N.</p>' + M + r'\[F\approx16{,}88')],
        '5.583': [fore(r'\[F=950\cdot0{,}18333', r'Tyngdkraftens komposant längs rälsen är \(950\cdot9{,}82\sin30^\circ=4664{,}5\) N.')],
        '5.599': [fore(r'\[t=\frac{10\,000}{22{,}22}', r'Farten är \(\dfrac{80}{3{,}6}\approx22{,}22\) m/s.')],
        '5.638': [fore(r'\[\begin{aligned}&E_A=\frac{0{,}60\cdot2{,}507^2}{2}', r'Kloss A startar med farten \(\sqrt{2\cdot0{,}20\cdot9{,}82\cdot1{,}6}\approx2{,}507\) m/s '
                       r'och kloss B med \(1{,}5\cdot2{,}507\approx3{,}760\) m/s.')],
        '6.2': [('<p>Hela tyngdkraften är 638,3 N.', r'<p>Hela tyngdkraften är \(65\cdot9{,}82=638{,}3\) N.')],
        '6.8': [('<p>Det totala trycket är lufttrycket 101 kPa plus', r'<p>Trycket från vattnet är \(998\cdot9{,}82\cdot15\approx147\,000\) Pa. Det totala trycket är lufttrycket 101 kPa plus')],
        '6.59': [(r'\dfrac{58{,}92}{5\,800}', r'\dfrac{6{,}0\cdot9{,}82}{5\,800}')],
        '6.76': [('<p>Volymen är 41,56 cm³ =', r'<p>Volymen är \(\pi\cdot0{,}070^2\cdot2\,700\approx41{,}56\) cm³ =')],
        '6.113': [(r'<p>Lyftkraften är \(998\cdot1{,}144', r'<p>Järnbitens volym är \(\dfrac{0{,}090}{7\,870}\approx1{,}144\cdot10^{-5}\) m³. Lyftkraften är \(998\cdot1{,}144')],
        '6.133': [(r'<p>Medeltryckskillnaden är hälften av', r'<p>Vid botten är övertrycket \(998\cdot9{,}82\cdot1{,}5\approx14\,700\) Pa. Medeltryckskillnaden är hälften av')],
        '6.476': [('eftersom krafterna är nästan lika stora:</p>', r'eftersom krafterna är nästan lika stora. Klotets volym är \(\dfrac{4\pi\cdot2{,}60^3}{3}\approx73{,}622\) m³.</p>')],
        '6.506': [fore(r'\[V=\frac{7896}{1{,}111}', r'Skillnaden i densitet är \(1{,}29-0{,}179=1{,}111\) kg/m³.')],
        '8.142': [('<p>Den totala strömmen är 200 mA = 0,20 A.</p>', r'<p>Den totala strömmen är \(\dfrac{12}{100}+\dfrac{12}{150}=0{,}20\) A.</p>')],
        '9.8': [(r'\[E=2{,}622\cdot1{,}602', r'\[E=2{,}62\cdot1{,}602')],
    },
    'fy2': {
        '1.41': [(r'16{,}0\cdot4{,}04\approx', r'16{,}0\cdot4{,}037\approx')],
        '1.42': [(r'<p>Med kastlängden \(x=\dfrac{v_0^2\sin2\theta}{g}\) blir vinkeln', r'<p>Kastlängden är \(x=\dfrac{v_0^2\sin2\theta}{g}\). Då ska \(\sin2\theta\) ligga mellan '
                  r'\(\dfrac{24{,}0\cdot9{,}82}{18{,}0^2}\approx0{,}727\) och \(\dfrac{28{,}0\cdot9{,}82}{18{,}0^2}\approx0{,}849\). Vinkeln är'),
                 ('<p>Höjden är minst 4,0 m vid hindret när vinkeln är 29,9°–78,5°.</p>', r'<p>Höjden 4,0 m vid hindret ger \(2{,}182u^2-12{,}0u+6{,}182=0\) med \(u=\tan\theta\). '
                  'Lösningarna är vinklarna 29,9° och 78,5°. Mellan dem är höjden minst 4,0 m.</p>')],
        '2.321': [(r'\frac{6{,}04}{4\pi', r'\frac{6{,}0}{4\pi')],
        '3.320': [(r'\cdot8{,}51\cdot10^5}{1{,}602', r'\cdot8{,}5\cdot10^5}{1{,}602')],
        '4.470': [fore(r'\[T^4=\frac{6{,}24\cdot10^7}', r'Räkna med fler siffror i emittansen, \(6{,}24\cdot10^7\) W/m².')],
        '2.135': [(r'f_A&=212{,}5\ \mathrm{Hz}\\f_B&=425\ \mathrm{Hz}\\f_C&\approx188', r'f_A&=\frac{340}{1{,}60}=212{,}5\ \mathrm{Hz}\\f_B&=\frac{340}{0{,}80}=425\ \mathrm{Hz}\\f_C&=\frac{340}{1{,}80}\approx188')],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
