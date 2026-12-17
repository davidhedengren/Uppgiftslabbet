# Fy1 kraftvektorer, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_kraftvektorer_2026-12-17.py [--skriv]
#
# Genomläsning av hela området utom 4.927–4.958 (gjorda tidigare samma dag). Tre slags ändringar:
# 1. Orimliga sammanhang. Rutnätskorten har skalan 1 ruta = 1 N och krafter på 3–7 N, men handlade om bogserbåtar,
#    fartyg, vajrar på balkar, en gatlykta och fotbollssparkar. Nu handlar de om sådant där några newton är rimligt:
#    leksaksbåtar, dynamometrar, gummiband, en magnet, en valp. Gatlyktan var dessutom fel i sak: två vajrar som håller
#    en lykta i vila ger en resultant rakt uppåt, men figuren gav (−3, 5). Samma sak för tvättlinan i 4.960, där
#    resultanten (0, −10 N) inte går ihop med en lina i vila. Bogserbåtarna i 3.344 och 3.728 drog med några hundra
#    newton, vilket passar personer och hästar bättre.
#    Kort med samma figur (3.288/3.327, 3.290/3.328, 3.292/3.329, 3.305/3.332, 3.306/3.338, 3.308/3.339) får samma
#    sammanhang, så att de läses som två frågor om samma situation.
# 2. Textdubbletter inom området (samma text, bara figuren skiljer): 3.287, 3.302, 3.315, 3.327, 3.332 och 3.335 får
#    egna sammanhang. 4.913–4.917 började fyra gånger med ”Några barn leker med en lättrullande vagn”.
# 3. Språk: ”väger 85 kg” → ”har massan 85 kg”, ”står i en ramp” → ”står på en ramp”, en pall som ”rullas”,
#    ordföljden i 3.699 (”hur hårt trycker den”), den krystade inledningen i 3.722 och riktningen i 3.678.
# 4. Samma resonemang med samma tal: 4.974 (80 N, 25°) var 3.631 i två delar, och 4.976 (50 N, 30°) var 3.629 i två
#    delar. 4.974 får 90 N och 4.976 får 40 N. Facit, svar och figurens etikett ändras med.
import sys, os, math, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte

GEN1 = r'Kraften \(F\) i figuren verkar på ett föremål i origo.'
GEN2 = r'Två krafter \(F_1\) och \(F_2\) verkar på samma föremål i origo.'
VALP = r'En valp drar i sitt koppel. Kopplets kraft \(F\) på halsbandet visas i figuren, där halsbandet ligger i origo.'
PULKA = r'Ett barn drar en pulka med ett snöre. Snörets kraft \(F\) på pulkan visas i figuren (sett ovanifrån), med pulkan i origo.'
SEGEL = (r'Vinden blåser mot seglet på en modellsegelbåt. Vindens kraft \(F\) på båten visas i figuren (sett ovanifrån), '
         r'med båten i origo.')
KLOSS2 = (r'Två elever drar en träkloss över bänken med var sin dynamometer. Dynamometrarnas krafter \(F_1\) och \(F_2\) '
          r'visas i figuren (sett ovanifrån), med klossen i origo.')
RING2 = (r'Två gummiband drar i en liten ring på ett bord. Gummibandens krafter \(F_1\) och \(F_2\) på ringen visas i '
         r'figuren (sett ovanifrån), med ringen i origo.')
BADBOLL = (r'Två barn knuffar samtidigt på en badboll som ligger på golvet. Händernas krafter \(F_1\) och \(F_2\) på '
           r'bollen visas i figuren (sett ovanifrån), med bollen i origo.')
BOGSER1 = r'En bogserbåt drar en pråm med en lina. Linans kraft \(F\) på pråmen visas i figuren (sett ovanifrån), med pråmen i origo.'
HUND1 = r'En hund drar i sitt koppel. Kopplets kraft \(F\) på halsbandet visas i figuren, där halsbandet ligger i origo.'
HUNDAR = r'Två hundar drar i samma leksak. Deras krafter \(F_1\) och \(F_2\) på leksaken visas i figuren, med leksaken i origo.'
BOGSER2 = (r'Två bogserbåtar drar ett fartyg med var sin lina. Linornas krafter \(F_1\) och \(F_2\) visas i figuren '
           r'(sett ovanifrån), med fartyget i origo.')
