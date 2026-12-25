# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 328: åtta kompasskort i Fy2 hade samma text och samma fråga.

Texten räknade upp polerna och kompassens läge, trots att figuren visar dem. I 3.230, 3.231, 3.237 och 3.240 är texten
kortare och figurbeskrivningen säger var polerna ligger. 3.233, 3.234, 3.235 och 3.239 har fått egna frågor: pröva ett
påstående, vänd magneten, flytta kompassen och jämför fyra punkter.

    python -X utf8 tools/kompass-vid-stavmagnet-2026-12-25.py [--skriv]
"""
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402


def steg(rubrik, text=''):
    return f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '') + '</li>'


def facit(steglista, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steglista)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


BORTSE = 'Bortse från jordens magnetfält.'
RED, BLA, MORK = '#b74738', '#2b67a2', '#243447'


def val(*rader):
    return [{'txt': t, 'ratt': r, 'kommentar': k} for t, r, k in rader]


def magnet(poler, staende=False):
    farg = {'N': RED, 'S': BLA}
    if staende:
        delar, ram, text = [(220, 95, 40, 65), (220, 160, 40, 65)], (220, 95, 40, 130), [(240, 135), (240, 201)]
    else:
        delar, ram, text = [(160, 135, 80, 40), (240, 135, 80, 40)], (160, 135, 160, 40), [(200, 163), (280, 163)]
    ut = ''.join('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (*d, farg[p]) for d, p in zip(delar, poler))
    ut += '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="2"/>' % (*ram, MORK)
    return ut + ''.join('<text x="%d" y="%d" font-family="Arial,sans-serif" font-size="22" text-anchor="middle" '
                        'fill="white">%s</text>' % (x, y, p) for (x, y), p in zip(text, poler))


def kompass(namn, x, y, hoger=False):
    ut = f'<circle cx="{x}" cy="{y}" r="23" fill="#f5f8fc" stroke="{MORK}" stroke-width="2"/>'
    if hoger:
        ut += (f'<path d="M{x} {y - 5}L{x - 15} {y}L{x} {y + 5}Z" fill="#ffffff" stroke="{MORK}" stroke-width="1.5"/>'
               f'<path d="M{x} {y - 5}L{x + 15} {y}L{x} {y + 5}Z" fill="{RED}" stroke="{MORK}" stroke-width="1.5"/>')
    else:
        ut += f'<circle cx="{x}" cy="{y}" r="3" fill="{MORK}"/>'
        ut += ''.join(f'<path d="M{x + a * 14} {y + b * 14}L{x + a * 18} {y + b * 18}" fill="none" stroke="{MORK}" stroke-width="1.5"/>'
                      for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0)))
    return ut + (f'<text x="{x + 32}" y="{y + 6}" font-family="Arial,sans-serif" font-size="19" text-anchor="start" '
                 f'fill="{MORK}">{namn}</text>')


def figur(ruta, innehall, etikett):
    return (f'<span class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="{ruta}" role="img" aria-label="{etikett}" '
            f'style="width:100%;max-width:480px"><rect width="480" height="345" fill="white"/>{innehall}</svg></span>')


# Korten som behåller sin fråga: (text före figuren, fråga, figurbeskrivning)
KORTARE = {
    '3.230': ('En stavmagnet och en kompass ligger på ett bord. Figuren visar dem ovanifrån.',
              'Åt vilket håll pekar kompassnålens nordände?',
              'Stavmagnet med N till vänster och S till höger. Till höger om magneten ligger en kompass i P, ritad utan nål.'),
    '3.231': ('En kompass ställs intill en stavmagnet, i punkten P. Figuren visar magneten ovanifrån.',
              'Hur riktar nålens nordände in sig i bilden?',
              'Stavmagnet med N till vänster och S till höger. Mitt ovanför magneten i bilden ligger en kompass i P, ritad utan nål.'),
    '3.237': ('Figuren visar en stavmagnet på ett bord, sedd ovanifrån. I punkten P ligger en kompass.',
              'Vilken riktning får nålens nordände i bilden?',
              'Stavmagnet med N överst och S nederst. Ovanför N ligger en kompass i P, ritad utan nål.'),
    '3.240': ('Axel har lagt en kompass bredvid en stavmagnet, i punkten P. Figuren visar dem ovanifrån.',
              'Åt vilket håll i bilden pekar nordänden på Axels kompass?',
              'Stavmagnet med N överst och S nederst. Till höger om magnetens mitt ligger en kompass i P, ritad utan nål.'),
}


def kort(fore, fig, fraga, s, ledtrad, alternativ):
    return {'t': f'<p>{fore}</p>{fig}<p>{fraga} {BORTSE}</p>', 's': s, 'ledtrad': f'<p>{ledtrad}</p>', 'alternativ': alternativ}


NYA = {
    '3.233': kort(
        'Figuren visar en stavmagnet och en kompass i P ovanifrån. Alva säger att kompassnålens nordände pekar bort från magneten, åt vänster.',
        figur('0 95 480 120', magnet('SN') + kompass('P', 90, 155),
              'Stavmagnet med S till vänster och N till höger. Till vänster om magneten ligger en kompass i P, ritad utan nål.'),
        'Har Alva rätt?',
        facit([steg('Fältet utanför en stavmagnet går från N till S', text='Kompassen ligger bredvid S. Där går fältet in mot magneten.'),
               steg('Nordänden pekar i fältets riktning', text='Alvas svar hade stämt om N hade legat närmast kompassen.')],
              'Nej, nordänden pekar åt höger, mot magneten.'),
        'Vilken pol ligger närmast kompassen? Går fältet ut från den polen eller in mot den?',
        val(('Ja, den pekar åt vänster', False, 'Fältet går bort från magneten vid N, men kompassen ligger vid S.'),
            ('Nej, den pekar åt höger', True, 'Fältet går in mot sydpolen, som ligger till höger om kompassen.'),
            ('Nej, den pekar uppåt', False, 'P ligger på magnetens axel, så fältet pekar längs axeln.'),
            ('Nej, den pekar nedåt', False, 'I P går fältet längs magnetens axel, inte vinkelrätt mot den.'))),
    '3.234': kort(
        'Figuren visar en stavmagnet och en kompass i P ovanifrån. Nålens röda ände är nordänden. Magneten vänds sedan så att N och S byter plats.',
        figur('0 95 480 120', magnet('SN') + kompass('P', 375, 155, hoger=True),
              'Stavmagnet med S till vänster och N till höger. Till höger om magneten ligger en kompass i P. Nålens röda ände pekar åt höger.'),
        'Åt vilket håll pekar nordänden när magneten har vänts?',
        facit([steg('Efter vändningen ligger S närmast kompassen', text='Fältet utanför en stavmagnet går från N till S. Vid S går det in mot magneten.'),
               steg('Nordänden pekar i fältets riktning', text='Magneten ligger till vänster om P, så nålen vänder ett halvt varv.')],
              'Nordänden pekar åt vänster.'),
        'Vilken pol ligger närmast kompassen när magneten har vänts? Hur går fältet vid den polen?',
        val(('höger', False, 'Så pekar nålen före vändningen, när N ligger närmast kompassen.'),
            ('vänster', True, 'S ligger nu närmast kompassen, och fältet går in mot S.'),
            ('uppåt', False, 'P ligger på magnetens axel även efter vändningen, så fältet pekar längs axeln.'),
            ('nedåt', False, 'Fältet i P är parallellt med magneten, både före och efter vändningen.'))),
    '3.235': kort(
        'En kompass ligger först i P och flyttas sedan till Q. Figuren visar stavmagneten ovanifrån.',
        figur('0 45 480 220', magnet('SN') + kompass('P', 240, 85) + kompass('Q', 240, 225),
              'Stavmagnet med S till vänster och N till höger. Punkten P ligger mitt ovanför magneten i bilden och Q mitt nedanför.'),
        'Åt vilket håll i bilden pekar nålens nordände i de två punkterna?',
        facit([steg('Fältet utanför en stavmagnet går från N till S',
                    text='N ligger till höger och S till vänster. Fältet går därför åt vänster på båda sidor om magneten.'),
               steg('Nordänden pekar i fältets riktning')],
              'Nordänden pekar åt vänster både i P och i Q.'),
        'Från vilken pol till vilken går fältet utanför magneten? Är det någon skillnad mellan de två sidorna?',
        val(('vänster i P och vänster i Q', True, 'Fältet går från N till S på båda sidor om magneten.'),
            ('höger i P och höger i Q', False, 'Åt höger går fältet inne i magneten. Utanför går det från N till S.'),
            ('vänster i P och höger i Q', False, 'I Q går fältet också från N till höger mot S till vänster.'),
            ('höger i P och vänster i Q', False, 'I P går fältet från N till höger mot S till vänster.'))),
    '3.239': kort(
        'En kompass flyttas runt en stavmagnet, till punkterna A, B, C och D. Figuren visar magneten ovanifrån.',
        figur('0 15 480 290', magnet('NS', True) + kompass('A', 240, 50) + kompass('B', 365, 160) + kompass('C', 240, 270) + kompass('D', 100, 160),
              'Stavmagnet med N överst och S nederst. A ligger ovanför N, B till höger om magnetens mitt, C nedanför S och D till vänster om magnetens mitt.'),
        'I vilka av punkterna pekar nålens nordände uppåt i bilden?',
        facit([steg('Vid polerna går fältet ut från N och in mot S', text='I A går fältet uppåt, bort från N. I C går det också uppåt, in mot S.'),
               steg('Vid magnetens sidor går fältet från N till S', text='I B och D går fältet därför nedåt.')],
              'Nordänden pekar uppåt i A och C.'),
        'Hur går fältet vid N och vid S? Hur går det vid sidan av magneten?',
        val(('A och C', True, 'Fältet går uppåt från N i A och uppåt mot S i C.'),
            ('B och D', False, 'Vid sidan av magneten går fältet från N till S, alltså nedåt.'),
            ('bara A', False, 'Fältet går in mot S, så även i C går det uppåt.'),
            ('A, B och D', False, 'Bara i A av de här punkterna går fältet uppåt. I B och D går det från N till S.'))),
}

if __name__ == '__main__':
    k = Kortbyte('fy2')
    for i, (fore, fraga, etikett) in KORTARE.items():
        q = k.kopia(i)
        fig = re.search(r'<span class="fig">[\s\S]*?</span>', q['t']).group(0)
        fig = re.sub(r'aria-label="[^"]*"', lambda _: f'aria-label="{etikett}"', fig)
        ny = f'<p>{fore}</p>{fig}<p>{fraga} {BORTSE}</p>'
        if q['t'] != ny:
            q['t'] = ny
            k.byt(q)
    for i, nytt in NYA.items():
        q = k.kopia(i)
        if any(q.get(f) != v for f, v in nytt.items()):
            q.update(nytt)
            k.byt(q)
    print(*k.spara('--skriv' in sys.argv), sep='\n')
