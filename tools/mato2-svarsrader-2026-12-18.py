r"""Ma4 (BANKMATO2): svarsrad i facit som saknar den (2026-12-18).

FACITMALL kräver en svarsrad (<p class="facit-svar"><strong>Svar:</strong> …</p>) sist i varje facit och en per del.
1177 facit och 1278 deluppgifter i spelläget saknade den i Ma4. Arbetet görs kapitel för kapitel. Skriptet kan köras
om: varje steg hoppar över det som redan är gjort, så SVAR och SPEL kan fyllas på för nästa kapitel.

Steg:
- Rättelser (ERSATT) och nya facit (FACIT) för enskilda kort.
- Fem facit med felaktiga delmärken byggs om (OMDELA).
- Steglistor utanför sin facit-del flyttas in i delen (svarsrader.bygg_om).
- Svarsrader utan ledet ”Svar:” får standardformen, och ”Svar:” i ett vanligt stycke får klassen facit-svar.
- Handskrivna svar (SVAR), och svar till deluppgifterna i spelläget (SPEL eller motsvarande del i huvudfacit).

  python -X utf8 tools/mato2-svarsrader-2026-12-18.py [--skriv] [--visa]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402
from svarsrader import (alla_li, bygg, bygg_om, delsvar, lagg_till, normalisera, packa_upp, slut_div, svar_ur_steg, svarsrad)  # noqa: E402

SVAR = {
    # kapitel 1: trigonometri
    '1.04': r'\(A=\left(\frac{\sqrt3}{2},\frac12\right)\), \(B=\left(-\frac12,\frac{\sqrt3}{2}\right)\) och \(C=\left(-\frac{\sqrt2}{2},-\frac{\sqrt2}{2}\right)\).',
    '1.445': r'\(\cos(180^\circ-v)=-\cos v\) och \(\sin(180^\circ-v)=\sin v\), så punkterna har samma \(y\)-koordinat och motsatta \(x\)-koordinater.',
    '1.28': r'\(\frac{1-\cos2x}{\sin2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.42': r'\(\frac{1-\cos 2x}{\sin 2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.50': r'Likheten gäller där \(1+\cos x\ne0\) och \(\sin x\ne0\), alltså för \(x\ne 180^\circ n\). För de övriga \(x\) är något av leden odefinierat.',
    '1.87': r'\(\frac{1-\cos 2x}{\sin 2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.120': r'\(\frac{\sin2x}{2\cos x}=\frac{2\sin x\cos x}{2\cos x}=\sin x\) när \(\cos x\ne0\).',
    '1.123': r'\(\frac{\sin x+\tan x}{1+\cos x}=\frac{\sin x(1+\cos x)}{\cos x(1+\cos x)}=\tan x\).',
    '1.510': r'\(\frac{1-\cos2x}{\sin2x}=\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).',
    '1.209': r'Alva har inte tagit med att \(\cos x\ne0\). Förenklingen gäller för alla \(x\) utom \(x=90^\circ+180^\circ k\).',
    '1.210': r'Division av \(\sin^2x+\cos^2x=1\) med \(\cos^2x\) ger \(\tan^2x+1=\frac{1}{\cos^2x}\).',
    '1.213': r'\(\frac{\sin2x}{1+\cos2x}=\frac{2\sin x\cos x}{2\cos^2x}=\tan x\).',
    '1.217': r'Termerna \(\cos x\sin y\) tar ut varandra, så summan är \(2\sin x\cos y\).',
    '1.218': r'Termerna \(\cos x\cos y\) tar ut varandra, så skillnaden är \(2\sin x\sin y\).',
    '1.251': r'Uttrycket är inte definierat för \(x=90^\circ+180^\circ k\), eftersom nämnaren \(\cos x\) då är 0.',
    '1.256': r'\(\sin(x+y)+\sin(x-y)=2\sin x\cos y\), och division med 2 ger identiteten.',
    '1.257': r'Termerna \(\sin x\sin y\) tar ut varandra, så summan är \(2\cos x\cos y\).',
    '1.274': r'\(\cos^4x-\sin^4x=(\cos^2x-\sin^2x)\cdot1=\cos2x\).',
    '1.282': r'\(\sin^2x\cos^2y-\cos^2x\sin^2y=\sin^2x-\sin^2y\).',
    '1.293': r'Elias har fel tecken. Rätt formel är \(\sin^2x=\frac{1-\cos2x}{2}\).',
    '1.536': r'Båda leden är definierade för alla \(x\) utom \(x=90^\circ+180^\circ k\), där \(\cos x=0\).',
    '1.542': r'Maja har fel. Likheten gäller för \(x\ne180^\circ k\), där \(\sin x\ne0\).',
    '1.24': r'0 lösningar om \(a\gt\frac{17}{8}\) eller \(a\lt-1\), 2 om \(a=\frac{17}{8}\), 4 om \(1\lt a\lt\frac{17}{8}\), 3 om \(a=1\), 2 om \(-1\lt a\lt1\) och 1 om \(a=-1\).',
    '1.32': r'\(-2\lt a\lt2\).',
    '1.89': r'0 lösningar om \(|B|\lt1\), 2 om \(|B|=1\) och 4 om \(|B|\gt1\).',
    '1.546': r'\(a=-1\) eller \(a=1\).',
    '1.94': r'0 lösningar om \(|B|\lt5\), 2 om \(|B|=5\) och 4 om \(|B|\gt5\).',
    '1.208': r'0 lösningar om \(|a|\lt1\), 1 om \(|a|=1\) och 2 om \(|a|\gt1\).',
    '1.278': r'\(a=-1\) eller \(a=1\).',
    '1.548': r'\(a=-1\) eller \(a=1\).',
    '1.687': r'\(\theta=45^\circ\).',
    '1.688': r'\(x=45^\circ\) eller \(x=225^\circ\).',
    '1.689': r'\(\cos v=0{,}8\).',
    '1.690': r'\(\sin2v=0{,}96\).',
    '1.691': r'4 lösningar.',
    '1.692': r'4 sekunder per varv.',
    # kapitel 2: trigonometriska funktioner och derivator
    '1.15': r'0 lösningar om \(|a|\lt\sqrt3\), 1 lösning om \(|a|=\sqrt3\) och 2 lösningar om \(|a|\gt\sqrt3\).',
    '1.341': r'\(x=0\) och \(x\approx2{,}645\).',
    '1.342': r'\(x\approx1{,}011\), \(x\approx2{,}979\) och \(x\approx4{,}203\).',
    '1.343': r'\(x\approx178{,}314^\circ\).',
    '1.344': r'\(x=0\) och \(x\approx5{,}175\).',
    '1.162': [r'\(x=\frac{5\pi}{2}\).',
              r'Skissen ska visa en cosinuskurva med perioden \(\pi\) och amplituden 1 som börjar i \((0,1)\).'],
    '1.163': [r'\(x=\frac{3\pi}{2}\).',
              r'Skissen ska visa sinuskurvan förskjuten \(\frac\pi2\) åt höger: perioden \(2\pi\), amplituden 1 och startpunkten \((0,-1)\).'],
    '1.10': [r'Perioden är \(\frac\pi2\).', r'\(x=-\frac\pi4\) och \(x=\frac\pi4\).', r'\(f\left(\frac\pi8\right)=1\).'],
    '1.17': r'a) Amplituden är 2. b) Perioden är \(\frac{2\pi}{3}\). c) \(\frac\pi6\) åt höger. d) \(y=1\).',
    '1.23': [r'Grafen förskjuts \(\frac\pi3\) åt höger.', r'Grafen sträcks vertikalt med faktorn 2, så amplituden blir 2.',
             r'Grafen förskjuts 4 enheter nedåt.'],
    '1.30': [r'Perioden är \(\frac\pi2\).', r'Till exempel \(x=0\). Alla nollställen är \(x=n\cdot\frac\pi2\).',
             r'\(x=-\frac\pi4\) och \(x=\frac\pi4\).', r'Funktionen är udda.'],
    '1.157': [r'Perioden är \(4\pi\).', r'Minsta värdet är \(-5\).'],
    '1.159': [r'Perioden är \(\frac\pi2\).', r'Minsta värdet är \(-5\).'],
    '1.44': [r'\(\frac\pi3\), alltså \(\frac\pi3\) åt höger.', r'\(-\frac\pi4\), alltså \(\frac\pi4\) åt vänster.',
             r'\(\frac\pi6\), alltså \(\frac\pi6\) åt höger.', r'\(\frac\pi2\), alltså \(\frac\pi2\) åt höger.'],
    '1.48': [r'\(R=13\).', r'\(v=\arctan\frac{12}{5}\approx1{,}176\).', r'Största värdet är 13 och minsta värdet är \(-13\).'],
    '1.53': [r'\(A=3\), \(k=\frac12\) och \(B=2\).',
             r'\(x\approx4{,}601\) och \(x\approx7{,}965\), exakt \(x=2\alpha\) och \(x=4\pi-2\alpha\) där \(\alpha=\arccos\left(-\frac23\right)\).'],
    '1.54': r'\(A=2\), \(k=\frac\pi4\) och \(B=3{,}5\), alltså \(h(t)=2\sin\frac{\pi t}{4}+3{,}5\).',
    '1.55': r'\(A=6\), \(k=\frac{\pi}{12}\) och \(B=18\), alltså \(T(t)=6\cos\frac{\pi t}{12}+18\).',
    '1.56': r'a) Perioden är \(\frac\pi2\). b) \(x=-\frac\pi4\) och \(x=\frac\pi4\). c) \(f\left(\frac\pi8\right)=1\).',
    '1.160': [r'Perioden är 8.', r'Minsta värdet är \(-5\).'],
    '1.73': r'a) Perioden är \(\frac\pi2\). b) \(x=-\frac\pi4\) och \(x=\frac\pi4\).',
    '1.74': r'\(f(x)=4\sin x+3\).',
    '1.77': r'\(A=2\), \(k=1\), \(c=\frac\pi3\) och \(B=3\), alltså \(f(x)=2\cos\left(x-\frac\pi3\right)+3\).',
    '1.84': [r'Amplituden är 6, perioden \(\frac{2\pi}{3}\) och medellinjen \(y=-2\).',
             r'Amplituden är 2, perioden \(8\pi\) och medellinjen \(y=5\).',
             r'Amplituden är \(\frac12\), perioden \(\frac{2\pi}{5}\) och medellinjen \(y=0\).',
             r'Amplituden är 4, perioden \(\pi\) och medellinjen \(y=7\).'],
    '1.158': [r'Perioden är \(\frac{2\pi}{3}\).', r'Minsta värdet är 3.'],
    '1.161': [r'\(x=3\pi\).', r'Skissen ska visa en sinuskurva med perioden \(4\pi\) och amplituden 1, med nollställen där \(x=2n\pi\).'],
    '1.332': r'\(0{,}018\lt x\lt1{,}482\) eller \(7{,}872\lt x\lt9{,}336\).',
    '1.164': [r'\(x=3\pi\).', r'Skissen ska visa en cosinuskurva med perioden \(8\pi\) och amplituden 1 som börjar i \((0,1)\).'],
    '1.91': [r'Till exempel \(y=3\sin x+4\).', r'Till exempel \(y=5\sin 2x-1\).', r'Till exempel \(y=2\sin\frac x2\).'],
    '1.98': [r'\(\frac\pi3\).', r'\(\frac\pi4\).', r'\(\frac\pi6\).', r'\(-\frac\pi8\), alltså \(\frac\pi8\) åt vänster.'],
    '1.100': r'\(A=2\), \(k=2\) och \(B=3\), alltså \(f(x)=2\sin 2x+3\).',
    '1.104': [r'\(y=2\sin\left(3\left(x-\frac\pi3\right)\right)\).', r'\(y=4\cos\left(2\left(x+\frac\pi4\right)\right)-1\).',
              r'\(y=\sin\left(5\left(x-\frac{\pi}{10}\right)\right)\).', r'\(y=3\cos\left(4\left(x-\frac\pi4\right)\right)+2\).'],
    '1.111': r'\(x=\frac{7\pi}{24}+n\cdot\frac\pi2\), där \(n\) är ett heltal.',
    '1.128': [r'Största vattenståndet är 4,3 m.', r'Perioden är 12 h.', r'Vid \(t=2\) h.'],
    '1.333': r'\(x\approx0{,}313\) och \(x\approx1{,}488\).',
    '1.550': [r'Största värdet är \(\sqrt2\).', r'\(x=\frac{3\pi}{4}\).'],
    '1.165': [r'\(x=\frac{2\pi}{3}\).', r'Skissen ska visa samma kurva som \(y=\sin 3x\) men med amplituden 2: perioden \(\frac{2\pi}{3}\) och största värdet 2.'],
    '1.150': [r'\(E(x)=2\sin\left(x+\frac\pi6\right)\).', r'Största värdet är 2.', r'\(x=0\) eller \(x=\frac{2\pi}{3}\).'],
    '1.544': r'Grafen är förskjuten \(\frac\pi4\) åt vänster, alltså är fasförskjutningen \(-\frac\pi4\).',
    '1.152': r'\(c=-\frac\pi4\).',
    '1.520': r'Till exempel \(f(x)=2+5\sin\frac{x-\pi}{2}\).',
    '1.153': r'\(f(x)=2\sin\left(x-\frac\pi3\right)+1\).',
    '1.154': [r'Perioden är \(\frac\pi3\).', r'\(x=-\frac\pi6\) och \(x=\frac\pi6\).', r'\(x=n\cdot\frac\pi3\), där \(n\) är ett heltal.'],
    '1.526': r'\(b=4\).',
    '1.155': [r'Perioden är \(\frac\pi3\).', r'Perioden är \(2\pi\).', r'\(x=-\frac\pi2\) och \(x=\frac\pi2\).',
              r'\(x=-\frac\pi4\) och \(x=\frac\pi4\).'],
    '1.527': r'\(t=4\).',
    '1.179': r'Kurvan har perioden \(\pi\): nollställen där \(x=0,\ \frac\pi2,\ \pi,\ \frac{3\pi}2,\ 2\pi\), maximum 1 där \(x=\frac\pi4\) och \(x=\frac{5\pi}4\) och minimum \(-1\) där \(x=\frac{3\pi}4\) och \(x=\frac{7\pi}4\).',
    '1.180': r'Kurvan börjar i \((0,1)\), har nollställen där \(x=\pi\) och \(x=3\pi\), minimum \(-1\) där \(x=2\pi\) och maximum 1 igen där \(x=4\pi\).',
    '1.181': r'Kurvan har amplituden 2: nollställen där \(x=0\), \(x=\pi\) och \(x=2\pi\), maximum 2 där \(x=\frac\pi2\) och minimum \(-2\) där \(x=\frac{3\pi}{2}\).',
    '1.334': r'\((0{,}216;\ 1{,}483)\) och \((10{,}256;\ 1{,}483)\).',
    '1.182': r'Kurvan har medellinjen \(y=1\) och amplituden 2: maximum 3 där \(x=0\) och \(x=2\pi\) och minimum \(-1\) där \(x=\pi\).',
    '1.183': r'Kurvan har nollställen där \(x=\frac\pi3\) och \(x=\frac{4\pi}{3}\), maximum 1 där \(x=\frac{5\pi}{6}\) och minimum \(-1\) där \(x=\frac{11\pi}{6}\).',
    '1.184': r'Kurvan har amplituden 2 och perioden \(\pi\): minimum \(-2\) där \(x=0,\ \pi,\ 2\pi\) och maximum 2 där \(x=\frac\pi2\) och \(x=\frac{3\pi}{2}\).',
    '1.185': r'Kurvan har medellinjen \(y=-1\), amplituden 3 och perioden \(4\pi\): maximum 2 där \(x=\pi\) och minimum \(-4\) där \(x=3\pi\).',
    '1.186': r'Kurvan har medellinjen \(y=1\), amplituden 2 och perioden \(2\pi\): minimum \(-1\) där \(x=\frac{3\pi}{4}\) och maximum 3 där \(x=\frac{7\pi}{4}\).',
    '1.187': r'Kurvan har amplituden 1 och perioden \(\pi\), så två hela perioder ryms mellan 0 och \(2\pi\).',
    '1.188': r'Kurvan har amplituden 1 och perioden \(4\pi\): den börjar i \((0,1)\), har minimum \(-1\) där \(x=2\pi\) och maximum 1 igen där \(x=4\pi\).',
    '1.221': r'Kurvan har perioden \(2\pi\) och medellinjen \(y=0\). Största värdet är 2 och minsta värdet är \(-2\).',
    '1.222': r'Kurvan har perioden \(2\pi\) och medellinjen \(y=-1\). Största värdet är 2 och minsta värdet är \(-4\).',
    '1.223': r'Kurvan har perioden \(\pi\) och medellinjen \(y=0\). Största värdet är 1 och minsta värdet är \(-1\).',
    '1.224': r'Kurvan har perioden \(\frac{2\pi}{3}\) och medellinjen \(y=0\). Största värdet är 2 och minsta värdet är \(-2\).',
    '1.225': r'Kurvan har perioden \(2\pi\) och medellinjen \(y=1\). Största värdet är 3 och minsta värdet är \(-1\).',
    '1.226': r'Kurvan har perioden \(\pi\) och medellinjen \(y=2\). Största värdet är 3 och minsta värdet är 1.',
    '1.521': r'Grafen till \(g\) fås genom att grafen till \(f\) flyttas \(\frac\pi3\) åt höger.',
    '1.545': r'\(c=1\).',
    '1.227': r'Kurvan har perioden \(2\pi\) och medellinjen \(y=0\). Största värdet är 3 och minsta värdet är \(-3\).',
    '1.228': r'Kurvan har perioden \(2\pi\) och medellinjen \(y=1\). Största värdet är 3 och minsta värdet är \(-1\).',
    '1.229': r'Kurvan har perioden \(4\pi\) och medellinjen \(y=0\). Största värdet är 1 och minsta värdet är \(-1\).',
    '1.335': r'Största värdet är ungefär 1,661, där \(x\approx0{,}680\).',
    '1.551': r'\(y=4\sin\left(x+\frac\pi3\right)\).',
    '1.230': r'Kurvan har perioden \(\pi\) och medellinjen \(y=1\). Största värdet är 3 och minsta värdet är \(-1\).',
    '1.231': r'Kurvan har perioden \(\pi\) och medellinjen \(y=2\). Största värdet är 5 och minsta värdet är \(-1\).',
    '1.232': r'Kurvan har perioden \(4\pi\) och medellinjen \(y=-2\). Största värdet är 2 och minsta värdet är \(-6\).',
    '1.269': r'\(a=4\), \(b=2\) och \(d=3\).',
    '1.270': r'\(x=\frac\pi4\) och \(x=\frac{5\pi}{4}\).',
    '1.275': r'Till exempel \(y=3\sin 4x\).',
    '1.276': r'Kurvan har perioden \(\pi\) och medellinjen \(y=-1\). Största värdet är 1 och minsta värdet är \(-3\).',
    '1.291': [r'Amplituden är 3.', r'Perioden är \(\pi\).', r'Medellinjen är \(y=-1\).', r'Största värdet är 2 och minsta värdet är \(-4\).'],
    '1.292': r'\(A=3\), \(k=\frac12\) och \(m=4\).',
    '1.295': r'Kurvan går genom \((0,0)\), \(\left(\frac\pi2,2\right)\), \((\pi,0)\), \(\left(\frac{3\pi}{2},-2\right)\) och \((2\pi,0)\).',
    '1.296': r'Kurvan har perioden \(\pi\): nollställen där \(x=0,\ \frac\pi2,\ \pi,\ \frac{3\pi}2,\ 2\pi\), maximum 1 där \(x=\frac\pi4\) och \(x=\frac{5\pi}4\) och minimum \(-1\) där \(x=\frac{3\pi}4\) och \(x=\frac{7\pi}4\).',
    '1.297': [r'Amplituden är 2.', r'Perioden är \(\frac{2\pi}{3}\).', r'Medellinjen är \(y=4\).', r'Största värdet är 6 och minsta värdet är 2.'],
    '1.298': r'\(f(x)=1+4\sin\frac x3\).',
    '1.309': r'\(a=7\) och \(|b|=4\). Perioden är 12.',
    '1.322': r'\(f(x)=1+2\cos 2x\).',
    '1.27': [r'\(\frac\pi6\).', r'\(\frac{3\pi}{4}\).', r'\(150^\circ\).', r'\(80{,}2^\circ\).'],
    '1.40': [r'1,5 rad.', r'\(85{,}9^\circ\).'],
    '1.450': r'\(80{,}2^\circ\).',
    '1.57': r'\(15\pi\) rad.',
    '1.453': r'\(\frac\pi3\) rad.',
    '1.86': [r'Båglängden är 7,2 cm.', r'Arean är 21,6 cm².'],
    '1.455': r'\(\frac{2\pi}{5}\) rad/s.',
    '1.114': [r'\(\frac{2\pi}{5}\) rad.', r'\(\frac{11\pi}{6}\) rad.', r'\(105^\circ\).', r'\(330^\circ\).'],
    '1.456': r'1,2 m/s.',
    '1.118': r'a) \(\frac{2\pi}{3}\) rad. b) \(4\pi\approx12{,}6\) cm. c) \(12\pi\approx37{,}7\) cm².',
    '1.124': [r'\(4\pi\approx12{,}6\) cm.', r'\(12\pi\approx37{,}7\) cm².', r'2,5 rad.'],
    '1.166': r'a) \(\frac\pi6\) rad. b) \(\frac{3\pi}{4}\) rad. c) \(\frac{5\pi}{4}\) rad. d) \(\frac{5\pi}{3}\) rad.',
    '1.460': r'\(\frac{2\pi}{3}\) rad.',
    '1.171': [r'\(210^\circ\).', r'\(300^\circ\).', r'\(\frac{7\pi}{6}\) rad.', r'\(\frac{11\pi}{6}\) rad.'],
    '1.173': [r'\(7\pi\) rad.', r'Ungefär 7,04 m.'],
    '1.467': r'1,5 gånger längre.',
    '1.468': r'\(3\sqrt{10}\) cm.',
    '1.264': r'\(\frac{4\pi}{5}\) rad.',
    '1.472': r'\(\pi\) rad.',
    '1.286': [r'\(\frac{4\pi}{3}\) rad.', r'\(\frac{7\pi}{4}\) rad.', r'\(126^\circ\).', r'\(165^\circ\).'],
    '1.473': r'8 cm.',
    '1.287': [r'\(\frac43\) rad.', r'54 cm².'],
    '1.306': [r'\(b=\frac{5\pi}{3}\approx5{,}24\).', r'\(b=10\pi\approx31{,}4\).', r'\(b=5\).', r'\(b=6\pi\approx18{,}8\).'],
    '1.475': r'4,0 rad/s.',
    '1.307': r'\(\frac53\) rad.',
    '1.476': r'6 s.',
    '1.319': [r'\(2\pi\approx6{,}28\) cm.', r'\(5\pi\approx15{,}7\) cm.', r'\(\frac{15\pi}{2}\approx23{,}6\) cm.', r'12 cm.'],
    '1.324': [r'\(\frac{49\pi}{12}\approx12{,}8\) cm².', r'\(\frac{49\pi}{4}\approx38{,}5\) cm².', r'\(\frac{49\pi}{3}\approx51{,}3\) cm².', r'36,75 cm².'],
    '1.478': r'Den större sektorn har dubbelt så lång båge och dubbelt så stor area, eftersom både \(s=rv\) och \(A=\frac12r^2v\) är proportionella mot \(v\).',
    '1.325': r'a) Radien är 6 cm. b) \(\frac43\) rad.',
    '1.479': r'2 rad.',
    '1.481': r'Minsta värdet är 2,1.',
    '1.47': r'a) Till exempel \(T(t)=16+6\sin\left(\frac{\pi}{12}(t-6)\right)\). b) Modellen ger \(T(9)=16+3\sqrt2\approx20{,}2\) °C, så mätningen stämmer nästan men inte exakt med modellen.',
    '1.60': [r'\(\tan v=\frac{x}{12}\) i den rätvinkliga triangeln, alltså \(x=12\tan v\).', r'\(v\approx59{,}0^\circ\).'],
    '1.336': r'a) \(2{,}602\lt t\lt6{,}398\) och \(14{,}602\lt t\lt18{,}398\). b) Ungefär 7,59 h.',
    '1.483': r'\(t=1{,}5\).',
    '1.90': r'a) \(h(t)=19+16\sin\frac{\pi t}{20}\). b) \(t\approx4{,}83\) s.',
    '1.486': r'\(\frac{\pi\sqrt2}{6}\approx0{,}74\) °C/h.',
    '1.97': [r'\(\tan v=\frac{x}{20}\) i den rätvinkliga triangeln, alltså \(x=20\tan v\).', r'\(x\approx14{,}0\) m.', r'\(v\approx56{,}3^\circ\).'],
    '1.487': [r'Skillnaden är 10 m.', r"\(h'(3)=-\frac{5\pi}{6}\) m/h."],
    '1.337': r'Ungefär mellan dag 124 och dag 218.',
    '1.129': r'a) \(h(t)=18\cos\left(\frac\pi6(t-4)\right)+28\). b) 4 h.',
    '1.169': [r'Största djupet är 3,2 m och minsta djupet 1,6 m.', r'Klockan 01.00.',
              r'Perioden är 12 timmar, alltså upprepas djupets variation var 12:e timme.'],
    '1.490': r'\(D=20\), \(A=6\) och \(c=15\).',
    '1.170': r'\(m=16\), \(A=4\) och \(c=15\).',
    '1.174': [r'Medellinjen är \(y=7\).', r'Amplituden är 3.', r'Perioden är 8.'],
    '1.492': r'Ungefär dag 355.',
    '1.175': r'Till exempel \(f(t)=12+6\sin\left(\frac{\pi}{5}(t-2)\right)\).',
    '1.493': r'\(t=7\).',
    '1.338': r'\(t\approx10{,}69\) s och \(t\approx35{,}31\) s.',
    '1.494': r'\(t=0{,}015\) s.',
    '1.176': r'\(t=\frac{40}{3}\approx13{,}3\) s och \(t=\frac{80}{3}\approx26{,}7\) s.',
    '1.495': r'90 tidsenheter, alltså en period.',
    '1.177': r'\(t=0{,}75\). Sensorerna visar samma värde var 3:e tidsenhet, eftersom tangens har perioden \(\pi\), vilket här motsvarar 3 tidsenheter.',
    '1.265': [r'Största höjden är 26 m och minsta höjden 2 m.', r'Ett varv tar 40 s.', r'\(t=10\) s.'],
    '1.497': r"\(T'(6)=0\).",
    '1.266': r'Till exempel \(T(t)=18+6\sin\left(\frac{\pi}{12}(t-9)\right)\).',
    '1.339': r'\(t\approx199{,}24\) och \(t\approx289{,}24\).',
    '1.498': r'\(t=1\).',
    '1.279': r'Amplituden är 4, perioden \(\frac{2\pi}{5}\) och det första positiva nollstället \(t=\frac\pi6\).',
    '1.499': r'50 %.',
    '1.283': r'\(a=7\) och \(b=4\).',
    '1.500': r'Modellen med perioden 12 h är mer sammanpressad horisontellt och förändras snabbast vid en passage genom medellinjen.',
    '1.501': r'Medellinjen är \(y=11\) och amplituden 6. Systemet \(D+A=17\), \(D-A=5\) har bara lösningen \(D=11\), \(A=6\).',
    '1.310': [r'Klockan 14.00.', r'Lägsta temperaturen är 13 °C.', r'18 °C.'],
    '1.340': r'Största våghöjden är ungefär 2,645, vid \(t\approx1{,}616\) s.',
    '1.311': [r'\(40\sqrt3\approx69{,}3\) m.', r"\(d'(2)=\frac{80\pi}{3}\approx83{,}8\) m/s."],
    '1.314': [r'Perioden är 8 s.', r'Största höjden är 2,15 m och minsta höjden 1,45 m.', r'\(t=2\) s.'],
    '1.315': r'Till exempel \(S(t)=12+6\cos\left(\frac{2\pi}{365}(t-172)\right)\).',
    '1.328': [r'Perioden är 6 s.', r'\(h(2)=1{,}0\) m.', r'\(t=1{,}5\) s.'],
    '1.506': r'2 tidsenheter, eftersom \(g(t)=f(t+2)\).',
    '1.329': r'Till exempel \(T(t)=14+6\cos\left(\frac{\pi}{12}(t-16)\right)\).',
    '2.07': [r'\(f(g(x))=9x^2-12x+5\).', r'\(g(f(x))=3x^2+1\).', r'Derivatan är 24.'],
    '2.09': [r'\(f(g(x))=\sqrt{x-3}\).', r'\(x\ge3\).', r'\(x=7\).'],
    '2.24': [r"\(f'(x)=18(3x-1)^5\).", r"\(g'(x)=10x(x^2+4)^4\).", r"\(h'(x)=\frac{1}{\sqrt{2x+7}}\).", r"\(p'(x)=6(5-2x)^{-4}\)."],
    '2.32': r"\(h'(1)=6\).",
    '2.35': r'Lutningen är 64.',
    '2.279': [r'\(x\approx0{,}829\), \(x\approx2{,}088\) och \(x\approx3{,}870\).', r"\(h'(x)\approx0{,}842\)."],
    '2.47': r'\(x=-2\) eller \(x=4\).',
    '2.61': [r'\(f(g(x))=\sqrt{x^2-3}\), definierad för \(x\le-\sqrt3\) eller \(x\ge\sqrt3\).',
             r'\(g(f(x))=x-3\), definierad för \(x\ge-1\).'],
    '2.63': r'\(x=0\).',
    '2.91': [r'\(f(g(x))=\sqrt{3x+3}\).', r'\(x\ge-1\).', r'\(f(g(2))=3\).'],
    '2.280': r'Maximipunkten är ungefär \((-1{,}111;\ 1{,}914)\).',
    '2.101': r"a) \(h'(x)=\frac{x}{\sqrt{1+x^2}}\). b) Leo har glömt att multiplicera med inre derivatan \(2x\).",
    '2.126': r"\(g(1)=4\) och \(g'(1)=12\).",
    '2.133': [r'\(20(5x+1)^3\).', r'\(\frac{3}{2\sqrt{3x+2}}\).', r'\(-4\sin 4x\).', r'\(-3e^{-3x}\).'],
    '2.143': r'\(a=1\).',
    '2.144': [r'\(g(x)=x^2-3x+2\).', r'\((2x-3)\cos(x^2-3x+2)\).'],
    '2.281': r'\(x\approx1{,}461\) och \(x\approx3{,}531\).',
    '2.172': [r"\(f'(x)=3(x^2-4x)^2(2x-4)\).", r'\(y=-54x+27\).'],
    '2.193': r"\(h'(2)=-\frac{3}{\sqrt{10}}\).",
    '2.451': r"\(f'(1)=12\).",
    '2.198': r"\(f'(x)=\frac{x\cos\sqrt{x^2+1}}{\sqrt{x^2+1}}\).",
    '2.209': [r'\(f(g(x))=\sin^2x+1\).', r'\(2\sin x\cos x=\sin 2x\).'],
    '2.210': [r'\(g(x)=x^2+1\).', r'\(2xe^{x^2+1}\).'],
    '2.452': r"\(f'(x)=6x(x^2+1)^2\cos\left((x^2+1)^3\right)\).",
    '2.283': r'Första maximipunkten är ungefär \((1{,}129;\ 1)\) och första minimipunkten ungefär \((3{,}875;\ -1)\).',
    '2.225': r"\(h'(2)=-20\).",
    '2.453': r'\(a=3\).',
    '2.228': r"\(f'(x)=2e^{\sin 2x}\cos 2x\).",
    '2.230': [r'\(f(g(x))=9x^2-1\).', r'Derivatan är \(18x\).', r'Derivatan är 36.'],
    '2.243': [r'\(f(g(x))=\sqrt{x^2+5}\).', r'\(\frac{x}{\sqrt{x^2+5}}\).', r'\(\frac23\).'],
    '2.247': [r'\(e^{x^2-3x}(2x-3)\).', r"\(f'(g(x))\) visar bara hur den yttre funktionen ändras. Den inre funktionen ändras också, och därför måste man multiplicera med \(g'(x)=2x-3\)."],
    '2.497': r'\((f\circ g)(3)=\sqrt{10}\).',
    '2.454': r"Ella har glömt att multiplicera med inre derivatan \(2x\). Rätt derivata är \(\frac{x}{\sqrt{1+x^2}}\).",
    '2.256': r'Till exempel \(f(x)=\sin(3x^2+1)\).',
    '2.18': [r"\(f'(x)=3\cos 3x\).", r"\(g'(x)=-20\sin 5x\).", r"\(h'(x)=\frac{2}{\cos^2 2x}\).", r"\(p'(x)=2\cos x+3\sin x\)."],
    '2.473': r"\(f'(x)=2\cos x+3\sin x\).",
    '2.25': [r'\(\frac{1}{\cos^2x}\).', r'\(-4\sin 4x\).', r'\(\frac12\cos\frac x2\).', r'\(2\cos x+5\sin x\).'],
    '2.38': [r'\(4\cos x\).', r'\(-7\sin x\).', r'\(6\cos 2x\).', r'\(-20\sin(4x-1)\).'],
    '2.474': r"\(f'\left(\frac\pi4\right)=0\).",
    '2.104': r'\(\left(\frac\pi6,\frac32\right)\), \(\left(\frac\pi2,1\right)\), \(\left(\frac{5\pi}{6},\frac32\right)\) och \(\left(\frac{3\pi}{2},-3\right)\).',
    '2.475': r"\(f'(x)=\frac{x\cos x-\sin x}{x^2}\).",
    '2.127': [r'\(3\cos x\).', r'\(4\sin x\).', r'\(2\cos x-5\sin x\).', r'\(\sin x\).'],
    '2.134': r'Lutningen är 0.',
    '2.149': [r"\(f'(x)=\frac{1}{\cos^2x}\).", r"\(g'(x)=\frac{4}{\cos^2 4x}\).", r"\(h'(x)=6\cos 2x+5\sin x\).", r"\(p'(x)=-3\sin(3x+1)\)."],
    '2.150': r"\((\tan x)'=\frac{\cos^2x+\sin^2x}{\cos^2x}=\frac{1}{\cos^2x}\).",
    '2.151': [r'\(6\cos x\).', r'\(-8\sin x\).', r'\(\frac{3}{\cos^2x}\).', r'\(5\cos x+2\sin x\).'],
    '2.477': r'Största farten är 0,40 m/s.',
    '2.238': [r'\(3e^{3x+2}\).', r'\(\frac1x\).', r'\(2\cos 2x\).', r'\(-4\sin(4x-1)\).'],
    '2.482': r"\(f'\left(\frac\pi6\right)=e\sqrt3\).",
    '2.483': r'Lutningen är \(\cos 1\approx0{,}540\).',
    '2.417': r"\(f'(0)=3\).",
    '2.484': r"\(f'(1)=-\frac2e\).",
    '2.418': r"\(f'(0)=\frac2e\approx0{,}736\).",
    '2.419': r"\(f'(1{,}25331)\approx-2{,}507\).",
    '1.628': r'Kurvan går genom \((0^\circ,0)\), \((90^\circ,2)\), \((180^\circ,0)\), \((270^\circ,-2)\) och \((360^\circ,0)\). Största värdet är 2 och minsta värdet är \(-2\).',
    '1.629': r'Kurvan har perioden \(180^\circ\) och medellinjen \(y=-1\): maximum 0 där \(x=0^\circ,\ 180^\circ,\ 360^\circ\) och minimum \(-2\) där \(x=90^\circ\) och \(x=270^\circ\).',
    '2.602': r'Största värdet är 5, minsta värdet är \(-3\) och perioden är \(180^\circ\).',
    '2.606': r'\(b=2\).',
    '2.608': r'\(x\approx63{,}4^\circ\) och \(x\approx243{,}4^\circ\).',
    '2.609': r'\(x=120^\circ\).',
    '2.610': r'Perioden är \(180^\circ\), funktionen är växande mellan två närliggande asymptoter och värdemängden är alla reella tal.',
    '2.611': r'\(v\approx63{,}4^\circ\).',
    '2.612': r'\(a=2\sqrt3\approx3{,}46\) och \(b=2\).',
    '2.613': r'\(45^\circ\) åt höger.',
    '2.614': r'\(v=60^\circ\).',
    '2.615': r'\(y=\sin(x-30^\circ)+1\).',
    '2.616': r'\(x=50^\circ\).',
    '2.617': r'\(a=2\), \(v=30^\circ\) och \(c=3\).',
    '2.618': r'\(y=\sin x\).',
    '2.619': r'\(t=7\).',
    '2.620': r'\(v=30^\circ\).',
    '2.722': r'\(2{,}32\lt t\lt9{,}68\).',
    '2.723': r'Största värdet är ungefär 3,184 och minsta värdet ungefär \(-1{,}299\).',
    '2.724': r'Största värdet är ungefär 2,589 och minsta värdet ungefär \(-0{,}078\).',
    '2.725': r'Största värdet är ungefär 14,039 och minsta värdet ungefär 2,462.',
    '2.726': r'Största värdet är ungefär 3,979 och minsta värdet ungefär \(-0{,}838\).',
    '2.727': r'\(x\approx0{,}269\) och \(x\approx1{,}277\).',
    '2.729': r'Största värdet är ungefär 2,797 och minsta värdet ungefär \(-0{,}943\).',
    '1.37': r'Amplituden är 2, medellinjen är \(y=1\) och en möjlig fasförskjutning är \(c=\frac\pi3\).',
    '1.543': r'Grafen är förskjuten \(\frac\pi3\) åt höger.',
    '1.331': r'\(x\approx2{,}153\), \(x\approx4{,}965\) och \(x\approx6{,}058\).',
    '1.137': r'\(A=-2\), \(k=1\) och \(B=1\), alltså \(f(x)=-2\cos x+1\).',
    # kapitel 3: deriveringsregler
    '2.05': [r'A, potens- och summaregeln.', r'D, kedjeregeln.', r'B, produktregeln.', r'C, kvotregeln.'],
    '2.162': [r"\(f'(x)=-5\sin(5x-2)\).", r"\(g'(x)=16x(2x^2+1)^3\).", r"\(h'(x)=x^2(3\ln x+1)\)."],
    '2.06': [r"\(f'(x)=2x\sin 3x+3x^2\cos 3x\).", r"\(f'\left(\frac\pi3\right)=-\frac{\pi^2}{3}\)."],
    '2.15': [r"\(f'(x)=\cos x-x\sin x\).", r"\(g'(x)=x^2(3\ln x+1)\).", r"\(h'(x)=4xe^{2x}\)."],
    '2.29': r"\(f'(x)=\frac{17}{(2x+5)^2}\).",
    '2.37': [r"\((uv)'(2)=17\).", r"\(\left(\frac uv\right)'(2)=\frac{23}{25}\)."],
    '2.43': r'\(x=2\).',
    '2.46': r'\(y=\frac{4}{e^2}\).',
    '2.164': [r"\(f'(x)=3\sin^2x\cos x\).", r"\(g'(x)=e^{3x}(1+3x)\).", r"\(h'(x)=\frac{2x}{x^2+4}\)."],
    '2.50': r'\(y=\frac12\).',
    '2.53': r'Till exempel \(f(x)=x^2\sin x\).',
    '2.54': r'\(a=4\).',
    '2.57': [r"\(f'(x)=\frac{1-\ln x}{x^2}\).", r"\(g'(x)=e^{-x}(2x-x^2)\).", r"\(h'(x)=\frac{1}{\cos^2x}\)."],
    '2.59': [r"\(f'(x)=4x^3-6x\).", r"\(g'(x)=5\cos 5x\).", r"\(h'(x)=15(3x-4)^4\).", r"\(p'(x)=2e^{2x}\)."],
    '2.69': [r"\(f'(x)=e^{-x}(1-x)\).", r"\(f'(1)=0\), så tangenten är horisontell. Den har ekvationen \(y=\frac1e\)."],
    '2.73': [r"\(f'(x)=e^x(x^2+2x)\).", r"Saga har bara deriverat den första faktorn. Termen \(x^2e^x\), alltså \(uv'\), saknas."],
    '2.80': [r"\(f'(x)=\frac{x^2-1}{x^2}\).", r"\(g'(x)=\frac{x\cos x-\sin x}{x^2}\).", r"\(h'(x)=\frac{2}{(x+2)^2}\).",
             r"\(p'(x)=\frac{e^x}{(1+e^x)^2}\)."],
    '2.81': [r"\(f'(x)=15(3x-2)^4\).", r"\(g'(x)=e^x(x^2+2x)\).", r"\(h'(x)=\frac1x\).", r"\(p'(x)=3\cos 3x\)."],
    '2.492': r"\(f'(x)=20x^4+\frac{6}{x^3}+\frac{1}{2\sqrt x}\).",
    '2.436': r"\(f'(x)=\frac{e^x(x-1)}{x^2}\).",
    '2.102': [r'\(-\frac{2}{(x-1)^2}\).', r'\(\frac{x\cos x-\sin x}{x^2}\).', r'\(e^{-x}(2x-x^2)\).', r'\(\frac{1-\ln x}{x^2}\).'],
    '2.107': [r"\(f'(x)=6x^5-12x^2\).", r"\(g'(x)=\frac{3}{2\sqrt x}\).", r"\(h'(x)=-\frac{10}{x^3}\).", r"\(p'(x)=2e^x\)."],
    '2.161': [r"\(f'(x)=4\cos 4x\).", r"\(g'(x)=21(3x-1)^6\).", r"\(h'(x)=e^x(4x^3+x^4)\)."],
    '2.118': r'\(\frac78\).',
    '2.135': [r"\(f'(x)=\frac{\frac{x+1}{x}-\ln x}{(x+1)^2}\).", r'\(y=\frac12(x-1)\).'],
    '2.136': [r'\(e^{3x}(3x^2+2x+3)\).', r'\(\frac{1-2\ln x}{x^3}\).', r'\(2x\cos(x^2+1)\).', r'\(\frac{e^x}{1+e^x}\).'],
    '2.140': [r"\(f'(x)=2x\sin x+x^2\cos x\).", r"\(g'(x)=e^x(1+x)\).", r"\(h'(x)=2x\ln x+\frac{x^2+1}{x}\)."],
    '2.141': r"Nej. \(f'(0)=1\) oavsett värdet på \(a\), så \(f'(0)=2\) är omöjligt.",
    '2.152': r"\(f'(x)=\frac{e^{-x}}{(1+e^{-x})^2}\).",
    '2.154': [r"\(f'(x)=1-\frac{1}{x^2}\).", r"Det finns ingen regel \(\left(\frac uv\right)'=\frac{u'}{v'}\). Kvotregeln ger \(\frac{u'v-uv'}{v^2}\)."],
    '2.439': r'\(a=6\).',
    '2.176': r"\(f'(x)=xe^{3x}(2+3x)\).",
    '2.177': r"\(f'(x)=\frac{1}{1+\cos x}\).",
    '2.189': [r'\(4x^3\).', r'\(15x^4-4x\).', r'\(-\frac{1}{x^2}\).', r'\(\frac{1}{2\sqrt x}\).'],
    '2.190': [r'\(\cos x\).', r'\(-\sin x\).', r'\(e^x\).', r'\(\frac1x\).'],
    '2.493': r"\(f'(-1)=0\).",
    '2.440': [r"\(f'(x)=1\).", r'Uttrycket kräver \(x\ne1\), eftersom man inte kan dividera med \(x-1=0\). Förenklingen gäller bara där den ursprungliga funktionen är definierad.'],
    '2.217': r"\(f'(x)=\frac{x^2+2x-1}{(x+1)^2}\).",
    '2.229': r'\(a=10\) och \(b=-2\).',
    '2.239': r"\(f'(x)=\frac{xe^x(x^2+2x+2)}{(x+1)^2}\).",
    '2.246': r'\(y=x\).',
    '2.441': r"Med \(u=v=x\) ger påståendet \((x\cdot x)'=1\), men \((x^2)'=2x\). Den korrekta regeln är \((uv)'=u'v+uv'\).",
    '2.257': [r"\(f'(x)=\frac{2x}{(x^2+1)^2}\).", r"Ja. \(f'(x)\gt0\) för \(x\gt0\), så \(f\) är växande där."],
    '2.412': r"\(f'\left(\frac\pi2\right)=\pi\).",
    '2.413': r"\(f'(2)=\frac79\approx0{,}778\).",
    '2.30': [r"\(f'(x)=3e^{3x-2}\).", r"\(g'(x)=\frac{2}{2x+5}\).", r"\(h'(x)=4\cos(4x-1)\).", r"\(p'(x)=-2x\sin(x^2)\)."],
    '2.31': r"\(g'(1)=\frac12\).",
    '2.40': [r'\(-14(1-2x)^6\).', r'\(2xe^{x^2}\).', r'\(\frac{2x}{x^2+4}\).', r'\(10x\cos(5x^2)\).'],
    '2.93': [r'\(4e^x(1+e^x)^3\).', r'\(e^{\sin x}\cos x\).', r'\(3\sin^2x\cos x\).', r'\(\frac{5(\ln x)^4}{x}\).'],
    '2.145': [r'\(g(f(x))=\ln(x^2+1)\).', r'Båda sätten ger derivatan \(\frac{2x}{x^2+1}\).'],
    '2.174': [r'\(\frac{2x}{1+x^2}\).', r'\(e^{\sin x}\cos x\).', r'\(4e^x(2+e^x)^3\).', r'\(-3x^2\sin(x^3)\).'],
    '2.175': r'\(y=\frac23x+\ln3-\frac23\).',
    '2.194': [r'\(8x(1+x^2)^3\).', r'\(6xe^{3x^2}\).', r'\(\frac{3x^2}{1+x^3}\).', r'\(-2\sin(2x-1)\).'],
    '2.282': r'\(x\approx-1{,}220\) och \(x\approx1{,}220\). Lösningarna är symmetriska eftersom \(h(-x)=h(x)\).',
    '2.195': [r"\(f'(0)=0\).", r"\(g'(0)=2e\).", r"\(h'(1)=1\)."],
    '2.196': [r'\(2x\cos x-x^2\sin x\).', r'\(e^x(x^3+3x^2)\).', r'\(\ln x+\frac{x+2}{x}\).', r'\(\sin 2x+2x\cos 2x\).'],
    '2.197': [r'\(\frac{xe^x}{(x+1)^2}\).', r'\(\frac{2x}{(x^2+1)^2}\).', r'\(-\frac{(1+x)\sin x+\cos x}{(1+x)^2}\).',
              r'\(\frac{\frac{x+1}{x}-\ln x}{(x+1)^2}\).'],
    '2.03': [r"\(f'(x)=\frac{1}{x-2}\), definierad för \(x\gt2\).", r"\(g'(x)=\frac2x\), definierad för \(x\ne0\).",
             r"\(h'(x)=-0{,}4e^{-0{,}4x}\), definierad för alla reella \(x\)."],
    '2.08': r'\(a=3\) och \(b=2\), alltså \(f(x)=3\ln x+2\).',
    '2.10': [r"\(f'(x)=e^x+\frac3x\).", r"\(g'(x)=10e^{2x}\).", r"\(h'(x)=\frac1x\).", r"\(p'(x)=2^x\ln2\)."],
    '2.13': [r'\(\frac1x\).', r'\(\frac3x\).', r'\(4xe^{2x^2}\).', r'\(-\sin x\,e^{\cos x}\).'],
    '2.274': r'Punkterna är ungefär \((0{,}691;\ -0{,}179)\) och \((1{,}809;\ 1{,}902)\). Tangenterna är \(y\approx2x-1{,}561\) och \(y\approx2x-1{,}716\).',
    '2.28': [r'\(x\gt3\).', r'\(x=3\).', r'\(f(4)=2\).', r'\(x=4\).'],
    '2.34': r"Definitionsmängden är \(x\lt\frac52\) och \(f'(x)=-\frac{2}{5-2x}\).",
    '2.478': r'Lutningen är \(\frac12\).',
    '2.275': r'Ungefär \((1{,}279;\ 0{,}653)\).',
    '2.70': [r"\(f'(x)=\frac{2x}{x^2+1}\).", r"\(g'(x)=-\frac{2}{5-2x}\).", r"\(h'(x)=2xe^{x^2}\).", r"\(p'(x)=2\ln3\cdot3^{2x}\)."],
    '2.71': [r'\(x\gt2\).', r"\(f'(x)=\frac{1}{x-2}\).", r'\(y=x-3\).'],
    '2.75': [r"\(f'(x)=2x\ln x+x\).", r"\(g'(x)=\frac{e^{2x}(2x+1)}{(x+1)^2}\).", r"\(h'(x)=\frac{2x}{x^2+1}\)."],
    '2.276': r'Minimipunkten är ungefär \((1{,}618;\ 0{,}096)\).',
    '2.110': r'\(x\approx1{,}857\) och \(x\approx4{,}536\).',
    '2.113': [r'\(\frac3x\).', r'\(\frac1x\).', r'\(\frac{2x}{x^2+1}\).', r'\(-\frac{2}{5-2x}\).'],
    '2.479': r'\(x=\frac1e\).',
    '2.123': [r'\(x=e^2\).', r'\(x=\frac12\).', r'\(x=6\).'],
    '2.494': r'\(y=x-1\).',
    '2.480': r"\(f'(x)=\frac{1}{2x}\).",
    '2.146': r'\(g(x)=x-1-\ln x\) har minsta värdet \(g(1)=0\), så \(\ln x\le x-1\) för alla \(x\gt0\). Likhet gäller bara för \(x=1\).',
    '2.277': r'\((0{,}408;\ 0{,}195)\) och \((2{,}449;\ 2{,}190)\).',
    '2.147': [r'\(x\gt0\).', r'\(x\gt3\).', r'\(x\lt\frac52\).', r'\(x\lt-2\) eller \(x\gt2\).'],
    '2.481': r'\(y=2x-2\).',
    '2.148': [r'Lutningen är \(\frac1e\).', r'\(y=\frac xe\).'],
    '2.191': [r'\(3\cos 3x\).', r'\(-5\sin 5x\).', r'\(2e^{2x}\).', r'\(\frac1x\).'],
    '2.192': [r'\(e^x(x+1)\).', r'\(\sin x+x\cos x\).', r'\(2x\ln x+x\).', r'\(e^x(x+2)\).'],
    '2.207': r'\(y=2x-1\).',
    '2.278': r'\(x\approx0{,}319\) och \(x\approx2{,}590\). Derivatan stiger från 0 till över 0,5 och sjunker sedan igen, så den antar värdet 0,5 två gånger.',
    '2.208': r'\((\ln2;\ 2-2\ln2)\).',
    '2.227': r'Minsta värdet är \(2-2\ln2\).',
    '2.235': [r"\(f'(x)=14e^{2x}\).", r"\(g'(x)=\frac5x\).", r"\(h'(x)=3\cos x+2\sin x\).", r"\(p'(x)=5^x\ln5\)."],
    '2.262': r'\(y=\frac xe\).',
    '2.495': r'\(y=x\).',
    '2.431': r"\(\left(\frac{\sin x}{\cos x}\right)'=\frac{\cos^2x+\sin^2x}{\cos^2x}=\frac{1}{\cos^2x}\).",
    '2.11': [r'\(y=3x-2\).', r'Arean är \(\frac23\) areaenheter.'],
    '2.20': r'P ska placeras ungefär 9,30 m från punkten på väggen närmast A.',
    '2.23': r'\(a=3\). Tangenten är \(y=5x-4\).',
    '2.44': r'Det kortaste avståndet är \(\frac{\sqrt{11}}{2}\) längdenheter.',
    '2.45': r'a) \(h=\frac{1000}{\pi r^2}\) insatt i \(S=2\pi r^2+2\pi rh\) ger \(S(r)=2\pi r^2+\frac{2000}{r}\). b) \(r\approx5{,}42\) cm och \(h\approx10{,}84\) cm.',
    '2.76': [r"\(f'(x)=2x-4\).", r'Lutningen är 2.', r'\(y=2x-8\).'],
    '2.83': [r'Minimipunkten är \((3,-4)\).', r'Maximipunkten är \((0,0)\) och minimipunkten är \((2,-4)\).'],
    '2.489': r'Ungefär 544 per tidsenhet.',
    '2.97': r'Mängden är störst efter 2,0 h. Den är då \(\frac{160}{e}\approx58{,}9\).',
    '2.270': r'Bottnen ska vara ungefär 62,1 cm × 62,1 cm och höjden ungefär 31,1 cm.',
    '2.124': r'Den tryckta ytan ska vara 16 cm × 24 cm. Affischen blir då 20 cm × 30 cm, med den minsta arean 600 cm².',
    '2.129': [r'Minsta värdet är 6.', r'Största värdet är \(4e^{-2}\).'],
    '2.173': [r'Sidorna är \(x\) och \(20-x\), så arean är \(A(x)=x(20-x)\).', r'Största arean är 100 cm².'],
    '2.271': r'\(x\approx36{,}9\) m.',
    '2.184': r'a) \(\frac{dA}{ds}=6{,}0\) m. b) Sidlängden ökar med 0,30 m/s.',
    '2.187': r'a) \(\frac{dA}{dr}=12\pi\approx37{,}7\) km. b) Arean ökar med \(4{,}8\pi\approx15{,}1\) km²/min.',
    '2.204': r'Största arean är 800 m².',
    '2.272': r'Koncentrationen är störst efter ungefär 2,58 h. Den är då ungefär 11,0 mg/L.',
    '2.221': r'Arean växer med 24 cm²/s.',
    '2.222': r'Radien ökar med 1 cm/s.',
    '2.223': r'Volymen ökar med \(27\pi\approx84{,}8\) cm³/s.',
    '2.233': r'\(r=h=\frac{8}{4+\pi}\approx1{,}12\) m.',
    '2.234': r'\(y=-3x+3\).',
    '2.273': r'Effekten är störst cirka 4,63 h efter soluppgång. Den är då ungefär 23,6 kW.',
    '2.242': r'Koncentrationen är störst efter 2 timmar.',
    '2.250': r'Arean ökar med 40 cm²/s.',
    '2.252': r'\(x=5\) cm.',
    '2.258': r'Volymen ökar med \(24\pi\approx75{,}4\) cm³/s.',
    '2.259': r'Omkretsen ökar med 4 cm/s.',
    '2.498': r'Största arean är 32 areaenheter.',
    '2.490': r"\(T'(10)\approx-2{,}21\) °C per tidsenhet.",
    '2.423': r'Lutningen är 0.',
    '2.424': r'Lutningen är 2.',
    '2.425': r'Lutningen är \(6\pi\approx18{,}85\).',
    '2.491': r'\(s(2{,}5)\approx8{,}5\) m.',
    '2.02': [r'\(f\) är växande för \(x\lt-2\) och för \(x\gt1\).', r'\(f\) är avtagande för \(-2\lt x\lt1\).',
             r'Maximipunkt där \(x=-2\) och minimipunkt där \(x=1\).'],
    '2.14': r'Maximipunkten är \((2;\ \ln2-1)\). \(f(x)\to-\infty\) både då \(x\to0^+\) och då \(x\to\infty\), så hela grafen ligger under \(x\)-axeln.',
    '2.16': r'Maximipunkten är \((-1,2)\) och minimipunkten är \((1,-2)\). \(f\) är växande för \(x\lt-1\) och \(x\gt1\) och avtagande för \(-1\lt x\lt1\).',
    '2.21': r'För \(a\lt0\) finns inga punkter där derivatan är 0. För \(a=0\) finns en punkt med horisontell tangent, \(x=0\), men den är ingen extrempunkt. För \(a\gt0\) är \(x=-\sqrt a\) en maximipunkt och \(x=\sqrt a\) en minimipunkt.',
    '2.39': r'\(-3\le a\le3\).',
    '2.41': r'\(f\) har en lokal maximipunkt där \(x=-2\) och en lokal minimipunkt där \(x=2\). \(f(-2)\gt f(2)\), eftersom \(f\) är avtagande mellan dem.',
    '2.42': r'a) \(f\) är växande för \(x\lt-1\) och \(x\gt2\) och avtagande för \(-1\lt x\lt2\). b) Maximipunkt där \(x=-1\) och minimipunkt där \(x=2\).',
    '2.167': r'Asymptoterna är \(x=-2\) och \(y=2x-1\).',
    '2.464': r'Asymptoterna är \(x=2\) och \(y=2\). Grafen skär \(x\)-axeln där \(x=-\frac12\) och \(y\)-axeln där \(y=-\frac12\).',
    '2.60': [r'\(f\) är växande för \(x\lt-2\) och \(x\gt1\) och avtagande för \(-2\lt x\lt1\).',
             r'Maximipunkt där \(x=-2\) och minimipunkt där \(x=1\).', r'\(f(1)\lt3\).', r'Två punkter.'],
    '2.62': r"\(f'(x)\gt0\) på \((-4,-2)\) och \((2,4)\), \(f'(x)\lt0\) på \((-2,2)\) och \(f'(x)=0\) där \(x\approx-2\) och \(x\approx2\).",
    '2.68': r'a) Maximipunkten är \((2;\ \ln2-1)\). b) \(f(x)\to-\infty\) både då \(x\to0^+\) och då \(x\to\infty\). c) Största värdet \(\ln2-1\) är negativt, så \(f(x)=0\) saknar lösning.',
    '2.77': r'a) \(f\) är växande för \(x\lt-1\) och \(x\gt3\) och avtagande för \(-1\lt x\lt3\). b) Maximipunkt där \(x=-1\) och minimipunkt där \(x=3\).',
    '2.78': [r'\(x=1\) och \(y=2\).', r'\(x=-2\) och \(y=2\).', r'\(x=0\) och \(y=x-1\).'],
    '2.168': r'Asymptoterna är \(x=3\) och \(y=-x+4\).',
    '2.465': r'Asymptoterna är \(x=1\) och \(y=x+1\). Grafen ligger under den sneda asymptoten för \(x\lt1\) och över den för \(x\gt1\).',
    '2.466': r'Definitionsmängden är \(x\gt2\), asymptoten är \(x=2\) och punkten \((3,0)\) ligger på grafen.',
    '2.86': r'Till exempel \(f(x)=2x-1+\frac{1}{x-2}\).',
    '2.90': [r'\(x\lt-3\) och \(x\gt1\).', r'\(-3\lt x\lt1\).', r'\(x=-3\) och \(x=1\).'],
    '2.96': [r"\(f'(x)=3x^2-3\).", r'\(x=-1\) och \(x=1\).', r'\(f\) är växande för \(x\lt-1\) och \(x\gt1\) och avtagande för \(-1\lt x\lt1\).',
             r'\((-1,2)\) och \((1,-2)\).'],
    '2.98': [r'Det finns ingen lodrät asymptot.', r'\(y=2x+3\).',
             r'Faktorn \(x-1\) kan förkortas bort, så \(f(x)=2x+3\) för \(x\ne1\). Grafen har ett hål där \(x=1\), men funktionsvärdena växer inte obegränsat.'],
    '2.99': r'Minsta värdet är 4, där \(x=2\). Grafen går mot oändligheten då \(x\to0^+\) och närmar sig linjen \(y=x\) för stora \(x\).',
    '2.103': r'Punkten \((1,0)\), asymptoten \(x=0\) och att funktionen är växande.',
    '2.486': r'Konkav nedåt.',
    '2.105': [r'\(x=1\).', r'\(f(x)=2x+2+\frac{5}{x-1}\).', r'\(y=2x+2\).'],
    '2.109': [r'\(x=2\) och \(y=1\).', r'\(x=4\) och \(y=2\).', r'Ingen lodrät asymptot och \(y=5\).', r'\(x=-1\), \(x=3\) och \(y=0\).'],
    '2.111': [r'\(x=3\) och \(y=2\).', r'\(x=-4\) och \(y=0\).'],
    '2.166': r'Asymptoterna är \(x=1\) och \(y=x+2\).',
    '2.467': r'Asymptoten är \(y=1\). Grafen går genom \((0,2)\), är avtagande och ligger hela tiden ovanför asymptoten.',
    '2.116': [r'\(y=x+2\).', r'\(y=2x+3\).', r'\(y=x+1\).'],
    '2.170': r'Asymptoterna är \(x=-4\) och \(y=\frac12x-2\).',
    '2.468': r'Asymptoterna är \(x=-2\), \(x=2\) och \(y=0\). Grafen är positiv för \(|x|\gt2\) och negativ för \(|x|\lt2\).',
    '2.469': r'\(y=2x\) är asymptot då \(x\to\infty\) och \(y=0\) då \(x\to-\infty\).',
    '2.122': [r'\(x=2\).', r'\(y=2x+4\).'],
    '2.169': r'Asymptoterna är \(x=-\frac12\) och \(y=3\).',
    '2.470': r'Asymptoten är \(y=0\). Minimipunkten är \(\left(-1,-\frac12\right)\) och maximipunkten \(\left(1,\frac12\right)\).',
    '2.128': r'\(y=2x+3\).',
    '2.137': [r'Derivatan är negativ.', r'Funktionen är avtagande nära \(P\).', r"\(f'(x_P)=-0{,}8\)."],
    '2.155': r'Asymptoterna är \(x=1\) och \(y=2x+3\).',
    '2.158': r"a) \(f''(x)=12x^2-8\). b) \(f''(x)\gt0\) för \(|x|\gt\sqrt{2/3}\) och \(f''(x)\lt0\) för \(|x|\lt\sqrt{2/3}\). c) \(x=\pm\sqrt{2/3}\).",
    '2.267': r'a) Asymptoterna är \(x=2\) och \(y=x+2\). b) Maximipunkten är ungefär \((-0{,}236;\ -0{,}472)\) och minimipunkten ungefär \((4{,}236;\ 8{,}472)\).',
    '2.462': r'\(\frac{x^2-4}{x-2}=x+2\) för \(x\ne2\). Grafen är linjen \(y=x+2\) med ett hål i \((2,4)\), så \(x=2\) är ingen asymptot.',
    '2.178': [r'\(x=-3\).', r'\(y=2x-1\).',
              r'Uttrycket är en linjär del plus en term som går mot 0 för stora \(|x|\). Bråkets nämnare visar var den lodräta asymptoten finns.'],
    '2.199': r'Minsta värdet är 4.',
    '2.200': r'\(x=4\) och \(y=3\).',
    '2.201': r'Maximipunkten är \((-1,10)\) och minimipunkten är \((3,-22)\).',
    '2.202': r'Två extrempunkter för \(a\gt0\), en punkt med horisontell tangent men ingen extrempunkt för \(a=0\) och inga punkter med horisontell tangent för \(a\lt0\).',
    '2.203': [r'\(y=x+1\).', r'Maximipunkten är \((1-\sqrt2;\ 2-2\sqrt2)\) och minimipunkten \((1+\sqrt2;\ 2+2\sqrt2)\).'],
    '2.213': r'Största värdet är \(-1\), där \(x=1\). Funktionen är växande för \(0\lt x\lt1\) och avtagande för \(x\gt1\).',
    '2.219': r'Maximipunkten är \((1,4)\) och minimipunkten är \((3,0)\).',
    '2.220': r'\(x=-3\) och \(y=2\).',
    '2.226': r'\(-3\le a\le3\).',
    '2.232': r'Till exempel \(f(x)=2x+1+\frac{3}{x-1}\). Bråket är inte definierat för \(x=1\) och går mot 0 för stora \(|x|\).',
    '2.236': [r'\(x=-2\).', r'\(y=2x-3\).', r'Bråket \(\frac{5}{x+2}\) växer obegränsat nära \(x=-2\) och går mot 0 för stora \(|x|\).'],
    '2.463': r'\(a=3\), medan \(b\) kan vara vilket reellt tal som helst.',
    '2.241': r'Grafen ligger över linjen \(y=x-2\) för \(x\gt2\) och under den för \(x\lt2\).',
    '2.471': r'Asymptoterna är \(x=1\), \(y=1\) åt höger och \(y=-1\) åt vänster. De skiljer sig åt eftersom \(|x|=x\) för \(x\gt0\) men \(|x|=-x\) för \(x\lt0\).',
    '2.472': r'Asymptoterna är \(x=0\) och \(y=0\). Maximipunkten är \(\left(e,\frac1e\right)\).',
    '2.245': r'\(a=25\).',
    '2.253': r'a) \(x\lt1\) och \(x\gt4\). b) \(x=1\) och \(x=4\). c) Maximipunkt där \(x=1\) och minimipunkt där \(x=4\).',
    '2.254': r'\(a=-2\) och \(b=5\). Den lodräta asymptoten är \(x=4\).',
    '2.261': r'Asymptoterna är \(x=5\), där nämnaren är 0, och \(y=3x+2\), eftersom bråket går mot 0 för stora \(|x|\).',
    '2.487': r'\(x=0\).',
    '2.488': r'Största värdet är \(\frac1e\).',
    '2.621': r'\(a=1\), \(k=1\) och \(m=2\).',
    '2.622': r'\(f(x)=-x+1+\frac{2}{x+2}\).',
    '2.623': r'Grafen ligger över asymptoten för stora positiva \(x\) och under den för stora negativa \(x\).',
    '2.624': r'\(d=0{,}2\).',
    '2.625': r'\(x=4\).',
    '2.626': r'\(f(x)=\frac{x^2-3}{x+2}\).',
    '2.627': r'\(k=0{,}05\) och \(m=20\).',
    '2.628': r'\(k=3\) och \(m=-5\).',
    '2.629': r'\(f(x)=x^2e^{-x}\).',
    '2.630': r'\(a=60\) och \(c=20\).',
    '2.631': r'\(2^x\).',
    '2.632': r'\(f(x)=e^{-x^2}\).',
    '2.633': r'\(y=0\) och \(y=10\).',
    '2.634': r'\(a=3\).',
    '2.635': r'Minimipunkten är \((-1;\ -0{,}5)\).',
    '2.636': r'2 lösningar.',
    '2.642': r'\(x=-2\) och \(y=1\).',
    '2.643': r'\(f(x)=2-\frac{3}{x-1}\).',
    '2.644': r'\(b=3\).',
    '2.645': r'Grafen har den vågräta asymptoten \(y=0\) men ingen lodrät asymptot.',
    '2.646': r'\(x=-3\) och \(x=2\).',
    '2.647': r'\(a=5\).',
    '2.648': r'Minsta värdet är 6.',
    '2.649': r'\(x=0\) och \(x=2\).',
    '2.650': r'\(x=2\).',
    '2.651': r'\(a=3\).',
    '2.652': r'2 extrempunkter.',
    '2.653': r'\(x=1\).',
    '2.654': r'\(x=2\).',
    '2.655': r'Lutningen är minst där \(x=1\). Den är då \(-3\).',
    '3.531': r'Maximipunkt där \(x=2\). Största värdet är ungefär 3,352 och minsta värdet ungefär 1,361, där \(x=12\).',
    '3.532': r'Maximipunkt där \(x=-\frac23\). Största värdet är ungefär 18,041 och minsta värdet ungefär 3,464, där \(x=7\).',
}

SPEL = {
    # kapitel 3
    '2.229#0': r'\(a=10\).', '2.229#1': r'\(b=-2\).',
    '2.282#0': r'\(x\approx-1{,}220\).', '2.282#1': r'\(x\approx1{,}220\).',
    '2.282#2': r'Uttrycket innehåller \(x\) bara genom \(x^2\), så \(h(-x)=h(x)\). Funktionen är jämn.',
    '2.267#0': r'\(x=2\) och \(y=x+2\).', '2.267#1': r'Maximipunkten är ungefär \((-0{,}236;\ -0{,}472)\) och minimipunkten ungefär \((4{,}236;\ 8{,}472)\).',
    # kapitel 2
    '1.01#0': r'Amplituden är 5.', '1.01#1': r'Perioden är \(\frac\pi2\).', '1.01#2': r'Medellinjen är \(y=2\).',
    '1.72#0': r'Amplituden är 3.', '1.72#1': r'Perioden är \(\pi\).', '1.72#2': r'Medellinjen är \(y=-4\).',
    '1.93#0': r'Amplituden är 4.', '1.93#1': r'Perioden är \(\frac{2\pi}{3}\).',
    '1.151#0': r'Amplituden är 3, medellinjen är \(y=2\) och perioden är \(4\pi\).', '1.151#1': r'\(x=\frac{2\pi}{3}\).',
    '1.151#2': r'\(-1\le f(x)\le5\).',
    '1.337#0': r'Ungefär från dag 124.', '1.337#1': r'Ungefär till dag 218.',
    '1.490#0': r'\(D=20\).', '1.490#1': r'\(A=6\).', '1.490#2': r'\(c=15\).',
    '1.170#0': r'\(m=16\).', '1.170#1': r'\(A=4\).', '1.170#2': r'\(c=15\).',
    '2.126#0': r'\(g(1)=4\).', '2.126#1': r"\(g'(1)=12\).",
    '2.72#0': r"\(T'(x)=1{,}3\cos(0{,}26x)\).", '2.72#1': r'Temperaturen ökar med cirka 0,66 °C/h.',
}

# Rättelser i facit: (id, gammal text, ny text). Hoppas över om de redan är gjorda.
ERSATT = [
    # 1.699: svarsraden var tom och svaret stod som steg efter den
    ('1.699', r'</li></ol><p class="facit-svar"><strong>Svar:</strong></p><ol class="facit-steglista" role="list"><li><p>\[\boxed{x=30^\circ+360^\circ n\quad\text{eller}\quad x=150^\circ+360^\circ n},\]</p></li><li><p>där \(n\) är ett heltal.</p></li></ol></div>',
     r'</li><li><p>Alla lösningar är därför</p></li><li><p>\[x=30^\circ+n\cdot360^\circ\quad\text{eller}\quad x=150^\circ+n\cdot360^\circ,\]</p></li><li><p>där \(n\) är ett heltal.</p></li></ol><p class="facit-svar"><strong>Svar:</strong> \(x=30^\circ+n\cdot360^\circ\) eller \(x=150^\circ+n\cdot360^\circ\), där \(n\) är ett heltal.</p></div>'),
    # 4.05: rötterna mitt i en mening var märkta som svarsrad och bröt meningen
    ('4.05', r'<li><p>Därför måste även</p></li></ol></div></div><p class="facit-svar"><strong>\(1-i\) och \(-2i\)</strong></p><ol class="facit-steglista" role="list"><li><p>vara rötter.</p></li></ol>',
     r'<li><p>Därför måste även \(1-i\) och \(-2i\) vara rötter.</p></li></ol></div></div>'),
    ('4.310', r'<p class="facit-svar">Svaret är <strong>\(2(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3})\)</strong>.</p>',
     r'<p class="facit-svar"><strong>Svar:</strong> \(2\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)\).</p>'),
    ('4.624', r'<strong>Svar: tecken: positiv, integralvärde: \(0{,}692\)</strong>',
     r'<strong>Svar:</strong> Integralen är positiv och har värdet \(0{,}692\).'),
    ('4.626', r'<strong>Svar: tecken: positiv, integralvärde: \(0{,}461\)</strong>',
     r'<strong>Svar:</strong> Integralen är positiv och har värdet \(0{,}461\).'),
]

# Facit som ersätts helt. 1.510 bestod bara av allmänna meningar utan någon omskrivning.
FACIT = {
    '1.510': (
        '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
        r'<li><p>Använd \(1-\cos2x=2\sin^2x\) och \(\sin2x=2\sin x\cos x\):</p></li>'
        r'<li><p>\[\frac{1-\cos2x}{\sin2x}=\frac{2\sin^2x}{2\sin x\cos x}=\frac{\sin x}{\cos x}=\tan x.\]</p></li>'
        r'<li><p>Förkortningen med \(2\sin x\) är tillåten där båda leden är definierade, eftersom \(\sin x\ne0\) där.</p></li>'
        '</ol></div>'),
}


# Facit med delar där bara några delar har en svarsrad: svar för de övriga (index från 0).
DELSVAR = {
    '1.76': {1: r'4 h.', 2: r'\(2\le t\le4\) och \(12\le t\le14\).'},
    '3.120': {0: r'Volymen ökar för \(0\le t\lt1\) och \(5\lt t\le6\) och minskar för \(1\lt t\lt5\).',
              2: r'Volymen minskar totalt med 6 m³.'},
    '4.05': {0: r'\(1-i\) och \(-2i\). Ett polynom med reella koefficienter har icke-reella rötter i konjugerade par.'},
}


def delsvar_i(k):
    for uid, svar in DELSVAR.items():
        q = k.kopia(uid)
        s = q['s']
        starter = [m.start() for m in re.finditer(r'<div class="facit-arbete">', s) if s[:m.start()].endswith('</span>')]
        for i in sorted(svar, reverse=True):
            slut = slut_div(s, starter[i])
            if 'class="facit-svar"' in s[starter[i]:slut]:
                continue
            s = s[:slut] + svarsrad(svar[i]) + s[slut:]
        q['s'] = s
        k.byt(q)


def omdela(q):
    """Sju facit där delarna kommit fel, t.ex. ”För b) löser vi” som blivit en egen del. Delarna byggs om."""
    li = alla_li(q['s'])
    uid = q['id']
    if uid == '1.11':
        assert len(li) == 14
        return bygg([('a)', li[0:8], r'\(h(t)=8+6\sin\left(\frac{\pi t}{6}\right)\).'),
                     ('b)', ['<li><p>Lös olikheten</p></li>'] + li[10:14], 'Under 4 sekunder av varje varv.')])
    if uid == '1.294':
        assert len(li) == 7
        sista = li[6].replace(r'\(\pi t/20=\pi/6\Rightarrow t=\)<strong>\(10/3\) s ≈ 3,33 s</strong>',
                              r'\(\pi t/20=\pi/6\Rightarrow t=10/3\approx3{,}33\) s')
        assert sista != li[6]
        return bygg([('a)', li[0:4], r'\(h(t)=25+20\sin\left(\frac{\pi t}{20}\right)\).'),
                     ('b)', li[4:6] + [sista], r'\(t=\frac{10}{3}\approx3{,}33\) s.')])
    if uid == '2.106':
        assert len(li) == 5
        return bygg([('a)', li[0:3], r'\(f\) är växande för \(-2\lt x\lt1\) och \(x\gt4\).'),
                     ('b)', [r"<li><p>Samma teckenstudie visar var \(f'(x)\lt0\).</p></li>"],
                      r'\(f\) är avtagande för \(x\lt-2\) och \(1\lt x\lt4\).'),
                     ('c)', [re.sub(r'</?strong>', '', x) for x in li[3:5]],
                      r'Minimipunkter vid \(x=-2\) och \(x=4\) och en maximipunkt vid \(x=1\).')])
    if uid == '2.240':
        assert len(li) == 4
        rena = [re.sub(r'</?strong>', '', x) for x in li]
        return bygg([('a)', rena[0:1], r'\(x\lt-1\) och \(x\gt2\).'),
                     ('b)', rena[1:2], r'\(x=-1\) och \(x=2\).'),
                     ('c)', rena[2:4], r'Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=2\).')])
    if uid == '4.195':
        assert len(li) == 4
        return bygg([('a)', [r'<li><p>Realdelarna och imaginärdelarna ger direkt \(a=5\) och \(b=-2\).</p></li>'],
                      r'\(a=5\) och \(b=-2\).'),
                     ('b)', [r'<li><p>\(2a=8\) och \(b-1=3\).</p></li>'], r'\(a=4\) och \(b=4\).'),
                     ('c)', [r'<li><p>\((a+2)+(b-1)i=7+4i\) ger \(a+2=7\) och \(b-1=4\).</p></li>'],
                      r'\(a=5\) och \(b=5\).'),
                     ('d)', li[2:3] + [li[3].replace(r'\(\boxed{a=3,b=2}\)', r'\(a=3\) och \(b=2\)')],
                      r'\(a=3\) och \(b=2\).')], fore=li[0:1])
    if uid == '4.137':
        assert len(li) == 4
        return bygg([('a)', li[0:1], r'\(\overline z=2+3i\).'),
                     ('b)', li[1:2], r'\(|z|=\sqrt{13}\).'),
                     ('c)', li[2:4], r'\(z\) och \(\overline z\) är speglingar av varandra i reella axeln, och speglingen ändrar inte avståndet till origo.')])
    if uid == '4.129':
        assert len(li) == 5
        return bygg([('a)', li[0:2], r'\(p(2)=0\), så \(x-2\) är en faktor.'),
                     ('b)', li[2:5], r'\(p(x)=(x-3)(x-2)(x+2)\).'),
                     ('c)', [r'<li><p>Enligt nollproduktmetoden är rötterna nollställena till faktorerna i b).</p></li>'],
                      r'\(x=-2\), \(x=2\) eller \(x=3\).')])
    if uid in HANDDELAR:
        fore, delar = HANDDELAR[uid]
        return bygg([(chr(97 + i) + ')', [L(t) for t in steg], sv) for i, (steg, sv) in enumerate(delar)],
                    [L(t) for t in fore])
    raise KeyError(uid)



def L(text):
    return '<li><p>%s</p></li>' % text


# Facit där alla delars svar stod i en enda del, åtskilda av radbrytningar. Delarna skrivs ut med ett kort resonemang.
HANDDELAR = {
    '1.35': (['Sinus och cosinus varierar mellan \\(-1\\) och \\(1\\). Multiplicera med faktorn framför och lägg till konstanten.'],
             [(['\\(3\\sin x\\) varierar mellan \\(-3\\) och \\(3\\), så \\(f(x)\\) varierar mellan \\(7-3=4\\) och \\(7+3=10\\).'],
               'Största värdet är 10 och minsta värdet är 4.'),
              (['\\(-5\\cos x\\) varierar mellan \\(-5\\) och \\(5\\), så \\(g(x)\\) varierar mellan \\(2-5=-3\\) och \\(2+5=7\\).'],
               'Största värdet är 7 och minsta värdet är \\(-3\\).'),
              (['\\(2\\sin(3x)\\) varierar mellan \\(-2\\) och \\(2\\), så \\(h(x)\\) varierar mellan \\(-6\\) och \\(-2\\).'],
               'Största värdet är \\(-2\\) och minsta värdet är \\(-6\\).'),
              (['\\(6\\cos(2x)\\) varierar mellan \\(-6\\) och \\(6\\), så \\(p(x)\\) varierar mellan \\(-7\\) och \\(5\\).'],
               'Största värdet är 5 och minsta värdet är \\(-7\\).')]),
    '1.113': (['Tangens har perioden \\(\\pi\\). För \\(\\tan(bx+c)\\) är perioden \\(\\pi/|b|\\), och asymptoterna ligger där argumentet är \\(\\frac\\pi2+n\\pi\\).'],
              [(['Asymptoterna ligger där \\(x=\\frac\\pi2+n\\pi\\).'],
                'Perioden är \\(\\pi\\) och asymptoterna är \\(x=\\frac\\pi2+n\\pi\\).'),
               (['\\(2x=\\frac\\pi2+n\\pi\\) ger \\(x=\\frac\\pi4+n\\frac\\pi2\\).'],
                'Perioden är \\(\\frac\\pi2\\) och asymptoterna är \\(x=\\frac\\pi4+n\\frac\\pi2\\).'),
               (['\\(x-\\frac\\pi4=\\frac\\pi2+n\\pi\\) ger \\(x=\\frac{3\\pi}4+n\\pi\\).'],
                'Perioden är \\(\\pi\\) och asymptoterna är \\(x=\\frac{3\\pi}{4}+n\\pi\\).'),
               (['Faktorn 2 och tillägget 1 påverkar varken perioden eller asymptoterna.', '\\(3x=\\frac\\pi2+n\\pi\\) ger \\(x=\\frac\\pi6+n\\frac\\pi3\\).'],
                'Perioden är \\(\\frac\\pi3\\) och asymptoterna är \\(x=\\frac\\pi6+n\\frac\\pi3\\).')]),
    '1.133': (['I \\(y=A\\sin(bx)+d\\) eller \\(y=A\\cos(bx)+d\\) är amplituden \\(|A|\\), perioden \\(2\\pi/|b|\\) och medellinjen \\(y=d\\).'],
              [(['\\(A=4\\), \\(b=1\\) och \\(d=2\\).'], 'Amplituden är 4, perioden \\(2\\pi\\) och medellinjen \\(y=2\\).'),
               (['\\(A=3\\), \\(b=2\\) och \\(d=-1\\).'], 'Amplituden är 3, perioden \\(\\pi\\) och medellinjen \\(y=-1\\).'),
               (['\\(A=-5\\), så amplituden är \\(|-5|=5\\). Med \\(b=\\frac12\\) blir perioden \\(\\frac{2\\pi}{1/2}=4\\pi\\).'],
                'Amplituden är 5, perioden \\(4\\pi\\) och medellinjen \\(y=0\\).'),
               (['\\(A=2\\), \\(b=3\\) och \\(d=4\\).'], 'Amplituden är 2, perioden \\(\\frac{2\\pi}{3}\\) och medellinjen \\(y=4\\).')]),
    '1.136': (['I \\(f(x)=3\\cos(2x-\\pi)+1\\) är amplituden 3 och medellinjen \\(y=1\\).'],
              [(['Amplituden är faktorn framför cosinus.'], 'Amplituden är 3.'),
               (['\\(T=\\frac{2\\pi}{2}=\\pi\\).'], 'Perioden är \\(\\pi\\).'),
               (['Största värdet är medellinjen plus amplituden: \\(1+3=4\\).'], 'Största värdet är 4.'),
               (['Minsta värdet är medellinjen minus amplituden: \\(1-3=-2\\).'], 'Minsta värdet är \\(-2\\).')]),
    '2.85': (['Kedjeregeln: derivatan av \\(e^{g(x)}\\) är \\(g\'(x)e^{g(x)}\\).'],
             [(['Inre derivatan är 3.'], '\\(3e^{3x}\\).'),
              (['Inre derivatan är \\(2x\\).'], '\\(2xe^{x^2}\\).'),
              (['Inre derivatan är 2.'], '\\(2e^{2x-5}\\).'),
              (['Inre derivatan är \\(-2\\), så derivatan blir \\(5\\cdot(-2)e^{-2x}\\).'], '\\(-10e^{-2x}\\).')]),
    '2.92': (['Kedjeregeln: derivera den yttre funktionen och multiplicera med inre derivatan.'],
             [(['Inre derivatan är 4.'], '\\(4\\cos 4x\\).'),
              (['Derivatan av \\(\\cos u\\) är \\(-\\sin u\\), och inre derivatan är 3.'], '\\(-3\\sin(3x-1)\\).'),
              (['Inre derivatan är \\(2x\\).'], '\\(2x\\cos(x^2)\\).'),
              (['Inre derivatan är \\(4x\\).'], '\\(-4x\\sin(2x^2+1)\\).')]),
    '2.56': (['Kedjeregeln: derivera den yttre funktionen och multiplicera med inre derivatan.'],
             [(['Inre derivatan är 5.'], '\\(5\\cos 5x\\).'),
              (['Inre derivatan är 7.'], '\\(-7\\sin 7x\\).'),
              (['Derivatan av \\(\\tan u\\) är \\(\\frac{1}{\\cos^2u}\\), och inre derivatan är 3.'], '\\(\\frac{3}{\\cos^2(3x)}\\).'),
              (['Inre derivatan är \\(\\pi\\), så derivatan blir \\(2\\cdot(-\\sin(\\pi x))\\cdot\\pi\\).'], '\\(-2\\pi\\sin(\\pi x)\\).')]),
    '2.171': (['Den inre funktionen är det uttryck som den yttre funktionen verkar på. Att se den gör kedjeregelns extra faktor tydlig.'],
              [(['Logaritmen verkar på \\(1+x^2\\).'], '\\(u=1+x^2\\).'),
               (['Sinus verkar på \\(e^x\\).'], '\\(u=e^x\\).'),
               (['Det som upphöjs till 4 är \\(1+\\cos x\\).'], '\\(u=1+\\cos x\\).')]),
    '2.65': (['Derivera term för term. Skriv rötter och bråk som potenser: \\(\\sqrt x=x^{1/2}\\) och \\(\\frac1{x^3}=x^{-3}\\).'],
             [(['\\(12x^3+2\\). Konstanten \\(-9\\) har derivatan 0.'], "\\(f'(x)=12x^3+2\\)."),
              (['\\(\\frac5x=5x^{-1}\\) har derivatan \\(-5x^{-2}\\).'], "\\(g'(x)=-\\frac{5}{x^2}+2x\\)."),
              (['\\(2x^{1/2}\\) har derivatan \\(x^{-1/2}\\) och \\(-x^{-3}\\) har derivatan \\(3x^{-4}\\).'], "\\(h'(x)=\\frac{1}{\\sqrt x}+\\frac{3}{x^4}\\)."),
              (['\\(e^x\\) har derivatan \\(e^x\\), och konstanten 7 har derivatan 0.'], "\\(q'(x)=4e^x\\).")]),
    '2.67': (['Produktregeln: \\((uv)\'=u\'v+uv\'\\).'],
             [(['\\(e^{2x}+x\\cdot2e^{2x}\\).'], '\\(e^{2x}(1+2x)\\).'),
              (['\\(1\\cdot\\ln x+x\\cdot\\frac1x\\).'], '\\(\\ln x+1\\).'),
              (['\\(e^x\\cos x+e^x(-\\sin x)\\).'], '\\(e^x(\\cos x-\\sin x)\\).'),
              (['\\(3\\sin 2x+(3x+2)\\cdot2\\cos 2x\\).'], '\\(3\\sin 2x+2(3x+2)\\cos 2x\\).')]),
    '2.82': (['Derivera först och sätt sedan in \\(x\\)-värdet.'],
             [(["\\(f'(x)=3x^2-2\\), så \\(f'(2)=12-2\\)."], "\\(f'(2)=10\\)."),
              (["\\(g(x)=4x^{1/2}\\) ger \\(g'(x)=\\frac{2}{\\sqrt x}\\), så \\(g'(4)=\\frac22\\)."], "\\(g'(4)=1\\)."),
              (["\\(h'(x)=e^x+2x\\), så \\(h'(0)=1+0\\)."], "\\(h'(0)=1\\)."),
              (["\\(p(x)=3x^{-1}\\) ger \\(p'(x)=-\\frac{3}{x^2}\\), så \\(p'(-1)=-\\frac31\\)."], "\\(p'(-1)=-3\\).")]),
    '2.89': (['Kvotregeln: \\(\\left(\\frac uv\\right)\'=\\frac{u\'v-uv\'}{v^2}\\). Förenkla täljaren efter deriveringen.'],
             [(['\\(\\frac{2(x+1)(x^2+1)-(x+1)^2\\cdot2x}{(x^2+1)^2}\\). Bryt ut \\(2(x+1)\\): täljaren blir \\(2(x+1)(x^2+1-x^2-x)\\).'],
               '\\(\\frac{2(x+1)(1-x)}{(x^2+1)^2}\\).'),
              (['\\(\\frac{2e^{2x}(x+1)-e^{2x}}{(x+1)^2}\\).'], '\\(\\frac{e^{2x}(2x+1)}{(x+1)^2}\\).'),
              (['\\(\\frac{\\cos x(1+\\cos x)+\\sin^2x}{(1+\\cos x)^2}\\). Med \\(\\sin^2x+\\cos^2x=1\\) blir täljaren \\(1+\\cos x\\).'],
               '\\(\\frac{1}{1+\\cos x}\\).'),
              (['\\(\\frac{(\\ln x+1)(x+1)-x\\ln x}{(x+1)^2}\\).'], '\\(\\frac{x+\\ln x+1}{(x+1)^2}\\).')]),
    '2.94': (['Produktregeln: \\((uv)\'=u\'v+uv\'\\). Bryt sedan ut gemensamma faktorer.'],
             [(['\\(2xe^{-x}-x^2e^{-x}\\).'], '\\(xe^{-x}(2-x)\\).'),
              (['\\((1+x)^5+5x(1+x)^4\\).'], '\\((1+x)^4(1+6x)\\).'),
              (['\\(\\cos x\\cos x+\\sin x(-\\sin x)\\).'], '\\(\\cos^2x-\\sin^2x=\\cos 2x\\).'),
              (['\\(\\ln(x^2)=2\\ln x\\), så funktionen är \\(2x^2\\ln x\\). Derivatan blir \\(4x\\ln x+2x^2\\cdot\\frac1x\\).'],
               '\\(2x(2\\ln x+1)\\).')]),
    '2.115': (['Tangentens lutning är derivatans värde i punkten.'],
              [(["\\(y'=2x+3\\), så lutningen är \\(2+3\\)."], 'Lutningen är 5.'),
               (["\\(y'=3x^2\\), så lutningen är \\(3\\cdot(-2)^2\\)."], 'Lutningen är 12.'),
               (["\\(y'=2e^x\\), så lutningen är \\(2e^0\\)."], 'Lutningen är 2.')]),
    '2.27': (['Kedjeregeln: \\((e^{g(x)})\'=g\'(x)e^{g(x)}\\).'],
             [(['Inre derivatan är 5.'], '\\(5e^{5x}\\).'),
              (['Inre derivatan är \\(-1\\).'], '\\(-3e^{-x}\\).'),
              (['Inre derivatan är \\(2x+2\\).'], '\\((2x+2)e^{x^2+2x}\\).'),
              (['Konstanten 2 har derivatan 0. Inre derivatan av \\(\\sqrt x\\) är \\(\\frac{1}{2\\sqrt x}\\).'], '\\(\\frac{e^{\\sqrt x}}{2\\sqrt x}\\).')]),
    '2.95': (['Förenkla med logaritmlagarna och \\(e^{\\ln x}=x\\) innan du deriverar, om det går.'],
             [(['Kedjeregeln: \\(\\frac{u\'}{u}\\) med \\(u=e^{3x}+1\\).'], '\\(\\frac{3e^{3x}}{e^{3x}+1}\\).'),
              (['\\(e^{\\ln x}=x\\).'], 'Derivatan är 1.'),
              (['\\(\\ln\\sqrt x=\\frac12\\ln x\\).'], '\\(\\frac{1}{2x}\\).'),
              (['\\(e^{2\\ln x}=e^{\\ln x^2}=x^2\\).'], '\\(2x\\).')]),
    '2.120': (['Argumentet till \\(\\ln\\) måste vara positivt.'],
              [(['\\(x-3\\gt0\\).'], '\\(x\\gt3\\).'),
               (['\\(7-x\\gt0\\).'], '\\(x\\lt7\\).'),
               (['\\(x^2-4\\gt0\\), alltså \\(x^2\\gt4\\).'], '\\(x\\lt-2\\) eller \\(x\\gt2\\).'),
               (['\\(2x+5\\gt0\\).'], '\\(x\\gt-\\frac52\\).')]),
    '2.142': (['\\(\\ln x=a\\) betyder att \\(x=e^a\\). Två lika logaritmer har lika argument.'],
              [(['\\(x=e^0\\).'], '\\(x=1\\).'),
               (['\\(x=e^3\\).'], '\\(x=e^3\\).'),
               (['\\(x+2=7\\).'], '\\(x=5\\).'),
               (['\\(2\\ln x=\\ln(x^2)\\), så \\(x^2=16\\). Eftersom \\(x\\gt0\\) gäller bara den positiva roten.'], '\\(x=4\\).')]),
    '2.114': (['Lodräta asymptoter finns där nämnaren är 0. För stora \\(|x|\\) närmar sig grafen den del som inte går mot 0.'],
              [(['\\(\\frac{3}{x-2}\\to0\\) för stora \\(|x|\\).'], '\\(x=2\\) och \\(y=1\\).'),
               (['\\(\\frac{2x+1}{x+4}=2-\\frac{7}{x+4}\\).'], '\\(x=-4\\) och \\(y=2\\).'),
               (['\\(\\frac1x\\to0\\) för stora \\(|x|\\), så grafen närmar sig \\(y=2x-3\\).'], '\\(x=0\\) och \\(y=2x-3\\).'),
               (['Polynomdivision ger \\(p(x)=x+1+\\frac{2}{x-1}\\).'], '\\(x=1\\) och \\(y=x+1\\).')]),
    '4.09': (['Vid multiplikation multipliceras beloppen och argumenten adderas. Vid division divideras beloppen och argumenten subtraheras.'],
             [(['\\[r=2\\cdot3=6,\\qquad v=\\frac{\\pi}{6}+\\frac{\\pi}{4}=\\frac{5\\pi}{12}.\\]'],
               '\\(6\\left(\\cos\\frac{5\\pi}{12}+i\\sin\\frac{5\\pi}{12}\\right)\\).'),
              (['\\[r=\\frac82=4,\\qquad v=\\frac{5\\pi}{6}-\\frac{\\pi}{3}=\\frac{\\pi}{2}.\\]'],
               '\\(4\\left(\\cos\\frac\\pi2+i\\sin\\frac\\pi2\\right)=4i\\).'),
              (['\\[r=5\\cdot2=10,\\qquad v=\\frac{7\\pi}{6}+\\frac{5\\pi}{6}=2\\pi.\\]', 'Argumentet \\(2\\pi\\) ger samma riktning som 0.'],
               '\\(10(\\cos0+i\\sin0)=10\\).'),
              (['\\[r=\\frac63=2,\\qquad v=\\frac{3\\pi}{2}-\\frac{\\pi}{2}=\\pi.\\]'],
               '\\(2(\\cos\\pi+i\\sin\\pi)=-2\\).')]),
    '4.91': (['De Moivres formel: beloppet upphöjs till \\(n\\) och argumentet multipliceras med \\(n\\).'],
             [(['Beloppet är 1 och argumentet blir \\(3\\cdot20^\\circ=60^\\circ\\).', '\\(\\cos60^\\circ=\\frac12\\) och \\(\\sin60^\\circ=\\frac{\\sqrt3}{2}\\).'],
               '\\(\\frac12+\\frac{\\sqrt3}{2}i\\).'),
              (['Beloppet blir \\(2^2=4\\) och argumentet \\(2\\cdot45^\\circ=90^\\circ\\).', '\\(\\cos90^\\circ=0\\) och \\(\\sin90^\\circ=1\\).'],
               '\\(4i\\).'),
              (['Beloppet blir \\(3^4=81\\) och argumentet \\(4\\cdot\\frac\\pi6=\\frac{2\\pi}{3}\\).', '\\(\\cos\\frac{2\\pi}{3}=-\\frac12\\) och \\(\\sin\\frac{2\\pi}{3}=\\frac{\\sqrt3}{2}\\).'],
               '\\(-\\frac{81}{2}+\\frac{81\\sqrt3}{2}i\\).')]),
}
OMDELA = ['1.11', '1.294', '2.106', '2.240', '4.195', '4.137', '4.129'] + list(HANDDELAR)


def marken_ok(s):
    m = re.findall(r'<span class="facit-mark">([^<]*)</span>', s)
    return m == [chr(97 + i) + ')' for i in range(len(m))]


# Rättelser i deluppgifter (id#index) och i huvudfacit: svar i räknarformat skrivs som matematik.
DELERSATT = [
    ('2.494', r"f\'(x)=", "f'(x)="),
    ('2.494', r"f\'(1)=", "f'(1)="),
    ('2.218', r"u\'=2x", "u'=2x"),
    ('1.93', r'\(2*\pi/3\)', r'\(\frac{2\pi}{3}\)'),
    ('1.93#1', r'\(2*\pi/3\)', r'\(\frac{2\pi}{3}\)'),
    ('2.197', r'\boxed{e^x*x/(x+1)^2}', r'\boxed{\frac{xe^x}{(x+1)^2}}'),
    ('2.197#0', r'\boxed{e^x*x/(x+1)^2}', r'\boxed{\frac{xe^x}{(x+1)^2}}'),
    ('2.87#0', r'<strong>Svar:</strong> ln(x)+1</p>', r"<strong>Svar:</strong> \(f'(x)=\ln x+1\).</p>"),
    ('4.22#0', r'<strong>Svar:</strong> 1+2*i</p>', r'<strong>Svar:</strong> \(1+2i\).</p>'),
    ('4.22#1', r'<strong>Svar:</strong> -5*i</p>', r'<strong>Svar:</strong> \(-5i\).</p>'),
    ('4.22#2', r'<strong>Svar:</strong> (8)/(5)+(4)/(5)*i</p>', r'<strong>Svar:</strong> \(\frac85+\frac45i\).</p>'),
    ('4.22#3', r'<strong>Svar:</strong> 2-(2)/(3)*i</p>', r'<strong>Svar:</strong> \(2-\frac23i\).</p>'),
    ('4.119#2', r'<strong>Svar:</strong> -2*i</p>', r'<strong>Svar:</strong> \(-2i\).</p>'),
    ('4.119#3', r'<strong>Svar:</strong> (1)/(2)+(1)/(2)*i</p>', r'<strong>Svar:</strong> \(\frac12+\frac12i\).</p>'),
    ('4.194#1', r'<strong>Svar:</strong> -8*i</p>', r'<strong>Svar:</strong> \(-8i\).</p>'),
    ('4.194#3', r'<strong>Svar:</strong> (3)/(25)+(4)/(25)*i</p>', r'<strong>Svar:</strong> \(\frac{3}{25}+\frac{4}{25}i\).</p>'),
]


def delersatt(k):
    for nyckel, gammal, ny in DELERSATT:
        uid, _, idx = nyckel.partition('#')
        q = k.kopia(uid)
        mal = q['spelDelar'][int(idx)] if idx else q
        if gammal not in mal['s']:
            GJORDA.append(nyckel)
            continue
        assert mal['s'].count(gammal) == 1, nyckel
        mal['s'] = mal['s'].replace(gammal, ny)
        k.byt(q)


def rattelser(k):
    for uid, gammal, ny in ERSATT:
        q = k.kopia(uid)
        if gammal not in q['s']:
            GJORDA.append(uid)  # redan rättad vid en tidigare körning
            continue
        assert q['s'].count(gammal) == 1, (uid, gammal)
        q['s'] = q['s'].replace(gammal, ny)
        k.byt(q)
    delersatt(k)
    for uid, html in FACIT.items():
        q = k.kopia(uid)
        if q['s'] != html and 'class="facit-svar"' not in q['s']:
            q['s'] = html
            k.byt(q)
    for uid in OMDELA:
        q = k.kopia(uid)
        if 'class="facit-del"' in q['s'] and marken_ok(q['s']) and 'class="facit-svar"' in q['s'] and '<strong>Svar:</strong>' in q['s']:
            continue
        q['s'] = omdela(q)
        k.byt(q)


def form(s):
    """Svarsraden i standardform: ”Svar:” i ett vanligt stycke eller sist i ett steg blir en svarsrad."""
    s = s.replace('<p><strong>Svar:', '<p class="facit-svar"><strong>Svar:')
    s = s.replace('<p>Svar: ', '<p class="facit-svar"><strong>Svar:</strong> ')
    return normalisera(svar_ur_steg(s))


def struktur(k):
    for q0 in k.bank:
        q = k.kopia(q0['id'])
        s = q.get('s') or ''
        if 'class="facit-del"' in s:
            ny = bygg_om(packa_upp(s))
            if ny != s:
                q['s'] = ny
        if q.get('s'):
            q['s'] = form(q['s'])
        for e in q.get('spelDelar') or []:
            if e.get('s'):
                e['s'] = form(e['s'])
        k.byt(q)


SAKNAS, HARLEDDA, GJORDA = [], [], []


# Facit med flera deluppgifter där svarsraden bara svarade på den sista delen. Alla delar får svar.
HELSVAR = {
    '1.21': [r'\(\tan v=\frac x8\) i den rätvinkliga triangeln, alltså \(x=8\tan v\).', r'Det tar cirka 3,75 s.'],
    '1.151': [r'Amplituden är 3, medellinjen är \(y=2\) och perioden är \(4\pi\).', r'\(x=\frac{2\pi}{3}\).', r'\(-1\le f(x)\le5\).'],
    '2.559': [r'Cirka 0,262 rad/h.', r'Cirka 852 km/h.'],
    '1.02': [r'Största höjden är 40 m och minsta höjden är 4 m.', r'Cirka 13,3 min.'],
    '2.36': [r'\(x\gt2\).', r'\(x=2\).', r'\(f^{-1}(x)=e^{x-1}+2\).'],
    '2.72': [r"\(T'(x)=1{,}3\cos(0{,}26x)\).", r'Temperaturen ökar med cirka 0,66 °C/h.'],
    '2.87': [r"\(f'(x)=\ln x+1\).", r'\(y=2x-e\).'],
    '2.55': [r'\(x=1\) och \(y=x+1\).', r'Maximipunkten är \((1-\sqrt2;\ 2-2\sqrt2)\) och minimipunkten \((1+\sqrt2;\ 2+2\sqrt2)\).'],
    '3.114': [r'\(b-a=4\).', r'\(b-a=4\sqrt3\).'],
    '3.139': [r'Förflyttningen är \(\frac43\) längdenheter.', r'Den totala sträckan är 4 längdenheter.'],
    '3.05': [r'\(a=3\).', r'\(m=1-2^{-1/3}\approx0{,}206\).'],
    '3.41': [r'\(k=\frac12\).', r'\(P(X\gt1{,}5)=\frac{7}{16}\approx0{,}44\).'],
    '3.93': [r'\(k=\frac34\).', r'\(P(0{,}5\le X\le1{,}5)=\frac{11}{16}\).'],
    '3.99': [r'\(k=\frac12\).', r'\(P(X\gt1)=\frac34\).'],
    '4.56': [r'\(e^{i\pi}=-1\).', r'\(\frac32+\frac{3\sqrt3}{2}i\).', r'Absolutbeloppet är 2 och ett argument är \(\frac{3\pi}{4}\).'],
    '4.107': [r'\(z^5=16-16\sqrt3\,i\).', r'\(\frac1z=\frac14-\frac{\sqrt3}{4}i=\frac12e^{-i\pi/3}\).', r'\(|1/z|=\dfrac12\), och \(|z|\,|1/z|=2\cdot\frac12=1\).'],
    '4.514': [r'1.', r'\(i\).'],
    '4.45': [r'\(p(1)=0\), så \(x-1\) är en faktor.', r'\(p(x)=(x-1)(x-3)(x+2)\). Rötterna är \(x=-2\), \(x=1\) och \(x=3\).'],
    '1.638': [r'\(30^\circ\) åt höger.', r'Perioden är \(180^\circ\).'],
    '1.01': r'a) Amplituden är 5. b) Perioden är \(\frac\pi2\). c) Medellinjen är \(y=2\). d) Största värdet är 7 och minsta värdet är \(-3\).',
    '1.72': r'a) Amplituden är 3. b) Perioden är \(\pi\). c) Medellinjen är \(y=-4\). d) Största värdet är \(-1\) och minsta värdet är \(-7\).',
    '1.93': r'a) Amplituden är 4. b) Perioden är \(\frac{2\pi}{3}\). c) Största värdet är 2 och minsta värdet är \(-6\).',
    '2.119': r'a) \(A(x)=180x-2x^2\). b) Måtten är 45 m × 90 m. Arean är då 4050 m².',
    '2.188': r'a) Radien ökar med cirka 0,80 m/s. b) Arean ökar med 20 m²/s.',
    '2.16': r'a) Maximipunkten är \((-1,2)\) och minimipunkten är \((1,-2)\). b) \(f\) är växande för \(x\lt-1\) och \(x\gt1\) och avtagande för \(-1\lt x\lt1\). c) Grafen stiger till \((-1,2)\), sjunker till \((1,-2)\) och stiger sedan.',
    '2.264': r'a) \(x=-1\) och \(y=2x-1\). b) Maximipunkten är ungefär \((-2{,}414;\ -8{,}657)\) och minimipunkten ungefär \((0{,}414;\ 2{,}657)\). c) Nej, grafen skär inte \(x\)-axeln.',
    '2.64': r"a) \(f_a'(x)=\frac{x-a}{x}\) är negativ för \(x\lt a\) och positiv för \(x\gt a\), så det finns exakt en minimipunkt. b) \((a;\ a-a\ln a)\). c) Det finns inget sådant \(a\).",
    '2.265': r'a) \(x=1\). b) Minsta värdet är \(\ln2+1\approx1{,}693\). c) \(x=2\) och \(x\approx5{,}922\).',
    '2.266': r'a) Ungefär \((0{,}693;\ 0{,}847)\). b) \(x=0\) och \(x\approx1{,}594\).',
    '2.156': r'a) \(x=-1\) och \(y=x+1\). b) Nej, \(\frac{2}{x+1}\) är aldrig 0, så grafen skär inte \(y=x+1\).',
    '2.268': r'a) Minsta värdet är ungefär 9,953. b) \(x\approx0{,}451\), \(x=2\) och \(x\approx2{,}215\).',
    '4.93': r'a) \(a=2\) och \(b=-5\). b) \(z=2\), \(z=-1\) eller \(z=-3\).',
    '4.623': r'a) Integralen är positiv. b) Ungefär 0,774.',
    '4.626': r'a) Integralen är positiv. b) Ungefär 0,461.',
}


def helsvar(k):
    for uid, text in HELSVAR.items():
        q = k.kopia(uid)
        q['s'] = lagg_till(re.sub(r'<p class="facit-svar">.*?</p>', '', q['s'], flags=re.S), text)
        k.byt(q)


def svar(k):
    helsvar(k)
    for uid, text in SVAR.items():
        q = k.kopia(uid)
        if 'class="facit-svar"' in q['s']:
            continue
        try:
            q['s'] = lagg_till(q['s'], text)
        except AssertionError as e:
            raise AssertionError((uid, e))
        k.byt(q)
    for q0 in k.bank:
        if not q0.get('spelDelar'):
            continue
        q = k.kopia(q0['id'])
        harled = None
        for i, e in enumerate(q['spelDelar']):
            d = e.get('s') or ''
            if not d or 'class="facit-svar"' in d:
                continue
            nyckel = q['id'] + '#' + str(i)
            if nyckel in SPEL:
                text = SPEL[nyckel]
            else:
                if harled is None:
                    harled = delsvar(q['s'], len(q['spelDelar'])) or []
                if not harled:
                    SAKNAS.append(nyckel)
                    continue
                text = harled[i]
                HARLEDDA.append((nyckel, text))
            assert d.startswith('<div class="facit-v2') and d.endswith('</div>'), nyckel
            e['s'] = d[:-len('</div>')] + svarsrad(text) + '</div>'
        k.byt(q)


def main():
    k = Strangbyte('mato2')
    rattelser(k)
    struktur(k)
    delsvar_i(k)
    svar(k)
    if '--visa' in sys.argv:
        for nyckel, text in HARLEDDA:
            print('H', nyckel, text)
        print('saknas', len(SAKNAS), ' '.join(SAKNAS[:40]))
    k.spara('--skriv' in sys.argv)


main()