SPELARE = r'Två spelare sparkar samtidigt på en boll. Krafterna \(F_1\) och \(F_2\) på bollen visas i figuren, med bollen i origo.'
VAJRAR = r'Två vajrar håller en gatlykta. Vajrarnas krafter \(F_1\) och \(F_2\) på lyktan visas i figuren, med lyktan i origo.'

ERS = {
    # rutnät, en kraft (1 ruta = 1 N)
    '3.287': [(GEN1, r'En elev drar en träkloss över bänken med en dynamometer. Dynamometerns kraft \(F\) på klossen visas '
                     r'i figuren (sett ovanifrån), med klossen i origo.')],
    '3.288': [(HUND1, VALP)],
    '3.289': [(BOGSER1, r'Ett barn drar en leksaksbåt i en bassäng med ett snöre. Snörets kraft \(F\) på båten visas i '
                        r'figuren (sett ovanifrån), med båten i origo.')],
    '3.291': [(r'En vajer drar i en balk. Vajerns kraft \(F\) på balken visas i figuren, med balken i origo.',
               r'En magnet drar i en stålkula som ligger på ett bord. Magnetens kraft \(F\) på kulan visas i figuren '
               r'(sett ovanifrån), med kulan i origo.')],
    '3.292': [(r'Vinden blåser mot seglet på en jolle. Vindens kraft \(F\) på jollen visas i figuren (sett ovanifrån), '
               r'med jollen i origo.', SEGEL)],
    '3.293': [(r'En fotbollsspelare sparkar på en boll. Kraften \(F\) från foten på bollen visas i figuren, med bollen i origo.',
               r'Ett barn knuffar en leksaksbil över golvet. Handens kraft \(F\) på bilen visas i figuren (sett ovanifrån), '
               r'med bilen i origo.')],
    # rutnät, två krafter (1 ruta = 1 N)
    '3.302': [(GEN2, r'Två barn drar i var sitt snöre som är knutet i en leksaksbil. Snörenas krafter \(F_1\) och \(F_2\) '
                     r'på bilen visas i figuren (sett ovanifrån), med bilen i origo.')],
    '3.303': [(HUNDAR, r'Två valpar drar i samma tygleksak. Deras krafter \(F_1\) och \(F_2\) på leksaken visas i figuren, '
                       r'med leksaken i origo.')],
    '3.304': [(BOGSER2, r'Två barn drar en modellbåt i en damm med var sitt snöre. Snörenas krafter \(F_1\) och \(F_2\) '
                        r'visas i figuren (sett ovanifrån), med båten i origo.')],
    '3.305': [(r'Två personer drar en låda över golvet med var sitt rep. Repkrafterna \(F_1\) och \(F_2\) visas i figuren '
               r'(sett ovanifrån), med lådan i origo.', KLOSS2)],
    '3.306': [(VAJRAR, RING2)],
    '3.307': [(r'Ett segel och en motor driver samtidigt en båt. Krafterna \(F_1\) och \(F_2\) på båten visas i figuren '
               r'(sett ovanifrån), med båten i origo.',
               r'En radiostyrd modellbåt drivs framåt av sin propeller samtidigt som vattnet bromsar den. Propellerns '
               r'kraft \(F_1\) och vattnets kraft \(F_2\) på båten visas i figuren (sett ovanifrån), med båten i origo.')],
    '3.308': [(SPELARE, BADBOLL)],
    # kraft med vinkel, utan rutnät
    '3.315': [('Kraften i figuren verkar på ett föremål i origo.',
               'En elev drar en kartong över golvet med ett snöre. Snörets kraft på kartongen visas i figuren '
               '(sett ovanifrån), med kartongen i origo.')],
    '3.321': [('En bogserbåt drar en pråm med en lina. Linans kraft på pråmen visas i figuren (sett ovanifrån), med pråmen i origo.',
               'En kanot dras längs stranden med en lina. Linans kraft på kanoten visas i figuren (sett ovanifrån), '
               'med kanoten i origo.')],
    '3.323': [('En vajer drar i en balk. Vajerns kraft på balken visas i figuren, med balken i origo.',
               'Ett gummiband drar i en träkloss på ett bord. Gummibandets kraft på klossen visas i figuren '
               '(sett ovanifrån), med klossen i origo.')],
    '3.324': [('Vinden blåser mot seglet på en jolle. Vindens kraft på jollen visas i figuren (sett ovanifrån), med jollen i origo.',
               'Vinden blåser mot ett parasoll på en uteservering. Vindens kraft på parasollet visas i figuren '
               '(sett ovanifrån), med parasollet i origo.')],
    '3.325': [('En fotbollsspelare sparkar på en boll. Kraften från foten på bollen visas i figuren, med bollen i origo.',
               'En person knuffar en kundvagn. Handens kraft på kundvagnen visas i figuren (sett ovanifrån), '
               'med kundvagnen i origo.')],
    # riktning ur rutnät: samma figur som ett komposantkort ovan får samma sammanhang
    '3.327': [(GEN1, VALP)],
    '3.328': [(HUND1, PULKA)],
    '3.329': [(BOGSER1, SEGEL)],
    '3.332': [(GEN2, KLOSS2)],
    '3.338': [(HUNDAR, RING2)],
    '3.339': [(BOGSER2, BADBOLL)],
    # två krafter med vinklar
    '3.335': [(GEN2, r'Två hundar drar en liten släde med var sin lina. Linornas krafter \(F_1\) och \(F_2\) på släden '
                     r'visas i figuren (sett ovanifrån), med släden i origo.')],
    '3.337': [(r'Två personer drar i en låda med var sitt rep. Repkrafterna \(F_1\) och \(F_2\) visas uppifrån, med lådan i origo.',
               r'Två barn drar en kälke med var sitt snöre. Snörenas krafter \(F_1\) och \(F_2\) visas uppifrån, '
               r'med kälken i origo.')],
    '3.341': [(r'Ett segel och en motor driver samtidigt en båt. Krafterna \(F_1\) och \(F_2\) på båten visas i figuren '
               r'(sett ovanifrån), med båten i origo.',
               r'En kajak drivs framåt av paddlaren samtidigt som det blåser. Paddlarens kraft \(F_1\) och vindens '
               r'kraft \(F_2\) på kajaken visas i figuren (sett ovanifrån), med kajaken i origo.')],
    '3.342': [(SPELARE.replace('Krafterna', 'Krafterna'),
               r'Två barn knuffar samtidigt på en stor gymnastikboll. Händernas krafter \(F_1\) och \(F_2\) på bollen '
               r'visas i figuren (sett ovanifrån), med bollen i origo.')],
    '3.344': [(BOGSER2, r'Två personer drar en roddbåt upp på stranden med var sitt rep. Repkrafterna \(F_1\) och \(F_2\) '
                        r'visas i figuren (sett ovanifrån), med båten i origo.')],
    '3.728': [('Två bogserbåtar drar ett fartyg. Den ena drar med 400 N riktad 30° ovanför x-axeln, den andra med 300 N '
               'riktad 20° under x-axeln.',
               'Två hästar drar en timmerstock med var sin kätting. Sett ovanifrån drar den ena med 400 N riktad 30° '
               'ovanför x-axeln och den andra med 300 N riktad 20° under x-axeln.')],
    '4.926': [('Två båtar drar en flytbrygga med var sin lina.', 'Två kanotister drar en liten flytbrygga med var sin lina.')],
    '4.960': [(r'Tre krafter \(F_1\), \(F_2\) och \(F_3\) verkar på en tvättlina där den är fäst i en krok, sett framifrån.',
               r'Tre snören är knutna i en liten ring på ett bord. Figuren visar snörenas krafter \(F_1\), \(F_2\) och '
               r'\(F_3\) på ringen, sett ovanifrån.')],
    # vågräta krafter längs en linje
    '4.914': [('Några barn leker med en lättrullande vagn. Ett barn knuffar bakifrån och ett annat drar i vagnen framifrån.',
               'Två barn hjälps åt att flytta en lättrullande lådbil. Det ena knuffar bakifrån och det andra drar framifrån.'),
              ('krafterna på vagnen', 'krafterna på lådbilen')],
    '4.915': [('Några barn leker med en lättrullande vagn. Två kompisar knuffar bakifrån och en tredje försöker stoppa '
               'vagnen framifrån.',
               'En lättrullande kundvagn står på en parkering. Två kompisar knuffar den bakifrån medan en tredje försöker '
               'stoppa den framifrån.'),
              ('krafterna på vagnen', 'krafterna på kundvagnen')],
    '4.917': [('Några barn leker med en lättrullande vagn. Två kompisar drar vagnen bakåt i var sitt rep medan en tredje '
               'drar den framåt.',
               'Tre barn leker dragkamp med en lättrullande vagn. Två av dem drar vagnen bakåt i var sitt rep medan den '
               'tredje drar den framåt.')],
    # språk
    '3.674': [('En cyklist och cykeln väger tillsammans 85 kg.', 'En cyklist och cykeln har tillsammans massan 85 kg.')],
    '3.715': [('står i en ramp som lutar 40°', 'står på en ramp som lutar 40°')],
    '3.716': [('En pall med massan 250 kg ska rullas upp för en lastramp som lutar 15°.',
               'En pallyft med last har massan 250 kg och ska dras uppför en lastramp som lutar 15°.')],
    '3.699': [('alltså hur hårt trycker den klipparen mot marken?', 'alltså hur hårt den trycker klipparen mot marken?')],
    '3.722': [('Ett rep håller upp en del av en hängande last. Repets vertikala komposant är 120 N och repet bildar vinkeln '
               '65° med det horisontella. Hur stor är kraften i repet?</p>',
               'En last hänger i två rep. Det ena repet bildar vinkeln 65° med det horisontella, och kraftens vertikala '
               'komposant är 120 N.</p><p>Hur stor är kraften i repet?</p>')],
    '3.678': [('En hund drar i kopplet med kraften 90 N. Kopplet är riktat 35° under det horisontella, framåt och nedåt '
               'mot hunden.',
               'En hund drar i kopplet, så att kopplet drar i ägarens hand med kraften 90 N. Kopplet går snett nedåt '
               'från handen mot hunden och bildar vinkeln 35° med det horisontella.')],
}


