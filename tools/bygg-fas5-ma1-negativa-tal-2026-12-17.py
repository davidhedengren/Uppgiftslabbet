r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `negativa_tal` (2026-12-17).

Ändringar:
- Sju resonemangsuppgifter (0.101, 0.107, 0.110, 0.116, 0.119, 0.122, 0.590) hade facit utan rubriker. Nu har
  varje steg en rubrik som säger vad som visas, och 0.107 skrev ”Elevens” fast eleven heter Jonna.
- Mallrubriker som ”Räkna från vänster”, ”Parentesen först”, ”Räkna”, ”Addera”, ”Subtrahera”, ”Multiplicera” och
  ”Den andra potensen” visar nu uppgiftens egna tal. 0.62 skrev ”Elevens fel” fast eleven heter Hugo.
- Rader med två eller tre beräkningar efter varandra (\qquad) är uppdelade på egna rader för mobilen.
- Delade ledtrådar är ersatta med egna: 0.02, 0.699–0.703, 0.1082–0.1084, 0.1121–0.1123 och delkorten i
  0.1302–0.1317 (”Räkna först utan tecken …” stod i nio delkort och ”Att subtrahera ett negativt tal …” i åtta).
- ”Svara med (a;b).” i 0.1121–0.1123 står nu i kgInstruktion. Facit förklarar varför varje negativt a fungerar.
- 0.407 och 0.408 var nästan samma uppgifter som 0.316 (hiss) och 0.318 (dykare). Nu handlar de om poäng i en
  frågesport och vattennivån vid en brygga. 0.316 har en enklare text.
- Låsta värden behålls: 0.02 (svar och nivåer), 0.62 (texten), 0.1121 (format, villkor, ”många rätta svar”),
  rubrikerna i 0.1302–0.1387 har siffror (ma1-kap0-mangdtraning-2026-11-06), alternativen i 0.77–0.98, 0.322 och 0.879.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-negativa-tal-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, delad  # noqa: E402
from fas5_hjalp import har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'negativa_tal'
RAD = r'\]</div><div class="facit-matte">\['  # bryter en formelrad i två rader


def ers(g, **par):
    r"""Byt text i facit. Nyckeln `_` gäller facit i en uppgift utan delar, `a`, `b` … gäller delfacit. I uppgifter med
    delar byggs huvudfacit om av delfacit, eftersom de gamla huvudfacit ibland hade andra radbrytningar än delarna.
    Varje gammal text måste finnas exakt en gång där den byts."""
    if '_' in par:
        assert not g.get('spelDelar'), g['id']
        s = g['s']
        for o, n in par['_']:
            assert s.count(o) == 1, (g['id'], o)
            s = s.replace(o, n)
        return dict(s=s)
    delar = [{} for _ in g['spelDelar']]
    for et, byten in par.items():
        i = 'abcdefgh'.index(et)
        d = g['spelDelar'][i]['s']
        for o, n in byten:
            assert d.count(o) == 1, (g['id'], et, o)
            d = d.replace(o, n)
        delar[i]['s'] = d
    nya = [dd.get('s', gd['s']) for dd, gd in zip(delar, g['spelDelar'])]
    assert all(x.startswith('<div class="facit-v2 facit-stegvis"><ol') for x in nya), g['id']
    return dict(s=delad(nya), delar=delar)


def rub(gammal, ny):
    return (f'<p class="facit-rubrik">{gammal}</p>', f'<p class="facit-rubrik">{ny}</p>')


def lt_delar(g, **lt):
    """Nya ledtrådar för de namngivna delkorten; övriga lämnas orörda. Huvudledtråden byggs om av delarnas ledtrådar."""
    delar, rader = [], []
    for d in g['spelDelar']:
        e = d['etikett']
        if e in lt:
            delar.append(dict(ledtrad=p(lt[e])))
            text = lt[e]
        else:
            delar.append({})
            gammal = d['ledtrad']
            assert gammal.startswith('<p>') and gammal.endswith('</p>') and gammal.count('<p>') == 1, (g['id'], e)
            text = gammal[3:-4]
        rader.append(f'<p><strong>{e})</strong> {text}</p>')
    return dict(ledtrad=''.join(rader), delar=delar)


