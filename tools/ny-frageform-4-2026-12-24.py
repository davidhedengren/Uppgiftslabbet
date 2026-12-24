#!/usr/bin/env python3
r"""Omgång 196: sex mängdkort som ställde samma fråga som sina grannar får en egen fråga.

Tangentens riktningskoefficient (sex kort), derivatans nollställen (tre), konstanten i en styckvis funktion (fem) och
resten av a^2 (två). Funktionerna och metoden är kvar, men eleven använder resultatet till något nytt.

Körs: python -X utf8 tools/ny-frageform-4-2026-12-24.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte


def steg(rubrik, formel='', text='', efter=''):
    rader = formel if isinstance(formel, list) else [formel] if formel else []
    return (f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '')
            + ''.join(f'<div class="facit-matte">\\[{f}\\]</div>' for f in rader)
            + (f'<p>{efter}</p>' if efter else '') + '</li>')


def facit(steglista, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steglista)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


MATO1 = {
    '3.858': {
        'fraga': r'För funktionen \(f\) gäller att \(f(x)=7x^2-2\). Tangenten i punkten där \(x=2\) är parallell med linjen \(y=ax+3\). Bestäm \(a\).',
        'ledtrad': r'<p>Vad är lika för två parallella linjer? Hur får du fram tangentens lutning när \(x=2\)?</p>',
        'rättSvar': 28,
        's': facit([
            steg(r"Tangentens lutning är derivatans värde: \(f'(2)\)", [r"f'(x)=14x", r"f'(2)=14\cdot2=28"]),
            steg(r'Parallella linjer har samma riktningskoefficient', r'a=28'),
        ], r'\(a=28\)'),
    },
    '2.756': {
        'fraga': r'För funktionen \(f\) gäller att \(f(x)=8x^2+5\). Tangenten i punkten där \(x=5\) har ekvationen \(y=80x+m\). Bestäm \(m\).',
        'ledtrad': r'<p>Vilken punkt har grafen och tangenten gemensamt? Vilket \(y\)-värde har den?</p>',
        'rättSvar': -195,
        's': facit([
            steg(r'Tangeringspunktens \(y\)-koordinat: \(f(5)\)', r'f(5)=8\cdot5^2+5=205'),
            steg(r'Punkten \((5,\,205)\) ligger också på tangenten \(y=80x+m\)', [r'205=80\cdot5+m', r'm=205-400=-195']),
            steg(r"Kontrollera lutningen: \(f'(x)=16x\)", r"f'(5)=16\cdot5=80"),
        ], r'\(m=-195\)'),
    },
    '3.866': {
        'fraga': r"Derivatan till funktionen \(f\) är \(f'(x)=x^2+4\). Hur många extrempunkter har \(f\)?",
        'ledtrad': r"<p>Vilket värde har derivatan i en extrempunkt? Kan \(x^2+4\) få det värdet?</p>",
        'rättSvar': 0,
        's': facit([
            steg(r"I en extrempunkt är \(f'(x)=0\)", r'x^2+4=0\ \Rightarrow\ x^2=-4'),
            steg(r'En kvadrat är aldrig negativ', text='Ekvationen saknar reella lösningar. Derivatan är alltid minst 4, så funktionen växer hela tiden.'),
        ], r'Funktionen har 0 extrempunkter.'),
    },
    '3.915': {
        'fraga': r"Funktionen \(f\) har derivatan \(f'(x)=x^2+2x+c\), där \(c\) är en konstant. För vilket värde på \(c\) har derivatan precis ett nollställe?",
        'ledtrad': r'<p>Vad står under rottecknet i pq-formeln? Vad ska det vara om ekvationen bara har en lösning?</p>',
        'rättSvar': 1,
        's': facit([
            steg(r'pq-formeln på \(x^2+2x+c=0\)', r'x=-1\pm\sqrt{1-c}'),
            steg(r'Ett nollställe när uttrycket under rottecknet är noll', r'1-c=0\quad\Rightarrow\quad c=1', efter=r"Då är \(f'(x)=x^2+2x+1=(x+1)^2\), som bara är noll där \(x=-1\)."),
        ], r'\(c=1\)'),
    },
    '1.64': {
        't': r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=\begin{cases}x-2,&x&lt;a\\3x-8,&x\ge a.\end{cases}\]</p><p>Bestäm \(a\) så att funktionen är kontinuerlig för alla \(x\).</p>',
        'ledtrad': r'<p>Vad ska gälla för \(x-2\) och \(3x-8\) i den punkt där grafens två delar möts?</p>',
        'rättSvar': 3,
        's': facit([
            steg(r'Delarna är räta linjer: ett hopp kan bara finnas där \(x=a\)', text=r'Där ska \(x-2\) och \(3x-8\) ha samma värde.'),
            steg(r'Inget hopp: \(a-2=3a-8\)', [r'6=2a', r'a=3']),
            steg(r'Kontrollera värdena vid \(x=3\)', [r'3-2=1', r'3\cdot3-8=1']),
        ], r'\(a=3\)'),
    },
}
MATF1 = {
    '2.565': {
        'fraga': r'Heltalet \(a\) ger resten 5 vid division med 7. Vilken rest ger \(3a+2\) vid division med 7?',
        'ledtrad': r'<p>Vad får du om \(a\) byts mot sin rest? Är resultatet mindre än 7?</p>',
        'rättSvar': 3,
        's': facit([
            steg(r'Byt \(a\) mot resten 5', r'3a+2\equiv3\cdot5+2=17\pmod7'),
            steg(r'Dela 17 med 7', r'17=2\cdot7+3'),
        ], 'Resten är 3.'),
    },
}

for kurs, kort in (('mato1', MATO1), ('matf1', MATF1)):
    k = Kortbyte(kurs)
    for uid, nytt in kort.items():
        q = k.kopia(uid)
        fore = repr(q)
        nytt = dict(nytt)
        if 'fraga' in nytt:
            f = nytt.pop('fraga')
            q['t'] = re.sub(r'^<p>.*?</p>', lambda _: f'<p>{f}</p>', q['t'], count=1, flags=re.S)
        q.update(nytt)
        if repr(q) != fore:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
