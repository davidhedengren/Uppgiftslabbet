r"""Kvalitetslyft fas 5, Ma2c: yttervinkelsatsen, andra delen 3.181–3.355 (17 uppgifter, 2026-12-22).

Förut:
- Facit saknade rubriker eller hade rubriker utan matematik, till exempel ”Yttervinkelsatsen”, ”Lös ekvationen” och
  ”Kontrollera”.
- Det fanns gathered-, aligned- och ⇒-kedjor och rader med \qquad.
- Uppgifterna utan figur hade ingen bild.

Nu:
- Satsen står i rubriken med uppgiftens vinklar, till exempel ”Yttervinkelsatsen: \(x=\angle D+\angle E\)”.
- Varje räkning står på en egen rad.
- Prövningen heter ”Pröva: …” och säger vad som prövas.
- 3.182 löses som förut med pq-formeln. Raderna är delade, och den förkastade roten motiveras med vinkeln
  \(2\cdot(-5)+10=0\).
- Uppgifterna utan figur får `fig_yttervinkel` i facit.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-yttervinkelsatsen-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_yttervinkel  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'yttervinkelsatsen'


def u_3_181(g):
    a = [li(r'Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)', mt(r'4x+10=(2x+15)+(x+25)'),
            mt(r'4x+10=3x+40')),
         li(r'Ta bort \(3x+10\) från båda leden', mt(r'x=30'))]
    b = [li(r'Sätt in \(x=30\) i \(4x+10\)', mt(r'4\cdot30+10=130')),
         li(r'Pröva: \(\angle A+\angle B=130^\circ\)', mt(r'\angle A=2\cdot30+15=75^\circ'),
            mt(r'\angle B=30+25=55^\circ'), mt(r'75^\circ+55^\circ=130^\circ'))]
    return delf(g, (a, r'\(x=30\)'), (b, r'\(130^\circ\)'))


def u_3_182(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)', mt(r'x^2-10=(x+20)+(2x+10)'),
            mt(r'x^2-10=3x+30')),
         li(r'Samla allt i vänsterledet: \(x^2+px+q=0\)', mt(r'x^2-3x-40=0'),
            p(r'Här är \(p=-3\) och \(q=-40\).')),
         li(r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
            mt(r'x=1{,}5\pm\sqrt{1{,}5^2+40}'), mt(r'x=1{,}5\pm\sqrt{42{,}25}'), mt(r'x=1{,}5\pm6{,}5'),
            mt(r'x_1=8\text{ eller }x_2=-5')),
         li(r'\(x=-5\) ger vinkeln \(0^\circ\) vid \(B\)', mt(r'2\cdot(-5)+10=0'),
            p(r'En vinkel i en triangel kan inte vara \(0^\circ\), så \(x=8\).')),
         li(r'Sätt in \(x=8\)', mt(r'\angle A=8+20=28^\circ'), mt(r'\angle B=2\cdot8+10=26^\circ'),
            mt(r'\text{yttervinkeln}=8^2-10=54^\circ')),
         li(r'Sidovinklar: \(\angle C=180^\circ-54^\circ\)', mt(r'\angle C=126^\circ'),
            p(r'Vinkeln vid \(C\) är större än \(90^\circ\), så triangeln är trubbig som det står i uppgiften.')),
         li(r'Pröva vinkelsumman', mt(r'28^\circ+26^\circ+126^\circ=180^\circ'))],
        r'\(\angle A=28^\circ\), \(\angle B=26^\circ\) och \(\angle C=126^\circ\).')


def u_3_197(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)', mt(r'5x+20=(2x+15)+(x+35)'),
            mt(r'5x+20=3x+50'), mt(r'2x=30'), mt(r'x=15')),
         li(r'Vinklarna vid \(A\) och \(B\)', mt(r'\angle A=2\cdot15+15=45^\circ'), mt(r'\angle B=15+35=50^\circ')),
         li(r'Sidovinklar: \(\angle C=180^\circ-\text{yttervinkeln}\)', mt(r'\text{yttervinkeln}=5\cdot15+20=95^\circ'),
            mt(r'\angle C=180^\circ-95^\circ=85^\circ'))],
        r'\(x=15\). Vinklarna är \(45^\circ\), \(50^\circ\) och \(85^\circ\).',
        ledtrad=r'Använd yttervinkelsatsen för att bestämma \(x\). Beräkna därefter de tre inre vinklarna.')


def u_3_198(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(x=\angle D+\angle E\)',
            p(r'Vinklarna vid \(D\) och \(E\) ligger inte intill yttervinkeln vid \(F\).'),
            mt(r'x=40^\circ+70^\circ'), mt(r'x=110^\circ')),
         li(r'Pröva med vinkelsumman: \(\angle F=70^\circ\)', mt(r'\angle F=180^\circ-40^\circ-70^\circ=70^\circ'),
            mt(r'180^\circ-70^\circ=110^\circ'))],
        r'\(x=110^\circ\)')


def u_3_270(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(125^\circ=48^\circ+v\)',
            fig_yttervinkel('48°', 'v', '125°', label='Triangel med yttervinkeln 125 grader och de motstående inre '
                                                      'vinklarna 48 grader och v')),
         li(r'Ta bort \(48^\circ\) från båda leden', mt(r'v=125^\circ-48^\circ'), mt(r'v=77^\circ'))],
        '77°.')


def u_3_271(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(U\) är \(\angle S+\angle T\)', mt(r'61^\circ+x=138^\circ')),
         li(r'Lös ut \(x\)', mt(r'x=138^\circ-61^\circ'), mt(r'x=77^\circ'))],
        r'\(x=77^\circ\)')


def u_3_272(g):
    return enkel(
        [li(r'Den inre vinkeln vid \(C\) ligger intill yttervinkeln',
            fig_yttervinkel('∠A', '∠B', 'y', '∠C', label='Triangel ABC där sidan BC är förlängd förbi C. Yttervinkeln '
                                                         'y ligger intill vinkeln C')),
         li(r'De motstående är \(\angle A\) och \(\angle B\)', p('De ligger inte intill yttervinkeln.'))],
        r'\(\angle A\) och \(\angle B\).')


def u_3_273(g):
    return enkel(
        [li(r'Sidovinklar: \(y=180^\circ-81^\circ\)',
            fig_yttervinkel('35°', '64°', 'y', '81°', label='Triangel med vinklarna 35, 64 och 81 grader och '
                                                            'yttervinkeln y intill vinkeln 81 grader'),
            mt(r'y=99^\circ')),
         li(r'Pröva med yttervinkelsatsen: \(y=35^\circ+64^\circ\)', mt(r'35^\circ+64^\circ=99^\circ'))],
        '99°.')


def u_3_274(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(\angle A+\angle B=124^\circ\)',
            p(r'De lika stora vinklarna vid \(A\) och \(B\) är båda \(x\).'), mt(r'x+x=124^\circ')),
         li(r'Lös ekvationen \(2x=124^\circ\)', mt(r'x=62^\circ'))],
        r'\(x=62^\circ\)',
        ledtrad=r'Kalla de två lika stora vinklarna \(x\). Vad är summan av de motstående inre vinklarna?')


def u_3_275(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(\angle A+\angle B=150^\circ\)',
            p(r'Den mindre vinkeln är \(x\) och den större \(2x\).'), mt(r'x+2x=150^\circ'), mt(r'3x=150^\circ'),
            mt(r'x=50^\circ')),
         li(r'Pröva vinkelsumman', mt(r'\angle B=2\cdot50^\circ=100^\circ'), mt(r'\angle C=180^\circ-150^\circ=30^\circ'),
            mt(r'50^\circ+100^\circ+30^\circ=180^\circ'))],
        r'\(x=50^\circ\)')


def u_3_276(g):
    return enkel(
        [li(r'Yttervinkeln \(y\) och den inre vinkeln \(v\) är sidovinklar: \(y+v=180^\circ\)',
            fig_yttervinkel('u', 'w', 'y', 'v', label='Triangel med de inre vinklarna u, w och v och yttervinkeln y '
                                                      'intill v')),
         li(r'Vinkelsumman i triangeln: \(u+w+v=180^\circ\)',
            p(r'Båda summorna är \(180^\circ\).'), mt(r'y+v=u+w+v')),
         li(r'Ta bort \(v\) från båda leden', mt(r'y=u+w'))],
        'En yttervinkel är summan av de två motstående inre vinklarna.')


def u_3_292(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(125^\circ=55^\circ+v\)',
            fig_yttervinkel('55°', 'v', '125°', label='Triangel med yttervinkeln 125 grader och de motstående inre '
                                                      'vinklarna 55 grader och v')),
         li(r'Ta bort \(55^\circ\) från båda leden', mt(r'v=125^\circ-55^\circ'), mt(r'v=70^\circ'))],
        r'\(70^\circ\)')


def u_3_306(g):
    return enkel(
        [li(r'\(x\) ligger mellan \(GI\) och förlängningen av \(HI\): en yttervinkel vid \(I\)'),
         li(r'Yttervinkelsatsen: \(x=\angle G+\angle H\)', mt(r'x=42^\circ+63^\circ'), mt(r'x=105^\circ'))],
        r'\(x=105^\circ\)')


def u_3_322(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(B\) är \(\angle A+\angle C\)',
            p('Vinklarna vid A och C ligger inte intill yttervinkeln.'), mt(r'120^\circ=45^\circ+x')),
         li(r'Lös ut vinkeln \(x\) vid \(C\)', mt(r'x=120^\circ-45^\circ'), mt(r'x=75^\circ'))],
        'Vinkeln vid C är 75°.',
        ledtrad=r'Yttervinkeln vid \(B\) är summan av vinklarna vid \(A\) och \(C\).')


def u_3_330(g):
    return enkel(
        [li(r'Yttervinkelsatsen ger svaret i ett steg: \(x=\angle A+\angle B\)', mt(r'x=42^\circ+58^\circ'),
            mt(r'x=100^\circ')),
         li(r'Jämför med Felix: \(180^\circ-80^\circ=100^\circ\)',
            p('Yttervinkelsatsen gör Felix två steg på en gång: först den tredje vinkeln och sedan sidovinkeln.'))],
        r'\(x=100^\circ\)')


def u_3_346(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(120^\circ=50^\circ+v\)',
            fig_yttervinkel('50°', 'v', '120°', label='Triangel med yttervinkeln 120 grader och de motstående inre '
                                                      'vinklarna 50 grader och v')),
         li(r'Ta bort \(50^\circ\) från båda leden', mt(r'v=120^\circ-50^\circ'), mt(r'v=70^\circ'))],
        r'\(70^\circ\)')


def u_3_355(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(132^\circ=57^\circ+v\)',
            fig_yttervinkel('57°', 'v', '132°', label='Triangel med yttervinkeln 132 grader och de motstående inre '
                                                      'vinklarna 57 grader och v')),
         li(r'Ta bort \(57^\circ\) från båda leden', mt(r'v=132^\circ-57^\circ'), mt(r'v=75^\circ'))],
        '75°')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