# --- Resonemang: rubriker i facit -------------------------------------------------------------------------------

def u_0_101(g):
    har(g, 'Två tal har negativ summa. Måste båda talen vara negativa?')
    steg = [li(r'Ett motexempel: \(3+(-8)\)', mt(r'3+(-8)=-5'),
               p('Summan är negativ fast 3 är positivt. Båda talen behöver alltså inte vara negativa.')),
            li(r'Skriv talen som \(p\) och \(-q\), där \(p\) och \(q\) är positiva', mt(r'p+(-q)=p-q')),
            li(r'\(p-q\) är negativt när \(q\gt p\)',
               p('Summan blir negativ när det negativa talet ligger längre från noll än det positiva talet.'))]
    return enkel(steg, r'Nej, till exempel är \(3+(-8)=-5\). Summan av ett positivt och ett negativt tal är negativ '
                       'när det negativa talet ligger längre från noll än det positiva.')


def u_0_107(g):
    har(g, 'Jonna säger: ”0 ÷ (−4) och (−4) ÷ 0 blir båda 0.”')
    steg = [li(r'Kontrollera \(0\div(-4)\) med multiplikation', mt(r'0\div(-4)=0'),
               p(r'Det stämmer, eftersom \((-4)\cdot0=0\).')),
            li(r'Kontrollera \((-4)\div0\) på samma sätt',
               p(r'Om kvoten vore \(x\) skulle \(0\cdot x\) bli \(-4\). Men noll gånger ett tal blir alltid 0.')),
            li('Division med 0 är inte definierad', p(r'Därför har \((-4)\div0\) inget värde.'))]
    return enkel(steg, r'Jonna har rätt om \(0\div(-4)=0\) men fel om \((-4)\div0\), som inte är definierat.')


def u_0_110(g):
    har(g, 'Sam säger: ”När man subtraherar blir svaret alltid mindre.”')
    steg = [li(r'Motexempel: \(2-(-3)\)', mt(r'2-(-3)=2+3=5'), p('5 är större än 2, så svaret blev inte mindre.')),
            li(r'\(b\) positivt: \(a-b\lt a\)', p(r'Man går \(b\) steg åt vänster från \(a\).')),
            li(r'\(b=0\): \(a-0=a\)', p('Värdet ändras inte.')),
            li(r'\(b\) negativt: \(a-b\gt a\)',
               p(r'Att dra bort ett negativt tal är att lägga till det motsatta talet \(-b\), som är positivt. '
                 r'Det gäller oavsett tecknet på \(a\).'))]
    return enkel(steg, r'Till exempel är \(2-(-3)=5\). \(a-b\) är mindre än \(a\) när \(b\gt0\), lika med \(a\) när '
                       r'\(b=0\) och större än \(a\) när \(b\lt0\).')


def u_0_116(g):
    har(g, 'Förklara varför (−3) · (−4) = 12')
    steg = [li(r'Eftersom \(4+(-4)=0\) blir produkten med \(-3\) noll', mt(r'(-3)\cdot\bigl(4+(-4)\bigr)=0')),
            li(r'Distributiva lagen: \(-3\) multipliceras med båda termerna', mt(r'(-3)\cdot4+(-3)\cdot(-4)=0')),
            li(r'Den första produkten är känd: \((-3)\cdot4=-12\)', mt(r'-12+(-3)\cdot(-4)=0')),
            li(r'Bara 12 ger summan 0 tillsammans med \(-12\)', mt(r'(-3)\cdot(-4)=12'))]
    return enkel(steg, r'\((-3)\cdot(-4)\) måste ta ut \(-12\) så att summan blir 0. Därför är '
                       r'\((-3)\cdot(-4)=12\).')


