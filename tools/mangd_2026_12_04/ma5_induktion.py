"""Ma5, Induktionsbevis. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: handskakningar när en person till kommer (antal och algebran i steget), kubtorn där ett lager läggs till,
kontroll av en summaformel för n = 3, golv som täcks med L-formade brickor, Hanois torn, konstanten i delbarhetssteget
för \\(6^n-1\\) och ett påstående där steget fungerar men basfallet inte gör det.
"""
import math

from .figurer import BLA, GRON, INK, ROD, linje, svg, text
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgiftermatf1.js', 2, None, 'induktionsbevis'
DEL = 'Delar av induktionsbevis'
BEV = 'Matematiska induktionsbevis'

H = lambda n: n * (n - 1) // 2  # noqa: E731
assert H(11) - H(10) == 10
assert sum(k * (k + 1) for k in range(1, 4)) == 20 == 3 * 4 * 5 // 3
assert (4 ** 3 - 1) // 3 == 21
T = [1]
for _ in range(4):
    T.append(2 * T[-1] + 1)
assert T[4] == 31 == 2 ** 5 - 1
assert all((6 ** (k + 1) - 1) - 6 * (6 ** k - 1) == 5 for k in range(1, 8))
assert all((n * n + n + 1) % 2 == 1 for n in range(1, 50))


# ------------------------------------------------------------------ figurer
def fig_hand():
    c, r = (180, 112), 78
    pts = [(c[0] + r * math.cos(2 * math.pi * i / 10 + 0.3), c[1] + r * math.sin(2 * math.pi * i / 10 + 0.3)) for i in range(10)]
    ny = (365, 112)
    inre = ''.join(linje(p, ny, ROD, 1.4) for p in pts)
    inre += ''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="9" fill="#c9d3dc" stroke="{INK}"/>' for p in pts)
    inre += f'<circle cx="{ny[0]}" cy="{ny[1]}" r="11" fill="{ROD}"/>' + text(ny[0], ny[1] + 32, 'ny', 14, fill=ROD, bold=True)
    return svg(410, 225, 'Tio personer står i en ring. En elfte person kommer till och skakar hand med var och en av dem.', inre)


def fig_torn():
    k = 26
    x0, y0 = 70, 40
    inre = ''
    for n in range(1, 4):
        y = y0 + (n - 1) * (k + 14)
        x = x0 + (3 - n) * k / 2
        for i in range(n):
            inre += f'<rect x="{x + i * k:.1f}" y="{y}" width="{k}" height="{k}" fill="#dbe9f7" stroke="{BLA}" stroke-width="2"/>'
        inre += text(x0 + 3 * k + 30, y + k / 2 + 5, f'lager {n}: {n} · {n} = {n * n} ' + ('kub' if n == 1 else 'kuber'), 15, 'start')
    inre += text(x0 + 1.5 * k, y0 + 3 * (k + 14) + 18, '⋮', 18)
    return svg(410, 190, 'Ett torn av kuber sett framifrån. Lager 1 har 1 kub, lager 2 har 4 kuber och lager 3 har 9 kuber.', inre)


def fig_lbrickor():
    k = 34
    x0, y0 = 40, 22
    L = [[(0, 1), (1, 0), (1, 1)], [(1, 2), (2, 1), (2, 2)], [(0, 2), (0, 3), (1, 3)], [(2, 0), (3, 0), (3, 1)], [(2, 3), (3, 2), (3, 3)]]
    farg = ['#f6d9a8', '#cfe3c4', '#d6e4f5', '#f1cfd0', '#e3d7f0']
    inre = f'<rect x="{x0}" y="{y0}" width="{k}" height="{k}" fill="{INK}"/>'
    for f, bricka in zip(farg, L):
        for r, c in bricka:
            inre += f'<rect x="{x0 + c * k}" y="{y0 + r * k}" width="{k}" height="{k}" fill="{f}" stroke="#9aa9b6" stroke-width="0.8"/>'
        # tjock kontur runt brickan: rita gränser mot rutor utanför brickan
        for r, c in bricka:
            for dr, dc, a, b in ((-1, 0, (0, 0), (1, 0)), (1, 0, (0, 1), (1, 1)), (0, -1, (0, 0), (0, 1)), (0, 1, (1, 0), (1, 1))):
                if (r + dr, c + dc) not in bricka:
                    inre += linje((x0 + (c + a[0]) * k, y0 + (r + a[1]) * k), (x0 + (c + b[0]) * k, y0 + (r + b[1]) * k), INK, 2.4)
    inre += text(x0 + 4 * k + 24, y0 + 2 * k - 6, '4 × 4-golv', 15, 'start') + text(x0 + 4 * k + 24, y0 + 2 * k + 16, '5 brickor', 15, 'start')
    return svg(330, 4 * k + 46, 'Ett golv med 4 gånger 4 rutor där hörnrutan är borttagen. Resten täcks av fem L-formade brickor med tre rutor var.', inre)


