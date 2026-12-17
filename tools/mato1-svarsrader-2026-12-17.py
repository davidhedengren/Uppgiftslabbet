r"""Ma3c: svarsrad i facit som saknar den (2026-12-17).

FACITMALL kräver en svarsrad (<p class="facit-svar"><strong>Svar:</strong> …</p>) sist i varje facit. 389 facit i
Ma3c saknade den. De flesta var resonemangs- och textuppgifter där slutsatsen bara stod i sista steget. Svarsraden
skrivs för hand för varje kort och sammanfattar hela svaret på frågan, inte bara sista steget. Arbetet görs område
för område.

  python -X utf8 tools/mato1-svarsrader-2026-12-17.py [--skriv]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SVAR = {
    # extrempunkter
    '2.116': r'\(f\) är växande för \(x\le-1\) och \(x\ge2\) och avtagande för \(-1\le x\le2\). Maximipunkt vid \(x=-1\), minimipunkt vid \(x=2\).',
    '2.135': r'Minimipunkt vid \(x=0\) och maximipunkt vid \(x=4\).',
    '2.140': r'\(f\) är växande för \(x\le-1\) och \(x\ge3\) och avtagande för \(-1\le x\le3\). Maximipunkt vid \(x=-1\), minimipunkt vid \(x=3\).',
    '2.145': r'Derivatan är noll vid \(x=0\) och \(x=2\). Minimipunkt vid \(x=0\), terrasspunkt vid \(x=2\).',
    '2.150': r'\(f\) är avtagande för \(x\le-2\), växande för \(-2\le x\le2\) och avtagande för \(x\ge2\). Minimipunkt vid \(x=-2\), maximipunkt vid \(x=2\).',
    '2.151': r'\(f\) är växande för \(x\le1\) och \(x\ge3\) och avtagande för \(1\le x\le3\). Maximipunkt vid \(x=1\), minimipunkt vid \(x=3\).',
    '2.155': r'Derivatan är noll vid \(x=0\) och \(x=3\). Terrasspunkt vid \(x=0\), minimipunkt vid \(x=3\).',
    '2.206': r'Maximipunkt \((0,\,0)\) och minimipunkter \((-\sqrt2,\,-4)\) och \((\sqrt2,\,-4)\).',
    '2.236': r'Extrempunkterna ligger vid \(x=-1\) och \(x=1\) och det vertikala avståndet är 4, oavsett \(C\).',
    '2.244': r'Maximipunkt vid \(x=0\) och minimipunkter vid \(x=\pm\sqrt2\). \(C\) försvinner när man deriverar.',
    '2.265': r'\(f^{\prime}(1)=0\), och grafen till \(f^{\prime}\) tangerar \(x\)-axeln vid \(x=1\) utan att byta tecken.',
    '2.269': r'Terrasspunkt vid \(x=0\), eftersom derivatan inte byter tecken där. Minimipunkt vid \(x=3\).',
    '2.275': r'Maximipunkt vid \(x=0\) och minimipunkt vid \(x=4\).',
    '2.276': r'Horisontell tangent vid \(x=-2\) och \(x=1\). Minimipunkt vid \(x=-2\), terrasspunkt vid \(x=1\).',
    '2.277': r'Om \(f\) är kontinuerlig har grafen ett lokalt minimum vid \(x=1\). \(f^{\prime}(1)\) behöver inte vara definierad; grafen kan ha en spets.',
    '2.278': r'Nej. Derivatan byter inte tecken vid \(x=2\), så punkten är ingen extrempunkt. Den kan vara en terrasspunkt.',
    '2.280': r'Nej, \(x=2\) är varken maximi- eller minimipunkt. Derivatan byter inte tecken, så grafen har en terrasspunkt där.',
    '2.281': r'\(f\) är växande för \(x\le-2\) och \(x\ge4\) och avtagande för \(-2\le x\le4\). Maximipunkt vid \(x=-2\), minimipunkt vid \(x=4\).',
    '2.283': r'Till exempel \(f^{\prime}(x)\lt0\) för \(x\lt-2\), \(f^{\prime}(x)\gt0\) för \(-2\lt x\lt3\) och \(f^{\prime}(x)\lt0\) för \(x\gt3\).',
    '2.284': r'Om \(a\ne-2\): terrasspunkt vid \(x=a\) och extrempunkt vid \(x=-2\). Om \(a=-2\): bara en punkt, vid \(x=-2\), och den är en extrempunkt.',
    '2.376': r'Maximipunkt vid \(x=-3\) och terrasspunkt vid \(x=1\).',
    '2.377': r'Minimipunkt vid \(x=0\) och terrasspunkt vid \(x=2\).',
    '2.381': r'\(f\) är avtagande för \(x\le-2\), växande för \(-2\le x\le2\) och avtagande för \(x\ge2\). Minimipunkt vid \(x=-2\), maximipunkt vid \(x=2\).',
    '2.382': r'Terrasspunkt vid \(x=-1\) och minimipunkt vid \(x=2\).',
    '2.383': r'En maximipunkt vid \(x=0\) och en minimipunkt vid \(x=2\).',
    '2.417': r'a) \(x=-2\), \(x=0\) och \(x=2\). b) Minimipunkter vid \(x=\pm2\) och maximipunkt vid \(x=0\).',
    '2.419': r'\(f\) är växande för \(x\le-2\) och \(x\ge1\) och avtagande för \(-2\le x\le1\). Maximipunkt vid \(x=-2\), minimipunkt vid \(x=1\).',
    '2.524': r'\(f^{\prime}(a)=f^{\prime}(3a)=2a^3\). Tangenterna har samma lutning och är därför parallella för alla \(a\gt0\).',
    '2.533': r'Ekvationen \(f(x)=0\) har exakt en reell lösning.',
    '3.37': r'\(f\) är växande för \(x\le3\) och avtagande för \(x\ge3\). Terrasspunkt vid \(x=-1\), maximipunkt vid \(x=3\).',
    '3.56': r'Två extrempunkter om \(a\gt0\), inga om \(a\le0\). För \(a=0\) har grafen en terrasspunkt vid \(x=0\).',
    '3.61': r'Derivatan är noll vid \(x=-2\) och \(x=1\). Minimipunkt vid \(x=-2\), terrasspunkt vid \(x=1\).',
    '3.69': r'Derivatan är noll vid \(x=0\) och \(x=2\). Minimipunkt vid \(x=0\), terrasspunkt vid \(x=2\).',
    '3.85': r'\(f\) är växande för alla \(x\) och har inga extrempunkter.',
    '3.91': r'Terrasspunkt vid \(x=-3\) och maximipunkt vid \(x=0\).',
    '3.206': r'Nej. Derivatan måste också byta tecken vid \(x=4\). Till exempel har \(f(x)=(x-4)^3\) en terrasspunkt där.',
    '3.207': r'\(f\) är växande för \(x\le-3\) och \(x\ge1\) och avtagande för \(-3\le x\le1\). Maximipunkt vid \(x=-3\), minimipunkt vid \(x=1\).',
    '3.214': r'Derivatan är noll vid \(x=0\) och \(x=2\). Terrasspunkt vid \(x=0\), minimipunkt vid \(x=2\).',
    '3.223': r'Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=1\).',
    '3.225': r'Grafen till \(f\) har en terrasspunkt vid \(x=0\), eftersom derivatan är positiv på båda sidor.',
    '3.227': r'Minimipunkt vid \(x=0\) och terrasspunkt vid \(x=4\).',
    '3.229': r'Grafen till \(f^{\prime}\) tangerar \(x\)-axeln vid \(x=0\) och ligger ovanför den på båda sidor. Nollstället är dubbelt.',
    '3.239': r'\(f\) är växande på båda sidor om \(x=2\), så punkten är ingen extrempunkt utan en terrasspunkt, till exempel \(f(x)=(x-2)^3\).',
    '3.261': r'Horisontell tangent vid \(x=-2\) och \(x=0\). Minimipunkt vid \(x=-2\), terrasspunkt vid \(x=0\).',
    '3.265': r'Horisontell tangent vid \(x=-2\) och \(x=1\). Minimipunkt vid \(x=-2\). Vid \(x=1\) byter derivatan inte tecken, så där är en terrasspunkt.',
    '3.368': r'Maximipunkt vid \(x=-2\), minimipunkt vid \(x=0\) och terrasspunkt vid \(x=1\).',
    '3.370': [r'\(f\) är växande för \(x\le-2\) och \(0\le x\le2\) och avtagande för \(-2\le x\le0\) och \(x\ge2\).', r'Tre extrempunkter: maximipunkter vid \(x=\pm2\) och en minimipunkt vid \(x=0\).'],
    '3.512': r'Tre nollställen, vid \(x\approx-1{,}4\), \(x=0\) och \(x\approx1{,}4\), där grafen till \(f\) har horisontell tangent.',
    '3.513': r'Nej. \(f(x)=x^3\) är växande, men \(f^{\prime}(0)=0\).',
    '3.514': r'Punkten är en minimipunkt, eftersom derivatan byter tecken från negativ till positiv.',
    '3.643': r'\(f\) är växande för \(x\le1\) och \(x\ge3\) och avtagande för \(1\le x\le3\). Maximipunkt vid \(x=1\), minimipunkt vid \(x=3\).',
    '2.672': r'Nej. De ensidiga lutningarna är \(-1\) och \(1\), så \(f^{\prime}(0)\) finns inte, trots att \(x=0\) är en minimipunkt.',
    # derivatan_och_grafen
    '2.125': r'a) \(x\le-1\) och \(x\ge1\). b) \(-1\le x\le1\). c) Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=1\).',
    '2.130': r'\(f\) är växande för \(x\le2\) och \(x\ge3\) och avtagande för \(2\le x\le3\).',
    '2.165': r'Grafen har tre punkter med horisontell tangent, så \(f^{\prime}\) har tre nollställen. Derivatan av ett fjärdegradspolynom har grad 3.',
    '2.170': r'Grafen till \(f^{\prime}\) är en uppåtvänd parabel med nollställen vid \(x=\pm1\). Derivatan har ett minimum vid \(x=0\).',
    '2.247': r'a) \(a\gt0\): \(f\) är växande för \(x\lt0\) och avtagande för \(x\gt0\). b) \(a\lt0\): \(f\) är avtagande för \(x\lt0\) och växande för \(x\gt0\).',
    '2.266': r'a) \(x\le-1\) och \(x\ge3\). b) Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=3\).',
    '2.267': r'a) Maximipunkt vid \(x=0\) och minimipunkt vid \(x=2\). b) Funktioner med samma derivata skiljer sig bara med en konstant, så graferna är förskjutna i \(y\)-led.',
    '2.273': r'a) Ungefär vid \(x=-1\) och \(x=1\). b) Växande för \(x\le-1\) och \(x\ge1\), avtagande för \(-1\le x\le1\).',
    '2.274': r'a) \(x=-2\) och \(x=2\). b) \(f\) är avtagande för \(-2\le x\le2\).',
    '2.279': r'a) Växande för \(x\le-1\) och \(x\ge1\), avtagande för \(-1\le x\le1\). b) Ungefär vid \(x=-1\) och \(x=1\).',
    '2.375': r'\(f\) är växande för \(x\le-2\) och \(x\ge1\) och avtagande för \(-2\le x\le1\).',
    '2.379': r'\(f(x)=\dfrac{x^4}{4}-\dfrac{2x^3}{3}+1\). Terrasspunkt i \((0,\,1)\) och minimipunkt i \(\left(2,\,-\tfrac13\right)\).',
    '2.380': r'a) Växande för \(x\le-1\) och \(x\ge1\), avtagande för \(-1\le x\le1\). b) Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=1\).',
    '2.418': r'\(f\) är växande för \(x\le-1\) och \(x\ge1\) och avtagande för \(-1\le x\le1\).',
    '3.01': r'a) \(x=0\) och \(x=2\). b) Växande för \(x\le0\) och \(x\ge2\), avtagande för \(0\le x\le2\).',
    '3.13': r'a) \(x=-\sqrt2\), \(x=0\) och \(x=\sqrt2\). b) Växande för \(-\sqrt2\le x\le0\) och \(x\ge\sqrt2\), avtagande för \(x\le-\sqrt2\) och \(0\le x\le\sqrt2\).',
    '3.31': r'\(f\) är växande för \(x\le-1\) och \(x\ge2\) och avtagande för \(-1\le x\le2\). Maximipunkt vid \(x=-1\), minimipunkt vid \(x=2\).',
    '3.73': r'a) \(x=-2\) och \(x=1\). b) Växande för \(x\le-2\) och \(x\ge1\), avtagande för \(-2\le x\le1\).',
    '3.79': r'a) \(x=-1\) och \(x=2\). b) Växande för \(x\le-1\) och \(x\ge2\), avtagande för \(-1\le x\le2\).',
    '3.103': r'a) \(x=-1\) och \(x=3\). b) Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=3\).',
    '3.109': r'\(f\) är växande för \(x\le-3\) och \(x\ge2\) och avtagande för \(-3\le x\le2\).',
    '3.115': r'\(f\) är avtagande för \(x\le-4\) och \(x\ge2\) och växande för \(-4\le x\le2\). Minimipunkt vid \(x=-4\), maximipunkt vid \(x=2\).',
    '3.221': r'a) \(x\le-1\) och \(x\ge2\). b) Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=2\).',
    '3.233': r'Alla möjliga grafer har samma form och är förskjutna i \(y\)-led. Var och en har minimipunkt vid \(x=-2\) och maximipunkt vid \(x=2\).',
    '3.253': r'a) Maximipunkt \(\left(-\sqrt2,\,-2\sqrt2\right)\) och minimipunkt \(\left(\sqrt2,\,2\sqrt2\right)\). b) \(x=0\) ingår inte i definitionsmängden.',
    '3.336': r'\(f\) är avtagande för \(x\le2\) och växande för \(x\ge2\). Minimipunkt vid \(x=2\).',
    '3.363': r'\(f\) är växande för \(x\le-1\) och \(x\ge3\) och avtagande för \(-1\le x\le3\). Maximipunkt vid \(x=-1\), minimipunkt vid \(x=3\).',
    '3.507': r'a) \(x=-1\) och \(x=1\). b) Växande för \(x\le-1\) och \(x\ge1\), avtagande för \(-1\le x\le1\).',
    '3.509': r'Tecknen är \(-,\,+,\,-,\,+\). Minimipunkter vid \(x\approx-1{,}4\) och \(x\approx1{,}4\), maximipunkt vid \(x=0\).',
    '3.510': r'Maximipunkt vid \(x=0\) och minimipunkt vid \(x=2\).',
    '3.511': r'Minimum vid \(x\approx-0{,}7\), maximum vid \(x=0\) och minimum vid \(x\approx2{,}2\).',
    '3.554': r'a) \(x=-1\) och \(x=2\). b) Maximipunkt vid \(x=-1\) och minimipunkt vid \(x=2\).',
    '3.611': r'a) Minimipunkt ungefär i \((1,\,-4)\). b) Avtagande för \(x\le1\) och växande för \(x\ge1\).',
    '3.612': r'a) \(x=-1\) och \(x=1\). b) \(f^{\prime}(x)\lt0\) för \(x\lt-1\), \(f^{\prime}(x)\gt0\) för \(-1\lt x\lt1\) och \(f^{\prime}(x)\lt0\) för \(x\gt1\). c) Minimipunkt vid \(x=-1\), maximipunkt vid \(x=1\).',
    '2.575': r'Till exempel en graf som stiger genom \((1,\,3)\), vänder i en maximipunkt, sjunker genom \((3,\,3)\), vänder i en minimipunkt och stiger genom \((5,\,3)\).',
    '2.577': r'\(f^{\prime}(x)=3x^2+3\gt0\), så \(f\) är strängt växande och skär \(x\)-axeln exakt en gång, oavsett \(c\).',
    '3.780': r'\(f\) är växande för \(x\le-2\) och \(x\ge1\) och avtagande för \(-2\le x\le1\). Maximipunkt vid \(x=-2\), minimipunkt vid \(x=1\).',
    '3.786': r'\(f\) är avtagande för \(x\le-2\) och \(1\le x\le3\) och växande för \(-2\le x\le1\) och \(x\ge3\). Minimipunkter vid \(x=-2\) och \(x=3\), maximipunkt vid \(x=1\).',
    '2.678': r'\(f\) är avtagande för \(-2\lt x\lt3\). Det stämmer: grafen går nedåt från maximipunkten vid \(x=-2\) till minimipunkten vid \(x=3\).',
    # tangenter
    '2.33': r'\(f_a^{\prime}(0)=f_a^{\prime}(2a)=3a^2\). Tangenterna har samma lutning och är därför parallella.',
    '2.146': r'Tangenten skär axlarna i \(x=2a\) och \(y=\dfrac{2A}{a}\), så arean är \(\dfrac12\cdot2a\cdot\dfrac{2A}{a}=2A\) för alla \(a\).',
    '2.153': r'Lutningarna är \(2a\) och \(-2a\). De har samma belopp men olika tecken.',
    '2.156': [r'\(y=-2x+16\).', r'\(f^{\prime}(3)\lt0\), så \(f\) är avtagande nära \(x=3\).'],
    '2.158': r'\((-2,\,4)\) och \((2,\,4)\).',
    '2.163': r'\(a=3\).',
    '2.168': r'\((-2,\,-2)\) och \((2,\,2)\).',
    '2.173': r'\(a=1\).',
    '2.178': r'Påståendet är fel. Arean är \(\dfrac{a^4}{6}\).',
    '2.211': r'Tangenten skär \(x\)-axeln där \(x=a\left(1-\dfrac1n\right)\).',
    '2.235': r'\(y=9x\) och \(y=9x-32\).',
    '2.241': r'\(a=\sqrt3\).',
    '2.262': r'Nej. Lika lutning skulle kräva \(2a+b=6a+b\), alltså \(a=0\), men då är \(f\) inte av andra graden.',
    '2.264': r'\(y=-9x+8\) och \(y=-9x+4\).',
    '2.400': r'Linjen går genom \((1,\,2)\) och har lutningen \(2=f^{\prime}(1)\). Den tangerar alltså grafen där.',
    '2.401': r'\(y=5x-6\).',
    '2.402': r'\((0,\,0)\).',
    '2.403': r'\((0,\,3)\).',
    '2.404': r'\(y=-4x-7\).',
    '2.426': r'\(y=4x-2\).',
    '3.45': r'Tangenten skär \(x\)-axeln där \(x=\dfrac a2\).',
    '3.205': r'\(f(4)=5\) och \(f^{\prime}(4)=3\).',
    '3.217': r'Tangenten skär axlarna i \(x=2a\) och \(y=\dfrac2a\). Arean är alltid 2 areaenheter.',
    '3.218': r'Tangenten är \(y=2ax-a^2\) och skär \(y\)-axeln i \((0,\,-a^2)\). Eftersom \((-a)^2=a^2\) gäller det för både positiva och negativa \(a\).',
    '3.726': r'\(x=-2\) med tangenten \(y=9x+16\), och \(x=2\) med tangenten \(y=9x-16\).',
    '2.553': r'Nej. \(f(100)=236{,}8\), inte 244.',
    '2.574': r'Till exempel \(f(x)=x^2-4x\).',
    '3.768': r'\(f^{\prime}(a)=f^{\prime}(5a)=8a^2\), så tangenterna är parallella.',
    '3.774': r'Arean är alltid \(2a\) areaenheter.',
    # numerisk_derivering
    '2.311': r'Vid \(t=1\) s och \(t=3\) s.',
    '2.313': r'Två punkter om \(a\gt0\), en punkt om \(a=0\) och ingen om \(a\lt0\).',
    '2.315': r'\(\left(1-\sqrt2,\,\sqrt2\right)\) och \(\left(1+\sqrt2,\,-\sqrt2\right)\).',
    '2.316': r'\(y=-2x-7\) och \(y=6x-7\). De skär varandra i \((0,\,-7)\).',
    '2.317': r'Två tangenter, \(y=-4x-4\) och \(y=4x-4\), med tangeringspunkterna \((-2,\,4)\) och \((2,\,4)\).',
    '2.324': r'Maximipunkt \((-1,\,2)\) och minimipunkt \((1,\,-2)\). \(f\) är växande för \(x\le-1\) och \(x\ge1\) och avtagande för \(-1\le x\le1\).',
    '2.325': r'Maximipunkt \((0,\,1)\) och minimipunkter \((\pm\sqrt2,\,-3)\). \(f\) är växande för \(-\sqrt2\le x\le0\) och \(x\ge\sqrt2\) och avtagande för \(x\le-\sqrt2\) och \(0\le x\le\sqrt2\).',
    '2.326': r'Minimipunkt \((1,\,-4)\) och maximipunkt \((3,\,0)\). \(f\) är avtagande för \(x\le1\) och \(x\ge3\) och växande för \(1\le x\le3\).',
    '2.327': r'Maximipunkt \(\left(-\sqrt3,\,6\sqrt3\right)\), minimipunkt \(\left(\sqrt3,\,-6\sqrt3\right)\) och terrasspunkt \((0,\,0)\). \(f\) är växande för \(x\le-\sqrt3\) och \(x\ge\sqrt3\) och avtagande för \(-\sqrt3\le x\le\sqrt3\).',
    '2.328': r'För \(a\le0\) finns en extrempunkt och för \(a\gt0\) tre.',
    '2.329': r'\(f^{\prime}(2)=8\).',
    '2.330': r'\(f^{\prime}(-1)=-2\).',
    '2.331': r'\(f^{\prime}(4)=0{,}125\).',
    '2.332': r'\(f^{\prime}(1)\approx3{,}30\).',
    '2.333': r'\(f^{\prime}(3)\approx1{,}37\).',
    '2.335': r'\((0,\,4)\), \(\left(-\sqrt{5/2},\,-\tfrac94\right)\) och \(\left(\sqrt{5/2},\,-\tfrac94\right)\).',
    '2.336': r'\((-1,\,-7)\) och \((3,\,25)\).',
    '2.337': r'\((-2,\,-13)\), \((0,\,3)\) och \((2,\,-13)\).',
    '2.338': r'\((-2,\,20)\) och \((2,\,-12)\).',
    '2.340': r'Största värdet är 47 och minsta värdet är \(-2\).',
    '2.342': r'Största värdet är 42 och minsta värdet är \(-7\).',
    '2.343': r'Största värdet är \(5{,}25\) och minsta värdet är ungefär \(-6{,}06\).',
    '2.347': r'Två extrempunkter om \(a\gt0\), en terrasspunkt om \(a=0\) och ingen punkt med horisontell tangent om \(a\lt0\).',
    '2.348': r'Avståndet är alltid 4.',
    '2.349': r'\(y=3\) och \(y=9x-15\). De skär varandra i \((2,\,3)\).',
    '2.350': r'Derivatans nollställen \(x=-\sqrt2\), \(0\) och \(\sqrt2\) ger extrempunkterna: minimipunkter vid \(x=\pm\sqrt2\) och maximipunkt vid \(x=0\).',
    '2.352': r'Ungefär \((-1{,}97;\,-18{,}0)\), \((0{,}22;\,0{,}32)\) och \((1{,}75;\,-6{,}81)\).',
    '2.353': r'Största värdet är ungefär \(29{,}5\) och minsta värdet är ungefär \(-29{,}5\).',
    '2.354': r'\(\left(-\sqrt3;\,2+\sqrt3\right)\) och \(\left(\sqrt3;\,2-\sqrt3\right)\).',
    '2.355': r'Ungefär \((1{,}36;\,0{,}32)\).',
    '2.359': r'För \(a\le0\) finns en extrempunkt, en minimipunkt. För \(a\gt0\) finns tre: två minimipunkter och en maximipunkt.',
    '2.360': r'Största värdet är 17 och minsta värdet är \(2-\dfrac{16\sqrt3}{9}\approx-1{,}08\).',
    '2.362': r'Största värdet är \(12{,}5\) och minsta värdet är \(2\sqrt6\approx4{,}90\).',
    '2.369': r'Maximipunkt ungefär \((0{,}13;\,5{,}06)\) och minimipunkt ungefär \((2{,}54;\,-1{,}88)\). Största värdet är 35 och minsta värdet är ungefär \(-1{,}88\).',
    # storsta_minsta, extremvarde_modellering, fler_extremvarde, problemlosning_derivata
    '3.02': r'Största värdet är 2 och minsta värdet är \(-2\).',
    '3.08': r'Största värdet är 45 och minsta värdet är \(-4\).',
    '3.14': r'Största värdet är 4 och minsta värdet är \(-5\).',
    '3.111': [r'\(v(t)=3t^2-12t+9\).', r'Vid \(t=1\) och \(t=3\).', r'Läget ökar för \(0\le t\lt1\) och \(t\gt3\) och minskar för \(1\lt t\lt3\).'],
    '3.121': r'Det största värdet är 10.',
    '3.125': r'Det minsta värdet är \(-5\).',
    '3.141': r'Största värdet är 2 och minsta värdet är \(-2\).',
    '3.149': r'Materialarean har sitt minimum när \(\pi r^3=V_0\), och då är \(h=\dfrac{V_0}{\pi r^2}=r\).',
    '3.157': r'Talen är 8 och 8.',
    '3.161': r'30 enheter. Modellen gäller bara för rimliga produktionsvolymer, inte för negativa eller mycket stora \(x\).',
    '3.169': r'Den största arean är 18 areaenheter.',
    '3.173': r'Bottenkanten 6 dm och höjden 3 dm.',
    '3.177': r'Sidorna är 10 cm och 10 cm.',
    '3.181': r'Den största arean är 32 areaenheter, med bredden 4 och höjden 8.',
    '3.185': r'Höjden är lika med diametern, \(h=2r\).',
    '3.189': r'Arean är störst när båda sidorna är \(a\), alltså för en kvadrat. Den största arean är \(a^2\).',
    '3.193': r'\(\dfrac{80}{\pi+4}\approx11{,}2\) m till kvadraten och resten, ungefär \(8{,}8\) m, till cirkeln.',
    '3.197': r'Största värdet är 29 och minsta värdet är 5. Ett största eller minsta värde kan ligga i en ändpunkt.',
    '3.203': r'\(h^{\prime}(3)=-9{,}4\) m/s. Efter 3 s är bollen på väg nedåt med farten \(9{,}4\) m/s.',
    '3.243': r'\(a=-6\) och \(b=9\). Maximipunkt vid \(x=1\) och minimipunkt vid \(x=3\).',
    '3.246': r'Talen är \(5-\dfrac{5\sqrt3}{3}\approx2{,}11\) och \(5+\dfrac{5\sqrt3}{3}\approx7{,}89\).',
    '3.299': r'Den minsta arean är \(332+80\sqrt6\approx528\) cm².',
    '3.300': r'Den största volymen är ungefär 1056 cm³, när \(x\approx3{,}92\) cm.',
    '3.302': r'Radien och höjden ska båda vara \(\sqrt[3]{500}\approx7{,}94\) cm.',
    '3.304': r'\(\left(-\sqrt{\tfrac32},\,\tfrac52\right)\) och \(\left(\sqrt{\tfrac32},\,\tfrac52\right)\).',
    '3.367': r'Maximipunkterna \((-2,\,5)\) och \((2,\,5)\) är globala. Funktionen saknar minsta värde, eftersom \(f(x)\to-\infty\) när \(x\to\pm\infty\).',
    '3.394': r'Ungefär \(44{,}8\) cm till kvadraten och \(35{,}2\) cm till cirkeln.',
    '3.410': r'\(x=4\).',
    '3.439': r'Största antalet är ungefär 983 djur och minsta antalet ungefär 817 djur.',
    '3.442': r'a) \(V(x)=\dfrac{x^2(24-x)}{3}\), \(0\lt x\lt24\). b) Den största volymen är \(\dfrac{2048}{3}\approx683\) cm³.',
    '3.443': r'\(x=2\sqrt3\approx3{,}5\) dm och \(y=4\sqrt3\approx6{,}9\) dm.',
    '3.445': r'Talen är \(5+\dfrac{5}{\sqrt3}\approx7{,}89\) och \(5-\dfrac{5}{\sqrt3}\approx2{,}11\).',
    '3.446': r'Den största volymen är \(432\sqrt3\,\pi\approx2351\) cm³.',
    '3.557': r'\(V^{\prime}(3)=6\). Efter 3 minuter ökar vattenvolymen med 6 liter per minut.',
    '3.558': r'Den största arean är \(12\sqrt3\) areaenheter.',
    '3.559': r'\(f^{\prime}(20)=40\). Vid 20 sålda plantor ökar intäkten med ungefär 40 kr för varje ytterligare planta.',
    '3.736': r'Talen är \(4+\dfrac{4\sqrt3}{3}\approx6{,}31\) och \(4-\dfrac{4\sqrt3}{3}\approx1{,}69\).',
    '3.744': r'Tangenten skär axlarna i \((2a,\,0)\) och \(\left(0,\,\tfrac2a\right)\), så arean är \(\tfrac12\cdot2a\cdot\tfrac2a=2\) för alla \(a\).',
    '2.552': r'Dåligt. Modellen ger till exempel över 25 kg efter 17 dygn, så den gäller bara under de första dygnen.',
    '3.767': r'Den största arean är 8 areaenheter, vid \(x=2\). Arean kan anta värdena \(0\lt A\le8\).',
    # andraderivatan, deriveringsregler, primitiva, integral_tillampningar, begreppet_derivata, derivata_polynom
    '2.57': r'A: positiv. B: noll. C: negativ.',
    '2.69': [r'Bilens medelhastighet mellan \(t=5\) s och \(t=8\) s.', r'Bilens hastighet just vid \(t=5\) s.'],
    '2.141': r'\(f\) och \(g\) har samma derivata, \(3x^2-4\). Därför har de extrempunkter vid samma \(x\)-värden.',
    '2.160': r'Maximipunkt vid \(x=1\) och minimipunkt vid \(x=3\).',
    '2.161': [r'Efter 8 minuter sjunker temperaturen med \(1{,}5\) °C per minut.', r'°C/min.'],
    '2.175': r'\(f^{\prime}\) har tre nollställen och \(f^{\prime\prime}\) har två.',
    '2.176': r'Ja. \(f(x)=x^3\) är växande på båda sidor om \(x=0\), men \(f^{\prime}(0)=0\).',
    '2.180': r'Derivatan \(3x^2\) är positiv på båda sidor om \(x=0\). Funktionen är växande hela tiden, så punkten är en terrasspunkt.',
    '2.183': r'\((-1,\,-1)\), \((0,\,0)\) och \((1,\,-1)\).',
    '2.184': r'\(f^{\prime}(4)=\dfrac{75}{4}\).',
    '2.188': r'\(a=\dfrac32\) och \(b=1\).',
    '2.189': r'\(x=1\).',
    '2.191': r'\(a\gt0\).',
    '2.194': r'\(a=-6\) och \(b=9\).',
    '2.195': r'\(f^{\prime}(x)=3x^2+2ax+b\) har symmetrilinjen \(x=-\dfrac{2a}{2\cdot3}=-\dfrac a3\).',
    '2.196': r'Alla reella \(a\). Termen \(2ax\) blir 0 när \(x=0\), så \(a\) påverkar inte \(f^{\prime}(0)\).',
    '2.197': r'\(p=\dfrac32\).',
    '2.198': r'Till exempel \(f(x)=(x-2)^2+5\): \(f^{\prime}(2)=0\) men \(f(2)=5\).',
    '2.199': r'Till exempel \(f(x)=x^3-6x^2+9x\).',
    '2.216': r'B. \(f^{\prime}(x)\gt0\) på intervallet, så \(f\) är växande och \(f(2)\gt f(-2)\).',
    '2.245': [r'Efter 10 minuter sjunker kaffets temperatur med \(1{,}8\) °C per minut.', r'°C/min.'],
    '2.270': r'Exakt en extrempunkt för \(x\gt0\). Den är en maximipunkt och ligger mellan \(x=0\) och \(x=4\).',
    '2.305': r'\(f^{\prime}(x)=\dfrac32x^{1/2}-\dfrac32x^{-3/2}\).',
    '2.387': r'Efter 6 år ökar populationen med ungefär 120 individer per år.',
    '2.389': r'Tangenten har lutningen \(-3\) vid \(x=4\), och \(f\) är avtagande där.',
    '2.399': r'\(f^{\prime}(x)=3x^2+4x+1\) och \(f^{\prime}(1)=8\).',
    '2.529': r'Nej. Alla funktioner \(F(x)=e^x+C\) är primitiva funktioner till \(e^x\).',
    '3.40': r'\(F^{\prime}(x)=4x^3-6x+2=f(x)\), så \(F\) är en primitiv funktion till \(f\).',
    '3.43': r'Maximipunkt \((1,\,4)\) och minimipunkt \((3,\,0)\).',
    '3.49': r'Minimipunkter \((-2,\,-16)\) och \((2,\,-16)\) och maximipunkt \((0,\,0)\).',
    '3.54': r'Antalet personer som går in på arenan mellan minut 15 och minut 45. Enheten är personer.',
    '3.55': r'Grafen har en maximipunkt i \((4,\,7)\).',
    '3.64': r'Nej. \(F^{\prime}(2)=0\) för alla \(C\), så villkoret bestämmer inte \(C\).',
    '3.76': r'\(F(x)=\dfrac{x^4}{4}-x^2+3x+C\).',
    '3.82': r'\(F(x)=2x^3+\dfrac4x+C\).',
    '3.93': r'Maximipunkt \((1,\,5)\) och minimipunkt \((3,\,1)\).',
    '3.94': r'\(F^{\prime}(x)=e^{2x}-3=f(x)\), så \(F\) är en primitiv funktion till \(f\).',
    '3.144': r'Sträckan är 24 m.',
    '3.148': r'Det tar 4 minuter.',
    '3.160': r'Den volym vatten som har flödat mellan \(t=2\) och \(t=7\).',
    '3.164': r'Vid \(t=1\) s och \(t=3\) s.',
    '3.172': r'Ella beräknar förflyttningen. Den totala sträckan är \(\displaystyle\int_0^6|v(t)|\,dt\).',
    '3.188': r'Förflyttningen är 20 m och den totala sträckan är 28 m.',
    '3.192': r'Uppskattningen blir för stor, eftersom \(p\) är ökande och värdet i slutet av varje dag är dagens största.',
    '3.196': r'\(\displaystyle\int_0^D\left(0{,}3+0{,}5e^{-x}\right)dx=4\). Vänsterledet växer hela tiden med \(D\), så ekvationen har högst en positiv lösning.',
    '3.232': r'Två primitiva funktioner skiljer sig med en konstant, \(F_2(x)=F_1(x)+C\). Graferna har samma form men är förskjutna i höjdled.',
    '3.241': r'Exakt en extrempunkt för \(x\gt0\). Den är en minimipunkt och ligger mellan \(x=0\) och \(x=4\).',
    '3.257': r'Maximipunkt \((0,\,0)\) och minimipunkter \((-1,\,-1)\) och \((1,\,-1)\).',
    '3.351': r'Graferna har samma lutning för varje \(x\), så alla tre har samma derivata \(f\).',
    '3.356': r'\(f(x)\gt0\) för \(x\lt-1\) och \(x\gt2\), \(f(x)\lt0\) för \(-1\lt x\lt2\) och \(f(x)=0\) vid \(x=-1\) och \(x=2\).',
    '3.489': r'Bromssträckan är \(\dfrac{v_0^2}{2k}\), som är proportionell mot \(v_0^2\).',
    '3.494': r'Bromssträckan är ungefär 94 m.',
    '3.621': r'\(F(x)=\dfrac{5\cdot2^x}{\ln2}+C\).',
    '3.647': r'a) Vid \(t=4\) min. b) 88 liter. c) 86 liter.',
    '3.737': r'Pengarna sätts in vid varje födelsedag, inte jämnt fördelat över tiden. Eftersom \(100x^2\) är växande blir integralen mindre än summan \(100(1^2+2^2+\dots+6^2)\).',
    '3.745': r'Till exempel \(F(x)=\dfrac72x^2+4x\) och \(F(x)=\dfrac72x^2+4x+1\).',
    '3.756': r'Nej. \(F^{\prime}(x)=3e^x\), inte \(e^{3x}\). En primitiv funktion till \(e^{3x}\) är \(\dfrac13e^{3x}\).',
    '3.789': r'Den största vattenmängden är 52 liter, vid \(t=4\). Vid \(t=6\) finns 49 liter.',
    '2.638': r'\(x=2\) är en lokal minimipunkt.',
    '2.639': r'\(x=-1\) är en lokal maximipunkt.',
    '3.19': r'a) Ungefär vid \(x=-1\) och \(x=1\). b) Ungefär för \(-1\lt x\lt1\). c) För \(x\gt0\).',
    '3.120': r'Metoden kräver att \(r(t)\) beskriver flödet väl även mellan mätningarna. Avvikelser kan bero på att besökare kommer vid enskilda tillfällen och att kurvan missar korta toppar.',
    '3.421': r'a) \(F_1^{\prime}(x)=F_2^{\prime}(x)=3x^2-3\). b) Grafen till \(F_2\) är grafen till \(F_1\) flyttad 4 enheter uppåt.',
    # funktioner, kontinuitet, linjar_optimering, rationella_ekvationer, absolutbelopp, gransvarde, deriverbarhet, andringskvoter
    '1.50': r'\(|x-20|\le1{,}5\), alltså \(18{,}5\le x\le21{,}5\).',
    '1.52': r'En tredjegradsfunktion går mot \(+\infty\) åt ena hållet och mot \(-\infty\) åt andra. Eftersom grafen är sammanhängande skär den \(x\)-axeln minst en gång.',
    '1.55': r'\(|x-12|\le0{,}08\), alltså \(11{,}92\le x\le12{,}08\).',
    '1.69': [r'\(3\).', r'\(f(1)=1\).', r'Nej, eftersom \(\lim_{x\to1}f(x)\ne f(1)\).'],
    '1.74': [r'\(2\).', r'\(f(-1)=4\).', r'Nej, eftersom \(\lim_{x\to-1}f(x)\ne f(-1)\).'],
    '1.84': r'Funktionsvärdena går mot \(-\infty\) från vänster och mot \(+\infty\) från höger. Det finns inget gränsvärde, så inget värde på \(f(2)\) gör \(f\) kontinuerlig.',
    '1.87': [r'\(f(0)=2\).', r'\(x=-1\).', r'Minimivärdet 0.'],
    '1.88': r'Med gemensam nämnare blir vänsterledet \(\dfrac{x^2+1}{x^2-1}\), alltså lika med högerledet för \(x\ne\pm1\).',
    '1.97': [r'\(f(0)=3\).', r'\(x=1\).', r'Minimivärdet 2.'],
    '1.118': r'\(f(4)=8\).',
    '1.124': r'\(f\) är kontinuerlig för \(x=a\) om \(f(a)\) finns och \(\lim_{x\to a}f(x)=f(a)\).',
    '1.127': r'\(\lim_{x\to1}f(x)=4\) och \(f(1)=2\).',
    '1.132': r'\(x=2-\sqrt3\) och \(x=2+\sqrt3\).',
    '1.133': r'\(a=3\).',
    '1.139': r'Till exempel \(f(x)=\dfrac{x^2-4}{x-2}\): \(f(2)\) finns inte, men \(\lim_{x\to2}f(x)=4\).',
    '1.142': r'\(a=2\) och \(b=1\).',
    '1.145': r'Alla reella \(a\). Då ska \(f(2)=a+2\).',
    '1.147': r'\(\dfrac{x^2-1}{x-1}\) är inte definierad för \(x=1\), men det är \(x+1\). Funktionerna har olika definitionsmängd.',
    '1.148': r'\(a=5\).',
    '1.151': r'\(f\) är kontinuerlig och 1 ligger mellan \(-2\) och 5, så grafen måste passera \(y=1\) någonstans i intervallet.',
    '1.159': r'\(H(x)=\dfrac{72x}{x^2+36}\), där \(x\gt0\).',
    '1.160': r'Nej. Gränsvärdet och funktionsvärdet måste också vara lika. Till exempel \(f(x)=x\) för \(x\ne0\) och \(f(0)=1\).',
    '1.161': [r'\(f(-1)=2\).', r'\(x=-2\) och \(x=2\).', r'1.'],
    '1.163': r'Bara A. I B och C kan ett \(x\)-värde ge två olika \(y\)-värden.',
    '1.173': [r'\(x=-2\) och \(x=1\).', r'Nedåtvänd.', r'\(f(0)=2\).'],
    '1.175': [r'\(I(35)=4200\) kr.', r'Man kan bara sälja ett helt antal biljetter.'],
    '1.176': r'\(h=-1\), \(k=1\) och \(a\gt0\).',
    '1.179': r'a) \(f(1)=-2\). b) \(x=-1\) och \(x=3\).',
    '1.185': r'\(f(-2)=7\) och \(f(-5)=-1\). Grafen är symmetrisk kring \(y\)-axeln.',
    '1.187': r'Definitionsmängden är \(-3\le x\le4\) och värdemängden \(-2\le f(x)\le6\). Många funktioner har samma definitions- och värdemängd.',
    '1.189': r'\(f(x)=2(x+1)(x-2)(x-4)\) och \(f(3)\lt0\).',
    '1.191': r'Det största värdet är 5, för \(x=0\) och \(x=1\).',
    '1.229': r'\(f(3)=7\). Funktionen är växande.',
    '1.230': r'\(f(-1)=5\). Funktionen är avtagande.',
    '1.234': r'\(a=\dfrac94\) och \(b=-\dfrac14\).',
    '1.249': r'\(x\approx16{,}96\).',
    '1.250': r'\(x\approx18{,}23\).',
    '1.256': r'\(f(x)=x+2\) för \(x\ne2\), men \(f\) är inte definierad för \(x=2\). Funktionerna har olika definitionsmängd.',
    '1.262': r'Funktionen är inte kontinuerlig för \(x=-2\) och \(x=2\), där den inte är definierad.',
    '1.269': r'\(x\approx7{,}84\). Före skärningen ger \(f\) störst värde, efter den ger \(g\) störst värde.',
    '1.270': r'\(x\approx1{,}1\) och \(x\approx11{,}7\). Mellan skärningarna ger \(g\) störst värde.',
    '1.271': r'Det andra abonnemanget blir billigare när man använder mer än ungefär 61,5 extra gigabyte, alltså från 62 gigabyte.',
    '1.275': r'\(\lim_{x\to1}f(x)=2\), eftersom \(f(x)=x+1\) för alla \(x\ne1\).',
    '1.276': r'Från vänster går \(f(x)\to-\infty\) och från höger går \(f(x)\to+\infty\).',
    '1.277': r'Kvoten är \(1\) för \(h\gt0\) och \(-1\) för \(h\lt0\). Grafen har ingen tangent i origo.',
    '1.278': r'\(a=-2\).',
    '1.429': r'Till exempel \(\dfrac{x+1}{(x-3)(x+4)}\).',
    '2.136': [r'13 m/s.', r'10 m/s.', r'13 m/s är medelhastigheten under intervallet, 10 m/s är hastigheten just vid \(t=4\).'],
    '2.166': r'Hastigheten vid just detta ögonblick, alltså derivatan av läget.',
    '2.201': r'a) \(k=2\). b) Funktionens genomsnittliga förändringshastighet mellan \(x=1\) och \(x=3\).',
    '3.51': r'Gränsvärdet finns inte. Vänstergränsvärdet är \(-1\) och högergränsvärdet är \(1\).',
    '4.39': r'Antal bussar måste vara heltal. Undersök närliggande heltalspunkter som uppfyller alla villkor och jämför målfunktionens värden.',
    '4.89': r'Till exempel mängdrabatter eller begränsad efterfrågan, och att antal måste vara heltal. Modellen kan förbättras med flera linjära delar eller heltalsvillkor.',
    '4.94': r'En ändring av \(p\) ändrar nivålinjernas lutning \(-\dfrac5p\). Då kan nivålinjen lämna området i ett annat hörn.',
    '4.148': r'\(Z_1\) maximeras i \((4,\,5)\) och \(Z_2\) i \((8,\,0)\). Nivålinjernas lutning beror på koefficienterna.',
    '4.163': r'Nivålinjen för målfunktionen lämnar ett begränsat område i ett hörn, eller längs en hel kant mellan två hörn.',
    '4.175': r'Jämför målfunktionens värde i tillåtna heltalspunkter nära \((3{,}7;\,6{,}4)\). Avrundning kan ge en otillåten punkt eller missa den bästa.',
    '4.178': r'Alla punkter på kantsegmentet ger samma största värde, \(Z=30\).',
    '4.187': r'Resurserna begränsar också. En vara med högre vinst kan kräva så mycket av en knapp resurs att det lönar sig att göra fler av den andra.',
    '4.193': r'Lösningen är inte heltal och bryter mot villkoret \(x+y\le7\). Lägg till villkoret och jämför målfunktionen i tillåtna heltalspunkter.',
    '4.196': r'Nej. \(Z=3x+2y\) kan bli hur stort som helst, så modellen saknar ändligt maximum.',
    '1.457': r'Grafen består av punkterna \((1,\,2)\), \((2,\,4)\), \((3,\,6)\) och \((4,\,8)\), som inte ska bindas ihop.',
    # övriga områden
    '1.04': r'a) \(\ell\) är tangenten. Den berör kurvan i \(P\) och har samma riktning som kurvan där. b) \(m\) är sekanten. Den går genom två punkter, \(Q\) och \(R\), på kurvan.',
    '1.130': r'En sekant går genom två punkter på kurvan och visar den genomsnittliga förändringen. En tangent berör kurvan i en punkt och visar förändringshastigheten just där.',
    '1.155': r'\(x^4+4=(x^2-2x+2)(x^2+2x+2)\). Båda faktorerna är positiva, eftersom de kan skrivas \((x-1)^2+1\) och \((x+1)^2+1\).',
    '1.171': r'Minsta värdet är \(-1\) och största värdet är 8.',
    '1.208': r'\(f\) är inte definierad för \(x=3\), men \(g(3)=6\). Grafen till \(f\) har ett hål i \((3,\,6)\).',
    '1.235': r'\(g(x)=2(x-2)^2-1=2x^2-8x+7\). Minsta värdet är \(-1\).',
    '1.247': r'Ungefär \((-1{,}62;\,-2{,}62)\), \((0{,}62;\,-0{,}38)\) och \((3;\,2)\).',
    '1.286': r'A är ett polynom av grad 5 och C ett polynom av grad 4. B och D är inte polynom.',
    '1.420': r'\(\dfrac{x+2}{x+1}\). Uttrycket är inte definierat för \(x=2\) och \(x=-1\).',
    '2.68': [r'\(M(4)\approx1644\).', r'\(M^{\prime}(4)\approx296\) per timme. Tecknet är positivt, så mängden ökar.'],
    '2.72': [r'\(M(3)\approx6{,}2\).', r'\(M^{\prime}(3)\approx-1{,}36\) per timme. Tecknet är negativt, så mängden minskar.'],
    '2.73': r'Ett mindre \(h\) ger en sekant som ligger närmare tangenten. Ett mycket litet \(h\) ger avrundningsfel när två nästan lika tal subtraheras.',
    '2.144': r'\(N^{\prime}(3)=4000\ln2\approx2773\) bakterier per timme.',
    '2.190': r'Hugo har minskat exponenten med \(-1\) i stället för med 1. Rätt derivata är \(-3x^{-4}\).',
    '2.229': r'Grafen som har lutningen 1 i \((0,\,1)\) är \(y=e^x\). Grafen till \(y=2^x\) har lutningen \(\ln2\approx0{,}69\) där och är flackare.',
    '2.378': r'Maximipunkt \(\left(-1,\,\tfrac{14}{3}\right)\) och minimipunkt \(\left(1,\,\tfrac{10}{3}\right)\).',
    '2.534': r'\(f(x)=Ce^x\), där \(C\ne0\).',
    '3.25': r'a) Växande för \(x\le-2\) och \(x\ge2\), avtagande för \(-2\le x\le2\). b) Maximipunkt vid \(x=-2\) och minimipunkt vid \(x=2\). c) \(\tfrac{25}{3}\) och \(-\tfrac73\).',
    '3.171': r'Ja, integralen är 0. Men det är inte areor som tar ut varandra: delen under \(x\)-axeln räknas negativt. Den geometriska arean är inte 0.',
    '3.183': r'\(a=2\).',
    '3.187': r'Medelvärdet av \(f\) på intervallet är \(\tfrac{12}{4}=3\). En kontinuerlig funktion antar sitt medelvärde, så \(f(c)=3\) för något \(c\).',
    '3.195': r'För \(0\lt x\lt1\) är \(x^2\lt x\). Grafen till \(x^2\) ligger under grafen till \(x\), så arean under den är mindre.',
    '3.240': r'Nej. \(F(0)=1\) ger \(F(x)=x^2-3x+1\), och då är \(F(2)=-1\).',
    '3.419': r'\(A\) är avtagande för \(x\le-1\) och \(x\ge2\) och växande för \(-1\le x\le2\), eftersom \(A^{\prime}(x)=f(x)\).',
    '3.725': r'Arean är \(\dfrac92\) areaenheter.',
    '4.27': r'Trianglarna har samma area, eftersom \(\sin152^\circ=\sin28^\circ\).',
    '4.28': r'Med \(a\) som bas är höjden \(h=b\sin C\), så \(T=\dfrac{ah}{2}=\dfrac{ab\sin C}{2}\).',
    '4.50': [r'\(800+800\cdot2{,}5+800\cdot2{,}5^2+\dots+800\cdot2{,}5^5\).', r'129 675 visningar.', r'Antalet möjliga tittare är begränsat, så tillväxten kan inte fortsätta i samma takt.'],
    '4.62': r'Höjden delar triangeln i två rätvinkliga trianglar. Pythagoras sats och \(\sin^2C+\cos^2C=1\) ger \(c^2=a^2+b^2-2ab\cos C\).',
    '4.70': r'Nej. Skillnaden mellan raderna är konstant, 2 stolar, men kvoten är inte konstant. Talföljden är aritmetisk.',
    '4.76': r'\(\sin45^\circ=\cos45^\circ=\dfrac{1}{\sqrt2}=\dfrac{\sqrt2}{2}\).',
    '4.85': r'Ungefär 2797 delningar. Modellen tar inte hänsyn till att antalet möjliga mottagare är begränsat.',
    '4.93': r'Nej. \(AP\approx212\) m och \(BP\approx127\) m. \(AP\) ligger mot den största vinkeln och är längst.',
    '4.107': r'a) \(\cos90^\circ=0\), så cosinussatsen blir \(c^2=a^2+b^2\). b) \(c=2\sqrt{34}\approx11{,}7\) cm.',
    '4.112': r'Ekvationen \(\sin B=k\) har två lösningar mellan \(0^\circ\) och \(180^\circ\), \(B\) och \(180^\circ-B\). Om båda ger en vinkelsumma under \(180^\circ\) finns två trianglar.',
    '4.122': r'Sidan \(a\) når inte baslinjen om \(a\lt h\), når den i en punkt om \(a=h\), skär den i två punkter om \(h\lt a\lt b\) och ger bara ett möjligt läge om \(a\ge b\).',
    '4.124': r'Sinussatsen kräver en känd sida och dess motstående vinkel. Med två sidor och mellanliggande vinkel ger cosinussatsen den tredje sidan direkt.',
    '4.127': r'\(13^2=5^2+12^2\) ger \(\cos C=0\), alltså \(C=90^\circ\).',
    '4.128': r'Triangeln är trubbvinklig.',
    '4.130': r'a) \(T=\tfrac12ab\sin C\) och \(0\lt\sin C\le1\). b) \(\sin C=\tfrac{2T}{ab}\lt1\) har två lösningar, \(C\) och \(180^\circ-C\). \(\sin C=1\) har bara lösningen \(90^\circ\).',
    '4.134': r'\(\sin(180^\circ-C)=\sin C\), så \(T=\tfrac12ab\sin C\) blir densamma.',
    '4.137': r'\(\cos C\) minskar när \(C\) ökar, så \(c^2=a^2+b^2-2ab\cos C\) ökar. När \(C\to180^\circ\) går \(c\to a+b\).',
    '4.140': r'Höjden blir \(b\sin(180^\circ-C)=b\sin C\), så \(T=\tfrac12ab\sin C\) gäller även för trubbig vinkel.',
    '4.168': r'I en 30°–60°–90°-triangel är kateten mot 30° samma som kateten intill 60°. Därför är \(\sin30^\circ=\cos60^\circ=\tfrac12\).',
    '4.186': r'Punkten för \(180^\circ-v\) är punkten för \(v\) speglad i \(y\)-axeln, \((-\cos v,\,\sin v)\). Alltså är \(\cos(180^\circ-v)=-\cos v\).',
    '4.195': r'\(\cos v=-\tfrac5{13}\) i andra kvadranten, så \(\cos(180^\circ+v)=-\cos v=\tfrac5{13}\).',
    '4.197': r'Termerna \(k^n\) gånger de första \(n\) termerna har summan \(k^nS_n\), så \(S_{2n}=S_n+k^nS_n=S_n(1+k^n)\).',
    '4.200': r'Påståendet är fel. Efter 20 veckor är summan ungefär 18 669 användare, och tillväxten ökar hela tiden. En linjär modell passar inte.',
    '4.206': r'Två trianglar är möjliga, med omkretsarna ungefär 12,9 cm och 9,3 cm. Bara den med \(C\approx124{,}2^\circ\) räcker tråden till.',
    '4.207': r'Sätt in \(b=\dfrac{a\sin B}{\sin A}\) och \(c=\dfrac{a\sin C}{\sin A}\) i \(T=\tfrac12bc\sin A\). Det ger \(T=\dfrac{a^2}{2}\cdot\dfrac{\sin B\sin C}{\sin A}\).',
    '4.216': r'Båda koordinaterna byter tecken vid \(220^\circ\), så kvoten blir densamma. \(\tan40^\circ\approx0{,}83\).',
    '4.242': r'Två lösningar om \(-1\lt a\lt1\) och \(a\ne0\), en lösning om \(a=\pm1\) och tre lösningar om \(a=0\).',
    '4.244': r'Vinklarna är ungefär \(35{,}2^\circ\), \(52{,}0^\circ\) och \(92{,}8^\circ\).',
    '4.248': r'Ungefär 90,6 m.',
    '4.252': r'\(c\) ökar när \(C\) ökar, eftersom \(\cos C\) minskar och \(c^2=a^2+b^2-2ab\cos C\) då växer.',
    '3.761': r'\(f(-x)=f(x)\), så grafen är symmetrisk kring \(y\)-axeln och områdena är lika stora.',
    '1.458': r'Till exempel \(f(x)=x^4+3\).',
    '3.759': r'Till exempel \(a=2\) och \(b=4\).',
    '1.470': r'\(a\lt0\).',
}


def svarsrad(text):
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


def lista(v):
    return v if isinstance(v, list) else ([v] if v else [])


def flytta(k):
    """2.672 (finns f'(0) för |x|?) är deriverbarhet, som enligt lärarens beslut kommer först i det området."""
    q = k.kopia('2.672')
    if q['omr'] == 'deriverbarhet':
        return
    q['omrTidigare'] = lista(q.get('omrTidigare')) + [q['omr']]
    q['familjTidigare'] = lista(q.get('familjTidigare')) + [q['familj']]
    q['omr'], q['kap'], q['familj'], q['kurs'] = 'deriverbarhet', 3, 'Deriverbarhet', ['1c']
    k.byt(q)


def steglista(steg):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            + ''.join('<li><p>' + x + '</p></li>' for x in steg) + '</ol></div>')