def u_0_119(g):
    har(g, 'Förklara varför (−a) · (−b) = ab genom att utgå från b + (−b) = 0')
    steg = [li(r'Eftersom \(b+(-b)=0\) blir produkten med \(-a\) noll', mt(r'(-a)\bigl(b+(-b)\bigr)=0')),
            li(r'Distributiva lagen: \(-a\) multipliceras med båda termerna', mt(r'(-a)b+(-a)(-b)=0')),
            li(r'Den första termen är \((-a)b=-ab\)', mt(r'-ab+(-a)(-b)=0')),
            li(r'Termen som tar ut \(-ab\) måste vara \(ab\)', mt(r'(-a)(-b)=ab'))]
    return enkel(steg, r'\((-a)(-b)\) måste ta ut \(-ab\) så att summan blir 0, alltså är \((-a)(-b)=ab\).')


def u_0_122(g):
    har(g, 'Talen a och b uppfyller a &lt; b. Vilket är störst av −a och −b?')
    steg = [li(r'\(a\lt b\) betyder att \(b-a\) är positivt', mt(r'b-a\gt0')),
            li(r'Jämför \(-a\) och \(-b\) med en subtraktion', mt(r'(-a)-(-b)=b-a\gt0')),
            li(r'Skillnaden är positiv, så \(-a\) är störst', mt(r'-a\gt-b')),
            li('På tallinjen speglas talen i noll',
               p(r'Speglingen vänder ordningen. Resonemanget använder inte talens tecken, så det gäller även när '
                 r'\(a\) är negativt och \(b\) positivt.'))]
    return enkel(steg, r'\(-a\) är störst, eftersom \((-a)-(-b)=b-a\gt0\) för alla \(a\lt b\).')


def u_0_590(g):
    har(g, 'Två heltal har summan −10. Hur stor kan deras produkt som mest bli?')
    steg = [li('Summan −10: ju närmare varandra talen ligger, desto större produkt',
               p(r'Paren \(-1\) och \(-9\), \(-3\) och \(-7\) samt \(-5\) och \(-5\) ger 9, 21 och 25.'),
               mt(r'(-5)\cdot(-5)=25')),
            li(r'Generellt med \(a+b=-N\): kvadreringsreglerna ger \(4ab\)', mt(r'4ab=(a+b)^2-(a-b)^2'),
               mt(r'4ab=N^2-(a-b)^2')),
            li(r'Produkten är störst när \((a-b)^2\) är minst', p('Talen ska alltså ligga så nära varandra som möjligt.')),
            li(r'Jämnt \(N\): talen kan vara lika', mt(r'a=b=-\tfrac{N}{2}'), mt(r'ab=\tfrac{N^2}{4}')),
            li(r'Udda \(N\): minsta skillnaden är 1', mt(r'a=-\tfrac{N-1}{2}\ \text{och}\ b=-\tfrac{N+1}{2}'),
               mt(r'ab=\tfrac{N^2-1}{4}')),
            li(r'Ingen minsta produkt: välj \(a=k\) och \(b=-N-k\)', mt(r'ab=k(-N-k)=-k(N+k)'),
               p(r'När det positiva heltalet \(k\) växer blir produkten hur negativ som helst.'))]
    return enkel(steg, r'För summan −10 är största produkten 25 (\(-5\) och \(-5\)), men produkten kan bli hur negativ '
                       r'som helst. Största produkten är \(N^2/4\) för jämna \(N\) och \((N^2-1)/4\) för udda \(N\).')


# --- Mallrubriker och breda rader --------------------------------------------------------------------------------

def u_0_02(g):
    har(g, r'd) \(-5-(-9)+(-6)\)')
    return lt_delar(g, b='Räkna 6 − 14 först. Hamnar du över eller under noll?',
                               c='Två steg åt vänster i rad och sedan 12 åt höger. Var hamnar du efter −3 − 7?',
                               d='Skriv om −(−9) och +(−6) innan du räknar.')


def u_0_08(g):
    har(g, r'a) \(-4-(-7)+2\)')
    return ers(g, a=[rub('Räkna från vänster', '−4 + 7 först, sedan + 2'), (r'=3,\qquad 3+2', '=3' + RAD + '3+2')],
               b=[rub('Räkna från vänster', '8 + 3 först, sedan − 15'), (r'=11,\qquad 11-15', '=11' + RAD + '11-15')],
               c=[rub('Räkna från vänster', '−11 + 5 först, sedan + 9'), (r'=-6,\qquad -6+9', '=-6' + RAD + '-6+9')])


