"""Ma4, Eulers formel. Åtta uppgifter på träningsnivå 1–2 (2026-12-05).

Området hade mest ”Skriv \\(e^{i\\pi/3}\\) på formen \\(a+bi\\)”. Här: läsa av \\(r\\) och \\(v\\) i en figur, division i
exponentiell form, en robotarm som vrids, ett argument utanför \\(0\\le v&lt;2\\pi\\), vilket tal som ligger på
enhetscirkeln (flerval), en summa som måste skrivas på formen \\(a+bi\\), minsta \\(n\\) så att \\(z^n=-1\\) och
minutvisaren på en klocka.
"""
import cmath
import math

from .figurer import BLA, INK, ROD, kant, text
from .hjalp import Alt, Flera, M, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_komplexa_ortslinjer import plan, prick

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 5, ['2c'], 'eulers_formel'
IDPREFIX = 4  # området ligger i kapitel 5 men har id:n 4.x
EUL = 'Eulers formel'
PLAN = 'Exponentiell form i talplanet'
EULER = 'Eulers formel: \\(e^{iv}=\\cos v+i\\sin v\\)'
KG_EX = 'Svara exakt på formen a + bi. Skriv sqrt(3) för √3.'

# ------------------------------------------------------------------ kontroller
PI = math.pi
z1 = 2 * cmath.exp(1j * 3 * PI / 4)
nara(abs(z1), 2)
nara(cmath.phase(z1), 3 * PI / 4)
nara(abs(6 * cmath.exp(1j * 5 * PI / 6) / (2 * cmath.exp(1j * PI / 3)) - 3j), 0)
nara(abs(4 * cmath.exp(1j * PI / 3) - (2 + 2 * math.sqrt(3) * 1j)), 0)
nara(abs(cmath.exp(1j * 13 * PI / 6) - cmath.exp(1j * PI / 6)), 0)
nara(abs(cmath.exp(5j)), 1)
nara(abs(cmath.exp(1j * PI / 2) + cmath.exp(1j * PI) - (-1 + 1j)), 0)
assert min(n for n in range(1, 20) if abs(cmath.exp(1j * PI / 4) ** n + 1) < 1e-9) == 4
KLOCKA = 10 * cmath.exp(1j * (PI / 2 - PI * 20 / 30))
nara(abs(KLOCKA - (5 * math.sqrt(3) - 5j)), 0)


# ------------------------------------------------------------------ figurer
def _fig_avlas():
    def extra(X, Y):
        x, y = 2 * math.cos(3 * PI / 4), 2 * math.sin(3 * PI / 4)
        bage = ' '.join(f'{X(0.6 * math.cos(t)):.1f},{Y(0.6 * math.sin(t)):.1f}' for t in [3 * PI / 4 * k / 40 for k in range(41)])
        cirkel = ' '.join(f'{X(2 * math.cos(t)):.1f},{Y(2 * math.sin(t)):.1f}' for t in [2 * PI * k / 120 for k in range(121)])
        return (f'<polyline points="{cirkel}" fill="none" stroke="#9fb6d3" stroke-width="1.4" stroke-dasharray="5 4"/>'
                f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(x):.1f}" y2="{Y(y):.1f}" stroke="{BLA}" stroke-width="2.4"/>'
                f'<polyline points="{bage}" fill="none" stroke="{ROD}" stroke-width="2"/>'
                + text(X(0.62), Y(0.72), '3π/4', 14, 'start', ROD, True)
                + text(X(-0.55), Y(0.95) - 10, '2', 15, 'end', BLA, True)
                + prick(X, Y, x, y, 'z', -10, -8, BLA, 'end'))
    return plan(-3, 3, -3, 3, extra, 'Talet z i det komplexa talplanet. Sträckan från origo till z har längden 2, och vinkeln från den '
                'positiva reella axeln till sträckan är 3π/4, markerad med en båge. Streckad cirkel med radien 2.', w=320)


def fig_avlas():
    # Vit kant: kurvan eller linjen går genom etiketterna (kvalitetsrapporten 2026-12-15).
    return kant(_fig_avlas(), ['−2i', '2i'])


