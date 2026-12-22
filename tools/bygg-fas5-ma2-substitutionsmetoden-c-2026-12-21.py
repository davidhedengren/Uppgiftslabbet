r"""Kvalitetslyft fas 5, Ma2c: substitutionsmetoden, sista delen 1.1593–1.1624 (32 uppgifter, 2026-12-21).

Serien hade steglistor, men med ⇒-kedjor och rader med \qquad, mallrubriker (”Lös ekvationen”, ”Tolkning”,
”Kontroll”, ”Kontroll: sätt in \(x\) och \(y\) i båda ekvationerna”), rubriker som inte sa var värdet sätts in
(”Sätt in \(x=6\)”) och pq-steg utan \(p\) och \(q\). Nu står varje förenkling på egen rad, rubrikerna säger vad
som görs, och pq-stegen visar normalform, \(p\) och \(q\). Ledtrådarna har formler som matematik, och 1.1597, 1.1609
och 1.1622 säger Omar, Theo och Mira i stället för ”han” och ”hon”. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-substitutionsmetoden-c-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'substitutionsmetoden'
SUB = 'Substitutionsmetoden'
PQ = r'x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}'


def en(steg, svar, ledtrad, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def system(e1, e2):
    return mt(rf'\begin{{cases}}{e1}\\{e2}\end{{cases}}')


def byt(text, gammal, ny):
    assert text.count(gammal) == 1, gammal
    return text.replace(gammal, ny)


def u_1_1593(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(4x\) i \(x+y=15\)', *rader(r'x+4x=15', r'5x=15', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=4x\)', mt(r'y=4\cdot3=12'))],
        xy(3, 12), r'Den första ekvationen säger att \(y\) är \(4x\). Skriv \(4x\) i stället för \(y\).')


def u_1_1594(g):
    return en(
        [li(rf'{SUB}: byt \(x\) mot \(3y\) i \(2x+y=21\)', *rader(r'2\cdot3y+y=21', r'7y=21', r'y=3')),
         li(r'Sätt in \(y=3\) i \(x=3y\)', mt(r'x=3\cdot3=9'))],
        xy(9, 3), r'Här är det \(x\) som är utlöst. Sätt in \(3y\) där det står \(x\).')


def u_1_1595(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(x-2\) i \(2x+y=13\)', *rader(r'2x+(x-2)=13', r'3x-2=13', r'3x=15', r'x=5')),
         li(r'Sätt in \(x=5\) i \(y=x-2\)', mt(r'y=5-2=3')),
         li(r'Kontroll i \(2x+y=13\)', mt(r'2\cdot5+3=13'))],
        xy(5, 3), r'\(y\) är redan utlöst i den första ekvationen.')


def u_1_1596(g):
    return en(
        [li(rf'{SUB}: byt \(x\) mot \(y+6\) i \(x+2y=12\)', *rader(r'(y+6)+2y=12', r'3y+6=12', r'3y=6', r'y=2')),
         li(r'Sätt in \(y=2\) i \(x=y+6\)', mt(r'x=2+6=8'))],
        r'\(x=8\)', r'Bestäm först \(y\) genom att sätta in \(x=y+6\). Räkna sedan ut \(x\).')


def u_1_1597(g):
    return en(
        [li(rf'{SUB}: hela uttrycket \(3x-2\) ska stå där det står \(y\)', *rader(r'2x+(3x-2)=13', r'2x+3x-2=13'),
            p(r'Ekvationen har bara \(x\) kvar. Den ger \(5x=15\), så \(x=3\) och \(y=7\).'))],
        r'\(2x+3x-2=13\)', r'Hela uttrycket \(3x-2\) ska stå där det står \(y\).',
        t=byt(g['t'], r'Vilken ekvation får han när han har ersatt \(y\)?',
              r'Vilken ekvation får Omar efter att ha ersatt \(y\)?'))


def u_1_1598(g):
    return en(
        [li(r'Addera \(4y\) till båda leden i \(x-4y=3\)', *rader(r'x-4y+4y=3+4y', r'x=4y+3'))],
        r'\(x=4y+3\)', r'Vad ska du göra för att \(-4y\) ska försvinna från vänsterledet?')


def u_1_1599(g):
    return en(
        [li(r'Båda högerleden är lika med \(y\): sätt \(-2x+11=x+2\)', *rader(r'-2x+11=x+2', r'9=3x', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=x+2\)', mt(r'y=3+2=5'), p(r'Kontroll i \(y=-2x+11\): \(-6+11=5\).'))],
        xy(3, 5), r'Båda ekvationerna säger vad \(y\) är. Sätt uttrycken lika.')


def u_1_1600(g):
    return en(
        [li(r'\(x\) är redan känt: sätt in \(x=5\) i \(3x-y=8\)', *rader(r'3\cdot5-y=8', r'15-y=8', r'y=7'))],
        xy(5, 7), r'Värdet på \(x\) är redan givet. Sätt in det i den andra ekvationen.')


def u_1_1601(g):
    return en(
        [li(r'Ställ upp ekvationerna med \(a\) kr för ett äpple och \(p\) kr för ett päron', system(r'a=p+3',
                                                                                                  r'2a+3p=46')),
         li(rf'{SUB}: byt \(a\) mot \(p+3\) i \(2a+3p=46\)', *rader(r'2(p+3)+3p=46', r'5p+6=46', r'5p=40',
                                                                    r'p=8')),
         li(r'Sätt in \(p=8\) i \(a=p+3\)', mt(r'a=8+3=11'), p(r'Kontroll: \(2\cdot11+3\cdot8=46\).'))],
        'Ett äpple kostar 11 kr och ett päron 8 kr.', 'Skriv priset på äpplet med hjälp av priset på päronet.')


def u_1_1602(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(x+y=16\), som inte innehåller \(k\)', *rader(r'2+y=16', r'y=14')),
         li(r'Sätt in \(x=2\) och \(y=14\) i \(y=kx\)', *rader(r'14=2k', r'k=7'))],
        r'\(k=7\)', r'Använd ekvationen utan \(k\) för att få \(y\) först.')


def u_1_1603(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \((2x+3)\); minustecknet gäller hela parentesen',
            *rader(r'4x-(2x+3)=7', r'4x-2x-3=7', r'2x=10', r'x=5')),
         li(r'Sätt in \(x=5\) i \(y=2x+3\)', mt(r'y=2\cdot5+3=13')),
         li(r'Kontroll i \(4x-y=7\)', mt(r'4\cdot5-13=7'))],
        xy(5, 13), r'Sätt uttrycket för \(y\) inom parentes. Vad händer med tecknen?')


def u_1_1604(g):
    return en(
        [li(r'Ställ upp ekvationerna med den långa delen \(l\) m och den korta \(k\) m', system(r'l=2k', r'l+k=18')),
         li(rf'{SUB}: byt \(l\) mot \(2k\) i \(l+k=18\)', *rader(r'2k+k=18', r'3k=18', r'k=6')),
         li(r'Sätt in \(k=6\) i \(l=2k\)', mt(r'l=2\cdot6=12'))],
        'Delarna är 12 m och 6 m.', 'Den långa delen kan skrivas med hjälp av den korta.')


def u_1_1605(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(\frac12x+2\) i \(3x-2y=8\)',
            *rader(r'3x-2\left(\frac12x+2\right)=8', r'3x-x-4=8', r'2x=12', r'x=6')),
         li(r'Sätt in \(x=6\) i \(y=\frac12x+2\)', mt(r'y=\frac12\cdot6+2=5')),
         li(r'Kontroll i \(3x-2y=8\)', mt(r'3\cdot6-2\cdot5=8'))],
        xy(6, 5), r'Multiplicera in \(-2\) i hela parentesen.')


def u_1_1606(g):
    return en(
        [li(r'Lös ut \(x\) ur \(x+3y=10\)', mt(r'x=10-3y')),
         li(rf'{SUB}: byt \(x\) mot \(10-3y\) i \(2x-y=-1\)',
            *rader(r'2(10-3y)-y=-1', r'20-6y-y=-1', r'20-7y=-1', r'-7y=-21', r'y=3')),
         li(r'Sätt in \(y=3\) i \(x=10-3y\)', mt(r'x=10-3\cdot3=1')),
         li(r'Kontroll: \(x=1\) och \(y=3\) i båda ekvationerna', *rader(r'1+3\cdot3=10', r'2\cdot1-3=-1'))],
        xy(1, 3), r'\(x\) har koefficienten 1 i den första ekvationen, så det är lätt att lösa ut.')


def u_1_1607(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(-3x+4\) i \(2x+y=7\)', *rader(r'2x+(-3x+4)=7', r'-x+4=7', r'-x=3', r'x=-3')),
         li(r'Sätt in \(x=-3\) i \(y=-3x+4\)', mt(r'y=-3\cdot(-3)+4=9+4=13')),
         li(r'Kontroll i \(2x+y=7\)', mt(r'2\cdot(-3)+13=7'))],
        xy(-3, 13), 'Var noga med tecknen. Lösningen kan bli negativ.')


def u_1_1608(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(0{{,}}5x-1\) i \(x+2y=10\)',
            *rader(r'x+2(0{,}5x-1)=10', r'x+x-2=10', r'2x=12', r'x=6')),
         li(r'Sätt in \(x=6\) i \(y=0{,}5x-1\)', mt(r'y=0{,}5\cdot6-1=2')),
         li(r'Kontroll i \(x+2y=10\)', mt(r'6+2\cdot2=10'))],
        xy(6, 2), r'\(2\cdot0{,}5x\) blir ett heltal gånger \(x\).')


def u_1_1609(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \((x-4)\) i \(5x-2y=11\)', mt(r'5x-2(x-4)=11')),
         li(r'Multiplicera in \(-2\) i båda termerna: \(-2\cdot(-4)=+8\)', *rader(r'5x-2x+8=11', r'3x=3', r'x=1')),
         li(r'Jämför med Theos rad \(5x-2x-8=11\)',
            p(r'Theo multiplicerade bara \(x\) med \(-2\). Termen \(-4\) ska också multipliceras, och '
              r'\(-2\cdot(-4)=+8\).'))],
        r'Det ska stå \(+8\), eftersom \(-2\cdot(-4)=+8\).',
        r'Skriv uttrycket för \(y\) inom parentes och multiplicera in \(-2\) i båda termerna.',
        t=byt(g['t'], 'Han ersätter', 'Theo ersätter'))


def u_1_1610(g):
    return en(
        [li(r'Ställ upp ekvationerna med vuxenpriset \(v\) kr och barnpriset \(b\) kr', system(r'v=2b',
                                                                                            r'2v+3b=490')),
         li(rf'{SUB}: byt \(v\) mot \(2b\) i \(2v+3b=490\)', *rader(r'2\cdot2b+3b=490', r'7b=490', r'b=70')),
         li(r'Sätt in \(b=70\) i \(v=2b\)', mt(r'v=2\cdot70=140'), p(r'Kontroll: \(2\cdot140+3\cdot70=490\).'))],
        'En vuxenbiljett kostar 140 kr och en barnbiljett 70 kr.', 'Skriv vuxenpriset med hjälp av barnpriset.')


def u_1_1611(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(x+y=9\), som inte innehåller \(a\)', *rader(r'2+y=9', r'y=7')),
         li(r'Sätt in \(x=2\) och \(y=7\) i \(y=3x+a\)', *rader(r'7=3\cdot2+a', r'7=6+a', r'a=1'))],
        r'\(a=1\)', r'Bestäm först \(y\) med ekvationen som inte innehåller \(a\).')


def u_1_1612(g):
    return en(
        [li(rf'{SUB}: byt \(x\) mot \((2y-1)\) i \(3x-4y=5\)', *rader(r'3(2y-1)-4y=5', r'6y-3-4y=5', r'2y=8',
                                                                     r'y=4')),
         li(r'Sätt in \(y=4\) i \(x=2y-1\)', mt(r'x=2\cdot4-1=7')),
         li(r'Kontroll i \(3x-4y=5\)', mt(r'3\cdot7-4\cdot4=5'))],
        xy(7, 4), r'Här är \(x\) utlöst. Sätt in \(2y-1\) inom parentes.')


def u_1_1613(g):
    return en(
        [li(r'I skärningspunkten är \(y\)-värdena lika', *rader(r'4x-3=x+6', r'3x=9', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=x+6\)', mt(r'y=3+6=9'), p(r'Kontroll i \(y=4x-3\): \(12-3=9\).'))],
        r'Skärningspunkten är \((3,\ 9)\).',
        r'Skärningspunkten ligger på båda linjerna. Sätt uttrycken för \(y\) lika.')


def u_1_1614(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \((2x-1)\) i \(4x-2y=2\)', *rader(r'4x-2(2x-1)=2', r'4x-4x+2=2', r'0=0')),
         li(r'\(0=0\) är sant för alla \(x\)',
            p(r'Varje \(x\) ger en lösning. Den andra ekvationen är den första multiplicerad med 2 '
              r'(\(2y=4x-2\)), så båda beskriver samma linje.'))],
        'Systemet har oändligt många lösningar.', r'\(0=0\) är alltid sant. Vad säger det om linjerna?')


def u_1_1615(g):
    return en(
        [li(r'Båda uttrycken är lika med \(y\): sätt \(x^2=2x+3\)', *rader(r'x^2=2x+3', r'x^2-2x-3=0')),
         li(r'pq-formeln med \(p=-2\) och \(q=-3\)', *rader(PQ, r'x=1\pm\sqrt{1+3}', r'x=1\pm2')),
         li(r'Två rötter, en med plus och en med minus', *rader(r'x_1=1+2=3', r'x_2=1-2=-1')),
         li(r'Kontroll: kurvan och linjen ger samma \(y\)', *rader(r'3^2=9=2\cdot3+3', r'(-1)^2=1=2\cdot(-1)+3'))],
        r'\(x=-1\) och \(x=3\)',
        r'Båda ekvationerna säger vad \(y\) är. Sätt dem lika och lös andragradsekvationen.')


def u_1_1616(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(2x+y=13\), som inte innehåller \(a\)', *rader(r'4+y=13', r'y=9')),
         li(r'Sätt in \(x=2\) och \(y=9\) i \(y=ax+1\)', *rader(r'9=2a+1', r'8=2a', r'a=4'))],
        r'\(a=4\) och \(y=9\)', r'Använd först ekvationen utan \(a\).')


def u_1_1617(g):
    return en(
        [li(r'Multiplicera ut \(x=2(y-1)\)', mt(r'x=2y-2')),
         li(rf'{SUB}: byt \(x\) mot \((2y-2)\) i \(3x-2y=14\)',
            *rader(r'3(2y-2)-2y=14', r'6y-6-2y=14', r'4y=20', r'y=5')),
         li(r'Sätt in \(y=5\) i \(x=2(y-1)\)', mt(r'x=2\cdot4=8')),
         li(r'Kontroll i \(3x-2y=14\)', mt(r'3\cdot8-2\cdot5=14'))],
        xy(8, 5), r'Multiplicera först ut \(2(y-1)\). Sätt sedan in i den andra ekvationen.')


def u_1_1618(g):
    return en(
        [li(r'Ställ upp ekvationerna med längden \(l\) cm och bredden \(b\) cm', system(r'l=2b+4', r'2l+2b=44')),
         li(rf'{SUB}: byt \(l\) mot \(2b+4\) i omkretsen', *rader(r'2(2b+4)+2b=44', r'4b+8+2b=44', r'6b=36',
                                                                 r'b=6')),
         li(r'Sätt in \(b=6\) i \(l=2b+4\)', mt(r'l=2\cdot6+4=16'), p(r'Kontroll: \(2\cdot16+2\cdot6=44\).'))],
        'Längden är 16 cm och bredden 6 cm.', r'Översätt ”4 cm mer än dubbla bredden” till ett uttryck i \(b\).')


def u_1_1619(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(\frac{{x+3}}{{2}}\) i \(3x-4y=-2\)', mt(r'3x-4\cdot\frac{x+3}{2}=-2')),
         li(r'Förenkla: \(4\cdot\frac{x+3}{2}=2(x+3)\)', *rader(r'3x-2(x+3)=-2', r'3x-2x-6=-2', r'x=4')),
         li(r'Sätt in \(x=4\) i \(y=\frac{x+3}{2}\)', mt(r'y=\frac{4+3}{2}=3{,}5')),
         li(r'Kontroll i \(3x-4y=-2\)', mt(r'3\cdot4-4\cdot3{,}5=12-14=-2'))],
        r'\(x=4\) och \(y=3{,}5\)', 'Förenkla 4 gånger bråket innan du löser ekvationen.')


def u_1_1620(g):
    return en(
        [li(r'Båda uttrycken är lika med \(y\): sätt \(x^2+1=8x-15\)', *rader(r'x^2+1=8x-15', r'x^2-8x+16=0')),
         li(r'Kvadreringsregeln: \(x^2-8x+16=(x-4)^2\)', *rader(r'(x-4)^2=0', r'x=4'),
            p('Ekvationen har bara en rot, så linjen tangerar kurvan.')),
         li(r'Sätt in \(x=4\) i \(y=x^2+1\)', mt(r'y=4^2+1=17'), p(r'Kontroll i linjen: \(8\cdot4-15=17\).'))],
        r'Punkten är \((4,\ 17)\).', r'Sätt uttrycken för \(y\) lika. Andragradsekvationen har en dubbelrot.')


def u_1_1621(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \((ax+1)\) i \(5x-y=3\)', *rader(r'5x-(ax+1)=3', r'5x-ax-1=3', r'(5-a)x=4')),
         li(r'Ingen lösning när koefficienten framför \(x\) är 0',
            p(r'Med \(a=5\) blir ekvationen \(0\cdot x=4\), som aldrig stämmer.')),
         li(r'Med \(a=5\) är linjerna parallella',
            p(r'Den andra ekvationen är \(y=5x-3\). Båda linjerna får då riktningskoefficienten 5 men olika \(m\).'))],
        r'\(a=5\)', r'Sätt in och samla \(x\)-termerna. När går ekvationen inte att lösa?')


def u_1_1622(g):
    return en(
        [li(r'Ställ upp ekvationerna med Miras ålder \(m\) år och Leos ålder \(l\) år',
            system(r'm+5=2(l+5)', r'm-3=3(l-3)')),
         li(r'Lös ut \(m\) ur den första ekvationen', *rader(r'm+5=2l+10', r'm=2l+5')),
         li(rf'{SUB}: byt \(m\) mot \(2l+5\) i den andra ekvationen',
            *rader(r'2l+5-3=3(l-3)', r'2l+2=3l-9', r'l=11')),
         li(r'Sätt in \(l=11\) i \(m=2l+5\)', mt(r'm=2\cdot11+5=27')),
         li('Kontroll: om 5 år är de 32 och 16, för 3 år sedan 24 och 8', *rader(r'32=2\cdot16', r'24=3\cdot8'))],
        'Mira är 27 år och Leo 11 år.', 'Om 5 år har båda blivit 5 år äldre. För 3 år sedan var båda 3 år yngre.',
        t=byt(g['t'], 'var hon tre gånger så gammal som han', 'var Mira tre gånger så gammal som Leo'))


def u_1_1623(g):
    return en(
        [li(r'Lös ut \(y\) ur \(x-y=1\)', mt(r'y=x-1')),
         li(rf'{SUB}: byt \(y\) mot \(x-1\) i \(x^2+y^2=25\)',
            *rader(r'x^2+(x-1)^2=25', r'x^2+x^2-2x+1=25', r'2x^2-2x-24=0')),
         li('Dela med 2 för att få normalform', mt(r'x^2-x-12=0')),
         li(r'pq-formeln med \(p=-1\) och \(q=-12\)',
            *rader(PQ, r'x=\frac12\pm\sqrt{\frac14+12}', r'x=\frac12\pm\sqrt{\frac{49}{4}}', r'x=\frac12\pm\frac72')),
         li(r'Två rötter och deras \(y\)-värden', *rader(r'x_1=4,\ y_1=3', r'x_2=-3,\ y_2=-4')),
         li(r'Kontroll i \(x^2+y^2=25\)', *rader(r'4^2+3^2=25', r'(-3)^2+(-4)^2=25'))],
        r'\(x=-3\) och \(x=4\). Lösningarna är \((4,\ 3)\) och \((-3,\ -4)\).',
        r'Lös ut \(y\) ur den första ekvationen. Utveckla \((x-1)^2\) med kvadreringsregeln.')


def u_1_1624(g):
    return en(
        [li(r'Båda uttrycken är lika med \(y\): sätt \(x^2+12=ax+3\)', *rader(r'x^2+12=ax+3', r'x^2-ax+9=0')),
         li(r'pq-formeln med \(p=-a\) och \(q=9\)',
            *rader(PQ, r'x=\frac{a}{2}\pm\sqrt{\left(\frac{a}{2}\right)^2-9}')),
         li('Exakt en lösning när uttrycket under rottecknet är 0',
            *rader(r'\left(\frac{a}{2}\right)^2=9', r'\frac{a}{2}=\pm3', r'a=\pm6')),
         li(r'Lösningen är \(x=\frac{a}{2}\), som ska vara positiv',
            p(r'\(a=6\) ger \(x=3\). \(a=-6\) ger \(x=-3\), som inte är positivt.')),
         li(r'Kontroll med \(a=6\) och \(x=3\)', *rader(r'x^2-6x+9=(x-3)^2', r'y=6\cdot3+3=21', r'3^2+12=21'))],
        r'\(a=6\)', 'Sätt uttrycken lika. När har en andragradsekvation exakt en lösning?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