def u_0_11(g):
    har(g, r'a) \(-5+(-8)-(-6)\)')
    return ers(g, a=[rub('Plus ett negativt tal blir minus, minus ett negativt tal blir plus',
                         '+(−8) blir − 8 och −(−6) blir + 6'),
                     rub('Räkna från vänster', '−5 − 8 först, sedan + 6'), (r'=-13,\qquad -13', '=-13' + RAD + '-13')],
               b=[rub('Räkna från vänster', '9 − 12 först, sedan + 7'), (r'=-3,\qquad -3+7', '=-3' + RAD + '-3+7')],
               c=[rub('Räkna från vänster', '−14 − 3 först, sedan + 20'), (r'=-17,\qquad -17', '=-17' + RAD + '-17')])


def u_0_20(g):
    har(g, r'b) \(7-2\cdot6\)')
    return ers(g, b=[rub('Multiplikationen först', 'Multiplikationen 2 · 6 görs före subtraktionen')])


def u_0_23(g):
    har(g, r'a) \((-2)(5-8)+4\)')
    return ers(g, a=[rub('Parentesen först', 'Parentesen först: 5 − 8')],
               b=[rub('Parentesen först', 'Parentesen först: −4 + 1')],
               c=[rub('Parentesen först', 'Parentesen först: 2 − 6')])


def u_0_26(g):
    har(g, r'a) \(-4-3\cdot(-5)+2\)')
    return ers(g, a=[rub('Räkna från vänster', '−4 + 15 först, sedan + 2'), (r'=11,\qquad 11+2', '=11' + RAD + '11+2')],
               b=[rub('Sätt in produkten och räkna från vänster', 'Sätt in −14 och räkna från vänster')])


def u_0_35(g):
    har(g, r'a) \(-2{,}8-(-0{,}9)+0{,}4\)')
    return ers(g, a=[(r'+0{,}4=-2{,}8+0{,}9', r'+0{,}4' + RAD + r'=-2{,}8+0{,}9'),
                     rub('Räkna från vänster', '−2,8 + 0,9 först, sedan + 0,4'),
                     (r'=-1{,}9,\qquad -1{,}9', '=-1{,}9' + RAD + '-1{,}9')],
               b=[(r'+0{,}6=1{,}3-2{,}7', r'+0{,}6' + RAD + r'=1{,}3-2{,}7'),
                  rub('Räkna från vänster', '1,3 − 2,7 först, sedan + 0,6'),
                  (r'=-1{,}4,\qquad -1{,}4', '=-1{,}4' + RAD + '-1{,}4')])


def u_0_41(g):
    har(g, r'a) \((-6)\cdot(-2)-5+1\)')
    return ers(g, a=[rub('Räkna från vänster', '12 − 5 först, sedan + 1')],
               b=[rub('Räkna från vänster', '−5 + 3 först, sedan − 2'), (r'=-2,\qquad -2-2', '=-2' + RAD + '-2-2')],
               c=[rub('Den inre parentesen först', 'Den inre parentesen först: 4 + (−7)')])


def u_0_44(g):
    har(g, r'a) \((-15+3)(-2)-5\)')
    return ers(g, a=[rub('Parentesen först', 'Parentesen först: −15 + 3')],
               c=[rub('Parentesen först', 'Parentesen först: 7 − 12')])


def u_0_53(g):
    har(g, r'a) \((-1)\cdot7+4\)')
    return ers(g, a=[rub('Att multiplicera med −1 byter tecken på talet', '(−1) · 7 byter tecken på 7')],
               b=[rub('Att multiplicera med −1 byter tecken på talet', '(−1) · (−12) byter tecken på −12')])


def u_0_128(g):
    har(g, r'a) \((-1)\cdot7\)')
    return ers(g, a=[rub('Att multiplicera med −1 ger det motsatta talet', 'Det motsatta talet till 7 är −7')],
               b=[rub('Att multiplicera med −1 ger det motsatta talet', 'Det motsatta talet till −12 är 12')])