def fig_robot():
    def extra(X, Y):
        x, y = 4 * math.cos(PI / 3), 4 * math.sin(PI / 3)
        bage = ' '.join(f'{X(1.3 * math.cos(t)):.1f},{Y(1.3 * math.sin(t)):.1f}' for t in [PI / 3 * k / 30 for k in range(31)])
        return (f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(4):.1f}" y2="{Y(0):.1f}" stroke="{BLA}" stroke-width="5" stroke-linecap="round"/>'
                f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(x):.1f}" y2="{Y(y):.1f}" stroke="{BLA}" stroke-width="3" stroke-dasharray="7 5"/>'
                f'<polyline points="{bage}" fill="none" stroke="{ROD}" stroke-width="2"/>'
                + text(X(1.45), Y(0.55), 'π/3', 14, 'start', ROD, True)
                + prick(X, Y, 4, 0, 'före', 0, -12, INK, 'middle') + prick(X, Y, x, y, 'efter', 10, 0, INK))
    return plan(-1, 5, -1, 5, extra, 'Robotarmen ligger längs den positiva reella axeln från origo till 4. En streckad arm visar läget '
                'efter att armen vridits vinkeln π/3 moturs kring origo.', w=300)


def fig_klocka():
    def extra(X, Y):
        s = f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(10) - X(0):.1f}" fill="none" stroke="{INK}" stroke-width="2"/>'
        for k in range(12):
            a = PI / 2 - k * PI / 6
            s += f'<line x1="{X(9.2 * math.cos(a)):.1f}" y1="{Y(9.2 * math.sin(a)):.1f}" x2="{X(10 * math.cos(a)):.1f}" y2="{Y(10 * math.sin(a)):.1f}" stroke="{INK}" stroke-width="2"/>'
            x, y = 8.0 * math.cos(a), 8.0 * math.sin(a)
            if k % 3 == 0:  # siffrorna på axlarna flyttas åt sidan
                x, y = x + (1.1 if k in (0, 6) else 0), y + (1.1 if k in (3, 9) else 0)
            s += text(X(x), Y(y) + 5, str(k or 12), 13, 'middle', '#4a5b6a', True)
        return s + (f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(0):.1f}" y2="{Y(10):.1f}" stroke="{ROD}" stroke-width="4" stroke-linecap="round"/>'
                    + text(X(-0.7), Y(10.9), 't = 0', 13, 'end', ROD, True))
    return plan(-12, 12, -12, 12, extra, 'En urtavla med medelpunkt i origo och radien 10 cm, med siffrorna 1–12. Siffran 12 ligger vid '
                'den positiva imaginära axeln och 3 vid den positiva reella axeln. Minutvisaren, ritad i rött, pekar rakt upp mot 12 vid t = 0.',
                xt=[(-5, '−5'), (5, '5')], yt=[(-5, '−5i'), (5, '5i')], w=320)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('läs av r och v i figuren', PLAN,
      '<p>Figuren visar talet \\(z\\) i det komplexa talplanet.</p>{FIG}<p>Skriv \\(z\\) på formen \\(re^{iv}\\).</p>',
      Flera([Num(2), Expr('3*pi/4')], ['r', 'v']),
      [S('Exponentiell form: \\(z=re^{iv}\\), där \\(r=|z|\\) och \\(v=\\arg z\\)',
         P('\\(r\\) är avståndet från origo och \\(v\\) är vinkeln från den positiva reella axeln, moturs.')),
       S('Läs av i figuren', M('r=2,\\qquad v=\\frac{3\\pi}{4}')),
       S('Skriv talet', M('z=2e^{i3\\pi/4}'),
         P('Kontroll: \\(z\\) ligger i andra kvadranten, där \\(\\frac\\pi2&lt;v&lt;\\pi\\).'))],
      '\\(z=2e^{i3\\pi/4}\\).', 'Vad betyder \\(r\\) och \\(v\\) i figuren?', 1,
      fig_avlas(), raknare=False, formaga=('begrepp',), kg='Skriv pi för π.'),
    U('division i exponentiell form', EUL,
      '<p>Beräkna \\(\\dfrac{6e^{i5\\pi/6}}{2e^{i\\pi/3}}\\) och skriv svaret på formen \\(a+bi\\).</p>',
      Expr('3*i'),
      [S('Division i exponentiell form: \\(\\dfrac{r_1e^{iv_1}}{r_2e^{iv_2}}=\\dfrac{r_1}{r_2}e^{i(v_1-v_2)}\\)',
         M('\\frac62=3,\\qquad \\frac{5\\pi}6-\\frac\\pi3=\\frac{5\\pi}6-\\frac{2\\pi}6=\\frac\\pi2'), M('\\frac{6e^{i5\\pi/6}}{2e^{i\\pi/3}}=3e^{i\\pi/2}')),
       S(EULER, M('3e^{i\\pi/2}=3\\left(\\cos\\frac\\pi2+i\\sin\\frac\\pi2\\right)'), M('=3(0+i)=3i'))],
      'Kvoten är \\(3i\\).', 'Dela absolutbeloppen och subtrahera argumenten.', 2,
      None, raknare=False, formaga=('procedur',), kg='Skriv i för den imaginära enheten.'),
    U('robotarm som vrids', PLAN,
      '<p>En robotarm är 4 dm lång och fäst i origo. Spetsen ligger i punkten \\(4\\) på den reella axeln. '
      'Armen vrids vinkeln \\(\\frac\\pi3\\) moturs, vilket motsvarar multiplikation med \\(e^{i\\pi/3}\\).</p>{FIG}'
      '<p>Var hamnar spetsen? Skriv svaret på formen \\(a+bi\\).</p>',
      Expr('2+2*sqrt(3)*i'),
      [S('Vridning moturs med vinkeln \\(v\\): multiplicera med \\(e^{iv}\\)', M('z=4\\cdot e^{i\\pi/3}')),
       S(EULER, M('e^{i\\pi/3}=\\cos\\frac\\pi3+i\\sin\\frac\\pi3=\\frac12+\\frac{\\sqrt3}2\\,i')),
       S('Multiplicera med 4', M('z=4\\left(\\frac12+\\frac{\\sqrt3}2\\,i\\right)=2+2\\sqrt3\\,i'),
         P('Kontroll: \\(|z|=\\sqrt{2^2+(2\\sqrt3)^2}=\\sqrt{16}=4\\). Armen har samma längd.'))],
      'Spetsen hamnar i \\(2+2\\sqrt3\\,i\\).', 'Beräkna \\(4e^{i\\pi/3}\\) med Eulers formel.', 2,
      fig_robot(), raknare=False, formaga=('procedur', 'modellering'), kg=KG_EX),
    U('argument utanför ett varv', EUL,
      '<p>Talet \\(e^{i13\\pi/6}\\) kan också skrivas \\(e^{iv}\\) med \\(0\\le v&lt;2\\pi\\).</p><p>Bestäm \\(v\\).</p>',
      Expr('pi/6'),
      [S('Ett helt varv ändrar inte talet: \\(e^{i(v+2\\pi)}=e^{iv}\\)', P('Dra bort hela varv, \\(2\\pi=\\frac{12\\pi}6\\).')),
       S('Dra bort ett varv', M('\\frac{13\\pi}6-\\frac{12\\pi}6=\\frac\\pi6')),
       S('Kontroll', P('\\(\\frac\\pi6\\) ligger i intervallet \\(0\\le v&lt;2\\pi\\), så \\(v=\\frac\\pi6\\).'))],
      '\\(v=\\frac\\pi6\\).', 'Hur många hela varv ryms i \\(\\frac{13\\pi}6\\)?', 1,
      None, raknare=False, formaga=('begrepp',), kg='Skriv pi för π.'),
    U('vilket tal som ligger på enhetscirkeln', PLAN,
      '<p>Vilket av talen ligger på enhetscirkeln i det komplexa talplanet?</p>',
      Alt([('\\(e^{5i}\\)', True, '\\(|e^{iv}|=1\\) för alla reella \\(v\\), även när \\(v=5\\) radianer.'),
           ('\\(1+i\\)', False, '\\(|1+i|=\\sqrt{1^2+1^2}=\\sqrt2\\), som är större än 1.'),
           ('\\(2e^{i\\pi/4}\\)', False, 'Absolutbeloppet är 2, så talet ligger på cirkeln med radien 2.'),
           ('\\(\\frac12+\\frac12\\,i\\)', False, 'Absolutbeloppet är \\(\\sqrt{\\frac14+\\frac14}=\\frac{1}{\\sqrt2}\\), som är mindre än 1.')]),
      [S('Enhetscirkeln: alla tal med \\(|z|=1\\)', P('Talet \\(re^{iv}\\) har absolutbeloppet \\(r\\).')),
       S(EULER, M('|e^{iv}|=\\sqrt{\\cos^2v+\\sin^2v}=1'), P('Det gäller för alla reella \\(v\\), så \\(e^{5i}\\) ligger på enhetscirkeln.')),
       S('Jämför med de andra', M('|1+i|=\\sqrt2,\\qquad |2e^{i\\pi/4}|=2'), M('\\left|\\tfrac12+\\tfrac12\\,i\\right|=\\tfrac{1}{\\sqrt2}'))],
      '\\(e^{5i}\\) ligger på enhetscirkeln.', 'Vilket absolutbelopp har talen på enhetscirkeln?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('summa av två tal i exponentiell form', EUL,
      '<p>Beräkna \\(e^{i\\pi/2}+e^{i\\pi}\\) och skriv svaret på formen \\(a+bi\\).</p>',
      Expr('-1+i'),
      [S(EULER, M('e^{i\\pi/2}=\\cos\\frac\\pi2+i\\sin\\frac\\pi2=i'), M('e^{i\\pi}=\\cos\\pi+i\\sin\\pi=-1')),
       S('Addera realdelar och imaginärdelar för sig', M('i+(-1)=-1+i'),
         P('Vid addition går det inte att lägga ihop argumenten. Det gäller bara vid multiplikation.'))],
      '\\(e^{i\\pi/2}+e^{i\\pi}=-1+i\\).', 'Skriv om varje term till formen \\(a+bi\\) först.', 1,
      None, raknare=False, formaga=('procedur', 'begrepp'), kg='Skriv i för den imaginära enheten.'),
    U('minsta n så att z^n = −1', EUL,
      '<p>Talet är \\(z=e^{i\\pi/4}\\).</p><p>Vilket är det minsta positiva heltalet \\(n\\) som ger \\(z^n=-1\\)?</p>',
      Num(4),
      [S('Potens i exponentiell form: \\((e^{iv})^n=e^{inv}\\)', M('z^n=e^{in\\pi/4}')),
       S('Talet \\(-1\\) har argumentet \\(\\pi\\)', M('-1=e^{i\\pi}'), M('\\frac{n\\pi}4=\\pi\\ \\Rightarrow\\ n=4')),
       S('Kontroll', M('z^4=e^{i\\pi}=\\cos\\pi+i\\sin\\pi=-1'),
         P('För \\(n=1, 2, 3\\) är argumentet \\(\\frac\\pi4, \\frac\\pi2, \\frac{3\\pi}4\\), och inget av dem ger \\(-1\\).'))],
      '\\(n=4\\).', 'Vilket argument har talet \\(-1\\)?', 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('minutvisaren på en klocka', PLAN,
      '<p>En klocka ritas i det komplexa talplanet med medelpunkten i origo. Minutvisaren är 10 cm lång, och spetsens läge \\(t\\) minuter '
      'efter hel timme är</p><p>\\[z(t)=10e^{i\\left(\\frac\\pi2-\\frac{\\pi t}{30}\\right)}.\\]</p>{FIG}'
      '<p>Var är spetsen efter 20 minuter? Skriv svaret på formen \\(a+bi\\).</p>',
      Expr('5*sqrt(3)-5*i'),
      [S('Sätt in \\(t=20\\) i argumentet', M('\\frac\\pi2-\\frac{20\\pi}{30}=\\frac{3\\pi}6-\\frac{4\\pi}6=-\\frac\\pi6')),
       S(EULER, M('z(20)=10\\left(\\cos\\left(-\\tfrac\\pi6\\right)+i\\sin\\left(-\\tfrac\\pi6\\right)\\right)'),
         M('=10\\left(\\frac{\\sqrt3}2-\\frac12\\,i\\right)=5\\sqrt3-5i')),
       S('Kontroll med klockan', P('Efter 20 minuter pekar visaren på 4, alltså \\(30^\\circ\\) under den positiva reella axeln. '
                                  'Realdelen är positiv och imaginärdelen negativ.'))],
      'Spetsen är i \\(5\\sqrt3-5i\\).', 'Räkna först ut argumentet för \\(t=20\\).', 2,
      fig_klocka(), raknare=False, formaga=('procedur', 'modellering'), kg=KG_EX),
]
