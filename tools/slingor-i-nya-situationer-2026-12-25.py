# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 330: tio kort om Lenz lag hade bara fyra olika situationer.

Fy2 3.193–3.196 visade en slinga i ett fält som ökar eller minskar. 3.203–3.208 var samma fyra fall en gång till. 3.196 och
3.203–3.207 har nu egna situationer (3.208 har läraren granskat i en felrapport, så det är oförändrat): slingan dras in i eller ut ur fältet, slingan krymper, en magnet förs mot eller från slingan. 3.223 och
3.224 frågade samma sak om en slinga som 3.221 och 3.222 om en spole. Nu avgör en kraft från en magnet slingans poler.
Svaren (medurs/moturs) är oförändrade. Ma3c 3.869 frågar efter en punkt på y-axeln i stället för att upprepa 3.855.

    python -X utf8 tools/slingor-i-nya-situationer-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

MORK, TRAD, FALT, PIL = '#243447', '#8c4517', '#205c9d', '#7C3AED'


def steg(rubrik, text=''):
    return f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '') + '</li>'


def facit(steglista, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steglista)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def figur(innehall, etikett):
    return (f'<span class="fig smal"><svg xmlns="http://www.w3.org/2000/svg" width="420" height="188" viewBox="0 0 420 188" role="img" '
            f'aria-label="{etikett}"><title>{etikett}</title>{innehall}</svg></span>')


def pil(x1, y1, x2, y2, namn='', nx=0, ny=0):
    d = 1 if (x2 - x1) + (y2 - y1) > 0 else -1
    if y1 == y2:
        spets, slut = f'M{x2} {y2}L{x2 - 11 * d} {y2 - 6}L{x2 - 11 * d} {y2 + 6}Z', (x2 - 10 * d, y2)
    else:
        spets, slut = f'M{x2} {y2}L{x2 - 6} {y2 - 11 * d}L{x2 + 6} {y2 - 11 * d}Z', (x2, y2 - 10 * d)
    ut = f'<path d="M{x1} {y1}L{slut[0]} {slut[1]}" stroke="{PIL}" stroke-width="3" fill="none"/><path d="{spets}" fill="{PIL}"/>'
    if namn:
        ut += f'<text x="{nx}" y="{ny}" font-family="Arial,sans-serif" font-size="18" text-anchor="middle" font-style="italic" fill="{MORK}">{namn}</text>'
    return ut


def falt(punkter, in_i):
    if in_i:
        return ''.join(f'<path d="M{x - 6} {y - 6}L{x + 6} {y + 6}M{x - 6} {y + 6}L{x + 6} {y - 6}" stroke="{FALT}" stroke-width="2.5"/>' for x, y in punkter)
    return ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{FALT}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="3" fill="{FALT}"/>'
                   for x, y in punkter)


def omrade(in_i, in_ror):
    punkter = [(x, y) for x in (195, 240, 285, 330, 375) for y in (34, 74, 114, 154)]
    rutan = f'<rect x="170" y="14" width="230" height="160" fill="#f5f8fc" stroke="{FALT}" stroke-width="1.5" stroke-dasharray="6 5"/>'
    slinga = f'<rect x="112" y="54" width="106" height="80" fill="none" stroke="{TRAD}" stroke-width="5"/>'
    return rutan + falt(punkter, in_i) + slinga + (pil(50, 94, 104, 94, 'v', 74, 82) if in_ror else pil(104, 94, 50, 94, 'v', 78, 82))


def sidvy(pol, magnetpil=0, kraft=0):
    """Magnet till vänster med polen pol närmast slingan. Slingan ses från sidan."""
    farg = {'N': '#b74738', 'S': '#2b67a2'}
    andra = 'S' if pol == 'N' else 'N'
    ut = ''.join(f'<rect x="{x}" y="74" width="60" height="40" fill="{farg[p]}"/><text x="{x + 30}" y="101" font-family="Arial,sans-serif" '
                 f'font-size="20" text-anchor="middle" fill="white">{p}</text>' for x, p in ((60, andra), (120, pol)))
    ut += f'<rect x="60" y="74" width="120" height="40" fill="none" stroke="{MORK}" stroke-width="2"/>'
    ut += f'<ellipse cx="290" cy="94" rx="18" ry="66" fill="none" stroke="{TRAD}" stroke-width="5"/>'
    if magnetpil:
        ut += pil(95, 52, 150, 52, 'v', 122, 40) if magnetpil > 0 else pil(150, 52, 95, 52, 'v', 122, 40)
    if kraft:
        ut += pil(312, 94, 372, 94, 'F', 342, 82) if kraft > 0 else pil(268, 94, 208, 94, 'F', 238, 82)
    return ut