def u_0_62(g):
    har(g, r'Hugo räknar \(-4-3\cdot(-5)\) från vänster')
    return ers(g, _=[rub('Elevens fel', 'Hugos fel'), ('<p>Eleven räknade', '<p>Hugo räknade')])


def u_0_86(g):
    har(g, 'Vilken av divisionerna går inte att utföra?')
    return ers(g, _=[(r'\frac{0}{-5}=0,\qquad \frac{-5}{1}=-5,\qquad \frac{-5}{-5}=1',
                      r'\frac{0}{-5}=0' + RAD + r'\frac{-5}{1}=-5' + RAD + r'\frac{-5}{-5}=1')])


def u_0_95(g):
    har(g, 'En hiss står på våning −3.')
    return ers(g, _=[rub('Följ förflyttningarna', '8 upp, 12 ner och 5 upp från våning −3'),
                     (r'-3+8=5,\qquad5-12=-7,\qquad-7+5=-2.', '-3+8=5' + RAD + '5-12=-7' + RAD + '-7+5=-2')])


def u_0_98(g):
    har(g, 'För två tal gäller att a &lt; b &lt; 0.')
    return ers(g, _=[(r'\frac{1}{3},\qquad \frac{a}{b}', r'\frac{1}{3}' + RAD + r'\frac{a}{b}')])


def u_0_131(g):
    har(g, r'Vilket räknetecken ska stå i rutan för att likheten \(-6\,\square\,(-2)=3\) ska stämma?')
    return ers(g, _=[(r'-6+(-2)=-8,\qquad -6-(-2)=-4', '-6+(-2)=-8' + RAD + '-6-(-2)=-4'),
                     (r'(-6)\cdot(-2)=12,\qquad (-6)\div(-2)=3', r'(-6)\cdot(-2)=12' + RAD + r'(-6)\div(-2)=3'),
                     rub('Bara division ger 3', r'Bara \((-6)\div(-2)\) ger 3')])


def u_0_319(g):
    har(g, 'Temperaturen är 2 °C och sjunker först 5 °C.')
    return ers(g, _=[rub('Räkna en sänkning i taget', 'Först 5 grader ned, sedan 4 till'),
                     (r'2-5=-3,\qquad -3-4=-7', '2-5=-3' + RAD + '-3-4=-7')])


def u_0_322(g):
    har(g, 'Vilket uttryck har värdet −16?')
    return ers(g, _=[rub('Beräkna varje uttryck', 'Skriv varje potens som en produkt'),
                     rub('Välj det som blir −16', r'Bara \(-4^2\) blir −16')])


def u_0_323(g):
    har(g, r'Beräkna \((-2)^4-3^2\).')
    return ers(g, _=[rub('Fyra negativa faktorer ger positiv produkt', r'\((-2)^4\): fyra negativa faktorer ger positiv produkt'),
                     rub('Den andra potensen', r'\(3^2\) är en vanlig kvadrat'),
                     rub('Subtrahera', 'Subtrahera: 16 − 9')])


def u_0_324(g):
    har(g, r'Beräkna \(-(-3)^2+2^3\).')
    return ers(g, _=[rub('Den andra potensen', r'Potensen \(2^3\)'), rub('Addera', 'Addera: −9 + 8')])


def u_0_699(g):
    har(g, r'Beräkna \(-7+12\).')
    d = ers(g, _=[rub('Räkna', 'Sju steg till 0 och fem steg till')])
    d['ledtrad'] = p('Hur många av de 12 stegen åt höger behövs för att nå noll?')
    return d


def u_0_700(g):
    har(g, r'Beräkna \(-3-8\).')
    d = ers(g, _=[rub('Räkna', 'Tre steg till −3 från noll och åtta steg till')])
    d['ledtrad'] = p('Du står redan under noll och går ännu längre åt vänster. Hur långt från noll hamnar du?')
    return d


def u_0_701(g):
    har(g, r'Beräkna \(6-(-4)\).')
    d = ers(g, _=[rub('Addera', 'Addera: 6 + 4')])
    d['ledtrad'] = p('Tänk dig att du har 6 kr och att en skuld på 4 kr stryks. Hur mycket har du då?')
    return d


