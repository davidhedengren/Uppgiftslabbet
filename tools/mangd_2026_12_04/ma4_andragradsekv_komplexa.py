"""Ma4, Andragradsekvationer med komplexa lösningar. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade nästan bara ”Lös ekvationen z² + pz + q = 0”. Här: känna igen ekvationen som saknar reella lösningar
(flerval), skriva roten ur ett negativt tal, pröva om ett givet tal är en lösning (flerval), lösa (z − 3)² = −16 utan
pq-formeln, imaginärdelen hos den undre roten, hitta felet i en elevlösning (flerval), välja rötterna bland punkter i
det komplexa talplanet (flerval) och bestämma q när rotens imaginärdel är given.
"""
from .figurer import BLA, INK, ROD
from .hjalp import Alt, M, Mangd, Num, P, S, U
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_komplexa_ortslinjer import plan, prick

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 5, ['2c'], 'andragradsekv_komplexa'
IDPREFIX = 4  # området ligger i kapitel 5 men har id:n 4.x
EKV = 'Andragradsekvationer med komplexa lösningar'
PLAN = 'Rötter i det komplexa talplanet'
PQ = 'pq-formeln: \\(z=-\\frac p2\\pm\\sqrt{\\left(\\frac p2\\right)^2-q}\\)'
ROT = 'Roten ur ett negativt tal: \\(\\sqrt{-a}=i\\sqrt a\\) när \\(a&gt;0\\)'
KG_I = 'Skriv i för den imaginära enheten.'


def pq(p, q):
    d = complex((p / 2) ** 2 - q) ** 0.5
    return -p / 2 + d, -p / 2 - d


def nara_c(a, b, tol=1e-9):
    assert abs(a - b) < tol, (a, b)


for z in pq(2, 5):
    nara_c(z * z + 2 * z + 5, 0)
nara_c((2 - 1j) ** 2 - 4 * (2 - 1j) + 5, 0)
for z in (3 + 4j, 3 - 4j):
    nara_c((z - 3) ** 2, -16)
assert sorted(z.imag for z in pq(-2, 17)) == [-4, 4]
for z in pq(6, 13):
    nara_c(z, complex(-3, 2) if z.imag > 0 else complex(-3, -2))
for z in (complex(-1, 3), complex(-1, -3)):
    nara_c(z * z + 2 * z + 10, 0)
for z in pq(2, 26):
    nara_c(abs(z.imag), 5)
# Reella lösningar i flervalets felaktiga alternativ.
assert all(((p / 2) ** 2 - q) >= 0 for p, q in ((6, 5), (-4, 4), (0, -9)))


