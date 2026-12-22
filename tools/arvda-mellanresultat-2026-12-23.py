"""Omgång 50 (2026-12-23): deluppgifters facit som räknade med ett tal från en tidigare del utan att visa varifrån det kom.

I Kunskapsgymmet kan en del besvaras för sig, och eleven ser då bara den delens facit. Här får varje sådan del
de steg som ger talet. Samma text byts i kortets samlade facit.  --skriv sparar.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BÖRJAN = '<ol class="facit-steglista" role="list">'


def steg(rubrik, *rader, text=''):
    return (f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '')
            + ''.join(f'<div class="facit-matte">\\[{r}\\]</div>' for r in rader) + '</li>')


def först(*s):
    """Nya steg först i delens steglista."""
    return (BÖRJAN, BÖRJAN + ''.join(s))


BACKE = r'9{,}82(\sin25{,}0^\circ'
FY1 = {
    ('3.232', 'd'): [först(steg('Avståndet när B börjar igen, vid 95 s', r'd=5{,}0\cdot95-8{,}0\cdot30=235\ \mathrm m')),
                     ('Tid till mötet räknat från A:s passage', r'Tid till mötet räknat från A:s passage: B knappar in \(8{,}0-5{,}0=3{,}0\) m varje sekund')],
    ('3.145', 'b'): [först(steg(r'Accelerationen är grafens lutning under 10–14 s: \(a=\dfrac{\Delta v}{\Delta t}\)', r'a=\frac{-5-8}{14-10}=-3{,}25\ \mathrm{m/s^2}'),
                           steg(r'Vändningen: \(v=0\) i \(v=v_0+at\)', r't=10+\frac{8}{3{,}25}\approx12{,}46\ \mathrm s'))],
    ('4.279', 'c'): [(r'\frac{60-44{,}19}{18}', r'\frac{60-0{,}25\cdot18\cdot9{,}82}{18}')],
    ('4.279', 'd'): [först(steg(r'Under dragningen: \(F-\mu mg=ma\) och \(v^2=v_0^2+2as\) från vila', r'a=\frac{60-0{,}25\cdot18\cdot9{,}82}{18}\approx0{,}8783\ \mathrm{m/s^2}',
                                r'v=\sqrt{2\cdot0{,}8783\cdot5{,}0}\approx2{,}964\ \mathrm{m/s}')),
                     (r'Friktion som enda kraft: \(a=\mu g\), och', r'Efteråt bromsar bara friktionen: \(a=\mu g\), och')],
    ('4.543', 'b'): [först(steg(r'Fjäderkonstanten: \(kx-\mu mg=ma\) i starten, lös ut \(k\)', r'k=\frac{0{,}350\cdot0{,}75+0{,}28\cdot0{,}350\cdot9{,}82}{0{,}15}\approx8{,}17\ \mathrm{N/m}'))],
    ('4.560', 'b'): [först(steg(r'Friktion: \(F_{\text{fr}}=\mu F_N\) för varje låda', r'\begin{aligned}&F_1=0{,}20\cdot4{,}2\cdot9{,}82\approx8{,}25\ \mathrm N\\&F_2=0{,}10\cdot5{,}1\cdot9{,}82\approx5{,}01\ \mathrm N\end{aligned}')),
                     ('>Accelerationen<', r'>Hela systemet: \(F_{\text{res}}=m_{\text{tot}}\,a\)<')],
    ('4.610', 'c'): [först(steg(r'Accelerationens storlek uppför: \(a=g(\sin\alpha+\mu\cos\alpha)\)', 'a_{\\text{upp}}=' + BACKE + r'+0{,}19\cos25{,}0^\circ)\approx5{,}841\ \mathrm{m/s^2}'),
                           steg(r'Accelerationen nedför: \(a=g(\sin\alpha-\mu\cos\alpha)\)', 'a_{\\text{ned}}=' + BACKE + r'-0{,}19\cos25{,}0^\circ)\approx2{,}459\ \mathrm{m/s^2}'),
                           steg(r'Sträckan uppför: \(v^2=v_0^2+2as\) med \(v=0\)', r's=\frac{3{,}0^2}{2\cdot5{,}841}\approx0{,}7704\ \mathrm m')),
                     (r' nedför samma sträcka med \(a=2{,}459\ \mathrm{m/s^2}\)', ' nedför samma sträcka')],
    ('4.749', 'c'): [först(steg(r'Tyngdaccelerationen på asteroiden: \(g=\dfrac{GM}{R^2}\) med \(M=\rho\cdot\dfrac{4\pi R^3}{3}\)',
                                r'\begin{aligned}g&=\frac{4\pi G\rho R}{3}\\&=\frac{4\pi\cdot6{,}67\cdot10^{-11}\cdot3500\cdot9500}{3}\\&\approx0{,}0093\ \mathrm{m/s^2}\end{aligned}'))],
    ('5.123', 'b'): [(r'\[F=\frac{202{,}5+686{,}23+640{,}26}{6{,}0}', r'\[\Delta E_k=\frac{45\cdot3{,}0^2}{2}=202{,}5\ \mathrm J\]</div><div class="facit-matte">\[mgs\sin15^\circ\approx686{,}23\ \mathrm J\]</div><div class="facit-matte">'
                      r'\[\mu mg\cos15^\circ\cdot s\approx640{,}26\ \mathrm J\]</div></li><li><p class="facit-rubrik">Lös ut \(F\)</p><div class="facit-matte">\[F=\frac{202{,}5+686{,}23+640{,}26}{6{,}0}')],
    ('5.530', 'c'): [(r'F=60{,}998+30=90{,}998', r'F=24\cdot9{,}82\sin15^\circ+30\approx90{,}998')],
    ('5.537', 'b'): [(r'\[\frac{mv^2}{2}=191{,}49-3{,}96\cdot13\approx140{,}0\ \mathrm J\]', r'\[\begin{aligned}\frac{mv^2}{2}&=1{,}5\cdot9{,}82\cdot13-3{,}96\cdot13\\&\approx140{,}0\ \mathrm J\end{aligned}\]')],
    ('6.104', 'c'): [('Övertrycket vid botten är 1807 + 2940 = 4747 Pa.', 'Vid botten ger oljan och vattnet tillsammans övertrycket'),
                     (r'<div class="facit-matte">\[h=', r'<div class="facit-matte">\[\begin{aligned}\Delta p&=920\cdot9{,}82\cdot0{,}20\\&\quad+998\cdot9{,}82\cdot0{,}30\\&\approx4747\ \mathrm{Pa}\end{aligned}\]</div><div class="facit-matte">\[h=')],
    ('6.430', 'c'): [('Två skidor har arean 0,2365 m²', 'Två skidor har arean 2 · 0,055 · 2,15 = 0,2365 m²')],
    ('3.345', 'b'): [först(steg(r'Vindens komposanter: \(w_x=w\cos\alpha\) och \(w_y=w\sin\alpha\)', r'\begin{aligned}&w_x=30\cos225^\circ\approx-21{,}21\ \mathrm{m/s}\\&w_y=30\sin225^\circ\approx-21{,}21\ \mathrm{m/s}\end{aligned}')),
                     (r'\[v=(-21{,}21,\ 178{,}79)\ \mathrm{m/s}\]', r'\[\begin{aligned}v&=(-21{,}21,\ 200-21{,}21)\\&=(-21{,}21,\ 178{,}79)\ \mathrm{m/s}\end{aligned}\]')],
    ('7.45', 'd'): [först(steg(r'Vattnet svalnar till 0 °C: \(E=cm\Delta T\)', r'E_1=4{,}18\cdot3{,}0\cdot5{,}0=62{,}7\ \mathrm{kJ}'), steg(r'Vattnet fryser: \(E=l_s m\)', r'E_2=334\cdot3{,}0=1002\ \mathrm{kJ}'),
                          steg(r'Isen svalnar till −3,0 °C: \(E=cm\Delta T\)', r'E_3=2{,}10\cdot3{,}0\cdot3{,}0=18{,}9\ \mathrm{kJ}'))],
    ('7.209', 'b'): [('Vattnet avger 13,38 kJ när det svalnar och 66,8 kJ när det fryser.', 'Vattnet avger 13,38 + 66,8 = 80,18 kJ när det svalnar och fryser.'), (r'E=13{,}38+66{,}8+1{,}23=81{,}41', r'E=80{,}18+1{,}23=81{,}41')],
    ('8.10', 'c'): [först(steg(r'Linjen genom mätpunkterna: lutningen är \(-r\) och skärningen med \(U\)-axeln är \(\mathcal E\)', r'r=-\frac{0{,}92-1{,}42}{1{,}50-0{,}25}=0{,}40\ \Omega', r'\mathcal E=1{,}42+0{,}40\cdot0{,}25=1{,}52\ \mathrm V'))],
    ('8.16', 'd'): [('Genom R₁ går 50 mA och totalt går 55 mA.', r'Genom R₁ går \(\dfrac{5{,}0}{100}=0{,}050\) A, alltså 50 mA. Genom R₂ går \(\dfrac{5{,}0}{1000}=0{,}0050\) A, alltså 5,0 mA. Totalt går 55 mA.')],
}
PRISMA1 = steg(r'Brytningen vid första ytan: \(n_1\sin\alpha_1=n_2\sin\alpha_2\)', r'\sin\alpha_2=\frac{1{,}00\cdot\sin30{,}0^\circ}{1{,}45}\approx0{,}3448', r'\alpha_2\approx20{,}2^\circ')
PRISMA2 = steg('Infallsvinkeln vid andra ytan: vinklarna inne i prismat är tillsammans 60°', r'60^\circ-20{,}2^\circ=39{,}8^\circ')
GAMMA = steg(r'Totalenergin ger \(\gamma=\dfrac{E}{E_0}\) och farten \(\dfrac{v}{c}=\sqrt{1-\dfrac{1}{\gamma^2}}\)', r'\gamma=\frac{50{,}0}{0{,}511}\approx97{,}85', r'\frac{v}{c}=\sqrt{1-\left(\frac{0{,}511}{50{,}0}\right)^2}\approx0{,}999948')
PROTON = steg(r'Rörelseenergin ger \(\gamma=1+\dfrac{K}{E_0}\)', r'\gamma=1+\frac{6{,}5\cdot10^6}{938}\approx6931')
FY2 = {
    ('1.30', 'c'): [(r'\[v_0=\sqrt{\frac{618{,}5}{3{,}595}}\approx13{,}1\ \mathrm{m/s}\]', r'\[\begin{aligned}&2{,}4=0{,}90+10\cdot\tan27^\circ-\frac{9{,}82\cdot10^2}{2v_0^2\cdot\cos^227^\circ}\\&2{,}4=5{,}995-\frac{618{,}5}{v_0^2}\\&v_0=\sqrt{\frac{618{,}5}{3{,}595}}\approx13{,}1\ \mathrm{m/s}\end{aligned}\]'),
                    (r'\[v_0=\sqrt{\frac{2004}{10{,}07}}\approx14{,}1\ \mathrm{m/s}\]', r'\[\begin{aligned}&0=0{,}90+18\cdot\tan27^\circ-\frac{9{,}82\cdot18^2}{2v_0^2\cdot\cos^227^\circ}\\&0=10{,}07-\frac{2004}{v_0^2}\\&v_0=\sqrt{\frac{2004}{10{,}07}}\approx14{,}1\ \mathrm{m/s}\end{aligned}\]')],
    ('4.405', 'b'): [först(PRISMA1), ('<p>Brytningsvinkeln vid första ytan är 20,2°.</p>', '')],
    ('4.405', 'c'): [först(PRISMA1, PRISMA2), ('<p>Infallsvinkeln är 39,8°.</p>', '')],
    ('4.405', 'd'): [först(PRISMA1, PRISMA2), ('Riktningsändringen vid andra ytan', 'Riktningsändringen vid andra ytan, där brytningsvinkeln är 68,2°')],
    ('6.53', 'c'): [först(GAMMA), ('Den kortare mätsträckan är 0,3066 m.', r'I elektronens system är mätsträckan \(\dfrac{30{,}0}{97{,}85}\approx0{,}3066\) m.')],
    ('6.56', 'b'): [först(PROTON), ('Gamma är cirka 6931. Fartkvoten', 'Fartkvoten'), ('<p>Tiopotenserna 10⁸ och 10⁻⁸ tar ut varandra i produkten.</p>', ''),
                    (r'2{,}998\cdot1{,}04', r'2{,}998\cdot10^8\cdot1{,}04\cdot10^{-8}')],
    ('6.56', 'c'): [först(PROTON)],
}
SPILL = steg('8 % spill: multiplicera behovet med 1,08', r'6{,}5\cdot1{,}08=7{,}02\text{ m}^2')
MA1 = {
    ('2.43', 'c'): [(r'\[144\,000\gt138\,600\]', r'\[\begin{aligned}&y_A=100\,000+11\,000\cdot4=144\,000\\&y_B=100\,000\cdot1{,}085^4\approx138\,600\end{aligned}\]')],
    ('4.67', 'b'): [först(steg(r'Den gamla lutningen: \(\tan v=\dfrac{1}{2{,}5}=0{,}4\)', r'v=\tan^{-1}0{,}4\approx21{,}8^\circ'))],
    ('5.261', 'c'): [(r'0{,}455+0{,}1225=0{,}5775', r'2\cdot0{,}35\cdot0{,}65+0{,}1225=0{,}5775'), ('Skillnaden mellan a och b är just fallet med två träffar.', 'Fallet med två träffar är alltså skillnaden mellan minst en träff och exakt en träff.')],
    ('6.64', 'b'): [('Pröva heltalen på var sin sida om 10,43</p>', r'Pröva heltalen på var sin sida om lösningen till \(M(t)=100\)</p><p>Grafen skär linjen \(y=100\) vid \(t\approx10{,}43\).</p>')],
    ('7.25', 'b'): [först(SPILL)],
    ('7.25', 'c'): [först(SPILL, steg('Antal paket med 1,2 m² i varje: avrunda uppåt till 6', r'\frac{7{,}02}{1{,}2}=5{,}85'))],
    ('7.123', 'b'): [först(steg('Tiden i sekunder och volymen i liter', r'3\text{ h }40\text{ min}=220\text{ min}=13\,200\text{ s}', r'7{,}50\text{ m}^3=7\,500\text{ L}'))],
}
MATO2 = {('1.337', 'till'): [(r'\[v_2\approx\pi-0{,}7647', r'\[v_1=\arcsin0{,}6923\approx0{,}7647\]</div><div class="facit-matte">\[v_2\approx\pi-0{,}7647')]}
MATF1 = {('4.136', 'c'): [(r'är närmevärdet 0,25 och', r'är närmevärdet \(0{,}5^2=0{,}25\) och'), (r'är det 0,3164.', r'är det \(0{,}75^4\approx0{,}3164\).')]}
# frågan i 5.261 c talade om "skillnaden", som bara gick att förstå av den som gjort a) och b)
FRÅGOR = {'ma1': {'5.261': ('Förklara skillnaden genom att ange sannolikheten för två träffar.', 'Bestäm sannolikheten för två träffar.')}}


def inre(s):
    a = s.index(BÖRJAN)
    return s[a:s.rindex('</p>') + 4]


def main():
    skriv, fel = '--skriv' in sys.argv, 0
    for kurs, kort in (('fy1', FY1), ('fy2', FY2), ('ma1', MA1), ('mato2', MATO2), ('matf1', MATF1)):
        k, n = Kortbyte(kurs), 0
        for (uid, et), byten in kort.items():
            q = k.kopia(uid)
            d = next(d for d in q['spelDelar'] if str(d['etikett']).rstrip(')') == et)
            före = inre(d['s'])
            efter = före
            for a, b in byten:
                if (b in efter if a in b else a not in efter and b in efter):
                    continue
                if efter.count(a) != 1:
                    print('SAKNAS', kurs, uid, et, efter.count(a), a[:90]); fel += 1
                    continue
                efter = efter.replace(a, b)
            if efter == före:
                continue
            d['s'] = d['s'].replace(före, efter)
            if q['s'].count(före) == 1:
                q['s'] = q['s'].replace(före, efter)
            else:
                print('bara delen', kurs, uid, et, q['s'].count(före))
            k.byt(q); n += 1
        for uid, (a, b) in FRÅGOR.get(kurs, {}).items():
            q = k.kopia(uid)
            for o in [q, *q['spelDelar']]:
                for f in ('t', 'fraga'):
                    if o.get(f):
                        o[f] = o[f].replace(a, b)
            if q != k.kopia(uid):
                k.byt(q)
        if kurs == 'fy1':
            # 8.10: delarna saknade mätvärdena, eftersom spelIntro var tomt
            q = k.kopia('8.10')
            q['spelIntro'] = q['t'][:q['t'].index('<ol')]
            for d, f in zip(q['spelDelar'], ('Rita \\(U\\) som funktion av \\(I\\) och anpassa en rät linje.', 'Anpassa en rät linje till mätvärdena. Bestäm batteriets ems och inre resistans.',
                                             'Anpassa en rät linje till mätvärdena. Bestäm kortslutningsströmmen.')):
                d['fraga'] = f
            if q != k.kopia('8.10'):
                k.byt(q)
        print(kurs, n)
        if not fel:
            k.spara(skriv)


main()