def u_0_702(g):
    har(g, r'Beräkna \((-4)\cdot(-6)\).')
    return dict(ledtrad=p('Båda faktorerna är negativa. Vilket tecken får produkten?'))


def u_0_703(g):
    har(g, r'Beräkna \(-24/(-3)\).')
    return dict(ledtrad=p(r'Vilket tal gånger \(-3\) blir \(-24\)?'))


def u_0_80(g):
    har(g, 'Vilket påstående om 7 − (−3) stämmer?')
    return ers(g, _=[rub('Att dra bort ett negativt tal är samma sak som att lägga till det positiva',
                         'Att dra bort −3 är samma sak som att lägga till 3'),
                     rub('Addera', 'Addera: 7 + 3'), rub('Kontrollera med addition', 'Kontroll: 10 + (−3) ska bli 7')])


def u_0_872(g):
    har(g, r'Beräkna \(-2\cdot(-3)^2-(-2)^3\).')
    return ers(g, _=[rub('Potenserna först', r'Potenserna först: \((-3)^2\) och \((-2)^3\)'),
                     (r'(-3)^2=9,\qquad (-2)^3=-8', '(-3)^2=9' + RAD + '(-2)^3=-8'),
                     rub('Multiplicera', 'Multiplicera: −2 · 9')])


def u_0_875(g):
    har(g, r'Beräkna \((-1)^{15}+(-1)^{20}-(-1)^{7}\).')
    return ers(g, _=[rub('Sätt in värdena', 'Sätt in −1, 1 och −1')])


def u_0_880(g):
    har(g, 'Två tal har summan \\(-5\\).')
    return ers(g, _=[(r'x+y=-5,\qquad x-y=11', 'x+y=-5' + RAD + 'x-y=11')])


def u_0_1069(g):
    har(g, r'Två tal har produkten \(-12\) och summan 1.')
    return ers(g, _=[(r'4\cdot(-3)=-12,\qquad 4+(-3)=1', r'4\cdot(-3)=-12' + RAD + '4+(-3)=1')])


def u_0_882(g):
    har(g, r'Beräkna summan \(1-2+3-4+5-6+\ldots+99-100\).')
    return ers(g, _=[rub('Multiplicera', '50 par med värdet −1 vardera')])


def u_0_1066(g):
    har(g, r'Beräkna \(a^2-2ab+b^2\) när \(a=-3\) och \(b=4\).')
    return ers(g, _=[rub('Addera', 'Addera termerna: 9 + 24 + 16')])


# --- Provvarianter: samma sammanhang, egna rubriker och ledtrådar ---------------------------------------------

def u_0_1082(g):
    har(g, 'Temperaturen i ett kallt förråd är −5 °C på morgonen.')
    d = ers(g, _=[rub('Ökningen läggs till', 'Ökningen 12 °C läggs till −5 °C'),
                  rub('Minskningen dras bort', 'Sänkningen 8 °C dras bort')])
    d['ledtrad'] = p('Når temperaturen över noll när den stiger 12 grader från −5 °C?')
    return d


def u_0_1083(g):
    har(g, 'Temperaturen i en frys är −12 °C på morgonen.')
    d = ers(g, _=[rub('Ökningen läggs till', 'Ökningen 7 °C läggs till −12 °C'),
                  rub('Minskningen dras bort', 'Sänkningen 5 °C dras bort')])
    d['ledtrad'] = p('Räcker en ökning på 7 grader för att nå noll från −12 °C?')
    return d


def u_0_1084(g):
    har(g, 'Temperaturen utomhus är −8 °C på morgonen.')
    d = ers(g, _=[rub('Ökningen läggs till', 'Ökningen 11 °C läggs till −8 °C'),
                  rub('Minskningen dras bort', 'Sänkningen 6 °C dras bort')])
    d['ledtrad'] = p('Skriv ökningen med plustecken och sänkningen med minustecken: −8 + 11 − 6.')
    return d


