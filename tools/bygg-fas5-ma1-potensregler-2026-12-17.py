r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `potensregler` (Potensregler, 60 uppgifter).

Brister:
- Mallfacit: ”Potenslagen: …” som enda rubrik (20 uppgifter), lösningar utan rubriker och ”Svar:” mitt i texten.
  Nu rubriker som säger vad steget gör, och potenslagen står i rubriken där den används.
- Trasiga facit: ”\(1\le a” följt av en formel i 3.205, 3.404 och 3.407 (texten efter < tolkades som HTML-tagg),
  och ”1 m” med kursivt m i 3.142.
- Flervalsfrågor som saknar lista på papper: 3.117 (”Vilket samband gäller …?”) får `visaAlternativ`, och 3.15,
  3.45, 3.115, 3.147, 3.149 och 3.196 är nu öppna frågor. Alternativen finns kvar i Kunskapsgymmet.
- Dubbletter: 3.420 = 3.12 a (2³ · 2⁴), 3.425 = 3.182 a (2⁻³), 3.10 = 3.117 (x⁴ · x⁷), 3.422 och 3.121 (7⁰). Nu
  nya tal. 3.404 var samma räkning som 3.50 och har fått ett sammanhang (en droppande kran).
- 3.142 c använde b:s svar utan att säga det; delkortet får mellanresultatet i frågan, och delarna har samma inledning.
- Mallledtråden ”Vilken potensregel passar: samma bas vid multiplikation, division eller potens av potens?” i
  3.420–3.424 är ersatt med ledtrådar för uppgiften. 3.47:s ledtråd avslöjade svaret.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-potensregler-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'potensregler'
MULT = r'Samma bas multipliceras: \(a^m\cdot a^n=a^{m+n}\)'
DIV = r'Samma bas divideras: \(\frac{a^m}{a^n}=a^{m-n}\)'
POT = r'Potens av potens: \(\left(a^m\right)^n=a^{m\cdot n}\)'
NEG = r'Negativ exponent: \(a^{-n}=\frac{1}{a^n}\)'


# ================================================================== grundreglerna (nivå 1–2)
def u_3_10(g):
    har(g, r'Skriv \(a^4\cdot a^7\) som en potens')
    return enkel([li(MULT, mt(r'a^5\cdot a^3=a^{5+3}=a^8'),
                     p('Det är åtta faktorer a: fem från den första potensen och tre från den andra.'))], r'\(a^8\)',
                 'Hur många faktorer a finns det sammanlagt?', r'Skriv \(a^5\cdot a^3\) som en potens av \(a\).',
                 rättSvar=8)


def u_3_420(g):
    har(g, r'Skriv \(2^3\cdot2^4\) som en potens med basen 2.')
    return enkel([li(MULT, mt(r'3^2\cdot3^5=3^{2+5}=3^7'))], r'\(3^7\)',
                 'Hur många faktorer 3 finns det sammanlagt?', r'Skriv \(3^2\cdot3^5\) som en potens med basen 3.')


def u_3_421(g):
    har(g, r'Beräkna \(\frac{10^5}{10^2}\).')
    return enkel([li(DIV, mt(r'\frac{10^5}{10^2}=10^{5-2}=10^3=1\,000'))], '1 000',
                 'Hur många faktorer 10 kan förkortas bort?')


def u_3_422(g):
    har(g, r'Beräkna \(7^0\).')
    return enkel([li(r'Exponenten noll: \(a^0=1\) när \(a\ne0\)', mt(r'25^0=1'),
                     p(r'Till exempel är \(\frac{25^2}{25^2}=25^{2-2}=25^0\), och kvoten är 1.'))], '1',
                 r'Vad blir \(25^2/25^2\)? Skriv kvoten med potensregeln för division.', r'Beräkna \(25^0\).')


def u_3_423(g):
    har(g, r'Skriv \((a^2)^3\) som en potens med basen a.')
    return enkel([li(POT, mt(r'(a^2)^3=a^2\cdot a^2\cdot a^2=a^6'), p('Exponenterna multipliceras: 2 · 3 = 6.'))],
                 r'\(a^6\)', r'Skriv \((a^2)^3\) som tre faktorer \(a^2\).')


def u_3_424(g):
    har(g, r'Beräkna \((-2)^3\cdot2^2\).')
    return enkel([li('Tecknet först', mt(r'(-2)^3=(-2)(-2)(-2)=-8'), p('Tre negativa faktorer ger en negativ produkt.')),
                  li('Multiplicera', mt(r'-8\cdot2^2=-8\cdot4=-32'))], r'\(-32\)',
                 r'Räkna ut varje potens för sig. Vilket tecken får \((-2)^3\)?')


def u_3_425(g):
    har(g, r'Skriv \(2^{-3}\) som ett bråk.')
    return enkel([li(NEG, mt(r'4^{-3}=\frac{1}{4^3}=\frac{1}{64}'))], r'\(\frac{1}{64}\)',
                 r'En negativ exponent betyder det omvända talet. Vad är \(4^3\)?', r'Skriv \(4^{-3}\) som ett bråk.',
                 rättSvar='1/64')


def u_3_115(g):
    har(g, r'Vilket uttryck beskriver \(10^3\)?')
    return enkel([li('Exponenten anger antalet faktorer',
                     p(r'I \(10^3\) är basen 10 och exponenten 3, alltså tre faktorer 10.'),
                     mt(r'10^3=10\cdot10\cdot10=1\,000'))], r'\(10\cdot10\cdot10\)',
                 t=r'Skriv \(10^3\) som en produkt.')


def u_3_117(g):
    har(g, 'Vilket samband gäller för alla x')
    return enkel([li(MULT, mt(r'x^4\cdot x^7=x^{11}')),
                  li('Kontrollera de andra sambanden', al(r'\frac{x^9}{x^3}=x^{9-3}=x^6', r'(x^3)^5=x^{3\cdot5}=x^{15}'))],
                 r'\(x^4\cdot x^7=x^{11}\)', t=r'Vilket av sambanden gäller för alla \(x\ne0\)?', visaAlternativ=True)


def u_3_121(g):
    har(g, r'Varför är \(7^0=1\)?')
    return enkel([li('Dela ett tal med sig självt', mt(r'\frac{7^3}{7^3}=\frac{343}{343}=1')),
                  li(r'Samma kvot med potensregeln \(\frac{a^m}{a^n}=a^{m-n}\)', mt(r'\frac{7^3}{7^3}=7^{3-3}=7^0')),
                  li('Samma kvot kan inte ha två värden', p(r'Därför måste \(7^0=1\).'))],
                 r'\(7^3/7^3=7^{3-3}\), och kvoten är 1.')


def u_3_12(g):
    har(g, 'Skriv som en potens med basen 2.')
    a = [li(MULT, mt(r'2^3\cdot2^4=2^{3+4}=2^7'))]
    b = [li(DIV, mt(r'\frac{2^5}{2^2}=2^{5-2}=2^3'), p('Två faktorer 2 förkortas bort.'))]
    c = [li(POT, mt(r'(2^3)^2=2^{3\cdot2}=2^6')), li(r'Multiplicera med \(2=2^1\)', mt(r'2^6\cdot2^1=2^7'))]
    return flerdel([('', a, r'\(2^7\)', 'Räkna det totala antalet faktorer 2.', ''),
                    ('', b, r'\(2^3\)', 'Vilka faktorer kan förkortas bort?', ''),
                    ('', c, r'\(2^7\)', r'Skriv först ut vad kvadraten av \(2^3\) betyder.', '')])


def u_3_44(g):
    har(g, r'a) \(4^3\)')
    a = [li(r'Skriv 4 som \(2^2\) och använd \(\left(a^m\right)^n=a^{m\cdot n}\)', mt(r'4^3=(2^2)^3=2^{2\cdot3}=2^6'))]
    b = [li(r'Skriv 8 som \(2^3\) och använd \(\left(a^m\right)^n=a^{m\cdot n}\)', mt(r'8^4=(2^3)^4=2^{3\cdot4}=2^{12}'))]
    c = [li(r'Skriv 16 som \(2^4\) och använd \(\left(a^m\right)^n=a^{m\cdot n}\)', mt(r'16^2=(2^4)^2=2^{4\cdot2}=2^8'))]
    return flerdel([('', a, r'\(2^6\)', 'Hur skriver du 4 som en potens med basen 2?', ''),
                    ('', b, r'\(2^{12}\)', 'Skriv först basen 8 med basen 2.', ''),
                    ('', c, r'\(2^8\)', 'Hur många faktorer 2 finns i 16?', '')])


def u_3_77(g):
    har(g, r'a) Beräkna \(2^5\).')
    a = [li('Fem faktorer 2', mt(r'2^5=2\cdot2\cdot2\cdot2\cdot2=32'))]
    b = [li(r'Fyra faktorer \(-3\)', mt(r'(-3)^4=(-3)(-3)(-3)(-3)=81'),
            p('Ett jämnt antal negativa faktorer ger en positiv produkt.'))]
    c = [li(NEG, mt(r'10^{-3}=\frac{1}{10^3}=\frac{1}{1\,000}=0{,}001'))]
    d = flerdel([('', a, '32', 'Hur många faktorer 2 betyder exponenten 5?', ''),
                 ('', b, '81', 'Bestäm tecknet innan du räknar.', ''),
                 ('', c, '0,001', 'En negativ exponent betyder att du tar det omvända talet.', '')])
    d['t'] = p('Vilket värde har potensen?') + p(r'a) \(2^5\)<br>b) \((-3)^4\)<br>c) \(10^{-3}\)')
    return d


def u_3_140(g):
    har(g, r'a) Skriv \(a^9/a^4\)')
    a = [li(DIV, mt(r'\frac{a^9}{a^4}=a^{9-4}=a^5'))]
    b = [li('Täljare och nämnare är lika', mt(r'\frac{a^5}{a^5}=1'), p(r'Med potensregeln: \(a^{5-5}=a^0=1\).'))]
    c = [li('Fler faktorer i nämnaren', mt(r'\frac{a^3}{a^7}=a^{3-7}=a^{-4}=\frac{1}{a^4}'))]
    return flerdel([('', a, r'\(a^5\)', 'Hur många faktorer a återstår efter förkortning?', ''),
                    ('', b, '1', 'Är täljaren och nämnaren olika?', ''),
                    ('', c, r'\(a^{-4}=\frac{1}{a^4}\)', 'Finns det fler faktorer i täljaren eller i nämnaren?', '')])


def u_3_182(g):
    har(g, r'a) Beräkna \(2^{-3}\).')
    a = [li(NEG, mt(r'2^{-3}=\frac{1}{2^3}=\frac18'))]
    b = [li(r'Ta det omvända talet till \(5^2=25\)', mt(r'5^{-2}=\frac{1}{5^2}=\frac{1}{25}'))]
    c = [li(r'Det omvända talet till \(10^4\)', mt(r'10^{-4}=\frac{1}{10^4}=\frac{1}{10\,000}'))]
    return flerdel([('', a, r'\(\frac18\)', 'Vad betyder en negativ exponent?', ''),
                    ('', b, r'\(\frac{1}{25}\)', 'Kvadrera 5 och ta sedan det omvända talet.', ''),
                    ('', c, r'\(\frac{1}{10\,000}\)', r'Vad är \(10^4\)? Ta sedan det omvända talet.', '')])


def u_3_208(g):
    har(g, r'a) Skriv \(a^5/a^8\)')
    a = [li('Fler faktorer i nämnaren', mt(r'\frac{a^5}{a^8}=a^{5-8}=a^{-3}=\frac{1}{a^3}'))]
    b = [li(MULT, mt(r'4^{-1}\cdot4^3=4^{-1+3}=4^2=16'))]
    c = [li(POT, mt(r'(3^{-2})^{-1}=3^{(-2)(-1)}=3^2=9'),
            p(r'Kontroll: \(3^{-2}=\frac19\), och det omvända talet till \(\frac19\) är 9.'))]
    return flerdel([('', a, r'\(\frac{1}{a^3}\)', 'I vilken del av bråket finns de faktorer som blir kvar?', ''),
                    ('', b, '16', 'Vilken regel gäller vid multiplikation med samma bas?', ''),
                    ('', c, '9', r'Vad är \(3^{-2}\)? Vad är det omvända talet till det?', '')])


# ================================================================== förenkla uttryck
def u_3_14(g):
    har(g, r'Förenkla \((2b^3)^2\)')
    return enkel([li(r'Både 2 och \(b^3\) kvadreras: \((ab)^n=a^nb^n\)', mt(r'(2b^3)^2=2^2\cdot(b^3)^2')),
                  li(r'Potens av potens: \((b^3)^2=b^{3\cdot2}\)', mt(r'2^2\cdot b^6=4b^6'))], r'\(4b^6\)')


def u_3_46(g):
    har(g, r'Förenkla \(\frac{10a^6}{2a^2}\)')
    return enkel([li('Talfaktorerna för sig', mt(r'\frac{10}{2}=5')),
                  li(r'Potenserna för sig: \(\frac{a^m}{a^n}=a^{m-n}\)', mt(r'\frac{a^6}{a^2}=a^{6-2}=a^4'))], r'\(5a^4\)')


def u_3_48(g):
    har(g, r'Skriv \(\sqrt{x^6}\cdot x^{-1}\)')
    return enkel([li(r'Roten som potens: \(\sqrt{x^6}=x^{6/2}\)', mt(r'\sqrt{x^6}=x^3'),
                     p(r'Kontroll: \(x^3\cdot x^3=x^6\).')),
                  li(MULT, mt(r'x^3\cdot x^{-1}=x^{3+(-1)}=x^2'))], r'\(x^2\)')


def u_3_145(g):
    har(g, r'Förenkla \(\frac{x^3x^{-5}}{x^{-4}}\)')
    return enkel([li(r'Täljaren: \(x^m\cdot x^n=x^{m+n}\)', mt(r'x^3\cdot x^{-5}=x^{3+(-5)}=x^{-2}')),
                  li(r'Dela med \(x^{-4}\): \(\frac{x^m}{x^n}=x^{m-n}\)', mt(r'\frac{x^{-2}}{x^{-4}}=x^{-2-(-4)}=x^2'))],
                 r'\(x^2\)')


def u_3_180(g):
    har(g, r'Förenkla \(\frac{6x^5x^{-2}}{3x^{-1}}\)')
    return enkel([li('Talfaktorerna', mt(r'\frac63=2')),
                  li(r'x-potenserna med \(x^m\cdot x^n=x^{m+n}\) och \(\frac{x^m}{x^n}=x^{m-n}\)',
                     mt(r'\frac{x^5\cdot x^{-2}}{x^{-1}}=x^{5-2-(-1)}=x^4'))], r'\(2x^4\)')


def u_3_197(g):
    har(g, r'Skriv \(\frac{x^{11/6}}{x^{5/6}}\)')
    return enkel([li(DIV, mt(r'\frac{x^{11/6}}{x^{5/6}}=x^{\frac{11}{6}-\frac56}=x^{\frac66}=x^1'))], r'\(x\)')


def u_3_147(g):
    har(g, r'Vilket uttryck är lika med \((2a)^3\)')
    return enkel([li('Tre lika faktorer', mt(r'(2a)^3=2a\cdot2a\cdot2a')),
                  li(r'Både 2 och a upphöjs: \((ab)^n=a^nb^n\)', mt(r'2^3\cdot a^3=8a^3'),
                     p('Talet 2 ska upphöjas till 3, inte multipliceras med 3.'))], r'\(8a^3\)',
                 t=r'Förenkla \((2a)^3\).')


def u_3_148(g):
    har(g, r'Linus skriver \((x^2)^3=x^5\).')
    return enkel([li(r'Skriv \((x^2)^3\) som tre faktorer', mt(r'(x^2)^3=x^2\cdot x^2\cdot x^2=x^6')),
                  li(r'Potens av potens: \((x^a)^b=x^{a\cdot b}\)',
                     p(r'Exponenterna ska multipliceras: 2 · 3 = 6. Linus har adderat dem, och det gäller bara för '
                       r'produkten \(x^2\cdot x^3=x^5\).'))], r'\((x^2)^3=x^6\)')


def u_3_49(g):
    har(g, 'Visa lösningsstegen.')
    a = [li(DIV, mt(r'\frac{x^{5m/8}}{x^{3m/8}}=x^{\frac{5m}{8}-\frac{3m}{8}}'), mt(r'=x^{\frac{2m}{8}}=x^{m/4}'))]
    b = [li('Täljaren: fyra lika rötter multipliceras', al(r'\sqrt{x}\cdot\sqrt{x}\cdot\sqrt{x}\cdot\sqrt{x}',
                                                            r'=\left(x^{1/2}\right)^4=x^2')),
         li('Nämnaren: två lika rötter adderas', mt(r'\sqrt{x}+\sqrt{x}=2\sqrt{x}=2x^{1/2}')),
         li(DIV, mt(r'\frac{x^2}{2x^{1/2}}=\frac12x^{2-\frac12}=\frac12x^{3/2}'))]
    return dict(s=delad([facit(a, r'\(x^{m/4}\)'), facit(b, r'\(\frac12x^{3/2}\)')]),
                ledtrad=p('I b) multipliceras fyra rötter i täljaren, men två rötter adderas i nämnaren.'))


def u_3_212(g):
    har(g, r'Elin skriver \(\frac{(x^3)^2}{x^4}=x\).')
    a = [li(r'Potens av potens: \((x^3)^2=x^{3\cdot2}=x^6\)', mt(r'\frac{x^6}{x^4}=x^{6-4}=x^2')),
         li('Ett möjligt fel', p(r'Elin har adderat 3 och 2 i \((x^3)^2\) och fått \(x^5\). Då blir '
                                 r'\(\frac{x^5}{x^4}=x\).'))]
    b = [li(r'När är \(x^2=x\)?', al(r'x^2-x=0', r'x(x-1)=0'), p('Det ger x = 0 eller x = 1.')),
         li('Uttrycket måste vara definierat', p(r'För \(x=0\) är nämnaren \(x^4=0\), så uttrycket saknar värde.'))]
    return flerdel([('', a, r'\(x^2\) för \(x\ne0\)', r'Hur ska exponenterna i \((x^3)^2\) kombineras?', ''),
                    ('', b, 'Bara för x = 1', r'Lös \(x^2=x\). För vilket x blir nämnaren \(x^4\) noll?', '')])


# ================================================================== samma bas och jämförelser
def u_3_11(g):
    har(g, r'Skriv \(8^6+4^9\)')
    return enkel([li('Skriv 8 och 4 som potenser av 2', al(r'8^6=(2^3)^6=2^{18}', r'4^9=(2^2)^9=2^{18}')),
                  li('Två lika termer är två gånger termen', mt(r'2^{18}+2^{18}=2\cdot2^{18}=2^{19}'),
                     p(r'Exponenterna adderas inte vid addition: summan är inte \(2^{36}\).'))], r'\(2^{19}\)')


def u_3_13(g):
    har(g, r'\(\frac{16^x+4^{2x}}{4^x}\)')
    return enkel([li('Skriv 16 som en potens av 4', mt(r'16^x=(4^2)^x=4^{2x}')),
                  li('Täljaren har två lika termer', mt(r'4^{2x}+4^{2x}=2\cdot4^{2x}')),
                  li(r'Dela med \(4^x\)', mt(r'\frac{2\cdot4^{2x}}{4^x}=2\cdot4^{2x-x}=2\cdot4^x'))], r'\(2\cdot4^x\)')


def u_3_15(g):
    har(g, 'summan av fyra termer')
    return enkel([li('Fyra lika termer', mt(r'4\cdot\left(\frac14\right)^{n+2}')),
                  li(r'Skriv \(\frac14\) som \(4^{-1}\)', mt(r'\left(\frac14\right)^{n+2}=\left(4^{-1}\right)^{n+2}=4^{-n-2}')),
                  li(MULT, mt(r'4^1\cdot4^{-n-2}=4^{1-n-2}=4^{-n-1}'))], r'\(4^{-n-1}\)',
                 t=r'Låt \(n\) vara ett heltal. Fyra termer är alla lika med \(\left(\frac14\right)^{n+2}\). Skriv deras '
                   r'summa som en potens med basen 4.')


def u_3_45(g):
    har(g, r'\(4^{n-1}+4^{n-1}+4^{n-1}+4^{n-1}\)')
    return enkel([li('Fyra lika termer är fyra gånger termen', mt(r'4\cdot4^{n-1}')),
                  li(MULT, mt(r'4^1\cdot4^{n-1}=4^{1+n-1}=4^n'))], r'\(4^n\)',
                 t=r'Skriv \(4^{n-1}+4^{n-1}+4^{n-1}+4^{n-1}\) som en potens med basen 4. Här är \(n\) ett heltal.')


def u_3_540(g):
    har(g, r'2^x+2^x+2^x+2^x=2^{20}')
    return enkel([li('Fyra lika termer', mt(r'2^x+2^x+2^x+2^x=4\cdot2^x')),
                  li(r'Skriv 4 som \(2^2\)', mt(r'2^2\cdot2^x=2^{x+2}')),
                  li('Jämför exponenterna', al(r'2^{x+2}=2^{20}', r'x+2=20', r'x=18')),
                  li('En vanlig fälla', p(r'Summan är inte \(2^{4x}\). Potenslagarna gäller för produkter, inte för '
                                          r'summor.'))], r'\(x=18\)')


def u_3_177(g):
    har(g, r'2^{158}+2^{158}+2^{158}+2^{158}')
    return enkel([li('Fyra lika termer', mt(r'4\cdot2^{158}=2^2\cdot2^{158}=2^{160}')),
                  li('Gör exponenterna lika', al(r'2^{160}=(2^8)^{20}=256^{20}', r'3^{100}=(3^5)^{20}=243^{20}')),
                  li('Jämför', mt(r'\frac{256^{20}}{243^{20}}=\left(\frac{256}{243}\right)^{20}\gt1'),
                     p('256/243 är större än 1, och en potens av ett tal större än 1 är större än 1.'))],
                 'Kvoten är större än 1.')


def u_3_116(g):
    har(g, r'Tre positiva tal är \(A=2^{30}\)')
    return enkel([li('Skriv B och C med basen 2', al(r'B=4^{14}\cdot8=(2^2)^{14}\cdot2^3=2^{31}',
                                                     r'C=\frac{8^{10}}{2}=\frac{(2^3)^{10}}{2}=2^{29}')),
                  li('Samma bas: jämför exponenterna', mt(r'2^{29}\lt2^{30}\lt2^{31}'),
                     p('Basen 2 är större än 1, så en större exponent ger ett större tal.'))], 'C, A, B')


def u_3_118(g):
    har(g, r'Vilket tal är störst, \(4^{90}\) eller \(7^{60}\)?')
    return enkel([li('Gör exponenterna lika', p('90 och 60 är båda multiplar av 30.'),
                     al(r'4^{90}=(4^3)^{30}=64^{30}', r'7^{60}=(7^2)^{30}=49^{30}')),
                  li('Samma exponent: jämför baserna', p(r'64 är större än 49, så \(64^{30}\gt49^{30}\).'))],
                 r'\(4^{90}\)')


def u_3_193(g):
    har(g, r'Vilket tal är störst: \(5^{60}\) eller \(3^{90}\)?')
    return enkel([li('Gör exponenterna lika', p('60 och 90 är båda multiplar av 30.'),
                     al(r'5^{60}=(5^2)^{30}=25^{30}', r'3^{90}=(3^3)^{30}=27^{30}')),
                  li('Samma exponent: jämför baserna', p(r'27 är större än 25, så \(27^{30}\gt25^{30}\).'))],
                 r'\(3^{90}\)')


def u_3_181(g):
    har(g, r'Ordna talen \(9^{25}\)')
    return enkel([li('Skriv alla med basen 3', al(r'9^{25}=(3^2)^{25}=3^{50}', r'27^{17}=(3^3)^{17}=3^{51}',
                                                  r'81^{12}=(3^4)^{12}=3^{48}')),
                  li('Samma bas: jämför exponenterna', mt(r'3^{48}\lt3^{50}\lt3^{51}'))],
                 r'\(81^{12}\lt9^{25}\lt27^{17}\)')


def u_3_01(g):
    har(g, r'A_n=2^{6n}3^{2n}')
    nara((9 / 4) ** 2, 81 / 16)
    return enkel([li('Skriv talen med baserna 2 och 3', mt(r'B_n=6^{4n}=2^{4n}3^{4n}'),
                     mt(r'C_n=(2^2\cdot3)^{3n}=2^{6n}3^{3n}')),
                  li('Jämför talen med kvoter', al(r'\frac{B_n}{A_n}=\frac{3^{2n}}{2^{2n}}=\left(\frac94\right)^n',
                                                   r'\frac{C_n}{B_n}=\frac{2^{2n}}{3^{n}}=\left(\frac43\right)^n')),
                  li('Tecknet på n avgör', p(r'En bas större än 1 ger en potens som är större än 1 när \(n\gt0\), lika '
                                             r'med 1 när \(n=0\) och mindre än 1 när \(n\lt0\). Alla tre tal är positiva.'))],
                 r'\(A_n\lt B_n\lt C_n\) för \(n\gt0\), \(A_n=B_n=C_n=1\) för \(n=0\) och \(C_n\lt B_n\lt A_n\) för '
                 r'\(n\lt0\).',
                 t=r'För varje heltal \(n\) är \(A_n=2^{6n}3^{2n}\), \(B_n=6^{4n}\) och \(C_n=12^{3n}\). Bestäm '
                   r'ordningen mellan talen för alla heltal \(n\). Motivera också vad som händer när \(n\) är noll eller '
                   r'negativt.')


def u_3_47(g):
    har(g, r'\(\frac{2^{3n+1}\cdot4^{2-n}}{8^{n-1}}\)')
    return enkel([li('Skriv 4 och 8 som potenser av 2', al(r'4^{2-n}=(2^2)^{2-n}=2^{4-2n}', r'8^{n-1}=(2^3)^{n-1}=2^{3n-3}')),
                  li('Samla exponenterna', mt(r'\frac{2^{3n+1}\cdot2^{4-2n}}{2^{3n-3}}=2^{3n+1+4-2n-(3n-3)}'),
                     mt(r'=2^{8-2n}')),
                  li(r'När är \(2^k\) ett heltal?', p(r'\(2^k\) är ett heltal när \(k\ge0\) och ett bråk, till exempel '
                                                      r'\(2^{-1}=\frac12\), när \(k\lt0\).'),
                     mt(r'8-2n\ge0\ \Leftrightarrow\ n\le4'))],
                 r'\(2^{8-2n}\), som är ett heltal för alla heltal \(n\le4\).',
                 r'Skriv 4 och 8 som potenser av 2 och samla exponenterna. När är \(2^k\) ett heltal?')


def u_3_146(g):
    har(g, r'E_n=\frac{8^{2n}\cdot4^{3-n}}{2^{4n+2}}')
    return enkel([li('Skriv 8 och 4 som potenser av 2', al(r'8^{2n}=(2^3)^{2n}=2^{6n}', r'4^{3-n}=(2^2)^{3-n}=2^{6-2n}')),
                  li('Samla exponenterna', mt(r'E_n=2^{6n+6-2n-(4n+2)}=2^4=16')),
                  li('Termerna med n tar ut varandra', p('6n − 2n − 4n = 0, så exponenten är 4 för varje heltal n.'))],
                 r'\(E_n=16\) för alla heltal \(n\).')


def u_3_119(g):
    har(g, r'Visa med potensregler att \(\frac{(4^5)^2}{(2^4)^5}=1\).')
    return enkel([li('Täljaren: skriv 4 som en potens av 2', mt(r'(4^5)^2=4^{10}=(2^2)^{10}=2^{20}')),
                  li(r'Nämnaren: \(\left(a^m\right)^n=a^{m\cdot n}\)', mt(r'(2^4)^5=2^{20}')),
                  li('Lika täljare och nämnare', mt(r'\frac{2^{20}}{2^{20}}=1'))], 'Kvoten är 1.')


def u_3_141(g):
    har(g, r'Skriv \(\frac{6^2-2^2}{2^8}\)')
    return enkel([li('Räkna ut täljaren först', mt(r'6^2-2^2=36-4=32=2^5'),
                     p(r'Potensreglerna gäller inte för en skillnad: \(6^2-2^2\) är inte \(4^2\).')),
                  li(DIV, mt(r'\frac{2^5}{2^8}=2^{5-8}=2^{-3}'))], r'\(2^{-3}\)')


def u_3_51(g):
    har(g, r'Visa med räkneregler för potenser att \(16^{\frac{3}{4}}=8\).')
    return enkel([li('Skriv 16 som en potens av 2', mt(r'16=2^4')),
                  li(POT, mt(r'16^{3/4}=\left(2^4\right)^{3/4}=2^{4\cdot\frac34}=2^3=8'))], r'\(16^{3/4}=8\)')


# ================================================================== ekvationer med exponenter
def u_3_120(g):
    har(g, r'Bestäm \(a\) så att sambandet')
    return enkel([li(r'Förenkla täljaren: \((5^4)^3=5^{12}\)', mt(r'\frac{5^{12}}{5^{2a}}=5^{12-2a}')),
                  li(r'Bara exponenten 0 ger 1: \(5^0=1\)', al(r'12-2a=0', r'a=6'))], r'\(a=6\)')


def u_3_122(g):
    har(g, r'Bestäm \(x\) om \((2^4)^5\cdot(3^5)^4=6^{4x}\).')
    return enkel([li(POT, mt(r'(2^4)^5\cdot(3^5)^4=2^{20}\cdot3^{20}')),
                  li(r'Samma exponent: \(a^n\cdot b^n=(ab)^n\)', mt(r'2^{20}\cdot3^{20}=6^{20}')),
                  li('Jämför exponenterna', al(r'6^{4x}=6^{20}', r'4x=20', r'x=5'))], r'\(x=5\)')


def u_3_144(g):
    har(g, r'\(2^p\cdot2^q=2^{10}\)')
    return enkel([li(r'Samma bas multipliceras: \(2^p\cdot2^q=2^{p+q}\)', mt(r'2^{p+q}=2^{10}\ \Leftrightarrow\ p+q=10')),
                  li(r'Lista paren med \(1\le p\le q\)', p('(1; 9), (2; 8), (3; 7), (4; 6) och (5; 5). Med p = 6 blir '
                                                           'q = 4, som är mindre än p.'))], '5 par')


def u_3_214(g):
    har(g, r'\((2^p)^q=2^{12}\)')
    return enkel([li(r'Potens av potens: \((2^p)^q=2^{pq}\)', mt(r'pq=12')),
                  li(r'Samma bas multipliceras: \(2^p\cdot2^q=2^{p+q}\)', mt(r'p+q=8')),
                  li('Pröva faktorparen till 12', p('1 + 12 = 13, 2 + 6 = 8 och 3 + 4 = 7. Bara 2 och 6 har summan 8.'))],
                 '2 och 6')


def u_3_206(g):
    har(g, r'Om \(a^{\frac{2}{3}}=16\)')
    return enkel([li(r'Sätt \(t=a^{1/3}\)', mt(r'a^{2/3}=\left(a^{1/3}\right)^2=t^2')),
                  li('Lös ekvationen', mt(r't^2=16\ \Rightarrow\ t=4'),
                     p(r'Eftersom \(a\gt0\) är \(t\gt0\), så \(t=-4\) är inte möjligt.')),
                  li(r'Från \(a^{1/3}\) till \(a\)', mt(r'a=\left(a^{1/3}\right)^3=4^3=64'))],
                 r'\(a^{1/3}=4\) och \(a=64\)')


# ================================================================== negativa exponenter, noll och rötter
def u_3_149(g):
    har(g, 'Vilket par anger x respektive')
    return enkel([li('Det positiva tal vars kvadrat är 25', mt(r'x=5')),
                  li(r'Sätt in \(x=5\) i roten', mt(r'\sqrt{x}=\sqrt5'))], r'\(x=5\) och \(\sqrt{x}=\sqrt5\)',
                 t=r'För \(x\gt0\) gäller \(x^2=25\). Bestäm \(x\) och \(\sqrt{x}\).')


def u_3_210(g):
    har(g, r'Theo påstår att \(\sqrt{a^2}=a\)')
    return enkel([li('Pröva med ett negativt tal', mt(r'\sqrt{(-3)^2}=\sqrt9=3'),
                     p('Svaret är 3, inte −3. Likheten gäller alltså inte för a = −3.')),
                  li('Kvadratroten är aldrig negativ', mt(r'\sqrt{a^2}=|a|'),
                     p(r'Det är a när \(a\ge0\) och \(-a\) när \(a\lt0\).'))],
                 'Det gäller för a ≥ 0; roten är aldrig negativ.')


# ================================================================== grundpotensform
def u_3_50(g):
    har(g, r'Beräkna \((4\cdot10^5)(3\cdot10^{-2})\).')
    return enkel([li('Talfaktorer och tiopotenser för sig', mt(r'4\cdot3=12'), mt(r'10^5\cdot10^{-2}=10^{5+(-2)}=10^3')),
                  li(r'Grundpotensform: talfaktorn ska vara mellan 1 och 10', mt(r'12\cdot10^3=1{,}2\cdot10\cdot10^3'),
                     mt(r'=1{,}2\cdot10^4'))], r'\(1{,}2\cdot10^4\)')


def u_3_404(g):
    har(g, r'Beräkna \((3{,}0\cdot10^5)(4{,}0\cdot10^{-3})\).')
    return enkel([li('Mängden per minut gånger antalet minuter', mt(r'4{,}0\cdot10^{-3}\cdot3{,}0\cdot10^5')),
                  li('Talfaktorer och tiopotenser för sig', mt(r'4{,}0\cdot3{,}0=12'), mt(r'10^{-3}\cdot10^5=10^2')),
                  li(r'Grundpotensform: \(a\cdot10^n\) med \(1\le a\lt10\)', mt(r'12\cdot10^2=1{,}2\cdot10^3'),
                     p('Det är 1 200 liter.'))], r'\(1{,}2\cdot10^3\) liter',
                 'Hur räknar du ut den totala mängden om du vet mängden per minut och antalet minuter?',
                 r'En kran droppar \(4{,}0\cdot10^{-3}\) liter vatten per minut. Hur mycket vatten droppar det under '
                 r'\(3{,}0\cdot10^5\) minuter?')


def u_3_405(g):
    har(g, r'Beräkna \(\frac{8{,}4\cdot10^7}{2{,}0\cdot10^3}\).')
    return enkel([li(r'Talfaktorer och tiopotenser för sig: \(\frac{a^m}{a^n}=a^{m-n}\)', mt(r'\frac{8{,}4}{2{,}0}=4{,}2'),
                     mt(r'\frac{10^7}{10^3}=10^{7-3}=10^4'))], r'\(4{,}2\cdot10^4\)')


def u_3_78(g):
    har(g, r'Beräkna \((2\cdot10^3)^3\).')
    return enkel([li(r'Båda faktorerna upphöjs: \((ab)^n=a^nb^n\)', mt(r'(2\cdot10^3)^3=2^3\cdot(10^3)^3')),
                  li(r'Beräkna: \((10^3)^3=10^{3\cdot3}\)', mt(r'2^3\cdot10^9=8\cdot10^9'))], r'\(8\cdot10^9\)')


def u_3_205(g):
    har(g, 'Skriv talet 0,000072 i grundpotensform.')
    return enkel([li(r'Grundpotensform: \(a\cdot10^n\) med \(1\le a\lt10\)',
                     p('Flytta decimaltecknet fem steg åt höger, så att talfaktorn blir 7,2.'),
                     mt(r'0{,}000072=7{,}2\cdot10^{-5}'))], r'\(7{,}2\cdot10^{-5}\)',
                 'Hur många steg måste decimaltecknet flyttas för att talet ska bli 7,2? Åt vilket håll?')


def u_3_406(g):
    har(g, r'Skriv \(4{,}6\cdot10^{-7}\) i decimalform.')
    return enkel([li(r'\(10^{-7}\) flyttar decimaltecknet sju steg åt vänster', mt(r'4{,}6\cdot10^{-7}=0{,}00000046'))],
                 '0,00000046')


def u_3_407(g):
    har(g, r'Talet \(6{,}3\cdot10^n\) är lika med 63 000')
    return enkel([li('Hur många gånger större än 6,3 är 63 000?', mt(r'\frac{63\,000}{6{,}3}=10\,000=10^4'))],
                 r'\(n=4\)')


def u_3_196(g):
    har(g, 'Vilken ordning gäller från minst till störst?')
    return enkel([li('Skriv potenserna i decimalform', al(r'10^{-2}=0{,}01', r'10^{-1}=0{,}1', r'10^0=1', r'10^1=10'))],
                 r'\(10^{-2},\ 10^{-1},\ 10^0,\ 10^1\)',
                 t=r'Ordna \(10^1\), \(10^{-2}\), \(10^0\) och \(10^{-1}\) från det minsta till det största.')


def u_3_142(g):
    har(g, r'a) En bakterie är \(2\cdot10^{-6}\) m lång.')
    lika(5000 * 2, 10 ** 4)
    intro = r'En bakterie är \(2\cdot10^{-6}\) m lång.'
    a = [li(r'\(10^{-6}\) är en miljondel', mt(r'2\cdot10^{-6}=2\cdot0{,}000001=0{,}000002'))]
    b = [li('Multiplicera antalet med längden', mt(r'5\,000\cdot2\cdot10^{-6}=10\,000\cdot10^{-6}')),
         li(r'Skriv \(10\,000\) som \(10^4\)', mt(r'10^4\cdot10^{-6}=10^{-2}=0{,}01'))]
    c = [li('En meter är 100 cm', mt(r'0{,}01\cdot100=1'))]
    d = flerdel([('Skriv längden i meter i decimalform.', a, '0,000002 m', 'Hur skrivs två miljondelar i decimalform?', ''),
                 ('5 000 bakterier läggs på rad utan mellanrum. Hur lång blir raden i meter?', b, '0,01 m',
                  'Hur räknar du ut längden av många lika långa delar?', ''),
                 ('Hur lång är raden i centimeter?', c, '1 cm', 'Hur många centimeter går det på en meter?', '')],
                intro=intro, ledtrad='I b) multiplicerar du antalet med längden. I c) går det 100 cm på en meter.')
    d['delar'][2]['t'] = p(intro) + p('Raden av 5 000 bakterier är 0,01 m lång. Hur lång är raden i centimeter?')
    return d


def u_3_143(g):
    har(g, r'Ljuset färdas med farten \(3{,}0\cdot10^8\) m/s.')
    a = [li(r'Sträckan: \(s=v\cdot t\), där en minut är 60 s', mt(r's=3{,}0\cdot10^8\cdot60=180\cdot10^8')),
         li('Grundpotensform', mt(r'180\cdot10^8=1{,}8\cdot10^{10}'))]
    b = [li(r'Tiden: \(t=\frac{s}{v}\)', mt(r't=\frac{1{,}5\cdot10^{11}}{3{,}0\cdot10^8}=0{,}5\cdot10^3=500')),
         li('Från sekunder till minuter', mt(r'\frac{500}{60}\approx8{,}3'))]
    c = [li('Ljuset är på väg i drygt åtta minuter',
            p('Det ljus vi ser lämnade solen för drygt åtta minuter sedan. Vi ser alltså solen som den såg ut då.'))]
    return dict(s=delad([facit(a, r'\(1{,}8\cdot10^{10}\) m'), facit(b, 'Cirka 8,3 minuter'),
                         facit(c, 'Påståendet stämmer.')]))


def u_3_171(g):
    har(g, r'Jorden har massan \(5{,}97\cdot10^{24}\) kg')
    nara(5.97e24 / 7.35e22, 81.22, 0.01)
    nara(5.97e24 + 7.35e22, 6.0435e24, 1e20)
    a = [li('Jämför tiopotenserna', p(r'Jordens massa är större än \(10^{24}\) kg. Månens massa är mindre än '
                                      r'\(10^{23}\) kg, eftersom 7,35 är mindre än 10.'))]
    b = [li('”Gånger så stor” är en kvot', al(r'\frac{5{,}97\cdot10^{24}}{7{,}35\cdot10^{22}}',
                                              r'=\frac{5{,}97}{7{,}35}\cdot10^{2}\approx81{,}2'))]
    c = [li(r'Skriv båda massorna med \(10^{24}\)', mt(r'7{,}35\cdot10^{22}=0{,}0735\cdot10^{24}')),
         li('Addera talfaktorerna', mt(r'(5{,}97+0{,}0735)\cdot10^{24}'), mt(r'\approx6{,}04\cdot10^{24}'))]
    return dict(s=delad([facit(a, 'Jordens massa'), facit(b, 'Cirka 81 gånger så stor'),
                         facit(c, r'Cirka \(6{,}04\cdot10^{24}\) kg')]))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
