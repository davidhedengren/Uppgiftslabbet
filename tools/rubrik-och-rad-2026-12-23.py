# -*- coding: utf-8 -*-
"""Omgång 110: raden under en rubrik i facit upprepar inte rubrikens formel, och en ekvation bryts inte mitt i.

Kör:  python -X utf8 tools/rubrik-och-rad-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def rub(gammal, ny):
    return ('<p class="facit-rubrik">' + gammal + '</p>', '<p class="facit-rubrik">' + ny + '</p>')


def matte(x):
    return '<div class="facit-matte">\\[' + x + '\\]</div>'


FLYT = [(rub(r'Nedsänkt andel: \(\dfrac{V_{\mathrm{under}}}{V_{\mathrm{hela}}}=\dfrac{\rho_f}{\rho_v}\)', '')[0] + r'<p>Förkorta bort \(g\) och dela med vätskans densitet och hela volymen.</p>',
         rub('', r'Förkorta bort \(g\) och lös ut den nedsänkta andelen')[1] + '<p>Dela båda leden med vätskans densitet och hela volymen.</p>')]
FALT_LIKA = matte(r'\frac{G M_{1}}{x^2}=\frac{G M_{2}}{(d-x)^2}')
DV = r'\(\dfrac{GM_1}{x^2}=\dfrac{GM_2}{(d-x)^2}\)</p>'
BYT = {
    'fy1': {
        '2.144': FLYT, '2.149': FLYT, '2.150': FLYT, '2.289': FLYT,
        '2.151': FLYT + [(r'\[\begin{aligned}0{,}60&=\frac{0{,}75}{\rho_v}\quad\Rightarrow\quad\rho_v\\&=\frac{0{,}75}{0{,}60}\\&=1{,}25\ \mathrm{g/cm^3}\end{aligned}\]',
                          r'\[\begin{aligned}0{,}60&=\frac{0{,}75}{\rho_v}\\\rho_v&=\frac{0{,}75}{0{,}60}=1{,}25\ \mathrm{g/cm^3}\end{aligned}\]')],
        '8.613': [(r'&=\frac1{40}\quad\Rightarrow\quad R_e\\&=40\,\Omega\end{aligned}', r'&=\frac1{40}\\R_e&=40\,\Omega\end{aligned}')],
        '4.121': [(r'\(N=mg\cos\alpha\)</p>' + matte(r'N=mg\cos\alpha'), r'\(N=mg\cos\alpha\)</p><p>Vinkelrätt mot planet är krafterna i jämvikt.</p>')],
        '4.379': [(DV + FALT_LIKA, DV)],
        '4.385': [(DV + FALT_LIKA, DV)],
        '8.162': [('blir totalströmmen mindre om övriga värden är desamma.</p>' + matte(r'I=\frac{\mathcal E}{R+r}'), 'blir totalströmmen mindre om övriga värden är desamma.</p>')],
        '3.644': [rub(r'Komposanten intill vinkeln: \(F_y=F\cos v\)', 'Komposanten intill vinkeln ges av cosinus')],
        '4.909': [(r'Vid \(h=0\) blir det Alberts våg.', r'Vid \(h=0\) finns inget lutat läge där vågen stannar.')],
    },
    'ma1': {
        '0.558': [rub(r'Ny längdenhet \(k\) cm: \(k^3=1\,000\)', r'Räkna om måtten till den nya längdenheten \(k\) cm')],
        '0.592': [(r'\(7{,}45\le x\lt7{,}5\)</p>' + matte(r'7{,}45\le x\lt7{,}5'), r'\(7{,}45\le x\lt7{,}5\)</p>'),
                  (r'\(n+0{,}45\le x\lt n+0{,}5\)</p>' + matte(r'n+0{,}45\le x\lt n+0{,}5'), r'\(n+0{,}45\le x\lt n+0{,}5\)</p>')],
        '7.52': [rub(r'Formeln: \(D=\dfrac{dv}{60n}\)', 'Dropphastigheten före ändringen')],
        '0.914': [rub(r'\(x\) avrundas till 3,7: \(3{,}65\le x\lt3{,}75\)', 'Talen som avrundas till 3,7')],
        '1.1836': [rub(r'Sätt \(2n+1=37\)', 'Antalet upphängningar ska vara 37')],
        '1.1837': [rub(r'Sätt \(4n+3=63\)', r'Tal nummer \(n\) ska vara 63')],
    },
    'mato1': {
        '2.159': [rub(r'Derivatan av en exponentialfunktion: \(D(a^x)=a^x\ln a\)', r'Derivatan av exponentialfunktionen \(a^x\)')],
        '3.703': [(matte(r"\int_a^bf'(x)\,dx=f(b)-f(a)") + '</li><li>' + rub(r'Sätt in och lös ut \(f(b)\)', '')[0], '')],
        '2.1154': [rub(r'I skärningspunkten är \(e^x=3\)', r'Kurvan och linjen har samma \(y\)-värde i skärningspunkten')],
        '2.1475': [(matte(r'D(e^x)=e^x'), r'<p>Funktionen \(e^x\) är sin egen derivata.</p>')],
        '2.1549': [(matte(r'D(x^n)=nx^{n-1}'), '<p>Exponenten blir en faktor, och den nya exponenten är ett mindre.</p>')],
    },
    'mato2': {
        '1.95': [rub(r'Cosinus är \(x\)-koordinaten: \(\cos30^\circ=\tfrac{\sqrt3}{2}\)', r'Cosinus är \(x\)-koordinaten på enhetscirkeln')],
        '1.87': [rub(r'Dubbla vinkeln: \(2\sin x\cos x=\sin2x\)', 'Formeln för dubbla vinkeln ger högerledet')],
        '1.693': [rub(r'Sinus är \(y\)-koordinaten: \(\sin(v+180^\circ)=-\sin v\)', r'Sinus är \(y\)-koordinaten och byter därför tecken')],
        '4.34': [rub(r'Eulers formel: \(e^{iv}=\cos v+i\sin v\)', 'Skriv båda talen med Eulers formel')],
    },
}
BYT['ma1'].update({
    '1.967': [rub(r'Sätt in \(x=7\)', r'Skillnaden är lika stor som \(x\)')],
    '2.96': [rub(r'Den streckade linjen skär grafen där \(x=4\)', r'Läs av \(x\)-värdet där den streckade linjen skär grafen')],
    '2.142': [rub(r'Den streckade linjen skär grafen vid \(t=5\)', 'Läs av tiden där den streckade linjen skär grafen')],
    '2.463': [rub(r'Grafen skär \(x\)-axeln där \(x=-2\)', r'Läs av var grafen skär \(x\)-axeln')],
    '2.469': [rub(r'Grafen skär \(x\)-axeln där \(x=3\)', r'Läs av var grafen skär \(x\)-axeln')],
})
BYT['ma1']['1.469'] = [('Man betalar också för delar av minuter.', 'Du betalar också för delar av minuter.')]
BYT['fy1']['5.297'] = [(r'Normalkraften är mg \(\cos\theta\), så friktionen är μmg \(\cos\theta\).', r'Normalkraften är \(mg\cos\theta\), så friktionen är \(\mu mg\cos\theta\).')]
BYT['fy2'] = {
    '2.435': [(r'(\frac{1}{4\,500}-\frac{1}{8\,000})', r'\left(\frac{1}{4\,500}-\frac{1}{8\,000}\right)'), (r'(\frac{1}{5\,500}-\frac{1}{8\,500})', r'\left(\frac{1}{5\,500}-\frac{1}{8\,500}\right)')],
    '2.501': [(r'(\frac{86\,379}{86\,400})', r'\left(\frac{86\,379}{86\,400}\right)')],
}
BYT['matf1'] = {'3.01': [(r'-(x+\frac12)=x^2', r'-\left(x+\frac12\right)=x^2')]}
BYT['mato1']['3.644'] = [(r'<p>Det sker vid \(x=-2\).</p>', r"<p>Till vänster om \(-2\) är \(f'\) negativ och till höger är den positiv.</p>")]
BYT['ma1']['1.116'] = [(r'(\frac{10}{3}+2)', r'\left(\frac{10}{3}+2\right)'), (r'(3\cdot\frac{10}{3}-4)', r'\left(3\cdot\frac{10}{3}-4\right)'), (r'3\cdot(\frac{10}{3})^2', r'3\cdot\left(\frac{10}{3}\right)^2')]
BYT['ma1']['2.789'] = [(r'<p>Grafen går genom \((0,4)\) och \((2,0)\).</p>', '<p>Punkterna på axlarna är lättast att läsa av.</p>')]
for uid, x, y in (('2.662', '0,3', '1,5'), ('2.679', '0,7', '4,5'), ('2.693', '0,4', '3,4'), ('2.703', '0,2', '2,8'), ('2.718', '0,-3', '2,1'), ('2.726', '0,3', '3,0'), ('2.739', '0,-2', '-3,1')):
    BYT['ma1'][uid] = [(r'<p>Två av punkterna är \((' + x + r')\) och \((' + y + r')\).</p>', '<p>Två punkter räcker för att skilja formlerna åt.</p>')]
for uid, x, y in (('2.669', '0,90', '6,54'), ('2.674', '0,6', '2,14'), ('2.682', '0,1', '2,5'), ('2.685', '0,2', '2,6'), ('2.709', '1,140', '6,40'), ('2.717', '1,4', '5,16'), ('2.731', '-4,0', '6,5')):
    BYT['ma1'][uid] = [(r'<p>Två av punkterna är \((' + x + r')\) och \((' + y + r')\).</p>', '<p>Två kolumner räcker för att skilja formlerna åt.</p>')]
FALT = ('t', 's', 'fraga', 'spelIntro', 'spelDelar', 'alternativ', 'kommentar')


def ga(o, par, sedda):
    if isinstance(o, str):
        for i, (a, b) in enumerate(par):
            if b and b in o:
                sedda.add(i)
            elif a in o:
                sedda.add(i)
                o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [ga(x, par, sedda) for x in o]
    return {k: (ga(v, par, sedda) if k in FALT else v) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            sedda = set()
            q = ga(k.kopia(uid), par, sedda)
            saknas = [par[i][0][:90] for i in range(len(par)) if i not in sedda and par[i][1]]
            assert not saknas, (kurs, uid, saknas)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