def fig_hanoi():
    bas = 170
    inre = linje((30, bas), (390, bas), INK, 4)
    for i, x in enumerate((90, 210, 330)):
        inre += linje((x, bas), (x, 60), '#8a6a3c', 6) + text(x, bas + 24, 'ABC'[i], 16, bold=True)
    for j, b in enumerate((100, 82, 64, 46, 28)):
        inre += f'<rect x="{90 - b / 2}" y="{bas - 16 * (j + 1)}" width="{b}" height="14" rx="5" fill="{["#2f6fca", "#3f8fd0", "#58a7d8", "#7cbfe0", "#a6d6ea"][j]}" stroke="{INK}"/>'
    return svg(420, 205, 'Hanois torn med fem skivor på pinne A och två tomma pinnar B och C.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('nya handskakningar när en person kommer', DEL,
      '<p>På ett möte skakar alla hand med alla andra en gång. Med \\(n\\) personer blir det \\(H(n)=\\dfrac{n(n-1)}{2}\\) '
      'handskakningar. Tio personer har redan skakat hand när en elfte person kommer.</p>{FIG}'
      '<p>Hur många nya handskakningar blir det?</p>',
      Num(10),
      [S('Den nya personen skakar hand med alla som redan är där', P('Det står tio personer i ringen, så det blir tio nya handskakningar.')),
       S('Kontroll med formeln: \\(H(11)-H(10)\\)', M('\\frac{11\\cdot10}{2}-\\frac{10\\cdot9}{2}=55-45=10'),
         P('Det är just detta som används i induktionssteget: \\(H(k+1)=H(k)+k\\).'))],
      'Tio nya handskakningar.', 'Vilka skakar den nya personen hand med?', 1,
      fig_hand(), raknare=False, formaga=('begrepp',), kg='Svara med ett heltal.'),
    U('algebran i handskakningssteget', DEL,
      '<p>Formeln \\(H(n)=\\dfrac{n(n-1)}{2}\\) för antalet handskakningar ska visas med induktion. I steget antar man att '
      '\\(H(k)=\\dfrac{k(k-1)}{2}\\). När person nummer \\(k+1\\) kommer blir det \\(k\\) nya handskakningar.</p>'
      '<p>Vilket uttryck är \\(\\dfrac{k(k-1)}{2}+k\\) lika med?</p>',
      Alt([('\\(\\dfrac{(k+1)k}{2}\\)', True, 'Det är formeln med \\(n=k+1\\), så steget är klart.'),
           ('\\(\\dfrac{k(k-1)+k}{2}\\)', False, 'Termen \\(k\\) måste också skrivas med nämnaren 2, alltså som \\(\\dfrac{2k}{2}\\).'),
           ('\\(\\dfrac{(k+1)(k+2)}{2}\\)', False, 'Det är formeln för \\(1+2+\\cdots+(k+1)\\). Pröva med \\(k=2\\): det ska bli 3, inte 6.'),
           ('\\(\\dfrac{k^2+1}{2}\\)', False, 'Pröva med \\(k=2\\): \\(H(3)=3\\), men uttrycket ger \\(\\dfrac52\\).')]),
      [S('Skriv \\(k\\) med nämnaren 2', M('\\frac{k(k-1)}{2}+k=\\frac{k(k-1)}{2}+\\frac{2k}{2}'), M('=\\frac{k^2-k+2k}{2}')),
       S('Förenkla och bryt ut \\(k\\)', M('\\frac{k^2+k}{2}=\\frac{k(k+1)}{2}=\\frac{(k+1)k}{2}'),
         P('Det är \\(H(k+1)=\\dfrac{(k+1)\\big((k+1)-1\\big)}{2}\\), så formeln gäller också för \\(n=k+1\\).'))],
      '\\(\\dfrac{(k+1)k}{2}\\)', 'Gör liknämnigt och förenkla täljaren. Jämför med formeln där \\(n=k+1\\).', 2,
      raknare=False, formaga=('procedur',)),
    U('kuber som läggs till i ett torn', DEL,
      '<p>Ett torn byggs av kuber. Lager nummer \\(n\\), räknat uppifrån, är en kvadrat med \\(n\\cdot n\\) kuber.</p>{FIG}'
      '<p>Tornet har \\(k\\) lager och byggs ut med ett lager till under de andra. Hur många kuber läggs till?</p>',
      Alt([('\\((k+1)^2\\)', True, 'Det nya lagret är lager nummer \\(k+1\\), en kvadrat med \\(k+1\\) kuber i varje led.'),
           ('\\(k^2\\)', False, 'Det är antalet kuber i det understa lagret innan tornet byggs ut.'),
           ('\\(k^2+1\\)', False, 'Pröva med \\(k=2\\): lager 3 har 9 kuber, men \\(k^2+1=5\\).'),
           ('\\(2k+1\\)', False, 'Det är skillnaden mellan två lager, \\((k+1)^2-k^2\\), inte antalet kuber i det nya lagret.')]),
      [S('Det nya lagret har nummer \\(k+1\\)', P('Lager nummer \\(n\\) har \\(n^2\\) kuber. Med \\(n=k+1\\) blir det \\((k+1)^2\\).')),
       S('Kontroll med figuren', P('Från 2 till 3 lager läggs lager 3 till: \\(3^2=9\\) kuber.'),
         P('I ett induktionsbevis av \\(1^2+2^2+\\cdots+n^2=\\dfrac{n(n+1)(2n+1)}{6}\\) är det just denna term som läggs till i steget.'))],
      '\\((k+1)^2\\)', 'Vilket nummer får det nya lagret? Hur många kuber har ett lager med det numret?', 1,
      fig_torn(), raknare=False, formaga=('begrepp',)),
    U('kontroll av en summaformel för n = 3', DEL,
      '<p>Påståendet</p><p>\\[1\\cdot2+2\\cdot3+\\cdots+n(n+1)\\]\\[=\\frac{n(n+1)(n+2)}{3}\\]</p>'
      '<p>ska bevisas med induktion. Innan dess kontrollerar Moa formeln för \\(n=3\\).</p>'
      '<p>Bestäm vänsterledets värde när \\(n=3\\).</p>',
      Num(20),
      [S('Vänsterledet för \\(n=3\\) har tre termer', M('1\\cdot2+2\\cdot3+3\\cdot4=2+6+12=20')),
       S('Högerledet för \\(n=3\\)', M('\\frac{3\\cdot4\\cdot5}{3}=20'),
         P('Leden är lika. Det visar inte formeln för alla \\(n\\), men det är en bra kontroll innan beviset skrivs.'))],
      'Vänsterledet är 20.', 'Skriv ut alla termer fram till \\(n(n+1)\\) med \\(n=3\\).', 1,
      raknare=False, formaga=('procedur',), kg='Svara med ett heltal.'),
    U('L-brickor på ett golv med en ruta borttagen', BEV,
      '<p>Ett kvadratiskt golv har \\(2^n\\cdot2^n\\) rutor där en ruta är borttagen. Med induktion kan man visa att resten '
      'alltid kan täckas med L-formade brickor med tre rutor var. Figuren visar fallet \\(n=2\\).</p>{FIG}'
      '<p>Hur många brickor behövs när \\(n=3\\)?</p>',
      Num(21),
      [S('Antal rutor som ska täckas', M('2^3\\cdot2^3-1=64-1=63')),
       S('Varje bricka täcker tre rutor', M('\\frac{63}{3}=21'),
         P('Allmänt behövs \\(\\dfrac{4^n-1}{3}\\) brickor. För \\(n=2\\) ger det \\(\\dfrac{15}{3}=5\\), som i figuren.')),
       S('Idén i induktionssteget', P('Dela golvet i fyra lika stora kvadrater. Lägg en bricka i mitten så att den täcker en ruta i '
                                      'var och en av de tre kvadraterna som inte har det borttagna hålet. Då är varje del ett mindre '
                                      'golv med en ruta borttagen.'))],
      '21 brickor', 'Hur många rutor ska täckas? Hur många rutor täcker en bricka?', 2,
      fig_lbrickor(), raknare=False, formaga=('procedur', 'begrepp'), kg='Svara med ett heltal.'),
    U('Hanois torn med fem skivor', BEV,
      '<p>I Hanois torn ska alla skivor flyttas från pinne A till pinne C. En skiva flyttas åt gången, och en större skiva får '
      'aldrig ligga på en mindre. Det minsta antalet drag \\(T_n\\) för \\(n\\) skivor uppfyller \\(T_1=1\\) och '
      '\\(T_{n+1}=2T_n+1\\).</p>{FIG}<p>Bestäm \\(T_5\\).</p>',
      Num(31),
      [S('Använd \\(T_{n+1}=2T_n+1\\) steg för steg', M('T_2=2\\cdot1+1=3,\\quad T_3=2\\cdot3+1=7'),
         M('T_4=2\\cdot7+1=15,\\quad T_5=2\\cdot15+1=31')),
       S('Mönstret \\(T_n=2^n-1\\)', M('T_5=2^5-1=31'),
         P('Formeln \\(T_n=2^n-1\\) kan visas med induktion: om \\(T_k=2^k-1\\) så är \\(T_{k+1}=2(2^k-1)+1=2^{k+1}-1\\).'))],
      '\\(T_5=31\\)', 'Räkna fram \\(T_2\\), \\(T_3\\) och så vidare med regeln.', 1,
      fig_hanoi(), raknare=False, formaga=('procedur',), kg='Svara med ett heltal.'),
    U('konstanten i delbarhetssteget', DEL,
      '<p>Man vill visa med induktion att \\(6^n-1\\) är delbart med 5 för alla heltal \\(n\\ge1\\). I steget antas att '
      '\\(6^k-1\\) är delbart med 5, och man skriver</p><p>\\[6^{k+1}-1=6\\left(6^k-1\\right)+c.\\]</p>'
      '<p>Bestäm talet \\(c\\).</p>',
      Num(5),
      [S('Utveckla högerledet', M('6\\left(6^k-1\\right)+c=6^{k+1}-6+c')),
       S('Jämför med vänsterledet \\(6^{k+1}-1\\)', M('-6+c=-1\\quad\\Rightarrow\\quad c=5')),
       S('Varför det avslutar steget', P('Både \\(6\\left(6^k-1\\right)\\) och 5 är delbara med 5, så summan \\(6^{k+1}-1\\) är det också.'))],
      '\\(c=5\\)', 'Multiplicera in 6 i parentesen. Vad måste läggas till för att få \\(6^{k+1}-1\\)?', 2,
      raknare=False, formaga=('procedur',), kg='Svara med ett heltal.'),
    U('steget fungerar men inte basfallet', DEL,
      '<p>Påstående: \\(n^2+n+1\\) är ett jämnt tal för alla positiva heltal \\(n\\).</p>'
      '<p>Steget fungerar: om \\(k^2+k+1\\) är jämnt, så är \\((k+1)^2+(k+1)+1=\\left(k^2+k+1\\right)+2k+2\\) också jämnt.</p>'
      '<p>Avgör om påståendet är sant.</p>',
      Alt([('Nej, basfallet stämmer inte: \\(n=1\\) ger 3, som är udda.', True,
            'Utan ett basfall som stämmer finns ingen första bricka som faller. Talet är i själva verket alltid udda.'),
           ('Ja, eftersom induktionssteget fungerar.', False, 'Steget visar bara att om det gäller för ett \\(k\\) så gäller det för nästa. Det måste börja någonstans.'),
           ('Ja, för det gäller i alla fall för stora \\(n\\).', False, 'Pröva \\(n=10\\): \\(100+10+1=111\\), som är udda.'),
           ('Det går inte att avgöra utan att pröva alla heltal.', False,
            'Det räcker att hitta ett motexempel för att visa att påståendet är falskt, och \\(n=1\\) är ett.')]),
      [S('Pröva basfallet \\(n=1\\)', M('1^2+1+1=3'), P('3 är udda, så påståendet är falskt redan för \\(n=1\\).')),
       S('Båda delarna behövs', P('Ett induktionsbevis kräver både ett basfall och ett steg. Steget ensamt visar ingenting.'),
         P('Här är \\(n^2+n=n(n+1)\\) alltid jämnt, eftersom ett av två på varandra följande tal är jämnt. Därför är '
           '\\(n^2+n+1\\) alltid udda.'))],
      'Nej. Basfallet \\(n=1\\) ger 3, som är udda, så påståendet är falskt.',
      'Vilka två delar måste ett induktionsbevis ha? Kontrollera den del som inte redan är gjord.', 2,
      raknare=False, formaga=('begrepp',)),
]