LENZ = 'Lenz lag: strömmen motverkar flödesändringen'
HOGER = 'Högerhandsregeln'


def omradeskort(in_i, in_ror, svar):
    rikt, mot = ('in i pappret', 'ut ur pappret') if in_i else ('ut ur pappret', 'in i pappret')
    eget = mot if in_ror else rikt
    rorelse = 'in i' if in_ror else 'ut ur'
    text = f'En ledarslinga dras {rorelse} ett område med ett homogent magnetfält som är riktat {rikt}.'
    return (f'<p>{text}</p>' + figur(omrade(in_i, in_ror), f'Rektangulär slinga som är delvis inne i ett område med magnetfält {rikt}. '
                                     f'Slingan rör sig åt {"höger, in i" if in_ror else "vänster, ut ur"} området.')
            + '<p>Åt vilket håll går strömmen i slingan medan den är på väg ' + ('in' if in_ror else 'ut') + '?</p>',
            facit([steg(f'Flödet {rikt} {"ökar" if in_ror else "minskar"}', f'En allt {"större" if in_ror else "mindre"} del av slingan ligger i fältet.'),
                   steg(LENZ, f'Strömmen skapar ett fält {eget}.'),
                   steg(HOGER, f'Tummen pekar {eget} längs slingans eget fält. Fingrarna böjer sig då {svar}.')],
                  f'Den inducerade strömmen går {svar}.'),
            f'<p>Hur ändras flödet genom slingan när den dras {"in" if in_ror else "ut"}? Vilket fält motverkar den ändringen?</p>')


def magnetkort(pol, mot, svar):
    namn = {'N': 'nordpol', 'S': 'sydpol'}
    repell = mot
    sida = pol if repell else {'N': 'S', 'S': 'N'}[pol]
    rorelse = 'förs mot' if mot else 'dras bort från'
    falt_rikt = 'ut ur slingan, mot magneten' if sida == 'N' else 'in i slingan, bort från magneten'
    tumme = 'mot magneten' if sida == 'N' else 'bort från magneten'
    return (f'<p>En stavmagnet {rorelse} en sluten ledarslinga. Magnetens {namn[pol]} är vänd mot slingan. Figuren visar slingan från sidan.</p>'
            + figur(sidvy(pol, 1 if mot else -1), f'Stavmagnet med {pol} närmast en slinga som ses från sidan. Magneten rör sig {"mot" if mot else "bort från"} slingan.')
            + '<p>Åt vilket håll går den inducerade strömmen, sedd från magneten?</p>',
            facit([steg(f'Flödet genom slingan {"ökar" if mot else "minskar"} när magneten {"närmar sig" if mot else "avlägsnar sig"}'),
                   steg(LENZ, (f'Slingan stöter bort magneten. Sidan mot magneten blir därför en {namn[sida]}, där fältet går {falt_rikt}.' if mot else
                               f'Slingan drar i magneten för att hålla kvar den. Sidan mot magneten blir därför en {namn[sida]}, där fältet går {falt_rikt}.')),
                   steg(HOGER, f'Tummen pekar {tumme}. Sett från magneten böjer sig fingrarna då {svar}.')],
                  f'Den inducerade strömmen går {svar} sedd från magneten.'),
            '<p>Vill slingan stöta bort magneten eller hålla kvar den? Vilken pol får då sidan närmast magneten?</p>')


