"""Fy1, Parallellkoppling (parallellkoppling). Nio uppgifter, sex på träningsnivå 1 och tre på nivå 2 (2026-12-08).

Området hade 20 kort på nivå 1, men bara fem av dem gällde ersättningsresistans, och de flesta frågade efter
strömmen i en förgrening. Här finns två värmetrådar i en hårtork, tre lampor i en lampslinga, vad som händer när en
tredje resistor kopplas in (flerval), strömmen genom en säkring när två köksapparater används samtidigt, vilken gren
som får störst ström (flerval), vad som händer med strömmen när en lampa skruvas ur (flerval), strömmen från ett
batteri till två grenar, en okänd resistor ur en ohmmeter och strömmen i den ena grenen ur strömmen i den andra.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_multimeter import batteri_v, lampa, matare, motstand_v, trad
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'parallellkoppling'
VARDESIFFROR = 2
GRA = '#4a5b6a'
STROM = 'Strömfördelning i parallellkoppling'
ERS = 'Ersättningsresistans vid parallellkoppling'
PAR_R = 'Parallellkoppling: \\(\\dfrac{1}{R}=\\dfrac{1}{R_1}+\\dfrac{1}{R_2}\\)'
PAR_I = 'Strömmen i huvudledningen: \\(I=I_1+I_2\\)'
OHM = 'Ohms lag: \\(U=RI\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def krets(grenar, batt=None, matare_huvud=None, yt=60, yb=210, xb=60, w=440, h=235, etikett='', extra=''):
    """Batteri till vänster och lodräta grenar mellan två skenor.

    grenar: lista av (x, typ, namn, varde, farg, streckad, matare_gren) där typ är 'R' eller 'L'.
    """
    x_hoger = max(g[0] for g in grenar)
    ut = batteri_v(xb, (yt + yb) / 2, batt) + trad([(xb, (yt + yb) / 2 - 6), (xb, yt)]) + trad([(xb, (yt + yb) / 2 + 6), (xb, yb)])
    if matare_huvud:
        xm = (xb + grenar[0][0]) / 2
        ut += trad([(xb, yt), (xm - 14, yt)]) + matare(xm, yt, 'A') + trad([(xm + 14, yt), (x_hoger, yt)])
        if matare_huvud[0]:
            ut += text(xm, yt - 22, matare_huvud[0], 13, fill=matare_huvud[1], bold=True)
    else:
        ut += trad([(xb, yt), (x_hoger, yt)])
    ut += trad([(xb, yb), (x_hoger, yb)])
    ym = (yt + yb) / 2
    for x, typ, namn, varde, farg, streckad, mg in grenar:
        if typ == 'R':
            el, topp, botten = motstand_v(x, ym), ym - 20, ym + 20
        else:
            el, topp, botten = lampa(x, ym), ym - 12, ym + 12
        dx = 14 if typ == 'R' else 18
        if streckad:
            el = el.replace(f'stroke="{INK}"', f'stroke="{ROD}" stroke-dasharray="5 3"')
        if mg:
            ut += trad([(x, yt), (x, topp)]) + el + trad([(x, botten), (x, yb - 44)]) + matare(x, yb - 30, 'A') + trad([(x, yb - 16), (x, yb)])
            ut += text(x + 20, yb - 25, mg[0], 13, 'start', mg[1], True)
        else:
            ut += trad([(x, yt), (x, topp)]) + el + trad([(x, botten), (x, yb)])
        if namn:
            ut += text(x - dx, ym + 5, namn, 14, 'end', INK, True)
        if varde:
            ut += text(x + dx, ym + 5, varde, 13, 'start', farg, True)
    return svg(w, h, etikett, ut + extra)


# ------------------------------------------------------------------ figurer
def fig_hartork():
    return krets([(220, 'R', 'tråd 1', '30 Ω', BLA, False, None), (360, 'R', 'tråd 2', '45 Ω', BLA, False, None)],
                 etikett='Två värmetrådar parallellkopplade. Tråd 1 har resistansen 30 ohm och tråd 2 har 45 ohm.')


def fig_tre_lampor():
    return krets([(180, 'L', None, '12 Ω', BLA, False, None), (280, 'L', None, '12 Ω', BLA, False, None),
                  (380, 'L', None, '12 Ω', BLA, False, None)],
                 etikett='Tre likadana lampor parallellkopplade till ett batteri. Varje lampa har resistansen 12 ohm.')


def fig_tredje():
    return krets([(180, 'R', None, '100 Ω', BLA, False, None), (280, 'R', None, '100 Ω', BLA, False, None),
                  (380, 'R', None, '100 Ω', ROD, True, None)],
                 extra=text(380, 40, 'kopplas in', 12, 'middle', ROD, True),
                 etikett='Två resistorer på 100 ohm parallellkopplade till ett batteri. En tredje resistor på 100 ohm, ritad streckad, kopplas in parallellt.')


def fig_sakring():
    yt, yb, xk = 60, 210, 84
    ym = (yt + yb) / 2
    ut = (f'<circle cx="{xk}" cy="{ym}" r="18" fill="#fff" stroke="{INK}" stroke-width="2"/>'
          + f'<path d="M{xk - 9} {ym} q 4.5 -8 9 0 t 9 0" fill="none" stroke="{INK}" stroke-width="2"/>'
          + text(xk - 26, ym + 5, '230 V', 13, 'end', INK, True)
          + trad([(xk, ym - 18), (xk, yt), (110, yt)])
          + f'<rect x="110" y="{yt - 9}" width="50" height="18" fill="#f6e7c8" stroke="{INK}" stroke-width="2"/>'
          + text(135, yt - 16, 'säkring 10 A', 12, 'middle', INK, True)
          + trad([(160, yt), (370, yt)]) + trad([(xk, ym + 18), (xk, yb), (370, yb)]))
    for x, namn, strom in ((210, 'vattenkokare', '8,7 A'), (370, 'brödrost', '3,5 A')):
        ut += (trad([(x, yt), (x, ym - 20)]) + f'<rect x="{x - 22}" y="{ym - 20}" width="44" height="40" rx="6" fill="#dfe8f3" stroke="{INK}" stroke-width="2"/>'
               + trad([(x, ym + 20), (x, yb)]) + text(x - 28, ym + 5, namn, 12, 'end', GRA, True) + text(x + 28, ym + 5, strom, 13, 'start', BLA, True))
    return svg(460, 235, 'En säkring på 10 ampere i ledningen från elnätet på 230 volt. Efter säkringen är en vattenkokare som drar 8,7 ampere '
               'och en brödrost som drar 3,5 ampere parallellkopplade.', ut)


def fig_storst():
    return krets([(180, 'R', 'R₁', '10 Ω', BLA, False, None), (280, 'R', 'R₂', '20 Ω', BLA, False, None),
                  (380, 'R', 'R₃', '30 Ω', BLA, False, None)],
                 etikett='Tre resistorer parallellkopplade till ett batteri: R1 är 10 ohm, R2 är 20 ohm och R3 är 30 ohm.')


def fig_skruva_ur():
    return krets([(200, 'L', 'L₁', None, BLA, False, None), (300, 'L', 'L₂', None, BLA, False, None),
                  (400, 'L', 'L₃', 'skruvas ur', ROD, True, None)], matare_huvud=('', INK), w=500,
                 etikett='Tre lampor L1, L2 och L3 parallellkopplade till ett batteri. En amperemeter sitter i huvudledningen. '
                         'Lampa L3, ritad streckad, skruvas ur.')


def fig_batteri_tva():
    return krets([(220, 'R', 'R₁', '3,0 Ω', BLA, False, None), (360, 'R', 'R₂', '8,0 Ω', BLA, False, None)],
                 batt='12 V', matare_huvud=('? A', ROD), w=460,
                 etikett='Två resistorer på 3,0 och 8,0 ohm parallellkopplade till ett batteri på 12 volt. Amperemetern i huvudledningen visar ett okänt värde.')


def fig_ohmmeter():
    yt, yb = 70, 210
    ym = (yt + yb) / 2
    ut = (trad([(200, yt), (340, yt)]) + trad([(200, yb), (340, yb)])
          + trad([(200, yt), (200, ym - 20)]) + motstand_v(200, ym) + trad([(200, ym + 20), (200, yb)])
          + trad([(340, yt), (340, ym - 20)]) + motstand_v(340, ym) + trad([(340, ym + 20), (340, yb)])
          + text(186, ym + 5, 'R₁', 14, 'end', INK, True) + text(214, ym + 5, '24 Ω', 13, 'start', BLA, True)
          + text(326, ym + 5, 'R₂', 14, 'end', INK, True) + text(354, ym + 5, '?', 15, 'start', ROD, True)
          + f'<circle cx="200" cy="{yt}" r="4" fill="{INK}"/><circle cx="200" cy="{yb}" r="4" fill="{INK}"/>'
          + trad([(200, yt), (90, yt), (90, ym - 14)]) + matare(90, ym, 'Ω') + trad([(90, ym + 14), (90, yb), (200, yb)])
          + text(70, ym + 5, '16 Ω', 13, 'end', BLA, True))
    return svg(440, 235, 'Två resistorer parallellkopplade. R1 har resistansen 24 ohm och R2 är okänd. En ohmmeter kopplad över båda visar 16 ohm.', ut)


def fig_grenstrom():
    return krets([(220, 'R', None, '30 Ω', BLA, False, ('0,30 A', BLA)), (360, 'R', None, '5,0 Ω', BLA, False, ('?', ROD))],
                 yt=50, yb=230, h=250,
                 etikett='Två resistorer på 30 och 5,0 ohm parallellkopplade till ett batteri. Amperemetern i grenen med 30 ohm visar 0,30 ampere. '
                         'Strömmen i grenen med 5,0 ohm är okänd.')


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    r_tork = 1 / (1 / 30 + 1 / 45)
    r2 = 1 / (1 / 16 - 1 / 24)
    assert abs(r_tork - 18) < 1e-9 and abs(r2 - 48) < 1e-9
    assert abs(12 / 3.0 + 12 / 8.0 - 5.5) < 1e-9 and abs(30 * 0.30 / 5.0 - 1.8) < 1e-9
    return [
    U('två värmetrådar i en hårtork', ERS,
      '<p>En hårtork har två värmetrådar som är parallellkopplade. Den ena tråden har resistansen 30 Ω och den andra 45 Ω.</p>{FIG}'
      '<p>Hur stor är ersättningsresistansen för de två trådarna?</p>',
      Num(18, 'Ω', 1e-6),
      [givet(['R_1=30\\ \\Omega', 'R_2=45\\ \\Omega', '\\text{parallellkopplade}'], 'ersättningsresistansen \\(R\\).'),
       S(PAR_R, M('\\dfrac{1}{R}=\\dfrac{1}{30\\ \\Omega}+\\dfrac{1}{45\\ \\Omega}'), M('\\dfrac{1}{R}=\\dfrac{3}{90\\ \\Omega}+\\dfrac{2}{90\\ \\Omega}=\\dfrac{5}{90\\ \\Omega}')),
       S('Vänd på bråket för att få \\(R\\)', M('R=\\dfrac{90\\ \\Omega}{5}=18\\ \\Omega'),
         P('Ersättningsresistansen är mindre än den minsta av de två resistanserna, som den ska vara.'))],
      '18 Ω.', 'Trådarna är parallellkopplade. Vilken formel gäller då för ersättningsresistansen?', 1,
      fig_hartork(), formaga=('procedur',)),
    U('tre lampor i en lampslinga', ERS,
      '<p>Tre likadana lampor är parallellkopplade till ett batteri. Varje lampa har resistansen 12 Ω.</p>{FIG}'
      '<p>Hur stor är ersättningsresistansen för de tre lamporna?</p>',
      Num(4.0, 'Ω', 1e-6),
      [givet(['R_1=R_2=R_3=12\\ \\Omega', '\\text{parallellkopplade}'], 'ersättningsresistansen \\(R\\).'),
       S('Parallellkoppling: \\(\\dfrac{1}{R}=\\dfrac{1}{R_1}+\\dfrac{1}{R_2}+\\dfrac{1}{R_3}\\)',
         M('\\dfrac{1}{R}=\\dfrac{1}{12\\ \\Omega}+\\dfrac{1}{12\\ \\Omega}+\\dfrac{1}{12\\ \\Omega}=\\dfrac{3}{12\\ \\Omega}')),
       S('Vänd på bråket för att få \\(R\\)', M('R=\\dfrac{12\\ \\Omega}{3}=4{,}0\\ \\Omega'),
         P('Tre lika grenar ger en tredjedel av en lampas resistans.'))],
      '4,0 Ω.', 'Lägg ihop \\(\\dfrac{1}{R}\\) för de tre lamporna.', 1,
      fig_tre_lampor(), formaga=('procedur',)),
    U('en tredje resistor kopplas in', ERS,
      '<p>Två resistorer på 100 Ω är parallellkopplade. Sedan kopplas en tredje resistor på 100 Ω in parallellt med dem.</p>{FIG}'
      '<p>Hur ändras ersättningsresistansen när den tredje resistorn kopplas in?</p>',
      Alt([('Den ökar', False, 'I en seriekoppling ökar resistansen när fler resistorer kopplas in, men här blir det ytterligare en väg för strömmen.'),
           ('Den minskar', True, 'Strömmen får ytterligare en väg att gå, så det blir lättare för den att ta sig fram.'),
           ('Den är oförändrad', False, 'Den tredje grenen leder också ström, så den påverkar ersättningsresistansen.'),
           ('Den blir 300 Ω', False, '300 Ω vore ersättningsresistansen om de tre resistorerna var seriekopplade.')]),
      [S('Parallellkoppling med två resistorer: \\(\\dfrac{1}{R}=\\dfrac{1}{R_1}+\\dfrac{1}{R_2}\\)', M('\\dfrac{1}{R}=\\dfrac{2}{100\\ \\Omega}\\quad\\Rightarrow\\quad R=50\\ \\Omega')),
       S('Med en tredje resistor: \\(\\dfrac{1}{R}=\\dfrac{1}{R_1}+\\dfrac{1}{R_2}+\\dfrac{1}{R_3}\\)', M('\\dfrac{1}{R}=\\dfrac{3}{100\\ \\Omega}\\quad\\Rightarrow\\quad R\\approx33\\ \\Omega'),
         P('Varje ny gren ger strömmen ytterligare en väg, så ersättningsresistansen minskar.'))],
      'Den minskar.', 'Blir det lättare eller svårare för strömmen när den får ytterligare en väg?', 1,
      fig_tredje(), raknare=False, formaga=('begrepp',)),
    U('säkringen när två köksapparater används samtidigt', STROM,
      '<p>I ett kök sitter en vattenkokare och en brödrost i samma vägguttag. De är parallellkopplade, och båda strömmarna går genom '
      'samma säkring. Vattenkokaren drar 8,7 A och brödrosten 3,5 A.</p>{FIG}'
      '<p>Hur stor ström går genom säkringen när båda används samtidigt?</p>',
      Num(12.2, 'A', 1e-6),
      [givet(['I_1=8{,}7\\ \\text{A}\\ \\text{(vattenkokaren)}', 'I_2=3{,}5\\ \\text{A}\\ \\text{(brödrosten)}'], 'strömmen \\(I\\) genom säkringen.'),
       S(PAR_I, P('Säkringen sitter före förgreningen, så strömmarna i båda grenarna går genom den.'),
         M('I=8{,}7\\ \\text{A}+3{,}5\\ \\text{A}=12{,}2\\ \\text{A}'),
         P('Det är mer än 10 A, så säkringen löser ut.'))],
      '12,2 A.', 'Säkringen sitter före förgreningen. Vilka strömmar går genom den?', 1,
      fig_sakring(), formaga=('procedur', 'begrepp')),
    U('grenen som får störst ström', STROM,
      '<p>Tre resistorer på 10 Ω, 20 Ω och 30 Ω är parallellkopplade till ett batteri.</p>{FIG}'
      '<p>Genom vilken resistor går störst ström?</p>',
      Alt([('Genom resistorn på 10 Ω', True, 'Alla grenar har samma spänning, och minst resistans ger störst ström.'),
           ('Genom resistorn på 20 Ω', False, 'Spänningen är lika stor över alla tre. Då avgör resistansen strömmen.'),
           ('Genom resistorn på 30 Ω', False, 'Störst resistans ger minst ström när spänningen är lika stor.'),
           ('Strömmen är lika stor genom alla tre', False, 'Det gäller i en seriekoppling. Här delar strömmen upp sig olika i grenarna.')]),
      [S('Spänningen i en parallellkoppling', P('Alla grenar är kopplade direkt till batteriet, så spänningen \\(U\\) är lika stor över alla tre resistorerna.')),
       S(OHM + ' ger \\(I=\\dfrac{U}{R}\\)', P('Med samma \\(U\\) blir strömmen störst där \\(R\\) är minst, alltså i resistorn på 10 Ω.'))],
      'Genom resistorn på 10 Ω.', 'Vad är lika stort för alla tre resistorerna?', 1,
      fig_storst(), raknare=False, formaga=('begrepp',)),
    U('strömmen när en lampa skruvas ur', STROM,
      '<p>Tre lampor är parallellkopplade till ett batteri. En amperemeter sitter i huvudledningen. Sedan skruvas lampa L₃ ur.</p>{FIG}'
      '<p>Vad händer med strömmen som amperemetern visar?</p>',
      Alt([('Den ökar', False, 'L₁ och L₂ har kvar samma spänning och samma ström. Ingen gren får mer ström.'),
           ('Den minskar', True, 'Strömmen genom L₃ försvinner, men strömmarna genom L₁ och L₂ är oförändrade.'),
           ('Den är oförändrad', False, 'Strömmen i huvudledningen är summan av grenarnas strömmar, och en av dem försvinner.'),
           ('Den blir noll', False, 'L₁ och L₂ sitter i egna grenar och lyser fortfarande.')]),
      [S('Strömmen i huvudledningen: \\(I=I_1+I_2+I_3\\)', P('Före: alla tre grenarna leder ström.')),
       S('När L₃ skruvas ur', P('Grenen med L₃ bryts, så \\(I_3=0\\). L₁ och L₂ har kvar batteriets spänning, så \\(I_1\\) och \\(I_2\\) ändras inte.'),
         M('I=I_1+I_2'), P('Summan blir mindre, så amperemetern visar mindre ström.'))],
      'Den minskar.', 'Vilka grenar leder ström efteråt? Ändras strömmen i dem?', 1,
      fig_skruva_ur(), raknare=False, formaga=('begrepp',)),
    U('strömmen från batteriet till två grenar', STROM,
      '<p>Två resistorer på 3,0 Ω och 8,0 Ω är parallellkopplade till ett batteri på 12 V.</p>{FIG}'
      '<p>Hur stor ström går i huvudledningen?</p>',
      Num(5.5, 'A', 1e-6),
      [givet(['U=12\\ \\text{V}\\ \\text{över båda grenarna}', 'R_1=3{,}0\\ \\Omega', 'R_2=8{,}0\\ \\Omega'], 'strömmen \\(I\\) i huvudledningen.'),
       S(OHM + ' för varje gren: \\(I=\\dfrac{U}{R}\\)', M('I_1=\\dfrac{12\\ \\text{V}}{3{,}0\\ \\Omega}=4{,}0\\ \\text{A}'),
         M('I_2=\\dfrac{12\\ \\text{V}}{8{,}0\\ \\Omega}=1{,}5\\ \\text{A}')),
       S(PAR_I, M('I=4{,}0\\ \\text{A}+1{,}5\\ \\text{A}=5{,}5\\ \\text{A}'))],
      '5,5 A.', 'Vilken spänning ligger över varje resistor?', 2,
      fig_batteri_tva(), formaga=('procedur',)),
    U('en okänd resistor ur en ohmmeter', ERS,
      '<p>Två resistorer är parallellkopplade. R₁ har resistansen 24 Ω, och R₂ är okänd. En ohmmeter som kopplas över båda visar 16 Ω.</p>{FIG}'
      '<p>Hur stor är resistansen R₂?</p>',
      Num(48, 'Ω', 1e-6),
      [givet(['R=16\\ \\Omega\\ \\text{(ersättningsresistansen)}', 'R_1=24\\ \\Omega'], 'resistansen \\(R_2\\).'),
       S(PAR_R + ', lös ut \\(\\dfrac{1}{R_2}\\)', M('\\dfrac{1}{R_2}=\\dfrac{1}{R}-\\dfrac{1}{R_1}'),
         M('\\dfrac{1}{R_2}=\\dfrac{1}{16\\ \\Omega}-\\dfrac{1}{24\\ \\Omega}'), M('\\dfrac{1}{R_2}=\\dfrac{3}{48\\ \\Omega}-\\dfrac{2}{48\\ \\Omega}=\\dfrac{1}{48\\ \\Omega}')),
       S('Vänd på bråket för att få \\(R_2\\)', M('R_2=48\\ \\Omega'))],
      '48 Ω.', 'Ohmmetern visar ersättningsresistansen. Sätt in den och R₁ i formeln för parallellkoppling.', 2,
      fig_ohmmeter(), formaga=('procedur',)),
    U('strömmen i den ena grenen ur den andra', STROM,
      '<p>Två resistorer på 30 Ω och 5,0 Ω är parallellkopplade till ett batteri. Strömmen genom resistorn på 30 Ω är 0,30 A.</p>{FIG}'
      '<p>Hur stor ström går genom resistorn på 5,0 Ω?</p>',
      Num(1.8, 'A', 1e-6),
      [givet(['R_1=30\\ \\Omega,\\ I_1=0{,}30\\ \\text{A}', 'R_2=5{,}0\\ \\Omega'], 'strömmen \\(I_2\\).'),
       S(OHM + ' för grenen med 30 Ω', M('U=30\\ \\Omega\\cdot0{,}30\\ \\text{A}=9{,}0\\ \\text{V}'),
         P('Grenarna är parallellkopplade, så spänningen över resistorn på 5,0 Ω är också 9,0 V.')),
       S(OHM + ' för grenen med 5,0 Ω: \\(I=\\dfrac{U}{R}\\)', M('I_2=\\dfrac{9{,}0\\ \\text{V}}{5{,}0\\ \\Omega}=1{,}8\\ \\text{A}'))],
      '1,8 A.', 'Räkna först ut spänningen över resistorn på 30 Ω. Vilken spänning har den andra grenen?', 2,
      fig_grenstrom(), formaga=('procedur', 'begrepp')),
    ]


UPPG = uppgifter()