def ersatt(text, gammal, ny):
    assert text.count(gammal) == 1, (gammal, text.count(gammal))
    return text.replace(gammal, ny)


def rattelser(k):
    """Innehållsfel som upptäcktes när svarsraderna skrevs."""
    # 2.173: uppgiften saknade lösning (tangenten skär alltid y-axeln i -1). Ny punkt ger a=1.
    q = k.kopia('2.173')
    if 'origo' in q['t']:
        q['t'] = r'<p>Bestäm \(a\) så att tangenten till kurvan \(y=x^2+ax\) i punkten där \(x=1\) går genom punkten \((3,\,8)\).</p>'
        q['ledtrad'] = r'<p>Tangeringspunkten är \((1,\,f(1))\) och lutningen är \(f^{\prime}(1)\). Skriv tangentens ekvation med \(a\) kvar och sätt sedan in punkten \((3,\,8)\).</p>'
        q['s'] = steglista([
            r'Tangeringspunkt och lutning: \[f(1)=1+a,\qquad f^{\prime}(x)=2x+a,\qquad f^{\prime}(1)=2+a.\]',
            r'Tangentens ekvation: \[y-(1+a)=(2+a)(x-1)\quad\Rightarrow\quad y=(2+a)x-1.\]',
            r'Tangenten ska gå genom \((3,\,8)\): \[8=3(2+a)-1\quad\Rightarrow\quad 3a=3\quad\Rightarrow\quad a=1.\]',
        ])
        k.byt(q)
    # 2.235: premissen var falsk (lutningen -3 finns bara i en punkt). Lutningen 9 ger två punkter.
    q = k.kopia('2.235')
    if r'\(-3\)' in q['t']:
        q['t'] = ersatt(q['t'], r'har två punkter där tangentens lutning är \(-3\).', r'har två punkter där tangentens lutning är 9.')
        q['ledtrad'] = r'<p>Börja med att lösa ekvationen \(f^{\prime}(x)=9\).</p>'
        q['s'] = steglista([
            r'Derivera: \[f^{\prime}(x)=3x^2-12x+9.\]',
            r'Lutningen 9: \[3x^2-12x+9=9\quad\Rightarrow\quad 3x(x-4)=0\quad\Rightarrow\quad x=0\ \text{eller}\ x=4.\]',
            r'Tangeringspunkterna: \(f(0)=0\) och \(f(4)=64-96+36=4\), alltså \((0,\,0)\) och \((4,\,4)\).',
            r'Tangenterna: \[y=9x\qquad\text{och}\qquad y-4=9(x-4)\ \Rightarrow\ y=9x-32.\]',
        ])
        k.byt(q)
    # 2.315: facit slutade innan punkterna var bestämda.
    q = k.kopia('2.315')
    gammal = r'<li><p>Sätt in dessa x-värden i \(f\) för tangentpunkternas koordinater.</p></li>'
    if gammal in q['s']:
        q['s'] = ersatt(q['s'], gammal,
                        r'<li><p>Sätt in \(x=1+h\), där \(h=\pm\sqrt2\): \[f(1+h)=(1+h)^3-3(1+h)^2+2=h^3-3h.\]</p></li>'
                        r'<li><p>\(h=-\sqrt2\) ger \(f=-2\sqrt2+3\sqrt2=\sqrt2\), och \(h=\sqrt2\) ger \(f=2\sqrt2-3\sqrt2=-\sqrt2\).</p></li>')
        k.byt(q)
    # 2.342: minsta värdet låg i ändpunkten x=-3, inte i x=sqrt2.
    q = k.kopia('2.342')
    if r'2-4\sqrt2\\]' in q['s'] or '2-4\\sqrt2\\]' in q['s']:
        q['s'] = steglista([
            r'Derivera: \[f^{\prime}(x)=3x^2-6=3(x^2-2),\] med nollställena \(x=\pm\sqrt2\). Båda ligger i intervallet.',
            r'Funktionsvärden i nollställena: \[f(-\sqrt2)=2+4\sqrt2\approx7{,}7,\qquad f(\sqrt2)=2-4\sqrt2\approx-3{,}7.\]',
            r'Funktionsvärden i ändpunkterna: \[f(-3)=-27+18+2=-7,\qquad f(4)=64-24+2=42.\]',
            r'Jämför alla fyra värdena. Det största är 42 och det minsta är \(-7\).',
        ])
        k.byt(q)
    # 2.329-2.331: derivatans värde är exakt, inte ungefärligt.
    for uid, gammal, ny in [('2.329', r'f^{\prime}(2)\approx 8', r'f^{\prime}(2)=8'),
                            ('2.330', r'f^{\prime}(-1)\approx -2', r'f^{\prime}(-1)=-2'),
                            ('2.331', r'f^{\prime}(4)\approx 0{,}125', r'f^{\prime}(4)=0{,}125')]:
        q = k.kopia(uid)
        if gammal in q['s']:
            q['s'] = ersatt(q['s'], gammal, ny)
            k.byt(q)
    # Koordinater med decimalkomma skrivs med semikolon.
    # 3.111: ”positiv respektive negativ riktning” skrivs som läget ökar respektive minskar.
    q = k.kopia('3.111')
    if 'positiv respektive negativ riktning' in q['t']:
        q['t'] = ersatt(q['t'], 'c) Ange under vilka tidsintervall partikeln rör sig i positiv respektive negativ riktning.',
                        'c) Under vilka tidsintervall ökar läget, och under vilka minskar det?')
        k.byt(q)
    # Derivera term för term: facit visade faktoriserad form, som inte följer av stegen. Nu term för term.
    TERM = {
        '2.286': ([r'Derivera term för term: \(2x^3\) ger \(6x^2\), \(4x^2\) ger \(8x\) och konstanten \(-6\) ger 0.'],
                  r'f^{\prime}(x)=6x^2+8x'),
        '2.289': ([r'Derivera term för term: \(x^6\) ger \(6x^5\), \(4x^3\) ger \(12x^2\) och konstanten \(-8\) ger 0.'],
                  r'f^{\prime}(x)=6x^5+12x^2'),
        '2.292': ([r'Derivera term för term: \(6x^4\) ger \(24x^3\), \(-x^3\) ger \(-3x^2\) och \(2x^2\) ger \(4x\).'],
                  r'f^{\prime}(x)=24x^3-3x^2+4x'),
        '2.293': ([r'Skriv roten som en potens: \(\sqrt x=x^{1/2}\).',
                   r'Derivera term för term: \[\frac12x^{-1/2}=\frac{1}{2\sqrt x}\qquad\text{och}\qquad 3x^2\ \text{ger}\ 6x.\]'],
                  r'f^{\prime}(x)=\frac{1}{2\sqrt x}+6x'),
        '2.294': ([r'Skriv roten som en potens: \(2\sqrt x=2x^{1/2}\).',
                   r'Derivera term för term: \[2\cdot\frac12x^{-1/2}=\frac{1}{\sqrt x}\qquad\text{och}\qquad -x\ \text{ger}\ -1.\]'],
                  r'f^{\prime}(x)=\frac{1}{\sqrt x}-1'),
        '2.297': ([r'Derivera term för term: \[x^{3/2}\ \text{ger}\ \frac32x^{1/2}=\frac32\sqrt x\qquad\text{och}\qquad 2x\ \text{ger}\ 2.\]'],
                  r'f^{\prime}(x)=\frac32\sqrt x+2'),
        '2.298': ([r'Skriv roten som en potens: \(4\sqrt x=4x^{1/2}\).',
                   r'Derivera term för term: \[4\cdot\frac12x^{-1/2}=\frac{2}{\sqrt x}\qquad\text{och}\qquad -x^2\ \text{ger}\ -2x.\]'],
                  r'f^{\prime}(x)=\frac{2}{\sqrt x}-2x'),
    }
    for uid, (steg, svar) in TERM.items():
        q = k.kopia(uid)
        if r'\left(' in q['s'] or uid in ('2.293', '2.294', '2.297', '2.298'):
            if 'class="facit-svar"' in q['s'] and svar in q['s']:
                continue
            q['s'] = steglista(steg + [r'\[' + svar + r'.\]'])
            k.byt(q)
        SVAR[uid] = r'\(' + svar + r'\)'
    # 3.164: ”kör framåt” motsade att bilen byter färdriktning.
    q = k.kopia('3.164')
    if 'En bil kör framåt med' in q['t']:
        q['t'] = ersatt(q['t'], 'En bil kör framåt med', 'En bil rör sig längs en rak väg med hastigheten')
        k.byt(q)
    # 3.489: v0 och v0² stod som vanlig text utan formelsättning.
    q = k.kopia('3.489')
    if 'v0²' in q['s']:
        q['s'] = steglista([
            r'Med starthastigheten \(v_0\) och accelerationen \(-k\) är hastigheten \[v(t)=v_0-kt.\]',
            r'Bilen stannar när \(v(t)=0\), alltså vid \[t=\frac{v_0}{k}.\]',
            r'Bromssträckan är arean under hastighetsgrafen: \[s=\int_0^{v_0/k}(v_0-kt)\,dt=\left[v_0t-\frac{kt^2}{2}\right]_0^{v_0/k}=\frac{v_0^2}{k}-\frac{v_0^2}{2k}=\frac{v_0^2}{2k}.\]',
            r'Eftersom \(k\) är konstant är \(s\) proportionell mot \(v_0^2\).',
        ])
        k.byt(q)
    # 3.494: integralen beräknades inte, och 0,4t² stod utan formelsättning.
    q = k.kopia('3.494')
    if '0,4t²' in q['s']:
        q['s'] = steglista([
            r'Bilen stannar när \(v(t)=0\): \[20-0{,}4t^2=0\quad\Rightarrow\quad t^2=50\quad\Rightarrow\quad t=\sqrt{50}\approx7{,}07\ \text{s}.\]',
            r'Bromssträckan är arean under hastighetsgrafen: \[s=\int_0^{\sqrt{50}}\left(20-0{,}4t^2\right)dt=\left[20t-\frac{0{,}4t^3}{3}\right]_0^{\sqrt{50}}.\]',
            r'Sätt in gränserna: \[s=20\sqrt{50}-\frac{0{,}4\cdot50\sqrt{50}}{3}=\frac{40\sqrt{50}}{3}\approx94{,}3\ \text{m}.\]',
        ])
        k.byt(q)
    # 3.196: decimalkomma i formel.
    q = k.kopia('3.196')
    if '(0,3+0,5e^{-x})' in q['s']:
        q['s'] = ersatt(q['s'], '(0,3+0,5e^{-x})dx', r'\left(0{,}3+0{,}5e^{-x}\right)dx')
        k.byt(q)
    # Facit med trasig delstruktur (a-delen saknade markering eller b och c låg inuti a).
    DELFACIT = {
        '1.79': [('a', [r'Faktorisera täljaren: \[x^2-a^2=(x-a)(x+a).\]', r'Förkorta med \(x-a\), som inte är 0 när \(x\ne a\).'],
                  r'\(f(x)=x+a\) för \(x\ne a\).'),
                 ('b', [r'\[\lim_{x\to a}f(x)=\lim_{x\to a}(x+a)=2a.\]'], r'\(2a\).'),
                 ('c', [r'För kontinuitet ska funktionsvärdet vara lika med gränsvärdet.'], r'\(f(a)=2a\).')],
        '1.231': [('a', [r'\[f(2)=2^2-4\cdot2+3=-1.\]'], r'\(f(2)=-1\).'),
                  ('b', [r'Symmetrilinjen ligger mitt emellan nollställena 1 och 3, eller \(x=-\dfrac{-4}{2}\).'], r'\(x=2\).'),
                  ('c', [r'Koefficienten framför \(x^2\) är positiv, så det minsta värdet antas på symmetrilinjen: \(f(2)=-1\).'], r'\(-1\).')],
        '1.232': [('a', [r'\[f(-2)=(-2)^2+2\cdot(-2)-1=-1.\]'], r'\(f(-2)=-1\).'),
                  ('b', [r'Symmetrilinjen är \(x=-\dfrac{2}{2}=-1\).'], r'\(x=-1\).'),
                  ('c', [r'Koefficienten framför \(x^2\) är positiv, så det minsta värdet antas på symmetrilinjen: \[f(-1)=1-2-1=-2.\]'], r'\(-2\).')],
        '3.67': [('a', [r'Derivatan är noll för \(x=-2\) och \(x=1\).',
                        r'Den är positiv för \(x\lt-2\), negativ för \(-2\lt x\lt1\) och positiv för \(x\gt1\).'],
                  r'Maximipunkt vid \(x=-2\) och minimipunkt vid \(x=1\).'),
                 ('b', [r'Utveckla derivatan och bestäm en primitiv funktion: \[f^{\prime}(x)=3x^2+3x-6\quad\Rightarrow\quad f(x)=x^3+\frac32x^2-6x+C.\]',
                        r'Den ledande termen är \(x^3\), så \(f(x)\to-\infty\) när \(x\to-\infty\) och \(f(x)\to\infty\) när \(x\to\infty\).'],
                  r'Nej. Funktionen har varken något största eller minsta värde på hela \(\mathbb R\).')],
    }
    for uid, delar in DELFACIT.items():
        q = k.kopia(uid)
        if 'class="facit-svar"' in q['s']:
            continue
        q['s'] = ('<div class="facit-v2 facit-stegvis">' + ''.join(
            '<div class="facit-del"><span class="facit-mark">' + m + ')</span><div class="facit-arbete">'
            '<ol class="facit-steglista" role="list">' + ''.join('<li><p>' + x + '</p></li>' for x in steg) + '</ol>'
            + svarsrad(svar) + '</div></div>' for m, steg, svar in delar) + '</div>')
        k.byt(q)
    # 1.269: uppgiften saknade funktionsuttrycken som facit räknar med, och figuren visar bara en skärningspunkt.
    q = k.kopia('1.269')
    if 'mellan skärningspunkterna' in q['t']:
        q['t'] = ersatt(q['t'], '<p>Två modeller beskriver samma storhet.</p>',
                        r'<p>Två modeller beskriver samma storhet: \(f(x)=0{,}5x+2\) och \(g(x)=0{,}08x^2+1\), där \(0\le x\le8\).</p>')
        q['t'] = ersatt(q['t'], r'<p>Bestäm de värden på \(x\) där modellerna ger samma värde. Ange också vilken modell som ger störst värde mellan skärningspunkterna.</p>',
                        r'<p>Bestäm det \(x\)-värde där modellerna ger samma värde. Vilken modell ger störst värde före respektive efter skärningspunkten?</p>')
        q['ledtrad'] = r'<p>Sätt \(f(x)=g(x)\) och lös andragradsekvationen. Bara lösningar i intervallet \(0\le x\le8\) är intressanta.</p>'
        q['s'] = steglista([
            r'Modellerna ger samma värde när \[0{,}5x+2=0{,}08x^2+1\quad\Leftrightarrow\quad 0{,}08x^2-0{,}5x-1=0.\]',
            r'Dela med \(0{,}08\) och använd pq-formeln: \[x^2-6{,}25x-12{,}5=0\quad\Rightarrow\quad x=3{,}125\pm\sqrt{3{,}125^2+12{,}5}.\]',
            r'Det ger \(x\approx7{,}84\) eller \(x\approx-1{,}59\). Bara \(x\approx7{,}84\) ligger i intervallet.',
            r'I figuren ligger \(f\) över \(g\) före skärningen och under efter den.',
        ])
        k.byt(q)
    # 1.270: facit hänvisade till färger i stället för funktionernas namn.
    q = k.kopia('1.270')
    if 'blå modellen' in q['s']:
        q['s'] = ersatt(q['s'], 'den blå modellen', r'\(g\)')
        q['s'] = ersatt(q['s'], 'den röda modellen', r'\(f\)')
        k.byt(q)
    # 3.51: ensidiga gränsvärden hör till nivå 3 (lärarens beslut).
    q = k.kopia('3.51')
    if q.get('traningsniva', 3) < 3:
        q['traningsniva'] = 3
        k.byt(q)
    # Småfel: decimalkomma i formler, inbakad svarsrad, ordval.
    for uid, gammal, ny in [('4.85', r'\[k=1,6\]', r'\[k=1{,}6\]'),
                            ('4.200', r'500(1,2^n-1)', r'500\left(1{,}2^n-1\right)'),
                            ('4.128', 'alltså är triangeln trubbig.', 'alltså är triangeln trubbvinklig.'),
                            ('4.248', r'<li><p>Svar: ungefär \(\boxed{90{,}6\text{ m}}\).</p></li>', '')]:
        q = k.kopia(uid)
        if gammal in q['s']:
            q['s'] = ersatt(q['s'], gammal, ny)
            k.byt(q)
    # Steg som hamnat mellan två delar (efter en dels </div></div>) flyttas tillbaka in i delen före.
    LOS = re.compile(r'</ol></div></div><ol class="facit-steglista" role="list">((?:(?!</ol>).)*)</ol>', re.S)
    for q0 in list(k.bank):
        q = k.nya.get(q0['id'], q0)
        if q.get('s') and LOS.search(q['s']):
            q = k.kopia(q['id'])
            q['s'] = LOS.sub(r'\1</ol></div></div>', q['s'])
            k.byt(q)
    # Svarsraden ska stå sist: svar som låg i en lista efter ”Svar:” flyttas in i raden, och tomma noter efter tas bort.
    EFTER = re.compile(r'<p class="facit-svar"><strong>Svar:</strong>([^<]*)</p><ol class="facit-steglista" role="list"><li><p>((?:(?!</p>).)*)</p></li></ol>', re.S)
    TOM = '<ol class="facit-steglista" role="list"><li><p class="facit-not"></p></li></ol>'
    for uid in ['1.70', '1.200', '1.204', '2.39', '2.43', '3.282']:
        q = k.kopia(uid)
        ny = EFTER.sub(lambda m: '<p class="facit-svar"><strong>Svar:</strong>' + (m.group(1).rstrip() + ' ' if m.group(1).strip() else ' ') + m.group(2) + '</p>', q['s'])
        ny = ny.replace(TOM, '')
        if ny != q['s']:
            q['s'] = ny
            k.byt(q)
    # 2.352: steglistan var sönderdelad mitt i meningar och koordinaterna skrevs med kommatecken.
    q = k.kopia('2.352')
    if '(-1,970,-18,015)' in q['s']:
        q['s'] = steglista([
            r'Horisontell tangent kräver \(f^{\prime}(x)=0\). Här är \[f^{\prime}(x)=4x^3-14x+3.\]',
            r'Lös \(4x^3-14x+3=0\) med räknare eller grafritande verktyg: \[x\approx-1{,}970,\qquad x\approx0{,}217,\qquad x\approx1{,}753.\]',
            r'Sätt in i \(f\): \[f(-1{,}970)\approx-18{,}0,\qquad f(0{,}217)\approx0{,}32,\qquad f(1{,}753)\approx-6{,}81.\]',
        ])
        k.byt(q)
    for uid, par in [('2.355', [('(1,36,0,32)', r'(1{,}36;\,0{,}32)'), ('1,357', '1{,}357')]),
                     ('2.553', [('k=2,4', 'k=2{,}4')])]:
        q = k.kopia(uid)
        for gammal, ny in par:
            if gammal in q['s']:
                q['s'] = ersatt(q['s'], gammal, ny)
        k.byt(q)
    # Bedömningsanvisningar (”Kommunikation (1 A-poäng)…”) hör inte hemma i elevens facit.
    for uid in ['4.33', '4.62', '4.133', '3.744']:
        q = k.kopia(uid)
        ny = re.sub(r'<p><strong>Kommunikation \(1 [AC]-poäng\)\.</strong>[^<]*</p>', '', q['s'])
        if ny != q['s']:
            q['s'] = ny
            k.byt(q)


def main(skriv):
    k = Kortbyte('mato1')
    rattelser(k)
    flytta(k)
    for uid, text in SVAR.items():
        q = k.kopia(uid)
        if 'class="facit-svar"' in q['s']:
            continue
        q['s'] = lagg_till(q['s'], text)
        k.byt(q)
    k.spara(skriv)


main('--skriv' in sys.argv)