def kraftkort(bort, svar):
    sida, falt_rikt, tumme = (('nordpol', 'ut ur slingan, mot magneten', 'mot magneten') if bort
                              else ('sydpol', 'in i slingan, bort från magneten', 'bort från magneten'))
    handelse = 'stöts slingan bort från magneten' if bort else 'dras slingan mot magneten'
    return (f'<p>En ledarslinga hänger framför nordpolen på en stavmagnet. När strömmen i slingan slås på {handelse}. Figuren visar slingan från sidan.</p>'
            + figur(sidvy('N', 0, 1 if bort else -1), f'Stavmagnet med N närmast en slinga som ses från sidan. Kraften F på slingan pekar {"bort från" if bort else "mot"} magneten.')
            + '<p>Åt vilket håll går strömmen i slingan, sedd från magneten?</p>',
            facit([steg('Lika poler stöter bort varandra' if bort else 'Olika poler dras till varandra',
                        f'Slingans sida mot magneten är alltså en {sida}. Där går fältlinjerna {falt_rikt}.'),
                   steg('Högerhandsregeln för en slinga', f'Tummen pekar {tumme} längs fältet. Sett från magneten böjs fingrarna då {svar}.')],
                  f'Strömmen går {svar} sedd från magneten.'),
            '<p>Vilken pol är slingans sida mot magneten? Åt vilket håll går fältlinjerna där?</p>')


def krymper():
    pilar = pil(210, 8, 210, 32) + pil(210, 180, 210, 156) + pil(124, 94, 148, 94) + pil(296, 94, 272, 94)
    cirkel = f'<circle cx="210" cy="94" r="58" fill="none" stroke="{TRAD}" stroke-width="5"/>'
    punkter = [(210, 94), (180, 94), (240, 94), (210, 64), (210, 124)]
    return ('<p>En slinga av böjlig metalltråd ligger i ett konstant magnetfält som är riktat in i pappret. Slingan trycks ihop så att dess area minskar.</p>'
            + figur(cirkel + falt(punkter, True) + pilar, 'Cirkelformad slinga i ett magnetfält som är riktat in i pappret. Fyra pilar visar att slingan trycks ihop.')
            + '<p>Åt vilket håll går strömmen medan arean minskar?</p>',
            facit([steg('Mindre area ger mindre flöde: \\(\\Phi=BA\\)', 'Flödet in i pappret minskar, trots att fältet är konstant.'),
                   steg(LENZ, 'Strömmen skapar ett fält in i pappret.'),
                   steg(HOGER, 'Tummen pekar in i pappret längs slingans eget fält. Fingrarna böjer sig då medurs.')],
                  'Den inducerade strömmen går medurs.'),
            '<p>Vad händer med flödet genom slingan när arean minskar? Vilket fält motverkar den ändringen?</p>')


FY2 = {
    '3.196': magnetkort('N', False, 'medurs'), '3.203': omradeskort(True, True, 'moturs'), '3.204': krymper(), '3.205': magnetkort('S', True, 'medurs'),
    '3.206': omradeskort(False, False, 'moturs'), '3.207': magnetkort('N', True, 'moturs'),
    '3.223': kraftkort(True, 'moturs'), '3.224': kraftkort(False, 'medurs'),
}

if __name__ == '__main__':
    k = Kortbyte('fy2')
    for i, (t, s, l) in FY2.items():
        q = k.kopia(i)
        assert f'går {q["rättSvar"]}' in s, i
        if (q['t'], q['s'], q['ledtrad']) != (t, s, l):
            q['t'], q['s'], q['ledtrad'] = t, s, l
            k.byt(q)
    print(*k.spara('--skriv' in sys.argv), sep='\n')
    k = Kortbyte('mato1')
    q = k.kopia('3.869')
    fig = re.search(r'<(span|div) class="fig[^"]*">[\s\S]*?</svg></\1>', q['t']).group(0)
    t = (r'<p>Punkten \(A\) ligger på \(y\)-axeln och på tangenten till kurvan \(y=4x^2-3\) i punkten där \(x=-1\). '
         r'Bestäm \(y\)-koordinaten för \(A\).</p>' + fig)
    if q['t'] != t:
        q['t'] = t
        k.byt(q)
    print(*k.spara('--skriv' in sys.argv), sep='\n')