def _talpar(g, a_txt, steg, svar, lt):
    t = g['t']
    gammal = r' Svara med \((a;b)\).'
    assert t.count(gammal) == 1, g['id']
    return enkel(steg, svar, lt, t=t.replace(gammal, ''), kgInstruktion=r'Svara med \((a;b)\).')


def u_0_1121(g):
    har(g, r'Välj två negativa tal \(a\) och \(b\) så att \(a-b=6\).')
    steg = [li(r'\(a-b=6\) betyder att \(b\) ligger 6 steg till vänster om \(a\)', mt(r'b=a-6')),
            li(r'Välj \(a=-2\)', mt(r'b=-2-6=-8')),
            li(r'Kontroll: \(-2-(-8)\)', mt(r'-2-(-8)=-2+8=6')),
            li('Det finns många rätta svar',
               p(r'Båda talen ska vara negativa och \(b\) ska vara 6 mindre än \(a\), till exempel \((-1;-7)\) '
                 r'eller \((-10;-16)\).'))]
    return _talpar(g, None, steg, r'Till exempel \((-2;-8)\).',
                   r'Om \(a-b=6\), ligger \(b\) till höger eller till vänster om \(a\) på tallinjen?')


def u_0_1122(g):
    har(g, r'Välj två negativa tal \(a\) och \(b\) så att \(a-b=9\).')
    steg = [li(r'Lös ut \(b\) ur \(a-b=9\)', mt(r'b=a-9')),
            li(r'Välj \(a=-3\)', mt(r'b=-3-9=-12')),
            li(r'Kontroll: \(-3-(-12)\)', mt(r'-3-(-12)=-3+12=9')),
            li(r'Varje negativt \(a\) fungerar', p(r'Om \(a\) är negativt blir \(b=a-9\) ännu mer negativt. '
                                                   r'Därför finns det oändligt många svar.'))]
    return _talpar(g, None, steg, r'Till exempel \((-3;-12)\).',
                   r'Välj ett negativt tal som \(a\) först. Vilket \(b\) ger då skillnaden 9?')


def u_0_1123(g):
    har(g, r'Välj två negativa tal \(a\) och \(b\) så att \(a-b=4\).')
    steg = [li(r'På tallinjen ligger \(a\) 4 steg till höger om \(b\)', mt(r'a-b=4')),
            li(r'Välj \(a=-1\) och gå 4 steg åt vänster', mt(r'b=-1-4=-5')),
            li(r'Kontroll: \(-1-(-5)\)', mt(r'-1-(-5)=-1+5=4')),
            li(r'Andra par fungerar också', p(r'Till exempel \((-6;-10)\). Båda talen ska vara negativa och '
                                              r'ligga 4 steg från varandra.'))]
    return _talpar(g, None, steg, r'Till exempel \((-1;-5)\).',
                   'Markera ett negativt tal på en tallinje. Vilket tal ligger 4 steg till vänster om det?')


# --- Nya sammanhang ----------------------------------------------------------------------------------------------

def u_0_316(g):
    har(g, 'En hiss står på våning 4 och åker ned 7 våningar.')
    return dict(t=p('En hiss står på våning 4 och åker ned 7 våningar. Entréplanet är våning 0, och våningarna under '
                    'det har negativa nummer. På vilken våning stannar hissen?'))


def u_0_407(g):
    har(g, 'En hiss står på våning 3 och åker 7 våningar ned.')
    steg = [li('Varje fel svar ger −1 poäng', mt(r'3+7\cdot(-1)=3-7')),
            li('Tre poäng går åt till att nå 0, sedan fyra till', mt(r'3-7=-4'))]
    return enkel(steg, '−4 poäng', 'Hur många av de sju felen behövs för att poängen ska bli 0?',
                 t='I en frågesport har Lova 3 poäng. Hon svarar sedan fel på sju frågor i rad, och varje fel svar '
                   'ger −1 poäng. Hur många poäng har hon då?')