# ------------------------------------------------------------------ figurer
def fig_punkter():
    def extra(X, Y):
        return (prick(X, Y, -1, 3, 'A', -8, -8, BLA, 'end') + prick(X, Y, 1, 3, 'B', 8, -8, BLA)
                + prick(X, Y, -1, -3, 'C', -8, 18, BLA, 'end') + prick(X, Y, 1, -3, 'D', 8, 18, BLA)
                + prick(X, Y, 3, 1, 'E', 8, -8, ROD))
    return plan(-4, 4, -4, 4, extra, 'Fem punkter i det komplexa talplanet: A = −1 + 3i, B = 1 + 3i, C = −1 − 3i, D = 1 − 3i och E = 3 + i.', w=320)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vilken ekvation som saknar reella lösningar', EKV,
      '<p>Vilken av ekvationerna har lösningar som inte är reella?</p>',
      Alt([('\\(z^2+2z+5=0\\)', True, 'Under rottecknet står \\(1-5=-4\\), som är negativt.'),
           ('\\(z^2+6z+5=0\\)', False, 'Under rottecknet står \\(9-5=4\\). Lösningarna \\(-1\\) och \\(-5\\) är reella.'),
           ('\\(z^2-4z+4=0\\)', False, 'Under rottecknet står \\(4-4=0\\). Ekvationen har den reella dubbelroten \\(2\\).'),
           ('\\(z^2-9=0\\)', False, 'Lösningarna \\(3\\) och \\(-3\\) är reella.')]),
      [S(PQ, P('Lösningarna är inte reella när talet under rottecknet, \\(\\left(\\frac p2\\right)^2-q\\), är negativt.')),
       S('Talet under rottecknet för \\(z^2+2z+5=0\\)', M('p=2,\\ q=5:\\quad 1^2-5=-4&lt;0'),
         P('Roten ur \\(-4\\) är inget reellt tal, så lösningarna \\(z=-1\\pm2i\\) är inte reella.'))],
      'Ekvationen \\(z^2+2z+5=0\\).', 'Titta på talet under rottecknet i pq-formeln.', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('roten ur ett negativt tal', EKV,
      '<p>Skriv \\(\\sqrt{-49}\\) med den imaginära enheten \\(i\\).</p>',
      Expr('7*i'),
      [S('Den imaginära enheten: \\(i^2=-1\\)', M('\\sqrt{-49}=\\sqrt{49}\\cdot\\sqrt{-1}=7i')),
       S('Kontroll', M('(7i)^2=49i^2=-49'))],
      '\\(\\sqrt{-49}=7i\\).', 'Dela upp \\(-49\\) som \\(49\\cdot(-1)\\).', 1,
      None, raknare=False, formaga=('procedur',), kg=KG_I),
    U('pröva om 2 − i är en lösning', EKV,
      '<p>Är \\(z=2-i\\) en lösning till ekvationen \\(z^2-4z+5=0\\)?</p>',
      Alt([('Ja, insättning ger 0.', True, 'Vänsterledet blir \\((3-4i)-(8-4i)+5=0\\).'),
           ('Nej, bara \\(2+i\\) är en lösning.', False, 'Båda konjugaten \\(2\\pm i\\) är lösningar när koefficienterna är reella.'),
           ('Nej, ekvationen har bara reella lösningar.', False, 'Under rottecknet står \\(4-5=-1\\), så lösningarna är inte reella.'),
           ('Nej, insättning ger \\(-8i\\).', False, 'Kontrollera tecknen: \\(-4(2-i)=-8+4i\\), och \\(4i\\) tar ut \\(-4i\\).')]),
      [S('Kvadreringsregeln: \\((a-b)^2=a^2-2ab+b^2\\)', M('(2-i)^2=4-4i+i^2=3-4i')),
       S('Sätt in \\(z=2-i\\) i vänsterledet', M('(3-4i)-4(2-i)+5'), M('=3-4i-8+4i+5=0'),
         P('Vänsterledet blir 0, så \\(z=2-i\\) är en lösning.'))],
      'Ja, \\(z=2-i\\) är en lösning.', 'Beräkna \\((2-i)^2\\) och sätt in i vänsterledet.', 1,
      None, raknare=False, formaga=('procedur', 'resonemang')),
    U('(z − 3)² = −16 utan pq-formeln', EKV,
      '<p>Lös ekvationen \\((z-3)^2=-16\\).</p>',
      Mangd([Expr('3+4*i'), Expr('3-4*i')], ['z', 'z']),
      [S('Talen som blir \\(-16\\) i kvadrat är \\(\\pm4i\\)', M('z-3=\\pm\\sqrt{-16}=\\pm4i')),
       S('Addera 3 till båda leden', M('z=3\\pm4i')),
       S('Kontroll', M('(3+4i-3)^2=(4i)^2=16i^2=-16'))],
      '\\(z=3+4i\\) eller \\(z=3-4i\\).', 'Vilka tal blir \\(-16\\) när de kvadreras?', 2,
      None, raknare=False, formaga=('procedur',), kg=KG_I + ' Skriv en lösning i varje fält.'),
    U('imaginärdelen hos den undre roten', PLAN,
      '<p>Ekvationen \\(z^2-2z+17=0\\) har två rötter. I det komplexa talplanet ligger den ena ovanför och den andra under den reella axeln.</p>'
      '<p>Vilken imaginärdel har roten som ligger under den reella axeln?</p>',
      Num(-4),
      [S(PQ, M('p=-2,\\ q=17'), M('z=1\\pm\\sqrt{1-17}=1\\pm\\sqrt{-16}')),
       S(ROT, M('z=1\\pm4i')),
       S('Under den reella axeln är imaginärdelen negativ', P('Roten \\(1-4i\\) har imaginärdelen \\(-4\\).'))],
      'Imaginärdelen är \\(-4\\).', 'Lös ekvationen. Vilken rot har negativ imaginärdel?', 2,
      None, raknare=False, formaga=('procedur', 'begrepp'), kg='Imaginärdelen är det reella talet framför i.'),
    U('felet i en elevs lösning', EKV,
      '<p>Jonas löser ekvationen \\(z^2+6z+13=0\\) så här:</p>'
      '<p>\\[z=-3\\pm\\sqrt{9-13}=-3\\pm\\sqrt4=-3\\pm2\\]</p><p>Vad har Jonas gjort fel?</p>',
      Alt([('Han har räknat \\(9-13\\) som \\(4\\). Det ska vara \\(-4\\), och lösningarna blir \\(-3\\pm2i\\).', True,
            'Under rottecknet står ett negativt tal, så lösningarna är inte reella.'),
           ('Han ska ha \\(+3\\) i stället för \\(-3\\) först.', False, 'Med \\(p=6\\) är \\(-\\frac p2=-3\\). Det steget är rätt.'),
           ('Under rottecknet ska det stå \\(36-13\\).', False, 'Det är \\(\\left(\\frac p2\\right)^2=3^2=9\\), inte \\(p^2\\), som ska stå där.'),
           ('Ekvationen saknar lösningar, så han borde ha stannat.', False, 'Den saknar reella lösningar men har två komplexa lösningar.')]),
      [S(PQ, M('p=6,\\ q=13:\\quad z=-3\\pm\\sqrt{9-13}')),
       S('Talet under rottecknet är negativt', M('9-13=-4'), P('Jonas har tappat minustecknet och fått \\(\\sqrt4\\).')),
       S(ROT, M('z=-3\\pm\\sqrt{-4}=-3\\pm2i'))],
      'Han har räknat \\(9-13\\) som \\(4\\). Rätt lösningar är \\(z=-3\\pm2i\\).', 'Räkna ut \\(9-13\\) själv.', 2,
      None, raknare=False, formaga=('resonemang', 'procedur')),
    U('välj rötterna bland punkter i talplanet', PLAN,
      '<p>Vilka två punkter i figuren är lösningarna till \\(z^2+2z+10=0\\)?</p>{FIG}',
      Alt([('A och C', True, 'Lösningarna är \\(-1+3i\\) och \\(-1-3i\\).'),
           ('B och D', False, 'Punkterna \\(1\\pm3i\\) får man om man glömmer minustecknet i \\(-\\frac p2\\).'),
           ('A och B', False, 'Två komplexa lösningar till en ekvation med reella koefficienter är varandras konjugat. A och B är inte det.'),
           ('C och E', False, 'E har realdelen 3, men båda lösningarna har realdelen \\(-1\\).')]),
      [S(PQ, M('p=2,\\ q=10'), M('z=-1\\pm\\sqrt{1-10}=-1\\pm\\sqrt{-9}')),
       S(ROT, M('z=-1\\pm3i')),
       S('Läs av i figuren', P('\\(-1+3i\\) är punkten A och \\(-1-3i\\) är punkten C. De ligger speglade i den reella axeln.'))],
      'A och C.', 'Lös ekvationen och leta upp punkterna med rätt realdel och imaginärdel.', 2,
      fig_punkter(), raknare=False, formaga=('procedur', 'begrepp')),
    U('q när imaginärdelen är given', EKV,
      '<p>Ekvationen \\(z^2+2z+q=0\\) har två rötter med imaginärdelarna \\(5\\) och \\(-5\\).</p><p>Bestäm \\(q\\).</p>',
      Num(26),
      [S(PQ, M('p=2:\\quad z=-1\\pm\\sqrt{1-q}')),
       S('Roten ur \\(1-q\\) ska bli \\(5i\\)', M('\\sqrt{1-q}=5i\\ \\Rightarrow\\ 1-q=(5i)^2=-25'), M('q=26')),
       S('Kontroll', M('z^2+2z+26=0'), M('z=-1\\pm\\sqrt{1-26}=-1\\pm5i'))],
      '\\(q=26\\).', 'Ställ upp pq-formeln med \\(q\\) kvar. Vad måste stå under rottecknet för att man ska få \\(\\pm5i\\)?', 2,
      None, raknare=False, formaga=('problemlösning', 'procedur')),
]
