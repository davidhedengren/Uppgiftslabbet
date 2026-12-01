"""C–A, blad 2: Parenteser och faktorisering (10 uppgifter, nivå C–A)."""
from .figurer import plat_urklipp
from .hjalp import KE, D, Fakt, M, Num, P, Poly, S, U

B = ('ca', 'Blad 2 – Parenteser och faktorisering')
UP, ID, TP, PV = ('Uttryck med parenteser', 'Uttryck och identiteter med parenteser', 'Multiplicera två parenteser',
                  'Faktorisera uttryck med potenser och flera variabler')
C1, A1 = '0/1/0', '0/0/1'
KONJ = r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)'


def forenkla(nr, omr, familj, niva, poang, uttr, tex, svar, steg, svartex, ledtrad, tn, t='Förenkla uttrycket \\({}\\) så långt som möjligt.'):
    return U(B + (nr,), omr, familj, niva, poang, f'<p>{t.format(tex)}</p>', Poly(svar), steg, f'\\({svartex}\\)',
             ledtrad, tn, kontroll=KE(uttr, svar))


UPPG = [
    forenkla(1, 'forenkla_uttryck', UP, 'C', C1, '4(x+3)-3(x-2)', r'4(x+3)-3(x-2)', 'x+18',
             [S(r'Multiplicera in 4 och \(-3\); \(-3\cdot(-2)=+6\)', M(r'4x+12-3x+6')),
              S(r'Samla: \(4x-3x=x\) och \(12+6=18\)', M(r'x+18'))], r'x+18',
             r'Multiplicera in \(-3\) i den andra parentesen. Vad blir \(-3\cdot(-2)\)?', 3),
    forenkla(2, 'forenkla_uttryck', UP, 'C', C1, '3(2a+b)+4-(1+3b)', r'3(2a+b)+4-(1+3b)', '6a+3',
             [S('Multiplicera in 3 och ta bort minusparentesen, där tecknen byts', M(r'6a+3b+4-1-3b')),
              S(r'\(3b\) och \(-3b\) tar ut varandra; \(4-1=3\)', M(r'6a+3'))], r'6a+3',
             r'Minustecknet framför \((1+3b)\) byter tecken på både 1 och \(3b\).', 3),
    U(B + (3,), 'forenkla_uttryck', 'Uttryck i resonemang och problem', 'C', C1,
      r'<p>Du vet att \(x+5=a\) och \(x-5=b\). Skriv ett uttryck för \(a-b\) och förenkla det.</p>', Num(10),
      [S(r'Ersätt \(a\) och \(b\) med sina uttryck', M(r'a-b=(x+5)-(x-5)')),
       S(r'Minusparentesen byter tecken: \(x\) och \(-x\) tar ut varandra', M(r'x+5-x+5=10'))], r'\(a-b=10\)',
      r'Sätt parenteser runt uttrycken. Vad händer med \(-5\) när det står minus framför parentesen?', 3,
      kontroll=KE('(x+5)-(x-5)', '10')),
    forenkla(4, 'multiplicera_uttryck', ID, 'C', C1, '12-(x+3)(x-2)', r'12-(x+3)(x-2)', '-x^2-x+18',
             [S(r'Multiplicera ihop parenteserna och behåll en parentes runt produkten', M(r'12-(x^2-2x+3x-6)')),
              S(r'Förenkla i parentesen: \(-2x+3x=x\)', M(r'12-(x^2+x-6)')),
              S('Minus framför parentesen byter alla tecken', M(r'12-x^2-x+6=-x^2-x+18'))], r'-x^2-x+18',
             'Räkna ut produkten inom en parentes först. Minustecknet framför gäller hela produkten.', 3),
    forenkla(5, 'multiplicera_uttryck', TP, 'C', C1, '(3x-2)(x+4)', r'(3x-2)(x+4)', '3x^2+10x-8',
             [S(r'Multiplicera varje term i \((3x-2)\) med varje term i \((x+4)\)', M(r'3x^2+12x-2x-8')),
              S(r'\(12x-2x=10x\)', M(r'3x^2+10x-8'))], r'3x^2+10x-8',
             r'Fyra produkter. Tänk på tecknet hos \(-2\).', 3, t='Utveckla \\({}\\) och förenkla så långt som möjligt.'),
    U(B + (6,), 'multiplicera_uttryck', ID, 'C', '0/2/0', None, intro='<p>Förenkla följande uttryck så långt som möjligt.</p>',
      ledtrad='Använd kvadreringsregeln eller konjugatregeln och samla sedan termerna.',
      delar=[
          D('a', r'\((x-4)^2-16\)', Poly('x^2-8x'),
            [S(r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\) med \(a=x\), \(b=4\)', M(r'x^2-8x+16-16')),
             S(r'\(16-16=0\)', M(r'x^2-8x'))], r'\(x^2-8x\)', r'Utveckla \((x-4)^2\) med kvadreringsregeln.', 3,
            poang=C1, kontroll=KE('(x-4)^2-16', 'x^2-8x')),
          D('b', r'\((2a)^2-(a+1)(a-1)\)', Poly('3a^2+1'),
            [S(r'\((2a)^2=4a^2\) och ' + KONJ, M(r'4a^2-(a^2-1)')),
             S('Minus framför parentesen byter båda tecknen', M(r'4a^2-a^2+1=3a^2+1'))], r'\(3a^2+1\)',
            r'Behåll en parentes runt \(a^2-1\) när du subtraherar.', 3, poang=C1,
            kontroll=KE('(2a)^2-(a+1)(a-1)', '3a^2+1'))]),
    forenkla(7, 'multiplicera_uttryck', ID, 'A', A1, '5-3(4+x)(4-x)', r'5-3(4+x)(4-x)', '3x^2-43',
             [S(KONJ + r' med \(a=4\) och \(b=x\)', M(r'(4+x)(4-x)=16-x^2')),
              S(r'Multiplicera in \(-3\) i \((16-x^2)\)', M(r'5-48+3x^2')),
              S(r'\(5-48=-43\)', M(r'3x^2-43'))], r'3x^2-43',
             r'Räkna ut produkten av parenteserna först. Sedan multiplicerar du med \(-3\).', 4),
    U(B + (8,), 'multiplicera_uttryck', TP, 'A', A1,
      r'<p>En rektangulär plåt har sidorna \((x+3)\) cm och \((x+5)\) cm. Ur ett hörn klipps en rektangel på '
      r'\(3\ \text{cm}\cdot 5\ \text{cm}\) bort. Skriv ett uttryck för den återstående arean och förenkla det så '
      r'långt som möjligt.</p>{FIG}', Poly('x^2+8x', 'cm²'),
      [S('Hela plåtens area', M(r'(x+3)(x+5)=x^2+5x+3x+15'), M(r'=x^2+8x+15')),
       S(r'Dra bort den urklippta biten, \(3\cdot 5=15\) cm²', M(r'x^2+8x+15-15=x^2+8x'))], r'\((x^2+8x)\) cm²',
      'Räkna ut hela plåtens area och dra bort den urklippta rektangeln.', 4, formaga=('modellering', 'procedur'),
      fig=plat_urklipp(), kontroll=KE('(x+3)(x+5)-15', 'x^2+8x')),
    forenkla(9, 'multiplicera_uttryck', TP, 'A', A1, '(3x-x*y)(x-y)', r'(3x-xy)(x-y)', '3x^2-3xy-x^2y+xy^2',
             [S(r'Multiplicera varje term i \((3x-xy)\) med varje term i \((x-y)\)',
                M(r'3x\cdot x+3x\cdot(-y)-xy\cdot x-xy\cdot(-y)')),
              S('Räkna ut varje produkt; minus gånger minus ger plus', M(r'3x^2-3xy-x^2y+xy^2')),
              S('Ingen av termerna har samma variabler och exponenter', P('Uttrycket kan inte förenklas mer.'))],
             r'3x^2-3xy-x^2y+xy^2', r'\(-xy\cdot x=-x^2y\) och \(-xy\cdot(-y)=xy^2\).', 4,
             t='Utveckla och förenkla uttrycket \\({}\\) så långt som möjligt.'),
    U(B + (10,), 'faktorisering', PV, 'A', A1, r'<p>Faktorisera \(6x^2y-9xy\) så långt som möjligt.</p>',
      Fakt('3xy(2x-3)'),
      [S(r'Gemensamma faktorer: talet 3, ett \(x\) och ett \(y\)', M(r'6x^2y=3xy\cdot 2x\qquad 9xy=3xy\cdot 3')),
       S(r'Bryt ut \(3xy\)', M(r'6x^2y-9xy=3xy(2x-3)'))], r'\(3xy(2x-3)\)',
      'Leta efter det största tal och de variabler som finns i båda termerna.', 4, kontroll=KE('6x^2*y-9x*y', '3xy(2x-3)')),
]