def u_0_408(g):
    har(g, 'En dykare befinner sig 6 m under vattenytan')
    steg = [li('Att nivån stiger betyder att 2,5 cm läggs till', mt(r'-6+2{,}5')),
            li('2,5 cm räcker inte upp till markeringen', mt(r'-6+2{,}5=-3{,}5'))]
    return enkel(steg, '−3,5 cm', 'Stiger vattnet tillräckligt mycket för att nå upp till markeringen?',
                 t='Vid en brygga mäts vattennivån mot en markering. På morgonen är nivån −6 cm, alltså 6 cm under '
                   'markeringen. Efter ett regn har vattnet stigit 2,5 cm. Vilken nivå visar mätningen nu?',
                 svarEnhet='cm')


# --- Mängdträningen 0.1302–0.1317: egna ledtrådar i delkorten ------------------------------------------------

def u_0_1302(g):
    har(g, r'c) \(-5-8+2\)')
    return lt_delar(g, c='Två steg åt vänster i rad: var hamnar du efter −5 − 8?',
                               d='Skriv −(−7) som +7 innan du räknar vidare.')


def u_0_1304(g):
    har(g, r'Beräkna \(-15+(-6)\).')
    return dict(ledtrad=p('Att lägga till −6 betyder att gå 6 steg åt vänster från −15.'))


def u_0_1305(g):
    har(g, r'b) \(-9+(-4)\)')
    return lt_delar(g, b='Plustecknet och −4 betyder tillsammans 4 steg åt vänster från −9.',
                               c='Att ta bort en skuld på 11 kr är som att få 11 kr. Skriv −(−11) som +11.')


def u_0_1306(g):
    har(g, r'Beräkna \(-3-(-8)\).')
    return dict(ledtrad=p('Skriv −(−8) som +8. Var hamnar du om du går 8 steg åt höger från −3?'))


def u_0_1307(g):
    har(g, r'c) \(-25-(-40)\)')
    return lt_delar(g, c='Ersätt −(−40) med +40 och räkna −25 + 40.',
                               d='Skriv om båda: +(−7) blir −7 och −(−30) blir +30.')


def u_0_1308(g):
    har(g, r'a) \(-11+4-9\)')
    return lt_delar(g, a='Räkna −11 + 4 först. Åt vilket håll går du sedan när du drar bort 9?',
                               b='Börja med 7 − (−3). Blir resultatet större eller mindre än 7?')


def u_0_1309(g):
    har(g, r'b) \(-60-(-25)\)')
    return lt_delar(g, b='Att dra bort −25 är att lägga till 25. Når du upp till noll från −60?',
                               c='Samla de två negativa talen först. Räcker 50 för att nå över noll?')


def u_0_1310(g):
    har(g, r'a) \(-4\cdot 6\)')
    return lt_delar(g, a='Faktorerna har olika tecken. Vilket tecken får produkten?',
                               b='Båda faktorerna är negativa. Räkna 7 · 3 och bestäm sedan tecknet.',
                               c='Täljaren och nämnaren har samma tecken. Hur många gånger går 4 i 36?',
                               d='Räkna antalet negativa faktorer. Blir det ett jämnt eller ett udda antal?')


def u_0_1311(g):
    har(g, r'Beräkna \(-48\div 6\).')
    return dict(ledtrad=p(r'Vilket tal gånger 6 blir \(-48\)?'))


def u_0_1312(g):
    har(g, r'a) \(5\cdot (-8)\)')
    return lt_delar(g, a='Tänk på fem skulder på 8 kr var. Hur stor är skulden totalt?',
                                             b=r'Vilket tal gånger \(-9\) blir \(-63\)?')


def u_0_1313(g):
    har(g, r'a) \(-9\cdot (-9)\)')
    return lt_delar(g, a='Två lika negativa faktorer. Kan produkten bli negativ?',
                               b='Hur många gånger går 8 i 72? Bestäm sedan tecknet.',
                               c='Fyra negativa faktorer: är antalet jämnt eller udda?')


def u_0_1317(g):
    har(g, r'a) \(-5\cdot (-4)-30\)')
    return lt_delar(g, a='Räkna −5 · (−4) först. Vilket tecken får produkten?',
                               b='Vad blir −8 + 2? Multiplicera sedan med −3.',
                               c='Nämnaren 3 − 9 räknas först. Är den positiv eller negativ?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
