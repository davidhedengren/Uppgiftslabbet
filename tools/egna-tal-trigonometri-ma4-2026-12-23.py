# -*- coding: utf-8 -*-
"""Omgång 92: trigonometrikort i Ma4 som ställde samma fråga som ett annat kort, fast med andra ord, får egna tal.

Kör:  python -X utf8 tools/egna-tal-trigonometri-ma4-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from nyatal import Nyatal  # noqa: E402

SKRIV = '--skriv' in sys.argv
n = Nyatal('mato2')
K, D = n.kort, n.del_

# Exakta värden och symmetrier
K('1.566', [(r'\cos120^\circ\)', r'\cos135^\circ\)'), (r'120^\circ=180^\circ-60^\circ', r'135^\circ=180^\circ-45^\circ'), (r'mot \(60^\circ\)', r'mot \(45^\circ\)'),
            (r'\cos120^\circ=-\cos60^\circ=-\frac12', r'\cos135^\circ=-\cos45^\circ=-\frac{\sqrt2}{2}'), (r'\(-\frac12\)', r'\(-\frac{\sqrt2}{2}\)')], ratt='-sqrt(2)/2')
D('1.62', 'a', (r'\sin 150^\circ', r'\sin 135^\circ'), [(r'150^\circ=180^\circ-30^\circ', r'135^\circ=180^\circ-45^\circ'), (r'som \(30^\circ\)', r'som \(45^\circ\)'),
  (r'\sin150^\circ=\sin30^\circ=\frac12', r'\sin135^\circ=\sin45^\circ=\frac{\sqrt2}{2}'), (r'\(\frac12\)', r'\(\frac{\sqrt2}{2}\)')], ratt='sqrt(2)/2')
D('1.62', 'b', (r'\cos 210^\circ', r'\cos 225^\circ'), [(r'210^\circ=180^\circ+30^\circ', r'225^\circ=180^\circ+45^\circ'), (r'mot \(30^\circ\)', r'mot \(45^\circ\)'),
  (r'\cos210^\circ=-\cos30^\circ=-\frac{\sqrt3}{2}', r'\cos225^\circ=-\cos45^\circ=-\frac{\sqrt2}{2}'), (r'\(-\frac{\sqrt3}{2}\)', r'\(-\frac{\sqrt2}{2}\)')], ratt='-sqrt(2)/2')
K('1.560', [(r'\cos 60^\circ', r'\cos 45^\circ'), (r'vid \(60^\circ\)', r'vid \(45^\circ\)'), (r'\left(\tfrac12,\ \tfrac{\sqrt3}{2}\right)', r'\left(\tfrac{\sqrt2}{2},\ \tfrac{\sqrt2}{2}\right)'),
            (r'\cos60^\circ=\frac12', r'\cos45^\circ=\frac{\sqrt2}{2}'), (r'\(\frac12\)', r'\(\frac{\sqrt2}{2}\)'), ('en halv liksidig triangel', 'en halv kvadrat')], ratt='sqrt(2)/2')
K('1.561', [(r'\tan 45^\circ', r'\tan 60^\circ'), (r'Vid \(45^\circ\) är sinus och cosinus lika stora: båda är \(\tfrac{\sqrt2}{2}\).', r'\(\sin60^\circ=\tfrac{\sqrt3}{2}\) och \(\cos60^\circ=\tfrac12\).'),
            ('Ett tal delat med sig självt är 1', r'Dela med \(\tfrac12\): multiplicera med 2'), (r'\tan45^\circ=\frac{\frac{\sqrt2}{2}}{\frac{\sqrt2}{2}}=1', r'\tan60^\circ=\frac{\frac{\sqrt3}{2}}{\frac12}=\sqrt3'),
            ('</strong> 1', r'</strong> \(\sqrt3\)'), (r'cosinus för \(45^\circ\)', r'cosinus för \(60^\circ\)')], ratt='sqrt(3)')
K('1.432', [(r'\tan 135^\circ', r'\tan 150^\circ'), (r'Placera \(135^\circ\)', r'Placera \(150^\circ\)'), (r'\(135^\circ=180^\circ-45^\circ\)', r'\(150^\circ=180^\circ-30^\circ\)'),
            (r'\tan135^\circ=\frac{\frac{\sqrt2}{2}}{-\frac{\sqrt2}{2}}=-1', r'\tan150^\circ=\frac{\frac12}{-\frac{\sqrt3}{2}}=-\frac{1}{\sqrt3}=-\frac{\sqrt3}{3}'), (r'\(-1\)', r'\(-\frac{\sqrt3}{3}\)')], ratt='-sqrt(3)/3')
K('1.552', [(r'\sin(180^\circ-x)\).', r'\tan(180^\circ-x)\).'), (r'Spegling i \(y\)-axeln ändrar inte \(y\)-koordinaten', r'Spegling i \(y\)-axeln byter bara tecken på \(x\)-koordinaten'),
            (r'Sinus är \(y\)-koordinaten, så sinusvärdet blir detsamma.', r'Tangens är \(y\)-koordinaten delad med \(x\)-koordinaten, så tangensvärdet byter tecken.'), (r'Symmetriregeln: \(\sin(180^\circ-x)=\sin x\)', r'Tangens är kvoten: \(\tan v=\dfrac{\sin v}{\cos v}\)'),
            (r'\[\sin(180^\circ-x)=\sin x\]', r'\[\tan(180^\circ-x)=\frac{\sin x}{-\cos x}=-\tan x\]'), (r'</strong> \(\sin x\)', r'</strong> \(-\tan x\)'),
            (r'Tänk geometriskt: vad händer med en punkts \(y\)-koordinat när den speglas i \(y\)-axeln?', r'Vad händer med en punkts koordinater när den speglas i \(y\)-axeln? Hur får du tangens ur koordinaterna?')], ratt='-tan(x)')
D('1.139', 'a', (r'\(\sin(180^\circ-x)\)', r'\(\sin(180^\circ+x)\)'), [(r'Spegling i \(y\)-axeln: \(\sin(180^\circ-x)=\sin x\)', r'Ett halvt varv till: \(\sin(180^\circ+x)=-\sin x\)'),
  (r'\(x\) och \(180^\circ-x\) har samma \(y\)-koordinat.', r'Punkterna för \(x\) och \(180^\circ+x\) ligger mitt emot varandra och har motsatta \(y\)-koordinater.'), (r'</strong> \(\sin x\)', r'</strong> \(-\sin x\)'),
  ('Vilken axel speglas punkten i?', 'Var hamnar punkten när vinkeln ökar med ett halvt varv?')], ratt='-sin(x)')
q = n.kopia('1.139')
for a, b in ((r'\(\cos(-x)\)', r'\(\cos(360^\circ-x)\)'), (r'Cosinus är jämn: \(\cos(-x)=\cos x\)', r'Spegling i \(x\)-axeln: \(\cos(360^\circ-x)=\cos x\)'),
             (r'\(x\) och \(-x\) är speglingar', r'\(x\) och \(360^\circ-x\) är speglingar'), (r'Åt vilket håll går vinkeln \(-x\)?', r'Var ligger punkten för \(360^\circ-x\)?')):
    for f in ('t', 's'):
        q[f] = q[f].replace(a, b)
    for f in ('fraga', 's', 'ledtrad'):
        q['spelDelar'][1][f] = q['spelDelar'][1][f].replace(a, b)
if q != n.kopia('1.139'):
    n.byt(q)

# Identiteter, dubbla vinkeln och additionsformler
K('1.509', [(r'\sin v=\dfrac{3}{5}', r'\sin v=\dfrac{8}{17}'), (r'\sin v=\tfrac35', r'\sin v=\tfrac{8}{17}'), (r'\left(\frac35\right)^2=1-\frac{18}{25}=\frac{7}{25}', r'\left(\frac{8}{17}\right)^2=1-\frac{128}{289}=\frac{161}{289}'),
            (r'\cos v=\tfrac45', r'\cos v=\tfrac{15}{17}'), (r'\frac{16}{25}-\frac{9}{25}=\frac{7}{25}', r'\frac{225}{289}-\frac{64}{289}=\frac{161}{289}'), (r'\(\frac{7}{25}\)', r'\(\frac{161}{289}\)')], ratt='161/289')
K('1.540', [(r'\cos x=\dfrac{12}{13}', r'\cos x=\dfrac{24}{25}'), (r'\left(\frac{12}{13}\right)^2=\frac{25}{169}', r'\left(\frac{24}{25}\right)^2=\frac{49}{625}'), (r'\frac{5}{13}', r'\frac{7}{25}'),
            (r'\frac{144}{169}-\frac{25}{169}=\frac{119}{169}', r'\frac{576}{625}-\frac{49}{625}=\frac{527}{625}'), (r'2\cdot\frac{144}{169}-1=\frac{288-169}{169}=\frac{119}{169}', r'2\cdot\frac{576}{625}-1=\frac{1\,152-625}{625}=\frac{527}{625}'),
            (r'\(\frac{119}{169}\)', r'\(\frac{527}{625}\)')], ratt='527/625')
D('1.36', 'a', (r'\sin v=\dfrac{3}{5}', r'\sin v=\dfrac{7}{25}'), [(r'1-\frac{9}{25}=\frac{16}{25}', r'1-\frac{49}{625}=\frac{576}{625}'), (r'\cos v=\frac45', r'\cos v=\frac{24}{25}'), (r'\(\frac45\)', r'\(\frac{24}{25}\)')], ratt='24/25')
K('1.537', [(r'\(\sin75^\circ\) exakt med en additionsformel', r'\(\sin\dfrac{\pi}{12}\) exakt med en subtraktionsformel'), (r'\(75^\circ=45^\circ+30^\circ\)', r'\(\frac{\pi}{12}=\frac{\pi}{3}-\frac{\pi}{4}\)'),
            (r'Additionsformeln: \(\sin(u+v)=\sin u\cos v+\cos u\sin v\)', r'Subtraktionsformeln: \(\sin(u-v)=\sin u\cos v-\cos u\sin v\)'),
            (r'\sin75^\circ&=\sin45^\circ\cos30^\circ+\cos45^\circ\sin30^\circ\\&=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}+\frac{\sqrt2}{2}\cdot\frac12\\&=\frac{\sqrt6+\sqrt2}{4}',
             r'\sin\frac{\pi}{12}&=\sin\frac{\pi}{3}\cos\frac{\pi}{4}-\cos\frac{\pi}{3}\sin\frac{\pi}{4}\\&=\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}-\frac12\cdot\frac{\sqrt2}{2}\\&=\frac{\sqrt6-\sqrt2}{4}'),
            (r'\(\tfrac{\sqrt6+\sqrt2}{4}\approx0{,}966\) och \(\sin75^\circ\approx0{,}966\)', r'\(\tfrac{\sqrt6-\sqrt2}{4}\approx0{,}259\) och \(\sin\tfrac{\pi}{12}\approx0{,}259\)'),
            (r'\(\frac{\sqrt6+\sqrt2}{4}\)', r'\(\frac{\sqrt6-\sqrt2}{4}\)'), (r'har summan \(75^\circ\)', r'har differensen \(\frac{\pi}{12}\)')], ratt='(sqrt(6)-sqrt(2))/4')
K('1.538', [(r'\(\cos15^\circ\) exakt', r'\(\cos\dfrac{7\pi}{12}\) exakt'), (r'\(15^\circ=45^\circ-30^\circ\)', r'\(\frac{7\pi}{12}=\frac{\pi}{3}+\frac{\pi}{4}\)'),
            (r'Subtraktionsformeln: \(\cos(u-v)=\cos u\cos v+\sin u\sin v\)', r'Additionsformeln: \(\cos(u+v)=\cos u\cos v-\sin u\sin v\)'),
            (r'\cos15^\circ=\cos45^\circ\cos30^\circ+\sin45^\circ\sin30^\circ', r'\cos\frac{7\pi}{12}=\cos\frac{\pi}{3}\cos\frac{\pi}{4}-\sin\frac{\pi}{3}\sin\frac{\pi}{4}'),
            ('Sätt in och lägg ihop', 'Sätt in och förenkla'), (r'\frac{\sqrt6}{4}+\frac{\sqrt2}{4}=\frac{\sqrt6+\sqrt2}{4}', r'\frac{\sqrt2}{4}-\frac{\sqrt6}{4}=\frac{\sqrt2-\sqrt6}{4}'),
            (r'För \(\cos(u-v)\) är det plus mellan produkterna. Det är lätt att blanda ihop med sinusformeln.', r'För \(\cos(u+v)\) är det minus mellan produkterna. Svaret är negativt, och det stämmer eftersom \(\frac{7\pi}{12}\) ligger i andra kvadranten.'),
            (r'\(\frac{\sqrt6+\sqrt2}{4}\)', r'\(\frac{\sqrt2-\sqrt6}{4}\)'), (r'har differensen \(15^\circ\)', r'har summan \(\frac{7\pi}{12}\)')], ratt='(sqrt(2)-sqrt(6))/4')
K('1.508', [(r'\(\cos15^\circ\) med', r'\(\sin285^\circ\) med'), (r'\(15^\circ=45^\circ-30^\circ\)', r'\(285^\circ=330^\circ-45^\circ\)'), (r'\(\cos(u-v)=\cos u\cos v+\sin u\sin v\)', r'\(\sin(u-v)=\sin u\cos v-\cos u\sin v\)'),
            (r'\cos15^\circ=\cos45^\circ\cos30^\circ+\sin45^\circ\sin30^\circ', r'\sin285^\circ=\sin330^\circ\cos45^\circ-\cos330^\circ\sin45^\circ'),
            (r'=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}+\frac{\sqrt2}{2}\cdot\frac12=\frac{\sqrt6+\sqrt2}{4}', r'=-\frac12\cdot\frac{\sqrt2}{2}-\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}=-\frac{\sqrt6+\sqrt2}{4}'),
            (r'\(\frac{\sqrt6+\sqrt2}{4}\)', r'\(-\frac{\sqrt6+\sqrt2}{4}\)'), (r'har skillnaden \(15^\circ\)', r'har summan eller skillnaden \(285^\circ\)')], ratt=r'-\frac{\sqrt6+\sqrt2}{4}')
K('1.571', [(r'Skriv \(2\sin x\cos x\)', r'Skriv \(2\sin3x\cos3x\)'), (r'Produkten \(2\sin x\cos x\) är formelns högerled.', r'Uttrycket är formelns högerled med \(3x\) i stället för \(x\).'),
            (r'\[2\sin x\cos x=\sin2x\]', r'\[2\sin3x\cos3x=\sin(2\cdot3x)=\sin6x\]'), (r'</strong> \(\sin2x\)', r'</strong> \(\sin6x\)'), (r'innehåller produkten \(\sin x\cos x\)?', r'innehåller en produkt av sinus och cosinus?')], ratt='sin(6x)')
D('1.302', 'd', (r'\(2\sin x\cos x\)', r'\(8\sin x\cos x\)'), [(r'\(\sin2x=2\sin x\cos x\)', r'\(\sin2x=2\sin x\cos x\)'), (r'Produkten \(2\sin x\cos x\) är högerledet i formeln.', r'\(8\sin x\cos x=4\cdot2\sin x\cos x\), alltså fyra gånger högerledet i formeln.'),
  (r'</strong> \(\sin2x\)', r'</strong> \(4\sin2x\)'), ('har samma form?', 'innehåller produkten? Hur många gånger ryms den i uttrycket?')], ratt='4*sin(2x)')
K('1.216', [(r'Skriv \(\cos^2x-\sin^2x\)', r'Skriv \(\cos^25x-\sin^25x\)'), (r'Vänsterledet \(\cos^2x-\sin^2x\) är precis högerledet i formeln.', r'Uttrycket är formelns högerled med \(5x\) i stället för \(x\).'),
            (r'\[\cos^2x-\sin^2x=\cos2x\]', r'\[\cos^25x-\sin^25x=\cos(2\cdot5x)=\cos10x\]'), (r'</strong> \(\cos2x\)', r'</strong> \(\cos10x\)'), ('har exakt detta vänsterled?', 'är en skillnad mellan två kvadrater?')], ratt='cos(10x)')
D('1.142', 'a', (r'\(1-\sin^2x\)', r'\(2-2\sin^2x\)'), [(r'Uttrycket \(1-\sin^2x\) är högerledet.', r'Bryt ut 2: \(2-2\sin^2x=2(1-\sin^2x)\).'), (r'</strong> \(\cos^2x\)', r'</strong> \(2\cos^2x\)'),
  ('Hur kan 1 skrivas med sinus och cosinus?', 'Vad kan du bryta ut? Hur kan 1 skrivas med sinus och cosinus?')], ratt='2*cos(x)^2')
D('1.142', 'c', (r'\frac{1-\cos^2x}{\sin x}', r'\frac{1-\cos^2x}{2\sin x}'), [(r'=\frac{\sin^2x}{\sin x}\]', r'=\frac{\sin^2x}{2\sin x}\]'), (r'\frac{\sin^2x}{\sin x}=\sin x', r'\frac{\sin^2x}{2\sin x}=\frac{\sin x}{2}'),
  (r'</strong> \(\sin x\)', r'</strong> \(\frac{\sin x}{2}\)')], ratt='sin(x)/2')
D('1.135', 'd', (r'\dfrac{1-\sin^2x}{\cos x}', r'\dfrac{3-3\sin^2x}{\cos x}'), [(r'Täljaren: \(1-\sin^2x=\cos^2x\)', r'Täljaren: \(3(1-\sin^2x)=3\cos^2x\)'), (r'\frac{1-\sin^2x}{\cos x}=\frac{\cos^2x}{\cos x}', r'\frac{3-3\sin^2x}{\cos x}=\frac{3\cos^2x}{\cos x}'),
  (r'\[\frac{\cos^2x}{\cos x}=\cos x', r'\[\frac{3\cos^2x}{\cos x}=3\cos x'), (r'</strong> \(\cos x\)', r'</strong> \(3\cos x\)')], ratt='3*cos(x)')
K('1.572', [(r'\(6\sin x\cos x\)', r'\(10\sin x\cos x\)'), ('Bryt ut 3', 'Bryt ut 5'), (r'6\sin x\cos x&=3\cdot2\sin x\cos x\\&=3\sin2x', r'10\sin x\cos x&=5\cdot2\sin x\cos x\\&=5\sin2x'), (r'\(3\sin2x\)', r'\(5\sin2x\)')], ratt='5*sin(2x)')
K('1.574', [(r'\sin v=0{,}6', r'\sin v=0{,}28'), (r'\cos v=0{,}8', r'\cos v=0{,}96'), (r'2\cdot0{,}6\cdot0{,}8=0{,}96', r'2\cdot0{,}28\cdot0{,}96=0{,}5376'), ('</strong> 0,96', '</strong> 0,5376')], ratt=0.5376)

# Ekvationer
K('1.192', [(r'\sin 2x=0', r'\sin 2x=-1'), (r'Sinus är noll varje halvt varv: \(w=180^\circ n\)', r'Sinus är \(-1\) en gång per varv: \(w=270^\circ+360^\circ n\)'), (r'w=0^\circ,\ 180^\circ,\ 360^\circ,\ 540^\circ', r'w=270^\circ,\ 630^\circ'),
            (r'x=0^\circ,\ 90^\circ,\ 180^\circ,\ 270^\circ\]', r'x=135^\circ,\ 315^\circ\]'), (r'\(x=0^\circ,\ 90^\circ,\ 180^\circ\) och \(270^\circ\)', r'\(x=135^\circ\) och \(x=315^\circ\)'), ('är sinus noll', r'är sinus \(-1\)')],
  ratt=['135', '315'], tolerans=[None, None], svarFormat=['uttryck', 'uttryck'])
K('1.238', [(r'\[2\sin x-\sqrt3=0\]', r'\[2\sin x+\sqrt3=0\]'), (r'2\sin x=\sqrt3\ \Rightarrow\ \sin x=\frac{\sqrt3}{2}', r'2\sin x=-\sqrt3\ \Rightarrow\ \sin x=-\frac{\sqrt3}{2}'), ('Sinus är positiv i första och andra', 'Sinus är negativ i tredje och fjärde'),
            (r'x=60^\circ,\quad x=180^\circ-60^\circ=120^\circ', r'x=180^\circ+60^\circ=240^\circ,\quad x=360^\circ-60^\circ=300^\circ'), (r'\(x=60^\circ\) eller \(x=120^\circ\)', r'\(x=240^\circ\) eller \(x=300^\circ\)')], ratt=['240', '300'])
K('1.272', [(r'2\cos x+1=0', r'\sqrt2\cos x+1=0'), (r'\cos x=-\frac12', r'\cos x=-\frac{1}{\sqrt2}=-\frac{\sqrt2}{2}'), (r'Referensvinkel \(60^\circ\)', r'Referensvinkel \(45^\circ\)'),
            (r'x=180^\circ-60^\circ=120^\circ,\quad x=180^\circ+60^\circ=240^\circ', r'x=180^\circ-45^\circ=135^\circ,\quad x=180^\circ+45^\circ=225^\circ'), (r'\(x=120^\circ\) eller \(x=240^\circ\)', r'\(x=135^\circ\) eller \(x=225^\circ\)')], ratt=['135', '225'])
K('1.194', [(r'2\cos x-1=0', r'2\cos x-\sqrt2=0'), (r'2\cos x=1\ \Rightarrow\ \cos x=\frac12', r'2\cos x=\sqrt2\ \Rightarrow\ \cos x=\frac{\sqrt2}{2}'), (r'Referensvinkel \(60^\circ\)', r'Referensvinkel \(45^\circ\)'),
            (r'x=60^\circ,\quad x=360^\circ-60^\circ=300^\circ', r'x=45^\circ,\quad x=360^\circ-45^\circ=315^\circ'), (r'\(x=60^\circ\) eller \(x=300^\circ\)', r'\(x=45^\circ\) eller \(x=315^\circ\)')], ratt=['45', '315'])
K('1.235', [(r'Lös \(\tan x=-\sqrt3\)', r'Lös \(\sqrt3\tan x+1=0\)'), (r'<li><p class="facit-rubrik">Referensvinkel: \(\tan60^\circ=\sqrt3\)', r'<li><p class="facit-rubrik">Isolera tangens</p><div class="facit-matte">\[\tan x=-\frac{1}{\sqrt3}\]</div></li><li><p class="facit-rubrik">Referensvinkel: \(\tan30^\circ=\frac{1}{\sqrt3}\)'),
            ('Tangens negativ i', 'Tangens är negativ i'), (r'x=180^\circ-60^\circ=120^\circ,\quad x=360^\circ-60^\circ=300^\circ', r'x=180^\circ-30^\circ=150^\circ,\quad x=360^\circ-30^\circ=330^\circ'),
            (r'\(x=120^\circ\) eller \(x=300^\circ\)', r'\(x=150^\circ\) eller \(x=330^\circ\)'), (r'Referensvinkeln är \(60^\circ\).', r'Vad blir \(\tan x\) när det står ensamt?')], ratt=['150', '330'])
D('1.316', 'a', (r'\sin x=-\dfrac{1}{2}', r'2\sin x+1=0'), [(r'<li><p class="facit-rubrik">Referensvinkel \(30^\circ\), sinus negativ', r'<li><p class="facit-rubrik">Isolera sinus</p><div class="facit-matte">\[\sin x=-\frac12\]</div></li><li><p class="facit-rubrik">Referensvinkel \(30^\circ\), sinus negativ'),
  ('I vilka kvadranter är sinus negativt?', r'Vad blir \(\sin x\) när det står ensamt? I vilka kvadranter ligger lösningarna?'), (r' Vilken standardvinkel har sinusvärdet \(\frac12\)?', '')], ratt=['210', '330'])
D('1.108', 'd', (r'4\cos x=0', r'4\cos x=2\sqrt2'), [(r'\[\cos x=0\]', r'\[\cos x=\frac{\sqrt2}{2}\]'), ('Cosinus är noll rakt upp och rakt ned', r'Referensvinkel \(45^\circ\), cosinus positiv i första och fjärde kvadranten'),
  (r'x=90^\circ,\quad x=270^\circ', r'x=45^\circ,\quad x=360^\circ-45^\circ=315^\circ'), (r'\(x=90^\circ\) eller \(x=270^\circ\)', r'\(x=45^\circ\) eller \(x=315^\circ\)')], ratt=[45, 315])
D('1.299', 'b', (r'2\cos x+\sqrt3=0', r'2\cos x+\sqrt2=0'), [(r'Flytta över \(\sqrt3\)', r'Flytta över \(\sqrt2\)'), (r'\cos x=-\frac{\sqrt3}{2}', r'\cos x=-\frac{\sqrt2}{2}'), (r'Referensvinkel \(30^\circ\)', r'Referensvinkel \(45^\circ\)'),
  (r'x=180^\circ-30^\circ=150^\circ,\quad x=180^\circ+30^\circ=210^\circ', r'x=180^\circ-45^\circ=135^\circ,\quad x=180^\circ+45^\circ=225^\circ'), (r'\(x=150^\circ\) eller \(x=210^\circ\)', r'\(x=135^\circ\) eller \(x=225^\circ\)')], ratt=['135', '225'])
K('1.203', [(r'\sin2x=-\sin x', r'\sin2x=-\sqrt2\sin x'), (r'2\sin x\cos x+\sin x=0', r'2\sin x\cos x+\sqrt2\sin x=0'), (r'(2\cos x+1)', r'(2\cos x+\sqrt2)'), (r'\cos x=-\tfrac12', r'\cos x=-\tfrac{\sqrt2}{2}'),
            (r'\[x=120^\circ,\ 240^\circ\]', r'\[x=135^\circ,\ 225^\circ\]'), (r'\(x=0^\circ,\ 120^\circ,\ 180^\circ\) och \(240^\circ\)', r'\(x=0^\circ,\ 135^\circ,\ 180^\circ\) och \(225^\circ\)')], ratt=[0, '135', '180', '225'])
K('1.765', [(r'\(\cos^2x-\sin^2x=0\) för', r'\(\cos^2x-\sin^2x=\dfrac12\) för'), (r'\cos^2x-\sin^2x=0\ \Leftrightarrow\ \cos2x=0', r'\cos^2x-\sin^2x=\frac12\ \Leftrightarrow\ \cos2x=\frac12'),
            (r'Cosinus är noll vid \(90^\circ\) plus halva varv', r'Cosinus är \(\tfrac12\) vid \(\pm60^\circ\) plus hela varv'), (r'2x=90^\circ+n\cdot180^\circ', r'2x=\pm60^\circ+n\cdot360^\circ'), (r'x=45^\circ+n\cdot90^\circ', r'x=\pm30^\circ+n\cdot180^\circ'),
            (r'x=45^\circ,\ 135^\circ,\ 225^\circ,\ 315^\circ', r'x=30^\circ,\ 150^\circ,\ 210^\circ,\ 330^\circ'), (r'\(x=135^\circ\)', r'\(x=150^\circ\)'), (r'\cos^2135^\circ=\sin^2135^\circ=\frac12', r'\cos^2150^\circ-\sin^2150^\circ=\frac34-\frac14=\frac12'),
            (r'\(x=45^\circ\), \(135^\circ\), \(225^\circ\) och \(315^\circ\)', r'\(x=30^\circ\), \(150^\circ\), \(210^\circ\) och \(330^\circ\)')], ratt=[30, 150, 210, 330])

# Perioder, förskjutning och radianer
K('1.522', [(r'\tan(2x)', r'\tan\left(\dfrac{x}{3}\right)'), (r'Vinkeln är \(2x\), så \(x\) behöver bara öka hälften så mycket.', r'Vinkeln är \(\frac{x}{3}\), så \(x\) måste öka tre gånger så mycket.'), (r'\(\frac\pi2\)', r'\(3\pi\)'),
            (r'Hur mycket fortare går vinkeln \(2x\) ett varv?', r'Hur mycket måste \(x\) öka för att \(\frac{x}{3}\) ska öka lika mycket?')], ratt='3*pi')
D('1.73', 'a', ('perioden i radianer', 'perioden i radianer'), [(r'\(k=2\)', r'\(k=3\)'), (r'\(\frac\pi2\)', r'\(\frac\pi3\)'), ('faktorn 2', 'faktorn 3')], ratt='pi/3')
D('1.73', 'b', ('två lodräta asymptoter närmast origo', 'de två lodräta asymptoterna närmast origo'), [(r'2x=\frac\pi2+n\pi\quad\Leftrightarrow\quad x=\frac\pi4+n\cdot\frac\pi2', r'3x=\frac\pi2+n\pi\quad\Leftrightarrow\quad x=\frac\pi6+n\cdot\frac\pi3'),
  (r'\(x=-\frac\pi4\) och \(x=\frac\pi4\)', r'\(x=-\frac\pi6\) och \(x=\frac\pi6\)'), (r'Vad ska \(2x\)', r'Vad ska \(3x\)')], ratt=['-pi/6', 'pi/6'])
D('1.56', 'a', ('Bestäm perioden', 'Bestäm perioden'), [(r'\(k=2\)', r'\(k=4\)'), (r'\(\frac\pi2\)', r'\(\frac\pi4\)'), ('faktorn 2', 'faktorn 4')], ratt='pi/4')
D('1.56', 'b', ('de två lodräta asymptoterna', 'de två lodräta asymptoterna'), [(r'2x=\frac\pi2+n\pi\quad\Leftrightarrow\quad x=\frac\pi4+n\cdot\frac\pi2', r'4x=\frac\pi2+n\pi\quad\Leftrightarrow\quad x=\frac\pi8+n\cdot\frac\pi4'),
  (r'\(x=-\frac\pi4\) och \(x=\frac\pi4\)', r'\(x=-\frac\pi8\) och \(x=\frac\pi8\)'), (r'Vad ska \(2x\)', r'Vad ska \(4x\)')], ratt=['-pi/8', 'pi/8'])
q = n.kopia('1.56')
for a, b in ((r'\left(\dfrac{\pi}{8}\right)', r'\left(\dfrac{\pi}{12}\right)'), (r'Sätt in \(x=\frac\pi8\)', r'Sätt in \(x=\frac\pi{12}\)'), (r'f\left(\frac\pi8\right)=\tan\left(2\cdot\frac\pi8\right)=\tan\frac\pi4=1', r'f\left(\frac\pi{12}\right)=\tan\left(4\cdot\frac\pi{12}\right)=\tan\frac\pi3=\sqrt3'),
             (r'\(f\left(\frac\pi8\right)=1\)', r'\(f\left(\frac\pi{12}\right)=\sqrt3\)'), (r'\(2x\) när \(x=\frac{\pi}{8}\)', r'\(4x\) när \(x=\frac{\pi}{12}\)')):
    for f in ('t', 's'):
        q[f] = q[f].replace(a, b)
    for f in ('fraga', 's', 'ledtrad'):
        q['spelDelar'][2][f] = q['spelDelar'][2][f].replace(a, b)
q['rättSvar'][2] = 'sqrt(3)'
q['svarFormat'][2] = 'uttryck'
if q != n.kopia('1.56'):
    n.byt(q)
for uid, ny in (('1.56', r'\tan(4x)'), ('1.73', r'\tan(3x)')):
    q = n.kopia(uid)
    for f in ('t', 'spelIntro'):
        q[f] = q[f].replace(r'f(x)=\tan(2x)', 'f(x)=' + ny)
    q['ledtrad'] = q['ledtrad'].replace('faktorn 2', 'faktorn 3')
    if q != n.kopia(uid):
        n.byt(q)
K('1.543', [(r'\sin\left(x-\dfrac{\pi}{3}\right)', r'\sin\left(x+\dfrac{\pi}{6}\right)'), (r'\(\sin(x-c)\) är förskjuten \(c\) åt höger', r'\(\sin(x+c)\) är förskjuten \(c\) åt vänster'),
            (r'\(\sin\left(x-\frac\pi3\right)\) är 0 först när \(x=\frac\pi3\). Alla punkter hamnar \(\frac\pi3\) längre åt höger.', r'\(\sin\left(x+\frac\pi6\right)\) är 0 redan när \(x=-\frac\pi6\). Alla punkter hamnar \(\frac\pi6\) längre åt vänster.'),
            (r'förskjuten \(\frac\pi3\) åt höger', r'förskjuten \(\frac\pi6\) åt vänster')], ratt='-pi/6', kgInstruktion='Skriv en förskjutning åt höger som ett positivt tal och en förskjutning åt vänster som ett negativt tal.')
K('1.261', [(r'\(210^\circ\)', r'\(140^\circ\)'), (r'210^\circ\cdot', r'140^\circ\cdot'), (r'\frac{210}{180}\pi=\frac{7\pi}{6}', r'\frac{140}{180}\pi=\frac{7\pi}{9}'), (r'\(\frac{7\pi}{6}\)', r'\(\frac{7\pi}{9}\)'), (r'\(30^\circ\)', r'\(20^\circ\)')], ratt='7*pi/9')
K('1.262', [(r'\(330^\circ\)', r'\(340^\circ\)'), (r'330^\circ\cdot', r'340^\circ\cdot'), (r'\frac{330}{180}\pi=\frac{11\pi}{6}', r'\frac{340}{180}\pi=\frac{17\pi}{9}'), (r'\(\frac{11\pi}{6}\)', r'\(\frac{17\pi}{9}\)'), (r'\(30^\circ\)', r'\(20^\circ\)')], ratt='17*pi/9')
K('1.280', [(r'\dfrac{5\pi}{12}', r'\dfrac{7\pi}{18}'), (r'\frac{5\pi}{12}', r'\frac{7\pi}{18}'), (r'=75^\circ', r'=70^\circ'), (r'\(75^\circ\)', r'\(70^\circ\)'), ('en tolftedel', 'en artondel')], ratt=70)
K('4.696', [(r'Förenkla \(i^{-1}\)', r'Förenkla \(i^{-3}\)'), (r'\(a^{-1}=\frac1a\)', r'\(a^{-n}=\frac{1}{a^n}\)'), (r'\[i^{-1}=\frac1i\]', r'\[i^{-3}=\frac{1}{i^3}=\frac{1}{-i}\]'), (r'så att nämnaren blir \(i^2=-1\)', r'så att nämnaren blir \(-i^2=1\)'),
            (r'\frac1i=\frac{i}{i\cdot i}=\frac{i}{i^2}=\frac{i}{-1}=-i', r'\frac{1}{-i}=\frac{i}{-i\cdot i}=\frac{i}{-i^2}=\frac{i}{1}=i'), (r'\(i\cdot i^{-1}\) ska bli 1', r'\(i^3\cdot i^{-3}\) ska bli 1'), (r'i\cdot(-i)=-i^2=-(-1)=1', r'i^3\cdot i=i^4=1'),
            (r'\(i^{-1}=-i\)', r'\(i^{-3}=i\)'), (r'Hur skrivs \(i^{-1}\) som ett bråk?', r'Hur skrivs \(i^{-3}\) som ett bråk?')], ratt='i')
q = n.kopia('1.316')
q['ledtrad'] = q['ledtrad'].replace('Vilken ekvation ska skrivas om först?', 'Vilka ekvationer ska skrivas om först?')
if q != n.kopia('1.316'):
    n.byt(q)
n.spara(SKRIV)
