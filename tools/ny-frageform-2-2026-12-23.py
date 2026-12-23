#!/usr/bin/env python3
r"""Omgång 146: nio mängdkort i Ma3c som bara skilde sig åt i siffrorna får en ny frågeform.

Metoden är densamma, men eleven söker något annat: minsta värdet, var värdet antas, intervallets gräns,
omkretsen, skärningen med \(x\)-axeln eller en punkt på tangenten. Tre svar som skrev ”m=” när frågan
gällde en \(y\)-koordinat är också rättade.

Körs: python -X utf8 tools/ny-frageform-2-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv


def steg(rubrik, formel='', text=''):
    rader = formel if isinstance(formel, list) else [formel] if formel else []
    return (f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '')
            + ''.join(f'<div class="facit-matte">\\[{f}\\]</div>' for f in rader) + '</li>')


def facit(steglista, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steglista)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


FIG = '[FIGUR]'   # ersätts av kortets egen figur
SUMMA = r'Summaformeln: \(S_n=a\cdot\dfrac{k^n-1}{k-1}\)'
KORT = {
    '3.910': {
        't': r'<p>Funktionen \(f(x)=-(x-6)^2+8\) används bara för \(1\le x\le4\). Bestäm funktionens minsta värde i intervallet.</p>',
        'ledtrad': r'<p>Ligger parabelns maximipunkt inom intervallet? Växer eller avtar funktionen då från \(x=1\) till \(x=4\)?</p>',
        'rättSvar': -17,
        's': facit([
            steg(r'Maximipunkten \(x=6\) ligger utanför \(1\le x\le4\)', text=r'\(f\) är växande i hela intervallet.'),
            steg('Minsta värdet i vänstra ändpunkten', r'f(1)=-(-5)^2+8=-25+8=-17'),
        ], r'\(-17\)'),
    },
    '3.938': {
        't': r'<p>Funktionen \(f(x)=-(x-5)^2+3\) används bara för \(2\le x\le6\). Bestäm funktionens största värde i intervallet.</p>',
        'rättSvar': 3,
        's': facit([
            steg(r'Maximipunkten \(x=5\) ligger i intervallet', text=r'Då är \((x-5)^2\) som minst, nämligen 0. Ändpunkterna kan inte ge ett större värde.'),
            steg('Största värdet i maximipunkten', r'f(5)=0+3=3'),
        ], '3'),
    },
    '3.1075': {
        't': r'<p>Funktionen \(f(x)=-(x-4)^2+10\) används bara för \(0\le x\le3\). För vilket \(x\) är funktionens värde störst?</p>',
        'rättSvar': 3,
        's': facit([
            steg(r'Maximipunkten \(x=4\) ligger utanför \(0\le x\le3\)', text=r'\(f\) är växande i hela intervallet. Därför är värdet störst i den högra ändpunkten.'),
            steg('Jämför värdena i ändpunkterna', r'f(0)=-16+10=-6,\qquad f(3)=-1+10=9'),
        ], r'\(x=3\)'),
    },
    '3.1022': {
        't': r'<p>Linjen \(y=3x\), \(x\)-axeln och linjen \(x=a\), där \(a\gt0\), begränsar ett område med arean 24 areaenheter. Bestäm \(a\).</p>',
        'ledtrad': r'<p>Vilka gränser har integralen som ger arean? Vilken ekvation får du när arean är 24?</p>',
        'rättSvar': 4,
        's': facit([
            steg(r'Arean som integral från 0 till \(a\)', r'A=\int_0^a3x\,dx=\left[\frac{3x^2}{2}\right]_0^a=\frac{3a^2}{2}'),
            steg(r'Arean ska vara 24', [r'\frac{3a^2}{2}=24', r'a^2=16'], ),
            steg(r'Välj den positiva lösningen', r'a=4', r'Linjen \(x=a\) ligger till höger om \(y\)-axeln.'),
        ], r'\(a=4\)'),
    },
    '4.152': {
        't': r'<p>En geometrisk talföljd börjar \(4,\ -8,\ 16,\ \ldots\) Beräkna summan av de fem första termerna.</p>',
        'ledtrad': r'<p>Vilken kvot har talföljden? Vilket tecken får \(k^5\) när kvoten är negativ?</p>',
        's': facit([
            steg('Kvoten är en term delad med termen före', r'k=\frac{-8}{4}=-2'),
            steg(SUMMA + r' med \(a=4\), \(k=-2\), \(n=5\)', [r'S_5=4\cdot\frac{(-2)^5-1}{-2-1}=4\cdot\frac{-33}{-3}', r'S_5=4\cdot11=44']),
        ], r'\(44\)'),
    },
    '4.155': {
        't': r'<p>En geometrisk summa har sex termer. Den första termen är 120 och varje term är 20 % mindre än den föregående. Bestäm summan.</p>',
        'ledtrad': r'<p>Hur stor del av termen finns kvar när den minskar med 20 %? Vad är den delen i summan?</p>',
        's': facit([
            steg('Minskningen 20 % ger kvoten', r'k=1-0{,}20=0{,}8'),
            steg(SUMMA + r' med \(a=120\), \(k=0{,}8\), \(n=6\)', [r'S_6=120\cdot\frac{0{,}8^6-1}{0{,}8-1}', r'S_6=442{,}7136\approx442{,}71']),
        ], r'\(442{,}71\)'),
    },
    '4.115': {
        't': r'<p>I triangeln är två sidor 6,5 cm och 9,2 cm och vinkeln mellan dem är \(75^\circ\).</p>' + FIG + '<p>Bestäm triangelns omkrets.</p>',
        'ledtrad': r'<p>Vilken längd saknas för att du ska kunna räkna ut omkretsen? Vilken triangelsats använder två sidor och vinkeln mellan dem?</p>',
        'rättSvar': 25.4946,
        'tolerans': 0.05,
        's': facit([
            steg(r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\) med vinkeln 75°',
                 [r'c^2=6{,}5^2+9{,}2^2-2\cdot6{,}5\cdot9{,}2\cos75^\circ', r'c^2\approx126{,}89-30{,}96=95{,}93\quad\Rightarrow\quad c\approx9{,}79\ \text{cm}']),
            steg('Omkretsen är summan av de tre sidorna', r'O\approx6{,}5+9{,}2+9{,}79=25{,}49\ \text{cm}\approx25{,}5\ \text{cm}'),
        ], 'Omkretsen är cirka 25,5 cm.'),
    },
    '2.765': {
        't': r'<p>En tangent dras till kurvan \(y=x^2\) i punkten där \(x=-1\). I vilken punkt skär tangenten \(x\)-axeln? Ange \(x\)-koordinaten.</p>' + FIG,
        'ledtrad': r'<p>Vilken ekvation har tangenten? Vilken koordinat är noll på \(x\)-axeln?</p>',
        'rättSvar': -0.5,
        's': facit([
            steg(r'Lutning och punkt i \(x=-1\)', r"f'(x)=2x\Rightarrow k=-2,\qquad f(-1)=1"),
            steg(r'Sätt in punkten i \(y=kx+m\) och lös ut \(m\)', r'1=-2\cdot(-1)+m\quad\Rightarrow\quad m=-1'),
            steg(r'Tangenten \(y=-2x-1\) skär \(x\)-axeln när \(y=0\)', r'0=-2x-1\quad\Rightarrow\quad x=-0{,}5'),
        ], r'\(x\)-koordinaten är \(-0{,}5\).'),
    },
    '3.1034': {
        't': r'<p>Tangenten till kurvan \(y=x^2+3\) i punkten där \(x=4\) går också genom punkten \((3,\,b)\). Bestäm \(b\).</p>' + FIG,
        'ledtrad': r'<p>Vilken lutning har tangenten? Hur mycket ändras \(y\) på tangenten när du går från \(x=4\) till \(x=3\)?</p>',
        'rättSvar': 11,
        's': facit([
            steg(r'Lutning och punkt i \(x=4\)', r"f'(x)=2x\Rightarrow k=8,\qquad f(4)=16+3=19"),
            steg(r'Från \(x=4\) till \(x=3\) minskar \(y\) med lutningen', r'b=19-8=11', r'Tangenten är en rät linje, så \(y\) ändras lika mycket för varje steg i \(x\)-led.'),
        ], r'\(b=11\)'),
    },
}
SVAR = {"2.651": (r"\(m=2\)", r"\(y\)-koordinaten är 2."), "3.855": (r"\(-19\)", r"\(y\)-koordinaten är \(-19\)."), "3.869": (r"\(-7\)", r"\(y\)-koordinaten är \(-7\).")}

k = Kortbyte('mato1')
andrade = []
for uid, falt in KORT.items():
    q = k.kopia(uid)
    assert not q.get('spelDelar'), uid
    falt = dict(falt)
    if FIG in falt['t']:
        fig = re.search(r'(<(?:div|p|span)[^>]*>\s*)?<svg[\s\S]*</svg>(\s*</(?:div|p|span)>)?', q['t']).group(0)
        falt['t'] = falt['t'].replace(FIG, fig)
    if any(q.get(f) != v for f, v in falt.items()):
        q.update(falt)
        k.byt(q)
        andrade.append(uid)
for uid, (a, b) in SVAR.items():
    q = k.kopia(uid)
    rad = '<strong>Svar:</strong> '
    if rad + a in q['s']:
        q['s'] = q['s'].replace(rad + a, rad + b)
        k.byt(q)
        andrade.append(uid)
    else:
        assert rad + b in q['s'], uid
k.spara(SKRIV)
print('mato1', len(andrade), ' '.join(andrade))