def ers_overallt(v, a, c, traff):
    if isinstance(v, str):
        if a in v:
            traff[0] += v.count(a)
            return v.replace(a, c)
        return v
    if isinstance(v, list):
        return [ers_overallt(x, a, c, traff) for x in v]
    if isinstance(v, dict):
        return {k: (x if k in ('id',) else ers_overallt(x, a, c, traff)) for k, x in v.items()}
    return v


def innehaller(v, c):
    if isinstance(v, str):
        return c in v
    if isinstance(v, list):
        return any(innehaller(x, c) for x in v)
    if isinstance(v, dict):
        return any(innehaller(x, c) for x in v.values())
    return False


def komma(x, d=1):
    return f'{x:.{d}f}'.replace('.', '{,}')


def nytt_tal(k, uid, F0, F1, v, gamla):
    """Byt kraftens storlek F0 → F1 i ett tvådelat komposantkort (cos- och sin-delen)."""
    q = k.kopia(uid)
    nx, ny = F1 * math.cos(math.radians(v)), F1 * math.sin(math.radians(v))
    (gx, gy) = gamla
    par = [(f'{F0} N', f'{F1} N'), (f'{F0}\\cdot', f'{F1}\\cdot'),
           (komma(gx), komma(nx)), (komma(gx).replace('{,}', ','), komma(nx).replace('{,}', ',')),
           (komma(gy), komma(ny)), (komma(gy).replace('{,}', ','), komma(ny).replace('{,}', ','))]
    for a, c in par:
        tr = [0]
        q = ers_overallt(q, a, c, tr)
        assert tr[0], (uid, a)
    q['rättSvar'] = [round(nx, 4), round(ny, 4)]
    for d, s in zip(q.get('spelDelar') or [], q['rättSvar']):
        d['rättSvar'] = s
    return q


def main():
    k = Kortbyte('fy1')
    for uid, par in ERS.items():
        q = k.kopia(uid)
        for a, c in par:
            if a == c:
                continue
            tr = [0]
            q = ers_overallt(q, a, c, tr)
            if not tr[0]:
                assert innehaller(q, c), (uid, a[:60])  # omkörning: redan bytt
        k.byt(q)
    if '90 N' not in k.Q['4.974']['t']:
        q = nytt_tal(k, '4.974', 80, 90, 25, (72.5046, 33.8095))
        tr = [0]
        q = ers_overallt(q, 'Två barn drar en kälke med ett rep. Repets kraft på kälken är 90 N',
                         'Två barn sitter på en kälke som deras pappa drar med ett rep. Repets kraft på kälken är 90 N', tr)
        assert tr[0]
        k.byt(q)
    if '40 N' not in k.Q['4.976']['t']:
        k.byt(nytt_tal(k, '4.976', 50, 40, 30, (43.3013, 25.0)))
    k.spara('--skriv' in sys.argv)


main()
